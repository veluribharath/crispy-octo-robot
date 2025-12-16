"""Status bar widget for displaying file and cursor information."""

from pathlib import Path
from typing import Optional

from textual.app import ComposeResult
from textual.widgets import Static
from textual.reactive import reactive


class StatusBar(Static):
    """Status bar showing file info and cursor position."""

    DEFAULT_CSS = """
    StatusBar {
        height: 1;
        background: $panel;
        color: $text;
        padding: 0 1;
    }

    StatusBar .modified {
        color: $warning;
    }
    """

    file_path: reactive[Optional[str]] = reactive(None)
    cursor_line: reactive[int] = reactive(1)
    cursor_column: reactive[int] = reactive(1)
    is_modified: reactive[bool] = reactive(False)

    def render(self) -> str:
        """Render the status bar content."""
        # File name
        if self.file_path:
            file_name = Path(self.file_path).name
        else:
            file_name = "No file"

        # Modified indicator
        modified_indicator = "[*]" if self.is_modified else ""

        # Cursor position
        cursor_info = f"Ln {self.cursor_line}, Col {self.cursor_column}"

        return f"{file_name} {modified_indicator}  |  {cursor_info}"

    def update_file(self, file_path: Optional[str]) -> None:
        """Update the file path."""
        self.file_path = file_path

    def update_cursor(self, line: int, column: int) -> None:
        """Update the cursor position."""
        self.cursor_line = line
        self.cursor_column = column

    def update_modified(self, is_modified: bool) -> None:
        """Update the modified status."""
        self.is_modified = is_modified
