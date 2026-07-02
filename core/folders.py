"""
folders.py

Creates the directory structure for the Data Portfolio.
"""

from pathlib import Path
from core.readme import generate_readme
from core.requirements import generate_requirements
from core.gitignore import generate_gitignore
from core.license import generate_license

from config import (
    PORTFOLIO_ROOT,
    PROJECTS,
    PROJECT_STRUCTURE,
    ROOT_FOLDERS,
)


def create_portfolio_structure() -> None:
    """
    Create the complete Data Portfolio directory structure.
    """
    print("Creating portfolio structure...\n")

    create_root_folders()
    create_project_folders()

    print("\nPortfolio created successfully!")


def create_root_folders() -> None:
    """
    Create the portfolio root directory and all shared folders.
    """

    # Create the main portfolio folder
    PORTFOLIO_ROOT.mkdir(parents=True, exist_ok=True)

    # Create shared folders
    for folder in ROOT_FOLDERS:
        folder_path = PORTFOLIO_ROOT / folder
        folder_path.mkdir(parents=True, exist_ok=True)

        print(f"✓ Created: {folder_path}")


def create_project_folders() -> None:
    """
    Create each project directory.
    """

    for project in PROJECTS:
        project_path = PORTFOLIO_ROOT / project

        project_path.mkdir(parents=True, exist_ok=True)

        print(f"\n📁 Project: {project}")

        create_project_structure(project_path)
        generate_readme(project_path)
        generate_requirements(project_path)
        generate_gitignore(project_path)
        generate_license(project_path)


def create_project_structure(project_path: Path) -> None:
    """
    Create the standard folder structure for a project.

    Parameters
    ----------
    project_path : Path
        Path to the project directory.
    """

    for folder in PROJECT_STRUCTURE:
        folder_path = project_path / folder

        folder_path.mkdir(parents=True, exist_ok=True)

        print(f"   └── {folder}")