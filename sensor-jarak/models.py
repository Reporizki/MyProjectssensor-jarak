from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# Inisialisasi SQLAlchemy
db = SQLAlchemy()

class DistanceRecord(db.Model):
    """Model untuk menyimpan record jarak sensor"""
    
    __tablename__ = 'distance_records'
    
    id = db.Column(db.Integer, primary_key=True)
    distance = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    recommendation = db.Column(db.String(100), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    def __init__(self, distance: float, status: str, recommendation: str, timestamp: datetime = None):
        """
        Inisialisasi DistanceRecord
        
        Args:
            distance (float): Jarak dalam cm
            status (str): Status evaluasi (Sangat Aman, Aman, Waspada, Bahaya)
            recommendation (str): Rekomendasi aksi
            timestamp (datetime, optional): Waktu record. Defaults to datetime.utcnow()
        """
        self.distance = distance
        self.status = status
        self.recommendation = recommendation
        self.timestamp = timestamp or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Konversi object ke dictionary untuk JSON response"""
        return {
            'id': self.id,
            'distance': self.distance,
            'status': self.status,
            'recommendation': self.recommendation,
            'timestamp': self.timestamp.isoformat()
        }
    
    def __repr__(self):
        return f'<DistanceRecord {self.id}: {self.distance}cm - {self.status}>'