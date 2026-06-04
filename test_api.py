import requests
import time
import sys

BASE_URL = "http://127.0.0.1:8000"

def run_tests():
    all_passed = True
    print("Starting API Tests...\n")

    # Test 1: CORS Check
    print("Test 1 (CORS Check): OPTIONS /api/salary-distribution")
    try:
        # We need to simulate a CORS preflight request
        headers = {
            'Origin': 'http://localhost:3000',
            'Access-Control-Request-Method': 'GET'
        }
        res = requests.options(f"{BASE_URL}/api/salary-distribution", headers=headers)
        allow_origin = res.headers.get('access-control-allow-origin')
        if allow_origin:
            print(f"  [PASSED] Access-Control-Allow-Origin found: {allow_origin}")
        else:
            print("  [FAILED] Access-Control-Allow-Origin header missing.")
            all_passed = False
    except Exception as e:
        print(f"  [ERROR] {e}")
        all_passed = False

    # Test 2: Performance & Filter
    print("\nTest 2 (Performance & Filter): GET /api/salary-distribution?location=Jakarta")
    try:
        start_time = time.time()
        res = requests.get(f"{BASE_URL}/api/salary-distribution?location=Jakarta")
        end_time = time.time()
        duration = end_time - start_time
        
        if res.status_code == 200:
            if duration < 1.0:
                print(f"  [PASSED] Response time: {duration:.4f} seconds (Under 1 second)")
            else:
                print(f"  [FAILED] Response time: {duration:.4f} seconds (Exceeded 1 second limit)")
                all_passed = False
        else:
             print(f"  [FAILED] Status code: {res.status_code}")
             all_passed = False
    except Exception as e:
        print(f"  [ERROR] {e}")
        all_passed = False

    # Test 3: Data Type Check
    print("\nTest 3 (Data Type Check): Type of mean_salary")
    try:
        data = res.json()
        if len(data) > 0:
            first_obj = data[0]
            mean_salary = first_obj.get('mean_salary')
            print(f"  Sample mean_salary: {mean_salary}")
            if isinstance(mean_salary, (int, float)):
                print(f"  [PASSED] mean_salary is of type {type(mean_salary).__name__}")
            else:
                print(f"  [FAILED] mean_salary is of type {type(mean_salary).__name__}, expected int/float. Value: {mean_salary}")
                all_passed = False
        else:
            print("  [WARNING] No data returned to test type check. But query succeeded.")
            # We don't fail it here, but it means dataset is empty for Jakarta.
    except Exception as e:
         print(f"  [ERROR] {e}")
         all_passed = False

    # Test 4: Prediction Endpoint
    print("\nTest 4 (Prediction Endpoint): POST /api/predict-salary")
    try:
        payload = {"job_title": "Data Analyst", "location": "Jakarta"}
        res = requests.post(f"{BASE_URL}/api/predict-salary", json=payload)
        
        if res.status_code == 200:
            data = res.json()
            predicted_salary = data.get('predicted_salary')
            if predicted_salary is not None:
                print(f"  [PASSED] Predicted salary returned: {predicted_salary}")
            else:
                print(f"  [FAILED] No predicted_salary in response.")
                all_passed = False
        else:
             print(f"  [FAILED] Status code: {res.status_code}")
             all_passed = False
    except Exception as e:
         print(f"  [ERROR] {e}")
         all_passed = False

    print("\n----------------------------------------")
    if all_passed:
        print("ALL TESTS PASSED SUCCESSFULLY.")
        sys.exit(0)
    else:
        print("SOME TESTS FAILED.")
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
