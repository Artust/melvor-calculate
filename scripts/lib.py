"""Thư viện dùng chung: load game data, resolve ref, render requirement/bonus/cost, viết Markdown.

Dùng: from lib import G  (G = singleton đã load)
"""
import json, os, re, math, functools

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
NS = 'MelvorBase:'

SKILL_GROUPS = {
    'Gathering': ['Woodcutting', 'Fishing', 'Mining', 'Thieving', 'Farming', 'Ranching', 'Hunting', 'Astrology', 'Agility'],
    'Artisan': ['Firemaking', 'Cooking', 'Smithing', 'Crafting', 'Fletching', 'Runecrafting', 'Beastcrafting', 'Herblore'],
    'Combat': ['Attack', 'Strength', 'Defence', 'Hitpoints', 'Ranged', 'Magic', 'Prayer', 'Slayer'],
}
ALL_SKILLS = [s for g in SKILL_GROUPS.values() for s in g]
MAX_LEVEL = 99  # Early Access cap


def strip(ref):
    return ref.split(':', 1)[1] if isinstance(ref, str) and ':' in ref else ref


def humanize(s):
    s = strip(s) or ''
    s = re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', s)
    return s.replace('_', ' ').strip()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', humanize(s).lower()).strip('-')


def fnum(v, dec=2):
    """Số gọn: 1000 → 1,000; 0.5 → 0.5."""
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'yes' if v else 'no'
    if isinstance(v, (int, float)):
        if float(v).is_integer():
            return f'{int(v):,}'
        return f'{v:,.{dec}f}'.rstrip('0').rstrip('.')
    return str(v)


def pct(v, dec=2):
    return '' if v is None else fnum(v * 100, dec) + '%'


def fmt_ms(ms):
    """Interval ms → giây/phút/giờ."""
    if ms is None:
        return ''
    s = ms / 1000
    if s < 60:
        return fnum(s) + 's'
    if s < 3600:
        return fnum(s / 60) + 'm'
    if s < 86400:
        return fnum(s / 3600) + 'h'
    return fnum(s / 86400) + 'd'


def xp_for_level(level):
    """Công thức XP kiểu Melvor/RS; kiểm: level 99 = 13,034,431 (khớp ScaleFactor trong data)."""
    pts = 0
    for i in range(1, level):
        pts += math.floor(i + 300 * 2 ** (i / 7))
    return math.floor(pts / 4)


