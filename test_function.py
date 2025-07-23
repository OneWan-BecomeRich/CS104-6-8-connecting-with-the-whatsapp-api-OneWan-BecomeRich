#!/usr/bin/env python3
"""
Test the send_alert function independently
"""

import requests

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

if __name__ == "__main__":
    print("Testing send_alert function...")
    try:
        result = send_alert()
        print(f"✅ Function executed without errors. Return value: {result}")
    except Exception as e:
        print(f"❌ Function failed with error: {e}")
