"""Mock AI provider for demo purposes."""

import asyncio
import random
from typing import Optional
from crispy_editor.ai.provider import AIProvider


class MockAIProvider(AIProvider):
    """Mock AI provider that generates realistic responses."""

    RESPONSES = {
        "debug": [
            "To debug this issue, try adding print statements to track variable values. Check if your inputs are what you expect.",
            "Common debugging approaches: 1) Use a debugger with breakpoints, 2) Add logging statements, 3) Check edge cases.",
            "This looks like it might be a logic error. Try stepping through the code line by line to find where behavior diverges from expectations.",
        ],
        "explain": [
            "This code defines a function that processes data. The key logic happens in the loop where it iterates over each element.",
            "Let me break this down: The function takes input, validates it, processes it, and returns the result. Each step is important for maintaining data integrity.",
            "This pattern is commonly used in software development. It separates concerns and makes the code more maintainable.",
        ],
        "best_practice": [
            "Best practices for this include: 1) Using clear variable names, 2) Adding docstrings, 3) Handling errors gracefully.",
            "Consider using type hints to make your code more readable and catch errors early. Modern Python encourages this approach.",
            "For production code, add unit tests, use a linter like ruff, and follow PEP 8 style guidelines.",
        ],
        "error": [
            "This error typically occurs when there's a type mismatch. Check that you're passing the correct data types to your function.",
            "Common causes: 1) Null/None values, 2) Wrong variable types, 3) Out of bounds access. Review the stack trace for clues.",
            "Try adding error handling with try/except blocks to gracefully handle edge cases and provide better error messages.",
        ],
        "optimize": [
            "For optimization, consider: 1) Using more efficient data structures, 2) Reducing nested loops, 3) Caching expensive computations.",
            "Profile your code first to identify actual bottlenecks. Premature optimization can make code harder to maintain.",
            "If this is in a hot path, consider using list comprehensions instead of loops, or vectorized operations with numpy.",
        ],
        "general": [
            "That's an interesting question! Let me help you think through this systematically.",
            "Great question! Here's how I'd approach this problem...",
            "I can help with that. The key is to break the problem down into smaller steps.",
            "Good thinking! Let's explore a few different approaches to solve this.",
        ],
    }

    async def ask(self, question: str, context: Optional[dict] = None) -> str:
        """
        Generate a mock response based on the question.

        Args:
            question: The question to ask
            context: Optional context (ignored in mock)

        Returns:
            A mock AI response
        """
        # Simulate API latency
        await asyncio.sleep(random.uniform(0.5, 2.0))

        # Determine response type based on keywords
        question_lower = question.lower()

        if any(word in question_lower for word in ["bug", "debug", "fix", "wrong"]):
            responses = self.RESPONSES["debug"]
        elif any(word in question_lower for word in ["explain", "what does", "how does", "why"]):
            responses = self.RESPONSES["explain"]
        elif any(word in question_lower for word in ["best practice", "should i", "recommend", "better way"]):
            responses = self.RESPONSES["best_practice"]
        elif any(word in question_lower for word in ["error", "exception", "crash", "fail"]):
            responses = self.RESPONSES["error"]
        elif any(word in question_lower for word in ["optimize", "performance", "faster", "slow"]):
            responses = self.RESPONSES["optimize"]
        else:
            responses = self.RESPONSES["general"]

        # Add some context-aware responses
        response = random.choice(responses)

        # Occasionally add code examples for variety
        if random.random() < 0.3:
            response += "\n\nHere's a quick example:\n```python\n# Example code\nresult = process_data(input_value)\nprint(result)\n```"

        return response
