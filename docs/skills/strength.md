# Strength

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Bruno

Select a stance whose ExperienceGain includes Strength, then compare accuracy and damage against the chosen target. Extra power has limited value when attacks miss or overkill a nearly defeated enemy. Maintain food and upgrade weapon access alongside Strength. No target-independent DPS optimum is claimed.

## Liên quan trong data

Melee: tăng max hit melee.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Slash | Melee | 0.28 |
| Crush | Melee | 0.4 |
| Powerful | Ranged | 0.12 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 của XP/s (từ 300 mẫu giả định) có trong `raw/derived/combat-rates.json`, không hiện ở bảng. Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stone Sword, Stone Mallet |

2 dòng: quái lv 1–1 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Crush | Stone Mallet | Strength (0.584), Hitpoints (0.194) | 262.8 | 66% / 51% | 2,523 | 217.3 | 168.8 – 286.8 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Stone Mallet | Strength (0.581), Hitpoints (0.193) | 261.6 | 62% / 61% | 3,405 | 293.3 | 228 – 387 |  | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper 2H Sword, Copper Mallet |

5 dòng: quái lv 2–10 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Crush | Copper Mallet | Strength (0.725), Hitpoints (0.241) | 326.2 | 74% / 7% | 3,929 | 95.8 | 73.7 – 131.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Copper Mallet | Strength (1.156), Hitpoints (0.384) | 260.1 | 75% / 3% | 2,831 | 69 | 53.7 – 91 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Copper Mallet | Strength (1.253), Hitpoints (0.417) | 282 | 77% / 38% | 2,666 | 65 | 50.4 – 86.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Copper Mallet | Strength (1.11), Hitpoints (0.369) | 199.8 | 65% / 36% | 3,380 | 82.4 | 65.1 – 107.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Copper Mallet | Strength (1.053), Hitpoints (0.35) | 157.9 | 61% / 83% | 12,034 | 293.4 | 230.3 – 381.3 |  | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron 2H Sword, Iron Mallet |
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Iron 2H Crossbow + Topaz Bolts |

12 dòng: quái lv 11–20 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Crush | Iron Mallet | Strength (1.508), Hitpoints (0.501) | 271.5 | 73% / 29% | 2,654 | 34.6 | 26.9 – 45.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Iron Mallet | Strength (1.579), Hitpoints (0.525) | 203 | 67% / 25% | 1,568 | 20.5 | 16.2 – 26.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Iron Mallet | Strength (1.606), Hitpoints (0.534) | 240.9 | 7% / 46% | 4,863 | 63.5 | 49.4 – 83.5 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Iron Mallet | Strength (1.285), Hitpoints (0.427) | 72.3 | 5% / 39% | 4,645 | 60.6 | 48.5 – 79 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Iron Mallet | Strength (1.424), Hitpoints (0.473) | 160.2 | 56% / 31% | 3,733 | 48.7 | 38.2 – 63.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Iron Mallet | Strength (1.218), Hitpoints (0.405) | 156.7 | 54% / 85% | 14,436 | 188.4 | 148 – 244.2 |  | 0 | Slime Forest |
| Green Slime | 12 | Powerful | Iron 2H Crossbow | Ranged (0.734), Strength (0.314), Hitpoints (0.348) | 188.6 | 65% / 36% | 4,158 | 54.3 | 42.7 – 70.9 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Iron 2H Crossbow | Ranged (0.789), Strength (0.338), Hitpoints (0.375) | 144.9 | 6% / 34% | 2,554 | 33.3 | 26.4 – 43.2 | 852 Topaz Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Iron 2H Crossbow | Ranged (0.587), Strength (0.252), Hitpoints (0.279) | 125.8 | 42% / 55% | 7,514 | 98.1 | 77.5 – 126.9 | 872 Topaz Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Iron 2H Crossbow | Ranged (0.534), Strength (0.229), Hitpoints (0.254) | 42.9 | 41% / 52% | 6,987 | 91.2 | 73.2 – 119.4 | 956 Topaz Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Iron 2H Crossbow | Ranged (0.786), Strength (0.337), Hitpoints (0.373) | 126.3 | 58% / 41% | 5,752 | 75.1 | 59.4 – 97.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Iron 2H Crossbow | Ranged (0.907), Strength (0.389), Hitpoints (0.431) | 166.6 | 62% / 48% | 6,606 | 86.2 | 67.3 – 112.2 | 830 Topaz Bolts | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel Spear, Steel Mallet |
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Steel 2H Crossbow + Sapphire Bolts |

18 dòng: quái lv 21–30 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Crush | Steel Mallet | Strength (1.419), Hitpoints (0.472) | 98.2 | 42% / 84% | 21,605 | 97.6 | 77.5 – 125.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Steel Mallet | Strength (2.194), Hitpoints (0.729) | 197.4 | 67% / 5% | 14,835 | 67 | 52.9 – 87.6 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Steel Mallet | Strength (2.218), Hitpoints (0.738) | 142.6 | 58% / 48% | 23,729 | 107.2 | 84.9 – 139 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Steel Mallet | Strength (2.571), Hitpoints (0.855) | 154.3 | 74% / 31% | 6,369 | 28.8 | 22.6 – 37.4 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Steel Mallet | Strength (1.836), Hitpoints (0.61) | 165.2 | 6% / 36% | 13,318 | 60.2 | 47 – 78.3 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Steel Mallet | Strength (0.735), Hitpoints (0.244) | 22.1 | 24% / 88% | 36,535 | 165.1 | 133.3 – 214.9 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Steel Mallet | Strength (1.65), Hitpoints (0.549) | 78.2 | 4% / 59% | 37,906 | 171.3 | 136.7 – 223.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Steel Mallet | Strength (1.364), Hitpoints (0.453) | 68.2 | 39% / 88% | 39,187 | 177.1 | 142.1 – 228.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Steel Mallet | Strength (1.272), Hitpoints (0.423) | 81.8 | 39% / 88% | 47,750 | 215.8 | 171.8 – 276.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Steel 2H Crossbow | Ranged (1.329), Strength (0.57), Hitpoints (0.631) | 131.5 | 59% / 38% | 7,449 | 33.7 | 26.6 – 43.6 | 866 Sapphire Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Steel 2H Crossbow | Ranged (0.847), Strength (0.363), Hitpoints (0.402) | 108.8 | 42% / 61% | 22,344 | 101 | 79.7 – 130.3 | 889 Sapphire Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Steel 2H Crossbow | Ranged (0.549), Strength (0.235), Hitpoints (0.261) | 50.4 | 25% / 58% | 35,412 | 160 | 128.6 – 208.8 | 949 Sapphire Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Steel 2H Crossbow | Ranged (1.091), Strength (0.468), Hitpoints (0.518) | 93.5 | 54% / 43% | 10,391 | 47 | 37.2 – 60.6 | 905 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Steel 2H Crossbow | Ranged (0.63), Strength (0.27), Hitpoints (0.299) | 81 | 33% / 5% | 22,045 | 99.6 | 79.3 – 129.8 | 917 Sapphire Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Steel 2H Crossbow | Ranged (0.826), Strength (0.354), Hitpoints (0.393) | 35.4 | 39% / 57% | 19,431 | 87.8 | 70.5 – 115.2 | 964 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Steel 2H Crossbow | Ranged (0.655), Strength (0.281), Hitpoints (0.311) | 44.3 | 28% / 67% | 48,443 | 218.9 | 175.8 – 286.5 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Steel 2H Crossbow | Ranged (1.288), Strength (0.552), Hitpoints (0.612) | 92 | 54% / 57% | 20,823 | 94.1 | 74.5 – 121.5 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Steel 2H Crossbow | Ranged (1.195), Strength (0.512), Hitpoints (0.568) | 109.7 | 54% / 57% | 25,240 | 114 | 90 – 147.2 | 888 Sapphire Bolts | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril Spear, Mithril Mallet |
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Mithril 2H Crossbow + Ruby Bolts |

18 dòng: quái lv 31–40 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Crush | Mithril Mallet | Strength (2.177), Hitpoints (0.724) | 163.3 | 54% / 48% | 17,462 | 78.9 | 61.7 – 102.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Mithril Mallet | Strength (3.045), Hitpoints (1.013) | 119.2 | 62% / 54% | 35,987 | 162.6 | 128.5 – 210.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Mithril Mallet | Strength (2.923), Hitpoints (0.972) | 109.6 | 58% / 56% | 26,627 | 120.3 | 95 – 155.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Mithril Mallet | Strength (1.736), Hitpoints (0.577) | 111.6 | 45% / 88% | 45,216 | 204.3 | 161.3 – 260.1 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Mithril Mallet | Strength (2.715), Hitpoints (0.903) | 97.7 | 57% / 35% | 15,116 | 68.3 | 54.2 – 88 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Mithril Mallet | Strength (1.204), Hitpoints (0.4) | 43.3 | 72% / 56% | 16,579 | 74.9 | 56 – 95.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Mithril Mallet | Strength (2.238), Hitpoints (0.744) | 74.6 | 47% / 4% | 34,553 | 156.1 | 124.8 – 203.6 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Mithril Mallet | Strength (2.712), Hitpoints (0.902) | 106.1 | 57% / 4% | 22,879 | 103.4 | 81.6 – 133.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Mithril Mallet | Strength (4.031), Hitpoints (1.34) | 120.9 | 87% / 39% | 24,499 | 110.7 | 87.5 – 143.4 |  | 0 | Silted Oasis |
| Bug Swarm | 32 | Powerful | Mithril 2H Crossbow | Ranged (0.977), Strength (0.419), Hitpoints (0.464) | 104.7 | 38% / 58% | 25,087 | 113.3 | 89.6 – 146.2 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Mithril 2H Crossbow | Ranged (0.993), Strength (0.426), Hitpoints (0.472) | 55.5 | 33% / 65% | 51,632 | 233.3 | 187.5 – 303.7 | 943 Ruby Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Mithril 2H Crossbow | Ranged (0.76), Strength (0.326), Hitpoints (0.361) | 40.7 | 24% / 65% | 36,771 | 166.1 | 133.4 – 217.5 | 958 Ruby Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Mithril 2H Crossbow | Ranged (1.636), Strength (0.701), Hitpoints (0.777) | 150.3 | 59% / 5% | 20,377 | 92.1 | 72.6 – 119.5 | 847 Ruby Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Mithril 2H Crossbow | Ranged (0.817), Strength (0.35), Hitpoints (0.388) | 42 | 29% / 5% | 25,395 | 114.7 | 92.1 – 150.2 | 957 Ruby Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Mithril 2H Crossbow | Ranged (0.305), Strength (0.131), Hitpoints (0.145) | 15.7 | 52% / 66% | 22,352 | 101 | 77.5 – 130.1 | 984 Ruby Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Mithril 2H Crossbow | Ranged (0.617), Strength (0.264), Hitpoints (0.293) | 29.4 | 22% / 56% | 55,400 | 250.3 | 201.4 – 327.7 | 970 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Mithril 2H Crossbow | Ranged (1.122), Strength (0.481), Hitpoints (0.533) | 62.7 | 42% / 53% | 34,093 | 154 | 123.9 – 199.9 | 936 Ruby Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Mithril 2H Crossbow | Ranged (1.762), Strength (0.755), Hitpoints (0.837) | 75.5 | 65% / 52% | 36,890 | 166.7 | 133.2 – 217.4 | 923 Ruby Bolts | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Ironsteel Polearm, Adamant Mallet |
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Adamant 2H Crossbow + Bone Bolts |

