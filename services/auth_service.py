from database.db import users

class AuthService:

    @staticmethod
    def login(user_id, password):
        for user in users:
            if user.user_id == user_id and user.password == password:
                return user
        return None
