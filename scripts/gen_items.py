"""docs/items/*, docs/items/equipment/*, raw/derived/item-sources.json — Items & Equipment."""
import sys, os, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, ROOT, NS, write_md, header, md_table, md_escape, fnum, pct, humanize, slug, fmt_ms, strip

ITEMS = G.all('Item')
ITEM_BY_REF = {NS + i['Id']: i for i in ITEMS}


# ---------------------------------------------------------------- helpers
def nm(x, plural=False):
    return G.name(x, plural)


def oname(o):
    """Tên object (recipe, enemy...) — DisplayName có thể là str hoặc {Singular}."""
    dn = o.get('DisplayName')
    if isinstance(dn, dict):
        return dn.get('Singular') or dn.get('Plural') or humanize(o['Id'])
    return dn or humanize(o['Id'])


def iname(ref):
    it = ITEM_BY_REF.get(ref)
    return oname(it) if it else nm(ref)


def caps(it):
    return it.get('Capabilities') or {}


def cap(it, k):
    return caps(it).get(NS + k)


def sell(it):
    s = it.get('SellsFor') or {}
    if not s:
        return ''
    q = s.get('Quantity')
    cur = s.get('Currency')
    return fnum(q) if cur == NS + 'GoldPieces' else f'{fnum(q)} {nm(cur)}'


def sell_num(it):
    return (it.get('SellsFor') or {}).get('Quantity') or 0


def bon(b):
    if not b:
        return ''
    try:
        return G.fmt_bonus_str(b)
    except Exception as e:  # noqa
        return f'[lỗi render bonus: {e}]'


def rng(e):
    q = e.get('Quantity')
    lo, hi = e.get('MinQuantity'), e.get('MaxQuantity')
    if q is not None:
        return fnum(q)
    if lo is None:
        return '1'
    return fnum(lo) if hi in (None, lo) else f'{fnum(lo)}–{fnum(hi)}'


def pc(p):
    """p ∈ [0,1] → chuỗi % gọn."""
    v = p * 100
    if v >= 10:
        return fnum(v, 1) + '%'
    if v >= 0.1:
        return fnum(v, 2) + '%'
    return fnum(v, 4) + '%'


def link_cell(it, file_rel_from_docs_items=''):
    return f'<a id="{slug(it["Id"])}"></a>{oname(it)}'


def maxlevel(reqs):
    lv = [(r.get('Data') or {}).get('Level') or 0 for r in reqs or [] if strip(r.get('Type', '')) == 'Level']
    return max(lv) if lv else 0


# ---------------------------------------------------------------- nguồn / dùng cho
SRC = collections.defaultdict(list)    # itemRef -> [(kind, skill, text, pct)]
USE = collections.defaultdict(list)    # itemRef -> [(kind, text)]


def add_src(ref, kind, skill, text, p=None):
    SRC[ref].append((kind, skill, text, p))


def add_use(ref, text):
    if text not in USE[ref]:
        USE[ref].append(text)


def table_src(tbl, kind, skill, label, chance=1.0):
    tot = sum(e.get('Weight', 0) for e in tbl) or 1
    for e in tbl:
        add_src(e['Item'], kind, skill, f'{label}', chance * e.get('Weight', 0) / tot)


def loot_src(loot, label, kind, skill):
    """Enemy.Drops / Dungeon.Rewards."""
    if not loot:
        return
    for e in loot.get('FixedItems') or []:
        add_src(e['Item'], kind, skill, label, 1.0)
    for t in loot.get('ItemTables') or []:
        table_src(t['Table'], kind, skill, label, t.get('Chance', 1))
    for e in loot.get('Items') or []:  # Quest / Dungeon dạng Items
        add_src(e['Item'], kind, skill, label, 1.0)


SKILL_BY_TYPE = {
    'CookingRecipe': 'Cooking', 'FiremakingRecipe': 'Firemaking', 'HerbloreRecipe': 'Herblore',
    'GrainMillRecipe': 'Farming (Mill)', 'WoodcuttingRecipe': 'Woodcutting', 'MiningRecipe': 'Mining',
    'FishingRecipe': 'Fishing', 'ThievingRecipe': 'Thieving', 'FarmingRecipe': 'Farming',
    'HuntingAnimal': 'Hunting', 'RanchingAnimal': 'Ranching',
}


def recipe_skill(t, r):
    if t in SKILL_BY_TYPE:
        return SKILL_BY_TYPE[t]
    for q in r.get('Requirements') or []:
        if strip(q.get('Type', '')) == 'Level':
            return G.entity_name(q['Data']['Component']['Entity'])
    cat = r.get('Category')
    return nm(cat) if cat else 'Artisan'


def ingr_uses(skill, label, ing):
    for e in (ing or {}).get('Items') or []:
        add_use(e['Item'], f'{skill}: {label}')


