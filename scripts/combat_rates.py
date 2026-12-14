"""XP/giây + tiêu thụ/giờ cho 8 skill combat: mỗi quái × stance × mốc level. Ước tính, base rate.

Người chơi giả định: mọi skill = mốc (HP ≥ HP_START), đồ craft được tốt nhất có yêu cầu ≤ mốc (xem `gear()`).
Công thức chính xác (dịch từ code game, có trong data): max hit, attack interval, resistance, combat triangle,
elemental. Công thức chưa biết → `PRIORS`; con số chính = P50 (mô hình với trung vị từng prior),
khoảng P40–P60 / P10–P90 từ MC_N mẫu prior. Số đòn để giết: Monte Carlo theo lượt đánh, seed cố định.

API: load() → dict (cache raw/derived/combat-rates.json, tự tính lại khi code/data đổi).
"""
import sys, os, json, hashlib, math
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, NS, ROOT, strip
from xp_rates import _pct, _prior_median, _prior_sample, quest_only, MC_SEED, MC_N
import random

OUT = os.path.join(ROOT, 'raw/derived/combat-rates.json')
MILESTONES = (1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 99)
COMBAT_LEVELS = ('Attack', 'Strength', 'Defence', 'Hitpoints', 'Ranged', 'Magic', 'Prayer', 'Slayer')
CRAFT = ('Smithing', 'Crafting', 'Fletching', 'Runecrafting', 'Beastcrafting')
WEAPON_TYPES = {'Ranged': ('Bow', 'Crossbow', 'Crossbow2H'), 'Magic': ('Staff', 'Wand')}  # Melee: mọi loại
ARMOUR_SLOTS = ('Helmet', 'Torso', 'Legs', 'Boots', 'Gloves')
STANCES = ('Stab', 'Slash', 'Crush', 'Block', 'Accurate', 'Powerful', 'LongRange', 'Offensive', 'Defensive')
FIGHTS = 600          # số trận MC cho số đòn cần để giết
ASYMPTOTIC = 100      # HP / sát thương TB > ngưỡng này → dùng công thức renewal thay MC
DEATH_BINS = 60

