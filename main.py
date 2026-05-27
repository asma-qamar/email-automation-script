from __future__ import annotations

from pathlib import Path
import time

from app.config import load_config
from app.contact_loader import load_contacts
from app.email_sender import EmailSender
from app.logger_setup import setup_logger
from app.template_manager import TemplateManager
from app.utils import create_required_folders, save_send_history, safe_print_summary


def main() -> None:
    project_root = Path(__file__).resolve().parent
    create_required_folders(project_root)

    config = load_config(project_root)
    logger = setup_logger(project_root / "logs" / "email_automation.log")

    contacts_path = project_root / "data" / "contacts.csv"
    template_path = project_root / "templates" / "email_template.html"
    history_path = project_root / "data" / "send_history.csv"

    print("Loading contacts and template...")
    contacts = load_contacts(contacts_path)
    template_manager = TemplateManager(template_path)
    sender = EmailSender(config, logger)

    if not contacts:
        print("No valid contacts found in data/contacts.csv. Nothing to send.")
        safe_print_summary(total_contacts=0, sent=0, failed=0, dry_run=config.dry_run)
        return

    print(f"Found {len(contacts)} valid contact(s).")
    print(f"Dry run is {'ON' if config.dry_run else 'OFF'}.")

    sent = 0
    failed = 0

    for i, contact in enumerate(contacts, start=1):
        subject = config.default_subject
        html_body = template_manager.render(contact)

        print(f"[{i}/{len(contacts)}] Sending to {contact.email}...")
        result = sender.send_email(
            to_email=contact.email,
            subject=subject,
            html_body=html_body,
            attachments=None,  # Add paths here if you want attachments.
        )

        if result.success:
            sent += 1
            logger.info("SENT to %s (%s)", contact.email, contact.name)
            save_send_history(
                history_path,
                recipient_name=contact.name,
                recipient_email=contact.email,
                company=contact.company,
                subject=subject,
                status="sent",
                error_message="",
                dry_run=config.dry_run,
            )
        else:
            failed += 1
            logger.error("FAILED to %s (%s): %s", contact.email, contact.name, result.error_message)
            save_send_history(
                history_path,
                recipient_name=contact.name,
                recipient_email=contact.email,
                company=contact.company,
                subject=subject,
                status="failed",
                error_message=result.error_message,
                dry_run=config.dry_run,
            )

        if i < len(contacts) and config.email_delay_seconds > 0:
            time.sleep(config.email_delay_seconds)

    safe_print_summary(
        total_contacts=len(contacts),
        sent=sent,
        failed=failed,
        dry_run=config.dry_run,
    )


if __name__ == "__main__":
    main()

