"""docs/shop/*, docs/progression/{quests,mastery-guild,pets,astrology,unlocks}.md, raw/derived/shop.json"""
import sys, os, re, json
from collections import Counter, OrderedDict, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import (G, ROOT, ALL_SKILLS, write_md, header, md_table, fnum, pct, fmt_ms, humanize, slug, strip, NS)

n = G.name
ITEMS = '../items/README.md'


def bb(s, limit=None):
    """Bỏ BBCode, gộp khoảng trắng."""
    if not s:
        return ''
    s = re.sub(r'\[/?[a-zA-Z]+(?:=[^\]]*)?\]', '', str(s))
    s = re.sub(r'\s+', ' ', s).strip()
    if limit and len(s) > limit:
        s = s[:limit - 1].rstrip() + '…'
    return s


def ordered(objs, cfg_list):
    """Sắp theo Priority trong EntityConfig; phần còn lại giữ thứ tự gốc ở cuối."""
    pr = {e['Id']: e.get('Priority', 0) for e in cfg_list or []}
    pos = {NS + o['Id']: i for i, o in enumerate(objs)}
    return sorted(objs, key=lambda o: (0, pr[NS + o['Id']], pos[NS + o['Id']]) if NS + o['Id'] in pr else (1, 0, pos[NS + o['Id']]))


def reward_str(r):
    r = r or {}
    parts = G.fmt_qty_list(r.get('Items')) + G.fmt_qty_list(r.get('Currencies'), 'Currency') + G.fmt_qty_list(r.get('Currency'), 'Currency')
    return ', '.join(parts)


def skill_link(skill, prefix='../skills/'):
    return f'[{skill}]({prefix}{slug(skill)}.md)'


# ====================== SHOP ======================
cats = ordered(G.all('ShopCategory'), G.config[NS + 'Shop']['Categories'])
subs = ordered(G.all('ShopSubcategory'), G.config[NS + 'Shop']['Subcategories'])
purchases = ordered(G.all('ShopPurchase'), G.config[NS + 'Shop']['Purchases'])
sub_by_ref = {NS + s['Id']: s for s in subs}
by_sub = defaultdict(list)
for p in purchases:
    by_sub[p['Subcategory']].append(p)
subs_of_cat = defaultdict(list)
for s in subs:
    subs_of_cat[s['Category']].append(s)


def buy_limit(p):
    lim = p.get('DefaultBuyLimit') or 0
    s = 'Không giới hạn' if lim == 0 else ('1 lần' if lim == 1 else f'Tối đa {fnum(lim)}')
    if p.get('AllowBulkPurchase'):
        s += ', mua hàng loạt'
    return s


def provides_str(p):
    pv = p.get('Provides') or {}
    parts = G.fmt_qty_list(pv.get('Items')) + G.fmt_qty_list(pv.get('Currencies'), 'Currency')
    b = G.fmt_bonus_str(pv.get('Bonuses'), sep='<br>')
    if b:
        parts.append(b)
    return '<br>'.join(parts)


def req_str(p):
    rq = G.fmt_reqs(p.get('Requirements'))
    dr = G.fmt_reqs(p.get('DisplayRequirements'))
    if dr and dr != rq:
        rq = (rq + '<br>' if rq else '') + f'_(hiển thị: {dr})_'
    return rq


