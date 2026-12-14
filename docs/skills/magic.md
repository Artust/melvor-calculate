# Magic

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Jinx

Choose a spell and stance that grant the intended Magic XP. Inspect rune costs, element, spell requirements and enemy protection. Rune preservation and matching equipment sets affect sustained cost. A higher spell damage figure cannot establish better training without accuracy, interval, target and replacement rune costs.

## Liên quan trong data

Dùng spell từ các spellbook; tăng accuracy/max hit magic.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [spells](../combat/spells.md)
- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Empowered | Magic | 0.4 |
| Focused | Magic | 0.28 |


### Spellbook (3), tổng 48 spell

| Spellbook | Số spell | Yêu cầu |
|---|---|---|
| Standard Spells | 32 |  |
| Advanced Spells | 8 |  |
| Astral Spells | 8 | Astrology Times Event Observed: Astral Learning of Arachi ≥ 1 |

Danh sách spell: [spells](../combat/spells.md).


## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

2 dòng: quái lv 1–1 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Water Wand + Air Strike | 0.586 | 0.573 – 0.64 | 0.476 – 0.81 | Magic (0.586), Hitpoints (0.195) | 263.5 | 56% / 57% | 2,832 | 243.9 | 189.4 – 321.9 | 1,950 Air Rune, 975 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Water Wand + Air Strike | 0.35 | 0.345 – 0.376 | 0.293 – 0.471 | Magic (0.35), Hitpoints (0.116) | 157.5 | 35% / 66% | 4,237 | 365 | 286.6 – 474.4 | 2,238 Air Rune, 1,119 Mind Rune | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

5 dòng: quái lv 2–10 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Empowered | Water Wand + Air Strike | 0.632 | 0.618 – 0.696 | 0.51 – 0.913 | Magic (0.632), Hitpoints (0.21) | 284.3 | 61% / 32% | 1,922 | 46.9 | 36.2 – 62.3 | 1,894 Air Rune, 947 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Water Wand + Air Strike | 0.787 | 0.773 – 0.841 | 0.656 – 0.994 | Magic (0.787), Hitpoints (0.262) | 177.1 | 6% / 47% | 4,905 | 119.6 | 93.9 – 156.2 | 2,185 Air Rune, 1,093 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Water Wand + Air Strike | 0.486 | 0.481 – 0.514 | 0.404 – 0.591 | Magic (0.486), Hitpoints (0.162) | 109.4 | 39% / 59% | 5,128 | 125 | 98.7 – 161.4 | 2,369 Air Rune, 1,185 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Water Wand + Air Strike | 0.842 | 0.827 – 0.893 | 0.702 – 1.025 | Magic (0.842), Hitpoints (0.28) | 151.5 | 6% / 54% | 5,405 | 131.8 | 103.8 – 171.1 | 2,255 Air Rune, 1,128 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Water Wand + Air Strike | 0.442 | 0.437 – 0.467 | 0.366 – 0.528 | Magic (0.442), Hitpoints (0.147) | 66.2 | 3% / 61% | 9,847 | 240.1 | 193 – 312 | 2,487 Air Rune, 1,243 Mind Rune | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Air Staff, Water Battlewand |

6 dòng: quái lv 11–20 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Empowered | Air Staff + Air Bolt | 1.513 | 1.479 – 1.66 | 1.227 – 2.151 | Magic (1.513), Hitpoints (0.503) | 272.4 | 7% / 45% | 3,474 | 45.3 | 35.3 – 60 | 2,364 Air Rune, 788 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Air Staff + Air Bolt | 1.599 | 1.575 – 1.723 | 1.326 – 2.102 | Magic (1.599), Hitpoints (0.532) | 205.6 | 72% / 41% | 2,206 | 28.8 | 22.7 – 37.6 | 2,587 Air Rune, 862 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Air Staff + Air Bolt | 0.49 | 0.485 – 0.523 | 0.406 – 0.608 | Magic (0.49), Hitpoints (0.163) | 73.5 | 26% / 69% | 11,090 | 144.8 | 115.8 – 188.7 | 3,028 Air Rune, 1,009 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Air Staff + Air Bolt | 1.456 | 1.432 – 1.519 | 1.203 – 1.712 | Magic (1.456), Hitpoints (0.484) | 81.9 | 62% / 6% | 6,287 | 82.1 | 65.3 – 106.8 | 3,000 Air Rune, 1,000 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Air Staff + Air Bolt | 1.347 | 1.329 – 1.441 | 1.124 – 1.728 | Magic (1.347), Hitpoints (0.448) | 151.6 | 55% / 52% | 5,588 | 72.9 | 57.5 – 94.7 | 2,767 Air Rune, 922 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Air Staff + Air Bolt | 0.721 | 0.718 – 0.77 | 0.598 – 0.917 | Magic (0.721), Hitpoints (0.24) | 92.7 | 31% / 4% | 6,718 | 87.7 | 69.5 – 113.2 | 2,963 Air Rune, 988 Chaos Rune | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Air Battlestaff, Water Battlewand |

9 dòng: quái lv 21–30 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Empowered | Air Battlestaff + Water Bolt | 1.105 | 1.093 – 1.167 | 0.916 – 1.351 | Magic (1.105), Hitpoints (0.367) | 76.5 | 36% / 31% | 7,270 | 32.9 | 26.2 – 42.9 | 3,018 Water Rune, 1,006 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Air Battlestaff + Air Blast | 0.735 | 0.729 – 0.781 | 0.612 – 0.907 | Magic (0.735), Hitpoints (0.244) | 66.1 | 23% / 74% | 31,849 | 143.9 | 115.7 – 187 | 4,070 Air Rune, 2,035 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Air Battlestaff + Air Blast | 0.491 | 0.489 – 0.523 | 0.407 – 0.592 | Magic (0.491), Hitpoints (0.163) | 31.5 | 14% / 72% | 49,760 | 224.8 | 180.8 – 294.7 | 4,223 Air Rune, 2,112 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Air Battlestaff + Air Blast | 2.39 | 2.354 – 2.54 | 1.989 – 2.948 | Magic (2.39), Hitpoints (0.795) | 143.4 | 65% / 56% | 10,238 | 46.3 | 36.6 – 60 | 3,726 Air Rune, 1,863 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Air Battlestaff + Air Blast | 1.508 | 1.492 – 1.614 | 1.253 – 1.969 | Magic (1.508), Hitpoints (0.501) | 135.7 | 45% / 61% | 21,023 | 95 | 75.2 – 123 | 3,760 Air Rune, 1,880 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Air Battlestaff + Water Bolt | 0.565 | 0.557 – 0.589 | 0.462 – 0.659 | Magic (0.565), Hitpoints (0.188) | 16.9 | 2% / 49% | 18,608 | 84.1 | 68 – 110.4 | 3,216 Water Rune, 1,072 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Air Battlestaff + Air Blast | 0.37 | 0.369 – 0.392 | 0.306 – 0.443 | Magic (0.37), Hitpoints (0.123) | 17.5 | 1% / 78% | 63,542 | 287.1 | 232.3 – 376.8 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Air Battlestaff + Air Blast | 0.819 | 0.816 – 0.869 | 0.678 – 0.979 | Magic (0.819), Hitpoints (0.272) | 41 | 21% / 47% | 20,030 | 90.5 | 72.7 – 118.5 | 4,181 Air Rune, 2,091 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Air Battlestaff + Air Blast | 0.783 | 0.779 – 0.831 | 0.655 – 0.953 | Magic (0.783), Hitpoints (0.26) | 50.4 | 21% / 47% | 24,528 | 110.8 | 89 – 144.6 | 4,140 Air Rune, 2,070 Chaos Rune | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Water Battlestaff, Mystic Water Wand |

9 dòng: quái lv 31–40 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Empowered | Water Battlestaff + Air Wave | 0.542 | 0.541 – 0.579 | 0.453 – 0.672 | Magic (0.542), Hitpoints (0.18) | 40.6 | 13% / 76% | 42,409 | 191.6 | 153.8 – 250.9 | 5,228 Air Rune, 1,046 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Water Battlestaff + Air Wave | 0.701 | 0.698 – 0.742 | 0.58 – 0.84 | Magic (0.701), Hitpoints (0.233) | 27.4 | 16% / 79% | 76,834 | 347.2 | 279.4 – 453.9 | 5,302 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Water Battlestaff + Air Wave | 0.576 | 0.574 – 0.61 | 0.477 – 0.689 | Magic (0.576), Hitpoints (0.192) | 21.6 | 13% / 79% | 53,870 | 243.4 | 196.6 – 318.9 | 5,334 Air Rune, 1,067 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Water Battlestaff + Air Wave | 1.046 | 1.04 – 1.119 | 0.871 – 1.383 | Magic (1.046), Hitpoints (0.348) | 67.2 | 22% / 47% | 25,806 | 116.6 | 93.7 – 151.6 | 5,081 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Mystic Water Wand + Air Wave | 1.899 | 1.871 – 1.993 | 1.567 – 2.261 | Defence (0.814), Magic (1.899), Hitpoints (0.902) | 97.7 | 5% / 63% | 28,220 | 127.5 | 101.2 – 164.3 | 6,003 Air Rune, 1,201 Death Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Water Battlestaff + Air Wave | 0.299 | 0.333 – 1.203 | 0.267 – 1.579 | Magic (0.299), Hitpoints (0.099) | 10.8 | 28% / 8% | 31,749 | 143.4 | 112.2 – 184.7 | 5,395 Air Rune, 1,079 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Mystic Water Wand + Air Wave | 1.561 | 1.542 – 1.641 | 1.294 – 1.852 | Defence (0.669), Magic (1.561), Hitpoints (0.742) | 74.3 | 4% / 67% | 59,742 | 269.9 | 215.9 – 351.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Water Battlestaff + Air Wave | 2.404 | 2.371 – 2.539 | 1.988 – 2.91 | Magic (2.404), Hitpoints (0.799) | 94.1 | 49% / 68% | 39,858 | 180.1 | 142.8 – 232.2 | 4,932 Air Rune, 986 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Water Battlestaff + Air Wave | 1.961 | 1.943 – 2.073 | 1.633 – 2.329 | Magic (1.961), Hitpoints (0.652) | 58.8 | 38% / 67% | 46,098 | 208.3 | 167.5 – 270.6 | 5,128 Air Rune, 1,026 Death Rune | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Mystic Water Staff, Mystic Water Wand |

