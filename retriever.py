TOP_K = 8

def retrieve_relevant_chunks(question, collection, top_k=TOP_K):
    result = collection.query(query_texts=[question], n_results=top_k)

    documents = result["documents"][0]
    metadatas = result["metadatas"][0]
    distances = result["distances"][0]

    chunks = []
    for doc, meta, dist in zip(documents, metadatas, distances):
        chunks.append({
            "text": doc,
            "source": meta.get("source", "unknown"),
            "score": dist
        })

    return chunks