def build_index():
    # công thức có Products / Product
    for t in ('ArtisanRecipe', 'CookingRecipe', 'FiremakingRecipe', 'HerbloreRecipe', 'GrainMillRecipe', 'FarmingRecipe'):
        for r in G.all(t):
            sk, label = recipe_skill(t, r), oname(r)
            prods = list(r.get('Products') or [])
            if r.get('Product'):
                prods.append(r['Product'])
            for p in prods:
                if p.get('Quantity') == 0:  # placeholder trong data (vd hoa Farming → Normal Log ×0)
                    continue
                add_src(p['Item'], 'recipe', sk, f'{sk}: {label}', p.get('Chance'))
            ingr_uses(sk, label, r.get('Ingredients'))
    for r in G.all('WoodcuttingRecipe'):
        label = oname(r)
        add_src(r['Product']['Item'], 'gather', 'Woodcutting', f'Woodcutting: {label}', 1.0)
        for k in ('RandomProductsPerCut', 'RandomProductsPerHit'):
            for p in r.get(k) or []:
                add_src(p['Item'], 'gather', 'Woodcutting', f'Woodcutting: {label}', p.get('Chance'))
    for r in G.all('MiningRecipe'):
        label = oname(r)
        add_src(r['Product']['Item'], 'gather', 'Mining', f'Mining: {label}', 1.0)
        for p in r.get('RandomProductsPerHit') or []:
            add_src(p['Item'], 'gather', 'Mining', f'Mining: {label}', p.get('Chance'))
    for r in G.all('FishingRecipe'):
        label = oname(r)
        loc = G.get('FishingLocation', r.get('Location'))
        label = f'{oname(loc)} / {label}' if loc and oname(loc) != label else label
        tot = sum(p.get('Weight', 0) for p in r.get('RandomProducts') or []) or 1
        for p in r.get('RandomProducts') or []:
            add_src(p['Item'], 'gather', 'Fishing', f'Fishing: {label}', (r.get('FishChance') or 1) * p.get('Weight', 0) / tot)
        for p in r.get('SpecialProducts') or []:
            add_src(p['Item'], 'gather', 'Fishing', f'Fishing: {label}', p.get('Chance'))
    for r in G.all('ThievingRecipe'):
        label = oname(r)
        for k, tag in (('CommonDropTable', 'common'), ('RareDropTable', 'rare'), ('CompletionDropTable', 'completion')):
            tbl = r.get(k) or []
            base = {'common': r.get('BaseCommonLootChance'), 'rare': r.get('BaseRareLootChance')}.get(tag) or 1
            table_src(tbl, 'gather', 'Thieving', f'Thieving: {label} ({tag})', base if tag != 'completion' else 1)
    for r in G.all('HuntingAnimal'):
        for k in ('Products', 'SurveyingProducts'):
            for p in r.get(k) or []:
                add_src(p['Item'], 'gather', 'Hunting', f'Hunting: {oname(r)}', p.get('Chance', 1))
    for r in G.all('HuntingAnimalSpecies'):
        for p in r.get('ExtraProducts') or []:
            add_src(p['Item'], 'gather', 'Hunting', f'Hunting: {oname(r)}', p.get('Chance'))
    for r in G.all('RanchingAnimal'):
        for p in r.get('Products') or []:
            add_src(p['Item'], 'gather', 'Ranching', f'Ranching: {oname(r)}', 1.0)
        for k in ('Eats', 'Treats'):
            for e in r.get(k) or []:
                add_use(e['Item'], f'Ranching: {oname(r)} ({"ăn" if k == "Eats" else "treat"})')
    paths_course = {p: c for c in G.all('AgilityCourse') for p in c.get('Paths') or []}
    for r in G.all('AgilityCoursePath'):
        c = paths_course.get(NS + r['Id'])
        for p in r.get('RandomObstacleProducts') or []:
            add_src(p['Item'], 'gather', 'Agility', f'Agility: {oname(c) if c else oname(r)}', p.get('Chance'))
    for r in G.all('FiremakingEvent'):
        if r.get('Reward'):
            add_src(r['Reward']['Item'], 'gather', 'Firemaking', f'Firemaking event: {oname(r)}', r.get('Chance'))
    for r in G.all('Enemy'):
        loot_src(r.get('Drops'), f'Drop: {oname(r)}', 'drop', 'Drop')
    for r in G.all('Dungeon'):
        loot_src(r.get('Rewards'), f'Dungeon: {oname(r)}', 'dungeon', 'Dungeon')
    for r in G.all('Quest'):
        loot_src(r.get('Rewards'), f'Quest: {oname(r)}', 'quest', 'Quest')
    for r in G.all('MasteryGuildBonus'):
        for e in (r.get('Rewards') or {}).get('Items') or []:
            add_src(e['Item'], 'quest', 'Mastery Guild', f'Mastery Guild: {oname(r)}', 1.0)
    for r in G.all('ShopPurchase'):
        label = oname(r)
        for e in (r.get('Provides') or {}).get('Items') or []:
            add_src(e['Item'], 'shop', 'Shop', f'Shop: {label}', None)
        for e in (r.get('Costs') or {}).get('Items') or []:
            add_use(e['Item'], f'Shop: {label}')
    for r in G.all('ItemUpgrade'):
        up = ITEM_BY_REF.get(r['UpgradedItem'])
        label = oname(up) if up else nm(r['UpgradedItem'])
        add_src(r['UpgradedItem'], 'upgrade', 'Upgrade', f'Upgrade: {label}', None)
        for e in (r.get('Costs') or {}).get('Items') or []:
            add_use(e['Item'], f'Upgrade: {label}')
    for r in G.all('MagicSpell'):
        for e in r.get('RuneCosts') or []:
            add_use(e['Item'], f'Magic: {oname(r)}')
    for r in G.all('Imbuement'):
        for e in r.get('RuneCosts') or []:
            add_use(e['Item'], f'Imbuement: {oname(r)}')
    for r in G.all('FarmingPlot'):
        for e in (r.get('Costs') or {}).get('Items') or []:
            add_use(e['Item'], f'Farming plot: {oname(r)}')
    # Openable
    for it in ITEMS:
        o = cap(it, 'Openable')
        if not o:
            continue
        label = f'Open: {oname(it)}'
        for e in o.get('AlwaysDrops') or []:
            add_src(e['Item'], 'open', 'Open', label, 1.0)
        table_src(o.get('DropTable') or [], 'open', 'Open', label)


