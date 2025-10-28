import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the root directory to the Python path to allow importing 'create_executable'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import create_executable

class TestCreateExecutable(unittest.TestCase):

    @patch('os.path.exists', return_value=True)
    @patch('subprocess.Popen')
    def test_create_executable_command(self, mock_popen, mock_exists):
        """Verify that the PyInstaller command is constructed with the correct arguments."""
        # Arrange
        mock_process = MagicMock()
        mock_process.stdout.readline.side_effect = ["", ""] # Simulate end of output
        mock_process.poll.return_value = 0 # Simulate process finishing
        mock_popen.return_value = mock_process

        # Act
        create_executable.create_executable()

        # Assert
        mock_popen.assert_called_once()
        args, _ = mock_popen.call_args
        command_list = args[0]

        # Check for key arguments
        self.assertIn("--onefile", command_list)
        self.assertIn("--windowed", command_list)
        self.assertIn("--hidden-import", command_list)
        self.assertIn("openpyxl", command_list)
        self.assertIn("--exclude-module", command_list)
        self.assertIn("PyQt5", command_list)
        self.assertEqual(command_list[-1], "src/main.py")

if __name__ == '__main__':
    unittest.main()