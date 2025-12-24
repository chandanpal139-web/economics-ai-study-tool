import pytesseract
from pdf2image import convert_from_path
import os

PDF = "oligopoly.pdf"
OUT = "ocr_text.txt"

text = ""
images = convert_from_path(PDF)

for img in images:
    text += pytesseract.image_to_string(img)

with open(OUT, "w", encoding="utf-8") as f:
    f.write(text)

print("OCR DONE & SAVED")
