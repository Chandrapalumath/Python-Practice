from UnitTest.inmemory_user_repo import InMemoryUserRepository
from user_repo import UserRepository


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def get_active_username(self, user_id):
        user = self.repo.get_user_by_id(user_id)

        if not user:
            return "User Not Found"

        if not user["is_active"]:
            return "User is Inactive"

        return user["name"]