21 dòng: quái lv 41–50 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Empowered | Mystic Water Staff + Water Wave | 0.559 | 0.59 – 0.653 | 0.484 – 1.626 | Magic (0.559), Hitpoints (0.186) | 16.8 | 25% / 31% | 17,157 | 62.8 | 50.2 – 81.9 | 5,361 Water Rune, 1,072 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Mystic Water Staff + Air Surge | 0.915 | 0.91 – 0.968 | 0.757 – 1.095 | Magic (0.915), Hitpoints (0.304) | 25.7 | 16% / 77% | 68,236 | 249.8 | 201.1 – 326.6 | 6,374 Air Rune, 2,125 Death Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Mystic Water Staff + Earth Wave | 2.098 | 2.079 – 2.224 | 1.747 – 2.527 | Magic (2.098), Hitpoints (0.697) | 62.9 | 33% / 61% | 41,284 | 151.1 | 121.5 – 196.2 | 5,105 Earth Rune, 1,021 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Mystic Water Staff + Earth Wave | 1.388 | 1.382 – 1.476 | 1.16 – 1.672 | Magic (1.388), Hitpoints (0.462) | 46.3 | 24% / 32% | 16,450 | 60.2 | 48.4 – 78.8 | 5,197 Earth Rune, 1,040 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Mystic Water Staff + Air Surge | 0.873 | 0.87 – 0.925 | 0.724 – 1.051 | Magic (0.873), Hitpoints (0.29) | 30.2 | 16% / 76% | 47,334 | 173.3 | 139.4 – 227 | 6,344 Air Rune, 2,115 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Mystic Water Staff + Fire Wave | 2.454 | 2.429 – 2.597 | 2.038 – 2.95 | Magic (2.454), Hitpoints (0.816) | 69 | 39% / 59% | 26,789 | 98.1 | 78.7 – 127.6 | 5,071 Fire Rune, 1,014 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Mystic Water Staff + Air Surge | 0.824 | 0.821 – 0.872 | 0.682 – 0.987 | Magic (0.824), Hitpoints (0.274) | 24.7 | 15% / 77% | 52,849 | 193.5 | 155.8 – 253.1 | 6,380 Air Rune, 2,127 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Mystic Water Staff + Fire Wave | 1.026 | 1.022 – 1.086 | 0.85 – 1.23 | Magic (1.026), Hitpoints (0.341) | 28 | 17% / 39% | 40,628 | 148.7 | 119.7 – 194.5 | 5,299 Fire Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Mystic Water Staff + Air Surge | 0.488 | 0.481 – 0.509 | 0.397 – 0.568 | Magic (0.488), Hitpoints (0.162) | 5.4 | 1% / 82% | 68,253 | 249.8 | 201.6 – 326.2 | 6,510 Air Rune, 2,170 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Mystic Water Staff + Water Wave | 0.736 | 0.727 – 0.77 | 0.603 – 0.86 | Magic (0.736), Hitpoints (0.245) | 12.5 | 13% / 82% | 75,735 | 277.2 | 224.1 – 362.1 | 5,385 Water Rune, 1,077 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Mystic Water Staff + Air Surge | 2.464 | 2.438 – 2.62 | 2.043 – 3.036 | Magic (2.464), Hitpoints (0.819) | 79.2 | 36% / 61% | 39,749 | 145.5 | 116 – 189.9 | 6,017 Air Rune, 2,006 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Mystic Water Staff + Fire Wave | 0.903 | 0.897 – 0.949 | 0.747 – 1.068 | Magic (0.903), Hitpoints (0.3) | 22.6 | 16% / 8% | 80,014 | 292.9 | 236.4 – 383.6 | 5,329 Fire Rune, 1,066 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Mystic Water Staff + Earth Wave | 0.356 | 0.375 – 0.416 | 0.308 – 0.893 | Magic (0.356), Hitpoints (0.118) | 12.8 | 15% / 78% | 84,096 | 307.9 | 248 – 401.9 | 5,383 Earth Rune, 1,077 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Mystic Water Staff + Fire Wave | 1.116 | 1.109 – 1.174 | 0.924 – 1.321 | Magic (1.116), Hitpoints (0.371) | 28.7 | 18% / 39% | 22,949 | 84 | 67.6 – 109.9 | 5,295 Fire Rune, 1,059 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Mystic Water Staff + Air Surge | 1.637 | 1.808 – 4.035 | 1.469 – 5.22 | Magic (1.637), Hitpoints (0.544) | 40.9 | 68% / 6% | 25,486 | 93.3 | 70.5 – 119.9 | 6,272 Air Rune, 2,091 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Mystic Water Staff + Fire Wave | 0.754 | 0.749 – 0.794 | 0.624 – 0.892 | Magic (0.754), Hitpoints (0.251) | 17.9 | 14% / 78% | 50,717 | 185.7 | 150.2 – 243.6 | 5,355 Fire Rune, 1,071 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Mystic Water Staff + Air Surge | 3.304 | 3.266 – 3.467 | 2.735 – 3.929 | Magic (3.304), Hitpoints (1.099) | 78.3 | 53% / 61% | 40,819 | 149.4 | 119.2 – 195.1 | 6,023 Air Rune, 2,008 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Mystic Water Wand + Earth Wave | 0.822 | 0.87 – 0.971 | 0.716 – 2.03 | Defence (0.352), Magic (0.822), Hitpoints (0.391) | 37.8 | 41% / 62% | 56,758 | 207.8 | 162.3 – 271.7 | 6,410 Earth Rune, 1,282 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Mystic Water Staff + Air Surge | 0.562 | 0.558 – 0.589 | 0.464 – 0.66 | Magic (0.562), Hitpoints (0.187) | 12 | 1% / 82% | 85,178 | 311.8 | 252 – 407.2 | 6,465 Air Rune, 2,155 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Mystic Water Wand + Air Surge | 0.83 | 0.87 – 0.963 | 0.72 – 1.982 | Defence (0.356), Magic (0.83), Hitpoints (0.394) | 28.9 | 4% / 64% | 42,801 | 156.7 | 124.7 – 204.6 | 7,765 Air Rune, 2,588 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Mystic Water Staff + Air Surge | 1.959 | 1.948 – 2.077 | 1.625 – 2.341 | Magic (1.959), Hitpoints (0.651) | 49 | 3% / 65% | 43,881 | 160.6 | 129 – 209.8 | 6,219 Air Rune, 2,073 Death Rune | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Skulls Staff, Water Fury Wand |

