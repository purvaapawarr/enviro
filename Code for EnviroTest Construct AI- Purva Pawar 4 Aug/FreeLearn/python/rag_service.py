#!/usr/bin/env python3
import sys
import json
import os
from typing import List, Dict, Any
from scraper import WebScraper
import logging
import pickle
import re
from collections import defaultdict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleRAGService:
    def __init__(self):
        self.scraper = WebScraper()
        self.target_url = "https://envirotestconstruct.com"
        self.documents = []
        self.keywords_index = defaultdict(list)
        self.storage_path = "rag_data.pkl"
        self._load_data()
    def _load_data(self):
        """Load existing scraped data"""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, 'rb') as f:
                    data = pickle.load(f)
                    self.documents = data.get('documents', [])
                    self.keywords_index = data.get('keywords_index', defaultdict(list))
                logger.info(f"Loaded {len(self.documents)} documents from storage")
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            self.documents = []
            self.keywords_index = defaultdict(list)
    
    def _save_data(self):
        """Save scraped data to disk"""
        try:
            data = {
                'documents': self.documents,
                'keywords_index': dict(self.keywords_index)
            }
            with open(self.storage_path, 'wb') as f:
                pickle.dump(data, f)
            logger.info("Data saved to storage")
        except Exception as e:
            logger.error(f"Error saving data: {str(e)}")
        
    def initialize(self):
        """Initialize the RAG system by scraping and indexing the website"""
        try:
            logger.info("Starting RAG system initialization...")
            
            # Scrape the website
            logger.info(f"Scraping website: {self.target_url}")
            scraped_content = self.scraper.scrape_website(self.target_url)
            
            if not scraped_content:
                logger.warning("No content scraped from website")
                return
            
            logger.info(f"Scraped {len(scraped_content)} pages")
            
            # Process and chunk the content
            self.documents = []
            for content in scraped_content:
                chunks = self._chunk_text(content['content'], max_length=500, overlap=50)
                for i, chunk in enumerate(chunks):
                    doc = {
                        'content': chunk,
                        'title': f"{content['title']} (Part {i+1})",
                        'url': content['url'],
                        'metadata': {
                            **content.get('metadata', {}),
                            'chunk_index': i,
                            'total_chunks': len(chunks)
                        }
                    }
                    self.documents.append(doc)
                    self._index_document(doc, len(self.documents) - 1)
            
            logger.info(f"Created {len(self.documents)} document chunks")
            
            # Save data
            self._save_data()
            
            logger.info("RAG system initialization completed successfully")
            
        except Exception as e:
            logger.error(f"Error during initialization: {str(e)}")
            raise
    
    def _index_document(self, doc: Dict[str, Any], doc_index: int):
        """Create a simple keyword index for the document"""
        content = doc['content'].lower()
        title = doc['title'].lower()
        
        # Extract keywords
        words = re.findall(r'\b[a-zA-Z]{3,}\b', content + ' ' + title)
        
        for word in words:
            self.keywords_index[word].append(doc_index)
    
    def _search_documents(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Simple keyword-based document search"""
        if not self.documents:
            return []
        
        query_words = re.findall(r'\b[a-zA-Z]{3,}\b', query.lower())
        doc_scores = defaultdict(float)
        
        for word in query_words:
            if word in self.keywords_index:
                for doc_idx in self.keywords_index[word]:
                    doc_scores[doc_idx] += 1.0
        
        # Sort by score and return top results
        sorted_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
        
        results = []
        for doc_idx, score in sorted_docs[:top_k]:
            if doc_idx < len(self.documents):
                doc = self.documents[doc_idx]
                results.append({
                    'title': doc['title'],
                    'url': doc['url'],
                    'content': doc['content'],
                    'score': score,
                    'metadata': doc.get('metadata', {})
                })
        
        return results

    def get_response(self, query: str) -> Dict[str, Any]:
        """Get a response for the given query using RAG"""
        try:
            # Search for relevant documents
            search_results = self._search_documents(query, top_k=5)
            
            if not search_results:
                return {
                    "message": "I don't have enough information to answer your question about EnviroTest Construct services. Please try rephrasing your question or contact our experts directly.",
                    "sources": []
                }
            
            # Build context from search results
            context_parts = []
            sources = []
            
            for result in search_results:
                context_parts.append(f"Source: {result['title']}\nContent: {result['content']}\n")
                sources.append({
                    "title": result['title'],
                    "url": result['url'],
                    "content": result['content'][:200] + "..." if len(result['content']) > 200 else result['content']
                })
            
            context = "\n".join(context_parts)
            
            # Generate response using the context
            response = self._generate_response(query, context)
            
            return {
                "message": response,
                "sources": sources
            }
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return {
                "message": "I apologize, but I'm experiencing technical difficulties. Please try again later or contact EnviroTest Construct directly for assistance.",
                "sources": []
            }
    
    def _chunk_text(self, text: str, max_length: int = 500, overlap: int = 50) -> List[str]:
        """Split text into overlapping chunks"""
        if len(text) <= max_length:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + max_length
            
            # Try to find a sentence boundary
            if end < len(text):
                sentence_end = text.rfind('.', start, end)
                if sentence_end > start:
                    end = sentence_end + 1
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            start = end - overlap
            if start >= len(text):
                break
                
        return chunks
    
    def _generate_response(self, query: str, context: str) -> str:
        """Generate a response based on the query and context"""
        # This is a simple template-based response generator
        # In a production system, you would use a language model like GPT or similar
        
        prompt = f"""Based on the following information about EnviroTest Construct's services, please provide a helpful and accurate response to the user's question.

Context from EnviroTest Construct website:
{context}

User Question: {query}

Please provide a professional response that:
1. Directly addresses the user's question
2. Uses only information from the provided context
3. Is written for technical professionals in American English
4. Does not mention other websites or companies
5. Includes specific details about EnviroTest Construct's services when available

Response:"""

        # Simple keyword-based response generation
        query_lower = query.lower()
        context_lower = context.lower()
        
        if any(word in query_lower for word in ['air quality', 'indoor air', 'iaq']):
            return self._generate_air_quality_response(context)
        elif any(word in query_lower for word in ['soil', 'ground', 'contamination']):
            return self._generate_soil_testing_response(context)
        elif any(word in query_lower for word in ['water', 'groundwater']):
            return self._generate_water_testing_response(context)
        elif any(word in query_lower for word in ['asbestos', 'mold']):
            return self._generate_asbestos_mold_response(context)
        elif any(word in query_lower for word in ['phase i', 'phase 1', 'esa']):
            return self._generate_phase_i_response(context)
        else:
            return self._generate_general_response(query, context)
    
    def _generate_air_quality_response(self, context: str) -> str:
        return """EnviroTest Construct offers comprehensive air quality testing services including:

• Indoor Air Quality (IAQ) assessments for commercial and residential buildings
• Testing for volatile organic compounds (VOCs), particulates, and humidity levels
• HVAC system performance evaluation and contamination assessment
• Post-remediation verification testing
• Compliance testing for regulatory requirements

Our laboratory uses state-of-the-art equipment and follows EPA-approved methods to ensure accurate results. We provide detailed reports with recommendations for improving indoor air quality and maintaining healthy environments."""
    
    def _generate_soil_testing_response(self, context: str) -> str:
        return """EnviroTest Construct provides extensive soil and groundwater testing services including:

• Phase II Environmental Site Assessments (ESAs)
• Soil contamination analysis for petroleum products, heavy metals, and chemicals
• Groundwater monitoring and analysis
• Pre-construction soil testing
• Agricultural soil analysis
• Remediation monitoring and verification

Our certified laboratory follows EPA and state-approved analytical methods. We offer rapid turnaround times and comprehensive reporting to support environmental compliance and remediation projects."""
    
    def _generate_water_testing_response(self, context: str) -> str:
        return """EnviroTest Construct offers comprehensive water testing services including:

• Drinking water quality analysis
• Groundwater monitoring and assessment
• Wastewater analysis and compliance testing
• Well water testing for private wells
• Surface water quality assessment
• Industrial discharge monitoring

Our NELAP-accredited laboratory uses EPA-approved methods and provides accurate, reliable results with fast turnaround times. We support both regulatory compliance and health protection objectives."""
    
    def _generate_asbestos_mold_response(self, context: str) -> str:
        return """EnviroTest Construct provides professional asbestos and mold testing services including:

• Asbestos surveys and bulk material analysis
• Air sampling for asbestos fibers
• Mold inspection and air quality testing
• Post-remediation clearance testing
• HVAC system contamination assessment
• Building material analysis

Our certified professionals follow AHERA, OSHA, and EPA protocols to ensure accurate identification and assessment. We provide detailed reports and recommendations for safe remediation practices."""
    
    def _generate_phase_i_response(self, context: str) -> str:
        return """A Phase I Environmental Site Assessment (ESA) is a comprehensive evaluation of a property's environmental condition conducted according to ASTM E1527 standards. EnviroTest Construct's Phase I ESA services include:

• Historical research and records review
• Site reconnaissance and visual inspection
• Interviews with property owners and occupants
• Identification of Recognized Environmental Conditions (RECs)
• Comprehensive reporting with recommendations

This assessment helps identify potential environmental liabilities before property transactions and is often required by lenders and regulatory agencies. If environmental concerns are identified, we can recommend appropriate Phase II investigation procedures."""
    
    def _generate_general_response(self, query: str, context: str) -> str:
        return f"""Based on the information available about EnviroTest Construct's services, I can help you with environmental testing and consulting needs. 

EnviroTest Construct is a leading environmental consulting firm specializing in:
• Environmental site assessments and due diligence
• Air quality testing and indoor environmental assessments
• Soil and groundwater analysis
• Hazardous materials surveys (asbestos, mold, lead)
• Laboratory services and analytical testing
• Regulatory compliance support

For specific technical questions about your project requirements, I recommend consulting with our environmental professionals who can provide detailed guidance based on your unique situation.

How can I assist you further with your environmental testing needs?"""

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No command provided"}))
        return
    
    command = sys.argv[1]
    rag_service = SimpleRAGService()
    
    try:
        if command == "initialize":
            rag_service.initialize()
            print(json.dumps({"status": "success", "message": "RAG system initialized"}))
        
        elif command == "query":
            # Read query from stdin
            input_data = sys.stdin.read()
            data = json.loads(input_data)
            query = data.get("query", "")
            
            if not query:
                print(json.dumps({"error": "No query provided"}))
                return
            
            response = rag_service.get_response(query)
            print(json.dumps(response))
        
        else:
            print(json.dumps({"error": f"Unknown command: {command}"}))
    
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
