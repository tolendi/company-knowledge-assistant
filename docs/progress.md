# Development Progress

## Project Status

- Project: Company Knowledge Assistant
- Version: 0.2.0-dev
- Development started: 2026-12-02
- Last updated: 2026-12-05
- Current stage: tage 3 — Embeddings and Vector Database

## Development Roadmap

- [x] Stage 1. Project Setup
- [x] Stage 2. Document Loading and Chunking
- [ ] Stage 3. Embeddings and Vector Database
- [ ] Stage 4. Retrieval and Generation
- [ ] Stage 5. Insufficient Context Handling
- [ ] Stage 6. Automated Testing
- [ ] Stage 7. RAG Evaluation
- [ ] Stage 8. Chunking Experiment
- [ ] Stage 9. Streamlit Interface
- [ ] Stage 10. Documentation and Project Finalization

## Stage 1. Project Setup

**Period:** 2026-12-02 — 2026-12-04

### Completed

- Created the GitHub repository.
- Defined functional and non-functional requirements.
- Established the MVP scope.
- Designed the system architecture.
- Documented indexing and question answering pipelines.
- Created a bilingual README.
- Initialized the local project structure.
- Created an isolated Python virtual environment.
- Configured Git exclusion rules.
- Prepared the dependency management file.
- Selected the knowledge base domain.
- Downloaded 10 Russian-language PDF documents.
- Documented data sources and usage rights.

### Development Environment

| Component | Configuration |
|---|---|
| Operating System | Windows 10 LTSC 21H2 |
| Python | 3.12.2 |
| GPU | NVIDIA GTX 1660 Ti, 6 GB VRAM |
| IDE | VS Code |
| Terminal | Git Bash |
| Virtual Environment | .venv |
| LLM Runtime | Bionic |
| Language Model | Qwen3-4B |
| LLM API | http://localhost:1235/v1 |

### Technology Stack

- Python
- PyMuPDF
- Sentence Transformers
- multilingual-e5-small
- ChromaDB
- NumPy
- httpx
- Bionic / Qwen3-4B
- Pytest
- Pandas
- Streamlit
- Git / GitHub Actions

### Knowledge Base

| Parameter | Value |
|---|---|
| Domain | HR and Labor Relations |
| Country | Kazakhstan |
| Language | Russian |
| Source | Adilet Legal Information System |
| Format | PDF |
| Documents | 10 |
| Corpus Version | 1.0 |
| Download Date | 2026-12-03 |
| Storage | data/raw/ |

See [Knowledge Base Sources](sources.md)
for the complete document registry.

### Architecture Decisions

- Separate document indexing from question answering.
- Follow a modular architecture.
- Generate embeddings on CPU.
- Use local LLM inference through Bionic.
- Use persistent vector storage.
- Preserve source document metadata.
- Exclude raw and generated data from version control.
- Install and validate dependencies incrementally.
- Implement core RAG components without external
  orchestration frameworks.
- Maintain the defined MVP scope.

### Current Implementation Status

| Component | Status |
|---|---|
| Project Setup | Completed |
| Documentation | Initial version completed |
| Knowledge Base | Prepared |
| Document Loader | Completed |
| Chunker | Completed |
| Embedding Model | Pending |
| Vector Store | Pending |
| Retriever | Pending |
| Generator | Pending |
| Response Validation | Pending |
| Automated Tests | Initial tests completed (28 passed) |
| Evaluation Pipeline | Pending |
| Streamlit Interface | Pending |

### Pending Validation

- Dependency compatibility.
- Local LLM API connectivity.
- Embedding model performance.
- Retrieval and generation quality.

## Stage 2. Document Loading and Chunking

**Date:** 2026-12-05

### Completed

- Implemented Document and Chunk data structures.
- Implemented PDF, TXT, and Markdown loading.
- Added text cleaning and file validation.
- Preserved source filenames, page numbers, and character offsets.
- Implemented configurable character-based chunking with word-boundary adjustment and overlap.
- Created the document preparation pipeline.
- Added chunk ID and position validation.
- Saved processed chunks in JSONL format.
- Implemented 28 automated tests; all passed.

### Results

| Parameter | Value |
|---|---|
| Source files | 10 |
| Non-empty PDF pages | 176 |
| Generated chunks | 795 |
| Unique chunk IDs | 795 |
| Chunk size | 800 characters |
| Target overlap | 150 characters |
| Minimum chunk length | 158 characters |
| Maximum chunk length | 800 characters |
| Average chunk length | 725.23 characters |
| Output | data/processed/chunks.jsonl |
| Output size | 1.2 MB |
| Automated tests | 28 passed |

### Dependencies

- PyMuPDF 2.2
- Pytest 9.2.0

### Known Limitations

- Scanned PDFs without a text layer are not supported.
- PDF extraction may contain merged words.
- Chunks do not cross page boundaries.
- Actual overlap may be smaller than the configured value.
- Chunk length in embedding model tokens has not yet been validated.
- Legal document currency has not been independently verified.

## Next Stage

### Stage 3. Embeddings and Vector Database

- Validate Sentence Transformers and ChromaDB compatibility.
- Load multilingual-e5-small on CPU.
- Validate chunk lengths using the model tokenizer.
- Generate document embeddings using the required passage prefix.
- Store embeddings and source metadata in ChromaDB.
- Verify persistent vector storage.
- Add automated tests for the implemented components.