#!/usr/bin/env python3
"""Sinh docs/skills/README.md + docs/skills/<skill>.md (25 skill) từ raw/game-data.json."""
import sys, os, re, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import (G, SKILL_GROUPS, ALL_SKILLS, MAX_LEVEL, fmt_ms, fnum, pct, humanize, slug,
                 md_table, header, write_md, strip, NS)
from xp_rates import rates, MC_N, STEALTH_STEPS

WARN = collections.Counter()
BBCODE = re.compile(r'\[/?(?:color(?:=[^\]]*)?|b|i|u)\]')


def safe(fn, *a, default='?'):
    try:
        return fn(*a)
    except Exception as e:  # noqa
        WARN[f'{getattr(fn, "__name__", "fn")}: {type(e).__name__}'] += 1
        return default


# ---------------------------------------------------------------- helpers
def nm(x, plural=False):
    return G.name(x, plural) if x else ''


def ordered(skill, key):
    lst = (G.config.get(NS + skill) or {}).get(key) or []
    items = [(e.get('Priority', 0) if isinstance(e, dict) else 0, i, e['Id'] if isinstance(e, dict) else e)
             for i, e in enumerate(lst)]
    items.sort(key=lambda t: (t[0], t[1]))
    return [t[2] for t in items]


def objs_of(skill, key, typ):
    return [o for o in (G.get(typ, r) for r in ordered(skill, key)) if o]


def split_reqs(reqs, skill):
    """→ (level của chính skill | None, chuỗi các yêu cầu khác)."""
    lv, rest = None, []
    for r in reqs or []:
        d = r.get('Data') or {}
        if strip(r.get('Type', '')) == 'Level' and (d.get('Component') or {}).get('Entity') == NS + skill:
            lv = max(lv or 0, d.get('Level') or 0)
        else:
            rest.append(r)
    return lv, safe(G.fmt_reqs, rest, default='') if rest else ''


def reqs(rs):
    return safe(G.fmt_reqs, rs, default='') if rs else ''


def qlist(lst):
    return ', '.join(safe(G.fmt_qty_list, lst, default=['?'])) if lst else ''


def one(p):
    return qlist([p]) if p else ''


def cost(c):
    return safe(G.fmt_cost, c, default='') if c else ''


def weighted(lst, total=None):
    """Bảng drop có Weight → 'Name ×a–b (xx%)'."""
    lst = lst or []
    tot = total or sum(e.get('Weight', 0) for e in lst) or 1
    out = []
    for e in lst:
        lo, hi = e.get('MinQuantity'), e.get('MaxQuantity')
        q = e.get('Quantity')
        if q is None and lo is not None:
            q = f'{fnum(lo)}–{fnum(hi)}' if hi not in (None, lo) else fnum(lo)
        else:
            q = fnum(q) if q is not None else '1'
        what = nm(e.get('Item') or e.get('Currency'))
        out.append(f'{what} ×{q} ({pct(e.get("Weight", 0) / tot, 2)})')
    return ', '.join(out)


def bon(b):
    if not b:
        return ''
    return safe(G.fmt_bonus_str, b, default='?')


def sec(title, body):
    return f'\n## {title}\n\n{body}\n'


def sub(title, body, lvl=3):
    return f'{"#" * lvl} {title}\n\n{body}\n'


def lvl_key(r):
    return r.get('_lv') if r.get('_lv') is not None else 999


def cat_groups(skill, recs, cat_types, cat_key='Category'):
    """Nhóm record theo category (thứ tự Priority trong EntityConfig.Categories)."""
    groups = collections.OrderedDict((NS + c if ':' not in c else c, []) for c in ordered(skill, 'Categories'))
    for r in recs:
        groups.setdefault(r.get(cat_key), []).append(r)
    out = []
    for ref, rows in groups.items():
        if not rows:
            continue
        co = None
        for t in cat_types:
            co = G.get(t, ref) or co
        out.append((ref, co, sorted(rows, key=lvl_key)))
    return out


def cat_title(ref, co):
    t = nm(co) if co else humanize(ref)
    if co and co.get('Requirements'):
        t += f' _(yêu cầu: {reqs(co["Requirements"])})_'
    return t


# ---------------------------------------------------------------- recipe renderers
ARTISAN = {'Smithing', 'Crafting', 'Fletching', 'Runecrafting', 'Beastcrafting'}


def prep(skill, typ):
    recs = []
    for o in objs_of(skill, 'Recipes', typ):
        r = dict(o)
        r['_lv'], r['_other'] = split_reqs(o.get('Requirements'), skill)
        recs.append(r)
    return recs


