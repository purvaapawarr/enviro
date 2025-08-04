#!/usr/bin/env python3
import sys
import json
import numpy as np
import faiss
import pickle
import os
from typing import List, Dict, Any
from embeddings import EmbeddingService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VectorStore:
    def __init__(self, index_path: str = "vector_store.faiss", metadata_path: str = "vector_metadata.pkl"):
        self.index_path = index_path
        self.metadata_path = metadata_path
        self.embedding_service = EmbeddingService()
        self.index = None
        self.metadata = []
        self.dimension = 384  # Default dimension for sentence-transformers
        
        # Try to load existing index
        self._load_index()
    
    def _load_index(self):
        """Load existing FAISS index and metadata"""
        try:
            if os.path.exists(self.index_path) and os.path.exists(self.metadata_path):
                self.index = faiss.read_index(self.index_path)
                with open(self.metadata_path, 'rb') as f:
                    self.metadata = pickle.load(f)
                logger.info(f"Loaded existing index with {len(self.metadata)} documents")
            else:
                self._create_new_index()
        except Exception as e:
            logger.error(f"Error loading index: {str(e)}")
            self._create_new_index()
    
    def _create_new_index(self):
        """Create a new FAISS index"""
        self.index = faiss.IndexFlatIP(self.dimension)  # Inner product (cosine similarity)
        self.metadata = []
        logger.info("Created new FAISS index")
    
    def _save_index(self):
        """Save FAISS index and metadata to disk"""
        try:
            faiss.write_index(self.index, self.index_path)
            with open(self.metadata_path, 'wb') as f:
                pickle.dump(self.metadata, f)
            logger.info("Saved index to disk")
        except Exception as e:
            logger.error(f"Error saving index: {str(e)}")
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """Add documents to the vector store"""
        try:
            logger.info(f"Adding {len(documents)} documents to vector store")
            
            # Extract text content for embedding
            texts = [doc['content'] for doc in documents]
            
            # Generate embeddings
            embeddings = self.embedding_service.get_embeddings(texts)
            
            # Normalize embeddings for cosine similarity
            embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
            
            # Add to FAISS index
            self.index.add(embeddings.astype(np.float32))
            
            # Store metadata
            for doc in documents:
                self.metadata.append({
                    'title': doc.get('title', ''),
                    'url': doc.get('url', ''),
                    'content': doc.get('content', ''),
                    'metadata': doc.get('metadata', {})
                })
            
            # Save to disk
            self._save_index()
            
            logger.info(f"Successfully added {len(documents)} documents")
            
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def search_similar(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            if len(self.metadata) == 0:
                logger.warning("No documents in vector store")
                return []
            
            # Get query embedding
            query_embedding = self.embedding_service.get_embeddings([query])
            
            # Normalize for cosine similarity
            query_embedding = query_embedding / np.linalg.norm(query_embedding, axis=1, keepdims=True)
            
            # Search
            scores, indices = self.index.search(query_embedding.astype(np.float32), top_k)
            
            results = []
            for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
                if idx < len(self.metadata):
                    result = {
                        'title': self.metadata[idx]['title'],
                        'url': self.metadata[idx]['url'],
                        'content': self.metadata[idx]['content'],
                        'score': float(score),
                        'metadata': self.metadata[idx]['metadata']
                    }
                    results.append(result)
            
            logger.info(f"Found {len(results)} similar documents")
            return results
            
        except Exception as e:
            logger.error(f"Error searching documents: {str(e)}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the vector store"""
        return {
            'total_documents': len(self.metadata),
            'dimension': self.dimension,
            'index_size': self.index.ntotal if self.index else 0
        }

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No command provided"}))
        return
    
    command = sys.argv[1]
    vector_store = VectorStore()
    
    try:
        if command == "search":
            # Read search query from stdin
            input_data = sys.stdin.read()
            data = json.loads(input_data)
            query = data.get("query", "")
            top_k = data.get("topK", 5)
            
            if not query:
                print(json.dumps({"error": "No query provided"}))
                return
            
            results = vector_store.search_similar(query, top_k)
            print(json.dumps(results))
        
        elif command == "add":
            # Read documents from stdin
            input_data = sys.stdin.read()
            data = json.loads(input_data)
            documents = data.get("documents", [])
            
            if not documents:
                print(json.dumps({"error": "No documents provided"}))
                return
            
            vector_store.add_documents(documents)
            print(json.dumps({"status": "success", "added": len(documents)}))
        
        elif command == "stats":
            stats = vector_store.get_stats()
            print(json.dumps(stats))
        
        else:
            print(json.dumps({"error": f"Unknown command: {command}"}))
    
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
