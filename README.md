# Melvor Idle II — dữ liệu tra cứu

Tổng hợp hệ thống skill, item, trang bị, quái, khu vực, shop, quest, Mastery Guild, pet, Astrology của Melvor Idle II (Early Access), sinh tự động từ game data.

## Dùng

- **Webtool**: mở `site/index.html` bằng trình duyệt (không cần server). Sidebar chia skill theo Gathering/Artisan/Combat; mỗi skill có tab Actions, Items, Tools, Mastery, Pet, Shop, mốc unlock. Trang *Thế giới & quái* là cây Category → Area/Dungeon → quái. Bấm tên item/quái ở bất kỳ đâu để mở chi tiết.
- **Markdown**: `docs/README.md` (mục lục).

## Cập nhật khi game có bản mới

```sh
curl -sL https://melvor2wiki.github.io/data.js -o raw/data.js
python3 -I scripts/build_all.py --images   # bỏ --images nếu không cần tải lại ảnh
```

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `raw/data.js` | Snapshot game data (nguồn: wiki fan melvor2wiki.github.io), xem `raw/SOURCE.md` |
| `scripts/lib.py` | Load data, resolve ref, render requirement/bonus/cost |
| `scripts/gen_*.py` | Sinh `docs/` theo module |
| `scripts/build_site.py` | Sinh `site/data/*.js` cho webtool (từ game data + `docs/`) |
| `scripts/fetch_images.py`, `copy_images.py` | Tải ảnh về `raw/images/` → `site/img/<thư mục game>/<tên>.webp` |
| `site/` | Webtool: `index.html`, `app.js`, `style.css`, `data/`, `img/` |

Ảnh và dữ liệu game thuộc về nhà phát triển game; repo này chỉ để tra cứu cá nhân.
