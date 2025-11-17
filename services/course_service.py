from database.db import courses
from models.course import Course

class CourseService:

    @staticmethod
    def create_course(course_id, title, teacher_id):
        new_course = Course(course_id, title, teacher_id)
        courses.append(new_course)
        return new_course

    @staticmethod
    def list_courses():
        return courses
