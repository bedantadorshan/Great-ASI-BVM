import json
import tempfile
import unittest
from pathlib import Path

from gsi.observability.audit import AuditLog


class AuditLogTests(unittest.TestCase):
    def test_records_json_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            AuditLog(path).record("test_event", actor="owner", details={"ok": True})
            record = json.loads(path.read_text(encoding="utf-8").strip())
            self.assertEqual(record["event"], "test_event")
            self.assertEqual(record["actor"], "owner")
            self.assertTrue(record["details"]["ok"])

    def test_rejects_empty_event(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                AuditLog(Path(directory) / "audit.jsonl").record(" ", actor="owner")


if __name__ == "__main__":
    unittest.main()
