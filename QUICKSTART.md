# Quick Start Guide

Get the Personal Assistant running in minutes!

## Prerequisites
- Python 3.8+
- Node.js 16+
- n8n running on `http://localhost:5678`

## Option 1: Quick Setup (5 minutes)

### Terminal 1 - Backend
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Backend runs at: `http://localhost:8000`

### Terminal 2 - Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:3000`

### Terminal 3 - Test (Optional)
```bash
python test_webhook.py
```

## Option 2: Docker Deployment

### Prerequisites
- Docker & Docker Compose

### Run everything
```bash
docker-compose up
```

Services:
- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`

## Configuration

### Update N8N Webhook URL
1. Get your webhook URL from n8n
2. Update `backend/.env`:
   ```
   N8N_WEBHOOK_URL=your-webhook-url
   ```

### Update API URL (if needed)
1. Edit `frontend/.env`:
   ```
   VITE_API_URL=http://localhost:8000
   ```

## Testing the Workflow

### 1. Direct Webhook Test
```bash
curl -X POST http://localhost:5678/webhook-test/YOUR-ID \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'
```

### 2. Via Backend API
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 2+2?"}'
```

### 3. Via Frontend
Open `http://localhost:3000` and type a message

## Common Issues

| Issue | Solution |
|-------|----------|
| "Cannot connect to backend" | Check backend is running on 8000 |
| "n8n webhook not responding" | Verify webhook URL and n8n is running |
| "Port already in use" | Change port in vite.config.js or main.py |
| "npm install fails" | Delete node_modules, run `npm install` again |

## Environment Files

### Backend (.env)
```
N8N_WEBHOOK_URL=http://localhost:5678/webhook-test/YOUR-ID
HOST=0.0.0.0
PORT=8000
DEBUG=True
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## Next Steps

1. **Customize n8n workflow** - Add more tools and capabilities
2. **Set up database** - Move from in-memory to persistent storage
3. **Add authentication** - Implement user login
4. **Deploy** - Host on cloud platform
5. **Monitor** - Set up logging and alerts

## Documentation

- [Main README](README.md) - Full project documentation
- [Backend README](backend/README.md) - API documentation
- [Frontend README](frontend/README.md) - UI component docs

## Support

Check logs:
```bash
# Backend logs
# Watch terminal where you ran uvicorn

# Frontend logs  
# Open browser DevTools (F12) > Console tab

# n8n logs
# Check n8n instance console
```
