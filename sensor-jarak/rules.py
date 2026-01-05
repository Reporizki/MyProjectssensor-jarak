from typing import Dict, Any, Tuple

def evaluate_distance(distance_cm: float) -> Tuple[str, str]:
    """
    Evaluasi jarak sensor dan berikan status serta rekomendasi.
    
    Berdasarkan spesifikasi distance.spec.yaml:
    - Sangat Aman: distance > 100 cm → "Maju Terus"
    - Aman: distance > 50 and distance <= 100 cm → "Maju Pelan"
    - Waspada: distance > 20 and distance <= 50 cm → "Kurangi Kecepatan"
    - Bahaya: distance <= 20 cm → "Berhenti"
    
    Args:
        distance_cm (float): Jarak dalam centimeter
        
    Returns:
        Tuple[str, str]: (status, recommendation)
        
    Examples:
        >>> evaluate_distance(150)
        ('Sangat Aman', 'Maju Terus')
        
        >>> evaluate_distance(75)
        ('Aman', 'Maju Pelan')
        
        >>> evaluate_distance(35)
        ('Waspada', 'Kurangi Kecepatan')
        
        >>> evaluate_distance(15)
        ('Bahaya', 'Berhenti')
    """
    if distance_cm > 100:
        return ("Sangat Aman", "Maju Terus")
    elif distance_cm > 50:
        return ("Aman", "Maju Pelan")
    elif distance_cm > 20:
        return ("Waspada", "Kurangi Kecepatan")
    else:
        return ("Bahaya", "Berhenti")

def get_distance_details(distance_cm: float) -> Dict[str, Any]:
    """
    Dapatkan detail lengkap evaluasi jarak termasuk alert level dan color.
    
    Args:
        distance_cm (float): Jarak dalam centimeter
        
    Returns:
        Dict[str, Any]: Dictionary berisi status, recommendation, alert_level, dan color
    """
    status, recommendation = evaluate_distance(distance_cm)
    
    if distance_cm > 100:
        return {
            "status": status,
            "recommendation": recommendation,
            "alert_level": "safe",
            "color": "#28a745"
        }
    elif distance_cm > 50:
        return {
            "status": status,
            "recommendation": recommendation,
            "alert_level": "safe",
            "color": "#17a2b8"
        }
    elif distance_cm > 20:
        return {
            "status": status,
            "recommendation": recommendation,
            "alert_level": "warning",
            "color": "#ffc107"
        }
    else:
        return {
            "status": status,
            "recommendation": recommendation,
            "alert_level": "danger",
            "color": "#dc3545"
        }

def validate_distance(distance_cm: float) -> bool:
    """
    Validasi apakah nilai jarak dalam range yang valid.
    
    Args:
        distance_cm (float): Jarak dalam centimeter
        
    Returns:
        bool: True jika valid, False jika tidak
    """
    return isinstance(distance_cm, (int, float)) and 0 <= distance_cm <= 500

class DistanceRules:
    """Aturan bisnis untuk sensor jarak (backward compatibility)"""
    
    @classmethod
    def categorize_distance(cls, distance: float) -> str:
        """Kategorikan jarak berdasarkan nilai (legacy method)"""
        status, _ = evaluate_distance(distance)
        return status.lower().replace(" ", "_")
    
    @classmethod
    def get_alert_level(cls, distance: float) -> str:
        """Tentukan level alert berdasarkan jarak"""
        details = get_distance_details(distance)
        return details["alert_level"]
    
    @classmethod
    def validate_sensor_data(cls, data: Dict[str, Any]) -> bool:
        """Validasi data sensor yang masuk"""
        if 'distance' not in data:
            return False
        
        return validate_distance(data['distance'])

if __name__ == "__main__":
    """
    Contoh pemakaian fungsi evaluate_distance dan testing sesuai test cases
    dari specs/distance.spec.yaml
    """
    print("=== Testing Fungsi evaluate_distance ===\n")
    
    # Test cases dari spesifikasi
    test_cases = [
        {"name": "Test Sangat Aman", "distance": 150, "expected": ("Sangat Aman", "Maju Terus")},
        {"name": "Test Aman", "distance": 75, "expected": ("Aman", "Maju Pelan")},
        {"name": "Test Waspada", "distance": 35, "expected": ("Waspada", "Kurangi Kecepatan")},
        {"name": "Test Bahaya", "distance": 15, "expected": ("Bahaya", "Berhenti")},
    ]
    
    # Jalankan test cases
    for test in test_cases:
        result = evaluate_distance(test["distance"])
        status = "✅ PASS" if result == test["expected"] else "❌ FAIL"
        
        print(f"{test['name']}:")
        print(f"  Input: {test['distance']} cm")
        print(f"  Expected: {test['expected']}")
        print(f"  Got: {result}")
        print(f"  Status: {status}\n")
    
    print("=== Testing get_distance_details ===\n")
    
    # Test detail lengkap
    test_distances = [150, 75, 35, 15]
    for distance in test_distances:
        details = get_distance_details(distance)
        print(f"Distance: {distance} cm")
        print(f"  Status: {details['status']}")
        print(f"  Recommendation: {details['recommendation']}")
        print(f"  Alert Level: {details['alert_level']}")
        print(f"  Color: {details['color']}\n")
    
    print("=== Testing Edge Cases ===\n")
    
    # Test edge cases
    edge_cases = [0, 20, 20.1, 50, 50.1, 100, 100.1, 500]
    for distance in edge_cases:
        status, recommendation = evaluate_distance(distance)
        print(f"{distance} cm → {status}: {recommendation}")
    
    print("\n=== Testing Validation ===\n")
    
    # Test validasi
    validation_tests = [
        {"distance": 150, "expected": True},
        {"distance": -5, "expected": False},
        {"distance": 600, "expected": False},
        {"distance": "invalid", "expected": False},
    ]
    
    for test in validation_tests:
        result = validate_distance(test["distance"])
        status = "✅ PASS" if result == test["expected"] else "❌ FAIL"
        print(f"validate_distance({test['distance']}) → {result} ({status})")