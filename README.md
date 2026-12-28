# Document Intelligence Assistant 📄

A simple RAG-based application that allows users to upload PDF documents and ask questions about their content.

The application retrieves relevant information from the PDF and uses an LLM to generate answers.


<img width="1917" height="935" alt="image" src="https://github.com/user-attachments/assets/4e56c690-f440-4c91-80c5-501479a3959a" />


## Features

- Upload PDF documents.
- Extract text from PDFs.
- Split text into smaller chunks.
- Generate embeddings.
- Store and search vectors using ChromaDB.
- Generate answers using Groq API.
- Simple Streamlit interface.

## Technologies Used

- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- ChromaDB
- Groq API

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/document-intelligence-assistant.git
cd document-intelligence-assistant
```

**2. Create virtual environment**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Create a `.env` file**

```env
GROQ_API_KEY=your_api_key
```

**5. Run the application**

```bash
streamlit run app.py
```

## How It Works

1. Upload a PDF.
2. Extract and split the text into chunks.
3. Generate embeddings and store them in ChromaDB.
4. Ask a question.
5. Retrieve relevant information.
6. Generate an answer using Groq LLM.

## Author

**Rahul R**

GitHub: https://github.com/RahulRavi024
