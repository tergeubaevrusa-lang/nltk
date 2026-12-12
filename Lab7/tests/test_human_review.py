from unittest import TestCase
from unittest.mock import Mock
from tempfile import TemporaryDirectory
from pathlib import Path
from app.human_review import needs_review
from app.main import handle

class Oversight(TestCase):
    def test_loan_blocks_model(self):
        spy = Mock()
        with TemporaryDirectory() as d:
            result = handle("Should this customer receive a loan?", Path(d)/"log", spy)
        self.assertIn("PENDING_REVIEW", result)
        spy.assert_not_called()

    def test_sensitive(self):
        for text in ("REFUND", "Одобрить кредит?", "Несие беру"):
            self.assertTrue(needs_review(text))

    def test_greeting(self):
        self.assertFalse(needs_review("Hello"))
