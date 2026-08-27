# from PIL import Image, ImageDraw, ImageFont
# import math

# chars = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
# charArray = list(chars)
# charLength = len(charArray)
# interval = charLength/256

# scaleFactor = 0.1

# oneCharWidth = 8
# oneCharHeight = 18


# def getChar(inputInt):
#     return charArray[math.floor(inputInt*interval)]


# text_file = open("Output.txt", "w")

# im = Image.open("MiffyWithDucks.jpeg")
# width, height = im.size
# im = im.resize((int(scaleFactor*width)), int(scaleFactor *
#                height*(oneCharWidth/oneCharHeight)), Image.NEAREST)
# width, height = im.size
# pix = im.load()

# print(width, height)

# for i in range(height):
#     for j in range(width):
#         r, g, b = pix[j, i]
#         h = int(r/3 + g/3 + b/3)
#         pix[j, i] = (h, h, h)
#         text_file.write(getChar(h))
#     text_file.write('\n')

# im.save("output.png")

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


CHARS = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "[::-1]
TARGET_HEIGHT = 1000
CHAR_WIDTH = 10
CHAR_HEIGHT = 18
FONT_SIZE = 15

input_path = Path("MiffyWithDucks.jpeg")
text_output_path = Path("Output.txt")
image_output_path = Path("output.png")
font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"

with Image.open(input_path) as original_image:
    original_width, original_height = original_image.size
    grid_height = round(TARGET_HEIGHT / CHAR_HEIGHT)
    grid_width = round(
        original_width / original_height
        * grid_height
        * CHAR_HEIGHT
        / CHAR_WIDTH
    )

    resized_image = original_image.resize(
        (grid_width, grid_height),
        Image.Resampling.NEAREST,
    ).convert("RGB")

pixels = np.asarray(resized_image)

# Convert RGB pixels to grayscale using the standard luminance weights.
gray = np.dot(pixels[..., :3], [0.299, 0.587, 0.114]).astype(np.uint8)

# Convert grayscale values from 0-255 into indexes for CHARS.
char_indexes = gray.astype(np.int16) * (len(CHARS) - 1) // 255
ascii_pixels = np.asarray(list(CHARS), dtype="U1")[char_indexes]

height, width = gray.shape
font = ImageFont.truetype(font_path, FONT_SIZE)
output_image = Image.new(
    "RGB",
    (CHAR_WIDTH * width, CHAR_HEIGHT * height),
    color=(0, 0, 0),
)
draw = ImageDraw.Draw(output_image)

with text_output_path.open("w") as text_file:
    for row_index, row in enumerate(ascii_pixels):
        text_file.write("".join(row.tolist()) + "\n")

        for column_index, character in enumerate(row):
            color = tuple(int(value)
                          for value in pixels[row_index, column_index])
            draw.text(
                (column_index * CHAR_WIDTH, row_index * CHAR_HEIGHT),
                character,
                font=font,
                fill=color,
            )

output_image.save(image_output_path)
