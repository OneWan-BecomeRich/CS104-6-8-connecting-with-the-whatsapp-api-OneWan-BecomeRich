# *****************************************************************************
# *                                                                           *
# *   IMPORTANT: DO NOT MODIFY THIS FILE                                      *
# *                                                                           *
# *   This testing file is provided to help you check the functionality of    *
# *   your code and understand the requirements for this assignment.          *
# *                                                                           *
# *   Please review the tests carefully to understand what is expected, but   *
# *   DO NOT make any changes to this file. Modifying this file will          *
# *   interfere with the grading system, lead to incorrect results, and       *
# *   will be flagged as cheating.                                            *
# *                                                                           *
# *   Focus on writing your own code to meet the requirements outlined in the *
# *   tests.                                                                  *
# *                                                                           *
# *****************************************************************************


import importlib.util
import tempfile
import ast

# Read the contents of app.py
with open('app.py', 'r') as file:
    app_contents = file.read()

# # Extract the send_alert function using AST (Abstract Syntax Tree)
parsed_code = ast.parse(app_contents)

# Define a function to extract the body of the target function
def extract_function_body(function_name, parsed_code, script):
    for node in ast.walk(parsed_code):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            # Extract the lines where the function body starts and ends
            start_line = node.lineno - 1  # Adjusting for zero-indexing
            end_line = max(getattr(child, 'lineno', start_line) for child in ast.walk(node))

            # Return the function's lines from the original script
            function_lines = script.splitlines()[start_line:end_line]
            return "\n".join(function_lines)

    return None  # Return None if the function is not found

# Extract the 'send_alert' function
function_body = extract_function_body('send_alert', parsed_code, app_contents)

# Add the missing import for requests at the top of the function
function_body = "import requests\n\n" + function_body

# Create a temporary file to store the extracted function
with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as temp_file:
    temp_file.write(function_body.encode('utf-8'))
    temp_file_path = temp_file.name

# Load the module from the temp file
spec = importlib.util.spec_from_file_location("temp_module", temp_file_path)
print('temp_file_path', temp_file_path)
temp_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(temp_module)

# Import the send_alert function
send_alert = temp_module.send_alert

def test_send_alert(capfd):
    send_alert()
    captured = capfd.readouterr()

    # Check if the output contains the word "Sent" (case insensitive)
    assert "sent" in captured.out.lower(), (
            "app.py error: " + captured.out.lower()
    )
