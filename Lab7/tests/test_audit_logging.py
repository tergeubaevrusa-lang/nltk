import json
from datetime import datetime
from unittest import TestCase
from tempfile import TemporaryDirectory
from pathlib import Path
from app.main import handle

class Audit(TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name)/"log"

    def events(self):
        rows = [json.loads(line) for line in self.path.read_text().splitlines()]
        for row in rows:
            self.assertIsNotNone(datetime.fromisoformat(row["time"]).tzinfo)
        return [row["event"] for row in rows]

    def test_mask_and_reply(self):
        handle("Hello john@example.com", self.path)
        self.assertEqual(self.events(), ["REQUEST_RECEIVED","PII_MASKED",
                                         "CONTROL_TRIGGERED","AI_RESPONSE_GENERATED"])

    def test_review(self):
        handle("loan", self.path)
        self.assertEqual(self.events(), ["REQUEST_RECEIVED","CONTROL_TRIGGERED",
                                         "HUMAN_REVIEW_REQUESTED"])

    def test_no_content(self):
        handle("token=abc123 john@example.com +123456789", self.path)
        for value in ("abc123","john","123456789"):
            self.assertNotIn(value, self.path.read_text())
