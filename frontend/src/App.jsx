import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import URLInput from './components/URLInput';
import SummaryResult from './components/SummaryResult';
import LoadingSpinner from './components/LoadingSpinner';
import { apiService } from './services/api';
import { FaInfoCircle, FaCheckCircle, FaTimesCircle } from 'react-icons/fa';

function App() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [apiHealthy, setApiHealthy] = useState(null);
  const [loadingMessage, setLoadingMessage] = useState('Processing...');

  // Check API health on mount
  useEffect(() => {
    checkApiHealth();
  }, []);

  const checkApiHealth = async () => {
    try {
      await apiService.healthCheck();
      setApiHealthy(true);
    } catch (err) {
      setApiHealthy(false);
      console.error('API health check failed:', err);
    }
  };

  const handleSubmit = async (data) => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      if (data.mode === 'single') {
        // Single URL processing
        setLoadingMessage('Fetching webpage content...');
        
        const response = await apiService.scrapeSingle(
          data.urls[0],
          data.summaryStyle,
          data.structured
        );
        
        setLoadingMessage('Generating summary...');
        
        setResult(response);
      } else {
        // Batch processing
        setLoadingMessage(`Processing ${data.urls.length} URLs...`);
        
        const response = await apiService.scrapeBatch(
          data.urls,
          data.summaryStyle
        );
        
        setResult({ ...response, isBatch: true });
      }
    } catch (err) {
      console.error('Error:', err);
      setError(
        err.response?.data?.error ||
        err.message ||
        'An unexpected error occurred. Please check your backend connection.'
      );
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setResult(null);
    setError(null);
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Header />

      <main className="flex-1 container mx-auto px-4 py-8">
        {/* API Status Banner */}
        {apiHealthy === false && (
          <div className="max-w-4xl mx-auto mb-6">
            <div className="bg-red-50 border-l-4 border-red-500 p-4 rounded-lg flex items-start space-x-3">
              <FaTimesCircle className="text-red-500 text-xl mt-0.5" />
              <div>
                <h3 className="font-bold text-red-800">Backend API Unavailable</h3>
                <p className="text-red-700 text-sm mt-1">
                  Make sure the Flask backend is running on port 5000.
                  <code className="block mt-1 bg-red-100 px-2 py-1 rounded text-xs">
                    python app.py
                  </code>
                </p>
              </div>
            </div>
          </div>
        )}

        {apiHealthy === true && !result && !error && (
          <div className="max-w-4xl mx-auto mb-6">
            <div className="bg-green-50 border-l-4 border-green-500 p-4 rounded-lg flex items-start space-x-3">
              <FaCheckCircle className="text-green-500 text-xl mt-0.5" />
              <div>
                <h3 className="font-bold text-green-800">System Ready</h3>
                <p className="text-green-700 text-sm mt-1">
                  Backend API is connected and ready to process your requests.
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Info Banner */}
        {!result && !error && (
          <div className="max-w-4xl mx-auto mb-8">
            <div className="bg-blue-50 border-l-4 border-blue-500 p-6 rounded-lg">
              <div className="flex items-start space-x-3">
                <FaInfoCircle className="text-blue-500 text-2xl mt-1" />
                <div>
                  <h3 className="font-bold text-blue-800 text-lg mb-2">
                    How It Works
                  </h3>
                  <ul className="text-blue-700 text-sm space-y-2">
                    <li className="flex items-start">
                      <span className="font-bold mr-2">1.</span>
                      <span>
                        <strong>Fetch:</strong> Retrieves webpage content with retry logic for unreliable sources
                      </span>
                    </li>
                    <li className="flex items-start">
                      <span className="font-bold mr-2">2.</span>
                      <span>
                        <strong>Clean:</strong> Removes noise and extracts meaningful content (signal extraction)
                      </span>
                    </li>
                    <li className="flex items-start">
                      <span className="font-bold mr-2">3.</span>
                      <span>
                        <strong>Validate:</strong> Checks content quality and handles errors gracefully
                      </span>
                    </li>
                    <li className="flex items-start">
                      <span className="font-bold mr-2">4.</span>
                      <span>
                        <strong>Summarize:</strong> Generates accurate, factually grounded summaries using Azure OpenAI
                      </span>
                    </li>
                    <li className="flex items-start">
                      <span className="font-bold mr-2">5.</span>
                      <span>
                        <strong>Output:</strong> Returns structured, validated results in multiple formats
                      </span>
                    </li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Main Content */}
        <div className="space-y-8">
          {/* URL Input Form */}
          {!loading && !result && (
            <URLInput onSubmit={handleSubmit} loading={loading} />
          )}

          {/* Loading State */}
          {loading && <LoadingSpinner message={loadingMessage} />}

          {/* Error Display */}
          {error && !loading && (
            <div className="card max-w-4xl mx-auto">
              <div className="flex items-start space-x-3 mb-4">
                <FaTimesCircle className="text-red-500 text-2xl mt-1" />
                <div>
                  <h3 className="font-bold text-red-800 text-xl">Error Occurred</h3>
                  <p className="text-red-700 mt-2">{error}</p>
                </div>
              </div>
              <button onClick={handleReset} className="btn-primary w-full mt-4">
                Try Again
              </button>
            </div>
          )}

          {/* Results Display */}
          {result && !loading && (
            <div className="space-y-6 animate-fadeIn">
              <SummaryResult result={result} isBatch={result.isBatch} />
              
              <div className="max-w-4xl mx-auto">
                <button onClick={handleReset} className="btn-primary w-full">
                  Process Another URL
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Features Section */}
        {!result && !error && !loading && (
          <div className="max-w-6xl mx-auto mt-16">
            <h2 className="text-3xl font-bold text-center text-gray-800 mb-8">
              Key Features
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="card hover:shadow-xl transition-shadow">
                <div className="text-primary-600 text-4xl mb-4">🛡️</div>
                <h3 className="text-xl font-bold text-gray-800 mb-2">
                  Error Resilience
                </h3>
                <p className="text-gray-600">
                  Handles unreliable sources, network failures, and varying formats with graceful degradation.
                </p>
              </div>

              <div className="card hover:shadow-xl transition-shadow">
                <div className="text-primary-600 text-4xl mb-4">🎯</div>
                <h3 className="text-xl font-bold text-gray-800 mb-2">
                  Signal Extraction
                </h3>
                <p className="text-gray-600">
                  Separates meaningful content from noise, ads, and formatting artifacts automatically.
                </p>
              </div>

              <div className="card hover:shadow-xl transition-shadow">
                <div className="text-primary-600 text-4xl mb-4">🤖</div>
                <h3 className="text-xl font-bold text-gray-800 mb-2">
                  AI-Powered Summaries
                </h3>
                <p className="text-gray-600">
                  Generates accurate, concise, and factually grounded summaries using Azure OpenAI GPT-4.
                </p>
              </div>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-6 mt-16">
        <div className="container mx-auto px-4 text-center">
          <p className="text-sm">
            Built with React, Tailwind CSS, Flask, and Azure OpenAI
          </p>
          <p className="text-xs text-gray-400 mt-2">
            Enterprise Research Agent for Knowledge Management
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
