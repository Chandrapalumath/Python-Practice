from unittest import TestCase
from unittest.mock import patch
from user_service2 import UserService


class TestUserService(TestCase):

    @patch("user_service2.UserRepository")
    def test_active_user(self, mock_repo_class):

        mock_repo_instance = mock_repo_class.return_value

        mock_repo_instance.get_user_by_id.return_value = {
            "id": 1,
            "name": "Chandrapal",
            "is_active": True
        }

        service = UserService()

        result = service.get_active_username(1)

        self.assertEqual(result, "Chandrapal")
        mock_repo_instance.get_user_by_id.assert_called_once_with(1)