def r_woodcutting(skill):
    recs = prep(skill, 'WoodcuttingRecipe')
    out = []
    for ref, co, rows in cat_groups(skill, recs, ['WoodcuttingRecipeCategory']):
        cols = [('Lv', '_lv'), ('Cây', lambda r: nm(r)), ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Interval', lambda r: fmt_ms(r.get('BaseInterval'))), ('HP', 'BaseMaxHealth'),
                ('Sản phẩm', lambda r: one(r.get('Product'))),
                ('Drop mỗi hit', lambda r: qlist(r.get('RandomProductsPerHit'))),
                ('Drop mỗi lần chặt', lambda r: qlist(r.get('RandomProductsPerCut'))),
                ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    return '\n'.join(out), len(recs)


def r_mining(skill):
    recs = prep(skill, 'MiningRecipe')
    out = []
    for ref, co, rows in cat_groups(skill, recs, ['MiningRecipeCategory']):
        cols = [('Lv', '_lv'), ('Mỏ', lambda r: nm(r)), ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Interval', lambda r: fmt_ms(r.get('BaseInterval'))),
                ('Tỉ lệ ra sản phẩm', lambda r: pct(r.get('BaseProductChance'), 1)),
                ('Sản phẩm', lambda r: one(r.get('Product'))),
                ('Drop mỗi hit', lambda r: qlist(r.get('RandomProductsPerHit'))),
                ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    cfg = G.config[NS + skill]
    extra = []
    for key, lab in (('StoneItems', 'Stone item'), ('EssenceItems', 'Essence item')):
        if cfg.get(key):
            extra.append(f'- {lab}: ' + ', '.join(nm(i['Id'] if isinstance(i, dict) else i) for i in cfg[key]))
    return '\n'.join(out) + ('\n' + '\n'.join(extra) + '\n' if extra else ''), len(recs)


def r_fishing(skill):
    recs = prep(skill, 'FishingRecipe')
    byloc = collections.defaultdict(list)
    for r in recs:
        byloc[r.get('Location')].append(r)
    out = []
    for lref in ordered(skill, 'Locations'):
        ref = NS + lref if ':' not in lref else lref
        rows = sorted(byloc.get(ref, []), key=lvl_key)
        lo = G.get('FishingLocation', ref)
        if not rows or not lo:
            continue
        info = []
        if lo.get('Requirements'):
            info.append('yêu cầu: ' + reqs(lo['Requirements']))
        if lo.get('PriorityRequirements'):
            info.append('ưu tiên khi: ' + reqs(lo['PriorityRequirements']))
        cols = [('Lv', '_lv'), ('Điểm câu', lambda r: nm(r)), ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Interval', lambda r: f'{fmt_ms(r.get("BaseMinInterval"))}–{fmt_ms(r.get("BaseMaxInterval"))}'),
                ('Tỉ lệ ra cá', lambda r: pct(r.get('FishChance'), 1)),
                ('Cá (tỉ lệ trong số cá)', lambda r: weighted(r.get('RandomProducts'))),
                ('Special', lambda r: qlist(r.get('SpecialProducts'))),
                ('Junk', lambda r: nm(r.get('JunkItem'))), ('Yêu cầu khác', '_other')]
        out.append(sub(nm(lo) + (f' _({"; ".join(info)})_' if info else ''), md_table(rows, cols)))
    return '\n'.join(out), len(recs)


def r_firemaking(skill):
    recs = prep(skill, 'FiremakingRecipe')
    out = []
    for ref, co, rows in cat_groups(skill, recs, ['RecipeCategory']):
        cols = [('Lv', '_lv'), ('Log', lambda r: nm(r)), ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Interval', lambda r: fmt_ms(r.get('BaseInterval'))),
                ('Nguyên liệu', lambda r: cost(r.get('Ingredients'))),
                ('Sản phẩm phụ', lambda r: qlist(r.get('Products'))),
                ('Currency', lambda r: one(r.get('CurrencyReward'))), ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    bf = objs_of(skill, 'Bonfires', 'FiremakingBonfire')
    if bf:
        cols = [('Bonfire', lambda o: nm(o)), ('Thời lượng tối đa (raw)', lambda o: fnum(o.get('MaxDuration'))),
                ('Bonus', lambda o: bon(o.get('Bonuses'))), ('Chi phí', lambda o: cost(o.get('Costs'))),
                ('Yêu cầu', lambda o: reqs(o.get('Requirements'))),
                ('Bonfire trước', lambda o: nm(o.get('PreviousBonfire')))]
        out.append(sub('Bonfire', md_table(bf, cols)))
    ev = objs_of(skill, 'Events', 'FiremakingEvent')
    if ev:
        cols = [('Event', lambda o: nm(o)), ('Tỉ lệ', lambda o: pct(o.get('Chance'), 4)),
                ('Phần thưởng', lambda o: one(o.get('Reward'))), ('Yêu cầu', lambda o: reqs(o.get('Requirements')))]
        out.append(sub('Sự kiện khi đốt', md_table(ev, cols)))
    return '\n'.join(out), len(recs)


def r_cooking(skill):
    recs = prep(skill, 'CookingRecipe')
    out = []
    for ref, co, rows in cat_groups(skill, recs, ['RecipeCategory']):
        cols = [('Lv', '_lv'), ('Món', lambda r: nm(r)), ('Nhóm phụ', lambda r: nm(r.get('Subcategory'))),
                ('XP', lambda r: fnum(r.get('BaseExperience'))), ('Interval', lambda r: fmt_ms(r.get('BaseInterval'))),
                ('Nguyên liệu', lambda r: cost(r.get('Ingredients'))), ('Sản phẩm', lambda r: qlist(r.get('Products'))),
                ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    return '\n'.join(out), len(recs)


def r_artisan(skill):
    recs = prep(skill, 'ArtisanRecipe')
    out = []
    has_steps = any(r.get('Steps') for r in recs)
    for ref, co, rows in cat_groups(skill, recs, ['RecipeCategory']):
        cols = [('Lv', '_lv'), ('Recipe', lambda r: nm(r)), ('Nhóm phụ', lambda r: nm(r.get('Subcategory'))),
                ('XP', lambda r: fnum(r.get('BaseExperience'))), ('Interval', lambda r: fmt_ms(r.get('BaseInterval')))]
        if has_steps:
            cols.append(('Steps', lambda r: fnum(r.get('Steps')) if r.get('Steps') else ''))
        cols += [('Nguyên liệu', lambda r: cost(r.get('Ingredients'))), ('Sản phẩm', lambda r: qlist(r.get('Products'))),
                 ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    return '\n'.join(out), len(recs)


def r_herblore(skill):
    recs = prep(skill, 'HerbloreRecipe')
    out = ['> Interval gồm 4 pha: Preparing / Heating / Stirring / Bottling.\n']
    for ref, co, rows in cat_groups(skill, recs, ['RecipeCategory']):
        cols = [('Lv', '_lv'), ('Potion', lambda r: nm(r)), ('Potency', lambda r: nm(r.get('Potency'))),
                ('Class', lambda r: nm(r.get('PotionClass'))), ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Interval (P/H/S/B)', lambda r: '/'.join(fmt_ms(r.get(k)) for k in (
                    'BasePreparingInterval', 'BaseHeatingInterval', 'BaseStirringInterval', 'BaseBottlingInterval'))),
                ('Nguyên liệu', lambda r: cost(r.get('Ingredients'))), ('Sản phẩm', lambda r: qlist(r.get('Products'))),
                ('Yêu cầu khác', '_other')]
        out.append(sub(cat_title(ref, co), md_table(rows, cols)))
    pg = objs_of(skill, 'PotionGroups', 'HerblorePotionGroup')
    if pg:
        cols = [('Potion group', lambda o: nm(o)), ('Category', lambda o: nm(o.get('Category'))),
                ('Yêu cầu', lambda o: reqs(o.get('Requirements')))]
        out.append(sub('Potion group', md_table(pg, cols)))
    return '\n'.join(out), len(recs)


def r_farming(skill):
    recs = prep(skill, 'FarmingRecipe')
    out = []
    for ref, co, rows in cat_groups(skill, recs, ['FarmingCategory']):
        flags = []
        if co:
            for k, lab in (('CanWater', 'tưới nước'), ('CanCompost', 'compost'), ('AttractsDisease', 'dễ bệnh'),
                           ('AttractsPests', 'dễ sâu')):
                if co.get(k):
                    flags.append(lab)
        cols = [('Lv', '_lv'), ('Cây', lambda r: nm(r)), ('Nhóm phụ', lambda r: nm(r.get('Subcategory'))),
                ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Thời gian lớn', lambda r: fmt_ms(r.get('BaseInterval'))),
                ('Hạt giống', lambda r: cost(r.get('Ingredients'))), ('Thu hoạch', lambda r: one(r.get('Product'))),
                ('Regrow', lambda r: fnum(r.get('Regrows')) if r.get('Regrows') else ''),
                ('Yêu cầu khác', '_other')]
        title = cat_title(ref, co) + (f' _({", ".join(flags)})_' if flags else '')
        out.append(sub(title, md_table(rows, cols)))
    plots = objs_of(skill, 'Plots', 'FarmingPlot')
    if plots:
        cols = [('Plot', lambda o: nm(o)), ('Category', lambda o: nm(o.get('Category'))),
                ('Giá', lambda o: cost(o.get('Costs'))), ('Yêu cầu', lambda o: reqs(o.get('Requirements')))]
        out.append(sub('Plot', md_table(plots, cols)))
    mill = []
    for o in objs_of(skill, 'GrainMillRecipes', 'GrainMillRecipe'):
        lv, other = split_reqs(o.get('Requirements'), skill)
        mill.append({'_lv': lv, 'o': o, '_other': other})
    if mill:
        cols = [('Lv', '_lv'), ('Recipe', lambda r: nm(r['o'])), ('XP', lambda r: fnum(r['o'].get('BaseExperience'))),
                ('Nguyên liệu', lambda r: cost(r['o'].get('Ingredients'))),
                ('Sản phẩm', lambda r: one(r['o'].get('Product'))), ('Yêu cầu khác', '_other')]
        out.append(sub('Grain Mill', md_table(sorted(mill, key=lvl_key), cols)))
    return '\n'.join(out), len(recs)


def r_thieving(skill):
    recs = prep(skill, 'ThievingRecipe')
    out, loot = [], []
    for ref, co, rows in cat_groups(skill, recs, ['ThievingLocation']):
        info = ''
        if co and co.get('AvailableDistractions'):
            info = f'_Distraction khả dụng: {", ".join(nm(d) for d in co["AvailableDistractions"])}_\n\n'
        cols = [('Lv', '_lv'), ('Mục tiêu', lambda r: nm(r)), ('Loại', lambda r: nm(r.get('RecipeType'))),
                ('XP', lambda r: fnum(r.get('BaseExperience'))), ('Interval', lambda r: fmt_ms(r.get('BaseInterval'))),
                ('Stages', 'Stages'), ('Damage', 'Damage'), ('Perception', 'Perception'),
                ('Tiền', lambda r: (pct(r.get('BaseCurrencyLootChance'), 1) + ' ' + one(r.get('CurrencyReward')))
                 if r.get('CurrencyReward') else ''),
                ('Yêu cầu khác', lambda r: '; '.join(x for x in (
                    r['_other'], ('Truy cập: ' + reqs(r.get('AccessRequirements'))) if r.get('AccessRequirements') else '') if x))]
        out.append(sub(cat_title(ref, co), info + md_table(rows, cols)))
        for r in rows:
            parts = []
            if r.get('CommonDropTable'):
                parts.append(f'common {pct(r.get("BaseCommonLootChance"), 1)}: {weighted(r["CommonDropTable"])}')
            if r.get('RareDropTable'):
                parts.append(f'rare {pct(r.get("BaseRareLootChance"), 2)}: {weighted(r["RareDropTable"])}')
            if r.get('CompletionDropTable'):
                parts.append(f'hoàn thành: {weighted(r["CompletionDropTable"])}')
            if r.get('HeistBonuses'):
                parts.append('heist bonus: ' + ', '.join(nm(h) for h in r['HeistBonuses']))
            if parts:
                loot.append(f'- **{nm(r)}** — ' + '; '.join(parts))
    if loot:
        out.append(sub('Bảng drop theo mục tiêu', '\n'.join(loot)))
    d = G.all('ThievingDistraction')
    if d:
        out.append(sub('Distraction', md_table(d, [('Distraction', lambda o: nm(o)),
                                                   ('Bonus', lambda o: bon(o.get('Bonuses'))),
                                                   ('Yêu cầu', lambda o: reqs(o.get('Requirements')))])))
    h = G.all('ThievingHeistBonus')
    if h:
        out.append(sub('Heist bonus', md_table(h, [('Heist bonus', lambda o: nm(o)),
                                                   ('Bonus', lambda o: bon(o.get('Bonuses'))),
                                                   ('Yêu cầu', lambda o: reqs(o.get('Requirements')))])))
    t = objs_of(skill, 'RecipeTypes', 'ThievingRecipeType')
    if t:
        out.append(sub('Loại mục tiêu', ', '.join(nm(x) for x in t)))
    return '\n'.join(out), len(recs)


def r_ranching(skill):
    animals = []
    for o in objs_of(skill, 'Animals', 'RanchingAnimal'):
        r = dict(o)
        r['_lv'], r['_other'] = split_reqs(o.get('Requirements'), skill)
        animals.append(r)
    animals.sort(key=lvl_key)
    cols = [('Lv', '_lv'), ('Con vật', lambda r: nm(r)), ('XP', lambda r: fnum(r.get('BaseExperience'))),
            ('Giá mua', lambda r: cost(r.get('PurchaseCosts'))),
            ('Tuổi thọ', lambda r: fmt_ms(r.get('LifespanInterval'))),
            ('Chu kỳ lớn', lambda r: fmt_ms(r.get('BaseVariantInterval'))),
            ('Chu kỳ sản phẩm', lambda r: fmt_ms(r.get('ProductInterval'))),
            ('Sản phẩm', lambda r: qlist(r.get('Products'))), ('Ăn', lambda r: qlist(r.get('Eats'))),
            ('Treat', lambda r: ', '.join(f'{nm(t.get("Item"))} ×{fnum(t.get("Quantity"))} (+{pct(t.get("Satisfaction"), 0)} hài lòng)'
                                           for t in r.get('Treats') or [])),
            ('Cần pet', lambda r: 'có' if r.get('RequiresPets') else ''), ('Yêu cầu khác', '_other')]
    out = [sub('Động vật', md_table(animals, cols))]
    pack = [f'- **{nm(r)}**: ' + ', '.join(f'{p["AnimalCount"]} con → +{pct(p["Satisfaction"], 0)} hài lòng'
                                           for p in r['PackSatisfactionBonuses'])
            for r in animals if r.get('PackSatisfactionBonuses')]
    if pack:
        out.append(sub('Pack satisfaction', '\n'.join(pack)))
    vrows = []
    for r in animals:
        tot = sum(v.get('Weight', 0) for v in r.get('Variants') or []) or 1
        for ref in [r.get('BaseVariant')] + [v['Variant'] for v in r.get('Variants') or []]:
            vo = G.get('RanchingAnimalVariant', ref)
            if not vo:
                continue
            w = next((v['Weight'] for v in r.get('Variants') or [] if v['Variant'] == ref), None)
            vrows.append({'a': nm(r), 'v': nm(vo), 'w': 'ban đầu' if w is None else pct(w / tot, 2),
                          'self': bon(vo.get('SelfBonuses')), 'glob': bon(vo.get('GlobalBonuses')),
                          'req': reqs(vo.get('Requirements'))})
    out.append(sub('Variant (tỉ lệ khi lớn + bonus)', md_table(vrows, [
        ('Con vật', 'a'), ('Variant', 'v'), ('Tỉ lệ', 'w'), ('Bonus bản thân', 'self'),
        ('Bonus toàn cục', 'glob'), ('Yêu cầu', 'req')])))
    enc = objs_of(skill, 'Enclosures', 'RanchingEnclosure')
    out.append(sub('Chuồng (Enclosure)', md_table(enc, [
        ('Chuồng', lambda o: nm(o)), ('Loài', lambda o: ', '.join(nm(a) for a in o.get('Animals') or [])),
        ('Sức chứa', 'AnimalLimit'), ('Chi phí', lambda o: cost(o.get('Costs'))),
        ('Yêu cầu', lambda o: reqs(o.get('Requirements'))), ('Nâng cấp lên', lambda o: nm(o.get('UpgradesTo')))])))
    land = objs_of(skill, 'Land', 'RanchingLand')
    out.append(sub('Đất (Land)', md_table(land, [
        ('Đất', lambda o: nm(o)), ('Giá', lambda o: cost(o.get('Costs'))),
        ('Yêu cầu', lambda o: reqs(o.get('Requirements')))])))
    up = objs_of(skill, 'EnclosureUpgrades', 'RanchingEnclosureUpgrade')
    out.append(sub('Nâng cấp chuồng', md_table(up, [
        ('Nâng cấp', lambda o: nm(o)), ('Bonus', lambda o: bon(o.get('Bonuses'))),
        ('Chi phí', lambda o: cost(o.get('Costs'))), ('Yêu cầu', lambda o: reqs(o.get('Requirements')))])))
    return '\n'.join(out), len(animals)


def r_hunting(skill):
    recs = []
    for o in objs_of(skill, 'Animals', 'HuntingAnimal'):
        r = dict(o)
        r['_lv'], r['_other'] = split_reqs(o.get('Requirements'), skill)
        recs.append(r)
    byloc = collections.defaultdict(list)
    for r in recs:
        byloc[r.get('Location')].append(r)
    out = []
    for lref in ordered(skill, 'Locations'):
        ref = NS + lref if ':' not in lref else lref
        lo = G.get('HuntingLocation', ref)
        rows = sorted(byloc.get(ref, []), key=lvl_key)
        if not lo:
            continue
        info = [f'survey {fmt_ms(lo.get("BaseSurveyInterval"))}, XP survey {fnum(lo.get("BaseSurveyingExperience"))}']
        if lo.get('BaseInsightsChance'):
            info.append(f'insight {pct(lo["BaseInsightsChance"], 2)}')
        if lo.get('Requirements'):
            info.append('yêu cầu: ' + reqs(lo['Requirements']))
        title = nm(lo) + f' _({"; ".join(info)})_'
        if not rows:
            out.append(sub(title, '_(không có con mồi)_'))
            continue
        cols = [('Lv', '_lv'), ('Con mồi', lambda r: nm(r)), ('Tool', lambda r: nm(r.get('Tool'))),
                ('Bẫy', lambda r: nm(r.get('TrapType'))), ('Mồi ưu tiên', lambda r: nm(r.get('PreferredBait'))),
                ('XP', lambda r: fnum(r.get('BaseExperience'))),
                ('Tracking (bước / interval / tỉ lệ)', lambda r: f'{r.get("BaseMinTrackingSteps")}–{r.get("BaseMaxTrackingSteps")} bước / '
                 f'{fmt_ms(r.get("BaseMinTrackInterval"))}–{fmt_ms(r.get("BaseMaxTrackInterval"))} / {pct(r.get("BaseTrackSuccessChance"), 0)}'),
                ('Trap (interval / tỉ lệ)', lambda r: f'{fmt_ms(r.get("BaseMinTrapInterval"))}–{fmt_ms(r.get("BaseMaxTrapInterval"))} / '
                 f'{pct(r.get("BaseTrapSuccessChance"), 0)}'),
                ('Sản phẩm', lambda r: qlist(r.get('Products'))),
                ('Survey drop', lambda r: qlist(r.get('SurveyingProducts'))),
                ('Rare species', lambda r: (pct(r.get('BaseRareSpeciesChance'), 2) + ': ' + weighted(
                    [{'Item': s['Species'], 'Quantity': 1, 'Weight': s['Weight']} for s in r['RareSpecies']]))
                 if r.get('RareSpecies') else ''),
                ('Trapless', lambda r: reqs(r.get('TraplessRequirements')) if r.get('EnableTrapless') else ''),
                ('Yêu cầu khác', '_other')]
        out.append(sub(title, md_table(rows, cols)))
    sp = [o for o in G.all('HuntingAnimalSpecies') if o.get('ExtraProducts') or o.get('Requirements')]
    if sp:
        out.append(sub('Species hiếm có drop thêm/yêu cầu', md_table(sp, [
            ('Species', lambda o: nm(o)), ('Drop thêm', lambda o: qlist(o.get('ExtraProducts'))),
            ('Yêu cầu', lambda o: reqs(o.get('Requirements')))])
            + f'\n_Tổng {len(G.all("HuntingAnimalSpecies"))} species trong data._'))
    out.append(sub('Tool & loại bẫy', 'Tool: ' + ', '.join(nm(t) for t in objs_of(skill, 'Tools', 'HuntingTool'))
                   + '\n\nBẫy: ' + ', '.join(nm(t) for t in objs_of(skill, 'TrapTypes', 'HuntingTrapType'))))
    jb = objs_of(skill, 'JournalLevelBonuses', 'HuntingJournalBonus')
    out.append(sub('Journal bonus (theo level Journal)', md_table(
        jb, [('Journal Lv', 'UnlockLevel'), ('Bonus', lambda o: bon(o.get('JournalModifierTemplate')))])))
    return '\n'.join(out), len(recs)


def r_agility(skill):
    courses = []
    for o in objs_of(skill, 'Courses', 'AgilityCourse'):
        r = dict(o)
        r['_lv'], r['_other'] = split_reqs(o.get('Requirements'), skill)
        courses.append(r)
    out = []
    bylocs = collections.defaultdict(list)
    for c in courses:
        bylocs[c.get('Location')].append(c)

    def path_str(p):
        po = G.get('AgilityCoursePath', p) or {}
        return (f'{nm(po)} ({len(po.get("Obstacles") or [])} obstacle, XP {fnum(po.get("BaseExperience"))}, '
                f'technique XP {fnum(po.get("BaseTechniqueExperience"))}'
                + (f', drop {qlist(po["RandomObstacleProducts"])}' if po.get('RandomObstacleProducts') else '') + ')')
    for lref in ordered(skill, 'Locations'):
        lref = lref if ':' in lref else NS + lref
        lo = G.get('AgilityLocation', lref)
        rows = sorted(bylocs.get(lref, []), key=lvl_key)
        if not rows or not lo:
            continue
        desc = f' _{lo["Description"]}_' if lo.get('Description') else ''
        cols = [('Lv', '_lv'), ('Course', lambda r: nm(r)),
                ('Path', lambda r: '<br>'.join(path_str(p) for p in r.get('Paths') or [])),
                ('Entry cost', lambda r: cost(r.get('EntryCost'))),
                ('Phần thưởng hoàn thành', lambda r: bon(r.get('CompletionRewards'))),
                ('Yêu cầu khác', '_other')]
        out.append(sub(nm(lo) + desc, md_table(rows, cols)))
    tq = objs_of(skill, 'Techniques', 'AgilityTechnique')
    out.append(sub('Technique', md_table(tq, [
        ('Technique', lambda o: nm(o)), ('Level cap', 'LevelCap'),
        ('Yêu cầu', lambda o: reqs(o.get('UnlockRequirements'))),
        ('Bonus khi đạt độ khó', lambda o: bon(o.get('DifficultyMetBonuses'))),
        ('Nơi luyện', lambda o: nm(o.get('TrainingLocation')))])))
    rows = []
    for c in courses:
        for pref in c.get('Paths') or []:
            p = G.get('AgilityCoursePath', pref) or {}
            for oref in p.get('Obstacles') or []:
                ob = G.get('AgilityObstacle', oref)
                if ob:
                    rows.append({'c': nm(c), 'p': nm(p), 'o': nm(ob), 't': nm(ob.get('Technique')),
                                 'i': fmt_ms(ob.get('BaseInterval')), 'd': ob.get('Difficulty'),
                                 'dm': ob.get('Damage'), 'trap': 'có' if ob.get('IsTrap') else '',
                                 'sc': cost(ob.get('ShortcutCosts'))})
    out.append(sub('Toàn bộ obstacle', md_table(rows, [
        ('Course', 'c'), ('Path', 'p'), ('Obstacle', 'o'), ('Technique', 't'), ('Interval', 'i'),
        ('Độ khó', 'd'), ('Damage', 'dm'), ('Trap', 'trap'), ('Shortcut cost', 'sc')])))
    return '\n'.join(out), len(courses)


NODE_TO_CONST = {}


def r_astrology(skill):
    cons = objs_of(skill, 'Constellations', 'AstrologyConstellation')
    rows = []
    for c in cons:
        lv, _ = split_reqs(c.get('Requirements'), skill)
        rows.append({'_lv': lv, 'c': c, 'sec': reqs(c.get('SecondaryRequirements'))})
    out = [sub('Constellation', md_table(sorted(rows, key=lvl_key), [
        ('Lv', '_lv'), ('Constellation', lambda r: nm(r['c'])), ('XP', lambda r: fnum(r['c'].get('BaseExperience'))),
        ('Interval', lambda r: fmt_ms(r['c'].get('BaseInterval'))),
        ('Knowledge/lần', lambda r: fnum(r['c'].get('BaseKnowledge'))), ('Yêu cầu phụ', 'sec')]))]
    for c in cons:
        nrows = []
        minor_k = c.get('MinorNodeUnlockKnowledge') or []
        minors = c.get('MinorNodes') or []
        for i, nref in enumerate(minors + (c.get('MajorNodes') or [])):
            n = G.get('AstrologyNode', nref)
            if not n:
                continue
            is_min = i < len(minors)
            nrows.append({'n': nm(n), 't': nm(n.get('NodeType')) if n.get('NodeType') else '',
                          'req': reqs(n.get('UnlockRequirements')), 'b': bon(n.get('Bonuses')),
                          'k': fnum(minor_k[i]) if (is_min and i < len(minor_k)) else ''})
        out.append(sub(nm(c), md_table(nrows, [('Node', 'n'), ('Loại', 't'), ('Knowledge mở', 'k'),
                                               ('Yêu cầu', 'req'), ('Bonus', 'b')]), 4))
    ie = G.all('AstrologyItemEvent')
    if ie:
        out.append(sub('Sự kiện nhận item', md_table(ie, [
            ('Event', lambda o: nm(o)), ('Tỉ lệ', lambda o: pct(o.get('Chance'), 4)), ('Item', lambda o: nm(o.get('Item'))),
            ('Số lượng', lambda o: f'{fnum(o.get("BaseQuantity"))} + {fnum(o.get("LevelScalingQuantity"))}/level')])))
    be = G.all('AstrologyBonusesEvent')
    if be:
        out.append(sub('Sự kiện bonus tạm thời', md_table(be, [
            ('Event', lambda o: nm(o)), ('Loại', lambda o: nm(o.get('EventType'))), ('Charges', 'Charges'),
            ('Bonus', lambda o: bon(o.get('Bonuses')))])))
    te = G.all('AstrologyTableEvent')
    if te:
        out.append(sub('Bảng sự kiện ngẫu nhiên', md_table(te, [
            ('Bảng', lambda o: nm(o)), ('Tỉ lệ', lambda o: pct(o.get('Chance'), 4)),
            ('Gồm', lambda o: ', '.join(f'{nm(e["Event"])} (w{e["Weight"]})' for e in o.get('Events') or []))])))
    out.append(f'_Ngoài ra có {len(G.all("AstrologyObservationEvent"))} observation event (flavour text)._\n')
    return '\n'.join(out), len(cons)


RECIPE_FN = {
    'Woodcutting': r_woodcutting, 'Mining': r_mining, 'Fishing': r_fishing, 'Firemaking': r_firemaking,
    'Cooking': r_cooking, 'Herblore': r_herblore, 'Farming': r_farming, 'Thieving': r_thieving,
    'Ranching': r_ranching, 'Hunting': r_hunting, 'Agility': r_agility, 'Astrology': r_astrology,
}
for _s in ARTISAN:
    RECIPE_FN[_s] = r_artisan


# ---------------------------------------------------------------- combat skills
COMBAT_LINKS = {
    'Attack': ('Melee: tăng accuracy và dùng được vũ khí melee theo level.', ['styles', 'monsters', 'areas']),
    'Strength': ('Melee: tăng max hit melee.', ['styles', 'monsters', 'areas']),
    'Defence': ('Tăng evasion; dùng được giáp theo level.', ['styles', 'monsters', 'areas']),
    'Hitpoints': ('Quyết định máu tối đa; nhận XP từ mọi sát thương gây ra.', ['styles', 'monsters']),
    'Ranged': ('Dùng cung/nỏ + ammo; tăng accuracy/max hit ranged.', ['styles', 'monsters', 'areas']),
    'Magic': ('Dùng spell từ các spellbook; tăng accuracy/max hit magic.', ['spells', 'styles', 'monsters']),
    'Prayer': ('Mở các prayer (buff khi chiến đấu), tiêu Prayer Points.', ['prayers']),
    'Slayer': ('Nhận task từ Slayer Master để săn quái, thưởng Slayer Coins.', ['slayer', 'monsters', 'areas']),
}


def combat_body(skill):
    desc, links = COMBAT_LINKS[skill]
    out = [f'{desc}\n', 'Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:\n']
    out += [f'- [{l}](../combat/{l}.md)' for l in links]
    out.append('')
    if skill in ('Attack', 'Strength', 'Defence', 'Hitpoints', 'Ranged', 'Magic'):
        rows = []
        for st in G.all('AttackStance'):
            for xp in st.get('ExperienceGain') or []:
                if (xp.get('Component') or {}).get('Entity') == NS + skill:
                    rows.append({'s': nm(st), 'cs': nm(st.get('CombatStyle')), 'x': xp['ExperiencePerDamage']})
        if rows:
            out.append(sub('Stance cho XP skill này', md_table(rows, [
                ('Stance', 's'), ('Combat style', 'cs'), ('XP / sát thương', lambda r: fnum(r['x'], 3))])))
    if skill == 'Prayer':
        pr = []
        for p in G.all('Prayer'):
            lv, other = split_reqs(p.get('UnlockRequirements'), 'Prayer')
            pr.append({'_lv': lv, 'p': p, 'o': other})
        pr.sort(key=lvl_key)
        out.append(sub(f'Prayer ({len(pr)})', md_table(pr, [
            ('Lv', '_lv'), ('Prayer', lambda r: nm(r['p'])), ('Slot', lambda r: nm(r['p'].get('FitsInSlot'))),
            ('Bonus', lambda r: bon(r['p'].get('Bonuses'))), ('Yêu cầu khác', 'o')])
            + '\nChi tiết: [prayers](../combat/prayers.md).'))
    if skill == 'Magic':
        rows = []
        for b in G.all('SpellBook'):
            n = sum(1 for s in G.all('MagicSpell') if s.get('Book') == NS + b['Id'])
            rows.append({'b': nm(b), 'n': n, 'req': reqs(b.get('Requirements'))})
        out.append(sub(f'Spellbook ({len(rows)}), tổng {len(G.all("MagicSpell"))} spell',
                       md_table(rows, [('Spellbook', 'b'), ('Số spell', 'n'), ('Yêu cầu', 'req')])
                       + '\nDanh sách spell: [spells](../combat/spells.md).'))
    if skill == 'Slayer':
        rows = [{'m': nm(m), 'a': ', '.join(nm(a) for a in m.get('Areas') or []), 'u': reqs(m.get('UnlockRequirements')),
                 'l': m.get('BaseTaskLength'), 'rr': cost(m.get('RerollCost'))}
                for m in objs_of('Slayer', 'SlayerMasters', 'SlayerMaster')]
        out.append(sub(f'Slayer Master ({len(rows)})', md_table(rows, [
            ('Master', 'm'), ('Khu vực', 'a'), ('Yêu cầu', 'u'), ('Độ dài task', 'l'), ('Reroll', 'rr')])))
    return '\n'.join(out), 0


# ---------------------------------------------------------------- toolbelt
def toolbelt(skill):
    slots = objs_of(skill, 'ToolbeltSlots', 'ToolbeltSlot')
    if not slots:
        return ''
    rows, fits = [], set()
    for s in slots:
        ft = G.get('ToolbeltSlotType', s.get('FitsType'))
        fits.add(s.get('FitsType'))
        rows.append({'n': nm(s), 'ft': nm(ft) if ft else nm(s.get('FitsType')),
                     'cat': nm(ft.get('Category')) if ft else '',
                     'req': reqs(s.get('UnlockRequirements')) or 'Mở sẵn'})
    out = [sub('Slot', md_table(rows, [('Slot', 'n'), ('Loại slot (FitsType)', 'ft'), ('Nhóm', 'cat'),
                                       ('Điều kiện mở', 'req')]))]
    items = []
    for it in G.all('Item'):
        tb = (it.get('Capabilities') or {}).get('MelvorBase:Toolbelt')
        if tb and tb.get('FitsInSlot') in fits:
            lv, other = split_reqs(tb.get('Requirements'), skill)
            items.append({'it': it, 'tb': tb, 'slot': nm(tb['FitsInSlot']), 'lv': lv, 'o': other})
    items.sort(key=lambda r: (r['slot'], r['lv'] or 0, nm(r['it'])))
    if items:
        out.append(sub(f'Item đeo được ({len(items)})', md_table(items, [
            ('Item', lambda r: nm(r['it'])), ('Slot', 'slot'), ('Lv', 'lv'), ('Yêu cầu khác', 'o'),
            ('Bonus', lambda r: bon(r['tb'].get('Bonuses'))),
            ('Tiêu hao khi dùng', lambda r: 'có' if r['tb'].get('ConsumesOn') else '')])
            + '\nNguồn item: xem [items](../items/README.md).'))
    return sec('Tools / Toolbelt', '\n'.join(out))


# ---------------------------------------------------------------- mastery guild
def custom_ok(t):
    d = t.get('CustomDescription')
    return d if d and not d.startswith('This is a custom description') else ''


def nm_typed(k, v):
    if k == 'TargetType':
        o = G.get('ThievingRecipeType', v)
        return nm(o) if o else nm(v)
    return nm(v)


def goal_desc(g):
    ty = strip(g['Type'])
    d = g.get('Data') or {}
    n = d.get('MaxProgress')
    s = humanize(ty) + (f' ×{fnum(n)}' if n else '')
    bits = []
    for k, v in d.items():
        if k in ('Component', 'Id', 'MaxProgress', 'Conditions', 'IsOr') or v in (None, [], {}, False):
            continue
        if k == 'TimeMS':
            bits.append(f'trong {fmt_ms(v)}')
        elif v is True:
            bits.append(humanize(k).lower())
        elif isinstance(v, str):
            bits.append(f'{humanize(k)}: {nm_typed(k, v)}')
        elif isinstance(v, (int, float)):
            bits.append(f'{humanize(k)}: {fnum(v)}')
    if bits:
        s += ' (' + ', '.join(bits) + ')'
    conds = d.get('Conditions')
    if conds:
        s += ' [' + '; '.join(safe(G.fmt_req, c, default='?') for c in conds) + ']'
    return s


def task_desc(t):
    parts = []
    if custom_ok(t):
        parts.append(custom_ok(t))
    if t.get('Goal'):
        parts.append(safe(goal_desc, t['Goal'], default='?'))
    if t.get('ConditionGoal'):
        parts.append('Đạt: ' + safe(G.fmt_req, t['ConditionGoal'], default='?'))
    if t.get('TriggerGoal'):
        parts.append('Khi: ' + safe(G.fmt_req, t['TriggerGoal'], default='?'))
    return '; '.join(parts)


def mastery(skill):
    ranks = objs_of(skill, 'MasteryGuildRanks', 'MasteryGuildRank')
    if not ranks:
        return '', 0
    by_rank = collections.defaultdict(list)
    for b in objs_of(skill, 'MasteryGuildBonuses', 'MasteryGuildBonus'):
        for r in b.get('Requirements') or []:
            rk = (r.get('Data') or {}).get('Rank')
            if rk:
                by_rank[rk].append(b)

    def rank_bonus(r):
        out = []
        for b in by_rank.get(NS + r['Id'], []):
            rw = b.get('Rewards') or {}
            parts = [b['CustomDescription']] if b.get('CustomDescription') else []
            parts += safe(G.fmt_bonuses, rw.get('Bonuses'), default=['?'])
            if rw.get('Items'):
                parts.append(qlist(rw['Items']))
            if rw.get('Currencies'):
                parts.append(', '.join(safe(G.fmt_qty_list, rw['Currencies'], 'Currency', default=['?'])))
            out.append('; '.join(p for p in parts if p))
        return '<br>'.join(out)
    rows = [{'n': nm(r), 'p': pct(r['PointPercentRequired'], 1) if r.get('PointPercentRequired') is not None else '',
             'b': rank_bonus(r)} for r in ranks]
    out = [sub('Rank & bonus', md_table(rows, [('Rank', 'n'), ('% điểm cần', 'p'), ('Bonus mở khoá', 'b')]))]
    tasks = objs_of(skill, 'MasteryGuildTasks', 'MasteryGuildTask')
    bycat = collections.defaultdict(list)
    for t in tasks:
        bycat[t.get('Category')].append(t)
    cats = objs_of(skill, 'MasteryGuildCategories', 'MasteryGuildCategory')
    crow = [{'c': nm(c), 'bp': c.get('BasePoints'), 'n': len(bycat.get(NS + c['Id'], []))} for c in cats]
    crow.append({'c': '**Tổng**', 'bp': '', 'n': len(tasks)})
    out.append(sub('Category task', md_table(crow, [('Category', 'c'), ('Điểm cơ bản / task', 'bp'), ('Số task', 'n')])))
    lst = []
    for c in cats:
        rows = [{'i': i + 1, 'd': task_desc(t)} for i, t in enumerate(bycat.get(NS + c['Id'], []))]
        lst.append(sub(f'{nm(c)} ({len(rows)} task, {c.get("BasePoints")} điểm/task)',
                       md_table(rows, [('#', 'i'), ('Mục tiêu', 'd')]), 4))
    out.append(sub('Danh sách task', '\n'.join(lst)))
    return sec('Mastery Guild', '\n'.join(out)), len(tasks)


# ---------------------------------------------------------------- pets
def pets(skill):
    ps = objs_of(skill, 'Pets', 'Pet')
    if not ps:
        return ''
    rows = []
    for p in ps:
        how = []
        tr = p.get('Trigger')
        if tr:
            ty = strip(tr['Type'])
            d = tr.get('Data') or {}
            if ty == 'ChancePerExperience':
                ent = (d.get('Component') or {}).get('Entity')
                how.append(f'Ngẫu nhiên khi nhận XP {G.entity_name(ent)} (xác suất tỉ lệ với XP nhận; ScaleFactor {fnum(d.get("ScaleFactor"))})')
            else:
                how.append(safe(G.fmt_req, tr, default=humanize(ty)))
        if p.get('Goal'):
            how.append(safe(G.fmt_req, p['Goal'], default='?'))
        rows.append({'n': nm(p), 'd': p.get('Description') or '', 'h': '; '.join(how), 'b': bon(p.get('Bonuses'))})
    return sec('Pet', md_table(rows, [('Pet', 'n'), ('Mô tả', 'd'), ('Cách nhận', 'h'), ('Bonus', 'b')]))


# ---------------------------------------------------------------- shop
SUB_CAT = {s['Id']: s.get('Category') for s in G.all('ShopSubcategory')}
CAT_SKILL = {c['Id']: c.get('Skill') for c in G.all('ShopCategory')}


def purchase_skill_cat(p):
    return CAT_SKILL.get(strip(SUB_CAT.get(strip(p.get('Subcategory') or '')) or ''))


def provides(p):
    pv = p.get('Provides') or {}
    parts = []
    if bon(pv.get('Bonuses')):
        parts.append(bon(pv['Bonuses']))
    if pv.get('Items'):
        parts.append(qlist(pv['Items']))
    if pv.get('Currencies'):
        parts.append(', '.join(safe(G.fmt_qty_list, pv['Currencies'], 'Currency', default=['?'])))
    return '; '.join(parts) or (p.get('Description') or '')


def shop(skill):
    own, ref = [], []
    for p in G.all('ShopPurchase'):
        lv, other = split_reqs(p.get('Requirements'), skill)
        if purchase_skill_cat(p) == NS + skill:
            own.append({'_lv': lv, 'p': p, 'o': other})
        elif lv is not None:
            ref.append({'_lv': lv, 'p': p})
    out = []
    if own:
        own.sort(key=lvl_key)
        out.append(sub(f'Purchase của skill ({len(own)})', md_table(own, [
            ('Lv', '_lv'), ('Tên', lambda r: nm(r['p'])), ('Giá', lambda r: cost(r['p'].get('Costs'))),
            ('Yêu cầu khác', 'o'), ('Nhận được', lambda r: provides(r['p']))])))
    if ref:
        ref.sort(key=lvl_key)
        out.append(sub(f'Purchase ở mục khác yêu cầu level {skill} ({len(ref)})', md_table(ref, [
            ('Lv', '_lv'), ('Tên', lambda r: nm(r['p']))]) + '\nChi tiết: [shop](../shop/README.md).'))
    return sec('Shop liên quan', '\n'.join(out)) if out else ''


# ---------------------------------------------------------------- astrology related
def astrology_related(skill):
    if skill == 'Astrology':
        return ''
    rows = []
    for n in G.all('AstrologyNode'):
        sel = [b for b in (n.get('Bonuses') or {}).get('Component') or []
               if ((b.get('LocalContext') or {}).get('Component') or {}).get('Entity') == NS + skill]
        if not sel:
            continue
        c = NODE_TO_CONST.get(NS + n['Id'])
        rows.append({'c': nm(c) if c else '', 'n': nm(n), 't': nm(n.get('NodeType')) if n.get('NodeType') else '',
                     'b': bon(sel), 'r': reqs(n.get('UnlockRequirements'))})
    if not rows:
        return ''
    return sec('Astrology liên quan', f'{len(rows)} node Astrology có bonus cho {skill} (xem [astrology](astrology.md)).\n\n'
               + md_table(rows, [('Constellation', 'c'), ('Node', 'n'), ('Loại', 't'), ('Bonus', 'b'), ('Yêu cầu mở', 'r')]))


# ---------------------------------------------------------------- milestones
TYPE_LABEL = {
    'WoodcuttingRecipe': 'Cây', 'MiningRecipe': 'Mỏ', 'FishingRecipe': 'Điểm câu', 'FishingLocation': 'Khu câu',
    'FiremakingRecipe': 'Log', 'FiremakingBonfire': 'Bonfire', 'CookingRecipe': 'Món nấu', 'ArtisanRecipe': 'Recipe',
    'HerbloreRecipe': 'Potion', 'HerblorePotionGroup': 'Potion group', 'FarmingRecipe': 'Cây trồng',
    'FarmingPlot': 'Plot', 'GrainMillRecipe': 'Grain Mill', 'RanchingAnimal': 'Con vật', 'RanchingEnclosure': 'Chuồng',
    'RanchingLand': 'Đất', 'RanchingEnclosureUpgrade': 'Nâng cấp chuồng', 'HuntingAnimal': 'Con mồi',
    'HuntingLocation': 'Khu săn', 'HuntingAnimalSpecies': 'Species', 'AgilityCourse': 'Course',
    'AgilityLocation': 'Khu Agility', 'AgilityTechnique': 'Technique', 'ThievingRecipe': 'Mục tiêu',
    'ThievingLocation': 'Khu Thieving', 'ThievingDistraction': 'Distraction', 'ThievingHeistBonus': 'Heist bonus',
    'AstrologyConstellation': 'Constellation', 'AstrologyNode': 'Astrology node', 'ShopPurchase': 'Shop',
    'ToolbeltSlot': 'Toolbelt slot', 'MagicSpell': 'Spell', 'Prayer': 'Prayer', 'SlayerMaster': 'Slayer Master',
    'CombatArea': 'Khu vực combat', 'Dungeon': 'Dungeon', 'Enemy': 'Quái', 'Quest': 'Quest', 'ItemUpgrade': 'Nâng cấp item',
    'Imbuement': 'Imbuement', 'EquipmentSlot': 'Equipment slot', 'RecipeCategory': 'Nhóm recipe',
    'FarmingCategory': 'Nhóm farming', 'SpellBook': 'Spellbook', 'LoadoutSlot': 'Loadout slot',
    'PrayerSlot': 'Prayer slot', 'AstralOfferingsRewardMode': 'Reward mode', 'SacrificialAnvilRewardMode': 'Reward mode',
    'FiremakingEvent': 'Event', 'AstrologyObservationEvent': 'Observation', 'RareBonusesEvent': 'Event hiếm',
    'WoodcuttingRecipeCategory': 'Nhóm cây', 'MiningRecipeCategory': 'Nhóm mỏ',
}
SKIP_MS = {'MasteryGuildBonus', 'SkillNavigationOption', 'LegacySkillNavigationOption', 'MasteryGuildTask'}
REQ_KEYS = ('Requirements', 'UnlockRequirements', 'SecondaryRequirements')
OWNER = {}
MS = collections.defaultdict(set)  # skill -> {(level, label, name)}


def build_owner():
    for s in ALL_SKILLS:
        for k, v in (G.config.get(NS + s) or {}).items():
            if not isinstance(v, list) or k in ('Pets', 'ToolbeltSlots') or k.startswith('MasteryGuild'):
                continue
            for e in v:
                ref = e['Id'] if isinstance(e, dict) else e
                if isinstance(ref, str):
                    for t, _ in G.by_ref.get(ref, []):
                        OWNER.setdefault((t, ref), s)
    for c in G.all('AstrologyConstellation'):
        for n in (c.get('MinorNodes') or []) + (c.get('MajorNodes') or []):
            NODE_TO_CONST[n] = c


def add_level_reqs(rs, label, name, owner_skill):
    for r in rs or []:
        if strip(r.get('Type', '')) != 'Level':
            continue
        d = r.get('Data') or {}
        ent = (d.get('Component') or {}).get('Entity')
        if not ent or not ent.startswith(NS) or d.get('Level') is None:
            continue
        sk = ent[len(NS):]
        if sk not in ALL_SKILLS:
            continue
        MS[sk].add((d['Level'], label + (f' ({owner_skill})' if owner_skill and owner_skill != sk else ''), name))


def build_milestones():
    build_owner()
    for t, lst in G.objs.items():
        if t in SKIP_MS or not lst:
            continue
        for o in lst:
            ref = NS + o['Id']
            name = nm(o)
            if t == 'AstrologyNode' and ref in NODE_TO_CONST:
                name = nm(NODE_TO_CONST[ref]) + ' ' + name
            if t == 'Item':
                caps = o.get('Capabilities') or {}
                if caps.get('MelvorBase:Equipment'):
                    add_level_reqs(caps['MelvorBase:Equipment'].get('Requirements'), 'Trang bị', name, None)
                elif caps.get('MelvorBase:Toolbelt'):
                    add_level_reqs(caps['MelvorBase:Toolbelt'].get('Requirements'), 'Toolbelt item', name, None)
                continue
            own = OWNER.get((t, ref))
            for k in REQ_KEYS:
                v = o.get(k)
                if isinstance(v, list) and v:
                    lab = TYPE_LABEL.get(t, humanize(t)) + (' (yêu cầu phụ)' if k == 'SecondaryRequirements' else '')
                    add_level_reqs(v, lab, name, own)
    for o in G.all('LegacySkillNavigationOption'):
        add_level_reqs(o.get('Requirements'), 'Mở skill', strip(o.get('Entity') or ''), None)


def milestones(skill):
    rows = collections.defaultdict(lambda: collections.defaultdict(list))
    for lv, lab, name in MS.get(skill, ()):
        if name not in rows[lv][lab]:
            rows[lv][lab].append(name)
    if not rows:
        return ''
    out = []
    for lv in sorted(rows):
        cells = []
        for lab in sorted(rows[lv]):
            names = sorted(rows[lv][lab])
            more = f' …(+{len(names) - 60})' if len(names) > 60 else ''
            cells.append(f'**{lab}**: ' + ', '.join(names[:60]) + more)
        out.append({'lv': lv, 'c': '<br>'.join(cells)})
    return sec('Mốc unlock theo level',
               f'Gộp mọi thứ có yêu cầu level {skill} (recipe, category, toolbelt slot, shop, trang bị, skill khác…).\n\n'
               + md_table(out, [('Level', 'lv'), ('Mở ra', 'c')]))


# ---------------------------------------------------------------- guide
def guide(skill):
    g = G.guides.get(skill)
    if not g or not g.get('sections'):
        return ''
    out = []
    for s in g['sections']:
        paras = '\n\n'.join(p if len(p) < 900 else p[:900].rsplit(' ', 1)[0] + ' …' for p in s.get('paragraphs') or [])
        out.append(f'### {s["title"]}\n\n{paras}\n')
    return sec('Hướng dẫn train', '_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_\n\n' + '\n'.join(out))


# ---------------------------------------------------------------- XP/giây
def xp_section(skill):
    r = rates(skill)
    if not r or not r['rankings']:
        return ''
    est, passive = r['source'] == 'estimate', r['passive']
    unit = {'Farming': 'plot', 'Ranching': 'con'}.get(skill)
    x = lambda v: fnum(v, 3) if v is not None else ''
    warn = lambda q: f'⚠ {q}' if q else ''
    head = ('**Ước tính** từ raw data (wiki không có số cho skill này); xem giả định cuối mục, chỉnh được bằng số đo trong game.'
            if est else '_(Nguồn: bảng xếp hạng của wiki trong game data, tính từ công thức game, kiểm Monte Carlo.)_')
    head += ' Base rate: không tính modifier, đồ, potion, mastery. ⚠ = còn yêu cầu ngoài level skill.\n\n'
    if passive:
        head += f'Skill chạy nền: lộ trình cộng XP của mọi {unit} mở được ở mỗi level, kèm XP/giờ.\n\n'
    prog = []
    for g in r['progression']:
        lv = str(g['from']) if g['from'] == g['to'] else f'{g["from"]}–{g["to"]}'
        xs = x(g['x0']) if abs(g['x0'] - g['x1']) < 5e-4 else f'{x(g["x0"])} → {x(g["x1"])}'
        prog.append({'lv': lv, 'n': g['name'], 'x': xs, 'h': fnum(round(g['x0'] * 3600)), 'e': g['extra'], 'q': warn(g['req'])})
    pcols = [('Level', 'lv'), ('Action tốt nhất', 'n'), ('XP/s', 'x')]
    if passive:
        pcols += [('XP/giờ', 'h'), (unit.capitalize(), 'e')]
    pcols.append(('Yêu cầu khác', 'q'))
    rows = []
    for k in r['rankings']:
        rows.append({'lv': k['level'], 'n': k['name'], 'xp': fnum(k['xp']), 't': fmt_ms((k['seconds'] or 0) * 1000),
                     'p': pct(k['successChance'], 1) if k.get('successChance') not in (None, 1) else '',
                     'x': x(k['xpPerSecond']), 'x99': x(k.get('xpPerSecond99')),
                     'p99': pct(k.get('success99'), 1) if k.get('success99') is not None else '',
                     'tx': fnum(k.get('techXP')), 'note': k['note'], 'q': warn(k['req'])})
    t_lbl = {'Farming': 'Thời gian / vòng', 'Ranching': 'Chu kỳ', 'Agility': 'Thời gian / lượt'}.get(skill, 'Thời gian / lần')
    cols = [('Lv', 'lv'), ('Action', 'n'), ('XP', 'xp'), (t_lbl, 't')]
    if any(k.get('successChance') not in (None, 1) for k in r['rankings']):
        cols.append(('Thành công', 'p'))
    cols.append((f'XP/s mỗi {unit}' if unit else 'XP/s', 'x'))
    if skill == 'Thieving':
        cols += [('Thành công @99', 'p99'), ('XP/s @99', 'x99')]
    if skill == 'Agility':
        cols.append(('Technique XP', 'tx'))
    if any(k['note'] for k in r['rankings']):
        cols.append(('Ghi chú', 'note'))
    cols.append(('Yêu cầu khác', 'q'))
    mode = r['mode']
    ph = lambda v: '' if v is None else x(v) + (f' ({fnum(round(v * 3600))}/giờ)' if passive else '')
    st_rows = []
    for g in r['stages']:
        d = {'g': f'Level {g["from"]} → {g["to"]}', 'mean': ph(g.get('mean'))}
        if mode == 'prior':
            for lo, hi in ((40, 60), (10, 90)):
                d[f'b{lo}'] = f'{x(g[f"p{lo}"])} – {x(g[f"p{hi}"])}' if g[f'p{lo}'] is not None else ''
        st_rows.append(d)
    if mode == 'prior':
        st_cols = [('Giai đoạn', 'g'), ('XP/s (P50)', 'mean'), ('Khoảng P40–P60', 'b40'), ('Khoảng P10–P90', 'b10')]
        st_note = (f' Giả định chưa chắc được gán phân phối (cuối mục); con số chính là P50 (mô hình chạy với trung vị từng giả định), '
                   f'các khoảng từ {MC_N} lần mô phỏng. Giả định dạng có/không thì khoảng P40–P60 có thể trùng P50.')
    else:
        st_cols, st_note = [('Giai đoạn', 'g'), ('XP/s trung bình', 'mean')], ''
    st_txt = 'XP/s trung bình khi lên hết giai đoạn = tổng XP / tổng thời gian, luôn dùng action tốt nhất ở mỗi level.' + st_note + '\n\n'
    body = head + sub('Trung bình theo giai đoạn', st_txt + md_table(st_rows, st_cols))
    if r.get('stealth'):
        rows_s = [{'g': f'Level {g["from"]} → {g["to"]}', **{k: f'{x(v[0])} ({v[1]})' for k, v in g.items() if k not in ('from', 'to')}}
                  for g in r['stealth']]
        body += sub('Nếu có thêm stealth', 'Cùng mô hình, cộng thêm stealth cố định (đồ, sushi, potion, Mastery Guild, Astrology). '
                    'Ô = XP/s trung bình (mục tiêu dùng nhiều nhất trong giai đoạn).\n\n'
                    + md_table(rows_s, [('Giai đoạn', 'g')] + [('Base' if k == 0 else f'+{k} stealth', str(k)) for k in STEALTH_STEPS]))
    body += sub('Lộ trình theo level', 'Action XP/s cao nhất mở được ở mỗi level (chỉ xét level skill).\n\n' + md_table(prog, pcols))
    body += sub('Xếp hạng action', f'{len(rows)} action, xếp theo XP/s' + (' tại level mở' if skill == 'Thieving' else '') + '.\n\n'
                + md_table(rows, cols))
    notes = r['assumptions'] if est else (G.guides[skill].get('assumptions') or [])
    if notes or r['scenarios']:
        txt = '\n'.join(f'- {n}' for n in notes) + '\n\n'
        if mode == 'prior':
            txt += 'Giả định chưa chắc và phân phối gán cho nó (sửa `PRIORS` trong `scripts/xp_rates.py` khi đo được trong game):\n\n'
            txt += md_table(r['scenarios'], [('Giả định', 'n'), ('Phân phối', 'dist'), ('Giá trị dùng (P50)', 'mean')])
        body += sub('Giả định', txt)
    return sec('XP/giây', body)


STANCE_VI = {'Stab': 'Stab', 'Slash': 'Slash', 'Crush': 'Crush', 'Block': 'Block', 'Accurate': 'Accurate',
             'Powerful': 'Powerful', 'LongRange': 'Long-Range', 'Offensive': 'Empowered', 'Defensive': 'Focused'}


def combat_xp_section(skill):
    import combat_rates as CR
    d = CR.load()
    x = lambda v: fnum(v, 3) if v is not None else ''
    band = lambda a, b, f=x: f'{f(a)} – {f(b)}' if a is not None and b is not None else ''
    head = ('**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. '
            'Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); '
            f'khoảng P40–P60 / P10–P90 từ {CR.MC_N} mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài '
            'P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.\n\n'
            'Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc '
            '(style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 '
            'cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. '
            'Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.\n\n'
            'Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; '
            '> 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.\n\n'
            f'Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; '
            '`combat_rates.best_stance()` chọn stance như bảng.\n\n')
    nm_ = lambda r: G.name(NS + r) if r else ''
    CR_XP = {st: CR._xp_ratio(st) for st in CR.STANCES}
    body = head
    rows = d['rows']
    by_lv = collections.defaultdict(list)
    for r in rows:
        by_lv[r['lv']].append(r)

    def cons(r):
        if r.get('ammoH') is not None:
            return f'{fnum(round(r["ammoH"]))} {nm_(r["ammo"])}'
        if r.get('runesH'):
            return ', '.join(f'{fnum(round(v))} {nm_(k)}' for k, v in r['runesH'].items())
        return ''

    def gear_of(r):
        s = nm_(r['weapon'])
        return s + (f' + {nm_(r["spell"])}' if r.get('spell') else '')

    def xp_each(r):  # XP/s P50 của mọi skill stance này cho, Hitpoints cuối
        ks = sorted(r['xps'], key=lambda k: (k == 'Hitpoints', k))
        return ', '.join(f'{k} ({x(r["xps"][k][0])})' for k in ks)

    def base_row(r):
        return {'n': r['name'], 'mlv': r['mlv'], 'loc': r['loc'], 'st': STANCE_VI[r['stance']], 'xe': xp_each(r), 'g': gear_of(r),
                'k': fnum(r['kph'], 1) if r['killable'] else '—', 'kb': band(r['kphB'][0], r['kphB'][3], lambda v: fnum(v, 1)),
                'hit': f'{pct(r["hit"], 0)} / {pct(r["ehit"], 0)}',
                'tk': fnum(round(r['takenH'])) if r['takenH'] is not None else '',
                'f': fnum(r['foodH'], 1) if r['foodH'] is not None else '', 'fb': band(r['foodB'][0], r['foodB'][3], lambda v: fnum(v, 1)),
                'c': cons(r), 'dh': fnum(r['deathsH'], 2) if r['deathsH'] else '0'}

    def gear_block(L, rs):
        """Đồ ở mốc L cho các style có trong bảng; vũ khí chỉ của stance cho XP skill này (Slayer: mọi stance)."""
        g = d['gear'][str(L)]
        out = []
        for st in ('Melee', 'Ranged', 'Magic'):
            if not any(r['style'] == st for r in rs):
                continue
            gg = g[st]
            ws = [f'{nm_(w)}' + (f' + {nm_(a)}' if a else '') for s, (w, a) in gg['weapons'].items()
                  if skill == 'Slayer' or skill in CR_XP[s]]
            out.append({'s': st, 'a': ', '.join(nm_(a) for a in gg['armour'] + ([gg['shield']] if gg['shield'] else [])),
                        'w': ', '.join(dict.fromkeys(ws))})
        food = f'{nm_(g["food"]["id"])} ({g["food"]["heal"]} HP)' if g['food'] else '—'
        return (f'Đồ mốc {L} (mọi skill combat = {L}; Hitpoints ≥ 10). Food: {food}.'
                + (' Magic: spell chọn theo nguyên tố từng quái (cột Đồ).' if any(r['style'] == 'Magic' for r in rs) else '')
                + '\n\n' + md_table(out, [('Style', 's'), ('Giáp', 'a'), ('Vũ khí', 'w')]) + '\n')

    def bracket(L):
        i = d['milestones'].index(L)
        lo = d['milestones'][i - 1] if i else 0
        return [r for r in by_lv[L] if lo < r['mlv'] <= L], lo

    if skill in ('Attack', 'Strength', 'Defence', 'Hitpoints', 'Ranged', 'Magic'):
        for L in d['milestones']:
            br, lo = bracket(L)
            rs = CR.best_stance(br, skill)
            food = d['gear'][str(L)]['food']
            fname = nm_(food['id']) if food else 'food'
            out = []
            for r in rs:
                v = r['xps'][skill]
                out.append({**base_row(r), 'x': x(v[0]), 'b4': band(v[2], v[3]), 'b1': band(v[1], v[4])})
            if skill == 'Hitpoints':  # bảng gọn; tiêu thụ xem tab của skill theo style
                cols = [('Quái', 'n'), ('Lv', 'mlv'), ('Stance', 'st'), ('Hitpoints XP/s (P50)', 'x'), ('P40–P60', 'b4'),
                        ('P10–P90', 'b1'), ('XP/s P50 từng skill', 'xe'), ('Giết/giờ', 'k'), ('Chết/giờ', 'dh'), ('Nơi', 'loc')]
            else:
                cols = [('Quái', 'n'), ('Lv', 'mlv'), ('Stance', 'st'), ('Đồ', 'g'), (f'{skill} XP/s (P50)', 'x'),
                        ('P40–P60', 'b4'), ('P10–P90', 'b1'), ('XP/s P50 từng skill', 'xe'), ('Giết/giờ', 'k'),
                        ('Trúng / bị trúng', 'hit'), ('Máu mất/giờ', 'tk'), (f'{fname}/giờ', 'f'),
                        (f'{fname}/giờ P10–P90', 'fb'), ('Ammo·rune/giờ', 'c'), ('Chết/giờ', 'dh'), ('Nơi', 'loc')]
            note = (' Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.'
                    if skill == 'Hitpoints' else '')
            body += sub(f'Mốc {L} (quái lv {lo + 1}–{L})',
                        gear_block(L, rs) + f'{len(out)} dòng: quái lv {lo + 1}–{L} × style, stance cho {skill} XP/s P50 cao nhất.'
                        f'{note}\n\n' + md_table(out, cols))
    elif skill == 'Prayer':
        body += sub('Nguồn XP', 'Data không có công thức Prayer XP: chưa tính XP/s. Bury bones chỉ cho **Prayer Points** '
                    '(currency); prayer tiêu Prayer Points mỗi lượt (xem [prayers](../combat/prayers.md)). Base rate không bật prayer. '
                    'Khi có số đo (XP mỗi Prayer Point), đặt `prayer_xp_per_point` trong `scripts/combat_rates.py`.\n\n'
                    'Prayer Points/giờ của một cách train = Giết/giờ (tab XP/giây của skill khác) × Prayer Points/kill dưới đây; '
                    'JSON có sẵn cột `ppH`.\n')
        seen, out = set(), []
        for r in by_lv[d['milestones'][0]]:
            if r['m'] in seen:
                continue
            seen.add(r['m'])
            out.append({'n': r['name'], 'mlv': r['mlv'], 'pp': fnum(r['ppKill'], 1), 'loc': r['loc']})
        body += sub('Prayer Points mỗi kill', 'Từ guaranteed bones của quái (số lượng TB × Prayer Points khi bury).\n\n'
                    + md_table(out, [('Quái', 'n'), ('Lv', 'mlv'), ('Prayer Points/kill', 'pp'), ('Nơi', 'loc')]))
    elif skill == 'Slayer':
        body += sub('Nguồn XP', 'Data không có công thức Slayer XP (master chỉ có độ dài task và Slayer Coins): chưa tính XP/s. '
                    'Bảng dưới là tốc độ làm task: quái thuộc khu được master giao, master mở ở Slayer ≤ mốc. '
                    'Giờ/task = độ dài task gốc / Giết/giờ (chưa tính đi lại, reroll). Khi có số đo, đặt `slayer_xp_per_hp` '
                    'trong `scripts/combat_rates.py`.\n')
        for L in d['milestones']:
            br, lo = bracket(L)
            out = []
            rs = [r for r in CR.best_stance(br) if r.get('task') and r['task']['slayerLv'] <= L]
            for r in rs:
                t = r['task']
                out.append({**base_row(r), 'ms': t['master'], 'len': t['len'],
                            'h': fnum(t['hTask'], 2) if t.get('hTask') else '∞'})
            cols = [('Quái', 'n'), ('Lv', 'mlv'), ('Master', 'ms'), ('Task', 'len'), ('Stance', 'st'), ('Đồ', 'g'),
                    ('Giết/giờ', 'k'), ('P10–P90', 'kb'), ('Giờ/task', 'h'), ('XP/s P50 từng skill', 'xe'),
                    ('Trúng / bị trúng', 'hit'), ('Máu mất/giờ', 'tk'), ('Food/giờ', 'f'), ('Ammo·rune/giờ', 'c'),
                    ('Chết/giờ', 'dh'), ('Nơi', 'loc')]
            body += sub(f'Mốc {L} (quái lv {lo + 1}–{L})', (gear_block(L, rs) if rs else '')
                        + f'{len(out)} dòng: quái lv {lo + 1}–{L} có task × style, stance giết nhanh nhất.\n\n' + md_table(out, cols))
    txt = '\n'.join(f'- {a}' for a in d['assumptions']) + '\n\n'
    txt += 'Giả định chưa chắc và phân phối gán cho nó (sửa `PRIORS` trong `scripts/combat_rates.py` khi đo được trong game):\n\n'
    txt += md_table(d['priorTable'], [('Giả định', 'n'), ('Phân phối', 'dist'), ('Giá trị dùng (P50)', 'mean')])
    body += sub('Giả định', txt)
    return sec('XP/giây', body)


# ---------------------------------------------------------------- main
def group_of(skill):
    return next(g for g, l in SKILL_GROUPS.items() if skill in l)


def gen_skill(skill):
    unlock = safe(G.skill_unlock, skill, default='') or 'Không (mở sẵn)'
    g = G.guides.get(skill) or {}
    ov = [f'- Nhóm: **{group_of(skill)}**', f'- Điều kiện unlock: {unlock}',
          f'- Level tối đa: {MAX_LEVEL} (bảng XP: [xp-table](../core/xp-table.md))']
    pet_names = [nm(p) for p in objs_of(skill, 'Pets', 'Pet')]
    if pet_names:
        ov.append('- Pet: ' + ', '.join(pet_names))
    text = header(skill, G) + sec('Tổng quan', '\n'.join(ov) + (f'\n\n{g["intro"]}' if g.get('intro') else ''))
    if skill in COMBAT_LINKS:
        body, count = combat_body(skill)
        text += sec('Liên quan trong data', body) + combat_xp_section(skill)
    else:
        body, count = RECIPE_FN[skill](skill)
        title = {'Astrology': 'Constellation & Node', 'Agility': 'Course & Obstacle', 'Hunting': 'Con mồi',
                 'Ranching': 'Động vật & Chuồng', 'Fishing': 'Điểm câu'}.get(skill, 'Recipes / Actions')
        text += sec(title, body) + xp_section(skill)
    mg, ntasks = mastery(skill)
    text += toolbelt(skill) + mg + pets(skill) + shop(skill) + astrology_related(skill) + milestones(skill) + guide(skill)
    text = BBCODE.sub('', text)
    write_md(f'skills/{slug(skill)}.md', text)
    return {'skill': skill, 'unlock': unlock, 'count': count, 'tasks': ntasks, 'pets': ', '.join(pet_names),
            'lines': text.count('\n')}


def main():
    build_milestones()
    info = {s: gen_skill(s) for s in ALL_SKILLS}
    text = header('Skills (25 skill)', G)
    text += ('Mỗi skill có file riêng: recipe/action, toolbelt, Mastery Guild, pet, shop, astrology liên quan, '
             'mốc unlock theo level.\nBảng XP chung: [xp-table](../core/xp-table.md). Combat chi tiết: `../combat/`.\n\n')
    for grp, lst in SKILL_GROUPS.items():
        rows = [{'n': f'[{s}]({slug(s)}.md)', **info[s], 'c': info[s]['count'] or '—'} for s in lst]
        text += sub(grp, md_table(rows, [('Skill', 'n'), ('Điều kiện unlock', 'unlock'), ('Số recipe/action', 'c'),
                                         ('Mastery task', 'tasks'), ('Pet', 'pets')]), 2)
    text += ('\n_Số recipe/action: Hunting = con mồi; Ranching = động vật; Agility = course; Astrology = constellation; '
             'còn lại = recipe._\n')
    write_md('skills/README.md', text)
    print(f'OK: {len(info) + 1} file, {sum(i["lines"] for i in info.values())} dòng skill. '
          f'Cảnh báo: {dict(WARN) or "không"}')
    for s, i in info.items():
        print(s, i['lines'])


if __name__ == '__main__':
    main()
