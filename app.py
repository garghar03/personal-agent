from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from models import ChatRequest
from llm_service import parse_reminder
from reminder_service import save_reminder
from scheduler import start_scheduler
import logging
import sys

# Configure logging to show everything
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)
logger.info("🚀 App initialized - logging configured")

app = FastAPI()

start_scheduler()

@app.get("/", response_class=HTMLResponse)
def get_ui():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Reminder Chat</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                padding: 20px;
            }
            
            .container {
                width: 100%;
                max-width: 500px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
                display: flex;
                flex-direction: column;
                height: 600px;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 12px 12px 0 0;
                text-align: center;
            }
            
            .header h1 {
                font-size: 24px;
                margin-bottom: 5px;
            }
            
            .header p {
                font-size: 14px;
                opacity: 0.9;
            }
            
            .messages {
                flex: 1;
                overflow-y: auto;
                padding: 20px;
                background: #f8f9fa;
            }
            
            .message {
                margin-bottom: 15px;
                display: flex;
                align-items: flex-end;
                gap: 10px;
            }
            
            .message.user {
                justify-content: flex-end;
            }
            
            .message-content {
                max-width: 70%;
                padding: 12px 16px;
                border-radius: 12px;
                word-wrap: break-word;
            }
            
            .message.bot .message-content {
                background: #e9ecef;
                color: #333;
            }
            
            .message.user .message-content {
                background: #667eea;
                color: white;
            }
            
            .input-area {
                padding: 20px;
                border-top: 1px solid #e9ecef;
                display: flex;
                gap: 10px;
            }
            
            input {
                flex: 1;
                padding: 12px 16px;
                border: 1px solid #ddd;
                border-radius: 8px;
                font-size: 14px;
                font-family: inherit;
            }
            
            input:focus {
                outline: none;
                border-color: #667eea;
                box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1);
            }
            
            button {
                padding: 12px 24px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-weight: 600;
                font-size: 14px;
                transition: transform 0.2s;
            }
            
            button:hover {
                transform: translateY(-2px);
            }
            
            button:active {
                transform: translateY(0);
            }
            
            .loading {
                display: none;
                color: #667eea;
                font-style: italic;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🕐 Reminder Chat</h1>
                <p>Set reminders with natural language</p>
            </div>
            
            <div class="messages" id="messages">
                <div class="message bot">
                    <div class="message-content">
                        Hi! Tell me when you want to be reminded about something.
                    </div>
                </div>
            </div>
            
            <div class="input-area">
                <input 
                    type="text" 
                    id="chatInput" 
                    placeholder="e.g., 'Remind me to call mom at 3pm'"
                    onkeypress="if(event.key === 'Enter') sendMessage()"
                />
                <button onclick="sendMessage()">Send</button>
            </div>
        </div>
        
        <script>
            async function sendMessage() {
                const input = document.getElementById('chatInput');
                const message = input.value.trim();
                
                if (!message) return;
                
                // Add user message to chat
                addMessage(message, 'user');
                input.value = '';
                
                try {
                    // Send to backend
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ message: message })
                    });
                    
                    let data;
                    const contentType = response.headers.get('content-type');
                    
                    if (contentType && contentType.includes('application/json')) {
                        data = await response.json();
                    } else {
                        const text = await response.text();
                        addMessage('Server error: ' + text.substring(0, 100), 'bot');
                        return;
                    }
                    
                    if (response.ok) {
                        // Show success message
                        const reminder = data.data;
                        const botMessage = `Reminder set!\nTask: ${reminder.task}\nTime: ${reminder.time}\nFrequency: ${reminder.frequency || 'Once'}`;
                        addMessage(botMessage, 'bot');
                    } else {
                        addMessage('Error: ' + (data.detail || 'Unknown error'), 'bot');
                    }
                } catch (error) {
                    addMessage('Error: ' + error.message, 'bot');
                }
            }
            
            function addMessage(text, sender) {
                const messagesDiv = document.getElementById('messages');
                const messageEl = document.createElement('div');
                messageEl.className = 'message ' + sender;
                
                const content = document.createElement('div');
                content.className = 'message-content';
                content.textContent = text;
                
                messageEl.appendChild(content);
                messagesDiv.appendChild(messageEl);
                
                // Scroll to bottom
                messagesDiv.scrollTop = messagesDiv.scrollHeight;
            }
        </script>
    </body>
    </html>
    """

@app.post("/chat")
def chat(request: ChatRequest):
    import sys
    
    print("\n" + "="*70, file=sys.stdout, flush=True)
    print("CHAT ENDPOINT CALLED", file=sys.stdout, flush=True)
    print("="*70, file=sys.stdout, flush=True)
    
    try:
        print(f"[ENDPOINT] Received message: {request.message}", file=sys.stdout, flush=True)
        
        print(f"[ENDPOINT] Calling parse_reminder...", file=sys.stdout, flush=True)
        parsed = parse_reminder(request.message)
        print(f"[ENDPOINT] parse_reminder returned: {parsed}", file=sys.stdout, flush=True)
        
        print(f"[ENDPOINT] Saving reminder...", file=sys.stdout, flush=True)
        save_reminder(parsed)
        print(f"[ENDPOINT] Reminder saved", file=sys.stdout, flush=True)

        response_data = {
            "message": "Reminder set successfully",
            "data": parsed
        }
        
        print(f"[ENDPOINT] Returning response: {response_data}", file=sys.stdout, flush=True)
        print("="*70, file=sys.stdout, flush=True)
        
        return response_data
        
    except Exception as e:
        print(f"[ENDPOINT] EXCEPTION CAUGHT", file=sys.stdout, flush=True)
        print(f"[ENDPOINT] Exception type: {type(e).__name__}", file=sys.stdout, flush=True)
        print(f"[ENDPOINT] Exception message: {str(e)}", file=sys.stdout, flush=True)
        import traceback
        traceback.print_exc(file=sys.stdout)
        sys.stdout.flush()
        
        raise HTTPException(
            status_code=400,
            detail=f"Error processing reminder: {str(e)}"
        )