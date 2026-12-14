# Melvor Idle II — tài liệu tra cứu

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. Sinh tự động từ game data, chạy lại `python3 -I scripts/build_all.py` khi có data mới.

Bộ tài liệu tổng hợp hệ thống skill, item, quái, khu vực, shop, buff và tiến trình của Melvor Idle II (Early Access).
Nguồn: game data nhúng trong wiki fan [melvor2wiki.github.io](https://melvor2wiki.github.io/), xem `raw/SOURCE.md`.
Webtool tra cứu (có ảnh, tab, cây khu vực): mở `site/index.html` trực tiếp bằng trình duyệt.

## Số liệu

| Mục | Số lượng |
|---|---|
| Skill | 25 (cap level 99 ở bản EA) |
| Item | 1,811 (equipment 741) |
| Quái | 192 |
| Combat area / dungeon | 64 / 14 |
| Shop purchase | 499 trong 23 danh mục |
| Quest | 37 |
| Pet | 36 |
| Mastery Guild task | 3,405 |
| Prayer / spell / imbuement | 41 / 48 / 32 |

## Mục lục

- **Cơ bản**: [Bảng XP](core/xp-table.md)
- **Skills**: [Tổng quan 25 skill](skills/README.md)
  - Gathering: [Woodcutting](skills/woodcutting.md) · [Fishing](skills/fishing.md) · [Mining](skills/mining.md) · [Thieving](skills/thieving.md) · [Farming](skills/farming.md) · [Ranching](skills/ranching.md) · [Hunting](skills/hunting.md) · [Astrology](skills/astrology.md) · [Agility](skills/agility.md)
  - Artisan: [Firemaking](skills/firemaking.md) · [Cooking](skills/cooking.md) · [Smithing](skills/smithing.md) · [Crafting](skills/crafting.md) · [Fletching](skills/fletching.md) · [Runecrafting](skills/runecrafting.md) · [Beastcrafting](skills/beastcrafting.md) · [Herblore](skills/herblore.md)
  - Combat: [Attack](skills/attack.md) · [Strength](skills/strength.md) · [Defence](skills/defence.md) · [Hitpoints](skills/hitpoints.md) · [Ranged](skills/ranged.md) · [Magic](skills/magic.md) · [Prayer](skills/prayer.md) · [Slayer](skills/slayer.md)
- **Items**: [Index toàn bộ item](items/README.md) · [Trang bị theo slot](items/equipment/README.md) · [Set đồ](items/equipment/sets.md) · [Nâng cấp item](items/item-upgrades.md)
- **Combat**: [Tổng quan](combat/README.md) · [Quái](combat/monsters.md) · [Khu vực](combat/areas.md) · [Dungeon](combat/dungeons.md) · [Slayer](combat/slayer.md) · [Buff/debuff (effects)](combat/effects.md) · [Special attacks](combat/attacks.md) · [Prayer](combat/prayers.md) · [Spell & imbuement](combat/spells.md) · [Style & stance](combat/styles.md)
- **Shop**: [Danh mục shop](shop/README.md)
- **Tiến trình**: [Quest](progression/quests.md) · [Mastery Guild](progression/mastery-guild.md) · [Pet](progression/pets.md) · [Astrology](progression/astrology.md) · [Mở khoá chung](progression/unlocks.md)

## Lưu ý

- Bản alpha/EA: số liệu đổi theo patch. Một số nội dung có trong data nhưng chưa có trong game (area chưa có quái, quest thưởng placeholder 69 GP, purchase "Alpha Bank Slots").
- Tỉ lệ drop = Chance của bảng × weight / tổng weight của bảng (cách hiểu từ cấu trúc data).
- Chỉ số quái là chỉ số gốc, chưa tính hiệu ứng, combat triangle hay passive khu vực.
