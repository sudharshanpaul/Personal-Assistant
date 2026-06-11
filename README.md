# Personal Assistant Web Application

A full-stack web application that integrates with n8n workflow for an AI-powered assistant with multiple capabilities:

- 🔍 Web Search for live events and current information
- 📧 Google Mail (read, send, mark as read)
- 📅 Google Calendar (create and fetch events)
- 💰 Expense tracking with Google Sheets
- 📝 Google Docs (create, update, read notes)
- ✅ Google Tasks (create, delete, fetch tasks)
- 💬 Chat interface with an AI chatbot

## Project Structure

```
Personal-Assistant/
├── backend/                 # FastAPI backend
│   ├── main.py            # FastAPI application
│   ├── requirements.txt    # Python dependencies
│   └── .env.example       # Environment variables template
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── services/      # API services
│   │   ├── styles/        # CSS files
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── .env.example       # Environment variables template
├── test_webhook.py        # Test script for n8n webhook
└── requirements.txt       # Root project dependencies
```

## Prerequisites

- Python 3.8+
- Node.js 16+ and npm
- n8n instance running with the configured webhook
- API keys for Google services (optional, configured in n8n)

## Backend Setup

### 1. Create virtual environment
```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env and update N8N_WEBHOOK_URL if needed
```

### 4. Run the backend
```bash
# Development mode with auto-reload
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Or directly
python main.py
```

The API will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`

## Frontend Setup

### 1. Install dependencies
```bash
cd frontend
npm install
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env if your backend is on a different URL
```

### 3. Run the development server
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 4. Build for production
```bash
npm run build
```

## API Endpoints

### Chat
- **POST** `/chat` - Send a message to the chatbot
  ```json
  {
    "message": "What is the weather today?",
    "conversation_id": "optional-conversation-id"
  }
  ```

### Conversations
- **GET** `/conversation/{conversation_id}` - Get conversation history
- **GET** `/conversations` - List all conversations
- **POST** `/conversation/clear/{conversation_id}` - Clear a conversation

### Health Check
- **GET** `/` - API health check

## Configuration

### Backend Configuration

The backend reads configuration from environment variables. Key variables:

- `N8N_WEBHOOK_URL`: The URL of your n8n webhook (default: localhost test webhook)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)
- `DEBUG`: Enable debug mode (default: True)

### Frontend Configuration

- `VITE_API_URL`: Backend API URL (default: http://localhost:8000)

## How It Works

1. **User sends a message** through the React frontend chat interface
2. **Frontend makes an API call** to the FastAPI backend
3. **Backend forwards the message** to the n8n webhook
4. **n8n workflow processes** the message using the chatbot and available tools
5. **Response is returned** to the backend from n8n
6. **Backend sends the response** back to the frontend
7. **Chat interface displays** the assistant's response

## Response Handling

The backend's `extract_response_message()` function adapts to different response structures from n8n. It looks for common message fields:
- `message`
- `response`
- `output`
- `data.message`

If your n8n workflow returns a different structure, modify this function in `backend/main.py` to match.

## Testing

### Test the webhook directly
```bash
# Using the included test script
python test_webhook.py

# Or with curl
curl -X POST http://localhost:5678/webhook-test/YOUR-WEBHOOK-ID \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 2+2?"}'
```

### Test the full stack
1. Ensure n8n is running on `http://localhost:5678`
2. Start the backend: `python -m uvicorn main:app --reload`
3. Start the frontend: `npm run dev`
4. Open `http://localhost:3000` in your browser
5. Send a test message

## Deployment

### Backend (Production)
```bash
# Using gunicorn
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000

# Or using Docker
docker build -t personal-assistant-backend .
docker run -p 8000:8000 personal-assistant-backend
```

### Frontend (Production)
```bash
# Build and deploy the dist folder
npm run build

# Serve with a simple HTTP server or your preferred hosting
python -m http.server 3000 -d dist
```

## Troubleshooting

### Backend won't connect to n8n
- Ensure n8n is running on the configured URL
- Check the webhook URL is correct
- Verify firewall/network settings

### Frontend shows "Disconnected"
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify `VITE_API_URL` environment variable

### Messages not being processed
- Check n8n logs for errors
- Verify the n8n workflow is active
- Check the message format matches n8n expectations
- Review browser console and backend logs

## Features

### Current Features
- ✅ Chat interface
- ✅ Conversation history
- ✅ API health check
- ✅ Error handling and display
- ✅ Responsive design

### Potential Enhancements
- Database integration for persistent conversation storage
- User authentication and authorization
- File upload support
- Real-time updates with WebSocket
- Voice input/output
- Message editing and deletion
- Conversation templates/quick actions
- Dark mode toggle

## Support

For issues or questions:
1. Check the logs in backend and browser console
2. Verify all services are running (n8n, backend, frontend)
3. Ensure configuration is correct
