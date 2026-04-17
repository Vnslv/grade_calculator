from calculator import get_all_students

def show_report():
    students = get_all_students()
    if not students:
        print("\nNo students found.")
        return
    
    print("\n" + "=" * 80)
    print(f"{'ID':<10} | {'Name':<20} | {'Average':<10} | {'Status':<10}")
    print("-" * 80)
    
    for student in students:
        print(f"{student['id']:<10} | {student['name']:<20} | {student['average']:<10.2f} | {student['status']:<10}")
    
    print("=" * 80 + "\n")
