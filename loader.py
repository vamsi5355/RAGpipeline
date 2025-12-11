import pdfplumber
from pathlib import Path

def load_pdf_file(path: Path) -> str:
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return text

def load_txt_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def load_all_documents(folder: str):
    docs = []
    folder_path = Path(folder)

    for f in folder_path.iterdir():
        if f.suffix.lower() == ".pdf":
            text = load_pdf_file(f)
        elif f.suffix.lower() == ".txt":
            text = load_txt_file(f)
        else:
            continue

        docs.append({
            "id": f.stem,
            "source": f.name,
            "text": text
        })

    return docs
