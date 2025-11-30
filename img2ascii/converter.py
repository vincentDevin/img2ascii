"""Image to ASCII art conversion."""

from PIL import Image
from .colors import format_pixel
from .background import detect_background_color, is_background_color


# ASCII character sets for different styles
ASCII_STYLES = {
    "standard": " .:-=+*#%@",
    "simple": " .:;+=xX%#",
    "detailed": " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$",
    "blocks": " ░▒▓█",
}

# Character cells in terminals are taller than they are wide.
# This factor corrects the aspect ratio.
CHAR_ASPECT = 0.55


def image_to_ascii(
    img: Image.Image,
    width: int,
    style: str = "standard",
    color_mode: str = "xterm256",
    remove_bg: bool = True,
    bg_color: tuple = None,
    bg_threshold: int = 30,
) -> str:
    """Convert a PIL image to ASCII art and return it as a text block."""
    ascii_chars = ASCII_STYLES.get(style, ASCII_STYLES["standard"])

    orig_w, orig_h = img.size

    # Compute target size
    new_w = width
    new_h = int(orig_h * (new_w / orig_w) * CHAR_ASPECT)
    if new_h < 1:
        new_h = 1

    # Detect background color BEFORE resizing (from original image)
    detected_bg = None
    if remove_bg:
        if bg_color is not None:
            # Parse bg_color if it's a string like "255,255,255"
            if isinstance(bg_color, str):
                detected_bg = tuple(map(int, bg_color.split(",")))
            else:
                detected_bg = bg_color
        else:
            # Auto-detect from original image before resize
            detected_bg = detect_background_color(img)

    # Now resize and convert after background detection
    img = img.resize((new_w, new_h), Image.Resampling.BICUBIC)
    img = img.convert("RGB")

    lines = []

    for y in range(new_h):
        line_parts = []
        for x in range(new_w):
            r, g, b = img.getpixel((x, y))

            # Check if this pixel is background
            if remove_bg and is_background_color(r, g, b, detected_bg, bg_threshold):
                # Use space for background pixels
                line_parts.append(" ")
            else:
                # Perceived luminance for character choice
                lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
                idx = int(lum / 255 * (len(ascii_chars) - 1))
                ch = ascii_chars[idx]

                formatted_char = format_pixel(r, g, b, ch, color_mode)
                line_parts.append(formatted_char)

        # Reset color at line end (unless no-color mode)
        if color_mode != "none":
            line_parts.append("\x1b[0m")
        lines.append("".join(line_parts))

    return "\n".join(lines)
