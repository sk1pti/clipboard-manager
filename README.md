# Clipboard Manager

Clipboard history with search and sync.

## Features

- 📋 Persistent clipboard history
- 🔍 Search through clipboard
- ⌨️ Keyboard shortcuts (Windows + Linux)
- ☁️ Optional cloud sync (JSON files)
- 🔒 Privacy-focused (local storage)

## Usage

```bash
# List clipboard history
clip list

# Search clipboard
clip search "password"

# Pin important item
clip pin 3

# Clear history
clip clear

# Sync to cloud
clip sync /path/to/cloud/dir
```

## Install

```bash
pip install clipboard-manager
```

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Win+V | Open history |
| Win+Shift+V | Pin current |
| Win+Esc | Clear all |

## License

MIT