20 dòng: quái lv 51–60 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Focused | Water Fury Wand + Earth Surge | 1.204 | 1.27 – 1.408 | 1.05 – 3.165 | Defence (0.516), Magic (1.204), Hitpoints (0.572) | 46.9 | 54% / 58% | 56,034 | 173.6 | 132.7 – 226.7 | 7,617 Earth Rune, 2,539 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Skulls Staff + Air Vortex | 3.738 | 3.693 – 3.901 | 3.088 – 4.347 | Magic (3.738), Hitpoints (1.243) | 51.8 | 48% / 64% | 43,789 | 135.7 | 109 – 176.9 | 7,234 Air Rune, 1,033 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Skulls Staff + Air Vortex | 0.946 | 0.939 – 0.993 | 0.782 – 1.108 | Magic (0.946), Hitpoints (0.315) | 18.9 | 14% / 77% | 80,528 | 249.5 | 202 – 327.3 | 7,489 Air Rune, 1,070 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Skulls Staff + Air Vortex | 0.477 | 0.476 – 0.509 | 0.396 – 0.575 | Magic (0.477), Hitpoints (0.159) | 15.3 | 7% / 78% | 106,902 | 331.3 | 267.9 – 435.1 | 7,517 Air Rune, 1,074 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Fury Wand + Fire Surge | 2.918 | 2.878 – 3.056 | 2.412 – 3.45 | Defence (1.251), Magic (2.918), Hitpoints (1.386) | 81.6 | 53% / 6% | 41,099 | 127.4 | 101.4 – 165.9 | 7,335 Fire Rune, 2,445 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Skulls Staff + Air Vortex | 1.17 | 1.166 – 1.239 | 0.971 – 1.405 | Magic (1.17), Hitpoints (0.389) | 26.3 | 15% / 58% | 54,476 | 168.8 | 135.9 – 220.7 | 7,431 Air Rune, 1,062 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Skulls Staff + Earth Surge | 0.52 | 0.546 – 0.607 | 0.448 – 1.551 | Magic (0.52), Hitpoints (0.173) | 13.4 | 19% / 34% | 36,568 | 113.3 | 90.8 – 147.9 | 6,456 Earth Rune, 2,152 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Skulls Staff + Water Surge | 0.938 | 0.935 – 1.003 | 0.784 – 1.171 | Magic (0.938), Hitpoints (0.312) | 42.2 | 14% / 41% | 49,449 | 153.2 | 123 – 200.5 | 6,264 Water Rune, 2,088 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Skulls Staff + Air Vortex | 0.717 | 0.798 – 2.219 | 0.641 – 2.904 | Magic (0.717), Hitpoints (0.238) | 13.4 | 32% / 34% | 22,675 | 70.3 | 55.2 – 90.7 | 7,532 Air Rune, 1,076 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Fury Wand + Air Vortex | 2.741 | 2.706 – 2.868 | 2.272 – 3.218 | Defence (1.175), Magic (2.741), Hitpoints (1.302) | 75 | 51% / 6% | 53,742 | 166.5 | 133.2 – 217.2 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Skulls Staff + Water Surge | 0.743 | 0.732 – 0.775 | 0.607 – 0.866 | Magic (0.743), Hitpoints (0.247) | 9 | 11% / 83% | 106,831 | 331.1 | 267.3 – 432.7 | 6,485 Water Rune, 2,162 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Skulls Staff + Fire Surge | 1.213 | 1.203 – 1.273 | 1.003 – 1.419 | Magic (1.213), Hitpoints (0.403) | 21.4 | 16% / 39% | 28,358 | 87.9 | 71 – 115.1 | 6,403 Fire Rune, 2,134 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Skulls Staff + Air Vortex | 0.551 | 0.548 – 0.578 | 0.455 – 0.648 | Magic (0.551), Hitpoints (0.183) | 10.3 | 8% / 79% | 107,842 | 334.2 | 270 – 437.4 | 7,556 Air Rune, 1,079 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Skulls Staff + Earth Surge | 1.276 | 1.343 – 1.494 | 1.107 – 4.02 | Magic (1.276), Hitpoints (0.424) | 29.4 | 5% / 62% | 58,099 | 180 | 139.4 – 235.1 | 6,349 Earth Rune, 2,116 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Skulls Staff + Water Surge | 0.786 | 0.78 – 0.825 | 0.647 – 0.925 | Magic (0.786), Hitpoints (0.262) | 12.4 | 12% / 82% | 101,535 | 314.6 | 254.3 – 410.9 | 6,463 Water Rune, 2,154 Death Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Skulls Staff + Air Vortex | 0.986 | 1.087 – 3.803 | 0.883 – 4.916 | Magic (0.986), Hitpoints (0.328) | 17.1 | 59% / 66% | 76,155 | 236 | 181.8 – 304.1 | 7,504 Air Rune, 1,072 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Skulls Staff + Earth Surge | 1.254 | 1.238 – 1.313 | 1.029 – 1.47 | Magic (1.254), Hitpoints (0.417) | 14.1 | 17% / 38% | 44,237 | 137.1 | 110.8 – 179.9 | 6,451 Earth Rune, 2,150 Death Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Skulls Staff + Air Vortex | 3.301 | 3.274 – 3.475 | 2.737 – 3.902 | Magic (3.301), Hitpoints (1.098) | 48.7 | 38% / 7% | 54,770 | 169.7 | 136.3 – 221.7 | 7,257 Air Rune, 1,037 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Skulls Staff + Air Vortex | 0.394 | 0.437 – 1.336 | 0.351 – 1.753 | Magic (0.394), Hitpoints (0.131) | 6.5 | 22% / 83% | 83,654 | 259.2 | 209 – 337.1 | 7,586 Air Rune, 1,084 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Skulls Staff + Air Vortex | 1.621 | 1.806 – 3.161 | 1.454 – 4.117 | Magic (1.621), Hitpoints (0.539) | 29.2 | 44% / 66% | 65,937 | 204.3 | 160.2 – 264.2 | 7,409 Air Rune, 1,058 Decay Rune | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Water Fury Staff, Water Fury Wand |

18 dòng: quái lv 61–70 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Empowered | Water Fury Staff + Water Vortex | 1.3 | 1.448 – 2.183 | 1.165 – 2.867 | Magic (1.3), Hitpoints (0.432) | 18.6 | 3% / 36% | 44,075 | 49.8 | 40 – 64.8 | 7,492 Water Rune, 1,070 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Water Fury Staff + Air Crush | 2.099 | 2.183 – 2.421 | 1.821 – 5.639 | Magic (2.099), Hitpoints (0.698) | 31 | 57% / 59% | 66,520 | 75.2 | 58.9 – 98.1 | 8,452 Air Rune, 2,113 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Water Fury Staff + Air Crush | 0.681 | 0.711 – 0.788 | 0.586 – 1.791 | Magic (0.681), Hitpoints (0.226) | 10 | 19% / 34% | 42,630 | 48.2 | 38.9 – 62.9 | 8,638 Air Rune, 2,160 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Water Fury Staff + Air Crush | 0.494 | 0.516 – 0.572 | 0.426 – 1.231 | Magic (0.494), Hitpoints (0.164) | 7.3 | 14% / 79% | 95,388 | 107.8 | 87 – 140.8 | 8,662 Air Rune, 2,166 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Water Fury Staff + Air Crush | 1.615 | 1.604 – 1.696 | 1.336 – 1.903 | Magic (1.615), Hitpoints (0.537) | 24.2 | 18% / 34% | 39,274 | 44.4 | 35.8 – 58.1 | 8,512 Air Rune, 2,128 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Water Fury Staff + Air Crush | 2.305 | 2.273 – 2.404 | 1.884 – 2.678 | Magic (2.305), Hitpoints (0.767) | 18.9 | 27% / 7% | 65,120 | 73.6 | 59.6 – 96.6 | 8,560 Air Rune, 2,140 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Water Fury Staff + Air Crush | 2.585 | 2.566 – 2.721 | 2.14 – 3.03 | Magic (2.585), Hitpoints (0.86) | 34.2 | 27% / 66% | 86,098 | 97.3 | 78.2 – 127.8 | 8,423 Air Rune, 2,106 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Water Fury Staff + Air Crush | 0.702 | 0.734 – 0.814 | 0.604 – 1.879 | Magic (0.702), Hitpoints (0.234) | 9.9 | 2% / 34% | 44,644 | 50.5 | 40.7 – 65.9 | 8,639 Air Rune, 2,160 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Water Fury Staff + Air Crush | 3.068 | 3.048 – 3.232 | 2.541 – 3.632 | Magic (3.068), Hitpoints (1.02) | 46 | 33% / 61% | 71,591 | 80.9 | 65 – 105.9 | 8,318 Air Rune, 2,080 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Water Fury Staff + Water Vortex | 0.873 | 0.863 – 0.914 | 0.715 – 1.025 | Magic (0.873), Hitpoints (0.29) | 9.2 | 11% / 83% | 129,827 | 146.8 | 118.5 – 191.8 | 7,564 Water Rune, 1,081 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Water Fury Staff + Air Crush | 0.934 | 0.922 – 0.978 | 0.765 – 1.095 | Magic (0.934), Hitpoints (0.311) | 12 | 10% / 82% | 131,662 | 148.8 | 120.3 – 194.4 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Water Fury Staff + Water Vortex | 0.231 | 0.256 – 1.328 | 0.205 – 1.76 | Magic (0.231), Hitpoints (0.077) | 3 | 20% / 84% | 128,530 | 145.3 | 117 – 188.8 | 7,613 Water Rune, 1,088 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Water Fury Staff + Air Crush | 0.925 | 0.913 – 0.968 | 0.757 – 1.085 | Magic (0.925), Hitpoints (0.307) | 11.2 | 1% / 83% | 125,515 | 141.9 | 114.7 – 185.3 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Water Fury Staff + Water Vortex | 1.014 | 1.001 – 1.062 | 0.831 – 1.189 | Magic (1.014), Hitpoints (0.337) | 12.5 | 13% / 82% | 132,200 | 149.5 | 120.8 – 195.2 | 7,539 Water Rune, 1,077 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Fury Wand + Air Crush | 2.199 | 2.172 – 2.294 | 1.813 – 2.555 | Defence (0.942), Magic (2.199), Hitpoints (1.044) | 35.8 | 34% / 67% | 80,990 | 91.6 | 73.5 – 120.2 | 10,278 Air Rune, 2,569 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Water Fury Staff + Air Crush | 1.476 | 1.459 – 1.544 | 1.213 – 1.728 | Magic (1.476), Hitpoints (0.491) | 16.6 | 17% / 39% | 44,588 | 50.4 | 40.8 – 66.2 | 8,580 Air Rune, 2,145 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Fury Wand + Air Crush | 2.135 | 2.111 – 2.234 | 1.758 – 2.485 | Defence (0.915), Magic (2.135), Hitpoints (1.014) | 31.9 | 33% / 68% | 101,143 | 114.3 | 91.9 – 149.9 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Water Fury Wand + Air Crush | 1.485 | 1.461 – 1.548 | 1.213 – 1.724 | Defence (0.636), Magic (1.485), Hitpoints (0.705) | 15.7 | 23% / 65% | 90,678 | 102.5 | 82.9 – 134.7 | 10,496 Air Rune, 2,624 Decay Rune | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Phantom Staff, Phantom Wand |

