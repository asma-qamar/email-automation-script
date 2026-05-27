from __future__ import annotations

import mimetypes
import smtplib
import ssl
import time
from dataclasses import dataclass
from email.message import EmailMessage
from pathlib import Path
from typing import Iterable, Optional

from .config import Config


@dataclass(frozen=True)
class SendResult:
    success: bool
    error_message: str = ""


class EmailSender:
    def __init__(self, config: Config, logger) -> None:
        self.config = config
        self.logger = logger

    def _build_message(
        self,
        *,
        to_email: str,
        subject: str,
        html_body: str,
        attachments: Optional[Iterable[Path]] = None,
    ) -> EmailMessage:
        msg = EmailMessage()
        msg["From"] = self.config.sender_email
        msg["To"] = to_email
        msg["Subject"] = subject

        # Fallback plain text + HTML alternative.
        msg.set_content("This email requires an HTML-capable email client.")
        msg.add_alternative(html_body, subtype="html")

        if attachments:
            for p in attachments:
                if not p.exists():
                    raise FileNotFoundError(f"Attachment not found: {p}")
                ctype, encoding = mimetypes.guess_type(str(p))
                if ctype is None or encoding is not None:
                    ctype = "application/octet-stream"
                maintype, subtype = ctype.split("/", 1)
                msg.add_attachment(
                    p.read_bytes(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=p.name,
                )

        return msg

    def send_email(
        self,
        *,
        to_email: str,
        subject: str,
        html_body: str,
        attachments: Optional[Iterable[Path]] = None,
    ) -> SendResult:
        if self.config.dry_run:
            self.logger.info("DRY_RUN enabled. Skipping send to %s", to_email)
            return SendResult(success=True, error_message="")

        last_error = ""
        for attempt in range(1, self.config.max_retries + 1):
            try:
                msg = self._build_message(
                    to_email=to_email,
                    subject=subject,
                    html_body=html_body,
                    attachments=attachments,
                )

                context = ssl.create_default_context()
                with smtplib.SMTP(self.config.smtp_server, self.config.smtp_port, timeout=30) as server:
                    server.ehlo()
                    server.starttls(context=context)
                    server.ehlo()
                    server.login(self.config.sender_email, self.config.sender_password)
                    server.send_message(msg)

                return SendResult(success=True, error_message="")

            except smtplib.SMTPAuthenticationError as e:
                last_error = "Authentication failed. Check SENDER_EMAIL and Gmail App Password."
                self.logger.error("%s (%s)", last_error, str(e))
                break  # Auth won't succeed by retrying.
            except (smtplib.SMTPConnectError, TimeoutError) as e:
                last_error = f"Connection error: {e}"
                self.logger.error("Attempt %s/%s failed: %s", attempt, self.config.max_retries, last_error)
            except smtplib.SMTPException as e:
                last_error = f"SMTP error: {e}"
                self.logger.error("Attempt %s/%s failed: %s", attempt, self.config.max_retries, last_error)
            except FileNotFoundError as e:
                last_error = str(e)
                self.logger.error(last_error)
                break
            except Exception as e:
                last_error = f"Unexpected error: {e}"
                self.logger.exception("Attempt %s/%s failed with unexpected error.", attempt, self.config.max_retries)

            if attempt < self.config.max_retries:
                time.sleep(min(2 * attempt, 10))

        return SendResult(success=False, error_message=last_error or "Unknown send failure")

