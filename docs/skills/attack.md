# Attack

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Fen

The stance data identifies XP recipients per damage. Choose an Attack-granting stance with a weapon that supplies its matching accuracy bonus. Fight sustainable targets with reliable hit chance and a manageable food bill. Compare complete kill cycles including turn order and enemy defenses before treating a higher weapon power number as faster training.

## Liên quan trong data

Melee: tăng accuracy và dùng được vũ khí melee theo level.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Stab | Melee | 0.4 |
| Slash | Melee | 0.12 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stone Sword |

2 dòng: quái lv 1–1 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Stone Sword | 0.531 | 0.522 – 0.578 | 0.437 – 0.75 | Attack (0.531), Hitpoints (0.177) | 239 | 53% / 51% | 2,606 | 224.5 | 174.8 – 295.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Stone Sword | 0.547 | 0.537 – 0.595 | 0.448 – 0.788 | Attack (0.547), Hitpoints (0.182) | 246.3 | 52% / 61% | 3,477 | 299.5 | 233.4 – 394.3 |  | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper Dagger, Copper 2H Sword |

5 dòng: quái lv 2–10 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Stab | Copper Dagger | 0.726 | 0.706 – 0.806 | 0.585 – 1.091 | Attack (0.726), Hitpoints (0.241) | 326.7 | 64% / 81% | 4,504 | 109.8 | 84.2 – 151 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Copper Dagger | 1.044 | 1.026 – 1.125 | 0.859 – 1.345 | Attack (1.044), Hitpoints (0.347) | 234.9 | 61% / 27% | 2,596 | 63.3 | 49.5 – 83.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Copper Dagger | 1.173 | 1.147 – 1.28 | 0.953 – 1.579 | Attack (1.173), Hitpoints (0.39) | 263.9 | 69% / 34% | 2,399 | 58.5 | 45.4 – 77.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Copper Dagger | 0.928 | 0.914 – 0.994 | 0.774 – 1.192 | Attack (0.928), Hitpoints (0.308) | 167 | 49% / 32% | 3,144 | 76.7 | 59.9 – 99.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Copper Dagger | 0.658 | 0.65 – 0.695 | 0.545 – 0.801 | Attack (0.658), Hitpoints (0.219) | 98.7 | 34% / 88% | 13,685 | 333.7 | 264.8 – 426.5 |  | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron Dagger, Iron 2H Sword |

6 dòng: quái lv 11–20 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Stab | Iron Dagger | 1.039 | 1.021 – 1.117 | 0.864 – 1.39 | Attack (1.039), Hitpoints (0.346) | 187.1 | 44% / 25% | 2,390 | 31.2 | 24.5 – 40.7 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Iron Dagger | 1.393 | 1.369 – 1.482 | 1.16 – 1.72 | Attack (1.393), Hitpoints (0.463) | 179.2 | 53% / 22% | 1,338 | 17.5 | 13.7 – 22.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Iron Dagger | 1.521 | 1.496 – 1.641 | 1.251 – 1.99 | Attack (1.521), Hitpoints (0.506) | 228.1 | 61% / 39% | 3,772 | 49.2 | 38.7 – 64.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Iron Dagger | 0.883 | 0.875 – 0.927 | 0.732 – 1.027 | Attack (0.883), Hitpoints (0.293) | 49.7 | 33% / 34% | 3,847 | 50.2 | 40.3 – 65.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Iron Dagger | 1.593 | 1.565 – 1.694 | 1.326 – 1.963 | Attack (1.593), Hitpoints (0.53) | 179.2 | 61% / 26% | 2,908 | 38 | 29.9 – 49.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Iron Dagger | 0.696 | 0.688 – 0.738 | 0.577 – 0.854 | Attack (0.696), Hitpoints (0.231) | 89.5 | 27% / 89% | 15,738 | 205.4 | 162.9 – 263 |  | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel Spear |

9 dòng: quái lv 21–30 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Stab | Steel Spear | 1.429 | 1.413 – 1.508 | 1.185 – 1.751 | Attack (1.429), Hitpoints (0.475) | 98.9 | 42% / 84% | 21,589 | 97.5 | 77.4 – 125.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Steel Spear | 2.338 | 2.297 – 2.52 | 1.937 – 3.027 | Attack (2.338), Hitpoints (0.777) | 210.4 | 69% / 5% | 14,589 | 65.9 | 52 – 86 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Steel Spear | 2.291 | 2.258 – 2.445 | 1.908 – 2.887 | Attack (2.291), Hitpoints (0.762) | 147.3 | 6% / 48% | 23,597 | 106.6 | 84.2 – 138.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Steel Spear | 2.419 | 2.382 – 2.569 | 2.014 – 2.972 | Attack (2.419), Hitpoints (0.804) | 145.2 | 66% / 31% | 6,439 | 29.1 | 23 – 37.7 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Steel Spear | 1.612 | 1.591 – 1.722 | 1.341 – 2.068 | Attack (1.612), Hitpoints (0.536) | 145 | 48% / 36% | 13,647 | 61.7 | 48.8 – 80 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Steel Spear | 0.755 | 0.747 – 0.79 | 0.623 – 0.881 | Attack (0.755), Hitpoints (0.251) | 22.6 | 24% / 88% | 36,513 | 165 | 133.1 – 214.7 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Steel Spear | 1.7 | 1.681 – 1.798 | 1.406 – 2.041 | Attack (1.7), Hitpoints (0.565) | 80.5 | 4% / 59% | 37,808 | 170.8 | 136.1 – 222.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Steel Spear | 0.925 | 0.92 – 0.981 | 0.766 – 1.105 | Attack (0.925), Hitpoints (0.308) | 46.2 | 25% / 88% | 40,129 | 181.3 | 145.6 – 234.8 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Steel Spear | 0.886 | 0.879 – 0.94 | 0.739 – 1.072 | Attack (0.886), Hitpoints (0.295) | 57 | 25% / 88% | 49,067 | 221.7 | 178.2 – 287.1 |  | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril Spear |

