#!/usr/bin/env python3
"""
System verification script for FoodAI project
Checks all components and provides status report
"""

import os
import json
import sys

def check_file_exists(filepath, description):
    """Check if file exists and report status"""
    if os.path.exists(filepath):
        print(f"✅ {description}: Found")
        return True
    else:
        print(f"❌ {description}: Missing ({filepath})")
        return False

def check_arduino_code():
    """Check Arduino code files"""
    print("\n🔧 Checking Arduino Code...")
    
    files_to_check = [
        ("01_Hardware_ESP32/Calibration.ino", "Calibration sketch"),
        ("01_Hardware_ESP32/FoodDetection.ino", "Main detection sketch")
    ]
    
    all_found = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_found = False
    
    # Check for required includes in FoodDetection.ino
    if os.path.exists("01_Hardware_ESP32/FoodDetection.ino"):
        with open("01_Hardware_ESP32/FoodDetection.ino", 'r') as f:
            content = f.read()
            
        required_includes = [
            "#include <HTTPClient.h>",
            "#include <WiFi.h>",
            "#include <BlynkSimpleEsp32.h>"
        ]
        
        for include in required_includes:
            if include in content:
                print(f"✅ Required include found: {include}")
            else:
                print(f"❌ Missing include: {include}")
                all_found = False
    
    return all_found

def check_server_components():
    """Check server backend components"""
    print("\n🌐 Checking Server Backend...")
    
    files_to_check = [
        ("03_Server_Backend/app.py", "Flask application"),
        ("03_Server_Backend/requirements.txt", "Python dependencies"),
        ("03_Server_Backend/database.json", "Calorie database"),
        ("03_Server_Backend/test_server.py", "Test script")
    ]
    
    all_found = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_found = False
    
    # Check database content
    if os.path.exists("03_Server_Backend/database.json"):
        try:
            with open("03_Server_Backend/database.json", 'r') as f:
                db = json.load(f)
            print(f"✅ Database loaded with {len(db)} food items")
            print(f"   Available foods: {', '.join(db.keys())}")
        except Exception as e:
            print(f"❌ Database format error: {e}")
            all_found = False
    
    return all_found

def check_ai_model():
    """Check AI model components"""
    print("\n🤖 Checking AI Model...")
    
    files_to_check = [
        ("02_AI_Model/model.tflite", "TensorFlow Lite model"),
        ("02_AI_Model/Dataset/", "Training dataset directory")
    ]
    
    all_found = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_found = False
    
    return all_found

def check_documentation():
    """Check documentation files"""
    print("\n📚 Checking Documentation...")
    
    files_to_check = [
        ("README.md", "Main README"),
        ("04_Dashboard_IoT/Blynk_Config.txt", "Blynk configuration"),
        ("05_Documentation/Project_Slides.pdf", "Project slides"),
        ("05_Documentation/Manual.pdf", "User manual")
    ]
    
    all_found = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_found = False
    
    return all_found

def check_setup_script():
    """Check setup script"""
    print("\n⚙️  Checking Setup Scripts...")
    
    files_to_check = [
        ("setup.sh", "Setup script")
    ]
    
    all_found = True
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_found = False
        else:
            # Check if script is executable
            if os.access(filepath, os.X_OK):
                print(f"✅ {description}: Executable")
            else:
                print(f"⚠️  {description}: Not executable (run: chmod +x {filepath})")
    
    return all_found

def main():
    """Main verification function"""
    print("🔍 FoodAI Project Verification")
    print("=" * 50)
    
    checks = [
        ("Arduino Code", check_arduino_code),
        ("Server Backend", check_server_components),
        ("AI Model", check_ai_model),
        ("Documentation", check_documentation),
        ("Setup Scripts", check_setup_script)
    ]
    
    results = []
    for check_name, check_func in checks:
        print(f"\n📋 Running {check_name} check...")
        result = check_func()
        results.append((check_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Verification Summary:")
    
    passed = 0
    total = len(results)
    
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {check_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 All components verified successfully!")
        print("\n🚀 Next steps:")
        print("1. Run './setup.sh' to install dependencies")
        print("2. Configure WiFi and Blynk settings in FoodDetection.ino")
        print("3. Upload Arduino code to ESP32-CAM")
        print("4. Run 'cd 03_Server_Backend && python app.py'")
        print("5. Test with 'cd 03_Server_Backend && python test_server.py'")
    else:
        print(f"\n⚠️  {total - passed} issues found. Please review the errors above.")
        print("\n💡 Common fixes:")
        print("- Ensure all files are in the correct directories")
        print("- Check file permissions for scripts")
        print("- Verify database.json format is valid JSON")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)