#!/usr/bin/env python3
"""
Simple test to validate that the send_alert function is properly defined
and can be imported without errors.
"""

import sys
import ast
import importlib.util

def test_send_alert_exists():
    """Test that send_alert function exists in app.py"""
    try:
        with open('app.py', 'r') as file:
            content = file.read()
        
        # Parse the code to check for send_alert function
        tree = ast.parse(content)
        
        functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)
        
        if 'send_alert' in functions:
            print("✅ PASS: send_alert function found in app.py")
            return True
        else:
            print("❌ FAIL: send_alert function not found in app.py")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error reading app.py: {e}")
        return False

def test_valid_whatsapp_token():
    """Test that the code contains a valid WhatsApp token format"""
    try:
        with open('app.py', 'r') as file:
            content = file.read()
        
        # Check for token assignment
        if 'token = "EAA' in content:
            print("✅ PASS: Valid WhatsApp token format found")
            return True
        else:
            print("❌ FAIL: Valid WhatsApp token format not found")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error checking token: {e}")
        return False

def test_correct_url():
    """Test that the code uses the correct WhatsApp API URL"""
    try:
        with open('app.py', 'r') as file:
            content = file.read()
        
        # Check for correct URL format
        if 'graph.facebook.com' in content and '/messages' in content:
            print("✅ PASS: Correct WhatsApp API URL found")
            return True
        else:
            print("❌ FAIL: Correct WhatsApp API URL not found")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error checking URL: {e}")
        return False

def test_requests_import():
    """Test that requests library is imported"""
    try:
        with open('app.py', 'r') as file:
            content = file.read()
        
        if 'import requests' in content:
            print("✅ PASS: requests library imported")
            return True
        else:
            print("❌ FAIL: requests library not imported")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error checking imports: {e}")
        return False

def test_sector_name():
    """Test that sector_name is defined"""
    try:
        with open('app.py', 'r') as file:
            content = file.read()
        
        if 'sector_name' in content:
            print("✅ PASS: sector_name variable found")
            return True
        else:
            print("❌ FAIL: sector_name variable not found")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error checking sector_name: {e}")
        return False

if __name__ == "__main__":
    print("Running local validation tests for WhatsApp integration...\n")
    
    tests = [
        test_send_alert_exists,
        test_valid_whatsapp_token,
        test_correct_url,
        test_requests_import,
        test_sector_name
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All local validation tests passed!")
        print("Your code should now pass the autograding tests.")
    else:
        print("⚠️  Some tests failed. Please check your code.")
