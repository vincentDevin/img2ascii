"""img2ascii - Convert images to colored ASCII art for your terminal."""

__version__ = "1.0.0"
__author__ = "Your Name"

from .converter import image_to_ascii, ASCII_STYLES
from .cli import main

__all__ = ["image_to_ascii", "ASCII_STYLES", "main"]
