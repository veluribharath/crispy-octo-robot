# Crispy Editor

A minimal terminal text editor with AI chat capabilities, built with Python and Textual.

## Features

- **Text Editing**: Full-featured code editor with syntax highlighting and line numbers
- **AI Chat Sidebar**: Ask coding questions without leaving your editor
- **Keyboard-Driven**: Efficient keyboard shortcuts for all operations
- **Beautiful TUI**: Modern terminal interface with split-pane layout

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd crispy-octo-robot

# Install dependencies
pip install -e .
```

## Usage

```bash
# Using the run script (recommended for development)
./run.sh examples/sample.py

# Or set PYTHONPATH and run directly
PYTHONPATH=src python3 -m crispy_editor examples/sample.py

# After installing (pip install -e .)
crispy path/to/file.py
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save file |
| `Ctrl+Q` | Quit application |
| `Ctrl+B` | Toggle chat sidebar |
| `Alt+1` | Focus editor |
| `Alt+2` | Focus chat |

## Development

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run with development mode (hot reload)
textual run --dev src/crispy_editor

# Run in one terminal for live debugging
textual console

# Run the app in another terminal
textual run --dev src/crispy_editor
```

## Architecture

- **Textual**: Modern TUI framework for the interface
- **Rich**: Text formatting and styling
- **Mock AI**: Simulated AI responses (real Claude API integration coming soon)

## License

MIT
