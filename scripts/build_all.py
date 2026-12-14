"""Chạy toàn bộ pipeline: tách raw → sinh docs → dataset HTML → kiểm tra."""
import os, re, subprocess, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, 'scripts')
steps = ['extract_raw.py', 'gen_core.py', 'gen_items.py', 'gen_skills.py', 'gen_combat.py',
         'gen_shop_progression.py', 'gen_index.py', 'build_site.py']
if '--images' in sys.argv:  # tải + copy ảnh (chỉ cần khi có build mới)
    steps = ['fetch_images.py', 'copy_images.py'] + steps
for st in steps:
    p = os.path.join(S, st)
    if not os.path.exists(p):
        print('!! thiếu', st); continue
    r = subprocess.run([sys.executable, '-I', p], cwd=ROOT, capture_output=True, text=True)
    print(f'[{"ok" if r.returncode == 0 else "LỖI"}] {st}')
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
# Kiểm tra: ref chưa resolve, template chưa render, link hỏng
bad = 0
for f in glob.glob(os.path.join(ROOT, 'docs/**/*.md'), recursive=True):
    s = open(f, encoding='utf-8').read()
    n1 = s.count('MelvorBase:'); n2 = len(re.findall(r'\{(Value|LocalContext|FromContext)[^}]*\}', s))
    for link in re.findall(r'\]\(([^)#]+\.md)', s):
        if not link.startswith('http') and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), link))):
            print('  link hỏng:', os.path.relpath(f, ROOT), '→', link); bad += 1
    if n1 or n2:
        print(f'  {os.path.relpath(f, ROOT)}: {n1} ref thô, {n2} template chưa render'); bad += 1
print('files:', len(glob.glob(os.path.join(ROOT, 'docs/**/*.md'), recursive=True)), '| vấn đề:', bad)
