"""
README Generator
"""

from pathlib import Path

from core.template_engine import TemplateEngine

from core.logger import success


def generate_readme(project_path: Path) -> None:
    """Generate a README from the project template."""

    template_path = Path("templates") / "readme" / "project.md"

    template = TemplateEngine.load(template_path)

    project_name = project_path.name.replace("_", " ")

    content = TemplateEngine.render(
        template,
        {
            "PROJECT_NAME": project_name,
        },
    )

    readme_file = project_path / "README.md"

    readme_file.write_text(
        content,
        encoding="utf-8",
    )

    success("README.md created")