# Hằng số không có trong data. None = chưa có số đo (user sẽ đo trong game).
DEFAULTS = {
    'hit_coef': 1.0, 'respawn_ms': 3000, 'eat_threshold': 0.4, 'eat_eff': 0.8,
    'armour_flat': 1.0, 'ward_blocks': 1.0, 'overkill_xp': 0.0,
    'hp_start_level': 10,          # Melvor 1: Hitpoints bắt đầu ở 10
    'prayer_xp_per_point': None,   # Prayer XP / Prayer Point tiêu: data không có
    'slayer_xp_per_hp': None,      # Slayer XP / HP quái giết khi đang task: data không có
}
PRIORS = {
    'hit_coef': ('tri', 0.6, 1.0, 1.2),
    'respawn_ms': ('tri', 500, 3000, 8000),
    'eat_threshold': ('tri', 0.2, 0.4, 0.6),
    'eat_eff': ('tri', 0.5, 0.8, 1.0),
    'armour_flat': ('bern', 0.5),
    'ward_blocks': ('bern', 0.7),
    'overkill_xp': ('bern', 0.2),
}
PRIOR_DESC = {
    'hit_coef': ('Hệ số nhân tỉ lệ trúng (cả 2 phía) so với công thức Melvor 1', 'tam giác 0.6 – 1 – 1.2 (trần 100%)',
                 lambda v: f'{v:.2f}'),
    'respawn_ms': ('Thời gian quái mới xuất hiện', 'tam giác 0.5s – 3s – 8s (Melvor 1: 3s)', lambda v: f'{v / 1000:.2f}s'),
    'eat_threshold': ('Ngưỡng auto-eat (% máu tối đa)', 'tam giác 20% – 40% – 60%', lambda v: f'{v:.0%}'),
    'eat_eff': ('Hiệu suất auto-eat (% BaseHealing được hồi)', 'tam giác 50% – 80% – 100% (shop Auto Eat 2/3: +5%)',
                lambda v: f'{v:.0%}'),
    'armour_flat': ('Armour trừ phẳng mỗi đòn (sau resistance)', '50% có / 50% bỏ qua', lambda v: 'có' if v else 'không'),
    'ward_blocks': ('Ward chặn trọn W đòn trúng đầu (mỗi đòn trừ 1 ward)', '70% có / 30% bỏ qua (ward là chỉ số có thật, cơ chế chưa rõ)', lambda v: 'có' if v else 'không'),
    'overkill_xp': ('XP tính cả sát thương thừa ở đòn cuối', '20% có / 80% chỉ tính tới hết máu (đa số game giới hạn theo máu còn lại; nếu có, quái yếu cho XP/kill gấp nhiều lần)', lambda v: 'có' if v else 'không'),
}
ASSUMPTIONS = [
    'Quái: có location ngoài khu quest (bỏ khu Quests/Abyssal Vault/Stonehopper Cave chỉ hiện khi làm quest).',
    'Người chơi: mọi skill combat (và Cooking, cho food) = mốc; Hitpoints tối thiểu level 10 (HP = 10 × level).',
    'Đồ mỗi mốc: item craft được (Smithing/Crafting/Fletching/Runecrafting/Beastcrafting), chỉ yêu cầu level combat ≤ mốc. '
    'Giáp: mỗi slot lấy món không trừ accuracy của style, protection rating cao nhất (hoà → tổng defence bonus). '
    'Vũ khí: mỗi stance lấy món có (max hit TB × (attack bonus stance + 64) / interval) cao nhất; melee 1 tay thêm khiên. '
    'Ranged dùng Bow/Crossbow/2H Crossbow + ammo craft được tốt nhất; Magic dùng Staff/Wand + spell Standard.',
    'Spell: trong các spell Standard đã mở, lấy spell có SpellMaxHit × hệ số nguyên tố (±15% theo nguyên tố quái) cao nhất.',
    'Không prayer, potion, modifier, Mastery Guild, pet, set bonus, special attack và passive của quái/khu vực.',
    'Tỉ lệ trúng (cả người chơi và quái) theo Melvor 1: rating = (level hiệu dụng + 9) × (bonus + 64); '
    'trúng = 0.5·A/E nếu A < E, ngược lại 1 − 0.5·E/A; nhân hệ số prior. Block/Long-Range/Focused +3 level Defence ẩn (data).',
    'Sát thương mỗi đòn: đều trong 1..max hit, × (1 − resistance), làm tròn xuống, trừ armour (prior). '
    'Resistance = min(0.7, Prot/(Power+Prot)) × (1 ± 15% tam giác cho người chơi), Power/Prot = tổng rating của đồ (data).',
    'Hai bên đánh theo đồng hồ riêng từ lúc quái xuất hiện; ăn không tốn thời gian; không hồi máu tự nhiên.',
    'Auto-eat: sau mỗi đòn bị trúng, máu dưới ngưỡng thì ăn food tốt nhất (Cooking ≤ mốc) tới khi ≥ ngưỡng. '
    'Chết/giờ: chuỗi Markov trên máu người chơi (chỉ tính ở P50); chết = hồi đầy, không tính phạt.',
    'Ammo: 1 viên / đòn (không thu hồi). Rune: theo RuneCosts mỗi lần cast. Potion/prayer point: 0 (base rate).',
    'Số đòn trúng cần để giết: Monte Carlo 600 trận/quái (seed cố định); HP/sát thương TB > 100 dùng công thức renewal.',
    'Prayer XP và Slayer XP: data không có nguồn → để trống tới khi có số đo (DEFAULTS trong scripts/combat_rates.py).',
]


# ---------------------------------------------------------------- data helpers
def _stats(eq):
    st = {}
    for s in ((eq or {}).get('Stats') or {}).get('Stats') or []:
        st[strip(s['Stat'])] = st.get(strip(s['Stat']), 0) + s['Value']
    return st


def _rating(eq, key):
    return sum(x['Value'] for x in (((eq or {}).get('Stats') or {}).get(key) or []) if strip(x.get('DamageType')) == 'Normal')


