# Sensor Jarak Mobil — Monitoring Keselamatan

Aplikasi Flask untuk monitoring sensor jarak dengan dashboard real-time, terintegrasi dengan hardware ESP32/ESP8266 dan sensor HC-SR04.

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Clone atau download project
cd sensor-jarak

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Jalankan Aplikasi

```bash
# Method 1: Direct run
python app.py

# Method 2: Flask command
export FLASK_APP=app.py
flask run --host=0.0.0.0 --port=5000

# Windows (PowerShell):
$env:FLASK_APP="app.py"
flask run --host=0.0.0.0 --port=5000
```

Aplikasi akan berjalan di `http://localhost:5000`

### 3. Testing

```bash
# Jalankan semua tests
pytest

# Test specific file
pytest tests/test_rules.py
pytest tests/test_api.py
```

## 📡 API Endpoints

### POST /api/distance
Kirim data jarak sensor baru

**Request:**
```bash
curl -X POST http://localhost:5000/api/distance \
  -H "Content-Type: application/json" \
  -d '{"distance": 25.5}'
```

**Response (200):**
```json
{
  "distance": 25.5,
  "status": "Waspada",
  "recommendation": "Kurangi Kecepatan"
}
```

**Error Response (400):**
```json
{
  "error": "Distance must be >= 0"
}
```

### GET /api/history
Ambil 50 rekaman terbaru

**Request:**
```bash
curl http://localhost:5000/api/history
```

**Response:**
```json
[
  {
    "id": 15,
    "distance": 25.5,
    "status": "Waspada",
    "recommendation": "Kurangi Kecepatan",
    "timestamp": "2025-12-10T23:15:30.123456"
  },
  {
    "id": 14,
    "distance": 150.0,
    "status": "Sangat Aman",
    "recommendation": "Maju Terus",
    "timestamp": "2025-12-10T23:15:28.098765"
  }
]
```

## 🏗️ Struktur Project

```
sensor-jarak/
├── app.py                      # Flask application
├── models.py                   # SQLAlchemy models
├── rules.py                    # Business logic
├── requirements.txt            # Python dependencies
├── pytest.ini                 # Test configuration
├── specs/
│   └── distance.spec.yaml      # API specification & rules
├── templates/
│   └── index.html              # Dashboard UI
├── static/
│   ├── css/style.css           # Custom styling
│   └── js/chart.js             # Chart.js integration
├── tests/
│   ├── test_rules.py           # Business logic tests
│   └── test_api.py             # API endpoint tests
└── arduino/
    ├── sensor_jarak_esp.ino    # ESP32 sketch
    ├── sensor_jarak_esp8266.ino # ESP8266 sketch
    └── README.md               # Hardware documentation
```

## 🎯 Fitur

### Dashboard Web
- **Real-time monitoring** jarak sensor
- **Status badge** berwarna (Hijau/Kuning/Merah)
- **Chart interaktif** dengan Chart.js
- **Modal riwayat** dengan tabel data
- **Responsive design** dengan Bootstrap 5

### Business Rules
- **Sangat Aman**: > 100 cm → "Maju Terus"
- **Aman**: 51-100 cm → "Maju Pelan"
- **Waspada**: 21-50 cm → "Kurangi Kecepatan"
- **Bahaya**: ≤ 20 cm → "Berhenti"

### Hardware Integration
- **ESP32/ESP8266** dengan WiFi
- **HC-SR04** ultrasonic sensor
- **Auto-reconnect** WiFi
- **LED indicators** untuk status
- **HTTP POST** setiap 2 detik

## 🧪 Testing

### Test Coverage
- **Business Logic**: `test_rules.py`
  - Semua kondisi jarak (>100, 60, 35, 10)
  - Edge cases dan decimal values
- **API Endpoints**: `test_api.py`
  - Valid input (200 response)
  - Invalid input (400 response)
  - Database integration

### Run Tests
```bash
# All tests dengan verbose
pytest -v

# Specific test file
pytest tests/test_rules.py -v

# Test dengan coverage
pytest --cov=. tests/
```

## 🔧 Development

### Database
- **SQLite** (`data.db`) untuk development
- **SQLAlchemy ORM** dengan Flask-SQLAlchemy
- **Auto-create tables** saat startup

### API Testing
```bash
# Test valid input
curl -X POST http://localhost:5000/api/distance \
  -H "Content-Type: application/json" \
  -d '{"distance": 75}'

# Test invalid input
curl -X POST http://localhost:5000/api/distance \
  -H "Content-Type: application/json" \
  -d '{"distance": -10}'

# Get history
curl http://localhost:5000/api/history | jq '.[0:3]'
```

### Hardware Setup
1. **Upload Arduino sketch** ke ESP32/ESP8266
2. **Edit WiFi credentials** dan server IP
3. **Connect HC-SR04** sensor
4. **Monitor Serial** untuk debugging

## 📊 Monitoring

### Web Dashboard
- Akses: `http://localhost:5000`
- Real-time chart updates
- Status indicators
- History modal

### Serial Monitor (Arduino)
```
=== Sensor Jarak Mobil - ESP32 ===
WiFi terhubung! IP: 192.168.1.101
Jarak terukur: 25.4 cm
✅ Data berhasil dikirim!
Status: Waspada
```

## 🚗 Use Cases

- **Parking assist** system
- **Collision avoidance** untuk robot
- **Distance monitoring** untuk conveyor belt
- **Safety system** untuk kendaraan
- **IoT sensor network** integration

## 🚀 Deploy ke Cloud (Railway/Render)

### 5 Langkah Deploy ke Railway

1. **Push ke GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Connect Railway**
   - Buka [railway.app](https://railway.app)
   - Login dengan GitHub
   - Klik "New Project" → "Deploy from GitHub repo"
   - Pilih repository `sensor-jarak`

3. **Auto Deploy**
   - Railway otomatis detect Python app
   - Build menggunakan `requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`

4. **Set Environment Variables** (Optional)
   - Di Railway dashboard → Variables
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-secret-key-here`

5. **Get Public URL**
   - Railway generate URL: `https://sensor-jarak-production.up.railway.app`
   - Update Arduino sketch dengan URL baru
   - Test dengan: `curl https://your-app.railway.app/api/history`

### 5 Langkah Deploy ke Render

1. **Push ke GitHub** (sama seperti Railway)

2. **Connect Render**
   - Buka [render.com](https://render.com)
   - Login dengan GitHub
   - Klik "New" → "Web Service"
   - Connect repository `sensor-jarak`

3. **Configure Build**
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Python Version**: `3.11.5`

4. **Set Environment Variables**
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-secret-key-here`
   - `PORT=10000` (auto-set by Render)

5. **Deploy & Test**
   - Render auto-deploy dari GitHub
   - Get URL: `https://sensor-jarak.onrender.com`
   - Test: `curl https://your-app.onrender.com/api/history`

### Update Arduino untuk Production

Setelah deploy, update Arduino sketch:

```cpp
// Ganti SERVER_IP dengan domain production
const char* SERVER_IP = "sensor-jarak-production.up.railway.app";
const int SERVER_PORT = 443; // HTTPS port

// Update URL untuk HTTPS
String serverURL = "https://" + String(SERVER_IP) + "/api/distance";
```

## 🔒 Production Notes

- Ganti `SECRET_KEY` di `app.py`
- Gunakan database production (PostgreSQL/MySQL)
- Setup reverse proxy (Nginx)
- Enable HTTPS
- Implement rate limiting
- Add authentication jika diperlukan