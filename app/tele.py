import os
import requests

# Telegram Bot API Info
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")  # Group ID
MESSAGE_THREAD_ID = 2  # Topic ID (Notification Thread)

def send_telegram_alert(someone, message_text):
    """Send a Telegram alert to the 'Notification' topic in the supergroup."""
    
    message = f"🚨 ALERT: {someone} fell!\n📩 Message: {message_text}"
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    
    data = {
        "chat_id": TELEGRAM_CHAT_ID,
        "message_thread_id": MESSAGE_THREAD_ID,  # Ensures message goes to the "Notification" topic
        "text": message
    }
    
    response = requests.post(url, data=data)
    