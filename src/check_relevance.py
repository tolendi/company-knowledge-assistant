
from src.embeddings import load_model
from src.vector_store import get_collection
from src.retriever import search



TEST_QUERIES = {
    "IN-DOMAIN WITH ANSWER": [
        "Как рассчитывается средняя заработная плата?",
        "Как предоставляется ежегодный оплачиваемый отпуск?",
        "Какие правила регулируют обработку персональных данных?",
        "Что должно быть указано в трудовом договоре?",
        "Как оформляется временная нетрудоспособность?",
        "Как проводится инструктаж по технике безопасности?",
    ],
    "IN-DOMAIN WITHOUT ANSWER": [
        "Какой размер ежемесячной премии обязан выплачивать работодатель каждому работнику?",
        "Какой цвет униформы обязаны носить работники?",
        "Сколько дней дополнительного отпуска предоставляется за работу в конкретной должности, если такая должность не указана в документах?",
    ],
    "OUT-OF-DOMAIN": [
        "Какая погода будет завтра в Алматы?",
        "Как приготовить борщ?",
        "Как написать цикл for на Python?",
        "Какая команда выиграла последний чемпионат мира по футболу?",
        "Какое моторное масло подходит для бензинового двигателя?",
    ],
}



def main():
    model = load_model()
    collection = get_collection()

    print("Knowledge base:", collection.count(), "chunks")

    for category, queries in TEST_QUERIES.items():
        print(f"\n{'=' * 70}")
        print(category)
        print("=" * 70)

        for query in queries:
            results = search(
                query=query,
                k=3,
                model=model,
                collection=collection,
            )

            print(f"\nQuestion: {query}")

            if not results:
                print("No results")
                continue

            for result in results:
                print(
                    f"Distance: {result['distance']:.4f} | "
                    f"Source: {result['metadata']['source']} | "
                    f"Page: {result['metadata']['page']}"
                )
                print(f"Text: {result['text'][:350]}")

if __name__ == "__main__":
    main()