class Game:
    def __init__(self):
        with open(os.path.join(ROOT, 'raw/game-data.json'), encoding='utf-8') as f:
            self.d = json.load(f)
        self.build = self.d['build']
        self.version = self.d['gameVersion']
        g = self.d['game']
        self.objs = g['Objects']                    # type -> list[obj]
        self.config = g['EntityConfig']              # 'MelvorBase:Skill' -> config
        self.monsters = self.d['monsters']['enemies']  # ref -> computed stats
        self.guides = self.d['guides']['skills']
        self.idx = {}                                # (type, ref) -> obj
        self.by_ref = {}                             # ref -> [(type, obj)]
        for t, lst in self.objs.items():
            for o in lst or []:
                ref = NS + o['Id']
                self.idx[(t, ref)] = o
                self.by_ref.setdefault(ref, []).append((t, o))
        # Tên entity (skill, Combat, Shop...)
        self.entity_names = {}
        for t in ('LegacySkillNavigationOption', 'SkillNavigationOption', 'BankNavigationOption',
                  'CombatNavigationOption', 'QuestsNavigationOption', 'ShopNavigationOption'):
            for o in self.objs.get(t) or []:
                ent = o.get('Entity') or o.get('Bank') or o.get('Combat') or o.get('Quests') or o.get('Shop')
                if ent and isinstance(o.get('DisplayName'), str):
                    self.entity_names.setdefault(ent, o['DisplayName'])
        # Template modifier
        self.comp_desc = {}
        for m in g['ComponentModifierDescriptions']:
            st = m['Key']['Stat']
            key = (st['StatsType'], st['Name'])
            combo = frozenset(m['Key'].get('LocalContextObjectCombination') or [])
            self.comp_desc.setdefault(key, []).append((combo, m['TemplateString']))
        self.glob_desc = {m['StatGroup']: m['TemplateString'] for m in g['GlobalModifierDescriptions']}

    # ---------- lookup ----------
    def get(self, typ, ref):
        return self.idx.get((typ, ref if ':' in str(ref) else NS + str(ref)))

    def all(self, typ):
        return self.objs.get(typ) or []

    # Gợi ý type theo tên field: ref trùng Id giữa các type (vd 'Normal' = DamageType và FiremakingBonfire)
    HINTS = {'Style': 'CombatStyle', 'PlayerCombatStyle': 'CombatStyle', 'CombatStyle': 'CombatStyle',
             'Stance': 'AttackStance', 'PlayerStance': 'AttackStance', 'AttackStance': 'AttackStance',
             'Enemy': 'Enemy', 'Item': 'Item', 'Product': 'Item', 'Area': 'CombatArea', 'Dungeon': 'Dungeon',
             'Quest': 'Quest', 'Pet': 'Pet', 'ShopPurchase': 'ShopPurchase', 'Rank': 'MasteryGuildRank',
             'DamageType': 'DamageType', 'Element': 'Element', 'Spell': 'MagicSpell', 'Prayer': 'Prayer',
             'CombatStat': 'CombatStat', 'CombatLevel': 'CombatLevel', 'Currency': 'Currency',
             'Recipe': 'Recipe', 'Effect': 'Effect', 'Category': 'Category', 'Subcategory': 'Subcategory',
             'Constellation': 'AstrologyConstellation', 'Technique': 'AgilityTechnique', 'Course': 'AgilityCourse',
             'Animal': 'Animal', 'Species': 'HuntingAnimalSpecies', 'TrapType': 'HuntingTrapType',
             'Tool': 'HuntingTool', 'Master': 'SlayerMaster', 'AmmoType': 'AmmoType', 'Rune': 'Item',
             'TargetType': 'ThievingRecipeType', 'RecipeType': 'ThievingRecipeType', 'Event': 'Event'}
    # Khi không có gợi ý: tránh các type ít khi là ý định
    LOW = ('FiremakingBonfire', 'FarmingRecipe', 'EntityPage', 'MusicTrack', 'AstrologyStarNode')

    def find(self, ref, hint=None):
        """Object ứng với ref; hint = tên type hoặc hậu tố type (Recipe/Effect/Category…)."""
        r = self.by_ref.get(ref)
        if not r:
            return None
        if len(r) > 1:
            h = self.HINTS.get(hint, hint)
            if h:
                for t, o in r:
                    if t == h:
                        return o
                for t, o in r:
                    if t.endswith(h):
                        return o
            for t, o in r:
                if t not in self.LOW:
                    return o
        return r[0][1]

    def type_of(self, ref):
        r = self.by_ref.get(ref)
        return r[0][0] if r else None

    def name(self, x, plural=False, hint=None):
        if x is None:
            return ''
        if isinstance(x, dict):
            if 'Singular' in x or 'Plural' in x:
                return x.get('Plural' if plural else 'Singular') or x.get('Singular') or ''
            if 'Entity' in x:
                return self.entity_name(x['Entity'])
            if 'DisplayName' in x:
                return x['DisplayName'] if isinstance(x['DisplayName'], str) else self.name(x['DisplayName'], plural)
            if 'Id' in x:
                return humanize(x['Id'])
            return ''
        if isinstance(x, str):
            if ':' not in x:  # tên hiển thị sẵn hoặc Id trần
                return self.name(NS + x, plural, hint) if NS + x in self.by_ref else x
            if x in self.entity_names:
                return self.entity_names[x]
            o = self.find(x, hint)
            if o is not None:
                dn = o.get('DisplayName')
                if isinstance(dn, str) and dn:
                    return dn
                if dn:
                    return self.name(dn, plural)
                if o.get('TrackName'):
                    return o['TrackName']
            return humanize(x)
        return str(x)

    def entity_name(self, ent):
        return self.entity_names.get(ent) or humanize(ent)

    def item_name(self, ref):
        return self.name(ref)

    # ---------- cost / reward ----------
    def fmt_qty_list(self, lst, key='Item'):
        out = []
        for e in lst or []:
            if e.get('Quantity') == 0:  # placeholder trong data
                continue
            q = e.get('Quantity')
            lo, hi = e.get('MinQuantity'), e.get('MaxQuantity')
            n = self.name(e.get(key) or e.get('Currency'))
            if q is not None:
                s = f'{fnum(q)} {n}' if key == 'Currency' or e.get('Currency') else f'{fnum(q)}× {n}'
            elif lo is not None:
                s = f'{fnum(lo)}–{fnum(hi)}× {n}' if hi not in (None, lo) else f'{fnum(lo)}× {n}'
            else:
                s = n
            if e.get('Chance') not in (None, 1):
                s += f' ({pct(e["Chance"], 3)})'
            out.append(s)
        return out

    def fmt_cost(self, c):
        """{Items, Currencies} hoặc {Currency, Quantity} → chuỗi."""
        if not c:
            return ''
        if isinstance(c.get('Currency'), str):  # 1 currency: {Currency, Quantity} hoặc {Currency, Min/MaxQuantity}
            return ', '.join(self.fmt_qty_list([c], 'Currency'))
        parts = self.fmt_qty_list(c.get('Currencies'), 'Currency') + self.fmt_qty_list(c.get('Items'))
        if isinstance(c.get('Currency'), list) and c['Currency']:
            parts += self.fmt_qty_list(c['Currency'], 'Currency')
        return ', '.join(parts)

    # ---------- requirement ----------
    def fmt_req(self, r):
        t = strip(r.get('Type', ''))
        d = r.get('Data') or {}
        nm = self.name
        f = {
            'ShopPurchase': lambda: f'Mua shop "{nm(d["ShopPurchase"])}"' + (f' ×{d["Amount"]}' if d.get('Amount', 1) != 1 else ''),
            'QuestComplete': lambda: f'Hoàn thành quest "{nm(d["Quest"])}"',
            'QuestStepActive': lambda: f'Đang ở bước {d.get("Step", 0) + 1} quest "{nm(d["Quest"])}"',
            'MasteryGuildRank': lambda: f'Mastery Guild rank "{nm(d["Rank"])}"',
            'SlayerMasterStatistic': lambda: f'{humanize(d["Statistic"])} ({nm(d.get("Master"))}) ≥ {fnum(d.get("Value"))}',
            'DungeonStatistic': lambda: f'{humanize(d["Statistic"])} {nm(d.get("Dungeon"))} ≥ {fnum(d.get("Value"))}',
            'EnemyStatistic': lambda: f'{humanize(d["Statistic"])} {nm(d.get("Enemy"))} ≥ {fnum(d.get("Value"))}',
            'AgilityTechniqueLevel': lambda: f'Agility technique {nm(d["Technique"])} {d.get("Level")}',
            'AgilityNumTechniquesLevel': lambda: f'{d.get("NumTechniques")} technique Agility đạt level {d.get("Level")}',
            'PetUnlocked': lambda: f'Có pet {nm(d["Pet"])}',
            'DemoLocked': lambda: 'Khoá trong bản demo',
            'OnAttack': lambda: {'OnHit': 'khi đánh trúng', 'OnFirstAttackHit': 'khi đòn đầu trúng', 'OnMiss': 'khi đánh trượt',
                                 'OnAttack': 'khi tấn công'}.get(d.get('Type'), 'khi tấn công (' + humanize(d.get('Type')) + ')'),
            'WhenAttacked': lambda: {'WhenHit': 'khi bị đánh trúng', 'WhenMissed': 'khi né được'}.get(d.get('Type'), 'khi bị tấn công (' + humanize(d.get('Type')) + ')'),
            'AtStartOfFight': lambda: 'đầu trận',
            'OnDeath': lambda: 'khi chết',
            'CharacterTurnEnded': lambda: 'cuối mỗi lượt',
            'CharacterFightStarted': lambda: 'khi bắt đầu trận',
            'AttackTurn': lambda: f'lượt tấn công của {"quái" if "Enemy" in str(d.get("Character")) else "người chơi"}',
            'FoodEaten': lambda: 'khi ăn' + (' (auto-eat)' if d.get('IsAutoEat') else ''),
            'Level': lambda: f'{self.entity_name(d["Component"]["Entity"])} {d.get("Level")}' if 'Component' in d else f'theo level {self.entity_name((d.get("Experience") or {}).get("Entity"))}',
            'EquipmentItemEquipped': lambda: f'Đang trang bị {nm(d.get("Item"), hint="Item")}',
            'ToolbeltItemEquipped': lambda: f'Toolbelt có {nm(d.get("Item"))}',
            'CharacterUsingCombatStyle': lambda: f'Dùng style {nm(d.get("Style"), hint="CombatStyle")}',
            'CharacterUsingStance': lambda: f'Dùng stance {nm(d.get("Stance"), hint="AttackStance")}',
            'FightingSlayerTask': lambda: 'Đang làm Slayer task',
            'CombatInArea': lambda: f'Đang đánh ở {(nm(d["Area"], hint="CombatArea") if d.get("Area") else nm(d.get("Category"), hint="CombatAreaCategory"))}',
            'EnemyCombatLevelCondition': lambda: f'Quái combat lv {d.get("MinCombatLevel") or 0}–{d.get("MaxCombatLevel") or "∞"}',
            'AstrologyMajorNodeUnlockCount': lambda: f'{d.get("Count")} major node {nm(d.get("Constellation"))}',
            'AstrologyMinorNodeUnlockCount': lambda: f'{d.get("Count")} minor node {nm(d.get("Constellation"))}',
            'AstrologyMajorNodeUnlocked': lambda: f'Mở major node {nm(d.get("MajorNode"))}',
        }.get(t)
        if f is None and 'Statistic' in d and 'Value' in d:  # mọi loại *Statistic: "<stat>: <đối tượng> ≥ N"
            tgt = [self._val(v, k) for k, v in d.items()
                   if k not in ('Statistic', 'Value', 'IsOr', 'Component') and isinstance(v, str)]
            stat = humanize(d['Statistic']).replace(' Statistic', '')
            return f'{stat}{": " + ", ".join(tgt) if tgt else ""} ≥ {fnum(d["Value"])}'
        try:
            s = f() if f else None
        except (KeyError, TypeError):
            s = None
        if s is None:
            s = self._generic(t, d)
        return s

    GOAL_VERBS = {
        'CombatKillEnemy': 'Giết', 'CombatDamageEnemy': 'Gây sát thương', 'CombatEvadeAttacks': 'Né đòn',
        'CombatSingleHitDamage': 'Một đòn gây ≥ sát thương', 'CombatKillEnemyTime': 'Giết nhanh',
        'CombatHealFromAutoEat': 'Hồi máu bằng auto-eat', 'CombatStealHitpoints': 'Hút máu',
        'CombatDamageDealtByEffect': 'Sát thương từ hiệu ứng', 'CombatDamageNegatedByWard': 'Ward chặn sát thương',
        'CombatApplyEffect': 'Gây hiệu ứng', 'SpendPrayerCurrency': 'Tiêu prayer points',
        'ArtisanCreateRecipe': 'Chế tạo', 'ArtisanCompleteStep': 'Hoàn thành bước chế tạo', 'ArtisanPerformStep': 'Thực hiện bước',
        'ArtisanCreateRecipeGoalCategory': 'Chế tạo nhóm', 'ArtisanPreserveItem': 'Giữ lại nguyên liệu', 'ArtisanSkipStep': 'Bỏ qua bước',
        'CookRecipe': 'Nấu', 'PreserveCookingItem': 'Giữ lại nguyên liệu nấu', 'HerbloreBrewPotionGroup': 'Pha potion',
        'HerbloreBrewPotionCategory': 'Pha potion nhóm', 'PreserveHerbloreItem': 'Giữ lại thảo dược',
        'FishingFishRecipe': 'Câu', 'MiningMineRock': 'Đào', 'MiningEarlyBreak': 'Phá đá sớm',
        'WoodcuttingCutTree': 'Chặt', 'WoodcuttingDamageTree': 'Đánh cây', 'WoodcuttingInstantCut': 'Chặt ngay',
        'FiremakingBurnRecipe': 'Đốt', 'FarmingHarvestRecipe': 'Thu hoạch', 'FarmingPlantRecipe': 'Trồng',
        'ThievingPickpocketTargetType': 'Móc túi', 'ThievingPickpocketTarget': 'Móc túi', 'ThievingActionPerformed': 'Trộm',
        'HuntingTrapAnimal': 'Bẫy', 'HuntingTrapAnimalLocation': 'Bẫy thú ở', 'RanchingPetAnimal': 'Vuốt ve',
        'AgilityCompleteCourse': 'Hoàn thành course', 'AgilityObstacleAttempted': 'Vượt chướng ngại',
        'AstrologyObserveEvent': 'Quan sát', 'AstrologyConstellationStudied': 'Nghiên cứu chòm sao',
        'ActionGainItemValue': 'Kiếm giá trị item', 'ActionGainItem': 'Nhận item', 'ActionGainCurrency': 'Nhận tiền',
        'GainExperience': 'Nhận XP', 'CompleteDungeon': 'Hoàn thành dungeon', 'EnemyKilled': 'Giết', 'FoodEaten': 'Ăn',
    }

    def _val(self, v, hint=None):
        if isinstance(v, str):
            return self.name(v, hint=hint)
        if isinstance(v, dict):
            if 'Entity' in v:
                return self.entity_name(v['Entity'])
            if 'Type' in v and 'Data' in v:
                return self.fmt_req(v)
            return ', '.join(f'{humanize(k)} {self._val(x)}' for k, x in v.items() if x not in (None, False, [], {}))
        if isinstance(v, list):
            return ', '.join(self._val(x) for x in v)
        return fnum(v)

    def _generic(self, t, d):
        bits, prog = [], None
        for k, v in d.items():
            if k in ('Component', 'IsOr', 'Id', 'Conditions', 'Character') or v in (None, False, [], {}):
                continue
            if k == 'MaxProgress':
                prog = v
                continue
            if k == 'Chance':
                bits.append(pct(v))
                continue
            if k == 'TimeMS':
                bits.append(f'dưới {fmt_ms(v)}')
                continue
            bits.append(f'{humanize(k)} {self._val(v, k)}' if not isinstance(v, str) or k not in (
                'Enemy', 'Recipe', 'Item', 'Animal', 'Course', 'Event', 'Dungeon', 'Target', 'Location', 'Species') else self._val(v, k))
        verb = self.GOAL_VERBS.get(t) or humanize(t)
        s = verb + (f' {fnum(prog)}×' if prog not in (None, 1) else '') + (f' {", ".join(bits)}' if bits else '')
        conds = d.get('Conditions')
        if conds:
            s += ' [' + '; '.join(self.fmt_req(c) for c in conds) + ']'
        return s

    def fmt_reqs(self, reqs, sep='; '):
        if not reqs:
            return ''
        parts = []
        for i, r in enumerate(reqs):
            s = self.fmt_req(r)
            if i and len(reqs) > 1 and (r.get('Data') or {}).get('IsOr'):
                s = 'HOẶC ' + s
            parts.append(s)
        return sep.join(parts)

    # ---------- bonus / modifier ----------
    def _cs_format(self, v, fmt):
        """Format kiểu C# custom ('+0.##%;-#.##%', '+0;-#', '0%')."""
        secs = fmt.split(';')
        sec = secs[1] if (v < 0 and len(secs) > 1) else secs[0]
        val = abs(v) if (v < 0 and len(secs) > 1) else v
        is_pct = '%' in sec
        if is_pct:
            val *= 100
        m = re.search(r'\.([0#]+)', sec)
        dec = len(m.group(1)) if m else 0
        num = f'{val:,.{dec}f}' if ',' in sec else f'{val:.{dec}f}'
        if dec and '0' not in (m.group(1) if m else ''):
            num = num.rstrip('0').rstrip('.')
        prefix = re.match(r'^[^0#.,]*', sec).group(0).replace('%', '')
        if v < 0 and len(secs) == 1 and not prefix.startswith('-'):
            prefix = ''
        return prefix + num + ('%' if is_pct else '')

    def _resolve_path(self, ctx, path):
        cur = ctx
        for i, p in enumerate(path):
            if isinstance(cur, str):
                if p == 'DisplayName' and cur in self.entity_names:
                    return self.entity_names[cur]
                cur = self.find(cur, path[i - 1] if i else None) or {}
            if not isinstance(cur, dict):
                return ''
            if p == 'DisplayName':
                dn = cur.get('DisplayName')
                if isinstance(dn, dict):
                    nxt = path[i + 1] if i + 1 < len(path) else 'Singular'
                    return dn.get(nxt) or dn.get('Singular')
                if 'Entity' in cur and 'DisplayName' not in cur:
                    return self.entity_name(cur['Entity'])
                return dn if dn else self.name(cur)
            cur = cur.get(p)
        return self.name(cur, hint=path[-1] if path else None) if isinstance(cur, (str, dict)) else fnum(cur)

    def _render_template(self, tpl, v, ctx):
        def rep(m):
            tok = m.group(1)
            if tok.startswith('Value') or re.match(r'^\d+:', tok):
                spec = tok.split(':', 1)[1] if ':' in tok else ''
                if spec.startswith('cond:'):
                    for opt in spec[5:].split('|'):
                        cm = re.match(r'(<|>=|>|<=)(-?[\d.]+)\?(.*)', opt)
                        if cm and eval(f'{v}{cm.group(1)}{cm.group(2)}'):
                            return cm.group(3)
                    return ''
                if spec.startswith('intervaltime') or spec.startswith('numbertime'):
                    return fmt_ms(abs(v)) if 'intervaltime' in spec else fmt_ms(v)
                if spec.startswith('combatStatModifier'):  # format theo CombatStat.NumberFormat/IsPercent
                    cs = self.get('CombatStat', (ctx.get('LocalContext') or {}).get('CombatStat') or '') or {}
                    sign = '+' if v >= 0 else '-'
                    if cs.get('IsPercent'):
                        return sign + fnum(abs(v) * 100) + '%'
                    if 'intervaltime' in (cs.get('NumberFormat') or ''):
                        return sign + fmt_ms(abs(v))
                    return sign + fnum(abs(v))
                return self._cs_format(v, spec) if spec else fnum(v)
            path = tok.split('.')
            if path[0] in ('LocalContext', 'FromContext', 'LocComponent'):
                base = ctx.get('FromContext' if path[0] == 'FromContext' else 'LocalContext') or {}
                rest = path[1:] if path[0] != 'LocComponent' else ['Component'] + path[1:]
                if path[0] == 'FromContext':
                    base = base.get('Data') or base
                return self._resolve_path(base, rest) or ''
            return '{' + tok + '}'
        return re.sub(r'\{([^{}]+)\}', rep, tpl)

    def fmt_one_bonus(self, b):
        st = b['Stat']
        key = (st['StatsType'], st['Name'])
        lc = b.get('LocalContext') or {}
        present = frozenset(k for k, v in lc.items() if v not in (None, [], {}))
        cands = self.comp_desc.get(key) or []
        tpl = None
        for combo, t in cands:
            if combo == present:
                tpl = t
                break
        if tpl is None:
            best = [(len(combo & present), -len(combo - present), t) for combo, t in cands]
            if best:
                tpl = max(best)[2]
        if tpl:
            s = self._render_template(tpl, b['Value'], b)
        else:
            where = self.entity_name(lc['Component']['Entity']) if lc.get('Component') else ''
            s = f'{humanize(st["StatsType"])}.{st["Name"]} = {fnum(b["Value"], 4)}' + (f' ({where})' if where else '')
        return self._suffix(s, b)

    def _suffix(self, s, b):
        if b.get('Scaling'):
            sc = b['Scaling']
            ent = ((sc.get('Data') or {}).get('Experience') or {}).get('Entity')
            s += f' × {self.entity_name(ent)} level' if ent else f' (scale: {humanize(sc.get("Type"))})'
        if b.get('Condition'):
            s += f' [khi: {self.fmt_req(b["Condition"])}]'
        return s

    def fmt_global_bonus(self, b):
        tpl = self.glob_desc.get(b['StatGroup'])
        s = self._render_template(tpl, b['Value'], b) if tpl else f'{humanize(b["StatGroup"])} {fnum(b["Value"])}'
        return self._suffix(s, b)

    def fmt_combat_effect(self, ce):
        m = ce.get('Modifier') or {}
        eff = m.get('Effect') or {}
        ed = eff.get('Data') or {}
        name = self.name(ed.get('Effect')) if ed.get('Effect') else humanize(eff.get('Type'))
        cfg = ed.get('Configuration') or {}
        extra = ', '.join(f'{humanize(k)} {fnum(v)}' for k, v in cfg.items() if v is not None)
        trig = self.fmt_req(m['Trigger']) if m.get('Trigger') else ''
        who = 'bản thân' if m.get('AppliesTo') == 'Self' else 'đối thủ'
        ch = ce.get('Chance')
        s = f'{pct(ch) + " " if ch not in (None, 1) else ""}gây hiệu ứng {name}{" (" + extra + ")" if extra else ""} lên {who}'
        if trig:
            s += f' – trigger: {trig}'
        return self._suffix(s, ce)

    def fmt_bonuses(self, b):
        """Nhận {Global, Component, CombatEffect} hoặc list component-bonus → list[str]."""
        if not b:
            return []
        if isinstance(b, dict) and 'Modifiers' in b and 'Global' not in b:  # wrapper {Component:{Entity..}, Modifiers:{...}}
            return self.fmt_bonuses(b['Modifiers'])
        if isinstance(b, dict) and 'Bonuses' in b and 'Global' not in b:
            return self.fmt_bonuses(b['Bonuses'])
        if isinstance(b, list):
            return [self.fmt_one_bonus(x) if 'Stat' in x else self.fmt_global_bonus(x) if 'StatGroup' in x
                    else self.fmt_combat_effect(x) for x in b]
        out = [self.fmt_global_bonus(x) for x in b.get('Global') or []]
        out += [self.fmt_one_bonus(x) for x in b.get('Component') or []]
        out += [self.fmt_combat_effect(x) for x in b.get('CombatEffect') or []]
        return out

    def fmt_bonus_str(self, b, sep='; '):
        return sep.join(self.fmt_bonuses(b))

    # ---------- skill helpers ----------
    def skill_ref(self, skill):
        return NS + skill

    def skill_unlock(self, skill):
        for o in self.all('LegacySkillNavigationOption'):
            if o.get('Entity') == NS + skill:
                return self.fmt_reqs(o.get('Requirements'))
        return ''


# ---------- Markdown ----------
def md_escape(s):
    return str(s if s is not None else '').replace('|', '\\|').replace('\n', '<br>')


def md_table(rows, cols):
    """rows: list[dict]; cols: list[(header, key|callable)]."""
    if not rows:
        return '_(không có)_\n'
    head = '| ' + ' | '.join(h for h, _ in cols) + ' |\n'
    sep = '|' + '|'.join('---' for _ in cols) + '|\n'
    body = ''
    for r in rows:
        vals = [(k(r) if callable(k) else r.get(k, '')) for _, k in cols]
        body += '| ' + ' | '.join(md_escape(v) for v in vals) + ' |\n'
    return head + sep + body


def header(title, G, extra=''):
    return f'# {title}\n\n> Dữ liệu: Melvor Idle II {G.version} · Steam build {G.build}. {extra}\n\n'


def write_md(relpath, text):
    p = os.path.join(DOCS, relpath)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text.rstrip() + '\n')
    return p


@functools.lru_cache(None)
def _load():
    return Game()


G = _load()
