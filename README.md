AI PDF RAG Chatbot

An AI-powered application that allows users to upload PDF documents and ask questions based on their content.

Features

- Upload PDF files
- Extract text from PDFs
- Split text into smaller chunks
- Generate embeddings using Sentence Transformers
- Store and search document chunks using ChromaDB
- Answer questions using Llama 3.2 through Ollama
- Maintain chat history during the current app session
- Clear chat history

Tech Stack

- Python
- Flask
- PyPDF2
- Sentence Transformers
- LangChain Text Splitters
- ChromaDB
- Ollama (Llama 3.2)

Run Locally

1. Clone this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:
   "python -m venv venv"
4. Activate it:
   "venv\Scripts\activate"
5. Install dependencies:
   "pip install -r requirements.txt"
6. Install Ollama and download the model:
   "ollama pull llama3.2:3b"
7. Run the application:
   "python app.py"
8. Open "http://127.0.0.1:5000" in your browser.

Note

Ollama must be installed and running locally. This version is designed for local development. Cloud deployment requires a suitable hosted model or inference service.
## Demo Video

Project demo video is available for review.
## Demo Videos

- [Demo Video 1](https://drive.google.com/file/d/1xnKgFzIweSuMFuDSK-e4mj50AXnx4gCS/view?usp=sharing)
- [Demo Video 2](https://drive.google.com/file/d/1HjMHgy1plqQmyKQ3yMUPXHfBqEptyEKc/view?usp=sharing)

- ## Project Links

- **Source Code:** https://github.com/kamanalalithakirankumari15/AI_PDF_RAG-CHATBOT
- **Demo Videos:** See the Demo Videos section above.
- **Live Deployment:** Pending
## Project Architecture

The AI PDF RAG Chatbot works through the following steps:

1. **PDF Upload** – User uploads a PDF document.
2. **Text Extraction** – PyPDF2 extracts text from the PDF.
3. **Text Splitting** – LangChain splits the text into smaller chunks.
4. **Embeddings** – Sentence Transformers converts text into embeddings.
5. **Vector Storage** – ChromaDB stores document embeddings.
6. **Retrieval** – Relevant text is retrieved based on the user's question.
7. **AI Response** – Ollama Llama 3.2 generates the answer using the retrieved context.

## Project Workflow

- Start the Flask application.
- Upload a PDF document.
- Ask questions related to the uploaded PDF.
- The system searches for relevant information.
- Ollama generates an AI-based answer.
- The answer is displayed on the web page.
## Features

- PDF document upload
- Automatic text extraction
- Text chunking
- Semantic search
- AI-powered question answering
- Chat history
- Clear chat option
- Local AI model integration using Ollama
## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- PyPDF2
- LangChain
- Sentence Transformers
- ChromaDB
- Ollama (Llama 3.2)
## How to Run Locally

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies using:

   pip install -r requirements.txt

4. Install Ollama and download the Llama 3.2 model:

   ollama pull llama3.2:3b

5. Start the Flask application:

   python app.py

6. Open http://127.0.0.1:5000 in your browser.
