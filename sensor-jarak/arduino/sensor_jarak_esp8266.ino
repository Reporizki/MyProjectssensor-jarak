/*
 * Sensor Jarak Mobil - ESP8266 Version
 * 
 * Sketch khusus untuk ESP8266 (NodeMCU, Wemos D1 Mini)
 * dengan pin mapping yang disesuaikan
 */

#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <ArduinoJson.h>

// ===========================================
// KONFIGURASI WIFI DAN SERVER
// ===========================================
const char* WIFI_SSID = "YOUR_WIFI_SSID";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* SERVER_IP = "192.168.1.100";
const int SERVER_PORT = 5000;

String serverURL = "http://" + String(SERVER_IP) + ":" + String(SERVER_PORT) + "/api/distance";

// ===========================================
// KONFIGURASI PIN HC-SR04 (ESP8266)
// ===========================================
const int TRIG_PIN = D1;  // GPIO 5
const int ECHO_PIN = D2;  // GPIO 4

// ===========================================
// VARIABEL GLOBAL
// ===========================================
unsigned long lastSendTime = 0;
const unsigned long SEND_INTERVAL = 2000;

// LED built-in ESP8266
const int LED_PIN = LED_BUILTIN; // GPIO 2

void setup() {
  Serial.begin(115200);
  Serial.println("\n=== Sensor Jarak Mobil - ESP8266 ===");
  
  // Setup pin HC-SR04
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  
  // Setup LED (ESP8266 LED logic terbalik)
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH); // OFF
  
  connectToWiFi();
  
  Serial.println("Setup selesai. Mulai membaca sensor...");
  Serial.println("Server URL: " + serverURL);
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi terputus. Mencoba reconnect...");
    connectToWiFi();
    return;
  }
  
  unsigned long currentTime = millis();
  if (currentTime - lastSendTime >= SEND_INTERVAL) {
    
    float distance = readDistance();
    
    if (distance > 0 && distance <= 400) {
      Serial.println("Jarak terukur: " + String(distance) + " cm");
      sendDataToServer(distance);
    } else {
      Serial.println("Pembacaan sensor tidak valid: " + String(distance) + " cm");
    }
    
    lastSendTime = currentTime;
  }
  
  delay(100);
}

void connectToWiFi() {
  Serial.println("Menghubungkan ke WiFi: " + String(WIFI_SSID));
  
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
    
    // Blink LED saat connecting (ESP8266 logic terbalik)
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi terhubung!");
    Serial.println("IP Address: " + WiFi.localIP().toString());
    Serial.println("Signal Strength: " + String(WiFi.RSSI()) + " dBm");
    
    digitalWrite(LED_PIN, LOW); // ON untuk ESP8266
  } else {
    Serial.println("\nGagal terhubung ke WiFi!");
    digitalWrite(LED_PIN, HIGH); // OFF
  }
}

float readDistance() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  
  long duration = pulseIn(ECHO_PIN, HIGH, 30000);
  float distance = (duration * 0.0343) / 2;
  
  return distance;
}

void sendDataToServer(float distance) {
  WiFiClient client;
  HTTPClient http;
  
  http.begin(client, serverURL);
  http.addHeader("Content-Type", "application/json");
  
  StaticJsonDocument<200> jsonDoc;
  jsonDoc["distance"] = distance;
  
  String jsonString;
  serializeJson(jsonDoc, jsonString);
  
  Serial.println("Mengirim data: " + jsonString);
  
  int httpResponseCode = http.POST(jsonString);
  
  if (httpResponseCode > 0) {
    String response = http.getString();
    
    Serial.println("HTTP Response Code: " + String(httpResponseCode));
    Serial.println("Response: " + response);
    
    if (httpResponseCode == 200) {
      StaticJsonDocument<300> responseDoc;
      DeserializationError error = deserializeJson(responseDoc, response);
      
      if (!error) {
        String status = responseDoc["status"];
        String recommendation = responseDoc["recommendation"];
        
        Serial.println("✅ Data berhasil dikirim!");
        Serial.println("Status: " + status);
        Serial.println("Rekomendasi: " + recommendation);
        
        blinkLEDByStatus(status);
        
      } else {
        Serial.println("❌ Error parsing JSON response");
      }
    } else {
      Serial.println("❌ Server error: " + String(httpResponseCode));
    }
    
  } else {
    Serial.println("❌ HTTP Error: " + String(httpResponseCode));
  }
  
  http.end();
}

void blinkLEDByStatus(String status) {
  // ESP8266 LED logic terbalik (LOW = ON, HIGH = OFF)
  if (status == "Sangat Aman" || status == "Aman") {
    digitalWrite(LED_PIN, LOW); // ON
    
  } else if (status == "Waspada") {
    for (int i = 0; i < 3; i++) {
      digitalWrite(LED_PIN, HIGH); // OFF
      delay(200);
      digitalWrite(LED_PIN, LOW);  // ON
      delay(200);
    }
    
  } else if (status == "Bahaya") {
    for (int i = 0; i < 6; i++) {
      digitalWrite(LED_PIN, HIGH); // OFF
      delay(100);
      digitalWrite(LED_PIN, LOW);  // ON
      delay(100);
    }
  }
}