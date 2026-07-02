
"""
Portfolio Bootstrapper

Entry point for the application.
"""

from core.folders import create_portfolio_structure
from core.logger import error


def main() -> None:
    """
    Run the Portfolio Bootstrapper.
    """
    try:
        print("=" * 50)
        print("Malik Alfred Lasisi Portfolio Bootstrapper")
        print("=" * 50)
        print()

        create_portfolio_structure()

        print()
        print("=" * 50)
        print("Bootstrap completed successfully!")
        print("=" * 50)

    except Exception as exc:
        error(f"Application failed: {exc}")


if __name__ == "__main__":
    main()