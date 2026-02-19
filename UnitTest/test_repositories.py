import unittest
import sqlite3
from reposoitories import UserRepository

class TestUserRepository(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(':memory:')
        self.repo = UserRepository(self.connection)
        self.repo.create_table()

    def tearDown(self):
        # The database is automatically destroyed when the connection closes
        self.connection.close()

    def test_add_and_get_user(self):
        user_id = self.repo.add_user("Alice")
        user = self.repo.get_user_by_id(user_id)

        self.assertIsNotNone(user)
        self.assertEqual(user[1], "Alice")

    def test_get_nonexistent_user(self):
        user = self.repo.get_user_by_id(999)
        self.assertIsNone(user)

if __name__ == '__main__':
    unittest.main()
