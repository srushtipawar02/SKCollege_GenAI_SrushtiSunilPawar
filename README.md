# InsureAI – Smart Insurance Document Assistant

A beginner-friendly Retrieval-Augmented Generation (RAG) application. Upload a text-based insurance policy PDF, ask questions, and see the policy passages and page numbers used to prepare the answer.

## What it does

- Upload one insurance policy PDF (up to 20 MB).
- Extract text and split it into overlapping chunks (180 words with 30 words overlap in this version).
- Create embeddings using a pre-trained Sentence Transformers model.
- Store vectors in a FAISS in-memory index.
- Retrieve relevant passages for a question.
- Ask a local LLM (Ollama + `llama3.2`) to answer using only retrieved evidence.
- Show source passages and page numbers.
- Provide English, Marathi, and simple-English answer modes.
- Generate a policy summary from retrieved passages.
- Keep conversation history during the current app session.

## Important limitations

- This first version supports text-based PDFs. Scanned/image-only PDFs need OCR and are not supported yet.
- The vector index and chat history are kept in memory and reset when the app restarts or a new document is processed.
- Answers can still be imperfect. Verify important details in the original policy and with the insurer.
- This is an educational assistant, not insurance, legal, or financial advice.

## Requirements

- Windows 10/11, macOS, or Linux
- Python 3.11 or 3.12 recommended for broad package compatibility
- Internet connection for the first download of the embedding model
- Ollama installed locally with the `llama3.2` model

## Setup (Windows / VS Code)

1. Extract the ZIP.
2. Open the `InsureAI_Project` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

```bash
py -3.11 -m venv .venv
```

5. Activate it:

```bash
.venv\\Scripts\\activate
```

6. Upgrade pip and install packages:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

7. Install Ollama from https://ollama.com/download
8. In a terminal, download the model:

```bash
ollama pull llama3.2
```

9. Start Ollama (if it is not already running):

```bash
ollama serve
```

10. Open a second terminal in VS Code, activate `.venv` again, then run:

```bash
streamlit run app.py
```

The app opens in your browser, usually at `http://localhost:8501`.

## How the RAG pipeline works

1. **Loading:** PyMuPDF reads text from each PDF page.
2. **Chunking:** text is split into smaller overlapping pieces.
3. **Embedding:** a pre-trained `all-MiniLM-L6-v2` model converts each chunk into a vector.
4. **Vector database:** FAISS stores vectors in an in-memory similarity index.
5. **Retrieval:** the user's question is embedded and the closest chunks are selected.
6. **Generation:** Ollama receives the question and retrieved evidence and writes an answer.

## Suggested test questions

Use questions that match the policy you upload. Do not assume every policy contains every answer.

1. What are the main benefits covered?
2. What is the waiting period?
3. Are pre-existing diseases covered?
4. What exclusions are listed?
5. What is the claim intimation process?
6. Which documents are needed for reimbursement?
7. Is ambulance cover mentioned?
8. What is the sum insured?
9. Are room rent limits mentioned?
10. What is the policy renewal process?

For each test, record: question, whether the answer was found, whether the cited page supports it, and any issue noticed. Include the real results in your final report.

## GitHub repository

Use the repository name format required by the competition:

`SKCollege_GenAI_SrushtiSunilPawar` (or the exact format/name approved by your college)

Before pushing:
- Add 2–3 genuine screenshots in `screenshots/` (the folder currently contains instructions only; no screenshots are fabricated).
- Complete the test-results table in this README using your actual tests. Do not fill it with assumed results.
- Add your Google Drive demo link below.
- Check whether the sample policy PDF is permitted to be shared. Do not upload personal or restricted documents.
- Never commit API keys, passwords, or personal data.

### Test results (complete after running your own tests)

| # | Question | Result found? | Source page correct? | Observation |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
| 5 |  |  |  |  |
| 6 |  |  |  |  |
| 7 |  |  |  |  |
| 8 |  |  |  |  |
| 9 |  |  |  |  |
| 10 |  |  |  |  |

### Demo video

Google Drive link: **Add your viewable link here after recording.**

## AI-use disclosure

Example (edit this to accurately describe your own use):  
"ChatGPT was used as a development assistant to help plan the project structure, explain code, and troubleshoot. The RAG pipeline, testing, customisation, and final demonstration were reviewed and performed by the student."

## Project structure

```text
InsureAI_Project/
├── app.py
├── app/
│   ├── __init__.py
│   ├── prompts.py
│   ├── rag_pipeline.py
│   └── utils.py
├── data/
├── docs/
├── screenshots/
├── docs/
│   ├── DEMO_SCRIPT.md
│   ├── FINAL_SUBMISSION_CHECKLIST.md
│   ├── STEP_BY_STEP_MARATHI.md
│   └── InsureAI_Project_Synopsis_Srushti_Sunil_Pawar.pdf
├── requirements.txt
├── run_windows.bat
├── README.md
└── .gitignore
```
## Demo Video

[Watch InsureAI Project Demo](https://drive.google.com/file/d/1ZE6iCI7B05a0X9DC3zND0LfC0khg9oBY/view?usp=sharing)
