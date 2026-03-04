#!/bin/bash

# FoodAI Project Setup Script
echo "🚀 Setting up FoodAI Project..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python3 found"

# Navigate to server directory
cd 03_Server_Backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check if model file exists
if [ ! -f "../02_AI_Model/model.tflite" ]; then
    echo "⚠️  Warning: model.tflite not found in 02_AI_Model/"
    echo "Please ensure your AI model is placed in the correct location."
fi

# Check if database exists
if [ ! -f "database.json" ]; then
    echo "⚠️  Warning: database.json not found"
    echo "Creating default database.json..."
    cat > database.json << 'EOF'
{
  "Nasi Lemak": 1.5,
  "Epal": 0.52,
  "Ayam Goreng": 2.45,
  "Roti Putih": 2.65
}
EOF
fi

echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Configure WiFi and Blynk settings in 01_Hardware_ESP32/FoodDetection.ino"
echo "2. Upload the Arduino code to your ESP32-CAM"
echo "3. Run the server: python app.py"
echo "4. Use the test script: python test_server.py"
echo ""
echo "🔧 To activate virtual environment later:"
echo "cd 03_Server_Backend && source venv/bin/activate"