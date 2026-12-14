# Slayer

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Arya

Choose an accessible Slayer master and check assignment conditions and area access. Build equipment and food around the assigned target, then retain loot used for future upgrades. General combat damage XP is not a Slayer task completion rate. Compare the full assignment, travel and supply cycle when deciding between tasks.

## Liên quan trong data

Nhận task từ Slayer Master để săn quái, thưởng Slayer Coins.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [slayer](../combat/slayer.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Slayer Master (10)

| Master | Khu vực | Yêu cầu | Độ dài task | Reroll |
|---|---|---|---|---|
| Kuren | Golbin Forest, Corrupted Farmlands |  | 15 | 250 Slayer Coins |
| Allevia | Slime Forest | Slayer 10 | 25 | 750 Slayer Coins |
| Satsgar | Green Mangroves | Slayer 20 | 35 | 1,500 Slayer Coins |
| Fells | Stinging Nest, Toxic Bog | Slayer 30 | 45 | 2,500 Slayer Coins |
| Galan | Towering Divide | Slayer 40 | 55 | 3,500 Slayer Coins |
| Hans | Dragon's Pass, Blackstone Basin | Slayer 50 | 65 | 5,000 Slayer Coins |
| Feriken | Desert Plains, Glowing Depths | Slayer 60 | 80 | 7,500 Slayer Coins |
| Telbran | Gemstone Pinnacles, Windy Plains | Slayer 75 | 90 | 10,000 Slayer Coins |
| Mariabelle | Bloodlands | Slayer 90 | 110 | 15,000 Slayer Coins |
| Zaos | Shipwreck Isles, Drowned Abyss | Slayer 95 | 125 | 25,000 Slayer Coins |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất). Level: mọi skill combat = mốc (style level = combat level), đồ đổi theo mốc mỗi 10 level. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, style).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Nguồn XP

Data không có công thức Slayer XP (master chỉ có độ dài task và Slayer Coins): chưa tính XP/s. Bảng dưới là tốc độ làm task: quái thuộc khu được master giao, master mở ở Slayer ≤ mốc. Giờ/task = độ dài task gốc / Giết/giờ (chưa tính đi lại, reroll). Khi có số đo, đặt `slayer_xp_per_hp` trong `scripts/combat_rates.py`.

### Mốc 1

30 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Block | Stone Sword | 274.7 | 218.6 – 324.8 | 0.06 | 64% / 4% | 1,920 | 165.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Block | Stone Sword | 273.9 | 217.8 – 323.9 | 0.06 | 6% / 51% | 2,792 | 240.5 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Crush | Stone Mallet | 194.1 | 159.8 – 223.3 | 0.08 | 46% / 82% | 5,490 | 473 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Crush | Stone Mallet | 138.6 | 113.7 – 158.6 | 0.11 | 5% / 65% | 7,181 | 618.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Crush | Stone Mallet | 154 | 126.5 – 176.4 | 0.1 | 52% / 73% | 5,986 | 515.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Stone Sword | 92.7 | 75.6 – 106.1 | 0.16 | 36% / 71% | 7,624 | 656.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Crush | Stone Mallet | 53.8 | 43.9 – 62 | 0.28 | 28% / 88% | 14,468 | 1,246.4 |  | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Stone Sword | 36.5 | 29.7 – 42 | 0.41 | 24% / 77% | 11,689 | 1,007 |  | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Stone Sword | 22.9 | 18.7 – 26.4 | 0.66 | 18% / 81% | 20,206 | 1,740.7 |  | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Crush | Stone Mallet | 4.3 | 3.5 – 5 | 3.5 | 7% / 92% | 41,814 | 3,602.2 |  | 249.27 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Normal Bow | 210.4 | 172.5 – 243.6 | 0.07 | 62% / 55% | 2,920 | 251.5 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Normal Bow | 204.2 | 167.2 – 235.8 | 0.07 | 54% / 63% | 3,810 | 328.2 | 950 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Normal Bow | 229.2 | 187.1 – 266.2 | 0.07 | 57% / 5% | 3,182 | 274.1 | 920 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Normal Bow | 91.6 | 74.8 – 104.9 | 0.16 | 41% / 68% | 7,900 | 680.5 | 1,088 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Normal Bow | 97.6 | 79.4 – 111.6 | 0.15 | 39% / 74% | 6,521 | 561.8 | 1,081 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Normal Bow | 70.5 | 57.3 – 81 | 0.21 | 39% / 72% | 7,886 | 679.4 | 1,114 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Normal Bow | 58 | 47.2 – 66.8 | 0.26 | 3% / 78% | 12,674 | 1,091.8 | 1,129 Stone Arrows | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Normal Bow | 27.7 | 22.6 – 31.9 | 0.54 | 26% / 78% | 11,872 | 1,022.7 | 1,166 Stone Arrows | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Normal Bow | 11.6 | 9.4 – 13.4 | 1.3 | 13% / 82% | 20,768 | 1,789.1 | 1,186 Stone Arrows | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Accurate | Normal Bow | 7.6 | 6.2 – 8.8 | 1.98 | 13% / 88% | 39,631 | 3,414.1 | 1,191 Stone Arrows | 236.26 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 281 | 224.6 – 331.9 | 0.05 | 62% / 46% | 2,225 | 191.7 | 1,903 Air Rune, 951 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 169.3 | 139.7 – 193.5 | 0.09 | 38% / 58% | 3,641 | 313.6 | 2,206 Air Rune, 1,103 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 180.4 | 149 – 206.4 | 0.08 | 35% / 58% | 3,972 | 342.2 | 2,176 Air Rune, 1,088 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 132 | 108.2 – 150.6 | 0.11 | 43% / 62% | 6,869 | 591.7 | 2,308 Air Rune, 1,154 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 64.1 | 52 – 73.7 | 0.23 | 23% / 7% | 6,415 | 552.6 | 2,492 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 90.1 | 73.7 – 103.3 | 0.17 | 34% / 73% | 7,856 | 676.8 | 2,422 Air Rune, 1,211 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 35 | 28.5 – 40.3 | 0.43 | 16% / 77% | 12,842 | 1,106.3 | 2,572 Air Rune, 1,286 Mind Rune | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 37 | 30.1 – 42.6 | 0.41 | 23% / 79% | 11,902 | 1,025.3 | 2,566 Air Rune, 1,283 Mind Rune | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 25.9 | 21.1 – 29.8 | 0.58 | 2% / 79% | 19,756 | 1,702 | 2,596 Air Rune, 1,298 Mind Rune | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 2.9 | 2.4 – 3.4 | 5.16 | 5% / 87% | 39,651 | 3,415.8 | 2,659 Air Rune, 1,329 Mind Rune | 236.38 | Corrupted Farmlands |

### Mốc 10

45 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Copper Dagger | 380.1 | 293 – 472.8 | 0.04 | 75% / 18% | 745 | 18.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Copper Dagger | 399.9 | 305.1 – 501.4 | 0.04 | 75% / 22% | 1,008 | 24.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Block | Copper 2H Sword | 328.5 | 255.9 – 396.6 | 0.05 | 73% / 67% | 3,703 | 90.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Block | Copper 2H Sword | 267.6 | 213.8 – 315.1 | 0.06 | 77% / 26% | 2,419 | 59 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Crush | Copper Mallet | 282 | 225.5 – 333.1 | 0.05 | 77% / 38% | 2,666 | 65 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Copper 2H Sword | 210.4 | 172.6 – 243.7 | 0.07 | 7% / 36% | 3,334 | 81.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Crush | Copper Mallet | 157.9 | 129.8 – 180.9 | 0.1 | 61% / 83% | 12,034 | 293.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Crush | Copper Mallet | 176.5 | 145.9 – 201.7 | 0.14 | 59% / 56% | 11,278 | 275 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Copper 2H Sword | 146.1 | 120.1 – 167.1 | 0.1 | 57% / 49% | 6,485 | 158.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Slash | Copper 2H Sword | 155 | 127.3 – 177.7 | 0.16 | 53% / 71% | 17,107 | 417.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Copper Dagger | 92.2 | 75.2 – 105.5 | 0.16 | 38% / 55% | 12,706 | 309.8 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Crush | Copper Mallet | 80 | 65.3 – 91.8 | 0.31 | 33% / 88% | 25,898 | 631.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Crush | Copper Mallet | 23.5 | 19.2 – 27.2 | 0.64 | 17% / 9% | 39,935 | 973.7 |  | 153.84 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Crush | Copper Mallet | 65.8 | 53.4 – 75.5 | 0.38 | 32% / 81% | 54,600 | 1,331.2 |  | 279.46 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Copper Mallet | 19.8 | 16.2 – 22.9 | 1.26 | 15% / 92% | 77,045 | 1,878.5 |  | 436.55 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Oak Bow | 321 | 251.4 – 385.9 | 0.05 | 79% / 3% | 1,352 | 33 | 807 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Oak Bow | 331.4 | 257.6 – 400.9 | 0.04 | 76% / 37% | 1,889 | 46.1 | 795 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Oak Bow | 353.6 | 273.1 – 433.2 | 0.04 | 77% / 29% | 1,573 | 38.4 | 767 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Oak Bow | 196.7 | 161.8 – 226.4 | 0.08 | 69% / 44% | 4,508 | 109.9 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Oak Bow | 214.2 | 175.5 – 248.3 | 0.07 | 68% / 56% | 4,262 | 103.9 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Oak Bow | 168.9 | 139.3 – 193 | 0.09 | 68% / 52% | 5,048 | 123.1 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Oak Bow | 155.9 | 128.1 – 178.6 | 0.1 | 6% / 63% | 9,127 | 222.5 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Oak Bow | 86.5 | 70.7 – 99.1 | 0.29 | 32% / 68% | 15,279 | 372.5 | 1,094 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Oak Bow | 106.4 | 86.8 – 121.8 | 0.14 | 54% / 63% | 8,788 | 214.3 | 1,070 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Oak Bow | 81.3 | 66.4 – 93.4 | 0.31 | 32% / 79% | 20,726 | 505.3 | 1,100 Copper Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Oak Bow | 50.8 | 41.5 – 58.6 | 0.29 | 28% / 71% | 17,174 | 418.7 | 1,138 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Oak Bow | 80.3 | 65.5 – 92.1 | 0.31 | 35% / 78% | 22,738 | 554.4 | 1,102 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Oak Bow | 38.8 | 31.6 – 44.6 | 0.39 | 29% / 79% | 34,606 | 843.8 | 1,152 Copper Arrows | 133.31 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Oak Bow | 33.6 | 27.4 – 38.7 | 0.74 | 21% / 84% | 58,530 | 1,427 | 1,159 Copper Arrows | 299.58 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Accurate | Oak Bow | 21.2 | 17.3 – 24.5 | 1.18 | 17% / 86% | 72,459 | 1,766.7 | 1,174 Copper Arrows | 410.57 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 326 | 254.4 – 393.1 | 0.05 | 77% / 27% | 1,230 | 30 | 1,780 Air Rune, 890 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 253.7 | 204.2 – 298.1 | 0.06 | 64% / 36% | 2,026 | 49.4 | 1,977 Air Rune, 988 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 284.3 | 227.7 – 336.2 | 0.05 | 61% / 32% | 1,922 | 46.9 | 1,894 Air Rune, 947 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 193.2 | 159 – 222.2 | 0.08 | 67% / 4% | 4,151 | 101.2 | 2,141 Air Rune, 1,071 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 119.6 | 97.6 – 136.7 | 0.12 | 44% / 54% | 4,589 | 111.9 | 2,342 Air Rune, 1,171 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 151.5 | 124.3 – 173.3 | 0.1 | 6% / 54% | 5,405 | 131.8 | 2,255 Air Rune, 1,128 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 66.2 | 53.8 – 76.1 | 0.23 | 3% / 61% | 9,847 | 240.1 | 2,487 Air Rune, 1,243 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Empowered | Water Wand + Air Strike | 93.9 | 76.6 – 107.4 | 0.27 | 4% / 69% | 15,406 | 375.6 | 2,411 Air Rune, 1,206 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Empowered | Water Wand + Air Strike | 71.6 | 58.2 – 82.2 | 0.21 | 44% / 65% | 9,406 | 229.3 | 2,472 Air Rune, 1,236 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Water Wand + Water Strike | 22.3 | 18.2 – 25.7 | 1.12 | 13% / 78% | 21,823 | 532.1 | 2,606 Water Rune, 1,303 Mind Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Wand + Air Strike | 50.4 | 41.1 – 58.1 | 0.3 | 37% / 69% | 16,654 | 406.1 | 2,530 Air Rune, 1,265 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Empowered | Water Wand + Earth Strike | 21.6 | 17.6 – 24.9 | 1.16 | 14% / 77% | 23,940 | 583.7 | 2,608 Earth Rune, 1,304 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Water Wand + Water Strike | 7.5 | 6.1 – 8.7 | 2 | 1% / 8% | 36,403 | 887.6 | 2,646 Water Rune, 1,323 Mind Rune | 140.23 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Water Wand + Air Strike | 4.9 | 4 – 5.7 | 5.07 | 7% / 86% | 61,794 | 1,506.6 | 2,653 Air Rune, 1,327 Mind Rune | 316.28 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Water Wand + Earth Strike | 3.6 | 2.9 – 4.1 | 6.98 | 6% / 86% | 73,408 | 1,789.8 | 2,657 Earth Rune, 1,328 Mind Rune | 415.94 | Slime Forest |

### Mốc 20

60 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Iron Dagger | 437.6 | 331.1 – 555.3 | 0.03 | 83% / 9% | 64 | 0.8 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Iron Dagger | 452.3 | 340 – 579.4 | 0.03 | 83% / 11% | 40 | 0.5 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Iron Dagger | 411.6 | 313.6 – 518.7 | 0.04 | 77% / 74% | 1,189 | 15.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Block | Iron 2H Sword | 335.7 | 260.2 – 407 | 0.04 | 84% / 14% | 331 | 4.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Iron Dagger | 352.3 | 272.1 – 431.3 | 0.04 | 8% / 16% | 140 | 1.8 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Iron 2H Sword | 289.8 | 232.1 – 343.6 | 0.05 | 8% / 19% | 573 | 7.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Crush | Iron Mallet | 225.1 | 184.2 – 261.1 | 0.07 | 74% / 77% | 5,249 | 68.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Crush | Iron Mallet | 271.5 | 216.1 – 320.7 | 0.09 | 73% / 29% | 2,654 | 34.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Iron 2H Sword | 217 | 177.8 – 251.5 | 0.07 | 72% / 25% | 1,540 | 20.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Block | Iron 2H Sword | 242.8 | 196.7 – 284.4 | 0.1 | 7% / 42% | 4,395 | 57.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Iron Dagger | 179.2 | 148.1 – 205 | 0.08 | 61% / 26% | 2,908 | 38 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Crush | Iron Mallet | 156.7 | 128.8 – 179.5 | 0.16 | 54% / 85% | 14,436 | 188.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Crush | Iron Mallet | 53.3 | 43.5 – 61.4 | 0.28 | 28% / 87% | 26,223 | 342.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Crush | Iron Mallet | 139.4 | 114.4 – 159.5 | 0.18 | 53% / 67% | 25,654 | 334.9 |  | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Iron 2H Sword | 122.6 | 100.1 – 140 | 0.29 | 5% / 54% | 23,541 | 307.3 |  | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Iron Mallet | 45.2 | 36.9 – 52.1 | 0.55 | 26% / 9% | 55,794 | 728.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Iron 2H Sword | 75.1 | 61.1 – 86.2 | 0.47 | 32% / 76% | 40,235 | 525.2 |  | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Iron Mallet | 36.9 | 30 – 42.4 | 0.95 | 21% / 91% | 59,289 | 773.9 |  | 22.15 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Iron Mallet | 33.8 | 27.5 – 38.9 | 1.04 | 28% / 72% | 53,171 | 694 |  | 66.63 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Iron Dagger | 17.7 | 14.4 – 20.4 | 1.98 | 18% / 7% | 66,377 | 866.4 |  | 130.49 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Willow Bow | 389.4 | 298.3 – 483.6 | 0.04 | 85% / 13% | 167 | 2.2 | 724 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Willow Bow | 398.5 | 304 – 498.9 | 0.04 | 83% / 15% | 152 | 2 | 713 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Willow Bow | 409.6 | 312.2 – 513.7 | 0.04 | 84% / 12% | 66 | 0.9 | 699 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Willow Bow | 271.2 | 215.9 – 320.3 | 0.06 | 79% / 2% | 685 | 8.9 | 868 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Willow Bow | 289.6 | 232 – 343.3 | 0.05 | 78% / 23% | 446 | 5.8 | 846 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Willow Bow | 235.7 | 191.4 – 274.7 | 0.06 | 78% / 25% | 1,053 | 13.8 | 912 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Willow Bow | 228.9 | 186.9 – 265.8 | 0.07 | 73% / 26% | 1,203 | 15.7 | 920 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Powerful | Iron 2H Crossbow | 188.6 | 155 – 216.4 | 0.13 | 65% / 36% | 4,158 | 54.3 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Willow Bow | 173.9 | 143.6 – 198.7 | 0.09 | 7% / 34% | 2,465 | 32.2 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Willow Bow | 157.7 | 129.7 – 180.7 | 0.16 | 52% / 55% | 7,234 | 94.4 | 1,007 Iron Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Powerful | Iron 2H Crossbow | 126.3 | 103.4 – 144.2 | 0.12 | 58% / 41% | 5,752 | 75.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Powerful | Iron 2H Crossbow | 166.6 | 137.4 – 190.5 | 0.15 | 62% / 48% | 6,606 | 86.2 | 830 Topaz Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Willow Bow | 85.4 | 69.7 – 97.8 | 0.18 | 46% / 55% | 13,803 | 180.2 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Willow Bow | 75.7 | 61.6 – 86.9 | 0.33 | 34% / 71% | 31,454 | 410.6 | 1,107 Iron Arrows | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Willow Bow | 61.3 | 49.8 – 70.5 | 0.57 | 31% / 66% | 33,118 | 432.3 | 1,125 Iron Arrows | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Iron 2H Crossbow | 58.8 | 47.8 – 67.7 | 0.42 | 36% / 72% | 39,048 | 509.7 | 940 Topaz Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Iron 2H Crossbow | 32.6 | 26.6 – 37.5 | 1.07 | 18% / 79% | 46,185 | 602.9 | 967 Topaz Bolts | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Iron 2H Crossbow | 48.7 | 39.8 – 56.2 | 0.72 | 3% / 76% | 44,872 | 585.7 | 950 Topaz Bolts | 4.57 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Iron 2H Crossbow | 16.9 | 13.8 – 19.5 | 2.07 | 2% / 76% | 59,676 | 778.9 | 983 Topaz Bolts | 86.64 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Iron 2H Crossbow | 10.5 | 8.6 – 12.2 | 3.33 | 15% / 79% | 80,610 | 1,052.2 | 989 Topaz Bolts | 177.97 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 440.2 | 332.5 – 559.6 | 0.03 | 85% / 15% | 47 | 0.6 | 2,205 Air Rune, 735 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 394.6 | 301.6 – 493.6 | 0.04 | 78% / 21% | 314 | 4.1 | 2,391 Air Rune, 797 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 419.1 | 318.9 – 528.7 | 0.04 | 77% / 1% | 108 | 1.4 | 2,291 Air Rune, 764 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 338 | 261.5 – 410.3 | 0.04 | 8% / 22% | 320 | 4.2 | 2,622 Air Rune, 874 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 260.6 | 209.2 – 305.8 | 0.06 | 67% / 32% | 843 | 11 | 2,937 Air Rune, 979 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Empowered | Air Staff + Air Bolt | 278.8 | 222.5 – 329.4 | 0.05 | 79% / 31% | 771 | 10.1 | 2,342 Air Rune, 781 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Empowered | Air Staff + Air Bolt | 186.9 | 153.8 – 214.3 | 0.08 | 62% / 21% | 1,290 | 16.8 | 2,649 Air Rune, 883 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Empowered | Air Staff + Air Bolt | 272.4 | 216.7 – 322 | 0.09 | 7% / 45% | 3,474 | 45.3 | 2,364 Air Rune, 788 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Empowered | Air Staff + Air Bolt | 205.6 | 168.5 – 237.7 | 0.07 | 72% / 41% | 2,206 | 28.8 | 2,587 Air Rune, 862 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Water Battlewand + Air Bolt | 74.1 | 60.3 – 85.1 | 0.34 | 24% / 66% | 10,648 | 139 | 3,698 Air Rune, 1,233 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Bolt | 178.8 | 147.8 – 204.4 | 0.08 | 63% / 47% | 4,941 | 64.5 | 3,271 Air Rune, 1,090 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Empowered | Air Staff + Air Bolt | 92.7 | 75.7 – 106.1 | 0.27 | 31% / 4% | 6,718 | 87.7 | 2,963 Air Rune, 988 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Air Staff + Air Bolt | 37.1 | 30.2 – 42.6 | 0.41 | 23% / 52% | 14,765 | 192.7 | 3,149 Air Rune, 1,050 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Air Staff + Air Bolt | 31.7 | 25.8 – 36.5 | 0.79 | 15% / 8% | 39,972 | 521.8 | 3,167 Air Rune, 1,056 Chaos Rune | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Water Battlewand + Air Bolt | 95.7 | 78 – 109.6 | 0.37 | 38% / 69% | 29,245 | 381.7 | 3,610 Air Rune, 1,203 Chaos Rune | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Air Staff + Air Bolt | 23.4 | 19.1 – 27.1 | 1.07 | 13% / 67% | 40,250 | 525.4 | 3,194 Air Rune, 1,065 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Focused | Water Battlewand + Air Bolt | 12.4 | 10.1 – 14.3 | 2.83 | 6% / 83% | 52,291 | 682.5 | 3,950 Air Rune, 1,316 Chaos Rune | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Air Staff + Air Bolt | 21.1 | 17.2 – 24.3 | 1.66 | 11% / 73% | 46,100 | 601.7 | 3,202 Air Rune, 1,068 Chaos Rune | 10.42 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Air Staff + Air Bolt | 28.1 | 22.9 – 32.3 | 1.25 | 25% / 8% | 56,792 | 741.3 | 3,179 Air Rune, 1,060 Chaos Rune | 58.82 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Water Battlewand + Air Bolt | 21 | 17.2 – 24.3 | 1.67 | 19% / 81% | 75,836 | 989.9 | 3,914 Air Rune, 1,305 Chaos Rune | 147.05 | Green Mangroves |

### Mốc 30

90 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Steel Spear | 440.4 | 332.6 – 556.9 | 0.03 | 89% / 6% | 45 | 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Steel Spear | 450 | 338.4 – 572.7 | 0.03 | 89% / 8% | 28 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Steel Spear | 422.2 | 321.1 – 531.3 | 0.04 | 86% / 45% | 715 | 3.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Block | Steel 2H Sword | 372 | 287.8 – 457.2 | 0.04 | 88% / 8% | 162 | 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Block | Steel 2H Sword | 389.7 | 298.3 – 483.1 | 0.04 | 87% / 1% | 70 | 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Steel Spear | 352.1 | 271.9 – 430.9 | 0.04 | 84% / 11% | 225 | 1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Crush | Steel Mallet | 281.3 | 224.8 – 332.2 | 0.05 | 81% / 7% | 3,742 | 16.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Slash | Steel Spear | 319.4 | 250.4 – 383.7 | 0.08 | 74% / 18% | 1,214 | 5.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Steel Spear | 268.9 | 214.6 – 317 | 0.06 | 79% / 15% | 704 | 3.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Steel Spear | 311.9 | 245.9 – 373.4 | 0.08 | 79% / 28% | 1,970 | 8.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Steel Spear | 252.1 | 203.1 – 296.4 | 0.06 | 78% / 19% | 1,667 | 7.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Crush | Steel Mallet | 220.1 | 180.4 – 255.1 | 0.11 | 68% / 82% | 11,251 | 50.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Steel Spear | 98.9 | 80.4 – 113.2 | 0.15 | 42% / 84% | 21,589 | 97.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Steel Spear | 210.4 | 172.5 – 243.7 | 0.12 | 69% / 5% | 14,589 | 65.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Steel Spear | 147.3 | 121 – 168.5 | 0.31 | 6% / 48% | 23,597 | 106.6 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Steel 2H Sword | 185.4 | 152.7 – 212.5 | 0.19 | 65% / 34% | 12,060 | 54.5 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Steel Spear | 97.3 | 79.2 – 111.4 | 0.46 | 49% / 59% | 37,101 | 167.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Steel Mallet | 68.2 | 55.4 – 78.3 | 0.66 | 39% / 88% | 39,187 | 177.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Steel Mallet | 81.8 | 66.7 – 93.8 | 0.31 | 39% / 88% | 47,750 | 215.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Steel Spear | 132 | 108.1 – 150.6 | 0.27 | 47% / 63% | 27,254 | 123.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Steel Spear | 86.7 | 70.8 – 99.3 | 0.52 | 51% / 68% | 53,054 | 239.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Stab | Steel Spear | 76.3 | 62.1 – 87.6 | 0.59 | 47% / 69% | 38,609 | 174.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Steel Mallet | 69.8 | 56.8 – 80.2 | 0.5 | 32% / 9% | 51,856 | 234.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Steel 2H Sword | 53.2 | 43.4 – 61.2 | 0.85 | 39% / 54% | 52,630 | 237.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Steel Mallet | 65.1 | 52.8 – 74.8 | 0.54 | 43% / 58% | 37,216 | 168.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Steel Spear | 42.2 | 34.4 – 48.6 | 1.07 | 35% / 60% | 54,561 | 246.5 |  | 0.58 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Steel Spear | 12.1 | 9.8 – 13.9 | 3.73 | 12% / 91% | 118,656 | 536.1 |  | 9.54 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Steel Spear | 48.2 | 39.4 – 55.7 | 0.73 | 37% / 6% | 52,305 | 236.3 |  | 1.71 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Steel Mallet | 18.4 | 15.1 – 21.3 | 2.44 | 2% / 91% | 67,204 | 303.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Steel Spear | 26.6 | 21.7 – 30.6 | 1.69 | 28% / 79% | 82,687 | 373.6 |  | 9.09 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Maple Bow | 420.1 | 319.6 – 526 | 0.04 | 88% / 9% | 101 | 0.5 | 686 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Maple Bow | 430.5 | 327 – 543.6 | 0.04 | 87% / 1% | 89 | 0.4 | 673 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Maple Bow | 437.6 | 331.1 – 554.6 | 0.03 | 88% / 7% | 39 | 0.2 | 665 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Maple Bow | 328.5 | 255.9 – 396.6 | 0.05 | 84% / 13% | 369 | 1.7 | 798 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Maple Bow | 341.3 | 263.5 – 415.1 | 0.04 | 83% / 14% | 208 | 0.9 | 782 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Maple Bow | 295.2 | 235.5 – 350.4 | 0.05 | 83% / 16% | 490 | 2.2 | 839 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Maple Bow | 290 | 232.2 – 343.9 | 0.05 | 8% / 16% | 460 | 2.1 | 845 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Powerful | Steel 2H Crossbow | 258.1 | 207.2 – 303 | 0.1 | 75% / 23% | 2,044 | 9.2 | 737 Sapphire Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Maple Bow | 230 | 187.6 – 267.1 | 0.07 | 78% / 21% | 1,244 | 5.6 | 919 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Maple Bow | 232.9 | 189.5 – 270.9 | 0.11 | 66% / 35% | 3,412 | 15.4 | 915 Steel Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Powerful | Steel 2H Crossbow | 184.2 | 151.8 – 211 | 0.08 | 71% / 26% | 2,972 | 13.4 | 812 Sapphire Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Powerful | Steel 2H Crossbow | 234.1 | 190.4 – 272.6 | 0.11 | 73% / 3% | 2,931 | 13.2 | 761 Sapphire Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Maple Bow | 140.7 | 115.5 – 161 | 0.11 | 62% / 35% | 6,842 | 30.9 | 1,028 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Maple Bow | 136.3 | 111.8 – 155.9 | 0.18 | 51% / 58% | 20,713 | 93.6 | 1,033 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Maple Bow | 67.5 | 54.8 – 77.5 | 0.67 | 32% / 58% | 34,762 | 157.1 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Maple Bow | 112.9 | 92 – 129.1 | 0.31 | 46% / 5% | 21,265 | 96.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Steel 2H Crossbow | 44.3 | 36.1 – 51.1 | 1.02 | 28% / 67% | 48,443 | 218.9 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Steel 2H Crossbow | 92 | 75.1 – 105.3 | 0.49 | 54% / 57% | 20,823 | 94.1 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Steel 2H Crossbow | 109.7 | 89.4 – 125.6 | 0.23 | 54% / 57% | 25,240 | 114 | 888 Sapphire Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Steel 2H Crossbow | 64 | 51.9 – 73.5 | 0.55 | 28% / 7% | 35,183 | 159 | 935 Sapphire Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Maple Bow | 39.9 | 32.5 – 45.9 | 1.13 | 29% / 72% | 64,583 | 291.8 | 1,151 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Accurate | Maple Bow | 29.9 | 24.3 – 34.4 | 1.51 | 23% / 74% | 47,017 | 212.4 | 1,164 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Steel 2H Crossbow | 96.1 | 78.3 – 110 | 0.36 | 45% / 65% | 31,810 | 143.7 | 902 Sapphire Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Maple Bow | 24 | 19.6 – 27.7 | 1.87 | 23% / 67% | 71,832 | 324.6 | 1,171 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Steel 2H Crossbow | 35 | 28.6 – 40.3 | 1 | 3% / 66% | 46,452 | 209.9 | 964 Sapphire Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Steel 2H Crossbow | 19.2 | 15.7 – 22.2 | 2.34 | 21% / 7% | 68,686 | 310.3 | 980 Sapphire Bolts | 3.06 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Maple Bow | 24 | 19.6 – 27.7 | 1.88 | 23% / 73% | 83,678 | 378.1 | 1,171 Steel Arrows | 0.23 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Steel 2H Crossbow | 22.4 | 18.3 – 25.9 | 1.56 | 23% / 7% | 65,610 | 296.4 | 977 Sapphire Bolts | 4.85 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Steel 2H Crossbow | 28.1 | 22.9 – 32.4 | 1.6 | 3% / 75% | 48,801 | 220.5 | 971 Sapphire Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Steel 2H Crossbow | 11.3 | 9.2 – 13.1 | 3.97 | 16% / 83% | 91,874 | 415.1 | 988 Sapphire Bolts | 15.84 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 462.7 | 347.3 – 593.8 | 0.03 | 88% / 11% | 31 | 0.1 | 2,818 Air Rune, 1,409 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 442 | 333.5 – 562.8 | 0.03 | 83% / 15% | 206 | 0.9 | 2,930 Air Rune, 1,465 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 452.3 | 340 – 579.4 | 0.03 | 81% / 6% | 62 | 0.3 | 2,874 Air Rune, 1,437 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 399.7 | 304.9 – 500.3 | 0.04 | 84% / 16% | 147 | 0.7 | 3,160 Air Rune, 1,580 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 335.4 | 260 – 406.5 | 0.04 | 74% / 22% | 462 | 2.1 | 3,510 Air Rune, 1,755 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Empowered | Air Battlestaff + Air Blast | 349.1 | 269.4 – 426.5 | 0.04 | 85% / 2% | 281 | 1.3 | 2,811 Air Rune, 1,406 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Empowered | Air Battlestaff + Air Blast | 275 | 218.9 – 325.2 | 0.06 | 74% / 13% | 531 | 2.4 | 3,140 Air Rune, 1,570 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Empowered | Air Battlestaff + Air Blast | 337 | 260.9 – 408.9 | 0.07 | 79% / 31% | 1,625 | 7.3 | 2,865 Air Rune, 1,432 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Empowered | Air Battlestaff + Air Blast | 280.3 | 223.9 – 330.9 | 0.05 | 8% / 28% | 984 | 4.5 | 3,117 Air Rune, 1,558 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Empowered | Air Battlestaff + Water Bolt | 141.3 | 116 – 161.7 | 0.18 | 41% / 56% | 7,210 | 32.6 | 2,801 Water Rune, 934 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Battlewand + Air Blast | 242.6 | 196.6 – 284.1 | 0.06 | 71% / 33% | 2,479 | 11.2 | 4,014 Air Rune, 2,007 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Empowered | Air Battlestaff + Air Blast | 178.3 | 147.5 – 203.9 | 0.14 | 48% / 24% | 2,991 | 13.5 | 3,570 Air Rune, 1,785 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Air Battlestaff + Water Bolt | 76.5 | 62.3 – 87.8 | 0.2 | 36% / 31% | 7,270 | 32.9 | 3,018 Water Rune, 1,006 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Air Battlestaff + Air Blast | 66.1 | 53.7 – 76 | 0.38 | 23% / 74% | 31,849 | 143.9 | 4,070 Air Rune, 2,035 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 31.5 | 25.7 – 36.3 | 1.43 | 14% / 72% | 49,760 | 224.8 | 4,223 Air Rune, 2,112 Chaos Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Water Battlewand + Air Blast | 161.5 | 132.9 – 184.9 | 0.22 | 51% / 58% | 19,517 | 88.2 | 4,455 Air Rune, 2,228 Chaos Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 17.5 | 14.3 – 20.3 | 2.57 | 1% / 78% | 63,542 | 287.1 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 41 | 33.4 – 47.2 | 1.1 | 21% / 47% | 20,030 | 90.5 | 4,181 Air Rune, 2,091 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Air Battlestaff + Air Blast | 50.4 | 41.1 – 58.1 | 0.5 | 21% / 47% | 24,528 | 110.8 | 4,140 Air Rune, 2,070 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Air Battlestaff + Air Blast | 25.2 | 20.6 – 29.1 | 1.39 | 1% / 8% | 45,244 | 204.4 | 4,251 Air Rune, 2,126 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 17.4 | 14.2 – 20.1 | 2.59 | 12% / 82% | 80,728 | 364.8 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 13.8 | 11.3 – 16 | 3.26 | 1% / 82% | 56,490 | 255.2 | 4,302 Air Rune, 2,151 Chaos Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Air Battlestaff + Air Blast | 46.5 | 37.9 – 53.6 | 0.75 | 18% / 57% | 31,756 | 143.5 | 4,157 Air Rune, 2,078 Chaos Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Water Battlewand + Air Blast | 37.8 | 30.8 – 43.4 | 1.19 | 27% / 72% | 67,029 | 302.9 | 5,128 Air Rune, 2,564 Chaos Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Air Battlestaff + Air Blast | 61.6 | 50 – 70.9 | 0.57 | 39% / 73% | 44,671 | 201.8 | 4,089 Air Rune, 2,045 Chaos Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Water Battlewand + Air Blast | 29.7 | 24.2 – 34.2 | 1.51 | 24% / 75% | 64,849 | 293 | 5,172 Air Rune, 2,586 Chaos Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 10.3 | 8.4 – 11.9 | 4.37 | 1% / 7% | 86,066 | 388.9 | 4,318 Air Rune, 2,159 Chaos Rune | 2.76 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Water Battlewand + Air Blast | 38.9 | 31.7 – 44.8 | 0.9 | 26% / 75% | 62,014 | 280.2 | 5,122 Air Rune, 2,561 Chaos Rune | 0.17 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 10.4 | 8.4 – 12 | 4.34 | 1% / 7% | 48,998 | 221.4 | 4,318 Air Rune, 2,159 Chaos Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Air Battlestaff + Air Blast | 4.3 | 3.5 – 4.9 | 10.55 | 6% / 88% | 102,906 | 464.9 | 4,345 Air Rune, 2,172 Chaos Rune | 25.98 | Toxic Bog |

