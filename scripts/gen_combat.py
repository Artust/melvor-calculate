"""docs/combat/*.md + raw/derived/monsters.json"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import (G, ROOT, write_md, header, md_table, fnum, pct, humanize, slug, fmt_ms, strip)

ITEMS = '../items/README.md'
NAME = G.name


def nm(ref, typ=None):
    if typ:
        o = G.get(typ, ref)
        if o is not None:
            return o.get('DisplayName') or humanize(o['Id'])
    return NAME(ref)


def item_link(ref):
    return f'[{nm(ref)}]({ITEMS})'


def cur_name(ref):
    return nm(ref)


def lst(xs, sep='; '):
    return sep.join(x for x in xs if x)


def br(xs):
    return '<br>'.join(x for x in xs if x)


# ---------------- trigger / effect rendering ----------------
TRIG = {
    'OnHit': 'khi đánh trúng', 'OnFirstHit': 'khi trúng đòn đầu tiên của lượt tấn công',
    'OnFirstAttackHit': 'khi trúng đòn đầu tiên của đòn tấn công', 'OnAttack': 'khi tấn công',
    'OnFirstAttack': 'ở lần tấn công đầu tiên', 'WhenHit': 'khi bị đánh trúng',
    'WhenFirstHit': 'khi bị trúng đòn đầu tiên',
}


def fmt_trigger(t):
    if not t:
        return ''
    ty = strip(t.get('Type'))
    d = t.get('Data') or {}
    if ty == 'AtStartOfFight':
        return 'đầu trận'
    if ty in ('OnAttack', 'WhenAttacked'):
        return TRIG.get(d.get('Type'), humanize(d.get('Type')))
    return humanize(ty)


def effect_name(eff):
    d = eff.get('Data') or {}
    return nm(d.get('Effect')) if d.get('Effect') else humanize(eff.get('Type'))


def fmt_effect(eff):
    """Effect {Type, Data{Effect, Configuration}} → 'Name (cấu hình)'."""
    d = eff.get('Data') or {}
    cfg = d.get('Configuration') or {}
    bits = []
    for k, v in cfg.items():
        if v is None:
            continue
        lab = {'Turns': 'lượt', 'StacksToAdd': 'stack'}.get(k)
        bits.append(f'{fnum(v)} {lab}' if lab else f'{humanize(k)} {fnum(v)}')
    return effect_name(eff) + (f' ({", ".join(bits)})' if bits else '')


def fmt_apply(e):
    """PreHit/OnHit effect entry."""
    who = 'bản thân' if e.get('AppliesTo') == 'Self' else 'mục tiêu'
    ch = e.get('Chance')
    s = (f'{pct(ch)} ' if ch not in (None, 1) else '') + f'{fmt_effect(e["Effect"])} → {who}'
    return s


def fmt_ce(ce):
    """CombatEffect bonus (có trigger) – render riêng cho gọn."""
    m = ce.get('Modifier') or {}
    eff = m.get('Effect') or {}
    who = 'bản thân' if m.get('AppliesTo') == 'Self' else 'đối thủ'
    ch = ce.get('Chance')
    s = (f'{pct(ch)} ' if ch not in (None, 1) else '') + f'gây {fmt_effect(eff)} lên {who}'
    if m.get('Trigger'):
        s += f' ({fmt_trigger(m["Trigger"])})'
    if ce.get('Scaling') or ce.get('Condition'):
        s = G._suffix(s, ce)
    return s


def bonuses(b):
    return [x.replace('Normal Bonfire', 'Normal') for x in _bonuses(b)]  # lib resolve nhầm DamageType Normal → Bonfire


def _bonuses(b):
    """Bonuses {Global, Component, CombatEffect} hoặc list → list[str]."""
    if not b:
        return []
    if isinstance(b, list):
        out = []
        for x in b:
            if 'CombatEffect' in x or 'Modifier' in x:
                out.append(fmt_ce(x))
            else:
                out += G.fmt_bonuses([x])
        return out
    out = [G.fmt_global_bonus(x) for x in b.get('Global') or []]
    out += [G.fmt_one_bonus(x) for x in b.get('Component') or []]
    out += [fmt_ce(x) for x in b.get('CombatEffect') or []]
    return out


def fmt_formula(f):
    ty = strip(f.get('Type'))
    p = (f.get('Data') or {}).get('Percent')
    lab = {'MaxHit': 'max hit', 'NormalDamage': 'normal damage', 'CurrentHitpoints': 'HP hiện tại'}.get(ty, humanize(ty))
    return f'{fnum(p * 100)}% {lab}' if p is not None else lab


def fmt_hits(a):
    out = []
    for h in a['Hits']:
        dm = ' + '.join(f'{fmt_formula(d["Formula"])}' + ('' if d.get('Character') == 'Attacker' else f' ({d.get("Character")})')
                        for d in h['Damage'])
        s = f'{h["Count"]}× {dm}' if h['Count'] != 1 else dm
        if h.get('Interval'):
            s += f' (cách {h["Interval"]}ms)'
        out.append(s)
    return out


def fmt_attack_effects(a):
    pre = [fmt_apply(e) for e in a['PreHitEffects']]
    on = [fmt_apply(e) for e in a['OnHitEffects']]
    return pre, on


# ---------------- data prep ----------------
ENEMIES = {strip(e['Id']): e for e in G.all('Enemy')}
MON = G.monsters
AREAS = G.all('CombatArea')
DUNGEONS = G.all('Dungeon')
CATS = {c['Id']: c for c in G.all('CombatAreaCategory')}
DIFFS = [d['Id'] for d in G.all('CombatAreaDifficulty')]
ATTACKS = {a['Id']: a for a in G.all('Attack')}
PASSIVES = {p['Id']: p for p in G.all('CombatPassive')}
SLAYER = G.all('SlayerMaster')
AREA_LOC = {}   # enemy → [(loc name,type)]


def anchor(s):
    import unicodedata
    s = str(s).replace('đ', 'd').replace('Đ', 'D')
    return slug(unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode())


def enemy_link(ref, page='monsters.md'):
    e = MON.get(strip(ref))
    n = e['name'] if e else nm(ref)
    return f'[{n}]({page}#{anchor(n)})'


def lv(ref):
    e = MON.get(strip(ref))
    return e['combatLevel'] if e else '?'


def drop_rows(ent):
    """Trả về (guaranteed, tables, currencies) đã tính %."""
    d = ent['Drops']
    fixed = [(i['Item'], i['MinQuantity'], i['MaxQuantity']) for i in d['FixedItems']]
    rows = []
    for t in d['ItemTables']:
        tot = sum(x['Weight'] for x in t['Table']) or 1
        ch = t.get('Chance', 1)
        for x in t['Table']:
            rows.append({'item': x['Item'], 'min': x['MinQuantity'], 'max': x['MaxQuantity'],
                         'weight': x['Weight'], 'total': tot, 'tchance': ch, 'pct': ch * x['Weight'] / tot})
    cur = [(c['Currency'], c['MinQuantity'], c['MaxQuantity']) for c in d['FixedCurrencies']]
    return fixed, rows, cur


def qty(lo, hi):
    return fnum(lo) if lo == hi else f'{fnum(lo)}–{fnum(hi)}'


def pct_s(p):
    v = p * 100
    return f'{v:.4g}%' if v < 0.01 else fnum(v, 3) + '%'


def maxhit_str(m):
    mh = m['maxHits']
    if not mh:
        return '–'
    return ', '.join(f'{x["style"]}/{x["stance"]}: {fnum(x["maxHit"])}' for x in mh)


def maxhit_num(m):
    return max((x['maxHit'] for x in m['maxHits']), default=0)


def styles_of(m):
    return '/'.join(dict.fromkeys(x['style'] for x in m['maxHits'])) or '–'


def loc_str(m, link=True):
    out = []
    for l in m['locations']:
        t = {'CombatArea': 'area', 'Dungeon': 'dungeon'}.get(l['type'], l['type'])
        pg = 'dungeons.md' if l['type'] == 'Dungeon' else 'areas.md'
        out.append(f'[{l["name"]}]({pg}#{anchor(l["name"])}) ({t})' if link else f'{l["name"]} ({t})')
    return ', '.join(out) or '–'


def stat_name(ref):
    return nm(ref, 'CombatStat')


def fmt_stats(ent):
    s = ent['Stats']
    out = []
    for x in s.get('Stats') or []:
        out.append(f'{stat_name(x["Stat"])}: {fnum(x["Value"])}')
    for x in s.get('PowerRatings') or []:
        out.append(f'Power rating ({nm(x["DamageType"], "DamageType")}): {fnum(x["Value"])}')
    for x in s.get('ProtectionRatings') or []:
        out.append(f'Protection rating ({nm(x["DamageType"], "DamageType")}): {fnum(x["Value"])}')
    return out


def fmt_passive(pid):
    p = PASSIVES.get(strip(pid))
    if not p:
        return nm(pid)
    return f'**{p["DisplayName"]}**: ' + lst(bonuses(p['Modifiers']))


# ---------------- derived json ----------------
derived = []
for r, m in MON.items():
    e = ENEMIES[r]
    fixed, rows, cur = drop_rows(e)
    drops = [{'item': strip(i), 'name': nm(i), 'pct': 1.0, 'qty': [lo, hi], 'kind': 'fixed'} for i, lo, hi in fixed]
    drops += [{'item': strip(x['item']), 'name': nm(x['item']), 'pct': x['pct'], 'qty': [x['min'], x['max']], 'kind': 'table'} for x in rows]
    derived.append({
        'id': r, 'name': m['name'], 'level': m['combatLevel'], 'hp': m['hitpoints'],
        'attackSeconds': m['attackSeconds'], 'maxHit': maxhit_num(m),
        'style': styles_of(m), 'stances': [f'{x["style"]}/{x["stance"]}' for x in m['maxHits']],
        'damageType': m['damageType'], 'element': m['element'], 'armour': m['armour'], 'ward': m['ward'],
        'powerRating': m['powerRating'], 'protectionRating': m['protectionRating'],
        'currencies': [{'name': c['name'], 'min': c['min'], 'max': c['max']} for c in m['currencies']],
        'locations': [{'id': strip(l['id']), 'name': l['name'], 'type': l['type']} for l in m['locations']],
        'drops': drops,
        'specialAttacks': [{'attack': nm(a['Attack']), 'chance': a['Chance']} for a in e['Attacks']],
        'passives': [nm(p) for p in e['Passives']],
    })
derived.sort(key=lambda x: (x['level'], x['name']))
os.makedirs(os.path.join(ROOT, 'raw/derived'), exist_ok=True)
with open(os.path.join(ROOT, 'raw/derived/monsters.json'), 'w', encoding='utf-8') as f:
    json.dump(derived, f, ensure_ascii=False, indent=1)

# ---------------- monsters.md ----------------
def gen_monsters():
    ms = sorted(MON.values(), key=lambda m: (m['combatLevel'], m['name']))
    t = header('Quái vật (Monsters)', G, 'Chỉ số do wiki tính sẵn, ở trạng thái gốc.')
    t += (f'Tổng **{len(ms)}** quái, sắp theo combat level. HP = 10 × Hitpoints level. '
          'Max hit chỉ là mức cơ bản (trước combat triangle, effect, special attack). '
          'Protection/Power là rating, không phải % giảm sát thương cố định. '
          'Tiền rơi/guaranteed drop chưa tính loot modifier. '
          f'{sum(1 for m in ms if not m["locations"])} quái không có location nào trong build này.\n\n')
    meth = G.d['monsters'].get('limitations') or []
    t += '**Giới hạn của dữ liệu:**\n' + ''.join(f'- {x}\n' for x in meth) + '\n'
    t += '## Bảng tổng hợp\n\n'
    rows = []
    for m in ms:
        rows.append({
            'name': f'[{m["name"]}](#{anchor(m["name"])})', 'lv': m['combatLevel'], 'hp': fnum(m['hitpoints']),
            'spd': fnum(m['attackSeconds']) + 's', 'mh': maxhit_str(m), 'dt': m['damageType'], 'el': m['element'],
            'ar': f'{fnum(m["armour"])} / {fnum(m["ward"])}', 'pw': f'{fnum(m["powerRating"])} / {fnum(m["protectionRating"])}',
            'cur': ', '.join(f'{qty(c["min"], c["max"])} {c["name"]}' for c in m['currencies']) or '–',
            'loc': loc_str(m)})
    t += md_table(rows, [('Quái', 'name'), ('Lv', 'lv'), ('HP', 'hp'), ('Tốc độ', 'spd'), ('Style/stance: max hit', 'mh'),
                         ('Damage type', 'dt'), ('Element', 'el'), ('Armour / Ward', 'ar'), ('Power / Protection', 'pw'),
                         ('Tiền rơi', 'cur'), ('Nơi xuất hiện', 'loc')])
    t += '\n## Chi tiết từng quái\n\n'
    for m in ms:
        e = ENEMIES[strip(m['id'])]
        t += f'### {m["name"]}\n\n'
        t += (f'- Combat lv **{m["combatLevel"]}**, HP **{fnum(m["hitpoints"])}**, tốc độ đánh {fnum(m["attackSeconds"])}s, '
              f'damage type {m["damageType"]}, element {m["element"]}\n')
        t += f'- Max hit: {maxhit_str(m)}\n'
        t += f'- Armour {fnum(m["armour"])}, Ward {fnum(m["ward"])}, Power rating {fnum(m["powerRating"])}, Protection rating {fnum(m["protectionRating"])}\n'
        t += '- Skill levels: ' + ', '.join(f'{k} {v}' for k, v in m['levels'].items()) + '\n'
        if e['Stances']:
            t += '- Stances: ' + ', '.join(f'{nm(s["Stance"], "AttackStance")} (weight {s["Weight"]})' for s in e['Stances']) + '\n'
        t += '- Stats thô: ' + (lst(fmt_stats(e), ', ') or '–') + '\n'
        t += f'- Nơi xuất hiện: {loc_str(m)}\n'
        if e['Attacks']:
            t += '- Special attacks:\n'
            for a in e['Attacks']:
                at = ATTACKS.get(strip(a['Attack']))
                line = f'  - [{nm(a["Attack"])}](attacks.md#{anchor(nm(a["Attack"]))}) ({pct(a["Chance"])} mỗi lượt)'
                if at:
                    pre, on = fmt_attack_effects(at)
                    line += ': ' + lst(fmt_hits(at) + (['pre-hit: ' + lst(pre, ', ')] if pre else []) + (['on-hit: ' + lst(on, ', ')] if on else []))
                t += line + '\n'
        if e['Passives']:
            t += '- Passives:\n' + ''.join(f'  - {fmt_passive(p)}\n' for p in e['Passives'])
        fixed, rows_, cur = drop_rows(e)
        t += '- Tiền rơi: ' + (', '.join(f'{qty(lo, hi)} {cur_name(c)}' for c, lo, hi in cur) or '–') + '\n'
        t += '- Guaranteed drops: ' + (', '.join(f'{qty(lo, hi)}× {item_link(i)}' for i, lo, hi in fixed) or '–') + '\n'
        if rows_:
            t += '\n**Drop table** (% = Chance bảng × weight / tổng weight)\n\n'
            rr = [{'it': item_link(x['item']), 'q': qty(x['min'], x['max']), 'w': f'{fnum(x["weight"])}/{fnum(x["total"])}',
                   'tc': pct(x['tchance']), 'p': pct_s(x['pct'])} for x in sorted(rows_, key=lambda x: -x['pct'])]
            t += md_table(rr, [('Item', 'it'), ('Số lượng', 'q'), ('Weight', 'w'), ('Chance bảng', 'tc'), ('Tỉ lệ rơi', 'p')])
        else:
            t += '- Drop table: _(không có)_\n'
        t += '\n'
    write_md('combat/monsters.md', t)


# ---------------- areas.md ----------------
def area_effect_lines(a):
    out = []
    for p in a.get('Passives') or []:
        out.append(fmt_passive(p))
    ef = a.get('Effect')
    if ef:
        out += bonuses(ef.get('Modifiers'))
        if ef.get('Magnitude') not in (None, 1):
            out.append(f'(magnitude {fnum(ef["Magnitude"])})')
    return out


def enemy_list(a):
    return [enemy_link(r) + f' (lv {lv(r)})' for r in a['Enemies']]


def gen_areas():
    t = header('Khu vực chiến đấu (Combat Areas)', G)
    t += (f'**{len(AREAS)}** CombatArea (kể cả khu quest). Dungeon nằm riêng ở [dungeons.md](dungeons.md). '
          'Nhiều area chưa có quái (Enemies rỗng trong build này).\n\n')
    for cid, c in CATS.items():
        ar = [a for a in AREAS if strip(a['Category']) == cid]
        if not ar:
            continue
        t += f'## {c["DisplayName"]}\n\n{c["Description"]}\n\n'
        if c.get('Bonuses'):
            t += '- Bonus của category: ' + lst(bonuses(c['Bonuses'])) + '\n\n'
        if c.get('OnlyShowWhenRecipesAvailable'):
            t += '_Chỉ hiện khi có nội dung khả dụng._\n\n'
        for d in DIFFS:
            sub = [a for a in ar if strip(a['Difficulty']) == d]
            if not sub:
                continue
            t += f'### {nm("MelvorBase:" + d)} – {c["DisplayName"]}\n\n'
            rows = []
            for a in sub:
                rows.append({'n': f'<a id="{anchor(a["DisplayName"])}"></a>**{a["DisplayName"]}**',
                             'u': G.fmt_reqs(a['UnlockRequirements']) or '–',
                             'dk': 'Có' if a.get('Darkness') else '–',
                             'e': br(enemy_list(a)) or '_(chưa có quái)_',
                             'p': br(area_effect_lines(a)) or '–'})
            t += md_table(rows, [('Area', 'n'), ('Điều kiện unlock', 'u'), ('Dark', 'dk'), ('Quái (lv)', 'e'), ('Passive / Effect', 'p')])
            t += '\n'
    write_md('combat/areas.md', t)


# ---------------- dungeons.md ----------------
def gen_dungeons():
    t = header('Dungeon', G)
    t += f'**{len(DUNGEONS)}** dungeon. Quái đánh theo thứ tự; reward chỉ nhận khi hoàn thành (không phải enemy drop).\n\n'
    for d in DUNGEONS:
        n = d['DisplayName']
        t += f'## <a id="{anchor(n)}"></a>{n}\n\n'
        t += f'- Category: {nm(d["Category"])}, độ khó: {nm(d["Difficulty"])}' + (', khu tối' if d.get('Darkness') else '') + '\n'
        t += f'- Unlock: {G.fmt_reqs(d["UnlockRequirements"]) or "không"}\n'
        t += '- Thứ tự quái:\n'
        for i, st in enumerate(d['Enemies'], 1):
            names = ' / '.join(enemy_link(x['Enemy']) + f' (lv {lv(x["Enemy"])})' + (f' [weight {x["Weight"]}]' if len(st['Enemies']) > 1 else '')
                               for x in st['Enemies'])
            t += f'  {i}. {names}' + (f' ×{st["Count"]}' if st['Count'] != 1 else '') + '\n'
        r = d['Rewards']
        rw = [f'{qty(i["MinQuantity"], i["MaxQuantity"])}× {item_link(i["Item"])}' for i in r['FixedItems']]
        rw += [f'{qty(i["MinQuantity"], i["MaxQuantity"])} {cur_name(i["Currency"])}' for i in r['FixedCurrencies']]
        t += '- Reward cố định: ' + (', '.join(rw) or '–') + '\n'
        for tb in r['ItemTables']:
            tot = sum(x['Weight'] for x in tb['Table']) or 1
            t += f'- Bảng reward (Chance {pct(tb.get("Chance", 1))}): ' + ', '.join(
                f'{qty(x["MinQuantity"], x["MaxQuantity"])}× {item_link(x["Item"])} ({pct_s(tb.get("Chance", 1) * x["Weight"] / tot)})' for x in tb['Table']) + '\n'
        eff = area_effect_lines(d)
        if eff:
            t += '- Passive / Effect:\n' + ''.join(f'  - {x}\n' for x in eff)
        t += '\n'
    write_md('combat/dungeons.md', t)


# ---------------- slayer.md ----------------
def gen_slayer():
    t = header('Slayer Masters', G)
    t += f'**{len(SLAYER)}** Slayer Master. Task giao quái trong các area dưới đây.\n\n'
    rows = []
    for s in SLAYER:
        areas = []
        for r in s['Areas']:
            a = G.get('CombatArea', r)
            n = a['DisplayName'] if a else nm(r)
            areas.append(f'[{n}](areas.md#{anchor(n)})')
        rows.append({'n': s['DisplayName'], 'u': G.fmt_reqs(s['UnlockRequirements']) or '–', 'a': ', '.join(areas),
                     'tl': s['BaseTaskLength'], 'rr': G.fmt_cost(s['RerollCost']), 'bc': G.fmt_cost(s['BlockCost']),
                     'rc': nm(s['RewardCurrency']), 'bs': len(s['BlockSlots'])})
    t += md_table(rows, [('Master', 'n'), ('Unlock', 'u'), ('Area được giao', 'a'), ('Task length gốc', 'tl'),
                         ('Reroll', 'rr'), ('Block', 'bc'), ('Reward currency', 'rc'), ('Số block slot', 'bs')])
    t += '\n## Block slot\n\n'
    for s in SLAYER:
        t += f'- **{s["DisplayName"]}**: ' + '; '.join(
            f'slot {i} ({G.fmt_reqs(b["UnlockRequirements"]) or "mở sẵn"})' for i, b in enumerate(s['BlockSlots'], 1)) + '\n'
    t += '\n## Area theo Slayer Master\n\n'
    inv = {}
    for s in SLAYER:
        for r in s['Areas']:
            inv.setdefault(r, []).append(s['DisplayName'])
    rows = []
    for a in AREAS:
        ms_ = inv.get('MelvorBase:' + a['Id'])
        if ms_ or strip(a['Category']) == 'SlayerZones':
            rows.append({'a': f'[{a["DisplayName"]}](areas.md#{anchor(a["DisplayName"])})', 'c': nm(a['Category']),
                         'm': ', '.join(ms_ or []) or '_(chưa master nào giao)_', 'u': G.fmt_reqs(a['UnlockRequirements']) or '–',
                         'e': ', '.join(enemy_list(a)) or '–'})
    t += md_table(rows, [('Area', 'a'), ('Category', 'c'), ('Master giao', 'm'), ('Unlock area', 'u'), ('Quái', 'e')])
    write_md('combat/slayer.md', t)


# ---------------- effects.md ----------------
EFFECT_TYPES = [
    ('DamageOverTimeEffect', 'Damage over time (DoT)'), ('BleedEffect', 'Bleed'), ('StunEffect', 'Stun'),
    ('TurnCountingEffect', 'Đếm lượt (Turn counting)'), ('StackingEffect', 'Cộng dồn (Stacking)'),
    ('RandomMagnitudeEffect', 'Magnitude ngẫu nhiên'), ('EndOfTurnDamageEffect', 'Sát thương cuối lượt'),
    ('EndOfTurnHealingEffect', 'Hồi máu cuối lượt'), ('AttackChargingEffect', 'Nạp theo đòn đánh (Attack charging)'),
    ('AttackCountingEffect', 'Đếm đòn đánh (Attack counting)'),
]


def fmt_dmg(d):
    if not d:
        return ''
    return f'{fmt_formula(d["Formula"])} ({d.get("Character")})'


def effect_detail(ty, e):
    f = []
    if ty == 'DamageOverTimeEffect':
        f += [f'proc mỗi {fmt_ms(e["ProcInterval"])}', f'{e["ProcCount"]} lần', f'dmg/proc: {fmt_dmg(e["DamagePerProc"])}',
              f'max stack {e["MaxStacks"]}', f'stack mặc định {e["DefaultStacksToAdd"]}']
        if e.get('ShouldInterruptTurn'):
            f.append('ngắt lượt')
    elif ty == 'BleedEffect':
        f += [f'proc mỗi {fmt_ms(e["ProcInterval"])}', f'{e["ProcCount"]} lần', f'dmg/proc: {pct(e["PercentDamageDealtPerProc"])} sát thương gây ra',
              f'max stack {e["MaxStacks"]}', f'stack mặc định {e["DefaultStacksToAdd"]}']
    elif ty == 'StunEffect':
        f += [f'{e["DefaultTurns"]} lượt']
        if e.get('RemovalEffect'):
            f.append('khi hết: ' + fmt_effect(e['RemovalEffect']))
    elif ty == 'TurnCountingEffect':
        f += [f'{e["DefaultTurns"]} lượt']
        if e.get('RemovalEffect'):
            f.append('khi hết: ' + fmt_effect(e['RemovalEffect']))
    elif ty == 'StackingEffect':
        f += [f'max stack {e["MaxStacks"]}', f'stack mặc định {e["DefaultStacksToAdd"]}']
    elif ty == 'RandomMagnitudeEffect':
        f += [f'{e["DefaultTurns"]} lượt', f'stack ngẫu nhiên {e["DefaultMinStacks"]}–{e["DefaultMaxStacks"]}']
    elif ty == 'EndOfTurnDamageEffect':
        f += [f'dmg/lượt: {fmt_dmg(e["DamagePerTurn"])}']
    elif ty == 'EndOfTurnHealingEffect':
        f += [f'hồi/lượt: {fmt_dmg(e["HealingPerTurn"])}']
    elif ty == 'AttackChargingEffect':
        f += [f'cần {e["StacksRequired"]} stack', f'stack mặc định {e["DefaultStacksToAdd"]}',
              'mất khi miss' if e.get('RemoveOnMiss') else 'không mất khi miss']
    elif ty == 'AttackCountingEffect':
        f += [f'{e["DefaultAttacks"]} đòn đánh']
    return lst(f, ', ')


def effect_users():
    """effect id → nơi dùng (attack/passive/area/spell...) – đếm qua JSON."""
    use = {}
    for t in ('Attack', 'CombatPassive', 'CombatArea', 'Dungeon', 'MagicSpell', 'Imbuement', 'Prayer', 'Item', 'AttackStance'):
        for o in G.all(t):
            s = json.dumps(o)
            for m in set(re.findall(r'"Effect": "MelvorBase:(\w+)"', s)):
                use.setdefault(m, set()).add(f'{t}: {o.get("DisplayName") or o["Id"]}' if t != 'Item' else f'Item: {nm("MelvorBase:" + o["Id"])}')
    return use


def gen_effects():
    use = effect_users()
    t = header('Buff / Debuff (Effects)', G)
    total = sum(len(G.all(ty)) for ty, _ in EFFECT_TYPES)
    t += (f'Tổng **{total}** effect thuộc {len(EFFECT_TYPES)} loại. Positive = buff cho bên nhận, Negative = debuff. '
          'Cột "Nguồn" liệt kê tối đa 6 nguồn (attack, passive, spell, imbuement...).\n\n')
    t += '## Mục lục\n\n' + ''.join(f'- [{lab}](#{anchor(lab)}) ({len(G.all(ty))})\n' for ty, lab in EFFECT_TYPES) + '\n'
    for ty, lab in EFFECT_TYPES:
        t += f'<a id="{anchor(lab)}"></a>\n\n## {lab}\n\n_Type data: `{ty}`_\n\n'
        rows = []
        for e in G.all(ty):
            src = sorted(use.get(e['Id'], []))
            rows.append({'n': f'<a id="{anchor(e["DisplayName"])}"></a>**{e["DisplayName"]}**',
                         'p': '+ buff' if e.get('IsPositive') else '− debuff', 'd': effect_detail(ty, e),
                         'm': br(bonuses(e.get('Modifiers'))) or '–',
                         's': ', '.join(src[:6]) + (f' (+{len(src) - 6})' if len(src) > 6 else '') or '–'})
        t += md_table(rows, [('Effect', 'n'), ('Loại', 'p'), ('Thông số', 'd'), ('Modifier', 'm'), ('Nguồn', 's')])
        t += '\n'
    write_md('combat/effects.md', t)


# ---------------- attacks.md ----------------
def gen_attacks():
    users = {}
    for r, m in MON.items():
        for a in ENEMIES[r]['Attacks']:
            users.setdefault(strip(a['Attack']), {'enemy': [], 'item': [], 'spell': []})['enemy'].append((m['name'], a['Chance']))
    for it in G.all('Item'):
        eq = (it.get('Capabilities') or {}).get('MelvorBase:Equipment')
        for a in (eq or {}).get('Attacks') or []:
            users.setdefault(strip(a['Attack']), {'enemy': [], 'item': [], 'spell': []})['item'].append((nm('MelvorBase:' + it['Id']), a['Chance']))
    for s in G.all('MagicSpell') + G.all('Imbuement'):
        if s.get('AttackOverride'):
            users.setdefault(strip(s['AttackOverride']), {'enemy': [], 'item': [], 'spell': []})['spell'].append((s['DisplayName'], 1))
    t = header('Special Attacks', G)
    unused = [a for a in ATTACKS if a not in users]
    t += (f'**{len(ATTACKS)}** attack. "Avoidable" = có thể né bằng evasion. % damage tính theo max hit hoặc normal damage '
          f'của người dùng. {len(unused)} attack chưa thấy quái/item/spell nào dùng.\n\n')
    rows = []
    for a in ATTACKS.values():
        pre, on = fmt_attack_effects(a)
        u = users.get(a['Id'], {'enemy': [], 'item': [], 'spell': []})
        rows.append({'n': f'<a id="{anchor(a["DisplayName"])}"></a>**{a["DisplayName"]}**',
                     'dt': nm(a['DamageType'], 'DamageType') if a['DamageType'] else 'theo người dùng',
                     'h': br(fmt_hits(a)) or '–', 'av': 'Có' if a['IsAvoidable'] else 'Không',
                     'pre': br(pre) or '–', 'on': br(on) or '–',
                     'e': ', '.join(f'{enemy_link(n_)}'.replace(f'[{n_}]', f'[{n_}]') + f' ({pct(c, 3)})' if False else
                                    f'[{n_}](monsters.md#{anchor(n_)}) ({pct(c)})' for n_, c in u['enemy']) or '–',
                     'i': ', '.join(f'{n_}' + (f' ({pct(c)})' if c != 1 else '') for n_, c in u['item'] + u['spell']) or '–'})
    t += md_table(rows, [('Attack', 'n'), ('Damage type', 'dt'), ('Hits', 'h'), ('Avoidable', 'av'), ('Pre-hit effect', 'pre'),
                         ('On-hit effect', 'on'), ('Quái dùng (% mỗi lượt)', 'e'), ('Item / Spell dùng', 'i')])
    write_md('combat/attacks.md', t)


# ---------------- prayers / spells ----------------
def consumes(c):
    if not c:
        return '–'
    d = c.get('Data') or {}
    who = ''
    ch = d.get('Character')
    if isinstance(ch, dict):
        who = ' (' + ('người chơi' if ch.get('Component') == 'Player' else 'quái') + ')'
    lab = {'AttackTurn': 'mỗi lượt tấn công'}.get(strip(c['Type']), humanize(c['Type']))
    return lab + who


def gen_prayers():
    slots = {s['Id']: s for s in G.all('PrayerSlot')}
    t = header('Prayer', G)
    t += f'**{len(G.all("Prayer"))}** prayer. Prayer tiêu Prayer Points theo điều kiện "Tiêu khi".\n\n## Slot\n\n'
    t += md_table([{'i': s['Id'], 'f': nm(s['FitsType']), 'u': G.fmt_reqs(s['UnlockRequirements']) or 'mở sẵn'} for s in slots.values()],
                  [('Slot', 'i'), ('Loại prayer', 'f'), ('Unlock', 'u')])
    t += '\n## Danh sách\n\n'
    rows = []
    for p in G.all('Prayer'):
        sl = strip(p['FitsInSlot'])
        rows.append({'n': f'**{p["DisplayName"]}**', 's': nm(p['FitsInSlot']), 'c': G.fmt_cost(p['Cost']), 'o': consumes(p.get('ConsumesOn')),
                     'u': G.fmt_reqs(p['UnlockRequirements']) or '–', 'b': br(bonuses(p['Bonuses'])) or '–'})
    t += md_table(rows, [('Prayer', 'n'), ('Loại slot', 's'), ('Cost', 'c'), ('Tiêu khi', 'o'), ('Unlock', 'u'), ('Bonus', 'b')])
    write_md('combat/prayers.md', t)


def rune_cost(rc):
    return ', '.join(f'{q["Quantity"]}× {item_link(q["Item"])}' for q in rc)


def gen_spells():
    t = header('Spells & Imbuements', G)
    t += f'**{len(G.all("MagicSpell"))}** spell trong {len(G.all("SpellBook"))} spellbook, **{len(G.all("Imbuement"))}** imbuement.\n\n'
    for b in G.all('SpellBook'):
        sp = [s for s in G.all('MagicSpell') if strip(s['Book']) == b['Id']]
        t += f'## {b["DisplayName"]}\n\n'
        if b.get('Requirements'):
            t += f'Yêu cầu mở spellbook: {G.fmt_reqs(b["Requirements"])}\n\n'
        rows = []
        for s in sp:
            st = s['Stats']
            stats = [f'{stat_name(x["Stat"])} {fnum(x["Value"])}' for x in st.get('Stats') or []]
            stats += [f'Power ({nm(x["DamageType"], "DamageType")}) {fnum(x["Value"])}' for x in st.get('PowerRatings') or []]
            rows.append({'n': f'**{s["DisplayName"]}**', 'e': nm(s['Element'], 'Element'), 's': ', '.join(stats) or '–',
                         'r': rune_cost(s['RuneCosts']), 'u': G.fmt_reqs(s['UnlockRequirements']) or '–',
                         'a': f'[{nm(s["AttackOverride"])}](attacks.md#{anchor(nm(s["AttackOverride"]))})' if s.get('AttackOverride') else '–'})
        t += md_table(rows, [('Spell', 'n'), ('Element', 'e'), ('Chỉ số', 's'), ('Rune', 'r'), ('Unlock', 'u'), ('Attack đặc biệt', 'a')])
        t += '\n'
    t += '## Imbuement\n\n'
    rows = [{'n': f'**{i["DisplayName"]}**', 'e': nm(i['Element'], 'Element'), 'r': rune_cost(i['RuneCosts']),
             'u': G.fmt_reqs(i['UnlockRequirements']) or '–', 'b': br(bonuses(i['Bonuses'])) or '–'} for i in G.all('Imbuement')]
    t += md_table(rows, [('Imbuement', 'n'), ('Element', 'e'), ('Rune', 'r'), ('Unlock', 'u'), ('Bonus', 'b')])
    write_md('combat/spells.md', t)


# ---------------- styles.md ----------------
def fmt_levels(lv_):
    return ' + '.join(f'{fnum(x["Ratio"], 3)}×{nm(x["Level"])}' for x in lv_)


def fmt_maxhit_formula(f):
    ty = strip(f['Type'])
    d = f.get('Data') or {}
    if ty == 'StrengthBonus':
        return f'StrengthBonus: `floor(22 + L + (L+17)·{nm(d["StrengthBonusStat"])}/64)`, L = effective {fmt_levels(d["Levels"])}'
    if ty == 'DamageBonus':
        return (f'DamageBonus: `floor({nm(d["MaxHitStat"])} · (1 + {nm(d["DamageBonusStat"])}) · (1 + (L+1)/200))`, '
                f'L = effective {fmt_levels(d["Levels"])}')
    return humanize(ty) + ' ' + json.dumps(d)[:120]


def gen_styles():
    t = header('Combat Styles, Stances, Stats', G)
    t += '## Combat style\n\n'
    for s in G.all('CombatStyle'):
        t += f'### {s["DisplayName"]}\n\n'
        t += f'- Accuracy rating level: {fmt_levels(s["AccuracyRatingLevels"])}\n'
        t += f'- Evasion level: {fmt_levels(s["EvasionLevels"])}\n'
        t += f'- Max hit: {fmt_maxhit_formula(s["MaxHitFormula"])}\n'
        t += f'- Combat level ratio: {fmt_levels(s["CombatLevelRatios"])}\n'
        t += (f'- Stat: HP level {nm(s["MaxHitpointsLevel"])}, ward {nm(s["MaxWardStat"])}, armour {nm(s["ArmourStat"])}, '
              f'lifesteal {nm(s["LifestealStat"])}, attack interval {nm(s["AttackIntervalStat"])}\n')
        t += f'- Dùng spell: {"Có" if s["UsesSpells"] else "Không"}\n\n'
    t += '## Attack stance\n\n'
    rows = []
    for s in G.all('AttackStance'):
        xp = ', '.join(f'{nm(x["Component"])} {fnum(x["ExperiencePerDamage"], 3)}' for x in s['ExperienceGain'])
        rows.append({'n': f'**{s["DisplayName"]}**', 'c': nm(s['CombatStyle'], 'CombatStyle'), 'a': nm(s['AccuracyStat'], 'CombatStat'), 'e': nm(s['EvasionStat'], 'CombatStat'),
                     'x': xp or '–', 'b': br(bonuses(s['Bonuses'])) or '–'})
    t += md_table(rows, [('Stance', 'n'), ('Style', 'c'), ('Accuracy stat', 'a'), ('Evasion stat', 'e'), ('XP / damage', 'x'), ('Bonus', 'b')])
    t += '\n## Weapon type → stance\n\n'
    rows = [{'n': f'**{w["DisplayName"]}**', 's': ', '.join(nm(x, 'AttackStance') for x in w['Stances'])} for w in G.all('WeaponType')]
    t += md_table(rows, [('Weapon type', 'n'), ('Stances', 's')])
    t += '\n## Combat stat\n\n'
    cats = {c['Id']: c['DisplayName'] for c in G.all('CombatStatCategory')}
    rows = [{'n': f'**{s["DisplayName"]}**', 'k': s['Id'], 'c': cats.get(strip(s.get('Category')), strip(s.get('Category')) or ''),
             'p': 'có' if s.get('IsPercent') else 'không', 'neg': 'có' if s.get('AllowNegative') else 'không'} for s in G.all('CombatStat')]
    t += md_table(rows, [('Stat', 'n'), ('Id', 'k'), ('Nhóm', 'c'), ('Theo %', 'p'), ('Cho phép âm', 'neg')])
    t += '\n## Combat level\n\n'
    t += ('Combat level quái = `max(1, floor(Σ level × ratio))` lấy giá trị lớn nhất giữa các style khả dụng (Hitpoints không tính). '
          'Các level thành phần: ' + ', '.join(nm(c['Component']) for c in G.all('CombatLevel')) + '.\n')
    write_md('combat/styles.md', t)


# ---------------- README ----------------
def gen_readme():
    t = header('Combat – tổng quan', G)
    ms = list(MON.values())
    t += (f'- **{len(ms)}** quái ([monsters.md](monsters.md)), combat level {min(m["combatLevel"] for m in ms)}–{max(m["combatLevel"] for m in ms)}\n'
          f'- **{len(AREAS)}** area ([areas.md](areas.md)) ở {len(CATS)} category, **{len(DUNGEONS)}** dungeon ([dungeons.md](dungeons.md))\n'
          f'- **{len(SLAYER)}** Slayer Master ([slayer.md](slayer.md))\n'
          f'- **{len(ATTACKS)}** special attack ([attacks.md](attacks.md))\n'
          f'- {sum(len(G.all(ty)) for ty, _ in EFFECT_TYPES)} buff/debuff ([effects.md](effects.md)), '
          f'{len(PASSIVES)} combat passive (render trong monsters/areas)\n'
          f'- **{len(G.all("Prayer"))}** prayer ([prayers.md](prayers.md)), **{len(G.all("MagicSpell"))}** spell + '
          f'**{len(G.all("Imbuement"))}** imbuement ([spells.md](spells.md))\n'
          '- Style, stance, weapon type, combat stat ([styles.md](styles.md))\n'
          '- Item: xem [../items/README.md](../items/README.md)\n\n')
    t += '## Mục lục\n\n' + ''.join(f'- [{f}]({f})\n' for f in ('monsters.md', 'areas.md', 'dungeons.md', 'slayer.md', 'effects.md', 'attacks.md', 'prayers.md', 'spells.md', 'styles.md')) + '\n'
    t += '## Combat style\n\n'
    for s in G.all('CombatStyle'):
        t += f'- **{s["DisplayName"]}**: {fmt_maxhit_formula(s["MaxHitFormula"])}; combat level = {fmt_levels(s["CombatLevelRatios"])}\n'
    t += '\n## Combat triangle\n\n'
    for b in G.all('CombatTriangleBonus'):
        t += f'- **{b["DisplayName"]}** ({"lợi" if b["IsPositiveForPlayer"] else "hại"} cho người chơi): {lst(bonuses(b["Bonuses"]))}\n'
    t += '\n## Elemental bonus\n\n'
    for b in G.all('ElementalBonus'):
        t += f'- **{b["DisplayName"]}** ({"lợi" if b["IsPositiveForPlayer"] else "hại"} cho người chơi): {lst(bonuses(b["Bonuses"]))}\n'
    t += '\n## Công thức & ghi chú (từ data wiki)\n\n'
    fm = G.d['monsters'].get('methodology', {}).get('formulas', {})
    for k, v in fm.items():
        t += f'- `{k}`: {v}\n'
    t += '\n' + ''.join(f'- {x}\n' for x in G.d['monsters'].get('limitations') or [])
    t += '\n## Damage type & element\n\n'
    t += '- Damage type: ' + ', '.join(d['DisplayName'] for d in G.all('DamageType')) + '\n'
    t += '- Element: ' + ', '.join(d['DisplayName'] for d in G.all('Element')) + '\n'
    write_md('combat/README.md', t)


for fn in (gen_monsters, gen_areas, gen_dungeons, gen_slayer, gen_effects, gen_attacks, gen_prayers, gen_spells, gen_styles, gen_readme):
    fn()
print('ok', len(MON), len(AREAS), len(DUNGEONS))
