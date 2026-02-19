import React, { useState } from 'react';
import { FaLink, FaPlus, FaTimes, FaMagic } from 'react-icons/fa';

const URLInput = ({ onSubmit, loading }) => {
  const [urls, setUrls] = useState(['']);
  const [summaryStyle, setSummaryStyle] = useState('concise');
  const [structured, setStructured] = useState(false);
  const [mode, setMode] = useState('single'); // 'single' or 'batch'

  const handleAddUrl = () => {
    if (urls.length < 10) {
      setUrls([...urls, '']);
    }
  };

  const handleRemoveUrl = (index) => {
    if (urls.length > 1) {
      const newUrls = urls.filter((_, i) => i !== index);
      setUrls(newUrls);
    }
  };

  const handleUrlChange = (index, value) => {
    const newUrls = [...urls];
    newUrls[index] = value;
    setUrls(newUrls);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validUrls = urls.filter(url => url.trim() !== '');
    if (validUrls.length > 0) {
      onSubmit({
        urls: validUrls,
        summaryStyle,
        structured,
        mode: validUrls.length === 1 ? 'single' : 'batch',
      });
    }
  };

  const summaryStyles = [
    { value: 'concise', label: 'Concise', description: '3-5 sentences' },
    { value: 'detailed', label: 'Detailed', description: '2-3 paragraphs' },
    { value: 'bullet', label: 'Bullet Points', description: 'Key points' },
  ];

  return (
    <div className="card max-w-4xl mx-auto">
      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Header */}
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <FaLink className="text-primary-600 text-xl" />
            <h2 className="text-2xl font-bold text-gray-800">
              Enter URL{urls.length > 1 ? 's' : ''}
            </h2>
          </div>
          
          <div className="flex space-x-2">
            <button
              type="button"
              onClick={() => setUrls([''])}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                urls.length === 1
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Single
            </button>
            <button
              type="button"
              onClick={() => urls.length === 1 && handleAddUrl()}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                urls.length > 1
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Batch
            </button>
          </div>
        </div>

        {/* URL Inputs */}
        <div className="space-y-3">
          {urls.map((url, index) => (
            <div key={index} className="flex items-center space-x-2">
              <div className="flex-1">
                <input
                  type="url"
                  value={url}
                  onChange={(e) => handleUrlChange(index, e.target.value)}
                  placeholder={`https://example.com/article${urls.length > 1 ? ` ${index + 1}` : ''}`}
                  className="input-field"
                  required
                  disabled={loading}
                />
              </div>
              
              {urls.length > 1 && (
                <button
                  type="button"
                  onClick={() => handleRemoveUrl(index)}
                  className="p-3 bg-red-100 hover:bg-red-200 text-red-600 rounded-lg transition-all"
                  disabled={loading}
                >
                  <FaTimes />
                </button>
              )}
            </div>
          ))}
          
          {urls.length < 10 && (
            <button
              type="button"
              onClick={handleAddUrl}
              className="w-full py-3 border-2 border-dashed border-gray-300 hover:border-primary-400 hover:bg-primary-50 rounded-lg text-gray-600 hover:text-primary-600 font-medium transition-all flex items-center justify-center space-x-2"
              disabled={loading}
            >
              <FaPlus />
              <span>Add Another URL</span>
            </button>
          )}
        </div>

        {/* Summary Style Selection */}
        <div className="space-y-3">
          <label className="block text-sm font-semibold text-gray-700 flex items-center space-x-2">
            <FaMagic className="text-primary-600" />
            <span>Summary Style</span>
          </label>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            {summaryStyles.map((style) => (
              <button
                key={style.value}
                type="button"
                onClick={() => setSummaryStyle(style.value)}
                className={`p-4 rounded-lg border-2 transition-all text-left ${
                  summaryStyle === style.value
                    ? 'border-primary-600 bg-primary-50'
                    : 'border-gray-200 hover:border-primary-300'
                }`}
                disabled={loading}
              >
                <div className="font-semibold text-gray-800">{style.label}</div>
                <div className="text-sm text-gray-500">{style.description}</div>
              </button>
            ))}
          </div>
        </div>

        {/* Structured Summary Toggle (only for single URL) */}
        {urls.filter(u => u.trim()).length === 1 && (
          <div className="flex items-center justify-between p-4 bg-gradient-to-r from-primary-50 to-blue-50 rounded-lg border border-primary-200">
            <div>
              <label className="font-semibold text-gray-800">Structured Summary</label>
              <p className="text-sm text-gray-600">
                Get concise, bullet points, and key insights all at once
              </p>
            </div>
            <button
              type="button"
              onClick={() => setStructured(!structured)}
              className={`relative w-14 h-8 rounded-full transition-all ${
                structured ? 'bg-primary-600' : 'bg-gray-300'
              }`}
              disabled={loading}
            >
              <div
                className={`absolute top-1 left-1 w-6 h-6 bg-white rounded-full transition-transform ${
                  structured ? 'translate-x-6' : 'translate-x-0'
                }`}
              />
            </button>
          </div>
        )}

        {/* Submit Button */}
        <button
          type="submit"
          disabled={loading || urls.every(url => url.trim() === '')}
          className="btn-primary w-full text-lg flex items-center justify-center space-x-2"
        >
          {loading ? (
            <>
              <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
              <span>Processing...</span>
            </>
          ) : (
            <>
              <FaMagic />
              <span>Scrape & Summarize</span>
            </>
          )}
        </button>
      </form>
    </div>
  );
};

export default URLInput;