shop_json = []
cat_count = Counter()
for c in cats:
    cref = NS + c['Id']
    skill = c.get('Skill')
    for s in subs_of_cat[cref]:
        for p in by_sub[NS + s['Id']]:
            cat_count[cref] += 1
            pv = p.get('Provides') or {}
            shop_json.append({
                'id': p['Id'], 'name': n(p), 'category': c['Id'], 'subcategory': s['Id'],
                'cost': {'currencies': [{'id': strip(x['Currency']), 'name': n(x['Currency']), 'qty': x['Quantity']} for x in p['Costs'].get('Currencies') or []],
                         'items': [{'id': strip(x['Item']), 'name': n(x['Item']), 'qty': x['Quantity']} for x in p['Costs'].get('Items') or []],
                         'text': G.fmt_cost(p['Costs'])},
                'requirements': G.fmt_reqs(p.get('Requirements')),
                'displayRequirements': G.fmt_reqs(p.get('DisplayRequirements')),
                'description': bb(p.get('Description')),
                'provides': {'items': [{'id': strip(x['Item']), 'name': n(x['Item']), 'qty': x['Quantity']} for x in pv.get('Items') or []],
                             'currencies': [{'id': strip(x['Currency']), 'name': n(x['Currency']), 'qty': x['Quantity']} for x in pv.get('Currencies') or []],
                             'bonuses': G.fmt_bonuses(pv.get('Bonuses'))},
                'buyLimit': p.get('DefaultBuyLimit'), 'bulk': bool(p.get('AllowBulkPurchase')),
            })

total_in_files = 0
for c in cats:
    cref = NS + c['Id']
    fname = slug(c['Id'])
    txt = header(f'Shop – {n(c)}', G, f'Link item: [{"Items"}]({ITEMS}).')
    if bb(c.get('Description')):
        txt += f'{bb(c["Description"])}\n\n'
    if c.get('Skill'):
        txt += f'- Skill gắn kèm: {skill_link(n(c["Skill"]))}\n'
    rq = G.fmt_reqs(c.get('Requirements'))
    txt += f'- Điều kiện mở category: {rq or "không"}\n- Số purchase: {cat_count[cref]}\n\n'
    for s in subs_of_cat[cref]:
        ps = by_sub[NS + s['Id']]
        txt += f'## {n(s)} ({len(ps)})\n\n'
        if bb(s.get('Description')):
            txt += f'{bb(s["Description"])}\n\n'
        rows = [{'name': n(p), 'desc': bb(p.get('Description'), 220), 'cost': G.fmt_cost(p['Costs']) or 'Miễn phí',
                 'req': req_str(p), 'lim': buy_limit(p), 'prov': provides_str(p)} for p in ps]
        total_in_files += len(rows)
        txt += md_table(rows, [('Purchase', 'name'), ('Mô tả', 'desc'), ('Giá', 'cost'), ('Điều kiện', 'req'), ('Giới hạn', 'lim'), ('Nhận được', 'prov')]) + '\n'
    write_md(f'shop/{fname}.md', txt)

# README
cur_rows = [{'name': n(c), 'short': c.get('DisplayNameShort'), 'prio': c.get('DisplayPriority'),
             'use': sum(1 for p in purchases if any(x['Currency'] == NS + c['Id'] for x in p['Costs'].get('Currencies') or []))}
            for c in G.all('Currency')]
req_types = Counter()
for p in purchases:
    for r in p.get('Requirements') or []:
        req_types[humanize(r['Type'])] += 1
txt = header('Shop (cửa hàng)', G, f'Link item: [Items]({ITEMS}).')
txt += ('Shop gồm **Category → Subcategory → Purchase**. Mỗi purchase có giá (Gold, item...), điều kiện mở (Requirements), '
        'giới hạn mua (DefaultBuyLimit; `0` = không giới hạn) và phần thưởng (item, tiền, bonus vĩnh viễn). '
        'Bản thân Shop chỉ mở sau khi đạt điều kiện ở [unlocks.md](../progression/unlocks.md).\n\n')
txt += '## Category\n\n'
rows = [{'name': f'[{n(c)}]({slug(c["Id"])}.md)', 'desc': bb(c.get('Description')),
         'skill': skill_link(n(c['Skill'])) if c.get('Skill') else '', 'req': G.fmt_reqs(c.get('Requirements')),
         'subs': len(subs_of_cat[NS + c['Id']]), 'cnt': cat_count[NS + c['Id']]} for c in cats]
