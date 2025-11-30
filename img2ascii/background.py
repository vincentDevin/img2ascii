"""Background detection and removal utilities."""

from collections import Counter
from PIL import Image


def detect_background_color(img: Image.Image) -> tuple:
    """
    Detect the background color by sampling corners and edges of the image.
    Returns the most common color found in the corners/edges.
    """
    # Ensure image is in RGB mode for consistent color sampling
    if img.mode != "RGB":
        img = img.convert("RGB")

    width, height = img.size
    samples = []

    # Sample size for corners
    sample_size = min(10, width // 10, height // 10)

    # Sample all four corners
    corners = [
        (0, 0),  # Top-left
        (width - 1, 0),  # Top-right
        (0, height - 1),  # Bottom-left
        (width - 1, height - 1),  # Bottom-right
    ]

    for cx, cy in corners:
        for dx in range(min(sample_size, width - cx)):
            for dy in range(min(sample_size, height - cy)):
                x = min(cx + dx if cx == 0 else cx - dx, width - 1)
                y = min(cy + dy if cy == 0 else cy - dy, height - 1)
                samples.append(img.getpixel((x, y)))

    # Sample top and bottom edges
    for x in range(0, width, max(1, width // 20)):
        samples.append(img.getpixel((x, 0)))
        samples.append(img.getpixel((x, height - 1)))

    # Sample left and right edges
    for y in range(0, height, max(1, height // 20)):
        samples.append(img.getpixel((0, y)))
        samples.append(img.getpixel((width - 1, y)))

    # Find the most common color
    color_counts = Counter(samples)
    most_common_color = color_counts.most_common(1)[0][0]

    return most_common_color


def is_background_color(r: int, g: int, b: int, bg_color: tuple, threshold: int = 30) -> bool:
    """
    Check if a color is close to the background color within a threshold.
    Uses Euclidean distance in RGB space.
    """
    if bg_color is None:
        return False

    bg_r, bg_g, bg_b = bg_color
    distance = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) ** 0.5
    return distance <= threshold
