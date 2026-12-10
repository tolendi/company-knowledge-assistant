# RAG System Limitations

## 1. Retrieval Limitations
- Retrieval quality depends on the embedding model and document content.
- The relevance threshold is empirically configured and may require adjustment when the knowledge base changes.
- Semantically similar chunks do not necessarily contain the answer to a question.
- The system cannot guarantee that all relevant information will be retrieved.

## 2. Answer Generation Limitations
- The LLM may generate an incorrect or incomplete answer based on retrieved context.
- Source ID validation confirms that cited chunks were retrieved, but does not prove that they support every statement in the answer.
- The system does not perform independent fact verification.

## 3. Missing Information
- The system abstains when no retrieved chunks pass the relevance threshold.
- Relevant chunks may still lack the specific information needed to answer a question.
- The system may fail to recognize missing information and generate an unsupported answer.

## 4. Prompt Injection
- Retrieved documents are marked as untrusted reference material.
- The system prompt instructs the LLM to ignore instructions found inside documents.
- Prompt-based protection is not a guarantee against prompt injection.

## 5. Infrastructure
- Answer generation depends on the availability of the local Bionic LLM server.
- Connection errors, timeouts, and invalid API responses are handled separately from missing knowledge.
- The system does not currently provide automatic recovery from LLM service failures.

## 6. Scope
- The knowledge base is limited to the documents included in the project.
- The system is not a substitute for professional legal advice.
- Answer quality depends on document completeness, retrieval quality, and LLM behavior.