9 dòng: quái lv 31–40 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Stab | Mithril Spear | 2.288 | 2.256 – 2.462 | 1.912 – 3.06 | Attack (2.288), Hitpoints (0.761) | 171.6 | 54% / 48% | 17,285 | 78.1 | 61 – 101.8 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Mithril Spear | 3.239 | 3.194 – 3.432 | 2.691 – 3.908 | Attack (3.239), Hitpoints (1.077) | 126.7 | 64% / 54% | 35,671 | 161.2 | 127.5 – 208.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Mithril Spear | 3.098 | 3.06 – 3.278 | 2.573 – 3.739 | Attack (3.098), Hitpoints (1.03) | 116.2 | 61% / 56% | 26,426 | 119.4 | 94.3 – 154.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Mithril Spear | 1.216 | 1.204 – 1.292 | 1.009 – 1.496 | Attack (1.216), Hitpoints (0.404) | 78.2 | 29% / 88% | 46,955 | 212.2 | 169.3 – 272.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Mithril Spear | 2.097 | 2.071 – 2.205 | 1.737 – 2.501 | Attack (2.097), Hitpoints (0.697) | 75.5 | 42% / 35% | 15,497 | 70 | 56 – 91.3 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Mithril Spear | 0.928 | 1.029 – 3.135 | 0.831 – 4.117 | Attack (0.928), Hitpoints (0.308) | 33.4 | 73% / 56% | 16,755 | 75.7 | 56.5 – 96.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Mithril Spear | 1.644 | 1.631 – 1.741 | 1.367 – 1.955 | Attack (1.644), Hitpoints (0.547) | 54.8 | 33% / 4% | 35,308 | 159.5 | 128.2 – 207.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Mithril Spear | 1.486 | 1.475 – 1.576 | 1.238 – 1.78 | Attack (1.486), Hitpoints (0.494) | 58.2 | 3% / 4% | 24,133 | 109 | 87.7 – 141.7 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Mithril Spear | 2.137 | 2.115 – 2.251 | 1.776 – 2.524 | Attack (2.137), Hitpoints (0.711) | 64.1 | 43% / 39% | 26,117 | 118 | 94.9 – 153.2 |  | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Ironsteel Polearm |

21 dòng: quái lv 41–50 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Stab | Ironsteel Polearm | 0.726 | 0.764 – 0.849 | 0.627 – 1.935 | Attack (0.726), Hitpoints (0.241) | 21.8 | 33% / 88% | 52,986 | 194 | 154.6 – 252.3 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Ironsteel Polearm | 3.804 | 3.739 – 3.991 | 3.152 – 4.532 | Attack (3.804), Hitpoints (1.265) | 107 | 61% / 49% | 32,813 | 120.1 | 94.8 – 155 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Ironsteel Polearm | 3.463 | 3.41 – 3.653 | 2.872 – 4.168 | Attack (3.463), Hitpoints (1.151) | 103.9 | 62% / 31% | 22,343 | 81.8 | 64.7 – 105.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Ironsteel Polearm | 1.708 | 1.694 – 1.803 | 1.422 – 2.024 | Attack (1.708), Hitpoints (0.568) | 56.9 | 31% / 88% | 49,854 | 182.5 | 146.7 – 236.3 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Ironsteel Polearm | 3.589 | 3.545 – 3.81 | 2.981 – 4.353 | Attack (3.589), Hitpoints (1.193) | 124.2 | 6% / 48% | 22,186 | 81.2 | 64.2 – 105 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Ironsteel Polearm | 2.724 | 2.692 – 2.861 | 2.256 – 3.24 | Attack (2.724), Hitpoints (0.906) | 76.6 | 47% / 3% | 15,121 | 55.4 | 44.2 – 72.2 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Ironsteel Polearm | 3.538 | 3.479 – 3.734 | 2.934 – 4.254 | Attack (3.538), Hitpoints (1.176) | 106.1 | 58% / 5% | 26,132 | 95.7 | 75.5 – 123.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Ironsteel Polearm | 1.264 | 1.256 – 1.333 | 1.047 – 1.504 | Attack (1.264), Hitpoints (0.42) | 34.5 | 23% / 89% | 99,951 | 365.9 | 293.9 – 474.2 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Ironsteel Polearm | 2.613 | 2.577 – 2.712 | 2.132 – 3.031 | Attack (2.613), Hitpoints (0.869) | 28.7 | 46% / 63% | 42,412 | 155.3 | 124.9 – 203.2 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Ironsteel Polearm | 3.911 | 3.862 – 4.09 | 3.244 – 4.572 | Attack (3.911), Hitpoints (1.3) | 66.4 | 6% / 59% | 43,313 | 158.6 | 127.4 – 206.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Ironsteel Polearm | 3.591 | 3.529 – 3.772 | 2.963 – 4.3 | Attack (3.591), Hitpoints (1.194) | 115.4 | 64% / 31% | 21,562 | 78.9 | 62.4 – 102 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Ironsteel Polearm | 3.978 | 3.927 – 4.2 | 3.296 – 4.795 | Attack (3.978), Hitpoints (1.323) | 99.5 | 65% / 54% | 41,853 | 153.2 | 121.5 – 197.4 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Ironsteel Polearm | 1.464 | 1.545 – 1.737 | 1.278 – 3.781 | Attack (1.464), Hitpoints (0.487) | 52.7 | 58% / 53% | 45,358 | 166 | 126.6 – 216.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Ironsteel Polearm | 1.347 | 1.337 – 1.417 | 1.115 – 1.578 | Attack (1.347), Hitpoints (0.448) | 34.6 | 24% / 9% | 57,131 | 209.1 | 168 – 271.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Ironsteel Polearm | 0.667 | 0.734 – 2.777 | 0.598 – 3.588 | Attack (0.667), Hitpoints (0.222) | 16.7 | 55% / 34% | 16,247 | 59.5 | 45.8 – 76.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Ironsteel Polearm | 3.939 | 3.87 – 4.118 | 3.243 – 4.665 | Attack (3.939), Hitpoints (1.31) | 93.3 | 63% / 53% | 26,999 | 98.8 | 78.3 – 127.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Ironsteel Polearm | 1.976 | 1.958 – 2.077 | 1.637 – 2.329 | Attack (1.976), Hitpoints (0.657) | 46.8 | 33% / 35% | 26,542 | 97.2 | 78 – 127.1 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Ironsteel Polearm | 1.477 | 1.558 – 1.723 | 1.285 – 3.707 | Attack (1.477), Hitpoints (0.491) | 47.5 | 6% / 34% | 33,614 | 123 | 94.5 – 160.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Ironsteel Polearm | 2.84 | 2.811 – 2.986 | 2.365 – 3.342 | Attack (2.84), Hitpoints (0.944) | 60.9 | 44% / 63% | 52,611 | 192.6 | 154.9 – 249.9 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Ironsteel Polearm | 0.955 | 1.001 – 1.109 | 0.826 – 2.396 | Attack (0.955), Hitpoints (0.318) | 23.2 | 37% / 38% | 27,470 | 100.6 | 80.2 – 131.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Ironsteel Polearm | 3.42 | 3.367 – 3.571 | 2.822 – 4.017 | Attack (3.42), Hitpoints (1.137) | 85.5 | 59% / 36% | 25,150 | 92.1 | 73.2 – 119.5 |  | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune Spear, Rune 2H Sword |

