"""Prepare Gemini illustrations for the deck: feather the edges into the slide paper so no rectangle shows.
Usage: python3 gen/images.py   -> writes img_out/<name>.png for every img/*.png (cover is kept full, only resized).
"""
import glob, os
from PIL import Image, ImageFilter
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAPER = (0xF7, 0xEF, 0xDC)


# crops (left, top, right, bottom) in source pixels, applied before feathering
CROP = {'ch1-meats.png': (40, 150, 1160, 730), 'ch11-people.png': (180, 60, 1200, 768), 'ch4-stages.png': (30, 170, 1350, 420), 'ch7-cuts.png': (60, 90, 1320, 730)}


def feather(im, frac=0.12):
    im = im.convert('RGB')
    w, h = im.size
    a = np.asarray(im).astype(np.float32)
    # match the picture's paper to the slide paper: scale each channel so the border median lands on PAPER
    b = np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3), a[:, :20].reshape(-1, 3), a[:, -20:].reshape(-1, 3)])
    a = np.clip(a * (np.array(PAPER, np.float32) / np.median(b, axis=0)), 0, 255)
    m = int(min(w, h) * frac)
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]).astype(np.float32)
    t = np.clip(d / m, 0, 1)
    t = t * t * (3 - 2 * t)  # smoothstep
    paper = np.array(PAPER, np.float32)
    out = a * t[..., None] + paper * (1 - t[..., None])
    return Image.fromarray(out.astype(np.uint8))


def main():
    os.makedirs(f'{ROOT}/img_out', exist_ok=True)
    for f in sorted(glob.glob(f'{ROOT}/img/*.png') + glob.glob(f'{ROOT}/img/*.jpeg') + glob.glob(f'{ROOT}/img/*.jpg')):
        name = os.path.splitext(os.path.basename(f))[0] + '.png'
        im = Image.open(f)
        if name == 'cover.png':
            im = im.convert('RGB')
        else:
            if name in CROP:
                im = im.convert('RGB').crop(CROP[name])
            im = feather(im)
        im.save(f'{ROOT}/img_out/{name}', optimize=True)
        print(name, im.size)
        if name == 'cover.png':  # the sow and piglets alone, for the closing slide
            sow = feather(Image.open(f).convert('RGB').crop((700, 330, 1376, 768)))
            sow.save(f'{ROOT}/img_out/closing-sow.png', optimize=True)
            print('closing-sow.png', sow.size)


if __name__ == '__main__':
    main()
