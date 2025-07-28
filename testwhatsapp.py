import json
import requests
import time

def send_alert():
    url = 'https://dev.stedi.me/sendtext?whatsApp=true'
    payload = {
        "phoneNumber":"8402344997",
        "message":"Hospital Division"
    }
    response = requests.post(url, headers={"suresteps.session.token":"0bcf7b2c-907d-40e1-8cf3-d48ca33c9818"}, json=payload) 
    if response.status_code == 200:
     print("WhatsApp Alert Sent")
    else:
     print("Failed to send WhatsApp Alert")
     print(response.status_code)

send_alert()