### Mốc 40

105 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Mithril Spear | 457.2 | 342.7 – 584 | 0.03 | 91% / 4% | 29 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Mithril Spear | 470.3 | 352.6 – 603.8 | 0.03 | 91% / 5% | 18 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Mithril Spear | 449.1 | 337.7 – 571.9 | 0.03 | 89% / 36% | 542 | 2.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Mithril Spear | 405.6 | 309.4 – 504.2 | 0.04 | 88% / 6% | 110 | 0.5 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Mithril Spear | 409.8 | 312.4 – 508.6 | 0.04 | 9% / 7% | 48 | 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Mithril Spear | 368.6 | 285.3 – 452.2 | 0.04 | 87% / 8% | 140 | 0.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Stab | Mithril Spear | 323.2 | 252.7 – 389.1 | 0.05 | 82% / 64% | 2,835 | 12.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Slash | Mithril Spear | 356.5 | 275.4 – 437.4 | 0.07 | 8% / 12% | 641 | 2.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Mithril Spear | 322.1 | 252 – 387.4 | 0.05 | 84% / 1% | 360 | 1.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Block | Mithril 2H Sword | 354.8 | 274.1 – 434.9 | 0.07 | 83% / 17% | 914 | 4.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Mithril Spear | 302.4 | 240 – 359.8 | 0.05 | 83% / 13% | 889 | 4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Crush | Mithril Mallet | 278.6 | 222.3 – 329.2 | 0.09 | 75% / 78% | 8,926 | 40.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Mithril Spear | 152.3 | 125 – 174.3 | 0.1 | 57% / 82% | 17,772 | 80.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Mithril Spear | 262 | 210.5 – 307.4 | 0.1 | 76% / 34% | 7,667 | 34.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Mithril Spear | 199 | 163.4 – 229.3 | 0.23 | 7% / 32% | 12,438 | 56.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Mithril 2H Sword | 229.4 | 187.2 – 266.4 | 0.15 | 74% / 23% | 6,909 | 31.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Mithril Spear | 140.3 | 115.2 – 160.6 | 0.32 | 62% / 43% | 22,072 | 99.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Mithril Mallet | 110.2 | 89.7 – 126.1 | 0.41 | 54% / 87% | 33,652 | 152.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Mithril Mallet | 134.3 | 110.1 – 153.4 | 0.19 | 54% / 87% | 40,465 | 182.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Mithril Spear | 190.4 | 156.5 – 218.7 | 0.18 | 61% / 48% | 16,883 | 76.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Mithril Spear | 126.7 | 103.7 – 144.7 | 0.35 | 64% / 54% | 35,671 | 161.2 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Stab | Mithril Spear | 116.2 | 94.8 – 132.8 | 0.39 | 61% / 56% | 26,426 | 119.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Mithril Mallet | 111.6 | 91 – 127.7 | 0.31 | 45% / 88% | 45,216 | 204.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Mithril 2H Sword | 87.3 | 71.3 – 100 | 0.52 | 54% / 38% | 32,104 | 145.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Mithril Mallet | 106.1 | 86.6 – 121.5 | 0.33 | 57% / 4% | 22,879 | 103.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Mithril Spear | 72.4 | 58.9 – 83.1 | 0.62 | 49% / 43% | 34,754 | 157 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Mithril Spear | 21.1 | 17.2 – 24.3 | 2.14 | 16% / 9% | 108,790 | 491.5 |  | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Mithril Spear | 80.9 | 66 – 92.9 | 0.43 | 52% / 44% | 33,544 | 151.6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Mithril Mallet | 32.8 | 26.7 – 37.7 | 1.37 | 28% / 9% | 61,356 | 277.2 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Mithril Spear | 46.2 | 37.7 – 53.3 | 0.97 | 39% / 72% | 66,915 | 302.3 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Mithril Spear | 55.8 | 45.5 – 64.2 | 0.99 | 45% / 49% | 38,638 | 174.6 |  | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Melee · Stab | Mithril Spear | 49.4 | 40.4 – 57 | 1.11 | 45% / 69% | 68,804 | 310.9 |  | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Mithril Spear | 37.3 | 30.4 – 42.9 | 1.47 | 39% / 55% | 63,882 | 288.6 |  | 0.02 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Melee · Crush | Mithril Mallet | 5.6 | 4.9 – 47.5 | 9.89 | 51% / 76% | 75,977 | 343.3 |  | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Mithril Spear | 22.3 | 18.2 – 25.8 | 2.46 | 3% / 62% | 96,832 | 437.5 |  | 21.99 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Yew Bow | 445 | 335.1 – 562.4 | 0.03 | 9% / 6% | 68 | 0.3 | 656 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Yew Bow | 453.6 | 340.9 – 578.6 | 0.03 | 89% / 6% | 58 | 0.3 | 645 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Yew Bow | 459.1 | 344.7 – 587.3 | 0.03 | 9% / 5% | 25 | 0.1 | 638 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Yew Bow | 373.1 | 288.5 – 458.8 | 0.04 | 87% / 9% | 245 | 1.1 | 744 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Yew Bow | 379.9 | 292.9 – 468.8 | 0.04 | 87% / 1% | 133 | 0.6 | 735 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Yew Bow | 340.1 | 262.8 – 412.3 | 0.04 | 87% / 11% | 304 | 1.4 | 784 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Yew Bow | 336.8 | 260.8 – 408.5 | 0.04 | 84% / 1% | 207 | 0.9 | 788 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Powerful | Mithril 2H Crossbow | 313.3 | 246.7 – 375.3 | 0.08 | 81% / 16% | 1,159 | 5.2 | 681 Ruby Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Yew Bow | 270.1 | 215.2 – 317.6 | 0.06 | 82% / 15% | 732 | 3.3 | 870 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Yew Bow | 291.9 | 233.4 – 346.3 | 0.09 | 74% / 24% | 1,816 | 8.2 | 843 Mithril Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Powerful | Mithril 2H Crossbow | 235.9 | 191.6 – 275.1 | 0.06 | 77% / 18% | 1,717 | 7.8 | 760 Ruby Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Powerful | Mithril 2H Crossbow | 294.5 | 235.1 – 349.8 | 0.09 | 79% / 2% | 1,446 | 6.5 | 700 Ruby Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Yew Bow | 188.3 | 154.8 – 216 | 0.08 | 71% / 24% | 3,689 | 16.7 | 970 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Yew Bow | 187.4 | 154.1 – 214.9 | 0.13 | 63% / 44% | 12,860 | 58.1 | 971 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Yew Bow | 108.8 | 88.7 – 124.6 | 0.41 | 44% / 42% | 20,997 | 94.9 | 1,067 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Yew Bow | 167.6 | 138.2 – 191.5 | 0.21 | 59% / 36% | 12,983 | 58.7 | 995 Mithril Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Mithril 2H Crossbow | 77.7 | 63.4 – 89.2 | 0.58 | 39% / 53% | 33,376 | 150.8 | 921 Ruby Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Mithril 2H Crossbow | 136 | 111.5 – 155.5 | 0.33 | 65% / 4% | 11,960 | 54 | 861 Ruby Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Mithril 2H Crossbow | 163 | 134.2 – 186.5 | 0.15 | 65% / 4% | 14,320 | 64.7 | 834 Ruby Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Mithril 2H Crossbow | 104.7 | 85.3 – 119.9 | 0.33 | 38% / 58% | 25,087 | 113.3 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Yew Bow | 67.5 | 54.8 – 77.5 | 0.67 | 41% / 63% | 49,557 | 223.9 | 1,117 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Accurate | Yew Bow | 51.3 | 41.9 – 59.2 | 0.88 | 31% / 65% | 36,356 | 164.3 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Mithril 2H Crossbow | 150.3 | 123.2 – 171.9 | 0.23 | 59% / 5% | 20,377 | 92.1 | 847 Ruby Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Yew Bow | 41.6 | 34 – 48 | 1.08 | 31% / 56% | 54,684 | 247.1 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Mithril 2H Crossbow | 62.7 | 50.9 – 72.1 | 0.56 | 42% / 53% | 34,093 | 154 | 936 Ruby Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Mithril 2H Crossbow | 35.1 | 28.6 – 40.3 | 1.28 | 29% / 58% | 52,688 | 238.1 | 964 Ruby Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Yew Bow | 42.1 | 34.3 – 48.5 | 1.07 | 32% / 63% | 63,548 | 287.1 | 1,148 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Mithril 2H Crossbow | 40.3 | 32.8 – 46.3 | 0.87 | 32% / 59% | 50,550 | 228.4 | 959 Ruby Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Mithril 2H Crossbow | 52.3 | 42.7 – 60.2 | 0.86 | 42% / 65% | 37,196 | 168.1 | 947 Ruby Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Mithril 2H Crossbow | 20.9 | 17.1 – 24.2 | 2.15 | 22% / 77% | 78,372 | 354.1 | 979 Ruby Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Mithril 2H Crossbow | 26.9 | 22 – 31.1 | 2.04 | 27% / 63% | 54,143 | 244.6 | 972 Ruby Bolts | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Ranged · Accurate | Yew Bow | 18.5 | 15.1 – 21.4 | 2.98 | 21% / 75% | 82,386 | 372.2 | 1,177 Mithril Arrows | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Mithril 2H Crossbow | 17.8 | 14.6 – 20.6 | 3.08 | 23% / 67% | 84,067 | 379.8 | 982 Ruby Bolts | 0.88 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Ranged · Powerful | Mithril 2H Crossbow | 0.6 | 0.5 – 20.1 | 95.43 | 26% / 81% | 86,163 | 389.3 | 999 Ruby Bolts | 0.05 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Mithril 2H Crossbow | 10.3 | 8.4 – 12 | 5.31 | 18% / 72% | 118,906 | 537.2 | 989 Ruby Bolts | 34.87 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 492.6 | 364.7 – 639.8 | 0.03 | 9% / 9% | 24 | 0.1 | 3,319 Air Rune, 664 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 464.3 | 348.4 – 597.2 | 0.03 | 87% / 12% | 160 | 0.7 | 3,511 Air Rune, 702 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 485.9 | 361.2 – 634.4 | 0.03 | 86% / 5% | 46 | 0.2 | 3,364 Air Rune, 673 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 434.4 | 329.4 – 549.6 | 0.04 | 87% / 13% | 111 | 0.5 | 3,714 Air Rune, 743 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 395.9 | 302.5 – 495.3 | 0.04 | 81% / 17% | 338 | 1.5 | 3,976 Air Rune, 795 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 397.3 | 303.3 – 497 | 0.04 | 84% / 15% | 194 | 0.9 | 3,966 Air Rune, 793 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 332.1 | 258.1 – 401.8 | 0.04 | 74% / 9% | 366 | 1.6 | 4,410 Air Rune, 882 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Mystic Water Wand + Air Wave | 381.1 | 293.6 – 474.3 | 0.07 | 75% / 23% | 1,136 | 5.1 | 4,077 Air Rune, 815 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 328.8 | 256.1 – 397.1 | 0.05 | 77% / 21% | 687 | 3.1 | 4,432 Air Rune, 886 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Mystic Water Wand + Water Blast | 214.6 | 175.8 – 248.7 | 0.12 | 49% / 43% | 5,090 | 23 | 4,167 Water Rune, 2,083 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Wave | 311.4 | 245.6 – 372.8 | 0.05 | 79% / 27% | 1,815 | 8.2 | 4,550 Air Rune, 910 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Empowered | Water Battlestaff + Air Wave | 240.4 | 194.8 – 281 | 0.1 | 58% / 19% | 2,197 | 9.9 | 4,118 Air Rune, 824 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Water Battlestaff + Water Blast | 120.7 | 98.5 – 137.8 | 0.12 | 45% / 25% | 5,504 | 24.9 | 3,827 Water Rune, 1,914 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Water Battlestaff + Air Wave | 98.2 | 79.8 – 112.3 | 0.26 | 29% / 69% | 28,601 | 129.2 | 4,909 Air Rune, 982 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 51.8 | 42.3 – 59.7 | 0.87 | 17% / 65% | 43,688 | 197.4 | 6,315 Air Rune, 1,263 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Mystic Water Wand + Air Wave | 233.1 | 189.7 – 271.3 | 0.15 | 65% / 5% | 15,184 | 68.6 | 5,082 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 28.7 | 23.4 – 33 | 1.57 | 13% / 73% | 58,414 | 263.9 | 6,472 Air Rune, 1,294 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Water Battlestaff + Air Wave | 62.3 | 50.5 – 71.6 | 0.72 | 27% / 38% | 15,581 | 70.4 | 5,108 Air Rune, 1,022 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Water Battlestaff + Air Wave | 76.2 | 62 – 87.4 | 0.33 | 27% / 38% | 18,981 | 85.8 | 5,031 Air Rune, 1,006 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Focused | Mystic Water Wand + Air Wave | 42.2 | 34.4 – 48.6 | 0.83 | 13% / 75% | 41,708 | 188.4 | 6,380 Air Rune, 1,276 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Water Battlestaff + Air Wave | 27.4 | 22.4 – 31.6 | 1.64 | 16% / 79% | 76,834 | 347.2 | 5,302 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 22.9 | 18.7 – 26.4 | 1.97 | 12% / 78% | 53,151 | 240.2 | 6,511 Air Rune, 1,302 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Water Battlestaff + Air Wave | 67.2 | 54.6 – 77.2 | 0.52 | 22% / 47% | 25,806 | 116.6 | 5,081 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 74.3 | 60.5 – 85.4 | 0.6 | 4% / 67% | 59,742 | 269.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Water Battlestaff + Air Wave | 94.1 | 76.7 – 107.6 | 0.37 | 49% / 68% | 39,858 | 180.1 | 4,932 Air Rune, 986 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 59.1 | 48.1 – 68.1 | 0.76 | 36% / 7% | 58,862 | 265.9 | 6,265 Air Rune, 1,253 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Water Battlestaff + Air Wave | 16.2 | 13.2 – 18.7 | 2.78 | 12% / 63% | 77,677 | 351 | 5,364 Air Rune, 1,073 Death Rune | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Mystic Water Wand + Air Wave | 75.7 | 61.7 – 87 | 0.46 | 38% / 7% | 55,871 | 252.4 | 6,152 Air Rune, 1,230 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Water Battlestaff + Air Wave | 16.8 | 13.7 – 19.4 | 2.68 | 13% / 63% | 44,180 | 199.6 | 5,361 Air Rune, 1,072 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Focused | Mystic Water Wand + Air Wave | 7.3 | 6 – 8.5 | 6.14 | 7% / 85% | 99,822 | 451 | 6,617 Air Rune, 1,323 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Wave | 46.6 | 38 – 53.8 | 1.18 | 32% / 73% | 59,512 | 268.9 | 6,350 Air Rune, 1,270 Death Rune | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Wave | 8.1 | 6.6 – 9.4 | 6.79 | 8% / 84% | 105,004 | 474.4 | 6,612 Air Rune, 1,322 Death Rune | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Wave | 30.9 | 25.2 – 35.6 | 1.78 | 28% / 76% | 91,235 | 412.2 | 6,457 Air Rune, 1,291 Death Rune | 0.06 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Water Battlestaff + Air Wave | 0.4 | 0.3 – 11.3 | 150.11 | 13% / 88% | 103,566 | 467.9 | 5,452 Air Rune, 1,090 Death Rune | 6.32 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Wave | 18.3 | 14.9 – 21.1 | 3.01 | 22% / 79% | 126,700 | 572.5 | 6,542 Air Rune, 1,308 Death Rune | 33.12 | Towering Divide |

### Mốc 50

