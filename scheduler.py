from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import logging
from reminder_service import get_reminders
from notification_service import send_whatsapp

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()

def convert_time_format(time_str):
    """Convert time from various formats (3pm, 15:00, 3:00pm) to 24-hour HH:MM format"""
    time_str = time_str.lower().strip()
    
    try:
        # Try parsing common formats
        for fmt in ["%I:%M%p", "%I%p", "%H:%M"]:
            try:
                dt = datetime.strptime(time_str, fmt)
                return dt.strftime("%H:%M")
            except ValueError:
                continue
        
        # If nothing matched, try simple parsing for "3pm" format
        if "pm" in time_str or "am" in time_str:
            time_str = time_str.replace("am", "").replace("pm", "").strip()
            is_pm = "pm" in time_str.lower()
            
            if ":" in time_str:
                hour, minute = time_str.split(":")
            else:
                hour = time_str
                minute = "0"
            
            hour = int(hour.strip())
            minute = int(minute.strip())
            
            if is_pm and hour != 12:
                hour += 12
            elif not is_pm and hour == 12:
                hour = 0
            
            return f"{hour:02d}:{minute:02d}"
    except Exception as e:
        logger.error(f"Error parsing time '{time_str}': {e}")
    
    return None

def check_reminders():
    now = datetime.now().strftime("%H:%M")
    logger.info(f"Checking reminders at {now}")
    
    for idx, r in enumerate(get_reminders()):
        reminder_time = convert_time_format(r["time"])
        logger.debug(f"Reminder {idx}: {r['task']} at {r['time']} (converted to {reminder_time})")
        
        if reminder_time and reminder_time == now:
            try:
                phone_number = r.get("phone_number")
                logger.info(f"Sending reminder for: {r['task']} to {phone_number or 'default number'}")
                send_whatsapp(r["task"], phone_number=phone_number)
                logger.info(f"Successfully sent reminder for: {r['task']}")
            except Exception as e:
                logger.error(f"Failed to send reminder: {e}", exc_info=True)

def start_scheduler():
    scheduler.add_job(check_reminders, "interval", minutes=1)
    scheduler.start()
    logger.info("Scheduler started. Checking reminders every minute.")