"""Sinh dữ liệu cho webtool local: site/data/*.js (window.MI...), mở site/index.html trực tiếp, không cần server.

Nguồn: game data (qua lib) + docs/*.md (chuyển thành tab/nhóm/bảng).
"""
import sys, os, re, json, html, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, ROOT, DOCS, NS, ALL_SKILLS, SKILL_GROUPS, MAX_LEVEL, slug, strip, fnum, pct, fmt_ms, humanize

SITE = os.path.join(ROOT, 'site')
OUT = os.path.join(SITE, 'data')
os.makedirs(os.path.join(OUT, 'pages'), exist_ok=True)
IMG_INDEX = os.path.join(SITE, 'img/index.json')
IMGS = json.load(open(IMG_INDEX, encoding='utf-8')) if os.path.exists(IMG_INDEX) else {}


def img(p):
    """'res://Assets/Items/X.png' → 'img/Items/X.webp' (theo site/img/index.json nếu có)."""
    if not p or not isinstance(p, str):
        return ''
    a = p.replace('res://', '')
    if IMGS:
        return IMGS.get(a, '')
    return 'img/' + re.sub(r'\.(png|jpg|jpeg)$', '.webp', a[len('Assets/'):] if a.startswith('Assets/') else a)


def emit(rel, var, obj):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f'{var}=' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + ';\n')
    return os.path.getsize(path)


def clean(s):
    s = re.sub(r'\[/?[a-z]+(=[^\]]*)?\]', '', s or '')
    return re.sub(r'\s+', ' ', s).strip()


# ======================= ITEMS =======================
src_path = os.path.join(ROOT, 'raw/derived/item-sources.json')
SOURCES = json.load(open(src_path, encoding='utf-8')) if os.path.exists(src_path) else {}
ITEM_IDX = {}
items = []
set_of = {}
for s in G.all('EquipmentSetBonus'):
    for i in s.get('Items') or []:
        set_of[i] = G.name(s['DisplayName'])


def item_type(caps, it):
    if 'MelvorBase:Equipment' in caps:
        return 'Equipment'
    if 'MelvorBase:Toolbelt' in caps:
        tb = caps['MelvorBase:Toolbelt']
        slot = G.name(tb.get('FitsInSlot'), hint='ToolbeltSlotType')
        return 'Potion' if 'Potion' in it['Id'] or 'Potion' in slot else 'Tool'
    for k, t in (('MelvorBase:Food', 'Food'), ('MelvorBase:Openable', 'Openable'), ('MelvorBase:HuntingTrap', 'Hunting trap'),
                 ('MelvorBase:Bury', 'Bones'), ('MelvorBase:Compost', 'Compost'), ('MelvorBase:FishingBait', 'Bait')):
        if k in caps:
            return t
    if re.search(r'Seed$', it['Id']):
        return 'Seed'
    if re.search(r'Rune$', it['Id']):
        return 'Rune'
    if re.search(r'Key|Collectable$|Map(To|Of)', it['Id']):
        return 'Key & collectable'
    return 'Resource'


