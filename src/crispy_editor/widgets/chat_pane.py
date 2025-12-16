"""Chat pane widget for AI interaction."""

from textual.app import ComposeResult
from textual.containers import Container, VerticalScroll
from textual.widgets import Input, Static
from textual.message import Message
from rich.markdown import Markdown

from crispy_editor.ai.mock_provider import MockAIProvider


class ChatMessage(Static):
    """A single chat message."""

    def __init__(self, content: str, is_user: bool):
        """
        Initialize a chat message.

        Args:
            content: Message content
            is_user: True if this is a user message, False for AI
        """
        super().__init__()
        self.content = content
        self.is_user = is_user

    def render(self) -> Markdown:
        """Render the message content."""
        prefix = "**You:** " if self.is_user else "**AI:** "
        return Markdown(prefix + self.content)


class ChatPane(Container):
    """Container for the AI chat interface."""

    DEFAULT_CSS = """
    ChatPane {
        width: 100%;
        height: 100%;
        layout: vertical;
    }

    ChatPane VerticalScroll {
        height: 1fr;
        padding: 1;
    }

    ChatPane Input {
        dock: bottom;
        margin: 0 1 1 1;
    }

    ChatMessage {
        margin: 0 0 1 0;
        padding: 1;
        border: solid $primary-background;
    }

    .user-message {
        background: $primary-background-darken-1;
    }

    .ai-message {
        background: $panel-darken-1;
    }

    .thinking {
        color: $text-muted;
        text-style: italic;
    }
    """

    class QuestionAsked(Message):
        """Posted when user asks a question."""

        def __init__(self, question: str) -> None:
            self.question = question
            super().__init__()

    def __init__(self):
        """Initialize the chat pane."""
        super().__init__()
        self.ai_provider = MockAIProvider()

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        self.chat_history = VerticalScroll()
        yield self.chat_history

        self.input_field = Input(placeholder="Ask a coding question...")
        yield self.input_field

    async def on_mount(self) -> None:
        """Called when widget is mounted."""
        # Add welcome message
        await self.add_ai_message(
            "Hello! I'm your AI coding assistant. Ask me anything about code, bugs, best practices, or optimizations!"
        )

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle when user submits a question."""
        question = event.value.strip()

        if not question:
            return

        # Clear input
        self.input_field.value = ""

        # Add user message
        await self.add_user_message(question)

        # Post message
        self.post_message(self.QuestionAsked(question))

        # Show thinking indicator
        thinking = Static("AI is thinking...", classes="thinking")
        await self.chat_history.mount(thinking)
        self.chat_history.scroll_end(animate=False)

        # Get AI response
        response = await self.ai_provider.ask(question)

        # Remove thinking indicator
        await thinking.remove()

        # Add AI response
        await self.add_ai_message(response)

    async def add_user_message(self, content: str) -> None:
        """Add a user message to the chat."""
        message = ChatMessage(content, is_user=True)
        message.add_class("user-message")
        await self.chat_history.mount(message)
        self.chat_history.scroll_end(animate=False)

    async def add_ai_message(self, content: str) -> None:
        """Add an AI message to the chat."""
        message = ChatMessage(content, is_user=False)
        message.add_class("ai-message")
        await self.chat_history.mount(message)
        self.chat_history.scroll_end(animate=False)
