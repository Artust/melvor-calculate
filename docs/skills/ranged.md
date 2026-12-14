# Ranged

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Sparrow

Select a Ranged XP stance and confirm the weapon required ammo type. Accuracy, attack interval, enemy defense and consumable use jointly determine training. Budget the Fletching and gathering time needed to replace ammunition. Compare armor by its relevant ranged attack bonuses and protection for the target.

## Liên quan trong data

Dùng cung/nỏ + ammo; tăng accuracy/max hit ranged.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Accurate | Ranged | 0.4 |
| Powerful | Ranged | 0.28 |
| Long-Range | Ranged | 0.28 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Normal Bow + Stone Arrows |

2 dòng: quái lv 1–1 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Normal Bow | 0.468 | 0.46 – 0.505 | 0.387 – 0.626 | Ranged (0.468), Hitpoints (0.155) | 210.4 | 62% / 55% | 2,920 | 251.5 | 198.4 – 328.3 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Normal Bow | 0.454 | 0.448 – 0.492 | 0.376 – 0.633 | Ranged (0.454), Hitpoints (0.151) | 204.2 | 54% / 63% | 3,810 | 328.2 | 259.2 – 429 | 950 Stone Arrows | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Oak Bow + Copper Arrows |

5 dòng: quái lv 2–10 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Accurate | Oak Bow | 0.781 | 0.757 – 0.881 | 0.618 – 1.222 | Ranged (0.781), Hitpoints (0.26) | 351.6 | 77% / 34% | 1,827 | 44.5 | 33.9 – 61.3 | 770 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Oak Bow | 0.874 | 0.861 – 0.94 | 0.727 – 1.137 | Ranged (0.874), Hitpoints (0.291) | 196.7 | 69% / 44% | 4,508 | 109.9 | 86.6 – 143.7 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Oak Bow | 0.952 | 0.937 – 1.023 | 0.787 – 1.228 | Ranged (0.952), Hitpoints (0.317) | 214.2 | 68% / 56% | 4,262 | 103.9 | 81.8 – 135.8 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Oak Bow | 0.938 | 0.924 – 0.996 | 0.783 – 1.161 | Ranged (0.938), Hitpoints (0.312) | 168.9 | 68% / 52% | 5,048 | 123.1 | 96 – 160.3 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Oak Bow | 1.039 | 1.022 – 1.104 | 0.868 – 1.29 | Ranged (1.039), Hitpoints (0.345) | 155.9 | 6% / 63% | 9,127 | 222.5 | 174.9 – 289.1 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Willow Bow + Iron Arrows, Iron 2H Crossbow + Topaz Bolts |

6 dòng: quái lv 11–20 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Accurate | Willow Bow | 0.935 | 0.922 – 1.006 | 0.78 – 1.238 | Ranged (0.935), Hitpoints (0.311) | 168.4 | 52% / 36% | 4,265 | 55.7 | 43.4 – 72.5 | 994 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Willow Bow | 1.353 | 1.33 – 1.44 | 1.13 – 1.672 | Ranged (1.353), Hitpoints (0.45) | 173.9 | 7% / 34% | 2,465 | 32.2 | 25.2 – 42 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Willow Bow | 1.051 | 1.037 – 1.127 | 0.879 – 1.388 | Ranged (1.051), Hitpoints (0.35) | 157.7 | 52% / 55% | 7,234 | 94.4 | 74.1 – 122.7 | 1,007 Iron Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Willow Bow | 1.138 | 1.123 – 1.186 | 0.946 – 1.327 | Ranged (1.138), Hitpoints (0.378) | 64 | 59% / 52% | 6,830 | 89.2 | 71.7 – 115.8 | 1,122 Iron Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Willow Bow | 0.953 | 0.944 – 1.007 | 0.791 – 1.169 | Ranged (0.953), Hitpoints (0.317) | 107.3 | 45% / 41% | 5,881 | 76.8 | 60.6 – 99 | 1,069 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Willow Bow | 1.258 | 1.239 – 1.344 | 1.05 – 1.589 | Ranged (1.258), Hitpoints (0.418) | 161.7 | 55% / 48% | 6,646 | 86.8 | 67.9 – 112.8 | 1,002 Iron Arrows | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Maple Bow + Steel Arrows, Steel 2H Crossbow + Sapphire Bolts |

9 dòng: quái lv 21–30 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Accurate | Maple Bow | 2.019 | 1.989 – 2.147 | 1.678 – 2.477 | Ranged (2.019), Hitpoints (0.671) | 139.8 | 62% / 38% | 7,376 | 33.3 | 26.4 – 43.2 | 1,029 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Maple Bow | 1.326 | 1.31 – 1.405 | 1.104 – 1.629 | Ranged (1.326), Hitpoints (0.441) | 119.3 | 44% / 61% | 22,075 | 99.7 | 78.8 – 128.9 | 1,054 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Maple Bow | 1.05 | 1.04 – 1.112 | 0.873 – 1.262 | Ranged (1.05), Hitpoints (0.349) | 67.5 | 32% / 58% | 34,762 | 157.1 | 126.1 – 204.2 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Maple Bow | 1.924 | 1.888 – 2.02 | 1.588 – 2.276 | Ranged (1.924), Hitpoints (0.64) | 115.5 | 65% / 43% | 10,134 | 45.8 | 36.2 – 59.1 | 1,059 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Maple Bow | 1.254 | 1.239 – 1.326 | 1.043 – 1.532 | Ranged (1.254), Hitpoints (0.417) | 112.9 | 46% / 5% | 21,265 | 96.1 | 75.9 – 124.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Maple Bow | 1.386 | 1.369 – 1.445 | 1.139 – 1.608 | Ranged (1.386), Hitpoints (0.461) | 41.6 | 45% / 57% | 19,304 | 87.2 | 70 – 114.2 | 1,149 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Maple Bow | 0.743 | 0.737 – 0.782 | 0.615 – 0.878 | Ranged (0.743), Hitpoints (0.247) | 35.2 | 21% / 67% | 48,915 | 221 | 177.5 – 290.1 | 1,157 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Maple Bow | 1.547 | 1.525 – 1.62 | 1.281 – 1.822 | Ranged (1.547), Hitpoints (0.514) | 77.3 | 42% / 57% | 21,166 | 95.6 | 76.4 – 124.8 | 1,105 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Maple Bow | 1.453 | 1.433 – 1.535 | 1.201 – 1.761 | Ranged (1.453), Hitpoints (0.483) | 93.4 | 42% / 57% | 25,712 | 116.2 | 92.1 – 149.9 | 1,086 Steel Arrows | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Yew Bow + Mithril Arrows, Mithril 2H Crossbow + Ruby Bolts |

9 dòng: quái lv 31–40 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Accurate | Yew Bow | 1.14 | 1.128 – 1.21 | 0.946 – 1.4 | Ranged (1.14), Hitpoints (0.379) | 85.5 | 29% / 58% | 25,636 | 115.8 | 92 – 150.4 | 1,095 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Yew Bow | 1.469 | 1.456 – 1.555 | 1.223 – 1.745 | Ranged (1.469), Hitpoints (0.488) | 57.5 | 34% / 65% | 51,523 | 232.8 | 187.1 – 302.7 | 1,130 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Yew Bow | 1.369 | 1.355 – 1.438 | 1.136 – 1.611 | Ranged (1.369), Hitpoints (0.455) | 51.3 | 31% / 65% | 36,356 | 164.3 | 132 – 214.2 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Yew Bow | 1.963 | 1.938 – 2.084 | 1.635 – 2.411 | Ranged (1.963), Hitpoints (0.653) | 126.2 | 48% / 5% | 20,968 | 94.7 | 74.9 – 122.6 | 1,046 Mithril Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Yew Bow | 1.568 | 1.553 – 1.643 | 1.305 – 1.844 | Ranged (1.568), Hitpoints (0.521) | 56.5 | 4% / 5% | 25,004 | 113 | 90.8 – 147 | 1,131 Mithril Arrows | 0 | Murkwoods |
| Treant | 36 | Powerful | Mithril 2H Crossbow | 0.305 | 0.339 – 1.36 | 0.273 – 1.756 | Ranged (0.305), Strength (0.131), Hitpoints (0.145) | 15.7 | 52% / 66% | 22,352 | 101 | 77.5 – 130.1 | 984 Ruby Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Yew Bow | 1.25 | 1.238 – 1.315 | 1.035 – 1.466 | Ranged (1.25), Hitpoints (0.415) | 41.6 | 31% / 56% | 54,684 | 247.1 | 198.4 – 323.4 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Mithril 2H Crossbow | 1.122 | 1.112 – 1.189 | 0.933 – 1.338 | Ranged (1.122), Strength (0.481), Hitpoints (0.533) | 62.7 | 42% / 53% | 34,093 | 154 | 123.9 – 199.9 | 936 Ruby Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Yew Bow | 2.681 | 2.64 – 2.795 | 2.217 – 3.135 | Ranged (2.681), Hitpoints (0.892) | 80.4 | 72% / 52% | 36,690 | 165.8 | 132.1 – 216.1 | 1,102 Mithril Arrows | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Magic Bow + Sea Griffin Arrow, Adamant 2H Crossbow + Bone Bolts |