20 dòng: quái lv 51–60 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Stab | Rune Spear | 1.218 | 1.279 – 1.411 | 1.056 – 3.243 | Attack (1.218), Hitpoints (0.405) | 33.2 | 43% / 3% | 32,121 | 99.5 | 77.6 – 130 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Rune Spear | 2.261 | 2.241 – 2.371 | 1.862 – 2.646 | Attack (2.261), Hitpoints (0.752) | 31.3 | 31% / 33% | 25,332 | 78.5 | 63.1 – 102.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Rune Spear | 4.864 | 4.777 – 5.092 | 4.013 – 5.771 | Attack (4.864), Hitpoints (1.617) | 97.3 | 67% / 46% | 37,182 | 115.2 | 91.4 – 148.4 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Rune Spear | 2.579 | 2.552 – 2.731 | 2.139 – 3.164 | Attack (2.579), Hitpoints (0.858) | 82.9 | 36% / 49% | 51,861 | 160.7 | 127.9 – 209.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Rune Spear | 2.951 | 2.922 – 3.093 | 2.457 – 3.468 | Attack (2.951), Hitpoints (0.981) | 57.7 | 42% / 32% | 24,358 | 75.5 | 60.7 – 98.1 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Rune Spear | 0.586 | 0.583 – 0.62 | 0.485 – 0.697 | Attack (0.586), Hitpoints (0.195) | 13.2 | 8% / 31% | 32,487 | 100.7 | 81.4 – 132 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Rune Spear | 0.709 | 0.741 – 0.824 | 0.612 – 1.874 | Attack (0.709), Hitpoints (0.236) | 18.2 | 27% / 9% | 103,710 | 321.4 | 257.1 – 417.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Rune Spear | 1.202 | 1.195 – 1.278 | 1.005 – 1.479 | Attack (1.202), Hitpoints (0.4) | 54.1 | 2% / 9% | 117,748 | 364.9 | 293.2 – 471.4 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Rune Spear | 0.342 | 0.378 – 2.438 | 0.304 – 3.191 | Attack (0.342), Hitpoints (0.114) | 6.4 | 45% / 9% | 65,134 | 201.8 | 157.3 – 256.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Rune Spear | 4.172 | 4.108 – 4.368 | 3.451 – 4.914 | Attack (4.172), Hitpoints (1.387) | 79.9 | 62% / 3% | 29,484 | 91.4 | 72.8 – 119.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Rune Spear | 4.358 | 4.308 – 4.571 | 3.62 – 5.069 | Attack (4.358), Hitpoints (1.449) | 53 | 57% / 59% | 61,347 | 190.1 | 152.8 – 247.9 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Rune Spear | 1.498 | 1.485 – 1.573 | 1.24 – 1.755 | Attack (1.498), Hitpoints (0.498) | 26.4 | 23% / 9% | 71,385 | 221.2 | 178.1 – 286.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Rune Spear | 3.818 | 3.772 – 4.018 | 3.165 – 4.51 | Attack (3.818), Hitpoints (1.27) | 71.6 | 52% / 52% | 55,856 | 173.1 | 138.7 – 225.4 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Rune Spear | 0.793 | 0.831 – 0.922 | 0.684 – 2.303 | Attack (0.793), Hitpoints (0.264) | 18.3 | 3% / 34% | 35,960 | 111.4 | 88.8 – 145.3 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Rune Spear | 4.441 | 4.383 – 4.63 | 3.681 – 5.158 | Attack (4.441), Hitpoints (1.476) | 70.1 | 59% / 58% | 57,039 | 176.8 | 141.7 – 230.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Rune Spear | 0.397 | 0.438 – 2.47 | 0.353 – 3.231 | Attack (0.397), Hitpoints (0.132) | 6.9 | 42% / 39% | 50,323 | 155.9 | 122 – 200.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Rune Spear | 1.55 | 1.53 – 1.618 | 1.267 – 1.808 | Attack (1.55), Hitpoints (0.515) | 17.4 | 24% / 9% | 112,795 | 349.5 | 282.8 – 451 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Rune Spear | 1.777 | 1.76 – 1.865 | 1.466 – 2.075 | Attack (1.777), Hitpoints (0.591) | 26.2 | 25% / 41% | 35,804 | 111 | 89.3 – 145.1 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Rune Spear | 1.374 | 1.511 – 4.526 | 1.231 – 5.854 | Attack (1.374), Hitpoints (0.457) | 22.5 | 71% / 6% | 50,575 | 156.7 | 120.4 – 201.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Rune Spear | 1.335 | 1.474 – 3.986 | 1.195 – 5.165 | Attack (1.335), Hitpoints (0.444) | 24 | 69% / 34% | 37,904 | 117.5 | 90.5 – 150.9 |  | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel Spear |

