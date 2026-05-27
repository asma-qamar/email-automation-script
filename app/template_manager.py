from __future__ import annotations

from pathlib import Path

from .contact_loader import Contact


class TemplateManager:
    def __init__(self, template_path: Path) -> None:
        self.template_path = template_path
        self._template_cache: str | None = None

    def load_template(self) -> str:
        if self._template_cache is not None:
            return self._template_cache
        if not self.template_path.exists():
            raise FileNotFoundError(f"Template file not found: {self.template_path}")
        self._template_cache = self.template_path.read_text(encoding="utf-8")
        return self._template_cache

    def render(self, contact: Contact) -> str:
        template = self.load_template()
        return (
            template.replace("{{name}}", contact.name)
            .replace("{{email}}", contact.email)
            .replace("{{company}}", contact.company)
        )