21 dòng: quái lv 41–50 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Accurate | Magic Bow | 1.239 | 1.309 – 1.455 | 1.079 – 3.226 | Ranged (1.239), Hitpoints (0.412) | 37.2 | 54% / 43% | 20,983 | 76.8 | 59.8 – 100.4 | 1,154 Sea Griffin Arrow | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Magic Bow | 1.846 | 1.833 – 1.947 | 1.533 – 2.185 | Ranged (1.846), Hitpoints (0.614) | 51.9 | 35% / 6% | 47,424 | 173.6 | 139.5 – 226.3 | 1,136 Sea Griffin Arrow | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Adamant 2H Crossbow | 1.299 | 1.288 – 1.369 | 1.081 – 1.53 | Ranged (1.299), Strength (0.557), Hitpoints (0.617) | 55.7 | 39% / 45% | 37,849 | 138.6 | 111.4 – 180.4 | 943 Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Magic Bow | 2.886 | 2.842 – 3.02 | 2.379 – 3.422 | Ranged (2.886), Hitpoints (0.96) | 96.2 | 52% / 44% | 19,500 | 71.4 | 56.6 – 92 | 1,082 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Magic Bow | 1.763 | 1.748 – 1.87 | 1.468 – 2.11 | Ranged (1.763), Hitpoints (0.586) | 61 | 34% / 59% | 32,554 | 119.2 | 95.8 – 154.6 | 1,125 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Magic Bow | 2.044 | 2.026 – 2.154 | 1.702 – 2.405 | Ranged (2.044), Hitpoints (0.68) | 57.5 | 44% / 45% | 25,068 | 91.8 | 73.8 – 119.3 | 1,130 Sea Griffin Arrow | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Magic Bow | 1.683 | 1.668 – 1.773 | 1.397 – 1.992 | Ranged (1.683), Hitpoints (0.56) | 50.5 | 32% / 61% | 37,245 | 136.3 | 109.5 – 177.9 | 1,138 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Magic Bow | 2.489 | 2.459 – 2.617 | 2.063 – 2.935 | Ranged (2.489), Hitpoints (0.828) | 67.9 | 44% / 52% | 47,094 | 172.4 | 138.4 – 224.2 | 1,117 Sea Griffin Arrow | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Magic Bow | 1.071 | 1.055 – 1.115 | 0.873 – 1.242 | Ranged (1.071), Hitpoints (0.356) | 11.8 | 23% / 7% | 53,397 | 195.5 | 158 – 256.1 | 1,186 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Magic Bow | 1.603 | 1.586 – 1.669 | 1.315 – 1.865 | Ranged (1.603), Hitpoints (0.533) | 27.2 | 29% / 69% | 57,725 | 211.3 | 170.1 – 276.2 | 1,167 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Adamant 2H Crossbow | 1.389 | 1.375 – 1.466 | 1.154 – 1.644 | Ranged (1.389), Strength (0.595), Hitpoints (0.66) | 63.8 | 43% / 46% | 36,442 | 133.4 | 107.3 – 173.2 | 935 Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Magic Bow | 1.889 | 1.871 – 1.985 | 1.565 – 2.217 | Ranged (1.889), Hitpoints (0.628) | 47.2 | 35% / 65% | 58,533 | 214.3 | 172.1 – 280.3 | 1,142 Sea Griffin Arrow | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Magic Bow | 0.785 | 0.825 – 0.917 | 0.68 – 1.803 | Ranged (0.785), Hitpoints (0.261) | 28.3 | 32% / 63% | 61,134 | 223.8 | 178.6 – 292.3 | 1,165 Sea Griffin Arrow | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Magic Bow | 2.447 | 2.422 – 2.562 | 2.034 – 2.862 | Ranged (2.447), Hitpoints (0.814) | 62.9 | 42% / 53% | 27,460 | 100.5 | 80.8 – 130.5 | 1,123 Sea Griffin Arrow | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Adamant 2H Crossbow | 0.266 | 0.294 – 1.749 | 0.237 – 2.257 | Ranged (0.266), Strength (0.114), Hitpoints (0.127) | 9.5 | 63% / 45% | 23,839 | 87.3 | 67.3 – 112.1 | 990 Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Magic Bow | 1.764 | 1.746 – 1.845 | 1.458 – 2.057 | Ranged (1.764), Hitpoints (0.587) | 41.8 | 33% / 64% | 37,162 | 136 | 109.2 – 178 | 1,149 Sea Griffin Arrow | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Adamant 2H Crossbow | 1.474 | 1.46 – 1.548 | 1.223 – 1.72 | Ranged (1.474), Strength (0.632), Hitpoints (0.7) | 49.9 | 44% / 47% | 38,450 | 140.8 | 113.1 – 183.7 | 949 Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Magic Bow | 0.59 | 0.616 – 0.684 | 0.509 – 1.299 | Ranged (0.59), Hitpoints (0.196) | 18.9 | 25% / 5% | 54,804 | 200.6 | 160.8 – 262.1 | 1,177 Sea Griffin Arrow | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Magic Bow | 1.22 | 1.208 – 1.28 | 1.007 – 1.425 | Ranged (1.22), Hitpoints (0.406) | 26.1 | 22% / 71% | 66,786 | 244.5 | 196.8 – 319.6 | 1,168 Sea Griffin Arrow | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Magic Bow | 0.839 | 0.876 – 0.974 | 0.725 – 1.775 | Ranged (0.839), Hitpoints (0.279) | 20.4 | 34% / 55% | 43,118 | 157.8 | 126.5 – 206.2 | 1,175 Sea Griffin Arrow | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Adamant 2H Crossbow | 1.205 | 1.194 – 1.268 | 0.998 – 1.414 | Ranged (1.205), Strength (0.516), Hitpoints (0.572) | 43 | 36% / 52% | 41,359 | 151.4 | 121.6 – 198.2 | 956 Bone Bolts | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Hard Oak Bow + Rune Arrows, Rune 2H Crossbow + Emerald Bolts |

