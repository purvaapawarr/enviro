#!/usr/bin/env python3
import sys
import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import logging
from typing import List, Dict, Set

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WebScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.visited_urls: Set[str] = set()
        self.max_pages = 50  # Limit to avoid overwhelming the server
        self.delay = 1  # Delay between requests in seconds
    
    def scrape_website(self, base_url: str) -> List[Dict]:
        """Scrape content from the website starting from the base URL"""
        try:
            logger.info(f"Starting to scrape website: {base_url}")
            scraped_content = []
            urls_to_visit = [base_url]
            
            while urls_to_visit and len(scraped_content) < self.max_pages:
                url = urls_to_visit.pop(0)
                
                if url in self.visited_urls:
                    continue
                
                try:
                    logger.info(f"Scraping page: {url}")
                    content = self._scrape_page(url)
                    
                    if content:
                        scraped_content.append(content)
                        
                        # Extract additional URLs from this page
                        new_urls = self._extract_links(content['html'], base_url)
                        for new_url in new_urls:
                            if new_url not in self.visited_urls and new_url not in urls_to_visit:
                                urls_to_visit.append(new_url)
                    
                    self.visited_urls.add(url)
                    time.sleep(self.delay)  # Be respectful to the server
                    
                except Exception as e:
                    logger.error(f"Error scraping {url}: {str(e)}")
                    continue
            
            logger.info(f"Scraping completed. Collected {len(scraped_content)} pages")
            return scraped_content
            
        except Exception as e:
            logger.error(f"Error during website scraping: {str(e)}")
            return []
    
    def _scrape_page(self, url: str) -> Dict:
        """Scrape content from a single page"""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "header", "footer"]):
                script.decompose()
            
            # Extract title
            title = soup.find('title')
            title_text = title.get_text().strip() if title else urlparse(url).path
            
            # Extract main content
            content_selectors = [
                'main', '.main-content', '#main-content', '.content', 
                '#content', 'article', '.article', '.post-content'
            ]
            
            content_element = None
            for selector in content_selectors:
                content_element = soup.select_one(selector)
                if content_element:
                    break
            
            if not content_element:
                content_element = soup.find('body')
            
            if not content_element:
                return None
            
            # Extract text content
            text_content = content_element.get_text()
            
            # Clean up the text
            lines = (line.strip() for line in text_content.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            clean_text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Skip pages with very little content
            if len(clean_text.strip()) < 100:
                return None
            
            return {
                'url': url,
                'title': title_text,
                'content': clean_text,
                'html': str(soup),
                'metadata': {
                    'scraped_at': time.time(),
                    'content_length': len(clean_text)
                }
            }
            
        except Exception as e:
            logger.error(f"Error scraping page {url}: {str(e)}")
            return None
    
    def _extract_links(self, html: str, base_url: str) -> List[str]:
        """Extract internal links from HTML content"""
        try:
            soup = BeautifulSoup(html, 'html.parser')
            links = []
            base_domain = urlparse(base_url).netloc
            
            for link in soup.find_all('a', href=True):
                href = link['href']
                full_url = urljoin(base_url, href)
                parsed_url = urlparse(full_url)
                
                # Only include links from the same domain
                if parsed_url.netloc == base_domain:
                    # Skip certain file types and fragments
                    if not any(full_url.lower().endswith(ext) for ext in ['.pdf', '.jpg', '.png', '.gif', '.zip']):
                        if '#' not in full_url or full_url.find('#') == len(full_url) - 1:
                            links.append(full_url)
            
            return list(set(links))  # Remove duplicates
            
        except Exception as e:
            logger.error(f"Error extracting links: {str(e)}")
            return []

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No URL provided"}))
        return
    
    url = sys.argv[1]
    scraper = WebScraper()
    
    try:
        content = scraper.scrape_website(url)
        # Remove HTML content before returning to save space
        for item in content:
            if 'html' in item:
                del item['html']
        
        print(json.dumps(content, indent=2))
    
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
