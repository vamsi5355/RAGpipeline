# RAGpipeline
# 📚 RAG Pipeline with Gemini + ChromaDB  
A fully modular Retrieval-Augmented Generation (RAG) system built using:

- **Google Gemini API (Free tier supported)**
- **ChromaDB Vector Store**
- **Sentence-Transformers Embeddings**
- **PDF/TXT document ingestion**
- **Python-based modular architecture**

This project demonstrates how to build an end-to-end RAG pipeline that loads documents, chunks them, embeds them, retrieves relevant text, and uses an LLM (Gemini) to answer questions with citations.

---

## 🚀 Features  
- Modular file structure (`app.py`, `loader.py`, `llm.py`, etc.)  
- Supports **PDF** and **TXT** documents  
- Automatic **chunking** with overlap for better retrieval  
- Uses **ChromaDB** for fast vector search  
- Uses **Gemini 2.5 Flash** for accurate contextual answers  
- “I don’t know” fallback when answer is not in documents  
- Source citation for each answer  
- Easy to extend and maintain  

---

# 📁 Project Structure  
RAGpipeline/
│-- app.py # Main entry point
│-- loader.py # Loads PDF/TXT files
│-- chunker.py # Document chunking
│-- embeddings.py # Embedding + Chroma collection
│-- retriever.py # Retrieves relevant chunks
│-- prompt_builder.py # Builds system & user prompts
│-- llm.py # Gemini LLM wrapper
│-- sample_docs/ # Put your PDFs/TXTs here
│-- .env # API keys
│-- README.md
│-- requirements.txt


---

## 🛠️ Installation & Setup  

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/RAGpipeline.git
cd RAGpipeline

python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

# installing packages choose any one
pip install -r requirements.txt
pip install google-generativeai chromadb sentence-transformers pdfplumber python-dotenv

GEMINI_API_KEY=your_api_key_here
# optional: GEMINI_MODEL=models/gemini-2.5-flash

python app.py

RAG assistant is ready! Type your question.
Type 'exit' to quit.

🧪 Evaluation

Create evaluation-report.md by running your evaluation script (if provided) or manually document:

15 sample questions

Retrieved chunks per question

Model answer

Manual assessment (citation accuracy, factuality)


---

## 4) Git commands to add & push to GitHub
Run these from your project root (after creating a GitHub repo and replacing the remote URL):

```bash
git init                    # if not already a git repo
git add .
git commit -m "Initial RAGpipeline project - modular RAG with Gemini + ChromaDB"
git branch -M main
git remote add origin https://github.com/<your-username>/RAGpipeline.git
git push -u origin main


🧠 How the RAG Pipeline Works
1. Document Loading

loader.py extracts text from PDFs and TXT files.

2. Chunking

chunker.py splits text into overlapping chunks for better retrieval.

3. Embedding

embeddings.py uses Sentence-Transformers (all-mpnet-base-v2) to convert chunks into vectors.

4. Vector Store

ChromaDB stores embeddings and supports similarity search.

5. Retrieval

retriever.py finds the top-K most relevant chunks to the user's question.

6. Prompt Construction

prompt_builder.py formats retrieved chunks into structured context.

7. Gemini Response

llm.py sends context + question to Gemini (models/gemini-2.5-flash) and returns an answer.