def _level_reqs(reqs):
    """→ {skill: level} hoặc None nếu có yêu cầu khác level combat."""
    out = {}
    for r in reqs or []:
        d = r.get('Data') or {}
        sk = strip((d.get('Component') or {}).get('Entity'))
        if strip(r.get('Type')) != 'Level' or sk not in COMBAT_LEVELS + ('Cooking',):
            return None
        out[sk] = max(out.get(sk, 0), d.get('Level') or 0)
    return out


_SRC = None


def _craftable(item_id):
    global _SRC
    if _SRC is None:
        _SRC = json.load(open(os.path.join(ROOT, 'raw/derived/item-sources.json'), encoding='utf-8'))
    return any(s.split(':')[0] in CRAFT for s in (_SRC.get(NS + item_id) or {}).get('sources', []))


def _equipment():
    out = []
    for it in G.all('Item'):
        cap = it.get('Capabilities') or {}
        eq = cap.get(NS + 'Equipment')
        if not eq or not _craftable(it['Id']):
            continue
        req = _level_reqs(eq.get('Requirements'))
        if req is None:
            continue
        w = cap.get(NS + 'Weapon')
        out.append({'id': it['Id'], 'type': strip(eq['Type']), 'req': req, 'st': _stats(eq),
                    'pow': _rating(eq, 'PowerRatings'), 'prot': _rating(eq, 'ProtectionRatings'),
                    'wtype': strip(w['Type']) if w else None, 'ammo': strip(w.get('RequiredAmmoType')) if w else None,
                    'ammoType': strip(eq.get('AmmoType')), 'slots': [strip(s) for s in eq.get('OccupiesSlots') or []]})
    return out


STANCE = {s['Id']: s for s in G.all('AttackStance')}
STYLE = {s['Id']: s for s in G.all('CombatStyle')}
WTYPE = {w['Id']: [strip(s) for s in w['Stances']] for w in G.all('WeaponType')}


def _hidden_def(stance):
    return sum(b['Value'] for b in (STANCE[stance].get('Bonuses') or {}).get('Component') or []
               if b['Stat']['Name'] == 'FlatCombatLevel' and strip(b['LocalContext'].get('CombatLevel')) == 'Defence')


def _xp_ratio(stance):
    return {strip(e['Component']['Entity']): e['ExperiencePerDamage'] for e in STANCE[stance]['ExperienceGain']}


def _lv(levels, ratios):
    return sum(r['Ratio'] * levels.get(strip(r['Level']), 1) for r in ratios)


def _triangle(pstyle, estyle):
    for t in G.all('CombatTriangleBonus'):
        if strip(t['PlayerStyle']) == pstyle and strip(t['EnemyStyle']) == estyle:
            v = {b['Stat']['Name']: b['Value'] for b in t['Bonuses']['Component']}
            return v.get('MaxHitCombatTriangle', 0), v.get('ResistanceCombatTriangle', 0)
    return 0, 0


def _elemental(pel, eel):
    for t in G.all('ElementalBonus'):
        if strip(t['PlayerElement']) == pel and strip(t['EnemyElement']) == eel:
            return sum(b['Value'] for b in t['Bonuses']['Component'] if b['Stat']['Name'] == 'PercentMaxHit')
    return 0


def hit_chance(acc, eva):
    acc, eva = max(acc, 1), max(eva, 1)
    return 0.5 * acc / eva if acc < eva else 1 - 0.5 * eva / acc


def resistance(power, prot, tri=0.0):
    r = prot / (power + prot) if power + prot > 0 else 0
    return min(max(min(max(r, 0), 0.7) * (1 + tri), 0), 1)


def strength_max_hit(lv, bonus):
    return max(1, math.floor(22 + lv + (lv + 17) * bonus / 64))


def magic_max_hit(lv, spell_max, dmg_bonus):
    return max(1, math.floor(spell_max * (1 + dmg_bonus) * (1 + (lv + 1) / 200)))


