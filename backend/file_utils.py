# backend/file_utils.py
from docx import Document

def extract_text_from_docx(docx_path):
    """
    Extract all text from a DOCX file
    """
    doc = Document(docx_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return "\n".join(full_text)

def append_clauses_to_docx(original_path, suggestions, out_path):
    """
    Append missing clauses to a DOCX file and save
    """
    doc = Document(original_path)
    doc.add_page_break()
    doc.add_heading("Suggested Missing Clauses", level=1)
    for title, text in suggestions.items():
        doc.add_heading(title, level=2)
        doc.add_paragraph(text)
    doc.save(out_path)
    return out_path
