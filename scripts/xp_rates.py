"""XP/giây theo action cho skill non-combat.

- 12 skill có `rankings` của wiki (G.guides): dùng nguyên.
- Thieving, Farming, Ranching, Hunting, Agility: ước tính từ raw data (wiki để trống); giả định ở ASSUME.

API: rates(skill, scenario='mid') → {'source', 'passive', 'rankings', 'progression', 'perLevel', 'stages',
'assumptions', 'scenarios'} hoặc None (combat). Bảng chính dùng kịch bản 'mid'; 'stages' có cả low/mid/high.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, NS, MAX_LEVEL, strip, xp_for_level

ESTIMATED = ('Thieving', 'Farming', 'Ranching', 'Hunting', 'Agility')
PASSIVE = ('Farming', 'Ranching')

# Hằng số không có trong data → 3 kịch bản; chỉnh ở đây khi đo được trong game.
# XP Farming/Ranching luôn tính mỗi lần thu hoạch / mỗi chu kỳ (không × số sản phẩm: data cho thấy XP không tỉ lệ
# số lượng, vd Pumpkin 12 quả 794 XP vs Cabbage 50 cây 964 XP; nếu nhân thì Ashen Tree = 7.1 triệu XP/lần).
SCENARIOS = {  # chỉ Farming/Ranching dùng low/high; 'mid' cũng là giá trị nền cho các skill khác
    'low': {'checkin_h': 12, 'ranching_child_xp': False},
    'mid': {'thieving_stun_ms': 3000, 'hunting_retrack': 0.7, 'hunting_survey': 0.3,
            'checkin_h': 4, 'ranching_child_xp': True},
    'high': {'checkin_h': 0, 'ranching_child_xp': True},
}
SCEN_LABEL = {'low': 'Bi quan', 'mid': 'Giữa', 'high': 'Lạc quan'}
# Thieving/Hunting: mỗi giả định là 1 phân phối. Con số chính = P50: chạy mô hình với trung vị từng giả định
# (giả định rời rạc như Hunting thì trung bình trộn 2 luật game thành con số không xảy ra thật → dùng trung vị).
# P40–P60, P10–P90 lấy từ Monte Carlo.
PRIORS = {
    'Thieving': {'thieving_stun_ms': ('tri', 1500, 3000, 5000)},
    'Hunting': {'hunting_retrack': ('bern', 0.7), 'hunting_survey': ('bern', 0.3)},
}
PRIOR_DESC = {
    'thieving_stun_ms': ('Stun khi trộm hụt', 'tam giác 1.5s – 3s – 5s (Melvor 1: 3s)', lambda v: f'{v / 1000:.2f}s'),
    'hunting_retrack': ('Bẫy hụt phải lần dấu lại', '70% có / 30% chỉ đặt lại bẫy (game có modifier TrappingReattemptChance)',
                        lambda v: 'có' if v else 'không'),
    'hunting_survey': ('Survey trước mỗi lượt lần dấu', '30% có / 70% không', lambda v: 'có' if v else 'không'),
}
MC_N, MC_SEED = 300, 27079290
STEALTH_STEPS = (0, 50, 100, 200)
STAGES = ((1, 30), (30, 60), (60, 80), (80, 99))  # [từ, đến) theo level
ASSUME = dict(SCENARIOS['mid'], thieving_stealth_bonus=0)


def _prior_median(d):
    if d[0] == 'bern':
        return float(d[1] >= 0.5)
    _, a, c, b = d
    if (c - a) / (b - a) >= 0.5:
        return a + ((b - a) * (c - a) / 2) ** 0.5
    return b - ((b - a) * (b - c) / 2) ** 0.5


def _prior_sample(d, rng):
    return rng.triangular(d[1], d[3], d[2]) if d[0] == 'tri' else float(rng.random() < d[1])
FARM_CATS = ('Allotments', 'Herbs', 'Trees', 'Orchard', 'Flowers')


# ---------------------------------------------------------------- requirement helpers
def own_level(skill, *req_lists):
    lv = 1
    for reqs in req_lists:
        for r in reqs or []:
            d = r.get('Data') or {}
            if strip(r.get('Type', '')) == 'Level' and (d.get('Component') or {}).get('Entity') == NS + skill:
                lv = max(lv, d.get('Level') or 1)
    return lv


def other_reqs(skill, *req_lists):
    rest = [r for reqs in req_lists for r in reqs or []
            if not (strip(r.get('Type', '')) == 'Level'
                    and ((r.get('Data') or {}).get('Component') or {}).get('Entity') == NS + skill)]
    try:
        return G.fmt_reqs(rest) if rest else ''
    except Exception:  # noqa
        return '?'


def quest_only(loc):
    """Khu vực chỉ hiện khi đang làm bước quest (hoặc khu Quest) → không dùng để train."""
    return 'Quest' in (loc.get('Id') or '') or any(strip(r.get('Type', '')) == 'QuestStepActive'
                                                    for r in loc.get('DisplayRequirements') or [])


def row(name, level, xp, seconds, xps, req='', success=None, note='', **extra):
    return {'name': name, 'level': level, 'xp': xp, 'seconds': seconds, 'xpPerSecond': xps,
            'successChance': success, 'req': req, 'note': note, **extra}


# ---------------------------------------------------------------- wiki skills
def wiki(skill):
    out = []
    for r in G.guides[skill].get('rankings') or []:
        out.append(row(r['name'], r.get('level') or 1, r.get('xp'), r.get('seconds'), r.get('xpPerSecond') or 0,
                       other_reqs(skill, r.get('requirements')), r.get('successChance')))
    return out


# ---------------------------------------------------------------- Thieving
def thieving_xps(r, lv):
    """XP/s ở level lv: mỗi stage cần 1 lần thành công; lần hụt tốn thêm stun."""
    p = min(1.0, (100 + lv + ASSUME['thieving_stealth_bonus']) / (100 + r['_perc']))
    per_try = r['_int'] + (1 - p) * ASSUME['thieving_stun_ms'] / 1000
    secs = r['_stages'] * per_try / p
    return r['xp'] / secs, secs, p


def thieving():
    out = []
    for o in G.all('ThievingRecipe'):
        loc = G.get('ThievingLocation', o.get('Category')) or {}
        if quest_only(loc):
            continue
        r = {'_perc': o.get('Perception') or 0, '_int': (o.get('BaseInterval') or 0) / 1000,
             '_stages': o.get('Stages') or 1, 'xp': o.get('BaseExperience') or 0}
        lv = own_level('Thieving', o.get('Requirements'), loc.get('Requirements'))
        xps, secs, p = thieving_xps(r, lv)
        xps99, _, p99 = thieving_xps(r, MAX_LEVEL)
        out.append({**row(G.name(o['DisplayName']), lv, r['xp'], secs, xps,
                          other_reqs('Thieving', o.get('Requirements'), loc.get('Requirements'), o.get('AccessRequirements')),
                          p, f'{G.name(loc.get("DisplayName"))} · {G.name(o.get("RecipeType"))}'
                             + (f' · {r["_stages"]} stage' if r['_stages'] > 1 else '')),
                    'xpPerSecond99': xps99, 'success99': p99, '_r': r})
    return out


# ---------------------------------------------------------------- Hunting
def hunting():
    out = []
    for a in G.all('HuntingAnimal'):
        loc = G.get('HuntingLocation', a.get('Location')) or {}
        if quest_only(loc):
            continue
        steps = ((a.get('BaseMinTrackingSteps') or 0) + (a.get('BaseMaxTrackingSteps') or 0)) / 2
        track = ((a.get('BaseMinTrackInterval') or 0) + (a.get('BaseMaxTrackInterval') or 0)) / 2000
        trap = ((a.get('BaseMinTrapInterval') or 0) + (a.get('BaseMaxTrapInterval') or 0)) / 2000
        pt, pr = a.get('BaseTrackSuccessChance') or 1, a.get('BaseTrapSuccessChance') or 1
        t_track = steps * track / pt
        # số lượt lần dấu mỗi lần bắt: bẫy hụt (1-pr) thì lần dấu lại với xác suất hunting_retrack
        runs = 1 + ASSUME['hunting_retrack'] * (1 - pr) / pr
        survey_s = (loc.get('BaseSurveyInterval') or 0) / 1000 * ASSUME['hunting_survey']  # xác suất phải survey
        survey_xp = (loc.get('BaseSurveyingExperience') or 0) * ASSUME['hunting_survey']
        secs = runs * (t_track + survey_s) + trap / pr
        xp = (a.get('BaseExperience') or 0) + runs * survey_xp
        out.append(row(G.name(a['DisplayName']), own_level('Hunting', a.get('Requirements'), loc.get('Requirements')),
                       xp, secs, xp / secs if secs else 0,
                       other_reqs('Hunting', a.get('Requirements'), loc.get('Requirements')), pt * pr,
                       f'{G.name(loc.get("DisplayName"))} · track {steps:g} bước × {track:g}s @ {pt:.0%}, trap {trap:g}s @ {pr:.0%}'))
    return out


# ---------------------------------------------------------------- Agility
def agility():
    out = []
    for c in G.all('AgilityCourse'):
        if c.get('EntryCost'):  # Arena: tốn vé, rủi ro
            continue
        loc = G.get('AgilityLocation', c.get('Location')) or {}
        if quest_only(loc):
            continue
        lv = own_level('Agility', c.get('Requirements'), loc.get('Requirements'))
        req = other_reqs('Agility', c.get('Requirements'), loc.get('Requirements'))
        for pref in c.get('Paths') or []:
            p = G.get('AgilityCoursePath', pref) or {}
            obs = [G.get('AgilityObstacle', x) or {} for x in p.get('Obstacles') or []]
            secs = sum((o.get('BaseInterval') or 0) for o in obs) / 1000
            xp = p.get('BaseExperience') or 0
            if not secs:
                continue
            diff = max((o.get('Difficulty') or 0) for o in obs)
            traps = sum(1 for o in obs if o.get('IsTrap'))
            out.append(row(f'{G.name(c["DisplayName"])} – {G.name(p.get("DisplayName"))}', lv, xp, secs, xp / secs, req, None,
                           f'{len(obs)} obstacle, độ khó max {diff}' + (f', {traps} trap' if traps else ''),
                           techXP=p.get('BaseTechniqueExperience') or 0))
    return out


# ---------------------------------------------------------------- Farming (passive, theo plot)
def _farm_data():
    cats, plots = {}, {}
    for c in G.all('FarmingCategory'):
        if c['Id'] in FARM_CATS:
            cats[NS + c['Id']] = own_level('Farming', c.get('Requirements'))
    for p in G.all('FarmingPlot'):
        if p.get('Category') in cats:
            plots.setdefault(p['Category'], []).append(own_level('Farming', p.get('Requirements')))
    return cats, plots


def farming():
    cats, _ = _farm_data()
    out = []
    for o in G.all('FarmingRecipe'):
        if o.get('Category') not in cats:
            continue
        qty = (o.get('Product') or {}).get('Quantity') or 1
        xp = o.get('BaseExperience') or 0
        secs = (o.get('BaseInterval') or 0) / 1000
        if not secs:
            continue
        n_reg = o.get('Regrows') or 0  # regrow: thêm n lần thu hoạch, mỗi lần RegrowInterval → chia đều
        xp *= 1 + n_reg
        secs += n_reg * (o.get('RegrowInterval') or 0) / 1000
        secs += (1 + n_reg) * ASSUME['checkin_h'] / 2 * 3600  # chờ người chơi vào thu hoạch: TB nửa chu kỳ vào game
        note = f'{G.name(o["Category"], hint="FarmingCategory")} · {qty} sản phẩm' + (f' · regrow {o["Regrows"]}×' if o.get('Regrows') else '')
        out.append(row(G.name(o['DisplayName']), max(own_level('Farming', o.get('Requirements')), cats[o['Category']]),
                       xp, secs, xp / secs, other_reqs('Farming', o.get('Requirements')), None, note, cat=o['Category']))
    return out


def farming_at(rank, lv):
    """Mỗi category: crop tốt nhất × số plot mở ở lv → (tên, XP/s tổng, số plot)."""
    cats, plots = _farm_data()
    parts, tot, n = [], 0.0, 0
    for c, clv in cats.items():
        if clv > lv:
            continue
        k = sum(1 for x in plots.get(c, []) if x <= lv)
        best = max((r for r in rank if r['cat'] == c and r['level'] <= lv), key=lambda r: r['xpPerSecond'], default=None)
        if best and k:
            parts.append(f'{best["name"]} ×{k}')
            tot += best['xpPerSecond'] * k
            n += k
    return ' + '.join(parts), tot, n


# ---------------------------------------------------------------- Ranching (passive, theo con)
def _xp_bonus(variant):
    v = G.get('RanchingAnimalVariant', variant) or {}
    return sum(b.get('Value') or 0 for b in v.get('SelfBonuses') or []
               if (b.get('Stat') or {}).get('Name') == 'PercentXPGained')


def ranching():
    out = []
    for a in G.all('RanchingAnimal'):
        xp = a.get('BaseExperience') or 0
        life, child = a.get('LifespanInterval') or 1, a.get('BaseVariantInterval') or 0
        prod = (a.get('ProductInterval') or 1) / 1000
        tot_w = sum(v.get('Weight', 0) for v in a.get('Variants') or []) or 1
        adult = sum(v.get('Weight', 0) * _xp_bonus(v['Variant']) for v in a.get('Variants') or []) / tot_w
        f = child / life
        child_mult = (1 + _xp_bonus(a.get('BaseVariant'))) if ASSUME['ranching_child_xp'] else 0
        mult = f * child_mult + (1 - f) * (1 + adult)
        mult *= life / (life + ASSUME['checkin_h'] / 2 * 3.6e6)  # chết → chờ người chơi mua con mới
        out.append(row(G.name(a['DisplayName']), own_level('Ranching', a.get('Requirements')), xp, prod, xp * mult / prod,
                       other_reqs('Ranching', a.get('Requirements')), None,
                       f'giai đoạn con {f:.0%} đời (XP ×{child_mult:g}), sống {life / 8.64e7:g} ngày', ref=NS + a['Id']))
    return out


def ranching_capacity(animal_ref, lv):
    lands = sum(1 for l in G.all('RanchingLand') if own_level('Ranching', l.get('Requirements')) <= lv)
    cap = max((e.get('AnimalLimit') or 0 for e in G.all('RanchingEnclosure')
               if animal_ref in (e.get('Animals') or []) and own_level('Ranching', e.get('Requirements')) <= lv), default=0)
    return lands * cap, lands, cap


# ---------------------------------------------------------------- progression
def _segments(best_at):
    """best_at(lv) → (key, name, xps, req, extra) ; gộp các level liền nhau cùng key. → (segs, xps theo level 1..99)"""
    segs, per = [], []
    for lv in range(1, MAX_LEVEL + 1):
        b = best_at(lv)
        per.append(b[2] if b else 0)
        if not b:
            continue
        key, name, xps, req, extra = b
        if segs and segs[-1]['key'] == key:
            segs[-1].update(to=lv, x1=xps)
        else:
            segs.append({'key': key, 'from': lv, 'to': lv, 'name': name, 'x0': xps, 'x1': xps, 'req': req, 'extra': extra})
    for s in segs:
        s.pop('key')
    return segs, per


def stage_avg(per, a, b):
    """XP/s trung bình khi lên từ level a → b = tổng XP / tổng thời gian (None nếu có level không có action)."""
    t = 0.0
    for lv in range(a, b):
        if per[lv - 1] <= 0:
            return None
        t += (xp_for_level(lv + 1) - xp_for_level(lv)) / per[lv - 1]
    return (xp_for_level(b) - xp_for_level(a)) / t


def progression(skill, rank):
    if skill == 'Thieving':
        def best(lv):
            c = [(thieving_xps(r['_r'], lv)[0], r) for r in rank if r['level'] <= lv]
            x, r = max(c, key=lambda t: t[0])
            return r['name'], r['name'], x, r['req'], ''
    elif skill == 'Farming':
        def best(lv):
            name, x, n = farming_at(rank, lv)
            return (name, name, x, '', f'{n} plot') if n else None
    elif skill == 'Ranching':
        def best(lv):
            c = []
            for r in rank:
                if r['level'] <= lv:
                    n, lands, cap = ranching_capacity(r['ref'], lv)
                    if n:
                        c.append((r['xpPerSecond'] * n, r, n, lands, cap))
            if not c:
                return None
            x, r, n, lands, cap = max(c, key=lambda t: t[0])
            return (r['name'], n), r['name'], x, r['req'], f'{n} con ({lands} land × {cap})'
    else:
        def best(lv):
            c = [r for r in rank if r['level'] <= lv]
            if not c:
                return None
            r = max(c, key=lambda r: r['xpPerSecond'])
            return r['name'], r['name'], r['xpPerSecond'], r['req'], ''
    return _segments(best)


# ---------------------------------------------------------------- API
def _fmt_h(h):
    return 'thu hoạch / mua lại ngay' if not h else f'vào game mỗi {h:g}h (chờ TB {h / 2:g}h)'


SCEN_ROWS = {  # (giả định, hàm mô tả giá trị theo kịch bản)
    'Farming': [('Tần suất vào game', lambda a: _fmt_h(a['checkin_h']))],
    'Ranching': [('Tần suất vào game (mua lại con khi chết)', lambda a: _fmt_h(a['checkin_h'])),
                 ('XP giai đoạn con', lambda a: '−50% (theo data)' if a['ranching_child_xp'] else '0')],
}

ASSUMPTIONS = {
    'Thieving': ['Tỉ lệ thành công = min(1, (100 + level) / (100 + Perception)) (công thức trong guide của data); không tính stealth từ đồ/modifier.',
                 'Trộm hụt bị stun (data không ghi; Melvor 1 là 3s); bỏ qua máu mất/ăn.',
                 'Base rate không tính stealth từ đồ (+15–40/món), sushi (+10–100), potion (+20–125), Mastery Guild (+60), Astrology (+40): vì vậy mục tiêu perception thấp (Thug) thắng rất lâu. Xem bảng "Nếu có thêm stealth".',
                 'Heist: mỗi stage cần 1 lần thành công, hụt thì thử lại stage đó; XP cộng khi xong heist.',
                 'XP/s ở bảng xếp hạng tính tại level mở; cột "XP/s @99" tính ở level 99. Lộ trình tính lại theo từng level.',
                 'Bỏ mục tiêu/khu vực chỉ hiện khi đang làm quest (Quests, Ivory Athenaeum).'],
    'Hunting': ['Một lần bắt = lần dấu (số bước trung bình × interval trung bình / tỉ lệ thành công) + đặt bẫy (interval trung bình / tỉ lệ bẫy).',
                'Bẫy hụt có thể phải lần dấu lại (game có modifier TrappingReattemptChance = cơ hội được đặt lại bẫy, nên mặc định nhiều khả năng là phải lần dấu lại); có thể phải survey trước mỗi lượt lần dấu (+thời gian, +XP survey).',
                'Không tính insight, journal, trapless, mồi; bỏ khu vực chỉ có trong quest.'],
    'Agility': ['XP mỗi lượt = XP của path; thời gian = tổng interval obstacle. Giả định chạy sạch (technique đủ độ khó, không hụt, không dính trap) → cận trên.',
                'Bỏ Arena (tốn vé vào) và course chỉ có trong quest (Sunken Tower, Abyssal Vault). Không tính technique XP, Agility Mark, phần thưởng hoàn thành.'],
    'Farming': ['Skill chạy nền: plot lớn song song. Bảng xếp hạng là XP/s của 1 plot; lộ trình cộng mọi plot mở theo level (bỏ qua giá mua plot).',
                'XP = XP của cây cho mỗi lần thu hoạch 1 plot, không nhân số sản phẩm (trong data XP không tỉ lệ số lượng: Pumpkin 12 quả 794 XP, Cabbage 50 cây 964 XP; nếu nhân thì 1 lần Ashen Tree = 7.1 triệu XP).',
                'Mỗi vòng cộng thời gian chờ người chơi vào thu hoạch/trồng lại = nửa khoảng cách giữa 2 lần vào game.',
                'Orchard regrow: cộng 15 lần thu hoạch thêm (mỗi lần 8h, mỗi lần cũng chờ) rồi chia đều cả vòng đời cây.',
                'Không tính bệnh, sâu, tưới, compost. Bỏ Compost Bins, Mill Farm (cần shop), Distillery.'],
    'Ranching': ['Skill chạy nền. Bảng xếp hạng là XP/s của 1 con: XP mỗi chu kỳ sản phẩm (1h), trung bình cả đời gồm giai đoạn con và bonus XP của variant theo tỉ lệ.',
                 'Không nhân số sản phẩm (XP không tỉ lệ số lượng: Bee 3 sản phẩm 6 XP, Golem 6 sản phẩm 178 XP).',
                 'Con chết → chờ người chơi mua con mới (nửa khoảng cách giữa 2 lần vào game).',
                 'Lộ trình: số con = số land mở × sức chứa chuồng lớn nhất mở ở level đó (giả định 1 land = 1 chuồng); bỏ qua giá mua, thức ăn, độ hài lòng.'],
}


def _compute(skill):
    if skill in ESTIMATED:
        rank = {'Thieving': thieving, 'Hunting': hunting, 'Agility': agility, 'Farming': farming, 'Ranching': ranching}[skill]()
    elif (G.guides.get(skill) or {}).get('rankings'):
        rank = wiki(skill)
    else:
        return None
    rank.sort(key=lambda r: -r['xpPerSecond'])
    prog, per = progression(skill, rank)
    for r in rank:
        r.pop('_r', None)
    return rank, prog, per


def _run(skill, params):
    global ASSUME
    old, ASSUME = ASSUME, {**SCENARIOS['mid'], 'thieving_stealth_bonus': 0, **params}
    try:
        return _compute(skill)
    finally:
        ASSUME = old


def _main_seg(prog, a, b):
    """Action dùng nhiều level nhất trong [a, b)."""
    best = max(prog, key=lambda g: max(0, min(g['to'] + 1, b) - max(g['from'], a)), default=None)
    return best['name'] if best else ''


def _pct(vals, q):
    v = sorted(x for x in vals if x is not None)
    return v[min(len(v) - 1, int(q * len(v)))] if v else None


def rates(skill):
    """Bảng chính: Thieving/Hunting = tham số trung bình; Farming/Ranching = kịch bản 'mid'; còn lại = wiki."""
    if skill in PRIORS:
        pri = PRIORS[skill]
        med = {k: _prior_median(d) for k, d in pri.items()}
        main = _run(skill, med)
        if main is None:
            return None
        rng = random.Random(MC_SEED)
        samples = [_run(skill, {k: _prior_sample(d, rng) for k, d in pri.items()})[2] for _ in range(MC_N)]
        stages = []
        for a, b in STAGES:
            vals = [stage_avg(per, a, b) for per in samples]
            stages.append({'from': a, 'to': b, 'mean': stage_avg(main[2], a, b),
                           **{f'p{q}': _pct(vals, q / 100) for q in (10, 40, 60, 90)}})
        scen = [{'n': PRIOR_DESC[k][0], 'dist': PRIOR_DESC[k][1], 'mean': PRIOR_DESC[k][2](med[k])} for k in pri]
        mode = 'prior'
        extra = {}
        if skill == 'Thieving':
            extra['stealth'] = []
            runs = {b: _run(skill, {**med, 'thieving_stealth_bonus': b}) for b in STEALTH_STEPS}
            for a, b in STAGES:
                extra['stealth'].append({'from': a, 'to': b, **{str(k): [stage_avg(r[2], a, b), _main_seg(r[1], a, b)]
                                                                  for k, r in runs.items()}})
    else:
        runs = {sc: _run(skill, SCENARIOS[sc]) for sc in (('low', 'mid', 'high') if skill in SCEN_ROWS else ('mid',))}
        if runs['mid'] is None:
            return None
        main = runs['mid']
        stages = [{'from': a, 'to': b, **{sc: stage_avg(r[2], a, b) for sc, r in runs.items()}} for a, b in STAGES]
        scen = [{'n': n, **{sc: f(SCENARIOS[sc]) for sc in SCENARIOS}} for n, f in SCEN_ROWS.get(skill, [])]
        mode, extra = ('scenario' if skill in SCEN_ROWS else 'single'), {}
    rank, prog, per = main
    return {'source': 'estimate' if skill in ESTIMATED else 'wiki', 'passive': skill in PASSIVE, 'mode': mode,
            'rankings': rank, 'progression': prog, 'perLevel': per, 'stages': stages, 'scenarios': scen,
            'assumptions': ASSUMPTIONS.get(skill, []), **extra}


if __name__ == '__main__':
    import json
    from lib import SKILL_GROUPS
    res = {s: rates(s) for g in ('Gathering', 'Artisan') for s in SKILL_GROUPS[g]}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'raw/derived/xp-rates.json')
    json.dump({'scenarios': SCENARIOS, 'skills': res}, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for s, r in res.items():
        print(s, r and r['source'], r and len(r['rankings']), r and len(r['progression']))
