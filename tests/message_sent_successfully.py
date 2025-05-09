import pytest
from common_setup import run_test

def test_message_sent_successfully():
    # Define the test parameters
    run_test(
        "message_sent_successfully",
        "WhatsApp message successfully sent by the student",
        "The WhatsApp message was not sent successfully."
    )

if __name__ == '__main__':
    pytest.main()