18 dòng: quái lv 61–70 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Stab | Dawnsteel Spear | 1.23 | 1.355 – 2.617 | 1.101 – 3.415 | Attack (1.23), Hitpoints (0.409) | 17.6 | 41% / 9% | 120,856 | 136.6 | 108.3 – 174.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Dawnsteel Spear | 1.312 | 1.369 – 1.522 | 1.132 – 3.171 | Attack (1.312), Hitpoints (0.436) | 19.4 | 36% / 31% | 38,710 | 43.8 | 35.1 – 57.1 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Dawnsteel Spear | 0.934 | 0.973 – 1.079 | 0.804 – 2.142 | Attack (0.934), Hitpoints (0.311) | 13.8 | 27% / 9% | 123,557 | 139.7 | 112.6 – 180.2 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Dawnsteel Spear | 2.214 | 2.327 – 2.565 | 1.92 – 5.539 | Attack (2.214), Hitpoints (0.736) | 32.7 | 6% / 5% | 48,638 | 55 | 43.3 – 71.8 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Dawnsteel Spear | 1.948 | 1.931 – 2.047 | 1.612 – 2.279 | Attack (1.948), Hitpoints (0.648) | 29.2 | 26% / 9% | 112,022 | 126.7 | 101.9 – 163.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Dawnsteel Spear | 2.484 | 2.45 – 2.59 | 2.03 – 2.891 | Attack (2.484), Hitpoints (0.826) | 20.3 | 34% / 41% | 41,652 | 47.1 | 38.1 – 61.7 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Dawnsteel Spear | 2.798 | 2.775 – 2.943 | 2.317 – 3.279 | Attack (2.798), Hitpoints (0.93) | 37 | 34% / 36% | 50,455 | 57 | 45.8 – 74.8 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Dawnsteel Spear | 0.94 | 0.981 – 1.089 | 0.809 – 2.191 | Attack (0.94), Hitpoints (0.312) | 13.2 | 27% / 9% | 128,665 | 145.5 | 117.3 – 187.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Dawnsteel Spear | 5.051 | 4.983 – 5.271 | 4.185 – 5.908 | Attack (5.051), Hitpoints (1.679) | 75.8 | 64% / 29% | 35,996 | 40.7 | 32.5 – 53.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Dawnsteel Spear | 5.091 | 5.042 – 5.339 | 4.231 – 5.932 | Attack (5.091), Hitpoints (1.693) | 53.9 | 59% / 6% | 74,413 | 84.1 | 67.6 – 109.6 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Dawnsteel Spear | 4.214 | 4.173 – 4.418 | 3.503 – 4.904 | Attack (4.214), Hitpoints (1.401) | 54.2 | 48% / 58% | 75,019 | 84.8 | 68.2 – 110.5 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Dawnsteel Spear | 1.193 | 1.317 – 5.243 | 1.068 – 6.812 | Attack (1.193), Hitpoints (0.397) | 15.6 | 72% / 61% | 77,785 | 87.9 | 67.7 – 113.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Dawnsteel Spear | 4.212 | 4.168 – 4.417 | 3.496 – 4.897 | Attack (4.212), Hitpoints (1.4) | 51.2 | 47% / 6% | 73,207 | 82.8 | 66.5 – 107.9 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Dawnsteel Spear | 5.44 | 5.361 – 5.663 | 4.511 – 6.326 | Attack (5.44), Hitpoints (1.809) | 67.1 | 62% / 55% | 70,620 | 79.8 | 64.1 – 103.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Dawnsteel Spear | 4.13 | 4.077 – 4.316 | 3.409 – 4.799 | Attack (4.13), Hitpoints (1.373) | 47.1 | 52% / 36% | 46,836 | 53 | 42.5 – 69.3 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Dawnsteel Spear | 1.762 | 1.738 – 1.838 | 1.439 – 2.05 | Attack (1.762), Hitpoints (0.586) | 19.8 | 24% / 91% | 112,802 | 127.5 | 103.2 – 163.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Dawnsteel Spear | 4.093 | 4.042 – 4.264 | 3.361 – 4.751 | Attack (4.093), Hitpoints (1.361) | 42.8 | 51% / 37% | 59,860 | 67.7 | 54.3 – 88.6 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Dawnsteel Spear | 2.855 | 2.816 – 2.975 | 2.332 – 3.314 | Attack (2.855), Hitpoints (0.949) | 21.1 | 36% / 33% | 50,665 | 57.3 | 46.3 – 75.1 |  | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon Spear, Dragon Scimitar |

