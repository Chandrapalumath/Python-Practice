from unittest import TestCase
from unittest.mock import Mock
from UnitTest.inmemory_user_repo import InMemoryUserRepository
from user_service import UserService


class TestUserService(TestCase):

    def test_active_user(self):
        mock_repo = Mock()

        mock_repo.get_user_by_id.return_value = {
            "id": 1,
            "name": "Chandrapal",
            "is_active": True
        }

        service = UserService(mock_repo)

        result = service.get_active_username(1)

        self.assertEqual(result, "Chandrapal")
        mock_repo.get_user_by_id.assert_called_once_with(1)


    def test_with_inmemory_repo(self):
        repo = InMemoryUserRepository()
        service = UserService(repo)

        result = service.get_active_username(1)

        self.assertEqual(result, "Chandrapal")

