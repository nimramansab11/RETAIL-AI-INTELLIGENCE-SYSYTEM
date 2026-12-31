
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from app.config import DOCUMENTS_DIR


def load_documents():
    documents = []

    for file_path in DOCUMENTS_DIR.iterdir():

        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()

        try:
            if extension == ".txt":
                text = file_path.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

            elif extension == ".pdf":
                reader = PdfReader(str(file_path))
                text = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            elif extension == ".docx":
                doc = Document(str(file_path))
                text = "\n".join(
                    paragraph.text
                    for paragraph in doc.paragraphs
                )

            else:
                continue

            if text.strip():
                documents.append({
                    "text": text,
                    "source": file_path.name
                })

        except Exception as error:
            print(f"Could not read {file_path.name}: {error}")

    return documents
