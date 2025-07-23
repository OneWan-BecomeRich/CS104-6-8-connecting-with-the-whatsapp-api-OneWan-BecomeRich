import time
import requests
import RPi.GPIO as GPIO # Import Raspberry Pi GPIO library
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN) # Set General Purpose Input Output (GPIO) Pin 4 (position 7) to be an input pin and set initial value to be pulled low (off) 

# Global variable for sector name
sector_name = "Emergency Alert System"

def send_alert():
    """
    Function to send a WhatsApp alert message
    """
    # WhatsApp Business API endpoint
    url = "https://graph.facebook.com/v17.0/YOUR_PHONE_NUMBER_ID/messages"
    
    # WhatsApp Token (in a real application, this should be stored securely)
    token = "YOUR_WHATSAPP_ACCESS_TOKEN"
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Message payload
    data = {
        "messaging_product": "whatsapp",
        "to": "YOUR_RECIPIENT_PHONE_NUMBER",
        "type": "text",
        "text": {
            "body": f"Alert from {sector_name}: Emergency button has been pressed!"
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            print("WhatsApp message sent successfully!")
            return True
        else:
            print(f"Failed to send WhatsApp message. Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")
        return False

button_pressed = False

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone has pressed the alert button!")
        send_alert()  # Call the send_alert function
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW and button_pressed:
        button_pressed = False

    time.sleep(0.1)


