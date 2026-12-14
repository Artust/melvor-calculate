"""docs/README.md: mục lục tổng."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, DOCS, SKILL_GROUPS, slug, write_md, header, fnum

C = lambda t: fnum(len(G.all(t)))
txt = header('Melvor Idle II — tài liệu tra cứu', G, 'Sinh tự động từ game data, chạy lại `python3 -I scripts/build_all.py` khi có data mới.')
txt += f"""Bộ tài liệu tổng hợp hệ thống skill, item, quái, khu vực, shop, buff và tiến trình của Melvor Idle II (Early Access).
Nguồn: game data nhúng trong wiki fan [melvor2wiki.github.io](https://melvor2wiki.github.io/), xem `raw/SOURCE.md`.
Webtool tra cứu (có ảnh, tab, cây khu vực): mở `site/index.html` trực tiếp bằng trình duyệt.

## Số liệu

| Mục | Số lượng |
|---|---|
| Skill | 25 (cap level 99 ở bản EA) |
| Item | {C('Item')} (equipment {fnum(sum(1 for i in G.all('Item') if 'MelvorBase:Equipment' in (i.get('Capabilities') or {})))}) |
| Quái | {C('Enemy')} |
| Combat area / dungeon | {C('CombatArea')} / {C('Dungeon')} |
| Shop purchase | {C('ShopPurchase')} trong {C('ShopCategory')} danh mục |
| Quest | {C('Quest')} |
| Pet | {C('Pet')} |
| Mastery Guild task | {C('MasteryGuildTask')} |
| Prayer / spell / imbuement | {C('Prayer')} / {C('MagicSpell')} / {C('Imbuement')} |

## Mục lục

- **Cơ bản**: [Bảng XP](core/xp-table.md)
- **Skills**: [Tổng quan 25 skill](skills/README.md)
"""
for g, ss in SKILL_GROUPS.items():
    txt += f'  - {g}: ' + ' · '.join(f'[{s}](skills/{slug(s)}.md)' for s in ss) + '\n'
sections = [
    ('Items', [('Index toàn bộ item', 'items/README.md'), ('Trang bị theo slot', 'items/equipment/README.md'),
               ('Set đồ', 'items/equipment/sets.md'), ('Nâng cấp item', 'items/item-upgrades.md')]),
    ('Combat', [('Tổng quan', 'combat/README.md'), ('Quái', 'combat/monsters.md'), ('Khu vực', 'combat/areas.md'),
                ('Dungeon', 'combat/dungeons.md'), ('Slayer', 'combat/slayer.md'), ('Buff/debuff (effects)', 'combat/effects.md'),
                ('Special attacks', 'combat/attacks.md'), ('Prayer', 'combat/prayers.md'), ('Spell & imbuement', 'combat/spells.md'),
                ('Style & stance', 'combat/styles.md')]),
    ('Shop', [('Danh mục shop', 'shop/README.md')]),
    ('Tiến trình', [('Quest', 'progression/quests.md'), ('Mastery Guild', 'progression/mastery-guild.md'),
                    ('Pet', 'progression/pets.md'), ('Astrology', 'progression/astrology.md'), ('Mở khoá chung', 'progression/unlocks.md')]),
]
for name, links in sections:
    ok = [(t, p) for t, p in links if os.path.exists(os.path.join(DOCS, p))]
    txt += f'- **{name}**: ' + ' · '.join(f'[{t}]({p})' for t, p in ok) + '\n'
txt += """
## Lưu ý

- Bản alpha/EA: số liệu đổi theo patch. Một số nội dung có trong data nhưng chưa có trong game (area chưa có quái, quest thưởng placeholder 69 GP, purchase "Alpha Bank Slots").
- Tỉ lệ drop = Chance của bảng × weight / tổng weight của bảng (cách hiểu từ cấu trúc data).
- Chỉ số quái là chỉ số gốc, chưa tính hiệu ứng, combat triangle hay passive khu vực.
"""
write_md('README.md', txt)
print('ok')