42 dòng: quái lv 41–50 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Crush | Adamant Mallet | Strength (0.982), Hitpoints (0.327) | 29.5 | 48% / 88% | 52,562 | 192.4 | 151 – 249.8 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Adamant Mallet | Strength (3.675), Hitpoints (1.222) | 103.4 | 59% / 49% | 32,948 | 120.6 | 95.4 – 155.5 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Adamant Mallet | Strength (2.008), Hitpoints (0.667) | 60.2 | 33% / 31% | 23,455 | 85.9 | 69 – 111.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Adamant Mallet | Strength (2.432), Hitpoints (0.809) | 81.1 | 46% / 88% | 48,552 | 177.7 | 141.6 – 228.2 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Adamant Mallet | Strength (3.482), Hitpoints (1.158) | 120.5 | 58% / 48% | 22,282 | 81.6 | 64.5 – 105.4 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Adamant Mallet | Strength (3.405), Hitpoints (1.132) | 95.8 | 59% / 3% | 14,801 | 54.2 | 43 – 69.8 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Adamant Mallet | Strength (3.332), Hitpoints (1.108) | 100 | 55% / 5% | 26,317 | 96.3 | 76.4 – 124.2 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Adamant Mallet | Strength (1.183), Hitpoints (0.393) | 32.3 | 21% / 89% | 100,186 | 366.8 | 294.8 – 475 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Adamant Mallet | Strength (2.446), Hitpoints (0.813) | 26.9 | 43% / 63% | 42,493 | 155.6 | 125.2 – 203.3 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Adamant Mallet | Strength (3.625), Hitpoints (1.205) | 61.6 | 54% / 59% | 43,543 | 159.4 | 128.2 – 206.8 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Adamant Mallet | Strength (2.144), Hitpoints (0.713) | 68.9 | 36% / 31% | 22,720 | 83.2 | 66.7 – 108.2 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Adamant Mallet | Strength (3.818), Hitpoints (1.27) | 95.5 | 61% / 54% | 42,044 | 153.9 | 122 – 198.2 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Adamant Mallet | Strength (1.308), Hitpoints (0.435) | 47.1 | 55% / 53% | 45,633 | 167.1 | 127.6 – 218.1 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Adamant Mallet | Strength (1.951), Hitpoints (0.649) | 50.2 | 36% / 9% | 56,192 | 205.7 | 165.3 – 266 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Adamant Mallet | Strength (1.146), Hitpoints (0.381) | 28.6 | 71% / 34% | 16,045 | 58.7 | 44.5 – 75.3 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Adamant Mallet | Strength (3.708), Hitpoints (1.233) | 87.8 | 58% / 53% | 27,166 | 99.5 | 78.9 – 128.9 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Adamant Mallet | Strength (3.377), Hitpoints (1.123) | 80 | 58% / 35% | 25,600 | 93.7 | 74.7 – 122.2 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Adamant Mallet | Strength (0.742), Hitpoints (0.246) | 23.8 | 32% / 34% | 34,466 | 126.2 | 100.2 – 164.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Adamant Mallet | Strength (2.655), Hitpoints (0.883) | 56.9 | 41% / 63% | 52,839 | 193.4 | 155.5 – 251.6 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Adamant Mallet | Strength (1.189), Hitpoints (0.395) | 28.9 | 49% / 38% | 27,308 | 100 | 79.1 – 130.5 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Adamant Mallet | Strength (1.883), Hitpoints (0.626) | 47.1 | 31% / 36% | 26,229 | 96 | 77.1 – 125.6 |  | 0 | Towering Divide |
| Will O Wisp | 41 | Powerful | Adamant 2H Crossbow | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 39 | 63% / 43% | 20,943 | 76.7 | 58.9 – 100 | 960 Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Adamant 2H Crossbow | Ranged (1.627), Strength (0.698), Hitpoints (0.773) | 65.4 | 46% / 6% | 46,737 | 171.1 | 137.6 – 222.3 | 933 Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Adamant 2H Crossbow | Ranged (1.299), Strength (0.557), Hitpoints (0.617) | 55.7 | 39% / 45% | 37,849 | 138.6 | 111.4 – 180.4 | 943 Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Adamant 2H Crossbow | Ranged (2.262), Strength (0.969), Hitpoints (1.074) | 107.7 | 62% / 44% | 19,246 | 70.5 | 55.6 – 90.9 | 890 Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Adamant 2H Crossbow | Ranged (1.555), Strength (0.666), Hitpoints (0.739) | 76.9 | 45% / 59% | 31,993 | 117.1 | 93.5 – 152.8 | 922 Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Adamant 2H Crossbow | Ranged (1.019), Strength (0.437), Hitpoints (0.484) | 40.9 | 3% / 45% | 25,518 | 93.4 | 75 – 122.3 | 958 Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Adamant 2H Crossbow | Ranged (1.493), Strength (0.64), Hitpoints (0.709) | 64 | 42% / 61% | 36,704 | 134.4 | 108.1 – 174.5 | 935 Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Adamant 2H Crossbow | Ranged (1.494), Strength (0.64), Hitpoints (0.71) | 58.2 | 38% / 52% | 47,593 | 174.2 | 140.1 – 226.4 | 941 Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Adamant 2H Crossbow | Ranged (0.988), Strength (0.423), Hitpoints (0.469) | 15.5 | 31% / 7% | 53,191 | 194.7 | 157.5 – 255.8 | 984 Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Adamant 2H Crossbow | Ranged (1.037), Strength (0.445), Hitpoints (0.493) | 25.2 | 27% / 69% | 57,850 | 211.8 | 170.5 – 277 | 974 Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Adamant 2H Crossbow | Ranged (1.389), Strength (0.595), Hitpoints (0.66) | 63.8 | 43% / 46% | 36,442 | 133.4 | 107.3 – 173.2 | 935 Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Adamant 2H Crossbow | Ranged (1.232), Strength (0.528), Hitpoints (0.585) | 44 | 33% / 65% | 58,736 | 215 | 172.7 – 281.5 | 955 Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Adamant 2H Crossbow | Ranged (0.645), Strength (0.276), Hitpoints (0.306) | 33.2 | 41% / 63% | 60,820 | 222.6 | 175.4 – 290.9 | 966 Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Adamant 2H Crossbow | Ranged (2.146), Strength (0.919), Hitpoints (1.019) | 78.8 | 55% / 53% | 26,985 | 98.8 | 78.8 – 128.9 | 920 Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Adamant 2H Crossbow | Ranged (0.266), Strength (0.114), Hitpoints (0.127) | 9.5 | 63% / 45% | 23,839 | 87.3 | 67.3 – 112.1 | 990 Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Adamant 2H Crossbow | Ranged (0.944), Strength (0.405), Hitpoints (0.449) | 31.9 | 26% / 64% | 37,552 | 137.5 | 110.5 – 180.3 | 967 Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Adamant 2H Crossbow | Ranged (1.474), Strength (0.632), Hitpoints (0.7) | 49.9 | 44% / 47% | 38,450 | 140.8 | 113.1 – 183.7 | 949 Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Adamant 2H Crossbow | Ranged (0.555), Strength (0.238), Hitpoints (0.264) | 25.5 | 37% / 5% | 54,430 | 199.2 | 159 – 260.4 | 974 Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Adamant 2H Crossbow | Ranged (1.104), Strength (0.473), Hitpoints (0.524) | 33.8 | 3% / 71% | 66,250 | 242.5 | 194.9 – 318.4 | 966 Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Adamant 2H Crossbow | Ranged (0.369), Strength (0.158), Hitpoints (0.175) | 12.8 | 24% / 55% | 43,459 | 159.1 | 128.3 – 207.7 | 987 Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Adamant 2H Crossbow | Ranged (1.205), Strength (0.516), Hitpoints (0.572) | 43 | 36% / 52% | 41,359 | 151.4 | 121.6 – 198.2 | 956 Bone Bolts | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune 2H Sword, Rune Mallet |
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Rune 2H Crossbow + Emerald Bolts |