txt += md_table(rows, [('Category', 'name'), ('Mô tả', 'desc'), ('Skill', 'skill'), ('Điều kiện mở', 'req'), ('Subcategory', 'subs'), ('Purchase', 'cnt')])
txt += f'\nTổng: {len(cats)} category, {len(subs)} subcategory, {sum(cat_count.values())} purchase.\n\n## Tiền tệ\n\n'
txt += md_table(cur_rows, [('Currency', 'name'), ('Viết tắt', 'short'), ('Số purchase dùng làm giá', 'use')])
txt += '\nCurrency khác Gold chủ yếu kiếm từ Slayer (Slayer Coins) hoặc Prayer. Một số purchase thu bằng item (bar, token...) thay cho tiền.\n\n'
txt += '## Cách unlock purchase\n\nSố purchase theo loại điều kiện (một purchase có thể có nhiều điều kiện):\n\n'
txt += md_table([{'t': k, 'c': v} for k, v in req_types.most_common()], [('Loại điều kiện', 't'), ('Số purchase', 'c')])
nreq = sum(1 for p in purchases if not p.get('Requirements'))
txt += (f'\n- {nreq} purchase không có điều kiện (mua ngay nếu đủ giá).\n'
        '- Nhiều upgrade xếp thành chuỗi: purchase sau yêu cầu đã mua purchase trước (loại `Shop Purchase`).\n'
        '- Cột "Điều kiện" trong từng file có thể kèm `_(hiển thị: ...)_` khi DisplayRequirements khác Requirements.\n')
write_md('shop/README.md', txt)
os.makedirs(os.path.join(ROOT, 'raw/derived'), exist_ok=True)
with open(os.path.join(ROOT, 'raw/derived/shop.json'), 'w', encoding='utf-8') as f:
    json.dump(shop_json, f, ensure_ascii=False, indent=1)

# ====================== QUESTS ======================
quests = ordered(G.all('Quest'), G.config[NS + 'Quests']['Quests'])
qcats = G.all('QuestCategory')
qtxt = header('Quest', G, f'Link item: [Items]({ITEMS}).')
qtxt += ('Quest do NPC giao; mỗi quest gồm nhiều **bước (step)**, mỗi bước có các **task** theo thứ tự: '
         'goal (hành động cần làm, ×số lần), cost (item phải nộp), condition (điều kiện kèm). '
         'Yêu cầu hiển thị trong game chia **bắt buộc / khuyến nghị**.\n\n')
qtxt += md_table([{'c': n(c), 'k': sum(1 for q in quests if q['Category'] == NS + c['Id']),
                   'r': G.fmt_reqs(c.get('Requirements'))} for c in qcats], [('Category', 'c'), ('Số quest', 'k'), ('Điều kiện', 'r')]) + '\n'


def fmt_visual(lst):
    out = []
    if isinstance(lst, dict):
        lst = [lst]
    for v in lst or []:
        parts = []
        if v.get('Conditions'):
            parts.append(G.fmt_reqs(v['Conditions'], sep=', '))
        parts += [bb(x) for x in v.get('CustomConditions') or []]
        if parts:
            out.append(' · '.join(parts))
    return out


