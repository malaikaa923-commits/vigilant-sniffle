from services.course_service import CourseService

def course_creation_screen(teacher):
    print("\n--- Create New Course ---")
    cid = input("Course ID: ")
    title = input("Course Title: ")

    course = CourseService.create_course(cid, title, teacher.user_id)
    print("Course created successfully.")
