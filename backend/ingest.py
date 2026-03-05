import os

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from config import DOCS_PATH, VECTOR_DB_PATH, EMBEDDING_MODEL

documents = []

for file in os.listdir(DOCS_PATH):

    path = os.path.join(DOCS_PATH, file)

    if file.endswith(".pdf"):
        loader = PyPDFLoader(path)

    elif file.endswith(".txt"):
        loader = TextLoader(path)

    else:
        continue

    documents.extend(loader.load())

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1200,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

vector_db = FAISS.from_documents(chunks, embeddings)

vector_db.save_local(VECTOR_DB_PATH)

print("Knowledge base indexed successfully.")