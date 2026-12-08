# Development Progress

## Project Status

- Project: Company Knowledge Assistant
- Version: 0.3.0-dev
- Development started: 2026-12-02
- Last updated: 2026-12-06
- Current stage: Stage 4 — Retrieval and Generation

## Development Roadmap

- [x] Stage 1. Project Setup
- [x] Stage 2. Document Loading and Chunking
- [x] Stage 3. Embeddings and Vector Database
- [x] Stage 4. Retrieval and Generation
- [ ] Stage 5. Insufficient Context Handling
- [ ] Stage 6. Automated Testing
- [ ] Stage 7. RAG Evaluation
- [ ] Stage 8. Chunking Experiment
- [ ] Stage 9. Streamlit Interface
- [ ] Stage 10. Documentation and Project Finalization

## Stage 1. Project Setup

**Period:** 2026-12-02 — 2026-12-04

- Created the GitHub repository and project structure.
- Defined requirements, MVP scope, and system architecture.
- Prepared bilingual project documentation.
- Configured Python environment and Git.
- Prepared a knowledge base of 10 Russian-language PDF documents covering Kazakhstan labor legislation.
- Documented data sources and usage rights.

## Stage 2. Document Loading and Chunking

**Date:** 2026-12-05

- Implemented PDF, TXT, and Markdown document loading.
- Added text cleaning and file validation.
- Implemented configurable character-based chunking with overlap.
- Preserved source filenames, page numbers, and character offsets.
- Added chunk ID and position validation.
- Implemented JSONL output.

**Results:**

| Parameter | Value |
|---|---:|
| Source PDF files | 10 |
| Non-empty PDF pages | 176 |
| Generated chunks | 795 |
| Unique chunk IDs | 795 |
| Chunk size | 800 characters |
| Target overlap | 150 characters |
| Average chunk length | 725.23 characters |
| Output size | 1.2 MB |
| Automated tests | 28 passed |

## Stage 3. Embeddings and Vector Database

**Date:** 2026-12-06

- Validated Sentence Transformers compatibility with the Python environment.
- Integrated multilingual-e5-small with CPU inference.
- Verified embedding generation and semantic similarity.
- Implemented E5 `passage:` and `query:` prefixes.
- Checked vector dimensions and model input sequence limits.
- Integrated persistent ChromaDB storage.
- Implemented document chunk embedding and vector indexing.
- Stored source text, unique IDs, and metadata.
- Verified duplicate handling during repeated indexing.
- Verified index persistence after application restart.
- Added automated tests for embedding and vector storage components.

### Stage 5 — Insufficient Context Handling

**Date:** 2026-12-08

- Added cosine distance threshold for relevance filtering.
- Calibrated the initial threshold using in-domain and out-of-domain queries.
- Added filtering before context construction and LLM generation.
- Added a refusal response when no relevant chunks are found.
- Added unit and integration tests for relevance filtering and refusal behavior.
- Verified in-domain and out-of-domain questions through the CLI.

## Development Environment and Technology Stack

| Component | Configuration |
|---|---|
| Operating System | Windows 10 LTSC 21H2 |
| Python | 3.12.2 |
| GPU | NVIDIA GTX 1660 Ti, 6 GB VRAM |
| IDE | VS Code |
| Embedding Framework | Sentence Transformers |
| Embedding Model | multilingual-e5-small |
| Vector Database | ChromaDB |
| LLM Runtime | Bionic |
| Language Model | Qwen3-4B |
| Testing | Pytest |
| Version Control | Git / GitHub |

**Note:** Embeddings are generated on CPU to reserve GPU memory for local LLM inference.

## Next Stage

### Stage 5. Insufficient Context Handling
