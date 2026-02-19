"""
Flask Backend API for AI Web Scraper & Summarizer
Provides REST endpoints for the React frontend
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import logging
import sys

# Import custom modules
from web_scraper import WebScraper
from content_cleaner import ContentCleaner
from summarizer import create_summarizer_from_env, SummarizerError

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('api.log')
    ]
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize components
try:
    scraper = WebScraper(timeout=15, max_retries=3)
    cleaner = ContentCleaner()
    summarizer = create_summarizer_from_env()
    logger.info("All components initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize components: {str(e)}")
    raise


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AI Web Scraper API',
        'version': '1.0.0'
    })


@app.route('/api/scrape', methods=['POST'])
def scrape_url():
    """
    Scrape and summarize a single URL
    
    Request body:
    {
        "url": "https://example.com",
        "summary_style": "concise|detailed|bullet",
        "structured": false
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({
                'success': False,
                'error': 'URL is required'
            }), 400
        
        url = data['url']
        summary_style = data.get('summary_style', 'concise')
        structured = data.get('structured', False)
        
        logger.info(f"Processing URL: {url}")
        
        # Validate URL format
        if not url.startswith(('http://', 'https://')):
            return jsonify({
                'success': False,
                'error': 'URL must start with http:// or https://'
            }), 400
        
        # Step 1: Scrape
        scrape_result = scraper.scrape(url)
        if not scrape_result.get('success'):
            return jsonify({
                'success': False,
                'error': scrape_result.get('error', 'Scraping failed'),
                'stage': 'scraping'
            }), 400
        
        # Step 2: Clean
        clean_result = cleaner.process(
            scrape_result['content'],
            validate=True,
            max_words=3000
        )
        if not clean_result.get('success'):
            return jsonify({
                'success': False,
                'error': clean_result.get('error', 'Content cleaning failed'),
                'stage': 'cleaning'
            }), 400
        
        # Step 3: Summarize
        if structured:
            summary_result = summarizer.generate_structured_summary(
                clean_result['content'],
                scrape_result.get('title')
            )
        else:
            summary_result = summarizer.summarize(
                clean_result['content'],
                scrape_result.get('title'),
                style=summary_style,
                max_tokens=500,
                temperature=0.3
            )
        
        if not summary_result.get('success'):
            return jsonify({
                'success': False,
                'error': summary_result.get('error', 'Summarization failed'),
                'stage': 'summarization',
                'partial_data': {
                    'title': scrape_result.get('title'),
                    'word_count': clean_result.get('word_count')
                }
            }), 400
        
        # Compile response
        response = {
            'success': True,
            'url': scrape_result.get('url'),
            'title': scrape_result.get('title'),
            'original_word_count': scrape_result.get('word_count'),
            'cleaned_word_count': clean_result.get('word_count'),
            'tokens_used': summary_result.get('tokens_used'),
        }
        
        if structured:
            response['summaries'] = {
                'concise': summary_result.get('concise_summary'),
                'bullet_points': summary_result.get('bullet_summary'),
                'key_insights': summary_result.get('key_insights')
            }
        else:
            response['summary'] = summary_result.get('summary')
            response['summary_style'] = summary_style
        
        logger.info(f"Successfully processed: {url}")
        return jsonify(response)
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }), 500


@app.route('/api/scrape-batch', methods=['POST'])
def scrape_batch():
    """
    Scrape and summarize multiple URLs
    
    Request body:
    {
        "urls": ["url1", "url2", ...],
        "summary_style": "concise|detailed|bullet"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'urls' not in data:
            return jsonify({
                'success': False,
                'error': 'URLs array is required'
            }), 400
        
        urls = data['urls']
        summary_style = data.get('summary_style', 'concise')
        
        if not isinstance(urls, list) or len(urls) == 0:
            return jsonify({
                'success': False,
                'error': 'URLs must be a non-empty array'
            }), 400
        
        if len(urls) > 10:
            return jsonify({
                'success': False,
                'error': 'Maximum 10 URLs allowed per batch'
            }), 400
        
        logger.info(f"Processing batch of {len(urls)} URLs")
        
        results = []
        for url in urls:
            try:
                # Validate URL
                if not url.startswith(('http://', 'https://')):
                    results.append({
                        'success': False,
                        'url': url,
                        'error': 'Invalid URL format'
                    })
                    continue
                
                # Scrape
                scrape_result = scraper.scrape(url)
                if not scrape_result.get('success'):
                    results.append({
                        'success': False,
                        'url': url,
                        'error': scrape_result.get('error', 'Scraping failed'),
                        'stage': 'scraping'
                    })
                    continue
                
                # Clean
                clean_result = cleaner.process(
                    scrape_result['content'],
                    validate=True,
                    max_words=3000
                )
                if not clean_result.get('success'):
                    results.append({
                        'success': False,
                        'url': url,
                        'error': clean_result.get('error', 'Cleaning failed'),
                        'stage': 'cleaning'
                    })
                    continue
                
                # Summarize
                summary_result = summarizer.summarize(
                    clean_result['content'],
                    scrape_result.get('title'),
                    style=summary_style,
                    max_tokens=500,
                    temperature=0.3
                )
                
                if not summary_result.get('success'):
                    results.append({
                        'success': False,
                        'url': url,
                        'error': summary_result.get('error', 'Summarization failed'),
                        'stage': 'summarization'
                    })
                    continue
                
                # Success
                results.append({
                    'success': True,
                    'url': scrape_result.get('url'),
                    'title': scrape_result.get('title'),
                    'original_word_count': scrape_result.get('word_count'),
                    'cleaned_word_count': clean_result.get('word_count'),
                    'summary': summary_result.get('summary'),
                    'tokens_used': summary_result.get('tokens_used')
                })
                
            except Exception as e:
                logger.error(f"Error processing {url}: {str(e)}")
                results.append({
                    'success': False,
                    'url': url,
                    'error': f'Unexpected error: {str(e)}'
                })
        
        # Calculate statistics
        successful = sum(1 for r in results if r.get('success'))
        
        logger.info(f"Batch completed: {successful}/{len(urls)} successful")
        
        return jsonify({
            'success': True,
            'total': len(urls),
            'successful': successful,
            'failed': len(urls) - successful,
            'results': results
        })
    
    except Exception as e:
        logger.error(f"Batch processing error: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }), 500


@app.route('/api/validate-url', methods=['POST'])
def validate_url():
    """
    Quick validation of URL accessibility
    
    Request body:
    {
        "url": "https://example.com"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({
                'valid': False,
                'error': 'URL is required'
            }), 400
        
        url = data['url']
        
        # Basic format validation
        if not url.startswith(('http://', 'https://')):
            return jsonify({
                'valid': False,
                'error': 'URL must start with http:// or https://'
            })
        
        # Try to fetch (just headers, not full content)
        import requests
        try:
            response = requests.head(url, timeout=5, allow_redirects=True)
            return jsonify({
                'valid': True,
                'status_code': response.status_code,
                'accessible': response.status_code == 200
            })
        except requests.RequestException as e:
            return jsonify({
                'valid': False,
                'error': f'URL not accessible: {str(e)}'
            })
    
    except Exception as e:
        return jsonify({
            'valid': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(e):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(e):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