for c in qcats:
    cq = [q for q in quests if q['Category'] == NS + c['Id']]
    if not cq:
        continue
    qtxt += f'## {n(c)} ({len(cq)})\n\n'
    for q in cq:
        qn = n(q)
        if qn == q['Id'] and ' - ' in (q.get('Description') or ''):
            qn = f'{q["Description"].split(" - ", 1)[0]} ({q["Id"]})'
        qtxt += f'### {qn}\n\n'
        npcs = []
        for st in q['Steps']:
            for d in st.get('Dialogue') or []:
                npc = d.get('Npc')
                if npc and strip(npc) not in ('System', 'Player') and npc not in npcs:
                    npcs.append(npc)
        for d in q.get('CompletionDialogue') or []:
            npc = d.get('Npc')
            if npc and strip(npc) not in ('System', 'Player') and npc not in npcs:
                npcs.append(npc)
        desc = bb(q.get('Description'))
        if desc:
            qtxt += f'{desc}\n\n'
        if npcs:
            qtxt += f'- NPC: {", ".join(n(x) for x in npcs)}\n'
        rq = G.fmt_reqs(q.get('Requirements'))
        if rq:
            qtxt += f'- Điều kiện mở: {rq}\n'
        dr = G.fmt_reqs(q.get('DisplayRequirements'))
        if dr and dr != rq:
            qtxt += f'- Điều kiện hiển thị: {dr}\n'
        vr = fmt_visual(q.get('VisualOnlyRequiredRequirements'))
        vc = fmt_visual(q.get('VisualOnlyRecommendedRequirements'))
        if vr:
            qtxt += '- Yêu cầu bắt buộc: ' + '; '.join(vr) + '\n'
        if vc:
            qtxt += '- Khuyến nghị: ' + '; '.join(vc) + '\n'
        rw = q.get('Rewards') or {}
        rs = reward_str(rw)
        if rw.get('CustomRewards'):
            rs += (' · ' if rs else '') + bb(rw['CustomRewards'])
        qtxt += f'- Phần thưởng: {rs or "không"}\n\n'
        for i, st in enumerate(q['Steps'], 1):
            qtxt += f'**Bước {i}**: {bb(st.get("Description"))}\n\n'
            for t in st.get('TasksInOrder') or []:
                bits = [G.fmt_req(g) for g in t.get('Goals') or []]
                cost = G.fmt_cost(t.get('Costs'))
                if cost:
                    bits.append(f'nộp {cost}')
                cg = G.fmt_reqs(t.get('ConditionGoals'), sep=', ')
                line = ' + '.join(bits) if bits else '(không có goal)'
                if cg:
                    line += f' _(điều kiện: {cg})_'
                qtxt += f'- {line}\n'
            qtxt += '\n'
write_md('progression/quests.md', qtxt)

# ====================== MASTERY GUILD ======================
mcats = G.all('MasteryGuildCategory')
mcat_pts = {NS + c['Id']: c['BasePoints'] for c in mcats}
tasks_by_id = {NS + t['Id']: t for t in G.all('MasteryGuildTask')}
ranks_by_id = {NS + r['Id']: r for r in G.all('MasteryGuildRank')}
bonus_by_id = {NS + b['Id']: b for b in G.all('MasteryGuildBonus')}
skill_rows, thr_set, bonus_rows = [], {}, []
cat_task_count = Counter()
for sk in ALL_SKILLS:
    cfg = G.config.get(NS + sk) or {}
    rk = [ranks_by_id[e['Id']] for e in cfg.get('MasteryGuildRanks') or []]
    ts = [tasks_by_id[e['Id']] for e in cfg.get('MasteryGuildTasks') or []]
    for t in ts:
        cat_task_count[t['Category']] += 1
    total = sum(mcat_pts.get(t['Category'], 0) for t in ts)
    thr_set[sk] = tuple(r['PointPercentRequired'] for r in rk)
    skill_rows.append({'s': skill_link(sk, '../skills/'), 'rk': len(rk), 'tk': len(ts), 'pts': total,
                       'last': n(rk[-1]) if rk else '', 'bn': len(cfg.get('MasteryGuildBonuses') or [])})
    for e in cfg.get('MasteryGuildBonuses') or []:
        b = bonus_by_id[e['Id']]
        rank_ref = next((r['Data'].get('Rank') for r in b.get('Requirements') or [] if r['Type'].endswith('MasteryGuildRank')), None)
        rw = b.get('Rewards') or {}
        txt_b = '; '.join(filter(None, [G.fmt_bonus_str(rw.get('Bonuses')), reward_str(rw), bb(b.get('CustomDescription'))]))
        bonus_rows.append({'s': sk, 'rank': n(rank_ref) if rank_ref else '', 'b': txt_b})
