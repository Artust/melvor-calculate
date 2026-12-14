"""Khảo sát cấu trúc: các loại Requirement, key của Bonus/Cost/Stat, để renderer phủ đủ."""
import json, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, 'raw/game-data.json'), encoding='utf-8'))
req_types = collections.Counter(); req_ex = {}
keys = collections.Counter(); key_ex = {}
def walk(x, parent=None):
    if isinstance(x, dict):
        if 'Type' in x and 'Data' in x and isinstance(x.get('Type'), str):
            req_types[x['Type']] += 1; req_ex.setdefault(x['Type'], x)
        for k, v in x.items():
            if k in ('Bonuses','Costs','Provides','Rewards','Stats','SelfBonuses','GlobalBonuses','Modifiers','Cost','CurrencyReward','Reward','PurchaseCosts','EntryCost','ShortcutCosts','CompletionRewards','Drops'):
                keys[k] += 1; key_ex.setdefault(k, v) if v else None
            walk(v, k)
    elif isinstance(x, list):
        for v in x: walk(v, parent)
walk(d['game'])
print('== Requirement types')
for t, n in req_types.most_common(): print(n, t, json.dumps(req_ex[t]['Data'])[:300])
print('== Value keys')
for k, n in keys.most_common(): print(n, k, json.dumps(key_ex.get(k))[:400])
