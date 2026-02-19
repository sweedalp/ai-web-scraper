"""
Content Cleaner and Validator Module
Handles signal extraction - separating meaningful content from noise and formatting artifacts.
Validates and cleans HTML/text content.
"""

import re
import bleach
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class ContentCleaner:
    """
    Cleans and validates web content, separating signal from noise.
    Removes formatting artifacts, ads, navigation elements, and other non-content.
    """
    
    def __init__(self):
        """Initialize the content cleaner with configuration."""
        # Common noise patterns to remove
        self.noise_patterns = [
            r'(?i)cookie.*?policy',
            r'(?i)terms.*?of.*?service',
            r'(?i)privacy.*?policy',
            r'(?i)subscribe.*?newsletter',
            r'(?i)all\s+rights\s+reserved',
            r'(?i)copyright\s+©',
            r'(?i)advertisement',
            r'(?i)sponsored\s+content',
            r'\[.*?\]',  # Remove text in square brackets (often navigation)
        ]
        
        # Common separators that indicate navigation/boilerplate
        self.separator_patterns = [
            r'[\|»›→]',  # Navigation separators
            r'—{2,}',     # Long dashes
        ]
    
    def clean_text(self, text: str) -> str:
        """
        Clean text content by removing noise and formatting artifacts.
        
        Args:
            text: Raw text content
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
        text = re.sub(r'[ \t]+', ' ', text)
        
        # Remove noise patterns
        for pattern in self.noise_patterns:
            text = re.sub(pattern, '', text, flags=re.IGNORECASE)
        
        # Remove lines with only navigation separators
        lines = text.split('\n')
        cleaned_lines = []
        for line in lines:
            # Skip lines that are mostly separators or very short
            if len(line.strip()) < 10:
                continue
            if any(re.search(pattern, line) for pattern in self.separator_patterns):
                if len(line.strip()) < 50:  # Skip short lines with separators
                    continue
            cleaned_lines.append(line)
        
        text = '\n'.join(cleaned_lines)
        
        # Remove URLs (optional, can be noisy)
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '', text)
        
        # Remove excessive punctuation
        text = re.sub(r'\.{3,}', '...', text)
        text = re.sub(r'!{2,}', '!', text)
        text = re.sub(r'\?{2,}', '?', text)
        
        # Clean up whitespace again
        text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
        text = text.strip()
        
        return text
    
    def clean_html(self, html: str) -> str:
        """
        Sanitize HTML content using bleach library.
        
        Args:
            html: Raw HTML content
            
        Returns:
            Cleaned HTML
        """
        try:
            # Allow only basic formatting tags
            allowed_tags = ['p', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 
                           'strong', 'em', 'ul', 'ol', 'li', 'blockquote']
            
            cleaned = bleach.clean(html, tags=allowed_tags, strip=True)
            return cleaned
        except Exception as e:
            logger.error(f"HTML cleaning error: {str(e)}")
            return html
    
    def validate_content(self, content: str, min_words: int = 50, max_words: int = 50000) -> Dict:
        """
        Validate content quality and length.
        
        Args:
            content: Content to validate
            min_words: Minimum word count
            max_words: Maximum word count
            
        Returns:
            Validation result dictionary
        """
        if not content or not content.strip():
            return {
                'valid': False,
                'error': 'Content is empty',
                'word_count': 0
            }
        
        # Count words
        word_count = len(content.split())
        
        if word_count < min_words:
            return {
                'valid': False,
                'error': f'Content too short ({word_count} words, minimum {min_words})',
                'word_count': word_count
            }
        
        if word_count > max_words:
            return {
                'valid': False,
                'error': f'Content too long ({word_count} words, maximum {max_words})',
                'word_count': word_count,
                'warning': 'Content will be truncated for summarization'
            }
        
        # Check for reasonable text-to-symbol ratio
        text_chars = sum(c.isalnum() or c.isspace() for c in content)
        if len(content) > 0 and text_chars / len(content) < 0.5:
            return {
                'valid': False,
                'error': 'Content contains too many non-text characters',
                'word_count': word_count
            }
        
        return {
            'valid': True,
            'word_count': word_count,
            'char_count': len(content)
        }
    
    def extract_key_sentences(self, content: str, num_sentences: int = 5) -> List[str]:
        """
        Extract key sentences from content based on length and position.
        Useful for getting a preview or for very long content.
        
        Args:
            content: Content to extract from
            num_sentences: Number of sentences to extract
            
        Returns:
            List of key sentences
        """
        # Split into sentences
        sentences = re.split(r'[.!?]+', content)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        
        if len(sentences) <= num_sentences:
            return sentences
        
        # Extract first few, some from middle, and last
        key_sentences = []
        key_sentences.append(sentences[0])  # First sentence
        
        # Sample from throughout the document
        step = len(sentences) // (num_sentences - 1)
        for i in range(1, num_sentences - 1):
            idx = min(i * step, len(sentences) - 1)
            key_sentences.append(sentences[idx])
        
        # Last sentence
        if len(sentences) > 1:
            key_sentences.append(sentences[-1])
        
        return key_sentences
    
    def truncate_content(self, content: str, max_words: int = 3000) -> str:
        """
        Truncate content to a maximum word count while preserving complete sentences.
        
        Args:
            content: Content to truncate
            max_words: Maximum word count
            
        Returns:
            Truncated content
        """
        words = content.split()
        if len(words) <= max_words:
            return content
        
        # Truncate to max words
        truncated = ' '.join(words[:max_words])
        
        # Try to end at a sentence boundary
        last_period = truncated.rfind('.')
        if last_period > len(truncated) * 0.8:  # Only if we're not cutting too much
            truncated = truncated[:last_period + 1]
        else:
            truncated += '...'
        
        logger.info(f"Content truncated from {len(words)} to ~{max_words} words")
        return truncated
    
    def process(self, content: str, validate: bool = True, max_words: int = 3000) -> Dict:
        """
        Complete content processing pipeline: clean, validate, and prepare content.
        
        Args:
            content: Raw content
            validate: Whether to validate content
            max_words: Maximum words for truncation
            
        Returns:
            Processed content dictionary
        """
        try:
            # Clean the content
            cleaned = self.clean_text(content)
            
            if not cleaned:
                return {
                    'success': False,
                    'error': 'No content after cleaning'
                }
            
            # Validate if requested
            if validate:
                validation = self.validate_content(cleaned)
                if not validation['valid']:
                    # If content is too long, truncate it instead of rejecting
                    if 'too long' in validation.get('error', '').lower():
                        cleaned = self.truncate_content(cleaned, max_words)
                        validation = self.validate_content(cleaned)
                    else:
                        return {
                            'success': False,
                            'error': validation['error'],
                            'word_count': validation['word_count']
                        }
            else:
                validation = {'word_count': len(cleaned.split())}
            
            # Truncate if still too long
            if validation['word_count'] > max_words:
                cleaned = self.truncate_content(cleaned, max_words)
            
            logger.info(f"Content processed successfully: {validation['word_count']} words")
            
            return {
                'success': True,
                'content': cleaned,
                'word_count': len(cleaned.split()),
                'char_count': len(cleaned)
            }
            
        except Exception as e:
            logger.error(f"Content processing error: {str(e)}")
            return {
                'success': False,
                'error': f'Processing failed: {str(e)}'
            }