same = len(set(thr_set.values())) == 1
mtxt = header('Mastery Guild', G, f'Link skill: [skills](../skills/README.md).')
mtxt += ('## Cách hoạt động\n\n'
         'Mỗi skill có một **Guild** với danh sách **task** (làm hành động X lần). Hoàn thành task nhận điểm = `BasePoints` của '
         'độ khó (category). Rank của guild tính theo **% tổng điểm** của skill đó; đạt rank mới thì mở **bonus** (xem bảng cuối). '
         'Chi tiết task từng skill nằm ở trang skill tương ứng.\n\n## Độ khó task\n\n')
mtxt += md_table([{'c': n(c), 'p': c['BasePoints'], 'k': cat_task_count[NS + c['Id']]} for c in mcats],
                 [('Category', 'c'), ('BasePoints', 'p'), ('Số task (25 skill)', 'k')]) + '\n## Ngưỡng rank\n\n'
if same:
    th = next(iter(thr_set.values()))
    ex = next(iter(ranks_by_id.values()))
    mtxt += 'Ngưỡng % điểm giống nhau ở cả 25 skill:\n\n'
    mtxt += md_table([{'i': i, 'p': pct(v, 3)} for i, v in enumerate(th, 1)], [('Rank #', 'i'), ('% tổng điểm cần', 'p')]) + '\n'
else:
    mtxt += 'Ngưỡng khác nhau giữa các skill:\n\n'
    mtxt += md_table([{'s': s, 't': ', '.join(pct(v, 3) for v in t)} for s, t in thr_set.items()], [('Skill', 's'), ('Ngưỡng', 't')]) + '\n'
mtxt += '## Tổng hợp theo skill\n\n'
mtxt += md_table(skill_rows, [('Skill', 's'), ('Rank', 'rk'), ('Task', 'tk'), ('Tổng điểm', 'pts'), ('Rank cuối', 'last'), ('Bonus', 'bn')])
mtxt += '\n## Bonus theo rank\n\n' + md_table(bonus_rows, [('Skill', 's'), ('Rank đạt', 'rank'), ('Phần thưởng', 'b')])
write_md('progression/mastery-guild.md', mtxt)

# ====================== PETS ======================
pet_rows = []
pets = G.all('Pet')
cfg_pet_order = {}
for sk in ALL_SKILLS:
    for e in (G.config.get(NS + sk) or {}).get('Pets') or []:
        cfg_pet_order[e['Id']] = sk
for p in pets:
    tr, gl = p.get('Trigger'), p.get('Goal')
    d = (tr or {}).get('Data') or {}
    ent = (d.get('Component') or {}).get('Entity')
    sk = cfg_pet_order.get(NS + p['Id']) or (strip(ent) if ent else '')
    how = ''
    if tr:
        how = f'Mỗi action: tỉ lệ ≈ XP nhận / {fnum(d["ScaleFactor"])}' if tr['Type'].endswith('ChancePerExperience') and d.get('ScaleFactor') else G.fmt_req(tr)
        if d.get('Chance'):
            how += f' (chance {pct(d["Chance"], 4)})'
        if d.get('Conditions'):
            how += ' [' + G.fmt_reqs(d['Conditions'], ', ') + ']'
    if gl:
        how += (' · ' if how else '') + 'Goal: ' + G.fmt_req(gl)
    pet_rows.append({'name': n(p), 'skill': skill_link(sk) if sk in ALL_SKILLS else (n(ent) if ent else ''), 'how': how,
                     'sf': fnum(d.get('ScaleFactor')) if d else '', 'bonus': G.fmt_bonus_str(p.get('Bonuses'), '<br>'),
                     'desc': bb(p.get('Description'))})
ptxt = header('Pet', G)
ptxt += ('Pet nhận **ngẫu nhiên khi train skill** (trigger `Chance Per Experience`): mỗi action xong, tỉ lệ nhận ≈ '
         '`XP của action đó / ScaleFactor`. Ví dụ ScaleFactor 13,034,431 (= XP level 99): trung bình cần ~13M XP skill đó mới ra pet, '
         'action XP càng lớn thì tỉ lệ mỗi lần càng cao. Pet có bonus vĩnh viễn khi sở hữu.\n\n')
