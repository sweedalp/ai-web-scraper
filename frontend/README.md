# AI Web Scraper Frontend

Modern, responsive React frontend for the AI Web Scraper & Summarizer application.

## 🚀 Features

- **Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices
- **Real-time Loading States** - Animated loading indicators with cursor activity
- **Single & Batch Processing** - Process one or multiple URLs at once
- **Multiple Summary Styles** - Choose between concise, detailed, or bullet point summaries
- **Structured Summaries** - Get comprehensive analysis with multiple perspectives
- **Error Handling** - Clear error messages and graceful degradation
- **Download Results** - Export summaries as JSON files

## 🛠️ Tech Stack

- **React 18** - Modern React with hooks
- **Vite** - Lightning-fast build tool
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client for API requests
- **React Icons** - Beautiful icon library

## 📦 Installation

1. **Navigate to the frontend directory:**
   ```powershell
   cd frontend
   ```

2. **Install dependencies:**
   ```powershell
   npm install
   ```

3. **Create environment file:**
   ```powershell
   cp .env.example .env
   ```

4. **Edit `.env` if needed:**
   ```
   VITE_API_URL=http://localhost:5000
   ```

## 🎯 Usage

### Development Mode

Start the development server:
```powershell
npm run dev
```

The app will be available at `http://localhost:3000`

### Build for Production

Build the production bundle:
```powershell
npm run build
```

Preview the production build:
```powershell
npm run preview
```

## 🔧 Configuration

### API Endpoint

The frontend connects to the Flask backend API. By default, it uses:
- Development: `http://localhost:5000`
- Can be configured in `.env` file

### Proxy Setup

Vite is configured to proxy `/api` requests to the backend in development mode (see `vite.config.js`).

## 📱 Responsive Breakpoints

The application is fully responsive with Tailwind CSS breakpoints:
- **sm**: 640px (mobile landscape)
- **md**: 768px (tablet)
- **lg**: 1024px (desktop)
- **xl**: 1280px (large desktop)

## 🎨 Components

### Header
Navigation bar with branding and links

### URLInput
Form component for entering URLs and selecting summary options
- Single/batch mode toggle
- Multiple summary style options
- Structured summary toggle
- Add/remove URL inputs

### LoadingSpinner
Animated loading indicator with:
- Spinning rings animation
- Bouncing dots
- Status messages
- Cursor activity indicator

### SummaryResult
Displays processing results with:
- Metadata (word counts, tokens)
- Success/error states
- Formatted summaries
- Download functionality
- Batch results view

## 🎭 Animations

The app includes several smooth animations:
- **Fade In** - Content entrance
- **Spin** - Loading indicators
- **Bounce** - Loading dots
- **Pulse** - Status indicators
- **Hover Effects** - Interactive elements

## 🔌 API Integration

The frontend communicates with the Flask backend through REST API endpoints:

### Single URL
```javascript
POST /api/scrape
{
  "url": "https://example.com",
  "summary_style": "concise",
  "structured": false
}
```

### Batch URLs
```javascript
POST /api/scrape-batch
{
  "urls": ["url1", "url2"],
  "summary_style": "concise"
}
```

## 🎨 Tailwind Customization

Custom theme extensions in `tailwind.config.js`:
- Primary color palette
- Custom animations (slow spin, slow pulse)
- Extended spacing and sizing

Custom CSS classes in `index.css`:
- `.btn-primary` - Primary button style
- `.btn-secondary` - Secondary button style
- `.input-field` - Input field style
- `.card` - Card container style
- `.badge-*` - Badge variants

## 📊 State Management

The app uses React hooks for state management:
- `useState` - Component state
- `useEffect` - Side effects (API health check)
- Props - Component communication

## 🐛 Error Handling

Comprehensive error handling:
- API connection errors
- Network failures
- Validation errors
- Backend errors
- User-friendly error messages

## 🔒 Security

- CORS enabled for API communication
- Input validation
- Sanitized URL inputs
- No sensitive data stored in frontend

## 📈 Performance

Optimizations:
- Vite for fast development and builds
- Code splitting (automatic with Vite)
- Lazy loading potential
- Optimized bundle size

## 🎯 Future Enhancements

Potential improvements:
- [ ] Dark mode toggle
- [ ] History of previous scrapes
- [ ] Save favorites
- [ ] Export to multiple formats (PDF, Markdown)
- [ ] Real-time progress updates
- [ ] URL validation preview
- [ ] Share results functionality

## 🤝 Development

### Project Structure
```
frontend/
├── public/              # Static assets
├── src/
│   ├── components/      # React components
│   │   ├── Header.jsx
│   │   ├── URLInput.jsx
│   │   ├── SummaryResult.jsx
│   │   └── LoadingSpinner.jsx
│   ├── services/        # API services
│   │   └── api.js
│   ├── App.jsx          # Main app component
│   ├── main.jsx         # Entry point
│   └── index.css        # Global styles
├── index.html           # HTML template
├── package.json         # Dependencies
├── vite.config.js       # Vite configuration
├── tailwind.config.js   # Tailwind configuration
└── postcss.config.js    # PostCSS configuration
```

### Code Style
- Functional components with hooks
- ES6+ syntax
- JSX for component templates
- Tailwind for styling (utility-first)

## 📝 Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## 🆘 Troubleshooting

### Backend Connection Issues
Make sure the Flask backend is running:
```powershell
# In the root directory
python app.py
```

### Port Already in Use
Change the port in `vite.config.js`:
```javascript
server: {
  port: 3001, // Change this
}
```

### Build Errors
Clear node_modules and reinstall:
```powershell
Remove-Item node_modules -Recurse -Force
npm install
```

## 📄 License

This project is for educational purposes.

---

**Built with ❤️ using React, Tailwind CSS, and Vite**
