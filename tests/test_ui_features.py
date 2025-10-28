import unittest
from unittest.mock import patch, MagicMock
import os
import sys
import tkinter as tk

# Add src to path to allow imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.app.main_window import MainWindow

class TestUIFeatures(unittest.TestCase):

    @patch('tkinter.Tk')
    @patch('src.app.main_window.is_first_launch', return_value=False)
    def setUp(self, mock_is_first_launch, mock_tk):
        # We patch Tk to prevent actual UI rendering during tests
        self.app = MainWindow()
        # Patch the blocking method
        self.app.wait_window = MagicMock()

    @patch('tkinter.Toplevel')
    @patch('src.app.main_window.mark_first_launch_complete')
    def test_show_user_guide(self, mock_mark_complete, mock_toplevel):
        """Test that the user guide window can be created."""
        with patch('builtins.open', unittest.mock.mock_open(read_data='# User Guide')) as mock_file:
            self.app.show_user_guide()
            mock_toplevel.assert_called_once()
            # Ensure we don't accidentally mark first launch as complete
            mock_mark_complete.assert_not_called()

    @patch('tkinter.Toplevel')
    @patch('src.app.main_window.mark_first_launch_complete')
    def test_show_user_guide_first_launch(self, mock_mark_complete, mock_toplevel):
        """Test that the user guide shows a welcome and marks first launch as complete."""
        with patch('builtins.open', unittest.mock.mock_open(read_data='# User Guide')) as mock_file:
            self.app.show_user_guide(is_first_launch=True)
            mock_toplevel.assert_called_once()
            mock_mark_complete.assert_called_once()

    @patch('tkinter.Toplevel')
    @patch('os.path.exists', return_value=True)
    def test_logo_completion_dialog_is_called(self, mock_exists, mock_toplevel):
        """Test the logo completion dialog appears."""
        logo_path = os.path.abspath(os.path.dirname(__file__))
        status_message = f"Logo scraping complete. See folder: {logo_path}"

        self.app._show_logo_completion_dialog(status_message, logo_path)

        mock_toplevel.assert_called_once()

if __name__ == '__main__':
    unittest.main()
