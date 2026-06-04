class Course:
    def __init__(self, course_id, course_name, instructor, max_capacity):
        self.course_id = course_id
        self.course_name = course_name
        self.instructor = instructor
        self.max_capacity = max_capacity
        self.enrolled_students = []  # list of student names

    def add_student(self, student_name):
        if len(self.enrolled_students) >= self.max_capacity:
            return "Course is full"
        if student_name in self.enrolled_students:
            return "Student already enrolled"
        self.enrolled_students.append(student_name)
        return "Student added successfully"

    def remove_student(self, student_name):
        if student_name not in self.enrolled_students:
            return "Student is not enrolled in this course"
        self.enrolled_students.remove(student_name)
        return "Student removed successfully"

    def get_availability(self):
        return self.max_capacity - len(self.enrolled_students)
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.enrolled_courses = []  # list of Course objects

    def enroll(self, course_obj):
        msg = course_obj.add_student(self.name)
        if msg == "Student added successfully":
            self.enrolled_courses.append(course_obj)
        return msg

    def drop_course(self, course_obj):
        msg = course_obj.remove_student(self.name)
        if msg == "Student removed successfully":
            if course_obj in self.enrolled_courses:
                self.enrolled_courses.remove(course_obj)
        return msg

    def view_courses(self):
        if not self.enrolled_courses:
            print(f"{self.name} is not enrolled in any course.")
            return
        print(f"Courses enrolled by {self.name}:")
        for course in self.enrolled_courses:
            print(f"- {course.course_name} ({course.course_id})")
courses = {}   # key: course_id, value: Course object
students = {}  # key: student_id, value: Student object

def main():
    while True:
        print("\n=== EdTech Course Enrollment System ===")
        print("1. Create a new Course")
        print("2. Register a new Student")
        print("3. Enroll a Student in a Course")
        print("4. View Student's Enrolled Courses")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number from 1-5.")
            continue

        if choice == 1:
            # TODO: create new course
            pass
        elif choice == 2:
            # TODO: register student
            pass
        elif choice == 3:
            # TODO: enroll student in course
            pass
        elif choice == 4:
            # TODO: view student's courses
            pass
        elif choice == 5:
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice! Please choose between 1-5.")

if __name__ == "__main__":
    main()                
    