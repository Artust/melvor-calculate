"""Tách JSON game data từ raw/data.js → raw/game-data.json."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, 'raw/data.js'), encoding='utf-8').read()
d = json.loads(json.loads(s[s.index('= "') + 2:s.rindex('"') + 1]))
d.pop('images', None)  # chỉ là ảnh base64/đường dẫn, không cần
with open(os.path.join(ROOT, 'raw/game-data.json'), 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('build', d['build'], 'version', d['gameVersion'])
