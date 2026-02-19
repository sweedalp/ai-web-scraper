"""
Web Scraper Module
Handles fetching webpage content with robust error handling for unreliable sources.
Tests: Handling websites with varying formats, errors, and availability.
"""

import requests
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from typing import Dict, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class WebScraperError(Exception):
    """Base exception for web scraping errors"""
    pass


class WebScraper:
    """
    Fetches and extracts content from web pages with error resilience.
    Handles network failures, timeouts, and various HTTP errors gracefully.
    """
    
    def __init__(self, timeout: int = 10, max_retries: int = 3):
        """
        Initialize the web scraper.
        
        Args:
            timeout: Request timeout in seconds
            max_retries: Maximum number of retry attempts
        """
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.ConnectionError, requests.Timeout))
    )
    def fetch_url(self, url: str) -> Dict:
        """
        Fetch content from a URL with retry logic for network failures.
        
        Args:
            url: The URL to fetch
            
        Returns:
            Dictionary containing status, content, and metadata
            
        Raises:
            WebScraperError: If fetching fails after all retries
        """
        try:
            logger.info(f"Fetching URL: {url}")
            response = self.session.get(url, timeout=self.timeout, allow_redirects=True)
            
            # Handle different HTTP status codes
            if response.status_code == 200:
                logger.info(f"Successfully fetched {url}")
                return {
                    'success': True,
                    'status_code': response.status_code,
                    'content': response.text,
                    'url': response.url,
                    'encoding': response.encoding or 'utf-8',
                    'content_type': response.headers.get('content-type', 'unknown')
                }
            elif response.status_code == 404:
                logger.warning(f"Page not found: {url}")
                return {
                    'success': False,
                    'error': 'Page not found (404)',
                    'status_code': 404,
                    'url': url
                }
            elif response.status_code == 403:
                logger.warning(f"Access forbidden: {url}")
                return {
                    'success': False,
                    'error': 'Access forbidden (403)',
                    'status_code': 403,
                    'url': url
                }
            elif response.status_code >= 500:
                logger.error(f"Server error {response.status_code}: {url}")
                return {
                    'success': False,
                    'error': f'Server error ({response.status_code})',
                    'status_code': response.status_code,
                    'url': url
                }
            else:
                logger.warning(f"Unexpected status {response.status_code}: {url}")
                return {
                    'success': False,
                    'error': f'Unexpected status code ({response.status_code})',
                    'status_code': response.status_code,
                    'url': url
                }
                
        except requests.ConnectionError as e:
            logger.error(f"Connection error for {url}: {str(e)}")
            raise  # Will trigger retry
            
        except requests.Timeout as e:
            logger.error(f"Timeout error for {url}: {str(e)}")
            raise  # Will trigger retry
            
        except requests.RequestException as e:
            logger.error(f"Request exception for {url}: {str(e)}")
            return {
                'success': False,
                'error': f'Request failed: {str(e)}',
                'url': url
            }
            
        except Exception as e:
            logger.error(f"Unexpected error for {url}: {str(e)}")
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}',
                'url': url
            }
    
    def extract_content(self, html: str) -> Dict:
        """
        Extract meaningful content from HTML with format handling.
        
        Args:
            html: Raw HTML content
            
        Returns:
            Dictionary with extracted text, title, and metadata
        """
        try:
            soup = BeautifulSoup(html, 'lxml')
            
            # Remove script, style, and other non-content tags
            for element in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
                element.decompose()
            
            # Extract title
            title = soup.title.string.strip() if soup.title else "No title found"
            
            # Extract main content
            # Try to find main content areas first
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_='content') or soup.body
            
            if main_content:
                # Get all text, preserving paragraph structure
                paragraphs = []
                for p in main_content.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
                    text = p.get_text(strip=True)
                    if text and len(text) > 20:  # Filter out very short snippets
                        paragraphs.append(text)
                
                content = '\n\n'.join(paragraphs)
                
                # Fallback to all text if no paragraphs found
                if not content:
                    content = main_content.get_text(separator='\n', strip=True)
            else:
                content = soup.get_text(separator='\n', strip=True)
            
            # Extract metadata
            meta_description = soup.find('meta', attrs={'name': 'description'})
            description = meta_description['content'] if meta_description else None
            
            logger.info(f"Extracted content: {len(content)} characters")
            
            return {
                'success': True,
                'title': title,
                'content': content,
                'description': description,
                'word_count': len(content.split())
            }
            
        except Exception as e:
            logger.error(f"Content extraction error: {str(e)}")
            return {
                'success': False,
                'error': f'Content extraction failed: {str(e)}'
            }
    
    def scrape(self, url: str) -> Dict:
        """
        Complete scraping pipeline: fetch and extract content.
        
        Args:
            url: URL to scrape
            
        Returns:
            Dictionary with complete scraping results
        """
        # Fetch the URL
        fetch_result = self.fetch_url(url)
        
        if not fetch_result.get('success'):
            return fetch_result
        
        # Extract content
        content_result = self.extract_content(fetch_result['content'])
        
        # Combine results
        return {
            'success': content_result['success'],
            'url': fetch_result['url'],
            'status_code': fetch_result['status_code'],
            'title': content_result.get('title'),
            'content': content_result.get('content'),
            'description': content_result.get('description'),
            'word_count': content_result.get('word_count'),
            'encoding': fetch_result.get('encoding'),
            'error': content_result.get('error')
        }
