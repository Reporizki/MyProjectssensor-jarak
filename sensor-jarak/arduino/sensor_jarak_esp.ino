/*
 * Sensor Jarak Mobil - ESP8266/ESP32
 * 
 * Sketch untuk membaca sensor HC-SR04 dan mengirim data ke Flask server
 * via HTTP POST setiap 2 detik
 * 
 * Hardware:
 * - ESP8266/ESP32
 * - HC-SR04 Ultrasonic Sensor
 * - Koneksi WiFi
 * 
 * Author: Sensor Jarak System
 * Date: 2025-12-10
 */

#include <WiFi.h>        // Untuk ESP32
// #include <ESP8266WiFi.h>  // Uncomment untuk ESP8266
#include <HTTPClient.h>
#include <ArduinoJson.h>

// ===========================================
// KONFIGURASI WIFI DAN SERVER
// ===========================================
const char* WIFI_SSID = "YOUR_WIFI_SSID";        // Ganti dengan SSID WiFi Anda
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"; // Ganti dengan password WiFi Anda
const char* SERVER_IP = "192.168.1.100";          // Ganti dengan IP server Flask Anda
const int SERVER_PORT = 5000;

// URL endpoint Flask
String serverURL = "http://" + String(SERVER_IP) + ":" + String(SERVER_PORT) + "/api/distance";

// ===========================================
// KONFIGURASI PIN HC-SR04
// ===========================================
const int TRIG_PIN = 5;    // Pin trigger HC-SR04
const int ECHO_PIN = 18;   // Pin echo HC-SR04

// ===========================================
// VARIABEL GLOBAL
// ===========================================
unsigned long lastSendTime = 0;
const unsigned long SEND_INTERVAL = 2000; // Interval kirim data (2 detik)

// LED built-in untuk indikator status
const int LED_PIN = 2;

void setup() {
  // ===========================================
  // INISIALISASI SERIAL DAN PIN
  // ===========================================
  Serial.begin(115200);
  Serial.println("\n=== Sensor Jarak Mobil - ESP32 ===");
  
  // Setup pin HC-SR04
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  
  // Setup LED indikator
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  
  // ===========================================
  // KONEKSI WIFI
  // ===========================================
  connectToWiFi();
  
  Serial.println("Setup selesai. Mulai membaca sensor...");
  Serial.println("Server URL: " + serverURL);
}

void loop() {
  // ===========================================
  // CEK KONEKSI WIFI
  // ===========================================
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi terputus. Mencoba reconnect...");
    connectToWiFi();
    return;
  }
  
  // ===========================================
  // BACA SENSOR SETIAP 2 DETIK
  // ===========================================
  unsigned long currentTime = millis();
  if (currentTime - lastSendTime >= SEND_INTERVAL) {
    
    // Baca jarak dari HC-SR04
    float distance = readDistance();
    
    // Validasi pembacaan sensor
    if (distance > 0 && distance <= 400) { // HC-SR04 range: 2-400 cm
      Serial.println("Jarak terukur: " + String(distance) + " cm");
      
      // Kirim data ke server
      sendDataToServer(distance);
      
    } else {
      Serial.println("Pembacaan sensor tidak valid: " + String(distance) + " cm");
    }
    
    lastSendTime = currentTime;
  }
  
  // Delay kecil untuk stabilitas
  delay(100);
}

// ===========================================
// FUNGSI KONEKSI WIFI
// ===========================================
void connectToWiFi() {
  Serial.println("Menghubungkan ke WiFi: " + String(WIFI_SSID));
  
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
    
    // Blink LED saat connecting
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi terhubung!");
    Serial.println("IP Address: " + WiFi.localIP().toString());
    Serial.println("Signal Strength: " + String(WiFi.RSSI()) + " dBm");
    
    // LED menyala solid saat terhubung
    digitalWrite(LED_PIN, HIGH);
  } else {
    Serial.println("\nGagal terhubung ke WiFi!");
    digitalWrite(LED_PIN, LOW);
  }
}