21 dòng: quái lv 71–80 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Stab | Dragon Spear | 0.814 | 0.898 – 4.317 | 0.726 – 5.661 | Attack (0.814), Hitpoints (0.271) | 9.4 | 56% / 33% | 42,523 | 48.1 | 37.3 – 61.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Dragon Spear | 3.422 | 3.393 – 3.596 | 2.833 – 4.01 | Attack (3.422), Hitpoints (1.138) | 37.1 | 37% / 29% | 38,315 | 43.3 | 34.8 – 56.8 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Dragon Spear | 2.506 | 2.482 – 2.625 | 2.069 – 2.924 | Attack (2.506), Hitpoints (0.833) | 25.6 | 3% / 9% | 117,350 | 132.7 | 106.8 – 171.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Dragon Spear | 3.58 | 3.549 – 3.752 | 2.95 – 4.171 | Attack (3.58), Hitpoints (1.19) | 34.6 | 38% / 31% | 42,856 | 48.5 | 38.9 – 63.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Dragon Spear | 2.417 | 2.389 – 2.53 | 1.993 – 2.823 | Attack (2.417), Hitpoints (0.803) | 22.2 | 29% / 91% | 119,272 | 134.8 | 108.9 – 173.5 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Dragon Spear | 2.649 | 2.62 – 2.766 | 2.182 – 3.092 | Attack (2.649), Hitpoints (0.881) | 26.2 | 28% / 35% | 62,216 | 70.3 | 56.6 – 92 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Dragon Spear | 2.321 | 2.287 – 2.42 | 1.897 – 2.696 | Attack (2.321), Hitpoints (0.772) | 16.7 | 28% / 91% | 122,613 | 138.6 | 112.1 – 177.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Dragon Spear | 0.146 | 0.162 – 3.428 | 0.13 – 4.513 | Attack (0.146), Hitpoints (0.049) | 0.7 | 49% / 41% | 47,580 | 53.8 | 43.2 – 69.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Dragon Spear | 1.728 | 1.705 – 1.804 | 1.415 – 2.017 | Attack (1.728), Hitpoints (0.574) | 15.7 | 2% / 91% | 145,885 | 164.9 | 133.4 – 211.7 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Dragon Spear | 1.457 | 1.428 – 1.509 | 1.184 – 1.69 | Attack (1.457), Hitpoints (0.484) | 3.5 | 19% / 92% | 127,717 | 144.4 | 116.5 – 185.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Dragon Spear | 5.851 | 5.785 – 6.088 | 4.811 – 6.788 | Attack (5.851), Hitpoints (1.946) | 40.5 | 6% / 6% | 88,236 | 99.8 | 80.1 – 130.6 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Dragon Spear | 5.817 | 5.748 – 6.088 | 4.829 – 6.802 | Attack (5.817), Hitpoints (1.934) | 65.4 | 6% / 58% | 85,327 | 96.5 | 77.6 – 125.3 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Dragon Spear | 0.787 | 0.816 – 0.901 | 0.678 – 1.746 | Attack (0.787), Hitpoints (0.262) | 7.6 | 19% / 91% | 163,332 | 184.7 | 149 – 237.3 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Stab | Dragon Spear | 1.194 | 1.177 – 1.246 | 0.973 – 1.388 | Attack (1.194), Hitpoints (0.397) | 9.3 | 14% / 91% | 219,261 | 247.9 | 200.2 – 318.1 |  | 0.01 | Windy Plains |
| Baby Wurm | 79 | Stab | Dragon Spear | 0.015 | 0.017 – 3.367 | 0.014 – 4.432 | Attack (0.015), Hitpoints (0.005) | 0.1 | 47% / 39% | 78,696 | 89 | 71.5 – 115.8 |  | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Stab | Dragon Spear | 0.913 | 0.949 – 1.052 | 0.786 – 2.055 | Attack (0.913), Hitpoints (0.304) | 9.1 | 23% / 91% | 148,663 | 168.1 | 135.7 – 216 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Stab | Dragon Spear | 4.199 | 4.612 – 5.821 | 3.763 – 7.534 | Attack (4.199), Hitpoints (1.396) | 42.5 | 7% / 58% | 77,364 | 87.5 | 68.9 – 113.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Dragon Spear | 3.469 | 3.438 – 3.635 | 2.859 – 4.041 | Attack (3.469), Hitpoints (1.153) | 35.5 | 38% / 35% | 51,079 | 57.8 | 46.4 – 75.8 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Dragon Spear | 1.418 | 1.398 – 1.479 | 1.154 – 1.649 | Attack (1.418), Hitpoints (0.471) | 8.5 | 18% / 92% | 189,423 | 214.2 | 172.9 – 275 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Dragon Spear | 4.274 | 4.214 – 4.44 | 3.488 – 4.952 | Attack (4.274), Hitpoints (1.421) | 25.6 | 44% / 63% | 100,948 | 114.1 | 91.9 – 149.2 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Dragon Spear | 2.129 | 2.095 – 2.219 | 1.737 – 2.47 | Attack (2.129), Hitpoints (0.708) | 12.8 | 24% / 75% | 154,389 | 174.5 | 141.1 – 228.8 |  | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword |

23 dòng: quái lv 81–90 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Stab | Black Dragon Spear | 5.017 | 5.522 – 7.316 | 4.497 – 9.488 | Attack (5.017), Hitpoints (1.668) | 49.1 | 78% / 47% | 75,715 | 81.6 | 64 – 105.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Black Dragon Spear | 1.136 | 1.176 – 1.299 | 0.976 – 2.12 | Attack (1.136), Hitpoints (0.378) | 6.8 | 2% / 91% | 106,093 | 114.3 | 92.2 – 147 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Black Dragon Spear | 5.399 | 5.341 – 5.65 | 4.445 – 6.282 | Attack (5.399), Hitpoints (1.795) | 38.9 | 49% / 58% | 105,935 | 114.2 | 91.6 – 149.6 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Stab | Black Dragon Spear | 4.451 | 4.399 – 4.644 | 3.665 – 5.177 | Attack (4.451), Hitpoints (1.48) | 33.4 | 43% / 3% | 64,358 | 69.4 | 55.7 – 91 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Stab | Black Dragon Spear | 0.745 | 0.823 – 4.491 | 0.662 – 5.849 | Attack (0.745), Hitpoints (0.248) | 5.4 | 52% / 34% | 54,574 | 58.8 | 46.5 – 76 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Black Dragon Spear | 3.003 | 2.962 – 3.134 | 2.453 – 3.496 | Attack (3.003), Hitpoints (0.998) | 19.3 | 29% / 34% | 65,279 | 70.3 | 57 – 92.3 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Black Dragon Spear | 2.206 | 2.505 – 4.575 | 2.025 – 6.071 | Attack (2.206), Hitpoints (0.734) | 5.5 | 7% / 38% | 74,293 | 80.1 | 64.5 – 104.6 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Black Dragon Spear | 1.002 | 1.035 – 1.136 | 0.863 – 1.577 | Attack (1.002), Hitpoints (0.333) | 3.3 | 17% / 92% | 198,151 | 213.6 | 172 – 274.7 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Black Dragon Spear | 1.194 | 1.245 – 1.376 | 1.027 – 2.747 | Attack (1.194), Hitpoints (0.397) | 11.2 | 27% / 91% | 181,241 | 195.3 | 157.7 – 250.9 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Black Dragon Spear | 1.271 | 1.253 – 1.326 | 1.034 – 1.478 | Attack (1.271), Hitpoints (0.422) | 8.2 | 14% / 91% | 235,943 | 254.3 | 205.3 – 326.6 |  | 0 | Windy Plains |
| Black Dragon | 85 | Stab | Black Dragon Spear | 6.453 | 6.362 – 6.706 | 5.295 – 7.477 | Attack (6.453), Hitpoints (2.146) | 39.2 | 59% / 6% | 105,999 | 114.2 | 91.7 – 149.7 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Black Dragon Spear | 3.693 | 3.642 – 3.846 | 3.016 – 4.286 | Attack (3.693), Hitpoints (1.228) | 21.7 | 33% / 59% | 126,809 | 136.7 | 110.4 – 179 |  | 0 | Windy Plains |
| Blood Imp | 86 | Stab | Black Dragon Spear | 3.03 | 2.99 – 3.163 | 2.476 – 3.53 | Attack (3.03), Hitpoints (1.008) | 18.4 | 30% / 37% | 69,029 | 74.4 | 60.2 – 97.6 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Black Dragon Spear | 1.86 | 1.832 – 1.938 | 1.516 – 2.158 | Attack (1.86), Hitpoints (0.619) | 10.8 | 2% / 92% | 198,798 | 214.2 | 173.1 – 274.6 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Black Dragon Spear | 2.665 | 2.63 – 2.777 | 2.176 – 3.097 | Attack (2.665), Hitpoints (0.886) | 14.5 | 27% / 37% | 73,779 | 79.5 | 64.3 – 104.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Black Dragon Spear | 5.222 | 5.143 – 5.421 | 4.26 – 6.042 | Attack (5.222), Hitpoints (1.736) | 27.6 | 53% / 35% | 73,766 | 79.5 | 64 – 104 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Stab | Black Dragon Spear | 6.058 | 5.936 – 6.283 | 4.938 – 7.013 | Attack (6.058), Hitpoints (2.014) | 31.1 | 56% / 63% | 114,963 | 123.9 | 99.6 – 162.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Black Dragon Spear | 5.039 | 4.955 – 5.241 | 4.114 – 5.846 | Attack (5.039), Hitpoints (1.676) | 23.3 | 52% / 36% | 77,812 | 83.9 | 67.6 – 109.8 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Stab | Black Dragon Spear | 5.795 | 5.706 – 6.011 | 4.734 – 6.712 | Attack (5.795), Hitpoints (1.927) | 33.2 | 59% / 31% | 71,390 | 76.9 | 61.8 – 101 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Black Dragon Spear | 4.585 | 4.522 – 4.778 | 3.745 – 5.322 | Attack (4.585), Hitpoints (1.525) | 21.2 | 43% / 62% | 124,869 | 134.6 | 108.8 – 176.3 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Stab | Black Dragon Spear | 1.67 | 1.643 – 1.737 | 1.359 – 1.938 | Attack (1.67), Hitpoints (0.555) | 7.7 | 19% / 92% | 221,043 | 238.2 | 192.3 – 306.1 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Black Dragon Spear | 6.463 | 6.379 – 6.717 | 5.301 – 7.49 | Attack (6.463), Hitpoints (2.149) | 35.9 | 61% / 55% | 104,476 | 112.6 | 90.4 – 147.8 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Black Dragon Spear | 5.374 | 5.267 – 5.566 | 4.373 – 6.231 | Attack (5.374), Hitpoints (1.787) | 7.3 | 52% / 69% | 126,868 | 136.7 | 110.4 – 178.8 |  | 0 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword |

