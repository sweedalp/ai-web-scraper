import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2 minutes timeout for scraping
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  // Health check
  healthCheck: async () => {
    const response = await api.get('/api/health');
    return response.data;
  },

  // Scrape single URL
  scrapeSingle: async (url, summaryStyle = 'concise', structured = false) => {
    const response = await api.post('/api/scrape', {
      url,
      summary_style: summaryStyle,
      structured,
    });
    return response.data;
  },

  // Scrape multiple URLs
  scrapeBatch: async (urls, summaryStyle = 'concise') => {
    const response = await api.post('/api/scrape-batch', {
      urls,
      summary_style: summaryStyle,
    });
    return response.data;
  },

  // Validate URL
  validateUrl: async (url) => {
    const response = await api.post('/api/validate-url', { url });
    return response.data;
  },
};

export default api;