135 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 457.3 | 342.8 – 580.4 | 0.03 | 92% / 3% | 21 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 473.6 | 354.6 – 605.7 | 0.03 | 92% / 4% | 13 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 453.4 | 340.8 – 577.3 | 0.03 | 9% / 3% | 446 | 1.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 417.9 | 318.1 – 520.6 | 0.04 | 9% / 4% | 78 | 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 435.1 | 329.7 – 546.3 | 0.03 | 91% / 5% | 33 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Ironsteel Polearm | 404.6 | 308.6 – 500.9 | 0.04 | 9% / 5% | 95 | 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Block | Adamant 2H Sword | 357.9 | 276.6 – 439.5 | 0.04 | 84% / 56% | 2,267 | 8.3 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Slash | Ironsteel Polearm | 387.7 | 297.4 – 480.8 | 0.06 | 84% / 9% | 367 | 1.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Ironsteel Polearm | 353.9 | 273.4 – 431.7 | 0.04 | 87% / 7% | 210 | 0.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Ironsteel Polearm | 381 | 293.6 – 470.4 | 0.07 | 87% / 13% | 531 | 1.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 334 | 259.1 – 404.3 | 0.04 | 86% / 9% | 532 | 1.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Crush | Adamant Mallet | 317 | 248.9 – 380.3 | 0.08 | 8% / 75% | 7,338 | 26.9 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Ironsteel Polearm | 193 | 158.8 – 221.9 | 0.08 | 68% / 79% | 15,037 | 55 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Ironsteel Polearm | 299.6 | 238.2 – 356.7 | 0.08 | 81% / 24% | 4,496 | 16.5 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Ironsteel Polearm | 230.1 | 187.7 – 267.3 | 0.2 | 77% / 23% | 7,291 | 26.7 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Adamant 2H Sword | 271.1 | 215.8 – 320.1 | 0.13 | 78% / 17% | 4,291 | 15.7 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Ironsteel Polearm | 183.6 | 151.3 – 210.2 | 0.24 | 72% / 3% | 12,993 | 47.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Adamant Mallet | 150.2 | 123.2 – 171.8 | 0.3 | 63% / 85% | 29,232 | 107 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Adamant Mallet | 172.8 | 142.8 – 197.5 | 0.14 | 63% / 85% | 35,175 | 128.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Ironsteel Polearm | 239.6 | 194.1 – 280 | 0.15 | 71% / 34% | 9,980 | 36.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Ironsteel Polearm | 162.2 | 133.5 – 185.6 | 0.28 | 72% / 4% | 22,360 | 81.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Stab | Ironsteel Polearm | 148.9 | 122.2 – 170.3 | 0.3 | 7% / 41% | 16,735 | 61.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Adamant Mallet | 159.2 | 130.9 – 182.3 | 0.22 | 56% / 87% | 39,400 | 144.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Adamant 2H Sword | 120.7 | 98.5 – 137.9 | 0.37 | 63% / 27% | 20,594 | 75.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Adamant Mallet | 139.2 | 114.2 – 159.3 | 0.25 | 66% / 29% | 14,576 | 53.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Ironsteel Polearm | 103.9 | 84.6 – 119 | 0.43 | 62% / 31% | 22,343 | 81.8 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Ironsteel Polearm | 34.5 | 28.1 – 39.7 | 1.3 | 23% / 89% | 99,951 | 365.9 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Stab | Ironsteel Polearm | 66.4 | 53.9 – 76.3 | 0.98 | 6% / 59% | 43,313 | 158.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Ironsteel Polearm | 115.4 | 94.2 – 132 | 0.3 | 64% / 31% | 21,562 | 78.9 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Adamant Mallet | 50.2 | 41 – 57.9 | 0.9 | 36% / 9% | 56,192 | 205.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Ironsteel Polearm | 75 | 61.1 – 86.2 | 0.6 | 55% / 63% | 51,800 | 189.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Ironsteel Polearm | 85.5 | 69.8 – 97.9 | 0.64 | 59% / 36% | 25,150 | 92.1 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Ironsteel Polearm | 36 | 29.3 – 41.4 | 1.81 | 43% / 43% | 35,344 | 129.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Stab | Ironsteel Polearm | 75.1 | 61.2 – 86.2 | 0.73 | 59% / 59% | 52,188 | 191 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Stab | Ironsteel Polearm | 37.8 | 30.8 – 43.5 | 1.72 | 16% / 91% | 126,882 | 464.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Ironsteel Polearm | 59.6 | 48.4 – 68.6 | 0.92 | 53% / 41% | 43,176 | 158.1 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Stab | Ironsteel Polearm | 37.5 | 30.6 – 43.2 | 1.73 | 47% / 68% | 77,812 | 284.9 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Adamant Mallet | 7.8 | 6.9 – 63.4 | 8.36 | 57% / 52% | 70,319 | 257.4 |  | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Melee · Crush | Adamant Mallet | 15.8 | 14 – 69.7 | 3.47 | 61% / 69% | 63,018 | 230.7 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Adamant Mallet | 8.2 | 7.3 – 30.1 | 7.93 | 35% / 91% | 134,948 | 494 |  | 3.64 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Ironsteel Polearm | 37 | 30.2 – 42.6 | 1.49 | 42% / 50% | 71,919 | 263.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Stab | Ironsteel Polearm | 24.8 | 20.2 – 28.6 | 2.62 | 36% / 74% | 109,538 | 401 |  | 1.73 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Crush | Adamant Mallet | 3.9 | 3.4 – 45 | 16.8 | 5% / 75% | 110,880 | 405.9 |  | 0.93 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Melee · Crush | Adamant Mallet | 0.2 | 0.2 – 19.5 | 283.08 | 26% / 63% | 93,961 | 344 |  | 14.38 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Melee · Stab | Ironsteel Polearm | 11.8 | 9.7 – 13.7 | 5.49 | 29% / 79% | 141,843 | 519.2 |  | 25.09 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Magic Bow | 463.1 | 347.2 – 591 | 0.03 | 91% / 4% | 48 | 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Magic Bow | 473.6 | 354.6 – 610.1 | 0.03 | 9% / 5% | 41 | 0.1 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Long-Range | Magic Bow | 470.4 | 352.7 – 603.4 | 0.03 | 91% / 4% | 18 | 0.1 | 624 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Magic Bow | 400.6 | 305.7 – 495 | 0.04 | 89% / 7% | 171 | 0.6 | 710 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Magic Bow | 412.5 | 314.3 – 513.8 | 0.04 | 89% / 7% | 91 | 0.3 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Magic Bow | 372.4 | 287.5 – 455.5 | 0.04 | 89% / 8% | 214 | 0.8 | 744 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Magic Bow | 364.3 | 281.8 – 446.2 | 0.04 | 87% / 8% | 126 | 0.5 | 754 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Magic Bow | 355.5 | 274.7 – 436 | 0.07 | 79% / 11% | 716 | 2.6 | 765 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Magic Bow | 318.4 | 249.8 – 382.3 | 0.05 | 86% / 11% | 456 | 1.7 | 810 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Magic Bow | 337.1 | 261 – 409 | 0.07 | 79% / 17% | 1,072 | 3.9 | 788 Sea Griffin Arrow | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Powerful | Adamant 2H Crossbow | 284.8 | 228.2 – 336.9 | 0.05 | 82% / 13% | 1,065 | 3.9 | 710 Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Magic Bow | 332 | 258 – 401.6 | 0.07 | 8% / 14% | 808 | 3 | 794 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Magic Bow | 226.2 | 185.1 – 262.5 | 0.07 | 78% / 17% | 2,157 | 7.9 | 923 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Magic Bow | 238.6 | 193.3 – 278.5 | 0.1 | 72% / 32% | 7,810 | 28.6 | 908 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Magic Bow | 162.6 | 133.9 – 186.1 | 0.28 | 57% / 3% | 12,792 | 46.8 | 1,001 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Magic Bow | 215.5 | 176.5 – 249.7 | 0.16 | 69% / 26% | 8,256 | 30.2 | 936 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Adamant 2H Crossbow | 115.3 | 94.1 – 131.9 | 0.39 | 52% / 4% | 21,817 | 79.9 | 882 Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Adamant 2H Crossbow | 171.2 | 141.3 – 195.6 | 0.26 | 73% / 29% | 7,248 | 26.5 | 826 Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Accurate | Magic Bow | 198.7 | 163.2 – 229 | 0.13 | 66% / 29% | 8,657 | 31.7 | 957 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Adamant 2H Crossbow | 153 | 125.6 – 175.2 | 0.23 | 51% / 45% | 16,848 | 61.7 | 844 Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Magic Bow | 105.9 | 86.4 – 121.3 | 0.42 | 55% / 52% | 35,288 | 129.2 | 1,070 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Accurate | Magic Bow | 81.2 | 66.2 – 93.2 | 0.55 | 42% / 53% | 26,605 | 97.4 | 1,101 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Adamant 2H Crossbow | 190.3 | 156.4 – 218.5 | 0.18 | 68% / 36% | 12,558 | 46 | 806 Bone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Magic Bow | 67 | 54.4 – 77 | 0.67 | 43% / 43% | 37,718 | 138.1 | 1,118 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Adamant 2H Crossbow | 95 | 77.4 – 108.8 | 0.37 | 55% / 39% | 22,573 | 82.6 | 903 Bone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Adamant 2H Crossbow | 55.7 | 45.3 – 64 | 0.81 | 39% / 45% | 37,849 | 138.6 | 943 Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Magic Bow | 68.9 | 56 – 79.1 | 0.65 | 44% / 5% | 45,120 | 165.2 | 1,116 Sea Griffin Arrow | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Magic Bow | 32.6 | 26.6 – 37.5 | 1.99 | 35% / 68% | 56,305 | 206.1 | 1,160 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Adamant 2H Crossbow | 63.8 | 51.7 – 73.3 | 0.55 | 43% / 46% | 36,442 | 133.4 | 935 Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Adamant 2H Crossbow | 78.8 | 64.3 – 90.5 | 0.57 | 55% / 53% | 26,985 | 98.8 | 920 Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Adamant 2H Crossbow | 33.8 | 27.5 – 38.9 | 1.33 | 3% / 71% | 66,250 | 242.5 | 966 Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Adamant 2H Crossbow | 43 | 35.1 – 49.6 | 1.28 | 36% / 52% | 41,359 | 151.4 | 956 Bone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Accurate | Magic Bow | 24.1 | 19.7 – 27.8 | 2.7 | 36% / 6% | 53,986 | 197.6 | 1,170 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Accurate | Magic Bow | 30.8 | 25.1 – 35.5 | 1.78 | 29% / 68% | 68,363 | 250.2 | 1,162 Sea Griffin Arrow | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Magic Bow | 77.8 | 63.5 – 89.3 | 0.83 | 32% / 63% | 72,024 | 263.7 | 1,105 Sea Griffin Arrow | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Adamant 2H Crossbow | 28.3 | 23.1 – 32.6 | 1.94 | 31% / 57% | 67,268 | 246.2 | 971 Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Magic Bow | 16.5 | 13.5 – 19.1 | 3.93 | 25% / 75% | 93,665 | 342.9 | 1,180 Sea Griffin Arrow | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Adamant 2H Crossbow | 0.8 | 0.7 – 38.4 | 86.91 | 44% / 63% | 91,623 | 335.4 | 999 Bone Bolts | 0.02 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Ranged · Powerful | Adamant 2H Crossbow | 3.4 | 3 – 32.6 | 16.15 | 35% / 76% | 75,498 | 276.4 | 996 Bone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Adamant 2H Crossbow | 13.3 | 11.8 – 45.3 | 4.9 | 51% / 69% | 88,857 | 325.3 | 986 Bone Bolts | 0 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Adamant 2H Crossbow | 16.8 | 13.8 – 19.4 | 3.27 | 24% / 64% | 100,144 | 366.6 | 983 Bone Bolts | 0.56 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Magic Bow | 10.4 | 8.5 – 12.1 | 6.23 | 19% / 79% | 126,260 | 462.2 | 1,187 Sea Griffin Arrow | 7.07 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Powerful | Adamant 2H Crossbow | 0.1 | 0.1 – 18.3 | 451.49 | 25% / 8% | 126,956 | 464.7 | 1,000 Bone Bolts | 5.26 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Powerful | Adamant 2H Crossbow | — | 0 – 12.7 | ∞ | 22% / 74% |  |  | 0 Bone Bolts | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Magic Bow | 4.8 | 3.9 – 5.6 | 13.42 | 15% / 82% | 158,268 | 579.4 | 1,194 Sea Griffin Arrow | 37.53 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 505.2 | 371.3 – 661.2 | 0.03 | 91% / 6% | 16 | 0.1 | 3,880 Air Rune, 1,293 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 481 | 358.5 – 622.3 | 0.03 | 88% / 9% | 111 | 0.4 | 4,077 Air Rune, 1,359 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 488.9 | 362.8 – 635 | 0.03 | 87% / 3% | 26 | 0.1 | 4,012 Air Rune, 1,338 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 452.7 | 340.3 – 577.8 | 0.03 | 89% / 9% | 74 | 0.3 | 4,308 Air Rune, 1,436 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 419.1 | 318.9 – 527.9 | 0.04 | 84% / 12% | 232 | 0.8 | 4,582 Air Rune, 1,527 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 419.8 | 319.4 – 527.6 | 0.04 | 86% / 11% | 103 | 0.4 | 4,577 Air Rune, 1,526 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Fire Wave | 376.4 | 290.6 – 467.2 | 0.04 | 78% / 5% | 146 | 0.5 | 4,109 Fire Rune, 822 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Mystic Water Wand + Air Surge | 418.4 | 318.4 – 527.7 | 0.06 | 78% / 15% | 422 | 1.5 | 4,588 Air Rune, 1,529 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 372.5 | 288.1 – 461.4 | 0.04 | 8% / 15% | 270 | 1 | 4,962 Air Rune, 1,654 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Mystic Water Wand + Water Wave | 293.3 | 234.3 – 348 | 0.09 | 57% / 31% | 2,609 | 9.6 | 4,674 Water Rune, 935 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Mystic Water Wand + Air Surge | 351.3 | 271.3 – 429.8 | 0.04 | 82% / 18% | 758 | 2.8 | 5,135 Air Rune, 1,712 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Empowered | Mystic Water Staff + Earth Wave | 296.7 | 236.4 – 352.8 | 0.08 | 68% / 1% | 822 | 3 | 3,805 Earth Rune, 761 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Mystic Water Staff + Water Wave | 181.6 | 149.9 – 207.8 | 0.08 | 58% / 14% | 2,197 | 8 | 4,445 Water Rune, 889 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Mystic Water Staff + Fire Wave | 155.8 | 128 – 178.6 | 0.16 | 4% / 61% | 19,622 | 71.8 | 4,588 Fire Rune, 918 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 77.4 | 63.1 – 88.8 | 0.58 | 25% / 55% | 30,182 | 110.5 | 5,024 Fire Rune, 1,005 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Mystic Water Wand + Earth Wave | 283.7 | 227.2 – 335.4 | 0.12 | 71% / 34% | 7,304 | 26.7 | 4,739 Earth Rune, 948 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 45.4 | 37 – 52.3 | 0.99 | 18% / 66% | 44,050 | 161.2 | 5,202 Fire Rune, 1,040 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 102.2 | 83.1 – 117.1 | 0.44 | 37% / 21% | 6,610 | 24.2 | 4,886 Fire Rune, 977 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Mystic Water Staff + Earth Wave | 120.6 | 98.4 – 137.8 | 0.21 | 37% / 21% | 8,006 | 29.3 | 4,784 Earth Rune, 957 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Mystic Water Staff + Air Surge | 64.4 | 52.3 – 74 | 0.54 | 18% / 69% | 32,064 | 117.4 | 6,116 Air Rune, 2,038 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 44.8 | 36.5 – 51.6 | 1 | 22% / 74% | 60,710 | 222.2 | 5,205 Fire Rune, 1,041 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Air Surge | 36.1 | 29.4 – 41.5 | 1.25 | 18% / 73% | 42,218 | 154.6 | 6,304 Air Rune, 2,102 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Mystic Water Staff + Air Surge | 108.3 | 88.3 – 124 | 0.32 | 31% / 26% | 11,253 | 41.2 | 5,823 Air Rune, 1,941 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Mystic Water Wand + Fire Wave | 105.2 | 85.7 – 120.5 | 0.43 | 49% / 55% | 37,710 | 138.1 | 5,952 Fire Rune, 1,190 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Mystic Water Staff + Fire Wave | 137.9 | 113.2 – 157.9 | 0.25 | 62% / 54% | 24,386 | 89.3 | 4,688 Fire Rune, 938 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Mystic Water Wand + Earth Wave | 86.4 | 70.6 – 99 | 0.52 | 44% / 59% | 39,083 | 143.1 | 6,080 Earth Rune, 1,216 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 28 | 22.8 – 32.2 | 1.61 | 17% / 39% | 40,628 | 148.7 | 5,299 Fire Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 12.5 | 10.2 – 14.5 | 5.2 | 13% / 82% | 75,735 | 277.2 | 5,385 Water Rune, 1,077 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Mystic Water Wand + Air Surge | 106.3 | 86.8 – 121.8 | 0.33 | 46% / 59% | 37,475 | 137.2 | 7,133 Air Rune, 2,378 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Fire Wave | 28.7 | 23.4 – 33 | 1.57 | 18% / 39% | 22,949 | 84 | 5,295 Fire Rune, 1,059 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Mystic Water Staff + Air Surge | 12 | 9.8 – 13.9 | 3.74 | 1% / 82% | 85,178 | 311.8 | 6,465 Air Rune, 2,155 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Surge | 63.6 | 51.6 – 73.1 | 0.86 | 4% / 63% | 42,188 | 154.4 | 7,481 Air Rune, 2,494 Death Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Air Surge | 36.1 | 29.4 – 41.5 | 1.8 | 39% / 7% | 52,814 | 193.3 | 6,305 Air Rune, 2,102 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Empowered | Mystic Water Staff + Air Surge | 13.4 | 10.9 – 15.5 | 4.12 | 12% / 8% | 89,074 | 326.1 | 6,456 Air Rune, 2,152 Death Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 29.3 | 23.9 – 33.8 | 2.22 | 12% / 53% | 70,121 | 256.7 | 5,292 Water Rune, 1,058 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Surge | 43.8 | 35.7 – 50.5 | 1.26 | 34% / 67% | 67,542 | 247.2 | 7,643 Air Rune, 2,548 Death Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 6.1 | 4.9 – 7 | 10.71 | 9% / 85% | 115,929 | 424.4 | 5,421 Water Rune, 1,084 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Air Surge | 6.7 | 6 – 61.2 | 9.65 | 52% / 72% | 91,018 | 333.2 | 6,500 Air Rune, 2,167 Death Rune | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Mystic Water Staff + Air Surge | 2.7 | 2.4 – 19.7 | 20.08 | 18% / 85% | 90,568 | 331.5 | 6,527 Air Rune, 2,176 Death Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 4.6 | 4.1 – 16.9 | 14.13 | 18% / 59% | 82,339 | 301.4 | 5,429 Water Rune, 1,086 Death Rune | 0.12 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Mystic Water Wand + Air Surge | 26.4 | 21.5 – 30.4 | 2.08 | 27% / 73% | 98,858 | 361.9 | 7,785 Air Rune, 2,595 Death Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 3.8 | 3.1 – 4.4 | 17.09 | 7% / 87% | 148,900 | 545.1 | 5,433 Water Rune, 1,087 Death Rune | 16.62 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 9.3 | 7,703.03 | 12% / 87% | 146,587 | 536.6 | 5,454 Water Rune, 1,091 Death Rune | 12.97 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 0.2 | 0.2 – 30.4 | 256.76 | 39% / 8% | 112,280 | 411 | 5,453 Water Rune, 1,091 Death Rune | 10.51 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Mystic Water Staff + Water Wave | 1.7 | 1.4 – 2 | 38.05 | 5% / 89% | 180,274 | 659.9 | 5,445 Water Rune, 1,089 Death Rune | 52.88 | Dragon's Pass |

### Mốc 60

165 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Rune Spear | 478.8 | 357.3 – 613.8 | 0.03 | 92% / 2% | 15 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Rune Spear | 485.1 | 360.7 – 624.7 | 0.03 | 92% / 3% | 10 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Rune Spear | 473.2 | 354.3 – 605.9 | 0.03 | 91% / 25% | 367 | 1.1 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Rune Spear | 445.9 | 335.6 – 564 | 0.03 | 91% / 3% | 55 | 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Rune Spear | 448.5 | 336.9 – 567.4 | 0.03 | 92% / 4% | 24 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Stab | Rune Spear | 413.4 | 314.9 – 513.9 | 0.04 | 9% / 4% | 71 | 0.2 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Stab | Rune Spear | 384.7 | 295.8 – 475.7 | 0.04 | 87% / 52% | 2,002 | 6.2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Stab | Rune Spear | 400.8 | 305.8 – 501.8 | 0.06 | 85% / 6% | 251 | 0.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Rune 2H Sword | 376 | 290.1 – 461.4 | 0.04 | 88% / 6% | 144 | 0.4 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Rune Spear | 410.8 | 313.1 – 511.1 | 0.06 | 88% / 1% | 304 | 0.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Rune Spear | 369.3 | 285.8 – 451.8 | 0.04 | 88% / 7% | 323 | 1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Stab | Rune Spear | 342.2 | 264 – 416.4 | 0.07 | 79% / 72% | 6,206 | 19.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Rune Spear | 232.2 | 189.1 – 270 | 0.07 | 73% / 76% | 12,764 | 39.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Rune Spear | 328.7 | 256 – 397 | 0.08 | 84% / 18% | 2,747 | 8.5 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Rune Spear | 271 | 215.8 – 318.8 | 0.17 | 81% / 17% | 4,472 | 13.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Rune 2H Sword | 308.8 | 243.9 – 369.1 | 0.11 | 83% / 13% | 2,778 | 8.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Rune 2H Sword | 209.4 | 171.8 – 242.5 | 0.21 | 75% / 23% | 8,337 | 25.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Rune Mallet | 180.4 | 149 – 206.4 | 0.25 | 71% / 83% | 25,846 | 80.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Rune Mallet | 214.2 | 175.5 – 248.3 | 0.12 | 71% / 83% | 30,620 | 94.9 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Rune 2H Sword | 278.6 | 222.3 – 329.2 | 0.13 | 75% / 26% | 6,364 | 19.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Rune Spear | 190.6 | 156.6 – 218.8 | 0.24 | 77% / 3% | 14,330 | 44.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Stab | Rune Spear | 182.5 | 150.5 – 208.9 | 0.25 | 75% / 31% | 10,786 | 33.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Rune Mallet | 199.7 | 164 – 230.2 | 0.17 | 66% / 86% | 34,704 | 107.5 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Rune 2H Sword | 148.9 | 122.2 – 170.4 | 0.3 | 72% / 21% | 13,952 | 43.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Rune Mallet | 168.6 | 139.1 – 192.7 | 0.21 | 74% / 22% | 9,816 | 30.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Rune Spear | 130.3 | 106.7 – 148.7 | 0.34 | 69% / 23% | 14,962 | 46.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Rune Spear | 50.1 | 41 – 57.8 | 0.9 | 29% / 88% | 91,997 | 285.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Stab | Rune Spear | 85.9 | 70.2 – 98.5 | 0.76 | 67% / 47% | 30,709 | 95.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Rune Spear | 140.2 | 115.1 – 160.4 | 0.25 | 7% / 23% | 14,506 | 45 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Rune Mallet | 77.8 | 63.5 – 89.4 | 0.58 | 49% / 89% | 51,102 | 158.4 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Rune 2H Sword | 96 | 78.2 – 109.8 | 0.47 | 61% / 53% | 38,909 | 120.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Rune Spear | 108.8 | 88.7 – 124.6 | 0.51 | 66% / 26% | 17,041 | 52.8 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Rune 2H Sword | 49.1 | 40.1 – 56.7 | 1.32 | 5% / 33% | 24,857 | 77 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Stab | Rune Spear | 97.3 | 79.2 – 111.3 | 0.56 | 67% / 46% | 37,182 | 115.2 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Stab | Rune Spear | 54.1 | 44.1 – 62.3 | 1.2 | 2% / 9% | 117,748 | 364.9 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Rune Spear | 79.9 | 65.2 – 91.7 | 0.69 | 62% / 3% | 29,484 | 91.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Stab | Rune Spear | 53 | 43.2 – 61 | 1.23 | 57% / 59% | 61,347 | 190.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Rune Mallet | 17.9 | 15.8 – 86.5 | 3.64 | 67% / 39% | 49,756 | 154.2 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Melee · Slash | Rune 2H Sword | 41.6 | 33.9 – 47.9 | 1.93 | 4% / 41% | 35,229 | 109.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Melee · Crush | Rune Mallet | 29.1 | 25.8 – 91.2 | 1.89 | 7% / 6% | 50,227 | 155.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Rune Mallet | 17.3 | 15.3 – 47.1 | 3.76 | 48% / 91% | 126,895 | 393.2 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Melee · Block | Rune 2H Sword | 41.8 | 34.1 – 48.1 | 1.91 | 45% / 44% | 65,046 | 201.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Rune Spear | 54.5 | 44.4 – 62.7 | 1.01 | 53% / 37% | 49,851 | 154.5 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Stab | Rune Spear | 36.6 | 29.8 – 42.1 | 1.77 | 46% / 67% | 91,397 | 283.2 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Crush | Rune Mallet | 11 | 9.7 – 64.8 | 5.93 | 62% / 68% | 93,521 | 289.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Melee · Slash | Rune 2H Sword | 40.4 | 32.9 – 46.5 | 1.98 | 43% / 68% | 89,613 | 277.7 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Melee · Crush | Rune Mallet | 20.2 | 16.5 – 23.4 | 3.96 | 29% / 91% | 117,965 | 365.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Melee · Stab | Rune Spear | 27.2 | 22.2 – 31.4 | 2.94 | 38% / 48% | 81,943 | 253.9 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Melee · Crush | Rune Mallet | 2.1 | 1.8 – 31.2 | 31.33 | 36% / 53% | 74,897 | 232.1 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Melee · Crush | Rune Mallet | 33.2 | 27.1 – 38.2 | 2.41 | 45% / 47% | 67,817 | 210.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Melee · Crush | Rune Mallet | 17.4 | 14.2 – 20.1 | 4.6 | 27% / 91% | 129,101 | 400.1 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Melee · Slash | Rune 2H Sword | 23 | 18.8 – 26.6 | 3.47 | 35% / 49% | 76,696 | 237.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Melee · Crush | Rune Mallet | 15.1 | 12.3 – 17.4 | 5.3 | 27% / 91% | 130,926 | 405.7 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Melee · Crush | Rune Mallet | 6.5 | 5.2 – 7.5 | 12.38 | 11% / 92% | 160,079 | 496.1 |  | 5.65 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Melee · Stab | Rune Spear | 18 | 14.7 – 20.8 | 3.61 | 36% / 73% | 123,155 | 381.6 |  | 0.1 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 472.2 | 353.8 – 603.5 | 0.03 | 92% / 3% | 37 | 0.1 | 622 Rune Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 478.4 | 357.2 – 613.3 | 0.03 | 91% / 4% | 31 | 0.1 | 615 Rune Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 485.6 | 361 – 625.7 | 0.03 | 92% / 3% | 14 | 0 | 606 Rune Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 428.1 | 325.3 – 535.8 | 0.04 | 9% / 5% | 126 | 0.4 | 676 Rune Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 434.5 | 329.4 – 546.6 | 0.04 | 9% / 5% | 66 | 0.2 | 668 Rune Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 397.3 | 303.1 – 489.4 | 0.04 | 9% / 6% | 160 | 0.5 | 714 Rune Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 405.4 | 309.2 – 502.3 | 0.04 | 89% / 6% | 88 | 0.3 | 704 Rune Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Hard Oak Bow | 381.8 | 294 – 475.4 | 0.07 | 83% / 9% | 490 | 1.5 | 733 Rune Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 350.1 | 270.3 – 425.5 | 0.04 | 88% / 9% | 323 | 1 | 772 Rune Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Hard Oak Bow | 376.5 | 290.6 – 467.4 | 0.07 | 83% / 13% | 663 | 2 | 740 Rune Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Hard Oak Bow | 312.4 | 246.1 – 374 | 0.05 | 81% / 1% | 723 | 2.2 | 818 Rune Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Hard Oak Bow | 367.7 | 284.5 – 454.2 | 0.07 | 84% / 11% | 460 | 1.4 | 750 Rune Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Rune 2H Crossbow | 266.2 | 213 – 312.7 | 0.06 | 82% / 13% | 1,326 | 4.1 | 729 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Rune 2H Crossbow | 287.2 | 230.4 – 340.1 | 0.09 | 78% / 25% | 5,081 | 15.8 | 707 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Hard Oak Bow | 203.9 | 167 – 235.5 | 0.22 | 66% / 23% | 8,306 | 25.7 | 951 Rune Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Hard Oak Bow | 256.4 | 206.1 – 301.1 | 0.14 | 75% / 2% | 5,625 | 17.4 | 886 Rune Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Rune 2H Crossbow | 165.5 | 136.4 – 189.3 | 0.27 | 66% / 3% | 14,115 | 43.7 | 831 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Rune 2H Crossbow | 215.1 | 176.2 – 249.2 | 0.21 | 8% / 21% | 4,487 | 13.9 | 781 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Rune 2H Crossbow | 247.8 | 200.1 – 291.2 | 0.1 | 8% / 21% | 5,311 | 16.5 | 747 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Rune 2H Crossbow | 221.6 | 181.5 – 256.9 | 0.16 | 65% / 34% | 10,702 | 33.2 | 774 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Rune 2H Crossbow | 141.7 | 116.3 – 162.1 | 0.32 | 65% / 4% | 24,235 | 75.1 | 856 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Accurate | Hard Oak Bow | 119.7 | 97.7 – 136.8 | 0.38 | 55% / 41% | 18,112 | 56.1 | 1,054 Rune Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Rune 2H Crossbow | 241.3 | 195.6 – 282.4 | 0.14 | 77% / 27% | 7,852 | 24.3 | 754 Emerald Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Hard Oak Bow | 99.3 | 80.7 – 113.8 | 0.45 | 55% / 33% | 26,449 | 82 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Rune 2H Crossbow | 135 | 110.7 – 154.3 | 0.26 | 68% / 3% | 15,599 | 48.3 | 862 Emerald Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Rune 2H Crossbow | 93.4 | 76.2 – 106.8 | 0.48 | 56% / 35% | 26,108 | 80.9 | 905 Emerald Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Rune 2H Crossbow | 103 | 83.8 – 118 | 0.44 | 58% / 38% | 30,127 | 93.4 | 895 Emerald Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 52.8 | 43.1 – 60.8 | 1.23 | 47% / 6% | 45,225 | 140.2 | 946 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Rune 2H Crossbow | 104.3 | 85 – 119.5 | 0.34 | 59% / 35% | 25,105 | 77.8 | 894 Emerald Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Rune 2H Crossbow | 115.6 | 94.3 – 132.2 | 0.39 | 68% / 4% | 17,820 | 55.2 | 882 Emerald Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Rune 2H Crossbow | 60.5 | 49.1 – 69.6 | 0.74 | 44% / 63% | 53,583 | 166.1 | 938 Emerald Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Rune 2H Crossbow | 75 | 61.1 – 86.1 | 0.73 | 53% / 4% | 29,123 | 90.2 | 924 Emerald Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Accurate | Hard Oak Bow | 38.4 | 31.3 – 44.2 | 1.69 | 48% / 5% | 42,280 | 131 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Accurate | Hard Oak Bow | 48.5 | 39.6 – 56 | 1.13 | 38% / 59% | 54,830 | 169.9 | 1,141 Rune Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 117.7 | 95.9 – 134.5 | 0.55 | 44% / 52% | 53,173 | 164.8 | 880 Emerald Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Rune 2H Crossbow | 51.2 | 41.8 – 59 | 1.07 | 46% / 45% | 49,639 | 153.8 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 27.3 | 22.3 – 31.5 | 2.38 | 34% / 69% | 80,049 | 248.1 | 972 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Rune 2H Crossbow | 7.1 | 6.3 – 64.8 | 9.14 | 6% / 53% | 73,300 | 227.2 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Ranged · Accurate | Hard Oak Bow | 32.5 | 26.5 – 37.4 | 2.46 | 38% / 59% | 55,384 | 171.6 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Ranged · Long-Range | Rune 2H Crossbow | 14.3 | 12.7 – 63.8 | 3.85 | 57% / 69% | 64,022 | 198.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Rune 2H Crossbow | 29.1 | 25.8 – 69.8 | 2.24 | 65% / 6% | 70,933 | 219.8 | 970 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Ranged · Accurate | Hard Oak Bow | 19.4 | 15.8 – 22.4 | 4.13 | 25% / 62% | 102,290 | 317 | 1,176 Rune Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Rune 2H Crossbow | 31.4 | 25.6 – 36.1 | 1.75 | 36% / 55% | 80,319 | 248.9 | 968 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 17.7 | 14.5 – 20.5 | 3.67 | 26% / 75% | 111,600 | 345.8 | 982 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 3.2 | 2.9 – 39.4 | 20.2 | 43% / 75% | 112,076 | 347.3 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 21.8 | 17.8 – 25.1 | 3.68 | 28% / 74% | 108,330 | 335.7 | 978 Emerald Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 38.8 | 31.6 – 44.6 | 2.06 | 51% / 63% | 69,052 | 214 | 960 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 14.8 | 12.1 – 17.2 | 5.39 | 25% / 63% | 117,684 | 364.7 | 985 Emerald Bolts | 0.39 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 0.2 | 0.2 – 27.7 | 258.2 | 39% / 66% | 100,584 | 311.7 | 1,000 Emerald Bolts | 1.41 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 21.4 | 17.4 – 24.7 | 3.75 | 34% / 6% | 93,409 | 289.5 | 978 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 33.9 | 27.6 – 39 | 2.36 | 49% / 64% | 77,543 | 240.3 | 966 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Ranged · Accurate | Hard Oak Bow | 17.8 | 14.5 – 20.5 | 4.51 | 33% / 65% | 109,142 | 338.2 | 1,178 Rune Arrows | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Ranged · Powerful | Rune 2H Crossbow | 29.1 | 23.7 – 33.5 | 2.75 | 48% / 65% | 80,042 | 248 | 970 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Ranged · Long-Range | Rune 2H Crossbow | 16.3 | 13.3 – 18.9 | 4.91 | 26% / 69% | 104,860 | 324.9 | 983 Emerald Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Rune 2H Crossbow | 8.5 | 6.9 – 9.8 | 7.66 | 2% / 79% | 143,301 | 444.1 | 991 Emerald Bolts | 2.96 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 508.1 | 372.8 – 665.2 | 0.03 | 92% / 5% | 13 | 0 | 4,499 Air Rune, 643 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 497.7 | 367.4 – 649 | 0.03 | 9% / 7% | 87 | 0.3 | 4,598 Air Rune, 657 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 501.8 | 369.6 – 655.8 | 0.03 | 9% / 2% | 19 | 0.1 | 4,559 Air Rune, 651 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 475 | 355.3 – 611.5 | 0.03 | 91% / 7% | 56 | 0.2 | 4,814 Air Rune, 688 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 443.8 | 334.4 – 564.1 | 0.03 | 87% / 1% | 180 | 0.6 | 5,111 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 443.6 | 334.4 – 563.3 | 0.03 | 89% / 9% | 80 | 0.2 | 5,112 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Water Fury Wand + Fire Surge | 413.1 | 314.7 – 518.6 | 0.04 | 83% / 4% | 104 | 0.3 | 4,631 Fire Rune, 1,544 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Water Fury Wand + Air Vortex | 439.4 | 332.1 – 558.3 | 0.06 | 84% / 12% | 263 | 0.8 | 5,153 Air Rune, 736 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 397 | 303.1 – 496.5 | 0.04 | 85% / 12% | 175 | 0.5 | 5,556 Air Rune, 794 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Water Fury Wand + Water Surge | 352.4 | 272.2 – 431.4 | 0.07 | 69% / 25% | 1,792 | 5.5 | 5,126 Water Rune, 1,709 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Vortex | 389.9 | 298.5 – 483.7 | 0.04 | 86% / 15% | 456 | 1.4 | 5,624 Air Rune, 803 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Focused | Water Fury Wand + Earth Surge | 336.6 | 260.7 – 408.2 | 0.07 | 69% / 7% | 494 | 1.5 | 5,255 Earth Rune, 1,752 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Skulls Staff + Water Surge | 234.9 | 190.8 – 273.6 | 0.06 | 65% / 1% | 1,382 | 4.3 | 4,978 Water Rune, 1,660 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Skulls Staff + Fire Surge | 202.2 | 165.7 – 233.4 | 0.12 | 49% / 52% | 14,776 | 45.8 | 5,196 Fire Rune, 1,732 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Focused | Water Fury Wand + Fire Surge | 117.7 | 96 – 134.6 | 0.38 | 32% / 44% | 21,288 | 66 | 7,040 Fire Rune, 2,347 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Water Fury Wand + Earth Surge | 337.9 | 261.5 – 410.1 | 0.1 | 79% / 27% | 4,665 | 14.5 | 5,245 Earth Rune, 1,748 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Focused | Water Fury Wand + Fire Surge | 69.5 | 56.5 – 79.8 | 0.65 | 23% / 57% | 34,813 | 107.9 | 7,433 Fire Rune, 2,478 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Skulls Staff + Fire Surge | 134.2 | 110 – 153.2 | 0.34 | 45% / 16% | 4,357 | 13.5 | 5,650 Fire Rune, 1,883 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Skulls Staff + Earth Surge | 158.1 | 130 – 181.1 | 0.16 | 45% / 16% | 5,234 | 16.2 | 5,490 Earth Rune, 1,830 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Focused | Water Fury Wand + Air Vortex | 93.8 | 76.5 – 107.3 | 0.37 | 23% / 61% | 25,823 | 80 | 8,441 Air Rune, 1,206 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Skulls Staff + Fire Surge | 62.9 | 51 – 72.3 | 0.71 | 26% / 69% | 51,924 | 160.9 | 6,126 Fire Rune, 2,042 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Focused | Water Fury Wand + Air Vortex | 55.4 | 45.1 – 63.7 | 0.81 | 22% / 66% | 35,444 | 109.8 | 8,806 Air Rune, 1,258 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Skulls Staff + Air Vortex | 146.7 | 120.5 – 167.8 | 0.24 | 37% / 19% | 7,444 | 23.1 | 6,495 Air Rune, 928 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Water Fury Wand + Fire Surge | 153.4 | 125.9 – 175.6 | 0.29 | 64% / 44% | 25,984 | 80.5 | 6,749 Fire Rune, 2,250 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Skulls Staff + Fire Surge | 170.1 | 140.4 – 194.4 | 0.21 | 67% / 43% | 16,914 | 52.4 | 5,410 Fire Rune, 1,803 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Water Fury Wand + Earth Surge | 133.9 | 109.8 – 152.9 | 0.34 | 6% / 49% | 28,155 | 87.2 | 6,908 Earth Rune, 2,303 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Skulls Staff + Fire Surge | 39.5 | 32.2 – 45.5 | 1.14 | 2% / 3% | 27,974 | 86.7 | 6,282 Fire Rune, 2,094 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 18.1 | 14.8 – 20.9 | 3.6 | 15% / 78% | 68,373 | 211.9 | 6,425 Water Rune, 2,142 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Water Fury Wand + Air Vortex | 159.6 | 131.3 – 182.7 | 0.22 | 62% / 5% | 26,985 | 83.6 | 7,815 Air Rune, 1,116 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Skulls Staff + Fire Surge | 41.5 | 33.9 – 47.8 | 1.08 | 22% / 29% | 15,805 | 49 | 6,268 Fire Rune, 2,089 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Focused | Water Fury Wand + Air Vortex | 18.8 | 15.3 – 21.7 | 2.4 | 13% / 78% | 76,673 | 237.6 | 9,155 Air Rune, 1,308 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Vortex | 105.8 | 86.3 – 121.1 | 0.52 | 57% / 55% | 32,150 | 99.6 | 8,327 Air Rune, 1,190 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Skulls Staff + Air Vortex | 51.8 | 42.2 – 59.6 | 1.26 | 48% / 64% | 43,789 | 135.7 | 7,234 Air Rune, 1,033 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Vortex | 20.5 | 16.7 – 23.6 | 2.69 | 15% / 76% | 79,579 | 246.6 | 9,139 Air Rune, 1,306 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 42.2 | 34.4 – 48.6 | 1.54 | 14% / 41% | 49,449 | 153.2 | 6,264 Water Rune, 2,088 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Vortex | 75 | 61.1 – 86.1 | 0.73 | 51% / 6% | 53,742 | 166.5 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 9 | 7.4 – 10.4 | 7.2 | 11% / 83% | 106,831 | 331.1 | 6,485 Water Rune, 2,162 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Skulls Staff + Air Vortex | 17.1 | 15.1 – 83.1 | 3.81 | 59% / 66% | 76,155 | 236 | 7,504 Air Rune, 1,072 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Magic · Empowered | Skulls Staff + Air Vortex | 48.7 | 39.8 – 56.2 | 1.64 | 38% / 7% | 54,770 | 169.7 | 7,257 Air Rune, 1,037 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Skulls Staff + Air Vortex | 6.5 | 5.7 – 28 | 8.53 | 22% / 83% | 83,654 | 259.2 | 7,586 Air Rune, 1,084 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 9.1 | 8 – 25 | 7.17 | 22% / 47% | 61,924 | 191.9 | 6,485 Water Rune, 2,162 Death Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Magic · Focused | Water Fury Wand + Fire Surge | 36.9 | 30.1 – 42.5 | 2.17 | 34% / 71% | 97,806 | 303.1 | 7,699 Fire Rune, 2,566 Death Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Vortex | 47.2 | 38.6 – 54.5 | 1.17 | 4% / 67% | 82,750 | 256.4 | 8,884 Air Rune, 1,269 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 5.7 | 4.6 – 6.6 | 11.41 | 8% / 85% | 138,995 | 430.7 | 6,507 Water Rune, 2,169 Death Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 0.7 | 0.6 – 13.8 | 99.79 | 15% / 86% | 137,201 | 425.2 | 6,541 Water Rune, 2,180 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Magic · Focused | Water Fury Wand + Air Vortex | 7.2 | 5.8 – 8.3 | 11.14 | 8% / 84% | 133,992 | 415.2 | 9,265 Air Rune, 1,324 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Magic · Empowered | Skulls Staff + Earth Surge | 10 | 8.2 – 11.6 | 7.97 | 13% / 51% | 61,890 | 191.8 | 6,478 Earth Rune, 2,160 Death Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Magic · Focused | Water Fury Wand + Fire Surge | 23.9 | 19.5 – 27.6 | 3.35 | 29% / 73% | 116,456 | 360.9 | 7,805 Fire Rune, 2,602 Death Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 3.2 | 2.9 – 44.8 | 20.04 | 47% / 76% | 100,180 | 310.4 | 6,524 Water Rune, 2,175 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Magic · Empowered | Skulls Staff + Air Vortex | 28.2 | 23 – 32.5 | 2.84 | 35% / 7% | 95,379 | 295.6 | 7,417 Air Rune, 1,060 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Magic · Empowered | Skulls Staff + Earth Surge | 8.6 | 7 – 9.9 | 9.34 | 12% / 52% | 70,111 | 217.3 | 6,488 Earth Rune, 2,163 Death Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Magic · Empowered | Skulls Staff + Air Vortex | 23.8 | 19.4 – 27.5 | 3.36 | 33% / 74% | 108,295 | 335.6 | 7,451 Air Rune, 1,064 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Magic · Empowered | Skulls Staff + Earth Surge | 7.4 | 6 – 8.6 | 10.8 | 12% / 54% | 72,672 | 225.2 | 6,496 Earth Rune, 2,165 Death Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Magic · Empowered | Skulls Staff + Air Vortex | 5.6 | 4.5 – 6.5 | 14.28 | 8% / 62% | 101,037 | 313.1 | 7,593 Air Rune, 1,085 Decay Rune | 0.82 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Skulls Staff + Water Surge | 2.6 | 2.1 – 3 | 24.84 | 6% / 87% | 170,006 | 526.8 | 6,528 Water Rune, 2,176 Death Rune | 9.84 | Dragon's Pass |