def src_strings(ref, limit=None):
    """Danh sách nguồn đã dedupe; recipe trước, rồi gather/shop/..., drop xếp theo % giảm dần."""
    order = {'recipe': 0, 'gather': 1, 'shop': 2, 'upgrade': 3, 'open': 4, 'quest': 5, 'dungeon': 6, 'drop': 7}
    seen = {}
    for kind, skill, text, p in SRC.get(ref, []):
        key = text
        if key in seen:
            if p is not None and (seen[key][3] is None or p > seen[key][3]):
                seen[key] = (kind, skill, text, p)
            continue
        seen[key] = (kind, skill, text, p)
    lst = sorted(seen.values(), key=lambda x: (order.get(x[0], 9), -(x[3] if x[3] is not None else 2), x[2]))
    out = []
    for kind, skill, text, p in lst:
        show = p is not None and (kind in ('drop', 'open', 'dungeon', 'gather') and p < 1 or kind == 'drop')
        out.append(f'{text} ({pc(p)})' if show else text)
    return out if limit is None else out[:limit]


def trunc(lst, n=5):
    if len(lst) <= n:
        return '; '.join(lst)
    return '; '.join(lst[:n]) + f'; … (+{len(lst) - n})'


# ---------------------------------------------------------------- phân loại
RUNE_REFS, SEED_REFS = set(), set()


def prep_classes():
    for r in G.all('MagicSpell'):
        RUNE_REFS.update(e['Item'] for e in r.get('RuneCosts') or [])
    for r in G.all('Imbuement'):
        RUNE_REFS.update(e['Item'] for e in r.get('RuneCosts') or [])
    for r in G.all('FarmingRecipe'):
        for e in (r.get('Ingredients') or {}).get('Items') or []:
            SEED_REFS.add(e['Item'])


EQUIP_FILES = {  # EquipmentType id -> (file, tiêu đề)
    'Weapon': ('weapons', 'Vũ khí (Weapon)'), 'Helmet': ('helmet', 'Mũ (Helmet)'), 'Torso': ('body', 'Áo giáp (Torso)'),
    'Legs': ('legs', 'Quần giáp (Legs)'), 'Boots': ('boots', 'Giày (Boots)'), 'Gloves': ('gloves', 'Găng tay (Gloves)'),
    'Cape': ('cape', 'Áo choàng (Cape)'), 'Amulet': ('amulet', 'Dây chuyền (Amulet)'), 'Ring': ('ring', 'Nhẫn (Ring)'),
    'Offhand': ('offhand', 'Khiên / tay phụ (Offhand)'), 'Ammo': ('ammo', 'Đạn (Ammo)'),
}
TOOLBELT_CAT = {o['Id']: o['Category'] for o in G.all('ToolbeltSlotType')}
TOOLBELT_CAT_NAME = {'Potion': 'Potion', 'UtilityItem': 'Utility', 'Tool': 'Tool', 'Catalyst': 'Catalyst',
                     'SightingsLog': 'Sightings Log'}

# item ref -> dict(cls, label, file(rel to docs/items))
CLASS = {}