21 dòng: quái lv 71–80 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Empowered | Phantom Staff + Water Crush | 2.086 | 2.297 – 5.919 | 1.868 – 7.654 | Magic (2.086), Hitpoints (0.693) | 24.1 | 65% / 67% | 76,517 | 86.5 | 66.7 – 111.1 | 8,513 Water Rune, 2,128 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Phantom Staff + Air Crush | 5.231 | 5.18 – 5.476 | 4.354 – 6.137 | Magic (5.231), Hitpoints (1.739) | 56.7 | 55% / 58% | 67,879 | 76.7 | 61.7 – 99.8 | 8,223 Air Rune, 2,056 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Phantom Staff + Earth Crush | 1.995 | 1.977 – 2.091 | 1.644 – 2.334 | Magic (1.995), Hitpoints (0.663) | 20.4 | 19% / 32% | 38,721 | 43.8 | 35.4 – 57.4 | 8,546 Earth Rune, 2,136 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Phantom Staff + Air Crush | 5.054 | 5.008 – 5.307 | 4.191 – 5.891 | Magic (5.054), Hitpoints (1.681) | 48.9 | 53% / 64% | 81,146 | 91.7 | 73.7 – 119.8 | 8,292 Air Rune, 2,073 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Phantom Staff + Earth Crush | 1.929 | 1.907 – 2.018 | 1.587 – 2.258 | Magic (1.929), Hitpoints (0.641) | 17.7 | 19% / 33% | 40,500 | 45.8 | 37 – 60.1 | 8,570 Earth Rune, 2,142 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Phantom Staff + Air Crush | 4.862 | 4.816 – 5.107 | 4.03 – 5.672 | Magic (4.862), Hitpoints (1.617) | 48.1 | 44% / 64% | 102,099 | 115.4 | 92.7 – 150.9 | 8,300 Air Rune, 2,075 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Phantom Staff + Earth Crush | 1.837 | 1.814 – 1.916 | 1.5 – 2.144 | Magic (1.837), Hitpoints (0.611) | 13.2 | 18% / 34% | 42,646 | 48.2 | 39 – 63.2 | 8,610 Earth Rune, 2,152 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Phantom Staff + Water Crush | 0.829 | 0.918 – 5.022 | 0.737 – 6.612 | Magic (0.829), Hitpoints (0.276) | 3.7 | 61% / 72% | 75,596 | 85.5 | 68.7 – 111 | 8,694 Water Rune, 2,174 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Phantom Staff + Air Crush | 1.331 | 1.315 – 1.395 | 1.091 – 1.562 | Magic (1.331), Hitpoints (0.443) | 12.1 | 13% / 42% | 61,429 | 69.5 | 56.1 – 91 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Phantom Staff + Earth Crush | 1.157 | 1.134 – 1.199 | 0.94 – 1.343 | Magic (1.157), Hitpoints (0.385) | 2.8 | 12% / 48% | 61,450 | 69.5 | 56 – 90.8 | 8,703 Earth Rune, 2,176 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Phantom Staff + Water Crush | 0.922 | 0.91 – 0.963 | 0.75 – 1.074 | Magic (0.922), Hitpoints (0.307) | 6.4 | 1% / 84% | 151,466 | 171.2 | 138.2 – 223.5 | 8,670 Water Rune, 2,168 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Phantom Staff + Air Crush | 0.754 | 0.745 – 0.79 | 0.618 – 0.885 | Magic (0.754), Hitpoints (0.251) | 8.5 | 9% / 82% | 152,402 | 172.3 | 139.1 – 225.2 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Phantom Staff + Air Crush | 0.523 | 0.545 – 0.603 | 0.452 – 1.342 | Magic (0.523), Hitpoints (0.174) | 5.1 | 12% / 44% | 72,222 | 81.7 | 65.8 – 106.8 | 8,682 Air Rune, 2,171 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Phantom Staff + Air Crush | 0.994 | 0.98 – 1.041 | 0.813 – 1.166 | Magic (0.994), Hitpoints (0.33) | 7.8 | 11% / 42% | 93,482 | 105.7 | 85.3 – 138.2 | 8,658 Air Rune, 2,164 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | Phantom Staff + Air Crush | 0.446 | 0.493 – 5.01 | 0.395 – 6.596 | Magic (0.446), Hitpoints (0.148) | 1.8 | 59% / 71% | 130,699 | 147.8 | 118.9 – 191.9 | 8,711 Air Rune, 2,178 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Phantom Staff + Water Crush | 0.614 | 0.636 – 0.708 | 0.53 – 1.606 | Magic (0.614), Hitpoints (0.204) | 6.1 | 14% / 41% | 61,502 | 69.5 | 56.1 – 90.8 | 8,673 Water Rune, 2,168 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Phantom Staff + Air Crush | 0.87 | 0.96 – 1.347 | 0.775 – 1.79 | Magic (0.87), Hitpoints (0.289) | 8.8 | 2% / 82% | 134,854 | 152.5 | 123.1 – 199.1 | 8,649 Air Rune, 2,162 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Phantom Wand + Air Crush | 2.871 | 2.84 – 2.997 | 2.359 – 3.332 | Defence (1.23), Magic (2.871), Hitpoints (1.364) | 42 | 42% / 66% | 87,767 | 99.2 | 79.7 – 129.8 | 10,210 Air Rune, 2,553 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Phantom Staff + Earth Crush | 1.108 | 1.092 – 1.155 | 0.901 – 1.285 | Magic (1.108), Hitpoints (0.368) | 6.7 | 11% / 47% | 89,843 | 101.6 | 82 – 132.8 | 8,668 Earth Rune, 2,167 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Phantom Staff + Water Crush | 0.726 | 0.715 – 0.757 | 0.59 – 0.844 | Magic (0.726), Hitpoints (0.241) | 4.3 | 8% / 84% | 162,627 | 183.9 | 148.3 – 239.9 | 8,688 Water Rune, 2,172 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Phantom Staff + Air Crush | 3.975 | 3.927 – 4.144 | 3.258 – 4.635 | Magic (3.975), Hitpoints (1.322) | 23.9 | 38% / 85% | 159,799 | 180.7 | 145.6 – 235.6 | 8,515 Air Rune, 2,129 Decay Rune | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Staff, Spectre Wand |

23 dòng: quái lv 81–90 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Empowered | Spectre Staff + Air Torrent | 1.488 | 1.642 – 2.513 | 1.332 – 3.308 | Magic (1.488), Hitpoints (0.495) | 14.6 | 33% / 66% | 134,368 | 144.8 | 116.9 – 188.8 | 9,672 Air Rune, 1,075 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Spectre Staff + Air Torrent | 1.095 | 1.134 – 1.253 | 0.944 – 2.291 | Magic (1.095), Hitpoints (0.364) | 6.6 | 18% / 52% | 44,533 | 48 | 38.7 – 62.8 | 9,752 Air Rune, 1,084 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Spectre Staff + Fire Crush | 1.611 | 1.587 – 1.679 | 1.313 – 1.872 | Magic (1.611), Hitpoints (0.535) | 11.6 | 17% / 74% | 169,832 | 183 | 147.9 – 239.8 | 8,624 Fire Rune, 2,156 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Empowered | Spectre Staff + Air Torrent | 4.658 | 4.616 – 4.88 | 3.838 – 5.426 | Magic (4.658), Hitpoints (1.549) | 34.9 | 44% / 53% | 106,587 | 114.9 | 92.3 – 150.8 | 9,469 Air Rune, 1,052 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Spectre Staff + Air Torrent | 2.201 | 2.427 – 7.124 | 1.971 – 9.274 | Magic (2.201), Hitpoints (0.732) | 15.8 | 73% / 59% | 88,102 | 95 | 74 – 122.3 | 9,660 Air Rune, 1,073 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Spectre Staff + Air Torrent | 5.998 | 5.915 – 6.234 | 4.921 – 6.955 | Magic (5.998), Hitpoints (1.994) | 38.6 | 57% / 59% | 103,852 | 111.9 | 89.8 – 146.7 | 9,432 Air Rune, 1,048 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Spectre Staff + Air Torrent | 2.342 | 2.725 – 3.816 | 2.165 – 5.192 | Magic (2.342), Hitpoints (0.779) | 5.9 | 52% / 61% | 113,179 | 122 | 98.3 – 159.5 | 9,760 Air Rune, 1,084 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Spectre Staff + Air Torrent | 0.99 | 1.023 – 1.127 | 0.852 – 1.699 | Magic (0.99), Hitpoints (0.329) | 3.2 | 16% / 6% | 122,722 | 132.3 | 106.5 – 172.9 | 9,786 Air Rune, 1,087 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Spectre Staff + Air Torrent | 1.148 | 1.199 – 1.329 | 0.987 – 3.007 | Magic (1.148), Hitpoints (0.382) | 10.8 | 25% / 46% | 85,859 | 92.5 | 74.6 – 120.8 | 9,710 Air Rune, 1,079 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Spectre Staff + Fire Crush | 1.515 | 1.495 – 1.585 | 1.24 – 1.776 | Magic (1.515), Hitpoints (0.504) | 9.7 | 15% / 53% | 129,672 | 139.8 | 112.9 – 182.8 | 8,641 Fire Rune, 2,160 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Empowered | Spectre Staff + Water Crush | 1.24 | 1.223 – 1.294 | 1.009 – 1.443 | Magic (1.24), Hitpoints (0.412) | 7.5 | 14% / 75% | 164,846 | 177.7 | 143.4 – 232.3 | 8,660 Water Rune, 2,165 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Spectre Staff + Fire Crush | 1.304 | 1.285 – 1.36 | 1.062 – 1.513 | Magic (1.304), Hitpoints (0.434) | 7.7 | 14% / 73% | 192,238 | 207.2 | 167.2 – 270.9 | 8,659 Fire Rune, 2,165 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Empowered | Spectre Staff + Fire Crush | 3.358 | 3.312 – 3.501 | 2.743 – 3.908 | Magic (3.358), Hitpoints (1.117) | 20.4 | 31% / 61% | 107,124 | 115.5 | 93.4 – 151.3 | 8,546 Fire Rune, 2,136 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Spectre Staff + Water Crush | 1.867 | 1.839 – 1.947 | 1.522 – 2.175 | Magic (1.867), Hitpoints (0.621) | 10.8 | 19% / 54% | 110,372 | 119 | 96.1 – 155.7 | 8,631 Water Rune, 2,158 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Spectre Staff + Water Crush | 5.738 | 5.663 – 5.958 | 4.705 – 6.656 | Magic (5.738), Hitpoints (1.908) | 31.3 | 54% / 62% | 114,407 | 123.3 | 99.1 – 161.6 | 8,449 Water Rune, 2,112 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Spectre Staff + Air Torrent | 3.091 | 3.038 – 3.218 | 2.526 – 3.586 | Magic (3.091), Hitpoints (1.028) | 16.4 | 3% / 59% | 118,229 | 127.4 | 103.1 – 167.3 | 9,654 Air Rune, 1,073 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Spectre Staff + Water Crush | 1.128 | 1.11 – 1.174 | 0.917 – 1.309 | Magic (1.128), Hitpoints (0.375) | 5.8 | 13% / 76% | 173,317 | 186.8 | 150.7 – 244.3 | 8,676 Water Rune, 2,169 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Spectre Staff + Earth Crush | 3.057 | 3.017 – 3.188 | 2.496 – 3.558 | Magic (3.057), Hitpoints (1.016) | 14.1 | 29% / 6% | 123,279 | 132.9 | 107.4 – 174.3 | 8,602 Earth Rune, 2,150 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Spectre Staff + Earth Crush | 3.812 | 3.762 – 3.97 | 3.113 – 4.435 | Magic (3.812), Hitpoints (1.268) | 21.9 | 36% / 55% | 118,539 | 127.8 | 103.2 – 167.3 | 8,533 Earth Rune, 2,133 Decay Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Spectre Staff + Air Torrent | 0.945 | 0.929 – 0.984 | 0.768 – 1.097 | Magic (0.945), Hitpoints (0.314) | 4.4 | 11% / 75% | 183,017 | 197.2 | 159.1 – 258 | 9,774 Air Rune, 1,086 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Empowered | Spectre Staff + Earth Crush | 1.689 | 1.665 – 1.762 | 1.375 – 1.96 | Magic (1.689), Hitpoints (0.562) | 7.8 | 17% / 57% | 129,346 | 139.4 | 112.5 – 182.2 | 8,658 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Spectre Staff + Earth Crush | 1.22 | 1.203 – 1.273 | 0.993 – 1.416 | Magic (1.22), Hitpoints (0.406) | 6.8 | 14% / 71% | 166,872 | 179.8 | 145.2 – 235.2 | 8,667 Earth Rune, 2,167 Decay Rune | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Spectre Staff + Water Crush | 0.934 | 0.915 – 0.967 | 0.758 – 1.084 | Magic (0.934), Hitpoints (0.311) | 1.3 | 11% / 8% | 177,186 | 191 | 153.9 – 249.4 | 8,716 Water Rune, 2,179 Decay Rune | 0.04 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Magic | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Storm Elemental Staff, Spectre Wand |

