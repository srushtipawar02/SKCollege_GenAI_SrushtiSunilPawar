# Demo Video Script (3–5 minutes)

**Opening (20–30 seconds)**  
"Hello, my project is InsureAI – Smart Insurance Document Assistant using RAG. It helps users find information in an insurance policy PDF by asking questions in natural language."

**Upload and processing (30 seconds)**  
"Here I upload a sample insurance policy. The application extracts the text, splits it into chunks, creates embeddings and stores them in a FAISS vector index."

**Ask questions (60–90 seconds)**  
Ask at least three questions whose answers are actually present in your selected policy. Show the answer and retrieved text with page references. Explain how the evidence supports the answer.

**Not-found test (20–30 seconds)**  
Ask a question whose answer is not in the uploaded policy. Show the not-found response. Do not use a question that the document actually answers.

**Explain the RAG pipeline (45–60 seconds)**  
"PyMuPDF loads the PDF text. Chunking divides it into smaller pieces. Sentence Transformers creates embeddings. FAISS retrieves relevant chunks. Ollama's Llama model generates an answer using only those retrieved passages."

**Closing (10 seconds)**  
"InsureAI makes policy information easier to search. It is an educational assistant, and users should verify important details with the original policy and insurer. Thank you."
