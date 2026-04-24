import os
import re

def extract_text_pdf(filepath):
    try:
        import PyPDF2
        text = ""
        with open(filepath, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                t = page.extract_text()
                if t:
                    text += t + " "
        return text
    except Exception as e:
        print(f"[PDF ERROR] {filepath}: {e}")
        return ""

def extract_text_txt(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        print(f"[TXT ERROR] {filepath}: {e}")
        return ""

def extract_text_html(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        # Remove tags
        text = re.sub(r'<[^>]+>', ' ', content)
        text = re.sub(r'&[a-z]+;', ' ', text)
        return text
    except Exception as e:
        print(f"[HTML ERROR] {filepath}: {e}")
        return ""

def extract_text_docx(filepath):
    try:
        import docx
        doc = docx.Document(filepath)
        return " ".join([p.text for p in doc.paragraphs])
    except Exception as e:
        print(f"[DOCX ERROR] {filepath}: {e}")
        return ""

def extract_text(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext == '.pdf':
        return extract_text_pdf(filepath)
    elif ext == '.txt':
        return extract_text_txt(filepath)
    elif ext in ('.html', '.htm'):
        return extract_text_html(filepath)
    elif ext == '.docx':
        return extract_text_docx(filepath)
    return ""

def get_doc_type(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    types = {'.pdf': 'PDF', '.txt': 'TXT', '.html': 'HTML', '.htm': 'HTML', '.docx': 'DOCX'}
    return types.get(ext, 'UNKNOWN')
