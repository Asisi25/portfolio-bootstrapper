"""
GitIgnore Generator
"""

from pathlib import Path

from core.template_engine import TemplateEngine


def generate_gitignore(project_path: Path) -> None:
    """
    Generate a .gitignore file for a project.
    """

    template_path = Path("templates") / "gitignore" / "python.txt"

    template = TemplateEngine.load(template_path)

    gitignore_file = project_path / ".gitignore"

    gitignore_file.write_text(
        template,
        encoding="utf-8",
    )

    print("   🚫 .gitignore created")