26 dòng: quái lv 91–99 × style, stance cho Attack XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Stab | Black Dragon Spear | 2.163 | 2.131 – 2.255 | 1.764 – 2.514 | Attack (2.163), Hitpoints (0.719) | 11.6 | 23% / 61% | 147,187 | 94.6 | 76.5 – 124 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Black Dragon Spear | 6.356 | 6.258 – 6.597 | 5.189 – 7.363 | Attack (6.356), Hitpoints (2.114) | 34 | 61% / 4% | 94,315 | 60.6 | 48.7 – 79.6 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Black Dragon Spear | 3.532 | 3.463 – 3.662 | 2.876 – 4.094 | Attack (3.532), Hitpoints (1.175) | 8.6 | 39% / 7% | 146,146 | 94 | 75.9 – 122.8 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Black Dragon Spear | 3.15 | 3.099 – 3.281 | 2.574 – 3.654 | Attack (3.15), Hitpoints (1.047) | 16.2 | 3% / 41% | 100,335 | 64.5 | 52.2 – 84.7 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Black Dragon Spear | 5.162 | 5.095 – 5.359 | 4.233 – 5.988 | Attack (5.162), Hitpoints (1.716) | 31.4 | 44% / 68% | 174,001 | 111.9 | 89.9 – 146.6 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragonrune Greatsword | 0.002 | 0.002 – 1.852 | 0.001 – 2.424 | Attack (0.002), Strength (0.004), Hitpoints (0.002) | 0 | 71% / 58% | 108,591 | 69.8 | 56.1 – 91.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Black Dragon Spear | 0.675 | 0.747 – 2.35 | 0.6 – 3.11 | Attack (0.675), Hitpoints (0.225) | 3.7 | 26% / 52% | 105,643 | 67.9 | 54.7 – 88.6 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Black Dragon Spear | 6.545 | 6.42 – 6.811 | 5.342 – 7.591 | Attack (6.545), Hitpoints (2.176) | 14 | 56% / 7% | 123,046 | 79.1 | 64 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Stab | Black Dragon Spear | 1.73 | 1.703 – 1.804 | 1.409 – 2.011 | Attack (1.73), Hitpoints (0.575) | 10 | 18% / 66% | 120,035 | 77.2 | 62.3 – 101 |  | 0 | Storm Valley |
| Storm Fang | 92 | Stab | Black Dragon Spear | 3.2 | 3.155 – 3.337 | 2.615 – 3.716 | Attack (3.2), Hitpoints (1.064) | 19.5 | 3% / 51% | 118,805 | 76.4 | 61.8 – 100.2 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Stab | Black Dragon Spear | 6.679 | 6.59 – 6.953 | 5.473 – 7.738 | Attack (6.679), Hitpoints (2.221) | 42.9 | 57% / 7% | 134,134 | 86.2 | 69.2 – 112.9 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Black Dragon Spear | 6.518 | 6.41 – 6.776 | 5.325 – 7.545 | Attack (6.518), Hitpoints (2.167) | 37.6 | 56% / 66% | 151,662 | 97.5 | 78.3 – 127.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Black Dragon Spear | 2.782 | 2.741 – 2.901 | 2.273 – 3.231 | Attack (2.782), Hitpoints (0.925) | 16.5 | 26% / 53% | 109,782 | 70.6 | 57.1 – 92.7 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Black Dragon Spear | 5.63 | 5.555 – 5.847 | 4.612 – 6.524 | Attack (5.63), Hitpoints (1.872) | 34.9 | 53% / 47% | 96,562 | 62.1 | 49.9 – 81.5 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Black Dragon Spear | 3.549 | 3.899 – 7.253 | 3.179 – 9.397 | Attack (3.549), Hitpoints (1.18) | 25.6 | 75% / 67% | 118,263 | 76 | 59.6 – 98.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Black Dragon Spear | 0.901 | 0.995 – 3.168 | 0.802 – 4.171 | Attack (0.901), Hitpoints (0.3) | 6.3 | 38% / 63% | 133,090 | 85.6 | 69 – 111.3 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Black Dragon Spear | 1.648 | 1.624 – 1.719 | 1.342 – 1.918 | Attack (1.648), Hitpoints (0.548) | 9.3 | 17% / 67% | 185,790 | 119.4 | 96.5 – 156.2 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Black Dragon Spear | 2.679 | 2.63 – 2.782 | 2.182 – 3.104 | Attack (2.679), Hitpoints (0.891) | 9.4 | 25% / 52% | 99,509 | 64 | 51.7 – 83.7 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Black Dragon Spear | 1.188 | 1.312 – 4.841 | 1.058 – 6.299 | Attack (1.188), Hitpoints (0.395) | 8 | 54% / 48% | 94,744 | 60.9 | 48.2 – 78.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Black Dragon Spear | 2.032 | 2.242 – 6.697 | 1.817 – 8.762 | Attack (2.032), Hitpoints (0.676) | 13.4 | 69% / 65% | 117,674 | 75.7 | 59.2 – 97.6 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Black Dragon Spear | 0.503 | 0.556 – 2.994 | 0.446 – 3.947 | Attack (0.503), Hitpoints (0.167) | 3.1 | 37% / 64% | 109,778 | 70.6 | 56.8 – 91.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Black Dragon Spear | 5.402 | 5.301 – 5.614 | 4.412 – 6.266 | Attack (5.402), Hitpoints (1.796) | 19.7 | 52% / 49% | 117,911 | 75.8 | 61.3 – 99.4 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Stab | Black Dragon Spear | 1.746 | 1.722 – 1.821 | 1.421 – 2.026 | Attack (1.746), Hitpoints (0.581) | 7.5 | 19% / 67% | 176,771 | 113.7 | 91.7 – 148.6 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Black Dragon Spear | 6.273 | 6.17 – 6.514 | 5.118 – 7.263 | Attack (6.273), Hitpoints (2.086) | 26.3 | 55% / 67% | 119,412 | 76.8 | 61.8 – 100.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Black Dragon Spear | 1.75 | 1.715 – 1.818 | 1.423 – 2.03 | Attack (1.75), Hitpoints (0.582) | 6.1 | 18% / 67% | 155,617 | 100 | 80.7 – 130.8 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Black Dragon Spear | 1.33 | 1.3 – 1.375 | 1.079 – 1.54 | Attack (1.33), Hitpoints (0.442) | 0.6 | 14% / 73% | 102,395 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |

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
| Melee Initiate | 0% |  |
| Apprentice Swordsman | 5% | +10% Attack XP |
| Journeyman Swordsman | 10% | +8% Stab Attack Bonus; +8% Slash Attack Bonus; +8% Crush Attack Bonus; +8% Block Attack Bonus |
| Skilled Swordsman | 20% | -10% Evasion Rating [khi: Đang đánh ở Combat Areas]; -10% Evasion Rating [khi: Đang đánh ở Slayer Zones] |
| Veteran Swordsman | 40% | +10% Attack XP; +5% of max hit as min hit for Melee only |
| Prime Swordsman | 65% | Coming Soon |
| Expert Swordsman | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 36 |
| Easy | 2 | 39 |
| Adept | 3 | 36 |
| Intermediate | 5 | 25 |
| Hard | 8 | 21 |
| Expert | 12 | 3 |
| **Tổng** |  | 160 |


