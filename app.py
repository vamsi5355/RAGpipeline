from loader import load_all_documents
from chunker import build_corpus
from embeddings import create_chroma_collection
from retriever import retrieve_relevant_chunks
from prompt_builder import build_prompt
from llm import ask_llm

DOCS_FOLDER = "sample_docs"

def build_rag_pipeline():
    print(f"Loading documents from folder: {DOCS_FOLDER}")
    docs = load_all_documents(DOCS_FOLDER)

    if not docs:
        print("❌ No documents found in sample_docs/")
        return None

    print(f"Loaded {len(docs)} documents.")
    print("Chunking...")
    corpus = build_corpus(docs)
    print(f"Generated {len(corpus)} chunks.")

    print("Creating ChromaDB collection...")
    collection = create_chroma_collection(corpus)
    print("Collection ready.")
    return collection

def interactive_loop(collection):
    print("\nRAG assistant is ready! Type your question.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()
        if question.lower() in ("exit", "quit"):
            print("Bye!")
            break

        chunks = retrieve_relevant_chunks(question, collection)
        system_msg, user_msg = build_prompt(question, chunks)
        answer = ask_llm(system_msg, user_msg)

        print("\nAssistant:\n", answer, "\n")

if __name__ == "__main__":
    collection = build_rag_pipeline()
    if collection:
        interactive_loop(collection)
