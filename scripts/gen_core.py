"""docs/core/xp-table.md"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import G, xp_for_level, write_md, header, md_table, fnum, MAX_LEVEL

rows = []
for lv in range(1, 121):
    xp = xp_for_level(lv)
    rows.append({'lv': lv, 'xp': fnum(xp), 'diff': fnum(xp - xp_for_level(lv - 1)) if lv > 1 else '0',
                 'note': 'cap EA' if lv == MAX_LEVEL else ('cap bản full (dự kiến)' if lv == 120 else '')})
txt = header('Bảng XP theo level', G)
txt += (f'Công thức: `XP(L) = floor( Σ_{{i=1}}^{{L-1}} floor(i + 300·2^(i/7)) / 4 )`. '
        f'Kiểm chứng: level 99 = {fnum(xp_for_level(99))} XP, đúng bằng `ScaleFactor` của pet trigger trong game data.\n\n'
        f'- Early Access: mọi skill cap **{MAX_LEVEL}**. Tổng 25 skill lên 99 = {fnum(25 * xp_for_level(99))} XP.\n'
        '- Steam page nói bản full cap 120 nên bảng kéo tới 120 để tham khảo.\n'
        '- Một nửa XP tới 99 nằm ở đoạn 92→99 (lv92 = ' + fnum(xp_for_level(92)) + ').\n\n')
txt += md_table(rows, [('Level', 'lv'), ('Tổng XP', 'xp'), ('XP từ level trước', 'diff'), ('Ghi chú', 'note')])
write_md('core/xp-table.md', txt)
print('ok')