### Danh sách task

#### Novice (36 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 10 |
| 2 | Combat Kill Enemy ×100 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×70 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Melee] |
| 14 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Melee] |
| 15 | Combat Kill Enemy ×70 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Melee] |
| 16 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 17 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 18 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 19 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 20 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 21 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 22 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 23 | Combat Kill Enemy ×20 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 24 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Magic] |
| 25 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Magic] |
| 26 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Magic] |
| 27 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 28 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 29 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 30 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 31 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 32 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 33 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 34 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 35 | Combat Kill Enemy ×1 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 36 | Khi: Đang trang bị Amulet of Melee |


#### Easy (39 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 30 |
| 2 | Combat Kill Enemy ×800 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Melee] |
| 14 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Melee] |
| 15 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Melee] |
| 16 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 17 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 18 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 19 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 20 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 21 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 22 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 23 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 24 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Magic] |
| 25 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Magic] |
| 26 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Magic] |
| 27 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 28 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 29 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 30 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 31 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 32 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 33 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 34 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 35 | Combat Kill Enemy ×28 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 36 | Combat Kill Enemy ×1 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Melee) |
| 37 | Combat Kill Enemy ×1 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 38 | Combat Kill Enemy ×1 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 39 | Khi: Đang trang bị Bone Scythe |


#### Adept (36 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 60 |
| 2 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 13 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 14 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 15 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 16 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 17 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 18 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 19 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 20 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 21 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 22 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 23 | Combat Kill Enemy ×900 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 24 | Combat Kill Enemy ×900 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 25 | Combat Kill Enemy ×800 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 26 | Combat Kill Enemy ×120 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 27 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 2.13m) |
| 28 | Combat Kill Enemy ×1 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 29 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 3.72m) |
| 30 | Combat Kill Enemy ×30 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Melee) |
| 31 | Combat Kill Enemy ×15 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 32 | Combat Kill Enemy ×20 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 33 | Combat Kill Enemy ×1 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 34 | Combat Kill Enemy ×1 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 35 | Khi: Đang trang bị Elite Amulet of Melee |
| 36 | Khi: Đang trang bị Toxic Razors Scimitar |


#### Intermediate (25 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 80 |
| 2 | Combat Kill Enemy ×4,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 7 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 8 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 9 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 13 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 14 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 1.46m) |
| 15 | Combat Kill Enemy ×80 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 16 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 2.33m) |
| 17 | Combat Kill Enemy ×40 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 18 | Combat Kill Enemy ×80 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 19 | Combat Kill Enemy ×80 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 20 | Combat Kill Enemy ×20 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 21 | Khi: Đang trang bị Staggering Lash Greatsword |
| 22 | Khi: Đang trang bị Phantasm Sword |
| 23 | Khi: Đang trang bị Scorpion Sting Mallet |
| 24 | Khi: Đang trang bị Vicious Stabs Dagger |
| 25 | Khi: Đang trang bị Lacerating Swipes Claws |


