import pytest
from common_setup import run_test

def test_correct_url():
    # Define the test parameters
    run_test(
        "correct_url",
        "Student uses the correct URL to send the WhatsApp message",
        "The URL in send_alert() is incorrect or not functioning as expected."
    )

if __name__ == '__main__':
    pytest.main()