for it in G.all('Item'):
    ref = NS + it['Id']
    caps = it.get('Capabilities') or {}
    typ = item_type(caps, it)
    rec = {'id': it['Id'], 'n': G.name(it['DisplayName']), 'img': img(it.get('Icon')), 'type': typ, 'slot': '',
           'sell': (it.get('SellsFor') or {}).get('Quantity'), 'req': '', 'stats': [], 'bonus': [], 'desc': clean(it.get('Description')),
           'prod': [], 'ing': []}
    for t in it.get('BankTags') or []:
        sk = strip(t.get('BankTag'))
        if t.get('IsProduct'):
            rec['prod'].append(sk)
        if t.get('IsIngredient'):
            rec['ing'].append(sk)
    eq = caps.get('MelvorBase:Equipment')
    if eq:
        rec['slot'] = G.name(eq.get('Type'), hint='EquipmentType')
        w = caps.get('MelvorBase:Weapon')
        if w:
            rec['style'] = G.name(w.get('Type'), hint='CombatStyle')
            rec['wtype'] = G.name(eq.get('Type'), hint='EquipmentType')
        st = eq.get('Stats') or {}
        for s in st.get('Stats') or []:
            nm = G.name(s['Stat'], hint='CombatStat')
            v = s['Value']
            cs = G.get('CombatStat', s['Stat']) or {}
            txt = fmt_ms(v) if 'interval' in (cs.get('NumberFormat') or '') else (pct(v) if cs.get('IsPercent') else fnum(v))
            rec['stats'].append([nm, txt, v])
        for k, lab in (('PowerRatings', 'Power'), ('ProtectionRatings', 'Protection')):
            for s in st.get(k) or []:
                tgt = s.get('Style') or s.get('CombatStyle') or s.get('DamageType') or s.get('Stat')
                rec['stats'].append([f'{lab} {G.name(tgt)}'.strip(), fnum(s.get('Value')), s.get('Value')])
        rec['bonus'] = G.fmt_bonuses(eq.get('Bonuses'))
        rec['req'] = G.fmt_reqs(eq.get('Requirements'))
        if eq.get('Attacks'):
            rec['spec'] = ', '.join(G.name(a if isinstance(a, str) else a.get('Attack'), hint='Attack') for a in eq['Attacks'])
    if 'MelvorBase:Toolbelt' in caps:
        tb = caps['MelvorBase:Toolbelt']
        if not eq:
            rec['slot'] = G.name(tb.get('FitsInSlot'), hint='ToolbeltSlotType')
            rec['req'] = G.fmt_reqs(tb.get('Requirements'))
        rec['bonus'] += G.fmt_bonuses(tb.get('Bonuses'))
    if 'MelvorBase:Food' in caps:
        rec['stats'].append(['Hồi máu', fnum(caps['MelvorBase:Food'].get('BaseHealing')), caps['MelvorBase:Food'].get('BaseHealing')])
        rec['bonus'] += G.fmt_bonuses(caps['MelvorBase:Food'].get('Bonuses'))
    if 'MelvorBase:Openable' in caps:
        op = caps['MelvorBase:Openable']
        tot = sum(x.get('Weight', 0) for x in op.get('DropTable') or []) or 1
        rec['open'] = [[NS + strip(x['Item']), f'{x.get("Quantity") or ""}', '100%'] for x in op.get('AlwaysDrops') or []] + \
                      [[x['Item'], f'{x["MinQuantity"]}–{x["MaxQuantity"]}' if x.get('MaxQuantity') != x.get('MinQuantity') else str(x.get('MinQuantity')),
                        pct(x.get('Weight', 0) / tot)] for x in op.get('DropTable') or []]
    for k, f in (('MelvorBase:HuntingTrap', 'TrapBonuses'), ('MelvorBase:Compost', 'CompostModifierTemplate'), ('MelvorBase:FishingBait', 'Bonuses')):
        if k in caps:
            rec['bonus'] += G.fmt_bonuses(caps[k].get(f))
    if 'MelvorBase:Bury' in caps:
        rec['stats'].append(['Chôn', G.fmt_cost(caps['MelvorBase:Bury'].get('CurrencyGain')), None])
    if ref in set_of:
        rec['set'] = set_of[ref]
    s = SOURCES.get(ref) or {}
    rec['src'] = s.get('sources') or []
    rec['use'] = s.get('uses') or []
    ITEM_IDX[ref] = len(items)
    items.append(rec)
for r in items:  # openable: ref → index
    if 'open' in r:
        r['open'] = [[ITEM_IDX.get(a, -1), q, p] for a, q, p in r['open']]

# ======================= MONSTERS & WORLD =======================
mons, MON_IDX = [], {}
for m in G.monsters.values():
    en = G.get('Enemy', m['id']) or {}
    drops = []
    for tb in (en.get('Drops') or {}).get('ItemTables') or []:
        tot = sum(x.get('Weight', 0) for x in tb.get('Table') or []) or 1
        for x in tb.get('Table') or []:
            q = f'{x["MinQuantity"]}' + (f'–{x["MaxQuantity"]}' if x['MaxQuantity'] != x['MinQuantity'] else '')
            drops.append([ITEM_IDX.get(x['Item'], -1), q, pct(x.get('Weight', 0) / tot * tb.get('Chance', 1), 3)])
    fixed = [[ITEM_IDX.get(c['id'], -1), f'{c["min"]}' + (f'–{c["max"]}' if c['max'] != c['min'] else ''), '100%'] for c in m.get('guaranteedDrops') or []]
    MON_IDX[m['id']] = len(mons)
    mons.append({'id': strip(m['id']), 'n': m['name'], 'img': img(en.get('Sprite')), 'lv': m.get('combatLevel'), 'hp': m.get('hitpoints'),
                 'spd': m.get('attackSeconds'), 'hits': [[x['style'], x.get('stance') or '', x['maxHit']] for x in m.get('maxHits') or []],
                 'maxhit': max((x['maxHit'] for x in m.get('maxHits') or []), default=None),
                 'style': '/'.join(sorted({x['style'] for x in m.get('maxHits') or []})), 'el': m.get('element'), 'dt': m.get('damageType'),
                 'arm': m.get('armour'), 'ward': m.get('ward'), 'pow': m.get('powerRating'), 'prot': m.get('protectionRating'),
                 'levels': m.get('levels') or {},
                 'gp': ', '.join(f'{c["min"]}–{c["max"]} {c["name"]}' for c in m.get('currencies') or []),
                 'fixed': fixed, 'drops': drops,
                 'loc': [l['name'] for l in m.get('locations') or []],
                 'spec': [a.get('name') if isinstance(a, dict) else G.name(a, hint='Attack') for a in m.get('specialAttacks') or []],
                 'pas': [a.get('name') if isinstance(a, dict) else G.name(a, hint='CombatPassive') for a in m.get('passives') or []]})

