# img2ascii

Convert images to beautiful colored ASCII art for your terminal.

A flexible command-line tool that transforms images into ASCII art with support for multiple color modes, ASCII styles, and batch processing. Perfect for creating terminal artwork, customizing your shell prompts, or generating unique text-based graphics.

## Features

- **Smart Background Removal**: Automatically detects and removes solid backgrounds (enabled by default)
- **Multiple Color Modes**: xterm-256, 24-bit truecolor, grayscale, or no color
- **ASCII Style Presets**: Choose from simple, standard, detailed, or blocks character sets
- **Batch Processing**: Convert multiple images at once with wildcard support
- **Auto-display**: View your ASCII art immediately after creation
- **Smart Defaults**: Automatic output directory and filename generation
- **Aspect Ratio Correction**: Proper character cell aspect ratio handling for accurate rendering

## Project Structure

```
img2ascii/
├── img2ascii/               # Main package
│   ├── __init__.py         # Package initialization
│   ├── __main__.py         # Entry point for python -m img2ascii
│   ├── cli.py              # CLI argument parsing & interactive mode
│   ├── converter.py        # Image to ASCII conversion logic
│   ├── colors.py           # Color conversion utilities
│   ├── background.py       # Background detection & removal
│   └── viewer.py           # ASCII art file viewer
├── examples/                # Example outputs
├── test-images/            # Test images (not in git)
├── output/                 # Generated ASCII art (not in git)
├── venv/                   # Virtual environment (not in git)
├── README.md               # This file
├── LICENSE                 # MIT License
├── pyproject.toml          # Package configuration
├── requirements.txt        # Dependencies
└── .gitignore             # Git ignore rules
```

## Installation

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/yourusername/img2ascii.git
   cd img2ascii
   ```

2. **Set up virtual environment and install:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e .
   ```

   This installs the package in editable mode along with all dependencies (Pillow, questionary).

3. **Install as a global command (optional):**

   To use `img2ascii` from anywhere without activating the venv:

   ```bash
   # Ensure ~/.local/bin is in your PATH
   mkdir -p ~/.local/bin

   # For bash/zsh, add to ~/.bashrc or ~/.zshrc:
   export PATH="$HOME/.local/bin:$PATH"

   # For fish shell:
   fish_add_path ~/.local/bin
   ```

   Then create the global command (run from the project directory):
   ```bash
   # Create a wrapper script that uses your venv's Python
   echo "#!$(pwd)/venv/bin/python" > ~/.local/bin/img2ascii
   echo 'from img2ascii.cli import main; main()' >> ~/.local/bin/img2ascii
   chmod +x ~/.local/bin/img2ascii
   ```

   After this, restart your terminal and you can use `img2ascii` from anywhere!

   **Important:** If you move the project folder or rename it, you'll need to re-run the install command above to update the path in the wrapper script.

**Note:** If you didn't install globally, remember to activate the virtual environment before using the tool:
```bash
source venv/bin/activate  # bash/zsh
source venv/bin/activate.fish  # fish
```

## Usage

### Interactive Mode (Recommended for Beginners)

Simply run the tool without any arguments to launch an interactive menu:

```bash
./img2ascii
```

The interactive mode will guide you through:
1. 🎨 Selecting an image file
2. ⚙️ Choosing width, style, and color mode
3. 🎯 Configuring background removal
4. 💾 Setting output options
5. ✅ Confirming and processing

**Perfect for:**
- First-time users
- Quick conversions without memorizing flags
- Exploring different styles and options

### Basic Usage (Command-Line)

```bash
# Display ASCII art in terminal
./img2ascii image.jpg

# Save to a specific file
./img2ascii image.jpg -o output.txt

# Save and view (auto-displays by default)
./img2ascii image.jpg -o output.txt

# Save without displaying
./img2ascii image.jpg -o output.txt --no-display
```

### Viewing Existing ASCII Art