40 dòng: quái lv 51–60 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Crush | Rune Mallet | Strength (1.494), Hitpoints (0.497) | 40.8 | 59% / 3% | 31,866 | 98.8 | 75.6 – 128.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Rune Mallet | Strength (2.512), Hitpoints (0.835) | 34.8 | 35% / 33% | 25,239 | 78.2 | 62.8 – 102.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Rune Mallet | Strength (4.754), Hitpoints (1.581) | 95.1 | 64% / 46% | 37,274 | 115.5 | 91.6 – 148.8 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Rune Mallet | Strength (2.586), Hitpoints (0.86) | 83.1 | 36% / 49% | 51,850 | 160.7 | 127.9 – 209 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Rune Mallet | Strength (4.001), Hitpoints (1.33) | 78.3 | 58% / 32% | 23,817 | 73.8 | 58.9 – 96.4 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Rune Mallet | Strength (1.36), Hitpoints (0.452) | 30.6 | 19% / 31% | 31,902 | 98.9 | 79.5 – 129.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Rune Mallet | Strength (1.04), Hitpoints (0.346) | 26.8 | 44% / 9% | 102,792 | 318.5 | 251.5 – 412.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Rune Mallet | Strength (1.184), Hitpoints (0.394) | 53.3 | 2% / 9% | 117,850 | 365.2 | 293.5 – 471.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Rune Mallet | Strength (0.785), Hitpoints (0.261) | 14.7 | 62% / 9% | 64,578 | 200.1 | 154.4 – 254.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Rune Mallet | Strength (2.539), Hitpoints (0.844) | 48.6 | 36% / 3% | 30,507 | 94.5 | 75.9 – 123.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Rune Mallet | Strength (4.143), Hitpoints (1.377) | 50.4 | 54% / 59% | 61,520 | 190.6 | 153.2 – 248.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Rune Mallet | Strength (1.513), Hitpoints (0.503) | 26.7 | 23% / 9% | 71,364 | 221.2 | 178 – 286.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Rune Mallet | Strength (3.622), Hitpoints (1.204) | 67.9 | 48% / 52% | 56,083 | 173.8 | 139.5 – 226 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Rune Mallet | Strength (1.388), Hitpoints (0.462) | 32 | 6% / 34% | 35,448 | 109.8 | 84.9 – 143.2 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Rune Mallet | Strength (4.206), Hitpoints (1.398) | 66.4 | 57% / 58% | 57,272 | 177.5 | 142.6 – 230.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Rune Mallet | Strength (1.031), Hitpoints (0.343) | 17.9 | 67% / 39% | 49,756 | 154.2 | 118.7 – 198.7 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Rune Mallet | Strength (2.504), Hitpoints (0.833) | 28.2 | 39% / 9% | 111,539 | 345.6 | 278.1 – 447.1 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Rune 2H Sword | Attack (0.845), Strength (1.972), Hitpoints (0.937) | 41.6 | 4% / 41% | 35,229 | 109.2 | 87.7 – 142.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Rune Mallet | Strength (1.777), Hitpoints (0.591) | 29.1 | 7% / 6% | 50,227 | 155.6 | 119.7 – 199.7 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Rune Mallet | Strength (1.28), Hitpoints (0.425) | 23 | 5% / 34% | 37,943 | 117.6 | 92.1 – 151.8 |  | 0 | Mausoleum |
| Nightfang Fish | 51 | Powerful | Rune 2H Crossbow | Ranged (0.555), Strength (0.238), Hitpoints (0.264) | 21.6 | 33% / 45% | 54,096 | 167.6 | 133.6 – 218.7 | 978 Emerald Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Rune 2H Crossbow | Ranged (1.339), Strength (0.574), Hitpoints (0.636) | 26.5 | 32% / 5% | 42,814 | 132.7 | 106.8 – 173.4 | 973 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Rune 2H Crossbow | Ranged (1.487), Strength (0.637), Hitpoints (0.706) | 42.5 | 33% / 59% | 55,183 | 171 | 137.3 – 223.8 | 957 Emerald Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Rune 2H Crossbow | Ranged (1.216), Strength (0.521), Hitpoints (0.578) | 55.9 | 28% / 6% | 72,413 | 224.4 | 180.4 – 292.1 | 943 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Rune 2H Crossbow | Ranged (1.35), Strength (0.579), Hitpoints (0.641) | 37.7 | 32% / 48% | 41,314 | 128 | 102.8 – 167.9 | 962 Emerald Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Rune 2H Crossbow | Ranged (0.6), Strength (0.257), Hitpoints (0.285) | 19.3 | 14% / 42% | 48,056 | 148.9 | 120.5 – 195.3 | 980 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Rune 2H Crossbow | Ranged (1.09), Strength (0.467), Hitpoints (0.518) | 40 | 64% / 47% | 44,430 | 137.7 | 105.5 – 179.3 | 959 Emerald Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Rune 2H Crossbow | Ranged (1.676), Strength (0.718), Hitpoints (0.796) | 107.7 | 4% / 54% | 55,602 | 172.3 | 136 – 222.3 | 890 Emerald Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Rune 2H Crossbow | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 24.4 | 72% / 47% | 28,008 | 86.8 | 66.5 – 111.5 | 975 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Rune 2H Crossbow | Ranged (1.871), Strength (0.802), Hitpoints (0.889) | 51.2 | 46% / 45% | 49,639 | 153.8 | 123.6 – 200.6 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Rune 2H Crossbow | Ranged (1.323), Strength (0.567), Hitpoints (0.629) | 23 | 29% / 7% | 81,684 | 253.1 | 204.2 – 331.4 | 977 Emerald Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Rune 2H Crossbow | Ranged (2.171), Strength (0.93), Hitpoints (1.031) | 54.7 | 44% / 52% | 33,613 | 104.2 | 83.7 – 135.7 | 944 Emerald Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Rune 2H Crossbow | Ranged (0.922), Strength (0.395), Hitpoints (0.438) | 24.7 | 2% / 63% | 78,070 | 241.9 | 194.9 – 316.5 | 975 Emerald Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Rune 2H Crossbow | Ranged (0.762), Strength (0.327), Hitpoints (0.362) | 25.1 | 49% / 47% | 52,804 | 163.6 | 129.6 – 213.5 | 974 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Rune 2H Crossbow | Ranged (1.409), Strength (0.604), Hitpoints (0.669) | 31.8 | 31% / 69% | 76,935 | 238.4 | 191.7 – 312.6 | 968 Emerald Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Rune 2H Crossbow | Ranged (0.287), Strength (0.123), Hitpoints (0.137) | 7.1 | 6% / 53% | 73,300 | 227.2 | 176.1 – 292.1 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Rune 2H Crossbow | Ranged (2.983), Strength (1.278), Hitpoints (1.417) | 47.9 | 61% / 52% | 53,204 | 164.9 | 132.4 – 215.5 | 951 Emerald Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Rune 2H Crossbow | Ranged (1.054), Strength (0.452), Hitpoints (0.5) | 22.2 | 25% / 59% | 55,986 | 173.5 | 140.1 – 227.2 | 977 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Rune 2H Crossbow | Ranged (0.552), Strength (0.237), Hitpoints (0.262) | 12.9 | 51% / 7% | 65,108 | 201.8 | 157.9 – 260 | 987 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Rune 2H Crossbow | Ranged (0.619), Strength (0.265), Hitpoints (0.294) | 15.9 | 59% / 51% | 61,503 | 190.6 | 148.6 – 245.5 | 984 Emerald Bolts | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel Spear, Dawnsteel Mallet |
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Dawnsteel 2H Crossbow + Dragon Bone Bolts |

