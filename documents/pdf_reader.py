import PyPDF2

def read_pdf_text(file_obj):
    text = ""
    try:
        reader = PyPDF2.PdfReader(file_obj)
        for page in reader.pages[:5]:
            text += page.extract_text() or ""
    except Exception as e:
        text = f"Erreur lecture PDF : {e}"
    return text
