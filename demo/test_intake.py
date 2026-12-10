import sqlite3
import tempfile
import unittest
from pathlib import Path

from intake import submit


class IntakeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test.sqlite"

    def test_retry_keeps_ticket_across_database_connections(self):
        first, duplicate = submit(self.path, "x", "Example Crew", "Schedule changes")
        self.assertFalse(duplicate)
        self.assertEqual(submit(self.path, "x", "Example Crew", "Schedule changes"), (first, True))

    def test_new_submission_gets_a_new_ticket(self):
        first, _ = submit(self.path, "x", "Example Crew", "Schedule changes")
        second, _ = submit(self.path, "y", "Example Crew", "Schedule changes")
        self.assertNotEqual(first, second)

    def test_changed_body_does_not_reuse_or_create_ticket(self):
        submit(self.path, "x", "Example Crew", "Schedule changes")
        with self.assertRaises(ValueError):
            submit(self.path, "x", "Example Crew", "Different workflow")
        with sqlite3.connect(self.path) as db:
            self.assertEqual(db.execute("SELECT status FROM receipt").fetchall(), [("NEEDS_REVIEW",)])

    def test_missing_workflow_is_rejected_before_write(self):
        with self.assertRaises(ValueError):
            submit(self.path, "x", "Example Crew", " ")
        self.assertFalse(self.path.exists())


if __name__ == "__main__":
    unittest.main()
