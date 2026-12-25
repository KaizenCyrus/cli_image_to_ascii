from PIL import Image

ASCII_CHARS = " .:-=+*#%@"

img = Image.open('images/brass_kettle_tea_pot.webp')
new_width = 136

def resize_img(image, new_width=new_width):
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.4)
    return image.resize((new_width, new_height))

def pixels_to_ascii(pixels, ascii_chars=ASCII_CHARS):
    num_chars = len(ascii_chars)
    return ''.join(
        ascii_chars[int(px / 256 * num_chars)] for px in pixels
    )

def format_ascii_image(ascii_str, width):
    lines = [
        ascii_str[i : i + width]
        for i in range(0, len(ascii_str), width)
    ]
    return '\n'.join(lines)

resized_img = resize_img(img)
grayscale_img = resized_img.convert('L')
pixels = list(grayscale_img.get_flattened_data())

ascii_image = pixels_to_ascii(pixels)
ascii_image = format_ascii_image(ascii_image, new_width)
print(ascii_image)