20 dòng: quái lv 51–60 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Accurate | Hard Oak Bow | 1.12 | 1.175 – 1.298 | 0.972 – 2.611 | Ranged (1.12), Hitpoints (0.372) | 30.6 | 43% / 45% | 53,593 | 166.1 | 132.1 – 216.9 | 1,163 Rune Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Hard Oak Bow | 2.773 | 2.741 – 2.888 | 2.282 – 3.219 | Ranged (2.773), Hitpoints (0.922) | 38.4 | 48% / 5% | 42,280 | 131 | 105.2 – 171.7 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Hard Oak Bow | 2.425 | 2.402 – 2.547 | 2.01 – 2.844 | Ranged (2.425), Hitpoints (0.806) | 48.5 | 38% / 59% | 54,830 | 169.9 | 136.5 – 222 | 1,141 Rune Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Rune 2H Crossbow | 1.216 | 1.209 – 1.293 | 1.016 – 1.497 | Ranged (1.216), Strength (0.521), Hitpoints (0.578) | 55.9 | 28% / 6% | 72,413 | 224.4 | 180.4 – 292.1 | 943 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Hard Oak Bow | 2.39 | 2.367 – 2.506 | 1.98 – 2.786 | Ranged (2.39), Hitpoints (0.795) | 46.8 | 41% / 48% | 40,918 | 126.8 | 101.8 – 165.9 | 1,143 Rune Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Rune 2H Crossbow | 0.6 | 0.597 – 0.634 | 0.496 – 0.714 | Ranged (0.6), Strength (0.257), Hitpoints (0.285) | 19.3 | 14% / 42% | 48,056 | 148.9 | 120.5 – 195.3 | 980 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Hard Oak Bow | 1.327 | 1.401 – 1.555 | 1.152 – 3.517 | Ranged (1.327), Hitpoints (0.441) | 34.1 | 49% / 47% | 44,708 | 138.5 | 108 – 181 | 1,158 Rune Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Hard Oak Bow | 2.543 | 2.517 – 2.69 | 2.115 – 3.121 | Ranged (2.543), Hitpoints (0.846) | 114.4 | 42% / 54% | 55,175 | 171 | 135.1 – 220.8 | 1,060 Rune Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Rune 2H Crossbow | 0.909 | 1.007 – 2.916 | 0.815 – 3.762 | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 24.4 | 72% / 47% | 28,008 | 86.8 | 66.5 – 111.5 | 975 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Rune 2H Crossbow | 1.871 | 1.853 – 1.967 | 1.554 – 2.212 | Ranged (1.871), Strength (0.802), Hitpoints (0.889) | 51.2 | 46% / 45% | 49,639 | 153.8 | 123.6 – 200.6 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Hard Oak Bow | 1.765 | 1.747 – 1.848 | 1.455 – 2.063 | Ranged (1.765), Hitpoints (0.587) | 21.5 | 27% / 7% | 81,813 | 253.5 | 204.8 – 332.1 | 1,174 Rune Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Hard Oak Bow | 3.139 | 3.108 – 3.295 | 2.61 – 3.695 | Ranged (3.139), Hitpoints (1.044) | 55.4 | 46% / 52% | 33,589 | 104.1 | 83.7 – 135.5 | 1,132 Rune Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Hard Oak Bow | 1.527 | 1.514 – 1.603 | 1.259 – 1.785 | Ranged (1.527), Hitpoints (0.508) | 28.6 | 24% / 63% | 77,749 | 240.9 | 193.8 – 315.2 | 1,165 Rune Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Rune 2H Crossbow | 0.762 | 0.799 – 0.884 | 0.659 – 2.135 | Ranged (0.762), Strength (0.327), Hitpoints (0.362) | 25.1 | 49% / 47% | 52,804 | 163.6 | 129.6 – 213.5 | 974 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Hard Oak Bow | 1.891 | 1.871 – 1.979 | 1.558 – 2.203 | Ranged (1.891), Hitpoints (0.629) | 29.9 | 3% / 69% | 77,090 | 238.9 | 192.2 – 312.8 | 1,164 Rune Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Rune 2H Crossbow | 0.287 | 0.318 – 2.055 | 0.256 – 2.693 | Ranged (0.287), Strength (0.123), Hitpoints (0.137) | 7.1 | 6% / 53% | 73,300 | 227.2 | 176.1 – 292.1 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Hard Oak Bow | 3.039 | 3.001 – 3.156 | 2.493 – 3.533 | Ranged (3.039), Hitpoints (1.01) | 34.2 | 44% / 52% | 53,988 | 167.3 | 134.4 – 219.7 | 1,158 Rune Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Hard Oak Bow | 2.204 | 2.178 – 2.296 | 1.814 – 2.564 | Ranged (2.204), Hitpoints (0.733) | 32.5 | 38% / 59% | 55,384 | 171.6 | 137.9 – 225.1 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Rune 2H Crossbow | 0.611 | 0.674 – 2.145 | 0.547 – 2.804 | Defence (0.262), Ranged (0.611), Hitpoints (0.29) | 14.3 | 57% / 69% | 64,022 | 198.4 | 154.6 – 255.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Rune 2H Crossbow | 0.619 | 0.683 – 2.006 | 0.554 – 2.628 | Ranged (0.619), Strength (0.265), Hitpoints (0.294) | 15.9 | 59% / 51% | 61,503 | 190.6 | 148.6 – 245.5 | 984 Emerald Bolts | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Redwood Bow + Dawnsteel Arrows, Dawnsteel 2H Crossbow + Dragon Bone Bolts |

18 dòng: quái lv 61–70 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Powerful | Dawnsteel 2H Crossbow | 2.114 | 2.367 – 3.497 | 1.911 – 4.517 | Ranged (2.114), Strength (0.906), Hitpoints (1.004) | 43.1 | 72% / 51% | 54,800 | 62 | 48.4 – 79.8 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dawnsteel 2H Crossbow | 1.192 | 1.238 – 1.377 | 1.032 – 2.851 | Ranged (1.192), Strength (0.511), Hitpoints (0.566) | 25.1 | 55% / 43% | 58,121 | 65.7 | 52.4 – 85.9 | 974 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Redwood Bow | 1.786 | 1.855 – 2.068 | 1.546 – 4.203 | Ranged (1.786), Hitpoints (0.594) | 26.4 | 49% / 47% | 52,879 | 59.8 | 47.7 – 78.1 | 1,168 Dawnsteel Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dawnsteel 2H Crossbow | 1.105 | 1.15 – 1.282 | 0.955 – 2.798 | Ranged (1.105), Strength (0.473), Hitpoints (0.525) | 23.3 | 49% / 61% | 66,557 | 75.2 | 60 – 98.2 | 976 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Redwood Bow | 3.809 | 3.771 – 3.985 | 3.17 – 4.474 | Ranged (3.809), Hitpoints (1.266) | 57.1 | 48% / 47% | 47,894 | 54.1 | 43.5 – 70.4 | 1,130 Dawnsteel Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Redwood Bow | 1.855 | 1.824 – 1.932 | 1.515 – 2.151 | Ranged (1.855), Hitpoints (0.617) | 15.2 | 31% / 59% | 65,731 | 74.3 | 60.1 – 97.6 | 1,181 Dawnsteel Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Redwood Bow | 2.104 | 2.083 – 2.197 | 1.735 – 2.454 | Ranged (2.104), Hitpoints (0.7) | 27.9 | 31% / 53% | 83,309 | 94.2 | 75.8 – 123.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Redwood Bow | 1.671 | 1.738 – 1.924 | 1.445 – 4.028 | Ranged (1.671), Hitpoints (0.556) | 23.5 | 46% / 48% | 56,660 | 64.1 | 51.1 – 83.7 | 1,171 Dawnsteel Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dawnsteel 2H Crossbow | 2.26 | 2.233 – 2.361 | 1.869 – 2.627 | Ranged (2.26), Strength (0.969), Hitpoints (1.074) | 48.4 | 46% / 45% | 61,677 | 69.7 | 56 – 91.1 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Redwood Bow | 1.909 | 1.883 – 1.991 | 1.565 – 2.225 | Ranged (1.909), Hitpoints (0.635) | 20.2 | 25% / 7% | 99,584 | 112.6 | 91.1 – 147.6 | 1,175 Dawnsteel Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dawnsteel 2H Crossbow | 1.94 | 1.923 – 2.033 | 1.599 – 2.268 | Ranged (1.94), Strength (0.832), Hitpoints (0.922) | 35.6 | 36% / 68% | 97,283 | 110 | 88.3 – 144.3 | 964 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Dawnsteel 2H Crossbow | 0.547 | 0.604 – 2.482 | 0.488 – 3.223 | Defence (0.234), Ranged (0.547), Hitpoints (0.26) | 10.2 | 55% / 7% | 98,666 | 111.5 | 87.2 – 143.4 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dawnsteel 2H Crossbow | 1.915 | 1.9 – 2.014 | 1.584 – 2.242 | Ranged (1.915), Strength (0.821), Hitpoints (0.91) | 33.3 | 36% / 69% | 93,901 | 106.2 | 85.3 – 139.3 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Redwood Bow | 2.146 | 2.125 – 2.249 | 1.771 – 2.505 | Ranged (2.146), Hitpoints (0.714) | 26.5 | 29% / 67% | 98,372 | 111.2 | 89.5 – 145.4 | 1,168 Dawnsteel Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dawnsteel 2H Crossbow | 1.582 | 1.567 – 1.659 | 1.306 – 1.846 | Ranged (1.582), Strength (0.678), Hitpoints (0.751) | 25.8 | 33% / 54% | 77,875 | 88 | 70.9 – 115.1 | 974 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dawnsteel 2H Crossbow | 3.485 | 3.437 – 3.627 | 2.862 – 4.037 | Ranged (3.485), Strength (1.493), Hitpoints (1.655) | 56 | 6% / 54% | 54,509 | 61.6 | 49.5 – 80.2 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dawnsteel 2H Crossbow | 1.552 | 1.533 – 1.622 | 1.279 – 1.812 | Ranged (1.552), Strength (0.665), Hitpoints (0.737) | 23.2 | 32% / 55% | 97,974 | 110.8 | 89.3 – 145 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dawnsteel 2H Crossbow | 1.04 | 1.024 – 1.085 | 0.848 – 1.21 | Ranged (1.04), Strength (0.446), Hitpoints (0.494) | 11 | 22% / 51% | 84,066 | 95 | 76.8 – 124.5 | 989 Dragon Bone Bolts | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Raptor Bow + Dragon Arrows, Dragon 2H Crossbow + Diamond Bolts |

