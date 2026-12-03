# System Architecture

## 1. Overview

Company Knowledge Assistant is a local document-based
question answering system built using Retrieval-Augmented
Generation (RAG).

The system consists of three main parts:

- Document indexing pipeline.
- Question answering pipeline.
- RAG evaluation pipeline.

The project follows a modular architecture without external
RAG orchestration frameworks.

## 2. High-Level Architecture

### Document Indexing Pipeline

```mermaid
flowchart TD
    A[PDF Documents] --> B[Document Loader]
    B --> C[Chunker]
    C --> D[Embedding Model]
    D --> E[(ChromaDB)]
```

### Question Answering Pipeline

```mermaid
flowchart TD
    A[User Question] --> B[Query Embedding]
    B --> C[Retriever]
    D[(ChromaDB)] --> C
    C --> E{Sufficient Context?}
    E -->|No| F[Refusal]
    E -->|Yes| G[Context Builder]
    G --> H[LLM Generator]
    H --> I[Response Validation]
    I -->|Supported| J[Answer with Sources]
    I -->|Unsupported| F
```

## 3. System Components

| Component | Responsibility | Technology |
|---|---|---|
| Document Loader | Extract text and metadata from PDF files | PyMuPDF |
| Chunker | Split text into smaller overlapping fragments | Python |
| Embedding Model | Convert text into numerical vectors | Sentence Transformers, multilingual-e5-small |
| Vector Store | Persist document chunks, embeddings and metadata | ChromaDB |
| Retriever | Find relevant document chunks | ChromaDB |
| Context Builder | Prepare retrieved context for the language model | Python |
| Generator | Generate answers using retrieved context | Bionic, Qwen3-4B |
| Response Validation | Check response structure and source references | Python |
| User Interface | Accept questions and display answers | Streamlit |
| Evaluation | Measure retrieval and generation quality | Python, Pandas, NumPy |
| Testing | Verify component behavior | Pytest |
| CI | Automatically execute core tests | GitHub Actions |

## 4. Document Indexing

The indexing pipeline prepares documents for semantic search.

Input:

- Local PDF documents with an accessible text layer.

Processing:

1. Load PDF documents.
2. Extract page text and metadata.
3. Split text into chunks.
4. Generate embeddings for each chunk.
5. Store chunks, embeddings and metadata in ChromaDB.

Output:

- Persistent vector database.

Indexing is performed during initial knowledge base creation
and when documents or indexing settings change.

## 5. Question Answering

Input:

- User question.
- Existing vector database.

Processing:

1. Convert the user question into an embedding.
2. Retrieve the most relevant document chunks.
3. Assess whether the retrieved context is sufficient.
4. Build a prompt containing the question and context.
5. Send the prompt to the local language model.
6. Validate the response structure and source references.
7. Return the answer or an insufficient-information refusal.

Output:

- Generated answer.
- Source document names.
- Page numbers.
- Supporting quotations.

The system must not present unsupported information
as a verified answer.

## 6. Data Model

Each indexed chunk is expected to contain:

| Field | Description |
|---|---|
| chunk_id | Unique chunk identifier |
| document_name | Original document filename |
| page_number | Source page number, starting from 1 |
| chunk_index | Fragment position within the page |
| text | Extracted text fragment |
| embedding | Numerical vector representing the fragment |

The final implementation may refine this data model
during the document processing stage.

## 7. Local Model Configuration

### Embedding Model

- Model: intfloat/multilingual-e5-small
- Runtime: Sentence Transformers
- Device: CPU

The same embedding model is used for document chunks
and user questions.

Model-specific input prefixes must be applied consistently.

### Language Model

- Model: Qwen3-4B
- Runtime: Bionic
- API type: OpenAI-compatible
- Base URL: http://localhost:1235/v1

The language model receives retrieved document context
rather than directly accessing the vector database.

## 8. Evaluation Pipeline

The evaluation pipeline uses a prepared dataset containing
questions and expected source references.

Evaluation will cover:

- Retrieval relevance.
- Retrieval of expected sources.
- Answer correctness.
- Answer groundedness.
- Citation accuracy.
- Refusal behavior.
- Comparison of different chunk sizes.

Exact metrics and evaluation thresholds will be defined
during the evaluation stage.

## 9. Architecture Decisions

- Use local models to avoid mandatory paid APIs.
- Generate embeddings on CPU to reduce GPU memory usage.
- Use persistent ChromaDB storage to avoid indexing documents
  on every application restart.
- Separate indexing from question answering.
- Preserve document metadata for source attribution.
- Implement core RAG logic without orchestration frameworks
  for transparency and educational purposes.
- Keep the project within the agreed MVP scope.

## 10. Known Design Limitations

- Only PDF documents with accessible text layers are supported.
- OCR is outside the project scope.
- Retrieval quality depends on document quality, chunking
  and the embedding model.
- Local LLM responses may contain hallucinations.
- Valid source references do not guarantee factual correctness.
- Context sufficiency and refusal rules require evaluation.
- Performance depends on available hardware.
- The project is a portfolio MVP, not a production system.
