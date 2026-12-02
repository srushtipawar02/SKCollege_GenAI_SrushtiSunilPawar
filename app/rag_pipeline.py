import requests
import fitz
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"
CHUNK_SIZE_WORDS = 180
CHUNK_OVERLAP_WORDS = 30
MIN_RELEVANCE_SCORE = 0.20

class InsuranceRAG:
    """Small, readable Retrieval-Augmented Generation pipeline."""

    def __init__(self):
        self.embedder = SentenceTransformer(EMBEDDING_MODEL)
        self.chunks = []
        self.index = None
        self.page_count = 0

    def _extract_pages(self, pdf_bytes):
        try:
            document = fitz.open(stream=pdf_bytes, filetype="pdf")
        except Exception as exc:
            raise ValueError("The PDF could not be opened. Check that it is not damaged or password-protected.") from exc
        pages = []
        try:
            for page_number, page in enumerate(document, start=1):
                text = page.get_text("text").strip()
                if text:
                    pages.append({"page": page_number, "text": text})
            self.page_count = len(document)
        finally:
            document.close()
        if not pages:
            raise ValueError("No selectable text was found. This version needs a text-based PDF; scanned/image-only PDFs need OCR.")
        return pages

    @staticmethod
    def _split_text(text, chunk_size=CHUNK_SIZE_WORDS, overlap=CHUNK_OVERLAP_WORDS):
        """Split text into small overlapping word chunks for embedding."""
        words = text.split()
        chunks = []
        start = 0
        while start < len(words):
            end = min(start + chunk_size, len(words))
            piece = " ".join(words[start:end]).strip()
            if piece:
                chunks.append(piece)
            if end == len(words):
                break
            start = end - overlap
        return chunks

    def ingest(self, pdf_bytes):
        pages = self._extract_pages(pdf_bytes)
        self.chunks = []
        for page in pages:
            for piece in self._split_text(page["text"]):
                self.chunks.append({"page": page["page"], "text": piece})
        if not self.chunks:
            raise ValueError("No usable text chunks were created from this PDF.")
        texts = [item["text"] for item in self.chunks]
        vectors = self.embedder.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
        vectors = np.asarray(vectors, dtype="float32")
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def retrieve(self, question, top_k=4):
        if self.index is None or not self.chunks or not question.strip():
            return []
        query_vector = self.embedder.encode([question], convert_to_numpy=True, normalize_embeddings=True)
        query_vector = np.asarray(query_vector, dtype="float32")
        scores, indices = self.index.search(query_vector, min(top_k, len(self.chunks)))
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0 or float(score) < MIN_RELEVANCE_SCORE:
                continue
            item = dict(self.chunks[int(idx)])
            item["score"] = float(score)
            results.append(item)
        return results

    @staticmethod
    def generate(prompt):
        """Call a locally running Ollama model; no paid API key is required."""
        try:
            response = requests.post(
                OLLAMA_URL,
                json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
                timeout=180
            )
            response.raise_for_status()
            data = response.json()
            return data.get("response", "The model returned an empty answer."), "Ollama / llama3.2"
        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError("Ollama is not running. Start Ollama, then try again. On Windows, open Ollama from the Start menu or run `ollama serve` in a terminal.") from exc
        except requests.exceptions.Timeout as exc:
            raise RuntimeError("The local model took too long. Try again or use a smaller Ollama model.") from exc
        except requests.exceptions.RequestException as exc:
            raise RuntimeError(f"Ollama request failed: {exc}") from exc