cat_order = [c['Id'] if isinstance(c, dict) else c for c in G.config['MelvorBase:Combat'].get('AreaCategories') or []]
diff_order = [NS + d['Id'] for d in G.all('CombatAreaDifficulty')]
world = []
for cref in cat_order + [NS + c['Id'] for c in G.all('CombatAreaCategory') if NS + c['Id'] not in cat_order]:
    c = G.get('CombatAreaCategory', cref)
    if not c:
        continue
    areas = []
    for t in ('CombatArea', 'Dungeon'):
        for a in G.all(t):
            if a.get('Category') != cref:
                continue
            ens = []
            for e in a.get('Enemies') or []:
                ref = e if isinstance(e, str) else (e.get('Enemy') or e.get('Id'))
                if ref in MON_IDX:
                    ens.append(MON_IDX[ref])
            rw = a.get('Rewards')
            areas.append({'id': a['Id'], 'n': G.name(a['DisplayName']), 'kind': 'Dungeon' if t == 'Dungeon' else 'Area',
                          'img': img(a.get('CoverBackground') or a.get('Icon')), 'diff': G.name(a.get('Difficulty'), hint='CombatAreaDifficulty'),
                          'dord': diff_order.index(a['Difficulty']) if a.get('Difficulty') in diff_order else 9,
                          'req': G.fmt_reqs(a.get('UnlockRequirements')), 'ens': ens,
                          'pas': [G.name(p, hint='CombatPassive') + ': ' + G.fmt_bonus_str((G.get('CombatPassive', p) or {}).get('Modifiers'))
                                  for p in a.get('Passives') or []],
                          'eff': G.fmt_bonus_str(a['Effect']) if isinstance(a.get('Effect'), (dict, list)) else '',
                          'rw': G.fmt_cost(rw) if isinstance(rw, dict) else ''})
    areas.sort(key=lambda a: (a['dord'], min((mons[i]['lv'] or 0 for i in a['ens']), default=999)))
    world.append({'id': c['Id'], 'n': G.name(c['DisplayName']), 'img': img(c.get('Icon')), 'desc': clean(c.get('Description')),
                  'bonus': G.fmt_bonuses(c.get('Bonuses')), 'areas': areas})

world.sort(key=lambda c: c['id'] == 'Quests')  # khu vực quest để cuối

# ======================= NAME INDEX (chip có ảnh, bấm mở chi tiết) =======================
names = {}
for i, r in enumerate(items):
    names.setdefault(r['n'], ['i', i, r['img']])
for i, m in enumerate(mons):
    names.setdefault(m['n'], ['m', i, m['img']])
for c in world:
    for a in c['areas']:
        names.setdefault(a['n'], ['a', a['id'], a['img']])
for s in ALL_SKILLS:  # tên skill dùng icon skill (vd 'Strength' trùng tên prayer)
    nav = next((o for o in G.all('LegacySkillNavigationOption') if o.get('Entity') == NS + s), {})
    if nav.get('Icon') and img(nav['Icon']):
        names.setdefault(s, ['o', 0, img(nav['Icon'])])
for t, lst in G.objs.items():
    for o in lst or []:
        p = o.get('Icon') or o.get('Media') or o.get('Sprite')
        dn = o.get('DisplayName')
        if isinstance(p, str) and 'missing_artwork' not in p and dn:
            n = G.name(dn)
            if n and n not in names and img(p):
                names[n] = ['o', 0, img(p)]

# ======================= SKILLS =======================
skills = []
for g, ss in SKILL_GROUPS.items():
    for s in ss:
        nav = next((o for o in G.all('LegacySkillNavigationOption') if o.get('Entity') == NS + s), {})
        cfg = G.config.get(NS + s, {})
        pets = [G.name((G.get('Pet', p['Id'] if isinstance(p, dict) else p) or {}).get('DisplayName')) for p in cfg.get('Pets') or []]
        skills.append({'id': slug(s), 'n': s, 'group': g, 'img': img(nav.get('Icon')), 'unlock': G.skill_unlock(s) or 'Mở sẵn',
                       'pet': ', '.join(p for p in pets if p), 'ranks': len(cfg.get('MasteryGuildRanks') or []),
                       'tasks': len(cfg.get('MasteryGuildTasks') or [])})