ptxt += md_table(pet_rows, [('Pet', 'name'), ('Skill', 'skill'), ('Cách nhận', 'how'), ('ScaleFactor', 'sf'), ('Bonus', 'bonus'), ('Mô tả', 'desc')])
ptxt += f'\nTổng: {len(pets)} pet.\n'
write_md('progression/pets.md', ptxt)

# ====================== ASTROLOGY ======================
EV_TYPES = ['AstrologyObservationEvent', 'AstrologyItemEvent', 'AstrologyTableEvent', 'AstrologyBonusesEvent']
events = {}
for t in EV_TYPES:
    for e in G.all(t):
        events[NS + e['Id']] = (t, e)


def ev_name(ref):
    t = events.get(ref)
    return n(t[1]) if t else n(ref)


def ev_detail(ref, depth=0):
    t, e = events[ref]
    if t == 'AstrologyObservationEvent':
        return bb(e.get('Observation')) + (f' · mở: {bb(e["UnlockText"])}' if e.get('UnlockText') else '')
    if t == 'AstrologyItemEvent':
        return f'Sighting: {n(e["Item"])} ×{fnum(e.get("BaseQuantity"))} (+{fnum(e.get("LevelScalingQuantity"))}/level) – {bb(e.get("SightingText"))}'
    if t == 'AstrologyBonusesEvent':
        return G.fmt_bonus_str(e.get('Bonuses'), '; ')
    # table
    subs_ = e.get('Events') or []
    tot = sum(x['Weight'] for x in subs_) or 1
    nothing = [x for x in subs_ if strip(x['Event']).startswith('Nothing')]
    out = []
    if nothing:
        out.append(f'{len(nothing)} observation không hiệu ứng ({pct(sum(x["Weight"] for x in nothing) / tot, 1)})')
    for x in subs_:
        if x in nothing:
            continue
        sub = x['Event']
        det = ev_detail(sub, depth + 1) if sub in events and events[sub][0] != 'AstrologyTableEvent' else ''
        out.append(f'**{ev_name(sub)}** ({pct(x["Weight"] / tot, 1)}){": " + det if det else ""}')
    return '<br>'.join(out)


def ev_row(ref):
    t, e = events[ref]
    kind = n(e['EventType']) if e.get('EventType') else ''
    return {'n': n(e), 'k': kind, 'c': pct(e.get('Chance'), 4), 'rq': G.fmt_reqs(e.get('Requirements')), 'd': ev_detail(ref)}


EV_COLS = [('Event', 'n'), ('Loại', 'k'), ('Chance', 'c'), ('Điều kiện', 'rq'), ('Nội dung', 'd')]
atxt = header('Astrology (tổng quan)', G, f'Chi tiết skill: [Astrology](../skills/astrology.md). Link item: [Items]({ITEMS}).')
atxt += ('Mỗi **constellation** cho XP + Knowledge theo interval. Knowledge tích luỹ sẽ mở lần lượt **minor node** (bonus nhỏ, chung cho 16 node) '
         'và **major node** (sau mỗi nhóm minor). Mỗi lần quan sát còn roll **event** (Observation/Sighting/Rare/Quest). '
         'Major node đứng sau mỗi `MinorNodesPerMajorNode` minor trong thứ tự sao.\n\n')
