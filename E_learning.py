class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email


class Student(User):
    def __init__(self, username, email):
        super().init(username, email)
        self.enrolled_courses = []

    def enroll(self, course):
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            course.add_student(self)
            print(f"{self.username} enrolled in {course.title}")
        else:
            print(f"{self.username} is already enrolled in {course.title}")


class Teacher(User):
    def __init__(self, username, email):
        super().init(username, email)
        self.courses_created = []

    def create_course(self, title, description):
        course = Course(title, description, self)
        self.courses_created.append(course)
        print(f"Teacher {self.username} created the course: {title}")
        return course

class Course:
    def __init__(self, title, description, instructor):
        self.title = title
        self.description = description
        self.instructor = instructor
        self.students = []
        self.lessons = []

    def add_student(self, student):
        self.students.append(student)

    def add_lesson(self, lesson_title, content):
        lesson = {"title": lesson_title, "content": content}
        self.lessons.append(lesson)
        print(f"Lesson '{lesson_title}' added to {self.title}")

    def show_course_details(self):
        print(f"\nCourse: {self.title}")
        print(f"Description: {self.description}")
        print(f"Instructor: {self.instructor.username}")
        print("Lessons:")
        for lesson in self.lessons:
            print(f" - {lesson['title']}")
        print("Students Enrolled:", [student.username for student in self.students])


# Create an instructor
instructor1 = Instructor("Alice", "alice@email.com")

# Instructor creates a course
python_course = instructor1.create_course("Python Basics", "Learn the fundamentals of Python.")

# Add lessons to the course
python_course.add_lesson("Introduction", "Welcome to Python Basics!")
python_course.add_lesson("Variables", "Understanding variables in Python.")

# Create students
student1 = Student("Bob", "bob@email.com")
student2 = Student("Charlie", "charlie@email.com")

# Enroll student in the course
student1.enroll(python_course)
student2.enroll(python_course)

# Show course details
python_course.show_course_details()