36 dòng: quái lv 61–70 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Crush | Dawnsteel Mallet | Strength (2.045), Hitpoints (0.68) | 29.2 | 6% / 9% | 119,394 | 135 | 106.2 – 171 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Dawnsteel Mallet | Strength (2.133), Hitpoints (0.709) | 31.5 | 65% / 31% | 38,223 | 43.2 | 34 – 56.4 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Dawnsteel Mallet | Strength (0.856), Hitpoints (0.285) | 12.6 | 27% / 9% | 123,705 | 139.8 | 112.6 – 180.3 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Dawnsteel Mallet | Strength (2.018), Hitpoints (0.671) | 29.8 | 6% / 5% | 48,786 | 55.2 | 43.4 – 72 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Dawnsteel Mallet | Strength (1.923), Hitpoints (0.639) | 28.8 | 26% / 9% | 112,066 | 126.7 | 101.9 – 163.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Dawnsteel Mallet | Strength (3.644), Hitpoints (1.212) | 29.8 | 51% / 41% | 41,241 | 46.6 | 37.5 – 61 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Dawnsteel Mallet | Strength (4.041), Hitpoints (1.344) | 53.5 | 51% / 36% | 49,576 | 56 | 45 – 73.1 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Dawnsteel Mallet | Strength (1.398), Hitpoints (0.465) | 19.7 | 45% / 9% | 127,808 | 144.5 | 115.6 – 186.4 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Dawnsteel Mallet | Strength (2.969), Hitpoints (0.987) | 44.5 | 37% / 29% | 37,238 | 42.1 | 33.8 – 55.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Dawnsteel Mallet | Strength (4.774), Hitpoints (1.587) | 50.5 | 55% / 6% | 74,682 | 84.4 | 67.8 – 110.2 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Dawnsteel Mallet | Strength (4.121), Hitpoints (1.37) | 53 | 48% / 58% | 75,116 | 84.9 | 68.2 – 110.7 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Dawnsteel Mallet | Strength (1.594), Hitpoints (0.53) | 20.8 | 7% / 61% | 77,363 | 87.5 | 67.5 – 112.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Dawnsteel Mallet | Strength (4.097), Hitpoints (1.362) | 49.8 | 47% / 6% | 73,317 | 82.9 | 66.6 – 108.2 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Dawnsteel Mallet | Strength (5.068), Hitpoints (1.685) | 62.5 | 6% / 55% | 70,975 | 80.2 | 64.5 – 104.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Dawnsteel Mallet | Strength (2.103), Hitpoints (0.699) | 24 | 26% / 36% | 47,994 | 54.3 | 43.7 – 71 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Dawnsteel Mallet | Strength (2.788), Hitpoints (0.927) | 31.4 | 39% / 91% | 111,447 | 126 | 101.3 – 162.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Dawnsteel Mallet | Strength (2.06), Hitpoints (0.685) | 21.6 | 26% / 37% | 61,217 | 69.2 | 55.9 – 90.7 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Dawnsteel Mallet | Strength (1.377), Hitpoints (0.458) | 10.2 | 17% / 33% | 51,240 | 57.9 | 46.8 – 75.8 |  | 0 | Sea Cliffside |
| Spiky Slug | 61 | Powerful | Dawnsteel 2H Crossbow | Ranged (2.114), Strength (0.906), Hitpoints (1.004) | 43.1 | 72% / 51% | 54,800 | 62 | 48.4 – 79.8 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.192), Strength (0.511), Hitpoints (0.566) | 25.1 | 55% / 43% | 58,121 | 65.7 | 52.4 – 85.9 | 974 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.149), Strength (0.492), Hitpoints (0.546) | 24.2 | 49% / 47% | 52,998 | 59.9 | 47.6 – 78.2 | 975 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.105), Strength (0.473), Hitpoints (0.525) | 23.3 | 49% / 61% | 66,557 | 75.2 | 60 – 98.2 | 976 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Dawnsteel 2H Crossbow | Ranged (2.821), Strength (1.209), Hitpoints (1.34) | 60.5 | 49% / 47% | 47,722 | 54 | 43.4 – 70 | 938 Dragon Bone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.06), Strength (0.454), Hitpoints (0.503) | 12.4 | 24% / 59% | 65,921 | 74.5 | 60.2 – 97.7 | 987 Dragon Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.217), Strength (0.521), Hitpoints (0.578) | 23 | 25% / 53% | 83,732 | 94.7 | 76.4 – 123.9 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.476), Strength (0.632), Hitpoints (0.701) | 29.6 | 65% / 48% | 56,296 | 63.6 | 50.1 – 83.1 | 970 Dragon Bone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dawnsteel 2H Crossbow | Ranged (2.26), Strength (0.969), Hitpoints (1.074) | 48.4 | 46% / 45% | 61,677 | 69.7 | 56 – 91.1 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.524), Strength (0.653), Hitpoints (0.724) | 23.1 | 28% / 7% | 99,290 | 112.2 | 90.5 – 147 | 976 Dragon Bone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.94), Strength (0.832), Hitpoints (0.922) | 35.6 | 36% / 68% | 97,283 | 110 | 88.3 – 144.3 | 964 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Dawnsteel 2H Crossbow | Ranged (0.481), Strength (0.206), Hitpoints (0.228) | 9 | 48% / 71% | 100,043 | 113.1 | 88.5 – 145.6 | 991 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.915), Strength (0.821), Hitpoints (0.91) | 33.3 | 36% / 69% | 93,901 | 106.2 | 85.3 – 139.3 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.724), Strength (0.739), Hitpoints (0.819) | 30.4 | 32% / 67% | 97,968 | 110.8 | 89.1 – 145.1 | 969 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.582), Strength (0.678), Hitpoints (0.751) | 25.8 | 33% / 54% | 77,875 | 88 | 70.9 – 115.1 | 974 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dawnsteel 2H Crossbow | Ranged (3.485), Strength (1.493), Hitpoints (1.655) | 56 | 6% / 54% | 54,509 | 61.6 | 49.5 – 80.2 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.552), Strength (0.665), Hitpoints (0.737) | 23.2 | 32% / 55% | 97,974 | 110.8 | 89.3 – 145 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dawnsteel 2H Crossbow | Ranged (1.04), Strength (0.446), Hitpoints (0.494) | 11 | 22% / 51% | 84,066 | 95 | 76.8 – 124.5 | 989 Dragon Bone Bolts | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon Scimitar, Dragon Mallet |
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Dragon 2H Crossbow + Diamond Bolts |

42 dòng: quái lv 71–80 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Crush | Dragon Mallet | Strength (1.147), Hitpoints (0.382) | 13.2 | 58% / 33% | 42,355 | 47.9 | 37.2 – 61.6 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Dragon Mallet | Strength (5.673), Hitpoints (1.886) | 61.5 | 65% / 29% | 37,324 | 42.2 | 33.9 – 54.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Dragon Mallet | Strength (3.766), Hitpoints (1.252) | 38.5 | 46% / 9% | 115,766 | 130.9 | 105 – 169.5 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragon Scimitar | Attack (1.644), Strength (3.837), Hitpoints (1.822) | 53 | 56% / 24% | 31,543 | 35.7 | 28.7 – 46.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Dragon Mallet | Strength (3.645), Hitpoints (1.212) | 33.5 | 45% / 91% | 117,868 | 133.3 | 107.1 – 172.1 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Dragon Mallet | Strength (5.076), Hitpoints (1.688) | 50.2 | 57% / 35% | 60,652 | 68.6 | 55.1 – 89.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Dragon Mallet | Strength (3.514), Hitpoints (1.168) | 25.3 | 44% / 91% | 121,521 | 137.4 | 110.6 – 176.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Dragon Mallet | Strength (0.351), Hitpoints (0.117) | 1.6 | 51% / 41% | 47,536 | 53.7 | 43.2 – 69.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Dragon Mallet | Strength (1.611), Hitpoints (0.536) | 14.6 | 19% / 91% | 146,045 | 165.1 | 133.5 – 211.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Dragon Mallet | Strength (2.281), Hitpoints (0.758) | 5.5 | 31% / 92% | 127,458 | 144.1 | 116.3 – 185.3 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Dragon Mallet | Strength (5.231), Hitpoints (1.74) | 36.2 | 55% / 6% | 88,639 | 100.2 | 80.5 – 131.5 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Dragon Mallet | Strength (5.186), Hitpoints (1.724) | 58.3 | 55% / 58% | 85,989 | 97.2 | 78.2 – 126.3 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Dragon Mallet | Strength (0.678), Hitpoints (0.226) | 6.6 | 18% / 91% | 163,507 | 184.8 | 149.1 – 237.6 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | Dragon Mallet | Strength (1.898), Hitpoints (0.631) | 14.8 | 23% / 91% | 218,018 | 246.5 | 199.3 – 316.4 |  | 0.01 | Windy Plains |
| Baby Wurm | 79 | Crush | Dragon Mallet | Strength (0.131), Hitpoints (0.043) | 0.5 | 49% / 39% | 78,658 | 88.9 | 71.5 – 115.8 |  | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Crush | Dragon Mallet | Strength (0.79), Hitpoints (0.263) | 7.9 | 21% / 91% | 148,852 | 168.3 | 135.8 – 216.3 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Crush | Dragon Mallet | Strength (4.319), Hitpoints (1.436) | 43.7 | 69% / 58% | 77,265 | 87.3 | 69.2 – 113.2 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Dragon Mallet | Strength (4.656), Hitpoints (1.548) | 47.6 | 53% / 35% | 50,424 | 57 | 45.8 – 74.5 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Dragon Mallet | Strength (1.328), Hitpoints (0.442) | 8 | 17% / 92% | 189,527 | 214.3 | 173 – 275.3 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Dragon Mallet | Strength (3.963), Hitpoints (1.318) | 23.8 | 42% / 63% | 101,145 | 114.3 | 92.2 – 149.7 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Dragon Mallet | Strength (4.337), Hitpoints (1.442) | 26 | 5% / 75% | 152,277 | 172.2 | 138.6 – 225.1 |  | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Powerful | Dragon 2H Crossbow | Ranged (0.464), Strength (0.199), Hitpoints (0.221) | 7.7 | 53% / 53% | 73,429 | 83 | 64.9 – 106.8 | 992 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dragon 2H Crossbow | Ranged (3.029), Strength (1.298), Hitpoints (1.439) | 46.9 | 55% / 41% | 57,948 | 65.5 | 52.6 – 85.7 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dragon 2H Crossbow | Ranged (4.372), Strength (1.874), Hitpoints (2.077) | 63.9 | 66% / 46% | 47,482 | 53.7 | 43.2 – 69.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Dragon 2H Crossbow | Ranged (2.029), Strength (0.869), Hitpoints (0.964) | 28 | 36% / 49% | 75,172 | 85 | 68.4 – 111.2 | 971 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dragon 2H Crossbow | Ranged (4.315), Strength (1.849), Hitpoints (2.05) | 56.6 | 66% / 47% | 50,042 | 56.6 | 45.5 – 73.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dragon 2H Crossbow | Ranged (2.459), Strength (1.054), Hitpoints (1.168) | 34.7 | 44% / 49% | 93,937 | 106.2 | 85.3 – 139.4 | 965 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dragon 2H Crossbow | Ranged (4.283), Strength (1.836), Hitpoints (2.035) | 44.1 | 65% / 48% | 53,219 | 60.2 | 48.3 – 78.8 | 955 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Dragon 2H Crossbow | Ranged (0.082), Strength (0.035), Hitpoints (0.039) | 0.5 | 46% / 61% | 76,027 | 86 | 69.1 – 112.1 | 1,000 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Dragon 2H Crossbow | Ranged (2.547), Strength (1.091), Hitpoints (1.21) | 33.1 | 38% / 56% | 73,804 | 83.4 | 67.1 – 109.5 | 966 Diamond Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dragon 2H Crossbow | Ranged (3.386), Strength (1.451), Hitpoints (1.608) | 11.6 | 55% / 62% | 71,562 | 80.9 | 65.4 – 106 | 988 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Dragon 2H Crossbow | Ranged (1.682), Strength (0.721), Hitpoints (0.799) | 16.6 | 28% / 71% | 116,584 | 131.8 | 106.6 – 173.1 | 983 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Dragon 2H Crossbow | Ranged (2.9), Strength (1.243), Hitpoints (1.378) | 46.6 | 47% / 68% | 111,690 | 126.3 | 101.4 – 165.2 | 952 Diamond Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Dragon 2H Crossbow | Ranged (1.006), Strength (0.431), Hitpoints (0.478) | 13.9 | 36% / 58% | 86,713 | 98 | 78.8 – 128 | 986 Diamond Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dragon 2H Crossbow | Ranged (4.29), Strength (1.839), Hitpoints (2.038) | 48 | 67% / 57% | 111,219 | 125.7 | 101 – 164.3 | 951 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Dragon 2H Crossbow | Ranged (0.009), Strength (0.004), Hitpoints (0.004) | 0.1 | 43% / 59% | 127,896 | 144.6 | 116.2 – 188.7 | 1,000 Diamond Bolts | 1.89 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Dragon 2H Crossbow | Ranged (1.136), Strength (0.487), Hitpoints (0.54) | 16.2 | 42% / 55% | 75,701 | 85.6 | 68.6 – 111.7 | 984 Diamond Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dragon 2H Crossbow | Ranged (2.285), Strength (0.979), Hitpoints (1.085) | 33 | 62% / 67% | 99,085 | 112 | 89.4 – 145.5 | 966 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Dragon 2H Crossbow | Ranged (1.462), Strength (0.626), Hitpoints (0.694) | 21.4 | 26% / 54% | 86,278 | 97.5 | 78.8 – 127.8 | 978 Diamond Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Dragon 2H Crossbow | Ranged (2.156), Strength (0.924), Hitpoints (1.024) | 18.5 | 33% / 6% | 104,914 | 118.6 | 96 – 155.6 | 981 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dragon 2H Crossbow | Ranged (1.883), Strength (0.807), Hitpoints (0.894) | 16.1 | 32% / 71% | 125,430 | 141.8 | 114.7 – 186.2 | 984 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dragon 2H Crossbow | Ranged (1.997), Strength (0.856), Hitpoints (0.948) | 17.1 | 37% / 8% | 178,654 | 202 | 163.4 – 265.1 | 983 Diamond Bolts | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Dragonrune Greatsword |
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Griffin 2H Crossbow + Jadestone Bolts |

