from services.auth_service import AuthService

def login_screen():
    print("\n--- Login ---")
    uid = input("Enter User ID: ")
    pw = input("Enter Password: ")

    user = AuthService.login(uid, pw)

    if user:
        print(f"Welcome, {user.name}! ({user.role})")
        return user
    else:
        print("Invalid login!")
        return None