26 dòng: quái lv 91–99 × style, stance cho Magic XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 2.574 | 2.539 – 2.684 | 2.101 – 2.997 | Magic (2.574), Hitpoints (0.856) | 13.8 | 22% / 48% | 107,510 | 69.1 | 55.9 – 90.7 | 9,680 Earth Rune, 1,076 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 5.13 | 5.074 – 5.338 | 4.206 – 5.963 | Magic (5.13), Hitpoints (1.706) | 27.5 | 4% / 5% | 110,190 | 70.8 | 57 – 92.6 | 9,543 Earth Rune, 1,060 Blood Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 1.993 | 1.955 – 2.074 | 1.62 – 2.312 | Magic (1.993), Hitpoints (0.662) | 4.8 | 17% / 6% | 116,901 | 75.2 | 60.6 – 98.3 | 9,770 Earth Rune, 1,086 Blood Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Storm Elemental Staff + Earth Torrent | 7.916 | 7.809 – 8.236 | 6.493 – 9.182 | Magic (7.916), Hitpoints (2.632) | 40.7 | 63% / 5% | 109,735 | 70.5 | 56.6 – 92.4 | 9,411 Earth Rune, 1,046 Blood Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Storm Elemental Staff + Air Torrent | 1.351 | 1.332 – 1.409 | 1.099 – 1.571 | Magic (1.351), Hitpoints (0.449) | 8.2 | 12% / 73% | 228,000 | 146.6 | 118.3 – 191.6 | 9,736 Air Rune, 1,082 Blood Rune | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Storm Elemental Staff + Air Torrent | 0.202 | 0.223 – 7.345 | 0.179 – 9.598 | Magic (0.202), Hitpoints (0.067) | 0.1 | 69% / 66% | 114,234 | 73.4 | 59 – 96 | 9,817 Air Rune, 1,091 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Storm Elemental Staff + Air Torrent | 1.957 | 2.159 – 5.275 | 1.747 – 6.919 | Magic (1.957), Hitpoints (0.651) | 10.7 | 56% / 61% | 114,837 | 73.8 | 59.1 – 95.9 | 9,711 Air Rune, 1,079 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 1.456 | 1.426 – 1.507 | 1.182 – 1.689 | Magic (1.456), Hitpoints (0.484) | 3.1 | 13% / 76% | 158,562 | 101.9 | 82.2 – 133.2 | 9,787 Fire Rune, 1,087 Blood Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 2.057 | 2.027 – 2.145 | 1.678 – 2.395 | Magic (2.057), Hitpoints (0.684) | 11.9 | 17% / 55% | 92,761 | 59.6 | 48.2 – 78.1 | 9,699 Fire Rune, 1,078 Blood Rune | 0 | Storm Valley |
| Storm Fang | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 4.192 | 4.147 – 4.383 | 3.457 – 4.891 | Magic (4.192), Hitpoints (1.394) | 25.5 | 32% / 6% | 128,486 | 82.6 | 66.5 – 108 | 9,563 Fire Rune, 1,063 Blood Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 1.523 | 1.501 – 1.588 | 1.24 – 1.771 | Magic (1.523), Hitpoints (0.506) | 9.8 | 14% / 75% | 177,373 | 114 | 92.1 – 149.2 | 9,720 Fire Rune, 1,080 Blood Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Storm Elemental Staff + Air Torrent | 1.33 | 1.312 – 1.388 | 1.083 – 1.548 | Magic (1.33), Hitpoints (0.442) | 7.7 | 12% / 72% | 200,902 | 129.2 | 104.3 – 168.9 | 9,741 Air Rune, 1,082 Blood Rune | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Storm Elemental Staff + Air Torrent | 7.072 | 6.988 – 7.375 | 5.812 – 8.208 | Magic (7.072), Hitpoints (2.352) | 41.9 | 56% / 62% | 116,340 | 74.8 | 60 – 97.9 | 9,399 Air Rune, 1,044 Blood Rune | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Storm Elemental Staff + Air Torrent | 3.618 | 3.571 – 3.772 | 2.957 – 4.214 | Magic (3.618), Hitpoints (1.203) | 22.5 | 31% / 57% | 109,572 | 70.4 | 56.9 – 92.2 | 9,593 Air Rune, 1,066 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Storm Elemental Staff + Water Torrent | 1.35 | 1.49 – 2.856 | 1.204 – 3.76 | Magic (1.35), Hitpoints (0.449) | 9.7 | 31% / 73% | 155,059 | 99.7 | 80.5 – 130.2 | 9,721 Water Rune, 1,080 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Storm Elemental Staff + Water Torrent | 1.695 | 1.876 – 3.708 | 1.514 – 4.884 | Magic (1.695), Hitpoints (0.564) | 11.9 | 37% / 5% | 99,048 | 63.7 | 51.2 – 82.9 | 9,699 Water Rune, 1,078 Blood Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Storm Elemental Staff + Air Torrent | 1.96 | 1.934 – 2.044 | 1.602 – 2.286 | Magic (1.96), Hitpoints (0.652) | 11.1 | 16% / 56% | 145,240 | 93.4 | 75.5 – 122.3 | 9,707 Air Rune, 1,079 Blood Rune | 0 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Storm Elemental Staff + Earth Torrent | 6.958 | 6.858 – 7.229 | 5.679 – 8.072 | Magic (6.958), Hitpoints (2.314) | 24.6 | 55% / 61% | 107,105 | 68.9 | 55.5 – 90.1 | 9,572 Earth Rune, 1,064 Blood Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Storm Elemental Staff + Water Torrent | 3.292 | 3.622 – 7.986 | 2.949 – 10.331 | Magic (3.292), Hitpoints (1.095) | 22.3 | 74% / 58% | 105,033 | 67.5 | 52.9 – 87.2 | 9,595 Water Rune, 1,066 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Storm Elemental Staff + Water Torrent | 0.728 | 0.805 – 2.589 | 0.647 – 3.417 | Magic (0.728), Hitpoints (0.242) | 4.8 | 28% / 71% | 153,134 | 98.5 | 79.3 – 128.4 | 9,770 Water Rune, 1,086 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Storm Elemental Staff + Water Torrent | 1.217 | 1.345 – 3.556 | 1.084 – 4.682 | Magic (1.217), Hitpoints (0.405) | 7.4 | 36% / 52% | 82,679 | 53.1 | 42.9 – 69.2 | 9,744 Water Rune, 1,083 Blood Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 3.95 | 3.885 – 4.115 | 3.225 – 4.582 | Magic (3.95), Hitpoints (1.313) | 14.4 | 31% / 58% | 131,525 | 84.6 | 68.4 – 111 | 9,674 Earth Rune, 1,075 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 2.148 | 2.116 – 2.239 | 1.749 – 2.492 | Magic (2.148), Hitpoints (0.714) | 9.2 | 18% / 56% | 137,135 | 88.2 | 71.2 – 115.3 | 9,726 Earth Rune, 1,081 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 1.275 | 1.252 – 1.327 | 1.037 – 1.479 | Magic (1.275), Hitpoints (0.424) | 5.3 | 12% / 73% | 155,653 | 100.1 | 80.7 – 130.9 | 9,765 Earth Rune, 1,085 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Storm Elemental Staff + Earth Torrent | 2.142 | 2.104 – 2.225 | 1.743 – 2.483 | Magic (2.142), Hitpoints (0.712) | 7.4 | 18% / 56% | 121,488 | 78.1 | 63 – 102.1 | 9,744 Earth Rune, 1,083 Blood Rune | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Storm Elemental Staff + Earth Torrent | 1.601 | 1.565 – 1.657 | 1.299 – 1.856 | Magic (1.601), Hitpoints (0.532) | 0.8 | 14% / 64% | 84,435 | 54.3 | 43.8 – 70.9 | 9,811 Earth Rune, 1,090 Blood Rune | 0 | Kraken's Domain (dungeon) |

