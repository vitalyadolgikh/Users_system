from user import User

class AdminUser(User):
    def ban_user(self, username: str):
        print(f"User {username} has been banned")