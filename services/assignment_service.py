from database.db import assignments
from models.assignment import Assignment

class AssignmentService:

    @staticmethod
    def upload_assignment(aid, cid, sid, file_path):
        new_a = Assignment(aid, cid, sid, file_path)
        assignments.append(new_a)
        return new_a
