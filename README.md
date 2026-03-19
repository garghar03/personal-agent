# Personal Agent - AI Reminder with WhatsApp Integration

A FastAPI-powered reminder application that uses OpenAI's GPT-4o-mini to parse natural language reminders and sends WhatsApp notifications via Twilio.

## ✨ Features

- **Natural Language Processing** - Parse reminders like "Remind me to call mom at 3pm"
- **WhatsApp Integration** - Send reminders via WhatsApp using Twilio
- **Smart Time Parsing** - Supports multiple formats ("3pm", "15:00", "15:30" etc.)
- **Custom Recipients** - Send reminders to any WhatsApp number
- **Background Scheduler** - Checks reminders every minute automatically
- **Beautiful Chat UI** - Gradient-designed web interface
- **Secure Credentials** - Environment variables, never hardcoded

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone <your-repo-url>
cd personal-agent
python -m venv .venv
.\.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 2. Configure Credentials
```bash
cp .env.example .env
```

Edit `.env` and add:
- **OPENAI_API_KEY** from https://platform.openai.com/api/keys
- **TWILIO_SID** & **TWILIO_AUTH_TOKEN** from https://console.twilio.com
- **WHATSAPP_FROM_NUM** (Twilio sandbox or business number)
- **WHATSAPP_TO_NUM** (your WhatsApp number)

### 3. Run
```bash
python -m uvicorn app:app --host 127.0.0.1 --port 5000
```

Visit: **http://localhost:5000**

## 📝 Usage Examples

```
"Remind me to call mom at 3pm"
→ WhatsApp reminder at 3:00 PM (default number)

"Call john at 2pm, send to +1234567890"  
→ Reminder to specific WhatsApp number

"Daily exercise reminder at 6am"
→ Daily recurring reminder
```

## 📂 Project Structure

```
app.py                  - FastAPI app & web UI
llm_service.py         - OpenAI GPT parsing
notification_service.py - Twilio WhatsApp
scheduler.py           - APScheduler background jobs
reminder_service.py    - Reminder storage
models.py              - Pydantic models
.env.example           - Template for credentials
```

## 🔐 Security

✅ All sensitive keys in `.env` (git-ignored)
✅ `.env.example` shows structure without secrets
✅ `.gitignore` prevents accidental commits
✅ Environment variables only, never hardcoded

## 📦 Dependencies

- FastAPI / Uvicorn
- OpenAI (GPT-4o-mini)
- Twilio
- APScheduler
- python-dotenv

## 🐛 Troubleshooting

**Reminders not sending?**
- Check TWILIO_SID & TWILIO_AUTH_TOKEN
- Verify WhatsApp number joined sandbox
- Check console logs for errors

**Port in use?**
```bash
python -m uvicorn app:app --port 5001
# Or kill existing: Get-Process python | Stop-Process -Force
```

## 📖 API Reference

**POST /chat** - Send reminder
```json
{"message": "Remind me to call mom at 3pm"}
```

Response:
```json
{
  "message": "Reminder set successfully",
  "data": {
    "task": "call mom",
    "time": "15:00",
    "frequency": "",
    "phone_number": "+19179159967"
  }
}
```

## 📄 License

MIT
