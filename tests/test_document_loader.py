import pymupdf
import pytest

from src.document_loader import load_document


def test_load_txt(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("Пример текста", encoding="utf-8")

    documents = load_document(path)

    assert len(documents) == 1
    assert documents[0].text == "Пример текста"
    assert documents[0].source == "sample.txt"
    assert documents[0].page is None


def test_load_markdown(tmp_path):
    path = tmp_path / "sample.md"
    path.write_text("# Heading\n\nText", encoding="utf-8")

    documents = load_document(path)

    assert len(documents) == 1
    assert documents[0].text == "# Heading\n\nText"
    assert documents[0].source == "sample.md"


def test_load_pdf(tmp_path):
    path = tmp_path / "sample.pdf"

    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((50, 50), "First page")

        pdf.new_page()

        page = pdf.new_page()
        page.insert_text((50, 50), "Third page")

        pdf.save(path)

    documents = load_document(path)

    assert len(documents) == 2
    assert documents[0].text == "First page"
    assert documents[0].source == "sample.pdf"
    assert documents[0].page == 1
    assert documents[1].text == "Third page"
    assert documents[1].page == 3


def test_empty_document(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("   \n\n", encoding="utf-8")

    assert load_document(path) == []


def test_unsupported_format(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("id,name", encoding="utf-8")

    with pytest.raises(ValueError):
        load_document(path)


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_document(tmp_path / "missing.pdf")


def test_text_cleaning(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("  Hello    world  ", encoding="utf-8")

    documents = load_document(path)

    assert documents[0].text == "Hello world"