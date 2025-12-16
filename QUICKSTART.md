# Crispy Editor - Quick Start Guide

Welcome to Crispy Editor! A minimal terminal text editor with AI chat capabilities.

## First Time Setup

1. Install dependencies:
```bash
pip3 install textual rich
```

2. Test the editor:
```bash
./run.sh examples/sample.py
```

## Features

### Text Editing
- Full-featured code editor with syntax highlighting
- Line numbers and cursor position tracking
- Support for multiple programming languages (Python, JavaScript, TypeScript, etc.)
- Real-time modification tracking

### AI Chat Assistant
- Built-in AI chat sidebar (mock mode)
- Ask coding questions without leaving the editor
- Get help with debugging, best practices, and optimization
- Realistic AI responses with simulated latency

### Split-Pane Layout
- Editor takes 70% of screen (left)
- Chat takes 30% of screen (right)
- Collapsible chat sidebar

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save the current file |
| `Ctrl+Q` | Quit the application |
| `Ctrl+B` | Toggle chat sidebar visibility |
| `Alt+1` | Focus the editor |
| `Alt+2` | Focus the chat input |

## How to Use

### Opening a File
```bash
./run.sh path/to/your/file.py
```

### Editing
- Use arrow keys, Home, End, Page Up/Down to navigate
- Type to edit text
- The status bar shows your current position and file status
- `[*]` appears when the file has unsaved changes

### Saving
- Press `Ctrl+S` to save your changes
- You'll see a notification confirming the save

### Using the AI Chat
1. Press `Alt+2` to focus the chat input
2. Type your question (e.g., "How do I optimize this function?")
3. Press Enter to submit
4. The AI will respond after a brief delay
5. Press `Alt+1` to return focus to the editor

### Sample Questions to Try
- "Explain how this code works"
- "How can I debug this error?"
- "What are best practices for this code?"
- "How can I optimize this function?"
- "Why is my code slow?"

## Architecture

### Current Implementation
- **Mock AI**: Simulated responses based on keyword matching
- **Local Only**: No external API calls required
- **Instant Setup**: No API keys needed

### Future Integration
The architecture is designed to easily swap the mock AI provider with a real Claude API:
1. Implement `ClaudeProvider` class (extending `AIProvider`)
2. Add your Anthropic API key
3. Replace `MockAIProvider` with `ClaudeProvider` in `chat_pane.py`

## Project Structure

```
crispy-octo-robot/
├── src/crispy_editor/
│   ├── app.py                   # Main application
│   ├── widgets/
│   │   ├── editor_pane.py       # Text editor
│   │   ├── chat_pane.py         # AI chat
│   │   └── status_bar.py        # Status display
│   ├── core/
│   │   └── file_manager.py      # File I/O
│   └── ai/
│       ├── provider.py          # AI interface
│       └── mock_provider.py     # Mock AI
├── examples/
│   └── sample.py                # Test file
└── run.sh                       # Quick launch script
```

## Troubleshooting

### Import Errors
Make sure you're using the `run.sh` script or setting `PYTHONPATH=src` before running.

### Python Version
Requires Python 3.10 or higher. Check your version:
```bash
python3 --version
```

### Missing Dependencies
If you see import errors, install the required packages:
```bash
pip3 install textual rich
```

## Tips

1. **Try the sample file first**: `./run.sh examples/sample.py`
2. **Use the chat**: The AI can help explain the code in the sample file
3. **Toggle the chat**: Press `Ctrl+B` if you need more editor space
4. **Save often**: Press `Ctrl+S` regularly to save your work

## What's Next?

This is a minimal viable editor. Future enhancements could include:
- Real Claude API integration
- Multiple file tabs
- File browser sidebar
- Find/replace functionality
- Session persistence
- Customizable themes
- Command palette

Enjoy coding with Crispy Editor!
