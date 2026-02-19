# AI Web Scraper & Summarizer

An enterprise-grade web scraping and summarization system with a modern React frontend that demonstrates production-ready AI agent capabilities for competitive intelligence, market research, and knowledge management.

## 🚀 Quick Start

**Want to get started immediately?** See [QUICKSTART.md](QUICKSTART.md) for a 3-step setup guide!

## 🎨 Live Demo

![AI Web Scraper Interface](https://via.placeholder.com/800x400/0ea5e9/ffffff?text=Modern+React+Frontend)

### Features at a Glance
- ✅ **Responsive Design** - Works on all devices
- ✅ **Real-time Loading** - Animated indicators
- ✅ **Batch Processing** - Handle multiple URLs
- ✅ **Multiple Styles** - Concise, detailed, or bullet points
- ✅ **Download Results** - Export as JSON
- ✅ **Error Resilience** - Graceful failure handling

## 🎯 Project Overview

This assignment mirrors **enterprise research agents** used for competitive intelligence, market research, and knowledge management. It tests five critical capabilities:

### What This Project Tests

| Capability | Description |
|------------|-------------|
| **Unreliable Sources** | Handling websites with varying formats, errors, and availability |
| **Signal Extraction** | Separating meaningful content from noise and formatting artifacts |
| **Error Resilience** | Graceful degradation when sources fail or return unexpected data |
| **LLM Quality** | Ensuring summaries are accurate, concise, and factually grounded |
| **Production Thinking** | Building systems that work reliably beyond happy-path scenarios |

## 🏗️ Architecture

### Agent Flow

1. **Fetch webpage content via HTTP** - Robust fetching with retry logic
2. **Clean and validate HTML/text** - Remove noise and extract signal
3. **Handle network and parsing failures** - Graceful error handling
4. **Summarize with LLM using structured prompts** - Azure OpenAI integration
5. **Output structured, validated result** - JSON results with metadata

### Technologies

- **Web APIs** for content retrieval (requests, BeautifulSoup)
- **Azure OpenAI** for summarization (gpt-4)
- **Error handling frameworks** (tenacity for retries)
- **Content validation libraries** (bleach, html5lib)

## 📁 Project Structure

```
Ai_Web_Scrapper/
├── backend/
│   ├── main.py                 # CLI entry point
│   ├── app.py                  # Flask API server
│   ├── web_scraper.py          # Web scraping module
│   ├── content_cleaner.py      # Content cleaning module
│   ├── summarizer.py           # Azure OpenAI integration
│   ├── requirements.txt        # Python dependencies
│   └── .env                    # Environment variables
│
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/         # React components
│   │   │   ├── Header.jsx
│   │   │   ├── URLInput.jsx
│   │   │   ├── SummaryResult.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   ├── services/
│   │   │   └── api.js          # API client
│   │   ├── App.jsx             # Main component
│   │   ├── main.jsx            # Entry point
│   │   └── index.css           # Global styles
│   ├── public/                 # Static assets
│   ├── package.json            # Node dependencies
│   ├── vite.config.js          # Vite config
│   ├── tailwind.config.js      # Tailwind config
│   └── README.md               # Frontend docs
│
├── README.md                   # Main documentation
├── QUICKSTART.md               # Quick start guide
└── .gitignore                  # Git ignore file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 18+ and npm
- Azure OpenAI access with API key and endpoint

### Backend Setup

1. **Navigate to project directory:**
   ```powershell
   cd Ai_Web_Scrapper
   ```

2. **Create a virtual environment (recommended):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   
   The `.env` file is already created with your credentials:
   ```
   AZURE_OPENAI_API_KEY=your_api_key
   AZURE_OPENAI_ENDPOINT=your_endpoint
   AZURE_DEPLOYMENT_NAME=gpt-4.1
   ```

5. **Start the Flask backend:**
   ```powershell
   python app.py
   ```
   Backend runs on `http://localhost:5000`

### Frontend Setup

1. **Open a new terminal and navigate to frontend:**
   ```powershell
   cd frontend
   ```

2. **Install Node dependencies:**
   ```powershell
   npm install
   ```

3. **Start the React development server:**
   ```powershell
   npm run dev
   ```
   Frontend runs on `http://localhost:3000`

4. **Open in browser:**
   ```
   http://localhost:3000
   ```

## 💻 Usage

### Web Interface (Recommended)

The easiest way to use the application is through the modern web interface:

1. Start the backend: `python app.py`
2. Start the frontend: `cd frontend && npm run dev`
3. Open `http://localhost:3000` in your browser
4. Enter URL(s) and click "Scrape & Summarize"

**Web Interface Features:**
- 📱 Responsive design for all devices
- 🎨 Beautiful UI with Tailwind CSS
- ⚡ Real-time loading animations
- 📊 Visual result display
- 📥 Download results as JSON
- 🔄 Batch processing support
- 🎯 Multiple summary styles

### Command Line Interface

For CLI usage, run the main script:

```powershell
python main.py
```

The interactive mode will:
1. Prompt you for a URL (or multiple URLs separated by commas)
2. Ask for your preferred summary style
3. Process the content and display results
4. Optionally save results to a JSON file

### REST API

The Flask backend provides REST endpoints for custom integrations:

### Summary Styles

Choose from four summary styles:

1. **Concise** - 3-5 sentence summary
2. **Detailed** - 2-3 paragraph comprehensive summary
3. **Bullet Points** - Key points in bullet format
4. **Structured** - All of the above plus key insights

### Example Usage

```
URL(s): https://example.com/article

Summary style options:
1. Concise (3-5 sentences)
2. Detailed (2-3 paragraphs)
3. Bullet points
4. Structured (all of the above)
Choose style (1-4, default: 1): 4
```

### Programmatic Usage

You can also use the agent programmatically:

```python
from main import AIWebScraperAgent

# Initialize the agent
agent = AIWebScraperAgent()

# Process a single URL
result = agent.process_url(
    "https://example.com/article",
    summary_style="concise",
    structured=False
)

# Process multiple URLs
urls = ["https://example.com/page1", "https://example.com/page2"]
results = agent.process_multiple_urls(urls)

# Save results
agent.save_results(result, "output.json")
```

## � REST API Endpoints

The Flask backend provides these REST API endpoints:

### Health Check
```http
GET /api/health
```
Returns API status and version.

### Scrape Single URL
```http
POST /api/scrape
Content-Type: application/json

{
  "url": "https://example.com/article",
  "summary_style": "concise",  // or "detailed", "bullet"
  "structured": false          // true for comprehensive analysis
}
```

### Scrape Multiple URLs
```http
POST /api/scrape-batch
Content-Type: application/json

{
  "urls": ["url1", "url2", ...],
  "summary_style": "concise"
}
```

### Validate URL
```http
POST /api/validate-url
Content-Type: application/json

{
  "url": "https://example.com"
}
```

**Example using curl:**
```powershell
curl -X POST http://localhost:5000/api/scrape `
  -H "Content-Type: application/json" `
  -d '{\"url\": \"https://example.com\", \"summary_style\": \"concise\"}'
```

## �🔧 Components

### 1. Web Scraper (`web_scraper.py`)

**Features:**
- Automatic retry with exponential backoff
- Handles various HTTP errors (404, 403, 500+)
- Network timeout handling
- Content extraction from HTML
- Removes non-content elements (scripts, styles, navigation)

**Error Resilience:**
```python
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
def fetch_url(self, url: str) -> Dict:
    # Robust fetching with retry logic
```

### 2. Content Cleaner (`content_cleaner.py`)

**Features:**
- Removes noise patterns (ads, cookies, navigation)
- Validates content quality and length
- Truncates long content intelligently
- Extracts key sentences
- Cleans formatting artifacts

**Signal Extraction:**
- Removes URLs, emails, excessive punctuation
- Filters navigation separators
- Preserves paragraph structure
- Content validation (min/max word counts)

### 3. Summarizer (`summarizer.py`)

**Features:**
- Azure OpenAI integration
- Structured prompts for quality summaries
- Multiple summary styles
- Key insight extraction
- Token usage tracking

**LLM Quality Assurance:**
- Factual accuracy emphasis in prompts
- Professional, clear language
- Temperature control (0.3) for consistency
- Structured output format

### 4. Main Orchestrator (`main.py`)

**Features:**
- Complete pipeline orchestration
- Interactive CLI interface
- Batch URL processing
- Error isolation between URLs
- JSON result export
- Comprehensive logging

### 5. Flask API Server (`app.py`)

**Features:**
- RESTful API endpoints
- CORS enabled for frontend
- Comprehensive error handling
- Request validation
- Batch processing support
- Health check endpoint

**API Routes:**
- `/api/health` - Health check
- `/api/scrape` - Single URL processing
- `/api/scrape-batch` - Multiple URLs
- `/api/validate-url` - URL validation

### 6. React Frontend (`frontend/`)

**Components:**
- **Header** - Navigation and branding
- **URLInput** - Form for URL entry and options
- **LoadingSpinner** - Animated loading states
- **SummaryResult** - Display results beautifully

**Features:**
- Fully responsive design
- Real-time loading animations
- Error handling and validation
- Download results functionality
- Batch processing support
- Clean, modern UI with Tailwind CSS

## 📊 Output Format

Results are returned in a structured JSON format:

```json
{
  "url": "https://example.com/article",
  "timestamp": "2026-02-19T10:42:00",
  "success": true,
  "scraping": {
    "status_code": 200,
    "title": "Article Title",
    "word_count": 1500
  },
  "cleaning": {
    "word_count": 1200,
    "char_count": 7500
  },
  "summarization": {
    "tokens_used": 450,
    "model": "gpt-4.1"
  },
  "data": {
    "title": "Article Title",
    "url": "https://example.com/article",
    "original_word_count": 1500,
    "cleaned_word_count": 1200,
    "summary": "The article discusses..."
  }
}
```

## 🛡️ Error Handling

The system handles errors at multiple levels:

1. **Network Level** - Retries with exponential backoff
2. **HTTP Level** - Graceful handling of status codes
3. **Parsing Level** - Validates content extraction
4. **Validation Level** - Checks content quality
5. **LLM Level** - Handles API failures gracefully

Failed operations return partial results with error information:

```json
{
  "success": false,
  "error": "Content too short (15 words, minimum 50)",
  "stage_failed": "cleaning",
  "partial_success": true
}
```

## 📝 Logging

The system creates detailed logs in `scraper.log`:

```
2026-02-19 10:42:15 - INFO - Fetching URL: https://example.com
2026-02-19 10:42:16 - INFO - Successfully fetched https://example.com
2026-02-19 10:42:16 - INFO - ✓ Scraping successful - 1500 words extracted
2026-02-19 10:42:17 - INFO - ✓ Cleaning successful - 1200 words after cleaning
2026-02-19 10:42:20 - INFO - ✓ Summary generated successfully
```

## 🧪 Testing Scenarios

Test the system with various scenarios:

1. **Normal websites** - Standard news articles, blog posts
2. **Unreliable sources** - Sites with errors, slow loading
3. **Various formats** - Different HTML structures, CMSes
4. **Error cases** - 404s, timeouts, invalid URLs
5. **Edge cases** - Very short/long content, non-English text

## 🔒 Security Notes

- Never commit the `.env` file with real credentials
- The `.gitignore` file excludes sensitive data
- API keys are loaded from environment variables
- User-Agent header prevents basic bot detection

## 📚 Dependencies

Key dependencies and their purposes:

- `requests` - HTTP requests
- `beautifulsoup4` - HTML parsing
- `openai` - Azure OpenAI client
- `tenacity` - Retry logic
- `bleach` - HTML sanitization
- `python-dotenv` - Environment variable loading

## 🎓 Learning Objectives

This project demonstrates:

1. **Production-ready error handling** - Multiple failure points handled
2. **Robust API integration** - Azure OpenAI with proper error handling
3. **Content processing pipeline** - Multi-stage data transformation
4. **Modular architecture** - Separation of concerns
5. **Enterprise patterns** - Logging, configuration, structured output

## 🤝 Contributing

This is an assignment project. For improvements:

1. Add unit tests for each module
2. Implement caching for repeated URLs
3. Add support for other LLM providers
4. Create a web interface
5. Add database storage for results

## 📄 License

This project is for educational purposes.

## 🙋 Support

For issues or questions:
1. Check the logs in `scraper.log`
2. Verify Azure OpenAI credentials in `.env`
3. Ensure all dependencies are installed
4. Test with a simple URL first

---

**Built with Python 🐍 | Powered by Azure OpenAI 🤖**
