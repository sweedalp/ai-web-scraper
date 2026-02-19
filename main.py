"""
AI Web Scraper & Summarizer - Main Entry Point

An enterprise-grade web scraping and summarization system that demonstrates:
1. Handling unreliable sources (varying formats, errors, availability)
2. Signal extraction (separating meaningful content from noise)
3. Error resilience (graceful degradation on failures)
4. LLM quality (accurate, concise, factually grounded summaries)
5. Production thinking (systems that work beyond happy-path scenarios)

Technologies:
- Web APIs for content retrieval
- Azure OpenAI for summarization
- Error handling frameworks
- Content validation libraries
"""

import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv
from typing import Dict, Optional
import logging

# Import custom modules
from web_scraper import WebScraper
from content_cleaner import ContentCleaner
from summarizer import create_summarizer_from_env, SummarizerError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('scraper.log')
    ]
)
logger = logging.getLogger(__name__)


class AIWebScraperAgent:
    """
    Main agent class that orchestrates the complete pipeline:
    1. Fetch webpage content via HTTP
    2. Clean and validate HTML/text
    3. Handle network and parsing failures
    4. Summarize with LLM using structured prompts
    5. Output structured, validated result
    """
    
    def __init__(self):
        """Initialize the AI Web Scraper Agent with all components."""
        logger.info("Initializing AI Web Scraper Agent...")
        
        # Load environment variables
        load_dotenv()
        
        # Initialize components
        try:
            self.scraper = WebScraper(timeout=10, max_retries=3)
            self.cleaner = ContentCleaner()
            self.summarizer = create_summarizer_from_env()
            logger.info("All components initialized successfully")
        except SummarizerError as e:
            logger.error(f"Failed to initialize summarizer: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize components: {str(e)}")
            raise
    
    def process_url(self, url: str, summary_style: str = "concise", 
                   structured: bool = False) -> Dict:
        """
        Complete processing pipeline for a single URL.
        
        Args:
            url: URL to scrape and summarize
            summary_style: Style of summary ('concise', 'detailed', 'bullet')
            structured: Whether to generate structured summary with multiple views
            
        Returns:
            Dictionary with complete results
        """
        logger.info(f"\n{'='*60}")
        logger.info(f"Processing URL: {url}")
        logger.info(f"{'='*60}")
        
        result = {
            'url': url,
            'timestamp': datetime.now().isoformat(),
            'success': False
        }
        
        # Step 1: Fetch webpage content
        logger.info("Step 1: Fetching webpage content...")
        scrape_result = self.scraper.scrape(url)
        
        if not scrape_result.get('success'):
            error_msg = scrape_result.get('error', 'Unknown scraping error')
            logger.error(f"Scraping failed: {error_msg}")
            result['error'] = f"Scraping failed: {error_msg}"
            result['stage_failed'] = 'scraping'
            return result
        
        result['scraping'] = {
            'status_code': scrape_result.get('status_code'),
            'title': scrape_result.get('title'),
            'word_count': scrape_result.get('word_count')
        }
        logger.info(f"✓ Scraping successful - {scrape_result.get('word_count')} words extracted")
        
        # Step 2: Clean and validate content
        logger.info("Step 2: Cleaning and validating content...")
        clean_result = self.cleaner.process(
            scrape_result['content'],
            validate=True,
            max_words=3000
        )
        
        if not clean_result.get('success'):
            error_msg = clean_result.get('error', 'Unknown cleaning error')
            logger.error(f"Content cleaning failed: {error_msg}")
            result['error'] = f"Content cleaning failed: {error_msg}"
            result['stage_failed'] = 'cleaning'
            return result
        
        result['cleaning'] = {
            'word_count': clean_result.get('word_count'),
            'char_count': clean_result.get('char_count')
        }
        logger.info(f"✓ Cleaning successful - {clean_result.get('word_count')} words after cleaning")
        
        cleaned_content = clean_result['content']
        title = scrape_result.get('title')
        
        # Step 3: Generate summary
        logger.info("Step 3: Generating summary with Azure OpenAI...")
        
        if structured:
            # Generate structured summary with multiple views
            summary_result = self.summarizer.generate_structured_summary(
                cleaned_content, 
                title
            )
        else:
            # Generate single summary
            summary_result = self.summarizer.summarize(
                cleaned_content,
                title,
                style=summary_style,
                max_tokens=500,
                temperature=0.3
            )
        
        if not summary_result.get('success'):
            error_msg = summary_result.get('error', 'Unknown summarization error')
            logger.error(f"Summarization failed: {error_msg}")
            result['error'] = f"Summarization failed: {error_msg}"
            result['stage_failed'] = 'summarization'
            # Still return partial results
            result['partial_success'] = True
            result['scraped_content'] = {
                'title': title,
                'word_count': clean_result.get('word_count')
            }
            return result
        
        result['summarization'] = {
            'tokens_used': summary_result.get('tokens_used'),
            'model': summary_result.get('model')
        }
        
        # Step 4: Compile final result
        logger.info("Step 4: Compiling final results...")
        result['success'] = True
        result['data'] = {
            'title': title,
            'url': scrape_result.get('url'),
            'original_word_count': scrape_result.get('word_count'),
            'cleaned_word_count': clean_result.get('word_count'),
        }
        
        if structured:
            result['data']['summaries'] = {
                'concise': summary_result.get('concise_summary'),
                'bullet_points': summary_result.get('bullet_summary'),
                'key_insights': summary_result.get('key_insights')
            }
        else:
            result['data']['summary'] = summary_result.get('summary')
            result['data']['summary_style'] = summary_style
        
        logger.info("✓ Processing completed successfully!")
        logger.info(f"{'='*60}\n")
        
        return result
    
    def process_multiple_urls(self, urls: list, summary_style: str = "concise") -> list:
        """
        Process multiple URLs with error isolation.
        
        Args:
            urls: List of URLs to process
            summary_style: Style of summary
            
        Returns:
            List of results for each URL
        """
        results = []
        
        logger.info(f"\nProcessing {len(urls)} URLs...")
        
        for i, url in enumerate(urls, 1):
            logger.info(f"\n[{i}/{len(urls)}] Processing: {url}")
            try:
                result = self.process_url(url, summary_style)
                results.append(result)
            except Exception as e:
                logger.error(f"Unexpected error processing {url}: {str(e)}")
                results.append({
                    'url': url,
                    'success': False,
                    'error': f'Unexpected error: {str(e)}',
                    'timestamp': datetime.now().isoformat()
                })
        
        # Summary statistics
        successful = sum(1 for r in results if r.get('success'))
        logger.info(f"\n{'='*60}")
        logger.info(f"Batch Processing Complete: {successful}/{len(urls)} successful")
        logger.info(f"{'='*60}\n")
        
        return results
    
    def save_results(self, results: Dict, output_file: str = "results.json"):
        """
        Save results to a JSON file.
        
        Args:
            results: Results dictionary or list
            output_file: Output file path
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            logger.info(f"Results saved to {output_file}")
        except Exception as e:
            logger.error(f"Failed to save results: {str(e)}")
    
    def print_summary(self, result: Dict):
        """
        Print a formatted summary of results to console.
        
        Args:
            result: Result dictionary
        """
        print("\n" + "="*60)
        print("AI WEB SCRAPER & SUMMARIZER - RESULTS")
        print("="*60)
        
        if not result.get('success'):
            print(f"\n❌ Processing Failed")
            print(f"URL: {result.get('url')}")
            print(f"Error: {result.get('error')}")
            print(f"Failed at: {result.get('stage_failed', 'unknown stage')}")
            return
        
        data = result.get('data', {})
        print(f"\n✅ Processing Successful")
        print(f"\nTitle: {data.get('title')}")
        print(f"URL: {data.get('url')}")
        print(f"Original Length: {data.get('original_word_count')} words")
        print(f"Cleaned Length: {data.get('cleaned_word_count')} words")
        
        if 'summaries' in data:
            print("\n" + "-"*60)
            print("CONCISE SUMMARY:")
            print("-"*60)
            print(data['summaries'].get('concise', 'N/A'))
            
            print("\n" + "-"*60)
            print("BULLET POINTS:")
            print("-"*60)
            print(data['summaries'].get('bullet_points', 'N/A'))
            
            print("\n" + "-"*60)
            print("KEY INSIGHTS:")
            print("-"*60)
            print(data['summaries'].get('key_insights', 'N/A'))
        else:
            print("\n" + "-"*60)
            print(f"SUMMARY ({data.get('summary_style', 'default').upper()}):")
            print("-"*60)
            print(data.get('summary', 'N/A'))
        
        print("\n" + "="*60 + "\n")


def main():
    """Main entry point for the application."""
    print("\n" + "="*60)
    print("AI WEB SCRAPER & SUMMARIZER")
    print("Enterprise Research Agent for Knowledge Management")
    print("="*60 + "\n")
    
    try:
        # Initialize the agent
        agent = AIWebScraperAgent()
        
        # Interactive mode
        print("Enter a URL to scrape and summarize (or 'quit' to exit)")
        print("You can also enter multiple URLs separated by commas")
        print("-"*60)
        
        while True:
            user_input = input("\nURL(s): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Check if multiple URLs
            urls = [url.strip() for url in user_input.split(',') if url.strip()]
            
            if len(urls) == 0:
                print("No valid URLs provided.")
                continue
            
            # Ask for summary style
            print("\nSummary style options:")
            print("1. Concise (3-5 sentences)")
            print("2. Detailed (2-3 paragraphs)")
            print("3. Bullet points")
            print("4. Structured (all of the above)")
            
            style_choice = input("Choose style (1-4, default: 1): ").strip() or "1"
            
            style_map = {
                '1': 'concise',
                '2': 'detailed',
                '3': 'bullet',
                '4': 'structured'
            }
            
            structured = style_choice == '4'
            summary_style = 'concise' if structured else style_map.get(style_choice, 'concise')
            
            # Process URLs
            if len(urls) == 1:
                result = agent.process_url(urls[0], summary_style, structured)
                agent.print_summary(result)
                
                # Ask if user wants to save
                save = input("\nSave results to file? (y/n): ").strip().lower()
                if save == 'y':
                    filename = input("Filename (default: results.json): ").strip() or "results.json"
                    agent.save_results(result, filename)
            else:
                results = agent.process_multiple_urls(urls, summary_style)
                
                # Print each result
                for result in results:
                    agent.print_summary(result)
                
                # Save all results
                filename = f"batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                agent.save_results(results, filename)
    
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        print(f"\n❌ Fatal error: {str(e)}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
