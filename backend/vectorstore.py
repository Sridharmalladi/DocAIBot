import chromadb
from chromadb.config import Settings
from typing import List, Dict, Optional
from pathlib import Path
from .embedder import DocumentEmbedder

class VectorStore:
    def __init__(self, persist_directory: str = ".chroma"):
        self.client = chromadb.Client(Settings(
            persist_directory=persist_directory,
            is_persistent=True
        ))
        self.collection = self.client.get_or_create_collection("documents")
        self.embedder = DocumentEmbedder()
    
    def add_document(self, content: str, metadata: Dict[str, str]) -> None:
        """Add a document to the vector store."""
        # Chunk the document
        chunks = self.embedder.chunk_text(content)
        
        # Generate embeddings and add to ChromaDB
        embeddings = self.embedder.embed_batch(chunks)
        
        # Add document chunks to collection
        self.collection.add(
            embeddings=embeddings.tolist(),
            documents=chunks,
            metadatas=[metadata] * len(chunks),
            ids=[f"{metadata['user_id']}_{metadata['filename']}_{i}" for i in range(len(chunks))]
        )
    
    def search(self, query: str, user_id: str, k: int = 5) -> List[Dict]:
        """Search for relevant document chunks."""
        query_embedding = self.embedder.embed_text(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=k,
            where={"user_id": user_id}
        )
        
        return [
            {
                "content": doc,
                "metadata": meta
            }
            for doc, meta in zip(results["documents"][0], results["metadatas"][0])
        ]