def modify_max_hit(base, pct=0.0, tri=0.0):
    return max(1, math.floor(base * (1 + pct) * (1 + tri)))


# ---------------------------------------------------------------- gear per milestone
def _ok(it, L):
    return all(v <= L for v in it['req'].values())


def _foods(L):
    best = None
    for r in G.all('CookingRecipe'):
        req = _level_reqs(r.get('Requirements'))
        if req is None or req.get('Cooking', 1) > L:
            continue
        for p in r.get('Products') or []:
            it = G.get('Item', p['Item'])
            f = ((it or {}).get('Capabilities') or {}).get(NS + 'Food')
            if f and (best is None or f['BaseHealing'] > best[1]):
                best = (it['Id'], f['BaseHealing'])
    return best


def _spells(L):
    return [s for s in G.all('MagicSpell') if strip(s['Book']) == 'StandardSpells'
            and (_level_reqs(s.get('UnlockRequirements')) or {'Magic': 999}).get('Magic', 1) <= L]


def gear(L, EQ):
    """→ {style: {'armour': [items], 'shield': item|None, 'weapons': {stance: (weapon, ammo)}}, 'food': (id, heal)}."""
    avail = [e for e in EQ if _ok(e, L)]
    out = {'food': _foods(L)}
    for style in ('Melee', 'Ranged', 'Magic'):
        acc_stats = {strip(STANCE[s]['AccuracyStat']) for s in STANCES if strip(STANCE[s]['CombatStyle']) == style}
        arm = []
        slots = ARMOUR_SLOTS + (('Offhand',) if style == 'Melee' else ())
        for slot in slots:
            c = [e for e in avail if e['type'] == slot and all(e['st'].get(a, 0) >= 0 for a in acc_stats)]
            if c:
                arm.append(max(c, key=lambda e: (e['prot'], sum(v for k, v in e['st'].items() if 'Defence' in k), e['id'])))
        shield = next((a for a in arm if a['type'] == 'Offhand'), None)
        arm = [a for a in arm if a['type'] != 'Offhand']
        arm_st = {}
        for a in arm:
            for k, v in a['st'].items():
                arm_st[k] = arm_st.get(k, 0) + v
        weapons = {}
        for stance in STANCES:
            if strip(STANCE[stance]['CombatStyle']) != style:
                continue
            acc = strip(STANCE[stance]['AccuracyStat'])
            best = None
            for w in avail:
                if w['type'] != 'Weapon' or stance not in WTYPE.get(w['wtype'], ()):
                    continue
                if style in WEAPON_TYPES and w['wtype'] not in WEAPON_TYPES[style]:
                    continue
                ammo = None
                if w['ammo']:
                    am = [a for a in avail if a['type'] == 'Ammo' and a['ammoType'] == w['ammo']]
                    if not am:
                        continue
                    ammo = max(am, key=lambda a: (a['st'].get('RangedStrengthBonus', 0), a['pow'], a['id']))
                st = dict(arm_st)
                for src in (w, ammo, shield if (style == 'Melee' and 'Offhand' not in w['slots']) else None):
                    for k, v in (src or {}).get('st', {}).items():
                        st[k] = st.get(k, 0) + v
                if style == 'Magic':
                    sp = max((s for s in _spells(L)), key=lambda s: _stats(s).get('SpellMaxHit', 0), default=None)
                    mh = magic_max_hit(L, _stats(sp).get('SpellMaxHit', 0) + st.get('SpellMaxHit', 0),
                                       st.get('MagicDamageBonus', 0)) if sp else 0
                else:
                    mh = strength_max_hit(L, st.get('MeleeStrengthBonus' if style == 'Melee' else 'RangedStrengthBonus', 0))
                score = (mh + 1) / 2 * max(st.get(acc, 0) + 64, 1) / max(w['st'].get('AttackInterval', 2400), 250)
                if best is None or (score, w['id']) > (best[0], best[1]['id']):
                    best = (score, w, ammo)
            if best:
                weapons[stance] = (best[1], best[2])
        out[style] = {'armour': arm, 'shield': shield, 'weapons': weapons}
    return out


