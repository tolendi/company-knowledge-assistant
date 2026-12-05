from pathlib import Path
import pymupdf
from src.text_cleaner import clean_text

from src.models import Document


def load_text_document(
    file_path: str | Path,
) -> list[Document]:
    path = Path(file_path)

    text = path.read_text(encoding="utf-8")

    return [
        Document(
            text=text,
            source=path.name,
            page=None,
        )
    ]

def load_pdf_document(
    file_path: str | Path,
) -> list[Document]:
    path = Path(file_path)
    documents: list[Document] = []

    with pymupdf.open(path) as pdf:
        for page in pdf:
            text = page.get_text(sort=True)

            documents.append(
                Document(
                    text=text,
                    source=path.name,
                    page=page.number + 1,
                )
            )

    return documents

def load_document(
    file_path: str | Path,
) -> list[Document]:
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    suffix = path.suffix.lower()

    if suffix == ".pdf":
        documents = load_pdf_document(path)

    elif suffix in {".txt", ".md"}:
        documents = load_text_document(path)

    else:
        raise ValueError(
            f"Unsupported file format: {suffix}"
        )

    cleaned_documents: list[Document] = []

    for doc in documents:
        text = clean_text(doc.text)

        if not text:
            continue

        cleaned_documents.append(
            Document(
                text=text,
                source=doc.source,
                page=doc.page,
            )
        )

    return cleaned_documents