#!/usr/bin/env python3
"""
Test script for FoodAI Flask server
"""

import requests
import json
import os

def test_health_check():
    """Test health check endpoint"""
    try:
        response = requests.get('http://localhost:5000/health')
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_predict_endpoint():
    """Test prediction endpoint with sample image"""
    try:
        # Check if sample image exists
        sample_image = "sample_food.jpg"
        if not os.path.exists(sample_image):
            print("⚠️  No sample image found for testing prediction")
            print("Create a sample_food.jpg file to test prediction endpoint")
            return False
        
        with open(sample_image, 'rb') as f:
            files = {'image': f}
            response = requests.post('http://localhost:5000/predict', files=files)
            
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction test passed")
            print(f"Response: {json.dumps(result, indent=2)}")
            return True
        else:
            print(f"❌ Prediction test failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Prediction test error: {e}")
        return False

def test_database():
    """Test database loading"""
    try:
        with open('database.json', 'r') as f:
            db = json.load(f)
        print("✅ Database loaded successfully")
        print(f"Available foods: {list(db.keys())}")
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing FoodAI Server...")
    print("=" * 50)
    
    tests = [
        ("Database", test_database),
        ("Health Check", test_health_check),
        ("Prediction", test_predict_endpoint)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name} test...")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Server is ready.")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()