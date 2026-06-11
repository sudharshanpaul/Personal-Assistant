from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import httpx
import logging
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Personal Assistant API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")

# Conversation storage (in production, use a database)
conversations: Dict[str, list] = {}


# Pydantic models
class MessageRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class MessageResponse(BaseModel):
    conversation_id: str
    user_message: str
    assistant_message: str
    timestamp: str
    status: str


class ConversationRequest(BaseModel):
    conversation_id: str


class ConversationResponse(BaseModel):
    conversation_id: str
    messages: list
    created_at: str


# Routes
@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "ok", "message": "Personal Assistant API is running"}


@app.post("/chat", response_model=MessageResponse)
async def chat(request: MessageRequest):
    """
    Send a message to the n8n chatbot workflow via webhook
    
    Args:
        request: MessageRequest containing the user message and optional conversation_id
        
    Returns:
        MessageResponse with the assistant's response
    """
    try:
        conversation_id = request.conversation_id or datetime.now().isoformat()
        user_message = request.message
        
        # Initialize conversation if new
        if conversation_id not in conversations:
            conversations[conversation_id] = []
        
        logger.info(f"Processing message for conversation {conversation_id}: {user_message}")
        
        # Prepare payload for n8n webhook
        payload = {"message": user_message}
        
        # Call n8n webhook
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(N8N_WEBHOOK_URL, json=payload)
            response.raise_for_status()
            
            logger.info(f"N8N response status: {response.status_code}")
            logger.info(f"N8N response content: {response.text}")
            
            n8n_response = response.json()
            logger.info(f"N8N response: {n8n_response}")
        
        # Extract assistant message from n8n response
        assistant_message = extract_response_message(n8n_response)
        
        # Store conversation
        conversations[conversation_id].append({
            "role": "user",
            "content": user_message,
            "timestamp": datetime.now().isoformat()
        })
        conversations[conversation_id].append({
            "role": "assistant",
            "content": assistant_message,
            "timestamp": datetime.now().isoformat()
        })
        
        return MessageResponse(
            conversation_id=conversation_id,
            user_message=user_message,
            assistant_message=assistant_message,
            timestamp=datetime.now().isoformat(),
            status="success"
        )
        
    except httpx.HTTPError as e:
        logger.error(f"HTTP error calling n8n webhook: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error communicating with n8n workflow: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/conversation/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(conversation_id: str):
    """
    Retrieve conversation history
    
    Args:
        conversation_id: The ID of the conversation to retrieve
        
    Returns:
        ConversationResponse with all messages in the conversation
    """
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    return ConversationResponse(
        conversation_id=conversation_id,
        messages=conversations[conversation_id],
        created_at=conversations[conversation_id][0]["timestamp"] if conversations[conversation_id] else datetime.now().isoformat()
    )


@app.post("/conversation/clear/{conversation_id}")
async def clear_conversation(conversation_id: str):
    """Clear conversation history"""
    if conversation_id in conversations:
        del conversations[conversation_id]
        return {"status": "success", "message": f"Conversation {conversation_id} cleared"}
    return {"status": "not_found", "message": f"Conversation {conversation_id} not found"}


@app.get("/conversations")
async def list_conversations():
    """List all active conversations"""
    return {
        "count": len(conversations),
        "conversations": list(conversations.keys())
    }


def extract_response_message(n8n_response: Any) -> str:
    """
    Extract the assistant message from n8n webhook response
    
    This function adapts to the structure returned by your n8n workflow.
    Handles various response formats including arrays and nested structures.
    """
    # Handle list response (array of objects)
    if isinstance(n8n_response, list):
        if len(n8n_response) > 0:
            first_item = n8n_response[0]
            if isinstance(first_item, dict):
                # Try to find output in the first item
                if "output" in first_item:
                    return str(first_item["output"])
                elif "message" in first_item:
                    return str(first_item["message"])
                elif "response" in first_item:
                    return str(first_item["response"])
                # If nothing specific, convert the dict to string
                return str(first_item)
        return str(n8n_response)
    
    if isinstance(n8n_response, dict):
        # Try common response structures
        if "output" in n8n_response:
            return str(n8n_response["output"])
        elif "message" in n8n_response:
            return str(n8n_response["message"])
        elif "response" in n8n_response:
            return str(n8n_response["response"])
        # If it's a nested structure, try to find text content
        elif "data" in n8n_response:
            if isinstance(n8n_response["data"], dict):
                if "message" in n8n_response["data"]:
                    return str(n8n_response["data"]["message"])
                elif "output" in n8n_response["data"]:
                    return str(n8n_response["data"]["output"])
                return str(n8n_response["data"])
            return str(n8n_response["data"])
    
    return str(n8n_response)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
