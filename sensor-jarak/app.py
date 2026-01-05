from flask import Flask, render_template, jsonify, request
from models import db, DistanceRecord
from rules import evaluate_distance
import os

app = Flask(__name__)

# Konfigurasi SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Inisialisasi SQLAlchemy dengan app
db.init_app(app)

@app.route('/')
def index():
    """Halaman utama dashboard sensor jarak"""
    return render_template('index.html')

@app.route('/api/distance', methods=['POST'])
def post_distance():
    """
    API endpoint untuk menerima data jarak sensor baru
    
    Expected JSON: {"distance": float}
    Returns JSON: {"distance": float, "status": str, "recommendation": str}
    """
    try:
        # Ambil data JSON dari request
        data = request.get_json()
        
        # Validasi JSON ada
        if not data:
            return jsonify({'error': 'JSON data required'}), 400
        
        # Validasi field distance ada
        if 'distance' not in data:
            return jsonify({'error': 'Field distance required'}), 400
        
        distance = data['distance']
        
        # Validasi distance adalah numeric
        if not isinstance(distance, (int, float)):
            return jsonify({'error': 'Distance must be numeric'}), 400
        
        # Validasi distance >= 0
        if distance < 0:
            return jsonify({'error': 'Distance must be >= 0'}), 400
        
        # Evaluasi jarak menggunakan rules
        status, recommendation = evaluate_distance(distance)
        
        # Simpan ke database
        record = DistanceRecord(
            distance=distance,
            status=status,
            recommendation=recommendation
        )
        
        db.session.add(record)
        db.session.commit()
        
        # Return response JSON
        return jsonify({
            'distance': distance,
            'status': status,
            'recommendation': recommendation
        })
        
    except Exception as e:
        # Handle error dan rollback jika ada
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/records', methods=['GET'])
def get_records():
    """API endpoint untuk mendapatkan history records (optional)"""
    try:
        limit = request.args.get('limit', 10, type=int)
        records = DistanceRecord.query.order_by(DistanceRecord.timestamp.desc()).limit(limit).all()
        
        return jsonify({
            'records': [record.to_dict() for record in records]
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """
    API endpoint untuk mendapatkan 50 rekaman terbaru
    
    Returns JSON: [{id, distance, status, recommendation, timestamp}, ...]
    Format timestamp: ISO 8601
    """
    try:
        records = DistanceRecord.query.order_by(DistanceRecord.timestamp.desc()).limit(50).all()
        
        # Format data sesuai permintaan
        result = []
        for record in records:
            result.append({
                'id': record.id,
                'distance': record.distance,
                'status': record.status,
                'recommendation': record.recommendation,
                'timestamp': record.timestamp.isoformat()  # Format ISO 8601
            })
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Buat database tables saat app start
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")
    
    print("Starting Flask app on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)