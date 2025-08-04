#!/usr/bin/env python3
import numpy as np
from sentence_transformers import SentenceTransformer
import logging
from typing import List

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize the embedding service with a pre-trained model"""
        try:
            logger.info(f"Loading embedding model: {model_name}")
            self.model = SentenceTransformer(model_name)
            self.dimension = self.model.get_sentence_embedding_dimension()
            logger.info(f"Model loaded successfully. Embedding dimension: {self.dimension}")
        except Exception as e:
            logger.error(f"Error loading embedding model: {str(e)}")
            raise
    
    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for a list of texts"""
        try:
            if not texts:
                return np.array([])
            
            logger.info(f"Generating embeddings for {len(texts)} texts")
            
            # Generate embeddings
            embeddings = self.model.encode(texts, show_progress_bar=False)
            
            logger.info(f"Generated embeddings with shape: {embeddings.shape}")
            return embeddings
            
        except Exception as e:
            logger.error(f"Error generating embeddings: {str(e)}")
            raise
    
    def get_single_embedding(self, text: str) -> np.ndarray:
        """Generate embedding for a single text"""
        return self.get_embeddings([text])[0]
    
    def compute_similarity(self, text1: str, text2: str) -> float:
        """Compute cosine similarity between two texts"""
        try:
            embeddings = self.get_embeddings([text1, text2])
            
            # Normalize embeddings
            embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
            
            # Compute cosine similarity
            similarity = np.dot(embeddings[0], embeddings[1])
            
            return float(similarity)
            
        except Exception as e:
            logger.error(f"Error computing similarity: {str(e)}")
            return 0.0

def main():
    # Test the embedding service
    embedding_service = EmbeddingService()
    
    test_texts = [
        "Environmental testing services for air quality",
        "Soil contamination analysis and assessment",
        "Water quality testing and monitoring"
    ]
    
    try:
        embeddings = embedding_service.get_embeddings(test_texts)
        print(f"Generated embeddings with shape: {embeddings.shape}")
        
        # Test similarity
        similarity = embedding_service.compute_similarity(test_texts[0], test_texts[1])
        print(f"Similarity between first two texts: {similarity}")
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")

if __name__ == "__main__":
    main()
