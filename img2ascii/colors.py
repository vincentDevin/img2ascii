"""Color conversion utilities for ASCII art generation."""


def rgb_to_xterm256(r: int, g: int, b: int) -> int:
    """Approximate mapping from 24-bit RGB to nearest xterm-256 color index."""
    # Map RGB (0-255) to 6×6×6 color cube (0-5 on each axis)
    r_c = int(round(r / 255 * 5))
    g_c = int(round(g / 255 * 5))
    b_c = int(round(b / 255 * 5))
    cube_idx = 16 + 36 * r_c + 6 * g_c + b_c

    # Map to grayscale ramp (232–255)
    gray_level = int(round(((r + g + b) / 3) / 255 * 23))
    gray_idx = 232 + gray_level

    def cube_rgb(idx: int):
        idx -= 16
        rc = idx // 36
        gc = (idx % 36) // 6
        bc = idx % 6
        return (
            int(round(rc * 255 / 5)),
            int(round(gc * 255 / 5)),
            int(round(bc * 255 / 5)),
        )

    def gray_rgb(idx: int):
        g_val = int(round((idx - 232) * 255 / 23))
        return (g_val, g_val, g_val)

    cr, cg, cb = cube_rgb(cube_idx)
    gr, gg, gb = gray_rgb(gray_idx)

    dcube = (cr - r) ** 2 + (cg - g) ** 2 + (cb - b) ** 2
    dgray = (gr - r) ** 2 + (gg - g) ** 2 + (gb - b) ** 2

    return gray_idx if dgray < dcube else cube_idx


def rgb_to_grayscale(r: int, g: int, b: int) -> int:
    """Convert RGB to grayscale using perceived luminance."""
    lum = int(0.2126 * r + 0.7152 * g + 0.0722 * b)
    # Map to grayscale palette (232-255 in xterm-256)
    gray_level = int(round(lum / 255 * 23))
    return 232 + gray_level


def format_pixel(r: int, g: int, b: int, char: str, color_mode: str) -> str:
    """Format a single pixel character with color based on the color mode."""
    if color_mode == "none":
        return char
    elif color_mode == "xterm256":
        color_idx = rgb_to_xterm256(r, g, b)
        return f"\x1b[38;5;{color_idx}m{char}"
    elif color_mode == "truecolor":
        return f"\x1b[38;2;{r};{g};{b}m{char}"
    elif color_mode == "grayscale":
        gray_idx = rgb_to_grayscale(r, g, b)
        return f"\x1b[38;5;{gray_idx}m{char}"
    else:
        return char
