"""
Example Usage Script for AI Web Scraper & Summarizer

This script demonstrates various ways to use the web scraper agent.
"""

from main import AIWebScraperAgent
import sys

def example_1_single_url():
    """Example 1: Process a single URL with concise summary"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Single URL with Concise Summary")
    print("="*60)
    
    agent = AIWebScraperAgent()
    
    # Process a URL
    url = "https://en.wikipedia.org/wiki/Artificial_intelligence"
    result = agent.process_url(url, summary_style="concise")
    
    # Print results
    agent.print_summary(result)
    
    # Save to file
    agent.save_results(result, "example1_result.json")


def example_2_structured_summary():
    """Example 2: Generate structured summary with multiple views"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Structured Summary (Multiple Views)")
    print("="*60)
    
    agent = AIWebScraperAgent()
    
    url = "https://en.wikipedia.org/wiki/Machine_learning"
    result = agent.process_url(url, structured=True)
    
    agent.print_summary(result)
    agent.save_results(result, "example2_result.json")


def example_3_multiple_urls():
    """Example 3: Process multiple URLs in batch"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Batch Processing Multiple URLs")
    print("="*60)
    
    agent = AIWebScraperAgent()
    
    urls = [
        "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "https://en.wikipedia.org/wiki/Web_scraping",
        "https://en.wikipedia.org/wiki/Natural_language_processing"
    ]
    
    results = agent.process_multiple_urls(urls, summary_style="bullet")
    
    # Print each result
    for result in results:
        agent.print_summary(result)
    
    # Save all results
    agent.save_results(results, "example3_batch_results.json")


def example_4_error_handling():
    """Example 4: Demonstrate error handling with invalid URLs"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Error Handling and Resilience")
    print("="*60)
    
    agent = AIWebScraperAgent()
    
    # Mix of valid and invalid URLs
    urls = [
        "https://en.wikipedia.org/wiki/Python_(programming_language)",  # Valid
        "https://example.com/this-page-does-not-exist-404",            # 404 error
        "https://invalid-domain-that-does-not-exist.com",              # DNS error
        "https://en.wikipedia.org/wiki/Artificial_intelligence"         # Valid
    ]
    
    results = agent.process_multiple_urls(urls)
    
    # Show that valid URLs still work despite errors in others
    for result in results:
        agent.print_summary(result)
    
    agent.save_results(results, "example4_error_handling.json")


def example_5_custom_processing():
    """Example 5: Custom processing with individual components"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Custom Processing with Individual Components")
    print("="*60)
    
    from web_scraper import WebScraper
    from content_cleaner import ContentCleaner
    
    # Initialize components
    scraper = WebScraper()
    cleaner = ContentCleaner()
    
    # Step 1: Scrape
    url = "https://en.wikipedia.org/wiki/Web_scraping"
    scrape_result = scraper.scrape(url)
    
    if scrape_result['success']:
        print(f"✓ Scraped: {scrape_result['word_count']} words")
        
        # Step 2: Clean
        clean_result = cleaner.process(scrape_result['content'])
        
        if clean_result['success']:
            print(f"✓ Cleaned: {clean_result['word_count']} words")
            
            # Extract key sentences
            key_sentences = cleaner.extract_key_sentences(
                clean_result['content'], 
                num_sentences=3
            )
            
            print("\nKey Sentences:")
            for i, sentence in enumerate(key_sentences, 1):
                print(f"{i}. {sentence[:100]}...")


def main():
    """Run all examples or a specific one"""
    examples = {
        '1': ('Single URL', example_1_single_url),
        '2': ('Structured Summary', example_2_structured_summary),
        '3': ('Multiple URLs', example_3_multiple_urls),
        '4': ('Error Handling', example_4_error_handling),
        '5': ('Custom Processing', example_5_custom_processing)
    }
    
    print("\n" + "="*60)
    print("AI WEB SCRAPER & SUMMARIZER - EXAMPLES")
    print("="*60)
    print("\nAvailable Examples:")
    for key, (name, _) in examples.items():
        print(f"  {key}. {name}")
    print("  A. Run all examples")
    print("  Q. Quit")
    
    choice = input("\nSelect example (1-5, A, Q): ").strip().upper()
    
    if choice == 'Q':
        print("Goodbye!")
        return 0
    
    if choice == 'A':
        for name, func in examples.values():
            try:
                func()
            except Exception as e:
                print(f"Error in {name}: {str(e)}")
    elif choice in examples:
        try:
            examples[choice][1]()
        except Exception as e:
            print(f"Error: {str(e)}")
    else:
        print("Invalid choice!")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
