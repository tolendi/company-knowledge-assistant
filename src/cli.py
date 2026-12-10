
from src.embeddings import load_model
from src.vector_store import get_collection
from src.rag_pipeline import answer_question


def main() -> None:
    print("Company Knowledge Assistant")
    print("Ask questions about Kazakhstan labor legislation.")
    print("Type 'exit' to quit.")

    model = load_model()
    collection = get_collection()

    print(f"\nKnowledge base: {collection.count()} chunks")

    while True:
        try:
            question = input("\nQuestion: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        if not question:
            continue

        try:
            result = answer_question(
                question=question,
                model=model,
                collection=collection,
                k=5,
            )

            print("\nAnswer:")
            print(result["answer"])

            print("\nSources:")

            if not result["citations"]:
                print("No verified source IDs returned by the LLM.")

            for citation in result["citations"]:
                print("-" * 60)
                print("Document:", citation["source"])
                print("Page:", citation["page"])
                print("Chunk ID:", citation["id"])
                print("Quote:", citation["quote"][:500])

        except ValueError as error:
            print(f"\nUnable to process the question: {error}")


if __name__ == "__main__":
    main()
