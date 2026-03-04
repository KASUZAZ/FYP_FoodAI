#include "HX711.h"

// Sambungan: DT -> 13, SCK -> 15
HX711 scale;

void setup() {
  Serial.begin(115200);
  scale.begin(13, 15);
  scale.set_scale();
  scale.tare(); // Pastikan tiada beban semasa start
  Serial.println("Letakkan objek yang anda tahu beratnya (contoh: 100g) sekarang...");
}

void loop() {
  if (scale.is_ready()) {
    long reading = scale.get_units(10);
    Serial.print("Reading: ");
    Serial.println(reading);
    // Cara kira factor: Reading / Berat Sebenar
  }
}