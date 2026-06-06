from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ollama_base_url: str
    llm_model: str
    embed_model: str
    chroma_host: str
    chroma_port: int
    collection_documents: str
    collection_memory: str
    top_k: int
    chunk_size: int
    chunk_overlap: int

    class Config:
        env_file = ".env"

settings = Settings()