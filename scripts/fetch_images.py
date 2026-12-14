"""Tải ảnh từ wiki fan về raw/images/. Chỉ stdlib. Chạy: python3 -I scripts/fetch_images.py"""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://melvor2wiki.github.io/"
OUT = os.path.join(ROOT, "raw", "images")


def load_images():
    s = open(os.path.join(ROOT, "raw", "data.js"), encoding="utf-8").read()
    return json.loads(json.loads(s[s.index('= "') + 2:s.rindex('"') + 1]))["images"]


def fetch(rel):
    dst = os.path.join(OUT, os.path.basename(rel))
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        return rel, True
    for i in range(3):  # 1 lần + 2 retry
        try:
            req = urllib.request.Request(BASE + rel, headers={"User-Agent": "melvor-ref-fetch/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = r.read()
            with open(dst + ".tmp", "wb") as f:
                f.write(data)
            os.replace(dst + ".tmp", dst)
            return rel, True
        except Exception as e:
            err = e
            time.sleep(1 + i)
    print("FAIL", rel, err, file=sys.stderr)
    return rel, False


def main():
    os.makedirs(OUT, exist_ok=True)
    images = load_images()
    files = sorted(set(images.values()))
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = dict(ex.map(fetch, files))
    index = {k: os.path.basename(v) for k, v in images.items() if res.get(v)}
    with open(os.path.join(OUT, "index.json"), "w") as f:
        json.dump(index, f, indent=0, sort_keys=True)
    bad = [v for v, ok in res.items() if not ok]
    print(f"files={len(files)} ok={len(files) - len(bad)} failed={len(bad)} mapped={len(index)}/{len(images)}")


if __name__ == "__main__":
    main()
