from backend.vector_store import get_vector_store


def retrieve_chunks(question, k=3):

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query=question,
        k=k
    )

    retrieved_chunks = []

    for doc in results:

        retrieved_chunks.append({
            "content": doc.page_content,
            "page": doc.metadata.get("page"),
            "source": doc.metadata.get("source")
        })

    return retrieved_chunks