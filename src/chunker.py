from src.models import Document, Chunk


def chunk_document(
    document: Document,
    chunk_size: int = 800,
    overlap: int = 150,
) -> list[Chunk]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be between 0 and chunk_size - 1"
        )

    text = document.text

    if not text.strip():
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        if end < len(text):
            boundary = max(
                text.rfind(" ", start, end),
                text.rfind("\n", start, end),
            )

            if boundary > start + chunk_size // 2:
                end = boundary

        chunk_text = text[start:end]

        if chunk_text.strip():
            page_id = (
                document.page
                if document.page is not None
                else "full"
            )

            chunk_id = (
                f"{document.source}"
                f"_p{page_id}"
                f"_c{chunk_index}"
            )

            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    text=chunk_text,
                    source=document.source,
                    page=document.page,
                    chunk_index=chunk_index,
                    start_char=start,
                    end_char=end,
                )
            )

            chunk_index += 1

        if end == len(text):
            break

        next_start = max(start + 1, end - overlap)

        while (
            next_start < end
            and not text[next_start - 1].isspace()
            and not text[next_start].isspace()
        ):
            next_start += 1

        while (
            next_start < len(text)
            and text[next_start].isspace()
        ):
            next_start += 1

        start = next_start

    return chunks

def chunk_documents(
    documents: list[Document],
    chunk_size: int = 800,
    overlap: int = 150,
) -> list[Chunk]:

    chunks: list[Chunk] = []

    for document in documents:
        chunks.extend(
            chunk_document(
                document,
                chunk_size=chunk_size,
                overlap=overlap,
            )
        )

    return chunks