21 dòng: quái lv 71–80 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Long-Range | Dragon 2H Crossbow | 0.517 | 0.571 – 2.75 | 0.461 – 3.608 | Defence (0.221), Ranged (0.517), Hitpoints (0.245) | 8.5 | 59% / 51% | 71,396 | 80.7 | 63.1 – 103.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dragon 2H Crossbow | 3.029 | 3.001 – 3.183 | 2.51 – 3.547 | Ranged (3.029), Strength (1.298), Hitpoints (1.439) | 46.9 | 55% / 41% | 57,948 | 65.5 | 52.6 – 85.7 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dragon 2H Crossbow | 4.372 | 4.325 – 4.572 | 3.633 – 5.105 | Ranged (4.372), Strength (1.874), Hitpoints (2.077) | 63.9 | 66% / 46% | 47,482 | 53.7 | 43.2 – 69.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Raptor Bow | 3.703 | 3.655 – 3.848 | 3.037 – 4.295 | Ranged (3.703), Hitpoints (1.231) | 35.8 | 48% / 49% | 74,557 | 84.3 | 67.7 – 110.6 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dragon 2H Crossbow | 4.315 | 4.267 – 4.515 | 3.591 – 5.023 | Ranged (4.315), Strength (1.849), Hitpoints (2.05) | 56.6 | 66% / 47% | 50,042 | 56.6 | 45.5 – 73.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dragon 2H Crossbow | 2.459 | 2.429 – 2.567 | 2.026 – 2.858 | Ranged (2.459), Strength (1.054), Hitpoints (1.168) | 34.7 | 44% / 49% | 93,937 | 106.2 | 85.3 – 139.4 | 965 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dragon 2H Crossbow | 4.283 | 4.221 – 4.45 | 3.508 – 4.955 | Ranged (4.283), Strength (1.836), Hitpoints (2.035) | 44.1 | 65% / 48% | 53,219 | 60.2 | 48.3 – 78.8 | 955 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Dragon 2H Crossbow | 0.095 | 0.105 – 2.227 | 0.084 – 2.933 | Defence (0.041), Ranged (0.095), Hitpoints (0.045) | 0.6 | 53% / 6% | 74,602 | 84.3 | 67.8 – 109.7 | 999 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Raptor Bow | 3.329 | 3.292 – 3.476 | 2.743 – 3.878 | Ranged (3.329), Hitpoints (1.107) | 30.3 | 36% / 56% | 74,023 | 83.7 | 67.3 – 109.6 | 1,163 Dragon Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dragon 2H Crossbow | 3.386 | 3.322 – 3.518 | 2.761 – 3.922 | Ranged (3.386), Strength (1.451), Hitpoints (1.608) | 11.6 | 55% / 62% | 71,562 | 80.9 | 65.4 – 106 | 988 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Dragon 2H Crossbow | 2.006 | 1.979 – 2.093 | 1.641 – 2.334 | Defence (0.86), Ranged (2.006), Hitpoints (0.953) | 19.8 | 33% / 7% | 114,896 | 129.9 | 105.1 – 170.3 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Raptor Bow | 3.969 | 3.929 – 4.151 | 3.282 – 4.61 | Ranged (3.969), Hitpoints (1.32) | 44.6 | 48% / 68% | 111,925 | 126.5 | 101.6 – 165.6 | 1,145 Dragon Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Raptor Bow | 1.475 | 1.536 – 1.698 | 1.27 – 3.311 | Ranged (1.475), Hitpoints (0.49) | 14.3 | 34% / 58% | 86,681 | 98 | 79 – 127.9 | 1,182 Dragon Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dragon 2H Crossbow | 4.29 | 4.243 – 4.485 | 3.551 – 4.985 | Ranged (4.29), Strength (1.839), Hitpoints (2.038) | 48 | 67% / 57% | 111,219 | 125.7 | 101 – 164.3 | 951 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Dragon 2H Crossbow | 0.01 | 0.011 – 2.197 | 0.009 – 2.888 | Defence (0.004), Ranged (0.01), Hitpoints (0.005) | 0.1 | 51% / 58% | 125,298 | 141.7 | 113.9 – 184.7 | 1,000 Diamond Bolts | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Raptor Bow | 1.667 | 1.736 – 1.917 | 1.437 – 3.813 | Ranged (1.667), Hitpoints (0.554) | 16.7 | 39% / 55% | 75,667 | 85.5 | 68.7 – 111.7 | 1,180 Dragon Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dragon 2H Crossbow | 2.285 | 2.513 – 3.159 | 2.047 – 4.113 | Ranged (2.285), Strength (0.979), Hitpoints (1.085) | 33 | 62% / 67% | 99,085 | 112 | 89.4 – 145.5 | 966 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Raptor Bow | 2.358 | 2.329 – 2.458 | 1.933 – 2.749 | Ranged (2.358), Hitpoints (0.784) | 24.1 | 31% / 54% | 86,030 | 97.3 | 78.4 – 127.3 | 1,170 Dragon Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Raptor Bow | 2.767 | 2.729 – 2.885 | 2.261 – 3.213 | Ranged (2.767), Hitpoints (0.92) | 16.6 | 32% / 6% | 105,119 | 118.8 | 96.1 – 156 | 1,180 Dragon Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dragon 2H Crossbow | 1.883 | 1.857 – 1.963 | 1.538 – 2.187 | Ranged (1.883), Strength (0.807), Hitpoints (0.894) | 16.1 | 32% / 71% | 125,430 | 141.8 | 114.7 – 186.2 | 984 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dragon 2H Crossbow | 1.997 | 1.966 – 2.082 | 1.632 – 2.319 | Ranged (1.997), Strength (0.856), Hitpoints (0.948) | 17.1 | 37% / 8% | 178,654 | 202 | 163.4 – 265.1 | 983 Diamond Bolts | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Griffin 2H Crossbow + Jadestone Bolts |

