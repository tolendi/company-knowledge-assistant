# Project Requirements

## 1. Project Goal

Develop a local Retrieval-Augmented Generation (RAG) assistant
for document-based question answering with source citations
and quality evaluation.

## 2. Functional Requirements

| ID | Requirement | Acceptance Criteria |
|---|---|---|
| FR-01 | Document Loading | Load PDF files from a local directory. |
| FR-02 | Text Extraction | Extract text, document names and page numbers. |
| FR-03 | Chunking | Split text into chunks with configurable size and overlap. |
| FR-04 | Embeddings | Convert text chunks into numerical vectors. |
| FR-05 | Vector Storage | Store embeddings, text and metadata in ChromaDB. |
| FR-06 | Retrieval | Retrieve the most relevant chunks for a user question. |
| FR-07 | Generation | Generate answers using the retrieved context. |
| FR-08 | Source Citations | Provide document names, page numbers and supporting quotations. |
| FR-09 | No Answer | Refuse to answer when relevant information is insufficient. |
| FR-10 | Evaluation | Evaluate retrieval and generation quality. |
| FR-11 | Chunking Experiment | Compare retrieval quality across different chunk sizes. |
| FR-12 | User Interface | Provide a question-answering interface using Streamlit. |

## 3. Non-functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | Support Windows 10 LTSC 21H2. |
| NFR-02 | Support Python 3.12.2. |
| NFR-03 | Use free tools without mandatory paid APIs. |
| NFR-04 | Run language model inference locally through Bionic. |
| NFR-05 | Generate embeddings on CPU. |
| NFR-06 | Persist the vector database between application restarts. |
| NFR-07 | Implement automated tests using Pytest. |
| NFR-08 | Run core automated tests using GitHub Actions. |
| NFR-09 | Provide installation and usage documentation. |
| NFR-10 | Respect source document licenses and usage terms. |

## 4. Knowledge Base

- 10–30 publicly available documents.
- PDF format with an accessible text layer.
- Documents belong to a selected subject domain.
- Document sources and usage terms must be recorded.
- Documents must not be redistributed without permission.

The final document corpus will be selected during project setup.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Embedding model execution |
| multilingual-e5-small | Text embeddings |
| ChromaDB | Vector storage and retrieval |
| NumPy | Numerical operations |
| Bionic | Local OpenAI-compatible API |
| Qwen3-4B | Answer generation |
| Streamlit | User interface |
| Pandas | Evaluation data processing |
| Pytest | Automated testing |
| Git | Version control |
| GitHub Actions | Continuous integration |

## 6. Out of Scope

The following features and technologies are excluded from the MVP:

- FastAPI
- PostgreSQL
- n8n
- LangChain and LangGraph
- Docker and Kubernetes
- OCR
- Audio and video processing
- Authentication and authorization
- Hybrid search
- Reranking
- Multi-agent systems
- Cloud deployment

## 7. Definition of Done

The MVP is considered complete when:

- All functional requirements are implemented.
- All applicable non-functional requirements are satisfied.
- The document indexing pipeline works.
- The retrieval and generation pipeline works.
- Answers include verifiable source citations.
- The system supports insufficient-information refusal.
- Automated tests pass.
- Retrieval and generation evaluation is completed.
- The chunking experiment is documented.
- The Streamlit interface works.
- Installation and usage instructions are available.
- Known limitations are documented.

## 8. Evaluation Criteria

Specific quality metrics, evaluation datasets and acceptance
thresholds will be defined during the RAG evaluation stage.
