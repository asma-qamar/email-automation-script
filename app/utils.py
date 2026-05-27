from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import re
from typing import Any, Iterable


EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")


def validate_email(email: str) -> bool:
    email = (email or "").strip()
    if not email:
        return False
    return EMAIL_REGEX.match(email) is not None


def create_required_folders(project_root: Path) -> None:
    (project_root / "logs").mkdir(parents=True, exist_ok=True)
    (project_root / "data").mkdir(parents=True, exist_ok=True)
    (project_root / "templates").mkdir(parents=True, exist_ok=True)
    (project_root / "attachments").mkdir(parents=True, exist_ok=True)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def save_send_history(
    history_csv: Path,
    *,
    recipient_name: str,
    recipient_email: str,
    company: str,
    subject: str,
    status: str,
    error_message: str = "",
    dry_run: bool,
) -> None:
    history_csv.parent.mkdir(parents=True, exist_ok=True)
    file_exists = history_csv.exists()

    fieldnames = [
        "timestamp_utc",
        "recipient_name",
        "recipient_email",
        "company",
        "subject",
        "status",
        "dry_run",
        "error_message",
    ]

    with history_csv.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "timestamp_utc": _utc_now_iso(),
                "recipient_name": recipient_name,
                "recipient_email": recipient_email,
                "company": company,
                "subject": subject,
                "status": status,
                "dry_run": str(dry_run),
                "error_message": error_message,
            }
        )


def safe_print_summary(
    *,
    total_contacts: int,
    sent: int,
    failed: int,
    dry_run: bool,
) -> None:
    print("\n=== Summary ===")
    print(f"Total contacts: {total_contacts}")
    print(f"Emails sent:    {sent}")
    print(f"Emails failed:  {failed}")
    print(f"Dry run:        {dry_run}")

