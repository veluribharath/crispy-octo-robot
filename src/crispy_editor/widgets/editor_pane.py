"""Editor pane widget for text editing."""

from pathlib import Path
from typing import Optional

from textual.app import ComposeResult
from textual.widgets import Static, TextArea
from textual.containers import Container
from textual.reactive import reactive
from textual.message import Message

from crispy_editor.core.file_manager import FileManager


class EditorPane(Container):
    """Container for the text editor."""

    DEFAULT_CSS = """
    EditorPane {
        width: 100%;
        height: 100%;
    }

    EditorPane TextArea {
        width: 100%;
        height: 100%;
    }
    """

    file_path: reactive[Optional[str]] = reactive(None)
    is_modified: reactive[bool] = reactive(False)

    class FileLoaded(Message):
        """Posted when a file is successfully loaded."""

        def __init__(self, path: str) -> None:
            self.path = path
            super().__init__()

    class FileSaved(Message):
        """Posted when a file is successfully saved."""

        def __init__(self, path: str) -> None:
            self.path = path
            super().__init__()

    class ContentChanged(Message):
        """Posted when editor content changes."""

        def __init__(self, is_modified: bool) -> None:
            self.is_modified = is_modified
            super().__init__()

    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize the editor pane.

        Args:
            file_path: Optional path to a file to open
        """
        super().__init__()
        self.file_path = file_path
        self._file_manager = FileManager()
        self._original_content = ""

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        # Create a TextArea with code editor features
        self.text_area = TextArea.code_editor(
            language="python",
            theme="monokai",
            show_line_numbers=True,
        )
        yield self.text_area

    async def on_mount(self) -> None:
        """Called when widget is mounted."""
        # Load file if path was provided
        if self.file_path:
            await self.load_file(self.file_path)

        # Watch for text changes
        self.text_area.watch(self.text_area, "text", self._on_text_changed)

    async def load_file(self, file_path: str) -> None:
        """
        Load a file into the editor.

        Args:
            file_path: Path to the file to load
        """
        content, error = await self._file_manager.open_file(file_path)

        if error:
            self.app.notify(f"Error: {error}", severity="error")
            return

        self.file_path = file_path
        self._original_content = content
        self.text_area.text = content
        self.is_modified = False

        # Set language based on file extension
        ext = self._file_manager.get_file_extension(file_path)
        if ext in ["py"]:
            self.text_area.language = "python"
        elif ext in ["js", "jsx"]:
            self.text_area.language = "javascript"
        elif ext in ["ts", "tsx"]:
            self.text_area.language = "typescript"
        elif ext in ["md", "markdown"]:
            self.text_area.language = "markdown"
        elif ext in ["json"]:
            self.text_area.language = "json"
        elif ext in ["html", "htm"]:
            self.text_area.language = "html"
        elif ext in ["css"]:
            self.text_area.language = "css"

        self.post_message(self.FileLoaded(file_path))

    async def save_file(self) -> bool:
        """
        Save the current content to file.

        Returns:
            True if save was successful, False otherwise
        """
        if not self.file_path:
            self.app.notify("No file to save", severity="warning")
            return False

        content = self.text_area.text
        error = await self._file_manager.save_file(self.file_path, content)

        if error:
            self.app.notify(f"Error: {error}", severity="error")
            return False

        self._original_content = content
        self.is_modified = False
        self.post_message(self.FileSaved(self.file_path))
        self.app.notify(f"Saved: {Path(self.file_path).name}", severity="information")
        return True

    def _on_text_changed(self, new_text: str) -> None:
        """Called when text content changes."""
        was_modified = self.is_modified
        self.is_modified = new_text != self._original_content

        if was_modified != self.is_modified:
            self.post_message(self.ContentChanged(self.is_modified))

    @property
    def cursor_position(self) -> tuple[int, int]:
        """Get current cursor position (row, column)."""
        cursor = self.text_area.cursor_location
        return (cursor[0] + 1, cursor[1] + 1)  # 1-indexed for display
