class InMemoryUserRepository:
    def __init__(self):
        self.users = {
            1: {"id": 1, "name": "Chandrapal", "is_active": True}
        }

    def get_user_by_id(self, user_id):
        return self.users.get(user_id)
