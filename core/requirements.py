"""
Requirements Generator
"""

from pathlib import Path

from core.template_engine import TemplateEngine


def generate_requirements(project_path: Path) -> None:
    """
    Generate a requirements.txt file for a project.
    """

    template_path = Path("templates") / "requirements" / "base.txt"

    template = TemplateEngine.load(template_path)

    requirements_file = project_path / "requirements.txt"

    requirements_file.write_text(
        template,
        encoding="utf-8",
    )

    print("   📦 requirements.txt created")