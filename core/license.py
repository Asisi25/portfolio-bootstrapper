"""
LICENSE Generator
"""

from pathlib import Path

from config import AUTHOR, YEAR
from core.template_engine import TemplateEngine


def generate_license(project_path: Path) -> None:
    """
    Generate an MIT LICENSE file.
    """

    template_path = Path("templates") / "license" / "mit.txt"

    template = TemplateEngine.load(template_path)

    content = TemplateEngine.render(
        template,
        {
            "AUTHOR": AUTHOR,
            "YEAR": YEAR,
        },
    )

    license_file = project_path / "LICENSE"

    license_file.write_text(
        content,
        encoding="utf-8",
    )

    print("   📜 LICENSE created")