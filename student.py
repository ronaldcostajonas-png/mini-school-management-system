class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.courses = []
        self.__password = password  # private variable

    def enroll_course(self, course):
        self.courses.append(course.course_name)

    def get_password(self):
        return self.__password

    def save_to_file(self):
        with open("students.txt", "a") as file:
            file.write(
                f"Roll: {self.roll}, Name: {self.name}, "
                f"Courses: {', '.join(self.courses)}\n"
            )
