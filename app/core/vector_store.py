import chromadb
from langchain_chroma import Chroma
from app.core.llm import get_embeddings
from app.config import settings

def get_chroma_client() -> chromadb.HttpClient:
    return chromadb.HttpClient(
        host=settings.chroma_host,
        port=settings.chroma_port,
    )

def get_documents_store() -> Chroma:
    return Chroma(
        client=get_chroma_client(),
        collection_name=settings.collection_documents,
        embedding_function=get_embeddings(),
    )

def get_memory_store() -> Chroma:
    return Chroma(
        client=get_chroma_client(),
        collection_name=settings.collection_memory,
        embedding_function=get_embeddings(),
    )