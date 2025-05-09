import importlib.util
import json
import os
import requests
import subprocess
import tempfile
import platform
import socket
import sys
sys.path.append('..')
from central_setup.central_setup import (
    execute_logic,
    check_internet_connection,
    run_program,
    run_single_test,# this function is called by the test files that import it from this file: common_setup.py
)

program_name = 'app.py'

def run_test(test_name, test_description, error_message):
    run_single_test(test_name, test_description, error_message, pre_test_setup)

import importlib.util
import tempfile
import ast
import os

program_name = 'app.py'

def dynamic_import_send_alert():
    """Dynamically import the send_alert function from app.py."""
    try:
        # Check if the file exists
        if not os.path.isfile(program_name):
            print(f"{program_name} not found.")
            return None

        # Read the contents of app.py
        with open(program_name, 'r') as file:
            app_contents = file.read()

        # Parse the code using AST
        parsed_code = ast.parse(app_contents)

        # Extract the send_alert function
        def extract_function_body(function_name, parsed_code, script):
            for node in ast.walk(parsed_code):
                if isinstance(node, ast.FunctionDef) and node.name == function_name:
                    # Extract the lines where the function body starts and ends
                    start_line = node.lineno - 1  # Adjusting for zero-indexing
                    end_line = max(getattr(child, 'lineno', start_line) for child in ast.walk(node))

                    # Return the function's lines from the original script
                    function_lines = script.splitlines()[start_line:end_line]
                    return "\n".join(function_lines)
            return None

        function_body = extract_function_body('send_alert', parsed_code, app_contents)

        if not function_body:
            print("send_alert function not found in app.py.")
            return None

        # Add the missing import for requests if not already present
        if "import requests" not in function_body:
            function_body = "import requests\n\n" + function_body

        # Create a temporary file to store the extracted function
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as temp_file:
            temp_file.write(function_body.encode('utf-8'))
            temp_file_path = temp_file.name

        # Load the module from the temp file
        spec = importlib.util.spec_from_file_location("temp_module", temp_file_path)
        temp_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(temp_module)

        # Clean up the temporary file
        os.remove(temp_file_path)

        # Return the send_alert function
        return getattr(temp_module, "send_alert", None)

    except Exception as e:
        print(f"Error importing send_alert from {program_name}: {e}")
        return None

def logic_valid_whatsapp_token():
    """Test if the WhatsApp token is valid by calling send_alert()."""
    send_alert = dynamic_import_send_alert()
    if send_alert:
        try:
            send_alert()
            return "Valid WhatsApp token test passed."
        except Exception as e:
            return f"Valid WhatsApp token test failed: {e}"
    return "send_alert function not found."

def logic_correct_url():
    """Test if the URL in send_alert() is correct."""
    send_alert = dynamic_import_send_alert()
    if send_alert:
        try:
            send_alert()
            return "Correct URL test passed."
        except Exception as e:
            return f"Correct URL test failed: {e}"
    return "send_alert function not found."

def logic_message_sent_successfully():
    """Test if the message is sent successfully by send_alert()."""
    send_alert = dynamic_import_send_alert()
    if send_alert:
        try:
            send_alert()
            return "Message sent successfully test passed."
        except Exception as e:
            return f"Message sent successfully test failed: {e}"
    return "send_alert function not found."

def pre_test_setup(test_name=None):
    """Run the appropriate test based on the test_name."""
    test_outputs = {}
    test_points_awarded = {}
    test_feedback = ""
    test_response_data = None

    if test_name:
        if test_name == "valid_whatsapp_token":
            test_outputs["valid_whatsapp_token"] = logic_valid_whatsapp_token()
        elif test_name == "correct_url":
            test_outputs["correct_url"] = logic_correct_url()
        elif test_name == "message_sent_successfully":
            test_outputs["message_sent_successfully"] = logic_message_sent_successfully()
    else:
        test_outputs = {
            "valid_whatsapp_token": logic_valid_whatsapp_token(),
            "correct_url": logic_correct_url(),
            "message_sent_successfully": logic_message_sent_successfully()
        }

    if check_internet_connection():
        try:
            # Read the contents of the files
            with open('app.py', 'r') as f:
                student_code = f.read()
            with open('tests/test_app.py', 'r') as f:
                pytest_code = f.read()
            with open('.github/classroom/autograding.json', 'r') as f:
                autograding_config = json.load(f)

            # Pass the logic to the central_setup module
            test_outputs, test_points_awarded, test_feedback, test_response_data = execute_logic(
                test_name, test_outputs, student_code, pytest_code, autograding_config
            )

        except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
            print(f"API call failed: {e}")
            print(
                "Proceeding without API response. Run the test again with a working API to receive more user-friendly feedback.")

    return test_outputs, test_points_awarded, test_feedback, test_response_data