### Mốc 70

165 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 485.3 | 360.8 – 624.1 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 488.1 | 362.3 – 628.6 | 0.03 | 93% / 2% | 7 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 478.3 | 357.1 – 613.1 | 0.03 | 92% / 22% | 318 | 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 452.6 | 339.1 – 573 | 0.03 | 92% / 3% | 43 | 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 457.1 | 342.6 – 580.1 | 0.03 | 93% / 3% | 18 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Dawnsteel Spear | 437.4 | 331 – 549.9 | 0.03 | 91% / 3% | 53 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 400.9 | 306 – 495.5 | 0.04 | 89% / 46% | 1,717 | 1.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Slash | Dawnsteel Spear | 429.7 | 326.4 – 540.8 | 0.06 | 88% / 5% | 186 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Dawnsteel Spear | 398.9 | 304.4 – 491.9 | 0.04 | 9% / 4% | 107 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Dawnsteel Spear | 423.7 | 322.2 – 529.9 | 0.06 | 9% / 8% | 204 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 391.4 | 298.7 – 481.1 | 0.04 | 9% / 5% | 225 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Stab | Dawnsteel Spear | 367.9 | 284.6 – 454.4 | 0.07 | 83% / 69% | 5,314 | 6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Dawnsteel Spear | 265.3 | 212.5 – 311.9 | 0.06 | 79% / 74% | 11,086 | 12.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Dawnsteel Spear | 359.6 | 278 – 439.8 | 0.07 | 87% / 14% | 1,788 | 2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Dawnsteel Spear | 308 | 243.4 – 367.9 | 0.15 | 84% / 13% | 2,868 | 3.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Dawnsteel 2H Sword | 336.1 | 260.4 – 407.6 | 0.1 | 86% / 1% | 1,915 | 2.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Dawnsteel Spear | 244.2 | 197.7 – 286.4 | 0.18 | 8% / 18% | 5,462 | 6.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Dawnsteel Mallet | 208.4 | 170.9 – 241.1 | 0.22 | 77% / 82% | 23,022 | 26 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Dawnsteel Mallet | 251.1 | 202.3 – 295.2 | 0.1 | 77% / 82% | 26,892 | 30.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Dawnsteel Spear | 315.2 | 247.9 – 377.9 | 0.11 | 8% / 2% | 4,183 | 4.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Dawnsteel Spear | 218.7 | 179.3 – 253.4 | 0.21 | 82% / 23% | 9,706 | 11 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Stab | Dawnsteel Spear | 211.2 | 173.2 – 244.7 | 0.21 | 8% / 24% | 7,301 | 8.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Dawnsteel Mallet | 233.9 | 190.2 – 272.4 | 0.15 | 74% / 84% | 30,930 | 35 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Dawnsteel 2H Sword | 175.2 | 144.8 – 200.2 | 0.26 | 78% / 16% | 9,857 | 11.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Dawnsteel Mallet | 193.8 | 159.5 – 222.9 | 0.18 | 79% / 17% | 6,924 | 7.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Dawnsteel Spear | 162 | 133.4 – 185.4 | 0.28 | 75% / 18% | 10,500 | 11.9 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Dawnsteel Spear | 76.4 | 62.2 – 87.7 | 0.59 | 39% / 87% | 84,097 | 95.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Stab | Dawnsteel Spear | 109.2 | 89 – 125 | 0.59 | 74% / 37% | 21,437 | 24.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Dawnsteel Spear | 168.9 | 139.3 – 193 | 0.21 | 77% / 18% | 10,242 | 11.6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Dawnsteel Mallet | 105.7 | 86.2 – 121.1 | 0.43 | 61% / 88% | 46,625 | 52.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Dawnsteel Spear | 123 | 100.5 – 140.5 | 0.37 | 7% / 41% | 27,257 | 30.8 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Dawnsteel Spear | 134.9 | 110.6 – 154.2 | 0.41 | 73% / 21% | 12,131 | 13.7 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Dawnsteel Spear | 69.9 | 56.9 – 80.3 | 0.93 | 61% / 25% | 17,669 | 20 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Stab | Dawnsteel Spear | 122 | 99.7 – 139.4 | 0.45 | 74% / 36% | 25,960 | 29.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Stab | Dawnsteel Spear | 79.7 | 65.1 – 91.5 | 0.82 | 27% / 89% | 108,580 | 122.8 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Dawnsteel Spear | 105.1 | 85.7 – 120.4 | 0.52 | 7% / 24% | 21,105 | 23.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Stab | Dawnsteel Spear | 71.9 | 58.5 – 82.5 | 0.9 | 67% / 49% | 46,423 | 52.5 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Dawnsteel Mallet | 31.2 | 27.7 – 106 | 2.08 | 74% / 31% | 36,182 | 40.9 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Melee · Slash | Dawnsteel Spear | 63.9 | 51.8 – 73.4 | 1.25 | 53% / 32% | 25,157 | 28.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Melee · Crush | Dawnsteel Mallet | 43.8 | 38.9 – 111.6 | 1.26 | 76% / 5% | 38,556 | 43.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Dawnsteel Mallet | 29.2 | 25.9 – 66.9 | 2.23 | 6% / 9% | 119,394 | 135 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Melee · Block | Dawnsteel 2H Sword | 60.5 | 49.1 – 69.6 | 1.32 | 58% / 34% | 47,399 | 53.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Dawnsteel Spear | 75.8 | 61.7 – 87 | 0.73 | 64% / 29% | 35,996 | 40.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Stab | Dawnsteel Spear | 53.9 | 44 – 62 | 1.21 | 59% / 6% | 74,413 | 84.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Crush | Dawnsteel Mallet | 20.8 | 18.4 – 83.3 | 3.13 | 7% / 61% | 77,363 | 87.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Melee · Slash | Dawnsteel Spear | 59.9 | 48.7 – 69 | 1.33 | 56% / 6% | 72,521 | 82 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Melee · Crush | Dawnsteel Mallet | 31.4 | 25.6 – 36.1 | 2.55 | 39% / 91% | 111,447 | 126 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Melee · Stab | Dawnsteel Spear | 42.8 | 34.9 – 49.3 | 1.87 | 51% / 37% | 59,860 | 67.7 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Melee · Crush | Dawnsteel Mallet | 6.5 | 5.8 – 48.3 | 9.97 | 48% / 41% | 55,621 | 62.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Melee · Crush | Dawnsteel Mallet | 48.7 | 39.8 – 56.2 | 1.64 | 57% / 36% | 49,510 | 56 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Melee · Crush | Dawnsteel Mallet | 27.4 | 22.4 – 31.6 | 2.92 | 37% / 91% | 122,218 | 138.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Melee · Slash | Dawnsteel Spear | 35.9 | 29.2 – 41.2 | 2.23 | 47% / 38% | 55,788 | 63.1 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Melee · Crush | Dawnsteel Mallet | 23.4 | 19.1 – 27.1 | 3.41 | 36% / 91% | 124,234 | 140.4 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Melee · Stab | Dawnsteel Spear | 10.3 | 8.4 – 11.9 | 7.76 | 15% / 92% | 152,813 | 172.8 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Melee · Stab | Dawnsteel Spear | 29 | 23.6 – 33.4 | 2.24 | 49% / 67% | 105,282 | 119 |  | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 483.7 | 360 – 621.9 | 0.03 | 93% / 3% | 28 | 0 | 608 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 486.3 | 361.4 – 627 | 0.03 | 92% / 3% | 24 | 0 | 605 Dawnsteel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 491.7 | 364.2 – 636.6 | 0.03 | 92% / 2% | 11 | 0 | 598 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 441.9 | 333.5 – 557.1 | 0.03 | 91% / 4% | 96 | 0.1 | 659 Dawnsteel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 448 | 337 – 567.6 | 0.03 | 91% / 4% | 51 | 0.1 | 652 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 419.6 | 319.3 – 522.4 | 0.04 | 91% / 5% | 121 | 0.1 | 687 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 418.9 | 318.8 – 522.1 | 0.04 | 9% / 4% | 67 | 0.1 | 688 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Redwood Bow | 398.4 | 304 – 498.4 | 0.06 | 85% / 7% | 377 | 0.4 | 713 Dawnsteel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 377.7 | 289.9 – 463.2 | 0.04 | 89% / 7% | 243 | 0.3 | 738 Dawnsteel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Redwood Bow | 391.7 | 299.5 – 487.5 | 0.06 | 85% / 1% | 484 | 0.6 | 721 Dawnsteel Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Redwood Bow | 346.1 | 267.1 – 422.2 | 0.04 | 84% / 8% | 510 | 0.6 | 777 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Redwood Bow | 385.4 | 296.2 – 477 | 0.07 | 86% / 8% | 290 | 0.3 | 728 Dawnsteel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 301.7 | 239.6 – 358.9 | 0.05 | 85% / 1% | 856 | 1 | 692 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 310.7 | 245.1 – 371.7 | 0.08 | 82% / 2% | 3,563 | 4 | 683 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 243.7 | 197.3 – 285.7 | 0.18 | 72% / 17% | 5,440 | 6.2 | 752 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Redwood Bow | 294.2 | 234.9 – 349.3 | 0.12 | 78% / 16% | 3,933 | 4.5 | 840 Dawnsteel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 200.3 | 164.4 – 231 | 0.23 | 72% / 24% | 9,747 | 11 | 796 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 246 | 198.9 – 286.1 | 0.18 | 83% / 17% | 3,002 | 3.4 | 749 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Dawnsteel 2H Crossbow | 281.2 | 224.7 – 331.9 | 0.09 | 83% / 17% | 3,534 | 4 | 713 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Dawnsteel 2H Crossbow | 258.1 | 207.2 – 303 | 0.14 | 72% / 27% | 7,382 | 8.3 | 737 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 179 | 148 – 204.7 | 0.25 | 72% / 32% | 17,044 | 19.3 | 818 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 153.2 | 125.7 – 175.4 | 0.29 | 63% / 31% | 12,214 | 13.8 | 844 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Dawnsteel 2H Crossbow | 274.1 | 218.1 – 322.9 | 0.13 | 81% / 21% | 5,311 | 6 | 720 Dragon Bone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Redwood Bow | 127.1 | 104 – 145.1 | 0.35 | 62% / 26% | 19,013 | 21.5 | 1,045 Dawnsteel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Dawnsteel 2H Crossbow | 166.5 | 137.2 – 190.3 | 0.21 | 74% / 24% | 11,280 | 12.8 | 830 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 120.8 | 98.6 – 138 | 0.37 | 65% / 28% | 19,122 | 21.6 | 877 Dragon Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 132.4 | 108.5 – 151 | 0.34 | 66% / 3% | 20,927 | 23.7 | 865 Dragon Bone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 74.3 | 60.5 – 85.3 | 0.88 | 58% / 51% | 35,116 | 39.7 | 924 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Dawnsteel 2H Crossbow | 131.7 | 107.9 – 150.2 | 0.27 | 67% / 28% | 18,411 | 20.8 | 866 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 143.8 | 118.1 – 164.5 | 0.31 | 74% / 31% | 12,355 | 14 | 853 Dragon Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 87.6 | 71.6 – 100.4 | 0.51 | 55% / 54% | 42,111 | 47.6 | 911 Dragon Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Dawnsteel 2H Crossbow | 101 | 82.1 – 115.7 | 0.55 | 62% / 32% | 21,459 | 24.3 | 897 Dragon Bone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Accurate | Redwood Bow | 53.5 | 43.6 – 61.6 | 1.22 | 56% / 4% | 31,362 | 35.5 | 1,135 Dawnsteel Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 72.2 | 58.7 – 82.8 | 0.76 | 48% / 47% | 40,426 | 45.7 | 926 Dragon Bone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 157.4 | 129.4 – 180.4 | 0.41 | 55% / 41% | 37,299 | 42.2 | 840 Dragon Bone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Dawnsteel 2H Crossbow | 74.2 | 60.4 – 85.2 | 0.74 | 57% / 36% | 36,808 | 41.6 | 924 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 42.3 | 34.5 – 48.7 | 1.54 | 44% / 62% | 67,074 | 75.8 | 957 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Dawnsteel 2H Crossbow | 17.4 | 15.4 – 86.5 | 3.73 | 68% / 42% | 55,732 | 63 | 982 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Ranged · Accurate | Redwood Bow | 47.1 | 38.4 – 54.3 | 1.7 | 47% / 5% | 43,856 | 49.6 | 1,142 Dawnsteel Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 27.4 | 24.3 – 87.9 | 2.01 | 65% / 62% | 54,056 | 61.1 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Dawnsteel 2H Crossbow | 43.1 | 38.3 – 90.1 | 1.51 | 72% / 51% | 54,800 | 62 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Ranged · Accurate | Redwood Bow | 27.9 | 22.7 – 32.1 | 2.87 | 31% / 53% | 83,309 | 94.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Dawnsteel 2H Crossbow | 48.4 | 39.6 – 55.9 | 1.14 | 46% / 45% | 61,677 | 69.7 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 27.5 | 22.4 – 31.7 | 2.37 | 33% / 69% | 97,531 | 110.3 | 972 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 10.2 | 9 – 59 | 6.38 | 55% / 7% | 98,666 | 111.5 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 33.3 | 27.1 – 38.3 | 2.4 | 36% / 69% | 93,901 | 106.2 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 56 | 45.6 – 64.4 | 1.43 | 6% / 54% | 54,509 | 61.6 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 23.2 | 18.9 – 26.8 | 3.45 | 32% / 55% | 97,974 | 110.8 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 2.9 | 2.6 – 42.4 | 22.52 | 5% / 59% | 85,622 | 96.8 | 997 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 33.4 | 27.2 – 38.4 | 2.4 | 44% / 5% | 74,914 | 84.7 | 966 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 48.1 | 39.3 – 55.5 | 1.66 | 59% / 55% | 62,136 | 70.2 | 951 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Ranged · Accurate | Redwood Bow | 25.9 | 21.1 – 29.8 | 3.09 | 4% / 57% | 91,307 | 103.2 | 1,168 Dawnsteel Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 43 | 35.1 – 49.5 | 1.86 | 58% / 56% | 64,643 | 73.1 | 956 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 25.2 | 20.6 – 29.1 | 3.17 | 34% / 62% | 88,054 | 99.5 | 974 Dragon Bone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 13.4 | 10.9 – 15.5 | 4.84 | 26% / 75% | 128,987 | 145.8 | 986 Dragon Bone Bolts | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 522.7 | 380.3 – 688.3 | 0.03 | 92% / 4% | 10 | 0 | 4,983 Air Rune, 1,246 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 510.5 | 374.1 – 670.1 | 0.03 | 91% / 6% | 70 | 0.1 | 5,115 Air Rune, 1,279 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 513.3 | 375.5 – 675.7 | 0.03 | 9% / 2% | 14 | 0 | 5,085 Air Rune, 1,271 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 485.4 | 360.9 – 625.1 | 0.03 | 91% / 6% | 45 | 0.1 | 5,389 Air Rune, 1,347 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 467.3 | 350.5 – 601.6 | 0.03 | 88% / 8% | 138 | 0.2 | 5,586 Air Rune, 1,396 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 466.8 | 350 – 599.8 | 0.03 | 89% / 7% | 62 | 0.1 | 5,591 Air Rune, 1,398 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 428.9 | 325.9 – 541.5 | 0.04 | 85% / 3% | 77 | 0.1 | 6,003 Air Rune, 1,501 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Water Fury Wand + Air Crush | 461.4 | 346.3 – 593.4 | 0.05 | 85% / 1% | 206 | 0.2 | 5,650 Air Rune, 1,412 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 432.8 | 328.5 – 547.3 | 0.04 | 86% / 1% | 132 | 0.1 | 5,960 Air Rune, 1,490 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Water Fury Wand + Water Vortex | 388.9 | 298 – 485.8 | 0.06 | 73% / 2% | 1,303 | 1.5 | 5,633 Water Rune, 805 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Water Fury Wand + Air Crush | 412.6 | 314.3 – 516.9 | 0.04 | 87% / 12% | 296 | 0.3 | 6,180 Air Rune, 1,545 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Focused | Water Fury Wand + Air Crush | 369.5 | 286 – 456.8 | 0.07 | 73% / 6% | 318 | 0.4 | 6,649 Air Rune, 1,662 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Water Fury Staff + Water Vortex | 268.4 | 214.3 – 316.3 | 0.06 | 72% / 8% | 913 | 1 | 5,547 Water Rune, 792 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Water Fury Staff + Air Crush | 263.6 | 211.4 – 309.5 | 0.1 | 61% / 44% | 10,678 | 12.1 | 6,382 Air Rune, 1,596 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 154.9 | 127.3 – 177.6 | 0.29 | 4% / 36% | 15,902 | 18 | 7,349 Air Rune, 1,837 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Water Fury Wand + Air Crush | 363.8 | 281.4 – 448.3 | 0.1 | 81% / 22% | 3,257 | 3.7 | 6,711 Air Rune, 1,678 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 97.3 | 79.2 – 111.3 | 0.46 | 3% / 51% | 28,386 | 32.1 | 7,861 Air Rune, 1,965 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 188.1 | 154.7 – 215.8 | 0.24 | 57% / 12% | 2,849 | 3.2 | 7,054 Air Rune, 1,763 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Water Fury Staff + Air Crush | 225.9 | 184.9 – 262.1 | 0.11 | 57% / 12% | 3,354 | 3.8 | 6,717 Air Rune, 1,679 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Water Fury Staff + Air Crush | 136.1 | 111.6 – 155.6 | 0.26 | 3% / 55% | 21,123 | 23.9 | 7,517 Air Rune, 1,879 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 98.8 | 80.3 – 113.2 | 0.46 | 35% / 63% | 43,440 | 49.1 | 7,848 Air Rune, 1,962 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 79.2 | 64.6 – 90.9 | 0.57 | 29% / 6% | 29,862 | 33.8 | 8,023 Air Rune, 2,006 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Water Fury Staff + Air Crush | 216.9 | 177.8 – 251.4 | 0.16 | 5% / 15% | 4,781 | 5.4 | 6,798 Air Rune, 1,699 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Water Fury Wand + Air Crush | 181.2 | 149.5 – 207.3 | 0.25 | 68% / 36% | 18,592 | 21 | 8,697 Air Rune, 2,174 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Water Fury Staff + Air Crush | 213.4 | 174.8 – 247.4 | 0.16 | 74% / 35% | 11,843 | 13.4 | 6,828 Air Rune, 1,707 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Water Fury Wand + Air Crush | 158.6 | 130.4 – 181.7 | 0.28 | 64% / 4% | 20,386 | 23.1 | 8,942 Air Rune, 2,235 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 62.3 | 50.5 – 71.6 | 0.72 | 27% / 22% | 19,440 | 22 | 8,173 Air Rune, 2,043 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 28.7 | 23.4 – 33 | 2.27 | 21% / 75% | 61,528 | 69.6 | 7,413 Water Rune, 1,059 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Water Fury Wand + Air Crush | 188.7 | 155.1 – 216.6 | 0.18 | 66% / 41% | 19,535 | 22.1 | 8,615 Air Rune, 2,154 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 63.4 | 51.4 – 72.9 | 0.71 | 29% / 22% | 10,967 | 12.4 | 8,163 Air Rune, 2,041 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Water Fury Staff + Air Crush | 28.2 | 23 – 32.5 | 1.59 | 16% / 76% | 69,926 | 79 | 8,476 Air Rune, 2,119 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Crush | 133.4 | 109.3 – 152.2 | 0.41 | 62% / 46% | 24,083 | 27.2 | 9,216 Air Rune, 2,304 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Water Fury Staff + Air Crush | 76.8 | 62.6 – 88.2 | 0.85 | 6% / 56% | 34,648 | 39.2 | 8,044 Air Rune, 2,011 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Empowered | Water Fury Staff + Air Crush | 31.3 | 25.5 – 36 | 1.76 | 19% / 72% | 71,371 | 80.7 | 8,449 Air Rune, 2,112 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 64.3 | 52.2 – 73.9 | 1.01 | 19% / 31% | 34,657 | 39.2 | 7,136 Water Rune, 1,019 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Crush | 96.9 | 78.9 – 110.9 | 0.57 | 56% / 52% | 42,292 | 47.8 | 9,613 Air Rune, 2,403 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 14.5 | 11.8 – 16.8 | 4.48 | 15% / 8% | 98,412 | 111.3 | 7,523 Water Rune, 1,075 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Water Fury Staff + Air Crush | 37.7 | 33.4 – 115.1 | 1.73 | 68% / 59% | 62,207 | 70.3 | 8,392 Air Rune, 2,098 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 78.6 | 64.2 – 90.3 | 1.02 | 51% / 64% | 45,151 | 51 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Water Fury Staff + Air Crush | 16.1 | 14.3 – 47.5 | 3.41 | 29% / 8% | 76,936 | 87 | 8,584 Air Rune, 2,146 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 18.6 | 16.5 – 40.2 | 3.5 | 3% / 36% | 44,075 | 49.8 | 7,492 Water Rune, 1,070 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Magic · Focused | Water Fury Wand + Air Crush | 48.5 | 39.6 – 56 | 1.65 | 39% / 65% | 83,431 | 94.3 | 10,139 Air Rune, 2,535 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Water Fury Wand + Air Crush | 64.3 | 52.1 – 73.8 | 0.86 | 46% / 6% | 68,755 | 77.7 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 9.2 | 7.5 – 10.7 | 7.03 | 11% / 83% | 129,827 | 146.8 | 7,564 Water Rune, 1,081 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 3 | 2.7 – 22.5 | 21.57 | 20% / 84% | 128,530 | 145.3 | 7,613 Water Rune, 1,088 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 11.2 | 9.2 – 13 | 7.11 | 1% / 83% | 125,515 | 141.9 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 16.6 | 13.6 – 19.2 | 4.82 | 17% / 39% | 44,588 | 50.4 | 8,580 Air Rune, 2,145 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Magic · Focused | Water Fury Wand + Air Crush | 31.9 | 26 – 36.7 | 2.51 | 33% / 68% | 101,143 | 114.3 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 11.7 | 10.3 – 67 | 5.57 | 59% / 71% | 87,609 | 99 | 7,546 Water Rune, 1,078 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 46.9 | 38.3 – 54.1 | 1.71 | 47% / 64% | 80,732 | 91.3 | 8,310 Air Rune, 2,077 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 14.2 | 11.6 – 16.4 | 5.63 | 16% / 4% | 50,960 | 57.6 | 8,601 Air Rune, 2,150 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 39.9 | 32.5 – 45.9 | 2 | 45% / 69% | 93,285 | 105.5 | 8,372 Air Rune, 2,093 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 12.3 | 10 – 14.2 | 6.53 | 16% / 42% | 53,232 | 60.2 | 8,618 Air Rune, 2,155 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Magic · Empowered | Water Fury Staff + Air Crush | 9.6 | 7.8 – 11.1 | 8.32 | 11% / 51% | 79,893 | 90.3 | 8,642 Air Rune, 2,160 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Water Fury Staff + Water Vortex | 4.4 | 3.6 – 5.1 | 14.67 | 8% / 86% | 160,497 | 181.4 | 7,602 Water Rune, 1,086 Decay Rune | 0 | Dragon's Pass |

### Mốc 80

