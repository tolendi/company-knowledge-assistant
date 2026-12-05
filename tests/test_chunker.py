import pytest

from src.models import Document
from src.chunker import chunk_document, chunk_documents


def test_short_document():
    document = Document(
        text="Hello world",
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=50,
        overlap=10,
    )

    assert len(chunks) == 1
    assert chunks[0].text == document.text


def test_empty_document():
    document = Document(
        text="   ",
        source="empty.txt",
    )

    assert chunk_document(document) == []


def test_max_chunk_size():
    document = Document(
        text="Example text for chunking. " * 100,
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=100,
        overlap=20,
    )

    assert len(chunks) > 1
    assert all(len(chunk.text) <= 100 for chunk in chunks)


def test_metadata_preserved():
    document = Document(
        text="Example text. " * 100,
        source="sample.pdf",
        page=5,
    )

    chunks = chunk_document(document)

    for chunk in chunks:
        assert chunk.source == "sample.pdf"
        assert chunk.page == 5


def test_chunk_positions():
    document = Document(
        text="Example text for testing. " * 100,
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=100,
        overlap=20,
    )

    for chunk in chunks:
        assert chunk.text == document.text[
            chunk.start_char:chunk.end_char
        ]


def test_unique_chunk_ids():
    document = Document(
        text="Example text. " * 100,
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=100,
        overlap=20,
    )

    ids = [chunk.chunk_id for chunk in chunks]

    assert len(ids) == len(set(ids))


def test_overlap():
    document = Document(
        text="alpha beta gamma delta " * 20,
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=50,
        overlap=15,
    )

    for previous, current in zip(chunks, chunks[1:]):
        actual_overlap = (
            previous.end_char - current.start_char
        )

        assert 0 < actual_overlap <= 15


def test_text_coverage():
    document = Document(
        text="Example text for coverage. " * 100,
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=100,
        overlap=20,
    )

    covered_positions = set()

    for chunk in chunks:
        covered_positions.update(
            range(chunk.start_char, chunk.end_char)
        )

    for index, character in enumerate(document.text):
        if not character.isspace():
            assert index in covered_positions


def test_text_without_spaces():
    document = Document(
        text="ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        source="sample.txt",
    )

    chunks = chunk_document(
        document,
        chunk_size=10,
        overlap=3,
    )

    assert "".join(c.text for c in chunks) == document.text
    assert all(len(c.text) <= 10 for c in chunks)


@pytest.mark.parametrize(
    "chunk_size,overlap",
    [
        (0, 0),
        (-10, 0),
        (100, -1),
        (100, 100),
        (100, 150),
    ],
)
def test_invalid_parameters(chunk_size, overlap):
    document = Document(
        text="Sample text",
        source="sample.txt",
    )

    with pytest.raises(ValueError):
        chunk_document(
            document,
            chunk_size=chunk_size,
            overlap=overlap,
        )


def test_multiple_documents():
    documents = [
        Document("First page", "sample.pdf", 1),
        Document("Second page", "sample.pdf", 2),
    ]

    chunks = chunk_documents(documents)

    assert len(chunks) == 2
    assert chunks[0].page == 1
    assert chunks[1].page == 2
    assert chunks[0].chunk_id != chunks[1].chunk_id