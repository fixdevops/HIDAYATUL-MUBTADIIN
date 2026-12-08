import fitz
from pathlib import Path
import sys

path = Path(sys.argv[1])
doc = fitz.open(path)
print("pages", doc.page_count)
for i, page in enumerate(doc):
    text = page.get_text().strip().replace("\n", " | ")
    imgs = page.get_images(full=True)
    print(f"--- p{i+1} text={len(text)} imgs={len(imgs)}")
    print(text[:400])
