# Arduino ESP32/ESP8266 - Sensor Jarak

Sketch Arduino untuk membaca sensor HC-SR04 dan mengirim data ke Flask server.

## Hardware Requirements

- **ESP32** atau **ESP8266**
- **HC-SR04 Ultrasonic Sensor**
- **Breadboard dan jumper wires**
- **LED built-in** (untuk indikator status)

## Wiring Diagram

### ESP32:
```
HC-SR04    ESP32
VCC    ->  5V
GND    ->  GND
Trig   ->  GPIO 5
Echo   ->  GPIO 18
```

### ESP8266:
```
HC-SR04    ESP8266
VCC    ->  3.3V
GND    ->  GND
Trig   ->  D1 (GPIO 5)
Echo   ->  D2 (GPIO 4)
```

## Library Dependencies

Install library berikut melalui Arduino IDE Library Manager:

1. **ArduinoJson** (by Benoit Blanchon)
2. **ESP32** atau **ESP8266WiFi** (built-in)

## Konfigurasi

Edit variabel berikut di file `sensor_jarak_esp.ino`:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_SSID";        // SSID WiFi Anda
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"; // Password WiFi Anda
const char* SERVER_IP = "192.168.1.100";          // IP address server Flask
```

## Fitur

### 1. **Pembacaan Sensor HC-SR04**
- Membaca jarak setiap 2 detik
- Range: 2-400 cm
- Validasi pembacaan sensor

### 2. **Koneksi WiFi**
- Auto-connect ke WiFi
- Auto-reconnect jika terputus
- Indikator LED saat connecting

### 3. **HTTP POST ke Flask Server**
- Kirim JSON: `{"distance": value}`
- Endpoint: `http://<SERVER_IP>:5000/api/distance`
- Response handling lengkap

### 4. **Indikator LED Status**
- **Solid ON**: WiFi terhubung & status Aman
- **Blink Pelan**: Status Waspada (3x blink)
- **Blink Cepat**: Status Bahaya (6x blink)
- **Blink saat connecting**: Sedang menghubungkan WiFi

### 5. **Serial Monitor Output**
```
=== Sensor Jarak Mobil - ESP32 ===
Menghubungkan ke WiFi: MyWiFi
WiFi terhubung!
IP Address: 192.168.1.101
Jarak terukur: 25.4 cm
Mengirim data: {"distance":25.4}
HTTP Response Code: 200
✅ Data berhasil dikirim!
Status: Waspada
Rekomendasi: Kurangi Kecepatan
```

## Upload dan Testing

1. **Buka Arduino IDE**
2. **Install ESP32/ESP8266 board** via Board Manager
3. **Install library** ArduinoJson
4. **Edit konfigurasi** WiFi dan server IP
5. **Upload sketch** ke board
6. **Buka Serial Monitor** (115200 baud)
7. **Pastikan Flask server berjalan** di `http://<SERVER_IP>:5000`

## Troubleshooting

### WiFi tidak terhubung:
- Cek SSID dan password
- Pastikan ESP dalam jangkauan WiFi
- Cek Serial Monitor untuk error

### HTTP Error:
- Pastikan Flask server berjalan
- Cek IP address server
- Pastikan port 5000 tidak diblokir firewall

### Sensor tidak akurat:
- Cek wiring HC-SR04
- Pastikan power supply stabil
- Hindari interferensi objek di sekitar sensor

## Integration dengan Flask

Sketch ini terintegrasi penuh dengan sistem Flask:
- Data otomatis masuk ke database
- Tampil real-time di dashboard web
- Chart otomatis terupdate
- Riwayat tersimpan di modal

## Customization

### Ubah interval pengiriman:
```cpp
const unsigned long SEND_INTERVAL = 5000; // 5 detik
```

### Ubah pin sensor:
```cpp
const int TRIG_PIN = 12;  // Pin trigger
const int ECHO_PIN = 14;  // Pin echo
```

### Tambah sensor lain:
Tambahkan pembacaan sensor tambahan di fungsi `loop()` dan kirim dalam JSON yang sama.