# ======================= MARKDOWN → PAGE =======================
ROUTE = {'items/README.md': 'items', 'combat/monsters.md': 'world', 'combat/areas.md': 'world', 'combat/dungeons.md': 'world',
         'shop/README.md': 'shop', 'progression/quests.md': 'quests', 'core/xp-table.md': 'progress', 'skills/README.md': 'skills'}


def route_of(link, base):
    p = os.path.normpath(os.path.join(os.path.dirname(base), link.split('#')[0])).replace('\\', '/')
    if p.startswith('skills/') and p != 'skills/README.md':
        return 'skill-' + os.path.basename(p)[:-3]
    if p.startswith('items/equipment'):
        return 'equipment'
    if p.startswith('shop/'):
        return 'shop'
    if p.startswith('progression/'):
        return 'progress'
    if p.startswith('combat/'):
        return 'world'
    return ROUTE.get(p, '')


def inline(s, base):
    s = re.sub(r'<a id="[^"]*"></a>', '', s)
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'(?<![\w])_\((.+?)\)_', r'<i>(\1)</i>', s)
    s = re.sub(r'(?<![\w*])_([^_]+)_(?![\w])', r'<i>\1</i>', s)

    def link(m):
        t, l = m.group(1), m.group(2)
        if l.startswith('http'):
            return f'<a href="{l}" target="_blank" rel="noopener">{t}</a>'
        r = route_of(l, base)
        return f'<a href="#{r}">{t}</a>' if r else t
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)


def split_cells(line):
    line = line.strip().strip('|')
    cells, cur, esc = [], '', False
    for ch in line:
        if esc:
            cur += ch; esc = False
        elif ch == '\\':
            esc = True
        elif ch == '|':
            cells.append(cur.strip()); cur = ''
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


def md_blocks(text, base):
    """→ list block phẳng: ('h',lvl,txt) | {p}|{ul}|{q}|{t}"""
    out, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        m = re.match(r'^(#{1,6}) (.*)', ln)
        if m:
            out.append(('h', len(m.group(1)), inline(m.group(2), base))); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[\s:|-]+\|?$', lines[i]):
                    rows.append([inline(c, base).replace('&lt;br&gt;', '<br>') for c in split_cells(lines[i])])
                i += 1
            out.append({'t': {'h': rows[0], 'r': rows[1:]}}); continue
        if re.match(r'^\s*[-*] ', ln):
            items_ = []
            while i < len(lines) and re.match(r'^\s*[-*] ', lines[i]):
                ind = len(lines[i]) - len(lines[i].lstrip())
                items_.append(('&nbsp;&nbsp;&nbsp;' * (ind // 2)) + inline(re.sub(r'^\s*[-*] ', '', lines[i]), base)); i += 1
            out.append({'ul': items_}); continue
        if ln.startswith('>'):
            q = []
            while i < len(lines) and lines[i].startswith('>'):
                q.append(lines[i].lstrip('> ')); i += 1
            out.append({'q': inline(' '.join(q), base)}); continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,6} |\||\s*[-*] |>)', lines[i]):
            para.append(lines[i]); i += 1
        out.append({'p': inline(' '.join(para), base)})
    return out


def nest(blocks, lvl):
    """Gom heading cấp lvl thành nhóm {g, b}; cấp sâu hơn lồng tiếp; quá cấp 4 → {h}."""
    res, cur = [], None
    for b in blocks:
        if isinstance(b, tuple) and b[1] == lvl:
            cur = {'g': b[2], 'b': []}
            res.append(cur)
        elif isinstance(b, tuple) and b[1] > 4:
            (cur['b'] if cur else res).append({'h': b[2]})
        else:
            (cur['b'] if cur else res).append(b)
    if lvl < 4:
        for g in res:
            if isinstance(g, dict) and 'g' in g:
                g['b'] = nest(g['b'], lvl + 1)
    return [({'h': b[2]} if isinstance(b, tuple) else b) for b in res]


def read_md(rel):
    p = os.path.join(DOCS, rel)
    if not os.path.exists(p):
        return None
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'^# .*\n', '', t, count=1)                      # bỏ tiêu đề file
    t = re.sub(r'^> Dữ liệu: .*\n', '', t, flags=re.M)          # bỏ dòng build lặp lại
    return md_blocks(t, rel)


