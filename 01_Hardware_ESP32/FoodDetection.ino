#include "esp_camera.h"
#include <WiFi.h>
#include <BlynkSimpleEsp32.h>
#include "HX711.h"
#include <HTTPClient.h>

// Konfigurasi WiFi dan Blynk
char auth[] = "BLYNK_AUTH_TOKEN";  // Ganti dengan token Blynk sebenar
char ssid[] = "WIFI_NAME";         // Ganti dengan SSID WiFi sebenar
char pass[] = "WIFI_PASS";         // Ganti dengan password WiFi sebenar

// Konfigurasi HX711 Load Cell
HX711 scale;
float calibration_factor = -420.0; // Masukkan nilai dari Calibration.ino

// Konfigurasi Server Backend
const char* serverName = "http://192.168.1.100:5000"; // Ganti dengan IP server sebenar

// Konfigurasi Kamera AI-Thinker ESP32-CAM
camera_config_t config;

void setup() {
  Serial.begin(115200);
  
  // Setup WiFi
  WiFi.begin(ssid, pass);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi Connected");
  
  // Setup Blynk
  Blynk.begin(auth, ssid, pass);
  
  // Setup Load Cell
  scale.begin(13, 15);
  scale.set_scale(calibration_factor);
  scale.tare(); // Tare the scale
  
  // Setup Kamera
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = 5;
  config.pin_d1 = 18;
  config.pin_d2 = 19;
  config.pin_d3 = 21;
  config.pin_d4 = 36;
  config.pin_d5 = 39;
  config.pin_d6 = 34;
  config.pin_d7 = 35;
  config.pin_xclk = 0;
  config.pin_pclk = 22;
  config.pin_vsync = 25;
  config.pin_href = 23;
  config.pin_sscb_sda = 26;
  config.pin_sscb_scl = 27;
  config.pin_pwdn = 32;
  config.pin_reset = -1;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;
  
  // Resolusi: 240x240 untuk penghantaran cepat
  config.frame_size = FRAMESIZE_QVGA;
  config.jpeg_quality = 12;
  config.fb_count = 1;

  // Inisialisasi kamera
  esp_err_t err = esp_camera_init(&config);
  if (err != ESP_OK) {
    Serial.printf("Camera init failed with error 0x%x", err);
    return;
  }
  
  Serial.println("Setup complete");
}

void loop() {
  Blynk.run();
  
  // Baca berat dari load cell
  float weight = scale.get_units(5);
  if (weight < 0) weight = 0;
  
  // Hantar berat ke Blynk
  Blynk.virtualWrite(V1, weight);
  
  // Ambil gambar dan hantar ke server untuk klasifikasi
  captureAndClassify();
  
  delay(5000); // Tunggu 5 saat sebelum bacaan seterusnya
}

void captureAndClassify() {
  camera_fb_t * fb = NULL;
  
  // Ambil gambar
  fb = esp_camera_fb_get();
  if (!fb) {
    Serial.println("Camera capture failed");
    return;
  }
  
  // Hantar gambar ke server
  WiFiClient client;
  HTTPClient http;
  
  String serverPath = String(serverName) + "/predict";
  
  http.begin(client, serverPath);
  http.addHeader("Content-Type", "image/jpeg");
  
  int httpResponseCode = http.POST((uint8_t*)fb->buf, fb->len);
  
  if (httpResponseCode > 0) {
    String response = http.getString();
    Serial.println(httpResponseCode);
    Serial.println(response);
    
    // Parse JSON response dan hantar ke Blynk
    // (Perlu tambah kod parsing JSON di sini)
  } else {
    Serial.print("Error on sending POST: ");
    Serial.println(httpResponseCode);
  }
  
  http.end();
  esp_camera_fb_return(fb);
}