const = ordered(G.all('AstrologyConstellation'), G.config[NS + 'Astrology']['Constellations'])
nodes = {NS + x['Id']: x for x in G.all('AstrologyNode')}
used_ev = set()
for c in const:
    atxt += f'## {n(c)}\n\n'
    atxt += f'- Yêu cầu: {G.fmt_reqs(c.get("Requirements")) or "không"}\n'
    if c.get('SecondaryRequirements'):
        atxt += f'- Yêu cầu phụ: {G.fmt_reqs(c["SecondaryRequirements"])}\n'
    if c.get('DisplayRequirements'):
        atxt += f'- Hiển thị: {G.fmt_reqs(c["DisplayRequirements"])}\n'
    atxt += (f'- Base XP {fnum(c["BaseExperience"])} · interval {fmt_ms(c["BaseInterval"])} · Knowledge {fnum(c["BaseKnowledge"])} mỗi lần\n'
             f'- Skill liên quan: {", ".join(skill_link(n(e)) for e in c.get("Entities") or []) or "không"}\n')
    pm = G.fmt_bonus_str(c.get('PerMinorNodeBonuses'))
    if pm:
        atxt += f'- Mỗi minor node mở: {pm}\n'
    atxt += '\n'
    ku = c.get('MinorNodeUnlockKnowledge') or []
    rows = []
    for i, ref in enumerate(c['MinorNodes']):
        nd = nodes[ref]
        rows.append({'n': nd['DisplayName'] if 'Minor' in nd['DisplayName'] else f'Minor {nd["DisplayName"]}', 'k': fnum(ku[i]) if i < len(ku) else '', 'u': G.fmt_reqs(nd.get('UnlockRequirements')),
                     'b': G.fmt_bonus_str(nd.get('Bonuses'), '<br>'), 'd': bb(nd.get('Description'))})
    for ref in c['MajorNodes']:
        nd = nodes[ref]
        rows.append({'n': nd['DisplayName'] if 'Major' in nd['DisplayName'] else f'Major {nd["DisplayName"]}', 'k': '', 'u': G.fmt_reqs(nd.get('UnlockRequirements')),
                     'b': G.fmt_bonus_str(nd.get('Bonuses'), '<br>'), 'd': bb(nd.get('Description'))})
    atxt += md_table(rows, [('Node', 'n'), ('Knowledge mở', 'k'), ('Điều kiện thêm', 'u'), ('Bonus', 'b'), ('Mô tả', 'd')]) + '\n'
    evs = [e for e in c.get('Events') or [] if e in events]
    used_ev.update(evs)
    if evs:
        atxt += '**Event của constellation**\n\n' + md_table([ev_row(e) for e in evs], EV_COLS) + '\n'
atxt += '## Event chung (không gắn constellation)\n\n'
refd = set(used_ev)
for r in list(used_ev):
    if events[r][0] == 'AstrologyTableEvent':
        refd.update(x['Event'] for x in events[r][1].get('Events') or [])
free = [r for r in events if r not in refd]
for r in list(free):
    if events[r][0] == 'AstrologyTableEvent':
        refd.update(x['Event'] for x in events[r][1].get('Events') or [])
free = [r for r in events if r not in refd]
atxt += md_table([ev_row(r) for r in free], EV_COLS)
write_md('progression/astrology.md', atxt)

# ====================== UNLOCKS ======================
utxt = header('Unlock chung (ngoài skill)', G, f'Link: [Shop](../shop/README.md) · [Items]({ITEMS}).')
utxt += '## Slot trang bị (EquipmentSlot)\n\n' + md_table(
    [{'n': n(s), 'f': n(s['FitsType']), 'u': G.fmt_reqs(s.get('UnlockRequirements')) or 'Mở sẵn'} for s in G.all('EquipmentSlot')],
    [('Slot', 'n'), ('Loại item', 'f'), ('Mở khi', 'u')]) + '\n'
utxt += '## Loadout\n\n' + md_table(
    [{'n': n(s), 'u': G.fmt_reqs(s.get('UnlockRequirements')) or 'Mở sẵn'} for s in G.all('LoadoutSlot')], [('Loadout', 'n'), ('Mở khi', 'u')]) + '\n'
utxt += '## Slot Prayer\n\n' + md_table(
    [{'n': humanize(s['Id']), 'f': n(s['FitsType']), 'u': G.fmt_reqs(s.get('UnlockRequirements')) or 'Mở sẵn'} for s in G.all('PrayerSlot')],
    [('Slot', 'n'), ('Loại', 'f'), ('Mở khi', 'u')]) + '\n'
