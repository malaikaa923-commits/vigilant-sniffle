from ui.login_ui import login_screen
from ui.course_creation_ui import course_creation_screen
from services.course_service import CourseService
from database.db import users
from models.user import User

# Add sample users
users.append(User("admin1", "Admin", "Admin", "123"))
users.append(User("t1", "Teacher One", "Teacher", "111"))
users.append(User("s1", "Student One", "Student", "222"))

def main():
    print("=== Online Course Management System ===")

    user = None
    while not user:
        user = login_screen()

    if user.role == "Teacher":
        print("\n1. Create Course")
        print("2. View My Courses")

        choice = input("Enter option: ")

        if choice == "1":
            course_creation_screen(user)
        elif choice == "2":
            for c in CourseService.list_courses():
                if c.teacher_id == user.user_id:
                    print("Course:", c.title)

if __name__ == "__main__":
    main()
