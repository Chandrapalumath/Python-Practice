from unittest import TestCase
from unittest.mock import Mock, patch
import function

class TestMocking(TestCase):
    def test_mock(self):
        with patch('function.divide') as mock_divide:
            mock_divide.return_value = 10
            result = function.divide(10, 2)
            self.assertEqual(10, result)
            mock_divide.assert_called_once_with(10, 2)
    @patch('function.divide')
    def test_mock2(self, mock_divide):
        mock_divide.return_value = 10
        result = function.divide(10, 2)
        self.assertEqual(10, result)
        mock_divide.assert_called_once_with(10, 2)
    