import fitz
import pytesseract
from PIL import Image
import io
import matplotlib.pyplot as plt
import os

pdf_path = "\Users\shyam\yash_raj_patel'sdocument\cirtificaties\Kannauj.pdf"
doc = fitz.open(pdf_path)

# Prepare output folder
img_dir = "/mnt/data/kannauj_ocr_batch"
os.makedirs(img_dir, exist_ok=True)

batch_pages = []
START = 0
END = 2  # small batch (pages 1-2)

for page_num in range(START, END):
    page = doc[page_num]
    pix = page.get_pixmap(dpi=250)
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    img_path = f"{img_dir}/page{page_num+1}.png"
    img.save(img_path)

    # OCR Hindi text
    text = pytesseract.image_to_string(img, lang="hin")
    batch_pages.append((page_num+1, text, img_path))

# Display images
for _, _, img_path in batch_pages:
    plt.imshow(Image.open(img_path))
    plt.axis("off")
    plt.show()

batch_pages
