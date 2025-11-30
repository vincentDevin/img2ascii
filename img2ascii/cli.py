"""Command-line interface and interactive mode."""

import argparse
import glob
import os
import sys
from pathlib import Path
from PIL import Image

from .converter import image_to_ascii, ASCII_STYLES
from .viewer import view_ascii_file, is_text_file

try:
    import questionary
    QUESTIONARY_AVAILABLE = True
except ImportError:
    QUESTIONARY_AVAILABLE = False


def generate_output_path(input_path: str, output_dir: str) -> str:
    """Generate output file path based on input filename."""
    input_name = Path(input_path).stem
    output_path = Path(output_dir) / f"{input_name}_ascii.txt"
    return str(output_path)


def process_image(
    img_path: str,
    width: int,
    style: str,
    color_mode: str,
    output_path: str = None,
    auto_display: bool = True,
    remove_bg: bool = True,
    bg_color: tuple = None,
    bg_threshold: int = 30,
) -> bool:
    """Process a single image and convert it to ASCII art."""
    try:
        img_path = os.path.expanduser(img_path)
        img = Image.open(img_path)

        ascii_text = image_to_ascii(img, width, style, color_mode, remove_bg, bg_color, bg_threshold)

        if output_path:
            out_path = os.path.expanduser(output_path)
            os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

            with open(out_path, "w", encoding="utf-8") as f:
                f.write(ascii_text)

            print(f"✓ {Path(img_path).name} → {out_path}")

            # Auto-display the result
            if auto_display:
                print()
                print(ascii_text)
                print()
        else:
            # No output file specified, print to stdout
            print(ascii_text)

        return True

    except FileNotFoundError:
        print(f"✗ Error: File not found: {img_path}", file=sys.stderr)
        return False
    except PermissionError:
        print(f"✗ Error: Permission denied: {img_path}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"✗ Error processing {img_path}: {e}", file=sys.stderr)
        return False


def expand_file_patterns(patterns: list) -> list:
    """Expand file patterns and wildcards into a list of files."""
    files = []
    for pattern in patterns:
        expanded = glob.glob(os.path.expanduser(pattern))
        if expanded:
            files.extend(expanded)
        else:
            # Not a pattern, might be a direct file path
            files.append(pattern)
    return files


def interactive_mode():
    """Run the tool in interactive mode with a friendly menu."""
    if not QUESTIONARY_AVAILABLE:
        print("Interactive mode requires the 'questionary' library.")
        print("Install it with: pip install questionary")
        print("\nOr use command-line arguments. Run: img2ascii --help")
        sys.exit(1)

    print("\n🎨 Welcome to img2ascii Interactive Mode!\n")

    # Step 1: Select image file(s)
    image_path = questionary.text(
        "Enter path to image file:",
        validate=lambda x: len(x) > 0,
    ).ask()

    if not image_path:
        print("Cancelled.")
        sys.exit(0)

    # Expand user path
    image_path = os.path.expanduser(image_path)

    # Check if file exists
    if not os.path.exists(image_path):
        print(f"Error: File not found: {image_path}")
        sys.exit(1)

    # Check if it's a text file (view mode)
    if is_text_file(image_path):
        view_it = questionary.confirm(
            "This appears to be an ASCII art file. View it?",
            default=True
        ).ask()

        if view_it:
            view_ascii_file(image_path)
        sys.exit(0)

    # Step 2: Output width
    width = questionary.text(
        "Output width in characters:",
        default="80",
        validate=lambda x: x.isdigit() and int(x) > 0
    ).ask()

    if width is None:
        print("Cancelled.")
        sys.exit(0)
    width = int(width)

    # Step 3: ASCII style
    style = questionary.select(
        "Choose ASCII style:",
        choices=[
            questionary.Choice("Standard (.:-=+*#%@)", "standard"),
            questionary.Choice("Simple (.:;+=xX%#)", "simple"),
            questionary.Choice("Detailed (70+ characters)", "detailed"),
            questionary.Choice("Blocks (░▒▓█)", "blocks"),
        ],
        default="standard"
    ).ask()

    if style is None:
        print("Cancelled.")
        sys.exit(0)

    # Step 4: Color mode
    color_mode = questionary.select(
        "Choose color mode:",
        choices=[
            questionary.Choice("xterm-256 (best compatibility)", "xterm256"),
            questionary.Choice("Truecolor (24-bit, modern terminals)", "truecolor"),
            questionary.Choice("Grayscale", "grayscale"),
            questionary.Choice("No color (plain ASCII)", "none"),
        ],
        default="xterm256"
    ).ask()

    if color_mode is None:
        print("Cancelled.")
        sys.exit(0)

    # Step 5: Background removal
    remove_bg = questionary.confirm(
        "Remove background automatically?",
        default=True
    ).ask()

    if remove_bg is None:
        print("Cancelled.")
        sys.exit(0)

    bg_color = None
    bg_threshold = 30

    if remove_bg:
        manual_bg = questionary.confirm(
            "Manually specify background color? (otherwise auto-detect)",
            default=False
        ).ask()

        if manual_bg:
            bg_input = questionary.text(
                "Enter background color as R,G,B (e.g., 255,255,255 for white):",
                validate=lambda x: len(x.split(',')) == 3 and all(p.strip().isdigit() for p in x.split(','))
            ).ask()

            if bg_input:
                bg_color = bg_input

        adjust_threshold = questionary.confirm(
            "Adjust background removal sensitivity?",
            default=False
        ).ask()

        if adjust_threshold:
            threshold_input = questionary.text(
                "Enter threshold (0-255, default 30, higher=more aggressive):",
                default="30",
                validate=lambda x: x.isdigit() and 0 <= int(x) <= 255
            ).ask()

            if threshold_input:
                bg_threshold = int(threshold_input)

    # Step 6: Output options
    output_choice = questionary.select(
        "Where should the output go?",
        choices=[
            questionary.Choice("Display in terminal only", "display"),
            questionary.Choice("Save to file (and display)", "save_display"),
            questionary.Choice("Save to file (no display)", "save_only"),
        ],
        default="save_display"
    ).ask()

    if output_choice is None:
        print("Cancelled.")
        sys.exit(0)

    output_path = None
    auto_display = True

    if output_choice in ["save_display", "save_only"]:
        # Generate default output path
        default_output = generate_output_path(image_path, "output")

        output_path = questionary.text(
            "Output file path:",
            default=default_output,
        ).ask()

        if not output_path:
            print("Cancelled.")
            sys.exit(0)

        output_path = os.path.expanduser(output_path)
        auto_display = (output_choice == "save_display")

    # Confirm and process
    print("\n" + "="*50)
    print("Configuration Summary:")
    print("="*50)
    print(f"Image: {image_path}")
    print(f"Width: {width} characters")
    print(f"Style: {style}")
    print(f"Color: {color_mode}")
    print(f"Remove background: {'Yes' if remove_bg else 'No'}")
    if remove_bg and bg_color:
        print(f"Background color: {bg_color}")
    if remove_bg:
        print(f"Threshold: {bg_threshold}")
    if output_path:
        print(f"Output: {output_path}")
    else:
        print(f"Output: Terminal only")
    print("="*50)

    confirm = questionary.confirm(
        "\nProceed with conversion?",
        default=True
    ).ask()

    if not confirm:
        print("Cancelled.")
        sys.exit(0)

    # Process the image
    print("\nProcessing...")
    success = process_image(
        image_path,
        width,
        style,
        color_mode,
        output_path,
        auto_display,
        remove_bg,
        bg_color,
        bg_threshold,
    )

    if success:
        print("\n✓ Done!")
    else:
        print("\n✗ Failed!")
        sys.exit(1)


def main():
    """Main entry point for the CLI."""
    # Check if no arguments provided - trigger interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
        return

    parser = argparse.ArgumentParser(
        description="Convert images to colored ASCII art or view existing ASCII art files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                                    # Run in interactive mode
  %(prog)s image.jpg                          # Display ASCII art in terminal
  %(prog)s image.jpg -o output.txt            # Save to file and display
  %(prog)s image.jpg --no-display -o out.txt  # Save without displaying
  %(prog)s *.png -w 100 --style blocks        # Batch process with blocks style
  %(prog)s img.jpg --color-mode truecolor     # Use 24-bit true color
  %(prog)s img.jpg --no-color                 # Plain ASCII without colors
  %(prog)s img.jpg --no-remove-bg             # Keep background (disable removal)
  %(prog)s img.jpg --bg-color 255,255,255     # Manually specify white background
  %(prog)s output/art.txt                     # View existing ASCII art file
  %(prog)s --view output/*.txt                # View multiple ASCII art files
        """,
    )

    parser.add_argument(
        "images",
        nargs="*",
        help="Input image(s) or ASCII text file(s) - supports wildcards like *.jpg or *.txt",
    )
    parser.add_argument(
        "-w", "--width",
        type=int,
        default=80,
        help="Output width in characters (default: 80)",
    )
    parser.add_argument(
        "-o", "--out",
        help="Output file path (for single image) or directory (for batch)",
    )
    parser.add_argument(
        "--style",
        choices=list(ASCII_STYLES.keys()),
        default="standard",
        help="ASCII character style (default: standard)",
    )
    parser.add_argument(
        "--color-mode",
        choices=["xterm256", "truecolor", "grayscale", "none"],
        default="xterm256",
        help="Color mode (default: xterm256)",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colors (equivalent to --color-mode none)",
    )
    parser.add_argument(
        "--no-display",
        action="store_true",
        help="Don't display ASCII art after saving to file",
    )
    parser.add_argument(
        "-v", "--view",
        action="store_true",
        help="View mode: display existing ASCII art files instead of converting images",
    )
    parser.add_argument(
        "--remove-bg",
        action="store_true",
        default=True,
        help="Remove background color (enabled by default)",
    )
    parser.add_argument(
        "--no-remove-bg",
        dest="remove_bg",
        action="store_false",
        help="Disable background removal",
    )
    parser.add_argument(
        "--bg-color",
        type=str,
        help="Manually specify background color as R,G,B (e.g., 255,255,255 for white)",
    )
    parser.add_argument(
        "--bg-threshold",
        type=int,
        default=30,
        help="Background color matching threshold (0-255, default: 30)",
    )

    args = parser.parse_args()

    # Handle --no-color flag
    if args.no_color:
        args.color_mode = "none"

    # If no images provided, show error
    if not args.images:
        print("Error: No image files specified", file=sys.stderr)
        print("Run 'img2ascii' with no arguments for interactive mode, or 'img2ascii --help' for usage")
        sys.exit(1)

    # Expand file patterns and wildcards
    image_files = expand_file_patterns(args.images)

    if not image_files:
        print("Error: No files found", file=sys.stderr)
        sys.exit(1)

    # Check if we're in view mode (explicit --view flag or .txt files detected)
    view_mode = args.view or all(is_text_file(f) for f in image_files)

    # VIEW MODE: Display existing ASCII art files
    if view_mode:
        success_count = 0
        for file_path in image_files:
            if view_ascii_file(file_path):
                success_count += 1

        if success_count < len(image_files):
            sys.exit(1)
        return

    # CONVERT MODE: Process images to ASCII art
    # Determine if batch processing
    is_batch = len(image_files) > 1
    auto_display = not args.no_display

    if is_batch:
        print(f"Processing {len(image_files)} image(s)...")
        print()

    success_count = 0

    for img_path in image_files:
        if args.out:
            if is_batch:
                # For batch processing, treat --out as output directory
                output_path = generate_output_path(img_path, args.out)
            else:
                # For single file, use --out as exact output path
                output_path = args.out
        else:
            # No output specified - check if we should use default output directory
            if is_batch or (not sys.stdout.isatty()):
                # Batch mode or piped output: use default output directory
                os.makedirs("output", exist_ok=True)
                output_path = generate_output_path(img_path, "output")
            else:
                # Single image, terminal output: print to stdout
                output_path = None

        if process_image(
            img_path,
            args.width,
            args.style,
            args.color_mode,
            output_path,
            auto_display and output_path is not None,
            args.remove_bg,
            args.bg_color,
            args.bg_threshold,
        ):
            success_count += 1

    # Print summary for batch processing
    if is_batch:
        print()
        print(f"Completed: {success_count}/{len(image_files)} images processed successfully")
        if success_count < len(image_files):
            sys.exit(1)
