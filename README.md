# AI PDF RAG Chatbot

An AI-powered application that allows users to upload PDF documents and ask questions based on their content.

## Features
- Upload PDF files
- Extract text from PDFs
- Split text into smaller chunks
- Generate embeddings using Sentence Transformers
- Store and search document chunks using ChromaDB
- Answer questions using Llama 3.2 through Ollama
- Maintain chat history during the current app session
- Clear chat history

## Technologies Used
- Python
- Flask
- HTML, CSS, JavaScript
- PyPDF2
- Sentence Transformers
- LangChain Text Splitters
- ChromaDB
- Ollama (Llama 3.2)

## Project Architecture
PDF Upload → Text Extraction → Text Splitting → Embeddings → ChromaDB → Retrieval → AI Response

## How to Run Locally
1. Clone this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:
   `python -m venv venv`
4. Activate it:
   `venv\Scripts\activate`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Install Ollama and download the model:
   `ollama pull llama3.2:3b`
7. Run the application:
   `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

## Important Note
Ollama must be installed and running locally. This version is designed for local development. Cloud deployment requires a suitable hosted model or inference service.

## Demo Videos
- [Demo Video 1](https://drive.google.com/file/d/1xnKgFzIweSuMFuDSK-e4mj50AXnx4gCS/view?usp=sharing)
- [Demo Video 2](https://drive.google.com/file/d/1HjMHgy1plqQmyKQ3yMUPXHfBqEptyEKc/view?usp=sharing)

## Project Links
- **Source Code:** https://github.com/kamanalalithakirankumari15/AI_PDF_RAG-CHATBOT
- **Live Deployment:** Pending