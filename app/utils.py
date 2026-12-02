from html import escape

MAX_PDF_SIZE = 20 * 1024 * 1024

def validate_pdf(uploaded_file):
    """Validate extension, size, and the PDF file signature before processing."""
    if uploaded_file is None:
        return False, "No file selected."
    if not uploaded_file.name.lower().endswith(".pdf"):
        return False, "Only PDF files are supported."
    if uploaded_file.size > MAX_PDF_SIZE:
        return False, "Please use a PDF smaller than 20 MB."
    try:
        header = uploaded_file.getvalue()[:1024]
    except Exception:
        return False, "The selected file could not be read. Please select it again."
    if b"%PDF-" not in header:
        return False, "This file does not appear to be a valid PDF."
    return True, "PDF selected. Click Process policy to index it."

def escape_source_text(text):
    """Escape uploaded document text before placing it in an HTML source card."""
    return escape(str(text))

def format_sources(passages):
    return "\n\n".join(
        f"Page {item['page']}: {item['text']}" for item in passages
    )
