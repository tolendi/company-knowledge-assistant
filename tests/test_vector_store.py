from src.vector_store import get_collection


def test_create_collection(tmp_path):
    collection = get_collection(str(tmp_path))

    assert collection.name == "company_knowledge"
    assert collection.count() == 0


def test_store_chunk(tmp_path):
    collection = get_collection(str(tmp_path))

    collection.upsert(
        ids=["chunk_1"],
        documents=["Ежегодный оплачиваемый отпуск"],
        embeddings=[[1.0, 0.0, 0.0]],
        metadatas=[{"source": "test.pdf", "page": 1}],
    )

    result = collection.get(
        ids=["chunk_1"],
        include=["documents", "embeddings", "metadatas"],
    )

    assert collection.count() == 1
    assert result["ids"] == ["chunk_1"]
    assert result["documents"] == [
        "Ежегодный оплачиваемый отпуск"
    ]
    assert result["metadatas"][0]["source"] == "test.pdf"
    assert result["metadatas"][0]["page"] == 1
    assert result["embeddings"][0].tolist() == [1.0, 0.0, 0.0]


def test_upsert_no_duplicates(tmp_path):
    collection = get_collection(str(tmp_path))

    collection.upsert(
        ids=["chunk_1"],
        documents=["Исходный текст"],
        embeddings=[[1.0, 0.0, 0.0]],
    )

    collection.upsert(
        ids=["chunk_1"],
        documents=["Обновленный текст"],
        embeddings=[[0.0, 1.0, 0.0]],
    )

    result = collection.get(ids=["chunk_1"])

    assert collection.count() == 1
    assert result["documents"] == ["Обновленный текст"]