// ===========================================
// FUNGSI BACA SENSOR HC-SR04
// ===========================================
float readDistance() {
  // Kirim pulse trigger
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  
  // Baca durasi echo
  long duration = pulseIn(ECHO_PIN, HIGH, 30000); // Timeout 30ms
  
  // Hitung jarak (cm)
  // Rumus: jarak = (durasi * kecepatan_suara) / 2
  // Kecepatan suara = 343 m/s = 0.0343 cm/μs
  float distance = (duration * 0.0343) / 2;
  
  return distance;
}

// ===========================================
// FUNGSI KIRIM DATA KE SERVER
// ===========================================
void sendDataToServer(float distance) {
  HTTPClient http;
  
  // Inisialisasi HTTP client
  http.begin(serverURL);
  http.addHeader("Content-Type", "application/json");
  
  // Buat JSON payload
  StaticJsonDocument<200> jsonDoc;
  jsonDoc["distance"] = distance;
  
  String jsonString;
  serializeJson(jsonDoc, jsonString);
  
  Serial.println("Mengirim data: " + jsonString);
  
  // Kirim POST request
  int httpResponseCode = http.POST(jsonString);
  
  // ===========================================
  // HANDLE RESPONSE
  // ===========================================
  if (httpResponseCode > 0) {
    String response = http.getString();
    
    Serial.println("HTTP Response Code: " + String(httpResponseCode));
    Serial.println("Response: " + response);
    
    // Parse response JSON
    if (httpResponseCode == 200) {
      StaticJsonDocument<300> responseDoc;
      DeserializationError error = deserializeJson(responseDoc, response);
      
      if (!error) {
        float returnedDistance = responseDoc["distance"];
        String status = responseDoc["status"];
        String recommendation = responseDoc["recommendation"];
        
        Serial.println("✅ Data berhasil dikirim!");
        Serial.println("Status: " + status);
        Serial.println("Rekomendasi: " + recommendation);
        
        // Indikator LED berdasarkan status
        blinkLEDByStatus(status);
        
      } else {
        Serial.println("❌ Error parsing JSON response");
      }
    } else {
      Serial.println("❌ Server error: " + String(httpResponseCode));
    }
    
  } else {
    Serial.println("❌ HTTP Error: " + String(httpResponseCode));
    Serial.println("Kemungkinan server tidak dapat dijangkau");
  }
  
  // Cleanup
  http.end();
}

// ===========================================
// FUNGSI INDIKATOR LED BERDASARKAN STATUS
// ===========================================
void blinkLEDByStatus(String status) {
  if (status == "Sangat Aman" || status == "Aman") {
    // LED menyala solid (aman)
    digitalWrite(LED_PIN, HIGH);
    
  } else if (status == "Waspada") {
    // LED blink pelan (waspada)
    for (int i = 0; i < 3; i++) {
      digitalWrite(LED_PIN, LOW);
      delay(200);
      digitalWrite(LED_PIN, HIGH);
      delay(200);
    }
    
  } else if (status == "Bahaya") {
    // LED blink cepat (bahaya)
    for (int i = 0; i < 6; i++) {
      digitalWrite(LED_PIN, LOW);
      delay(100);
      digitalWrite(LED_PIN, HIGH);
      delay(100);
    }
  }
}

// ===========================================
// FUNGSI DEBUG INFO (OPTIONAL)
// ===========================================
void printSystemInfo() {
  Serial.println("\n=== System Info ===");
  Serial.println("Chip ID: " + String(ESP.getChipId()));
  Serial.println("Free Heap: " + String(ESP.getFreeHeap()) + " bytes");
  Serial.println("WiFi RSSI: " + String(WiFi.RSSI()) + " dBm");
  Serial.println("Uptime: " + String(millis() / 1000) + " seconds");
  Serial.println("==================");
}