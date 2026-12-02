# Project Package Status

## Included and reviewed
- Streamlit application and modular RAG source files.
- PDF extension, size and PDF-signature validation.
- Text extraction with page numbers, 180-word chunking and 30-word overlap.
- Sentence Transformers embeddings and FAISS similarity retrieval.
- Local Ollama (`llama3.2`) answer generation.
- English, Marathi and Simple English prompt modes.
- Retrieved source passages, session chat history and evidence-based policy summary.
- Escaping of PDF text before it is inserted into source-card HTML.
- Windows launch helper, setup instructions, Marathi explanation, viva questions, demo script, synopsis and submission checklist.

## Still requires the student's own live actions
- Run the project on the target Windows computer and test the selected policy PDF.
- Check at least three in-document questions and one genuinely out-of-document question.
- Confirm page references against the original policy and record actual observations in README.
- Capture 2–3 real screenshots from the running app.
- Record and upload the 3–5 minute demo video; add the viewable Google Drive link.
- Create/push the public GitHub repository and submit its link and demo link in the official form.

## Important limits
- Scanned/image-only PDFs are not supported; OCR is not included.
- FAISS index and chat history are in memory and reset when the app restarts or a new policy is processed.
- Similarity thresholding helps suppress unrelated retrieval but cannot guarantee that an answer is correct or that missing information will always be detected.
- No fake screenshots, fake test results, sample policy PDF, or demo-video link have been inserted.
- This is an educational document assistant, not an insurance/legal/financial adviser.
