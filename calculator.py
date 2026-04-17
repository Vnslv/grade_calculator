from storage import load_data, save_data

def add_student(student_id, name):
    data = load_data()
    # Check if student already exists
    for student in data["students"]:
        if student["id"] == student_id:
            raise ValueError(f"Student with ID {student_id} already exists.")
    
    new_student = {
        "id": student_id,
        "name": name,
        "grades": {},
        "average": 0.0,
        "status": "Fail"
    }
    data["students"].append(new_student)
    save_data(data)
    return new_student

def add_grade(student_id, subject, score):
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100.")
    
    data = load_data()
    student = None
    for s in data["students"]:
        if s["id"] == student_id:
            student = s
            break
    
    if not student:
        raise ValueError(f"Student with ID {student_id} not found.")
    
    student["grades"][subject] = score
    student["average"] = compute_average(student["grades"])
    student["status"] = check_status(student["average"])
    
    save_data(data)
    return student

def compute_average(grades):
    if not grades:
        return 0.0
    return sum(grades.values()) / len(grades)

def check_status(average):
    return "Pass" if average >= 75 else "Fail"

def get_all_students():
    data = load_data()
    return data["students"]
