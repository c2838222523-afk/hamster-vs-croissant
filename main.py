"""He Brought a Rope - v1: counter, hamster, croissant. Writes /output/entry.png."""
import os
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (250, 231, 199))
d = ImageDraw.Draw(img)
d.rectangle([0, 620, W, H], fill=(176, 116, 72))          # counter
d.rectangle([0, 620, W, 648], fill=(205, 146, 94))
# giant croissant (right): overlapping golden segments
for i, (cx, cy, rx, ry) in enumerate([(560, 560, 90, 70), (650, 520, 120, 100),
                                      (760, 520, 130, 110), (860, 560, 100, 85), (930, 620, 70, 55)]):
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=(222, 150, 62), outline=(150, 88, 34), width=6)
# rope
d.line([(360, 650), (580, 580)], fill=(120, 84, 50), width=10)
# hamster (left), leaning into the pull
d.ellipse([180, 580, 400, 790], fill=(238, 196, 148), outline=(150, 105, 70), width=6)
d.ellipse([150, 540, 300, 690], fill=(246, 214, 170), outline=(150, 105, 70), width=6)
d.ellipse([185, 520, 240, 580], fill=(238, 196, 148), outline=(150, 105, 70), width=5)
d.ellipse([205, 610, 225, 632], fill=(60, 40, 30))        # eye
d.ellipse([150, 640, 175, 662], fill=(220, 130, 130))     # nose
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)
