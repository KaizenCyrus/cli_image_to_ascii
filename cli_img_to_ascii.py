from PIL import Image

img = Image.open('images/brass_kettle_tea_pot.webp')

def img_to_formatted_ascii(image: Image.Image, new_width=136, aspect_scale=0.4, ascii_chars=" .:-=+*#%@"):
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

def main():
    ascii_img = img_to_formatted_ascii(img)
    print(ascii_img)

if __name__ == "__main__":
    main()