195 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 521.8 | 379.9 – 684.6 | 0.03 | 93% / 1% | 7 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 534.2 | 386.1 – 708.8 | 0.03 | 93% / 1% | 4 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 522 | 380 – 688 | 0.03 | 92% / 35% | 450 | 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 487.7 | 362.1 – 629.9 | 0.03 | 92% / 2% | 25 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 511.2 | 374.4 – 669.1 | 0.03 | 93% / 2% | 10 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 483.5 | 359.9 – 621.4 | 0.03 | 92% / 2% | 31 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 446.9 | 336.2 – 568.1 | 0.03 | 89% / 63% | 2,182 | 2.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Slash | Dragon Scimitar | 466.7 | 349.9 – 599.6 | 0.05 | 89% / 3% | 110 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 455.9 | 341.9 – 581.7 | 0.03 | 91% / 3% | 61 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Slash | Dragon Scimitar | 466.1 | 349.5 – 598.7 | 0.05 | 9% / 5% | 118 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 419.8 | 319.5 – 525.7 | 0.04 | 88% / 3% | 135 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Slash | Dragon Scimitar | 414.7 | 315.9 – 522.9 | 0.06 | 82% / 78% | 5,437 | 6.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Slash | Dragon Scimitar | 314.4 | 247.4 – 376.8 | 0.05 | 8% / 81% | 10,041 | 11.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Slash | Dragon Scimitar | 408.3 | 311.3 – 510.6 | 0.06 | 86% / 9% | 775 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Slash | Dragon Scimitar | 344.2 | 265.5 – 419.4 | 0.13 | 86% / 8% | 1,272 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Slash | Dragon Scimitar | 368.2 | 284.9 – 454.8 | 0.1 | 8% / 7% | 1,008 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Dragon Scimitar | 288.6 | 231.3 – 341.4 | 0.16 | 83% / 11% | 2,528 | 2.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Dragon Mallet | 232.7 | 189.4 – 270.7 | 0.19 | 81% / 8% | 20,618 | 23.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Dragon Mallet | 274.5 | 218.4 – 323.3 | 0.09 | 81% / 8% | 24,067 | 27.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Dragon Scimitar | 361.6 | 279.6 – 445 | 0.1 | 83% / 13% | 1,967 | 2.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Slash | Dragon Scimitar | 251.2 | 202.4 – 295 | 0.18 | 81% / 15% | 4,698 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Slash | Dragon Scimitar | 254.8 | 205 – 297.4 | 0.18 | 82% / 15% | 3,498 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Dragon Mallet | 260.8 | 209.4 – 306 | 0.13 | 78% / 83% | 27,931 | 31.6 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Dragon 2H Sword | 200.8 | 164.8 – 231.7 | 0.22 | 82% / 13% | 7,172 | 8.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Slash | Dragon Scimitar | 221.6 | 181.5 – 256.9 | 0.16 | 74% / 11% | 3,671 | 4.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Dragon Spear | 185.8 | 152.9 – 212.9 | 0.24 | 80% / 14% | 7,654 | 8.7 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Stab | Dragon Spear | 109.4 | 89.2 – 125.3 | 0.41 | 51% / 87% | 76,465 | 86.5 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Slash | Dragon Scimitar | 127.8 | 104.7 – 145.9 | 0.51 | 73% / 23% | 11,087 | 12.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Dragon Spear | 200.7 | 164.7 – 231.5 | 0.17 | 81% / 15% | 7,420 | 8.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Dragon Mallet | 129 | 105.7 – 147.2 | 0.35 | 67% / 87% | 42,852 | 48.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Dragon Scimitar | 154.2 | 126.6 – 176.7 | 0.29 | 74% / 26% | 14,079 | 15.9 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Dragon Spear | 161.2 | 132.7 – 184.6 | 0.34 | 79% / 17% | 8,887 | 10.1 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Dragon Scimitar | 91.5 | 74.7 – 104.8 | 0.71 | 68% / 16% | 9,700 | 11 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Slash | Dragon Scimitar | 150.5 | 123.5 – 172.2 | 0.36 | 76% / 23% | 13,348 | 15.1 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Stab | Dragon Spear | 111.8 | 91.1 – 127.9 | 0.58 | 36% / 89% | 99,550 | 112.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Dragon Spear | 123.8 | 101.2 – 141.4 | 0.44 | 76% / 19% | 15,672 | 17.7 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Stab | Dragon Spear | 89.4 | 73.1 – 102.5 | 0.73 | 74% / 4% | 34,021 | 38.5 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Dragon Mallet | 44.8 | 39.8 – 125.1 | 1.45 | 78% / 25% | 27,093 | 30.6 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Melee · Slash | Dragon Scimitar | 86.9 | 71 – 99.5 | 0.92 | 61% / 2% | 13,945 | 15.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Melee · Crush | Dragon Mallet | 59.1 | 52.5 – 133.7 | 0.93 | 8% / 4% | 28,522 | 32.2 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Dragon Mallet | 40.2 | 35.7 – 83.2 | 1.62 | 67% / 9% | 112,650 | 127.4 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Melee · Block | Dragon 2H Sword | 78.7 | 64.2 – 90.4 | 1.02 | 67% / 28% | 35,535 | 40.2 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Dragon Spear | 96.7 | 78.7 – 110.7 | 0.57 | 71% / 23% | 26,816 | 30.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Stab | Dragon Spear | 70.9 | 57.6 – 81.4 | 0.92 | 67% / 51% | 58,593 | 66.2 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Crush | Dragon Mallet | 32.4 | 28.7 – 101.5 | 2.01 | 75% / 53% | 61,961 | 70 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Melee · Slash | Dragon Scimitar | 81.5 | 66.5 – 93.5 | 0.98 | 63% / 4% | 41,904 | 47.4 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Melee · Crush | Dragon Mallet | 44 | 35.9 – 50.6 | 1.82 | 48% / 9% | 105,294 | 119 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Melee · Stab | Dragon Spear | 58.8 | 47.8 – 67.7 | 1.36 | 62% / 3% | 44,995 | 50.9 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Melee · Crush | Dragon Mallet | 13.2 | 11.7 – 64.8 | 4.91 | 58% / 33% | 42,355 | 47.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Melee · Crush | Dragon Mallet | 61.5 | 49.9 – 70.7 | 1.3 | 65% / 29% | 37,324 | 42.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Melee · Crush | Dragon Mallet | 38.5 | 31.4 – 44.3 | 2.08 | 46% / 9% | 115,766 | 130.9 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Melee · Slash | Dragon Scimitar | 53 | 43.3 – 61.1 | 1.51 | 56% / 24% | 31,543 | 35.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Melee · Crush | Dragon Mallet | 33.5 | 27.3 – 38.5 | 2.39 | 45% / 91% | 117,868 | 133.3 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Melee · Stab | Dragon Spear | 15.7 | 12.8 – 18.2 | 5.09 | 2% / 91% | 145,885 | 164.9 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Melee · Stab | Dragon Spear | 40.5 | 33 – 46.6 | 1.6 | 6% / 6% | 88,236 | 99.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Melee · Slash | Dragon Scimitar | 65.8 | 53.4 – 75.6 | 1.37 | 55% / 48% | 65,737 | 74.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Melee · Crush | Dragon Mallet | 14.8 | 12.1 – 17.2 | 6.06 | 23% / 91% | 218,018 | 246.5 |  | 0.01 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Melee · Stab | Dragon Spear | 28.8 | 23.5 – 33.2 | 3.13 | 41% / 64% | 125,794 | 142.2 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Melee · Slash | Dragon Scimitar | 23.3 | 19.1 – 27 | 3.85 | 38% / 33% | 62,507 | 70.7 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Melee · Stab | Dragon Spear | 6 | 4.9 – 6.9 | 15 | 11% / 92% | 245,047 | 277 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Melee · Stab | Dragon Spear | 29.8 | 24.3 – 34.3 | 3.02 | 52% / 67% | 124,023 | 140.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Melee · Slash | Dragon Scimitar | 19.9 | 16.2 – 23 | 4.52 | 34% / 58% | 122,757 | 138.8 |  | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Melee · Crush | Dragon Mallet | 12.2 | 9.9 – 14.1 | 7.41 | 27% / 92% | 205,571 | 232.4 |  | 3.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Melee · Slash | Dragon Scimitar | 17.6 | 14.3 – 20.3 | 5.13 | 35% / 36% | 70,738 | 80 |  | 0 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Melee · Stab | Dragon Spear | 23.3 | 19 – 26.9 | 3.86 | 49% / 68% | 132,988 | 150.3 |  | 0 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 489.3 | 362.9 – 630.5 | 0.03 | 93% / 2% | 23 | 0 | 602 Dragon Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 489.6 | 363.1 – 632.1 | 0.03 | 92% / 2% | 19 | 0 | 601 Dragon Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 490.3 | 363.5 – 632.7 | 0.03 | 93% / 2% | 9 | 0 | 600 Dragon Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 452.9 | 339.4 – 574.1 | 0.03 | 92% / 3% | 77 | 0.1 | 646 Dragon Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 457.7 | 343.1 – 582 | 0.03 | 92% / 3% | 40 | 0.1 | 640 Dragon Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 436.8 | 330.7 – 548.9 | 0.03 | 92% / 4% | 96 | 0.1 | 666 Dragon Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 438.5 | 331.6 – 551.6 | 0.03 | 91% / 4% | 52 | 0.1 | 664 Dragon Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Raptor Bow | 417.9 | 318.1 – 524.8 | 0.06 | 87% / 6% | 296 | 0.3 | 689 Dragon Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 400.3 | 305.4 – 494.1 | 0.04 | 9% / 6% | 192 | 0.2 | 710 Dragon Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Raptor Bow | 423.6 | 322.1 – 533.4 | 0.06 | 87% / 8% | 369 | 0.4 | 682 Dragon Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 373.6 | 288.8 – 459.7 | 0.04 | 85% / 7% | 394 | 0.5 | 743 Dragon Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Raptor Bow | 415.4 | 316.3 – 520.8 | 0.06 | 87% / 7% | 207 | 0.2 | 692 Dragon Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Accurate | Raptor Bow | 330.1 | 256.9 – 399 | 0.04 | 86% / 9% | 590 | 0.7 | 796 Dragon Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Accurate | Raptor Bow | 347.7 | 268.4 – 424.5 | 0.07 | 8% / 16% | 2,601 | 2.9 | 775 Dragon Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Long-Range | Dragon 2H Crossbow | 272.2 | 216.6 – 321.7 | 0.17 | 77% / 14% | 3,886 | 4.4 | 722 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Raptor Bow | 334.8 | 259.7 – 405.8 | 0.1 | 81% / 13% | 2,879 | 3.2 | 790 Dragon Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Dragon 2H Crossbow | 232.9 | 189.6 – 271 | 0.19 | 77% / 19% | 6,921 | 7.8 | 763 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Dragon 2H Crossbow | 271.6 | 216.1 – 319.4 | 0.17 | 86% / 13% | 2,075 | 2.4 | 723 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Dragon 2H Crossbow | 311.1 | 245.3 – 372.2 | 0.08 | 86% / 13% | 2,423 | 2.7 | 683 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Dragon 2H Crossbow | 296.5 | 236.3 – 352.5 | 0.12 | 77% / 21% | 5,229 | 5.9 | 698 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Dragon 2H Crossbow | 206.7 | 169.4 – 239 | 0.22 | 76% / 26% | 12,458 | 14.1 | 789 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Long-Range | Dragon 2H Crossbow | 183.6 | 151.3 – 210.2 | 0.24 | 7% / 25% | 8,877 | 10 | 813 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Dragon 2H Crossbow | 308.1 | 243.5 – 368 | 0.11 | 84% / 17% | 3,685 | 4.2 | 686 Diamond Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Raptor Bow | 152.5 | 125.1 – 174.5 | 0.29 | 67% / 21% | 14,467 | 16.4 | 1,014 Dragon Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Dragon 2H Crossbow | 195.8 | 161.2 – 225.3 | 0.18 | 78% / 19% | 8,406 | 9.5 | 800 Diamond Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Dragon 2H Crossbow | 148.7 | 122 – 170.1 | 0.3 | 71% / 22% | 14,229 | 16.1 | 848 Diamond Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Dragon 2H Crossbow | 162.6 | 133.8 – 186 | 0.28 | 72% / 24% | 14,934 | 16.9 | 834 Diamond Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 96.6 | 78.6 – 110.5 | 0.67 | 65% / 41% | 26,350 | 29.8 | 902 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Dragon 2H Crossbow | 163 | 134.2 – 186.4 | 0.21 | 73% / 23% | 13,659 | 15.4 | 834 Diamond Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Dragon 2H Crossbow | 164.4 | 135.4 – 188 | 0.27 | 78% / 25% | 8,893 | 10.1 | 832 Diamond Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Dragon 2H Crossbow | 113.3 | 92.4 – 129.7 | 0.4 | 63% / 45% | 31,721 | 35.9 | 884 Diamond Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Dragon 2H Crossbow | 126.8 | 103.8 – 144.7 | 0.43 | 69% / 25% | 16,077 | 18.2 | 871 Diamond Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Accurate | Raptor Bow | 67.8 | 55.1 – 77.9 | 0.96 | 62% / 33% | 24,243 | 27.4 | 1,117 Dragon Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Long-Range | Dragon 2H Crossbow | 98.2 | 79.9 – 112.4 | 0.56 | 57% / 38% | 30,004 | 33.9 | 900 Diamond Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 200.9 | 164.8 – 231.8 | 0.32 | 63% / 33% | 26,434 | 29.9 | 795 Diamond Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Dragon 2H Crossbow | 93.8 | 76.5 – 107.3 | 0.59 | 65% / 29% | 27,857 | 31.5 | 904 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 58.9 | 47.9 – 67.8 | 1.1 | 54% / 54% | 54,827 | 62 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Dragon 2H Crossbow | 31.4 | 27.8 – 106.7 | 2.07 | 73% / 34% | 42,752 | 48.3 | 968 Diamond Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Ranged · Accurate | Raptor Bow | 62.2 | 50.5 – 71.5 | 1.28 | 54% / 41% | 34,095 | 38.5 | 1,124 Dragon Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Ranged · Long-Range | Dragon 2H Crossbow | 42.7 | 38 – 107.7 | 1.29 | 71% / 55% | 44,512 | 50.3 | 956 Diamond Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Dragon 2H Crossbow | 61.9 | 55 – 108.4 | 1.05 | 77% / 41% | 40,506 | 45.8 | 937 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Ranged · Accurate | Raptor Bow | 39 | 31.7 – 44.8 | 2.05 | 37% / 45% | 66,359 | 75 | 1,152 Dragon Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Dragon 2H Crossbow | 68 | 55.2 – 78.1 | 0.81 | 56% / 36% | 46,842 | 53 | 931 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 39.9 | 32.5 – 45.9 | 1.63 | 42% / 64% | 83,922 | 94.9 | 959 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 20.1 | 17.9 – 78.8 | 3.23 | 63% / 65% | 85,588 | 96.8 | 980 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 48.7 | 39.8 – 56.2 | 1.64 | 45% / 62% | 79,789 | 90.2 | 950 Diamond Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 71 | 57.7 – 81.5 | 1.13 | 68% / 44% | 41,202 | 46.6 | 928 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 34.3 | 27.9 – 39.5 | 2.33 | 41% / 46% | 77,553 | 87.7 | 965 Diamond Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 8.5 | 7.5 – 57.8 | 7.63 | 59% / 51% | 71,396 | 80.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 46.9 | 38.3 – 54.1 | 1.71 | 55% / 41% | 57,948 | 65.5 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 63.9 | 51.8 – 73.4 | 1.25 | 66% / 46% | 47,482 | 53.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Ranged · Accurate | Raptor Bow | 35.8 | 29.2 – 41.2 | 2.23 | 48% / 49% | 74,557 | 84.3 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Ranged · Powerful | Dragon 2H Crossbow | 56.6 | 46.1 – 65.1 | 1.41 | 66% / 47% | 50,042 | 56.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Ranged · Long-Range | Dragon 2H Crossbow | 36.6 | 29.9 – 42.2 | 2.18 | 42% / 55% | 71,803 | 81.2 | 963 Diamond Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 19.8 | 16.2 – 22.9 | 3.28 | 33% / 7% | 114,896 | 129.9 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 51.1 | 41.7 – 58.9 | 1.76 | 52% / 67% | 109,669 | 124 | 948 Diamond Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Ranged · Powerful | Dragon 2H Crossbow | 48 | 39.2 – 55.3 | 1.88 | 67% / 57% | 111,219 | 125.7 | 951 Diamond Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 42 | 34.3 – 48.4 | 2.14 | 69% / 73% | 153,145 | 173.1 | 957 Diamond Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Ranged · Accurate | Raptor Bow | 14.9 | 12.2 – 17.2 | 6.05 | 32% / 61% | 131,767 | 149 | 1,182 Dragon Arrows | 1.1 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 29.6 | 24.1 – 34 | 3.04 | 5% / 61% | 136,809 | 154.7 | 970 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 13.4 | 11 – 15.6 | 6.69 | 26% / 75% | 153,124 | 173.1 | 986 Diamond Bolts | 0.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Ranged · Powerful | Dragon 2H Crossbow | 33.6 | 27.4 – 38.7 | 2.68 | 7% / 73% | 176,325 | 199.3 | 966 Diamond Bolts | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Ranged · Powerful | Dragon 2H Crossbow | 26.1 | 21.3 – 30.1 | 3.45 | 5% / 63% | 119,221 | 134.8 | 973 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Ranged · Accurate | Raptor Bow | 11.2 | 9.1 – 12.9 | 8.04 | 3% / 64% | 142,930 | 161.6 | 1,186 Dragon Arrows | 2.71 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 10.3 | 8.4 – 11.9 | 8.72 | 25% / 76% | 161,690 | 182.8 | 990 Diamond Bolts | 0.88 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 518.9 | 378.4 – 680.1 | 0.03 | 93% / 3% | 8 | 0 | 5,025 Air Rune, 1,256 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 506.8 | 372.1 – 662.7 | 0.03 | 92% / 5% | 60 | 0.1 | 5,155 Air Rune, 1,289 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 518.1 | 378 – 682.4 | 0.03 | 91% / 1% | 11 | 0 | 5,033 Air Rune, 1,258 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 490.7 | 363.7 – 635.9 | 0.03 | 92% / 5% | 37 | 0 | 5,331 Air Rune, 1,333 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 474.4 | 355 – 611.9 | 0.03 | 9% / 7% | 116 | 0.1 | 5,508 Air Rune, 1,377 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 464.6 | 348.3 – 596 | 0.03 | 91% / 6% | 53 | 0.1 | 5,615 Air Rune, 1,404 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 440.3 | 332.6 – 558.8 | 0.03 | 87% / 2% | 61 | 0.1 | 5,879 Air Rune, 1,470 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Phantom Wand + Air Crush | 469.4 | 352.1 – 605.9 | 0.05 | 87% / 8% | 168 | 0.2 | 5,563 Air Rune, 1,391 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 431.1 | 327.4 – 543.5 | 0.04 | 88% / 8% | 112 | 0.1 | 5,978 Air Rune, 1,495 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Phantom Wand + Water Crush | 411.9 | 313.9 – 519.1 | 0.06 | 78% / 17% | 1,062 | 1.2 | 6,188 Water Rune, 1,547 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Phantom Wand + Air Crush | 413.8 | 315.2 – 515.6 | 0.04 | 89% / 1% | 246 | 0.3 | 6,167 Air Rune, 1,542 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Focused | Phantom Wand + Earth Crush | 409 | 311.8 – 515.3 | 0.06 | 78% / 5% | 233 | 0.3 | 6,219 Earth Rune, 1,555 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Phantom Staff + Water Crush | 315.1 | 247.8 – 377.7 | 0.05 | 76% / 6% | 627 | 0.7 | 5,924 Water Rune, 1,481 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Phantom Staff + Air Crush | 278.9 | 222.6 – 329.5 | 0.09 | 66% / 37% | 8,312 | 9.4 | 6,246 Air Rune, 1,562 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Focused | Phantom Wand + Air Crush | 187.6 | 154.2 – 215.1 | 0.24 | 47% / 3% | 11,800 | 13.3 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Phantom Wand + Earth Crush | 396.2 | 302.7 – 495 | 0.09 | 84% / 18% | 2,252 | 2.5 | 6,359 Earth Rune, 1,590 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Focused | Phantom Wand + Air Crush | 117.2 | 95.6 – 134 | 0.38 | 34% / 42% | 21,426 | 24.2 | 9,392 Air Rune, 2,348 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Phantom Staff + Air Crush | 209.6 | 171.9 – 242.6 | 0.21 | 63% / 9% | 2,056 | 2.3 | 6,863 Air Rune, 1,716 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Phantom Staff + Earth Crush | 255.7 | 205.7 – 300.4 | 0.1 | 63% / 9% | 2,391 | 2.7 | 6,452 Earth Rune, 1,613 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Phantom Staff + Air Crush | 162.6 | 133.8 – 186 | 0.21 | 36% / 48% | 16,795 | 19 | 7,281 Air Rune, 1,820 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Phantom Staff + Air Crush | 118.9 | 97 – 135.9 | 0.38 | 42% / 58% | 36,601 | 41.4 | 7,669 Air Rune, 1,917 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Focused | Phantom Wand + Air Crush | 96.7 | 78.7 – 110.7 | 0.47 | 33% / 53% | 24,293 | 27.5 | 9,615 Air Rune, 2,404 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Phantom Staff + Air Crush | 248.5 | 200.6 – 292.2 | 0.14 | 57% / 12% | 3,444 | 3.9 | 6,516 Air Rune, 1,629 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Phantom Wand + Air Crush | 201.3 | 165.1 – 232.2 | 0.22 | 74% / 3% | 13,727 | 15.5 | 8,478 Air Rune, 2,120 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Phantom Staff + Air Crush | 223.1 | 182.5 – 258.6 | 0.16 | 78% / 29% | 8,852 | 10 | 6,742 Air Rune, 1,686 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Phantom Wand + Earth Crush | 196.5 | 161.7 – 226.3 | 0.23 | 71% / 33% | 14,826 | 16.8 | 8,530 Earth Rune, 2,132 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Phantom Staff + Air Crush | 78.6 | 64.1 – 90.2 | 0.57 | 33% / 18% | 14,358 | 16.2 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 40.7 | 33.2 – 46.9 | 1.6 | 25% / 71% | 55,126 | 62.3 | 8,365 Water Rune, 2,091 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Phantom Wand + Air Crush | 212.9 | 174.4 – 246.8 | 0.16 | 73% / 34% | 14,494 | 16.4 | 8,351 Air Rune, 2,088 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Phantom Staff + Air Crush | 78.6 | 64.2 – 90.3 | 0.57 | 35% / 18% | 8,126 | 9.2 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Phantom Staff + Air Crush | 35.3 | 28.8 – 40.6 | 1.27 | 2% / 72% | 63,215 | 71.5 | 8,413 Air Rune, 2,103 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Phantom Wand + Air Crush | 151.8 | 124.6 – 173.7 | 0.36 | 69% / 38% | 18,131 | 20.5 | 9,016 Air Rune, 2,254 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Phantom Staff + Air Crush | 88.1 | 72 – 101 | 0.74 | 66% / 49% | 27,737 | 31.4 | 7,944 Air Rune, 1,986 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Empowered | Phantom Staff + Air Crush | 37.9 | 30.9 – 43.6 | 1.45 | 23% / 68% | 63,917 | 72.3 | 8,390 Air Rune, 2,097 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 86.9 | 71 – 99.6 | 0.75 | 23% / 25% | 25,597 | 28.9 | 7,954 Water Rune, 1,988 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Phantom Wand + Air Crush | 116.8 | 95.3 – 133.6 | 0.47 | 65% / 44% | 32,192 | 36.4 | 9,396 Air Rune, 2,349 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 20.8 | 16.9 – 24 | 3.13 | 18% / 77% | 90,486 | 102.3 | 8,543 Water Rune, 2,136 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Phantom Staff + Air Crush | 45 | 40 – 126.8 | 1.45 | 73% / 51% | 50,275 | 56.8 | 8,327 Air Rune, 2,082 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Magic · Empowered | Phantom Staff + Air Crush | 92.5 | 75.5 – 105.9 | 0.86 | 58% / 59% | 37,897 | 42.8 | 7,904 Air Rune, 1,976 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Phantom Staff + Air Crush | 21.4 | 19 – 57.6 | 2.57 | 35% / 78% | 70,979 | 80.2 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 30.7 | 27.3 – 57.5 | 2.12 | 36% / 29% | 33,118 | 37.4 | 8,454 Water Rune, 2,114 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Magic · Focused | Phantom Wand + Air Crush | 65.4 | 53.1 – 75.2 | 1.22 | 5% / 59% | 69,774 | 78.9 | 9,955 Air Rune, 2,489 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Phantom Wand + Air Crush | 82.8 | 67.6 – 94.9 | 0.66 | 57% / 53% | 55,834 | 63.1 | 9,766 Air Rune, 2,442 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 13.3 | 10.8 – 15.4 | 4.89 | 13% / 81% | 121,137 | 136.9 | 8,609 Water Rune, 2,152 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 7.3 | 6.5 – 32.1 | 8.89 | 24% / 82% | 120,227 | 135.9 | 8,662 Water Rune, 2,166 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Magic · Empowered | Phantom Staff + Air Crush | 13.9 | 11.4 – 16.1 | 5.75 | 12% / 8% | 117,130 | 132.4 | 8,603 Air Rune, 2,151 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Magic · Empowered | Phantom Staff + Earth Crush | 23.4 | 19.1 – 27 | 3.42 | 2% / 31% | 33,827 | 38.2 | 8,519 Earth Rune, 2,130 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Magic · Focused | Phantom Wand + Air Crush | 44.1 | 36 – 50.8 | 1.81 | 43% / 62% | 86,431 | 97.7 | 10,188 Air Rune, 2,547 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 24.1 | 21.3 – 86.2 | 2.7 | 65% / 67% | 76,517 | 86.5 | 8,513 Water Rune, 2,128 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Magic · Empowered | Phantom Staff + Air Crush | 56.7 | 46.2 – 65.3 | 1.41 | 55% / 58% | 67,879 | 76.7 | 8,223 Air Rune, 2,056 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Magic · Empowered | Phantom Staff + Earth Crush | 20.4 | 16.7 – 23.6 | 3.92 | 19% / 32% | 38,721 | 43.8 | 8,546 Earth Rune, 2,136 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Magic · Empowered | Phantom Staff + Air Crush | 48.9 | 40 – 56.5 | 1.64 | 53% / 64% | 81,146 | 91.7 | 8,292 Air Rune, 2,073 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Magic · Empowered | Phantom Staff + Earth Crush | 17.7 | 14.5 – 20.5 | 4.51 | 19% / 33% | 40,500 | 45.8 | 8,570 Earth Rune, 2,142 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Magic · Empowered | Phantom Staff + Air Crush | 12.1 | 9.9 – 14 | 6.61 | 13% / 42% | 61,429 | 69.5 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Phantom Staff + Water Crush | 6.4 | 5.2 – 7.4 | 10.18 | 1% / 84% | 151,466 | 171.2 | 8,670 Water Rune, 2,168 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 8.5 | 6.9 – 9.8 | 10.61 | 9% / 82% | 152,402 | 172.3 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 7.8 | 6.3 – 9 | 11.57 | 11% / 42% | 93,482 | 105.7 | 8,658 Air Rune, 2,164 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 5.8 | 4.7 – 6.7 | 15.64 | 1% / 85% | 200,478 | 226.7 | 8,676 Air Rune, 2,169 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 21.4 | 17.4 – 24.7 | 4.21 | 36% / 73% | 132,613 | 149.9 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 4.9 | 4 – 5.7 | 18.3 | 9% / 5% | 123,627 | 139.8 | 8,684 Air Rune, 2,171 Decay Rune | 0.02 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Magic · Empowered | Phantom Staff + Water Crush | 4.3 | 3.5 – 5 | 21.03 | 8% / 86% | 191,489 | 216.5 | 8,689 Water Rune, 2,172 Decay Rune | 2.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Magic · Empowered | Phantom Staff + Air Crush | 3.8 | 3.1 – 4.3 | 23.93 | 8% / 85% | 227,750 | 257.5 | 8,694 Air Rune, 2,174 Decay Rune | 0.93 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Magic · Empowered | Phantom Staff + Water Crush | 6.2 | 5 – 7.1 | 14.63 | 11% / 5% | 104,124 | 117.7 | 8,672 Water Rune, 2,168 Decay Rune | 0.27 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Magic · Empowered | Phantom Staff + Water Crush | 18.1 | 14.8 – 20.9 | 4.98 | 33% / 74% | 142,451 | 161.1 | 8,566 Water Rune, 2,142 Decay Rune | 0 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Magic · Empowered | Phantom Staff + Water Crush | 3.2 | 2.6 – 3.8 | 27.68 | 8% / 87% | 199,292 | 225.3 | 8,698 Water Rune, 2,175 Decay Rune | 4.81 | Gemstone Pinnacles |

### Mốc 90

