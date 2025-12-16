"""AI provider interface."""

from abc import ABC, abstractmethod
from typing import Optional


class AIProvider(ABC):
    """Abstract base class for AI providers."""

    @abstractmethod
    async def ask(self, question: str, context: Optional[dict] = None) -> str:
        """
        Send a question and get a response.

        Args:
            question: The question to ask
            context: Optional context information

        Returns:
            The AI's response
        """
        pass
