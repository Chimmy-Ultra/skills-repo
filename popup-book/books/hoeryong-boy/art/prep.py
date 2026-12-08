"""Copy the ChatGPT captures (gpt-raw/*.png) into art-src/, trimming a thin edge so no frame of the
capture overlay shows. The cover is composed separately (red cloth, gold frame, inset of gpt-raw/cover-inset.png)."""
import glob, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK = os.path.dirname(HERE)
for p in sorted(glob.glob(os.path.join(BOOK, 'gpt-raw', 'p*.png'))):
    im = Image.open(p).convert('RGB'); w, h = im.size
    im.crop((3, 3, w - 3, h - 3)).save(os.path.join(BOOK, 'art-src', os.path.basename(p)))
    print(os.path.basename(p), w, h)