# ---------------------------------------------------------------- simulation pieces
def _hits_needed(hp, pmf, rng):
    """Kỳ vọng số đòn trúng để gây ≥ hp sát thương; pmf = mảng xác suất theo sát thương 0..K."""
    vals = np.arange(len(pmf))
    mu = float((vals * pmf).sum())
    if mu <= 0:
        return math.inf, 0.0
    if hp / mu > ASYMPTOTIC:  # renewal: E[N(h)] ≈ h/μ + E[X²]/(2μ²) (bỏ qua đòn 0)
        return hp / mu + float((vals ** 2 * pmf).sum()) / (2 * mu * mu), mu
    m = int(hp / mu * 1.6) + 20
    draws = rng.choice(len(pmf), size=(FIGHTS, m), p=pmf)
    cs = np.cumsum(draws, axis=1)
    reached = cs[:, -1] >= hp
    while not reached.all():  # hiếm: nối thêm đòn
        more = np.cumsum(rng.choice(len(pmf), size=(FIGHTS, m), p=pmf), axis=1) + cs[:, -1:]
        cs = np.concatenate([cs, more], axis=1)
        reached = cs[:, -1] >= hp
    n = np.argmax(cs >= hp, axis=1) + 1
    return float(n.mean()), mu


def _dmg_pmf(max_hit, res, armour):
    """Sát thương mỗi đòn trúng: đều 1..max, × (1−res), floor, − armour, ≥ 0."""
    raw = np.arange(1, max_hit + 1)
    d = np.maximum(np.floor(raw * (1 - res) + 1e-9).astype(int) - int(armour), 0)
    pmf = np.bincount(d, minlength=1).astype(float)
    return pmf / pmf.sum()


def _death_rate(max_hp, q, pmf, thr, heal):
    """Xác suất chết mỗi lượt quái đánh, chuỗi Markov trên máu (rời rạc DEATH_BINS ô)."""
    K = len(pmf) - 1
    t = thr * max_hp
    if K < t or q <= 0:
        return 0.0
    if heal <= 0:
        return 1.0
    w = max_hp / DEATH_BINS
    lv = (np.arange(DEATH_BINS) + 1) * w  # mức máu đại diện của ô
    vals = np.arange(K + 1)
    P = np.zeros((DEATH_BINS, DEATH_BINS))
    die = np.zeros(DEATH_BINS)
    for i, h in enumerate(lv):
        P[i, i] += 1 - q
        after = h - vals
        dead = after <= 0
        die[i] = q * pmf[dead].sum()
        ok = ~dead
        a = after[ok]
        low = a < t
        a[low] = a[low] + np.ceil((t - a[low]) / heal) * heal
        a = np.minimum(a, max_hp)
        j = np.clip(np.ceil(a / w).astype(int) - 1, 0, DEATH_BINS - 1)
        np.add.at(P[i], j, q * pmf[ok])
        P[i, -1] += die[i]  # chết → hồi đầy
    # phân phối dừng
    A = P.T - np.eye(DEATH_BINS)
    A[-1, :] = 1
    b = np.zeros(DEATH_BINS)
    b[-1] = 1
    try:
        pi = np.linalg.solve(A, b)
    except np.linalg.LinAlgError:
        pi = np.full(DEATH_BINS, 1 / DEATH_BINS)
    return float(np.clip(pi, 0, None) @ die)