210 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 489.4 | 363 – 630.6 | 0.03 | 94% / 1% | 8 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 494.1 | 365.5 – 638.2 | 0.03 | 94% / 1% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 489.8 | 363.2 – 631.2 | 0.03 | 93% / 18% | 248 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 472.5 | 353.9 – 604 | 0.03 | 93% / 2% | 27 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 464.7 | 348.5 – 590.9 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 449.8 | 337.6 – 568.7 | 0.03 | 92% / 2% | 34 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 431.7 | 327.9 – 541.3 | 0.04 | 91% / 37% | 1,297 | 1.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 444 | 334.5 – 560.7 | 0.06 | 9% / 3% | 119 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 428.7 | 325.7 – 536.8 | 0.04 | 91% / 3% | 67 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 451.2 | 338.4 – 572 | 0.06 | 92% / 5% | 126 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 413.6 | 315.1 – 511.7 | 0.04 | 92% / 4% | 142 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 405.4 | 309.2 – 506.2 | 0.06 | 87% / 62% | 4,398 | 4.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Slash | Dragonrune Greatsword | 331.5 | 257.7 – 400.9 | 0.04 | 86% / 69% | 8,369 | 9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 405.7 | 309.5 – 502.6 | 0.06 | 9% / 9% | 835 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Stab | Black Dragon Spear | 358.2 | 276.8 – 437.1 | 0.13 | 88% / 9% | 1,335 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Stab | Black Dragon Spear | 385.3 | 296.2 – 476.8 | 0.09 | 86% / 7% | 1,034 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 302.5 | 240.1 – 359.8 | 0.15 | 88% / 12% | 2,635 | 2.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Dragonrune Greatsword | 269.6 | 215 – 316.9 | 0.17 | 85% / 78% | 18,318 | 19.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Dragonrune Greatsword | 310.1 | 244.8 – 371 | 0.08 | 85% / 78% | 21,363 | 23 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Slash | Dragonrune Greatsword | 362.4 | 280.2 – 443.1 | 0.1 | 88% / 13% | 2,082 | 2.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 268.4 | 214.3 – 315.2 | 0.17 | 87% / 15% | 4,882 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 262.6 | 210.8 – 307.6 | 0.17 | 87% / 16% | 3,680 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Dragonrune Greatsword | 293.9 | 234.7 – 348.8 | 0.12 | 83% / 82% | 25,014 | 27 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Dragonrune Greatsword | 228.1 | 186.3 – 264.2 | 0.2 | 84% / 11% | 5,350 | 5.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Dragonrune Greatsword | 245.4 | 198.5 – 284.4 | 0.14 | 86% / 11% | 3,744 | 4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Black Dragon Spear | 210.8 | 172.8 – 244.2 | 0.21 | 82% / 12% | 5,733 | 6.2 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 148.9 | 122.2 – 170.4 | 0.3 | 65% / 86% | 69,164 | 74.5 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 148.3 | 121.8 – 169.7 | 0.44 | 82% / 24% | 11,466 | 12.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Black Dragon Spear | 219.4 | 179.9 – 254 | 0.16 | 83% / 12% | 5,604 | 6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Dragonrune Greatsword | 163 | 134.2 – 186.5 | 0.28 | 75% / 86% | 39,022 | 42.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 176.7 | 146.1 – 201.9 | 0.26 | 83% / 27% | 14,446 | 15.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Black Dragon Spear | 181.7 | 149.9 – 207.9 | 0.3 | 81% / 14% | 6,726 | 7.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 112.3 | 91.5 – 128.5 | 0.58 | 79% / 17% | 9,877 | 10.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Slash | Dragonrune Greatsword | 168.1 | 138.6 – 192.1 | 0.33 | 84% / 24% | 13,842 | 14.9 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 170.2 | 140.4 – 194.5 | 0.38 | 52% / 88% | 88,578 | 95.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Black Dragon Spear | 143 | 117.5 – 163.6 | 0.39 | 79% / 15% | 11,928 | 12.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 106.3 | 86.8 – 121.8 | 0.61 | 78% / 32% | 25,577 | 27.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Dragonrune Greatsword | 66.1 | 58.9 – 148.9 | 0.98 | 83% / 2% | 20,636 | 22.2 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 112.8 | 91.9 – 129 | 0.71 | 76% / 21% | 14,108 | 15.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Melee · Slash | Dragonrune Greatsword | 82.7 | 73.7 – 155.8 | 0.67 | 84% / 33% | 21,365 | 23 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Dragonrune Greatsword | 60.5 | 53.8 – 107.3 | 1.07 | 75% / 89% | 105,520 | 113.7 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Melee · Block | Dragonrune Greatsword | 97.8 | 79.5 – 111.9 | 0.82 | 72% / 23% | 27,266 | 29.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Black Dragon Spear | 111.8 | 91.1 – 128 | 0.49 | 75% / 19% | 20,606 | 22.2 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 88 | 71.9 – 100.9 | 0.74 | 73% / 42% | 44,626 | 48.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 51.3 | 45.7 – 124.4 | 1.27 | 81% / 44% | 47,487 | 51.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 104 | 84.7 – 119.1 | 0.77 | 77% / 42% | 42,975 | 46.3 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 66.1 | 53.6 – 75.9 | 1.21 | 61% / 9% | 98,692 | 106.4 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Melee · Stab | Black Dragon Spear | 72.9 | 59.3 – 83.7 | 1.1 | 67% / 25% | 34,730 | 37.4 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 29.8 | 26.4 – 100.3 | 2.18 | 79% / 27% | 32,505 | 35 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 82.5 | 67.3 – 94.5 | 0.97 | 73% / 24% | 28,584 | 30.8 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 58.6 | 47.6 – 67.5 | 1.36 | 59% / 9% | 108,835 | 117.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 73.1 | 59.5 – 83.9 | 1.09 | 73% / 25% | 32,123 | 34.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 51.1 | 41.7 – 58.9 | 1.57 | 58% / 9% | 111,173 | 119.8 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 27.1 | 22.1 – 31.2 | 2.95 | 3% / 91% | 138,801 | 149.6 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 52.6 | 42.9 – 60.6 | 1.24 | 67% / 53% | 72,144 | 77.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 90.1 | 73.6 – 103.2 | 1 | 72% / 49% | 67,370 | 72.6 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Melee · Crush | Dragonrune Greatsword | 24.3 | 19.8 – 28 | 3.71 | 32% / 91% | 207,975 | 224.1 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 41.2 | 33.5 – 47.4 | 2.19 | 5% / 58% | 105,678 | 113.9 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 40.5 | 33 – 46.6 | 2.22 | 62% / 34% | 63,839 | 68.8 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 10.5 | 8.5 – 12.1 | 8.6 | 17% / 91% | 235,387 | 253.7 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 40.6 | 33.1 – 46.7 | 2.22 | 6% / 6% | 105,851 | 114.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 37 | 30.1 – 42.6 | 2.43 | 57% / 59% | 124,790 | 134.5 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Melee · Block | Dragonrune Greatsword | 34.2 | 27.9 – 39.4 | 3.22 | 56% / 36% | 65,901 | 71 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Melee · Crush | Dragonrune Greatsword | 20.2 | 16.5 – 23.4 | 4.45 | 38% / 92% | 196,866 | 212.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 31.7 | 25.8 – 36.5 | 2.84 | 59% / 37% | 72,469 | 78.1 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Melee · Stab | Black Dragon Spear | 27.6 | 22.6 – 31.9 | 3.98 | 53% / 35% | 73,766 | 79.5 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 32.2 | 26.2 – 37 | 2.8 | 58% / 63% | 114,838 | 123.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Melee · Stab | Black Dragon Spear | 23.3 | 19 – 26.9 | 4.73 | 52% / 36% | 77,812 | 83.9 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Melee · Slash | Dragonrune Greatsword | 31.9 | 26 – 36.7 | 3.45 | 65% / 62% | 123,474 | 133.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Melee · Crush | Dragonrune Greatsword | 14.7 | 12 – 16.9 | 7.5 | 35% / 92% | 219,465 | 236.5 |  | 0.03 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 493 | 364.9 – 636.4 | 0.03 | 93% / 2% | 20 | 0 | 597 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 496.9 | 367 – 643 | 0.03 | 93% / 2% | 16 | 0 | 592 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 497.5 | 367.3 – 644.1 | 0.03 | 93% / 2% | 7 | 0 | 591 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 465.9 | 349.4 – 593.7 | 0.03 | 93% / 3% | 65 | 0.1 | 630 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 472.8 | 354.1 – 604.5 | 0.03 | 93% / 3% | 34 | 0 | 622 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 437.8 | 330 – 549.8 | 0.03 | 93% / 4% | 83 | 0.1 | 664 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 453.2 | 339.6 – 574 | 0.03 | 92% / 3% | 43 | 0.1 | 646 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 441.5 | 333.2 – 558.7 | 0.06 | 89% / 5% | 245 | 0.3 | 660 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 417.9 | 318.1 – 518.6 | 0.04 | 92% / 5% | 160 | 0.2 | 689 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 436.7 | 330.6 – 551 | 0.06 | 89% / 7% | 312 | 0.3 | 666 Spectre Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 401.4 | 306.4 – 497.4 | 0.04 | 88% / 6% | 325 | 0.3 | 709 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 429.2 | 326.1 – 538.6 | 0.06 | 9% / 6% | 174 | 0.2 | 675 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 366.8 | 283.8 – 447.1 | 0.04 | 89% / 7% | 453 | 0.5 | 751 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 378.1 | 291.7 – 466.2 | 0.07 | 85% / 14% | 2,069 | 2.2 | 738 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Black Dragon Bow | 316.4 | 248.6 – 379.5 | 0.14 | 81% / 13% | 3,156 | 3.4 | 813 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Black Dragon Bow | 357.2 | 276 – 436.9 | 0.1 | 86% / 11% | 2,346 | 2.5 | 763 Spectre Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Griffin 2H Crossbow | 277.2 | 221 – 327.6 | 0.16 | 8% / 17% | 5,480 | 5.9 | 717 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Griffin 2H Crossbow | 313.9 | 247.1 – 376.2 | 0.14 | 87% / 11% | 1,606 | 1.7 | 680 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Griffin 2H Crossbow | 346 | 267 – 420.6 | 0.07 | 87% / 11% | 1,890 | 2 | 647 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Griffin 2H Crossbow | 341.3 | 263.5 – 415.2 | 0.1 | 79% / 18% | 4,102 | 4.4 | 652 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Griffin 2H Crossbow | 239.7 | 194.2 – 280.2 | 0.19 | 79% / 23% | 10,047 | 10.8 | 756 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Long-Range | Griffin 2H Crossbow | 220.7 | 180.8 – 255.8 | 0.2 | 73% / 22% | 7,152 | 7.7 | 775 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Powerful | Griffin 2H Crossbow | 343 | 264.6 – 417.6 | 0.1 | 85% / 14% | 2,894 | 3.1 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Black Dragon Bow | 188.7 | 155.1 – 216.5 | 0.24 | 76% / 18% | 11,722 | 12.6 | 969 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Griffin 2H Crossbow | 222.6 | 182.2 – 258 | 0.16 | 81% / 17% | 6,882 | 7.4 | 773 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Griffin 2H Crossbow | 180.7 | 149.2 – 206.8 | 0.25 | 74% / 19% | 11,631 | 12.5 | 816 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Griffin 2H Crossbow | 196.3 | 161.5 – 226 | 0.23 | 75% / 21% | 11,942 | 12.9 | 800 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 120.8 | 98.6 – 138.1 | 0.54 | 7% / 36% | 21,684 | 23.4 | 877 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Griffin 2H Crossbow | 194.1 | 159.8 – 223.2 | 0.18 | 76% / 2% | 11,170 | 12 | 802 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Griffin 2H Crossbow | 197.4 | 162.3 – 227.4 | 0.23 | 81% / 22% | 7,107 | 7.7 | 799 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Griffin 2H Crossbow | 140.3 | 115.2 – 160.5 | 0.32 | 68% / 39% | 25,943 | 28 | 857 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Griffin 2H Crossbow | 157.8 | 129.7 – 180.7 | 0.35 | 73% / 22% | 13,166 | 14.2 | 839 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Accurate | Black Dragon Bow | 88.3 | 72.2 – 101.2 | 0.74 | 73% / 28% | 20,071 | 21.6 | 1,092 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Long-Range | Griffin 2H Crossbow | 124.8 | 102 – 142.5 | 0.44 | 63% / 33% | 24,698 | 26.6 | 873 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 245 | 198.2 – 287.4 | 0.27 | 68% / 29% | 20,900 | 22.5 | 750 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Griffin 2H Crossbow | 122.1 | 99.8 – 139.5 | 0.45 | 69% / 25% | 22,959 | 24.7 | 876 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 80 | 65.3 – 91.8 | 0.81 | 6% / 48% | 46,448 | 50.1 | 918 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Griffin 2H Crossbow | 53.4 | 47.6 – 132.5 | 1.22 | 76% / 3% | 35,484 | 38.2 | 946 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 86.8 | 70.9 – 99.5 | 0.92 | 68% / 35% | 28,132 | 30.3 | 1,094 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Ranged · Long-Range | Griffin 2H Crossbow | 68.9 | 61.4 – 136.1 | 0.8 | 75% / 49% | 37,674 | 40.6 | 930 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Griffin 2H Crossbow | 85.2 | 75.9 – 137.2 | 0.76 | 79% / 35% | 33,108 | 35.7 | 913 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 63.3 | 51.4 – 72.7 | 1.26 | 54% / 39% | 54,974 | 59.2 | 1,123 Spectre Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Griffin 2H Crossbow | 87.6 | 71.6 – 100.3 | 0.63 | 62% / 31% | 39,073 | 42.1 | 911 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 57.1 | 46.5 – 65.7 | 1.14 | 49% / 59% | 74,680 | 80.5 | 942 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 38.5 | 34.1 – 100.1 | 1.69 | 67% / 6% | 76,448 | 82.4 | 961 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 67.9 | 55.2 – 78 | 1.18 | 52% / 57% | 70,320 | 75.8 | 931 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 91.9 | 75 – 105.2 | 0.87 | 72% / 38% | 33,835 | 36.5 | 906 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 49.2 | 40.2 – 56.8 | 1.63 | 48% / 4% | 65,113 | 70.2 | 950 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 20.5 | 18.1 – 76.4 | 3.17 | 64% / 45% | 60,500 | 65.2 | 979 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 63.7 | 51.7 – 73.2 | 1.26 | 6% / 35% | 48,438 | 52.2 | 935 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 80.6 | 65.8 – 92.5 | 0.99 | 71% / 39% | 39,233 | 42.3 | 918 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 54.2 | 44.2 – 62.4 | 1.48 | 64% / 42% | 62,149 | 67 | 1,134 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Ranged · Powerful | Griffin 2H Crossbow | 73.5 | 59.8 – 84.4 | 1.09 | 7% / 4% | 41,315 | 44.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Ranged · Long-Range | Griffin 2H Crossbow | 52.5 | 42.9 – 60.5 | 1.52 | 49% / 48% | 60,895 | 65.6 | 946 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Griffin 2H Crossbow | 28.6 | 23.3 – 32.9 | 2.27 | 38% / 66% | 105,791 | 114 | 971 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Ranged · Long-Range | Griffin 2H Crossbow | 69.6 | 56.6 – 79.9 | 1.29 | 58% / 63% | 98,904 | 106.6 | 929 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Ranged · Powerful | Griffin 2H Crossbow | 62.7 | 50.8 – 72 | 1.44 | 71% / 51% | 95,621 | 103.1 | 936 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Ranged · Long-Range | Griffin 2H Crossbow | 53.7 | 43.8 – 61.8 | 1.68 | 73% / 7% | 141,850 | 152.9 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Ranged · Accurate | Black Dragon Bow | 26.3 | 21.5 – 30.3 | 3.42 | 48% / 56% | 117,247 | 126.4 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Ranged · Long-Range | Griffin 2H Crossbow | 41.1 | 33.5 – 47.4 | 2.19 | 56% / 56% | 120,800 | 130.2 | 958 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Ranged · Long-Range | Griffin 2H Crossbow | 19.7 | 16.1 – 22.8 | 4.56 | 31% / 72% | 143,413 | 154.6 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Ranged · Powerful | Griffin 2H Crossbow | 43.5 | 35.5 – 50.2 | 2.07 | 73% / 7% | 163,538 | 176.2 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Ranged · Accurate | Black Dragon Bow | 16.2 | 13.2 – 18.7 | 6.81 | 31% / 58% | 120,140 | 129.5 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Ranged · Powerful | Griffin 2H Crossbow | 37 | 30.1 – 42.6 | 2.43 | 57% / 58% | 105,992 | 114.2 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Ranged · Accurate | Black Dragon Bow | 19.9 | 16.3 – 23 | 4.52 | 44% / 59% | 128,863 | 138.9 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Ranged · Powerful | Griffin 2H Crossbow | 15.4 | 12.6 – 17.8 | 7.13 | 31% / 55% | 129,984 | 140.1 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Ranged · Long-Range | Griffin 2H Crossbow | 15.2 | 12.4 – 17.5 | 5.94 | 29% / 73% | 152,198 | 164 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Ranged · Powerful | Griffin 2H Crossbow | 12.7 | 10.4 – 14.7 | 8.64 | 31% / 56% | 135,590 | 146.1 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Ranged · Powerful | Griffin 2H Crossbow | 14.3 | 11.7 – 16.6 | 7.67 | 31% / 72% | 161,505 | 174.1 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Ranged · Powerful | Griffin 2H Crossbow | 27.5 | 22.4 – 31.7 | 4 | 54% / 6% | 124,530 | 134.2 | 972 Jadestone Bolts | 0 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 521.1 | 379.5 – 682 | 0.03 | 93% / 2% | 5 | 0 | 5,625 Air Rune, 625 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 515.7 | 376.7 – 677.2 | 0.03 | 92% / 2% | 26 | 0 | 5,692 Air Rune, 632 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 517.5 | 377.7 – 681.3 | 0.03 | 92% / 1% | 12 | 0 | 5,669 Air Rune, 630 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 493.9 | 365.4 – 638 | 0.03 | 93% / 3% | 23 | 0 | 5,958 Air Rune, 662 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 482.4 | 359.3 – 621.4 | 0.03 | 91% / 3% | 54 | 0.1 | 6,098 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 486 | 361.2 – 626.4 | 0.03 | 92% / 4% | 32 | 0 | 6,055 Air Rune, 673 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Spectre Wand + Fire Crush | 468.9 | 351.6 – 603.1 | 0.03 | 89% / 3% | 64 | 0.1 | 5,568 Fire Rune, 1,392 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Spectre Wand + Air Torrent | 488.1 | 362.3 – 632.9 | 0.05 | 89% / 5% | 102 | 0.1 | 6,030 Air Rune, 670 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 448.8 | 337.6 – 569.1 | 0.03 | 9% / 5% | 68 | 0.1 | 6,510 Air Rune, 723 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Spectre Wand + Water Crush | 436.4 | 330.5 – 553.2 | 0.06 | 82% / 8% | 478 | 0.5 | 5,921 Water Rune, 1,480 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 440.9 | 332.9 – 555.2 | 0.03 | 9% / 6% | 143 | 0.1 | 6,607 Air Rune, 734 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Focused | Spectre Wand + Earth Crush | 429.9 | 326.6 – 543.3 | 0.06 | 82% / 5% | 248 | 0.3 | 5,992 Earth Rune, 1,498 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Spectre Staff + Water Crush | 334.7 | 259.6 – 405.6 | 0.04 | 84% / 7% | 638 | 0.7 | 5,749 Water Rune, 1,437 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Spectre Staff + Fire Crush | 338.7 | 261.9 – 411.3 | 0.07 | 78% / 16% | 3,309 | 3.6 | 5,714 Fire Rune, 1,429 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 262.6 | 210.9 – 308.2 | 0.17 | 67% / 14% | 5,059 | 5.5 | 6,391 Fire Rune, 1,598 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Spectre Wand + Earth Crush | 400.2 | 305.4 – 498.5 | 0.09 | 87% / 12% | 1,363 | 1.5 | 6,315 Earth Rune, 1,579 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 196.2 | 161.5 – 225.9 | 0.23 | 57% / 19% | 8,773 | 9.5 | 6,981 Fire Rune, 1,745 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 267.6 | 213.8 – 315.1 | 0.17 | 76% / 1% | 2,032 | 2.2 | 6,347 Fire Rune, 1,587 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Spectre Staff + Earth Crush | 306.4 | 242.4 – 365.8 | 0.08 | 76% / 1% | 2,376 | 2.6 | 6,002 Earth Rune, 1,500 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Spectre Staff + Air Torrent | 251.6 | 202.7 – 295.8 | 0.14 | 57% / 21% | 6,532 | 7 | 7,300 Air Rune, 811 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 184.2 | 151.8 – 211 | 0.24 | 63% / 27% | 15,485 | 16.7 | 7,088 Fire Rune, 1,772 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Empowered | Spectre Staff + Air Torrent | 160.5 | 132 – 183.7 | 0.28 | 56% / 26% | 10,850 | 11.7 | 8,212 Air Rune, 912 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Spectre Staff + Air Torrent | 305.5 | 241.9 – 364.7 | 0.12 | 72% / 13% | 3,404 | 3.7 | 6,761 Air Rune, 751 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Spectre Wand + Fire Crush | 232.6 | 189.4 – 270.6 | 0.19 | 79% / 19% | 8,129 | 8.8 | 8,137 Fire Rune, 2,034 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Spectre Staff + Fire Crush | 260.8 | 209.4 – 305.4 | 0.13 | 85% / 18% | 5,076 | 5.5 | 6,407 Fire Rune, 1,602 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Spectre Wand + Earth Crush | 216.7 | 177.6 – 251.1 | 0.21 | 77% / 2% | 8,530 | 9.2 | 8,311 Earth Rune, 2,078 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 136.2 | 111.7 – 155.8 | 0.33 | 54% / 2% | 14,245 | 15.3 | 7,516 Fire Rune, 1,879 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 68.1 | 55.3 – 78.2 | 0.95 | 42% / 43% | 31,451 | 33.9 | 8,121 Water Rune, 2,030 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Spectre Wand + Air Torrent | 238.9 | 193.5 – 279 | 0.15 | 78% / 21% | 8,294 | 8.9 | 9,078 Air Rune, 1,009 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Spectre Staff + Fire Crush | 135.3 | 111 – 154.7 | 0.33 | 57% / 2% | 8,197 | 8.8 | 7,524 Fire Rune, 1,881 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Spectre Staff + Air Torrent | 62.8 | 50.9 – 72.2 | 0.72 | 33% / 45% | 37,158 | 40 | 9,190 Air Rune, 1,021 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Focused | Spectre Wand + Air Torrent | 180.7 | 149.2 – 206.7 | 0.3 | 76% / 23% | 10,376 | 11.2 | 9,790 Air Rune, 1,088 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Spectre Staff + Air Torrent | 110.3 | 89.9 – 126.2 | 0.59 | 77% / 31% | 16,322 | 17.6 | 8,714 Air Rune, 968 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Empowered | Spectre Staff + Air Torrent | 70.4 | 57.2 – 80.8 | 0.78 | 39% / 39% | 35,119 | 37.9 | 9,114 Air Rune, 1,013 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 141.5 | 116.2 – 161.9 | 0.46 | 38% / 27% | 25,560 | 27.6 | 7,468 Water Rune, 1,867 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Spectre Wand + Air Torrent | 140.8 | 115.6 – 161.2 | 0.39 | 73% / 27% | 18,666 | 20.1 | 10,277 Air Rune, 1,142 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 35.5 | 28.9 – 40.9 | 1.83 | 3% / 56% | 63,102 | 68 | 8,411 Water Rune, 2,103 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Spectre Staff + Air Torrent | 62.6 | 55.7 – 151.8 | 1.04 | 82% / 32% | 30,416 | 32.8 | 9,191 Air Rune, 1,021 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Magic · Empowered | Spectre Staff + Air Torrent | 122 | 99.7 – 139.4 | 0.66 | 73% / 39% | 23,485 | 25.3 | 8,597 Air Rune, 955 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Spectre Staff + Air Torrent | 43.2 | 38.4 – 98.3 | 1.27 | 57% / 56% | 49,502 | 53.4 | 9,386 Air Rune, 1,043 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 50.7 | 45.2 – 90.6 | 1.28 | 57% / 32% | 34,984 | 37.7 | 8,276 Water Rune, 2,069 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Magic · Focused | Spectre Wand + Fire Crush | 93.9 | 76.6 – 107.4 | 0.85 | 62% / 41% | 45,136 | 48.6 | 9,645 Fire Rune, 2,411 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Spectre Wand + Air Torrent | 107.7 | 87.8 – 123.3 | 0.51 | 67% / 33% | 32,872 | 35.4 | 10,682 Air Rune, 1,187 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 23.3 | 19 – 26.9 | 2.79 | 22% / 65% | 93,810 | 101.1 | 8,520 Water Rune, 2,130 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 13.4 | 11.9 – 55.6 | 4.85 | 41% / 66% | 94,403 | 101.7 | 8,608 Water Rune, 2,152 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Magic · Empowered | Spectre Staff + Air Torrent | 25.8 | 21.1 – 29.8 | 3.1 | 2% / 62% | 88,264 | 95.1 | 9,560 Air Rune, 1,062 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Magic · Empowered | Spectre Staff + Earth Crush | 40.4 | 32.9 – 46.5 | 1.98 | 34% / 34% | 35,907 | 38.7 | 8,368 Earth Rune, 2,092 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Magic · Focused | Spectre Wand + Fire Crush | 66.8 | 54.2 – 76.7 | 1.2 | 56% / 42% | 55,998 | 60.4 | 9,940 Fire Rune, 2,485 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 30.8 | 27.3 – 104.2 | 2.11 | 77% / 5% | 55,408 | 59.7 | 8,453 Water Rune, 2,113 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Magic · Empowered | Spectre Staff + Air Torrent | 79.9 | 65.2 – 91.7 | 1 | 71% / 39% | 42,788 | 46.1 | 9,018 Air Rune, 1,002 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Magic · Empowered | Spectre Staff + Earth Crush | 35.1 | 28.6 – 40.4 | 2.28 | 33% / 36% | 41,235 | 44.4 | 8,415 Earth Rune, 2,104 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Magic · Empowered | Spectre Staff + Air Torrent | 72.1 | 58.7 – 82.8 | 1.11 | 7% / 46% | 55,132 | 59.4 | 9,096 Air Rune, 1,011 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Magic · Empowered | Spectre Staff + Earth Crush | 30.5 | 24.9 – 35.1 | 2.62 | 32% / 37% | 43,210 | 46.6 | 8,456 Earth Rune, 2,114 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Magic · Empowered | Spectre Staff + Air Torrent | 22.9 | 18.6 – 26.4 | 3.5 | 22% / 45% | 64,853 | 69.9 | 9,590 Air Rune, 1,066 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Spectre Staff + Water Crush | 11.2 | 9.1 – 12.9 | 5.8 | 17% / 71% | 125,364 | 135.1 | 8,628 Water Rune, 2,157 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Magic · Empowered | Spectre Staff + Fire Crush | 16.6 | 13.6 – 19.2 | 5.41 | 15% / 68% | 122,896 | 132.4 | 8,579 Fire Rune, 2,145 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Magic · Empowered | Spectre Staff + Fire Crush | 15.7 | 12.8 – 18.2 | 5.73 | 19% / 46% | 100,328 | 108.1 | 8,587 Fire Rune, 2,147 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Magic · Empowered | Spectre Staff + Fire Crush | 11.6 | 9.5 – 13.4 | 7.76 | 17% / 74% | 169,832 | 183 | 8,624 Fire Rune, 2,156 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Magic · Empowered | Spectre Staff + Air Torrent | 38.6 | 31.4 – 44.4 | 2.33 | 57% / 59% | 103,852 | 111.9 | 9,432 Air Rune, 1,048 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Magic · Empowered | Spectre Staff + Fire Crush | 9.7 | 7.9 – 11.3 | 9.24 | 15% / 53% | 129,672 | 139.8 | 8,641 Fire Rune, 2,160 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Magic · Empowered | Spectre Staff + Water Crush | 7.5 | 6.1 – 8.7 | 11.93 | 14% / 75% | 164,846 | 177.7 | 8,660 Water Rune, 2,165 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Magic · Empowered | Spectre Staff + Fire Crush | 7.7 | 6.2 – 8.9 | 11.73 | 14% / 73% | 192,238 | 207.2 | 8,659 Fire Rune, 2,165 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Fire Crush | 26.6 | 21.7 – 30.7 | 4.13 | 4% / 6% | 104,634 | 112.8 | 10,377 Fire Rune, 2,594 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Magic · Empowered | Spectre Staff + Water Crush | 10.8 | 8.8 – 12.5 | 8.3 | 19% / 54% | 110,372 | 119 | 8,631 Water Rune, 2,158 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Magic · Empowered | Spectre Staff + Water Crush | 31.3 | 25.5 – 36 | 2.88 | 54% / 62% | 114,407 | 123.3 | 8,449 Water Rune, 2,112 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Air Torrent | 21.3 | 17.4 – 24.6 | 5.16 | 38% / 57% | 115,427 | 124.4 | 11,739 Air Rune, 1,304 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Magic · Empowered | Spectre Staff + Water Crush | 5.8 | 4.7 – 6.7 | 15.51 | 13% / 76% | 173,317 | 186.8 | 8,676 Water Rune, 2,169 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Earth Crush | 18.8 | 15.3 – 21.7 | 5.87 | 38% / 58% | 120,495 | 129.9 | 10,463 Earth Rune, 2,616 Decay Rune | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Magic · Empowered | Spectre Staff + Air Torrent | 4.4 | 3.5 – 5 | 25.22 | 11% / 75% | 183,017 | 197.2 | 9,774 Air Rune, 1,086 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Magic · Empowered | Spectre Staff + Earth Crush | 7.8 | 6.3 – 9 | 14.11 | 17% / 57% | 129,346 | 139.4 | 8,658 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |

### Mốc 99

240 dòng.

