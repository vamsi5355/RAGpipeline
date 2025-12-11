CHUNK_SIZE = 1000
CHUNK_OVERLAP = 250

def chunk_text(text: str, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks

def build_corpus(docs):
    corpus = []
    for doc in docs:
        pieces = chunk_text(doc["text"])
        for i, p in enumerate(pieces):
            corpus.append({
                "id": f"{doc['id']}_chunk_{i}",
                "source": doc["source"],
                "text": p
            })
    return corpus