### Giả định

- Quái: có location ngoài khu quest (bỏ khu Quests/Abyssal Vault/Stonehopper Cave chỉ hiện khi làm quest).
- Người chơi: mọi skill combat (và Cooking, cho food) = mốc; Hitpoints tối thiểu level 10 (HP = 10 × level).
- Đồ mỗi mốc: item craft được (Smithing/Crafting/Fletching/Runecrafting/Beastcrafting), chỉ yêu cầu level combat ≤ mốc. Giáp: mỗi slot lấy món không trừ accuracy của style, protection rating cao nhất (hoà → tổng defence bonus). Vũ khí: mỗi stance lấy món có (max hit TB × (attack bonus stance + 64) / interval) cao nhất; melee 1 tay thêm khiên. Ranged dùng Bow/Crossbow/2H Crossbow + ammo craft được tốt nhất; Magic dùng Staff/Wand + spell Standard.
- Spell: trong các spell Standard đã mở, lấy spell có SpellMaxHit × hệ số nguyên tố (±15% theo nguyên tố quái) cao nhất.
- Không prayer, potion, modifier, Mastery Guild, pet, set bonus, special attack và passive của quái/khu vực.
- Tỉ lệ trúng (cả người chơi và quái) theo Melvor 1: rating = (level hiệu dụng + 9) × (bonus + 64); trúng = 0.5·A/E nếu A < E, ngược lại 1 − 0.5·E/A; nhân hệ số prior. Block/Long-Range/Focused +3 level Defence ẩn (data).
- Sát thương mỗi đòn: đều trong 1..max hit, × (1 − resistance), làm tròn xuống, trừ armour (prior). Resistance = min(0.7, Prot/(Power+Prot)) × (1 ± 15% tam giác cho người chơi), Power/Prot = tổng rating của đồ (data).
- Hai bên đánh theo đồng hồ riêng từ lúc quái xuất hiện; ăn không tốn thời gian; không hồi máu tự nhiên.
- Auto-eat: sau mỗi đòn bị trúng, máu dưới ngưỡng thì ăn food tốt nhất (Cooking ≤ mốc) tới khi ≥ ngưỡng. Chết/giờ: chuỗi Markov trên máu người chơi (chỉ tính ở P50); chết = hồi đầy, không tính phạt.
- Ammo: 1 viên / đòn (không thu hồi). Rune: theo RuneCosts mỗi lần cast. Potion/prayer point: 0 (base rate).
- Số đòn trúng cần để giết: Monte Carlo 600 trận/quái (seed cố định); HP/sát thương TB > 100 dùng công thức renewal.
- Prayer XP và Slayer XP: data không có nguồn → để trống tới khi có số đo (DEFAULTS trong scripts/combat_rates.py).

Giả định chưa chắc và phân phối gán cho nó (sửa `PRIORS` trong `scripts/combat_rates.py` khi đo được trong game):

| Giả định | Phân phối | Giá trị dùng (P50) |
|---|---|---|
| Hệ số nhân tỉ lệ trúng (cả 2 phía) so với công thức Melvor 1 | tam giác 0.6 – 1 – 1.2 (trần 100%) | 0.95 |
| Thời gian quái mới xuất hiện | tam giác 0.5s – 3s – 8s (Melvor 1: 3s) | 3.67s |
| Ngưỡng auto-eat (% máu tối đa) | tam giác 20% – 40% – 60% | 40% |
| Hiệu suất auto-eat (% BaseHealing được hồi) | tam giác 50% – 80% – 100% (shop Auto Eat 2/3: +5%) | 77% |
| Armour trừ phẳng mỗi đòn (sau resistance) | 50% có / 50% bỏ qua | có |
| Ward chặn trọn W đòn trúng đầu (mỗi đòn trừ 1 ward) | 70% có / 30% bỏ qua (ward là chỉ số có thật, cơ chế chưa rõ) | có |
| XP tính cả sát thương thừa ở đòn cuối | 20% có / 80% chỉ tính tới hết máu (đa số game giới hạn theo máu còn lại; nếu có, quái yếu cho XP/kill gấp nhiều lần) | không |



## Mastery Guild

### Rank & bonus

| Rank | % điểm cần | Bonus mở khoá |
|---|---|---|
| Magic Initiate | 0% |  |
| Apprentice Mage | 5% | +10% Magic XP |
| Journeyman Mage | 10% | +8% Empowered Attack Bonus; +8% Focused Attack Bonus; +8% Magic Damage |
| Skilled Mage | 20% | +8% Rune cost Preservation chance for Magic Spells |
| Veteran Mage | 40% | Another bonus coming soon; +10% Magic XP |
| Prime Mage | 65% | Coming Soon |
| Expert Mage | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 37 |
| Easy | 2 | 42 |
| Adept | 3 | 38 |
| Intermediate | 5 | 30 |
| Hard | 8 | 34 |
| Expert | 12 | 3 |
| **Tổng** |  | 184 |


### Danh sách task

#### Novice (37 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 10 |
| 2 | Combat Kill Enemy ×100 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Melee] |
| 3 | Combat Kill Enemy ×90 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Melee] |
| 4 | Combat Kill Enemy ×80 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Melee] |
| 5 | Combat Kill Enemy ×80 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Melee] |
| 6 | Combat Kill Enemy ×70 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Melee] |
| 7 | Combat Kill Enemy ×60 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Melee] |
| 8 | Combat Kill Enemy ×50 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Melee] |
| 9 | Combat Kill Enemy ×50 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Melee] |
| 10 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Melee] |
| 11 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Melee] |
| 12 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Melee] |
| 13 | Combat Kill Enemy ×100 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Magic] |
| 14 | Combat Kill Enemy ×80 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Magic] |
| 15 | Combat Kill Enemy ×60 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Magic] |
| 16 | Combat Kill Enemy ×50 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Magic] |
| 17 | Combat Kill Enemy ×50 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Magic] |
| 18 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Magic] |
| 19 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Magic] |
| 20 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Magic] |
| 21 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Magic] |
| 22 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Magic] |
| 23 | Combat Kill Enemy ×20 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Magic] |
| 24 | Combat Kill Enemy ×90 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Ranged] |
| 25 | Combat Kill Enemy ×80 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Ranged] |
| 26 | Combat Kill Enemy ×70 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Ranged] |
| 27 | Combat Kill Enemy ×60 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Ranged] |
| 28 | Combat Kill Enemy ×50 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Ranged] |
| 29 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Ranged] |
| 30 | Combat Kill Enemy ×40 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Ranged] |
| 31 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Ranged] |
| 32 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Ranged] |
| 33 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Ranged] |
| 34 | Combat Kill Enemy ×30 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Ranged] |
| 35 | Combat Kill Enemy ×1 (Enemy: Ghelbak, the Hob Chief, Player Combat Style: Magic) |
| 36 | Combat Kill Enemy Time ×1 (Enemy: Magmor, the Molten Behemoth, trong 1.28m) |
| 37 | Khi: Đang trang bị Amulet of Magic |


#### Easy (42 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 30 |
| 2 | Combat Kill Enemy ×700 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Melee] |
| 3 | Combat Kill Enemy ×600 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Melee] |
| 4 | Combat Kill Enemy ×600 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Melee] |
| 5 | Combat Kill Enemy ×500 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Melee] |
| 6 | Combat Kill Enemy ×500 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Melee] |
| 7 | Combat Kill Enemy ×400 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Melee] |
| 8 | Combat Kill Enemy ×400 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Melee] |
| 9 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Melee] |
| 10 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Melee] |
| 11 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Melee] |
| 12 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Melee] |
| 13 | Combat Kill Enemy ×700 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Magic] |
| 14 | Combat Kill Enemy ×500 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Magic] |
| 15 | Combat Kill Enemy ×500 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Magic] |
| 16 | Combat Kill Enemy ×400 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Magic] |
| 17 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Magic] |
| 18 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Magic] |
| 19 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Magic] |
| 20 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Magic] |
| 21 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Magic] |
| 22 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Magic] |
| 23 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Magic] |
| 24 | Combat Kill Enemy ×600 (Player Combat Style: Magic) [Quái combat lv 1–9; Dùng style Ranged] |
| 25 | Combat Kill Enemy ×600 (Player Combat Style: Magic) [Quái combat lv 10–19; Dùng style Ranged] |
| 26 | Combat Kill Enemy ×500 (Player Combat Style: Magic) [Quái combat lv 20–29; Dùng style Ranged] |
| 27 | Combat Kill Enemy ×400 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Ranged] |
| 28 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Ranged] |
| 29 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Ranged] |
| 30 | Combat Kill Enemy ×300 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Ranged] |
| 31 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Ranged] |
| 32 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Ranged] |
| 33 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Ranged] |
| 34 | Combat Kill Enemy ×200 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Ranged] |
| 35 | Combat Kill Enemy ×50 (Enemy: Ghelbak, the Hob Chief, Player Combat Style: Magic) |
| 36 | Combat Kill Enemy ×1 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Magic) |
| 37 | Combat Kill Enemy ×1 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Magic) |
| 38 | Combat Kill Enemy Time ×1 (Enemy: Magmor, the Molten Behemoth, trong 1.02m) |
| 39 | Combat Kill Enemy ×1 (Enemy: Sand Wurm, Player Combat Style: Magic) |
| 40 | Combat Kill Enemy ×1 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Magic) |
| 41 | Khi: Đang trang bị Rainbow Staff |
| 42 | Khi: Đang trang bị Basic Wizard Mitts |


