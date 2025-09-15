#!/usr/bin/env python3
"""
Backend Test Suite for Sistema de Turnos de Carga
Tests the basic FastAPI backend functionality
"""

import requests
import sys
import json
from datetime import datetime

class BackendTester:
    def __init__(self, base_url="https://form-sheet-bridge.preview.emergentagent.com"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        if headers is None:
            headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=10)

            print(f"   Status Code: {response.status_code}")
            
            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ PASSED - Expected {expected_status}, got {response.status_code}")
                
                # Try to parse JSON response
                try:
                    response_data = response.json()
                    print(f"   Response: {json.dumps(response_data, indent=2)}")
                    return True, response_data
                except:
                    print(f"   Response (text): {response.text[:200]}...")
                    return True, response.text
            else:
                print(f"❌ FAILED - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")
                return False, {}

        except requests.exceptions.Timeout:
            print(f"❌ FAILED - Request timeout")
            return False, {}
        except requests.exceptions.ConnectionError:
            print(f"❌ FAILED - Connection error")
            return False, {}
        except Exception as e:
            print(f"❌ FAILED - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        return self.run_test(
            "Root API Endpoint",
            "GET",
            "api/",
            200
        )

    def test_create_status_check(self):
        """Test creating a status check"""
        test_data = {
            "client_name": f"Test Client {datetime.now().strftime('%H%M%S')}"
        }
        
        return self.run_test(
            "Create Status Check",
            "POST",
            "api/status",
            200,
            data=test_data
        )

    def test_get_status_checks(self):
        """Test getting all status checks"""
        return self.run_test(
            "Get Status Checks",
            "GET",
            "api/status",
            200
        )

    def test_invalid_endpoint(self):
        """Test invalid endpoint returns 404"""
        return self.run_test(
            "Invalid Endpoint",
            "GET",
            "api/nonexistent",
            404
        )

def main():
    print("🚀 Starting Backend Tests for Sistema de Turnos de Carga")
    print("=" * 60)
    
    # Initialize tester
    tester = BackendTester()
    
    # Run basic API tests
    print("\n📋 Testing Basic API Functionality...")
    
    # Test root endpoint
    success, response = tester.test_root_endpoint()
    if not success:
        print("❌ Root endpoint failed - backend may not be running")
        return 1
    
    # Test status check creation
    success, response = tester.test_create_status_check()
    if success and 'id' in response:
        print(f"✅ Status check created with ID: {response['id']}")
    
    # Test getting status checks
    success, response = tester.test_get_status_checks()
    if success and isinstance(response, list):
        print(f"✅ Retrieved {len(response)} status checks")
    
    # Test invalid endpoint
    tester.test_invalid_endpoint()
    
    # Print final results
    print("\n" + "=" * 60)
    print(f"📊 BACKEND TEST RESULTS:")
    print(f"   Tests Run: {tester.tests_run}")
    print(f"   Tests Passed: {tester.tests_passed}")
    print(f"   Success Rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 ALL BACKEND TESTS PASSED!")
        return 0
    else:
        print("⚠️  SOME BACKEND TESTS FAILED")
        return 1

if __name__ == "__main__":
    sys.exit(main())