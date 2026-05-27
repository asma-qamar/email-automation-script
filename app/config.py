from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv


def _parse_bool(value: str | None, default: bool) -> bool:
    if value is None:
        return default
    v = value.strip().lower()
    if v in {"1", "true", "t", "yes", "y", "on"}:
        return True
    if v in {"0", "false", "f", "no", "n", "off"}:
        return False
    return default


def _parse_int(value: str | None, default: int) -> int:
    if value is None:
        return default
    try:
        return int(value.strip())
    except ValueError:
        return default


@dataclass(frozen=True)
class Config:
    smtp_server: str
    smtp_port: int
    sender_email: str
    sender_password: str
    default_subject: str
    dry_run: bool
    email_delay_seconds: float
    max_retries: int


def load_config(project_root: Path) -> Config:
    """
    Load environment variables from .env (if present) and return validated config.
    Never hardcode real credentials in code.
    """
    load_dotenv(project_root / ".env")

    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com").strip()
    smtp_port = _parse_int(os.getenv("SMTP_PORT"), 587)
    sender_email = (os.getenv("SENDER_EMAIL") or "").strip()
    sender_password = (os.getenv("SENDER_PASSWORD") or "").strip()
    default_subject = (os.getenv("DEFAULT_SUBJECT") or "Automated Email").strip()
    dry_run = _parse_bool(os.getenv("DRY_RUN"), True)
    email_delay_seconds = float(os.getenv("EMAIL_DELAY_SECONDS", "2").strip() or "2")
    max_retries = _parse_int(os.getenv("MAX_RETRIES"), 3)

    # Basic validation (credentials are not required in dry-run).
    missing: list[str] = []
    if not smtp_server:
        missing.append("SMTP_SERVER")
    if smtp_port <= 0:
        missing.append("SMTP_PORT")
    if not sender_email:
        missing.append("SENDER_EMAIL")
    if not dry_run and not sender_password:
        missing.append("SENDER_PASSWORD")
    if max_retries < 0:
        missing.append("MAX_RETRIES")
    if email_delay_seconds < 0:
        missing.append("EMAIL_DELAY_SECONDS")

    if missing:
        raise ValueError(
            "Missing/invalid required environment variables: "
            + ", ".join(missing)
            + ". See .env.example."
        )

    return Config(
        smtp_server=smtp_server,
        smtp_port=smtp_port,
        sender_email=sender_email,
        sender_password=sender_password,
        default_subject=default_subject,
        dry_run=dry_run,
        email_delay_seconds=email_delay_seconds,
        max_retries=max_retries,
    )

