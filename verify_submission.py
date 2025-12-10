import requests
import time
import json

BASE_URL = "http://127.0.0.1:8000"

def test_code_review_workflow():
    print("Testing Code Review Workflow...")
    
    # Payload simulating code
    payload = {
        "graph_id": "code_review",
        "initial_state": {
            "code": "def complex_one():\n    pass\n\ndef another_one():\n    pass\n\ndef third_one():\n    pass"
        }
    }
    
    try:
        response = requests.post(f"{BASE_URL}/graph/run", json=payload)
        response.raise_for_status()
        data = response.json()
        
        print("\n--- Execution Result ---")
        print(f"Run ID: {data['run_id']}")
        print(f"Status: {data['status']}")
        print(f"Final Quality Score: {data['final_state'].get('quality_score')}")
        print(f"Iterations: {data['final_state'].get('iteration')}")
        
        print("\n--- Execution Log ---")
        for step in data['execution_log']:
            print(f"Node: {step['node']} -> {step['output']}")
            
        assert data['status'] == 'completed'
        assert data['final_state']['quality_score'] >= 90
        print("\n✅ Verification PASSED")
        
    except Exception as e:
        print(f"\n❌ Verification FAILED: {str(e)}")
        if hasattr(e, 'response') and e.response:
            print(f"Response: {e.response.text}")

if __name__ == "__main__":
    # Wait a bit for server to start
    time.sleep(2)
    test_code_review_workflow()