# ---------------------------------------------------------------- main compute
def _monsters():
    ms = []
    for ref, m in G.monsters.items():
        locs = [l for l in m.get('locations') or [] if not quest_only(G.get(l['type'], l['id']) or {})]
        if not locs:  # không location / chỉ ở khu quest
            continue
        e = G.get('Enemy', ref)
        mh = m['maxHits'][0]
        stance = strip(e['Stances'][0]['Stance'])
        bones = 0.0
        for b in m.get('guaranteedBones') or []:
            it = G.get('Item', b['id'])
            bury = ((it or {}).get('Capabilities') or {}).get(NS + 'Bury')
            if bury:
                bones += (b['min'] + b['max']) / 2 * bury['CurrencyGain']['Quantity']
        loc = locs[0]
        ms.append({'ref': ref, 'id': strip(ref), 'name': m['name'], 'lv': m['combatLevel'], 'hp': m['hitpoints'],
                   'te': m['attackSeconds'], 'max': mh['maxHit'], 'style': strip(STANCE[stance]['CombatStyle']), 'stance': stance,
                   'levels': m['levels'], 'st': _stats({'Stats': e['Stats']}), 'pow': m['powerRating'],
                   'prot': m['protectionRating'], 'armour': m.get('armour') or 0, 'ward': m.get('ward') or 0,
                   'el': strip(e['Element']), 'pp': bones,
                   'loc': loc['name'] + (' (dungeon)' if loc['type'] == 'Dungeon' else ''),
                   'locs': [l['id'] for l in locs]})
    return sorted(ms, key=lambda x: (x['lv'], x['name']))


def _slayer_tasks():
    """area ref → (master, Slayer level mở master, task length)."""
    out = {}
    for sm in G.all('SlayerMaster'):
        lv = (_level_reqs(sm.get('UnlockRequirements')) or {}).get('Slayer', 1)
        for a in sm.get('Areas') or []:
            out.setdefault(a, (sm['DisplayName'], lv, sm['BaseTaskLength']))
    return out


def _bands(v):
    v = [x for x in v if x is not None and not math.isnan(x)]
    return [_pct(v, q / 100) for q in (10, 40, 60, 90)]


def _r(x, d=4):
    return None if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))) else round(x, d)


