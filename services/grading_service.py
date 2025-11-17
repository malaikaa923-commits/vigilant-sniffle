from database.db import grades
from models.grade import Grade

class GradingService:

    @staticmethod
    def give_grade(assignment_id, marks):
        grade = Grade(assignment_id, marks)
        grades.append(grade)
        return grade
