from dataclasses import dataclass


@dataclass
class Document:
    text: str
    source: str
    page: int | None = None

@dataclass
class Chunk:
    chunk_id: str
    text: str
    source: str
    page: int | None
    chunk_index: int
    start_char: int
    end_char: int