#!/usr/bin/env python3
import requests

def send_alert():
    """
    Function to send a WhatsApp alert message
    """
    # Define sector_name within the function to avoid scope issues
    sector_name = "Emergency Alert System"
    
    # WhatsApp API endpoint - using the working dev.stedi.me endpoint
    url = 'https://dev.stedi.me/sendtext?whatsApp=true'
    
    # Message payload using the working format
    payload = {
        "phoneNumber": "8402344997",
        "message": f"Alert from {sector_name}: Emergency button has been pressed!"
    }
    
    # Headers with the working token
    headers = {
        "suresteps.session.token": "0bcf7b2c-907d-40e1-8cf3-d48ca33c9818"
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            print("WhatsApp message sent successfully!")
            return True
        else:
            print(f"Failed to send WhatsApp message. Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")
        return False

if __name__ == "__main__":
    print("Testing updated send_alert function...")
    send_alert()