#### Hard (21 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 92 |
| 2 | Combat Kill Enemy ×8,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×7,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×7,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 5 | Combat Kill Enemy ×4,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 6 | Combat Kill Enemy ×6,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 7 | Combat Kill Enemy ×5,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 8 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 1.05m) |
| 9 | Combat Kill Enemy ×240 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 10 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 1.93m) |
| 11 | Combat Kill Enemy ×160 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 12 | Combat Kill Enemy ×40 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 13 | Khi: Đang trang bị Vampire Cloak |
| 14 | Khi: Đang trang bị Starblight Sword |
| 15 | Khi: Đang trang bị Palace Scimitar |
| 16 | Khi: Đang trang bị Starslash Katana |
| 17 | Khi: Đang trang bị Blood Reap Scythe |
| 18 | Khi: Đang trang bị Kelsarin Maul |
| 19 | Khi: Đang trang bị Flaying Grasp Whip |
| 20 | Khi: Đang trang bị Dark Abyss Mallet |
| 21 | Khi: Đang trang bị Dracolith Ravager Amulet |


#### Expert (3 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 99 |
| 2 | Combat Kill Enemy ×120 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 3 | Đạt: Có pet Fen |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Fen |  | Ngẫu nhiên khi nhận XP Attack (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% Accuracy Rating |


## Shop liên quan

### Purchase ở mục khác yêu cầu level Attack (1)

| Lv | Tên |
|---|---|
| 10 | Battle Loadout |

Chi tiết: [shop](../shop/README.md).


## Astrology liên quan

4 node Astrology có bonus cho Attack (xem [astrology](astrology.md)).

| Constellation | Node | Loại | Bonus | Yêu cầu mở |
|---|---|---|---|---|
| Iridan | D1 | Minor | +2% Attack XP |  |
| Iridan | D2 | Minor | +2% Attack XP | Attack 20 |
| Iridan | D3 | Minor | +2% Attack XP | Attack 50 |
| Iridan | D4 | Minor | +2% Attack XP | Attack 80 |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Attack (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Trang bị**: Stone Mallet, Stone Sword |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Iridan |
| 10 | **Shop**: Battle Loadout<br>**Trang bị**: Copper 2H Sword, Copper Dagger, Copper Mallet, Copper Scimitar, Copper Sword |
| 15 | **Distraction**: Tangled Netting |
| 20 | **Astrology node**: Iridan C2, Iridan D2<br>**Trang bị**: Iron 2H Sword, Iron Dagger, Iron Mallet, Iron Scimitar, Iron Sword |
| 23 | **Trang bị**: Bone Scythe |
| 30 | **Trang bị**: Steel 2H Sword, Steel Dagger, Steel Mallet, Steel Scimitar, Steel Spear, Steel Sword |
| 40 | **Trang bị**: Mithril 2H Sword, Mithril Dagger, Mithril Mallet, Mithril Scimitar, Mithril Spear, Mithril Sword |
| 42 | **Trang bị**: Toxic Razors Scimitar |
| 50 | **Astrology node**: Iridan C3, Iridan D3<br>**Trang bị**: Adamant 2H Sword, Adamant Dagger, Adamant Mallet, Adamant Scimitar, Adamant Spear, Adamant Sword, Ironsteel Polearm |
| 51 | **Trang bị**: Nightfang Dagger |
| 55 | **Trang bị**: Black Fang Claws, Black Fang Dagger, Black Fang Mallet, Staggering Lash Greatsword |
| 60 | **Trang bị**: Gold Black Opal Ring, Rune 2H Sword, Rune Dagger, Rune Mallet, Rune Scimitar, Rune Spear, Rune Sword, Vicious Stabs Dagger |
| 62 | **Nâng cấp item**: Scorpion Mallet<br>**Trang bị**: Phantasm Sword, Scorpion Sting Mallet |
| 65 | **Trang bị**: Lacerating Swipes Claws |
| 70 | **Trang bị**: Dawnsteel 2H Sword, Dawnsteel Dagger, Dawnsteel Mallet, Dawnsteel Scimitar, Dawnsteel Spear, Dawnsteel Sword |
| 72 | **Trang bị**: Wildebeast Claws, Wildebeast Dagger, Wildebeast Mallet |
| 75 | **Trang bị**: Meteorite Morning Star, Meteorite Twin Blades |
| 80 | **Astrology node**: Iridan C4, Iridan D4<br>**Trang bị**: Dragon 2H Sword, Dragon Dagger, Dragon Mallet, Dragon Scimitar, Dragon Spear, Dragon Sword, Starblight Sword, Vampire Cloak |
| 82 | **Trang bị**: Palace Scimitar |
| 83 | **Trang bị**: Scabjaw Beast Dagger, Scabjaw Beast Mallet, Starslash Katana |
| 85 | **Trang bị**: Gar Belra Ring, Griffin Claws |
| 88 | **Trang bị**: Black Dragon Spear |
| 90 | **Trang bị**: Blood Reap Scythe, Blood Sapping Dagger, Dracolith Ravager Amulet, Dragonrune Greatsword, Refined Meteorite Morning Star, Refined Meteorite Twin Blades |
| 92 | **Trang bị**: Kelsarin Maul, Storm Fang 2H Sword, Wurm Dagger |
| 95 | **Trang bị**: Dark Abyss Mallet, Flaying Grasp Whip |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Train the intended stance

The stance data identifies XP recipients per damage. Choose an Attack-granting stance with a weapon that supplies its matching accuracy bonus. Fight sustainable targets with reliable hit chance and a manageable food bill. Compare complete kill cycles including turn order and enemy defenses before treating a higher weapon power number as faster training.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Attack Rank 2: +10% XP gained. Attack Rank 5: +10% XP gained. D1: +2% XP gained. D2: +2% XP gained. D3: +2% XP gained. D4: +2% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
