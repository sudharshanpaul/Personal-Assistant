# Architecture and Integration Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   Personal Assistant                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────┐      ┌──────────────────────────┐ │
│  │   React Frontend     │      │    FastAPI Backend       │ │
│  │  (Port 3000)         │◄────►│   (Port 8000)            │ │
│  │                      │      │                          │ │
│  │ • Chat Interface     │      │ • Message Router         │ │
│  │ • Conversation Mgmt  │      │ • Conversation Storage   │ │
│  │ • Error Display      │      │ • n8n Integration       │ │
│  │ • Status Indicators  │      │ • Request Validation     │ │
│  └──────────────────────┘      └──────────────────────────┘ │
│           │                              │                   │
│           └──────────────────┬───────────┘                   │
│                              │                               │
│                              │ (HTTP POST)                   │
│                              ▼                               │
│                    ┌──────────────────────┐                  │
│                    │   n8n Workflow       │                  │
│                    │  (Webhook Trigger)   │                  │
│                    │                      │                  │
│                    │ ┌──────────────────┐ │                  │
│                    │ │ Agentic Chatbot  │ │                  │
│                    │ │     (LLM)        │ │                  │
│                    │ └──────────────────┘ │                  │
│                    │                      │                  │
│                    │ Tools Available:     │                  │
│                    │ • Web Search       │ │                  │
│                    │ • Google Mail      │ │                  │
│                    │ • Google Calendar  │ │                  │
│                    │ • Google Sheets    │ │                  │
│                    │ • Google Docs      │ │                  │
│                    │ • Google Tasks     │ │                  │
│                    │ • Calculator       │ │                  │
│                    └──────────────────────┘                  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### Message Processing Pipeline

1. **User Input** → React Chat Interface
2. **API Call** → FastAPI Backend (`POST /chat`)
3. **Message Forwarding** → n8n Webhook
4. **Workflow Processing** → n8n Agentic Chatbot
   - Analyzes message
   - Selects appropriate tools
   - Executes tool actions (search, mail, calendar, etc.)
   - Generates response
5. **Response Handling** → FastAPI Backend
6. **Storage & Return** → React Frontend
7. **Display** → Chat Interface

## Component Responsibilities

### Frontend (React)
- **ChatInterface.jsx**: Main UI component
  - Manages message display
  - Handles user input
  - Displays loading/error states
  - Manages conversation state

- **api.js Service**: Backend communication
  - Sends messages to backend
  - Fetches conversation history
  - Manages API endpoints
  - Handles errors

### Backend (FastAPI)
- **main.py**: Core application logic
  - Receives messages from frontend
  - Forwards to n8n webhook
  - Parses n8n responses
  - Manages conversation storage
  - Provides conversation history API
  - Health checks and monitoring

## n8n Workflow Integration

### Webhook Endpoint
- **URL**: Configured in backend `.env`
- **Method**: POST
- **Request Format**:
  ```json
  {
    "message": "user message text"
  }
  ```

### Expected Response
The n8n workflow should return:
- Response message from the chatbot
- Can be nested in various structures (handled by `extract_response_message()`)

### Available Tools in n8n
1. **Web Search**
   - Real-time information
   - Current events
   - Market data

2. **Google Mail**
   - Read emails
   - Send emails
   - Mark as read

3. **Google Calendar**
   - Create events
   - Fetch events
   - Manage schedule

4. **Google Sheets** (Expense Tracking)
   - Add expenses
   - Calculate totals
   - Generate reports

5. **Google Docs** (Note Taking)
   - Create documents
   - Update notes
   - Read documents

6. **Google Tasks**
   - Create tasks
   - Delete tasks
   - Fetch task lists

## Development Workflow

### Adding New Features

#### Frontend
1. Create new component in `src/components/`
2. Add styling in `src/styles/`
3. Update `api.js` if new API calls needed
4. Import and use in `App.jsx` or other components

#### Backend
1. Add new route in `main.py`
2. Create request/response models in `main.py` (or separate models.py)
3. Implement endpoint logic
4. Test with curl or API docs (`/docs`)

#### n8n Workflow
1. Add new nodes for tool integrations
2. Update message parsing logic
3. Test webhook with new response format
4. Update `extract_response_message()` if needed

### Testing Strategy

1. **Unit Tests**: Test individual functions
2. **Integration Tests**: Test API endpoints
3. **End-to-End Tests**: Full workflow testing
4. **Manual Testing**: Test via UI

## Deployment Architecture

### Development
```
Local Machine
├── Frontend (npm run dev)
├── Backend (uvicorn --reload)
└── n8n (localhost:5678)
```

### Docker Compose
```
Docker Compose
├── Frontend Container
├── Backend Container
└── (n8n runs separately)
```

### Production
```
Cloud Platform (AWS/GCP/Azure/Heroku)
├── Frontend (Static Hosting/CDN)
├── Backend (Container/VM)
├── Database (PostgreSQL/MongoDB)
└── n8n (Separate n8n Instance)
```

## Security Considerations

1. **Input Validation**: All user inputs validated
2. **Error Handling**: No sensitive data in error messages
3. **CORS**: Configured for specific origins
4. **Secrets**: Store API keys in environment variables
5. **Authentication**: Can be added via JWT tokens
6. **Rate Limiting**: Should be implemented in production

## Performance Optimization

1. **Async Processing**: FastAPI uses async/await
2. **Conversation Caching**: In-memory storage (upgrade to database)
3. **Frontend Optimization**: Code splitting with Vite
4. **Message Streaming**: Can implement WebSocket for real-time updates
5. **Response Caching**: Cache common queries

## Monitoring & Logging

### Backend
- Request/response logging
- Error tracking
- Performance metrics
- n8n webhook latency

### Frontend
- API call logging
- Error boundary implementation
- User interaction tracking
- Performance monitoring

## Future Enhancements

1. **Database Integration**: Persistent conversation storage
2. **User Authentication**: Multi-user support
3. **File Uploads**: Support document uploads
4. **Voice Interface**: Speech input/output
5. **Real-time Updates**: WebSocket integration
6. **Analytics**: Usage metrics and insights
7. **Caching**: Redis for performance
8. **Message Streaming**: Server-sent events (SSE)