def classify(it):
    ref = NS + it['Id']
    cs = caps(it)
    eq = cs.get(NS + 'Equipment')
    if eq:
        t = strip(eq['Type'])
        f, _ = EQUIP_FILES.get(t, ('misc', t))
        lab = 'Weapon: ' + humanize(cap(it, 'Weapon')['Type']) if t == 'Weapon' else 'Equipment: ' + humanize(t)
        return 'equip', lab, f'equipment/{f}.md'
    tb = cs.get(NS + 'Toolbelt')
    if tb:
        slot = strip(tb['FitsInSlot'])
        c = strip(TOOLBELT_CAT.get(slot, '')) if TOOLBELT_CAT.get(slot) else ''
        if c == 'Potion':
            return 'potion', 'Potion', 'potions.md'
        return 'toolbelt', 'Toolbelt: ' + nm(NS + slot), 'toolbelt.md'
    if cs.get(NS + 'Food'):
        return 'food', 'Food', 'food.md'
    if cs.get(NS + 'Openable'):
        return 'open', 'Openable', 'openables.md'
    if cs.get(NS + 'Bury'):
        return 'bury', 'Bones (Bury)', 'bones.md'
    if cs.get(NS + 'Compost'):
        return 'supply', 'Compost', 'supplies.md'
    if cs.get(NS + 'FishingBait'):
        return 'supply', 'Fishing Bait', 'supplies.md'
    if cs.get(NS + 'HuntingTrap'):
        return 'supply', 'Hunting Trap', 'supplies.md'
    iid = it['Id']
    if ref in RUNE_REFS or iid.endswith('Rune'):
        return 'rune', 'Rune', 'runes.md'
    if ref in SEED_REFS or iid.endswith('Seed'):
        return 'seed', 'Seed', 'seeds.md'
    if re.search(r'Key|Collectable$', iid) or re.match(r'Map(To|of)', iid):
        return 'key', 'Key / Collectable / Map', 'keys-quest.md'
    return 'resource', 'Resource', 'resources.md'


# ---------------------------------------------------------------- tiện ích bảng
def item_cols(extra_before=(), extra_after=(), with_src=True):
    cols = [('Tên', lambda it: link_cell(it))]
    cols += list(extra_before)
    cols += list(extra_after)
    if with_src:
        cols.append(('Nguồn', lambda it: trunc(src_strings(NS + it['Id']), 4)))
    cols += [('Bán', sell), ('Mô tả', lambda it: it.get('Description') or '')]
    return cols


def sorted_items(lst, key=None):
    return sorted(lst, key=key or (lambda it: (oname(it).lower())))


# ---------------------------------------------------------------- equipment
STATS = {o['Id']: o for o in G.all('CombatStat')}


def stat_name(sid):
    s = STATS.get(strip(sid))
    n = s['DisplayName'] if s else humanize(sid)
    return n.replace(' Bonus', '')


def stat_val(sid, v):
    s = STATS.get(strip(sid)) or {}
    if s.get('IsPercent'):
        return f'{v * 100:+.4g}%'
    return f'{v:+,}' if isinstance(v, int) else f'{v:+,.4g}'


def eq_of(it):
    return cap(it, 'Equipment')


def interval(it):
    for s in eq_of(it)['Stats']['Stats']:
        if strip(s['Stat']) == 'AttackInterval':
            return s['Value']
    return None


def stats_str(it):
    out = []
    for s in eq_of(it)['Stats']['Stats']:
        if strip(s['Stat']) == 'AttackInterval':
            continue
        out.append(f'{stat_name(s["Stat"])} {stat_val(s["Stat"], s["Value"])}')
    return ', '.join(out)


def ratings(it):
    st = eq_of(it)['Stats']
    out = []
    for r in st.get('PowerRatings') or []:
        out.append(f'Power {fnum(r["Value"])}' + ('' if strip(r['DamageType']) == 'Normal' else f' ({nm(r["DamageType"])})'))
    for r in st.get('ProtectionRatings') or []:
        out.append(f'Protection {fnum(r["Value"])}' + ('' if strip(r['DamageType']) == 'Normal' else f' ({nm(r["DamageType"])})'))
    return ', '.join(out)


SET_OF = collections.defaultdict(list)  # itemRef -> [set obj]


def attacks_str(it):
    out = []
    for a in eq_of(it).get('Attacks') or []:
        ao = G.get('Attack', a['Attack'])
        n = oname(ao) if ao else nm(a['Attack'])
        ch = a.get('Chance')
        out.append(n + (f' ({pc(ch)})' if ch not in (None, 1) else ''))
    return ', '.join(out)


def bonus_all(it):
    parts = []
    e = eq_of(it)
    b = bon(e.get('Bonuses'))
    if b:
        parts.append(b)
    tb = cap(it, 'Toolbelt')
    if tb:
        t = bon(tb.get('Bonuses'))
        parts.append(f'[Toolbelt {nm(NS + strip(tb["FitsInSlot"]))}] {t}'.strip())
    co = e.get('ConsumesOn')
    if co:
        parts.append('Tiêu hao khi: ' + '; '.join(G.fmt_req(c) for c in co))
    return '; '.join(parts)


def set_str(it):
    return ', '.join(oname(s) for s in SET_OF.get(NS + it['Id'], []))


