from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv("backend/.env")


def store_chunks(chunks, source_name):

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    vector_store = Chroma(
        collection_name="pdf_documents",
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )

    documents = []

    for chunk in chunks:

        doc = Document(
            page_content=chunk["content"],
            metadata={
                "page": chunk["page"],
                "source": source_name
            }
        )

        documents.append(doc)

    vector_store.add_documents(documents=documents)

    return len(documents)

def get_vector_store():

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    vector_store = Chroma(
        collection_name="pdf_documents",
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )

    return vector_store