import time
import RPi.GPIO as GPIO # Import Raspberry Pi GPIO library
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering
# Set General Purpose Input Output (GPIO) Pin 4 (position 7) to be an input pin and set initial value to be pulled low (off)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN) 

button_pressed = False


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


while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone has pressed the alert button!")
        send_alert()  # Call the send_alert function
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW and button_pressed:
        button_pressed = False
    time.sleep(0.1)


