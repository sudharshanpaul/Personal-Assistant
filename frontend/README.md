# Frontend - React Chat Application

React frontend for Personal Assistant web application.

## Features

- 💬 Real-time chat interface
- 🔄 Conversation management
- 🎨 Modern, responsive UI
- 🌐 Integrates with FastAPI backend
- ⚡ Built with Vite for fast development

## Project Structure

```
src/
├── components/
│   └── ChatInterface.jsx    # Main chat component
├── services/
│   └── api.js              # API communication layer
├── styles/
│   └── ChatInterface.css    # Chat styles
├── App.jsx                 # Root component
├── App.css                 # App styles
├── index.css               # Global styles
└── main.jsx                # Entry point

index.html                  # HTML template
vite.config.js             # Vite configuration
package.json               # Dependencies and scripts
```

## Installation & Setup

### Install dependencies
```bash
npm install
```

### Configure environment
```bash
cp .env.example .env
# Update VITE_API_URL if backend is on different URL
```

### Run development server
```bash
npm run dev
```

Access at `http://localhost:3000`

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Components

### ChatInterface
Main chat component with:
- Message display
- Input field
- API communication
- Conversation management
- Error handling
- Status indicators

**Props**: None (uses React hooks)

**Features**:
- Auto-scroll to latest message
- API health check on mount
- Error display
- Loading states
- Clear conversation button

## Services

### api.js
Axios-based API client for backend communication.

**Methods**:
- `sendMessage(message, conversationId)` - Send chat message
- `getConversation(conversationId)` - Fetch conversation
- `listConversations()` - List all conversations
- `clearConversation(conversationId)` - Clear conversation
- `healthCheck()` - Check API status

## Styling

### ChatInterface.css
Modern gradient-based design with:
- Clean message bubbles
- Responsive layout
- Smooth animations
- Status badges
- Error messages
- Mobile-optimized

### Color Scheme
- Primary: Purple gradient (#667eea to #764ba2)
- Secondary: Light gray (#f5f5f5)
- Text: Dark gray (#333)
- Accent: Green for success, Red for errors

## API Integration

The frontend communicates with the backend API:

```
POST /chat         - Send message
GET /conversation  - Fetch history
POST /conversation/clear - Clear chat
GET /conversations - List all chats
GET /             - Health check
```

## Error Handling

- Connection errors display status badge
- Failed requests show error messages
- API unavailability prevents sending
- Graceful fallback UI

## Responsive Design

- Works on desktop (800px+)
- Optimized for tablets
- Mobile-friendly layout
- Touch-friendly buttons

## Build for Production

```bash
npm run build
```

Creates optimized `dist/` folder.

### Deployment Options
1. **Static Hosting**: Deploy `dist/` to GitHub Pages, Vercel, Netlify
2. **Express/Node Server**: Serve with custom backend
3. **Docker**: Containerize for cloud deployment

## Configuration

### Environment Variables
```
VITE_API_URL=http://localhost:8000
```

### Vite Config
- Port: 3000
- Auto-open browser on dev
- Source maps disabled in production

## Dependencies

- **react**: UI framework
- **react-dom**: React DOM rendering
- **axios**: HTTP client
- **vite**: Build tool

## Development Tips

1. **API Integration**: Check browser console for network requests
2. **Debugging**: Use React DevTools browser extension
3. **Styling**: Edit ChatInterface.css for UI changes
4. **API Changes**: Update api.js service methods
5. **New Features**: Create new components in `src/components/`

## Future Enhancements

- [ ] Message persistence with IndexedDB
- [ ] Dark mode toggle
- [ ] Voice input/output
- [ ] File upload support
- [ ] Message search
- [ ] User authentication UI
- [ ] Conversation bookmarks
- [ ] Export conversations
- [ ] Keyboard shortcuts
- [ ] Message reactions/feedback

## Browser Support

- Chrome/Chromium: ✅
- Firefox: ✅
- Safari: ✅
- Edge: ✅
- IE11: ❌

## Performance

- Code splitting with Vite
- Lazy loading of images
- Optimized CSS
- Efficient re-renders with React.memo (when needed)

## Troubleshooting

### "Cannot connect to backend"
- Verify backend running on port 8000
- Check VITE_API_URL in .env
- Review CORS settings in backend

### Messages not sending
- Check network tab in DevTools
- Verify API endpoint is correct
- Check backend logs

### Styling issues
- Clear browser cache
- Rebuild with `npm run build`
- Check CSS file imports

## License

MIT
