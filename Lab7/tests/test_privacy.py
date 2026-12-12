from unittest import TestCase
from unittest.mock import Mock
from tempfile import TemporaryDirectory
from pathlib import Path
from app.privacy import mask
from app.main import handle

class Privacy(TestCase):
    def test_email(self):
        self.assertEqual(mask("john@example.com"), "[EMAIL]")

    def test_phone(self):
        for number in ("+123456789", "+7 (701) 123-45-67", "87011234567"):
            self.assertEqual(mask(number), "[PHONE]")

    def test_plain(self):
        self.assertEqual(mask("order 123"), "order 123")

    def test_model_input(self):
        spy = Mock(return_value="ok")
        with TemporaryDirectory() as d:
            handle("Contact john@example.com or +123456789.", Path(d)/"log", spy)
        spy.assert_called_once_with("Contact [EMAIL] or [PHONE].")

    def test_failure_demo(self):
        self.assertEqual(mask('john@example.com'), 'WRONG')
