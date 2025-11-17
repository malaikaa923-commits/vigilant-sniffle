class User:
    def __init__(self, user_id, name, role, password):
        self.user_id = user_id
        self.name = name
        self.role = role   # Admin / Teacher / Student
        self.password = password
