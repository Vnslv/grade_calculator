import sys
from calculator import add_student, add_grade
from report import show_report

def print_menu():
    print("\n" + "*" * 40)
    print(" STUDENT GRADE CALCULATOR ")
    print("*" * 40)
    print("1. Add Student")
    print("2. Add Grade")
    print("3. Show Report")
    print("4. Exit")
    print("*" * 40)

def main():
    while True:
        print_menu()
        choice = input("Enter choice (1-4): ")
        
        if choice == '1':
            name = input("Enter student name: ")
            student_id = input("Enter student ID: ")
            try:
                add_student(student_id, name)
                print(f"Student {name} added successfully!")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == '2':
            student_id = input("Enter student ID: ")
            subject = input("Enter subject name: ")
            try:
                score = float(input("Enter score (0-100): "))
                add_grade(student_id, subject, score)
                print(f"Grade for {subject} added successfully!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                
        elif choice == '3':
            show_report()
            
        elif choice == '4':
            print("Exiting...")
            sys.exit()
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
