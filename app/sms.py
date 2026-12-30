import os
from twilio.rest import Client

# Twilio credentials, read from environment variables
ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER", "")  # Example: "+14155238886"
TO_PHONE_NUMBER = os.environ.get("ALERT_PHONE_NUMBER", "")  # Singapore number with +65 prefix

def emergency(message="🚨 Emergency Alert: Immediate assistance needed!"):
    """
    Sends an SMS alert via Twilio.
    
    :param message: The message to send.
    """
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        
        sms = client.messages.create(
            body=message,
            from_=TWILIO_PHONE_NUMBER,
            to=TO_PHONE_NUMBER
        )
        
        print(f"✅ Emergency SMS sent successfully! SID: {sms.sid}")
        return sms.sid

    except Exception as e:
        print(f"❌ Failed to send SMS: {e}")
        return None