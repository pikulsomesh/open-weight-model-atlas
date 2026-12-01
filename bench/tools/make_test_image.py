"""Write the fixed VLM test image (896x672 PNG, deterministic shapes and text). Usage: make_test_image.py <out.png>"""
import sys

from PIL import Image, ImageDraw

W, H = 896, 672
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    for x in range(W):
        px[x, y] = (x * 255 // W, y * 255 // H, 128)
d = ImageDraw.Draw(img)
d.rectangle([80, 80, 360, 300], fill=(220, 40, 40), outline=(0, 0, 0), width=6)
d.ellipse([480, 120, 780, 420], fill=(40, 120, 220), outline=(255, 255, 255), width=6)
d.polygon([(200, 600), (420, 360), (640, 600)], fill=(250, 210, 40))
d.text((90, 320), "OPEN WEIGHT ATLAS 2026", fill=(0, 0, 0))
img.save(sys.argv[1] if len(sys.argv) > 1 else "vlm_test.png")
