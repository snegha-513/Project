from PyPDF2 import PdfReader
import docx

def extract_text(file):
    if file.type == "application/pdf":
        reader = PdfReader(file)
        return "".join([p.extract_text() or "" for p in reader.pages])

    elif file.type == "text/plain":
        return file.read().decode("utf-8")

    elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(file)
        return "\n".join([p.text for p in doc.paragraphs])

    return ""