def compute():
    EQ = _equipment()
    MS = _monsters()
    tasks = _slayer_tasks()
    pri_keys = list(PRIORS)
    med = {k: _prior_median(PRIORS[k]) for k in pri_keys}
    prng = random.Random(MC_SEED)
    samp = [{k: _prior_sample(PRIORS[k], prng) for k in pri_keys} for _ in range(MC_N)]
    S = {k: np.array([med[k]] + [s[k] for s in samp]) for k in pri_keys}  # index 0 = P50 run
    rng = np.random.default_rng(MC_SEED)
    rows, gear_out = [], {}
    cache = {}
    for L in MILESTONES:
        gr = gear(L, EQ)
        food = gr['food']
        hp_lv = max(L, DEFAULTS['hp_start_level'])
        max_hp = 10 * hp_lv
        levels = {s: L for s in COMBAT_LEVELS}
        levels['Hitpoints'] = hp_lv
        gear_out[L] = {'food': food and {'id': food[0], 'heal': food[1]}}
        for style in ('Melee', 'Ranged', 'Magic'):
            g = gr[style]
            gear_out[L][style] = {'armour': [a['id'] for a in g['armour']], 'shield': g['shield'] and g['shield']['id'],
                                  'weapons': {s: [w['id'], a and a['id']] for s, (w, a) in g['weapons'].items()}}
            for stance, (w, ammo) in g['weapons'].items():
                parts = list(g['armour']) + [w] + ([ammo] if ammo else [])
                if style == 'Melee' and g['shield'] and 'Offhand' not in w['slots']:
                    parts.append(g['shield'])
                st, ppow, pprot = {}, 0, 0
                for p in parts:
                    for k, v in p['st'].items():
                        st[k] = st.get(k, 0) + v
                    ppow += p['pow']
                    pprot += p['prot']
                sd = STANCE[stance]
                acc_lv = _lv(levels, STYLE[style]['AccuracyRatingLevels'])
                eva_lv = _lv(levels, STYLE[style]['EvasionLevels']) + _hidden_def(stance)
                p_acc = (acc_lv + 9) * (st.get(strip(sd['AccuracyStat']), 0) + 64)
                tp = max(st.get('AttackInterval', 2400), 250) / 1000
                ratios = _xp_ratio(stance)
                spells = _spells(L) if style == 'Magic' else []
                for m in MS:
                    tri_hit, tri_res = _triangle(style, m['style'])
                    spell, el_pct = None, 0
                    if style == 'Magic':
                        if not spells:
                            continue
                        spell = max(spells, key=lambda s: (_stats(s).get('SpellMaxHit', 0) * (1 + _elemental(strip(s['Element']), m['el'])),
                                                           -sum(c['Quantity'] for c in s['RuneCosts'])))
                        el_pct = _elemental(strip(spell['Element']), m['el'])
                        base = magic_max_hit(L, _stats(spell).get('SpellMaxHit', 0) + st.get('SpellMaxHit', 0),
                                             st.get('MagicDamageBonus', 0))
                    else:
                        base = strength_max_hit(L, st.get('MeleeStrengthBonus' if style == 'Melee' else 'RangedStrengthBonus', 0))
                    p_max = modify_max_hit(base, el_pct, tri_hit)
                    estyle = m['style']
                    e_eva_lv = _lv(m['levels'], STYLE[estyle]['EvasionLevels'])
                    e_eva = (e_eva_lv + 9) * (m['st'].get(strip(sd['EvasionStat']), 0) + 64)
                    p_hit0 = hit_chance(p_acc, e_eva)
                    e_sd = STANCE[m['stance']]
                    e_acc = (_lv(m['levels'], STYLE[estyle]['AccuracyRatingLevels']) + 9) * (m['st'].get(strip(e_sd['AccuracyStat']), 0) + 64)
                    p_eva = (eva_lv + 9) * (st.get(strip(e_sd['EvasionStat']), 0) + 64)
                    e_hit0 = hit_chance(e_acc, p_eva)
                    res_e = resistance(ppow, m['prot'])
                    res_p = resistance(m['pow'], pprot, tri_res)
                    # số đòn trúng cần giết: 2 biến thể armour (có/không) × ward
                    hn = {}
                    for arm in (0.0, 1.0):
                        key = (m['hp'], p_max, round(res_e, 6), int(m['armour'] * arm))
                        if key not in cache:
                            cache[key] = _hits_needed(m['hp'], _dmg_pmf(p_max, res_e, m['armour'] * arm), rng)
                        hn[arm] = cache[key]
                    e_pmf = {arm: _dmg_pmf(m['max'], res_p, st.get('Armour', 0) * arm) for arm in (0.0, 1.0)}
                    e_mu = {arm: float((np.arange(len(p)) * p).sum()) for arm, p in e_pmf.items()}
                    # vector theo prior
                    arm_on = S['armour_flat'] >= 0.5
                    hits = np.where(arm_on, hn[1.0][0], hn[0.0][0]) + np.where(S['ward_blocks'] >= 0.5, m['ward'], 0)
                    mu = np.where(arm_on, hn[1.0][1], hn[0.0][1])
                    ph = np.minimum(1, S['hit_coef'] * p_hit0)
                    eh = np.minimum(1, S['hit_coef'] * e_hit0)
                    with np.errstate(divide='ignore', invalid='ignore'):
                        swings = hits / ph
                        fight = swings * tp
                        cycle = fight + S['respawn_ms'] / 1000
                        dmg_kill = np.where(S['overkill_xp'] >= 0.5, (hits - np.where(S['ward_blocks'] >= 0.5, m['ward'], 0)) * mu, m['hp'])
                        kph = 3600 / cycle
                        taken_h = kph * fight / m['te'] * eh * np.where(arm_on, e_mu[1.0], e_mu[0.0])
                        heal = (food[1] if food else 0) * S['eat_eff']
                        food_h = taken_h / heal if food else np.full_like(taken_h, np.nan)
                    killable = bool(math.isfinite(cycle[0]))
                    xps = {}
                    for sk, ratio in ratios.items():
                        v = np.where(np.isfinite(cycle), ratio * dmg_kill / cycle, 0.0)
                        xps[sk] = [_r(float(v[0]))] + [_r(x) for x in _bands(v[1:].tolist())]
                    # chết/giờ (chỉ P50)
                    d0 = _death_rate(max_hp, float(eh[0]), e_pmf[1.0 if arm_on[0] else 0.0], float(S['eat_threshold'][0]),
                                     float(heal[0]) if food else 0) if math.isfinite(fight[0]) else 0.0
                    attacks_h = float(kph[0] * fight[0] / m['te']) if math.isfinite(fight[0]) else 3600 / m['te']
                    task = next((tasks[a] for a in m['locs'] if a in tasks), None)
                    k0 = float(kph[0]) if math.isfinite(kph[0]) else 0.0
                    shots = float(swings[0] * kph[0]) if math.isfinite(swings[0]) else 0.0
                    rows.append({
                        'lv': L, 'm': m['id'], 'name': m['name'], 'mlv': m['lv'], 'loc': m['loc'],
                        'style': style, 'stance': stance, 'weapon': w['id'], 'ammo': ammo and ammo['id'],
                        'spell': spell and spell['Id'], 'killable': killable,
                        'hit': _r(float(ph[0])), 'ehit': _r(float(eh[0])), 'maxHit': p_max, 'res': _r(res_e),
                        'eMax': int(len(e_pmf[1.0 if arm_on[0] else 0.0]) - 1), 'eRes': _r(res_p),
                        'killS': _r(float(fight[0]), 2), 'kph': _r(k0, 2), 'kphB': [_r(x, 2) for x in _bands((3600 / cycle[1:]).tolist())],
                        'xps': xps,
                        'takenH': _r(float(taken_h[0]), 1), 'foodH': _r(float(food_h[0]), 2),
                        'foodB': [_r(x, 2) for x in _bands(food_h[1:].tolist())],
                        'ammoH': _r(shots, 1) if ammo else None,
                        'runesH': {strip(c['Item']): _r(shots * c['Quantity'], 1) for c in spell['RuneCosts']} if spell else None,
                        'deathsH': _r(d0 * attacks_h, 4),
                        'ppKill': m['pp'], 'ppH': _r(m['pp'] * k0, 1),
                        'task': task and {'master': task[0], 'slayerLv': task[1], 'len': task[2],
                                          'hTask': _r(task[2] / k0, 3) if k0 else None},
                    })
    return {'milestones': MILESTONES, 'defaults': DEFAULTS, 'priors': PRIORS,
            'priorTable': [{'n': PRIOR_DESC[k][0], 'dist': PRIOR_DESC[k][1], 'mean': PRIOR_DESC[k][2](med[k])} for k in pri_keys],
            'assumptions': ASSUMPTIONS, 'gear': gear_out, 'rows': rows}