46 dòng: quái lv 81–90 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Crush | Dragonrune Greatsword | Strength (5.547), Hitpoints (1.844) | 54.3 | 78% / 47% | 75,294 | 81.2 | 63.7 – 104.9 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Dragonrune Greatsword | Strength (1.196), Hitpoints (0.398) | 7.2 | 23% / 91% | 106,054 | 114.3 | 92.2 – 146.9 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Dragonrune Greatsword | Strength (5.577), Hitpoints (1.855) | 40.2 | 49% / 58% | 105,790 | 114 | 91.5 – 149.3 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Crush | Dragonrune Greatsword | Strength (6.57), Hitpoints (2.185) | 49.3 | 63% / 3% | 63,278 | 68.2 | 54.8 – 89 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Crush | Dragonrune Greatsword | Strength (1.329), Hitpoints (0.442) | 9.6 | 6% / 34% | 54,338 | 58.6 | 46 – 75.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragonrune Greatsword | Attack (1.891), Strength (4.412), Hitpoints (2.096) | 40.5 | 62% / 34% | 63,839 | 68.8 | 55.2 – 90.1 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Dragonrune Greatsword | Strength (1.886), Hitpoints (0.627) | 4.7 | 51% / 38% | 74,354 | 80.1 | 64.6 – 104.7 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Dragonrune Greatsword | Strength (1.077), Hitpoints (0.358) | 3.5 | 19% / 92% | 198,101 | 213.5 | 171.9 – 274.6 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Dragonrune Greatsword | Strength (2.041), Hitpoints (0.679) | 19.1 | 5% / 91% | 179,757 | 193.7 | 155.2 – 248.5 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Dragonrune Greatsword | Strength (1.435), Hitpoints (0.477) | 9.2 | 15% / 91% | 235,687 | 254 | 205.1 – 326 |  | 0 | Windy Plains |
| Black Dragon | 85 | Crush | Dragonrune Greatsword | Strength (6.565), Hitpoints (2.183) | 39.9 | 59% / 6% | 105,923 | 114.2 | 91.6 – 149.5 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragonrune Greatsword | Attack (1.887), Strength (4.402), Hitpoints (2.091) | 37 | 57% / 59% | 124,790 | 134.5 | 108 – 176.4 |  | 0 | Windy Plains |
| Blood Imp | 86 | Crush | Dragonrune Greatsword | Strength (5.097), Hitpoints (1.695) | 31 | 5% / 37% | 68,128 | 73.4 | 59 – 96.2 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Dragonrune Greatsword | Strength (3.485), Hitpoints (1.159) | 20.2 | 38% / 92% | 196,866 | 212.2 | 171.6 – 271.8 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragonrune Greatsword | Attack (1.743), Strength (4.067), Hitpoints (1.932) | 31.7 | 59% / 37% | 72,469 | 78.1 | 62.8 – 102.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Dragonrune Greatsword | Strength (2.936), Hitpoints (0.976) | 15.5 | 29% / 35% | 74,703 | 80.5 | 65.1 – 105.8 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Crush | Dragonrune Greatsword | Strength (6.148), Hitpoints (2.044) | 31.6 | 57% / 63% | 114,907 | 123.8 | 99.6 – 162.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Dragonrune Greatsword | Strength (2.801), Hitpoints (0.931) | 12.9 | 28% / 36% | 78,651 | 84.8 | 68.5 – 111.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Crush | Dragonrune Greatsword | Strength (3.487), Hitpoints (1.159) | 20 | 35% / 31% | 72,387 | 78 | 63.1 – 102.3 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Dragonrune Greatsword | Strength (5.137), Hitpoints (1.708) | 23.7 | 48% / 62% | 124,538 | 134.2 | 108.2 – 175.7 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Crush | Dragonrune Greatsword | Strength (3.176), Hitpoints (1.056) | 14.7 | 35% / 92% | 219,465 | 236.5 | 191.2 – 302.2 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Dragonrune Greatsword | Strength (6.569), Hitpoints (2.184) | 36.5 | 62% / 55% | 104,410 | 112.5 | 90.3 – 147.6 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Dragonrune Greatsword | Strength (5.521), Hitpoints (1.836) | 7.5 | 52% / 69% | 126,842 | 136.7 | 110.3 – 178.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Powerful | Griffin 2H Crossbow | Ranged (2.372), Strength (1.016), Hitpoints (1.127) | 33.1 | 52% / 62% | 113,882 | 122.7 | 98 – 159.4 | 966 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Griffin 2H Crossbow | Ranged (1.544), Strength (0.662), Hitpoints (0.733) | 13.2 | 38% / 56% | 30,735 | 33.1 | 26.7 – 43.2 | 986 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Griffin 2H Crossbow | Ranged (3.144), Strength (1.347), Hitpoints (1.493) | 32.3 | 43% / 71% | 146,632 | 158 | 127 – 207.3 | 967 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Griffin 2H Crossbow | Ranged (2.003), Strength (0.858), Hitpoints (0.951) | 21.5 | 29% / 5% | 119,273 | 128.6 | 103.8 – 168.4 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Griffin 2H Crossbow | Ranged (0.573), Strength (0.246), Hitpoints (0.272) | 5.9 | 48% / 55% | 99,136 | 106.8 | 85.2 – 138.5 | 994 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Griffin 2H Crossbow | Ranged (1.813), Strength (0.777), Hitpoints (0.861) | 16.6 | 27% / 56% | 118,435 | 127.6 | 103.3 – 167.6 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Griffin 2H Crossbow | Ranged (1.171), Strength (0.502), Hitpoints (0.556) | 4.2 | 53% / 58% | 126,514 | 136.3 | 109.8 – 178.1 | 996 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Griffin 2H Crossbow | Ranged (1.444), Strength (0.619), Hitpoints (0.686) | 6.8 | 33% / 64% | 118,085 | 127.3 | 102.6 – 166.4 | 993 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Griffin 2H Crossbow | Ranged (1.96), Strength (0.84), Hitpoints (0.931) | 26.2 | 64% / 5% | 85,383 | 92 | 72.8 – 120.1 | 973 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Griffin 2H Crossbow | Ranged (4.226), Strength (1.811), Hitpoints (2.007) | 38.8 | 53% / 57% | 123,562 | 133.2 | 106.9 – 174.5 | 960 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Griffin 2H Crossbow | Ranged (1.9), Strength (0.814), Hitpoints (0.902) | 16.5 | 26% / 72% | 145,251 | 156.5 | 126.6 – 205.5 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Griffin 2H Crossbow | Ranged (5.182), Strength (2.221), Hitpoints (2.461) | 43.5 | 73% / 7% | 163,538 | 176.2 | 141.5 – 230.7 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Griffin 2H Crossbow | Ranged (1.343), Strength (0.575), Hitpoints (0.638) | 11.7 | 2% / 58% | 120,700 | 130.1 | 105.1 – 170.4 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Griffin 2H Crossbow | Ranged (4.461), Strength (1.912), Hitpoints (2.119) | 37 | 57% / 58% | 105,992 | 114.2 | 91.7 – 149.8 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Griffin 2H Crossbow | Ranged (1.608), Strength (0.689), Hitpoints (0.764) | 12.5 | 25% / 59% | 129,855 | 139.9 | 113.1 – 183.4 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Griffin 2H Crossbow | Ranged (2.04), Strength (0.874), Hitpoints (0.969) | 15.4 | 31% / 55% | 129,984 | 140.1 | 113.3 – 184 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Griffin 2H Crossbow | Ranged (1.721), Strength (0.738), Hitpoints (0.817) | 12.6 | 24% / 74% | 153,920 | 165.9 | 134.1 – 217.5 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Griffin 2H Crossbow | Ranged (1.93), Strength (0.827), Hitpoints (0.917) | 12.7 | 31% / 56% | 135,590 | 146.1 | 118.1 – 191.6 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Griffin 2H Crossbow | Ranged (2.417), Strength (1.036), Hitpoints (1.148) | 19.8 | 37% / 51% | 128,687 | 138.7 | 112.2 – 181.8 | 980 Jadestone Bolts | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Griffin 2H Crossbow | Ranged (2.174), Strength (0.932), Hitpoints (1.033) | 14.3 | 31% / 72% | 161,505 | 174.1 | 140.7 – 228.4 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Griffin 2H Crossbow | Ranged (4.168), Strength (1.786), Hitpoints (1.98) | 27.5 | 54% / 6% | 124,530 | 134.2 | 108 – 175.5 | 972 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Griffin 2H Crossbow | Ranged (1.624), Strength (0.696), Hitpoints (0.771) | 12.9 | 23% / 67% | 146,399 | 157.8 | 127.5 – 206.9 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Griffin 2H Crossbow | Ranged (1.461), Strength (0.626), Hitpoints (0.694) | 2.9 | 21% / 78% | 159,868 | 172.3 | 138.9 – 225.2 | 997 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Dragonrune Greatsword |
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Storm Lynx 2H Crossbow + Jadestone Bolts |

