"""
Template Engine

Reads template files and replaces placeholders.
"""

from pathlib import Path


class TemplateEngine:
    """Simple template engine."""

    @staticmethod
    def load(template_path: Path) -> str:
        """Load a template file."""
        return template_path.read_text(encoding="utf-8")

    @staticmethod
    def render(template: str, variables: dict[str, str]) -> str:
        """Replace placeholders in a template."""

        for key, value in variables.items():
            template = template.replace(
                f"{{{{{key}}}}}",
                value,
            )

        return template