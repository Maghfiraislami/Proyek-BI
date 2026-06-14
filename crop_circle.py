import os
from PIL import Image, ImageDraw

def make_circle(img_path, out_path):
    img = Image.open(img_path).convert('RGBA')
    h, w = img.size
    mask = Image.new('L', (h, w), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, h, w), fill=255)
    result = Image.new('RGBA', (h, w), (0,0,0,0))
    result.paste(img, (0,0), mask=mask)
    result.save(out_path, 'PNG')

make_circle('assets/giva.jpg', 'assets/giva.png')
make_circle('assets/sherly.jpg', 'assets/sherly.png')
make_circle('assets/ami.jpg', 'assets/ami.png')