52 dòng: quái lv 91–99 × style, stance cho Strength XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Crush | Dragonrune Greatsword | Strength (2.438), Hitpoints (0.811) | 13.1 | 25% / 61% | 146,963 | 94.5 | 76.4 – 123.9 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Dragonrune Greatsword | Strength (3.938), Hitpoints (1.309) | 21.1 | 36% / 4% | 95,605 | 61.5 | 49.7 – 80.5 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Dragonrune Greatsword | Strength (5.726), Hitpoints (1.904) | 13.9 | 62% / 7% | 145,344 | 93.4 | 75.5 – 122.6 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Dragonrune Greatsword | Strength (6.683), Hitpoints (2.222) | 34.4 | 64% / 41% | 98,445 | 63.3 | 50.9 – 83.1 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Dragonrune Greatsword | Strength (5.763), Hitpoints (1.916) | 35 | 49% / 68% | 173,331 | 111.4 | 89.5 – 146.3 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Dragonrune Greatsword | Strength (0.004), Hitpoints (0.001) | 0 | 52% / 58% | 108,592 | 69.8 | 56.1 – 91.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragonrune Greatsword | Attack (0.584), Strength (1.361), Hitpoints (0.647) | 10.6 | 58% / 52% | 104,894 | 67.4 | 54 – 87.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Dragonrune Greatsword | Strength (6.781), Hitpoints (2.255) | 14.5 | 57% / 7% | 122,981 | 79.1 | 63.9 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Crush | Dragonrune Greatsword | Strength (1.934), Hitpoints (0.643) | 11.2 | 2% / 66% | 119,889 | 77.1 | 62.3 – 100.9 |  | 0 | Storm Valley |
| Storm Fang | 92 | Crush | Dragonrune Greatsword | Strength (5.337), Hitpoints (1.775) | 32.5 | 5% / 51% | 117,200 | 75.3 | 60.6 – 98.8 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Crush | Dragonrune Greatsword | Strength (6.77), Hitpoints (2.251) | 43.5 | 57% / 7% | 134,051 | 86.2 | 69.2 – 112.8 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Dragonrune Greatsword | Strength (6.595), Hitpoints (2.193) | 38 | 57% / 66% | 151,590 | 97.5 | 78.2 – 127.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragonrune Greatsword | Attack (1.832), Strength (4.275), Hitpoints (2.03) | 36.2 | 58% / 53% | 107,541 | 69.1 | 55.5 – 90.7 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Dragonrune Greatsword | Strength (3.15), Hitpoints (1.047) | 19.6 | 29% / 47% | 98,134 | 63.1 | 51.1 – 82.7 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Dragonrune Greatsword | Strength (4.162), Hitpoints (1.384) | 30 | 75% / 67% | 117,717 | 75.7 | 59.5 – 97.8 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Dragonrune Greatsword | Strength (1.319), Hitpoints (0.438) | 9.3 | 42% / 63% | 132,690 | 85.3 | 68.5 – 111 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Dragonrune Greatsword | Strength (1.875), Hitpoints (0.624) | 10.6 | 19% / 67% | 185,544 | 119.3 | 96.4 – 156.2 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragonrune Greatsword | Attack (1.813), Strength (4.231), Hitpoints (2.01) | 21.3 | 57% / 52% | 98,292 | 63.2 | 51.1 – 82.8 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Dragonrune Greatsword | Strength (1.823), Hitpoints (0.606) | 12.3 | 61% / 48% | 94,325 | 60.6 | 47.8 – 78.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Dragonrune Greatsword | Strength (2.734), Hitpoints (0.909) | 18.1 | 72% / 65% | 117,108 | 75.3 | 59.1 – 97.1 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Dragonrune Greatsword | Strength (0.852), Hitpoints (0.283) | 5.2 | 41% / 64% | 109,539 | 70.4 | 56.8 – 91.7 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Dragonrune Greatsword | Strength (2.978), Hitpoints (0.99) | 10.8 | 28% / 49% | 118,994 | 76.5 | 61.8 – 100.2 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Crush | Dragonrune Greatsword | Strength (3.342), Hitpoints (1.111) | 14.3 | 35% / 67% | 175,529 | 112.8 | 91.2 – 148.1 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Dragonrune Greatsword | Strength (6.378), Hitpoints (2.121) | 26.7 | 56% / 67% | 119,357 | 76.7 | 61.8 – 100.3 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Dragonrune Greatsword | Strength (3.346), Hitpoints (1.113) | 11.6 | 34% / 67% | 154,735 | 99.5 | 80.4 – 130.3 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Dragonrune Greatsword | Strength (1.504), Hitpoints (0.5) | 0.7 | 16% / 73% | 102,386 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Powerful | Storm Lynx 2H Crossbow | Ranged (3.693), Strength (1.583), Hitpoints (1.754) | 28.3 | 44% / 52% | 105,596 | 67.9 | 54.6 – 88.8 | 971 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.822), Strength (1.21), Hitpoints (1.341) | 21.6 | 41% / 46% | 119,666 | 76.9 | 62.1 – 100.8 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Storm Lynx 2H Crossbow | Ranged (4.491), Strength (1.925), Hitpoints (2.133) | 15.6 | 55% / 63% | 112,053 | 72 | 58.3 – 94.6 | 984 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (3.312), Strength (1.419), Hitpoints (1.573) | 24.3 | 48% / 46% | 120,936 | 77.8 | 62.6 – 101.7 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.561), Strength (1.098), Hitpoints (1.217) | 22.2 | 33% / 7% | 199,378 | 128.2 | 103.5 – 167.9 | 977 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (0), Strength (0), Hitpoints (0) | — | 41% / 64% |  |  | 63.9 – 106.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (0.527), Strength (0.226), Hitpoints (0.25) | 4.1 | 26% / 58% | 128,828 | 82.8 | 66.7 – 108.1 | 996 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.993), Strength (0.854), Hitpoints (0.947) | 6.1 | 25% / 73% | 141,145 | 90.7 | 73.2 – 118.7 | 994 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (3.015), Strength (1.292), Hitpoints (1.432) | 24.9 | 35% / 58% | 89,535 | 57.6 | 46.4 – 75.3 | 975 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.515), Strength (0.649), Hitpoints (0.72) | 13.2 | 21% / 57% | 145,330 | 93.4 | 75.5 – 122.5 | 987 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.065), Strength (0.885), Hitpoints (0.981) | 19 | 26% / 72% | 156,673 | 100.7 | 81.5 – 132.1 | 981 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.618), Strength (0.694), Hitpoints (0.769) | 13.3 | 2% / 69% | 177,232 | 113.9 | 92.1 – 149.4 | 986 Jadestone Bolts | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.784), Strength (0.764), Hitpoints (0.847) | 15.1 | 25% / 59% | 133,314 | 85.7 | 69.3 – 112.5 | 985 Jadestone Bolts | 0.34 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.305), Strength (0.988), Hitpoints (1.095) | 20.4 | 33% / 53% | 120,644 | 77.6 | 62.7 – 101.7 | 979 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.904), Strength (0.816), Hitpoints (0.904) | 19.6 | 53% / 7% | 136,263 | 87.6 | 69.8 – 113.9 | 980 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.352), Strength (1.008), Hitpoints (1.117) | 23.6 | 62% / 54% | 97,106 | 62.4 | 49.4 – 80.8 | 976 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.874), Strength (1.232), Hitpoints (1.365) | 23.2 | 34% / 6% | 140,087 | 90.1 | 72.6 – 117.9 | 976 Jadestone Bolts | 0 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.74), Strength (0.746), Hitpoints (0.827) | 8.8 | 25% / 58% | 120,999 | 77.8 | 62.8 – 101.7 | 991 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (0.954), Strength (0.409), Hitpoints (0.453) | 9.2 | 53% / 55% | 117,292 | 75.4 | 60.1 – 97.7 | 991 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.483), Strength (0.636), Hitpoints (0.705) | 14 | 61% / 68% | 133,959 | 86.1 | 68 – 111.6 | 986 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.827), Strength (0.783), Hitpoints (0.868) | 15.9 | 61% / 55% | 81,158 | 52.2 | 41.3 – 67.7 | 984 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.233), Strength (0.957), Hitpoints (1.061) | 11.6 | 32% / 55% | 144,973 | 93.2 | 75.3 – 122.1 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (4.62), Strength (1.98), Hitpoints (2.195) | 28.3 | 56% / 59% | 132,069 | 84.9 | 68.3 – 111.1 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Storm Lynx 2H Crossbow | Ranged (1.56), Strength (0.669), Hitpoints (0.741) | 9.3 | 2% / 7% | 137,989 | 88.7 | 71.6 – 116 | 990 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Storm Lynx 2H Crossbow | Ranged (4.67), Strength (2.002), Hitpoints (2.218) | 23.1 | 55% / 6% | 117,304 | 75.4 | 60.8 – 98.7 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Storm Lynx 2H Crossbow | Ranged (2.427), Strength (1.04), Hitpoints (1.153) | 1.6 | 29% / 67% | 81,194 | 52.2 | 42.1 – 68.2 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |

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
| Strength Initiate | 0% |  |
| Apprentice Warrior | 5% | +10% Strength XP |
| Journeyman Warrior | 10% | +6% Melee Strength Bonus; +6% Ranged Strength Bonus |
| Skilled Warrior | 20% | -10% Armour [khi: Dùng style Melee]; -10% Armour [khi: Dùng style Ranged] |
| Veteran Warrior | 40% | +10% Strength XP; +15% Melee Power Rating; +15% Ranged Power Rating |
| Prime Warrior | 65% | Coming Soon |
| Expert Warrior | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 37 |
| Easy | 2 | 37 |
| Adept | 3 | 32 |
| Intermediate | 5 | 18 |
| Hard | 8 | 9 |
| Expert | 12 | 2 |
| **Tổng** |  | 135 |


