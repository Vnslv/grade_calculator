import pytest
import os
import json
from calculator import add_student, add_grade, compute_average, check_status
import storage

@pytest.fixture(autouse=True)
def clean_data():
    # Setup: Create a fresh students.json for each test
    storage.DATA_FILE = "data/test_students.json"
    with open(storage.DATA_FILE, "w") as f:
        json.dump({"students": []}, f)
    yield
    # Teardown: Remove test data
    if os.path.exists(storage.DATA_FILE):
        os.remove(storage.DATA_FILE)

def test_add_student():
    student = add_student("S001", "Juan Dela Cruz")
    assert student["id"] == "S001"
    assert student["name"] == "Juan Dela Cruz"
    assert student["grades"] == {}
    
    # Check if saved to JSON
    data = storage.load_data()
    assert len(data["students"]) == 1
    assert data["students"][0]["id"] == "S001"

def test_add_duplicate_student():
    add_student("S001", "Juan Dela Cruz")
    with pytest.raises(ValueError, match="already exists"):
        add_student("S001", "Juan Dela Cruz")

def test_add_valid_grade():
    add_student("S001", "Juan Dela Cruz")
    student = add_grade("S001", "Math", 88)
    assert student["grades"]["Math"] == 88
    assert student["average"] == 88.0
    assert student["status"] == "Pass"

def test_add_invalid_grade():
    add_student("S001", "Juan Dela Cruz")
    with pytest.raises(ValueError, match="between 0 and 100"):
        add_grade("S001", "Math", -5)
    with pytest.raises(ValueError, match="between 0 and 100"):
        add_grade("S001", "Math", 110)

def test_compute_average():
    grades = {"Math": 88, "English": 76, "Science": 91}
    avg = compute_average(grades)
    assert avg == 85.0

def test_check_status_pass():
    assert check_status(75) == "Pass"
    assert check_status(80) == "Pass"

def test_check_status_fail():
    assert check_status(74.9) == "Fail"
    assert check_status(60) == "Fail"

def test_full_flow():
    # Full flow: add student → add grades → compute average → check status
    add_student("S001", "Juan Dela Cruz")
    add_grade("S001", "Math", 80)
    student = add_grade("S001", "English", 70)
    
    assert student["average"] == 75.0
    assert student["status"] == "Pass"
    
    add_grade("S001", "Science", 60)
    data = storage.load_data()
    assert data["students"][0]["average"] == 70.0
    assert data["students"][0]["status"] == "Fail"