def eq_cols(weapon=False):
    cols = [('Tên', lambda it: link_cell(it)), ('Yêu cầu', lambda it: G.fmt_reqs(eq_of(it).get('Requirements')))]
    if weapon:
        cols += [('Loại / Element', lambda it: f'{humanize(cap(it, "Weapon")["Type"])} · {", ".join(nm(e) for e in cap(it, "Weapon").get("Elements") or [])}'
                  + (' · 2H' if NS + 'Offhand' in (eq_of(it).get('OccupiesSlots') or []) else '')
                  + (' · chiếm slot Ammo' if NS + 'Ammo' in (eq_of(it).get('OccupiesSlots') or []) else '')
                  + (f' · cần {nm(cap(it, "Weapon")["RequiredAmmoType"])}' if cap(it, 'Weapon').get('RequiredAmmoType') else '')),
                 ('Interval', lambda it: fmt_ms(interval(it)))]
    cols += [('Chỉ số', stats_str), ('Rating', ratings), ('Bonus', bonus_all), ('Attack', attacks_str),
             ('Set', set_str), ('Nguồn', lambda it: trunc(src_strings(NS + it['Id']), 3)), ('Bán', sell)]
    if not weapon:
        pass
    return cols


def eq_sort(it):
    return (maxlevel(eq_of(it).get('Requirements')), oname(it).lower())


def ammo_cols():
    cols = eq_cols()
    cols.insert(2, ('Loại đạn', lambda it: nm(eq_of(it)['AmmoType']) if eq_of(it).get('AmmoType') else ''))
    return cols


MELEE_W = {'Melee', 'Scimitar', 'Dagger', 'Sword', 'Sword2H', 'Greatsword', 'Spear', 'Mallet', 'Claw', 'Whip',
           'TwinBlades', 'Katana', 'Morningstar'}
MAGIC_W = {'Magic', 'Wand', 'Staff'}


def weapon_style(t):
    return 'Melee' if t in MELEE_W else 'Magic' if t in MAGIC_W else 'Ranged'


