def build_prompt(question, chunks):
    context = ""
    for ch in chunks:
        context += f"[Source: {ch['source']}]\n{ch['text']}\n\n---\n\n"

    system_message = (
        "You are a RAG assistant. Use ONLY the provided context to answer. "
        "If the answer is not present, reply with 'I don't know based on the given documents.' "
        "Always cite sources."
    )

    user_message = f"Context:\n{context}\nQuestion: {question}\n\nAnswer:"
    return system_message, user_message
