from langchain_core.documents import Document
from app.core.vector_store import get_documents_store
from app.config import settings

def retrieve(query: str) -> list[Document]:
    store = get_documents_store()
    return store.similarity_search(query, k=settings.top_k)