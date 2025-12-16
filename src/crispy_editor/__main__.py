"""Entry point for Crispy Editor."""

import sys
from pathlib import Path

from crispy_editor.app import CrispyEditor


def main():
    """Main entry point for the application."""
    # Get file path from command line arguments
    file_path = None
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    # Create and run the application
    app = CrispyEditor(file_path=file_path)
    app.run()


if __name__ == "__main__":
    main()
