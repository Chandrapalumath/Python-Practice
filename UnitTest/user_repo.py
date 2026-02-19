class UserRepository:
    def get_user_by_id(self, user_id):
        print("Fetching from DB...")
        
        fake_db = {
            1: {"id": 1, "name": "Chandrapal", "is_active": True},
            2: {"id": 2, "name": "Rahul", "is_active": False}
        }

        return fake_db.get(user_id)
