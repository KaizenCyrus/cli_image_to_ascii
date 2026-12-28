from PIL import Image
from pathlib import Path
import sys
import argparse

def img_to_formatted_ascii(image: Image.Image, new_width=100, aspect_scale=0.4, ascii_chars=" .:-=+*#%@"):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * aspect_scale)
    resized_img = image.resize((new_width, new_height))
    grayscaled_img = resized_img.convert('L')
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

    parser.add_argument(
        "image_path",
        help="Path to the input image file."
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

def main():
    args = parse_args()

    try:
        with Image.open(args.image_path) as img:
            ascii_image = img_to_formatted_ascii(img, new_width=args.width)
    except FileNotFoundError:
        print(f"Error: File '{args.image_path}' not found.", file=sys.stderr)
        sys.exit(1)

    if args.save:
        filename = Path(args.image_path).stem + "_ascii.txt"
        with open(f"saved_ascii_art/{filename}", "w") as file:
            file.write(ascii_image)
        print(f"File '{filename}' saved!")
    else:
        print(ascii_image)

if __name__ == "__main__":
    main()