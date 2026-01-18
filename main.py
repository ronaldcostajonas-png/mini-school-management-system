from student import Student
from course import Course

def show_all_students():
    try:
        with open("students.txt", "r") as file:
            print("\n--- All Students ---")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No student data found!")

if __name__ == "__main__":
    student1 = Student("Rahim", 1, "pass123")

    course1 = Course("Python")
    course2 = Course("Django")

    student1.enroll_course(course1)
    student1.enroll_course(course2)

    student1.save_to_file()

    student2 = Student("Jonas", 2, "pass124")

    course1 = Course("Python")
    course2 = Course("Django")

    student2.enroll_course(course1)
    student2.enroll_course(course2)

    student2.save_to_file()
    show_all_students()