| Quái | Lv | Master | Task | Style · stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 494.8 | 365.8 – 638.9 | 0.03 | 94% / 1% | 9 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 495.9 | 366.4 – 640.8 | 0.03 | 94% / 2% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 487.9 | 362.2 – 628.3 | 0.03 | 93% / 2% | 24 | 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 469.4 | 352 – 599 | 0.03 | 93% / 2% | 34 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 473.8 | 354.7 – 604.2 | 0.03 | 93% / 2% | 13 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 459.9 | 344.8 – 584.4 | 0.03 | 92% / 3% | 42 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 439.7 | 332.2 – 553.3 | 0.03 | 91% / 3% | 118 | 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 460 | 344.8 – 588.9 | 0.05 | 9% / 4% | 134 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 440.6 | 332.7 – 554.8 | 0.03 | 91% / 4% | 83 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 454.4 | 340.6 – 575.9 | 0.06 | 92% / 6% | 144 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 429 | 325.9 – 537.2 | 0.04 | 92% / 4% | 171 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Melee · Stab | Black Dragon Spear | 422.3 | 321.2 – 529.8 | 0.06 | 88% / 6% | 437 | 0.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Melee · Stab | Black Dragon Spear | 345.4 | 266.4 – 421.1 | 0.04 | 85% / 8% | 973 | 0.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Melee · Block | Storm Fang 2H Sword | 409.8 | 312.4 – 508.6 | 0.06 | 9% / 11% | 937 | 0.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Melee · Block | Storm Fang 2H Sword | 372.8 | 286.8 – 455.5 | 0.12 | 89% / 1% | 1,417 | 0.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Melee · Block | Storm Fang 2H Sword | 396.8 | 302.8 – 488.6 | 0.09 | 9% / 8% | 1,220 | 0.8 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Melee · Block | Storm Fang 2H Sword | 327.4 | 255.2 – 394.6 | 0.14 | 88% / 13% | 2,744 | 1.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Melee · Crush | Dragonrune Greatsword | 288.2 | 231.1 – 340.9 | 0.16 | 85% / 13% | 2,891 | 1.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Melee · Crush | Dragonrune Greatsword | 325.3 | 254 – 392.1 | 0.08 | 85% / 13% | 3,383 | 2.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Melee · Block | Storm Fang 2H Sword | 382.6 | 294.4 – 472.3 | 0.09 | 88% / 14% | 2,184 | 1.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Melee · Stab | Black Dragon Spear | 289.4 | 231.8 – 342.4 | 0.16 | 87% / 18% | 5,546 | 3.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Melee · Block | Storm Fang 2H Sword | 279 | 222.7 – 329.1 | 0.16 | 87% / 17% | 3,933 | 2.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Melee · Crush | Dragonrune Greatsword | 314.7 | 247.5 – 377.1 | 0.11 | 84% / 16% | 4,738 | 3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Melee · Block | Storm Fang 2H Sword | 240.4 | 194.8 – 277.8 | 0.19 | 86% / 13% | 6,522 | 4.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Melee · Crush | Dragonrune Greatsword | 263.4 | 211.3 – 308.6 | 0.13 | 86% / 13% | 4,185 | 2.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Melee · Stab | Black Dragon Spear | 225.4 | 184.4 – 261.2 | 0.2 | 83% / 15% | 6,870 | 4.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Melee · Slash | Dragonrune Greatsword | 162.5 | 133.8 – 185.9 | 0.28 | 68% / 24% | 18,856 | 12.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Melee · Block | Storm Fang 2H Sword | 159.9 | 131.5 – 183 | 0.41 | 82% / 28% | 12,902 | 8.3 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Melee · Stab | Black Dragon Spear | 234.4 | 190.5 – 271.6 | 0.15 | 84% / 15% | 6,712 | 4.3 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Melee · Crush | Dragonrune Greatsword | 173 | 142.9 – 197.7 | 0.26 | 77% / 24% | 10,726 | 6.9 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Melee · Block | Storm Fang 2H Sword | 189.3 | 155.6 – 217.3 | 0.24 | 83% / 3% | 15,456 | 9.9 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Melee · Stab | Black Dragon Spear | 194.3 | 160 – 223.5 | 0.28 | 82% / 17% | 8,096 | 5.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 120.6 | 98.4 – 137.8 | 0.54 | 81% / 21% | 12,407 | 8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Melee · Block | Storm Fang 2H Sword | 181.9 | 150.1 – 208.2 | 0.3 | 84% / 26% | 14,944 | 9.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 192.7 | 158.5 – 221.5 | 0.34 | 56% / 33% | 32,010 | 20.6 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Melee · Stab | Black Dragon Spear | 156.8 | 128.9 – 179.7 | 0.35 | 8% / 19% | 14,346 | 9.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Melee · Block | Storm Fang 2H Sword | 115.4 | 94.1 – 132 | 0.56 | 78% / 38% | 28,930 | 18.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Melee · Crush | Dragonrune Greatsword | 76.6 | 68.2 – 164.6 | 0.85 | 84% / 23% | 23,414 | 15.1 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 122.3 | 99.9 – 139.7 | 0.65 | 77% / 27% | 17,702 | 11.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Melee · Block | Storm Fang 2H Sword | 93.6 | 83.3 – 172.8 | 0.59 | 85% / 38% | 24,144 | 15.5 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Melee · Crush | Dragonrune Greatsword | 68.9 | 61.3 – 117 | 0.94 | 76% / 39% | 45,574 | 29.3 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Melee · Block | Storm Fang 2H Sword | 111.8 | 91.1 – 127.9 | 0.72 | 77% / 28% | 33,358 | 21.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Melee · Stab | Black Dragon Spear | 119.6 | 97.6 – 136.7 | 0.46 | 76% / 24% | 24,990 | 16.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 96 | 78.1 – 109.8 | 0.68 | 74% / 5% | 51,867 | 33.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 59.2 | 52.7 – 135.5 | 1.1 | 82% / 52% | 54,951 | 35.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 113.6 | 92.6 – 129.9 | 0.7 | 78% / 47% | 47,591 | 30.6 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 73.6 | 59.9 – 84.5 | 1.09 | 64% / 42% | 45,567 | 29.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Melee · Stab | Black Dragon Spear | 80.3 | 65.5 – 92.2 | 1 | 69% / 3% | 42,177 | 27.1 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 36.3 | 32.2 – 109 | 1.79 | 8% / 35% | 40,990 | 26.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 88.2 | 72.1 – 101 | 0.91 | 75% / 28% | 32,628 | 21 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 64.6 | 52.4 – 74.2 | 1.24 | 62% / 44% | 52,421 | 33.7 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 80.8 | 65.9 – 92.7 | 0.99 | 75% / 32% | 40,442 | 26 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Melee · Crush | Dragonrune Greatsword | 57.5 | 46.8 – 66.2 | 1.39 | 62% / 45% | 55,043 | 35.4 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Melee · Slash | Dragonrune Greatsword | 31.9 | 26 – 36.7 | 2.5 | 33% / 54% | 81,735 | 52.5 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Melee · Slash | Dragonrune Greatsword | 57.9 | 47.1 – 66.7 | 1.12 | 69% / 59% | 79,996 | 51.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 98.5 | 80.1 – 112.7 | 0.91 | 74% / 55% | 73,632 | 47.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Melee · Crush | Dragonrune Greatsword | 28.3 | 23.1 – 32.6 | 3.18 | 35% / 55% | 125,464 | 80.7 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 46.6 | 38 – 53.7 | 1.93 | 54% / 64% | 114,693 | 73.7 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 45.5 | 37.2 – 52.5 | 1.98 | 64% / 44% | 80,679 | 51.9 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 12.2 | 9.9 – 14.1 | 7.39 | 19% / 61% | 155,659 | 100.1 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 45.6 | 37.2 – 52.6 | 1.97 | 63% / 66% | 113,723 | 73.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 41.9 | 34.1 – 48.2 | 2.15 | 6% / 63% | 131,680 | 84.7 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Melee · Block | Storm Fang 2H Sword | 42.9 | 35 – 49.5 | 2.56 | 64% / 45% | 81,290 | 52.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Melee · Crush | Dragonrune Greatsword | 23.9 | 19.5 – 27.6 | 3.77 | 41% / 62% | 131,054 | 84.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 36 | 29.4 – 41.5 | 2.5 | 62% / 47% | 91,669 | 58.9 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Melee · Stab | Black Dragon Spear | 31.6 | 25.8 – 36.4 | 3.48 | 56% / 43% | 90,031 | 57.9 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Melee · Slash | Dragonrune Greatsword | 36.3 | 29.6 – 41.8 | 2.48 | 61% / 68% | 122,621 | 78.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Melee · Stab | Black Dragon Spear | 26.7 | 21.8 – 30.8 | 4.12 | 56% / 44% | 95,028 | 61.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Melee · Stab | Black Dragon Spear | 37.6 | 30.6 – 43.3 | 3.32 | 62% / 39% | 87,099 | 56 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Melee · Slash | Dragonrune Greatsword | 35.9 | 29.2 – 41.3 | 3.06 | 67% / 66% | 129,289 | 83.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Melee · Crush | Dragonrune Greatsword | 17.3 | 14.1 – 20 | 6.37 | 39% / 64% | 151,532 | 97.4 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Melee · Slash | Dragonrune Greatsword | 45.5 | 37.2 – 52.5 | 2.74 | 71% / 6% | 111,949 | 72 |  | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Melee · Slash | Dragonrune Greatsword | 14.8 | 12.1 – 17.1 | 8.47 | 28% / 61% | 146,707 | 94.3 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Melee · Stab | Black Dragon Spear | 34 | 27.7 – 39.2 | 3.67 | 61% / 4% | 94,315 | 60.6 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Melee · Crush | Dragonrune Greatsword | 34.4 | 28 – 39.5 | 3.64 | 64% / 41% | 98,445 | 63.3 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Melee · Slash | Dragonrune Greatsword | 21.3 | 17.4 – 24.6 | 5.86 | 57% / 52% | 98,292 | 63.2 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Melee · Stab | Black Dragon Spear | 19.7 | 16.1 – 22.7 | 6.35 | 52% / 49% | 117,911 | 75.8 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Melee · Crush | Dragonrune Greatsword | 14.3 | 11.7 – 16.6 | 8.73 | 35% / 67% | 175,529 | 112.8 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Melee · Slash | Dragonrune Greatsword | 30.9 | 25.2 – 35.5 | 4.05 | 65% / 67% | 118,836 | 76.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Melee · Crush | Dragonrune Greatsword | 11.6 | 9.4 – 13.4 | 10.79 | 34% / 67% | 154,735 | 99.5 |  | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 493.6 | 365.2 – 637.4 | 0.03 | 94% / 2% | 17 | 0 | 596 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 504.4 | 370.9 – 655.7 | 0.03 | 93% / 2% | 14 | 0 | 583 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 501.2 | 369.2 – 650.3 | 0.03 | 93% / 1% | 6 | 0 | 587 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 467.6 | 350.7 – 596.4 | 0.03 | 93% / 2% | 57 | 0 | 628 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 473.6 | 354.6 – 605.7 | 0.03 | 93% / 3% | 30 | 0 | 621 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 451.2 | 338.4 – 571 | 0.03 | 93% / 3% | 72 | 0.1 | 648 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 459.1 | 344.2 – 583.1 | 0.03 | 92% / 3% | 38 | 0 | 638 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 449.8 | 338.3 – 570.9 | 0.06 | 9% / 4% | 212 | 0.1 | 650 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 432.3 | 328.2 – 542.1 | 0.04 | 92% / 4% | 139 | 0.1 | 671 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 445.5 | 335.4 – 564.1 | 0.06 | 9% / 6% | 267 | 0.2 | 655 Spectre Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 401.8 | 306.7 – 496.8 | 0.04 | 89% / 5% | 285 | 0.2 | 708 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Ranged · Accurate | Black Dragon Bow | 435 | 329.7 – 547.4 | 0.06 | 9% / 5% | 151 | 0.1 | 668 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Ranged · Accurate | Black Dragon Bow | 371.6 | 286.6 – 454.2 | 0.04 | 89% / 6% | 363 | 0.2 | 746 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 386 | 296.5 – 477.8 | 0.07 | 87% / 12% | 1,664 | 1.1 | 606 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Ranged · Accurate | Black Dragon Bow | 331 | 257.4 – 400.2 | 0.14 | 82% / 11% | 2,546 | 1.6 | 795 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Ranged · Accurate | Black Dragon Bow | 373.9 | 289 – 460.2 | 0.09 | 86% / 1% | 1,948 | 1.2 | 743 Spectre Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Ranged · Powerful | Storm Lynx 2H Crossbow | 296.1 | 236 – 352 | 0.15 | 81% / 15% | 4,490 | 2.9 | 698 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Ranged · Powerful | Storm Lynx 2H Crossbow | 326.9 | 255 – 394 | 0.14 | 88% / 1% | 1,296 | 0.8 | 667 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Ranged · Powerful | Storm Lynx 2H Crossbow | 353.5 | 273 – 430.3 | 0.07 | 88% / 1% | 1,537 | 1 | 640 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Ranged · Powerful | Storm Lynx 2H Crossbow | 342.6 | 264.2 – 417 | 0.1 | 81% / 16% | 3,460 | 2.2 | 651 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 257.4 | 206.8 – 301.5 | 0.17 | 81% / 2% | 8,299 | 5.3 | 738 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 242.8 | 196.7 – 284.4 | 0.18 | 76% / 19% | 5,838 | 3.8 | 752 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Ranged · Accurate | Black Dragon Bow | 348.1 | 268.7 – 425.1 | 0.1 | 84% / 13% | 2,387 | 1.5 | 774 Spectre Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Ranged · Accurate | Black Dragon Bow | 202.6 | 166 – 233.8 | 0.22 | 78% / 16% | 9,844 | 6.3 | 952 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Ranged · Powerful | Storm Lynx 2H Crossbow | 239.9 | 194.4 – 279.9 | 0.15 | 82% / 15% | 5,753 | 3.7 | 755 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Ranged · Powerful | Storm Lynx 2H Crossbow | 196.2 | 161.5 – 225.9 | 0.23 | 77% / 17% | 9,731 | 6.3 | 800 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 207.4 | 170.1 – 239.9 | 0.22 | 78% / 18% | 9,866 | 6.3 | 788 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 134.7 | 110.4 – 153.8 | 0.48 | 73% / 32% | 18,135 | 11.7 | 863 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Ranged · Powerful | Storm Lynx 2H Crossbow | 206.6 | 169.3 – 238.9 | 0.17 | 78% / 17% | 9,391 | 6 | 789 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Ranged · Powerful | Storm Lynx 2H Crossbow | 211.4 | 173.3 – 245 | 0.21 | 82% / 19% | 5,840 | 3.8 | 784 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Ranged · Powerful | Storm Lynx 2H Crossbow | 155.7 | 127.9 – 178.4 | 0.29 | 71% / 34% | 21,673 | 13.9 | 841 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Ranged · Powerful | Storm Lynx 2H Crossbow | 171.9 | 141.9 – 196.4 | 0.32 | 75% / 19% | 11,078 | 7.1 | 825 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 97 | 78.9 – 111 | 0.67 | 67% / 24% | 16,772 | 10.8 | 901 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 143.1 | 117.6 – 163.8 | 0.38 | 67% / 29% | 20,450 | 13.2 | 854 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 266 | 212.9 – 312.9 | 0.24 | 71% / 25% | 17,106 | 11 | 729 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Ranged · Powerful | Storm Lynx 2H Crossbow | 132.4 | 108.5 – 151 | 0.41 | 72% / 22% | 19,416 | 12.5 | 865 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 92.7 | 75.6 – 106 | 0.7 | 65% / 43% | 39,112 | 25.1 | 906 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Ranged · Powerful | Storm Lynx 2H Crossbow | 64.9 | 57.9 – 143.8 | 1 | 79% / 26% | 30,089 | 19.3 | 934 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 95.3 | 77.6 – 109 | 0.84 | 7% / 32% | 24,218 | 15.6 | 1,084 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 80.5 | 71.7 – 148.7 | 0.68 | 77% / 43% | 31,840 | 20.5 | 918 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Ranged · Powerful | Storm Lynx 2H Crossbow | 98.3 | 87.4 – 146.4 | 0.66 | 81% / 31% | 27,554 | 17.7 | 900 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 72 | 58.6 – 82.7 | 1.11 | 57% / 34% | 46,779 | 30.1 | 1,112 Spectre Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Ranged · Powerful | Storm Lynx 2H Crossbow | 100.7 | 81.8 – 115.4 | 0.55 | 66% / 27% | 33,014 | 21.2 | 897 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 68.3 | 55.5 – 78.5 | 0.95 | 55% / 54% | 65,807 | 42.3 | 930 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 47.5 | 42.3 – 111.8 | 1.37 | 71% / 56% | 67,914 | 43.7 | 952 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 81.3 | 66.4 – 93.3 | 0.98 | 57% / 52% | 61,303 | 39.4 | 917 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 101.9 | 82.8 – 116.7 | 0.79 | 74% / 33% | 28,355 | 18.2 | 896 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 59.3 | 48.1 – 68.2 | 1.35 | 54% / 35% | 55,274 | 35.5 | 940 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 27.4 | 24.3 – 88.8 | 2.37 | 68% / 4% | 52,432 | 33.7 | 972 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 73.5 | 59.8 – 84.3 | 1.09 | 65% / 31% | 41,230 | 26.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 93.3 | 76.1 – 106.7 | 0.86 | 74% / 34% | 32,801 | 21.1 | 905 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Ranged · Accurate | Black Dragon Bow | 60.5 | 49.1 – 69.6 | 1.32 | 66% / 37% | 53,762 | 34.6 | 1,126 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 83.2 | 67.9 – 95.3 | 0.96 | 73% / 36% | 34,681 | 22.3 | 915 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 62.9 | 51 – 72.3 | 1.27 | 55% / 42% | 51,177 | 32.9 | 936 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 35.9 | 29.2 – 41.3 | 1.81 | 44% / 63% | 96,406 | 62 | 963 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 80.8 | 65.9 – 92.7 | 1.11 | 63% / 58% | 88,198 | 56.7 | 918 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Ranged · Powerful | Storm Lynx 2H Crossbow | 71.7 | 58.3 – 82.3 | 1.26 | 74% / 45% | 80,930 | 52 | 927 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 61.7 | 50 – 70.9 | 1.46 | 76% / 66% | 130,567 | 83.9 | 937 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Ranged · Accurate | Black Dragon Bow | 30.3 | 24.7 – 34.9 | 2.97 | 52% / 51% | 104,696 | 67.3 | 1,163 Spectre Arrows | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 49.1 | 40.1 – 56.7 | 1.83 | 61% / 51% | 105,049 | 67.5 | 950 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 24.6 | 20.1 – 28.4 | 3.66 | 35% / 69% | 133,249 | 85.7 | 975 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Ranged · Powerful | Storm Lynx 2H Crossbow | 49.1 | 40.1 – 56.7 | 1.83 | 76% / 66% | 150,880 | 97 | 950 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Ranged · Accurate | Black Dragon Bow | 19.1 | 15.6 – 22 | 5.77 | 34% / 53% | 107,204 | 68.9 | 1,177 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Ranged · Powerful | Storm Lynx 2H Crossbow | 43.9 | 35.8 – 50.5 | 2.05 | 62% / 53% | 92,995 | 59.8 | 955 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Ranged · Accurate | Black Dragon Bow | 23.5 | 19.2 – 27.1 | 3.83 | 48% / 54% | 116,401 | 74.8 | 1,171 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Ranged · Powerful | Storm Lynx 2H Crossbow | 19.4 | 15.8 – 22.4 | 5.68 | 36% / 5% | 114,248 | 73.5 | 980 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 19.3 | 15.8 – 22.3 | 4.67 | 33% / 7% | 142,087 | 91.3 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Ranged · Powerful | Storm Lynx 2H Crossbow | 16.3 | 13.3 – 18.8 | 6.75 | 35% / 51% | 119,826 | 77 | 983 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 24.9 | 20.3 – 28.7 | 5.03 | 43% / 45% | 110,732 | 71.2 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Ranged · Powerful | Storm Lynx 2H Crossbow | 18.1 | 14.8 – 20.9 | 6.07 | 35% / 69% | 150,381 | 96.7 | 982 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Ranged · Powerful | Storm Lynx 2H Crossbow | 32.8 | 26.8 – 37.8 | 3.35 | 59% / 56% | 110,744 | 71.2 | 966 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 18.6 | 15.2 – 21.6 | 6.7 | 3% / 62% | 131,803 | 84.7 | 981 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 31.2 | 25.4 – 35.9 | 4 | 48% / 51% | 102,880 | 66.1 | 968 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 21.6 | 17.6 – 25 | 5.79 | 41% / 46% | 119,666 | 76.9 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 24.3 | 19.9 – 28.1 | 5.14 | 48% / 46% | 120,936 | 77.8 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Ranged · Accurate | Black Dragon Bow | 13 | 10.6 – 15 | 9.62 | 42% / 58% | 120,474 | 77.5 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 11.6 | 9.5 – 13.4 | 10.75 | 32% / 55% | 144,973 | 93.2 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 28.3 | 23.1 – 32.6 | 4.42 | 56% / 59% | 132,069 | 84.9 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 10.6 | 8.7 – 12.3 | 11.76 | 23% / 69% | 136,447 | 87.7 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Ranged · Powerful | Storm Lynx 2H Crossbow | 23.1 | 18.9 – 26.7 | 5.41 | 55% / 6% | 117,304 | 75.4 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 519.2 | 378.5 – 678.9 | 0.03 | 93% / 2% | 5 | 0 | 5,649 Air Rune, 628 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 515.4 | 376.6 – 676.1 | 0.03 | 93% / 2% | 23 | 0 | 5,695 Air Rune, 633 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 524.7 | 381.3 – 691.9 | 0.03 | 92% / 1% | 11 | 0 | 5,582 Air Rune, 620 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 502.7 | 370 – 654.4 | 0.03 | 93% / 3% | 20 | 0 | 5,850 Air Rune, 650 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 482.3 | 359.2 – 620 | 0.03 | 91% / 3% | 46 | 0 | 6,100 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 488.6 | 362.6 – 631.6 | 0.03 | 92% / 3% | 28 | 0 | 6,023 Air Rune, 669 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Magic · Focused | Spectre Wand + Fire Torrent | 464.1 | 348 – 595.6 | 0.03 | 9% / 2% | 57 | 0 | 6,323 Fire Rune, 702 Blood Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Magic · Focused | Spectre Wand + Air Torrent | 479.2 | 357.6 – 619.4 | 0.05 | 9% / 5% | 91 | 0.1 | 6,138 Air Rune, 682 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 446.9 | 336.2 – 565.7 | 0.03 | 9% / 5% | 60 | 0 | 6,534 Air Rune, 726 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Magic · Focused | Spectre Wand + Water Torrent | 440.4 | 332.6 – 559.9 | 0.06 | 83% / 7% | 411 | 0.3 | 6,613 Water Rune, 735 Blood Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Magic · Focused | Spectre Wand + Air Torrent | 448.1 | 337.1 – 567.9 | 0.03 | 91% / 5% | 124 | 0.1 | 6,518 Air Rune, 724 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Magic · Focused | Spectre Wand + Earth Torrent | 438.7 | 331.7 – 557 | 0.06 | 83% / 4% | 216 | 0.1 | 6,634 Earth Rune, 737 Blood Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 370.8 | 287 – 455.8 | 0.04 | 85% / 6% | 505 | 0.3 | 6,107 Water Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 368.6 | 285.2 – 455.5 | 0.07 | 8% / 14% | 2,670 | 1.7 | 6,129 Fire Rune, 681 Blood Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 295.6 | 235.7 – 351.3 | 0.15 | 71% / 12% | 4,048 | 2.6 | 6,860 Fire Rune, 762 Blood Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Magic · Focused | Spectre Wand + Earth Torrent | 424.8 | 322.9 – 533.9 | 0.08 | 87% / 1% | 1,068 | 0.7 | 6,804 Earth Rune, 756 Blood Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 233.9 | 190.2 – 272.3 | 0.19 | 62% / 17% | 7,089 | 4.6 | 7,478 Fire Rune, 831 Blood Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 308.5 | 243.7 – 368.7 | 0.15 | 79% / 9% | 1,617 | 1 | 6,731 Fire Rune, 748 Blood Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 331.9 | 257.9 – 401.6 | 0.07 | 79% / 9% | 1,930 | 1.2 | 6,496 Earth Rune, 722 Blood Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 281.7 | 225.2 – 332.8 | 0.12 | 62% / 19% | 5,285 | 3.4 | 6,999 Air Rune, 778 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 219.4 | 179.9 – 254.3 | 0.2 | 67% / 24% | 12,479 | 8 | 7,622 Fire Rune, 847 Blood Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 180.3 | 148.9 – 206.2 | 0.25 | 62% / 22% | 8,914 | 5.7 | 8,014 Air Rune, 890 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 322.3 | 252.2 – 387.8 | 0.11 | 75% / 12% | 2,816 | 1.8 | 6,592 Air Rune, 732 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Magic · Focused | Spectre Wand + Fire Torrent | 258.6 | 207.6 – 303.5 | 0.17 | 81% / 17% | 6,529 | 4.2 | 8,837 Fire Rune, 982 Blood Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 291.9 | 233.4 – 346 | 0.12 | 86% / 16% | 4,054 | 2.6 | 6,896 Fire Rune, 766 Blood Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Magic · Focused | Spectre Wand + Earth Torrent | 235.2 | 191.1 – 274 | 0.19 | 79% / 18% | 6,931 | 4.5 | 9,123 Earth Rune, 1,014 Blood Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 168.4 | 138.9 – 192.5 | 0.27 | 6% / 17% | 11,644 | 7.5 | 8,132 Fire Rune, 904 Blood Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 92.4 | 75.4 – 105.7 | 0.7 | 49% / 37% | 26,054 | 16.8 | 8,894 Water Rune, 988 Blood Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Magic · Focused | Spectre Wand + Air Torrent | 251.1 | 202.4 – 295.2 | 0.14 | 8% / 18% | 6,807 | 4.4 | 8,928 Air Rune, 992 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 166.3 | 137.1 – 190.1 | 0.27 | 62% / 17% | 6,705 | 4.3 | 8,154 Fire Rune, 906 Blood Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 79.5 | 64.9 – 91.3 | 0.57 | 38% / 39% | 31,124 | 20 | 9,022 Air Rune, 1,002 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 189.9 | 156.1 – 218.1 | 0.29 | 75% / 21% | 8,824 | 5.7 | 7,917 Air Rune, 880 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 126.1 | 103.1 – 143.9 | 0.52 | 8% / 27% | 13,604 | 8.8 | 8,556 Air Rune, 951 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 85.6 | 70 – 98.1 | 0.64 | 45% / 34% | 29,165 | 18.8 | 8,961 Air Rune, 996 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 180.9 | 149.3 – 207 | 0.36 | 44% / 24% | 20,764 | 13.3 | 8,008 Water Rune, 890 Blood Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Magic · Focused | Spectre Wand + Air Torrent | 148.2 | 121.6 – 169.5 | 0.37 | 74% / 23% | 15,537 | 10 | 10,188 Air Rune, 1,132 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 49 | 40 – 56.5 | 1.33 | 34% / 5% | 54,582 | 35.1 | 9,328 Water Rune, 1,036 Blood Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 77.8 | 69.3 – 169 | 0.83 | 83% / 28% | 25,085 | 16.1 | 9,039 Air Rune, 1,004 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 140.7 | 115.5 – 161 | 0.57 | 76% / 34% | 19,587 | 12.6 | 8,410 Air Rune, 934 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 57.7 | 51.3 – 117.5 | 0.95 | 62% / 51% | 42,911 | 27.6 | 9,240 Air Rune, 1,027 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 72.8 | 64.8 – 114.5 | 0.89 | 62% / 28% | 29,222 | 18.8 | 9,089 Water Rune, 1,010 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Magic · Focused | Spectre Wand + Fire Torrent | 107.7 | 87.8 – 123.3 | 0.74 | 65% / 36% | 37,564 | 24.1 | 10,683 Fire Rune, 1,187 Blood Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Magic · Focused | Spectre Wand + Air Torrent | 112.5 | 91.7 – 128.8 | 0.49 | 69% / 29% | 27,564 | 17.7 | 10,623 Air Rune, 1,180 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 31.7 | 25.9 – 36.5 | 2.05 | 26% / 6% | 84,798 | 54.5 | 9,501 Water Rune, 1,056 Blood Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 25.9 | 23 – 73.3 | 2.51 | 47% / 61% | 85,342 | 54.9 | 9,559 Water Rune, 1,062 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 32.5 | 26.5 – 37.4 | 2.46 | 23% / 58% | 79,311 | 51 | 9,493 Air Rune, 1,055 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 55.3 | 45 – 63.6 | 1.45 | 39% / 3% | 30,305 | 19.5 | 9,265 Earth Rune, 1,030 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Magic · Focused | Spectre Wand + Fire Torrent | 79.2 | 64.7 – 91 | 1.01 | 59% / 37% | 46,673 | 30 | 11,031 Fire Rune, 1,226 Blood Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 49.5 | 44.1 – 126 | 1.31 | 8% / 44% | 46,688 | 30 | 9,322 Water Rune, 1,036 Blood Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 94.3 | 76.9 – 107.9 | 0.85 | 74% / 34% | 35,606 | 22.9 | 8,874 Air Rune, 986 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 48.5 | 39.6 – 56 | 1.65 | 38% / 31% | 34,850 | 22.4 | 9,333 Earth Rune, 1,037 Blood Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 82 | 66.9 – 94 | 0.98 | 73% / 41% | 46,754 | 30.1 | 8,998 Air Rune, 1,000 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 41.9 | 34.1 – 48.2 | 1.91 | 37% / 32% | 36,632 | 23.6 | 9,399 Earth Rune, 1,044 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 29.5 | 24.1 – 34 | 2.71 | 25% / 4% | 55,191 | 35.5 | 9,523 Air Rune, 1,058 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 15.8 | 12.9 – 18.3 | 4.11 | 2% / 68% | 116,362 | 74.8 | 9,660 Water Rune, 1,073 Blood Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 23.4 | 19.1 – 27 | 3.85 | 18% / 63% | 112,190 | 72.1 | 9,584 Fire Rune, 1,065 Blood Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 22 | 18 – 25.4 | 4.09 | 22% / 41% | 85,611 | 55 | 9,598 Fire Rune, 1,066 Blood Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 16.3 | 13.3 – 18.8 | 5.53 | 2% / 71% | 158,933 | 102.2 | 9,655 Fire Rune, 1,073 Blood Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 46.5 | 38 – 53.6 | 1.94 | 63% / 55% | 92,214 | 59.3 | 9,353 Air Rune, 1,039 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 13.7 | 11.2 – 15.9 | 6.56 | 17% / 48% | 112,726 | 72.5 | 9,681 Fire Rune, 1,076 Blood Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 10.8 | 8.8 – 12.5 | 8.36 | 16% / 73% | 155,206 | 99.8 | 9,710 Water Rune, 1,079 Blood Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Fire Torrent | 10.7 | 8.8 – 12.4 | 8.38 | 17% / 7% | 179,992 | 115.7 | 9,711 Fire Rune, 1,079 Blood Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Fire Torrent | 32.4 | 26.4 – 37.3 | 3.39 | 43% / 55% | 92,669 | 59.6 | 11,603 Fire Rune, 1,289 Blood Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 15.4 | 12.6 – 17.9 | 5.83 | 22% / 48% | 96,300 | 61.9 | 9,664 Water Rune, 1,074 Blood Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 42.1 | 34.3 – 48.5 | 2.14 | 6% / 57% | 102,284 | 65.8 | 9,397 Water Rune, 1,044 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Air Torrent | 23.8 | 19.4 – 27.4 | 4.63 | 42% / 52% | 101,476 | 65.2 | 11,709 Air Rune, 1,301 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Magic · Empowered | Storm Elemental Staff + Water Torrent | 8.2 | 6.7 – 9.4 | 11.02 | 15% / 74% | 163,855 | 105.3 | 9,736 Water Rune, 1,082 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Magic · Focused | Spectre Wand + Earth Torrent | 23.1 | 18.9 – 26.7 | 4.75 | 41% / 53% | 106,202 | 68.3 | 11,717 Earth Rune, 1,302 Blood Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Magic · Focused | Spectre Wand + Earth Torrent | 34.4 | 28 – 39.6 | 3.63 | 49% / 48% | 98,838 | 63.5 | 11,579 Earth Rune, 1,287 Blood Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Magic · Empowered | Storm Elemental Staff + Air Torrent | 5.7 | 4.6 – 6.6 | 19.32 | 13% / 72% | 172,651 | 111 | 9,761 Air Rune, 1,085 Blood Rune | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 11.1 | 9 – 12.8 | 9.93 | 2% / 52% | 114,630 | 73.7 | 9,707 Earth Rune, 1,079 Blood Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 9.7 | 7.9 – 11.2 | 12.91 | 16% / 67% | 154,733 | 99.5 | 9,721 Earth Rune, 1,080 Blood Rune | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 13.8 | 11.2 – 16 | 9.06 | 22% / 48% | 107,510 | 69.1 | 9,680 Earth Rune, 1,076 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Magic · Focused | Spectre Wand + Earth Torrent | 30.6 | 25 – 35.3 | 4.08 | 47% / 49% | 107,128 | 68.9 | 11,625 Earth Rune, 1,292 Blood Rune | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 40.7 | 33.2 – 46.9 | 3.07 | 63% / 5% | 109,735 | 70.5 | 9,411 Earth Rune, 1,046 Blood Rune | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 24.6 | 20 – 28.3 | 5.09 | 55% / 61% | 107,105 | 68.9 | 9,572 Earth Rune, 1,064 Blood Rune | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Magic · Focused | Spectre Wand + Earth Torrent | 16.4 | 13.4 – 19 | 7.62 | 37% / 57% | 128,948 | 82.9 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 9.2 | 7.5 – 10.7 | 13.58 | 18% / 56% | 137,135 | 88.2 | 9,726 Earth Rune, 1,081 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 5.3 | 4.3 – 6.2 | 23.42 | 12% / 73% | 155,653 | 100.1 | 9,765 Earth Rune, 1,085 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Magic · Empowered | Storm Elemental Staff + Earth Torrent | 7.4 | 6 – 8.6 | 16.86 | 18% / 56% | 121,488 | 78.1 | 9,744 Earth Rune, 1,083 Blood Rune | 0 | Drowned Abyss |

