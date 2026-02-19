from user_repo import UserRepository

class UserService:

    def get_active_username(self, user_id):
        repo = UserRepository()
        user = repo.get_user_by_id(user_id)

        if not user:
            return "User Not Found"

        if not user["is_active"]:
            return "User is Inactive"

        return user["name"]
