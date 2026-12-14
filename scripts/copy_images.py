"""Copy raw/images/ -> site/img/<đường dẫn asset>, ghi site/img/index.json. Chỉ stdlib. Chạy: python3 -I scripts/copy_images.py"""
import json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "raw", "images")
DST = os.path.join(ROOT, "site", "img")


def ext_of(path):
    with open(path, "rb") as f:
        h = f.read(512)
    if h[:4] == b"RIFF" and h[8:12] == b"WEBP":
        return ".webp"
    if h[:8] == b"\x89PNG\r\n\x1a\n":
        return ".png"
    if b"<svg" in h or h.lstrip().startswith(b"<?xml"):
        return ".svg"
    return os.path.splitext(path)[1] or ".bin"


def main():
    index = json.load(open(os.path.join(SRC, "index.json")))
    out, n, odd = {}, 0, []
    for asset, name in sorted(index.items()):
        src = os.path.join(SRC, name)
        rel = asset[7:] if asset.startswith("Assets/") else asset
        ext = ext_of(src)
        if ext != ".webp":
            odd.append((asset, ext))
        rel = os.path.splitext(rel)[0] + ext
        dst = os.path.join(DST, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        out[asset] = "img/" + rel
        n += 1
    with open(os.path.join(DST, "index.json"), "w") as f:
        json.dump(out, f, indent=0, sort_keys=True)
    print(f"copied={n} non-webp={odd}")


if __name__ == "__main__":
    main()
