import pytest
import json
import sys
import os
from unittest.mock import patch

# Tambahkan parent directory ke path untuk import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app, db
from models import DistanceRecord


@pytest.fixture
def client():
    """Fixture untuk Flask test client"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # In-memory database untuk testing
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()


class TestDistanceAPI:
    """Test cases untuk API endpoint /api/distance"""
    
    def test_post_distance_valid_input(self, client):
        """Test POST /api/distance dengan input valid (expected 200, bukan 201)"""
        # Test data valid
        test_data = {'distance': 150}
        
        response = client.post('/api/distance', 
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'distance' in data
        assert 'status' in data
        assert 'recommendation' in data
        assert data['distance'] == 150
        assert data['status'] == "Sangat Aman"
        assert data['recommendation'] == "Maju Terus"
    
    def test_post_distance_aman_condition(self, client):
        """Test POST /api/distance untuk kondisi Aman"""
        test_data = {'distance': 75}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['distance'] == 75
        assert data['status'] == "Aman"
        assert data['recommendation'] == "Maju Pelan"
    
    def test_post_distance_waspada_condition(self, client):
        """Test POST /api/distance untuk kondisi Waspada"""
        test_data = {'distance': 35}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['distance'] == 35
        assert data['status'] == "Waspada"
        assert data['recommendation'] == "Kurangi Kecepatan"
    
    def test_post_distance_bahaya_condition(self, client):
        """Test POST /api/distance untuk kondisi Bahaya"""
        test_data = {'distance': 10}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['distance'] == 10
        assert data['status'] == "Bahaya"
        assert data['recommendation'] == "Berhenti"
    
    def test_post_distance_no_json(self, client):
        """Test POST /api/distance tanpa JSON data (400)"""
        response = client.post('/api/distance')
        
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'JSON data required'
    
    def test_post_distance_missing_field(self, client):
        """Test POST /api/distance tanpa field distance (400)"""
        test_data = {'other_field': 123}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Field distance required'
    
    def test_post_distance_non_numeric(self, client):
        """Test POST /api/distance dengan distance non-numeric (400)"""
        test_data = {'distance': 'invalid'}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Distance must be numeric'
    
    def test_post_distance_negative_value(self, client):
        """Test POST /api/distance dengan distance negatif (400)"""
        test_data = {'distance': -10}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Distance must be >= 0'
    
    def test_post_distance_zero_value(self, client):
        """Test POST /api/distance dengan distance = 0 (valid)"""
        test_data = {'distance': 0}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['distance'] == 0
        assert data['status'] == "Bahaya"
        assert data['recommendation'] == "Berhenti"
    
    def test_post_distance_decimal_value(self, client):
        """Test POST /api/distance dengan nilai desimal"""
        test_data = {'distance': 25.5}
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['distance'] == 25.5
        assert data['status'] == "Waspada"
        assert data['recommendation'] == "Kurangi Kecepatan"
    
    def test_database_record_created(self, client):
        """Test bahwa record tersimpan di database"""
        test_data = {'distance': 100}
        
        # Pastikan database kosong
        assert DistanceRecord.query.count() == 0
        
        response = client.post('/api/distance',
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        
        # Cek record tersimpan
        assert DistanceRecord.query.count() == 1
        
        record = DistanceRecord.query.first()
        assert record.distance == 100
        assert record.status == "Aman"
        assert record.recommendation == "Maju Pelan"
        assert record.timestamp is not None


if __name__ == "__main__":
    pytest.main([__file__])