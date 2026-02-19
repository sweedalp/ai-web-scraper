# 🚀 Quick Start Guide

## Prerequisites

- Python 3.8+ installed
- Node.js 18+ and npm installed
- Azure OpenAI API credentials

## 🎯 Setup in 3 Steps

### Step 1: Backend Setup (5 minutes)

```powershell
# Install Python dependencies
pip install -r requirements.txt

# Your .env file is already configured with Azure credentials
# Start the Flask backend
python app.py
```

The backend will start on `http://localhost:5000`

### Step 2: Frontend Setup (5 minutes)

Open a **new terminal window** and run:

```powershell
# Navigate to frontend directory
cd frontend

# Install Node dependencies
npm install

# Start the React development server
npm run dev
```

The frontend will start on `http://localhost:3000`

### Step 3: Open in Browser

Open your browser and go to:
```
http://localhost:3000
```

## 🎉 You're Ready!

Enter any URL and click "Scrape & Summarize" to see it in action!

---

## 📸 What to Expect

1. **Enter a URL** - Paste any article or blog post URL
2. **Choose Summary Style** - Select concise, detailed, or bullet points
3. **Click Submit** - Watch the magic happen
4. **View Results** - Get a clean, professional summary

---

## 🧪 Test URLs

Try these URLs to test the system:

```
https://en.wikipedia.org/wiki/Artificial_intelligence
https://en.wikipedia.org/wiki/Machine_learning
https://en.wikipedia.org/wiki/Python_(programming_language)
```

---

## 📋 Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                   Browser (React)                    │
│              http://localhost:3000                   │
└────────────────────┬────────────────────────────────┘
                     │
                     │ REST API
                     ▼
┌─────────────────────────────────────────────────────┐
│              Flask Backend API                       │
│              http://localhost:5000                   │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐     │
│  │ Scraper  │→ │ Cleaner  │→ │ Summarizer  │      │
│  └──────────┘  └──────────┘  └──────────────┘      │
└────────────────────┬────────────────────────────────┘
                     │
                     │ API Call
                     ▼
┌─────────────────────────────────────────────────────┐
│              Azure OpenAI (GPT-4)                    │
└─────────────────────────────────────────────────────┘
```

---

## 🛠️ Features

### ✅ Backend (Flask + Python)
- Web scraping with retry logic
- Content cleaning and validation
- Azure OpenAI integration
- REST API endpoints
- Error handling and logging

### ✅ Frontend (React + Tailwind)
- Responsive design (mobile, tablet, desktop)
- Single & batch URL processing
- Multiple summary styles
- Real-time loading animations
- Cursor activity indicators
- Download results as JSON
- Beautiful UI with Tailwind CSS

---

## 🔧 Troubleshooting

### Backend won't start?
```powershell
# Make sure you're in the root directory
pip install -r requirements.txt
python app.py
```

### Frontend won't start?
```powershell
cd frontend
npm install
npm run dev
```

### Can't connect to backend?
- Make sure Flask is running on port 5000
- Check the browser console for errors
- Look at `api.log` for backend errors

### Azure OpenAI errors?
- Verify your API key in `.env`
- Check your Azure endpoint URL
- Ensure deployment name is correct

---

## 📚 Full Documentation

- **Frontend README**: `frontend/README.md`
- **Main README**: `README.md`
- **API Documentation**: See `app.py` docstrings

---

## 🎯 Next Steps

1. ✅ Get the system running
2. 🧪 Test with different URLs
3. 🎨 Explore different summary styles
4. 📦 Try batch processing multiple URLs
5. 🔍 Check the structured summary option
6. 📥 Download results as JSON

---

## 💡 Pro Tips

- Use **Structured Summary** for comprehensive analysis
- Try **Batch Mode** to process multiple URLs at once
- Download results to save for later
- Check the console/logs for detailed information
- Test with different types of content (news, blogs, wikis)

---

## 🆘 Need Help?

Check the logs:
- Backend: `api.log` and `scraper.log`
- Frontend: Browser console (F12)

---

**Happy Scraping! 🎉**