### Danh sách task

#### Novice (37 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 10 |
| 2 | Combat Damage Enemy ×2,000 [Quái combat lv 1–9; Dùng stance Crush] |
| 3 | Combat Damage Enemy ×3,000 [Quái combat lv 10–19; Dùng stance Crush] |
| 4 | Combat Damage Enemy ×5,000 [Quái combat lv 20–29; Dùng stance Crush] |
| 5 | Combat Damage Enemy ×5,000 [Quái combat lv 20–29; Dùng stance Powerful] |
| 6 | Combat Damage Enemy ×7,000 [Quái combat lv 30–39; Dùng stance Crush] |
| 7 | Combat Damage Enemy ×7,000 [Quái combat lv 30–39; Dùng stance Powerful] |
| 8 | Combat Damage Enemy ×9,000 [Quái combat lv 40–49; Dùng stance Crush] |
| 9 | Combat Damage Enemy ×10,000 [Quái combat lv 40–49; Dùng stance Powerful] |
| 10 | Combat Damage Enemy ×10,000 [Quái combat lv 50–59; Dùng stance Crush] |
| 11 | Combat Damage Enemy ×10,000 [Quái combat lv 50–59; Dùng stance Powerful] |
| 12 | Combat Damage Enemy ×20,000 [Quái combat lv 60–69; Dùng stance Crush] |
| 13 | Combat Damage Enemy ×20,000 [Quái combat lv 60–69; Dùng stance Powerful] |
| 14 | Combat Damage Enemy ×20,000 [Quái combat lv 70–79; Dùng stance Crush] |
| 15 | Combat Damage Enemy ×20,000 [Quái combat lv 70–79; Dùng stance Powerful] |
| 16 | Combat Damage Enemy ×30,000 [Quái combat lv 80–89; Dùng stance Crush] |
| 17 | Combat Damage Enemy ×30,000 [Quái combat lv 80–89; Dùng stance Powerful] |
| 18 | Combat Damage Enemy ×30,000 [Quái combat lv 90–94; Dùng stance Crush] |
| 19 | Combat Damage Enemy ×30,000 [Quái combat lv 90–94; Dùng stance Powerful] |
| 20 | Combat Damage Enemy ×40,000 [Quái combat lv 95–99; Dùng stance Crush] |
| 21 | Combat Damage Enemy ×40,000 [Quái combat lv 95–99; Dùng stance Powerful] |
| 22 | Combat Single Hit Damage ×50 (Min Damage: 70) [Quái combat lv 1–∞; Dùng stance Crush] |
| 23 | Combat Single Hit Damage ×50 (Min Damage: 210) [Quái combat lv 25–∞; Dùng stance Crush] |
| 24 | Combat Single Hit Damage ×50 (Min Damage: 350) [Quái combat lv 50–∞; Dùng stance Crush] |
| 25 | Combat Single Hit Damage ×50 (Min Damage: 470) [Quái combat lv 75–∞; Dùng stance Crush] |
| 26 | Combat Single Hit Damage ×50 (Min Damage: 630) [Quái combat lv 91–∞; Dùng stance Crush] |
| 27 | Combat Single Hit Damage ×50 (Min Damage: 140) [Quái combat lv 1–∞; Dùng stance Powerful] |
| 28 | Combat Single Hit Damage ×50 (Min Damage: 270) [Quái combat lv 25–∞; Dùng stance Powerful] |
| 29 | Combat Single Hit Damage ×50 (Min Damage: 540) [Quái combat lv 50–∞; Dùng stance Powerful] |
| 30 | Combat Single Hit Damage ×50 (Min Damage: 670) [Quái combat lv 75–∞; Dùng stance Powerful] |
| 31 | Combat Single Hit Damage ×50 (Min Damage: 900) [Quái combat lv 91–∞; Dùng stance Powerful] |
| 32 | Combat Apply Effect ×80 (Effect: Stun) [Dùng style Melee] |
| 33 | Combat Apply Effect ×80 (Effect: Stun) [Dùng style Ranged] |
| 34 | Combat Kill Enemy ×100 [Character Has Armour Min Armour 50; Dùng stance Crush] |
| 35 | Combat Kill Enemy ×80 [Character Has Armour Min Armour 100; Dùng stance Crush] |
| 36 | Combat Kill Enemy ×60 [Character Has Armour Min Armour 50; Dùng stance Powerful] |
| 37 | Combat Kill Enemy ×40 [Character Has Armour Min Armour 100; Dùng stance Powerful] |


#### Easy (37 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 30 |
| 2 | Combat Damage Enemy ×30,000 [Quái combat lv 1–9; Dùng stance Crush] |
| 3 | Combat Damage Enemy ×50,000 [Quái combat lv 10–19; Dùng stance Crush] |
| 4 | Combat Damage Enemy ×80,000 [Quái combat lv 20–29; Dùng stance Crush] |
| 5 | Combat Damage Enemy ×80,000 [Quái combat lv 20–29; Dùng stance Powerful] |
| 6 | Combat Damage Enemy ×100,000 [Quái combat lv 30–39; Dùng stance Crush] |
| 7 | Combat Damage Enemy ×100,000 [Quái combat lv 30–39; Dùng stance Powerful] |
| 8 | Combat Damage Enemy ×200,000 [Quái combat lv 40–49; Dùng stance Crush] |
| 9 | Combat Damage Enemy ×200,000 [Quái combat lv 40–49; Dùng stance Powerful] |
| 10 | Combat Damage Enemy ×200,000 [Quái combat lv 50–59; Dùng stance Crush] |
| 11 | Combat Damage Enemy ×200,000 [Quái combat lv 50–59; Dùng stance Powerful] |
| 12 | Combat Damage Enemy ×300,000 [Quái combat lv 60–69; Dùng stance Crush] |
| 13 | Combat Damage Enemy ×300,000 [Quái combat lv 60–69; Dùng stance Powerful] |
| 14 | Combat Damage Enemy ×400,000 [Quái combat lv 70–79; Dùng stance Crush] |
| 15 | Combat Damage Enemy ×400,000 [Quái combat lv 70–79; Dùng stance Powerful] |
| 16 | Combat Damage Enemy ×500,000 [Quái combat lv 80–89; Dùng stance Crush] |
| 17 | Combat Damage Enemy ×500,000 [Quái combat lv 80–89; Dùng stance Powerful] |
| 18 | Combat Damage Enemy ×500,000 [Quái combat lv 90–94; Dùng stance Crush] |
| 19 | Combat Damage Enemy ×600,000 [Quái combat lv 90–94; Dùng stance Powerful] |
| 20 | Combat Damage Enemy ×600,000 [Quái combat lv 95–99; Dùng stance Crush] |
| 21 | Combat Damage Enemy ×700,000 [Quái combat lv 95–99; Dùng stance Powerful] |
| 22 | Combat Single Hit Damage ×300 (Min Damage: 70) [Quái combat lv 1–∞; Dùng stance Crush] |
| 23 | Combat Single Hit Damage ×300 (Min Damage: 210) [Quái combat lv 25–∞; Dùng stance Crush] |
| 24 | Combat Single Hit Damage ×300 (Min Damage: 350) [Quái combat lv 50–∞; Dùng stance Crush] |
| 25 | Combat Single Hit Damage ×300 (Min Damage: 470) [Quái combat lv 75–∞; Dùng stance Crush] |
| 26 | Combat Single Hit Damage ×300 (Min Damage: 630) [Quái combat lv 91–∞; Dùng stance Crush] |
| 27 | Combat Single Hit Damage ×300 (Min Damage: 140) [Quái combat lv 1–∞; Dùng stance Powerful] |
| 28 | Combat Single Hit Damage ×300 (Min Damage: 270) [Quái combat lv 25–∞; Dùng stance Powerful] |
| 29 | Combat Single Hit Damage ×300 (Min Damage: 540) [Quái combat lv 50–∞; Dùng stance Powerful] |
| 30 | Combat Single Hit Damage ×300 (Min Damage: 670) [Quái combat lv 75–∞; Dùng stance Powerful] |
| 31 | Combat Single Hit Damage ×300 (Min Damage: 900) [Quái combat lv 91–∞; Dùng stance Powerful] |
| 32 | Combat Apply Effect ×500 (Effect: Stun) [Dùng style Melee] |
| 33 | Combat Apply Effect ×500 (Effect: Stun) [Dùng style Ranged] |
| 34 | Combat Kill Enemy ×700 [Character Has Armour Min Armour 50; Dùng stance Crush] |
| 35 | Combat Kill Enemy ×500 [Character Has Armour Min Armour 100; Dùng stance Crush] |
| 36 | Combat Kill Enemy ×400 [Character Has Armour Min Armour 50; Dùng stance Powerful] |
| 37 | Combat Kill Enemy ×300 [Character Has Armour Min Armour 100; Dùng stance Powerful] |


