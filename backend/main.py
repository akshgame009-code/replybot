from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="ReplyBot", description="AI Chatbot SaaS for Indian small businesses")

# OpenRouter configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
# Using the free Nvidia model mentioned in the conversation
OPENROUTER_MODEL = "nvidia/nemotron-3-super-120b-a12b:free"

# In-memory storage for demo (in production, use a database)
businesses = {}
# Session memory: store conversation history per user
# Format: {user_id: [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}
sessions = {}

# Mount frontend static files
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "../frontend")), name="static")

def get_ai_response(user_id, message):
    """Get AI response from OpenRouter with session memory"""
    # Initialize session if not exists
    if user_id not in sessions:
        sessions[user_id] = []
    
    # Add user message to session
    sessions[user_id].append({"role": "user", "content": message})
    
    # Prepare messages for OpenRouter (include system message for context)
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant for Indian small businesses. Respond in Hindi or English as appropriate, keeping responses concise and helpful for customer service scenarios."
        }
    ]
    # Add conversation history (last 10 messages to avoid too long context)
    messages.extend(sessions[user_id][-10:])
    
    # Call OpenRouter API
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "max_tokens": 500,
        "temperature": 0.7
    }
    
    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        ai_message = result["choices"][0]["message"]["content"]
        
        # Add AI response to session
        sessions[user_id].append({"role": "assistant", "content": ai_message})
        
        return ai_message
    except Exception as e:
        print(f"Error calling OpenRouter: {e}")
        return "Maaf kijiye, teknikal problem ke karan mein abhi javab nahi de sakta. Kripya thodi der baad phir koshish kijiye."

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Serve the main dashboard"""
    frontend_path = os.path.join(os.path.dirname(__file__), "../frontend/index.html")
    with open(frontend_path, "r") as f:
        content = f.read()
    return HTMLResponse(content=content)

@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    """Handle incoming WhatsApp messages and generate AI replies"""
    try:
        data = await request.json()
        print(f"Received WhatsApp webhook: {json.dumps(data, indent=2)}")
        
        # Extract message details (this structure depends on WhatsApp API format)
        # For WhatsApp Cloud API, the structure is different. We'll handle a common format.
        # Adjust based on your WhatsApp provider's webhook format.
        
        # Placeholder extraction - you'll need to adapt this to your actual webhook format
        if "entry" in data:
            # Handle WhatsApp Cloud API format
            for entry in data["entry"]:
                for change in entry.get("changes", []):
                    if change.get("field") == "messages":
                        value = change.get("value", {})
                        for message in value.get("messages", []):
                            if message.get("type") == "text":
                                user_id = message["from"]  # WhatsApp number
                                user_message = message["text"]["body"]
                                
                                # Get AI response
                                ai_response = get_ai_response(user_id, user_message)
                                
                                # In a real implementation, you would send this via WhatsApp API
                                # For now, we'll just log it and return success
                                print(f"Sending to {user_id}: {ai_response}")
                                
                                # Here you would call WhatsApp API to send the message
                                # send_whatsapp_message(user_id, ai_response)
        
        return JSONResponse(content={"status": "processed"})
    except Exception as e:
        print(f"Error processing WhatsApp webhook: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/webhook/instagram")
async def instagram_webhook(request: Request):
    """Handle incoming Instagram messages and generate AI replies"""
    try:
        data = await request.json()
        print(f"Received Instagram webhook: {json.dumps(data, indent=2)}")
        
        # Similar extraction logic for Instagram would go here
        # For now, we'll just acknowledge receipt
        
        return JSONResponse(content={"status": "processed"})
    except Exception as e:
        print(f"Error processing Instagram webhook: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/health")
async def health_check():
    return JSONResponse(content={"status": "healthy"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))