23 dòng: quái lv 81–90 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Accurate | Black Dragon Bow | 2.952 | 3.259 – 5.051 | 2.645 – 6.595 | Ranged (2.952), Hitpoints (0.982) | 28.9 | 61% / 62% | 114,395 | 123.3 | 97.5 – 159.5 | 1,165 Spectre Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Black Dragon Bow | 2.761 | 2.875 – 3.159 | 2.38 – 5.329 | Ranged (2.761), Hitpoints (0.918) | 16.6 | 46% / 56% | 30,629 | 33 | 26.6 – 43.1 | 1,180 Spectre Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Griffin 2H Crossbow | 5.218 | 5.168 – 5.473 | 4.336 – 6.071 | Defence (2.236), Ranged (5.218), Hitpoints (2.478) | 53.7 | 73% / 7% | 141,850 | 152.9 | 122.9 – 199.3 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | Black Dragon Bow | 3.876 | 3.824 – 4.023 | 3.165 – 4.497 | Ranged (3.876), Hitpoints (1.289) | 29.1 | 44% / 5% | 118,326 | 127.5 | 102.6 – 166.9 | 1,164 Spectre Arrows | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Griffin 2H Crossbow | 0.653 | 0.721 – 3.097 | 0.581 – 4.037 | Defence (0.28), Ranged (0.653), Hitpoints (0.31) | 6.7 | 55% / 54% | 96,932 | 104.5 | 82.8 – 135.1 | 993 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Black Dragon Bow | 4.094 | 4.036 – 4.251 | 3.34 – 4.748 | Ranged (4.094), Hitpoints (1.361) | 26.3 | 48% / 56% | 117,247 | 126.4 | 101.7 – 165.2 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Griffin 2H Crossbow | 1.171 | 1.338 – 2.229 | 1.076 – 3.02 | Ranged (1.171), Strength (0.502), Hitpoints (0.556) | 4.2 | 53% / 58% | 126,514 | 136.3 | 109.8 – 178.1 | 996 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Black Dragon Bow | 2.533 | 2.612 – 2.873 | 2.175 – 4.112 | Ranged (2.533), Hitpoints (0.842) | 8.3 | 4% / 64% | 117,899 | 127.1 | 102.5 – 166.1 | 1,190 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Black Dragon Bow | 2.493 | 2.593 – 2.87 | 2.156 – 5.971 | Ranged (2.493), Hitpoints (0.829) | 23.4 | 53% / 5% | 85,640 | 92.3 | 73.7 – 120.6 | 1,171 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Black Dragon Bow | 6.147 | 6.06 – 6.387 | 5.043 – 7.127 | Ranged (6.147), Hitpoints (2.044) | 39.5 | 59% / 57% | 123,469 | 133.1 | 106.8 – 174.3 | 1,152 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Accurate | Black Dragon Bow | 2.696 | 2.652 – 2.808 | 2.203 – 3.128 | Ranged (2.696), Hitpoints (0.896) | 16.4 | 28% / 72% | 145,268 | 156.6 | 126.6 – 205.6 | 1,180 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Griffin 2H Crossbow | 5.182 | 5.116 – 5.395 | 4.248 – 6.007 | Ranged (5.182), Strength (2.221), Hitpoints (2.461) | 43.5 | 73% / 7% | 163,538 | 176.2 | 141.5 – 230.7 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | Black Dragon Bow | 2.657 | 2.614 – 2.768 | 2.171 – 3.083 | Ranged (2.657), Hitpoints (0.883) | 16.2 | 31% / 58% | 120,140 | 129.5 | 104.7 – 170 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Griffin 2H Crossbow | 4.461 | 4.402 – 4.638 | 3.66 – 5.172 | Ranged (4.461), Strength (1.912), Hitpoints (2.119) | 37 | 57% / 58% | 105,992 | 114.2 | 91.7 – 149.8 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Black Dragon Bow | 3.654 | 3.597 – 3.809 | 2.985 – 4.239 | Ranged (3.654), Hitpoints (1.215) | 19.9 | 44% / 59% | 128,863 | 138.9 | 112.3 – 182.1 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Griffin 2H Crossbow | 2.04 | 2.007 – 2.125 | 1.666 – 2.367 | Ranged (2.04), Strength (0.874), Hitpoints (0.969) | 15.4 | 31% / 55% | 129,984 | 140.1 | 113.3 – 184 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Black Dragon Bow | 2.446 | 2.404 – 2.546 | 1.995 – 2.835 | Ranged (2.446), Hitpoints (0.813) | 12.6 | 26% / 74% | 153,931 | 165.9 | 134.1 – 217.5 | 1,185 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Griffin 2H Crossbow | 1.93 | 1.903 – 2.011 | 1.575 – 2.243 | Ranged (1.93), Strength (0.827), Hitpoints (0.917) | 12.7 | 31% / 56% | 135,590 | 146.1 | 118.1 – 191.6 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Griffin 2H Crossbow | 2.417 | 2.378 – 2.519 | 1.974 – 2.804 | Ranged (2.417), Strength (1.036), Hitpoints (1.148) | 19.8 | 37% / 51% | 128,687 | 138.7 | 112.2 – 181.8 | 980 Jadestone Bolts | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Griffin 2H Crossbow | 2.174 | 2.138 – 2.263 | 1.775 – 2.522 | Ranged (2.174), Strength (0.932), Hitpoints (1.033) | 14.3 | 31% / 72% | 161,505 | 174.1 | 140.7 – 228.4 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Griffin 2H Crossbow | 4.168 | 4.098 – 4.327 | 3.4 – 4.822 | Ranged (4.168), Strength (1.786), Hitpoints (1.98) | 27.5 | 54% / 6% | 124,530 | 134.2 | 108 – 175.5 | 972 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Black Dragon Bow | 2.818 | 2.78 – 2.937 | 2.302 – 3.271 | Ranged (2.818), Hitpoints (0.937) | 15.7 | 31% / 67% | 145,980 | 157.3 | 127.2 – 206.7 | 1,181 Spectre Arrows | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Black Dragon Bow | 2.053 | 2.011 – 2.126 | 1.667 – 2.382 | Ranged (2.053), Hitpoints (0.682) | 2.8 | 23% / 78% | 159,876 | 172.3 | 138.9 – 225.2 | 1,197 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP).

| Style | Giáp | Vũ khí |
|---|---|---|
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Storm Lynx 2H Crossbow + Jadestone Bolts |

