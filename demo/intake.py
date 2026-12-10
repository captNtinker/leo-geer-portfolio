"""Public portfolio example: review receipts, not production integration."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import tempfile
from pathlib import Path
from uuid import uuid4


def submit(path: str | Path, submission_id: str, business: str, workflow: str) -> tuple[str, bool]:
    """Return (ticket_id, duplicate) for a new submission or exact retry."""
    key = submission_id.strip()
    values = {"business": business.strip(), "workflow": workflow.strip()}
    if not key or not all(values.values()):
        raise ValueError("Submission ID, business, and workflow are required.")
    digest = hashlib.sha256(json.dumps(values, sort_keys=True).encode()).hexdigest()
    db = sqlite3.connect(path, timeout=5)
    try:
        with db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS receipt (
                    source_id TEXT PRIMARY KEY,
                    digest TEXT NOT NULL,
                    ticket_id TEXT NOT NULL UNIQUE,
                    status TEXT NOT NULL CHECK (status = 'NEEDS_REVIEW')
                )
            """)
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute(
                "SELECT digest, ticket_id FROM receipt WHERE source_id = ?", (key,)
            ).fetchone()
            if prior:
                if prior[0] != digest:
                    raise ValueError("This submission ID already belongs to different input.")
                return prior[1], True
            ticket = f"DEMO-{uuid4().hex[:10].upper()}"
            db.execute("INSERT INTO receipt VALUES (?, ?, ?, 'NEEDS_REVIEW')", (key, digest, ticket))
            return ticket, False
    finally:
        db.close()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "sample.sqlite"
        sample = ("sample-1", "Example Service Crew", "Confirm schedule changes")
        ticket, _ = submit(db, *sample)
        again, duplicate = submit(db, *sample)
        print(f"New case: {ticket} (needs review)")
        print(f"Retry:    {again} (duplicate={duplicate})")
