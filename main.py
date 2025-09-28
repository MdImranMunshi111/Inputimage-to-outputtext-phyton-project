from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_input = ("passport.jpg")
image_open = Image.open(image_input)
text = pytesseract.image_to_string(image_open)
print(text)
