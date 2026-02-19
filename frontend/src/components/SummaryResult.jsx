import React from 'react';
import {
  FaCheckCircle,
  FaExclamationTriangle,
  FaGlobe,
  FaFileAlt,
  FaClock,
  FaChartBar,
  FaDownload,
} from 'react-icons/fa';

const SummaryResult = ({ result, isBatch = false }) => {
  // Single result view
  if (!isBatch && result) {
    return (
      <div className="card max-w-4xl mx-auto animate-fadeIn">
        {result.success ? (
          <div className="space-y-6">
            {/* Success Header */}
            <div className="flex items-center space-x-3 pb-4 border-b border-gray-200">
              <FaCheckCircle className="text-green-500 text-3xl" />
              <div>
                <h2 className="text-2xl font-bold text-gray-800">Summary Generated</h2>
                <p className="text-gray-600">Successfully processed your content</p>
              </div>
            </div>

            {/* Metadata */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
                <div className="flex items-center space-x-2 text-blue-700 mb-1">
                  <FaFileAlt />
                  <span className="font-semibold">Original</span>
                </div>
                <p className="text-2xl font-bold text-blue-800">
                  {result.original_word_count || 0}
                </p>
                <p className="text-sm text-blue-600">words</p>
              </div>

              <div className="bg-green-50 p-4 rounded-lg border border-green-200">
                <div className="flex items-center space-x-2 text-green-700 mb-1">
                  <FaChartBar />
                  <span className="font-semibold">Cleaned</span>
                </div>
                <p className="text-2xl font-bold text-green-800">
                  {result.cleaned_word_count || 0}
                </p>
                <p className="text-sm text-green-600">words</p>
              </div>

              <div className="bg-purple-50 p-4 rounded-lg border border-purple-200">
                <div className="flex items-center space-x-2 text-purple-700 mb-1">
                  <FaClock />
                  <span className="font-semibold">Tokens</span>
                </div>
                <p className="text-2xl font-bold text-purple-800">
                  {result.tokens_used || 0}
                </p>
                <p className="text-sm text-purple-600">used</p>
              </div>
            </div>

            {/* Title and URL */}
            <div className="bg-gray-50 p-4 rounded-lg">
              <h3 className="text-xl font-bold text-gray-800 mb-2">{result.title}</h3>
              <a
                href={result.url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-primary-600 hover:text-primary-700 flex items-center space-x-2 text-sm"
              >
                <FaGlobe />
                <span className="break-all">{result.url}</span>
              </a>
            </div>

            {/* Summaries */}
            {result.summaries ? (
              // Structured summary
              <div className="space-y-6">
                <div className="bg-gradient-to-r from-primary-50 to-blue-50 p-6 rounded-lg border border-primary-200">
                  <h4 className="text-lg font-bold text-gray-800 mb-3 flex items-center space-x-2">
                    <span className="bg-primary-600 text-white w-8 h-8 rounded-full flex items-center justify-center text-sm">
                      1
                    </span>
                    <span>Concise Summary</span>
                  </h4>
                  <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                    {result.summaries.concise}
                  </p>
                </div>

                <div className="bg-gradient-to-r from-green-50 to-teal-50 p-6 rounded-lg border border-green-200">
                  <h4 className="text-lg font-bold text-gray-800 mb-3 flex items-center space-x-2">
                    <span className="bg-green-600 text-white w-8 h-8 rounded-full flex items-center justify-center text-sm">
                      2
                    </span>
                    <span>Bullet Points</span>
                  </h4>
                  <div className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                    {result.summaries.bullet_points}
                  </div>
                </div>

                <div className="bg-gradient-to-r from-purple-50 to-pink-50 p-6 rounded-lg border border-purple-200">
                  <h4 className="text-lg font-bold text-gray-800 mb-3 flex items-center space-x-2">
                    <span className="bg-purple-600 text-white w-8 h-8 rounded-full flex items-center justify-center text-sm">
                      3
                    </span>
                    <span>Key Insights</span>
                  </h4>
                  <div className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                    {result.summaries.key_insights}
                  </div>
                </div>
              </div>
            ) : (
              // Single summary
              <div className="bg-gradient-to-r from-primary-50 to-blue-50 p-6 rounded-lg border border-primary-200">
                <h4 className="text-lg font-bold text-gray-800 mb-3 capitalize">
                  {result.summary_style || 'Summary'}
                </h4>
                <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                  {result.summary}
                </p>
              </div>
            )}

            {/* Download Button */}
            <button
              onClick={() => {
                const dataStr = JSON.stringify(result, null, 2);
                const dataBlob = new Blob([dataStr], { type: 'application/json' });
                const url = URL.createObjectURL(dataBlob);
                const link = document.createElement('a');
                link.href = url;
                link.download = `summary-${Date.now()}.json`;
                link.click();
              }}
              className="btn-secondary w-full flex items-center justify-center space-x-2"
            >
              <FaDownload />
              <span>Download Results (JSON)</span>
            </button>
          </div>
        ) : (
          // Error state
          <div className="space-y-4">
            <div className="flex items-center space-x-3 pb-4 border-b border-red-200">
              <FaExclamationTriangle className="text-red-500 text-3xl" />
              <div>
                <h2 className="text-2xl font-bold text-gray-800">Processing Failed</h2>
                <p className="text-gray-600">Something went wrong</p>
              </div>
            </div>

            <div className="bg-red-50 border border-red-200 rounded-lg p-4">
              <p className="text-red-800 font-medium">Error:</p>
              <p className="text-red-700 mt-1">{result.error}</p>
              {result.stage && (
                <p className="text-red-600 text-sm mt-2">Failed at stage: {result.stage}</p>
              )}
            </div>
          </div>
        )}
      </div>
    );
  }

  // Batch results view
  if (isBatch && result) {
    return (
      <div className="card max-w-6xl mx-auto animate-fadeIn">
        <div className="space-y-6">
          {/* Batch Header */}
          <div className="pb-4 border-b border-gray-200">
            <h2 className="text-2xl font-bold text-gray-800 mb-2">Batch Results</h2>
            <div className="flex flex-wrap gap-3">
              <span className="badge badge-info">
                Total: {result.total}
              </span>
              <span className="badge badge-success">
                Success: {result.successful}
              </span>
              <span className="badge badge-error">Failed: {result.failed}</span>
            </div>
          </div>

          {/* Individual Results */}
          <div className="space-y-4">
            {result.results.map((item, index) => (
              <div
                key={index}
                className={`p-5 rounded-lg border-2 transition-all ${
                  item.success
                    ? 'border-green-200 bg-green-50'
                    : 'border-red-200 bg-red-50'
                }`}
              >
                <div className="flex items-start justify-between mb-3">
                  <div className="flex items-center space-x-2">
                    {item.success ? (
                      <FaCheckCircle className="text-green-600 text-xl" />
                    ) : (
                      <FaExclamationTriangle className="text-red-600 text-xl" />
                    )}
                    <div>
                      <h3 className="font-bold text-gray-800">
                        {item.title || `URL ${index + 1}`}
                      </h3>
                      <a
                        href={item.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-sm text-primary-600 hover:underline flex items-center space-x-1"
                      >
                        <FaGlobe className="text-xs" />
                        <span className="break-all">{item.url}</span>
                      </a>
                    </div>
                  </div>
                  
                  {item.success && (
                    <span className="badge badge-info">
                      {item.cleaned_word_count} words
                    </span>
                  )}
                </div>

                {item.success ? (
                  <div className="bg-white p-4 rounded-lg">
                    <p className="text-gray-700 leading-relaxed line-clamp-4">
                      {item.summary}
                    </p>
                  </div>
                ) : (
                  <div className="bg-white p-4 rounded-lg border border-red-200">
                    <p className="text-red-700 text-sm">{item.error}</p>
                  </div>
                )}
              </div>
            ))}
          </div>

          {/* Download All Button */}
          <button
            onClick={() => {
              const dataStr = JSON.stringify(result, null, 2);
              const dataBlob = new Blob([dataStr], { type: 'application/json' });
              const url = URL.createObjectURL(dataBlob);
              const link = document.createElement('a');
              link.href = url;
              link.download = `batch-results-${Date.now()}.json`;
              link.click();
            }}
            className="btn-secondary w-full flex items-center justify-center space-x-2"
          >
            <FaDownload />
            <span>Download All Results (JSON)</span>
          </button>
        </div>
      </div>
    );
  }

  return null;
};

export default SummaryResult;
