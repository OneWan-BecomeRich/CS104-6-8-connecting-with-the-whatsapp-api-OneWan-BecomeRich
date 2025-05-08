import pytest
from common_setup import run_test

def test_valid_whatsapp_token():
    # Define the test parameters
    run_test(
        "valid_whatsapp_token",
        "Student uses a valid WhatsApp Token",
        "The WhatsApp token is invalid or not functioning as expected."
    )

if __name__ == '__main__':
    pytest.main()