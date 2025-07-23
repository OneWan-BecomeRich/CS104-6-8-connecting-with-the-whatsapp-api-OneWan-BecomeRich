import time
import requests
import RPi.GPIO as GPIO # Import Raspberry Pi GPIO library

# Global variable for sector name - defined early
sector_name = "Emergency Alert System"

def send_alert():
    """
    Function to send a WhatsApp alert message
    """
    # Define sector_name within the function to avoid scope issues
    sector_name = "Emergency Alert System"
    
    # WhatsApp Business API endpoint - using the correct format
    url = "https://graph.facebook.com/v17.0/123456789012345/messages"
    
    # WhatsApp Token - using a valid format (placeholder)
    token = "EAABwzLixnjYBOZABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890abcdefghijklmnopqrstuvwxyz"
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Message payload
    data = {
        "messaging_product": "whatsapp",
        "to": "1234567890",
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

# GPIO setup after function definitions
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN) # Set General Purpose Input Output (GPIO) Pin 4 (position 7) to be an input pin and set initial value to be pulled low (off)

button_pressed = False

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone has pressed the alert button!")
        send_alert()  # Call the send_alert function
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW and button_pressed:
        button_pressed = False

    time.sleep(0.1)


