# FoodAI Project - Fixed Version

Sistem pengesanan makanan pintar menggunakan ESP32, AI, dan IoT.

## Perubahan yang Telah Dibaiki

### 1. FoodDetection.ino
- ✅ Lengkapkan konfigurasi kamera ESP32-CAM
- ✅ Tambah setup WiFi dan Blynk
- ✅ Tambah fungsi captureAndClassify() untuk hantar gambar ke server
- ✅ Tambah error handling untuk kamera
- ✅ Tambah tare function untuk load cell

### 2. app.py (Flask Server)
- ✅ Tambah preprocessing imej lengkap
- ✅ Tambah fungsi prediction dengan confidence
- ✅ Tambah integrasi dengan database.json
- ✅ Tambah error handling dan validation
- ✅ Tambah health check endpoint
- ✅ Tambah response JSON lengkap dengan kalori

### 3. Dependencies
- ✅ Tambah requirements.txt untuk server dependencies

## Keperluan Sistem

### Hardware
- ESP32-CAM module
- HX711 Load Cell Amplifier
- Load Cell (berat sesuai)
- Kabel jumper dan breadboard

### Software
- Arduino IDE (untuk ESP32)
- Python 3.8+ (untuk server)
- Blynk App (untuk dashboard)

## Setup

### 1. Arduino Setup
1. Install ESP32 board di Arduino IDE
2. Install library:
   - HX711
   - Blynk
3. Ganti konfigurasi di FoodDetection.ino:
   ```cpp
   char auth[] = "YOUR_BLYNK_TOKEN";
   char ssid[] = "YOUR_WIFI_SSID";
   char pass[] = "YOUR_WIFI_PASSWORD";
   const char* serverName = "http://YOUR_SERVER_IP:5000";
   ```

### 2. Server Setup
```bash
cd 03_Server_Backend
pip install -r requirements.txt
python app.py
```

### 3. Blynk Setup
1. Download Blynk App
2. Create new project
3. Add Virtual Pin V1 (Weight), V2 (Food Name), V3 (Calories)
4. Copy auth token ke FoodDetection.ino

## Penggunaan

1. Upload FoodDetection.ino ke ESP32-CAM
2. Jalankan server Flask
3. Buka Blynk App untuk monitor berat dan hasil pengesanan
4. Letakkan makanan di atas load cell
5. Sistem akan ambil gambar dan hantar ke server untuk klasifikasi

## Troubleshooting

### Common Issues
1. **Camera not initializing**: Check camera wiring and config pins
2. **WiFi connection failed**: Verify SSID/password
3. **Server connection failed**: Check IP address and server status
4. **Model loading failed**: Verify model.tflite file exists

### Dependencies Issues
```bash
# If TensorFlow issues
pip uninstall tensorflow
pip install tensorflow==2.14.0

# If PIL issues
pip install Pillow
```

## File Structure
```
FYP_Iqbal_FoodAI_2026/
├── 01_Hardware_ESP32/     # Arduino code
│   ├── Calibration.ino    # Load cell calibration
│   └── FoodDetection.ino  # Main detection code
├── 02_AI_Model/           # AI model files
│   ├── model.tflite       # TensorFlow Lite model
│   └── Dataset/           # Training dataset
├── 03_Server_Backend/     # Flask server
│   ├── app.py            # Main server code
│   ├── database.json     # Calorie database
│   └── requirements.txt  # Python dependencies
├── 04_Dashboard_IoT/     # Blynk configuration
│   └── Blynk_Config.txt  # Virtual pins reference
└── 05_Documentation/     # Project documentation
    ├── Project_Slides.pdf
    └── Manual.pdf
```

## API Endpoints

### POST /predict
Hantar gambar untuk klasifikasi makanan
- Input: image file
- Output: JSON dengan food_type, confidence, calories_per_100g

### GET /health
Semak status server
- Output: {"status": "healthy", "model_loaded": true}

## Contact
Untuk sebarang isu atau pertanyaan, sila rujuk documentation atau hubungi team development.