def best_stance(rows, skill=None):
    """Mỗi (mốc, quái, style) giữ 1 dòng: stance có XP/s P50 của `skill` cao nhất (skill=None → Giết/giờ P50).
    Hoà → ít chết/giờ hơn, rồi tên stance."""
    best = {}
    for r in rows:
        if skill and skill not in r['xps']:
            continue
        v = (r['xps'][skill][0] if skill else r['kph']) or 0
        k = (r['lv'], r['m'], r['style'])
        key = (v, -(r['deathsH'] or 0), r['stance'])
        if k not in best or key > best[k][0]:
            best[k] = (key, r)
    return [b[1] for b in best.values()]


def _key():
    h = hashlib.sha1()
    h.update(open(os.path.abspath(__file__), 'rb').read())
    h.update(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'xp_rates.py'), 'rb').read())
    h.update(str(G.build).encode())
    h.update(str(os.path.getsize(os.path.join(ROOT, 'raw/game-data.json'))).encode())
    return h.hexdigest()


_CACHE = None


def load():
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    k = _key()
    if os.path.exists(OUT):
        try:
            d = json.load(open(OUT, encoding='utf-8'))
            if d.get('key') == k:
                _CACHE = d
                return d
        except ValueError:
            pass
    d = {'key': k, **compute()}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    _CACHE = json.load(open(OUT, encoding='utf-8'))  # key số nguyên → chuỗi, giống lúc đọc cache
    return _CACHE


if __name__ == '__main__':
    import time
    t = time.time()
    if os.path.exists(OUT) and '--force' in sys.argv:
        os.remove(OUT)
    d = load()
    print(f'{len(d["rows"])} dòng, {time.time() - t:.1f}s')
