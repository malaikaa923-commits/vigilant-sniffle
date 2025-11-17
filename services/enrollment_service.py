class EnrollmentService:

    @staticmethod
    def enroll_student(course, student_id):
        if student_id not in course.students:
            course.students.append(student_id)
            return True
        return False