def tabs_from_file(rel):
    """1 file → nhiều tab theo ##."""
    bl = read_md(rel) or []
    intro, tabs, cur = [], [], None
    for b in bl:
        if isinstance(b, tuple) and b[1] == 2:
            cur = {'t': re.sub('<[^>]+>', '', b[2]), 'b': []}; tabs.append(cur)
        else:
            (cur['b'] if cur else intro).append(b)
    for t in tabs:
        t['b'] = nest(t['b'], 3)
    return [x for x in nest(intro, 3)], tabs


def tab_from_file(rel, title):
    """1 file → 1 tab; ## thành nhóm."""
    bl = read_md(rel)
    return None if bl is None else {'t': title, 'b': nest(bl, 2)}


pages = {}
for s in skills:
    intro, tabs = tabs_from_file(f'skills/{s["id"]}.md')
    prod = [i for i, r in enumerate(items) if s['n'] in r['prod']]
    ing = [i for i, r in enumerate(items) if s['n'] in r['ing']]
    if prod or ing:
        at = next((k + 1 for k, t in enumerate(tabs) if t['t'] == 'Recipes / Actions'), min(2, len(tabs)))
        tabs.insert(at, {'t': 'Items', 'b': ([{'g': f'Sản phẩm ({len(prod)})', 'b': [{'ig': prod}]}] if prod else []) +
                                             ([{'g': f'Nguyên liệu ({len(ing)})', 'b': [{'ig': ing}]}] if ing else [])})
    pages['skill-' + s['id']] = {'intro': intro, 'tabs': tabs}

pages['world'] = {'tabs': [t for t in [
    tab_from_file('combat/README.md', 'Cơ chế'), tab_from_file('combat/slayer.md', 'Slayer'),
    tab_from_file('combat/effects.md', 'Buff/debuff'), tab_from_file('combat/attacks.md', 'Special attacks'),
    tab_from_file('combat/prayers.md', 'Prayer'), tab_from_file('combat/spells.md', 'Spell'), tab_from_file('combat/styles.md', 'Style & stance')] if t]}
pages['equipment'] = {'tabs': [t for t in [tab_from_file('items/equipment/sets.md', 'Set đồ'),
                                           tab_from_file('items/item-upgrades.md', 'Nâng cấp')] if t]}
shop_tabs = [tab_from_file('shop/README.md', 'Tổng quan')]
for c in G.all('ShopCategory'):
    t = tab_from_file(f'shop/{slug(G.name(c["DisplayName"]))}.md', G.name(c['DisplayName']))
    if t:
        t['img'] = img(c.get('Icon'))
        shop_tabs.append(t)
done_shop = {slug(t['t']) for t in shop_tabs}
for f in sorted(glob.glob(os.path.join(DOCS, 'shop/*.md'))):  # file shop còn sót (slug lệch)
    b = os.path.basename(f)[:-3]
    if b != 'README' and b not in done_shop:
        shop_tabs.append(tab_from_file(f'shop/{b}.md', humanize(b.replace('-', ' ')).title()))
pages['shop'] = {'tabs': [t for t in shop_tabs if t]}
qi, qt = tabs_from_file('progression/quests.md')
pages['quests'] = {'intro': qi, 'tabs': qt}
pages['progress'] = {'tabs': [t for t in [
    tab_from_file('progression/mastery-guild.md', 'Mastery Guild'), tab_from_file('progression/pets.md', 'Pets'),
    tab_from_file('progression/astrology.md', 'Astrology'), tab_from_file('progression/unlocks.md', 'Mở khoá chung')] if t]}

# ======================= EMIT =======================
core = {'build': G.build, 'version': G.version, 'max': MAX_LEVEL, 'skills': skills, 'groups': list(SKILL_GROUPS),
        'names': names, 'pages': sorted(pages)}
sizes = {'core': emit('core.js', 'MI.core', core), 'items': emit('items.js', 'MI.items', items),
         'monsters': emit('monsters.js', 'MI.mons', mons), 'world': emit('world.js', 'MI.world', world)}
for k, v in pages.items():
    sizes['page:' + k] = emit(f'pages/{k}.js', f'MI.pages[{json.dumps(k)}]', v)
for old in glob.glob(os.path.join(OUT, 'pages/*.js')):
    if os.path.basename(old)[:-3] not in pages:
        os.remove(old)
tot = sum(sizes.values())
print(f'items {len(items)} | monsters {len(mons)} | world {len(world)} cat / {sum(len(c["areas"]) for c in world)} area | '
      f'pages {len(pages)} | names {len(names)} | data {tot / 1024 / 1024:.1f} MB')
