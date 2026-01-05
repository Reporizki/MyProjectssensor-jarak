import pytest
import sys
import os

# Tambahkan parent directory ke path untuk import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rules import evaluate_distance


class TestEvaluateDistance:
    """Test cases untuk fungsi evaluate_distance"""
    
    def test_sangat_aman_condition(self):
        """Test kondisi Sangat Aman (distance > 100)"""
        distance = 150
        status, recommendation = evaluate_distance(distance)
        
        assert status == "Sangat Aman"
        assert recommendation == "Maju Terus"
    
    def test_aman_condition(self):
        """Test kondisi Aman (50 < distance <= 100)"""
        distance = 60
        status, recommendation = evaluate_distance(distance)
        
        assert status == "Aman"
        assert recommendation == "Maju Pelan"
    
    def test_waspada_condition(self):
        """Test kondisi Waspada (20 < distance <= 50)"""
        distance = 35
        status, recommendation = evaluate_distance(distance)
        
        assert status == "Waspada"
        assert recommendation == "Kurangi Kecepatan"
    
    def test_bahaya_condition(self):
        """Test kondisi Bahaya (distance <= 20)"""
        distance = 10
        status, recommendation = evaluate_distance(distance)
        
        assert status == "Bahaya"
        assert recommendation == "Berhenti"
    
    def test_edge_cases(self):
        """Test edge cases untuk batas-batas kondisi"""
        # Test tepat di batas 100
        status, recommendation = evaluate_distance(100)
        assert status == "Aman"
        assert recommendation == "Maju Pelan"
        
        # Test tepat di batas 50
        status, recommendation = evaluate_distance(50)
        assert status == "Waspada"
        assert recommendation == "Kurangi Kecepatan"
        
        # Test tepat di batas 20
        status, recommendation = evaluate_distance(20)
        assert status == "Bahaya"
        assert recommendation == "Berhenti"
        
        # Test nilai 0
        status, recommendation = evaluate_distance(0)
        assert status == "Bahaya"
        assert recommendation == "Berhenti"
    
    def test_decimal_values(self):
        """Test dengan nilai desimal"""
        # Test 100.1 (Sangat Aman)
        status, recommendation = evaluate_distance(100.1)
        assert status == "Sangat Aman"
        assert recommendation == "Maju Terus"
        
        # Test 50.1 (Aman)
        status, recommendation = evaluate_distance(50.1)
        assert status == "Aman"
        assert recommendation == "Maju Pelan"
        
        # Test 20.1 (Waspada)
        status, recommendation = evaluate_distance(20.1)
        assert status == "Waspada"
        assert recommendation == "Kurangi Kecepatan"
        
        # Test 19.9 (Bahaya)
        status, recommendation = evaluate_distance(19.9)
        assert status == "Bahaya"
        assert recommendation == "Berhenti"


if __name__ == "__main__":
    pytest.main([__file__])