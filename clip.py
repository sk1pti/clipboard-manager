# Clipboard Manager

import json
import os
import time
from pathlib import Path
from datetime import datetime

import pyperclip
import typer
from rich import print
from rich.table import Table

app = typer.Typer()


HISTORY_FILE = Path.home() / ".clipboard_history.json"
MAX_HISTORY = 100


def load_history() -> list[dict]:
    """Load clipboard history."""
    if HISTORY_FILE.exists():
        try:
            return json.loads(HISTORY_FILE.read_text())
        except Exception:
            return []
    return []


def save_history(history: list[dict]) -> None:
    """Save clipboard history."""
    HISTORY_FILE.write_text(json.dumps(history[-MAX_HISTORY:], indent=2))


def get_preview(text: str, max_len: int = 60) -> str:
    """Get text preview."""
    return text[:max_len] + ("..." if len(text) > max_len else "")


@app.command()
def list(
    limit: int = typer.Option(20, "--limit", "-n", help="Number of items"),
    show: bool = typer.Option(False, "--show", help="Show full content"),
):
    """Show clipboard history."""
    history = load_history()
    
    if not history:
        print("[yellow]Clipboard history is empty[/]")
        return
    
    table = Table(title="📋 Clipboard History")
    table.add_column("#", style="cyan")
    table.add_column("Content", style="green")
    table.add_column("Time", style="dim")
    table.add_column("Pinned", justify="center")
    
    for i, item in enumerate(history[-limit:], 1):
        pinned = "📌" if item.get("pinned") else ""
        content = item["text"][:80] if not show else item["text"]
        timestamp = item.get("timestamp", "")
        
        table.add_row(str(i), content, timestamp, pinned)
    
    print(table)


@app.command()
def search(query: str):
    """Search clipboard history."""
    history = load_history()
    results = [h for h in history if query.lower() in h["text"].lower()]
    
    if not results:
        print(f"[yellow]No matches for '{query}'[/]")
        return
    
    print(f"[green]Found {len(results)} results:[/]\n")
    for i, item in enumerate(results, 1):
        print(f"{i}. {get_preview(item['text'])}")


@app.command()
def pin(index: int):
    """Pin clipboard item."""
    history = load_history()
    
    if 1 <= index <= len(history):
        history[index - 1]["pinned"] = True
        save_history(history)
        print(f"[green]Pinned item #{index}[/]")
    else:
        print("[red]Invalid index[/]")


@app.command()
def copy(index: int):
    """Copy item from history."""
    history = load_history()
    
    if 1 <= index <= len(history):
        pyperclip.copy(history[index - 1]["text"])
        print(f"[green]Copied item #{index}[/]")
    else:
        print("[red]Invalid index[/]")


@app.command()
def clear(force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation")):
    """Clear clipboard history."""
    history = load_history()
    pinned = [h for h in history if h.get("pinned")]
    
    if not force and pinned:
        print(f"[yellow]{len(pinned)} pinned items will be kept[/]")
    
    save_history(pinned)
    print("[green]Clipboard cleared[/]")


@app.command()
def sync(directory: str):
    """Sync history to directory."""
    history = load_history()
    path = Path(directory) / "clipboard_backup.json"
    
    path.write_text(json.dumps(history, indent=2))
    print(f"[green]Synced to {path}[/]")


if __name__ == "__main__":
    app()
