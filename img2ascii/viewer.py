"""ASCII art file viewing utilities."""

import os
import sys
from pathlib import Path


def is_text_file(file_path: str) -> bool:
    """Check if a file is a text file (not an image)."""
    text_extensions = {".txt", ".ansi", ".ascii"}
    return Path(file_path).suffix.lower() in text_extensions


def view_ascii_file(file_path: str) -> bool:
    """View an existing ASCII art file."""
    try:
        file_path = os.path.expanduser(file_path)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        print()
        print(content)
        print()
        return True
    except FileNotFoundError:
        print(f"✗ Error: File not found: {file_path}", file=sys.stderr)
        return False
    except PermissionError:
        print(f"✗ Error: Permission denied: {file_path}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"✗ Error reading {file_path}: {e}", file=sys.stderr)
        return False
