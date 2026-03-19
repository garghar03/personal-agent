import os
import json
import logging
from dotenv import load_dotenv
from openai import OpenAI

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Suppress verbose logging from openai and httpx
logging.getLogger("openai").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

# Load environment variables from .env file
load_dotenv()

# Get OpenAI API key from environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError(
        "Missing OpenAI API key. Please set OPENAI_API_KEY in your .env file. "
        "Get it from https://platform.openai.com/api/keys"
    )

logger.info(f"Using API key ending with: ...{api_key[-10:]}")

client = OpenAI(api_key=api_key)

def parse_reminder(message: str):
    prompt = f"""
    Extract reminder details from:
    "{message}"

    Return JSON with these fields:
    - task: what needs to be reminded (string)
    - time: when to send reminder in 24hr format like "15:30" or "3pm" (string)
    - frequency: how often to repeat, empty string if not mentioned (string)
    - phone_number: WhatsApp number to send to (with + prefix), or empty string to use default (string)

    Example outputs:
    {{"task": "call mom", "time": "3pm", "frequency": "", "phone_number": ""}}
    {{"task": "meeting with john", "time": "14:00", "frequency": "daily", "phone_number": "+1234567890"}}

    Return only valid JSON, no markdown:
    {{
      "task": "",
      "time": "",
      "frequency": "",
      "phone_number": ""
    }}
    """

    logger.info(f"[LLM] Calling OpenAI API with message: '{message}'")
    logger.info(f"[LLM] Model: gpt-4o-mini")
    logger.info(f"[LLM] Prompt:\n{prompt}")
    
    try:
        logger.info("[LLM] Sending request to OpenAI...")
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        
        logger.info(f"[LLM] Response received successfully")
        logger.info(f"[LLM] Status: Success")
        
        content = response.choices[0].message.content
        logger.info(f"[LLM] Raw content from API:\n{content}")
        
        # Strip markdown code blocks if present
        if content.startswith("```"):
            # Remove ```json and ``` wrapping
            content = content.replace("```json", "").replace("```", "").strip()
            logger.info(f"[LLM] After stripping markdown:\n{content}")
        
        parsed = json.loads(content)
        logger.info(f"[LLM] Parsed JSON: {parsed}")
        return parsed
        
    except Exception as e:
        logger.error(f"[LLM] ERROR: {type(e).__name__}: {str(e)}", exc_info=True)
        raise