# Toolbelt
tb = G.all('ToolbeltSlot')
ttype = {NS + t['Id']: t for t in G.all('ToolbeltSlotType')}
by_cat = Counter()
free_n = 0
grp = defaultdict(list)
for s in tb:
    ty = ttype.get(s['FitsType'])
    cat = n(ty['Category']) if ty and ty.get('Category') else '(khác)'
    by_cat[cat] += 1
    rq = G.fmt_reqs(s.get('UnlockRequirements'))
    if rq:
        grp[rq].append(n(s))
    else:
        free_n += 1
utxt += f'## Toolbelt\n\n{len(tb)} slot (kiểu {len(ttype)}). Mỗi slot chứa 1 loại tool/utility của một skill; phần lớn mở bằng shop purchase.\n\n'
utxt += md_table([{'c': k, 'v': v} for k, v in by_cat.most_common()], [('Nhóm', 'c'), ('Số slot', 'v')])
utxt += f'\nMở sẵn: {free_n} slot. Còn lại nhóm theo điều kiện mở:\n\n'
utxt += md_table([{'r': k, 'c': len(v), 's': ', '.join(v[:6]) + (' …' if len(v) > 6 else '')} for k, v in sorted(grp.items(), key=lambda kv: -len(kv[1]))],
                 [('Điều kiện', 'r'), ('Số slot', 'c'), ('Slot (ví dụ)', 's')]) + '\n'
# Bank
bank_cat = [c for c in cats if c['Id'] == 'BankSlots']
utxt += '## Bank (từ shop)\n\n'
if bank_cat:
    rows = []
    for s in subs_of_cat[NS + 'BankSlots']:
        for p in by_sub[NS + s['Id']]:
            rows.append({'n': n(p), 'c': G.fmt_cost(p['Costs']), 'r': req_str(p), 'p': provides_str(p)})
    utxt += md_table(rows, [('Purchase', 'n'), ('Giá', 'c'), ('Điều kiện', 'r'), ('Nhận được', 'p')]) + '\n'
# Navigation
nav = []
for t in ('SimpleNavigationOption', 'SkillNavigationOption', 'LegacySkillNavigationOption', 'BankNavigationOption',
          'CombatNavigationOption', 'QuestsNavigationOption', 'ShopNavigationOption'):
    for o in G.all(t):
        nav.append({'t': t.replace('NavigationOption', ''), 'n': n(o), 'd': bb(o.get('Description'), 100),
                    'r': G.fmt_reqs(o.get('Requirements')) or 'Mở sẵn'})
utxt += ('## Menu điều hướng – khi nào mở\n\n'
         'Skill mới ("Skill") và skill combat ("LegacySkill") mở theo điều kiện dưới đây; menu Bank/Combat/Quests/Shop cũng vậy.\n\n')
utxt += md_table(nav, [('Loại', 't'), ('Menu', 'n'), ('Mô tả', 'd'), ('Điều kiện mở', 'r')]) + '\n'
# Rare events
rare = G.all('RareBonusesEvent')
rrows = []
for e in rare:
    cons = '; '.join(G.fmt_req(x) for x in e.get('ConsumesOn') or [])
    rrows.append({'n': n(e), 'c': pct(e.get('Chance'), 4), 'r': G.fmt_reqs(e.get('Requirements')), 'b': G.fmt_bonus_str(e.get('Bonuses'), '<br>'),
                  'ch': e.get('Charges'), 'co': cons})
utxt += '## Rare event (bonus tạm thời)\n\nBonus tạm theo số charge, tiêu hao mỗi khi rare timer của skill kích hoạt.\n\n'
utxt += md_table(rrows, [('Event', 'n'), ('Chance', 'c'), ('Điều kiện', 'r'), ('Bonus', 'b'), ('Charges', 'ch'), ('Tiêu hao khi', 'co')])
write_md('progression/unlocks.md', utxt)

print('shop purchases in files:', total_in_files, '| quests', len(quests), '| pets', len(pets), '| constellations', len(const))
