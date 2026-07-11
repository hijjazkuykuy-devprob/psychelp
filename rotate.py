from PIL import Image

img = Image.open('public/tarot-back.jpg')
# rotate 90 degrees counter-clockwise so the wide part becomes tall
rotated = img.rotate(90, expand=True)
rotated.save('public/tarot-back.jpg')
