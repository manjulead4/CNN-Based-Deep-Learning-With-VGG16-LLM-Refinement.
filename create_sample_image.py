from PIL import Image, ImageDraw, ImageFont
import os

img = Image.new("RGB", (600, 400), color=(255, 255, 255))
d = ImageDraw.Draw(img)

# Try to use a standard font, fallback to default if not found
try:
    font = ImageFont.truetype("arial.ttf", 32)
except IOError:
    font = ImageFont.load_default()

d.text((50, 50), "Name: John Doe", font=font, fill=(0, 0, 0))
d.text((50, 100), "Aadhar: 123456789012", font=font, fill=(0, 0, 0))
d.text((50, 150), "DOB: 01/01/1990", font=font, fill=(0, 0, 0))

os.makedirs("samples", exist_ok=True)
img.save("samples/sample_document.jpg")
print("Sample image created at samples/sample_document.jpg")