# ---------------------------------------------------------------- main
def main():
    build_index()
    prep_classes()
    for s in G.all('EquipmentSetBonus'):
        for r in s['Items']:
            SET_OF[r].append(s)
    for it in ITEMS:
        c, lab, f = classify(it)
        CLASS[NS + it['Id']] = dict(cls=c, label=lab, file=f)

    by_file = collections.defaultdict(list)
    for it in ITEMS:
        by_file[CLASS[NS + it['Id']]['file']].append(it)

    # ---------- JSON
    out = {}
    for it in ITEMS:
        ref = NS + it['Id']
        out[ref] = {'name': oname(it), 'sources': src_strings(ref), 'uses': list(USE.get(ref, []))}
    d = os.path.join(ROOT, 'raw', 'derived')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'item-sources.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    # ---------- trang theo loại
    def page(rel, title, intro, rows, cols, sections=None):
        txt = header(title, G) + intro + f'\n\nSố item: **{len(rows)}**. Quay lại [index item](README.md).\n\n'
        if sections:
            for st, srows in sections:
                txt += f'## {st} ({len(srows)})\n\n' + md_table(srows, cols) + '\n'
        else:
            txt += md_table(rows, cols)
        write_md('items/' + rel, txt)

    # food
    rows = sorted(by_file['food.md'], key=lambda i: (cap(i, 'Food')['BaseHealing'], oname(i)))
    page('food.md', 'Food (đồ ăn)', 'Đồ ăn hồi HP khi dùng trong combat. Sắp theo lượng hồi tăng dần.', rows,
         item_cols([('Hồi HP', lambda i: fnum(cap(i, 'Food')['BaseHealing']))],
                   [('Bonus', lambda i: bon(cap(i, 'Food').get('Bonuses')))]))

    # potions
    rows = by_file['potions.md']
    groups = collections.defaultdict(list)
    for i in rows:
        groups[nm(NS + strip(cap(i, 'Toolbelt')['FitsInSlot']))].append(i)

    def consumes(i):
        co = cap(i, 'Toolbelt').get('ConsumesOn') or []
        out = []
        for c in co:
            ch = (c.get('Data') or {}).get('Chance')
            out.append(humanize(c['Type']) + (f' ({pc(ch)})' if ch else ''))
        return '; '.join(out)
    pcols = [('Tên', lambda i: link_cell(i)), ('Bonus', lambda i: bon(cap(i, 'Toolbelt').get('Bonuses'))),
             ('Tiêu hao khi', consumes), ('Nguồn', lambda i: trunc(src_strings(NS + i['Id']), 3)), ('Bán', sell),
             ('Mô tả', lambda i: i.get('Description') or '')]
    page('potions.md', 'Potions',
         'Potion lắp vào slot Toolbelt tương ứng (mỗi slot một loại). "Tiêu hao khi" là sự kiện làm potion mất 1 charge (nếu có xác suất thì ghi kèm). '
         'Data chỉ ghi `CanEquipQuantity`/ConsumesOn, không có số charge cố định riêng; tên P1/P2 = potency, A/B = class (xem Herblore).', rows, pcols,
         [(k, sorted_items(v)) for k, v in sorted(groups.items())])

    # toolbelt
    rows = by_file['toolbelt.md']
    groups = collections.defaultdict(list)
    for i in rows:
        slot = strip(cap(i, 'Toolbelt')['FitsInSlot'])
        c = strip(TOOLBELT_CAT.get(slot) or 'Other')
        groups[TOOLBELT_CAT_NAME.get(c, c)].append(i)
    tcols = [('Tên', lambda i: link_cell(i)), ('Slot', lambda i: nm(cap(i, 'Toolbelt')['FitsInSlot'])),
             ('Yêu cầu', lambda i: G.fmt_reqs(cap(i, 'Toolbelt').get('Requirements'))),
             ('Bonus', lambda i: bon(cap(i, 'Toolbelt').get('Bonuses'))), ('Tiêu hao khi', consumes),
             ('Nguồn', lambda i: trunc(src_strings(NS + i['Id']), 3)), ('Bán', sell), ('Mô tả', lambda i: i.get('Description') or '')]
    page('toolbelt.md', 'Toolbelt items (tool, utility, catalyst...)',
         'Item lắp vào slot Toolbelt (không phải equipment). Gom theo nhóm slot, trong nhóm sắp theo slot rồi tên.', rows, tcols,
         [(k, sorted(v, key=lambda i: (nm(cap(i, 'Toolbelt')['FitsInSlot']), oname(i)))) for k, v in sorted(groups.items())])

    # openables
    def open_tbl(i):
        o = cap(i, 'Openable')
        tbl = o.get('DropTable') or []
        tot = sum(e['Weight'] for e in tbl) or 1
        return '; '.join(f'{rng(e)}× {iname(e["Item"])} ({pc(e["Weight"] / tot)})' for e in sorted(tbl, key=lambda e: -e['Weight']))
    rows = sorted_items(by_file['openables.md'])
    page('openables.md', 'Openables (mở ra nhận thưởng)', 'Mỗi lần mở: nhận toàn bộ "Luôn nhận" + 1 roll từ bảng drop (% = weight / tổng weight).', rows,
         [('Tên', lambda i: link_cell(i)),
          ('Luôn nhận', lambda i: ', '.join(f'{rng(e)}× {iname(e["Item"])}' for e in cap(i, 'Openable').get('AlwaysDrops') or [])),
          ('Bảng drop', open_tbl), ('Yêu cầu', lambda i: G.fmt_reqs(cap(i, 'Openable').get('Requirements'))),
          ('Nguồn', lambda i: trunc(src_strings(NS + i['Id']), 3)), ('Bán', sell)])

    # bones
    rows = sorted(by_file['bones.md'], key=lambda i: (cap(i, 'Bury')['CurrencyGain']['Quantity'], oname(i)))
    page('bones.md', 'Bones (chôn lấy Prayer Points)', 'Chôn (Bury) để nhận currency (Prayer Points).', rows,
         item_cols([('Chôn nhận', lambda i: G.fmt_cost(cap(i, 'Bury')['CurrencyGain']))]))

    # supplies
    rows = by_file['supplies.md']

    def sup_bonus(i):
        if cap(i, 'Compost'):
            return bon(cap(i, 'Compost')['CompostModifierTemplate'])
        if cap(i, 'FishingBait'):
            return bon(cap(i, 'FishingBait').get('Bonuses'))
        h = cap(i, 'HuntingTrap')
        parts = []
        if h.get('TrapBonuses'):
            parts.append('Trap: ' + bon(h['TrapBonuses']))
        if h.get('FailBonuses'):
            parts.append('Khi trượt: ' + bon(h['FailBonuses']))
        return '; '.join(parts)
    sects = collections.defaultdict(list)
    for i in rows:
        sects[CLASS[NS + i['Id']]['label']].append(i)
    page('supplies.md', 'Vật tư (Compost, Bait, Hunting Trap)', 'Vật tư tiêu hao cho Farming, Fishing, Hunting.', rows,
         item_cols([('Loại trap', lambda i: nm(cap(i, 'HuntingTrap')['TrapType']) if cap(i, 'HuntingTrap') else '')],
                   [('Bonus', sup_bonus)]),
         [(k, sorted_items(v)) for k, v in sorted(sects.items())])

    # runes
    rows = sorted_items(by_file['runes.md'])
    page('runes.md', 'Runes', 'Rune dùng làm cost cho Magic spell / Imbuement (cột "Dùng cho" xem README index).', rows,
         item_cols([], [('Dùng cho', lambda i: trunc(USE.get(NS + i['Id'], []), 6))]))

    # seeds
    rows = sorted_items(by_file['seeds.md'])
    page('seeds.md', 'Seeds (hạt giống)', 'Hạt giống trồng trong Farming.', rows,
         item_cols([], [('Trồng ra', lambda i: trunc([u for u in USE.get(NS + i['Id'], []) if u.startswith('Farming')], 3))]))

    # keys / quest
    rows = sorted_items(by_file['keys-quest.md'])
    page('keys-quest.md', 'Keys, Collectables, Maps & vật phẩm quest', 'Chìa khoá (kể cả nửa chìa), vật sưu tầm (Collectable), bản đồ. Phân loại theo tên Id.', rows,
         item_cols([], [('Dùng cho', lambda i: trunc(USE.get(NS + i['Id'], []), 4))]))

    # resources — chia theo kỹ năng nguồn chính
    def primary(i):
        ss = SRC.get(NS + i['Id'], [])
        for kind in ('recipe', 'gather', 'shop', 'open', 'quest', 'dungeon', 'drop', 'upgrade'):
            for k, sk, t, p in ss:
                if k == kind:
                    return sk if kind in ('recipe', 'gather') else {'shop': 'Shop', 'open': 'Từ Openable', 'quest': 'Quest / Mastery',
                                                                    'dungeon': 'Dungeon', 'drop': 'Drop quái', 'upgrade': 'Upgrade'}[kind]
        return 'Không rõ nguồn'
    sects = collections.defaultdict(list)
    for i in by_file['resources.md']:
        sects[primary(i)].append(i)
    page('resources.md', 'Resources / materials', 'Nguyên liệu và sản phẩm trung gian, chia nhóm theo nguồn chính (kỹ năng tạo ra item; "Drop quái" = chỉ rơi từ quái).',
         by_file['resources.md'],
         item_cols([], [('Dùng cho', lambda i: trunc(USE.get(NS + i['Id'], []), 4))]),
         [(k, sorted_items(v)) for k, v in sorted(sects.items())])

    # ---------- equipment
    eq_items = collections.defaultdict(list)
    for it in ITEMS:
        if eq_of(it):
            eq_items[strip(eq_of(it)['Type'])].append(it)
    for t, (f, title) in EQUIP_FILES.items():
        rows = sorted(eq_items.get(t, []), key=eq_sort)
        if t == 'Weapon':
            sects = collections.defaultdict(list)
            for i in rows:
                sects[weapon_style(strip(cap(i, 'Weapon')['Type']))].append(i)
            secs = []
            for style in ('Melee', 'Ranged', 'Magic'):
                bt = collections.defaultdict(list)
                for i in sects[style]:
                    bt[strip(cap(i, 'Weapon')['Type'])].append(i)
                for wt in sorted(bt):
                    wto = G.get('WeaponType', wt)
                    stn = ', '.join(nm(s) for s in (wto or {}).get('Stances', []))
                    secs.append((f'{style}: {humanize(wt)}' + (f' — stance: {stn}' if stn else ''), bt[wt]))
            page('equipment/weapons.md', 'Vũ khí (Weapon)', 'Sắp theo level yêu cầu. "2H" = chiếm cả slot Offhand; "chiếm slot Ammo" = vũ khí ném dùng chính slot đạn. Interval = Turn Interval. Damage type của mọi vũ khí là Normal.',
                 rows, eq_cols(True), secs)
        elif t == 'Ammo':
            page('equipment/ammo.md', title, 'Đạn tiêu hao khi bắn; sắp theo level yêu cầu.', rows, ammo_cols())
        else:
            page(f'equipment/{f}.md', title, 'Sắp theo level yêu cầu.', rows, eq_cols())
    # fix quay lại link trong equipment/*.md
    for t, (f, _) in EQUIP_FILES.items():
        p = os.path.join(ROOT, 'docs', 'items', 'equipment', f + '.md')
        s = open(p, encoding='utf-8').read().replace('[index item](README.md)', '[index equipment](README.md)')
        open(p, 'w', encoding='utf-8').write(s)

    # sets
    txt = header('Equipment Set Bonus', G, 'Mặc đủ số món trong set để mở bonus tương ứng.') + '\n'
    txt += f'Số set: **{len(G.all("EquipmentSetBonus"))}**.\n\n'
    for s in sorted(G.all('EquipmentSetBonus'), key=lambda s: oname(s).lower()):
        txt += f'## {oname(s)}\n\n'
        txt += 'Gồm: ' + ', '.join(iname(r) for r in s['Items']) + '\n\n'
        for b in sorted(s['Bonuses'], key=lambda b: b['ItemCount']):
            txt += f'- **{b["ItemCount"]} món**: {bon(b["Modifiers"]) or "(không có)"}\n'
        txt += '\n'
    write_md('items/equipment/sets.md', txt)

    # equipment README
    txt = header('Equipment (trang bị)', G, 'Tổng quan slot và loại trang bị.') + '\n'
    txt += '## Slot\n\n' + md_table([{'slot': oname(s), 'type': nm(s['FitsType'])} for s in G.all('EquipmentSlot')], [('Slot', 'slot'), ('Loại equip', 'type')]) + '\n'
    rows = []
    for t, (f, title) in EQUIP_FILES.items():
        rows.append({'t': f'[{title}]({f}.md)', 'n': len(eq_items.get(t, []))})
    rows.append({'t': '[Equipment Set Bonus](sets.md)', 'n': len(G.all('EquipmentSetBonus'))})
    txt += '## Trang\n\n' + md_table(rows, [('Trang', 't'), ('Số item', 'n')]) + '\n'
    wt = collections.Counter(humanize(strip(cap(i, 'Weapon')['Type'])) for i in ITEMS if cap(i, 'Weapon'))
    txt += '## Weapon type\n\n' + md_table([{'t': k, 'n': v} for k, v in sorted(wt.items())], [('Weapon type', 't'), ('Số item', 'n')]) + '\n'
    txt += '## Ammo type\n\n' + md_table([{'t': oname(a), 'n': sum(1 for i in eq_items.get('Ammo', []) if eq_of(i).get('AmmoType') == NS + a['Id'])} for a in G.all('AmmoType')],
                                         [('Ammo type', 't'), ('Số item', 'n')]) + '\n'
    txt += ('Ghi chú: Power/Protection là rating theo damage type (data chỉ có Normal). Chỉ số = các CombatStat (Attack/Defence Bonus, Strength...); '
            'riêng Turn Interval của vũ khí tách thành cột Interval. Item vừa là equipment vừa là Toolbelt item hiển thị bonus Toolbelt trong cột Bonus.\n')
    write_md('items/equipment/README.md', txt)

    # upgrades
    rows = []
    for u in G.all('ItemUpgrade'):
        up = ITEM_BY_REF.get(u['UpgradedItem'])
        rows.append({'to': iname(u['UpgradedItem']), 'from': ', '.join(iname(r) for r in u.get('RootItems') or []),
                     'cost': G.fmt_cost(u.get('Costs')), 'qty': u.get('QuantityPerUpgrade'),
                     'req': G.fmt_reqs(u.get('Requirements') or u.get('DisplayRequirements')),
                     'cls': CLASS.get(u['UpgradedItem'], {}).get('label', '')})
    rows.sort(key=lambda r: r['to'].lower())
    txt = header('Item Upgrades (nâng cấp / ghép item)', G, 'Chế item mới từ item gốc + nguyên liệu.') + '\n'
    txt += f'Số upgrade: **{len(rows)}**. "Item gốc" = RootItems (item cần có để nâng cấp); "Chi phí" gồm cả item gốc và nguyên liệu thêm.\n\n'
    txt += md_table(rows, [('Item nâng cấp', 'to'), ('Loại', 'cls'), ('Item gốc', 'from'), ('Chi phí', 'cost'), ('SL/lần', 'qty'), ('Yêu cầu', 'req')])
    write_md('items/item-upgrades.md', txt)

    # ---------- README index
    cnt = collections.Counter(CLASS[NS + i['Id']]['cls'] for i in ITEMS)
    label_cls = {'equip': 'Equipment', 'toolbelt': 'Toolbelt (tool/utility/catalyst/...)', 'potion': 'Potion', 'food': 'Food',
                 'open': 'Openable', 'bury': 'Bones', 'supply': 'Vật tư (compost/bait/trap)', 'rune': 'Rune', 'seed': 'Seed',
                 'key': 'Key / Collectable / Map', 'resource': 'Resource / material'}
    file_of = {'equip': 'equipment/README.md', 'toolbelt': 'toolbelt.md', 'potion': 'potions.md', 'food': 'food.md', 'open': 'openables.md',
               'bury': 'bones.md', 'supply': 'supplies.md', 'rune': 'runes.md', 'seed': 'seeds.md', 'key': 'keys-quest.md', 'resource': 'resources.md'}
    txt = header('Items — tổng quan & index', G, 'Index toàn bộ item.') + '\n'
    txt += f'Tổng số item: **{len(ITEMS)}**.\n\n## Số item theo loại\n\n'
    txt += md_table([{'c': f'[{label_cls[k]}]({file_of[k]})', 'n': v} for k, v in sorted(cnt.items(), key=lambda kv: -kv[1])], [('Loại', 'c'), ('Số item', 'n')]) + '\n'
    txt += '## Trang liên quan\n\n- [Equipment](equipment/README.md) · [Set bonus](equipment/sets.md) · [Item upgrades](item-upgrades.md)\n\n'
    txt += ('Cột "Nguồn" / "Dùng cho" rút gọn tối đa 5 mục (đầy đủ trong `raw/derived/item-sources.json`). '
            'Drop % = Chance bảng × weight / tổng weight. Nguồn gồm recipe (mọi skill), gather (Woodcutting/Mining/Fishing/Thieving/Hunting/Ranching/Agility...), '
            'drop quái, dungeon, quest, shop, openable, upgrade. Chưa tính: reward Astrology/Agility course completion, Slayer, Sacrificial Anvil...\n\n')
    rows = sorted(ITEMS, key=lambda i: oname(i).lower())

    def tags(i):
        return ', '.join(nm(b['BankTag']) for b in i.get('BankTags') or [])

    def detail(i):
        c = CLASS[NS + i['Id']]
        return f'[{os.path.basename(c["file"])}]({c["file"]}#{slug(i["Id"])})'
    txt += '## Index toàn bộ item\n\n' + md_table(rows, [
        ('Tên', oname), ('Loại', lambda i: CLASS[NS + i['Id']]['label']), ('Bank tag', tags), ('Bán', sell),
        ('Nguồn', lambda i: trunc(src_strings(NS + i['Id']), 5)),
        ('Dùng cho', lambda i: trunc(USE.get(NS + i['Id'], []), 5)), ('Chi tiết', detail)])
    write_md('items/README.md', txt)
    print('ok', len(ITEMS), dict(cnt))
    return len(rows)


if __name__ == '__main__':
    main()
