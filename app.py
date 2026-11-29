from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
import os
import ollama

from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

app = Flask(__name__)

chat_history = []

# Load embedding model
embedding_model = SentenceTransformer(
    'sentence-transformers/all-MiniLM-L6-v2'
)

# Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

# Create ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="chroma_db"
)

# Create collection
collection = chroma_client.get_or_create_collection(
    name="pdf_documents"
)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/')
def home():
    return render_template(
        'index.html',
        chat_history=chat_history
    )


@app.route('/upload', methods=['POST'])
def upload():

    print("UPLOAD REQUEST RECEIVED")

    if 'pdf_file' not in request.files:
        return "No file selected"

    file = request.files['pdf_file']

    if file.filename == '':
        return "Please select a PDF file"

    if file and file.filename.lower().endswith('.pdf'):

        filename = secure_filename(file.filename)

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'], filename
        )

        file.save(filepath)

        reader = PdfReader(filepath)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        print("PDF TEXT LENGTH:", len(text))

        if not text.strip():
            return "No readable text found in this PDF."

        # Split PDF text into chunks
        chunks = text_splitter.split_text(text)

        # Create embeddings
        embeddings = embedding_model.encode(chunks).tolist()

        
        

        collection.upsert(
            ids=[
                f"{filename}_chunk_{i}"
                for i in range(len(chunks))
            ],
            documents=chunks,
            embeddings=embeddings,
            metadatas=[
                {"filename": filename}
                for i in range(len(chunks))
            ]
        )

        print("PDF stored in ChromaDB successfully!")

        return render_template(
            'index.html',
            pdf_text=text
        )

    return "Please upload a valid PDF file"
    
@app.route('/clear', methods=['POST'])
def clear_chat():
    chat_history.clear()

    return render_template(
        'index.html',
        chat_history=chat_history
    )

@app.route('/ask', methods=['POST'])
def ask():

    question = request.form.get('question')

    if not question:
        return "Please enter a question"

    if collection.count() == 0:
        return "Please upload a PDF first."

    # Convert question into embedding
    question_embedding = embedding_model.encode(
        [question]
    ).tolist()

    # Search relevant PDF content
    results = collection.query(
        query_embeddings=question_embedding,
        n_results=min(3, collection.count())
    )

    # Get retrieved PDF text
    context = "\n".join(results['documents'][0])

    # Send PDF context to Llama AI
    response = ollama.chat(
        model='llama3.2:3b',
        messages=[
            {
                'role': 'system',
                'content': 'Answer using only the provided PDF context. If the answer is not present, say it is not available in the PDF.'
            },
            {
                'role': 'user',
                'content': f"PDF Context:\n{context}\n\nQuestion: {question}"
            }
        ]
    )

    answer = response['message']['content']

    chat_history.append({
        'question': question,
        'answer': answer
    })

    return render_template(
        'index.html',
        answer=answer,
        question=question,
        chat_history=chat_history

    )


if __name__ == '__main__':
    app.run(debug=True)