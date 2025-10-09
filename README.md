# 📘 Chat with PDFs — RAG-based Chatbot using LangChain & HuggingFace

This project allows users to **upload multiple PDFs and interact with their content using natural language**.  
It uses **LangChain**, **FAISS**, and **HuggingFace embeddings** to perform **Retrieval-Augmented Generation (RAG)** for accurate and context-aware responses.

---

## 🚀 Features
- 🧠 Extracts and splits text from PDF documents.
- 🔍 Creates a vector store (FAISS) for efficient retrieval.
- 💬 Answers user queries based on the uploaded documents.
- 🤗 Uses HuggingFace models for embeddings and LLM responses.
- 🌐 Built with an interactive **Streamlit** web interface.

---

## 🧰 Tech Stack
| Component | Description |
|------------|-------------|
| **Python** | Core programming language |
| **Streamlit** | Frontend interface for chatting |
| **LangChain** | Framework for managing LLM pipelines |
| **FAISS** | Vector database for similarity search |
| **HuggingFace Transformers** | Provides embeddings and language models |
| **PyPDF2** | Extracts text from PDF files |
| **dotenv** | Manages environment variables securely |

---

## 📂 Project Structure
chat-with-pdfs/
│
├── app.py # Main Streamlit application
├── requirements.txt # Dependencies
├── .env # Environment variables (API keys)
├── README.md # Project documentation
└── data/ # Folder for storing uploaded PDFs


python -m venv venv
source venv/bin/activate      # (Linux/Mac)
venv\Scripts\activate         # (Windows)
Install dependencies

pip install -r requirements.txt
Set up environment variables

Create a .env file in the project root.

Add your API keys:
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token

How It Works

1)PDF Upload: The user uploads one or more PDF files.
2)Text Extraction: Text is extracted and chunked into smaller sections.
3)Embedding Creation: Each chunk is embedded using HuggingFace embeddings.
4)Vector Store: FAISS indexes these embeddings for semantic search.
5)Query Answering: The system retrieves the most relevant chunks and uses an LLM to answer based on context.

Requirements

Python 3.10 or later
Streamlit
LangChain
HuggingFace Transformers
FAISS
PyPDF2
dotenv

Author

Jai Aadhavan
B.Tech CSE (AIML) | Dayananda Sagar University
📧 jaiaadhav07@gmail.com

🔗 GitHub: Hydrajai07
🔗 LinkedIn: JAI AADHAVAN
📝 License
This project is licensed under the MIT License — you are free to use, modify, and distribute it.
⭐ If you like this project, consider giving it a star on GitHub!
