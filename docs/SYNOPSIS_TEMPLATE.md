# Project Synopsis – InsureAI

**Student Name & Class:** [Your Name], [SY/TY], BSc [IT/CS/DS]  
**Track:** Generative AI

## Project Title
InsureAI – Smart Insurance Document Q&A Assistant using RAG

## Problem Statement
Insurance policy documents contain detailed information about coverage, benefits, waiting periods, exclusions and claim procedures. Users may find it difficult and time-consuming to locate specific information in lengthy PDF documents.

## Objective
To develop a document-based AI assistant that retrieves relevant information from an uploaded insurance policy PDF and answers user questions with supporting page references.

## Proposed Solution
The application will extract text from an uploaded insurance policy PDF, split it into smaller overlapping chunks, and convert the chunks into embeddings using a pre-trained model. FAISS will store and search the vectors. Relevant passages will be sent with the user's question to a Generative AI model through Ollama. A Streamlit interface will display the answer and retrieved policy evidence. If the information is not available in the retrieved document content, the assistant will state that it was not found.

## Tools & Technologies
Python, Streamlit, PyMuPDF, Sentence Transformers (`all-MiniLM-L6-v2`), FAISS, Ollama (`llama3.2`), NumPy.

## Expected Outcome
A working web application that helps users find and understand information in an insurance policy PDF. It will show retrieved passages and page numbers, support English and Marathi answers, and provide a policy summary based on retrieved evidence.

**Declaration:** I confirm that this project is my own original work.  
**Signature / Date:** __________________
