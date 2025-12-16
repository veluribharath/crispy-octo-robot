"""Main Textual application for Crispy Editor."""

from pathlib import Path
from typing import Optional
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Footer, Header

from crispy_editor.widgets.editor_pane import EditorPane
from crispy_editor.widgets.chat_pane import ChatPane
from crispy_editor.widgets.status_bar import StatusBar


class CrispyEditor(App):
    """A terminal text editor with AI chat capabilities."""

    CSS = """
    Screen {
        layout: vertical;
    }

    #main-container {
        height: 1fr;
        layout: horizontal;
    }

    #editor-container {
        width: 70%;
        layout: vertical;
    }

    #chat-pane {
        width: 30%;
        border-left: solid $accent;
    }

    .hidden {
        display: none;
    }
    """

    BINDINGS = [
        ("ctrl+q", "quit", "Quit"),
        ("ctrl+s", "save", "Save"),
        ("ctrl+b", "toggle_chat", "Toggle Chat"),
        ("alt+1", "focus_editor", "Focus Editor"),
        ("alt+2", "focus_chat", "Focus Chat"),
    ]

    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize the Crispy Editor.

        Args:
            file_path: Optional path to a file to open on startup
        """
        super().__init__()
        self.file_path = file_path
        self.chat_visible = True

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        with Horizontal(id="main-container"):
            with Vertical(id="editor-container"):
                self.editor = EditorPane(file_path=self.file_path)
                yield self.editor
                self.status_bar = StatusBar()
                yield self.status_bar
            self.chat = ChatPane()
            yield self.chat
        yield Footer()

    async def on_mount(self) -> None:
        """Called when app starts."""
        self.title = "Crispy Editor"
        self.update_subtitle()

        # Set initial focus to editor
        self.editor.text_area.focus()

        # Update status bar with initial file info
        if self.file_path:
            self.status_bar.update_file(self.file_path)

    def update_subtitle(self) -> None:
        """Update the application subtitle."""
        if self.file_path:
            self.sub_title = Path(self.file_path).name
        else:
            self.sub_title = "No file"

    async def on_editor_pane_file_loaded(self, message: EditorPane.FileLoaded) -> None:
        """Handle file loaded event."""
        self.file_path = message.path
        self.update_subtitle()
        self.status_bar.update_file(message.path)

    async def on_editor_pane_content_changed(self, message: EditorPane.ContentChanged) -> None:
        """Handle content changed event."""
        self.status_bar.update_modified(message.is_modified)

    def on_text_area_selection_changed(self, event) -> None:
        """Handle cursor position changes."""
        if hasattr(self, 'editor'):
            line, col = self.editor.cursor_position
            self.status_bar.update_cursor(line, col)

    def action_quit(self) -> None:
        """Quit the application."""
        # Check for unsaved changes
        if hasattr(self, 'editor') and self.editor.is_modified:
            # For MVP, just warn and exit
            # In a full version, would show a confirmation dialog
            self.notify("Warning: Unsaved changes!", severity="warning")
        self.exit()

    async def action_save(self) -> None:
        """Save the current file."""
        if hasattr(self, 'editor'):
            await self.editor.save_file()

    def action_toggle_chat(self) -> None:
        """Toggle the chat sidebar visibility."""
        self.chat_visible = not self.chat_visible

        if self.chat_visible:
            self.chat.remove_class("hidden")
        else:
            self.chat.add_class("hidden")

    def action_focus_editor(self) -> None:
        """Focus the editor pane."""
        if hasattr(self, 'editor'):
            self.editor.text_area.focus()

    def action_focus_chat(self) -> None:
        """Focus the chat input."""
        if hasattr(self, 'chat'):
            self.chat.input_field.focus()
