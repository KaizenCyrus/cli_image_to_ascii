from PIL import Image
from pathlib import Path
import sys
import argparse
import tkinter as tk
from tkinter import filedialog

def img_to_ascii_art(image: Image.Image, new_width=100, aspect_scale=0.4, ascii_chars=" .:-=+*#%@"):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * aspect_scale)
    grayscaled_img = image.resize((new_width, new_height)).convert('L')
    pixels = list(grayscaled_img.get_flattened_data())
    num_chars = len(ascii_chars)
    ascii_str = ''.join(
        ascii_chars[int(px / 256 * num_chars)] for px in pixels
    )
    lines = [
        ascii_str[i : i + new_width]
        for i in range(0, len(ascii_str), new_width)
    ]
    return '\n'.join(lines)

def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate image as ASCII art."
    )

    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "image_path",
        nargs="?",
        help="Path to the input image file."
    )
    input_group.add_argument(
        "-b", "--browse",
        action="store_true",
        help="Open a file dialog to select an image file."
    )
    parser.add_argument(
        "-w", "--width",
        type=int,
        default=100,
        help="Width of the ASCII output in characters (default: 100)."
    )
    parser.add_argument(
        "-s", "--save",
        action="store_true",
        help="Save ASCII art as '.txt' file."
    )

    return parser.parse_args()

def select_img_file():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    selected_path = filedialog.askopenfilename(
        title="Select an image file",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.webp *.png")
        ]
    )
    root.destroy()
    return selected_path

def main():
    args = parse_args()

    try:
        img_path = select_img_file() if args.browse else args.image_path
        with Image.open(img_path) as img:
            ascii_image = img_to_ascii_art(img, new_width=args.width)
    except FileNotFoundError:
        print(f"Error: File '{img_path}' not found.", file=sys.stderr)
        sys.exit(1)

    if args.save:
        filename = Path(img_path).stem + "_ascii.txt"
        with open(f"saved_ascii_art/{filename}", "w") as file:
            file.write(ascii_image)
        print(f"File '{filename}' saved!")
    else:
        print(ascii_image)

if __name__ == "__main__":
    main()