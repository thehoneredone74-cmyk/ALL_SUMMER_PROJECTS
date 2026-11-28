students = {}

def add_student():
    name = input("Enter student's name: ").strip()
    if name in students:
        print("Student exists!")
    else:
        students[name] = {"grades": [], "courses": set()}
        print("Student added!")

def add_grade():
    name = input("Enter the name: ").strip()
    if name in students:
        try:
            grade = float(input("Enter the grade: "))
            students[name]["grades"].append(grade)
            print("Grade added!")
        except ValueError:
            print("Invalid grade! Enter a number.")
    else:
        print("Student not found!")

def add_course():
    name = input("Enter the name: ").strip()
    if name in students:
        course = input("Enter the course name: ")
        students[name]["courses"].add(course)
        print("Course added!")
    else:
        print("Student not found!")

def get_average():
    name = input("Enter the name: ").strip()
    if name not in students:
        print("Student not found!")
    else:
        grades = students[name]["grades"]
        if not grades:
            print("No grades yet!")
        else:
            avg = sum(grades) / len(grades)
            print(f"{name}'s average is {avg:.1f}")

def get_honor_roll():
    honor_students = []
    for name in students:
        grades = students[name]["grades"]
        if grades:
            avg = sum(grades) / len(grades)
            if avg > 85:
                honor_students.append(name)
    
    if honor_students:
        print("=== HONOR ROLL ===")
        for student in honor_students:
            print(student)
    else:
        print("No honor roll students.")

def display_all():
    if not students:
        print("No students found!")
        return
    
    print("=== ALL STUDENTS ===")
    for name, data in students.items():
        grades = data["grades"]
        courses = data["courses"]
        
        if grades:
            avg = sum(grades) / len(grades)
            avg_display = f"{avg:.1f}"
        else:
            avg_display = "No grades"
        
        print(f"{name}:")
        print(f"    Grades: {grades}")
        print(f"    Average: {avg_display}")
        print(f"    Courses: {courses}")

def display_menu():
    print("\n=== STUDENT GRADE MANAGER ===")
    print("1. Add student")
    print("2. Add grade")
    print("3. Add course")
    print("4. View student average")
    print("5. View honor roll")
    print("6. View all students")
    print("7. Exit")

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_grade()
    elif choice == "3":
        add_course()
    elif choice == "4":
        get_average()
    elif choice == "5":
        get_honor_roll()
    elif choice == "6":
        display_all()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
