#!/usr/bin/env python3
import sys
import json
import re
from typing import List, Dict, Any
from envirotest_data import ENVIROTEST_DATA, KEYWORDS_MAP
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EfficientRAGService:
    def __init__(self):
        self.data = ENVIROTEST_DATA
        self.keywords_map = KEYWORDS_MAP
        
    def get_response(self, query: str) -> Dict[str, Any]:
        """Get a response for the given query using pre-loaded data"""
        try:
            logger.info(f"Processing query: {query}")
            
            # Find relevant services based on keywords
            relevant_services = self._find_relevant_services(query)
            
            if not relevant_services:
                return {
                    "message": "I don't have specific information about that topic. However, EnviroTest Construct offers comprehensive environmental testing services including air quality monitoring, soil and groundwater analysis, Phase I/II environmental site assessments, asbestos and mold testing, and green building compliance support. Please contact our experts for detailed information about your specific needs.",
                    "sources": []
                }
            
            # Generate response based on found services
            response = self._generate_contextual_response(query, relevant_services)
            
            # Create sources
            sources = []
            for service_key in relevant_services[:3]:  # Limit to top 3 sources
                service = self.data["services"][service_key]
                sources.append({
                    "title": service["title"],
                    "url": service["url"],
                    "content": service["content"][:200] + "..." if len(service["content"]) > 200 else service["content"]
                })
            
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
    
    def _find_relevant_services(self, query: str) -> List[str]:
        """Find relevant services based on query keywords"""
        query_lower = query.lower()
        relevant_services = []
        scores = {}
        
        # Check against keyword mapping
        for keyword, service_key in self.keywords_map.items():
            if keyword in query_lower:
                scores[service_key] = scores.get(service_key, 0) + len(keyword)
        
        # Also check against service content directly
        for service_key, service_data in self.data["services"].items():
            content_lower = service_data["content"].lower()
            title_lower = service_data["title"].lower()
            
            # Count word matches
            query_words = re.findall(r'\b\w{3,}\b', query_lower)
            for word in query_words:
                if word in content_lower:
                    scores[service_key] = scores.get(service_key, 0) + 1
                if word in title_lower:
                    scores[service_key] = scores.get(service_key, 0) + 2
        
        # Sort by relevance score
        sorted_services = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        relevant_services = [service for service, score in sorted_services if score > 0]
        
        logger.info(f"Found {len(relevant_services)} relevant services: {relevant_services}")
        return relevant_services
    
    def _generate_contextual_response(self, query: str, relevant_services: List[str]) -> str:
        """Generate a contextual response based on the query and relevant services"""
        query_lower = query.lower()
        
        # Check for specific question types
        if any(word in query_lower for word in ['what is', 'what are', 'define', 'explain']):
            if 'phase i' in query_lower or 'phase 1' in query_lower or 'esa' in query_lower:
                return self._get_service_content('phase_i_esa')
            elif any(word in query_lower for word in ['air quality', 'iaq', 'indoor air']):
                return self._get_service_content('air_quality')
            elif 'soil' in query_lower:
                return self._get_service_content('soil_testing')
            elif 'water' in query_lower:
                return self._get_service_content('water_testing')
            elif any(word in query_lower for word in ['asbestos', 'mold']):
                return self._get_service_content('asbestos_mold')
        
        # For procedure/process questions
        if any(word in query_lower for word in ['procedure', 'process', 'how', 'steps']):
            if 'soil' in query_lower:
                return """EnviroTest Construct's soil testing procedures include:

1. **Site Assessment**: Initial evaluation and sampling plan development
2. **Sample Collection**: Using professional soil sampling and analysis kits
3. **Laboratory Analysis**: Testing for contaminants using EPA-approved methods
4. **Ground Penetrating Radar (GPR)**: Subsurface investigation when needed
5. **Data Analysis**: Comprehensive evaluation of results
6. **Reporting**: Detailed reports with findings and recommendations

Our certified technicians follow strict chain-of-custody procedures and use advanced analytical equipment including GC-MS and ICP-MS for accurate contaminant identification."""
            
            elif any(word in query_lower for word in ['air quality', 'iaq']):
                return """EnviroTest Construct's air quality testing procedures include:

1. **Initial Assessment**: Site evaluation and testing plan development
2. **Equipment Setup**: Deployment of calibrated air quality monitors
3. **Sample Collection**: Air sampling for VOCs, particulates, and other contaminants
4. **HVAC Evaluation**: System performance and contamination assessment
5. **Laboratory Analysis**: Advanced testing using EPA-approved methods
6. **Data Analysis**: Comprehensive evaluation of air quality parameters
7. **Reporting**: Detailed findings with improvement recommendations

We use indoor air quality (IAQ) monitors and air quality monitoring stations (AQMS) for both real-time and comprehensive assessments."""
        
        # For capability/service questions
        if any(word in query_lower for word in ['services', 'capabilities', 'offer', 'provide']):
            primary_service = relevant_services[0] if relevant_services else 'air_quality'
            return self._get_service_content(primary_service)
        
        # Default response based on most relevant service
        if relevant_services:
            return self._get_service_content(relevant_services[0])
        
        return self._get_general_response()
    
    def _get_service_content(self, service_key: str) -> str:
        """Get the content for a specific service"""
        if service_key in self.data["services"]:
            return self.data["services"][service_key]["content"]
        return self._get_general_response()
    
    def _get_general_response(self) -> str:
        """Get a general response about EnviroTest Construct"""
        return """EnviroTest Construct is a leading environmental consulting firm specializing in:

• **Environmental Site Assessments**: Phase I and Phase II ESAs following ASTM standards
• **Air Quality Testing**: Indoor air quality (IAQ) assessments and monitoring
• **Soil and Groundwater Analysis**: Contamination detection and remediation support
• **Hazardous Materials Surveys**: Asbestos, mold, and lead testing
• **Advanced Analytics**: GC-MS and ICP-MS laboratory services
• **Green Building Support**: LEED and BREEAM certification assistance
• **Environmental Monitoring**: Meteorological sensors and continuous monitoring systems

Our NELAP-accredited laboratory uses EPA-approved methods and state-of-the-art equipment to provide accurate, reliable results with fast turnaround times. We serve technical professionals, environmental consultants, and regulatory agencies with comprehensive environmental testing and consulting services.

How can I assist you further with your environmental testing needs?"""

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No command provided"}))
        return
    
    command = sys.argv[1]
    rag_service = EfficientRAGService()
    
    try:
        if command == "initialize":
            # No initialization needed for pre-loaded data
            print(json.dumps({"status": "success", "message": "Efficient RAG system ready"}))
        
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