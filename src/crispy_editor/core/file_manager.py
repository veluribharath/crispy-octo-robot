"""File manager for handling file I/O operations."""

from pathlib import Path
from typing import Optional


class FileManager:
    """Manages file operations like opening and saving files."""

    @staticmethod
    async def open_file(file_path: str) -> tuple[str, Optional[str]]:
        """
        Open and read a file.

        Args:
            file_path: Path to the file to open

        Returns:
            Tuple of (file contents, error message if any)
        """
        try:
            path = Path(file_path)
            if not path.exists():
                return "", f"File not found: {file_path}"

            if not path.is_file():
                return "", f"Not a file: {file_path}"

            content = path.read_text(encoding="utf-8")
            return content, None

        except UnicodeDecodeError:
            return "", f"Unable to decode file (not UTF-8): {file_path}"
        except PermissionError:
            return "", f"Permission denied: {file_path}"
        except Exception as e:
            return "", f"Error opening file: {str(e)}"

    @staticmethod
    async def save_file(file_path: str, content: str) -> Optional[str]:
        """
        Save content to a file.

        Args:
            file_path: Path to the file to save
            content: Content to write to the file

        Returns:
            Error message if any, None on success
        """
        try:
            path = Path(file_path)

            # Create parent directories if they don't exist
            path.parent.mkdir(parents=True, exist_ok=True)

            path.write_text(content, encoding="utf-8")
            return None

        except PermissionError:
            return f"Permission denied: {file_path}"
        except Exception as e:
            return f"Error saving file: {str(e)}"

    @staticmethod
    def get_file_extension(file_path: str) -> str:
        """
        Get the file extension.

        Args:
            file_path: Path to the file

        Returns:
            File extension (e.g., 'py', 'js', 'txt')
        """
        return Path(file_path).suffix.lstrip(".")
