from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import List

from .utils import validate_email


@dataclass(frozen=True)
class Contact:
    name: str
    email: str
    company: str


def load_contacts(csv_path: Path) -> List[Contact]:
    if not csv_path.exists():
        raise FileNotFoundError(f"Contacts file not found: {csv_path}")

    contacts: List[Contact] = []
    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"name", "email", "company"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError(
                f"Invalid contacts CSV. Required columns: {sorted(required)}. "
                f"Found: {reader.fieldnames}"
            )

        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()
            company = (row.get("company") or "").strip()

            if not email or not validate_email(email):
                # Skip invalid or empty emails
                continue

            contacts.append(Contact(name=name or "there", email=email, company=company))

    return contacts

