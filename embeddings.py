import chromadb
from chromadb.utils import embedding_functions
from chunker import CHUNK_SIZE
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL_NAME = "all-mpnet-base-v2"

def create_chroma_collection(corpus):
    chroma_client = chromadb.Client()

    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL_NAME
    )

    try:
        collection = chroma_client.create_collection(
            name="rag_docs",
            embedding_function=embedding_fn
        )
    except:
        collection = chroma_client.get_collection("rag_docs")

    ids = [c["id"] for c in corpus]
    docs = [c["text"] for c in corpus]
    metas = [{"source": c["source"]} for c in corpus]

    try:
        collection.add(ids=ids, documents=docs, metadatas=metas)
    except:
        pass

    return collection