### Người chơi giả định

Mọi skill combat = mốc (Hitpoints ≥ 10). Magic: spell chọn theo từng quái (cột Đồ).

| Mốc | Giáp Melee | Vũ khí Melee | Giáp Ranged | Vũ khí Ranged | Giáp Magic | Vũ khí Magic | Food |
|---|---|---|---|---|---|---|---|
| 1 | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stab: Stone Sword; Slash: Stone Sword; Crush: Stone Mallet; Block: Stone Sword | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Accurate: Normal Bow + Stone Arrows; Long-Range: Normal Bow + Stone Arrows | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Empowered: Water Wand; Focused: Water Wand | Shrimp (15 HP) |
| 10 | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Stab: Copper Dagger; Slash: Copper 2H Sword; Crush: Copper Mallet; Block: Copper 2H Sword | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Accurate: Oak Bow + Copper Arrows; Long-Range: Oak Bow + Copper Arrows | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Empowered: Water Wand; Focused: Water Wand | Sardine (53 HP) |
| 20 | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Stab: Iron Dagger; Slash: Iron 2H Sword; Crush: Iron Mallet; Block: Iron 2H Sword | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Accurate: Willow Bow + Iron Arrows; Powerful: Iron 2H Crossbow + Topaz Bolts; Long-Range: Willow Bow + Iron Arrows | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Empowered: Air Staff; Focused: Water Battlewand | Perch (99 HP) |
| 30 | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Stab: Steel Spear; Slash: Steel Spear; Crush: Steel Mallet; Block: Steel 2H Sword | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Accurate: Maple Bow + Steel Arrows; Powerful: Steel 2H Crossbow + Sapphire Bolts; Long-Range: Maple Bow + Steel Arrows | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Empowered: Air Battlestaff; Focused: Water Battlewand | Strawberry Cake (286 HP) |
| 40 | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Stab: Mithril Spear; Slash: Mithril Spear; Crush: Mithril Mallet; Block: Mithril 2H Sword | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Accurate: Yew Bow + Mithril Arrows; Powerful: Mithril 2H Crossbow + Ruby Bolts; Long-Range: Yew Bow + Mithril Arrows | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Empowered: Water Battlestaff; Focused: Mystic Water Wand | Strawberry Cake (286 HP) |
| 50 | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Stab: Ironsteel Polearm; Slash: Ironsteel Polearm; Crush: Adamant Mallet; Block: Adamant 2H Sword | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Accurate: Magic Bow + Sea Griffin Arrow; Powerful: Adamant 2H Crossbow + Bone Bolts; Long-Range: Magic Bow + Sea Griffin Arrow | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Empowered: Mystic Water Staff; Focused: Mystic Water Wand | Apple Pie (353 HP) |
| 60 | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Stab: Rune Spear; Slash: Rune 2H Sword; Crush: Rune Mallet; Block: Rune 2H Sword | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Accurate: Hard Oak Bow + Rune Arrows; Powerful: Rune 2H Crossbow + Emerald Bolts; Long-Range: Rune 2H Crossbow + Emerald Bolts | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Empowered: Skulls Staff; Focused: Water Fury Wand | Cherry Pie (417 HP) |
| 70 | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Stab: Dawnsteel Spear; Slash: Dawnsteel Spear; Crush: Dawnsteel Mallet; Block: Dawnsteel 2H Sword | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Accurate: Redwood Bow + Dawnsteel Arrows; Powerful: Dawnsteel 2H Crossbow + Dragon Bone Bolts; Long-Range: Dawnsteel 2H Crossbow + Dragon Bone Bolts | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Empowered: Water Fury Staff; Focused: Water Fury Wand | Lasagna (1143 HP) |
| 80 | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Stab: Dragon Spear; Slash: Dragon Scimitar; Crush: Dragon Mallet; Block: Dragon 2H Sword | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Accurate: Raptor Bow + Dragon Arrows; Powerful: Dragon 2H Crossbow + Diamond Bolts; Long-Range: Dragon 2H Crossbow + Diamond Bolts | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Empowered: Phantom Staff; Focused: Phantom Wand | Lasagna (1143 HP) |
| 90 | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Stab: Black Dragon Spear; Slash: Dragonrune Greatsword; Crush: Dragonrune Greatsword; Block: Dragonrune Greatsword | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Accurate: Black Dragon Bow + Spectre Arrows; Powerful: Griffin 2H Crossbow + Jadestone Bolts; Long-Range: Griffin 2H Crossbow + Jadestone Bolts | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Empowered: Spectre Staff; Focused: Spectre Wand | Orange Cake (1199 HP) |
| 99 | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Stab: Black Dragon Spear; Slash: Dragonrune Greatsword; Crush: Dragonrune Greatsword; Block: Storm Fang 2H Sword | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Accurate: Black Dragon Bow + Spectre Arrows; Powerful: Storm Lynx 2H Crossbow + Jadestone Bolts; Long-Range: Storm Lynx 2H Crossbow + Jadestone Bolts | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Empowered: Storm Elemental Staff; Focused: Spectre Wand | Whale (2010 HP) |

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
| Slayer Initiate | 0% |  |
| Apprentice Slayer | 5% | +10% Slayer XP |
| Journeyman Slayer | 10% | +8% maximum hit [khi: Đang làm Slayer task] |
| Skilled Slayer | 20% | (COMING SOON) You gain access to Superior Slayer Enemies which grant much larger Slayer rewards. |
| Veteran Slayer | 40% | All Slayer Masters gain an extra Task Blocking slot.<br>Another bonus coming soon.; +10% Slayer XP |
| Prime Slayer | 65% | Coming Soon |
| Expert Slayer | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 26 |
| Easy | 2 | 27 |
| Adept | 3 | 21 |
| Intermediate | 5 | 13 |
| Hard | 8 | 13 |
| Expert | 12 | 3 |
| **Tổng** |  | 103 |


### Danh sách task

#### Novice (26 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 10 |
| 2 | Đạt: Slayer Master Tasks Completed (Kuren) ≥ 1 |
| 3 | Đạt: Slayer Master Tasks Completed (Allevia) ≥ 1 |
| 4 | Đạt: Slayer Master Tasks Completed (Satsgar) ≥ 1 |
| 5 | Đạt: Slayer Master Tasks Completed (Fells) ≥ 1 |
| 6 | Đạt: Slayer Master Tasks Completed (Galan) ≥ 1 |
| 7 | Đạt: Slayer Master Tasks Completed (Hans) ≥ 1 |
| 8 | Đạt: Slayer Master Tasks Completed (Feriken) ≥ 1 |
| 9 | Đạt: Slayer Master Tasks Completed (Telbran) ≥ 1 |
| 10 | Đạt: Slayer Master Tasks Completed (Mariabelle) ≥ 1 |
| 11 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 1 |
| 12 | Combat Damage Enemy ×10,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Melee] |
| 13 | Combat Damage Enemy ×30,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Melee] |
| 14 | Combat Damage Enemy ×70,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Melee] |
| 15 | Combat Damage Enemy ×80,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Melee] |
| 16 | Combat Damage Enemy ×100,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Melee] |
| 17 | Combat Damage Enemy ×10,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Ranged] |
| 18 | Combat Damage Enemy ×30,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Ranged] |
| 19 | Combat Damage Enemy ×60,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Ranged] |
| 20 | Combat Damage Enemy ×100,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Ranged] |
| 21 | Combat Damage Enemy ×100,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Ranged] |
| 22 | Combat Damage Enemy ×9,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Magic] |
| 23 | Combat Damage Enemy ×30,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Magic] |
| 24 | Combat Damage Enemy ×70,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Magic] |
| 25 | Combat Damage Enemy ×100,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Magic] |
| 26 | Combat Damage Enemy ×100,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Magic] |


#### Easy (27 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 30 |
| 2 | Đạt: Slayer Master Tasks Completed (Kuren) ≥ 20 |
| 3 | Đạt: Slayer Master Tasks Completed (Allevia) ≥ 10 |
| 4 | Đạt: Slayer Master Tasks Completed (Satsgar) ≥ 10 |
| 5 | Đạt: Slayer Master Tasks Completed (Fells) ≥ 5 |
| 6 | Đạt: Slayer Master Tasks Completed (Galan) ≥ 5 |
| 7 | Đạt: Slayer Master Tasks Completed (Hans) ≥ 5 |
| 8 | Đạt: Slayer Master Tasks Completed (Feriken) ≥ 5 |
| 9 | Đạt: Slayer Master Tasks Completed (Telbran) ≥ 5 |
| 10 | Đạt: Slayer Master Tasks Completed (Mariabelle) ≥ 5 |
| 11 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 4 |
| 12 | Combat Damage Enemy ×80,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Melee] |
| 13 | Combat Damage Enemy ×200,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Melee] |
| 14 | Combat Damage Enemy ×500,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Melee] |
| 15 | Combat Damage Enemy ×600,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Melee] |
| 16 | Combat Damage Enemy ×700,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Melee] |
| 17 | Combat Damage Enemy ×70,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Ranged] |
| 18 | Combat Damage Enemy ×200,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Ranged] |
| 19 | Combat Damage Enemy ×400,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Ranged] |
| 20 | Combat Damage Enemy ×700,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Ranged] |
| 21 | Combat Damage Enemy ×800,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Ranged] |
| 22 | Combat Damage Enemy ×60,000 [Quái combat lv 1–24; Đang làm Slayer task; Dùng style Magic] |
| 23 | Combat Damage Enemy ×200,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Magic] |
| 24 | Combat Damage Enemy ×500,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Magic] |
| 25 | Combat Damage Enemy ×800,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Magic] |
| 26 | Combat Damage Enemy ×1,000,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Magic] |
| 27 | Khi: Đang trang bị Basic Slayer Gauntlet |


#### Adept (21 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 60 |
| 2 | Đạt: Slayer Master Tasks Completed (Satsgar) ≥ 30 |
| 3 | Đạt: Slayer Master Tasks Completed (Fells) ≥ 20 |
| 4 | Đạt: Slayer Master Tasks Completed (Galan) ≥ 10 |
| 5 | Đạt: Slayer Master Tasks Completed (Hans) ≥ 10 |
| 6 | Đạt: Slayer Master Tasks Completed (Feriken) ≥ 10 |
| 7 | Đạt: Slayer Master Tasks Completed (Telbran) ≥ 10 |
| 8 | Đạt: Slayer Master Tasks Completed (Mariabelle) ≥ 10 |
| 9 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 8 |
| 10 | Combat Damage Enemy ×900,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Melee] |
| 11 | Combat Damage Enemy ×2,000,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Melee] |
| 12 | Combat Damage Enemy ×2,400,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Melee] |
| 13 | Combat Damage Enemy ×3,000,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Melee] |
| 14 | Combat Damage Enemy ×800,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Ranged] |
| 15 | Combat Damage Enemy ×1,800,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Ranged] |
| 16 | Combat Damage Enemy ×3,100,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Ranged] |
| 17 | Combat Damage Enemy ×3,500,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Ranged] |
| 18 | Combat Damage Enemy ×900,000 [Quái combat lv 25–49; Đang làm Slayer task; Dùng style Magic] |
| 19 | Combat Damage Enemy ×2,000,000 [Quái combat lv 50–74; Đang làm Slayer task; Dùng style Magic] |
| 20 | Combat Damage Enemy ×3,600,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Magic] |
| 21 | Combat Damage Enemy ×4,100,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Magic] |


#### Intermediate (13 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 80 |
| 2 | Đạt: Slayer Master Tasks Completed (Hans) ≥ 20 |
| 3 | Đạt: Slayer Master Tasks Completed (Feriken) ≥ 20 |
| 4 | Đạt: Slayer Master Tasks Completed (Telbran) ≥ 20 |
| 5 | Đạt: Slayer Master Tasks Completed (Mariabelle) ≥ 20 |
| 6 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 15 |
| 7 | Combat Damage Enemy ×5,800,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Melee] |
| 8 | Combat Damage Enemy ×7,200,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Melee] |
| 9 | Combat Damage Enemy ×7,500,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Ranged] |
| 10 | Combat Damage Enemy ×8,400,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Ranged] |
| 11 | Combat Damage Enemy ×8,600,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Magic] |
| 12 | Combat Damage Enemy ×9,800,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Magic] |
| 13 | Khi: Đang trang bị Gem Dragonscale Shield |


#### Hard (13 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 92 |
| 2 | Đạt: Slayer Master Tasks Completed (Mariabelle) ≥ 50 |
| 3 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 25 |
| 4 | Combat Damage Enemy ×11,700,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Melee] |
| 5 | Combat Damage Enemy ×14,400,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Melee] |
| 6 | Combat Damage Enemy ×15,100,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Ranged] |
| 7 | Combat Damage Enemy ×16,800,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Ranged] |
| 8 | Combat Damage Enemy ×17,300,000 [Quái combat lv 75–90; Đang làm Slayer task; Dùng style Magic] |
| 9 | Combat Damage Enemy ×19,600,000 [Quái combat lv 91–99; Đang làm Slayer task; Dùng style Magic] |
| 10 | Khi: Đang trang bị Beastslayer Gloves |
| 11 | Khi: Đang trang bị Dracolith Ravager Amulet |
| 12 | Khi: Đang trang bị Dracolith Spitfire Amulet |
| 13 | Khi: Đang trang bị Dracolith Tyrant Amulet |


#### Expert (3 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Slayer 99 |
| 2 | Đạt: Slayer Master Tasks Completed (Zaos) ≥ 50 |
| 3 | Đạt: Có pet Arya |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Arya |  | Ngẫu nhiên khi nhận XP Slayer (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% Currency reward quantity from Slayer Tasks |


## Shop liên quan

### Purchase của skill (28)

| Lv | Tên | Giá | Yêu cầu khác | Nhận được |
|---|---|---|---|---|
| 15 | Slayer Loadout | 5,000 Slayer Coins |  |  |
| 20 | Basic Slayer Gauntlet | 12,067 Slayer Coins, 1× Steel Gloves, 1× Studded Leather Vambraces, 1× Basic Wizard Mitts | Slayer Master Tasks Completed (Allevia) ≥ 15 | 1× Basic Slayer Gauntlet |
| 35 | Bone Ammo Supply | 20,000 Slayer Coins | Slayer Master Tasks Completed (Galan) ≥ 15 | 500× Bone Arrow, 500× Bone Bolts |
| 40 | Slayer Challenge Contract | 400 Slayer Coins |  | 200× Slayer Challenge Contract |
| 45 | Basic Food Resupply | 15,000 Slayer Coins | Slayer Master Tasks Completed (Galan) ≥ 15 | 20× Salmon, 20× Lobster |
| 45 | Basic Rune Supply | 10,000 Slayer Coins | Slayer Master Tasks Completed (Galan) ≥ 15 | 150× Body Rune, 150× Death Rune |
| 60 | Desert Hat | 20,000 Slayer Coins, 1,500× Leather, 2,500× Reinforced String |  | 1× Desert Hat |
| 75 | Blood Essence | 50 Slayer Coins |  | 1× Blood Essence |
| 75 | Extended Toolbelt | 750,000 Gold Pieces, 1,000,000 Slayer Coins, 500× Red Dragonhide Leather, 500× Dawnsteel Bar | Slayer Master Tasks Completed (Hans) ≥ 5 | Unlocks a Combat Toolbelt Slot. |
|  | Slime Forest - Area Effect Removal | 10,000 Slayer Coins, 8× Rainbow Slime |  | Disables the area effect for Slime Forest |
|  | Stinging Nest - Area Effect Removal | 60,000 Slayer Coins, 25× Royal Honey |  | Disables the area effect for Stinging Nest |
|  | Toxic Bog - Area Effect Removal | 95,000 Slayer Coins, 80× Plaguewing Heart |  | Disables the area effect for Toxic Bog |
|  | Dragon's Pass - Area Effect Removal | 850,000 Slayer Coins, 350× Small Red Dragonscale |  | Disables the area effect for Dragon's Pass |
|  | Blackstone Basin - Area Effect Removal | 600,000 Slayer Coins, 125× Blackstone Golem Core |  | Disables the area effect for Blackstone Basin |
|  | Desert Plains - Area Effect Removal | 700,000 Slayer Coins, 12,500× Sand Crystal |  | Disables the area effect for Desert Plains |
|  | Sea of Sand - Area Effect Removal | 900,000 Slayer Coins, 2× Wurm Lure |  | Disables the area effect for Sea of Sand |
|  | Gemstone Pinnacles - Area Effect Removal | 1,000,000 Slayer Coins, 3× Emerald Gemscale |  | Disables the area effect for Gemstone Pinnacles |
|  | Bloodlands - Area Effect Removal | 1,100,000 Slayer Coins, 5× Blood Spikes Staff |  | Disables the area effect for Bloodlands |
|  | Storm Valley - Area Effect Removal | 1,200,000 Slayer Coins, 3× Storm Dragonhide Vambraces |  | Disables the area effect for Storm Valley |
|  | Kelsarin Wastes - Area Effect Removal | 1,400,000 Slayer Coins, 4× Kelsarin Staff |  | Disables the area effect for Kelsarin Wastes |
|  | Drowned Abyss - Area Effect Removal | 1,600,000 Slayer Coins, 2× Drowned Orb |  | Disables the area effect for Drowned Abyss |
|  | Dragon Bone Ammo Supply | 80,000 Slayer Coins | Combat Dungeon Completed Black Dragon's Lair ≥ 5; Slayer Master Tasks Completed (Telbran) ≥ 15 | 500× Dragon Bone Arrow, 500× Dragon Bone Bolts |
|  | Copper Slayer Permit | 25,000 Gold Pieces, 10,000 Slayer Coins | Combat Dungeon Completed Harvest Farm ≥ 10; Slayer Master Tasks Completed (Satsgar) ≥ 5 | +3% Currency reward quantity from Slayer Tasks; -5% cost to reroll Slayer Tasks |
|  | Silver Slayer Permit | 500,000 Gold Pieces, 150,000 Slayer Coins | Combat Dungeon Completed Murkwood Lair ≥ 15; Slayer Master Tasks Completed (Hans) ≥ 5; Mua shop "Copper Slayer Permit" | +4% Currency reward quantity from Slayer Tasks; -5% cost to reroll Slayer Tasks; -10% cost to block Slayer Tasks |
|  | Gold Slayer Permit | 3,000,000 Gold Pieces, 1,000,000 Slayer Coins | Combat Dungeon Completed Black Dragon's Lair ≥ 25; Slayer Master Tasks Completed (Telbran) ≥ 5; Mua shop "Silver Slayer Permit" | +4% Currency reward quantity from Slayer Tasks; -5% cost to reroll Slayer Tasks; +3% maximum hit [khi: Đang làm Slayer task] |
|  | Combat Toolbelt | 10,000 Gold Pieces, 10,000 Slayer Coins, 250× Leather | Combat Dungeon Completed Hobgolbin Camp ≥ 10 | Unlocks a Combat Toolbelt Slot. |
|  | Moonscarred Crater - Area Effect Removal | 850,000 Slayer Coins, 18,000× Resonating Scarstone |  | Disables the area effect for Moonscarred Crater |
|  | Windy Plains - Area Effect Removal | 950,000 Slayer Coins, 120× Wind Ripper Scale |  | Disables the area effect for Windy Plains |



## Astrology liên quan

5 node Astrology có bonus cho Slayer (xem [astrology](astrology.md)).

| Constellation | Node | Loại | Bonus | Yêu cầu mở |
|---|---|---|---|---|
| Tellus | C1 | Minor | +4% Slayer Coins quantity from Slayer Tasks |  |
| Tellus | C2 | Minor | +4% Slayer Coins quantity from Slayer Tasks | Slayer 20 |
| Tellus | C3 | Minor | +4% Slayer Coins quantity from Slayer Tasks | Slayer 50 |
| Tellus | C4 | Minor | +4% Slayer Coins quantity from Slayer Tasks | Slayer 80 |
| Tellus | Major 1 | Major | -20% cost to reroll Slayer Tasks; -20% cost to extend Slayer Tasks |  |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Slayer (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Tellus |
| 10 | **Slayer Master**: Allevia |
| 15 | **Khu vực combat**: Stinging Nest<br>**Shop**: Slayer Loadout<br>**Trang bị**: Rabbit Foot Necklace |
| 20 | **Astrology node**: Tellus C2<br>**Shop**: Basic Slayer Gauntlet<br>**Slayer Master**: Satsgar<br>**Trang bị**: Basic Slayer Gauntlet |
| 25 | **Khu vực combat**: Toxic Bog<br>**Trang bị**: Snakeskin Cape |
| 30 | **Slayer Master**: Fells<br>**Trang bị**: Green Toadskin Shield |
| 35 | **Shop**: Bone Ammo Supply<br>**Trang bị**: Bone Arrow, Bone Bolts, Elk Antler Helmet, Snake Fang Ring |
| 40 | **Khu vực combat**: Dragon's Pass<br>**Shop**: Slayer Challenge Contract<br>**Slayer Master**: Galan<br>**Trang bị**: Toadskin Amulet |
| 45 | **Shop**: Basic Food Resupply, Basic Rune Supply<br>**Trang bị**: Black Fang Arrow, Black Fang Bolts, Black Fang Claws, Black Fang Dagger, Black Fang Mallet, Ceedyr Cape, Green Dragonscale Shield, Harpy 2H Crossbow, Harpy Bow, Harpy Crossbow, Skulls Staff, Skulls Wand |
| 50 | **Astrology node**: Tellus C3<br>**Khu vực combat**: Blackstone Basin<br>**Slayer Master**: Hans<br>**Trang bị**: Dragonbone Offhand Glaive, Wolf Fang Amulet |
| 55 | **Trang bị**: Beastslayer Body I, Beastslayer Bottoms I, Beastslayer Helmet I, Black Fang Ring, Blue Dragonscale Shield, Dragon Bone Arrow, Dragon Bone Bolts, Green Dragonhide Body, Green Dragonhide Chaps, Green Dragonhide Cowl, Striped Cape, Striped Fur Boots |
| 60 | **Khu vực combat**: Desert Plains<br>**Shop**: Desert Hat<br>**Slayer Master**: Feriken<br>**Trang bị**: Wildebeast Ring |
| 62 | **Trang bị**: Raptor 2H Crossbow, Raptor Bow, Raptor Crossbow, Wildebeast Claws, Wildebeast Dagger, Wildebeast Mallet |
| 65 | **Khu vực combat**: Sea of Sand<br>**Trang bị**: Beastslayer Body II, Beastslayer Bottoms II, Beastslayer Helmet II, Blue Dragonhide Body, Blue Dragonhide Chaps, Blue Dragonhide Cowl, Caribou Antler Helmet, Phantom Amulet, Phantom Shield, Phantom Staff, Phantom Wand, Red Dragonscale Shield |
| 70 | **Trang bị**: Blood Hawk Amulet |
| 73 | **Trang bị**: Griffin 2H Crossbow, Griffin Bow, Griffin Crossbow, Scabjaw Beast Dagger, Scabjaw Beast Mallet, Spectre Staff, Spectre Wand |
| 75 | **Khu vực combat**: Windy Plains<br>**Shop**: Blood Essence, Extended Toolbelt<br>**Slayer Master**: Telbran<br>**Trang bị**: Beastslayer Body III, Beastslayer Bottoms III, Beastslayer Helmet III, Black Dragonscale Shield, Griffin Claws, Griffin Cloak, Griffin Vambraces, Red Dragonhide Body, Red Dragonhide Chaps, Red Dragonhide Cowl, Scabjaw Beast Amulet, Scabjaw Beast Gauntlets, Spectre Arrows, Spectre Bolts, Spectre Mitts, Wind Ripper Bow |
| 76 | **Trang bị**: Cloak of Shadows |
| 78 | **Trang bị**: Gem Dragonscale Shield |
| 80 | **Astrology node**: Tellus C4<br>**Khu vực combat**: Moonscarred Crater<br>**Trang bị**: Spectre Amulet |
| 82 | **Trang bị**: Beastslayer Gloves |
| 85 | **Khu vực combat**: Gemstone Pinnacles<br>**Trang bị**: Beastslayer Body IV, Beastslayer Bottoms IV, Beastslayer Helmet IV, Black Dragon Bow, Black Dragon Spear, Black Dragon Staff, Black Dragonhide Body, Black Dragonhide Chaps, Black Dragonhide Cowl, Cul Belra Ring, Fin Belra Ring, Gar Belra Ring |
| 90 | **Khu vực combat**: Bloodlands<br>**Slayer Master**: Mariabelle |
| 92 | **Khu vực combat**: Storm Valley<br>**Trang bị**: Beastslayer Body V, Beastslayer Bottoms V, Beastslayer Helmet V, Storm Dragonhide Body, Storm Dragonhide Chaps, Storm Dragonhide Cowl, Storm Elemental Staff, Storm Fang 2H Sword, Storm Lynx 2H Crossbow |
| 94 | **Khu vực combat**: Kelsarin Wastes |
| 95 | **Khu vực combat**: Drowned Abyss<br>**Slayer Master**: Zaos<br>**Trang bị**: Dracolith Ravager Amulet, Dracolith Spitfire Amulet, Dracolith Tyrant Amulet |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Train through eligible assignments

Choose an accessible Slayer master and check assignment conditions and area access. Build equipment and food around the assigned target, then retain loot used for future upgrades. General combat damage XP is not a Slayer task completion rate. Compare the full assignment, travel and supply cycle when deciding between tasks.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Slayer Rank 2: +10% XP gained. Slayer Rank 5: +10% XP gained. C1: +4% Reward Currency for SlayerCoins. C2: +4% Reward Currency for SlayerCoins. C3: +4% Reward Currency for SlayerCoins. C4: +4% Reward Currency for SlayerCoins. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