#### Adept (38 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 60 |
| 2 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Melee] |
| 3 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Melee] |
| 4 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Melee] |
| 5 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Melee] |
| 6 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Melee] |
| 7 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Melee] |
| 8 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Melee] |
| 9 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Melee] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Magic] |
| 11 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Magic] |
| 12 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Magic] |
| 13 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Magic] |
| 14 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Magic] |
| 15 | Combat Kill Enemy ×800 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Magic] |
| 16 | Combat Kill Enemy ×800 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Magic] |
| 17 | Combat Kill Enemy ×700 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Magic] |
| 18 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 30–39; Dùng style Ranged] |
| 19 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 40–49; Dùng style Ranged] |
| 20 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 50–59; Dùng style Ranged] |
| 21 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 60–69; Dùng style Ranged] |
| 22 | Combat Kill Enemy ×1,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Ranged] |
| 23 | Combat Kill Enemy ×900 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Ranged] |
| 24 | Combat Kill Enemy ×800 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Ranged] |
| 25 | Combat Kill Enemy ×800 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Ranged] |
| 26 | Combat Kill Enemy Time ×1 (Enemy: Ghelbak, the Hob Chief, trong 1.37m) |
| 27 | Combat Kill Enemy ×100 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Magic) |
| 28 | Combat Kill Enemy Time ×1 (Enemy: Zuraxa, the Brood Mother, trong 28.35s) |
| 29 | Combat Kill Enemy ×40 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Magic) |
| 30 | Combat Kill Enemy Time ×1 (Enemy: Eraxi, the Blighted Scar, trong 1.11m) |
| 31 | Combat Kill Enemy ×1 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Magic) |
| 32 | Combat Kill Enemy Time ×1 (Enemy: Magmor, the Molten Behemoth, trong 37.19s) |
| 33 | Combat Kill Enemy ×20 (Enemy: Sand Wurm, Player Combat Style: Magic) |
| 34 | Combat Kill Enemy Time ×1 (Enemy: Sand Wurm, trong 4.83m) |
| 35 | Combat Kill Enemy ×30 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Magic) |
| 36 | Combat Kill Enemy ×1 (Enemy: King Black Dragon, Player Combat Style: Magic) |
| 37 | Khi: Đang trang bị Elite Amulet of Magic |
| 38 | Khi: Đang trang bị Toxic Powder Wand |


#### Intermediate (30 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 80 |
| 2 | Combat Kill Enemy ×3,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Melee] |
| 3 | Combat Kill Enemy ×3,000 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Melee] |
| 4 | Combat Kill Enemy ×3,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Melee] |
| 5 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Melee] |
| 6 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Magic] |
| 7 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Magic] |
| 8 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Magic] |
| 9 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Magic] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 70–79; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 80–89; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×2,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Ranged] |
| 14 | Combat Kill Enemy Time ×1 (Enemy: Ghelbak, the Hob Chief, trong 38.63s) |
| 15 | Combat Kill Enemy ×800 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Magic) |
| 16 | Combat Kill Enemy Time ×1 (Enemy: Zuraxa, the Brood Mother, trong 21.42s) |
| 17 | Combat Kill Enemy ×400 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Magic) |
| 18 | Combat Kill Enemy Time ×1 (Enemy: Eraxi, the Blighted Scar, trong 50.36s) |
| 19 | Combat Kill Enemy ×40 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Magic) |
| 20 | Combat Kill Enemy ×80 (Enemy: Sand Wurm, Player Combat Style: Magic) |
| 21 | Combat Kill Enemy Time ×1 (Enemy: Sand Wurm, trong 3.23m) |
| 22 | Combat Kill Enemy ×40 (Enemy: King Black Dragon, Player Combat Style: Magic) |
| 23 | Khi: Đang trang bị Culfish Shield |
| 24 | Khi: Đang trang bị Toxic Weaver Hat |
| 25 | Khi: Đang trang bị Petrifying Amulet |
| 26 | Khi: Đang trang bị Phantasm Wand |
| 27 | Khi: Đang trang bị Mesmerizing Wand |
| 28 | Khi: Đang trang bị Enchanted Sand Orb |
| 29 | Khi: Đang trang bị Hypnosis Staff |
| 30 | Khi: Đang trang bị Sand Waves Wand |


#### Hard (34 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 92 |
| 2 | Combat Kill Enemy ×8,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Melee] |
| 3 | Combat Kill Enemy ×6,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Melee] |
| 4 | Combat Kill Enemy ×5,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Magic] |
| 5 | Combat Kill Enemy ×5,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Magic] |
| 6 | Combat Kill Enemy ×5,000 (Player Combat Style: Magic) [Quái combat lv 90–94; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×5,000 (Player Combat Style: Magic) [Quái combat lv 94–99; Dùng style Ranged] |
| 8 | Combat Kill Enemy Time ×1 (Enemy: Ghelbak, the Hob Chief, trong 17.61s) |
| 9 | Combat Kill Enemy ×1,600 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Magic) |
| 10 | Combat Kill Enemy Time ×1 (Enemy: Zuraxa, the Brood Mother, trong 18.1s) |
| 11 | Combat Kill Enemy ×1,200 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Magic) |
| 12 | Combat Kill Enemy Time ×1 (Enemy: Eraxi, the Blighted Scar, trong 43.58s) |
| 13 | Combat Kill Enemy ×360 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Magic) |
| 14 | Combat Kill Enemy ×160 (Enemy: Sand Wurm, Player Combat Style: Magic) |
| 15 | Combat Kill Enemy Time ×1 (Enemy: Sand Wurm, trong 2.55m) |
| 16 | Combat Kill Enemy ×240 (Enemy: King Black Dragon, Player Combat Style: Magic) |
| 17 | Khi: Đang trang bị Dark Wizard Cloak |
| 18 | Khi: Đang trang bị Starblight Wand |
| 19 | Khi: Đang trang bị Starblighted Mitts |
| 20 | Khi: Đang trang bị Sand Burial Staff |
| 21 | Khi: Đang trang bị Waking Helmet |
| 22 | Khi: Đang trang bị Blood Spikes Staff |
| 23 | Khi: Đang trang bị Blood Hat |
| 24 | Khi: Đang trang bị Blood Robe |
| 25 | Khi: Đang trang bị Blood Bottoms |
| 26 | Khi: Đang trang bị Blood Heart Gloves |
| 27 | Khi: Đang trang bị Sanguine Vortex Staff |
| 28 | Khi: Đang trang bị Kelsarin Staff |
| 29 | Khi: Đang trang bị Mind Shatter Wand |
| 30 | Khi: Đang trang bị Drowned Hat |
| 31 | Khi: Đang trang bị Drowned Robe |
| 32 | Khi: Đang trang bị Drowned Bottoms |
| 33 | Khi: Đang trang bị Drowned Orb |
| 34 | Khi: Đang trang bị Dracolith Tyrant Amulet |


