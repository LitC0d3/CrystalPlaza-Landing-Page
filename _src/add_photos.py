"""Add new photographs to the Crystal Plaza gallery.

Easiest way:
  1. Drop the photos (JPG, PNG or WebP) into  _src/fotos-nuevas/
  2. Run:  python _src/add_photos.py
     Optional caption for the whole batch:
            python _src/add_photos.py --caption "Grand Ballroom · Wedding"
     Or pick files/folders directly:
            python _src/add_photos.py C:/ruta/boda-smith --caption "The Gardens · Ceremony"

Each photo is straightened (camera rotation), saved large as assets/img/gallery/NN.webp
(up to 2400px; send the photographer's full-size files) and small as assets/img/gallery/sm/NN.webp, listed in _src/data/gallery.json (newest first in the
gallery) and the site is rebuilt. Originals are moved to _src/fotos-nuevas/importadas/.
Captions read "Room · Detail"; without --caption a photo is captioned "Wedding · Crystal Plaza".
Edit _src/data/gallery.json later to change any caption, then run python _src/build.py.
"""
import argparse, datetime, json, os, shutil, subprocess, sys
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INBOX = os.path.join(ROOT, "_src", "fotos-nuevas")
GDIR = os.path.join(ROOT, "assets", "img", "gallery")
DATA = os.path.join(ROOT, "_src", "data", "gallery.json")
EXT = (".jpg", ".jpeg", ".png", ".webp")
MAX_EDGE = 2400   # large web master (full-width slots, lightbox)
SMALL_W = 1100    # small variant for thumbnails and grids

def collect(paths):
    out = []
    for p in paths:
        if os.path.isdir(p):
            out += [os.path.join(p, f) for f in sorted(os.listdir(p)) if f.lower().endswith(EXT)]
        elif p.lower().endswith(EXT):
            out.append(p)
    return out

def main():
    ap = argparse.ArgumentParser(description="Add photographs to the gallery")
    ap.add_argument("paths", nargs="*", help="photos or folders (default: _src/fotos-nuevas)")
    ap.add_argument("--caption", default="", help='e.g. "Grand Ballroom · Wedding"')
    args = ap.parse_args()
    from_inbox = not args.paths
    files = collect(args.paths or [INBOX])
    if not files:
        print("No photos found. Put JPG/PNG/WebP files in", INBOX); return 1
    items = json.load(open(DATA, encoding="utf8")) if os.path.exists(DATA) else []
    nums = [int(f.split(".")[0]) for f in os.listdir(GDIR) if f.endswith(".webp") and f.split(".")[0].isdigit()]
    n = max(nums or [0])
    now = datetime.datetime.now()
    done_dir = os.path.join(INBOX, "importadas")
    for i, src in enumerate(files):
        n += 1
        name = f"{n:02d}.webp"
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        small = im.copy()
        im.thumbnail((MAX_EDGE, MAX_EDGE), Image.LANCZOS)
        im.save(os.path.join(GDIR, name), "WEBP", quality=86, method=6)
        small.thumbnail((SMALL_W, SMALL_W * 4), Image.LANCZOS)
        os.makedirs(os.path.join(GDIR, "sm"), exist_ok=True)
        small.save(os.path.join(GDIR, "sm", name), "WEBP", quality=84, method=6)
        note = f"Sourced, not generated: Crystal Plaza photograph added by the venue through _src/add_photos.py from {os.path.basename(src)}, {now:%Y-%m-%d}. Resized and converted to WebP."
        for out in (os.path.join(GDIR, name), os.path.join(GDIR, "sm", name)):
            with open(out + ".json", "w", encoding="utf8") as f:
                json.dump({"prompt": note, "createdAt": now.isoformat(timespec="seconds")}, f, indent=2)
        items.append({"file": name, "caption": args.caption, "added": (now + datetime.timedelta(seconds=i)).isoformat(timespec="seconds"), "original": os.path.basename(src)})
        if from_inbox:
            os.makedirs(done_dir, exist_ok=True)
            shutil.move(src, os.path.join(done_dir, os.path.basename(src)))
        print("added", name, "<-", os.path.basename(src))
    with open(DATA, "w", encoding="utf8") as f:
        json.dump(items, f, indent=1, ensure_ascii=False)
    return subprocess.call([sys.executable, "-X", "utf8", os.path.join(ROOT, "_src", "build.py")])

if __name__ == "__main__":
    sys.exit(main())