```bash
# View previously created ASCII art file
./img2ascii output/art.txt

# View with explicit --view flag
./img2ascii --view output/art.txt

# View multiple files
./img2ascii output/*.txt

# View specific files
./img2ascii output/image1.txt output/image2.txt
```

### Batch Processing

```bash
# Process multiple images
./img2ascii image1.jpg image2.png image3.gif

# Use wildcards
./img2ascii test-images/*.png

# Batch process to output directory
./img2ascii *.jpg -o output/
```

### Customization Options

```bash
# Adjust width (default: 80 characters)
./img2ascii image.jpg -w 120

# Choose ASCII style
./img2ascii image.jpg --style blocks        # Use block characters: ░▒▓█
./img2ascii image.jpg --style simple        # Simple set: .:;+=xX%#
./img2ascii image.jpg --style detailed      # Detailed 70+ character set
./img2ascii image.jpg --style standard      # Default: .:-=+*#%@

# Select color mode
./img2ascii image.jpg --color-mode xterm256    # 256 colors (default, best compatibility)
./img2ascii image.jpg --color-mode truecolor  # 24-bit color (modern terminals)
./img2ascii image.jpg --color-mode grayscale  # Grayscale only
./img2ascii image.jpg --no-color              # Plain ASCII, no colors

# Background removal (enabled by default)
./img2ascii image.jpg --no-remove-bg           # Keep background, don't remove
./img2ascii image.jpg --bg-color 255,255,255   # Manually specify white background
./img2ascii image.jpg --bg-color 0,0,0         # Manually specify black background
./img2ascii image.jpg --bg-threshold 50        # Adjust sensitivity (0-255, default: 30)
```

### Combined Examples

```bash
# High detail, wide output with truecolor
./img2ascii portrait.jpg -w 150 --style detailed --color-mode truecolor -o art.txt

# Batch convert all PNGs with blocks style
./img2ascii *.png --style blocks -o ascii-art/

# Create grayscale ASCII for vintage look
./img2ascii photo.jpg --color-mode grayscale -w 100
```

## Command-Line Options

| Option | Description |
|--------|-------------|
| `images` | Input image(s) or ASCII text file(s) - supports wildcards like `*.jpg` or `*.txt` |
| `-w, --width` | Output width in characters (default: 80) |
| `-o, --out` | Output file path (single image) or directory (batch) |
| `--style` | ASCII character style: `standard`, `simple`, `detailed`, `blocks` |
| `--color-mode` | Color mode: `xterm256`, `truecolor`, `grayscale`, `none` |
| `--no-color` | Disable colors (equivalent to `--color-mode none`) |
| `--no-display` | Don't display ASCII art after saving to file |
| `-v, --view` | View mode: display existing ASCII art files instead of converting |
| `--remove-bg` | Remove background color (enabled by default) |
| `--no-remove-bg` | Keep background, don't remove it |
| `--bg-color` | Manually specify background color as R,G,B (e.g., `255,255,255`) |
| `--bg-threshold` | Background color matching threshold, 0-255 (default: 30) |
| `-h, --help` | Show help message |

## ASCII Styles

- **standard** (default): ` .:-=+*#%@` - Balanced detail for most images
- **simple**: ` .:;+=xX%#` - Minimalist, clean look
- **detailed**: 70+ characters including letters and symbols - Maximum detail
- **blocks**: ` ░▒▓█` - Block elements for a pixelated effect

## Color Modes

- **xterm256** (default): 256-color palette, excellent terminal compatibility
- **truecolor**: 24-bit RGB colors for modern terminals (iTerm2, Konsole, etc.)
- **grayscale**: Shades of gray only
- **none**: Plain ASCII without any color codes

## Background Removal

Background removal is **enabled by default** to create cleaner ASCII art without solid background boxes.

### How it works:
1. **Auto-detection**: Samples the corners and edges of your image to detect the most common background color
2. **Smart matching**: Removes pixels that match the background color within a threshold
3. **Clean output**: Background pixels are replaced with spaces, showing only your subject