#### Expert (3 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Magic 99 |
| 2 | Combat Kill Enemy ×800 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Magic) |
| 3 | Đạt: Có pet Jinx |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Jinx |  | Ngẫu nhiên khi nhận XP Magic (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% Rune cost Preservation chance for Magic Spells |


## Shop liên quan

### Purchase ở mục khác yêu cầu level Magic (1)

| Lv | Tên |
|---|---|
| 10 | Battle Loadout |

Chi tiết: [shop](../shop/README.md).


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Magic (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Spell**: Air Strike<br>**Trang bị**: Air Wand, Basic Wizard Boots, Basic Wizard Bottoms, Basic Wizard Hat, Basic Wizard Robe, Earth Wand, Fire Wand, Water Wand |
| 5 | **Spell**: Water Strike |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Arachi |
| 10 | **Shop**: Battle Loadout<br>**Spell**: Earth Strike |
| 15 | **Spell**: Fire Strike<br>**Trang bị**: Silver Sapphire Amulet |
| 20 | **Astrology node**: Arachi C2, Arachi D2<br>**Spell**: Air Bolt<br>**Trang bị**: Adept Wizard Boots, Adept Wizard Bottoms, Adept Wizard Hat, Adept Wizard Robe, Air Battlewand, Air Staff, Earth Battlewand, Fire Battlewand, Water Battlewand |
| 22 | **Spell**: Water Bolt<br>**Trang bị**: Water Staff |
| 24 | **Spell**: Earth Bolt<br>**Trang bị**: Earth Staff |
| 25 | **Trang bị**: Gold Sapphire Amulet |
| 26 | **Nâng cấp item**: Rainbow Staff<br>**Spell**: Fire Bolt<br>**Trang bị**: Fire Staff, Rainbow Staff |
| 28 | **Trang bị**: Basic Wizard Mitts, Snakeskin Mage Shield |
| 30 | **Imbuement**: Suffocate I<br>**Spell**: Air Blast<br>**Trang bị**: Air Battlestaff, Air Wizard Boots, Air Wizard Boots (u), Air Wizard Bottoms, Air Wizard Bottoms (u), Air Wizard Hat, Air Wizard Hat (u), Air Wizard Robe, Air Wizard Robes (u), Earth Wizard Boots, Earth Wizard Boots (u), Earth Wizard Bottoms, Earth Wizard Bottoms (u), Earth Wizard Hat, Earth Wizard Hat (u), Earth Wizard Robe, Earth Wizard Robes (u), Fire Wizard Boots, Fire Wizard Boots (u), Fire Wizard Bottoms, Fire Wizard Bottoms (u), Fire Wizard Hat, Fire Wizard Hat (u), Fire Wizard Robe, Fire Wizard Robes (u), Gold Sapphire Ring, Water Wizard Boots, Water Wizard Boots (u), Water Wizard Bottoms, Water Wizard Bottoms (u), Water Wizard Hat, Water Wizard Hat (u), Water Wizard Robe, Water Wizard Robes (u) |
| 32 | **Imbuement**: Drench I<br>**Spell**: Water Blast<br>**Trang bị**: Water Battlestaff |
| 34 | **Imbuement**: Fracture I<br>**Spell**: Earth Blast<br>**Trang bị**: Earth Battlestaff |
| 36 | **Imbuement**: Burn I<br>**Spell**: Fire Blast<br>**Trang bị**: Fire Battlestaff |
| 40 | **Distraction**: Fake Wizard<br>**Spell**: Air Wave<br>**Trang bị**: Ensnaring Boots, Green Toadskin Shield, Mystic Air Wand, Mystic Earth Wand, Mystic Fire Wand, Mystic Water Wand |
| 42 | **Spell**: Water Wave<br>**Trang bị**: Mystic Air Staff |
| 44 | **Spell**: Earth Wave |
| 45 | **Trang bị**: Basic Mageshield, Nightreed Cloak, Nightreed Mitts, Toxic Powder Wand |
| 46 | **Spell**: Fire Wave |
| 47 | **Trang bị**: Mystic Water Staff |
| 50 | **Astrology node**: Arachi C3, Arachi D3<br>**Imbuement**: Suffocate II<br>**Spell**: Air Surge<br>**Trang bị**: Cursed Circlet, Dust Wizard Boots, Dust Wizard Boots (u), Dust Wizard Bottoms, Dust Wizard Bottoms (u), Dust Wizard Hat, Dust Wizard Hat (u), Dust Wizard Robe, Dust Wizard Robes (u) |
| 52 | **Imbuement**: Drench II<br>**Spell**: Water Surge<br>**Trang bị**: Mystic Earth Staff |
| 53 | **Trang bị**: Mystify Wand |
| 54 | **Imbuement**: Fracture II<br>**Spell**: Earth Surge<br>**Trang bị**: Culfish Shield |
| 55 | **Trang bị**: Forbidden Grimoire, Skulls Staff, Skulls Wand, Steam Wizard Boots, Steam Wizard Boots (u), Steam Wizard Bottoms, Steam Wizard Bottoms (u), Steam Wizard Hat, Steam Wizard Hat (u), Steam Wizard Robe, Steam Wizard Robes (u), Toxic Weaver Hat |
| 56 | **Spell**: Fire Surge |
| 57 | **Imbuement**: Burn II<br>**Trang bị**: Mystic Fire Staff |
| 58 | **Trang bị**: Silt Mass Robe |
| 60 | **Spell**: Air Vortex<br>**Trang bị**: Air Fury Wand, Earth Fury Wand, Fire Fury Wand, Gold Black Opal Amulet, Intermediate Mageshield, Mud Wizard Boots, Mud Wizard Boots (u), Mud Wizard Bottoms, Mud Wizard Bottoms (u), Mud Wizard Hat, Mud Wizard Hat (u), Mud Wizard Robe, Mud Wizard Robes (u), Petrifying Amulet, Water Fury Wand |
| 62 | **Spell**: Water Vortex<br>**Trang bị**: Air Fury Staff, Phantasm Wand |
| 64 | **Spell**: Earth Vortex |
| 65 | **Trang bị**: Smoke Wizard Boots, Smoke Wizard Boots (u), Smoke Wizard Bottoms, Smoke Wizard Bottoms (u), Smoke Wizard Hat, Smoke Wizard Hat (u), Smoke Wizard Robe, Smoke Wizard Robes (u) |
| 66 | **Spell**: Fire Vortex |
| 67 | **Trang bị**: Water Fury Staff |
| 70 | **Spell**: Air Crush, Gust<br>**Trang bị**: Battlemage Mitts, Mist Wizard Boots, Mist Wizard Boots (u), Mist Wizard Bottoms, Mist Wizard Bottoms (u), Mist Wizard Hat, Mist Wizard Hat (u), Mist Wizard Robe, Mist Wizard Robes (u) |
| 72 | **Trang bị**: Earth Fury Staff, Mesmerizing Wand |
| 73 | **Trang bị**: Enchanted Sand Orb |
| 75 | **Imbuement**: Suffocate III<br>**Spell**: Hypnosis, Star Blast, Water Crush<br>**Trang bị**: Advanced Mageshield, Astral Cloak, Fire Fury Staff, Gold Jadestone Amulet, Hypnosis Staff, Lava Wizard Boots, Lava Wizard Boots (u), Lava Wizard Bottoms, Lava Wizard Bottoms (u), Lava Wizard Hat, Lava Wizard Hat (u), Lava Wizard Robe, Lava Wizard Robes (u), Meteorite Air Sceptre, Meteorite Earth Sceptre, Meteorite Fire Sceptre, Meteorite Water Sceptre, Phantom Shield, Phantom Staff, Phantom Wand |
| 77 | **Imbuement**: Drench III<br>**Trang bị**: Sand Waves Wand |
| 79 | **Spell**: Moon Ray |
| 80 | **Astrology node**: Arachi C4, Arachi D4<br>**Spell**: Earth Crush, Sand Burial<br>**Trang bị**: Dark Wizard Cloak, Elemental Wizard Boots, Elemental Wizard Boots (u), Elemental Wizard Bottoms, Elemental Wizard Bottoms (u), Elemental Wizard Hat, Elemental Wizard Hat (u), Elemental Wizard Robe, Elemental Wizard Robes (u), Starblight Wand, Starblighted Mitts |
| 81 | **Imbuement**: Fracture III |
| 82 | **Trang bị**: Palace Wand, Sand Burial Staff, Waking Helmet |
| 83 | **Spell**: Moon Shatter<br>**Trang bị**: Spectre Staff, Spectre Wand, Tornadic Staff |
| 85 | **Spell**: Black Flameblast, Fire Crush<br>**Trang bị**: Cul Belra Ring, Nightscale Bottoms, Nightscale Hat, Nightscale Robe, Spectre Mitts |
| 86 | **Imbuement**: Burn III |
| 87 | **Spell**: Fireball Rain |
| 88 | **Trang bị**: Black Dragon Staff |
| 90 | **Imbuement**: Suffocate IV<br>**Spell**: Air Torrent, Lightning Shock<br>**Spell (Astrology)**: Starfall<br>**Trang bị**: Blood Bottoms, Blood Hat, Blood Heart Gloves, Blood Robe, Blood Spikes Staff, Dracolith Tyrant Amulet, Refined Meteorite Air Sceptre, Refined Meteorite Earth Sceptre, Refined Meteorite Fire Sceptre, Refined Meteorite Water Sceptre |
| 92 | **Imbuement**: Drench IV<br>**Nâng cấp item**: Sanguine Vortex Staff<br>**Spell**: Nightwave, Sanguine Vortex, Water Torrent<br>**Trang bị**: Kelsarin Staff, Sanguine Vortex Staff, Storm Elemental Staff |
| 94 | **Imbuement**: Fracture IV<br>**Spell**: Boulder Blast, Earth Torrent |
| 95 | **Spell (Astrology)**: Meteor Shower<br>**Trang bị**: Drowned Bottoms, Drowned Hat, Drowned Orb, Drowned Robe, Mind Shatter Wand |
| 96 | **Spell**: Dracolith Flameburst, Fire Torrent |
| 97 | **Imbuement**: Burn IV<br>**Spell**: Nova |
| 100 | **Imbuement**: Asphyxiate I |
| 101 | **Imbuement**: Flood I |
| 102 | **Imbuement**: Shatter I |
| 103 | **Imbuement**: Scorch I |
| 105 | **Imbuement**: Asphyxiate II |
| 106 | **Imbuement**: Flood II |
| 107 | **Imbuement**: Shatter II |
| 108 | **Imbuement**: Scorch II |
| 110 | **Imbuement**: Asphyxiate III |
| 111 | **Imbuement**: Flood III |
| 112 | **Imbuement**: Shatter III |
| 113 | **Imbuement**: Scorch III |
| 115 | **Imbuement**: Asphyxiate IV |
| 116 | **Imbuement**: Flood IV |
| 117 | **Imbuement**: Shatter IV |
| 118 | **Imbuement**: Scorch IV |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Budget runes and spell access

Choose a spell and stance that grant the intended Magic XP. Inspect rune costs, element, spell requirements and enemy protection. Rune preservation and matching equipment sets affect sustained cost. A higher spell damage figure cannot establish better training without accuracy, interval, target and replacement rune costs.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Magic Rank 2: +10% XP gained. Magic Rank 5: +10% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