26 dòng: quái lv 91–99 × style, stance cho Ranged XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Accurate | Black Dragon Bow | 5.342 | 5.27 – 5.544 | 4.357 – 6.189 | Ranged (5.342), Hitpoints (1.776) | 28.6 | 5% / 52% | 105,557 | 67.9 | 54.6 – 88.8 | 1,165 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Storm Lynx 2H Crossbow | 2.822 | 2.793 – 2.954 | 2.327 – 3.298 | Ranged (2.822), Strength (1.21), Hitpoints (1.341) | 21.6 | 41% / 46% | 119,666 | 76.9 | 62.1 – 100.8 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Storm Lynx 2H Crossbow | 4.491 | 4.41 – 4.671 | 3.668 – 5.21 | Ranged (4.491), Strength (1.925), Hitpoints (2.133) | 15.6 | 55% / 63% | 112,053 | 72 | 58.3 – 94.6 | 984 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Storm Lynx 2H Crossbow | 3.312 | 3.264 – 3.441 | 2.703 – 3.842 | Ranged (3.312), Strength (1.419), Hitpoints (1.573) | 24.3 | 48% / 46% | 120,936 | 77.8 | 62.6 – 101.7 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Storm Lynx 2H Crossbow | 2.561 | 2.535 – 2.682 | 2.113 – 2.992 | Ranged (2.561), Strength (1.098), Hitpoints (1.217) | 22.2 | 33% / 7% | 199,378 | 128.2 | 103.5 – 167.9 | 977 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Storm Lynx 2H Crossbow | 0 | 0 – 2.336 | 0 – 3.064 | Ranged (0), Strength (0), Hitpoints (0) | — | 41% / 64% |  |  | 63.9 – 106.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.633 | 0.7 – 1.803 | 0.563 – 2.387 | Defence (0.271), Ranged (0.633), Hitpoints (0.301) | 4.9 | 31% / 57% | 126,453 | 81.3 | 65.5 – 106 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Black Dragon Bow | 2.594 | 2.546 – 2.699 | 2.109 – 3.009 | Ranged (2.594), Hitpoints (0.863) | 5.6 | 26% / 73% | 141,223 | 90.8 | 73.3 – 118.8 | 1,193 Spectre Arrows | 0 | Storm Valley |
| Storm Elemental | 92 | Accurate | Black Dragon Bow | 4.433 | 4.378 – 4.604 | 3.62 – 5.142 | Ranged (4.433), Hitpoints (1.474) | 25.6 | 41% / 58% | 89,467 | 57.5 | 46.3 – 75.2 | 1,169 Spectre Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Black Dragon Bow | 2.781 | 2.743 – 2.899 | 2.273 – 3.23 | Ranged (2.781), Hitpoints (0.925) | 16.9 | 31% / 57% | 144,767 | 93.1 | 75.3 – 122.2 | 1,179 Spectre Arrows | 0 | Storm Valley |
| Storm Lynx | 92 | Accurate | Black Dragon Bow | 2.731 | 2.693 – 2.848 | 2.232 – 3.172 | Ranged (2.731), Hitpoints (0.908) | 17.6 | 27% / 72% | 156,902 | 100.9 | 81.6 – 132.4 | 1,178 Spectre Arrows | 0 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Black Dragon Bow | 2.606 | 2.571 – 2.716 | 2.128 – 3.027 | Ranged (2.606), Hitpoints (0.866) | 15 | 26% / 69% | 176,922 | 113.7 | 92 – 149.3 | 1,182 Spectre Arrows | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Black Dragon Bow | 3.844 | 3.778 – 3.999 | 3.138 – 4.46 | Ranged (3.844), Hitpoints (1.278) | 22.8 | 43% / 59% | 132,255 | 85 | 68.6 – 111.3 | 1,172 Spectre Arrows | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Storm Lynx 2H Crossbow | 2.305 | 2.28 – 2.411 | 1.899 – 2.694 | Ranged (2.305), Strength (0.988), Hitpoints (1.095) | 20.4 | 33% / 53% | 120,644 | 77.6 | 62.7 – 101.7 | 979 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Storm Lynx 2H Crossbow | 2.112 | 2.343 – 3.862 | 1.892 – 5.084 | Defence (0.905), Ranged (2.112), Hitpoints (1.003) | 21.7 | 59% / 69% | 134,621 | 86.5 | 68.7 – 112.4 | 978 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Storm Lynx 2H Crossbow | 2.442 | 2.699 – 4.64 | 2.188 – 6.027 | Defence (1.047), Ranged (2.442), Hitpoints (1.16) | 24.5 | 64% / 53% | 95,003 | 61.1 | 48.3 – 79 | 975 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Black Dragon Bow | 4.296 | 4.232 – 4.463 | 3.506 – 4.981 | Ranged (4.296), Hitpoints (1.428) | 24.3 | 4% / 6% | 139,930 | 90 | 72.5 – 117.7 | 1,170 Spectre Arrows | 0 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Black Dragon Bow | 3.682 | 3.613 – 3.829 | 3.004 – 4.268 | Ranged (3.682), Hitpoints (1.224) | 13 | 42% / 58% | 120,474 | 77.5 | 62.6 – 101.6 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.062 | 1.171 – 3.439 | 0.947 – 4.487 | Defence (0.455), Ranged (1.062), Hitpoints (0.504) | 10.3 | 59% / 54% | 114,808 | 73.8 | 58.5 – 95.5 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Storm Lynx 2H Crossbow | 1.483 | 1.636 – 4.002 | 1.327 – 5.227 | Ranged (1.483), Strength (0.636), Hitpoints (0.705) | 14 | 61% / 68% | 133,959 | 86.1 | 68 – 111.6 | 986 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.899 | 2.094 – 4.508 | 1.701 – 5.896 | Defence (0.814), Ranged (1.899), Hitpoints (0.902) | 16.5 | 63% / 54% | 79,502 | 51.1 | 40.3 – 66.3 | 983 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Storm Lynx 2H Crossbow | 2.233 | 2.195 – 2.322 | 1.821 – 2.587 | Ranged (2.233), Strength (0.957), Hitpoints (1.061) | 11.6 | 32% / 55% | 144,973 | 93.2 | 75.3 – 122.1 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | Storm Lynx 2H Crossbow | 4.62 | 4.566 – 4.815 | 3.789 – 5.384 | Ranged (4.62), Strength (1.98), Hitpoints (2.195) | 28.3 | 56% / 59% | 132,069 | 84.9 | 68.3 – 111.1 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Black Dragon Bow | 2.494 | 2.452 – 2.591 | 2.032 – 2.888 | Ranged (2.494), Hitpoints (0.829) | 10.4 | 26% / 7% | 137,831 | 88.6 | 71.6 – 116 | 1,187 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Storm Lynx 2H Crossbow | 4.67 | 4.6 – 4.858 | 3.813 – 5.418 | Ranged (4.67), Strength (2.002), Hitpoints (2.218) | 23.1 | 55% / 6% | 117,304 | 75.4 | 60.8 – 98.7 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Black Dragon Bow | 3.548 | 3.47 – 3.67 | 2.88 – 4.111 | Ranged (3.548), Hitpoints (1.18) | 1.7 | 34% / 67% | 81,190 | 52.2 | 42.1 – 68.2 | 1,198 Spectre Arrows | 0 | Kraken's Domain (dungeon) |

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
| Ranged Initiate | 0% |  |
| Apprentice Ranger | 5% | +10% Ranged XP |
| Journeyman Ranger | 10% | +8% Accurate Attack Bonus; +8% Powerful Attack Bonus; +8% Long-Range Attack Bonus |
| Skilled Ranger | 20% | +8% Ammo Preservation chance |
| Veteran Ranger | 40% | Another bonus coming soon; +10% Ranged XP |
| Prime Ranger | 65% | Coming Soon |
| Expert Ranger | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 36 |
| Easy | 2 | 39 |
| Adept | 3 | 43 |
| Intermediate | 5 | 33 |
| Hard | 8 | 33 |
| Expert | 12 | 3 |
| **Tổng** |  | 187 |


### Danh sách task

#### Novice (36 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 10 |
| 2 | Combat Kill Enemy ×100 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Magic] |
| 3 | Combat Kill Enemy ×90 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Magic] |
| 4 | Combat Kill Enemy ×80 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Magic] |
| 5 | Combat Kill Enemy ×70 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Magic] |
| 6 | Combat Kill Enemy ×70 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Magic] |
| 7 | Combat Kill Enemy ×60 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Magic] |
| 8 | Combat Kill Enemy ×50 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Magic] |
| 9 | Combat Kill Enemy ×50 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Magic] |
| 10 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Magic] |
| 11 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Magic] |
| 12 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Magic] |
| 13 | Combat Kill Enemy ×100 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Ranged] |
| 14 | Combat Kill Enemy ×80 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Ranged] |
| 15 | Combat Kill Enemy ×80 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Ranged] |
| 16 | Combat Kill Enemy ×60 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Ranged] |
| 17 | Combat Kill Enemy ×50 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Ranged] |
| 18 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Ranged] |
| 19 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Ranged] |
| 20 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Ranged] |
| 21 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Ranged] |
| 22 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Ranged] |
| 23 | Combat Kill Enemy ×20 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Ranged] |
| 24 | Combat Kill Enemy ×100 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Melee] |
| 25 | Combat Kill Enemy ×80 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Melee] |
| 26 | Combat Kill Enemy ×60 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Melee] |
| 27 | Combat Kill Enemy ×60 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Melee] |
| 28 | Combat Kill Enemy ×50 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Melee] |
| 29 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Melee] |
| 30 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Melee] |
| 31 | Combat Kill Enemy ×40 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Melee] |
| 32 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Melee] |
| 33 | Combat Kill Enemy ×30 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Melee] |
| 34 | Combat Kill Enemy ×20 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Melee] |
| 35 | Combat Kill Enemy ×1 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Ranged) |
| 36 | Khi: Đang trang bị Amulet of Ranged |


