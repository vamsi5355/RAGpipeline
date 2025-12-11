# eval_generate.py
"""
Run a set of sample queries against the RAG pipeline and save results in evaluation-report.md.

Intended for the modular project layout:
- app.py (or the functions below imported directly)
- loader.py, chunker.py, embeddings.py, retriever.py, prompt_builder.py, llm.py
"""

import time
from datetime import datetime
from pathlib import Path

# Import functions from your modular code
# adjust imports if you named functions differently
from loader import load_all_documents
from chunker import build_corpus
from embeddings import create_chroma_collection
from retriever import retrieve_relevant_chunks
from prompt_builder import build_prompt
from llm import ask_llm

OUTPUT = "evaluation-report.md"
DOCS_FOLDER = "sample_docs"

# 15 sample Web3-focused questions (edit or replace with DBMS questions if you used DBMS docs)
SAMPLE_QUESTIONS = [
    "What is Web3?",
    "What is Remix IDE?",
    "What is Etherscan?",
    "What is MetaMask?",
    "How do you deploy a smart contract using Remix?",
    "What is a transaction hash?",
    "What is a contract address?",
    "What is a wallet?",
    "What is Sepolia test network?",
    "What is Injected Web3 in Remix?",
    "What steps are needed to verify a transaction on Etherscan?",
    "What is gas fee and what does it show on Etherscan?",
    "How can you connect Remix with MetaMask?",
    "What information does Etherscan show for a transaction?",
    "What are common issues when deploying a smart contract and how to debug them?"
]

def short_excerpt(text, length=400):
    return text.replace("\n", " ").strip()[:length] + ("..." if len(text) > length else "")

def write_header():
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write("# Evaluation Report\n\n")
        f.write(f"Generated: {datetime.utcnow().isoformat()}Z\n\n")
        f.write("This report contains sample queries, retrieved context excerpts, model answers, and manual analysis placeholders.\n\n")

def append_entry(q_idx, question, chunks, answer):
    with open(OUTPUT, "a", encoding="utf-8") as f:
        f.write("---\n\n")
        f.write(f"### Q{q_idx}: {question}\n\n")
        f.write("**Retrieved context (top chunks)**\n\n")
        for i, ch in enumerate(chunks, start=1):
            f.write(f"- **{i}. Source:** {ch.get('source','unknown')}  \n")
            excerpt = short_excerpt(ch.get("text",""), 400)
            f.write(f"  - Excerpt: {excerpt}\n")
            f.write(f"  - Score: {ch.get('score','n/a')}\n\n")
        f.write("**Model answer:**\n\n")
        f.write(answer.strip() + "\n\n")
        f.write("**Manual analysis:**\n\n")
        f.write("- Citation accuracy (Correct / Partial / Incorrect):\n")
        f.write("- Factuality (Correct / Partial / Hallucinated):\n")
        f.write("- Notes / improvements:\n\n")

def build_and_run():
    # 1. Load docs
    print("Loading docs...")
    docs = load_all_documents(DOCS_FOLDER)
    if not docs:
        print("No documents found in", DOCS_FOLDER)
        return

    # 2. Chunk
    corpus = build_corpus(docs)
    print(f"Created {len(corpus)} chunks.")

    # 3. Create or load Chroma collection (this will compute embeddings)
    collection = create_chroma_collection(corpus)
    print("Chroma collection ready.")

    # 4. Prepare report and run queries
    write_header()
    for idx, q in enumerate(SAMPLE_QUESTIONS, start=1):
        print(f"Running Q{idx}: {q}")
        chunks = retrieve_relevant_chunks(q, collection)
        system_msg, user_msg = build_prompt(q, chunks)
        try:
            answer = ask_llm(system_msg, user_msg)
        except Exception as e:
            answer = f"LLM error: {e}"
        append_entry(idx, q, chunks, answer)
        # small pause to avoid throttling; Gemini is generous but safe to sleep
        time.sleep(1)

    print("Evaluation saved to", OUTPUT)

if __name__ == "__main__":
    build_and_run()