### Options:
- **Automatic** (default): Let the tool detect and remove the background
  ```bash
  ./img2ascii image.jpg  # Background automatically removed
  ```

- **Manual color specification**: If auto-detection doesn't work well, specify the exact background color
  ```bash
  ./img2ascii image.jpg --bg-color 255,255,255  # Remove white background
  ./img2ascii image.jpg --bg-color 0,0,0        # Remove black background
  ```

- **Adjust sensitivity**: Fine-tune how similar a color must be to the background (lower = more strict)
  ```bash
  ./img2ascii image.jpg --bg-threshold 50  # More lenient (removes more)
  ./img2ascii image.jpg --bg-threshold 10  # More strict (removes less)
  ```

- **Disable completely**: Keep the full rectangular image with background
  ```bash
  ./img2ascii image.jpg --no-remove-bg
  ```

### Best for:
- Images with solid color backgrounds (white, black, gray, any solid color)
- Character art, logos, icons with backgrounds
- Profile pictures with studio backgrounds
- Clipart and illustrations

## Terminal Compatibility

This tool works best with terminals that support ANSI color codes:

- **Excellent Support**: Konsole, iTerm2, Alacritty, Kitty, WezTerm, Windows Terminal
- **Good Support**: GNOME Terminal, Terminator, xterm (256-color mode)
- **Basic Support**: macOS Terminal.app (use `--color-mode xterm256`)

For terminals without color support, use `--no-color` flag.

## Tips

1. **For fastfetch/neofetch**: Save to a file and reference it in your config:
   ```bash
   ./img2ascii avatar.png -w 40 -o ~/.config/fastfetch/avatar.txt
   ```

2. **Aspect ratio**: Terminal characters are typically taller than wide. The script automatically corrects for this (0.55 ratio). If images look stretched, you can adjust `CHAR_ASPECT` in the script.

3. **Width selection**:
   - 40-60: Small icons, profile pictures
   - 80-100: Standard terminal width
   - 120-200: Detailed artwork, wide terminals

4. **File formats**: Supports all PIL/Pillow formats: JPG, PNG, GIF, BMP, TIFF, WebP, etc.

5. **Performance**: Large images are automatically resized to match the output width, so processing is fast even for high-resolution photos.

## Examples

### Creating Terminal Artwork

```bash
# Create a signature for your shell
./img2ascii logo.png -w 60 -o ~/.config/fish/greeting.txt

# Generate ASCII art wallpaper
./img2ascii landscape.jpg -w 200 --style detailed --color-mode truecolor
```

### Batch Processing

```bash
# Convert all vacation photos to ASCII art
./img2ascii vacation-photos/*.jpg -w 100 -o ascii-gallery/

# Create thumbnails of all images in a directory
./img2ascii ~/Pictures/*.png --style blocks -w 40 -o thumbnails/
```

## Troubleshooting

**Colors not showing up?**
- Verify your terminal supports ANSI colors
- Try `--color-mode xterm256` for better compatibility
- Use `echo -e "\x1b[38;5;196mTEST\x1b[0m"` to test color support

**Image looks stretched or squished?**
- Adjust the width with `-w` flag
- The script accounts for character aspect ratio, but different terminals may vary

**Permission denied?**
- Make sure the script is executable: `chmod +x img2ascii`

**Module not found?**
- Install dependencies: `pip install -r requirements.txt`

## Use Cases

- Custom terminal splash screens
- ASCII art galleries
- Profile pictures for terminal-based tools
- Fastfetch/neofetch custom images
- Terminal presentations
- Git commit art
- SSH login messages (MOTD)

## License

This project is free to use and modify. No warranty provided.

## Contributing

Feel free to fork, modify, and improve this tool. Suggestions and pull requests are welcome!

---

Made for terminal enthusiasts who appreciate ASCII art. Enjoy creating!