#### Easy (39 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 30 |
| 2 | Combat Kill Enemy ×700 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Magic] |
| 3 | Combat Kill Enemy ×600 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Magic] |
| 4 | Combat Kill Enemy ×500 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Magic] |
| 5 | Combat Kill Enemy ×500 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Magic] |
| 6 | Combat Kill Enemy ×500 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Magic] |
| 7 | Combat Kill Enemy ×400 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Magic] |
| 8 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Magic] |
| 9 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Magic] |
| 10 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Magic] |
| 11 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Magic] |
| 12 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Magic] |
| 13 | Combat Kill Enemy ×700 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Ranged] |
| 14 | Combat Kill Enemy ×600 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Ranged] |
| 15 | Combat Kill Enemy ×500 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Ranged] |
| 16 | Combat Kill Enemy ×400 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Ranged] |
| 17 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Ranged] |
| 18 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Ranged] |
| 19 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Ranged] |
| 20 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Ranged] |
| 21 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Ranged] |
| 22 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Ranged] |
| 23 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Ranged] |
| 24 | Combat Kill Enemy ×800 (Player Combat Style: Ranged) [Quái combat lv 1–9; Dùng style Melee] |
| 25 | Combat Kill Enemy ×600 (Player Combat Style: Ranged) [Quái combat lv 10–19; Dùng style Melee] |
| 26 | Combat Kill Enemy ×500 (Player Combat Style: Ranged) [Quái combat lv 20–29; Dùng style Melee] |
| 27 | Combat Kill Enemy ×400 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Melee] |
| 28 | Combat Kill Enemy ×400 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Melee] |
| 29 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Melee] |
| 30 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Melee] |
| 31 | Combat Kill Enemy ×300 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Melee] |
| 32 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Melee] |
| 33 | Combat Kill Enemy ×200 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Melee] |
| 34 | Combat Kill Enemy ×100 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Melee] |
| 35 | Combat Kill Enemy ×60 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Ranged) |
| 36 | Combat Kill Enemy ×1 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Ranged) |
| 37 | Combat Kill Enemy ×1 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Ranged) |
| 38 | Combat Kill Enemy ×12 (Enemy: Ghelbak, the Hob Chief, Player Combat Style: Ranged) |
| 39 | Combat Kill Enemy ×1 (Enemy: Sand Wurm, Player Combat Style: Ranged) |


#### Adept (43 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 60 |
| 2 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Magic] |
| 3 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Magic] |
| 4 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Magic] |
| 5 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Magic] |
| 6 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Magic] |
| 7 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Magic] |
| 8 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Magic] |
| 9 | Combat Kill Enemy ×900 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Magic] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Ranged] |
| 14 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Ranged] |
| 15 | Combat Kill Enemy ×800 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Ranged] |
| 16 | Combat Kill Enemy ×800 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Ranged] |
| 17 | Combat Kill Enemy ×700 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Ranged] |
| 18 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 30–39; Dùng style Melee] |
| 19 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 40–49; Dùng style Melee] |
| 20 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 50–59; Dùng style Melee] |
| 21 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 60–69; Dùng style Melee] |
| 22 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Melee] |
| 23 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Melee] |
| 24 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Melee] |
| 25 | Combat Kill Enemy ×600 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Melee] |
| 26 | Combat Kill Enemy Time ×1 (Enemy: Morgis, the Grave Corruptor, trong 1.09m) |
| 27 | Combat Kill Enemy ×40 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Ranged) |
| 28 | Combat Kill Enemy Time ×1 (Enemy: Qazarak, the Shiftsand Guardian, trong 1.27m) |
| 29 | Combat Kill Enemy ×30 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Ranged) |
| 30 | Combat Kill Enemy Time ×1 (Enemy: Mesmeris, the Slumbering Princess, trong 1.55m) |
| 31 | Combat Kill Enemy ×1 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Ranged) |
| 32 | Combat Kill Enemy Time ×1 (Enemy: Kraken, the Drowned Overlord, trong 3.73m) |
| 33 | Combat Kill Enemy ×80 (Enemy: Ghelbak, the Hob Chief, Player Combat Style: Ranged) |
| 34 | Combat Kill Enemy ×8 (Enemy: Sand Wurm, Player Combat Style: Ranged) |
| 35 | Combat Kill Enemy ×1 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Ranged) |
| 36 | Combat Kill Enemy ×1 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Ranged) |
| 37 | Combat Kill Enemy ×1 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Ranged) |
| 38 | Khi: Đang trang bị Elite Amulet of Ranged |
| 39 | Khi: Đang trang bị Pestilence Ring |
| 40 | Khi: Đang trang bị Toxic Strikes Bow |
| 41 | Khi: Đang trang bị Spider Silk Vambraces |
| 42 | Khi: Đang trang bị Spider Silk Boots |
| 43 | Khi: Đang trang bị Venom Queen Body |


#### Intermediate (33 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 80 |
| 2 | Combat Kill Enemy ×3,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Magic] |
| 3 | Combat Kill Enemy ×3,000 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Magic] |
| 4 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Magic] |
| 5 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Magic] |
| 6 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×3,000 (Player Combat Style: Ranged) [Quái combat lv 70–79; Dùng style Melee] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 80–89; Dùng style Melee] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Melee] |
| 13 | Combat Kill Enemy ×1,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Melee] |
| 14 | Combat Kill Enemy Time ×1 (Enemy: Morgis, the Grave Corruptor, trong 29.88s) |
| 15 | Combat Kill Enemy ×240 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Ranged) |
| 16 | Combat Kill Enemy Time ×1 (Enemy: Qazarak, the Shiftsand Guardian, trong 46.17s) |
| 17 | Combat Kill Enemy ×160 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Ranged) |
| 18 | Combat Kill Enemy Time ×1 (Enemy: Mesmeris, the Slumbering Princess, trong 1.16m) |
| 19 | Combat Kill Enemy ×24 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Ranged) |
| 20 | Combat Kill Enemy Time ×1 (Enemy: Kraken, the Drowned Overlord, trong 3.23m) |
| 21 | Combat Kill Enemy ×40 (Enemy: Sand Wurm, Player Combat Style: Ranged) |
| 22 | Combat Kill Enemy ×120 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Ranged) |
| 23 | Combat Kill Enemy ×80 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Ranged) |
| 24 | Combat Kill Enemy ×40 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Ranged) |
| 25 | Khi: Đang trang bị Infectious 2H Crossbow |
| 26 | Khi: Đang trang bị Harpy Boots |
| 27 | Khi: Đang trang bị Bandit Bow |
| 28 | Khi: Đang trang bị Rock Barrage Gloves |
| 29 | Khi: Đang trang bị Phantasm Crossbow |
| 30 | Khi: Đang trang bị Reslinger 2H Crossbow |
| 31 | Khi: Đang trang bị Steam Shooter Crossbow |
| 32 | Khi: Đang trang bị Sand Trap Net |
| 33 | Khi: Đang trang bị Sand Toss Gloves |


#### Hard (33 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 92 |
| 2 | Combat Kill Enemy ×6,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Magic] |
| 3 | Combat Kill Enemy ×6,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Magic] |
| 4 | Combat Kill Enemy ×5,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×4,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×6,000 (Player Combat Style: Ranged) [Quái combat lv 90–94; Dùng style Melee] |
| 7 | Combat Kill Enemy ×4,000 (Player Combat Style: Ranged) [Quái combat lv 94–99; Dùng style Melee] |
| 8 | Combat Kill Enemy Time ×1 (Enemy: Morgis, the Grave Corruptor, trong 21.02s) |
| 9 | Combat Kill Enemy ×400 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Ranged) |
| 10 | Combat Kill Enemy Time ×1 (Enemy: Qazarak, the Shiftsand Guardian, trong 41.22s) |
| 11 | Combat Kill Enemy ×360 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Ranged) |
| 12 | Combat Kill Enemy Time ×1 (Enemy: Mesmeris, the Slumbering Princess, trong 45.14s) |
| 13 | Combat Kill Enemy ×120 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Ranged) |
| 14 | Combat Kill Enemy Time ×1 (Enemy: Kraken, the Drowned Overlord, trong 2.78m) |
| 15 | Combat Kill Enemy ×400 (Enemy: Zuraxa, the Brood Mother, Player Combat Style: Ranged) |
| 16 | Combat Kill Enemy ×240 (Enemy: Eraxi, the Blighted Scar, Player Combat Style: Ranged) |
| 17 | Combat Kill Enemy ×200 (Enemy: Magmor, the Molten Behemoth, Player Combat Style: Ranged) |
| 18 | Khi: Đang trang bị Nightwing Cloak |
| 19 | Khi: Đang trang bị Starblight Crossbow |
| 20 | Khi: Đang trang bị Starblighted Vambraces |
| 21 | Khi: Đang trang bị Blood Volley Bow |
| 22 | Khi: Đang trang bị Blood Cowl |
| 23 | Khi: Đang trang bị Blood Body |
| 24 | Khi: Đang trang bị Blood Chaps |
| 25 | Khi: Đang trang bị Kelsarin Bow |
| 26 | Khi: Đang trang bị Kelsarin Javelin |
| 27 | Khi: Đang trang bị Storm Dragonhide Vambraces |
| 28 | Khi: Đang trang bị Psychic Blast Crossbow |
| 29 | Khi: Đang trang bị Drowned Vambraces |
| 30 | Khi: Đang trang bị Drowned Cowl |
| 31 | Khi: Đang trang bị Drowned Body |
| 32 | Khi: Đang trang bị Drowned Chaps |
| 33 | Khi: Đang trang bị Dracolith Spitfire Amulet |