#### Adept (32 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 60 |
| 2 | Combat Damage Enemy ×500,000 [Quái combat lv 30–39; Dùng stance Crush] |
| 3 | Combat Damage Enemy ×500,000 [Quái combat lv 30–39; Dùng stance Powerful] |
| 4 | Combat Damage Enemy ×600,000 [Quái combat lv 40–49; Dùng stance Crush] |
| 5 | Combat Damage Enemy ×700,000 [Quái combat lv 40–49; Dùng stance Powerful] |
| 6 | Combat Damage Enemy ×900,000 [Quái combat lv 50–59; Dùng stance Crush] |
| 7 | Combat Damage Enemy ×1,000,000 [Quái combat lv 50–59; Dùng stance Powerful] |
| 8 | Combat Damage Enemy ×1,200,000 [Quái combat lv 60–69; Dùng stance Crush] |
| 9 | Combat Damage Enemy ×1,400,000 [Quái combat lv 60–69; Dùng stance Powerful] |
| 10 | Combat Damage Enemy ×1,600,000 [Quái combat lv 70–79; Dùng stance Crush] |
| 11 | Combat Damage Enemy ×1,700,000 [Quái combat lv 70–79; Dùng stance Powerful] |
| 12 | Combat Damage Enemy ×2,100,000 [Quái combat lv 80–89; Dùng stance Crush] |
| 13 | Combat Damage Enemy ×2,200,000 [Quái combat lv 80–89; Dùng stance Powerful] |
| 14 | Combat Damage Enemy ×2,300,000 [Quái combat lv 90–94; Dùng stance Crush] |
| 15 | Combat Damage Enemy ×2,500,000 [Quái combat lv 90–94; Dùng stance Powerful] |
| 16 | Combat Damage Enemy ×2,700,000 [Quái combat lv 95–99; Dùng stance Crush] |
| 17 | Combat Damage Enemy ×2,800,000 [Quái combat lv 95–99; Dùng stance Powerful] |
| 18 | Combat Single Hit Damage ×1,000 (Min Damage: 210) [Quái combat lv 25–∞; Dùng stance Crush] |
| 19 | Combat Single Hit Damage ×1,000 (Min Damage: 350) [Quái combat lv 50–∞; Dùng stance Crush] |
| 20 | Combat Single Hit Damage ×1,000 (Min Damage: 470) [Quái combat lv 75–∞; Dùng stance Crush] |
| 21 | Combat Single Hit Damage ×1,000 (Min Damage: 630) [Quái combat lv 91–∞; Dùng stance Crush] |
| 22 | Combat Single Hit Damage ×1,000 (Min Damage: 270) [Quái combat lv 25–∞; Dùng stance Powerful] |
| 23 | Combat Single Hit Damage ×1,000 (Min Damage: 540) [Quái combat lv 50–∞; Dùng stance Powerful] |
| 24 | Combat Single Hit Damage ×1,000 (Min Damage: 670) [Quái combat lv 75–∞; Dùng stance Powerful] |
| 25 | Combat Single Hit Damage ×1,000 (Min Damage: 900) [Quái combat lv 91–∞; Dùng stance Powerful] |
| 26 | Combat Apply Effect ×2,000 (Effect: Stun) [Dùng style Melee] |
| 27 | Combat Apply Effect ×2,000 (Effect: Stun) [Dùng style Ranged] |
| 28 | Combat Kill Enemy ×3,000 [Character Has Armour Min Armour 50; Dùng stance Crush] |
| 29 | Combat Kill Enemy ×2,000 [Character Has Armour Min Armour 100; Dùng stance Crush] |
| 30 | Combat Kill Enemy ×2,000 [Character Has Armour Min Armour 50; Dùng stance Powerful] |
| 31 | Combat Kill Enemy ×1,000 [Character Has Armour Min Armour 100; Dùng stance Powerful] |
| 32 | Khi: Đang trang bị Infectious 2H Crossbow |


#### Intermediate (18 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 80 |
| 2 | Combat Damage Enemy ×3,800,000 [Quái combat lv 70–79; Dùng stance Crush] |
| 3 | Combat Damage Enemy ×4,000,000 [Quái combat lv 70–79; Dùng stance Powerful] |
| 4 | Combat Damage Enemy ×5,100,000 [Quái combat lv 80–89; Dùng stance Crush] |
| 5 | Combat Damage Enemy ×5,200,000 [Quái combat lv 80–89; Dùng stance Powerful] |
| 6 | Combat Damage Enemy ×5,500,000 [Quái combat lv 90–94; Dùng stance Crush] |
| 7 | Combat Damage Enemy ×6,000,000 [Quái combat lv 90–94; Dùng stance Powerful] |
| 8 | Combat Damage Enemy ×6,400,000 [Quái combat lv 95–99; Dùng stance Crush] |
| 9 | Combat Damage Enemy ×6,800,000 [Quái combat lv 95–99; Dùng stance Powerful] |
| 10 | Combat Single Hit Damage ×3,000 (Min Damage: 470) [Quái combat lv 75–∞; Dùng stance Crush] |
| 11 | Combat Single Hit Damage ×3,000 (Min Damage: 630) [Quái combat lv 91–∞; Dùng stance Crush] |
| 12 | Combat Single Hit Damage ×3,000 (Min Damage: 670) [Quái combat lv 75–∞; Dùng stance Powerful] |
| 13 | Combat Single Hit Damage ×3,000 (Min Damage: 900) [Quái combat lv 91–∞; Dùng stance Powerful] |
| 14 | Combat Apply Effect ×5,000 (Effect: Stun) [Dùng style Melee] |
| 15 | Combat Apply Effect ×5,000 (Effect: Stun) [Dùng style Ranged] |
| 16 | Combat Kill Enemy ×5,000 [Character Has Armour Min Armour 100; Dùng stance Crush] |
| 17 | Combat Kill Enemy ×3,000 [Character Has Armour Min Armour 100; Dùng stance Powerful] |
| 18 | Khi: Đang trang bị Reslinger 2H Crossbow |


#### Hard (9 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 92 |
| 2 | Combat Damage Enemy ×12,800,000 [Quái combat lv 95–99; Dùng stance Crush] |
| 3 | Combat Damage Enemy ×13,600,000 [Quái combat lv 95–99; Dùng stance Powerful] |
| 4 | Combat Single Hit Damage ×6,000 (Min Damage: 630) [Quái combat lv 91–∞; Dùng stance Crush] |
| 5 | Combat Single Hit Damage ×6,000 (Min Damage: 900) [Quái combat lv 91–∞; Dùng stance Powerful] |
| 6 | Combat Apply Effect ×10,000 (Effect: Stun) [Dùng style Melee] |
| 7 | Combat Apply Effect ×10,000 (Effect: Stun) [Dùng style Ranged] |
| 8 | Combat Kill Enemy ×10,000 [Character Has Armour Min Armour 100; Dùng stance Crush] |
| 9 | Combat Kill Enemy ×6,000 [Character Has Armour Min Armour 100; Dùng stance Powerful] |


#### Expert (2 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Strength 99 |
| 2 | Đạt: Có pet Bruno |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Bruno |  | Ngẫu nhiên khi nhận XP Strength (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% maximum hit |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Strength (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Terra |
| 10 | **Trang bị**: Iron 2H Crossbow, Silver Sapphire Ring |
| 20 | **Astrology node**: Terra C2<br>**Trang bị**: Steel 2H Crossbow |
| 30 | **Trang bị**: Mithril 2H Crossbow |
| 35 | **Trang bị**: Mithril 2H Throw Hammer |
| 40 | **Trang bị**: Adamant 2H Crossbow |
| 42 | **Trang bị**: Infectious 2H Crossbow |
| 45 | **Trang bị**: Adamant 2H Throw Hammer, Harpy 2H Crossbow, Silver Black Opal Ring |
| 50 | **Astrology node**: Terra C3<br>**Trang bị**: Rune 2H Crossbow, Silver Black Opal Amulet |
| 53 | **Trang bị**: Reslinger 2H Crossbow |
| 55 | **Trang bị**: Rune 2H Throw Hammer |
| 60 | **Trang bị**: Dawnsteel 2H Crossbow |
| 62 | **Trang bị**: Raptor 2H Crossbow |
| 65 | **Distraction**: Blocked Passage<br>**Trang bị**: Dawnsteel 2H Throw Hammer |
| 70 | **Trang bị**: Dragon 2H Crossbow |
| 73 | **Trang bị**: Griffin 2H Crossbow |
| 75 | **Trang bị**: Dragon 2H Throw Hammer, Silver Jadestone Amulet |
| 80 | **Astrology node**: Terra C4<br>**Distraction**: Brute Force |
| 82 | **Trang bị**: Storm Lynx 2H Crossbow |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Match power with useful accuracy

Select a stance whose ExperienceGain includes Strength, then compare accuracy and damage against the chosen target. Extra power has limited value when attacks miss or overkill a nearly defeated enemy. Maintain food and upgrade weapon access alongside Strength. No target-independent DPS optimum is claimed.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Strength Rank 2: +10% XP gained. Strength Rank 5: +10% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