#### Expert (3 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Ranged 99 |
| 2 | Combat Kill Enemy ×240 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Ranged) |
| 3 | Đạt: Có pet Sparrow |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Sparrow |  | Ngẫu nhiên khi nhận XP Ranged (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% Ammo Preservation chance |


## Shop liên quan

### Purchase ở mục khác yêu cầu level Ranged (2)

| Lv | Tên |
|---|---|
| 10 | Battle Loadout |
| 15 | Pebble Sling |

Chi tiết: [shop](../shop/README.md).


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Ranged (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Trang bị**: Leather Body, Leather Boots, Leather Chaps, Leather Cowl, Leather Shield, Leather Vambraces, Normal Bow, Stone Arrows |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Syllia |
| 10 | **Shop**: Battle Loadout<br>**Trang bị**: Copper Arrows, Copper Javelin, Oak Boomerang, Oak Bow |
| 15 | **Shop**: Pebble Sling |
| 20 | **Astrology node**: Syllia A2, Syllia B2<br>**Trang bị**: Hard Leather Body, Hard Leather Boots, Hard Leather Chaps, Hard Leather Cowl, Hard Leather Shield, Hard Leather Vambraces, Iron 2H Crossbow, Iron Arrows, Iron Crossbow, Iron Javelin, Topaz Bolts, Willow Boomerang, Willow Bow |
| 25 | **Trang bị**: Silver Emerald Amulet |
| 30 | **Nâng cấp item**: Stinger Arrow<br>**Trang bị**: Maple Boomerang, Maple Bow, Sapphire Bolts, Steel 2H Crossbow, Steel Arrows, Steel Crossbow, Steel Javelin, Studded Leather Body, Studded Leather Boots, Studded Leather Chaps, Studded Leather Cowl, Studded Leather Shield, Studded Leather Vambraces |
| 35 | **Trang bị**: Gold Emerald Ring, Stinger Arrow |
| 40 | **Trang bị**: Chainmail Body, Chainmail Body (u), Chainmail Boots, Chainmail Boots (u), Chainmail Chaps, Chainmail Chaps (u), Chainmail Cowl, Chainmail Cowl (u), Chainmail Shield, Chainmail Vambraces, Mithril 2H Crossbow, Mithril 2H Throw Hammer, Mithril Arrows, Mithril Crossbow, Mithril Javelin, Pestilence Ring, Ruby Bolts, Silver Emerald Ring, Yew Boomerang, Yew Bow |
| 42 | **Trang bị**: Siltspinner Coif |
| 45 | **Trang bị**: Bone Arrow, Bone Bolts, Sea Griffin Arrow, Spider Silk Boots, Spider Silk Vambraces, Toxic Strikes Bow, Venom Queen Body |
| 50 | **Astrology node**: Syllia A3, Syllia B3<br>**Distraction**: Distracting Archery<br>**Trang bị**: Adamant 2H Crossbow, Adamant 2H Throw Hammer, Adamant Arrows, Adamant Crossbow, Adamant Javelin, Elk Leather Body, Elk Leather Body (u), Elk Leather Boots, Elk Leather Boots (u), Elk Leather Chaps, Elk Leather Chaps (u), Elk Leather Cowl, Elk Leather Cowl (u), Elk Leather Shield, Elk Leather Vambraces, Gold Emerald Amulet, Magic Boomerang, Magic Bow |
| 52 | **Trang bị**: Harpy Boots, Infectious 2H Crossbow, Silt Javelin |
| 53 | **Trang bị**: Bandit Bow |
| 55 | **Nâng cấp item**: Blackstone Bolts<br>**Trang bị**: Black Fang Arrow, Black Fang Bolts, Blackstone Bolts, Harpy 2H Crossbow, Harpy Bow, Harpy Crossbow |
| 56 | **Trang bị**: Gull Wing Bow |
| 60 | **Trang bị**: Dragonbone Offhand Glaive, Emerald Bolts, Hard Elk Leather Body, Hard Elk Leather Body (u), Hard Elk Leather Boots, Hard Elk Leather Boots (u), Hard Elk Leather Chaps, Hard Elk Leather Chaps (u), Hard Elk Leather Cowl, Hard Elk Leather Cowl (u), Hard Elk Leather Shield, Hard Elk Leather Vambraces, Hard Oak Boomerang, Hard Oak Bow, Rock Barrage Gloves, Rune 2H Crossbow, Rune 2H Throw Hammer, Rune Arrows, Rune Crossbow, Rune Javelin |
| 62 | **Trang bị**: Phantasm Crossbow |
| 63 | **Trang bị**: Reslinger 2H Crossbow |
| 65 | **Trang bị**: Dragon Bone Arrow, Dragon Bone Bolts, Sand Toss Gloves, Sand Trap Net, Steam Shooter Crossbow |
| 70 | **Trang bị**: Dawnsteel 2H Crossbow, Dawnsteel 2H Throw Hammer, Dawnsteel Arrows, Dawnsteel Crossbow, Dawnsteel Javelin, Redwood Boomerang, Redwood Bow, Studded Elk Leather Body, Studded Elk Leather Body (u), Studded Elk Leather Boots, Studded Elk Leather Boots (u), Studded Elk Leather Chaps, Studded Elk Leather Chaps (u), Studded Elk Leather Cowl, Studded Elk Leather Cowl (u), Studded Elk Leather Shield, Studded Elk Leather Vambraces |
| 72 | **Trang bị**: Raptor 2H Crossbow, Raptor Bow, Raptor Crossbow |
| 75 | **Trang bị**: Meteorite Bow, Meteorite Javelin, Silver Jadestone Ring |
| 80 | **Astrology node**: Syllia A4, Syllia B4<br>**Trang bị**: Black Opal Bolts, Caribou Leather Body, Caribou Leather Body (u), Caribou Leather Boots, Caribou Leather Boots (u), Caribou Leather Chaps, Caribou Leather Chaps (u), Caribou Leather Cowl, Caribou Leather Cowl (u), Caribou Leather Shield, Caribou Leather Vambraces, Diamond Bolts, Dragon 2H Crossbow, Dragon 2H Throw Hammer, Dragon Arrows, Dragon Crossbow, Dragon Javelin, Nightwing Cloak, Starblight Crossbow, Starblighted Vambraces |
| 83 | **Trang bị**: Griffin 2H Crossbow, Griffin Bow, Griffin Crossbow |
| 85 | **Trang bị**: Fin Belra Ring, Griffin Vambraces, Spectre Arrows, Spectre Bolts, Wind Ripper Bow |
| 88 | **Trang bị**: Black Dragon Boots, Black Dragon Bow |
| 90 | **Trang bị**: Blood Body, Blood Chaps, Blood Cowl, Blood Volley Bow, Dracolith Spitfire Amulet, Jadestone Bolts, Refined Meteorite Bow, Refined Meteorite Javelin |
| 92 | **Trang bị**: Kelsarin Bow, Kelsarin Javelin, Storm Dragonhide Vambraces, Storm Lynx 2H Crossbow |
| 95 | **Trang bị**: Drowned Body, Drowned Chaps, Drowned Cowl, Drowned Vambraces, Psychic Blast Crossbow |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Include ammunition replacement

Select a Ranged XP stance and confirm the weapon required ammo type. Accuracy, attack interval, enemy defense and consumable use jointly determine training. Budget the Fletching and gathering time needed to replace ammunition. Compare armor by its relevant ranged attack bonuses and protection for the target.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Ranged Rank 2: +10% XP gained. Ranged Rank 5: +10% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
