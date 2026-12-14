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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Bảng không xếp hạng: bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, stance).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`.

### Nguồn XP

Data không có công thức Slayer XP (master chỉ có độ dài task và Slayer Coins): chưa tính XP/s. Bảng dưới là tốc độ làm task: quái thuộc khu được master giao, master mở ở Slayer ≤ mốc. Giờ/task = độ dài task gốc / Giết/giờ (chưa tính đi lại, reroll). Khi có số đo, đặt `slayer_xp_per_hp` trong `scripts/combat_rates.py`.

### Mốc 1

80 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Stone Sword | 239 | 193.6 – 279.2 | 0.06 | 53% / 51% | 2,606 | 224.5 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Stone Sword | 246.3 | 199.1 – 289.2 | 0.06 | 52% / 61% | 3,477 | 299.5 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Stone Sword | 161.2 | 132.7 – 184.5 | 0.09 | 35% / 82% | 5,720 | 492.8 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Stone Sword | 96 | 78.2 – 109.9 | 0.16 | 31% / 65% | 7,544 | 649.9 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Stone Sword | 127 | 103.9 – 144.9 | 0.12 | 41% / 73% | 6,182 | 532.6 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Stone Sword | 61.9 | 50.2 – 71.2 | 0.24 | 23% / 71% | 7,888 | 679.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Stone Sword | 33 | 26.9 – 37.9 | 0.46 | 16% / 88% | 14,794 | 1,274.4 |  | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Stab | Stone Sword | 22.3 | 18.2 – 25.8 | 0.67 | 14% / 77% | 11,864 | 1,022 |  | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Stone Sword | 22.9 | 18.7 – 26.4 | 0.66 | 18% / 81% | 20,206 | 1,740.7 |  | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Stone Sword | 3.2 | 2.6 – 3.7 | 4.67 | 5% / 92% | 41,859 | 3,606.1 |  | 249.55 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Slash | Stone Sword | 247 | 199.6 – 290.1 | 0.06 | 55% / 51% | 2,578 | 222.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Stone Sword | 273.3 | 217.2 – 323.1 | 0.06 | 6% / 61% | 3,350 | 288.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Stone Sword | 178.7 | 147.7 – 204.2 | 0.08 | 4% / 82% | 5,598 | 482.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Stone Sword | 99.5 | 80.9 – 114 | 0.15 | 33% / 65% | 7,514 | 647.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Stone Sword | 142.6 | 117.2 – 163.2 | 0.1 | 47% / 73% | 6,069 | 522.8 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Stone Sword | 92.7 | 75.6 – 106.1 | 0.16 | 36% / 71% | 7,624 | 656.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Stone Sword | 33.7 | 27.5 – 38.8 | 0.45 | 16% / 88% | 14,782 | 1,273.4 |  | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Slash | Stone Sword | 36.5 | 29.7 – 42 | 0.41 | 24% / 77% | 11,689 | 1,007 |  | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Stone Sword | 17.2 | 14.1 – 19.9 | 0.87 | 13% / 81% | 20,326 | 1,751 |  | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Stone Sword | 3.8 | 3.1 – 4.4 | 3.96 | 6% / 92% | 41,835 | 3,604 |  | 249.4 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Crush | Stone Mallet | 262.8 | 210.9 – 308.4 | 0.06 | 66% / 51% | 2,523 | 217.3 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Stone Mallet | 261.6 | 210.2 – 306.9 | 0.06 | 62% / 61% | 3,405 | 293.3 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Stone Mallet | 194.1 | 159.8 – 223.3 | 0.08 | 46% / 82% | 5,490 | 473 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Stone Mallet | 138.6 | 113.7 – 158.6 | 0.11 | 5% / 65% | 7,181 | 618.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Stone Mallet | 154 | 126.5 – 176.4 | 0.1 | 52% / 73% | 5,986 | 515.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Stone Mallet | 80.8 | 65.9 – 92.7 | 0.19 | 33% / 71% | 7,726 | 665.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Stone Mallet | 53.8 | 43.9 – 62 | 0.28 | 28% / 88% | 14,468 | 1,246.4 |  | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Crush | Stone Mallet | 31.7 | 25.8 – 36.5 | 0.47 | 21% / 77% | 11,748 | 1,012.1 |  | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Stone Mallet | 18.8 | 15.4 – 21.7 | 0.8 | 15% / 81% | 20,292 | 1,748.1 |  | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Stone Mallet | 4.3 | 3.5 – 5 | 3.5 | 7% / 92% | 41,814 | 3,602.2 |  | 249.27 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Block | Stone Sword | 274.7 | 218.6 – 324.8 | 0.06 | 64% / 4% | 1,920 | 165.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Stone Sword | 273.9 | 217.8 – 323.9 | 0.06 | 6% / 51% | 2,792 | 240.5 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Stone Sword | 174.7 | 144.4 – 199.7 | 0.09 | 39% / 78% | 5,363 | 462 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Stone Sword | 137.2 | 112.6 – 157.1 | 0.11 | 47% / 56% | 6,211 | 535 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Stone Sword | 141.9 | 116.6 – 162.4 | 0.11 | 46% / 66% | 5,528 | 476.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Stone Sword | 63.6 | 51.6 – 73.1 | 0.24 | 24% / 64% | 7,104 | 612 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Stone Sword | 35.6 | 29 – 41 | 0.42 | 17% / 87% | 14,442 | 1,244.1 |  | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Block | Stone Sword | 22.6 | 18.5 – 26.1 | 0.66 | 15% / 72% | 11,070 | 953.7 |  | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Stone Sword | 17.6 | 14.4 – 20.4 | 0.85 | 14% / 77% | 19,269 | 1,660 |  | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Block | Stone Sword | 3.5 | 2.8 – 4 | 4.34 | 6% / 91% | 41,490 | 3,574.3 |  | 247.35 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Accurate | Normal Bow | 210.4 | 172.5 – 243.6 | 0.07 | 62% / 55% | 2,920 | 251.5 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Normal Bow | 204.2 | 167.2 – 235.8 | 0.07 | 54% / 63% | 3,810 | 328.2 | 950 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Normal Bow | 226.6 | 185.3 – 262.9 | 0.07 | 56% / 6% | 3,860 | 332.5 | 923 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Normal Bow | 91.6 | 74.8 – 104.9 | 0.16 | 41% / 68% | 7,900 | 680.5 | 1,088 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Normal Bow | 97.6 | 79.4 – 111.6 | 0.15 | 39% / 74% | 6,521 | 561.8 | 1,081 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Normal Bow | 70.5 | 57.3 – 81 | 0.21 | 39% / 72% | 7,886 | 679.4 | 1,114 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Normal Bow | 58 | 47.2 – 66.8 | 0.26 | 3% / 78% | 12,674 | 1,091.8 | 1,129 Stone Arrows | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Normal Bow | 27.7 | 22.6 – 31.9 | 0.54 | 26% / 78% | 11,872 | 1,022.7 | 1,166 Stone Arrows | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Normal Bow | 11.6 | 9.4 – 13.4 | 1.3 | 13% / 82% | 20,768 | 1,789.1 | 1,186 Stone Arrows | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Normal Bow | 7.6 | 6.2 – 8.8 | 1.98 | 13% / 88% | 39,631 | 3,414.1 | 1,191 Stone Arrows | 236.26 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Long-Range | Normal Bow | 201.1 | 165 – 232 | 0.07 | 58% / 44% | 2,335 | 201.2 | 954 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Normal Bow | 194.8 | 160.4 – 224.1 | 0.08 | 51% / 54% | 3,280 | 282.6 | 962 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Normal Bow | 229.2 | 187.1 – 266.2 | 0.07 | 57% / 5% | 3,182 | 274.1 | 920 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Normal Bow | 79.8 | 65.1 – 91.6 | 0.19 | 35% / 6% | 7,052 | 607.5 | 1,102 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Normal Bow | 94.2 | 76.8 – 107.7 | 0.16 | 37% / 68% | 6,007 | 517.5 | 1,085 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Normal Bow | 62.7 | 50.8 – 72 | 0.24 | 34% / 65% | 7,205 | 620.7 | 1,123 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Normal Bow | 53.9 | 43.9 – 62 | 0.28 | 28% / 73% | 11,906 | 1,025.7 | 1,134 Stone Arrows | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Normal Bow | 23.6 | 19.3 – 27.3 | 0.64 | 22% / 73% | 11,155 | 961 | 1,171 Stone Arrows | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Normal Bow | 10.6 | 8.6 – 12.3 | 1.41 | 12% / 78% | 19,831 | 1,708.4 | 1,187 Stone Arrows | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Normal Bow | 7.5 | 6.1 – 8.7 | 2 | 13% / 85% | 38,665 | 3,330.9 | 1,191 Stone Arrows | 230.5 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Empowered | Water Wand + Air Strike | 263.5 | 211.4 – 309.4 | 0.06 | 56% / 57% | 2,832 | 243.9 | 1,950 Air Rune, 975 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Water Wand + Air Strike | 157.5 | 129.5 – 180.5 | 0.1 | 35% / 66% | 4,237 | 365 | 2,238 Air Rune, 1,119 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Water Wand + Air Strike | 180.4 | 149 – 206.4 | 0.08 | 35% / 58% | 3,972 | 342.2 | 2,176 Air Rune, 1,088 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Water Wand + Air Strike | 108.6 | 88.5 – 124.3 | 0.14 | 34% / 69% | 7,926 | 682.9 | 2,371 Air Rune, 1,186 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Water Wand + Air Strike | 58.3 | 47.4 – 67.2 | 0.26 | 21% / 76% | 6,968 | 600.3 | 2,508 Air Rune, 1,254 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Water Wand + Air Strike | 90.1 | 73.7 – 103.3 | 0.17 | 34% / 73% | 7,856 | 676.8 | 2,422 Air Rune, 1,211 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Water Wand + Air Strike | 35 | 28.5 – 40.3 | 0.43 | 16% / 77% | 12,842 | 1,106.3 | 2,572 Air Rune, 1,286 Mind Rune | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Water Wand + Air Strike | 37 | 30.1 – 42.6 | 0.41 | 23% / 79% | 11,902 | 1,025.3 | 2,566 Air Rune, 1,283 Mind Rune | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Water Wand + Air Strike | 17.8 | 14.5 – 20.6 | 0.84 | 13% / 83% | 20,819 | 1,793.5 | 2,618 Air Rune, 1,309 Mind Rune | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Water Wand + Air Strike | 2.9 | 2.4 – 3.4 | 5.16 | 5% / 87% | 39,651 | 3,415.8 | 2,659 Air Rune, 1,329 Mind Rune | 236.38 | Corrupted Farmlands |
| Golbin | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 281 | 224.6 – 331.9 | 0.05 | 62% / 46% | 2,225 | 191.7 | 1,903 Air Rune, 951 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 169.3 | 139.7 – 193.5 | 0.09 | 38% / 58% | 3,641 | 313.6 | 2,206 Air Rune, 1,103 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Wand + Air Strike | 179 | 147.9 – 204.6 | 0.08 | 35% / 47% | 3,233 | 278.5 | 2,180 Air Rune, 1,090 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Wand + Air Strike | 132 | 108.2 – 150.6 | 0.11 | 43% / 62% | 6,869 | 591.7 | 2,308 Air Rune, 1,154 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Wand + Air Strike | 64.1 | 52 – 73.7 | 0.23 | 23% / 7% | 6,415 | 552.6 | 2,492 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Wand + Air Strike | 76 | 61.9 – 87.3 | 0.2 | 28% / 67% | 7,286 | 627.6 | 2,460 Air Rune, 1,230 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Wand + Air Strike | 33.8 | 27.6 – 38.9 | 0.44 | 15% / 72% | 11,971 | 1,031.2 | 2,575 Air Rune, 1,287 Mind Rune | 0 | Corrupted Farmlands |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Wand + Air Strike | 28.4 | 23.2 – 32.8 | 0.53 | 18% / 74% | 11,290 | 972.6 | 2,589 Air Rune, 1,295 Mind Rune | 0 | Golbin Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Wand + Air Strike | 25.9 | 21.1 – 29.8 | 0.58 | 2% / 79% | 19,756 | 1,702 | 2,596 Air Rune, 1,298 Mind Rune | 0 | Corrupted Farmlands |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Wand + Air Strike | 2.8 | 2.2 – 3.2 | 5.42 | 5% / 85% | 38,631 | 3,328 | 2,659 Air Rune, 1,330 Mind Rune | 230.3 | Corrupted Farmlands |

### Mốc 10

120 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Copper Dagger | 380.1 | 293 – 472.8 | 0.04 | 75% / 18% | 745 | 18.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Copper Dagger | 399.9 | 305.1 – 501.4 | 0.04 | 75% / 22% | 1,008 | 24.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Copper Dagger | 326.7 | 254.8 – 394 | 0.05 | 64% / 81% | 4,504 | 109.8 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Copper Dagger | 234.9 | 190.9 – 273.7 | 0.06 | 61% / 27% | 2,596 | 63.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Copper Dagger | 263.9 | 211.6 – 310 | 0.06 | 69% / 34% | 2,399 | 58.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Copper Dagger | 167 | 137.7 – 190.9 | 0.09 | 49% / 32% | 3,144 | 76.7 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Copper Dagger | 98.7 | 80.2 – 113 | 0.15 | 34% / 88% | 13,685 | 333.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Copper Dagger | 92.3 | 75.3 – 105.6 | 0.27 | 25% / 51% | 11,354 | 276.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Copper Dagger | 84.7 | 69.2 – 97 | 0.18 | 31% / 43% | 6,221 | 151.7 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Copper Dagger | 123.9 | 101.3 – 141.5 | 0.2 | 39% / 68% | 16,921 | 412.6 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Copper Dagger | 92.2 | 75.2 – 105.5 | 0.16 | 38% / 55% | 12,706 | 309.8 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Copper Dagger | 39 | 31.8 – 44.8 | 0.64 | 15% / 91% | 27,901 | 680.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Copper Dagger | 16.5 | 13.5 – 19.1 | 0.91 | 12% / 92% | 41,190 | 1,004.3 |  | 158.67 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Copper Dagger | 49 | 40.1 – 56.6 | 0.51 | 24% / 8% | 54,431 | 1,327.1 |  | 278.6 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Copper Dagger | 8.7 | 7 – 10 | 2.89 | 7% / 93% | 79,075 | 1,928 |  | 448.06 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Slash | Copper 2H Sword | 358.6 | 277.2 – 440.6 | 0.04 | 79% / 2% | 871 | 21.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Copper 2H Sword | 370.4 | 286.7 – 458.1 | 0.04 | 81% / 25% | 1,201 | 29.3 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Copper 2H Sword | 326.2 | 254.5 – 393.4 | 0.05 | 72% / 7% | 3,929 | 95.8 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Copper 2H Sword | 242.7 | 196.7 – 284.3 | 0.06 | 67% / 3% | 2,899 | 70.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Copper 2H Sword | 276.5 | 220.3 – 326.9 | 0.05 | 75% / 38% | 2,687 | 65.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Copper 2H Sword | 210.4 | 172.6 – 243.7 | 0.07 | 7% / 36% | 3,334 | 81.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Copper 2H Sword | 114.8 | 93.7 – 131.3 | 0.13 | 41% / 83% | 12,664 | 308.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Copper 2H Sword | 144.7 | 118.9 – 165.6 | 0.17 | 44% / 56% | 11,725 | 285.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Copper 2H Sword | 146.1 | 120.1 – 167.1 | 0.1 | 57% / 49% | 6,485 | 158.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Copper 2H Sword | 155 | 127.3 – 177.7 | 0.16 | 53% / 71% | 17,107 | 417.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Copper 2H Sword | 79.8 | 65.1 – 91.6 | 0.19 | 34% / 59% | 13,945 | 340 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Copper 2H Sword | 46.1 | 37.6 – 53.2 | 0.54 | 18% / 88% | 26,871 | 655.1 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Copper 2H Sword | 23.1 | 18.8 – 26.6 | 0.65 | 16% / 9% | 39,956 | 974.2 |  | 153.92 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Copper 2H Sword | 58.4 | 47.5 – 67.2 | 0.43 | 29% / 81% | 55,040 | 1,342 |  | 281.71 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Copper 2H Sword | 10.2 | 8.3 – 11.8 | 2.45 | 8% / 92% | 77,818 | 1,897.3 |  | 440.93 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Crush | Copper Mallet | 351.4 | 271.3 – 429.9 | 0.04 | 82% / 2% | 881 | 21.5 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Copper Mallet | 362.6 | 280.4 – 446.6 | 0.04 | 81% / 25% | 1,216 | 29.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Copper Mallet | 326.2 | 254.5 – 393.4 | 0.05 | 74% / 7% | 3,929 | 95.8 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Copper Mallet | 260.1 | 208.8 – 305.2 | 0.06 | 75% / 3% | 2,831 | 69 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Copper Mallet | 282 | 225.5 – 333.1 | 0.05 | 77% / 38% | 2,666 | 65 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Copper Mallet | 199.8 | 164 – 230.3 | 0.07 | 65% / 36% | 3,380 | 82.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Copper Mallet | 157.9 | 129.8 – 180.9 | 0.1 | 61% / 83% | 12,034 | 293.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Copper Mallet | 176.5 | 145.9 – 201.7 | 0.14 | 59% / 56% | 11,278 | 275 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Copper Mallet | 121.4 | 99.1 – 138.7 | 0.12 | 48% / 49% | 6,677 | 162.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Copper Mallet | 153.3 | 125.9 – 175.6 | 0.16 | 53% / 71% | 17,142 | 418 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Copper Mallet | 81.9 | 66.8 – 93.9 | 0.18 | 35% / 59% | 13,913 | 339.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Copper Mallet | 80 | 65.3 – 91.8 | 0.31 | 33% / 88% | 25,898 | 631.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Copper Mallet | 23.5 | 19.2 – 27.2 | 0.64 | 17% / 9% | 39,935 | 973.7 |  | 153.84 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Copper Mallet | 65.8 | 53.4 – 75.5 | 0.38 | 32% / 81% | 54,600 | 1,331.2 |  | 279.46 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Copper Mallet | 19.8 | 16.2 – 22.9 | 1.26 | 15% / 92% | 77,045 | 1,878.5 |  | 436.55 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Block | Copper 2H Sword | 370.4 | 286.7 – 458.1 | 0.04 | 83% / 18% | 738 | 18 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Copper 2H Sword | 372.9 | 288.3 – 461.9 | 0.04 | 82% / 22% | 1,033 | 25.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Copper 2H Sword | 328.5 | 255.9 – 396.6 | 0.05 | 73% / 67% | 3,703 | 90.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Copper 2H Sword | 267.6 | 213.8 – 315.1 | 0.06 | 77% / 26% | 2,419 | 59 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Copper 2H Sword | 279.2 | 222.9 – 329.9 | 0.05 | 77% / 33% | 2,312 | 56.4 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Copper 2H Sword | 185.3 | 152.6 – 212.3 | 0.08 | 6% / 31% | 2,973 | 72.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Copper 2H Sword | 127.5 | 104.3 – 145.5 | 0.12 | 46% / 81% | 12,200 | 297.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Copper 2H Sword | 138.3 | 113.5 – 158.3 | 0.18 | 42% / 5% | 10,529 | 256.7 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Copper 2H Sword | 104.3 | 85 – 119.5 | 0.14 | 39% / 42% | 5,885 | 143.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Copper 2H Sword | 154 | 126.5 – 176.4 | 0.16 | 53% / 67% | 16,226 | 395.6 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Copper 2H Sword | 86.4 | 70.6 – 99 | 0.17 | 37% / 54% | 12,538 | 305.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Copper 2H Sword | 51.6 | 42.2 – 59.5 | 0.48 | 21% / 87% | 26,413 | 644 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Copper 2H Sword | 22.4 | 18.3 – 25.9 | 0.67 | 16% / 89% | 39,632 | 966.3 |  | 152.67 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Copper 2H Sword | 57.1 | 46.5 – 65.8 | 0.44 | 28% / 79% | 53,683 | 1,308.9 |  | 274.77 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Block | Copper 2H Sword | 11.5 | 9.3 – 13.3 | 2.18 | 9% / 91% | 77,299 | 1,884.7 |  | 437.99 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Accurate | Oak Bow | 321 | 251.4 – 385.9 | 0.05 | 79% / 3% | 1,352 | 33 | 807 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Oak Bow | 331.4 | 257.6 – 400.9 | 0.04 | 76% / 37% | 1,889 | 46.1 | 795 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Oak Bow | 351.6 | 271.5 – 430.2 | 0.04 | 77% / 34% | 1,827 | 44.5 | 770 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Oak Bow | 196.7 | 161.8 – 226.4 | 0.08 | 69% / 44% | 4,508 | 109.9 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Oak Bow | 214.2 | 175.5 – 248.3 | 0.07 | 68% / 56% | 4,262 | 103.9 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Oak Bow | 168.9 | 139.3 – 193 | 0.09 | 68% / 52% | 5,048 | 123.1 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Oak Bow | 155.9 | 128.1 – 178.6 | 0.1 | 6% / 63% | 9,127 | 222.5 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Oak Bow | 86.5 | 70.7 – 99.1 | 0.29 | 32% / 68% | 15,279 | 372.5 | 1,094 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Oak Bow | 106.4 | 86.8 – 121.8 | 0.14 | 54% / 63% | 8,788 | 214.3 | 1,070 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Oak Bow | 81.3 | 66.4 – 93.4 | 0.31 | 32% / 79% | 20,726 | 505.3 | 1,100 Copper Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Oak Bow | 50.8 | 41.5 – 58.6 | 0.29 | 28% / 71% | 17,174 | 418.7 | 1,138 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Oak Bow | 80.3 | 65.5 – 92.1 | 0.31 | 35% / 78% | 22,738 | 554.4 | 1,102 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Oak Bow | 38.7 | 31.5 – 44.5 | 0.39 | 28% / 81% | 35,550 | 866.8 | 1,153 Copper Arrows | 136.94 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Oak Bow | 29.1 | 23.7 – 33.5 | 0.86 | 18% / 86% | 59,805 | 1,458.1 | 1,164 Copper Arrows | 306.1 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Oak Bow | 21.2 | 17.3 – 24.5 | 1.18 | 17% / 86% | 72,459 | 1,766.7 | 1,174 Copper Arrows | 410.57 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Long-Range | Oak Bow | 317.4 | 249.2 – 380.9 | 0.05 | 78% / 26% | 1,174 | 28.6 | 812 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Oak Bow | 328.3 | 255.8 – 396.3 | 0.05 | 74% / 32% | 1,639 | 40 | 798 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Oak Bow | 353.6 | 273.1 – 433.2 | 0.04 | 77% / 29% | 1,573 | 38.4 | 767 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Oak Bow | 188.3 | 154.8 – 216 | 0.08 | 66% / 38% | 3,935 | 95.9 | 970 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Oak Bow | 212.7 | 174.2 – 246.5 | 0.07 | 67% / 5% | 3,804 | 92.8 | 940 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Oak Bow | 162.4 | 133.7 – 185.8 | 0.09 | 65% / 45% | 4,433 | 108.1 | 1,001 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Oak Bow | 151 | 123.8 – 172.7 | 0.1 | 58% / 58% | 8,443 | 205.8 | 1,015 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Oak Bow | 84 | 68.6 – 96.2 | 0.3 | 31% / 64% | 14,386 | 350.8 | 1,097 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Oak Bow | 95.1 | 77.5 – 108.8 | 0.16 | 48% / 58% | 8,192 | 199.7 | 1,084 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Oak Bow | 77.5 | 63.2 – 88.9 | 0.32 | 3% / 76% | 20,161 | 491.6 | 1,105 Copper Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Oak Bow | 47.5 | 38.8 – 54.7 | 0.32 | 26% / 67% | 16,314 | 397.8 | 1,142 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Oak Bow | 73.5 | 59.8 – 84.4 | 0.34 | 32% / 75% | 22,114 | 539.2 | 1,110 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Oak Bow | 38.8 | 31.6 – 44.6 | 0.39 | 29% / 79% | 34,606 | 843.8 | 1,152 Copper Arrows | 133.31 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Oak Bow | 33.6 | 27.4 – 38.7 | 0.74 | 21% / 84% | 58,530 | 1,427 | 1,159 Copper Arrows | 299.58 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Oak Bow | 18.5 | 15.1 – 21.4 | 1.35 | 15% / 85% | 71,540 | 1,744.3 | 1,177 Copper Arrows | 405.37 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Empowered | Water Wand + Air Strike | 318.1 | 249.7 – 381.9 | 0.05 | 75% / 32% | 1,442 | 35.1 | 1,802 Air Rune, 901 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Water Wand + Air Strike | 245.5 | 198.6 – 288.1 | 0.06 | 61% / 42% | 2,373 | 57.9 | 1,999 Air Rune, 1,000 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Water Wand + Air Strike | 284.3 | 227.7 – 336.2 | 0.05 | 61% / 32% | 1,922 | 46.9 | 1,894 Air Rune, 947 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Water Wand + Air Strike | 177.1 | 146.4 – 202.3 | 0.09 | 6% / 47% | 4,905 | 119.6 | 2,185 Air Rune, 1,093 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Water Wand + Air Strike | 109.4 | 89.2 – 125.2 | 0.14 | 39% / 59% | 5,128 | 125 | 2,369 Air Rune, 1,185 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Water Wand + Air Strike | 151.5 | 124.3 – 173.3 | 0.1 | 6% / 54% | 5,405 | 131.8 | 2,255 Air Rune, 1,128 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Water Wand + Air Strike | 66.2 | 53.8 – 76.1 | 0.23 | 3% / 61% | 9,847 | 240.1 | 2,487 Air Rune, 1,243 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Water Wand + Air Strike | 93.9 | 76.6 – 107.4 | 0.27 | 4% / 69% | 15,406 | 375.6 | 2,411 Air Rune, 1,206 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Water Wand + Air Strike | 71.6 | 58.2 – 82.2 | 0.21 | 44% / 65% | 9,406 | 229.3 | 2,472 Air Rune, 1,236 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Water Wand + Water Strike | 19.9 | 16.2 – 23 | 1.26 | 12% / 8% | 22,515 | 549 | 2,613 Water Rune, 1,306 Mind Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Water Wand + Air Strike | 34.9 | 28.5 – 40.2 | 0.43 | 26% / 72% | 17,810 | 434.2 | 2,572 Air Rune, 1,286 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Water Wand + Earth Strike | 21.6 | 17.6 – 24.9 | 1.16 | 14% / 77% | 23,940 | 583.7 | 2,608 Earth Rune, 1,304 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Water Wand + Water Strike | 7.5 | 6.1 – 8.7 | 2 | 1% / 8% | 36,403 | 887.6 | 2,646 Water Rune, 1,323 Mind Rune | 140.23 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Water Wand + Air Strike | 4.9 | 4 – 5.7 | 5.07 | 7% / 86% | 61,794 | 1,506.6 | 2,653 Air Rune, 1,327 Mind Rune | 316.28 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Water Wand + Earth Strike | 3.6 | 2.9 – 4.1 | 6.98 | 6% / 86% | 73,408 | 1,789.8 | 2,657 Earth Rune, 1,328 Mind Rune | 415.94 | Slime Forest |
| Golbin | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 326 | 254.4 – 393.1 | 0.05 | 77% / 27% | 1,230 | 30 | 1,780 Air Rune, 890 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 253.7 | 204.2 – 298.1 | 0.06 | 64% / 36% | 2,026 | 49.4 | 1,977 Air Rune, 988 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Wand + Air Strike | 283.2 | 226.7 – 334.8 | 0.05 | 61% / 28% | 1,662 | 40.5 | 1,897 Air Rune, 948 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Wand + Air Strike | 193.2 | 159 – 222.2 | 0.08 | 67% / 4% | 4,151 | 101.2 | 2,141 Air Rune, 1,071 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Wand + Air Strike | 119.6 | 97.6 – 136.7 | 0.12 | 44% / 54% | 4,589 | 111.9 | 2,342 Air Rune, 1,171 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Wand + Air Strike | 136.2 | 111.7 – 155.8 | 0.11 | 53% / 48% | 4,855 | 118.4 | 2,296 Air Rune, 1,148 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Wand + Air Strike | 64 | 52 – 73.6 | 0.23 | 29% / 56% | 9,012 | 219.7 | 2,493 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Water Wand + Air Strike | 71.1 | 57.8 – 81.7 | 0.35 | 3% / 65% | 14,895 | 363.2 | 2,473 Air Rune, 1,237 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Wand + Air Strike | 55.5 | 45.2 – 63.9 | 0.27 | 34% / 6% | 8,873 | 216.3 | 2,516 Air Rune, 1,258 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Wand + Water Strike | 22.3 | 18.2 – 25.7 | 1.12 | 13% / 78% | 21,823 | 532.1 | 2,606 Water Rune, 1,303 Mind Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Wand + Air Strike | 50.4 | 41.1 – 58.1 | 0.3 | 37% / 69% | 16,654 | 406.1 | 2,530 Air Rune, 1,265 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Water Wand + Earth Strike | 20.5 | 16.7 – 23.6 | 1.22 | 13% / 74% | 23,083 | 562.8 | 2,611 Earth Rune, 1,306 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Wand + Water Strike | 7.1 | 5.8 – 8.2 | 2.11 | 1% / 78% | 35,396 | 863 | 2,647 Water Rune, 1,324 Mind Rune | 136.35 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Water Wand + Air Strike | 4.7 | 3.8 – 5.5 | 5.29 | 6% / 85% | 60,858 | 1,483.8 | 2,654 Air Rune, 1,327 Mind Rune | 311.49 | Slime Forest |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Water Wand + Earth Strike | 3.3 | 2.7 – 3.9 | 7.48 | 6% / 84% | 72,225 | 1,761 | 2,658 Earth Rune, 1,329 Mind Rune | 409.24 | Slime Forest |

### Mốc 20

180 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Iron Dagger | 437.6 | 331.1 – 555.3 | 0.03 | 83% / 9% | 64 | 0.8 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Iron Dagger | 452.3 | 340 – 579.4 | 0.03 | 83% / 11% | 40 | 0.5 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Iron Dagger | 411.6 | 313.6 – 518.7 | 0.04 | 77% / 74% | 1,189 | 15.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Iron Dagger | 325 | 253.8 – 391.7 | 0.05 | 75% / 13% | 274 | 3.6 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Iron Dagger | 352.3 | 272.1 – 431.3 | 0.04 | 8% / 16% | 140 | 1.8 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Iron Dagger | 265.1 | 212.3 – 311.6 | 0.06 | 69% / 16% | 460 | 6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Iron Dagger | 192.5 | 158.3 – 221.3 | 0.08 | 57% / 84% | 5,634 | 73.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Iron Dagger | 187.1 | 153.9 – 214.5 | 0.13 | 44% / 25% | 2,390 | 31.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Iron Dagger | 179.2 | 148.1 – 204.9 | 0.08 | 53% / 22% | 1,338 | 17.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Iron Dagger | 228.1 | 186.3 – 264.8 | 0.11 | 61% / 39% | 3,772 | 49.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Iron Dagger | 179.2 | 148.1 – 205 | 0.08 | 61% / 26% | 2,908 | 38 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Iron Dagger | 89.5 | 73.1 – 102.5 | 0.28 | 27% / 89% | 15,738 | 205.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Iron Dagger | 40.3 | 32.8 – 46.4 | 0.37 | 2% / 9% | 26,587 | 347 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Iron Dagger | 112.5 | 91.7 – 128.7 | 0.22 | 41% / 63% | 23,129 | 301.9 |  | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Iron Dagger | 60.3 | 49 – 69.4 | 0.58 | 23% / 51% | 22,938 | 299.4 |  | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Iron Dagger | 22.3 | 18.2 – 25.8 | 1.12 | 12% / 92% | 56,557 | 738.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Iron Dagger | 44.9 | 36.6 – 51.7 | 0.78 | 18% / 72% | 37,941 | 495.2 |  | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Iron Dagger | 18.1 | 14.8 – 20.9 | 1.93 | 1% / 92% | 59,825 | 780.9 |  | 16.05 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Iron Dagger | 12.7 | 10.4 – 14.7 | 2.76 | 1% / 68% | 49,762 | 649.5 |  | 53.39 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Iron Dagger | 17.7 | 14.4 – 20.4 | 1.98 | 18% / 7% | 66,377 | 866.4 |  | 130.49 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Slash | Iron 2H Sword | 411.9 | 313.8 – 516.8 | 0.04 | 85% / 1% | 78 | 1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Iron 2H Sword | 413.3 | 314.8 – 517.9 | 0.04 | 86% / 13% | 51 | 0.7 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Iron 2H Sword | 384.6 | 295.8 – 479.6 | 0.04 | 81% / 58% | 977 | 12.8 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Iron 2H Sword | 319.4 | 250.4 – 383.7 | 0.05 | 78% / 15% | 375 | 4.9 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Iron 2H Sword | 342 | 263.9 – 416.1 | 0.04 | 83% / 19% | 230 | 3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Iron 2H Sword | 289.8 | 232.1 – 343.6 | 0.05 | 8% / 19% | 573 | 7.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Iron 2H Sword | 203.8 | 166.9 – 235.4 | 0.07 | 61% / 77% | 5,397 | 70.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Iron 2H Sword | 250 | 201.6 – 294.1 | 0.1 | 64% / 29% | 2,734 | 35.7 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Iron 2H Sword | 217 | 177.8 – 251.5 | 0.07 | 72% / 25% | 1,540 | 20.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Iron 2H Sword | 242 | 196.2 – 283.3 | 0.1 | 69% / 46% | 4,855 | 63.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Iron 2H Sword | 156.7 | 128.8 – 179.6 | 0.1 | 54% / 31% | 3,749 | 48.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Iron 2H Sword | 95.7 | 78 – 109.5 | 0.26 | 3% / 85% | 15,503 | 202.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Iron 2H Sword | 50.5 | 41.2 – 58.2 | 0.3 | 26% / 87% | 26,304 | 343.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Iron 2H Sword | 124.2 | 101.5 – 141.8 | 0.2 | 47% / 67% | 26,117 | 340.9 |  | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Iron 2H Sword | 67.2 | 54.6 – 77.2 | 0.52 | 26% / 57% | 26,860 | 350.6 |  | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Iron 2H Sword | 24.3 | 19.8 – 28.1 | 1.03 | 13% / 9% | 57,039 | 744.5 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Iron 2H Sword | 75.1 | 61.1 – 86.2 | 0.47 | 32% / 76% | 40,235 | 525.2 |  | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Iron 2H Sword | 20 | 16.4 – 23.1 | 1.75 | 11% / 91% | 60,347 | 787.7 |  | 22.55 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Iron 2H Sword | 22.8 | 18.6 – 26.3 | 1.54 | 19% / 72% | 53,789 | 702.1 |  | 67.4 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Iron 2H Sword | 13 | 10.6 – 15.1 | 2.69 | 13% / 74% | 72,330 | 944.1 |  | 149.84 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Crush | Iron Mallet | 395.8 | 302.1 – 492.1 | 0.04 | 87% / 1% | 80 | 1.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Iron Mallet | 398.3 | 303.9 – 496.2 | 0.04 | 86% / 13% | 52 | 0.7 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Iron Mallet | 367.7 | 284.5 – 454.1 | 0.04 | 82% / 58% | 1,005 | 13.1 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Iron Mallet | 323.4 | 252.8 – 389.3 | 0.05 | 83% / 15% | 373 | 4.9 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Iron Mallet | 336.9 | 260.9 – 408.7 | 0.04 | 84% / 19% | 232 | 3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Iron Mallet | 287.8 | 230.8 – 340.9 | 0.05 | 77% / 19% | 574 | 7.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Iron Mallet | 225.1 | 184.2 – 261.1 | 0.07 | 74% / 77% | 5,249 | 68.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Iron Mallet | 271.5 | 216.1 – 320.7 | 0.09 | 73% / 29% | 2,654 | 34.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Iron Mallet | 203 | 166.3 – 234.3 | 0.07 | 67% / 25% | 1,568 | 20.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Iron Mallet | 240.9 | 195.2 – 281.8 | 0.1 | 7% / 46% | 4,863 | 63.5 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Iron Mallet | 160.2 | 131.8 – 183.4 | 0.09 | 56% / 31% | 3,733 | 48.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Iron Mallet | 156.7 | 128.8 – 179.5 | 0.16 | 54% / 85% | 14,436 | 188.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Iron Mallet | 53.3 | 43.5 – 61.4 | 0.28 | 28% / 87% | 26,223 | 342.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Iron Mallet | 139.4 | 114.4 – 159.5 | 0.18 | 53% / 67% | 25,654 | 334.9 |  | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Iron Mallet | 107.1 | 87.4 – 122.7 | 0.33 | 44% / 57% | 25,687 | 335.3 |  | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Iron Mallet | 45.2 | 36.9 – 52.1 | 0.55 | 26% / 9% | 55,794 | 728.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Iron Mallet | 60.4 | 49.1 – 69.5 | 0.58 | 26% / 76% | 40,886 | 533.7 |  | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Iron Mallet | 36.9 | 30 – 42.4 | 0.95 | 21% / 91% | 59,289 | 773.9 |  | 22.15 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Iron Mallet | 33.8 | 27.5 – 38.9 | 1.04 | 28% / 72% | 53,171 | 694 |  | 66.63 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Iron Mallet | 13.4 | 10.9 – 15.4 | 2.62 | 13% / 74% | 72,306 | 943.8 |  | 149.79 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Block | Iron 2H Sword | 419.4 | 319.1 – 524.9 | 0.04 | 88% / 9% | 70 | 0.9 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Iron 2H Sword | 415.3 | 316.2 – 520.9 | 0.04 | 87% / 12% | 46 | 0.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Iron 2H Sword | 386.7 | 296.9 – 482.9 | 0.04 | 82% / 54% | 909 | 11.9 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Iron 2H Sword | 335.7 | 260.2 – 407 | 0.04 | 84% / 14% | 331 | 4.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Iron 2H Sword | 344.3 | 265.6 – 419.5 | 0.04 | 84% / 17% | 208 | 2.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Iron 2H Sword | 274.5 | 218.4 – 324.6 | 0.06 | 74% / 17% | 531 | 6.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Iron 2H Sword | 215.2 | 176.3 – 249.4 | 0.07 | 66% / 75% | 5,189 | 67.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Iron 2H Sword | 247.2 | 199.7 – 290.5 | 0.1 | 63% / 27% | 2,488 | 32.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Iron 2H Sword | 188.9 | 155.2 – 216.8 | 0.08 | 6% / 23% | 1,447 | 18.9 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Iron 2H Sword | 242.8 | 196.7 – 284.4 | 0.1 | 7% / 42% | 4,395 | 57.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Iron 2H Sword | 166.9 | 137.6 – 190.8 | 0.09 | 58% / 28% | 3,355 | 43.8 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Iron 2H Sword | 108.6 | 88.5 – 124.3 | 0.23 | 35% / 84% | 15,100 | 197.1 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Iron 2H Sword | 50 | 40.9 – 57.7 | 0.3 | 26% / 86% | 26,077 | 340.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Iron 2H Sword | 124.2 | 101.5 – 141.8 | 0.2 | 47% / 65% | 25,029 | 326.7 |  | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Iron 2H Sword | 122.6 | 100.1 – 140 | 0.29 | 5% / 54% | 23,541 | 307.3 |  | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Block | Iron 2H Sword | 27.9 | 22.7 – 32.1 | 0.9 | 15% / 89% | 56,516 | 737.7 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Iron 2H Sword | 71.4 | 58 – 82 | 0.49 | 3% / 74% | 39,366 | 513.8 |  | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Block | Iron 2H Sword | 23 | 18.8 – 26.6 | 1.52 | 13% / 9% | 59,902 | 781.9 |  | 22.38 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Iron 2H Sword | 21 | 17.2 – 24.3 | 1.67 | 17% / 7% | 52,153 | 680.7 |  | 65.35 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Iron 2H Sword | 14.4 | 11.7 – 16.6 | 2.43 | 14% / 71% | 70,101 | 915 |  | 145.22 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Accurate | Willow Bow | 389.4 | 298.3 – 483.6 | 0.04 | 85% / 13% | 167 | 2.2 | 724 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Willow Bow | 398.5 | 304 – 498.9 | 0.04 | 83% / 15% | 152 | 2 | 713 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Willow Bow | 408.5 | 311.4 – 512.2 | 0.04 | 84% / 13% | 73 | 0.9 | 700 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Willow Bow | 271.2 | 215.9 – 320.3 | 0.06 | 79% / 2% | 685 | 8.9 | 868 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Willow Bow | 289.6 | 232 – 343.3 | 0.05 | 78% / 23% | 446 | 5.8 | 846 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Willow Bow | 235.7 | 191.4 – 274.7 | 0.06 | 78% / 25% | 1,053 | 13.8 | 912 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Willow Bow | 228.9 | 186.9 – 265.8 | 0.07 | 73% / 26% | 1,203 | 15.7 | 920 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Willow Bow | 168.4 | 138.8 – 192.4 | 0.15 | 52% / 36% | 4,265 | 55.7 | 994 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Willow Bow | 173.9 | 143.6 – 198.7 | 0.09 | 7% / 34% | 2,465 | 32.2 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Willow Bow | 157.7 | 129.7 – 180.7 | 0.16 | 52% / 55% | 7,234 | 94.4 | 1,007 Iron Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Willow Bow | 107.3 | 87.5 – 122.8 | 0.14 | 45% / 41% | 5,881 | 76.8 | 1,069 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Willow Bow | 161.7 | 133.1 – 185 | 0.15 | 55% / 48% | 6,646 | 86.8 | 1,002 Iron Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Willow Bow | 85.3 | 69.7 – 97.7 | 0.18 | 46% / 59% | 14,726 | 192.2 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Willow Bow | 66.1 | 53.6 – 75.9 | 0.38 | 3% / 73% | 32,765 | 427.7 | 1,119 Iron Arrows | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Willow Bow | 61.3 | 49.8 – 70.5 | 0.57 | 31% / 66% | 33,118 | 432.3 | 1,125 Iron Arrows | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Willow Bow | 50 | 40.8 – 57.7 | 0.5 | 28% / 72% | 39,420 | 514.5 | 1,139 Iron Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Willow Bow | 26.4 | 21.6 – 30.5 | 1.32 | 14% / 79% | 46,486 | 606.8 | 1,168 Iron Arrows | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Willow Bow | 40.5 | 33 – 46.6 | 0.86 | 23% / 76% | 45,267 | 590.9 | 1,150 Iron Arrows | 4.61 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Willow Bow | 11.1 | 9.1 – 12.9 | 3.15 | 12% / 76% | 60,032 | 783.6 | 1,186 Iron Arrows | 87.16 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Willow Bow | 7.6 | 6.2 – 8.8 | 4.62 | 1% / 79% | 80,854 | 1,055.4 | 1,191 Iron Arrows | 178.51 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Powerful | Iron 2H Crossbow | 358.9 | 277.4 – 441 | 0.04 | 84% / 13% | 176 | 2.3 | 634 Topaz Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Iron 2H Crossbow | 365.6 | 282.8 – 451 | 0.04 | 84% / 15% | 161 | 2.1 | 627 Topaz Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Iron 2H Crossbow | 371.3 | 287.3 – 459.6 | 0.04 | 83% / 13% | 78 | 1 | 622 Topaz Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Iron 2H Crossbow | 249.5 | 201.3 – 293.4 | 0.06 | 76% / 2% | 706 | 9.2 | 746 Topaz Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Iron 2H Crossbow | 269 | 214.6 – 317.1 | 0.06 | 76% / 23% | 459 | 6 | 726 Topaz Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Iron 2H Crossbow | 208.3 | 170.8 – 241 | 0.07 | 73% / 25% | 1,092 | 14.3 | 788 Topaz Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Iron 2H Crossbow | 224.8 | 183.9 – 260.8 | 0.07 | 76% / 26% | 1,210 | 15.8 | 771 Topaz Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Iron 2H Crossbow | 188.6 | 155 – 216.4 | 0.13 | 65% / 36% | 4,158 | 54.3 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Iron 2H Crossbow | 144.9 | 119.1 – 165.8 | 0.1 | 6% / 34% | 2,554 | 33.3 | 852 Topaz Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Iron 2H Crossbow | 125.8 | 102.9 – 143.7 | 0.2 | 42% / 55% | 7,514 | 98.1 | 872 Topaz Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Iron 2H Crossbow | 126.3 | 103.4 – 144.2 | 0.12 | 58% / 41% | 5,752 | 75.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Iron 2H Crossbow | 166.6 | 137.4 – 190.5 | 0.15 | 62% / 48% | 6,606 | 86.2 | 830 Topaz Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Iron 2H Crossbow | 70.7 | 57.5 – 81.2 | 0.21 | 41% / 59% | 14,966 | 195.3 | 928 Topaz Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Iron 2H Crossbow | 57.3 | 46.6 – 66 | 0.44 | 28% / 73% | 33,078 | 431.8 | 942 Topaz Bolts | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Iron 2H Crossbow | 42.2 | 34.4 – 48.6 | 0.83 | 22% / 66% | 33,807 | 441.3 | 957 Topaz Bolts | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Iron 2H Crossbow | 58.8 | 47.8 – 67.7 | 0.42 | 36% / 72% | 39,048 | 509.7 | 940 Topaz Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Iron 2H Crossbow | 32.6 | 26.6 – 37.5 | 1.07 | 18% / 79% | 46,185 | 602.9 | 967 Topaz Bolts | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Iron 2H Crossbow | 48.7 | 39.8 – 56.2 | 0.72 | 3% / 76% | 44,872 | 585.7 | 950 Topaz Bolts | 4.57 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Iron 2H Crossbow | 16.9 | 13.8 – 19.5 | 2.07 | 2% / 76% | 59,676 | 778.9 | 983 Topaz Bolts | 86.64 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Iron 2H Crossbow | 10.5 | 8.6 – 12.2 | 3.33 | 15% / 79% | 80,610 | 1,052.2 | 989 Topaz Bolts | 177.97 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Long-Range | Willow Bow | 387.1 | 297.1 – 479.9 | 0.04 | 84% / 12% | 152 | 2 | 726 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Willow Bow | 396.5 | 302.8 – 496 | 0.04 | 82% / 14% | 138 | 1.8 | 715 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Willow Bow | 409.6 | 312.2 – 513.7 | 0.04 | 84% / 12% | 66 | 0.9 | 699 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Willow Bow | 265.5 | 212.6 – 312.2 | 0.06 | 77% / 18% | 626 | 8.2 | 875 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Willow Bow | 288.5 | 231.3 – 341.9 | 0.05 | 78% / 21% | 405 | 5.3 | 847 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Willow Bow | 231.2 | 188.4 – 268.6 | 0.07 | 76% / 22% | 960 | 12.5 | 917 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Willow Bow | 225.5 | 184.5 – 261.5 | 0.07 | 72% / 23% | 1,095 | 14.3 | 924 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Willow Bow | 164.3 | 135.3 – 187.9 | 0.15 | 5% / 33% | 3,884 | 50.7 | 999 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Willow Bow | 165.7 | 136.5 – 189.4 | 0.09 | 66% / 3% | 2,257 | 29.5 | 997 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Willow Bow | 151.3 | 124.2 – 173.1 | 0.17 | 49% / 51% | 6,748 | 88.1 | 1,015 Iron Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Willow Bow | 100.3 | 81.5 – 115 | 0.15 | 42% / 38% | 5,372 | 70.1 | 1,077 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Willow Bow | 151.7 | 124.5 – 173.6 | 0.17 | 51% / 44% | 6,098 | 79.6 | 1,014 Iron Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Willow Bow | 85.4 | 69.7 – 97.8 | 0.18 | 46% / 55% | 13,803 | 180.2 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Willow Bow | 75.7 | 61.6 – 86.9 | 0.33 | 34% / 71% | 31,454 | 410.6 | 1,107 Iron Arrows | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Willow Bow | 48.3 | 39.5 – 55.8 | 0.72 | 24% / 63% | 32,095 | 418.9 | 1,141 Iron Arrows | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Willow Bow | 43.7 | 35.6 – 50.3 | 0.57 | 25% / 69% | 38,366 | 500.8 | 1,147 Iron Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Willow Bow | 22.8 | 18.6 – 26.4 | 1.53 | 12% / 78% | 45,719 | 596.8 | 1,172 Iron Arrows | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Willow Bow | 35.6 | 29 – 40.9 | 0.98 | 2% / 74% | 44,371 | 579.2 | 1,156 Iron Arrows | 4.52 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Willow Bow | 10.6 | 8.6 – 12.3 | 3.3 | 12% / 75% | 58,588 | 764.7 | 1,187 Iron Arrows | 85.06 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Willow Bow | 6.9 | 5.6 – 8 | 5.08 | 9% / 77% | 79,242 | 1,034.3 | 1,192 Iron Arrows | 174.95 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 402.6 | 307.2 – 502.6 | 0.04 | 86% / 17% | 55 | 0.7 | 1,930 Air Rune, 643 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 366.2 | 283.3 – 451.8 | 0.04 | 8% / 23% | 363 | 4.7 | 2,051 Air Rune, 684 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 392.1 | 299.8 – 490.1 | 0.04 | 8% / 11% | 125 | 1.6 | 1,965 Air Rune, 655 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 305.8 | 242.1 – 365 | 0.05 | 79% / 24% | 371 | 4.8 | 2,253 Air Rune, 751 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 256.2 | 206 – 300.9 | 0.06 | 69% / 35% | 936 | 12.2 | 2,418 Air Rune, 806 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 278.8 | 222.5 – 329.4 | 0.05 | 79% / 31% | 771 | 10.1 | 2,342 Air Rune, 781 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 186.9 | 153.8 – 214.3 | 0.08 | 62% / 21% | 1,290 | 16.8 | 2,649 Air Rune, 883 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 272.4 | 216.7 – 322 | 0.09 | 7% / 45% | 3,474 | 45.3 | 2,364 Air Rune, 788 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 205.6 | 168.5 – 237.7 | 0.07 | 72% / 41% | 2,206 | 28.8 | 2,587 Air Rune, 862 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 73.5 | 59.8 – 84.4 | 0.34 | 26% / 69% | 11,090 | 144.8 | 3,028 Air Rune, 1,009 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 151.6 | 124.3 – 173.3 | 0.1 | 55% / 52% | 5,588 | 72.9 | 2,767 Air Rune, 922 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 92.7 | 75.7 – 106.1 | 0.27 | 31% / 4% | 6,718 | 87.7 | 2,963 Air Rune, 988 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 37.1 | 30.2 – 42.6 | 0.41 | 23% / 52% | 14,765 | 192.7 | 3,149 Air Rune, 1,050 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 31.7 | 25.8 – 36.5 | 0.79 | 15% / 8% | 39,972 | 521.8 | 3,167 Air Rune, 1,056 Chaos Rune | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Air Staff + Air Bolt | 68.5 | 55.6 – 78.7 | 0.51 | 29% / 72% | 31,181 | 407 | 3,044 Air Rune, 1,015 Chaos Rune | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 23.4 | 19.1 – 27.1 | 1.07 | 13% / 67% | 40,250 | 525.4 | 3,194 Air Rune, 1,065 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Air Staff + Air Bolt | 12.3 | 10 – 14.2 | 2.85 | 7% / 84% | 52,963 | 691.3 | 3,232 Air Rune, 1,077 Chaos Rune | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Air Staff + Air Bolt | 21.1 | 17.2 – 24.3 | 1.66 | 11% / 73% | 46,100 | 601.7 | 3,202 Air Rune, 1,068 Chaos Rune | 10.42 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Air Staff + Air Bolt | 28.1 | 22.9 – 32.3 | 1.25 | 25% / 8% | 56,792 | 741.3 | 3,179 Air Rune, 1,060 Chaos Rune | 58.82 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Air Staff + Air Bolt | 14.1 | 11.5 – 16.3 | 2.48 | 13% / 82% | 77,601 | 1,012.9 | 3,226 Air Rune, 1,075 Chaos Rune | 150.47 | Green Mangroves |
| Golbin | 1 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 440.2 | 332.5 – 559.6 | 0.03 | 85% / 15% | 47 | 0.6 | 2,205 Air Rune, 735 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 394.6 | 301.6 – 493.6 | 0.04 | 78% / 21% | 314 | 4.1 | 2,391 Air Rune, 797 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 419.1 | 318.9 – 528.7 | 0.04 | 77% / 1% | 108 | 1.4 | 2,291 Air Rune, 764 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 338 | 261.5 – 410.3 | 0.04 | 8% / 22% | 320 | 4.2 | 2,622 Air Rune, 874 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 260.6 | 209.2 – 305.8 | 0.06 | 67% / 32% | 843 | 11 | 2,937 Air Rune, 979 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 270.4 | 215.4 – 319.1 | 0.06 | 73% / 28% | 707 | 9.2 | 2,897 Air Rune, 966 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 182.8 | 150.7 – 209.2 | 0.08 | 54% / 19% | 1,175 | 15.3 | 3,255 Air Rune, 1,085 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 240.7 | 195 – 281.5 | 0.1 | 55% / 4% | 3,289 | 42.9 | 3,018 Air Rune, 1,006 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 188.2 | 154.7 – 215.9 | 0.08 | 59% / 38% | 2,044 | 26.7 | 3,233 Air Rune, 1,078 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 74.1 | 60.3 – 85.1 | 0.34 | 24% / 66% | 10,648 | 139 | 3,698 Air Rune, 1,233 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 178.8 | 147.8 – 204.4 | 0.08 | 63% / 47% | 4,941 | 64.5 | 3,271 Air Rune, 1,090 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 83.1 | 67.8 – 95.2 | 0.3 | 25% / 36% | 6,154 | 80.3 | 3,661 Air Rune, 1,220 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 31.1 | 25.4 – 35.8 | 0.48 | 18% / 47% | 13,593 | 177.4 | 3,873 Air Rune, 1,291 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 27.9 | 22.8 – 32.1 | 0.9 | 12% / 79% | 39,401 | 514.3 | 3,886 Air Rune, 1,295 Chaos Rune | 0 | Slime Forest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Water Battlewand + Air Bolt | 95.7 | 78 – 109.6 | 0.37 | 38% / 69% | 29,245 | 381.7 | 3,610 Air Rune, 1,203 Chaos Rune | 0 | Green Mangroves |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 19.9 | 16.2 – 23 | 1.26 | 11% / 64% | 38,677 | 504.8 | 3,919 Air Rune, 1,306 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Water Battlewand + Air Bolt | 12.4 | 10.1 – 14.3 | 2.83 | 6% / 83% | 52,291 | 682.5 | 3,950 Air Rune, 1,316 Chaos Rune | 0 | Green Mangroves |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Water Battlewand + Air Bolt | 18.2 | 14.9 – 21.1 | 1.92 | 9% / 7% | 44,786 | 584.6 | 3,926 Air Rune, 1,308 Chaos Rune | 10.12 | Green Mangroves |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Water Battlewand + Air Bolt | 15.9 | 13 – 18.4 | 2.2 | 13% / 78% | 56,420 | 736.4 | 3,935 Air Rune, 1,312 Chaos Rune | 58.43 | Green Mangroves |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Water Battlewand + Air Bolt | 21 | 17.2 – 24.3 | 1.67 | 19% / 81% | 75,836 | 989.9 | 3,914 Air Rune, 1,305 Chaos Rune | 147.05 | Green Mangroves |

### Mốc 30

270 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Steel Spear | 440.4 | 332.6 – 556.9 | 0.03 | 89% / 6% | 45 | 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Steel Spear | 450 | 338.4 – 572.7 | 0.03 | 89% / 8% | 28 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Steel Spear | 422.2 | 321.1 – 531.3 | 0.04 | 86% / 45% | 715 | 3.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Steel Spear | 370.9 | 287.1 – 455.9 | 0.04 | 85% / 9% | 174 | 0.8 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Steel Spear | 384.4 | 295.4 – 475.2 | 0.04 | 88% / 11% | 76 | 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Steel Spear | 346.1 | 267.1 – 422.1 | 0.04 | 82% / 11% | 227 | 1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Steel Spear | 277.9 | 221.6 – 328.4 | 0.05 | 77% / 7% | 3,760 | 17 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Steel Spear | 308.6 | 243.8 – 368.8 | 0.08 | 7% / 18% | 1,234 | 5.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Steel Spear | 257.4 | 206.8 – 302.2 | 0.06 | 75% / 15% | 715 | 3.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Steel Spear | 311.9 | 245.9 – 373.4 | 0.08 | 79% / 28% | 1,970 | 8.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Steel Spear | 252.1 | 203.1 – 296.4 | 0.06 | 78% / 19% | 1,667 | 7.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Steel Spear | 189.6 | 155.8 – 217.7 | 0.13 | 55% / 82% | 11,702 | 52.9 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Steel Spear | 98.9 | 80.4 – 113.2 | 0.15 | 42% / 84% | 21,589 | 97.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Steel Spear | 210.4 | 172.5 – 243.7 | 0.12 | 69% / 5% | 14,589 | 65.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Steel Spear | 147.3 | 121 – 168.5 | 0.31 | 6% / 48% | 23,597 | 106.6 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Steel Spear | 145 | 119.2 – 166 | 0.24 | 48% / 36% | 13,647 | 61.7 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Steel Spear | 80.5 | 65.7 – 92.4 | 0.56 | 4% / 59% | 37,808 | 170.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Steel Spear | 46.2 | 37.8 – 53.3 | 0.97 | 25% / 88% | 40,129 | 181.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Steel Spear | 57 | 46.4 – 65.5 | 0.44 | 25% / 88% | 49,067 | 221.7 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Steel Spear | 111 | 90.4 – 127 | 0.32 | 39% / 63% | 27,930 | 126.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Steel Spear | 86.7 | 70.8 – 99.3 | 0.52 | 51% / 68% | 53,054 | 239.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Steel Spear | 76.3 | 62.1 – 87.6 | 0.59 | 47% / 69% | 38,609 | 174.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Steel Spear | 47 | 38.4 – 54.3 | 0.74 | 21% / 9% | 53,153 | 240.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Steel Spear | 31.9 | 26 – 36.7 | 1.41 | 23% / 57% | 56,718 | 256.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Steel Spear | 34.3 | 27.9 – 39.5 | 1.02 | 21% / 58% | 38,467 | 173.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Steel Spear | 42.2 | 34.4 – 48.6 | 1.07 | 35% / 60% | 54,561 | 246.5 |  | 0.58 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Steel Spear | 12.1 | 9.8 – 13.9 | 3.73 | 12% / 91% | 118,656 | 536.1 |  | 9.54 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Steel Spear | 48.2 | 39.4 – 55.7 | 0.73 | 37% / 6% | 52,305 | 236.3 |  | 1.71 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Steel Spear | 11.9 | 9.7 – 13.8 | 3.79 | 12% / 91% | 67,661 | 305.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Steel Spear | 21.4 | 17.4 – 24.7 | 2.11 | 22% / 79% | 83,142 | 375.7 |  | 9.14 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Slash | Steel Spear | 437.4 | 331 – 554.4 | 0.03 | 88% / 6% | 45 | 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Steel Spear | 449.5 | 338 – 572.6 | 0.03 | 89% / 8% | 28 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Steel Spear | 419.3 | 319.1 – 527 | 0.04 | 85% / 45% | 719 | 3.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Steel Spear | 365.3 | 282.6 – 450.5 | 0.04 | 83% / 9% | 176 | 0.8 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Steel Spear | 382.2 | 294.3 – 472.2 | 0.04 | 87% / 11% | 77 | 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Steel Spear | 352.1 | 271.9 – 430.9 | 0.04 | 84% / 11% | 225 | 1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Steel Spear | 266.2 | 213 – 313.1 | 0.06 | 72% / 7% | 3,822 | 17.3 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Steel Spear | 319.4 | 250.4 – 383.7 | 0.08 | 74% / 18% | 1,214 | 5.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Steel Spear | 268.9 | 214.6 – 317 | 0.06 | 79% / 15% | 704 | 3.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Steel Spear | 308.8 | 243.9 – 369.1 | 0.08 | 78% / 28% | 1,979 | 8.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Steel Spear | 223.9 | 183.1 – 259.6 | 0.07 | 67% / 19% | 1,731 | 7.8 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Steel Spear | 159.9 | 131.6 – 183.1 | 0.16 | 45% / 82% | 12,141 | 54.9 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Steel Spear | 92.2 | 75.3 – 105.5 | 0.16 | 39% / 84% | 21,752 | 98.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Steel Spear | 195.4 | 160.9 – 224.9 | 0.13 | 62% / 5% | 14,873 | 67.2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Steel Spear | 144.6 | 118.8 – 165.4 | 0.31 | 59% / 48% | 23,674 | 107 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Steel Spear | 119.5 | 97.5 – 136.6 | 0.29 | 38% / 36% | 14,064 | 63.5 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Steel Spear | 97.3 | 79.2 – 111.4 | 0.46 | 49% / 59% | 37,101 | 167.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Steel Spear | 36.7 | 29.9 – 42.2 | 1.23 | 2% / 88% | 40,540 | 183.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Steel Spear | 45.3 | 37 – 52.2 | 0.55 | 2% / 88% | 49,687 | 224.5 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Steel Spear | 132 | 108.1 – 150.6 | 0.27 | 47% / 63% | 27,254 | 123.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Steel Spear | 71.1 | 57.8 – 81.6 | 0.63 | 41% / 68% | 53,979 | 243.9 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Steel Spear | 73.6 | 59.9 – 84.5 | 0.61 | 45% / 69% | 38,725 | 175 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Steel Spear | 37.5 | 30.5 – 43.1 | 0.94 | 16% / 9% | 53,700 | 242.6 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Steel Spear | 25.3 | 20.7 – 29.2 | 1.78 | 18% / 57% | 57,108 | 258 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Steel Spear | 43.6 | 35.6 – 50.2 | 0.8 | 27% / 58% | 38,089 | 172.1 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Steel Spear | 21.5 | 17.6 – 24.8 | 2.09 | 17% / 60% | 55,765 | 252 |  | 0.59 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Steel Spear | 11.3 | 9.2 – 13.1 | 3.98 | 11% / 91% | 118,749 | 536.5 |  | 9.55 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Steel Spear | 25.2 | 20.6 – 29.1 | 1.39 | 19% / 6% | 53,598 | 242.2 |  | 1.75 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Steel Spear | 9.3 | 7.6 – 10.8 | 4.84 | 9% / 91% | 67,842 | 306.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Steel Spear | 26.6 | 21.7 – 30.6 | 1.69 | 28% / 79% | 82,687 | 373.6 |  | 9.09 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Crush | Steel Mallet | 415.7 | 316.5 – 517.2 | 0.04 | 9% / 6% | 47 | 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Steel Mallet | 410.4 | 312.8 – 509.5 | 0.04 | 89% / 8% | 30 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Steel Mallet | 394.9 | 301.8 – 491.1 | 0.04 | 86% / 45% | 750 | 3.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Steel Mallet | 357 | 275.8 – 436 | 0.04 | 87% / 9% | 178 | 0.8 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Steel Mallet | 369.2 | 285.7 – 453.1 | 0.04 | 87% / 11% | 78 | 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Steel Mallet | 323.8 | 253.1 – 389.9 | 0.05 | 83% / 11% | 235 | 1.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Steel Mallet | 281.3 | 224.8 – 332.2 | 0.05 | 81% / 7% | 3,742 | 16.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Steel Mallet | 314.1 | 247.2 – 376.4 | 0.08 | 8% / 18% | 1,224 | 5.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Steel Mallet | 266.5 | 213.2 – 313.6 | 0.06 | 76% / 15% | 706 | 3.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Steel Mallet | 294.1 | 234.8 – 349.1 | 0.09 | 78% / 28% | 2,022 | 9.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Steel Mallet | 222.8 | 182.3 – 258.2 | 0.07 | 69% / 19% | 1,734 | 7.8 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Steel Mallet | 220.1 | 180.4 – 255.1 | 0.11 | 68% / 82% | 11,251 | 50.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Steel Mallet | 98.2 | 79.9 – 112.4 | 0.15 | 42% / 84% | 21,605 | 97.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Steel Mallet | 197.4 | 162.3 – 227.4 | 0.13 | 67% / 5% | 14,835 | 67 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Steel Mallet | 142.6 | 117.2 – 163.2 | 0.32 | 58% / 48% | 23,729 | 107.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Steel Mallet | 165.2 | 136.1 – 188.9 | 0.21 | 6% / 36% | 13,318 | 60.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Steel Mallet | 78.2 | 63.8 – 89.7 | 0.58 | 4% / 59% | 37,906 | 171.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Steel Mallet | 68.2 | 55.4 – 78.3 | 0.66 | 39% / 88% | 39,187 | 177.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Steel Mallet | 81.8 | 66.7 – 93.8 | 0.31 | 39% / 88% | 47,750 | 215.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Steel Mallet | 106.4 | 86.8 – 121.8 | 0.33 | 39% / 63% | 28,077 | 126.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Steel Mallet | 78.7 | 64.2 – 90.3 | 0.57 | 48% / 68% | 53,531 | 241.9 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Steel Mallet | 69.3 | 56.3 – 79.6 | 0.65 | 44% / 69% | 38,907 | 175.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Steel Mallet | 69.8 | 56.8 – 80.2 | 0.5 | 32% / 9% | 51,856 | 234.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Steel Mallet | 44.7 | 36.5 – 51.5 | 1.01 | 33% / 57% | 55,950 | 252.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Steel Mallet | 65.1 | 52.8 – 74.8 | 0.54 | 43% / 58% | 37,216 | 168.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Steel Mallet | 22.7 | 18.6 – 26.3 | 1.98 | 18% / 60% | 55,694 | 251.6 |  | 0.59 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Steel Mallet | 11.7 | 9.6 – 13.6 | 3.84 | 12% / 91% | 118,698 | 536.3 |  | 9.54 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Steel Mallet | 25.9 | 21.2 – 29.9 | 1.35 | 2% / 6% | 53,555 | 242 |  | 1.75 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Steel Mallet | 18.4 | 15.1 – 21.3 | 2.44 | 2% / 91% | 67,204 | 303.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Steel Mallet | 20.6 | 16.8 – 23.8 | 2.19 | 22% / 79% | 83,209 | 376 |  | 9.15 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Block | Steel 2H Sword | 428.1 | 325.3 – 535.8 | 0.04 | 9% / 6% | 43 | 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Steel 2H Sword | 439.7 | 332.3 – 555.6 | 0.03 | 89% / 7% | 27 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Steel 2H Sword | 416.4 | 317 – 522.5 | 0.04 | 86% / 42% | 671 | 3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Steel 2H Sword | 372 | 287.8 – 457.2 | 0.04 | 88% / 8% | 162 | 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Steel 2H Sword | 389.7 | 298.3 – 483.1 | 0.04 | 87% / 1% | 70 | 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Steel 2H Sword | 326.7 | 254.8 – 394.1 | 0.05 | 81% / 1% | 217 | 1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Steel 2H Sword | 271.8 | 216.3 – 321.2 | 0.06 | 75% / 69% | 3,692 | 16.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Steel 2H Sword | 306.5 | 242.5 – 366.1 | 0.08 | 73% / 16% | 1,149 | 5.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Steel 2H Sword | 252.3 | 203.2 – 296.6 | 0.06 | 72% / 14% | 669 | 3 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Steel 2H Sword | 311.3 | 245.5 – 372.6 | 0.08 | 78% / 26% | 1,831 | 8.3 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Steel 2H Sword | 229.9 | 187.5 – 267 | 0.07 | 7% / 18% | 1,595 | 7.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Steel 2H Sword | 182.1 | 150.2 – 208.4 | 0.14 | 52% / 81% | 11,669 | 52.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Steel 2H Sword | 92.8 | 75.7 – 106.2 | 0.16 | 39% / 84% | 21,535 | 97.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Steel 2H Sword | 190.9 | 156.9 – 219.2 | 0.13 | 63% / 47% | 13,945 | 63 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Steel 2H Sword | 144.1 | 118.4 – 164.9 | 0.31 | 58% / 45% | 22,003 | 99.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Steel 2H Sword | 185.4 | 152.7 – 212.5 | 0.19 | 65% / 34% | 12,060 | 54.5 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Steel 2H Sword | 90.9 | 74.2 – 104.1 | 0.49 | 47% / 57% | 35,664 | 161.1 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Steel 2H Sword | 41.7 | 34 – 48 | 1.08 | 23% / 88% | 40,100 | 181.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Steel 2H Sword | 51.9 | 42.4 – 59.9 | 0.48 | 23% / 88% | 49,059 | 221.7 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Steel 2H Sword | 123.9 | 101.3 – 141.5 | 0.28 | 45% / 61% | 26,448 | 119.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Steel 2H Sword | 69.6 | 56.6 – 80 | 0.65 | 41% / 66% | 52,406 | 236.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Steel 2H Sword | 70.2 | 57.1 – 80.6 | 0.64 | 44% / 67% | 37,748 | 170.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Steel 2H Sword | 44.1 | 36 – 50.8 | 0.79 | 19% / 89% | 53,088 | 239.9 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Steel 2H Sword | 53.2 | 43.4 – 61.2 | 0.85 | 39% / 54% | 52,630 | 237.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Steel 2H Sword | 40 | 32.6 – 46 | 0.88 | 26% / 55% | 36,337 | 164.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Steel 2H Sword | 24.1 | 19.7 – 27.9 | 1.86 | 19% / 57% | 53,142 | 240.1 |  | 0.56 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Steel 2H Sword | 11 | 8.9 – 12.7 | 4.11 | 11% / 91% | 118,437 | 535.1 |  | 9.52 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Steel 2H Sword | 27.9 | 22.8 – 32.2 | 1.25 | 21% / 58% | 51,114 | 230.9 |  | 1.67 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Steel 2H Sword | 10.7 | 8.8 – 12.4 | 4.19 | 11% / 91% | 67,548 | 305.2 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Steel 2H Sword | 24.7 | 20.2 – 28.5 | 1.82 | 26% / 78% | 81,629 | 368.8 |  | 8.98 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Accurate | Maple Bow | 420.1 | 319.6 – 526 | 0.04 | 88% / 9% | 101 | 0.5 | 686 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Maple Bow | 430.5 | 327 – 543.6 | 0.04 | 87% / 1% | 89 | 0.4 | 673 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Maple Bow | 436.6 | 330.6 – 553.1 | 0.03 | 87% / 8% | 42 | 0.2 | 666 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Maple Bow | 328.5 | 255.9 – 396.6 | 0.05 | 84% / 13% | 369 | 1.7 | 798 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Maple Bow | 341.3 | 263.5 – 415.1 | 0.04 | 83% / 14% | 208 | 0.9 | 782 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Maple Bow | 295.2 | 235.5 – 350.4 | 0.05 | 83% / 16% | 490 | 2.2 | 839 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Maple Bow | 290 | 232.2 – 343.9 | 0.05 | 8% / 16% | 460 | 2.1 | 845 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Maple Bow | 243.3 | 197 – 285.1 | 0.1 | 66% / 23% | 2,086 | 9.4 | 902 Steel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Maple Bow | 230 | 187.6 – 267.1 | 0.07 | 78% / 21% | 1,244 | 5.6 | 919 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Maple Bow | 232.9 | 189.5 – 270.9 | 0.11 | 66% / 35% | 3,412 | 15.4 | 915 Steel Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Maple Bow | 172.4 | 142.3 – 197 | 0.09 | 61% / 26% | 3,016 | 13.6 | 989 Steel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Maple Bow | 226.2 | 185 – 262.4 | 0.11 | 68% / 3% | 2,962 | 13.4 | 923 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Maple Bow | 139.8 | 114.8 – 160 | 0.11 | 62% / 38% | 7,376 | 33.3 | 1,029 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Maple Bow | 119.3 | 97.3 – 136.4 | 0.21 | 44% / 61% | 22,075 | 99.7 | 1,054 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Maple Bow | 67.5 | 54.8 – 77.5 | 0.67 | 32% / 58% | 34,762 | 157.1 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Maple Bow | 112.9 | 92 – 129.1 | 0.31 | 46% / 5% | 21,265 | 96.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Maple Bow | 35.2 | 28.6 – 40.5 | 1.28 | 21% / 67% | 48,915 | 221 | 1,157 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Maple Bow | 77.3 | 63.1 – 88.8 | 0.58 | 42% / 57% | 21,166 | 95.6 | 1,105 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Maple Bow | 93.4 | 76.2 – 106.8 | 0.27 | 42% / 57% | 25,712 | 116.2 | 1,086 Steel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Maple Bow | 51.8 | 42.3 – 59.7 | 0.68 | 21% / 7% | 35,650 | 161.1 | 1,137 Steel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Maple Bow | 33.9 | 27.6 – 39 | 1.33 | 25% / 74% | 66,417 | 300.1 | 1,158 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Maple Bow | 29.9 | 24.3 – 34.4 | 1.51 | 23% / 74% | 47,017 | 212.4 | 1,164 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Maple Bow | 75.6 | 61.6 – 86.8 | 0.46 | 35% / 65% | 32,548 | 147.1 | 1,108 Steel Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Maple Bow | 24 | 19.6 – 27.7 | 1.87 | 23% / 67% | 71,832 | 324.6 | 1,171 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Maple Bow | 22.2 | 18.2 – 25.7 | 1.57 | 18% / 66% | 47,081 | 212.7 | 1,173 Steel Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Maple Bow | 13.1 | 10.7 – 15.2 | 3.43 | 14% / 7% | 69,125 | 312.3 | 1,184 Steel Arrows | 3.08 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Maple Bow | 23.8 | 19.4 – 27.5 | 1.89 | 23% / 74% | 85,487 | 386.2 | 1,171 Steel Arrows | 0.24 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Maple Bow | 15.3 | 12.5 – 17.6 | 2.29 | 15% / 7% | 66,097 | 298.6 | 1,181 Steel Arrows | 4.88 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Maple Bow | 21.5 | 17.5 – 24.8 | 2.1 | 22% / 75% | 49,140 | 222 | 1,174 Steel Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Maple Bow | 8.7 | 7 – 10 | 5.21 | 12% / 83% | 92,129 | 416.3 | 1,189 Steel Arrows | 15.89 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Powerful | Steel 2H Crossbow | 392.6 | 299.7 – 487.4 | 0.04 | 88% / 9% | 106 | 0.5 | 600 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Steel 2H Crossbow | 399.3 | 304.6 – 496.9 | 0.04 | 88% / 1% | 94 | 0.4 | 593 Sapphire Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Steel 2H Crossbow | 397.1 | 303 – 494 | 0.04 | 87% / 8% | 45 | 0.2 | 595 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Steel 2H Crossbow | 311 | 245.3 – 372.1 | 0.05 | 82% / 13% | 379 | 1.7 | 683 Sapphire Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Steel 2H Crossbow | 322.8 | 252.4 – 388.5 | 0.05 | 82% / 14% | 214 | 1 | 671 Sapphire Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Steel 2H Crossbow | 277.4 | 221.2 – 327.1 | 0.05 | 8% / 16% | 503 | 2.3 | 717 Sapphire Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Steel 2H Crossbow | 283.9 | 227.3 – 335.6 | 0.05 | 82% / 16% | 464 | 2.1 | 711 Sapphire Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Steel 2H Crossbow | 258.1 | 207.2 – 303 | 0.1 | 75% / 23% | 2,044 | 9.2 | 737 Sapphire Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Steel 2H Crossbow | 210.1 | 172.3 – 243.2 | 0.07 | 72% / 21% | 1,277 | 5.8 | 786 Sapphire Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Steel 2H Crossbow | 210.3 | 172.5 – 243.5 | 0.12 | 59% / 35% | 3,515 | 15.9 | 786 Sapphire Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Steel 2H Crossbow | 184.2 | 151.8 – 211 | 0.08 | 71% / 26% | 2,972 | 13.4 | 812 Sapphire Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Steel 2H Crossbow | 234.1 | 190.4 – 272.6 | 0.11 | 73% / 3% | 2,931 | 13.2 | 761 Sapphire Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Steel 2H Crossbow | 131.5 | 107.7 – 149.9 | 0.11 | 59% / 38% | 7,449 | 33.7 | 866 Sapphire Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Steel 2H Crossbow | 108.8 | 88.7 – 124.6 | 0.23 | 42% / 61% | 22,344 | 101 | 889 Sapphire Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Steel 2H Crossbow | 50.4 | 41.2 – 58.1 | 0.89 | 25% / 58% | 35,412 | 160 | 949 Sapphire Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Steel 2H Crossbow | 81 | 66.1 – 93 | 0.43 | 33% / 5% | 22,045 | 99.6 | 917 Sapphire Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Steel 2H Crossbow | 44.3 | 36.1 – 51.1 | 1.02 | 28% / 67% | 48,443 | 218.9 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Steel 2H Crossbow | 92 | 75.1 – 105.3 | 0.49 | 54% / 57% | 20,823 | 94.1 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Steel 2H Crossbow | 109.7 | 89.4 – 125.6 | 0.23 | 54% / 57% | 25,240 | 114 | 888 Sapphire Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Steel 2H Crossbow | 64 | 51.9 – 73.5 | 0.55 | 28% / 7% | 35,183 | 159 | 935 Sapphire Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Steel 2H Crossbow | 31.5 | 25.7 – 36.2 | 1.43 | 24% / 74% | 66,588 | 300.9 | 968 Sapphire Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Steel 2H Crossbow | 22.8 | 18.6 – 26.4 | 1.97 | 18% / 74% | 47,364 | 214 | 977 Sapphire Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Steel 2H Crossbow | 96.1 | 78.3 – 110 | 0.36 | 45% / 65% | 31,810 | 143.7 | 902 Sapphire Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Steel 2H Crossbow | 16.4 | 13.4 – 18.9 | 2.75 | 16% / 67% | 72,406 | 327.1 | 983 Sapphire Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Steel 2H Crossbow | 35 | 28.6 – 40.3 | 1 | 3% / 66% | 46,452 | 209.9 | 964 Sapphire Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Steel 2H Crossbow | 19.2 | 15.7 – 22.2 | 2.34 | 21% / 7% | 68,686 | 310.3 | 980 Sapphire Bolts | 3.06 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Steel 2H Crossbow | 20.1 | 16.4 – 23.2 | 2.24 | 2% / 74% | 85,825 | 387.8 | 980 Sapphire Bolts | 0.24 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Steel 2H Crossbow | 22.4 | 18.3 – 25.9 | 1.56 | 23% / 7% | 65,610 | 296.4 | 977 Sapphire Bolts | 4.85 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Steel 2H Crossbow | 28.1 | 22.9 – 32.4 | 1.6 | 3% / 75% | 48,801 | 220.5 | 971 Sapphire Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Steel 2H Crossbow | 11.3 | 9.2 – 13.1 | 3.97 | 16% / 83% | 91,874 | 415.1 | 988 Sapphire Bolts | 15.84 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Long-Range | Maple Bow | 418.8 | 318.7 – 524.1 | 0.04 | 88% / 8% | 94 | 0.4 | 688 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Maple Bow | 429.5 | 326.3 – 542.3 | 0.04 | 86% / 9% | 83 | 0.4 | 675 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Maple Bow | 437.6 | 331.1 – 554.6 | 0.03 | 88% / 7% | 39 | 0.2 | 665 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Maple Bow | 324.9 | 253.7 – 391.4 | 0.05 | 83% / 12% | 345 | 1.6 | 803 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Maple Bow | 340.9 | 263.3 – 414.6 | 0.04 | 83% / 13% | 193 | 0.9 | 783 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Maple Bow | 292.4 | 233.7 – 346.6 | 0.05 | 82% / 15% | 457 | 2.1 | 842 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Maple Bow | 288.1 | 231 – 341.2 | 0.05 | 8% / 15% | 428 | 1.9 | 848 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Maple Bow | 241.5 | 195.7 – 282.6 | 0.1 | 65% / 21% | 1,941 | 8.8 | 905 Steel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Maple Bow | 224.4 | 183.6 – 260.3 | 0.07 | 75% / 2% | 1,164 | 5.3 | 925 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Maple Bow | 229.4 | 187.2 – 266.4 | 0.11 | 64% / 32% | 3,183 | 14.4 | 919 Steel Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Maple Bow | 167.4 | 138.1 – 191.4 | 0.09 | 59% / 25% | 2,818 | 12.7 | 995 Steel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Maple Bow | 220.1 | 180.4 – 255.1 | 0.11 | 66% / 27% | 2,772 | 12.5 | 931 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Maple Bow | 140.7 | 115.5 – 161 | 0.11 | 62% / 35% | 6,842 | 30.9 | 1,028 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Maple Bow | 136.3 | 111.8 – 155.9 | 0.18 | 51% / 58% | 20,713 | 93.6 | 1,033 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Maple Bow | 63.9 | 51.8 – 73.4 | 0.7 | 3% / 55% | 33,208 | 150 | 1,122 Steel Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Maple Bow | 91.1 | 74.4 – 104.3 | 0.38 | 36% / 47% | 20,303 | 91.7 | 1,088 Steel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Maple Bow | 30.7 | 25 – 35.3 | 1.47 | 18% / 65% | 47,567 | 214.9 | 1,162 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Maple Bow | 68.6 | 55.8 – 78.8 | 0.66 | 37% / 54% | 20,286 | 91.7 | 1,116 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Maple Bow | 83.1 | 67.8 – 95.2 | 0.3 | 37% / 54% | 24,693 | 111.6 | 1,098 Steel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Maple Bow | 45.4 | 37.1 – 52.4 | 0.77 | 18% / 68% | 34,900 | 157.7 | 1,144 Steel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Maple Bow | 39.9 | 32.5 – 45.9 | 1.13 | 29% / 72% | 64,583 | 291.8 | 1,151 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Maple Bow | 28.2 | 23 – 32.5 | 1.59 | 21% / 73% | 46,106 | 208.3 | 1,166 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Maple Bow | 67.5 | 54.8 – 77.5 | 0.52 | 31% / 62% | 31,670 | 143.1 | 1,118 Steel Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Maple Bow | 18.2 | 14.9 – 21.1 | 2.47 | 17% / 65% | 70,007 | 316.3 | 1,178 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Maple Bow | 21.5 | 17.5 – 24.8 | 1.63 | 18% / 63% | 45,513 | 205.6 | 1,174 Steel Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Maple Bow | 12.1 | 9.8 – 13.9 | 3.73 | 13% / 68% | 67,291 | 304 | 1,185 Steel Arrows | 3 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Maple Bow | 24 | 19.6 – 27.7 | 1.88 | 23% / 73% | 83,678 | 378.1 | 1,171 Steel Arrows | 0.23 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Maple Bow | 14.1 | 11.5 – 16.3 | 2.49 | 14% / 68% | 64,382 | 290.9 | 1,183 Steel Arrows | 4.76 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Maple Bow | 18.5 | 15.1 – 21.4 | 2.43 | 19% / 73% | 48,279 | 218.1 | 1,177 Steel Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Maple Bow | 7.5 | 6.1 – 8.7 | 6.01 | 1% / 82% | 91,207 | 412.1 | 1,191 Steel Arrows | 15.73 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 440.1 | 332.5 – 557 | 0.03 | 89% / 11% | 35 | 0.2 | 2,406 Air Rune, 1,203 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 414.6 | 315.8 – 520.5 | 0.04 | 85% / 16% | 233 | 1.1 | 2,519 Air Rune, 1,260 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 428 | 325.2 – 540 | 0.04 | 85% / 6% | 69 | 0.3 | 2,460 Air Rune, 1,230 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 366.8 | 283.8 – 451.4 | 0.04 | 85% / 17% | 167 | 0.8 | 2,732 Air Rune, 1,366 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 325.4 | 254 – 392.1 | 0.05 | 78% / 23% | 505 | 2.3 | 2,916 Air Rune, 1,458 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 349.1 | 269.4 – 426.5 | 0.04 | 85% / 2% | 281 | 1.3 | 2,811 Air Rune, 1,406 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 275 | 218.9 – 325.2 | 0.06 | 74% / 13% | 531 | 2.4 | 3,140 Air Rune, 1,570 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 337 | 260.9 – 408.9 | 0.07 | 79% / 31% | 1,625 | 7.3 | 2,865 Air Rune, 1,432 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 280.3 | 223.9 – 330.9 | 0.05 | 8% / 28% | 984 | 4.5 | 3,117 Air Rune, 1,558 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Air Battlestaff + Water Bolt | 141.3 | 116 – 161.7 | 0.18 | 41% / 56% | 7,210 | 32.6 | 2,801 Water Rune, 934 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Air Battlestaff + Air Blast | 234.6 | 190.7 – 273.2 | 0.06 | 7% / 36% | 2,698 | 12.2 | 3,320 Air Rune, 1,660 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 178.3 | 147.5 – 203.9 | 0.14 | 48% / 24% | 2,991 | 13.5 | 3,570 Air Rune, 1,785 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Air Battlestaff + Water Bolt | 76.5 | 62.3 – 87.8 | 0.2 | 36% / 31% | 7,270 | 32.9 | 3,018 Water Rune, 1,006 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 66.1 | 53.7 – 76 | 0.38 | 23% / 74% | 31,849 | 143.9 | 4,070 Air Rune, 2,035 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 31.5 | 25.7 – 36.3 | 1.43 | 14% / 72% | 49,760 | 224.8 | 4,223 Air Rune, 2,112 Chaos Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Air Battlestaff + Air Blast | 135.7 | 111.3 – 155.2 | 0.26 | 45% / 61% | 21,023 | 95 | 3,760 Air Rune, 1,880 Chaos Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 17.5 | 14.3 – 20.3 | 2.57 | 1% / 78% | 63,542 | 287.1 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 41 | 33.4 – 47.2 | 1.1 | 21% / 47% | 20,030 | 90.5 | 4,181 Air Rune, 2,091 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 50.4 | 41.1 – 58.1 | 0.5 | 21% / 47% | 24,528 | 110.8 | 4,140 Air Rune, 2,070 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Air Battlestaff + Air Blast | 25.2 | 20.6 – 29.1 | 1.39 | 1% / 8% | 45,244 | 204.4 | 4,251 Air Rune, 2,126 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 17.4 | 14.2 – 20.1 | 2.59 | 12% / 82% | 80,728 | 364.8 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 13.8 | 11.3 – 16 | 3.26 | 1% / 82% | 56,490 | 255.2 | 4,302 Air Rune, 2,151 Chaos Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Air Battlestaff + Air Blast | 46.5 | 37.9 – 53.6 | 0.75 | 18% / 57% | 31,756 | 143.5 | 4,157 Air Rune, 2,078 Chaos Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 30.7 | 25 – 35.4 | 1.47 | 22% / 74% | 69,003 | 311.8 | 4,227 Air Rune, 2,114 Chaos Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Air Battlestaff + Air Blast | 61.6 | 50 – 70.9 | 0.57 | 39% / 73% | 44,671 | 201.8 | 4,089 Air Rune, 2,045 Chaos Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 24 | 19.6 – 27.7 | 1.88 | 19% / 76% | 66,481 | 300.4 | 4,257 Air Rune, 2,128 Chaos Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 10.3 | 8.4 – 11.9 | 4.37 | 1% / 7% | 86,066 | 388.9 | 4,318 Air Rune, 2,159 Chaos Rune | 2.76 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Air Battlestaff + Air Blast | 31.9 | 26 – 36.7 | 1.1 | 21% / 76% | 63,648 | 287.6 | 4,222 Air Rune, 2,111 Chaos Rune | 0.17 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 10.4 | 8.4 – 12 | 4.34 | 1% / 7% | 48,998 | 221.4 | 4,318 Air Rune, 2,159 Chaos Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 4.3 | 3.5 – 4.9 | 10.55 | 6% / 88% | 102,906 | 464.9 | 4,345 Air Rune, 2,172 Chaos Rune | 25.98 | Toxic Bog |
| Golbin | 1 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 462.7 | 347.3 – 593.8 | 0.03 | 88% / 11% | 31 | 0.1 | 2,818 Air Rune, 1,409 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 442 | 333.5 – 562.8 | 0.03 | 83% / 15% | 206 | 0.9 | 2,930 Air Rune, 1,465 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 452.3 | 340 – 579.4 | 0.03 | 81% / 6% | 62 | 0.3 | 2,874 Air Rune, 1,437 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 399.7 | 304.9 – 500.3 | 0.04 | 84% / 16% | 147 | 0.7 | 3,160 Air Rune, 1,580 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 335.4 | 260 – 406.5 | 0.04 | 74% / 22% | 462 | 2.1 | 3,510 Air Rune, 1,755 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 347.6 | 268.2 – 424.3 | 0.04 | 78% / 19% | 261 | 1.2 | 3,444 Air Rune, 1,722 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 259.1 | 207.9 – 304.1 | 0.06 | 64% / 12% | 504 | 2.3 | 3,925 Air Rune, 1,962 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Water Battlewand + Air Blast | 311.9 | 245.8 – 373.4 | 0.08 | 65% / 28% | 1,568 | 7.1 | 3,638 Air Rune, 1,819 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 258.5 | 207.5 – 303.4 | 0.06 | 68% / 26% | 943 | 4.3 | 3,928 Air Rune, 1,964 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Battlewand + Water Bolt | 124 | 101.3 – 141.6 | 0.2 | 33% / 53% | 6,960 | 31.4 | 3,494 Water Rune, 1,165 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Battlewand + Air Blast | 242.6 | 196.6 – 284.1 | 0.06 | 71% / 33% | 2,479 | 11.2 | 4,014 Air Rune, 2,007 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Water Battlewand + Air Blast | 134 | 109.8 – 152.9 | 0.19 | 33% / 22% | 2,931 | 13.2 | 4,605 Air Rune, 2,302 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Battlewand + Water Bolt | 55.9 | 45.5 – 64.3 | 0.27 | 24% / 29% | 6,904 | 31.2 | 3,772 Water Rune, 1,257 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Water Battlewand + Air Blast | 49.6 | 40.5 – 57.2 | 0.5 | 16% / 73% | 31,750 | 143.5 | 5,064 Air Rune, 2,532 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Water Battlewand + Air Blast | 27.2 | 22.2 – 31.4 | 1.65 | 12% / 71% | 48,800 | 220.5 | 5,185 Air Rune, 2,593 Chaos Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 161.5 | 132.9 – 184.9 | 0.22 | 51% / 58% | 19,517 | 88.2 | 4,455 Air Rune, 2,228 Chaos Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Water Battlewand + Air Blast | 14.8 | 12.1 – 17.1 | 3.04 | 9% / 77% | 62,692 | 283.3 | 5,253 Air Rune, 2,626 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Water Battlewand + Air Blast | 28.5 | 23.3 – 32.9 | 1.58 | 14% / 44% | 18,846 | 85.2 | 5,178 Air Rune, 2,589 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Water Battlewand + Air Blast | 35.6 | 29 – 41 | 0.7 | 14% / 44% | 23,137 | 104.5 | 5,140 Air Rune, 2,570 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 22.2 | 18.1 – 25.6 | 1.58 | 9% / 79% | 44,744 | 202.2 | 5,213 Air Rune, 2,606 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Water Battlewand + Air Blast | 12.2 | 10 – 14.1 | 3.69 | 9% / 81% | 80,229 | 362.5 | 5,267 Air Rune, 2,634 Chaos Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Water Battlewand + Air Blast | 11.3 | 9.2 – 13.1 | 3.97 | 8% / 81% | 55,978 | 252.9 | 5,272 Air Rune, 2,636 Chaos Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 33.4 | 27.2 – 38.5 | 1.05 | 12% / 54% | 30,568 | 138.1 | 5,152 Air Rune, 2,576 Chaos Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Water Battlewand + Air Blast | 37.8 | 30.8 – 43.4 | 1.19 | 27% / 72% | 67,029 | 302.9 | 5,128 Air Rune, 2,564 Chaos Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 29.3 | 23.9 – 33.7 | 1.2 | 18% / 72% | 45,202 | 204.2 | 5,174 Air Rune, 2,587 Chaos Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Water Battlewand + Air Blast | 29.7 | 24.2 – 34.2 | 1.51 | 24% / 75% | 64,849 | 293 | 5,172 Air Rune, 2,586 Chaos Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Water Battlewand + Air Blast | 6.9 | 5.6 – 8 | 6.5 | 7% / 68% | 83,983 | 379.5 | 5,296 Air Rune, 2,648 Chaos Rune | 2.69 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 38.9 | 31.7 – 44.8 | 0.9 | 26% / 75% | 62,014 | 280.2 | 5,122 Air Rune, 2,561 Chaos Rune | 0.17 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Water Battlewand + Air Blast | 6.8 | 5.5 – 7.9 | 6.62 | 7% / 68% | 47,816 | 216 | 5,296 Air Rune, 2,648 Chaos Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Water Battlewand + Air Blast | 3.4 | 2.8 – 3.9 | 13.22 | 5% / 87% | 102,356 | 462.5 | 5,315 Air Rune, 2,657 Chaos Rune | 25.84 | Toxic Bog |

### Mốc 40

315 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Mithril Spear | 457.2 | 342.7 – 584 | 0.03 | 91% / 4% | 29 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Mithril Spear | 470.3 | 352.6 – 603.8 | 0.03 | 91% / 5% | 18 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Mithril Spear | 449.1 | 337.7 – 571.9 | 0.03 | 89% / 36% | 542 | 2.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Mithril Spear | 405.6 | 309.4 – 504.2 | 0.04 | 88% / 6% | 110 | 0.5 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Mithril Spear | 409.8 | 312.4 – 508.6 | 0.04 | 9% / 7% | 48 | 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Mithril Spear | 364.5 | 281.9 – 446.8 | 0.04 | 86% / 8% | 141 | 0.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Mithril Spear | 323.2 | 252.7 – 389.1 | 0.05 | 82% / 64% | 2,835 | 12.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Mithril Spear | 349.1 | 269.4 – 426.5 | 0.07 | 77% / 12% | 648 | 2.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Mithril Spear | 313.5 | 246.8 – 375.6 | 0.05 | 8% / 1% | 364 | 1.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Mithril Spear | 351.7 | 271.6 – 430.3 | 0.07 | 83% / 18% | 974 | 4.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Mithril Spear | 302.4 | 240 – 359.8 | 0.05 | 83% / 13% | 889 | 4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Mithril Spear | 258.1 | 207.3 – 303.1 | 0.1 | 67% / 78% | 9,186 | 41.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Mithril Spear | 152.3 | 125 – 174.3 | 0.1 | 57% / 82% | 17,772 | 80.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Mithril Spear | 262 | 210.5 – 307.4 | 0.1 | 76% / 34% | 7,667 | 34.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Mithril Spear | 199 | 163.4 – 229.3 | 0.23 | 7% / 32% | 12,438 | 56.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Mithril Spear | 203.1 | 166.4 – 234.5 | 0.17 | 61% / 24% | 7,589 | 34.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Mithril Spear | 125.5 | 102.6 – 143.2 | 0.36 | 55% / 43% | 22,462 | 101.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Mithril Spear | 78.2 | 63.8 – 89.8 | 0.58 | 35% / 87% | 34,888 | 157.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Mithril Spear | 92.7 | 75.6 – 106 | 0.27 | 35% / 87% | 42,458 | 191.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Mithril Spear | 171.6 | 141.7 – 196.1 | 0.2 | 54% / 48% | 17,285 | 78.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Mithril Spear | 126.7 | 103.7 – 144.7 | 0.35 | 64% / 54% | 35,671 | 161.2 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Mithril Spear | 116.2 | 94.8 – 132.8 | 0.39 | 61% / 56% | 26,426 | 119.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Mithril Spear | 78.2 | 63.8 – 89.8 | 0.45 | 29% / 88% | 46,955 | 212.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Mithril Spear | 54.8 | 44.7 – 63 | 0.82 | 33% / 4% | 35,308 | 159.5 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Mithril Spear | 58.2 | 47.3 – 67 | 0.6 | 3% / 4% | 24,133 | 109 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Mithril Spear | 72.4 | 58.9 – 83.1 | 0.62 | 49% / 43% | 34,754 | 157 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Mithril Spear | 21.1 | 17.2 – 24.3 | 2.14 | 16% / 9% | 108,790 | 491.5 |  | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Mithril Spear | 80.9 | 66 – 92.9 | 0.43 | 52% / 44% | 33,544 | 151.6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Mithril Spear | 20.8 | 17 – 24.1 | 2.16 | 17% / 9% | 62,127 | 280.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Mithril Spear | 37.3 | 30.4 – 42.9 | 1.21 | 32% / 72% | 67,552 | 305.2 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Mithril Spear | 55.8 | 45.5 – 64.2 | 0.99 | 45% / 49% | 38,638 | 174.6 |  | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Stab | Mithril Spear | 49.4 | 40.4 – 57 | 1.11 | 45% / 69% | 68,804 | 310.9 |  | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Stab | Mithril Spear | 37.3 | 30.4 – 42.9 | 1.47 | 39% / 55% | 63,882 | 288.6 |  | 0.02 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Stab | Mithril Spear | 2.9 | 2.6 – 50.8 | 18.9 | 54% / 76% | 76,184 | 344.2 |  | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Mithril Spear | 22.3 | 18.2 – 25.8 | 2.46 | 3% / 62% | 96,832 | 437.5 |  | 21.99 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Slash | Mithril Spear | 455.1 | 342 – 580.2 | 0.03 | 9% / 4% | 29 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Mithril Spear | 469.9 | 352.3 – 603.8 | 0.03 | 91% / 5% | 18 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Mithril Spear | 447 | 336.3 – 569.1 | 0.03 | 88% / 36% | 544 | 2.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Mithril Spear | 401.5 | 306.5 – 500.5 | 0.04 | 87% / 6% | 111 | 0.5 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Mithril Spear | 408.3 | 311.3 – 506.9 | 0.04 | 89% / 7% | 49 | 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Mithril Spear | 368.6 | 285.3 – 452.2 | 0.04 | 87% / 8% | 140 | 0.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Mithril Spear | 314.7 | 247.6 – 377.2 | 0.05 | 79% / 64% | 2,872 | 13 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Mithril Spear | 356.5 | 275.4 – 437.4 | 0.07 | 8% / 12% | 641 | 2.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Mithril Spear | 322.1 | 252 – 387.4 | 0.05 | 84% / 1% | 360 | 1.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Mithril Spear | 349.4 | 269.7 – 426.9 | 0.07 | 83% / 18% | 978 | 4.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Mithril Spear | 281.4 | 225 – 332.4 | 0.05 | 75% / 13% | 917 | 4.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Mithril Spear | 236.2 | 191.7 – 275.4 | 0.11 | 59% / 78% | 9,465 | 42.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Mithril Spear | 145.3 | 119.5 – 166.3 | 0.1 | 54% / 82% | 17,923 | 81 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Mithril Spear | 250.8 | 202.2 – 294.9 | 0.1 | 72% / 34% | 7,786 | 35.2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Mithril Spear | 196.8 | 161.9 – 226.6 | 0.23 | 69% / 32% | 12,473 | 56.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Mithril Spear | 180.4 | 149 – 206.4 | 0.19 | 53% / 24% | 7,810 | 35.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Mithril Spear | 140.3 | 115.2 – 160.6 | 0.32 | 62% / 43% | 22,072 | 99.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Mithril Spear | 62.4 | 50.6 – 71.7 | 0.72 | 28% / 87% | 35,500 | 160.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Mithril Spear | 74.1 | 60.3 – 85.1 | 0.34 | 28% / 87% | 43,344 | 195.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Mithril Spear | 190.4 | 156.5 – 218.7 | 0.18 | 61% / 48% | 16,883 | 76.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Mithril Spear | 113.1 | 92.2 – 129.4 | 0.4 | 56% / 54% | 36,239 | 163.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Mithril Spear | 113.8 | 92.8 – 130.2 | 0.4 | 59% / 56% | 26,499 | 119.7 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Mithril Spear | 62.5 | 50.7 – 71.9 | 0.56 | 23% / 88% | 47,769 | 215.8 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Mithril Spear | 43.7 | 35.6 – 50.4 | 1.03 | 26% / 4% | 35,731 | 161.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Mithril Spear | 73.3 | 59.7 – 84.2 | 0.48 | 39% / 4% | 23,736 | 107.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Mithril Spear | 37.4 | 30.5 – 43 | 1.2 | 24% / 43% | 36,090 | 163.1 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Mithril Spear | 19.7 | 16.1 – 22.8 | 2.28 | 15% / 9% | 108,942 | 492.2 |  | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Mithril Spear | 43.3 | 35.3 – 49.8 | 0.81 | 27% / 44% | 34,948 | 157.9 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Mithril Spear | 16.3 | 13.3 – 18.8 | 2.76 | 13% / 9% | 62,421 | 282 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Mithril Spear | 46.2 | 37.7 – 53.3 | 0.97 | 39% / 72% | 66,915 | 302.3 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Mithril Spear | 28.9 | 23.5 – 33.2 | 1.91 | 22% / 49% | 39,763 | 179.7 |  | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Slash | Mithril Spear | 47.9 | 39.1 – 55.2 | 1.15 | 44% / 69% | 68,921 | 311.4 |  | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Slash | Mithril Spear | 18.9 | 15.4 – 21.9 | 2.91 | 19% / 55% | 65,128 | 294.3 |  | 0.02 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Slash | Mithril Spear | 2.4 | 2.1 – 42.1 | 23.11 | 44% / 76% | 76,225 | 344.4 |  | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Mithril Spear | 11 | 9 – 12.7 | 5 | 15% / 62% | 97,974 | 442.7 |  | 22.25 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Crush | Mithril Mallet | 426.6 | 324.2 – 533.2 | 0.04 | 91% / 4% | 31 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Mithril Mallet | 432.5 | 328.3 – 542.4 | 0.04 | 91% / 5% | 20 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Mithril Mallet | 419.8 | 319.4 – 523.7 | 0.04 | 89% / 36% | 572 | 2.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Mithril Mallet | 389.1 | 297 – 478.3 | 0.04 | 89% / 6% | 114 | 0.5 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Mithril Mallet | 391.4 | 298.7 – 481.6 | 0.04 | 9% / 7% | 50 | 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Mithril Mallet | 355.1 | 274.3 – 433.4 | 0.04 | 86% / 8% | 144 | 0.7 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Mithril Mallet | 313.6 | 246.8 – 375.6 | 0.05 | 85% / 64% | 2,877 | 13 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Mithril Mallet | 353.6 | 273.1 – 433.1 | 0.07 | 84% / 12% | 644 | 2.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Mithril Mallet | 304.4 | 241.2 – 362.7 | 0.05 | 81% / 1% | 369 | 1.7 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Mithril Mallet | 332.9 | 258.5 – 402.9 | 0.07 | 83% / 18% | 1,003 | 4.5 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Mithril Mallet | 271 | 215.8 – 320 | 0.06 | 77% / 13% | 930 | 4.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Mithril Mallet | 278.6 | 222.3 – 329.2 | 0.09 | 75% / 78% | 8,926 | 40.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Mithril Mallet | 149.4 | 122.6 – 171 | 0.1 | 57% / 82% | 17,834 | 80.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Mithril Mallet | 246.7 | 199.4 – 289.8 | 0.1 | 75% / 34% | 7,831 | 35.4 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Mithril Mallet | 189.2 | 155.5 – 217.2 | 0.24 | 69% / 32% | 12,593 | 56.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Mithril Mallet | 219.3 | 179.8 – 254.2 | 0.16 | 7% / 24% | 7,431 | 33.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Mithril Mallet | 122.5 | 100.1 – 139.9 | 0.37 | 55% / 43% | 22,539 | 101.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Mithril Mallet | 110.2 | 89.7 – 126.1 | 0.41 | 54% / 87% | 33,652 | 152.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Mithril Mallet | 134.3 | 110.1 – 153.4 | 0.19 | 54% / 87% | 40,465 | 182.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Mithril Mallet | 163.3 | 134.4 – 186.8 | 0.21 | 54% / 48% | 17,462 | 78.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Mithril Mallet | 119.2 | 97.2 – 136.2 | 0.38 | 62% / 54% | 35,987 | 162.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Mithril Mallet | 109.6 | 89.3 – 125.5 | 0.41 | 58% / 56% | 26,627 | 120.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Mithril Mallet | 111.6 | 91 – 127.7 | 0.31 | 45% / 88% | 45,216 | 204.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Mithril Mallet | 74.6 | 60.7 – 85.7 | 0.6 | 47% / 4% | 34,553 | 156.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Mithril Mallet | 106.1 | 86.6 – 121.5 | 0.33 | 57% / 4% | 22,879 | 103.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Mithril Mallet | 39.9 | 32.5 – 45.9 | 1.13 | 26% / 43% | 35,995 | 162.6 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Mithril Mallet | 21 | 17.2 – 24.3 | 2.14 | 16% / 9% | 108,794 | 491.6 |  | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Mithril Mallet | 45 | 36.7 – 51.9 | 0.78 | 28% / 44% | 34,883 | 157.6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Mithril Mallet | 32.8 | 26.7 – 37.7 | 1.37 | 28% / 9% | 61,356 | 277.2 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Mithril Mallet | 37.1 | 30.2 – 42.7 | 1.21 | 32% / 72% | 67,570 | 305.3 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Mithril Mallet | 29.9 | 24.4 – 34.4 | 1.84 | 24% / 49% | 39,720 | 179.5 |  | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Crush | Mithril Mallet | 45.7 | 37.3 – 52.7 | 1.2 | 42% / 69% | 69,080 | 312.1 |  | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Crush | Mithril Mallet | 19.7 | 16.1 – 22.7 | 2.79 | 2% / 55% | 65,077 | 294 |  | 0.02 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Crush | Mithril Mallet | 5.6 | 4.9 – 47.5 | 9.89 | 51% / 76% | 75,977 | 343.3 |  | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Mithril Mallet | 11.6 | 9.5 – 13.4 | 4.74 | 16% / 62% | 97,914 | 442.4 |  | 22.24 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Block | Mithril 2H Sword | 447.8 | 336.8 – 567.3 | 0.03 | 91% / 4% | 28 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Mithril 2H Sword | 443.1 | 334.1 – 559.1 | 0.03 | 91% / 5% | 18 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Mithril 2H Sword | 430.2 | 326.8 – 541.8 | 0.04 | 89% / 34% | 529 | 2.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Mithril 2H Sword | 404.5 | 308.6 – 500.8 | 0.04 | 9% / 6% | 104 | 0.5 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Mithril 2H Sword | 400.4 | 305.6 – 494.4 | 0.04 | 9% / 7% | 46 | 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Mithril 2H Sword | 366.1 | 283.2 – 450.8 | 0.04 | 85% / 7% | 133 | 0.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Mithril 2H Sword | 315.1 | 247.8 – 377.8 | 0.05 | 81% / 62% | 2,787 | 12.6 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Mithril 2H Sword | 341.1 | 263.4 – 414.9 | 0.07 | 8% / 11% | 619 | 2.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Mithril 2H Sword | 303.9 | 240.9 – 362.5 | 0.05 | 78% / 1% | 348 | 1.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Mithril 2H Sword | 354.8 | 274.1 – 434.9 | 0.07 | 83% / 17% | 914 | 4.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Mithril 2H Sword | 278.9 | 222.6 – 329.5 | 0.05 | 77% / 12% | 867 | 3.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Mithril 2H Sword | 245.8 | 198.8 – 288.5 | 0.1 | 64% / 77% | 9,225 | 41.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Mithril 2H Sword | 144.4 | 118.7 – 165.3 | 0.1 | 54% / 81% | 17,768 | 80.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Mithril 2H Sword | 243.5 | 197.2 – 285.3 | 0.1 | 72% / 32% | 7,411 | 33.5 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Mithril 2H Sword | 187.9 | 154.5 – 215.5 | 0.24 | 69% / 3% | 11,887 | 53.7 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Mithril 2H Sword | 229.4 | 187.2 – 266.4 | 0.15 | 74% / 23% | 6,909 | 31.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Mithril 2H Sword | 136.5 | 112 – 156.2 | 0.33 | 61% / 4% | 20,892 | 94.4 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Mithril 2H Sword | 70.5 | 57.3 – 80.9 | 0.64 | 32% / 86% | 34,987 | 158.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Mithril 2H Sword | 85.9 | 70.2 – 98.4 | 0.29 | 32% / 86% | 42,538 | 192.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Mithril 2H Sword | 182.5 | 150.6 – 208.9 | 0.19 | 6% / 45% | 16,068 | 72.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Mithril 2H Sword | 110.3 | 89.9 – 126.3 | 0.41 | 56% / 52% | 34,692 | 156.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Mithril 2H Sword | 109.9 | 89.5 – 125.7 | 0.41 | 58% / 53% | 25,480 | 115.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Mithril 2H Sword | 69.7 | 56.6 – 80 | 0.5 | 27% / 88% | 47,190 | 213.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Mithril 2H Sword | 87.3 | 71.3 – 100 | 0.52 | 54% / 38% | 32,104 | 145.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Mithril 2H Sword | 67.7 | 55 – 77.8 | 0.52 | 36% / 38% | 22,506 | 101.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Mithril 2H Sword | 41.4 | 33.7 – 47.6 | 1.09 | 27% / 41% | 33,866 | 153 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Mithril 2H Sword | 19.1 | 15.6 – 22 | 2.36 | 15% / 9% | 108,687 | 491.1 |  | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Mithril 2H Sword | 48.2 | 39.4 – 55.6 | 0.73 | 3% / 41% | 32,757 | 148 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Mithril 2H Sword | 18.8 | 15.3 – 21.7 | 2.4 | 16% / 9% | 62,082 | 280.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Mithril 2H Sword | 43 | 35.1 – 49.5 | 1.05 | 37% / 71% | 65,860 | 297.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Mithril 2H Sword | 32 | 26.1 – 36.8 | 1.72 | 25% / 46% | 37,409 | 169 |  | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Block | Mithril 2H Sword | 45 | 36.8 – 51.9 | 1.22 | 42% / 67% | 67,557 | 305.2 |  | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Block | Mithril 2H Sword | 21.1 | 17.3 – 24.4 | 2.6 | 22% / 52% | 62,087 | 280.5 |  | 0.02 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Block | Mithril 2H Sword | 3.1 | 2.7 – 41.9 | 17.9 | 45% / 75% | 75,022 | 339 |  | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Mithril 2H Sword | 12.2 | 10 – 14.2 | 4.5 | 17% / 6% | 94,765 | 428.2 |  | 21.52 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Accurate | Yew Bow | 445 | 335.1 – 562.4 | 0.03 | 9% / 6% | 68 | 0.3 | 656 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Yew Bow | 453.6 | 340.9 – 578.6 | 0.03 | 89% / 6% | 58 | 0.3 | 645 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Yew Bow | 458.3 | 344.2 – 586 | 0.03 | 89% / 5% | 27 | 0.1 | 639 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Yew Bow | 373.1 | 288.5 – 458.8 | 0.04 | 87% / 9% | 245 | 1.1 | 744 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Yew Bow | 379.9 | 292.9 – 468.8 | 0.04 | 87% / 1% | 133 | 0.6 | 735 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Yew Bow | 340.1 | 262.8 – 412.3 | 0.04 | 87% / 11% | 304 | 1.4 | 784 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Yew Bow | 336.8 | 260.8 – 408.5 | 0.04 | 84% / 1% | 207 | 0.9 | 788 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Yew Bow | 305.2 | 241.7 – 364.3 | 0.08 | 74% / 16% | 1,173 | 5.3 | 827 Mithril Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Yew Bow | 270.1 | 215.2 – 317.6 | 0.06 | 82% / 15% | 732 | 3.3 | 870 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Yew Bow | 291.9 | 233.4 – 346.3 | 0.09 | 74% / 24% | 1,816 | 8.2 | 843 Mithril Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Yew Bow | 225 | 184 – 260.9 | 0.07 | 71% / 18% | 1,742 | 7.9 | 925 Mithril Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Yew Bow | 289.3 | 231.8 – 342.9 | 0.09 | 75% / 2% | 1,457 | 6.6 | 846 Mithril Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Yew Bow | 187.5 | 154.2 – 215 | 0.08 | 71% / 25% | 3,919 | 17.7 | 971 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Yew Bow | 173.9 | 143.7 – 198.8 | 0.14 | 58% / 46% | 13,879 | 62.7 | 987 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Yew Bow | 108.8 | 88.7 – 124.6 | 0.41 | 44% / 42% | 20,997 | 94.9 | 1,067 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Yew Bow | 167.6 | 138.2 – 191.5 | 0.21 | 59% / 36% | 12,983 | 58.7 | 995 Mithril Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Yew Bow | 60.1 | 48.8 – 69.1 | 0.75 | 29% / 53% | 34,028 | 153.8 | 1,126 Mithril Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Yew Bow | 122.4 | 100 – 139.8 | 0.37 | 56% / 4% | 12,152 | 54.9 | 1,050 Mithril Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Yew Bow | 143.8 | 118.1 – 164.5 | 0.17 | 56% / 4% | 14,658 | 66.2 | 1,024 Mithril Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Yew Bow | 85.5 | 69.8 – 97.9 | 0.41 | 29% / 58% | 25,636 | 115.8 | 1,095 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Yew Bow | 57.5 | 46.8 – 66.2 | 0.78 | 34% / 65% | 51,523 | 232.8 | 1,130 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Yew Bow | 51.3 | 41.9 – 59.2 | 0.88 | 31% / 65% | 36,356 | 164.3 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Yew Bow | 126.2 | 103.2 – 144.1 | 0.28 | 48% / 5% | 20,968 | 94.7 | 1,046 Mithril Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Yew Bow | 41.6 | 34 – 48 | 1.08 | 31% / 56% | 54,684 | 247.1 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Yew Bow | 37.7 | 30.7 – 43.4 | 0.93 | 25% / 53% | 35,020 | 158.2 | 1,154 Mithril Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Yew Bow | 22.5 | 18.4 – 26 | 2 | 19% / 58% | 53,389 | 241.2 | 1,172 Mithril Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Yew Bow | 41.8 | 34 – 48.1 | 1.08 | 32% / 64% | 65,456 | 295.8 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Yew Bow | 26.6 | 21.7 – 30.7 | 1.31 | 21% / 59% | 51,283 | 231.7 | 1,167 Mithril Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Yew Bow | 38.1 | 31 – 43.8 | 1.18 | 31% / 65% | 37,766 | 170.6 | 1,153 Mithril Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Yew Bow | 15.5 | 12.7 – 18 | 2.9 | 16% / 77% | 78,811 | 356.1 | 1,181 Mithril Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Yew Bow | 17.5 | 14.3 – 20.2 | 3.15 | 18% / 63% | 54,682 | 247.1 | 1,179 Mithril Arrows | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Accurate | Yew Bow | 18.5 | 15.1 – 21.4 | 2.98 | 21% / 75% | 82,386 | 372.2 | 1,177 Mithril Arrows | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Accurate | Yew Bow | 11.2 | 9.1 – 12.9 | 4.92 | 15% / 67% | 84,648 | 382.5 | 1,186 Mithril Arrows | 0.88 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Accurate | Yew Bow | — | 0 – 20.8 | ∞ | 27% / 81% |  |  | 0 Mithril Arrows | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Yew Bow | 6.5 | 5.3 – 7.5 | 8.46 | 12% / 72% | 119,377 | 539.4 | 1,192 Mithril Arrows | 35.01 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 412.3 | 314.1 – 512.3 | 0.04 | 9% / 6% | 73 | 0.3 | 580 Ruby Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 419.9 | 319.5 – 523.5 | 0.04 | 9% / 6% | 61 | 0.3 | 572 Ruby Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 423.4 | 322 – 529.6 | 0.04 | 89% / 5% | 29 | 0.1 | 568 Ruby Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 348.3 | 268.8 – 425.2 | 0.04 | 86% / 9% | 255 | 1.1 | 645 Ruby Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 357.3 | 276.1 – 436.7 | 0.04 | 86% / 1% | 138 | 0.6 | 636 Ruby Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 322.3 | 252.2 – 387.8 | 0.05 | 84% / 11% | 313 | 1.4 | 671 Ruby Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 334.7 | 259.6 – 405.5 | 0.04 | 86% / 1% | 207 | 0.9 | 659 Ruby Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Mithril 2H Crossbow | 313.3 | 246.7 – 375.3 | 0.08 | 81% / 16% | 1,159 | 5.2 | 681 Ruby Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 258.3 | 207.4 – 303.2 | 0.06 | 78% / 15% | 744 | 3.4 | 737 Ruby Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Mithril 2H Crossbow | 272.6 | 216.8 – 322.2 | 0.09 | 69% / 24% | 1,867 | 8.4 | 722 Ruby Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 235.9 | 191.6 – 275.1 | 0.06 | 77% / 18% | 1,717 | 7.8 | 760 Ruby Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Mithril 2H Crossbow | 294.5 | 235.1 – 349.8 | 0.09 | 79% / 2% | 1,446 | 6.5 | 700 Ruby Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Mithril 2H Crossbow | 183.5 | 151.2 – 210.1 | 0.08 | 69% / 25% | 3,938 | 17.8 | 813 Ruby Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Mithril 2H Crossbow | 172.6 | 142.5 – 197.2 | 0.14 | 56% / 46% | 13,903 | 62.8 | 824 Ruby Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Mithril 2H Crossbow | 88.8 | 72.6 – 101.8 | 0.51 | 34% / 42% | 21,479 | 97 | 910 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 135.8 | 111.4 – 155.3 | 0.26 | 46% / 36% | 13,490 | 61 | 862 Ruby Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Mithril 2H Crossbow | 77.7 | 63.4 – 89.2 | 0.58 | 39% / 53% | 33,376 | 150.8 | 921 Ruby Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Mithril 2H Crossbow | 136 | 111.5 – 155.5 | 0.33 | 65% / 4% | 11,960 | 54 | 861 Ruby Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Mithril 2H Crossbow | 163 | 134.2 – 186.5 | 0.15 | 65% / 4% | 14,320 | 64.7 | 834 Ruby Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 104.7 | 85.3 – 119.9 | 0.33 | 38% / 58% | 25,087 | 113.3 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Mithril 2H Crossbow | 55.5 | 45.2 – 63.9 | 0.81 | 33% / 65% | 51,632 | 233.3 | 943 Ruby Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Mithril 2H Crossbow | 40.7 | 33.2 – 46.9 | 1.1 | 24% / 65% | 36,771 | 166.1 | 958 Ruby Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 150.3 | 123.2 – 171.9 | 0.23 | 59% / 5% | 20,377 | 92.1 | 847 Ruby Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Mithril 2H Crossbow | 29.4 | 23.9 – 33.8 | 1.53 | 22% / 56% | 55,400 | 250.3 | 970 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 62.7 | 50.9 – 72.1 | 0.56 | 42% / 53% | 34,093 | 154 | 936 Ruby Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Mithril 2H Crossbow | 35.1 | 28.6 – 40.3 | 1.28 | 29% / 58% | 52,688 | 238.1 | 964 Ruby Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Mithril 2H Crossbow | 37.2 | 30.3 – 42.8 | 1.21 | 28% / 64% | 65,773 | 297.2 | 962 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 40.3 | 32.8 – 46.3 | 0.87 | 32% / 59% | 50,550 | 228.4 | 959 Ruby Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Mithril 2H Crossbow | 52.3 | 42.7 – 60.2 | 0.86 | 42% / 65% | 37,196 | 168.1 | 947 Ruby Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Mithril 2H Crossbow | 20.9 | 17.1 – 24.2 | 2.15 | 22% / 77% | 78,372 | 354.1 | 979 Ruby Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Mithril 2H Crossbow | 26.9 | 22 – 31.1 | 2.04 | 27% / 63% | 54,143 | 244.6 | 972 Ruby Bolts | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Powerful | Mithril 2H Crossbow | 14.8 | 12.1 – 17.2 | 3.71 | 16% / 75% | 82,697 | 373.6 | 985 Ruby Bolts | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Powerful | Mithril 2H Crossbow | 17.8 | 14.6 – 20.6 | 3.08 | 23% / 67% | 84,067 | 379.8 | 982 Ruby Bolts | 0.88 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Powerful | Mithril 2H Crossbow | 0.6 | 0.5 – 20.1 | 95.43 | 26% / 81% | 86,163 | 389.3 | 999 Ruby Bolts | 0.05 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Mithril 2H Crossbow | 10.3 | 8.4 – 12 | 5.31 | 18% / 72% | 118,906 | 537.2 | 989 Ruby Bolts | 34.87 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Long-Range | Yew Bow | 444.1 | 334.6 – 561.9 | 0.03 | 9% / 6% | 65 | 0.3 | 657 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Yew Bow | 452.9 | 340.4 – 578.1 | 0.03 | 89% / 6% | 54 | 0.2 | 646 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Yew Bow | 459.1 | 344.7 – 587.3 | 0.03 | 9% / 5% | 25 | 0.1 | 638 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Yew Bow | 370.5 | 286.8 – 455.3 | 0.04 | 86% / 8% | 232 | 1.1 | 747 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Yew Bow | 379.7 | 292.7 – 468.5 | 0.04 | 86% / 9% | 125 | 0.6 | 736 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Yew Bow | 338 | 261.6 – 410.4 | 0.04 | 86% / 1% | 288 | 1.3 | 786 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Yew Bow | 335.4 | 260 – 406.6 | 0.04 | 84% / 1% | 195 | 0.9 | 790 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Yew Bow | 304.1 | 241 – 362.7 | 0.08 | 73% / 15% | 1,107 | 5 | 828 Mithril Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Yew Bow | 266 | 212.8 – 312.8 | 0.06 | 81% / 14% | 693 | 3.1 | 875 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Yew Bow | 289.6 | 231.9 – 343.2 | 0.09 | 73% / 22% | 1,717 | 7.8 | 846 Mithril Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Yew Bow | 221.4 | 181.3 – 256.6 | 0.07 | 69% / 17% | 1,649 | 7.5 | 929 Mithril Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Yew Bow | 284.9 | 228.3 – 337 | 0.09 | 74% / 19% | 1,382 | 6.2 | 852 Mithril Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Yew Bow | 188.3 | 154.8 – 216 | 0.08 | 71% / 24% | 3,689 | 16.7 | 970 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Yew Bow | 187.4 | 154.1 – 214.9 | 0.13 | 63% / 44% | 12,860 | 58.1 | 971 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Yew Bow | 103.5 | 84.2 – 118.6 | 0.43 | 41% / 39% | 19,907 | 89.9 | 1,073 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Yew Bow | 144.9 | 119.1 – 165.8 | 0.24 | 5% / 34% | 12,575 | 56.8 | 1,023 Mithril Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Yew Bow | 52.7 | 43 – 60.7 | 0.85 | 26% / 51% | 32,678 | 147.7 | 1,136 Mithril Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Yew Bow | 112.4 | 91.6 – 128.6 | 0.4 | 51% / 37% | 11,585 | 52.3 | 1,062 Mithril Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Yew Bow | 132.2 | 108.3 – 150.8 | 0.19 | 51% / 37% | 14,002 | 63.3 | 1,038 Mithril Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Yew Bow | 75.5 | 61.5 – 86.7 | 0.46 | 25% / 55% | 24,902 | 112.5 | 1,108 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Yew Bow | 67.5 | 54.8 – 77.5 | 0.67 | 41% / 63% | 49,557 | 223.9 | 1,117 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Yew Bow | 48.7 | 39.8 – 56.2 | 0.92 | 3% / 63% | 35,427 | 160.1 | 1,140 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Yew Bow | 113.6 | 92.6 – 129.9 | 0.31 | 43% / 47% | 20,099 | 90.8 | 1,061 Mithril Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Yew Bow | 31.9 | 26 – 36.7 | 1.41 | 24% / 54% | 52,939 | 239.2 | 1,161 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Yew Bow | 36.5 | 29.8 – 42 | 0.96 | 24% / 51% | 33,393 | 150.9 | 1,155 Mithril Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Yew Bow | 20.8 | 16.9 – 24 | 2.17 | 18% / 56% | 51,439 | 232.4 | 1,175 Mithril Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Yew Bow | 42.1 | 34.3 – 48.5 | 1.07 | 32% / 63% | 63,548 | 287.1 | 1,148 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Yew Bow | 24.6 | 20.1 – 28.4 | 1.42 | 19% / 56% | 49,462 | 223.5 | 1,170 Mithril Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Yew Bow | 32.9 | 26.9 – 37.9 | 1.37 | 27% / 63% | 36,894 | 166.7 | 1,160 Mithril Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Yew Bow | 13.5 | 11 – 15.6 | 3.33 | 14% / 76% | 77,860 | 351.8 | 1,184 Mithril Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Yew Bow | 16.1 | 13.2 – 18.6 | 3.42 | 16% / 61% | 53,063 | 239.8 | 1,180 Mithril Arrows | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Long-Range | Yew Bow | 17.5 | 14.3 – 20.2 | 3.15 | 2% / 74% | 81,147 | 366.6 | 1,179 Mithril Arrows | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Yew Bow | 10.3 | 8.4 – 11.9 | 5.35 | 14% / 65% | 82,558 | 373 | 1,187 Mithril Arrows | 0.86 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Yew Bow | — | 0 – 24.3 | ∞ | 32% / 8% |  |  | 0 Mithril Arrows | 0 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Yew Bow | 6 | 4.8 – 6.9 | 9.23 | 11% / 71% | 117,158 | 529.4 | 1,193 Mithril Arrows | 34.36 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 447.3 | 336.5 – 566.5 | 0.03 | 9% / 9% | 28 | 0.1 | 2,967 Air Rune, 593 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 430.8 | 327.2 – 543.9 | 0.04 | 87% / 13% | 180 | 0.8 | 3,059 Air Rune, 612 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 450.3 | 338.6 – 574.1 | 0.03 | 87% / 5% | 53 | 0.2 | 2,951 Air Rune, 590 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 402.8 | 307.3 – 502.3 | 0.04 | 87% / 13% | 125 | 0.6 | 3,215 Air Rune, 643 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 369.7 | 286.2 – 457.2 | 0.04 | 82% / 19% | 375 | 1.7 | 3,399 Air Rune, 680 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 377.6 | 291.4 – 465.4 | 0.04 | 87% / 16% | 213 | 1 | 3,355 Air Rune, 671 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 313.9 | 247.1 – 376.1 | 0.05 | 78% / 1% | 399 | 1.8 | 3,709 Air Rune, 742 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Water Battlestaff + Air Wave | 374.2 | 289.2 – 463.9 | 0.07 | 82% / 24% | 1,219 | 5.5 | 3,374 Air Rune, 675 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 324.7 | 253.6 – 391.2 | 0.05 | 83% / 22% | 734 | 3.3 | 3,649 Air Rune, 730 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Water Battlestaff + Water Blast | 211.5 | 173.3 – 245.1 | 0.12 | 51% / 46% | 5,423 | 24.5 | 3,423 Water Rune, 1,711 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Water Battlestaff + Air Wave | 287.8 | 230.8 – 340.9 | 0.05 | 75% / 28% | 1,994 | 9 | 3,854 Air Rune, 771 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Water Battlestaff + Air Wave | 240.4 | 194.8 – 281 | 0.1 | 58% / 19% | 2,197 | 9.9 | 4,118 Air Rune, 824 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Water Battlestaff + Water Blast | 120.7 | 98.5 – 137.8 | 0.12 | 45% / 25% | 5,504 | 24.9 | 3,827 Water Rune, 1,914 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Water Battlestaff + Air Wave | 98.2 | 79.8 – 112.3 | 0.26 | 29% / 69% | 28,601 | 129.2 | 4,909 Air Rune, 982 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 49.2 | 40.2 – 56.8 | 0.92 | 18% / 67% | 44,970 | 203.2 | 5,181 Air Rune, 1,036 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 189.6 | 155.7 – 217.6 | 0.18 | 55% / 52% | 16,903 | 76.4 | 4,400 Air Rune, 880 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 28.1 | 22.9 – 32.4 | 1.6 | 13% / 74% | 59,463 | 268.7 | 5,298 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 62.3 | 50.5 – 71.6 | 0.72 | 27% / 38% | 15,581 | 70.4 | 5,108 Air Rune, 1,022 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Water Battlestaff + Air Wave | 76.2 | 62 – 87.4 | 0.33 | 27% / 38% | 18,981 | 85.8 | 5,031 Air Rune, 1,006 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 40.6 | 33.1 – 46.8 | 0.86 | 13% / 76% | 42,409 | 191.6 | 5,228 Air Rune, 1,046 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 27.4 | 22.4 – 31.6 | 1.64 | 16% / 79% | 76,834 | 347.2 | 5,302 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 21.6 | 17.6 – 24.9 | 2.08 | 13% / 79% | 53,870 | 243.4 | 5,334 Air Rune, 1,067 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 67.2 | 54.6 – 77.2 | 0.52 | 22% / 47% | 25,806 | 116.6 | 5,081 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 47.3 | 38.6 – 54.6 | 0.95 | 27% / 69% | 62,971 | 284.5 | 5,191 Air Rune, 1,038 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 94.1 | 76.7 – 107.6 | 0.37 | 49% / 68% | 39,858 | 180.1 | 4,932 Air Rune, 986 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 37.2 | 30.3 – 42.8 | 1.21 | 24% / 71% | 61,484 | 277.8 | 5,248 Air Rune, 1,050 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 16.2 | 13.2 – 18.7 | 2.78 | 12% / 63% | 77,677 | 351 | 5,364 Air Rune, 1,073 Death Rune | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 49.1 | 40.1 – 56.6 | 0.71 | 26% / 72% | 58,666 | 265.1 | 5,182 Air Rune, 1,036 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 16.8 | 13.7 – 19.4 | 2.68 | 13% / 63% | 44,180 | 199.6 | 5,361 Air Rune, 1,072 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 7 | 5.7 – 8.1 | 6.46 | 7% / 86% | 100,496 | 454.1 | 5,416 Air Rune, 1,083 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Water Battlestaff + Air Wave | 28.8 | 23.5 – 33.2 | 1.91 | 22% / 74% | 61,676 | 278.7 | 5,294 Air Rune, 1,059 Death Rune | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Empowered | Water Battlestaff + Air Wave | 7.6 | 6.2 – 8.8 | 7.25 | 9% / 84% | 105,847 | 478.2 | 5,412 Air Rune, 1,082 Death Rune | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Empowered | Water Battlestaff + Air Wave | 19 | 15.6 – 22 | 2.89 | 19% / 77% | 93,703 | 423.4 | 5,349 Air Rune, 1,070 Death Rune | 0.06 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Empowered | Water Battlestaff + Air Wave | 0.4 | 0.3 – 11.3 | 150.11 | 13% / 88% | 103,566 | 467.9 | 5,452 Air Rune, 1,090 Death Rune | 6.32 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Water Battlestaff + Air Wave | 11 | 8.9 – 12.7 | 5.02 | 14% / 8% | 129,077 | 583.2 | 5,394 Air Rune, 1,079 Death Rune | 33.74 | Towering Divide |
| Golbin | 1 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 492.6 | 364.7 – 639.8 | 0.03 | 9% / 9% | 24 | 0.1 | 3,319 Air Rune, 664 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 464.3 | 348.4 – 597.2 | 0.03 | 87% / 12% | 160 | 0.7 | 3,511 Air Rune, 702 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 485.9 | 361.2 – 634.4 | 0.03 | 86% / 5% | 46 | 0.2 | 3,364 Air Rune, 673 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 434.4 | 329.4 – 549.6 | 0.04 | 87% / 13% | 111 | 0.5 | 3,714 Air Rune, 743 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 395.9 | 302.5 – 495.3 | 0.04 | 81% / 17% | 338 | 1.5 | 3,976 Air Rune, 795 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 397.3 | 303.3 – 497 | 0.04 | 84% / 15% | 194 | 0.9 | 3,966 Air Rune, 793 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 332.1 | 258.1 – 401.8 | 0.04 | 74% / 9% | 366 | 1.6 | 4,410 Air Rune, 882 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Mystic Water Wand + Air Wave | 381.1 | 293.6 – 474.3 | 0.07 | 75% / 23% | 1,136 | 5.1 | 4,077 Air Rune, 815 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 328.8 | 256.1 – 397.1 | 0.05 | 77% / 21% | 687 | 3.1 | 4,432 Air Rune, 886 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Mystic Water Wand + Water Blast | 214.6 | 175.8 – 248.7 | 0.12 | 49% / 43% | 5,090 | 23 | 4,167 Water Rune, 2,083 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Mystic Water Wand + Air Wave | 311.4 | 245.6 – 372.8 | 0.05 | 79% / 27% | 1,815 | 8.2 | 4,550 Air Rune, 910 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Mystic Water Wand + Air Wave | 227.2 | 185.7 – 263.6 | 0.11 | 49% / 18% | 2,107 | 9.5 | 5,123 Air Rune, 1,025 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Mystic Water Wand + Water Blast | 106.4 | 86.8 – 121.8 | 0.14 | 36% / 23% | 5,272 | 23.8 | 4,755 Water Rune, 2,378 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Mystic Water Wand + Air Wave | 90 | 73.6 – 103.2 | 0.28 | 24% / 68% | 28,218 | 127.5 | 6,055 Air Rune, 1,211 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 51.8 | 42.3 – 59.7 | 0.87 | 17% / 65% | 43,688 | 197.4 | 6,315 Air Rune, 1,263 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 233.1 | 189.7 – 271.3 | 0.15 | 65% / 5% | 15,184 | 68.6 | 5,082 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 28.7 | 23.4 – 33 | 1.57 | 13% / 73% | 58,414 | 263.9 | 6,472 Air Rune, 1,294 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 55.4 | 45.1 – 63.7 | 0.81 | 21% / 36% | 14,793 | 66.8 | 6,290 Air Rune, 1,258 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Mystic Water Wand + Air Wave | 65.9 | 53.5 – 75.7 | 0.38 | 21% / 36% | 18,089 | 81.7 | 6,219 Air Rune, 1,244 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 42.2 | 34.4 – 48.6 | 0.83 | 13% / 75% | 41,708 | 188.4 | 6,380 Air Rune, 1,276 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 24.4 | 19.9 – 28.1 | 1.85 | 13% / 78% | 76,161 | 344.1 | 6,501 Air Rune, 1,300 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 22.9 | 18.7 – 26.4 | 1.97 | 12% / 78% | 53,151 | 240.2 | 6,511 Air Rune, 1,302 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 60.2 | 48.9 – 69.2 | 0.58 | 18% / 45% | 24,505 | 110.7 | 6,258 Air Rune, 1,252 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 74.3 | 60.5 – 85.4 | 0.6 | 4% / 67% | 59,742 | 269.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 57.9 | 47.1 – 66.7 | 0.6 | 27% / 66% | 40,473 | 182.9 | 6,273 Air Rune, 1,255 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 59.1 | 48.1 – 68.1 | 0.76 | 36% / 7% | 58,862 | 265.9 | 6,265 Air Rune, 1,253 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 14.4 | 11.7 – 16.6 | 3.13 | 1% / 61% | 75,462 | 341 | 6,569 Air Rune, 1,314 Death Rune | 0 | Stinging Nest |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 75.7 | 61.7 – 87 | 0.46 | 38% / 7% | 55,871 | 252.4 | 6,152 Air Rune, 1,230 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 14.3 | 11.7 – 16.6 | 3.13 | 1% / 61% | 42,940 | 194 | 6,569 Air Rune, 1,314 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 7.3 | 6 – 8.5 | 6.14 | 7% / 85% | 99,822 | 451 | 6,617 Air Rune, 1,323 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Mystic Water Wand + Air Wave | 46.6 | 38 – 53.8 | 1.18 | 32% / 73% | 59,512 | 268.9 | 6,350 Air Rune, 1,270 Death Rune | 0 | Towering Divide |
| Harpy | 52 | Galan | 55 | Focused | Mystic Water Wand + Air Wave | 8.1 | 6.6 – 9.4 | 6.79 | 8% / 84% | 105,004 | 474.4 | 6,612 Air Rune, 1,322 Death Rune | 0 | Towering Divide |
| Dire Wolf | 55 | Galan | 55 | Focused | Mystic Water Wand + Air Wave | 30.9 | 25.2 – 35.6 | 1.78 | 28% / 76% | 91,235 | 412.2 | 6,457 Air Rune, 1,291 Death Rune | 0.06 | Towering Divide |
| Stone Elemental | 60 | Galan | 55 | Focused | Mystic Water Wand + Air Wave | 0.1 | 0.1 – 10.1 | 668.19 | 11% / 87% | 103,080 | 465.7 | 6,666 Air Rune, 1,333 Death Rune | 6.29 | Towering Divide |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Mystic Water Wand + Air Wave | 18.3 | 14.9 – 21.1 | 3.01 | 22% / 79% | 126,700 | 572.5 | 6,542 Air Rune, 1,308 Death Rune | 33.12 | Towering Divide |

### Mốc 50

405 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Ironsteel Polearm | 457.3 | 342.8 – 580.4 | 0.03 | 92% / 3% | 21 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Ironsteel Polearm | 473.6 | 354.6 – 605.7 | 0.03 | 92% / 4% | 13 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Ironsteel Polearm | 453.4 | 340.8 – 577.3 | 0.03 | 9% / 3% | 446 | 1.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Ironsteel Polearm | 417.9 | 318.1 – 520.6 | 0.04 | 9% / 4% | 78 | 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Ironsteel Polearm | 435.1 | 329.7 – 546.3 | 0.03 | 91% / 5% | 33 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Ironsteel Polearm | 401.3 | 306.2 – 497.6 | 0.04 | 88% / 5% | 95 | 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Ironsteel Polearm | 345.6 | 266.6 – 421.4 | 0.04 | 85% / 58% | 2,388 | 8.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Ironsteel Polearm | 381.7 | 294 – 475.3 | 0.07 | 82% / 9% | 371 | 1.4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Ironsteel Polearm | 347.2 | 267.9 – 423.8 | 0.04 | 84% / 7% | 212 | 0.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Ironsteel Polearm | 381 | 293.6 – 470.4 | 0.07 | 87% / 13% | 531 | 1.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Ironsteel Polearm | 334 | 259.1 – 404.3 | 0.04 | 86% / 9% | 532 | 1.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Ironsteel Polearm | 301.4 | 239.4 – 359.2 | 0.08 | 74% / 75% | 7,510 | 27.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Ironsteel Polearm | 193 | 158.8 – 221.9 | 0.08 | 68% / 79% | 15,037 | 55 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Ironsteel Polearm | 299.6 | 238.2 – 356.7 | 0.08 | 81% / 24% | 4,496 | 16.5 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Ironsteel Polearm | 230.1 | 187.7 – 267.3 | 0.2 | 77% / 23% | 7,291 | 26.7 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Ironsteel Polearm | 251.4 | 202.6 – 295.5 | 0.14 | 71% / 18% | 4,634 | 17 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Ironsteel Polearm | 170.8 | 141 – 195.2 | 0.26 | 66% / 3% | 13,201 | 48.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Ironsteel Polearm | 120.2 | 98.1 – 137.3 | 0.37 | 49% / 85% | 30,289 | 110.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Ironsteel Polearm | 146.8 | 120.6 – 167.9 | 0.17 | 49% / 85% | 36,310 | 132.9 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Ironsteel Polearm | 224.2 | 183.4 – 259.9 | 0.16 | 65% / 34% | 10,187 | 37.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Ironsteel Polearm | 162.2 | 133.5 – 185.6 | 0.28 | 72% / 4% | 22,360 | 81.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Ironsteel Polearm | 148.9 | 122.2 – 170.3 | 0.3 | 7% / 41% | 16,735 | 61.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Ironsteel Polearm | 120.3 | 98.2 – 137.5 | 0.29 | 4% / 87% | 41,264 | 151.1 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Ironsteel Polearm | 86.7 | 70.8 – 99.4 | 0.52 | 45% / 29% | 22,497 | 82.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Ironsteel Polearm | 92.8 | 75.7 – 106.2 | 0.38 | 42% / 29% | 15,380 | 56.3 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Ironsteel Polearm | 103.9 | 84.6 – 119 | 0.43 | 62% / 31% | 22,343 | 81.8 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Ironsteel Polearm | 34.5 | 28.1 – 39.7 | 1.3 | 23% / 89% | 99,951 | 365.9 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Ironsteel Polearm | 66.4 | 53.9 – 76.3 | 0.98 | 6% / 59% | 43,313 | 158.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Ironsteel Polearm | 115.4 | 94.2 – 132 | 0.3 | 64% / 31% | 21,562 | 78.9 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Ironsteel Polearm | 34.6 | 28.2 – 39.8 | 1.3 | 24% / 9% | 57,131 | 209.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Ironsteel Polearm | 60.9 | 49.4 – 70 | 0.74 | 44% / 63% | 52,611 | 192.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Ironsteel Polearm | 85.5 | 69.8 – 97.9 | 0.64 | 59% / 36% | 25,150 | 92.1 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Ironsteel Polearm | 21.3 | 17.4 – 24.6 | 3.06 | 25% / 43% | 35,893 | 131.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Ironsteel Polearm | 75.1 | 61.2 – 86.2 | 0.73 | 59% / 59% | 52,188 | 191 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Ironsteel Polearm | 37.8 | 30.8 – 43.5 | 1.72 | 16% / 91% | 126,882 | 464.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Ironsteel Polearm | 59.6 | 48.4 – 68.6 | 0.92 | 53% / 41% | 43,176 | 158.1 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Ironsteel Polearm | 37.5 | 30.6 – 43.2 | 1.73 | 47% / 68% | 77,812 | 284.9 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Ironsteel Polearm | 2.3 | 2.1 – 37.9 | 27.9 | 33% / 52% | 70,713 | 258.9 |  | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Stab | Ironsteel Polearm | 12 | 10.7 – 73.5 | 4.57 | 65% / 69% | 63,265 | 231.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Ironsteel Polearm | 4.2 | 3.8 – 20.5 | 15.32 | 24% / 91% | 135,496 | 496 |  | 3.66 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Ironsteel Polearm | 37 | 30.2 – 42.6 | 1.49 | 42% / 50% | 71,919 | 263.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Ironsteel Polearm | 24.8 | 20.2 – 28.6 | 2.62 | 36% / 74% | 109,538 | 401 |  | 1.73 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Ironsteel Polearm | 1.8 | 1.6 – 49.3 | 36.3 | 56% / 75% | 111,116 | 406.8 |  | 0.93 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Stab | Ironsteel Polearm | — | 0 – 18.5 | ∞ | 26% / 63% |  |  |  | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Stab | Ironsteel Polearm | 11.8 | 9.7 – 13.7 | 5.49 | 29% / 79% | 141,843 | 519.2 |  | 25.09 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Slash | Ironsteel Polearm | 456.1 | 341.8 – 580 | 0.03 | 91% / 3% | 21 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Ironsteel Polearm | 473.5 | 354.5 – 605.6 | 0.03 | 92% / 4% | 13 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Ironsteel Polearm | 452.4 | 340 – 575.4 | 0.03 | 9% / 3% | 447 | 1.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Ironsteel Polearm | 415.5 | 316.4 – 517 | 0.04 | 89% / 4% | 78 | 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Ironsteel Polearm | 434.2 | 329.3 – 545.1 | 0.04 | 91% / 5% | 33 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Ironsteel Polearm | 404.6 | 308.6 – 500.9 | 0.04 | 9% / 5% | 95 | 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Ironsteel Polearm | 340.5 | 263 – 413.9 | 0.04 | 84% / 58% | 2,407 | 8.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Ironsteel Polearm | 387.7 | 297.4 – 480.8 | 0.06 | 84% / 9% | 367 | 1.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Ironsteel Polearm | 353.9 | 273.4 – 431.7 | 0.04 | 87% / 7% | 210 | 0.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Ironsteel Polearm | 380 | 292.9 – 469.1 | 0.07 | 86% / 13% | 532 | 1.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Ironsteel Polearm | 319.9 | 250.7 – 384.3 | 0.05 | 81% / 9% | 544 | 2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Ironsteel Polearm | 288.2 | 231.1 – 341.4 | 0.09 | 7% / 75% | 7,657 | 28 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Ironsteel Polearm | 189.8 | 155.9 – 217.9 | 0.08 | 66% / 79% | 15,098 | 55.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Ironsteel Polearm | 292.7 | 233.9 – 347.2 | 0.09 | 79% / 24% | 4,542 | 16.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Ironsteel Polearm | 229.7 | 187.4 – 266.8 | 0.2 | 77% / 23% | 7,296 | 26.7 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Ironsteel Polearm | 237.4 | 192.5 – 277.1 | 0.15 | 66% / 18% | 4,723 | 17.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Ironsteel Polearm | 183.6 | 151.3 – 210.2 | 0.24 | 72% / 3% | 12,993 | 47.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Ironsteel Polearm | 99.4 | 80.7 – 113.8 | 0.45 | 39% / 85% | 31,022 | 113.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Ironsteel Polearm | 122 | 99.7 – 139.4 | 0.2 | 39% / 85% | 37,388 | 136.9 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Ironsteel Polearm | 239.6 | 194.1 – 280 | 0.15 | 71% / 34% | 9,980 | 36.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Ironsteel Polearm | 153.1 | 125.7 – 175.3 | 0.29 | 68% / 4% | 22,607 | 82.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Ironsteel Polearm | 148.3 | 121.8 – 169.7 | 0.3 | 7% / 41% | 16,746 | 61.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Ironsteel Polearm | 99.7 | 81 – 114.1 | 0.35 | 33% / 87% | 42,254 | 154.7 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Ironsteel Polearm | 71.5 | 58.2 – 82.1 | 0.63 | 37% / 29% | 22,879 | 83.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Ironsteel Polearm | 116.6 | 95.1 – 133.3 | 0.3 | 54% / 29% | 14,968 | 54.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Ironsteel Polearm | 61.5 | 49.9 – 70.7 | 0.73 | 35% / 31% | 23,423 | 85.7 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Ironsteel Polearm | 33.2 | 27.1 – 38.2 | 1.35 | 22% / 89% | 100,085 | 366.4 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Ironsteel Polearm | 58.1 | 47.3 – 66.9 | 1.12 | 52% / 59% | 43,706 | 160 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Ironsteel Polearm | 72.3 | 58.8 – 83 | 0.48 | 38% / 31% | 22,637 | 82.9 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Ironsteel Polearm | 27.9 | 22.8 – 32.2 | 1.61 | 19% / 9% | 57,535 | 210.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Ironsteel Polearm | 75 | 61.1 – 86.2 | 0.6 | 55% / 63% | 51,800 | 189.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Ironsteel Polearm | 48.8 | 39.9 – 56.3 | 1.13 | 32% / 36% | 26,180 | 95.8 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Ironsteel Polearm | 36 | 29.3 – 41.4 | 1.81 | 43% / 43% | 35,344 | 129.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Ironsteel Polearm | 74.9 | 61 – 86 | 0.73 | 59% / 59% | 52,201 | 191.1 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Ironsteel Polearm | 36.6 | 29.8 – 42.1 | 1.78 | 15% / 91% | 127,052 | 465.1 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Ironsteel Polearm | 31.9 | 26 – 36.6 | 1.73 | 28% / 41% | 44,475 | 162.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Ironsteel Polearm | 30.7 | 25.1 – 35.4 | 2.12 | 39% / 68% | 78,374 | 286.9 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Ironsteel Polearm | 3 | 2.7 – 48.9 | 21.33 | 43% / 52% | 70,661 | 258.7 |  | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Slash | Ironsteel Polearm | 10.9 | 9.7 – 67 | 5.04 | 59% / 69% | 63,339 | 231.9 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Ironsteel Polearm | 3.4 | 3 – 16.6 | 18.97 | 2% / 91% | 135,609 | 496.4 |  | 3.66 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Ironsteel Polearm | 18.9 | 15.5 – 21.9 | 2.9 | 21% / 50% | 73,298 | 268.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Ironsteel Polearm | 20.1 | 16.4 – 23.3 | 3.23 | 29% / 74% | 110,070 | 402.9 |  | 1.74 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Ironsteel Polearm | 1.5 | 1.4 – 42.2 | 42.76 | 47% / 75% | 111,147 | 406.9 |  | 0.93 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Slash | Ironsteel Polearm | — | 0 – 30 | ∞ | 42% / 63% |  |  |  | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Slash | Ironsteel Polearm | 9.6 | 7.8 – 11.1 | 6.8 | 23% / 79% | 142,177 | 520.5 |  | 25.15 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Crush | Adamant Mallet | 442.8 | 333.4 – 558.1 | 0.03 | 92% / 3% | 22 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Adamant Mallet | 445.7 | 335.4 – 563.7 | 0.03 | 92% / 4% | 14 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Adamant Mallet | 428.1 | 325.3 – 535.8 | 0.04 | 9% / 3% | 468 | 1.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Adamant Mallet | 400.5 | 305.6 – 494.4 | 0.04 | 9% / 4% | 80 | 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Adamant Mallet | 412 | 313.9 – 510.6 | 0.04 | 91% / 5% | 34 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Adamant Mallet | 381 | 292.7 – 469.7 | 0.04 | 88% / 5% | 99 | 0.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Adamant Mallet | 348.9 | 269.3 – 424.6 | 0.04 | 87% / 58% | 2,375 | 8.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Adamant Mallet | 379.6 | 292.7 – 468.4 | 0.07 | 87% / 9% | 372 | 1.4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Adamant Mallet | 335 | 259.8 – 406 | 0.04 | 84% / 7% | 216 | 0.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Adamant Mallet | 363.2 | 280.9 – 444.9 | 0.07 | 86% / 13% | 547 | 2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Adamant Mallet | 308.9 | 244 – 369.3 | 0.05 | 81% / 9% | 553 | 2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Adamant Mallet | 317 | 248.9 – 380.3 | 0.08 | 8% / 75% | 7,338 | 26.9 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Adamant Mallet | 188.5 | 154.9 – 216.2 | 0.08 | 66% / 79% | 15,123 | 55.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Adamant Mallet | 287.2 | 230.4 – 340.1 | 0.09 | 8% / 24% | 4,578 | 16.8 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Adamant Mallet | 229.2 | 187.1 – 266.2 | 0.2 | 75% / 23% | 7,300 | 26.7 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Adamant Mallet | 267.6 | 213.8 – 315.1 | 0.13 | 76% / 18% | 4,531 | 16.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Adamant Mallet | 166.3 | 137.1 – 190.1 | 0.27 | 64% / 3% | 13,275 | 48.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Adamant Mallet | 150.2 | 123.2 – 171.8 | 0.3 | 63% / 85% | 29,232 | 107 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Adamant Mallet | 172.8 | 142.8 – 197.5 | 0.14 | 63% / 85% | 35,175 | 128.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Adamant Mallet | 215.5 | 176.6 – 249.7 | 0.16 | 63% / 34% | 10,304 | 37.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Adamant Mallet | 157.4 | 129.4 – 180.3 | 0.29 | 69% / 4% | 22,490 | 82.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Adamant Mallet | 145.3 | 119.5 – 166.3 | 0.31 | 67% / 41% | 16,806 | 61.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Adamant Mallet | 159.2 | 130.9 – 182.3 | 0.22 | 56% / 87% | 39,400 | 144.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Adamant Mallet | 108 | 88.1 – 123.7 | 0.42 | 58% / 29% | 21,961 | 80.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Adamant Mallet | 139.2 | 114.2 – 159.3 | 0.25 | 66% / 29% | 14,576 | 53.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Adamant Mallet | 60.2 | 48.9 – 69.3 | 0.75 | 33% / 31% | 23,455 | 85.9 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Adamant Mallet | 32.3 | 26.3 – 37.1 | 1.4 | 21% / 89% | 100,186 | 366.8 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Adamant Mallet | 61.6 | 50 – 70.8 | 1.06 | 54% / 59% | 43,543 | 159.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Adamant Mallet | 68.9 | 56 – 79.2 | 0.51 | 36% / 31% | 22,720 | 83.2 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Adamant Mallet | 50.2 | 41 – 57.9 | 0.9 | 36% / 9% | 56,192 | 205.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Adamant Mallet | 56.9 | 46.3 – 65.5 | 0.79 | 41% / 63% | 52,839 | 193.4 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Adamant Mallet | 47.1 | 38.4 – 54.3 | 1.17 | 31% / 36% | 26,229 | 96 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Adamant Mallet | 22.1 | 18 – 25.5 | 2.94 | 26% / 43% | 35,862 | 131.3 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Adamant Mallet | 68.8 | 55.9 – 79 | 0.8 | 54% / 59% | 52,552 | 192.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Adamant Mallet | 34.6 | 28.2 – 39.8 | 1.88 | 15% / 91% | 127,318 | 466.1 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Adamant Mallet | 31.1 | 25.4 – 35.8 | 1.77 | 26% / 41% | 44,510 | 162.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Adamant Mallet | 33.2 | 27 – 38.2 | 1.96 | 41% / 68% | 78,174 | 286.2 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Adamant Mallet | 7.8 | 6.9 – 63.4 | 8.36 | 57% / 52% | 70,319 | 257.4 |  | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Crush | Adamant Mallet | 15.8 | 14 – 69.7 | 3.47 | 61% / 69% | 63,018 | 230.7 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Adamant Mallet | 8.2 | 7.3 – 30.1 | 7.93 | 35% / 91% | 134,948 | 494 |  | 3.64 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Adamant Mallet | 18.5 | 15.1 – 21.4 | 2.98 | 2% / 50% | 73,333 | 268.4 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Adamant Mallet | 21.5 | 17.6 – 24.9 | 3.02 | 31% / 74% | 109,910 | 402.4 |  | 1.74 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Adamant Mallet | 3.9 | 3.4 – 45 | 16.8 | 5% / 75% | 110,880 | 405.9 |  | 0.93 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Crush | Adamant Mallet | 0.2 | 0.2 – 19.5 | 283.08 | 26% / 63% | 93,961 | 344 |  | 14.38 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Crush | Adamant Mallet | 10.2 | 8.3 – 11.8 | 6.37 | 25% / 79% | 142,082 | 520.1 |  | 25.13 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Block | Adamant 2H Sword | 455.5 | 341.4 – 577.6 | 0.03 | 92% / 3% | 20 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Adamant 2H Sword | 457.5 | 342.9 – 580.7 | 0.03 | 92% / 3% | 13 | 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Adamant 2H Sword | 449.6 | 338.1 – 570.5 | 0.03 | 9% / 28% | 428 | 1.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Adamant 2H Sword | 417.3 | 317.7 – 518.9 | 0.04 | 91% / 4% | 74 | 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Adamant 2H Sword | 418 | 318.2 – 520.2 | 0.04 | 91% / 5% | 32 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Adamant 2H Sword | 391.5 | 299.4 – 485.8 | 0.04 | 87% / 5% | 92 | 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Adamant 2H Sword | 357.9 | 276.6 – 439.5 | 0.04 | 84% / 56% | 2,267 | 8.3 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Adamant 2H Sword | 376 | 290.3 – 466.6 | 0.07 | 83% / 8% | 356 | 1.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Adamant 2H Sword | 334.8 | 259.7 – 405.7 | 0.04 | 82% / 7% | 206 | 0.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Adamant 2H Sword | 376.2 | 290.4 – 463.4 | 0.07 | 86% / 12% | 509 | 1.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Adamant 2H Sword | 318.6 | 249.9 – 382.6 | 0.05 | 81% / 9% | 518 | 1.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Adamant 2H Sword | 291.5 | 233.2 – 345.8 | 0.09 | 71% / 74% | 7,519 | 27.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Adamant 2H Sword | 184.9 | 152.3 – 211.9 | 0.08 | 64% / 78% | 15,039 | 55 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Adamant 2H Sword | 281.9 | 225.5 – 333.1 | 0.09 | 77% / 23% | 4,389 | 16.1 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Adamant 2H Sword | 225.6 | 184.6 – 261.7 | 0.2 | 75% / 22% | 6,980 | 25.6 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Adamant 2H Sword | 271.1 | 215.8 – 320.1 | 0.13 | 78% / 17% | 4,291 | 15.7 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Adamant 2H Sword | 177.3 | 146.6 – 202.6 | 0.25 | 68% / 29% | 12,462 | 45.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Adamant 2H Sword | 105.7 | 86.2 – 121 | 0.43 | 42% / 84% | 30,623 | 112.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Adamant 2H Sword | 124.1 | 101.4 – 141.7 | 0.2 | 42% / 84% | 37,083 | 135.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Adamant 2H Sword | 226.3 | 185.1 – 262.5 | 0.15 | 68% / 32% | 9,668 | 35.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Adamant 2H Sword | 145.4 | 119.6 – 166.4 | 0.31 | 65% / 38% | 21,712 | 79.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Adamant 2H Sword | 144.2 | 118.5 – 165 | 0.31 | 67% / 39% | 16,014 | 58.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Adamant 2H Sword | 102.2 | 83.1 – 117.1 | 0.34 | 35% / 87% | 41,944 | 153.5 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Adamant 2H Sword | 120.7 | 98.5 – 137.9 | 0.37 | 63% / 27% | 20,594 | 75.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Adamant 2H Sword | 102.2 | 83.1 – 117.1 | 0.34 | 47% / 28% | 14,481 | 53 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Adamant 2H Sword | 63.7 | 51.6 – 73.1 | 0.71 | 36% / 3% | 22,237 | 81.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Adamant 2H Sword | 30 | 24.4 – 34.5 | 1.5 | 2% / 89% | 100,122 | 366.5 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Adamant 2H Sword | 52.9 | 43.1 – 60.9 | 1.23 | 47% / 57% | 42,613 | 156 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Adamant 2H Sword | 72.6 | 59.1 – 83.4 | 0.48 | 39% / 3% | 21,533 | 78.8 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Adamant 2H Sword | 29.3 | 23.9 – 33.7 | 1.54 | 2% / 89% | 57,287 | 209.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Adamant 2H Sword | 66.9 | 54.3 – 76.8 | 0.67 | 48% / 61% | 50,928 | 186.4 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Adamant 2H Sword | 48.5 | 39.6 – 56 | 1.13 | 33% / 34% | 24,921 | 91.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Adamant 2H Sword | 16.8 | 13.7 – 19.4 | 3.88 | 19% / 41% | 34,316 | 125.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Adamant 2H Sword | 69 | 56 – 79.2 | 0.8 | 54% / 57% | 50,898 | 186.3 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Adamant 2H Sword | 32.3 | 26.3 – 37.1 | 2.01 | 14% / 91% | 127,352 | 466.2 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Adamant 2H Sword | 32.8 | 26.7 – 37.7 | 1.68 | 28% / 39% | 42,282 | 154.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Adamant 2H Sword | 27.3 | 22.3 – 31.4 | 2.38 | 34% / 67% | 77,116 | 282.3 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Adamant 2H Sword | 3.2 | 2.9 – 41.3 | 20.01 | 37% / 5% | 67,674 | 247.7 |  | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Block | Adamant 2H Sword | 11.5 | 10.2 – 63.2 | 4.77 | 56% / 67% | 62,083 | 227.3 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Adamant 2H Sword | 4 | 3.6 – 17.7 | 16.09 | 21% / 91% | 135,287 | 495.2 |  | 3.65 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Adamant 2H Sword | 19.6 | 16 – 22.6 | 2.81 | 22% / 48% | 69,924 | 256 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Adamant 2H Sword | 17.8 | 14.5 – 20.6 | 3.66 | 26% / 73% | 108,806 | 398.3 |  | 1.72 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Adamant 2H Sword | 1.8 | 1.6 – 38.9 | 35.69 | 43% / 74% | 109,639 | 401.4 |  | 0.92 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Block | Adamant 2H Sword | 0 | 0 – 14.8 | 9,914.1 | 2% / 61% | 91,559 | 335.2 |  | 14.02 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Block | Adamant 2H Sword | 8.3 | 6.8 – 9.6 | 7.8 | 2% / 78% | 140,884 | 515.7 |  | 24.92 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Accurate | Magic Bow | 463.1 | 347.2 – 591 | 0.03 | 91% / 4% | 48 | 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Magic Bow | 473.6 | 354.6 – 610.1 | 0.03 | 9% / 5% | 41 | 0.1 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Magic Bow | 469.8 | 352.2 – 603.4 | 0.03 | 91% / 4% | 19 | 0.1 | 625 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Magic Bow | 400.6 | 305.7 – 495 | 0.04 | 89% / 7% | 171 | 0.6 | 710 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Magic Bow | 412.5 | 314.3 – 513.8 | 0.04 | 89% / 7% | 91 | 0.3 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Magic Bow | 372.4 | 287.5 – 455.5 | 0.04 | 89% / 8% | 214 | 0.8 | 744 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Magic Bow | 364.3 | 281.8 – 446.2 | 0.04 | 87% / 8% | 126 | 0.5 | 754 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Magic Bow | 355.5 | 274.7 – 436 | 0.07 | 79% / 11% | 716 | 2.6 | 765 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Magic Bow | 318.4 | 249.8 – 382.3 | 0.05 | 86% / 11% | 456 | 1.7 | 810 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Magic Bow | 337.1 | 261 – 409 | 0.07 | 79% / 17% | 1,072 | 3.9 | 788 Sea Griffin Arrow | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Magic Bow | 271.6 | 216.2 – 320.8 | 0.06 | 77% / 13% | 1,086 | 4 | 868 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Magic Bow | 332 | 258 – 401.6 | 0.07 | 8% / 14% | 808 | 3 | 794 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Magic Bow | 225.3 | 184.4 – 261.4 | 0.07 | 77% / 18% | 2,270 | 8.3 | 924 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Magic Bow | 227.8 | 186.1 – 264.4 | 0.11 | 67% / 33% | 8,326 | 30.5 | 921 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Magic Bow | 162.6 | 133.9 – 186.1 | 0.28 | 57% / 3% | 12,792 | 46.8 | 1,001 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Magic Bow | 215.5 | 176.5 – 249.7 | 0.16 | 69% / 26% | 8,256 | 30.2 | 936 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Magic Bow | 96.2 | 78.3 – 110 | 0.47 | 4% / 4% | 22,301 | 81.6 | 1,082 Sea Griffin Arrow | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Magic Bow | 164.6 | 135.6 – 188.2 | 0.27 | 66% / 29% | 7,307 | 26.8 | 999 Sea Griffin Arrow | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Magic Bow | 198.7 | 163.2 – 229 | 0.13 | 66% / 29% | 8,657 | 31.7 | 957 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Magic Bow | 129.2 | 105.8 – 147.4 | 0.27 | 39% / 45% | 17,333 | 63.5 | 1,042 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Magic Bow | 92.1 | 75.2 – 105.4 | 0.49 | 47% / 54% | 37,283 | 136.5 | 1,087 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Magic Bow | 81.2 | 66.2 – 93.2 | 0.55 | 42% / 53% | 26,605 | 97.4 | 1,101 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Magic Bow | 178.2 | 147.4 – 203.7 | 0.2 | 6% / 36% | 12,751 | 46.7 | 982 Sea Griffin Arrow | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Magic Bow | 67 | 54.4 – 77 | 0.67 | 43% / 43% | 37,718 | 138.1 | 1,118 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Magic Bow | 62.4 | 50.6 – 71.8 | 0.56 | 34% / 39% | 23,404 | 85.7 | 1,124 Sea Griffin Arrow | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Magic Bow | 37.7 | 30.7 – 43.4 | 1.19 | 26% / 45% | 38,584 | 141.2 | 1,154 Sea Griffin Arrow | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Magic Bow | 67.9 | 55.1 – 78 | 0.66 | 44% / 52% | 47,094 | 172.4 | 1,117 Sea Griffin Arrow | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Magic Bow | 27.2 | 22.2 – 31.4 | 2.39 | 29% / 69% | 57,725 | 211.3 | 1,167 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Magic Bow | 44.1 | 36 – 50.8 | 0.79 | 28% / 46% | 37,224 | 136.3 | 1,146 Sea Griffin Arrow | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Magic Bow | 62.9 | 51 – 72.3 | 0.71 | 42% / 53% | 27,460 | 100.5 | 1,123 Sea Griffin Arrow | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Magic Bow | 26.1 | 21.3 – 30.1 | 1.72 | 22% / 71% | 66,786 | 244.5 | 1,168 Sea Griffin Arrow | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Magic Bow | 28.9 | 23.6 – 33.3 | 1.91 | 24% / 52% | 41,984 | 153.7 | 1,165 Sea Griffin Arrow | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Magic Bow | 24.1 | 19.7 – 27.8 | 2.7 | 36% / 6% | 53,986 | 197.6 | 1,170 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Magic Bow | 30.8 | 25.1 – 35.5 | 1.78 | 29% / 68% | 68,363 | 250.2 | 1,162 Sea Griffin Arrow | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Magic Bow | 76.8 | 62.6 – 88.1 | 0.85 | 32% / 64% | 73,903 | 270.5 | 1,106 Sea Griffin Arrow | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Magic Bow | 19.2 | 15.7 – 22.2 | 2.87 | 2% / 57% | 67,912 | 248.6 | 1,176 Sea Griffin Arrow | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Magic Bow | 13.7 | 11.2 – 15.9 | 4.74 | 21% / 76% | 95,164 | 348.4 | 1,183 Sea Griffin Arrow | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Magic Bow | — | 0 – 24.6 | ∞ | 27% / 63% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Accurate | Magic Bow | 1.3 | 1.1 – 34.8 | 43.67 | 37% / 76% | 75,664 | 277 | 1,198 Sea Griffin Arrow | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Magic Bow | 7.4 | 6.5 – 35.3 | 8.83 | 39% / 69% | 89,398 | 327.3 | 1,191 Sea Griffin Arrow | 0 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Magic Bow | 11.2 | 9.1 – 12.9 | 4.92 | 16% / 64% | 100,730 | 368.7 | 1,186 Sea Griffin Arrow | 0.56 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Magic Bow | 8.7 | 7 – 10 | 7.52 | 16% / 8% | 127,694 | 467.4 | 1,189 Sea Griffin Arrow | 7.15 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Magic Bow | — | 0 – 19.7 | ∞ | 27% / 8% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Magic Bow | — | 0 – 20.4 | ∞ | 36% / 74% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Accurate | Magic Bow | 4 | 3.2 – 4.6 | 16.28 | 12% / 83% | 159,542 | 584 | 1,195 Sea Griffin Arrow | 37.84 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 428.6 | 325.6 – 536.6 | 0.04 | 91% / 4% | 52 | 0.2 | 563 Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 434.1 | 329.2 – 544.8 | 0.04 | 91% / 5% | 44 | 0.2 | 558 Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 431.2 | 327.5 – 540.5 | 0.04 | 91% / 4% | 20 | 0.1 | 560 Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 372.1 | 287.9 – 456.2 | 0.04 | 88% / 7% | 179 | 0.7 | 621 Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 388.3 | 296.9 – 481.1 | 0.04 | 88% / 7% | 95 | 0.3 | 604 Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 352.1 | 271.9 – 429.2 | 0.04 | 87% / 8% | 222 | 0.8 | 641 Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 355 | 274.3 – 432.5 | 0.04 | 88% / 8% | 128 | 0.5 | 638 Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Adamant 2H Crossbow | 343.2 | 264.7 – 417.9 | 0.07 | 84% / 11% | 730 | 2.7 | 650 Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 296.2 | 236.1 – 351.7 | 0.05 | 83% / 11% | 471 | 1.7 | 698 Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Adamant 2H Crossbow | 308.4 | 243.7 – 368.6 | 0.08 | 76% / 17% | 1,120 | 4.1 | 686 Bone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 284.8 | 228.2 – 336.9 | 0.05 | 82% / 13% | 1,065 | 3.9 | 710 Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Adamant 2H Crossbow | 328.3 | 255.8 – 396.3 | 0.08 | 83% / 14% | 812 | 3 | 665 Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Adamant 2H Crossbow | 213 | 174.4 – 246.8 | 0.07 | 75% / 18% | 2,307 | 8.4 | 783 Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Adamant 2H Crossbow | 216.1 | 177.1 – 250.5 | 0.12 | 66% / 33% | 8,455 | 30.9 | 780 Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Adamant 2H Crossbow | 131.9 | 108.1 – 150.5 | 0.34 | 46% / 3% | 13,272 | 48.6 | 866 Bone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 182.2 | 150.3 – 208.5 | 0.19 | 59% / 26% | 8,615 | 31.5 | 814 Bone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Adamant 2H Crossbow | 115.3 | 94.1 – 131.9 | 0.39 | 52% / 4% | 21,817 | 79.9 | 882 Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Adamant 2H Crossbow | 171.2 | 141.3 – 195.6 | 0.26 | 73% / 29% | 7,248 | 26.5 | 826 Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Adamant 2H Crossbow | 197.1 | 162.1 – 227 | 0.13 | 73% / 29% | 8,675 | 31.8 | 799 Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 153 | 125.6 – 175.2 | 0.23 | 51% / 45% | 16,848 | 61.7 | 844 Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Adamant 2H Crossbow | 86.2 | 70.5 – 98.8 | 0.52 | 44% / 54% | 37,529 | 137.4 | 912 Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Adamant 2H Crossbow | 63.2 | 51.2 – 72.6 | 0.71 | 33% / 53% | 27,137 | 99.3 | 936 Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 190.3 | 156.4 – 218.5 | 0.18 | 68% / 36% | 12,558 | 46 | 806 Bone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Adamant 2H Crossbow | 46.2 | 37.7 – 53.3 | 0.97 | 29% / 43% | 38,578 | 141.2 | 953 Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 95 | 77.4 – 108.8 | 0.37 | 55% / 39% | 22,573 | 82.6 | 903 Bone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Adamant 2H Crossbow | 55.7 | 45.3 – 64 | 0.81 | 39% / 45% | 37,849 | 138.6 | 943 Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Adamant 2H Crossbow | 58.2 | 47.3 – 67 | 0.77 | 38% / 52% | 47,593 | 174.2 | 941 Bone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Adamant 2H Crossbow | 25.2 | 20.5 – 29 | 2.58 | 27% / 69% | 57,850 | 211.8 | 974 Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 63.8 | 51.7 – 73.3 | 0.55 | 43% / 46% | 36,442 | 133.4 | 935 Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Adamant 2H Crossbow | 78.8 | 64.3 – 90.5 | 0.57 | 55% / 53% | 26,985 | 98.8 | 920 Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Adamant 2H Crossbow | 33.8 | 27.5 – 38.9 | 1.33 | 3% / 71% | 66,250 | 242.5 | 966 Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Adamant 2H Crossbow | 43 | 35.1 – 49.6 | 1.28 | 36% / 52% | 41,359 | 151.4 | 956 Bone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Adamant 2H Crossbow | 14.6 | 11.9 – 16.9 | 4.46 | 22% / 6% | 54,523 | 199.6 | 985 Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Adamant 2H Crossbow | 24 | 19.6 – 27.8 | 2.29 | 22% / 68% | 68,850 | 252 | 976 Bone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Adamant 2H Crossbow | 63 | 51.1 – 72.4 | 1.03 | 27% / 64% | 75,025 | 274.6 | 936 Bone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Adamant 2H Crossbow | 28.3 | 23.1 – 32.6 | 1.94 | 31% / 57% | 67,268 | 246.2 | 971 Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Adamant 2H Crossbow | 12.7 | 10.3 – 14.7 | 5.12 | 19% / 76% | 95,266 | 348.7 | 987 Bone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Adamant 2H Crossbow | 0.8 | 0.7 – 38.4 | 86.91 | 44% / 63% | 91,623 | 335.4 | 999 Bone Bolts | 0.02 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Powerful | Adamant 2H Crossbow | 3.4 | 3 – 32.6 | 16.15 | 35% / 76% | 75,498 | 276.4 | 996 Bone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Adamant 2H Crossbow | 13.3 | 11.8 – 45.3 | 4.9 | 51% / 69% | 88,857 | 325.3 | 986 Bone Bolts | 0 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Adamant 2H Crossbow | 16.8 | 13.8 – 19.4 | 3.27 | 24% / 64% | 100,144 | 366.6 | 983 Bone Bolts | 0.56 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Adamant 2H Crossbow | 8 | 6.5 – 9.3 | 8.1 | 15% / 8% | 127,776 | 467.8 | 992 Bone Bolts | 7.16 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Adamant 2H Crossbow | 0.1 | 0.1 – 18.3 | 451.49 | 25% / 8% | 126,956 | 464.7 | 1,000 Bone Bolts | 5.26 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Adamant 2H Crossbow | — | 0 – 12.7 | ∞ | 22% / 74% |  |  | 0 Bone Bolts | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Powerful | Adamant 2H Crossbow | 3.7 | 3 – 4.3 | 17.58 | 11% / 83% | 159,590 | 584.2 | 996 Bone Bolts | 37.85 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Long-Range | Magic Bow | 462.5 | 346.8 – 591 | 0.03 | 91% / 4% | 46 | 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Magic Bow | 473.2 | 354.4 – 610 | 0.03 | 9% / 5% | 39 | 0.1 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Magic Bow | 470.4 | 352.7 – 603.4 | 0.03 | 91% / 4% | 18 | 0.1 | 624 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Magic Bow | 398.8 | 304.3 – 494 | 0.04 | 88% / 6% | 163 | 0.6 | 712 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Magic Bow | 412.5 | 314.2 – 513.7 | 0.04 | 89% / 7% | 87 | 0.3 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Magic Bow | 370.9 | 287.1 – 453.9 | 0.04 | 88% / 8% | 205 | 0.8 | 746 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Magic Bow | 363.4 | 281 – 445.2 | 0.04 | 87% / 7% | 120 | 0.4 | 755 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Magic Bow | 355 | 274.2 – 435.2 | 0.07 | 79% / 11% | 682 | 2.5 | 766 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Magic Bow | 315.4 | 248 – 378.1 | 0.05 | 85% / 11% | 436 | 1.6 | 814 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Magic Bow | 335.6 | 260.1 – 406.9 | 0.07 | 79% / 16% | 1,023 | 3.7 | 790 Sea Griffin Arrow | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Magic Bow | 269.2 | 214.7 – 317.4 | 0.06 | 76% / 13% | 1,036 | 3.8 | 871 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Magic Bow | 328.9 | 256.1 – 397.3 | 0.08 | 79% / 13% | 772 | 2.8 | 798 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Magic Bow | 226.2 | 185.1 – 262.5 | 0.07 | 78% / 17% | 2,157 | 7.9 | 923 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Magic Bow | 238.6 | 193.3 – 278.5 | 0.1 | 72% / 32% | 7,810 | 28.6 | 908 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Magic Bow | 158.1 | 129.9 – 181.1 | 0.28 | 55% / 29% | 12,241 | 44.8 | 1,007 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Magic Bow | 198.7 | 163.2 – 229 | 0.18 | 62% / 25% | 8,029 | 29.4 | 957 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Magic Bow | 85.3 | 69.7 – 97.7 | 0.53 | 35% / 38% | 21,481 | 78.6 | 1,096 Sea Griffin Arrow | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Magic Bow | 157.1 | 129.1 – 180 | 0.29 | 63% / 27% | 7,017 | 25.7 | 1,008 Sea Griffin Arrow | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Magic Bow | 190 | 156.1 – 218.2 | 0.13 | 63% / 27% | 8,330 | 30.5 | 968 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Magic Bow | 115.5 | 94.2 – 132.1 | 0.3 | 35% / 43% | 16,760 | 61.4 | 1,059 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Magic Bow | 105.9 | 86.4 – 121.3 | 0.42 | 55% / 52% | 35,288 | 129.2 | 1,070 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Magic Bow | 77.7 | 63.4 – 89.2 | 0.58 | 4% / 51% | 25,660 | 93.9 | 1,105 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Magic Bow | 168.2 | 138.7 – 192.2 | 0.21 | 56% / 34% | 12,286 | 45 | 994 Sea Griffin Arrow | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Magic Bow | 51.9 | 42.4 – 59.8 | 0.87 | 33% / 4% | 36,486 | 133.6 | 1,136 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Magic Bow | 60.9 | 49.4 – 70 | 0.57 | 33% / 37% | 22,308 | 81.7 | 1,126 Sea Griffin Arrow | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Magic Bow | 35.1 | 28.6 – 40.3 | 1.28 | 24% / 43% | 36,820 | 134.8 | 1,157 Sea Griffin Arrow | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Magic Bow | 68.9 | 56 – 79.1 | 0.65 | 44% / 5% | 45,120 | 165.2 | 1,116 Sea Griffin Arrow | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Magic Bow | 32.6 | 26.6 – 37.5 | 1.99 | 35% / 68% | 56,305 | 206.1 | 1,160 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Magic Bow | 41.1 | 33.5 – 47.3 | 0.85 | 26% / 44% | 35,536 | 130.1 | 1,150 Sea Griffin Arrow | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Magic Bow | 55 | 44.8 – 63.3 | 0.82 | 36% / 51% | 26,594 | 97.3 | 1,133 Sea Griffin Arrow | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Magic Bow | 22.9 | 18.7 – 26.5 | 1.97 | 19% / 69% | 65,859 | 241.1 | 1,172 Sea Griffin Arrow | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Magic Bow | 26.8 | 21.9 – 30.9 | 2.05 | 22% / 49% | 40,292 | 147.5 | 1,167 Sea Griffin Arrow | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Magic Bow | 18.6 | 15.2 – 21.5 | 3.5 | 28% / 59% | 52,723 | 193 | 1,177 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Magic Bow | 29.3 | 23.9 – 33.8 | 1.88 | 27% / 66% | 67,069 | 245.5 | 1,164 Sea Griffin Arrow | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Magic Bow | 77.8 | 63.5 – 89.3 | 0.83 | 32% / 63% | 72,024 | 263.7 | 1,105 Sea Griffin Arrow | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Magic Bow | 17.8 | 14.5 – 20.6 | 3.09 | 19% / 55% | 65,718 | 240.6 | 1,178 Sea Griffin Arrow | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Magic Bow | 16.5 | 13.5 – 19.1 | 3.93 | 25% / 75% | 93,665 | 342.9 | 1,180 Sea Griffin Arrow | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Magic Bow | — | 0 – 24 | ∞ | 26% / 61% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Magic Bow | 1.5 | 1.3 – 40.8 | 36.97 | 44% / 75% | 74,688 | 273.4 | 1,198 Sea Griffin Arrow | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Magic Bow | 6.5 | 5.8 – 31.4 | 9.96 | 35% / 68% | 87,790 | 321.4 | 1,192 Sea Griffin Arrow | 0 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Magic Bow | 10.3 | 8.4 – 11.9 | 5.33 | 15% / 63% | 98,384 | 360.1 | 1,187 Sea Griffin Arrow | 0.55 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Magic Bow | 10.4 | 8.5 – 12.1 | 6.23 | 19% / 79% | 126,260 | 462.2 | 1,187 Sea Griffin Arrow | 7.07 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Magic Bow | — | 0 – 23.5 | ∞ | 32% / 8% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Magic Bow | — | 0 – 16.2 | ∞ | 28% / 72% |  |  | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Long-Range | Magic Bow | 4.8 | 3.9 – 5.6 | 13.42 | 15% / 82% | 158,268 | 579.4 | 1,194 Sea Griffin Arrow | 37.53 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 463.3 | 347.4 – 591 | 0.03 | 91% / 6% | 18 | 0.1 | 3,454 Air Rune, 1,151 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 449.7 | 338.2 – 572.1 | 0.03 | 89% / 9% | 124 | 0.5 | 3,545 Air Rune, 1,182 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 453.7 | 341 – 578.1 | 0.03 | 89% / 3% | 29 | 0.1 | 3,518 Air Rune, 1,173 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 415.9 | 316.7 – 517.6 | 0.04 | 89% / 9% | 84 | 0.3 | 3,770 Air Rune, 1,257 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 391.4 | 299.3 – 486.9 | 0.04 | 85% / 13% | 256 | 0.9 | 3,934 Air Rune, 1,311 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 399.9 | 305.1 – 494.1 | 0.04 | 89% / 11% | 112 | 0.4 | 3,877 Air Rune, 1,292 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Mystic Water Staff + Fire Wave | 352.5 | 272.2 – 431.5 | 0.04 | 83% / 5% | 160 | 0.6 | 3,494 Fire Rune, 699 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Mystic Water Staff + Air Surge | 404.9 | 308.8 – 506.1 | 0.06 | 86% / 16% | 454 | 1.7 | 3,844 Air Rune, 1,281 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 361.5 | 279.5 – 442.5 | 0.04 | 86% / 16% | 289 | 1.1 | 4,133 Air Rune, 1,378 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Mystic Water Staff + Water Wave | 286.3 | 229.6 – 338.9 | 0.09 | 63% / 32% | 2,770 | 10.1 | 3,863 Water Rune, 772 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Mystic Water Staff + Air Surge | 330.1 | 256.8 – 398.9 | 0.04 | 8% / 19% | 823 | 3 | 4,343 Air Rune, 1,448 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Mystic Water Staff + Earth Wave | 296.7 | 236.4 – 352.8 | 0.08 | 68% / 1% | 822 | 3 | 3,805 Earth Rune, 761 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Mystic Water Staff + Water Wave | 181.6 | 149.9 – 207.8 | 0.08 | 58% / 14% | 2,197 | 8 | 4,445 Water Rune, 889 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Mystic Water Staff + Fire Wave | 155.8 | 128 – 178.6 | 0.16 | 4% / 61% | 19,622 | 71.8 | 4,588 Fire Rune, 918 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 77.4 | 63.1 – 88.8 | 0.58 | 25% / 55% | 30,182 | 110.5 | 5,024 Fire Rune, 1,005 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Mystic Water Staff + Earth Wave | 256 | 205.9 – 300.7 | 0.14 | 66% / 36% | 7,980 | 29.2 | 4,031 Earth Rune, 806 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 45.4 | 37 – 52.3 | 0.99 | 18% / 66% | 44,050 | 161.2 | 5,202 Fire Rune, 1,040 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 102.2 | 83.1 – 117.1 | 0.44 | 37% / 21% | 6,610 | 24.2 | 4,886 Fire Rune, 977 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Mystic Water Staff + Earth Wave | 120.6 | 98.4 – 137.8 | 0.21 | 37% / 21% | 8,006 | 29.3 | 4,784 Earth Rune, 957 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Mystic Water Staff + Air Surge | 64.4 | 52.3 – 74 | 0.54 | 18% / 69% | 32,064 | 117.4 | 6,116 Air Rune, 2,038 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 44.8 | 36.5 – 51.6 | 1 | 22% / 74% | 60,710 | 222.2 | 5,205 Fire Rune, 1,041 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Mystic Water Staff + Air Surge | 36.1 | 29.4 – 41.5 | 1.25 | 18% / 73% | 42,218 | 154.6 | 6,304 Air Rune, 2,102 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Mystic Water Staff + Air Surge | 108.3 | 88.3 – 124 | 0.32 | 31% / 26% | 11,253 | 41.2 | 5,823 Air Rune, 1,941 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 76.8 | 62.6 – 88.2 | 0.59 | 38% / 57% | 40,294 | 147.5 | 5,027 Fire Rune, 1,006 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Mystic Water Staff + Fire Wave | 137.9 | 113.2 – 157.9 | 0.25 | 62% / 54% | 24,386 | 89.3 | 4,688 Fire Rune, 938 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Mystic Water Staff + Earth Wave | 62.9 | 51 – 72.3 | 0.71 | 33% / 61% | 41,284 | 151.1 | 5,105 Earth Rune, 1,021 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 28 | 22.8 – 32.2 | 1.61 | 17% / 39% | 40,628 | 148.7 | 5,299 Fire Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 12.5 | 10.2 – 14.5 | 5.2 | 13% / 82% | 75,735 | 277.2 | 5,385 Water Rune, 1,077 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Mystic Water Staff + Air Surge | 79.2 | 64.7 – 90.9 | 0.44 | 36% / 61% | 39,749 | 145.5 | 6,017 Air Rune, 2,006 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 28.7 | 23.4 – 33 | 1.57 | 18% / 39% | 22,949 | 84 | 5,295 Fire Rune, 1,059 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Mystic Water Staff + Air Surge | 12 | 9.8 – 13.9 | 3.74 | 1% / 82% | 85,178 | 311.8 | 6,465 Air Rune, 2,155 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Mystic Water Staff + Air Surge | 49 | 40 – 56.5 | 1.12 | 3% / 65% | 43,881 | 160.6 | 6,219 Air Rune, 2,073 Death Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Mystic Water Staff + Air Surge | 36.1 | 29.4 – 41.5 | 1.8 | 39% / 7% | 52,814 | 193.3 | 6,305 Air Rune, 2,102 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Mystic Water Staff + Air Surge | 13.4 | 10.9 – 15.5 | 4.12 | 12% / 8% | 89,074 | 326.1 | 6,456 Air Rune, 2,152 Death Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 29.3 | 23.9 – 33.8 | 2.22 | 12% / 53% | 70,121 | 256.7 | 5,292 Water Rune, 1,058 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Mystic Water Staff + Air Surge | 33.1 | 26.9 – 38 | 1.66 | 26% / 69% | 69,660 | 255 | 6,325 Air Rune, 2,108 Death Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 6.1 | 4.9 – 7 | 10.71 | 9% / 85% | 115,929 | 424.4 | 5,421 Water Rune, 1,084 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Mystic Water Staff + Air Surge | 6.7 | 6 – 61.2 | 9.65 | 52% / 72% | 91,018 | 333.2 | 6,500 Air Rune, 2,167 Death Rune | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Empowered | Mystic Water Staff + Air Surge | 2.7 | 2.4 – 19.7 | 20.08 | 18% / 85% | 90,568 | 331.5 | 6,527 Air Rune, 2,176 Death Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 4.6 | 4.1 – 16.9 | 14.13 | 18% / 59% | 82,339 | 301.4 | 5,429 Water Rune, 1,086 Death Rune | 0.12 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Mystic Water Staff + Air Surge | 19.5 | 15.9 – 22.5 | 2.83 | 2% / 74% | 101,044 | 369.9 | 6,416 Air Rune, 2,138 Death Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 3.8 | 3.1 – 4.4 | 17.09 | 7% / 87% | 148,900 | 545.1 | 5,433 Water Rune, 1,087 Death Rune | 16.62 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 9.3 | 7,703.03 | 12% / 87% | 146,587 | 536.6 | 5,454 Water Rune, 1,091 Death Rune | 12.97 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 0.2 | 0.2 – 30.4 | 256.76 | 39% / 8% | 112,280 | 411 | 5,453 Water Rune, 1,091 Death Rune | 10.51 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 1.7 | 1.4 – 2 | 38.05 | 5% / 89% | 180,274 | 659.9 | 5,445 Water Rune, 1,089 Death Rune | 52.88 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 505.2 | 371.3 – 661.2 | 0.03 | 91% / 6% | 16 | 0.1 | 3,880 Air Rune, 1,293 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 481 | 358.5 – 622.3 | 0.03 | 88% / 9% | 111 | 0.4 | 4,077 Air Rune, 1,359 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 488.9 | 362.8 – 635 | 0.03 | 87% / 3% | 26 | 0.1 | 4,012 Air Rune, 1,338 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 452.7 | 340.3 – 577.8 | 0.03 | 89% / 9% | 74 | 0.3 | 4,308 Air Rune, 1,436 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 419.1 | 318.9 – 527.9 | 0.04 | 84% / 12% | 232 | 0.8 | 4,582 Air Rune, 1,527 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 419.8 | 319.4 – 527.6 | 0.04 | 86% / 11% | 103 | 0.4 | 4,577 Air Rune, 1,526 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Mystic Water Wand + Fire Wave | 376.4 | 290.6 – 467.2 | 0.04 | 78% / 5% | 146 | 0.5 | 4,109 Fire Rune, 822 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Mystic Water Wand + Air Surge | 418.4 | 318.4 – 527.7 | 0.06 | 78% / 15% | 422 | 1.5 | 4,588 Air Rune, 1,529 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 372.5 | 288.1 – 461.4 | 0.04 | 8% / 15% | 270 | 1 | 4,962 Air Rune, 1,654 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Mystic Water Wand + Water Wave | 293.3 | 234.3 – 348 | 0.09 | 57% / 31% | 2,609 | 9.6 | 4,674 Water Rune, 935 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Mystic Water Wand + Air Surge | 351.3 | 271.3 – 429.8 | 0.04 | 82% / 18% | 758 | 2.8 | 5,135 Air Rune, 1,712 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Mystic Water Wand + Earth Wave | 277.8 | 221.6 – 328.3 | 0.09 | 57% / 1% | 804 | 2.9 | 4,778 Earth Rune, 956 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Mystic Water Wand + Water Wave | 157.8 | 129.7 – 180.8 | 0.1 | 44% / 13% | 2,153 | 7.9 | 5,594 Water Rune, 1,119 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Mystic Water Wand + Fire Wave | 121.6 | 99.3 – 138.9 | 0.21 | 29% / 59% | 19,859 | 72.7 | 5,840 Fire Rune, 1,168 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 73.6 | 59.9 – 84.5 | 0.61 | 21% / 53% | 29,197 | 106.9 | 6,166 Fire Rune, 1,233 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Mystic Water Wand + Earth Wave | 283.7 | 227.2 – 335.4 | 0.12 | 71% / 34% | 7,304 | 26.7 | 4,739 Earth Rune, 948 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 41.4 | 33.8 – 47.7 | 1.09 | 16% / 64% | 43,248 | 158.3 | 6,385 Fire Rune, 1,277 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 75.9 | 61.8 – 87.1 | 0.59 | 26% / 2% | 6,479 | 23.7 | 6,151 Fire Rune, 1,230 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Mystic Water Wand + Earth Wave | 93 | 75.9 – 106.4 | 0.27 | 26% / 2% | 7,863 | 28.8 | 6,034 Earth Rune, 1,207 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Mystic Water Wand + Air Surge | 59.2 | 48.1 – 68.1 | 0.59 | 16% / 67% | 31,629 | 115.8 | 7,517 Air Rune, 2,506 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 35.3 | 28.7 – 40.6 | 1.28 | 16% / 73% | 60,463 | 221.3 | 6,427 Fire Rune, 1,285 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Mystic Water Wand + Air Surge | 32.5 | 26.5 – 37.4 | 1.38 | 15% / 72% | 41,724 | 152.7 | 7,735 Air Rune, 2,578 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Mystic Water Wand + Air Surge | 84.5 | 69 – 96.8 | 0.41 | 22% / 25% | 11,001 | 40.3 | 7,311 Air Rune, 2,437 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 105.2 | 85.7 – 120.5 | 0.43 | 49% / 55% | 37,710 | 138.1 | 5,952 Fire Rune, 1,190 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Mystic Water Wand + Fire Wave | 83.7 | 68.3 – 95.9 | 0.42 | 33% / 52% | 24,954 | 91.3 | 6,098 Fire Rune, 1,220 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Mystic Water Wand + Earth Wave | 86.4 | 70.6 – 99 | 0.52 | 44% / 59% | 39,083 | 143.1 | 6,080 Earth Rune, 1,216 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 21 | 17.2 – 24.3 | 2.14 | 12% / 37% | 38,944 | 142.6 | 6,524 Fire Rune, 1,305 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 9.2 | 7.5 – 10.6 | 7.09 | 9% / 81% | 75,382 | 275.9 | 6,604 Water Rune, 1,321 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Mystic Water Wand + Air Surge | 106.3 | 86.8 – 121.8 | 0.33 | 46% / 59% | 37,475 | 137.2 | 7,133 Air Rune, 2,378 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Mystic Water Wand + Fire Wave | 20.7 | 16.9 – 24 | 2.17 | 13% / 37% | 22,020 | 80.6 | 6,526 Fire Rune, 1,305 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Mystic Water Wand + Air Surge | 10.5 | 8.5 – 12.1 | 4.29 | 9% / 82% | 84,658 | 309.9 | 7,914 Air Rune, 2,638 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 63.6 | 51.6 – 73.1 | 0.86 | 4% / 63% | 42,188 | 154.4 | 7,481 Air Rune, 2,494 Death Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Mystic Water Wand + Air Surge | 16.7 | 13.6 – 19.3 | 3.9 | 18% / 69% | 52,935 | 193.8 | 7,864 Air Rune, 2,621 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 11.5 | 9.4 – 13.3 | 4.77 | 1% / 79% | 88,421 | 323.7 | 7,906 Air Rune, 2,635 Death Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 22.8 | 18.6 – 26.4 | 2.85 | 8% / 51% | 67,830 | 248.3 | 6,512 Water Rune, 1,302 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 43.8 | 35.7 – 50.5 | 1.26 | 34% / 67% | 67,542 | 247.2 | 7,643 Air Rune, 2,548 Death Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 4.5 | 3.6 – 5.2 | 14.52 | 6% / 85% | 115,450 | 422.6 | 6,636 Water Rune, 1,327 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Mystic Water Wand + Air Surge | 1.1 | 1 – 32 | 59.54 | 26% / 71% | 90,078 | 329.8 | 7,991 Air Rune, 2,664 Death Rune | 0 | Blackstone Basin |
| Stone Elemental | 60 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 0.8 | 0.7 – 14.6 | 68.19 | 13% / 85% | 90,232 | 330.3 | 7,993 Air Rune, 2,664 Death Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 2.3 | 2 – 12.5 | 28.51 | 13% / 57% | 80,030 | 293 | 6,651 Water Rune, 1,330 Death Rune | 0.11 | Blackstone Basin |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 26.4 | 21.5 – 30.4 | 2.08 | 27% / 73% | 98,858 | 361.9 | 7,785 Air Rune, 2,595 Death Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 2.8 | 2.2 – 3.2 | 23.57 | 5% / 87% | 148,414 | 543.3 | 6,648 Water Rune, 1,330 Death Rune | 16.56 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | — | 0 – 6.9 | ∞ | 9% / 87% |  |  | 0 Water Rune, 0 Death Rune | 0 | Blackstone Basin |
| Blackstone Golem | 71 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | — | 0 – 14.8 | ∞ | 18% / 79% |  |  | 0 Water Rune, 0 Death Rune | 0 | Blackstone Basin |
| Red Dragon | 75 | Hans | 65 | Focused | Mystic Water Wand + Water Wave | 1.2 | 1 – 1.4 | 52.19 | 4% / 88% | 179,755 | 658 | 6,658 Water Rune, 1,332 Death Rune | 52.73 | Dragon's Pass |

### Mốc 60

495 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Rune Spear | 478.8 | 357.3 – 613.8 | 0.03 | 92% / 2% | 15 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Rune Spear | 485.1 | 360.7 – 624.7 | 0.03 | 92% / 3% | 10 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Rune Spear | 473.2 | 354.3 – 605.9 | 0.03 | 91% / 25% | 367 | 1.1 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Rune Spear | 445.9 | 335.6 – 564 | 0.03 | 91% / 3% | 55 | 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Rune Spear | 448.5 | 336.9 – 567.4 | 0.03 | 92% / 4% | 24 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Rune Spear | 413.4 | 314.9 – 513.9 | 0.04 | 9% / 4% | 71 | 0.2 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Rune Spear | 384.7 | 295.8 – 475.7 | 0.04 | 87% / 52% | 2,002 | 6.2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Rune Spear | 400.8 | 305.8 – 501.8 | 0.06 | 85% / 6% | 251 | 0.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Rune Spear | 370.9 | 287 – 455.8 | 0.04 | 87% / 6% | 145 | 0.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Rune Spear | 410.8 | 313.1 – 511.1 | 0.06 | 88% / 1% | 304 | 0.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Rune Spear | 369.3 | 285.8 – 451.8 | 0.04 | 88% / 7% | 323 | 1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Rune Spear | 342.2 | 264 – 416.4 | 0.07 | 79% / 72% | 6,206 | 19.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Rune Spear | 232.2 | 189.1 – 270 | 0.07 | 73% / 76% | 12,764 | 39.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Rune Spear | 328.7 | 256 – 397 | 0.08 | 84% / 18% | 2,747 | 8.5 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Rune Spear | 271 | 215.8 – 318.8 | 0.17 | 81% / 17% | 4,472 | 13.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Rune Spear | 292.1 | 233.6 – 346.6 | 0.12 | 76% / 13% | 2,971 | 9.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Rune Spear | 204.2 | 167.2 – 235.8 | 0.22 | 72% / 23% | 8,394 | 26 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Rune Spear | 156.6 | 128.7 – 179.4 | 0.29 | 58% / 83% | 26,615 | 82.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Rune Spear | 185.6 | 152.8 – 212.7 | 0.14 | 58% / 83% | 31,762 | 98.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Rune Spear | 269.4 | 214.8 – 317.7 | 0.13 | 71% / 26% | 6,448 | 20 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Rune Spear | 190.6 | 156.6 – 218.8 | 0.24 | 77% / 3% | 14,330 | 44.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Rune Spear | 182.5 | 150.5 – 208.9 | 0.25 | 75% / 31% | 10,786 | 33.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Rune Spear | 164.2 | 135.3 – 187.8 | 0.21 | 51% / 86% | 36,281 | 112.4 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Rune Spear | 119.7 | 97.6 – 136.8 | 0.38 | 56% / 22% | 15,071 | 46.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Rune Spear | 127.8 | 104.6 – 145.8 | 0.27 | 52% / 22% | 10,310 | 31.9 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Rune Spear | 130.3 | 106.7 – 148.7 | 0.34 | 69% / 23% | 14,962 | 46.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Rune Spear | 50.1 | 41 – 57.8 | 0.9 | 29% / 88% | 91,997 | 285.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Rune Spear | 85.9 | 70.2 – 98.5 | 0.76 | 67% / 47% | 30,709 | 95.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Rune Spear | 140.2 | 115.1 – 160.4 | 0.25 | 7% / 23% | 14,506 | 45 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Rune Spear | 49.9 | 40.8 – 57.6 | 0.9 | 3% / 89% | 52,682 | 163.2 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Rune Spear | 85.3 | 69.7 – 97.7 | 0.53 | 54% / 53% | 39,379 | 122 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Rune Spear | 108.8 | 88.7 – 124.6 | 0.51 | 66% / 26% | 17,041 | 52.8 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Rune Spear | 31.3 | 25.5 – 36 | 2.08 | 31% / 33% | 25,332 | 78.5 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Rune Spear | 97.3 | 79.2 – 111.3 | 0.56 | 67% / 46% | 37,182 | 115.2 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Rune Spear | 54.1 | 44.1 – 62.3 | 1.2 | 2% / 9% | 117,748 | 364.9 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Rune Spear | 79.9 | 65.2 – 91.7 | 0.69 | 62% / 3% | 29,484 | 91.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Rune Spear | 53 | 43.2 – 61 | 1.23 | 57% / 59% | 61,347 | 190.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Rune Spear | 6.9 | 6.1 – 54.4 | 9.47 | 42% / 39% | 50,323 | 155.9 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Stab | Rune Spear | 26.2 | 21.4 – 30.2 | 3.05 | 25% / 41% | 35,804 | 111 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Stab | Rune Spear | 22.5 | 19.9 – 93.7 | 2.45 | 71% / 6% | 50,575 | 156.7 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Rune Spear | 8.6 | 7.6 – 30.3 | 7.56 | 31% / 91% | 128,037 | 396.8 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Stab | Rune Spear | 23.5 | 19.2 – 27.2 | 3.4 | 25% / 46% | 69,195 | 214.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Rune Spear | 54.5 | 44.4 – 62.7 | 1.01 | 53% / 37% | 49,851 | 154.5 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Rune Spear | 36.6 | 29.8 – 42.1 | 1.77 | 46% / 67% | 91,397 | 283.2 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Rune Spear | 6.3 | 5.6 – 66.9 | 10.24 | 64% / 68% | 93,966 | 291.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Stab | Rune Spear | 32.6 | 26.6 – 37.5 | 2.45 | 35% / 68% | 90,355 | 280 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Stab | Rune Spear | 12.3 | 10.1 – 14.3 | 6.49 | 17% / 91% | 118,934 | 368.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Rune Spear | 27.2 | 22.2 – 31.4 | 2.94 | 38% / 48% | 81,943 | 253.9 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Stab | Rune Spear | 0.5 | 0.4 – 28.3 | 142.15 | 33% / 53% | 75,021 | 232.5 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Stab | Rune Spear | 15.6 | 12.7 – 18 | 5.14 | 21% / 47% | 69,081 | 214.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Stab | Rune Spear | 10.5 | 8.6 – 12.1 | 7.63 | 17% / 91% | 130,028 | 402.9 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Stab | Rune Spear | 14.5 | 11.8 – 16.8 | 5.52 | 22% / 49% | 77,380 | 239.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Stab | Rune Spear | 9.1 | 7.4 – 10.5 | 8.8 | 16% / 91% | 131,738 | 408.2 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Rune Spear | 6.4 | 5.2 – 7.4 | 12.47 | 11% / 92% | 160,086 | 496.1 |  | 5.65 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Rune Spear | 18 | 14.7 – 20.8 | 3.61 | 36% / 73% | 123,155 | 381.6 |  | 0.1 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Slash | Rune 2H Sword | 459.9 | 344.7 – 584.3 | 0.03 | 92% / 2% | 16 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Rune 2H Sword | 468.6 | 351.4 – 597.9 | 0.03 | 92% / 3% | 10 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Rune 2H Sword | 453.3 | 340.5 – 577 | 0.03 | 91% / 25% | 382 | 1.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Rune 2H Sword | 427.1 | 324.6 – 534.7 | 0.04 | 9% / 3% | 57 | 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Rune 2H Sword | 431.2 | 327.5 – 540.5 | 0.04 | 91% / 4% | 25 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Rune 2H Sword | 408.8 | 311.6 – 507 | 0.04 | 9% / 4% | 72 | 0.2 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Rune 2H Sword | 367.3 | 284.2 – 450.8 | 0.04 | 85% / 52% | 2,060 | 6.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Rune 2H Sword | 389.4 | 298.3 – 483 | 0.06 | 86% / 6% | 256 | 0.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Rune 2H Sword | 376 | 290.1 – 461.4 | 0.04 | 88% / 6% | 144 | 0.4 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Rune 2H Sword | 397.5 | 303.3 – 494.6 | 0.06 | 88% / 1% | 311 | 1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Rune 2H Sword | 343.1 | 264.6 – 417.7 | 0.04 | 83% / 7% | 337 | 1.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Rune 2H Sword | 319.2 | 250.3 – 383.4 | 0.08 | 74% / 72% | 6,429 | 19.9 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Rune 2H Sword | 220.8 | 180.9 – 255.9 | 0.07 | 71% / 76% | 12,958 | 40.1 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Rune 2H Sword | 319.2 | 250.3 – 383.4 | 0.08 | 81% / 18% | 2,787 | 8.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Rune 2H Sword | 263 | 211.1 – 308.6 | 0.17 | 8% / 17% | 4,522 | 14 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Rune 2H Sword | 274.9 | 218.8 – 325.1 | 0.13 | 7% / 13% | 3,045 | 9.4 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Rune 2H Sword | 209.4 | 171.8 – 242.5 | 0.21 | 75% / 23% | 8,337 | 25.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Rune 2H Sword | 132 | 108.1 – 150.5 | 0.34 | 47% / 83% | 27,409 | 84.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Rune 2H Sword | 152.1 | 124.9 – 174.1 | 0.16 | 47% / 83% | 33,099 | 102.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Rune 2H Sword | 278.6 | 222.3 – 329.2 | 0.13 | 75% / 26% | 6,364 | 19.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Rune 2H Sword | 179.4 | 148.2 – 205.2 | 0.25 | 72% / 3% | 14,532 | 45 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Rune 2H Sword | 174.4 | 144.1 – 199.2 | 0.26 | 74% / 31% | 10,896 | 33.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Rune 2H Sword | 129.3 | 105.9 – 147.5 | 0.27 | 39% / 86% | 37,833 | 117.2 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Rune 2H Sword | 96 | 78.2 – 109.8 | 0.47 | 43% / 22% | 15,485 | 48 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Rune 2H Sword | 143.2 | 117.6 – 163.8 | 0.24 | 6% / 22% | 10,124 | 31.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Rune 2H Sword | 81.4 | 66.4 – 93.4 | 0.55 | 41% / 23% | 15,822 | 49 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Rune 2H Sword | 45.8 | 37.4 – 52.8 | 0.98 | 26% / 88% | 92,425 | 286.4 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Rune 2H Sword | 76.7 | 62.5 – 88 | 0.85 | 59% / 47% | 31,027 | 96.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Rune 2H Sword | 94.4 | 77 – 108 | 0.37 | 45% / 23% | 15,295 | 47.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Rune 2H Sword | 37.7 | 30.7 – 43.4 | 1.19 | 23% / 89% | 53,374 | 165.4 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Rune 2H Sword | 96 | 78.2 – 109.8 | 0.47 | 61% / 53% | 38,909 | 120.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Rune 2H Sword | 66.4 | 53.9 – 76.2 | 0.83 | 38% / 26% | 17,870 | 55.4 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Rune 2H Sword | 49.1 | 40.1 – 56.7 | 1.32 | 5% / 33% | 24,857 | 77 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Rune 2H Sword | 95.5 | 77.8 – 109.3 | 0.58 | 64% / 46% | 37,254 | 115.5 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Rune 2H Sword | 47.5 | 38.8 – 54.8 | 1.37 | 18% / 9% | 118,582 | 367.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Rune 2H Sword | 44.5 | 36.3 – 51.3 | 1.24 | 33% / 3% | 30,642 | 95 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Rune 2H Sword | 43.2 | 35.2 – 49.8 | 1.5 | 46% / 59% | 61,995 | 192.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Rune 2H Sword | 10.4 | 9.2 – 65.5 | 6.24 | 51% / 39% | 50,139 | 155.4 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Rune 2H Sword | 41.6 | 33.9 – 47.9 | 1.93 | 4% / 41% | 35,229 | 109.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Slash | Rune 2H Sword | 23.5 | 20.8 – 86 | 2.34 | 65% / 6% | 50,523 | 156.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Rune 2H Sword | 7.3 | 6.5 – 23.4 | 8.89 | 23% / 91% | 128,206 | 397.3 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Slash | Rune 2H Sword | 18.1 | 14.8 – 20.9 | 4.42 | 19% / 46% | 69,587 | 215.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Rune 2H Sword | 26.9 | 21.9 – 31 | 2.05 | 25% / 37% | 51,335 | 159.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Rune 2H Sword | 28.7 | 23.4 – 33.1 | 2.26 | 35% / 67% | 92,164 | 285.6 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Rune 2H Sword | 7.2 | 6.4 – 57.1 | 8.99 | 55% / 68% | 93,881 | 290.9 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Rune 2H Sword | 40.4 | 32.9 – 46.5 | 1.98 | 43% / 68% | 89,613 | 277.7 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Slash | Rune 2H Sword | 9.2 | 7.5 – 10.6 | 8.7 | 13% / 91% | 119,318 | 369.8 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Slash | Rune 2H Sword | 12.6 | 10.3 – 14.6 | 6.35 | 17% / 48% | 83,198 | 257.8 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Slash | Rune 2H Sword | 1.5 | 1.3 – 42.2 | 44.1 | 5% / 53% | 74,943 | 232.2 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Slash | Rune 2H Sword | 20.2 | 16.5 – 23.3 | 3.97 | 27% / 47% | 68,752 | 213.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Slash | Rune 2H Sword | 8 | 6.5 – 9.2 | 10.01 | 12% / 91% | 130,363 | 404 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Rune 2H Sword | 23 | 18.8 – 26.6 | 3.47 | 35% / 49% | 76,696 | 237.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Slash | Rune 2H Sword | 7 | 5.7 – 8 | 11.52 | 12% / 91% | 132,028 | 409.1 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Slash | Rune 2H Sword | 5.8 | 4.7 – 6.7 | 13.85 | 1% / 92% | 160,191 | 496.4 |  | 5.66 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Slash | Rune 2H Sword | 13.7 | 11.2 – 15.8 | 4.75 | 28% / 73% | 123,708 | 383.4 |  | 0.1 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Crush | Rune Mallet | 448.5 | 337 – 566.8 | 0.03 | 93% / 2% | 16 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Rune Mallet | 453.3 | 339.7 – 574.2 | 0.03 | 92% / 3% | 10 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Rune Mallet | 438.1 | 331.4 – 551 | 0.03 | 91% / 25% | 393 | 1.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Rune Mallet | 410.9 | 313.1 – 507.8 | 0.04 | 92% / 3% | 59 | 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Rune Mallet | 415.4 | 316.3 – 514.5 | 0.04 | 92% / 4% | 26 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Rune Mallet | 393.3 | 300.2 – 483.2 | 0.04 | 9% / 4% | 74 | 0.2 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Rune Mallet | 368.2 | 284.6 – 448.9 | 0.04 | 89% / 52% | 2,057 | 6.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Rune Mallet | 390.8 | 298.3 – 481.4 | 0.06 | 89% / 6% | 255 | 0.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Rune Mallet | 363.6 | 281.2 – 444.9 | 0.04 | 87% / 6% | 146 | 0.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Rune Mallet | 385.8 | 295.6 – 477.4 | 0.07 | 88% / 1% | 317 | 1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Rune Mallet | 337.9 | 261.5 – 410.3 | 0.04 | 84% / 7% | 340 | 1.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Rune Mallet | 336.3 | 260.5 – 407.9 | 0.07 | 84% / 72% | 6,263 | 19.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Rune Mallet | 224.6 | 183.8 – 260.5 | 0.07 | 73% / 76% | 12,892 | 40 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Rune Mallet | 318.3 | 249.8 – 382.1 | 0.08 | 84% / 18% | 2,791 | 8.7 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Rune Mallet | 267.6 | 213.8 – 315.1 | 0.17 | 8% / 17% | 4,493 | 13.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Rune Mallet | 305 | 241.6 – 363.9 | 0.12 | 81% / 13% | 2,916 | 9 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Rune Mallet | 193.2 | 159 – 222.1 | 0.23 | 72% / 23% | 8,512 | 26.4 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Rune Mallet | 180.4 | 149 – 206.4 | 0.25 | 71% / 83% | 25,846 | 80.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Rune Mallet | 214.2 | 175.5 – 248.3 | 0.12 | 71% / 83% | 30,620 | 94.9 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Rune Mallet | 263.7 | 211.5 – 309.7 | 0.13 | 71% / 26% | 6,498 | 20.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Rune Mallet | 188.1 | 154.7 – 215.8 | 0.24 | 76% / 3% | 14,374 | 44.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Rune Mallet | 174.4 | 144.1 – 199.3 | 0.26 | 74% / 31% | 10,895 | 33.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Rune Mallet | 199.7 | 164 – 230.2 | 0.17 | 66% / 86% | 34,704 | 107.5 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Rune Mallet | 139.9 | 114.8 – 160.1 | 0.32 | 68% / 22% | 14,717 | 45.6 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Rune Mallet | 168.6 | 139.1 – 192.7 | 0.21 | 74% / 22% | 9,816 | 30.4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Rune Mallet | 90.2 | 73.7 – 103.3 | 0.5 | 45% / 23% | 15,668 | 48.5 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Rune Mallet | 49.8 | 40.6 – 57.4 | 0.91 | 29% / 88% | 92,036 | 285.2 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Rune Mallet | 83.9 | 68.5 – 96.1 | 0.78 | 65% / 47% | 30,779 | 95.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Rune Mallet | 102.7 | 83.5 – 117.7 | 0.34 | 5% / 23% | 15,152 | 47 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Rune Mallet | 77.8 | 63.5 – 89.4 | 0.58 | 49% / 89% | 51,102 | 158.4 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Rune Mallet | 86.2 | 70.5 – 98.8 | 0.52 | 54% / 53% | 39,338 | 121.9 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Rune Mallet | 72.2 | 58.7 – 82.9 | 0.76 | 42% / 26% | 17,757 | 55 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Rune Mallet | 34.8 | 28.3 – 40 | 1.87 | 35% / 33% | 25,239 | 78.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Rune Mallet | 95.1 | 77.5 – 108.8 | 0.58 | 64% / 46% | 37,274 | 115.5 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Rune Mallet | 53.3 | 43.5 – 61.4 | 1.22 | 2% / 9% | 117,850 | 365.2 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Rune Mallet | 48.6 | 39.7 – 56.1 | 1.13 | 36% / 3% | 30,507 | 94.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Rune Mallet | 50.4 | 41.1 – 58.1 | 1.29 | 54% / 59% | 61,520 | 190.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Rune Mallet | 17.9 | 15.8 – 86.5 | 3.64 | 67% / 39% | 49,756 | 154.2 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Crush | Rune Mallet | 29 | 23.7 – 33.4 | 2.76 | 28% / 41% | 35,699 | 110.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Rune Mallet | 29.1 | 25.8 – 91.2 | 1.89 | 7% / 6% | 50,227 | 155.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Rune Mallet | 17.3 | 15.3 – 47.1 | 3.76 | 48% / 91% | 126,895 | 393.2 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Crush | Rune Mallet | 35 | 28.5 – 40.3 | 2.29 | 38% / 46% | 68,365 | 211.8 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Rune Mallet | 29.2 | 23.8 – 33.6 | 1.89 | 28% / 37% | 51,212 | 158.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Rune Mallet | 34 | 27.7 – 39.1 | 1.91 | 42% / 67% | 91,655 | 284 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Rune Mallet | 11 | 9.7 – 64.8 | 5.93 | 62% / 68% | 93,521 | 289.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Crush | Rune Mallet | 33 | 26.9 – 38 | 2.43 | 35% / 68% | 90,318 | 279.9 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Rune Mallet | 20.2 | 16.5 – 23.4 | 3.96 | 29% / 91% | 117,965 | 365.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Crush | Rune Mallet | 13.8 | 11.2 – 15.9 | 5.82 | 19% / 48% | 83,099 | 257.5 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Crush | Rune Mallet | 2.1 | 1.8 – 31.2 | 31.33 | 36% / 53% | 74,897 | 232.1 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Rune Mallet | 33.2 | 27.1 – 38.2 | 2.41 | 45% / 47% | 67,817 | 210.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Rune Mallet | 17.4 | 14.2 – 20.1 | 4.6 | 27% / 91% | 129,101 | 400.1 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Crush | Rune Mallet | 16 | 13 – 18.4 | 5.01 | 24% / 49% | 77,262 | 239.4 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Rune Mallet | 15.1 | 12.3 – 17.4 | 5.3 | 27% / 91% | 130,926 | 405.7 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Crush | Rune Mallet | 6.5 | 5.2 – 7.5 | 12.38 | 11% / 92% | 160,079 | 496.1 |  | 5.65 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Crush | Rune Mallet | 16.6 | 13.6 – 19.2 | 3.92 | 33% / 73% | 123,334 | 382.2 |  | 0.1 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Block | Rune 2H Sword | 462.2 | 346.5 – 587.9 | 0.03 | 93% / 2% | 15 | 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Rune 2H Sword | 469.5 | 352 – 599.2 | 0.03 | 93% / 3% | 9 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Rune 2H Sword | 454.3 | 340.5 – 578.5 | 0.03 | 91% / 24% | 365 | 1.1 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Rune 2H Sword | 432.1 | 328.1 – 541.8 | 0.04 | 92% / 3% | 54 | 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Rune 2H Sword | 432.3 | 328.2 – 542.1 | 0.04 | 92% / 4% | 24 | 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Rune 2H Sword | 405.2 | 309.1 – 502 | 0.04 | 89% / 4% | 69 | 0.2 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Rune 2H Sword | 371.8 | 287.6 – 456.8 | 0.04 | 87% / 5% | 1,972 | 6.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Rune 2H Sword | 390 | 298.6 – 483.7 | 0.06 | 86% / 6% | 245 | 0.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Rune 2H Sword | 368.7 | 285.3 – 452.7 | 0.04 | 85% / 5% | 139 | 0.4 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Rune 2H Sword | 398.8 | 304.2 – 495.5 | 0.06 | 88% / 9% | 298 | 0.9 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Rune 2H Sword | 347.7 | 268.3 – 424.5 | 0.04 | 85% / 7% | 321 | 1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Rune 2H Sword | 329.9 | 256.7 – 398.6 | 0.08 | 77% / 71% | 6,238 | 19.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Rune 2H Sword | 223.3 | 182.7 – 258.8 | 0.07 | 72% / 76% | 12,782 | 39.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Rune 2H Sword | 321.1 | 251.4 – 386 | 0.08 | 82% / 17% | 2,664 | 8.2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Rune 2H Sword | 263.2 | 211.2 – 308.9 | 0.17 | 8% / 16% | 4,332 | 13.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Rune 2H Sword | 308.8 | 243.9 – 369.1 | 0.11 | 83% / 13% | 2,778 | 8.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Rune 2H Sword | 209.1 | 171.5 – 242.1 | 0.21 | 75% / 22% | 7,993 | 24.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Rune 2H Sword | 152.2 | 124.9 – 174.2 | 0.3 | 55% / 83% | 26,599 | 82.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Rune 2H Sword | 174.8 | 144.4 – 199.7 | 0.14 | 55% / 83% | 32,005 | 99.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Rune 2H Sword | 278.5 | 222.2 – 329.1 | 0.13 | 75% / 24% | 6,099 | 18.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Rune 2H Sword | 181.1 | 149.5 – 207.2 | 0.25 | 73% / 28% | 13,898 | 43.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Rune 2H Sword | 174.7 | 144.3 – 199.6 | 0.26 | 74% / 29% | 10,438 | 32.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Rune 2H Sword | 152.7 | 125.4 – 174.8 | 0.23 | 47% / 85% | 36,624 | 113.5 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Rune 2H Sword | 148.9 | 122.2 – 170.4 | 0.3 | 72% / 21% | 13,952 | 43.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Rune 2H Sword | 141.2 | 115.9 – 161.6 | 0.25 | 59% / 21% | 9,726 | 30.1 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Rune 2H Sword | 93.8 | 76.5 – 107.3 | 0.48 | 48% / 22% | 14,953 | 46.3 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Rune 2H Sword | 46.7 | 38.1 – 53.9 | 0.96 | 27% / 88% | 92,054 | 285.3 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Rune 2H Sword | 77.7 | 63.4 – 89.2 | 0.84 | 6% / 45% | 29,700 | 92 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Rune 2H Sword | 107.4 | 87.6 – 123 | 0.33 | 52% / 22% | 14,443 | 44.8 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Rune 2H Sword | 45.4 | 37 – 52.3 | 0.99 | 28% / 88% | 52,782 | 163.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Rune 2H Sword | 95.2 | 77.5 – 108.9 | 0.47 | 61% / 51% | 37,589 | 116.5 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Rune 2H Sword | 76.5 | 62.4 – 87.8 | 0.72 | 44% / 25% | 16,936 | 52.5 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Rune 2H Sword | 26.3 | 21.4 – 30.3 | 2.47 | 26% / 32% | 24,405 | 75.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Rune 2H Sword | 95.5 | 77.8 – 109.3 | 0.58 | 64% / 45% | 35,703 | 110.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Rune 2H Sword | 48.2 | 39.4 – 55.7 | 1.35 | 19% / 9% | 118,230 | 366.4 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Rune 2H Sword | 51.5 | 42 – 59.3 | 1.07 | 38% / 29% | 29,147 | 90.3 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Rune 2H Sword | 44 | 35.9 – 50.7 | 1.48 | 46% / 58% | 60,333 | 187 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Rune 2H Sword | 10.2 | 9 – 64.2 | 6.37 | 5% / 38% | 48,061 | 148.9 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Block | Rune 2H Sword | 21.8 | 17.8 – 25.2 | 3.67 | 21% / 4% | 34,472 | 106.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Block | Rune 2H Sword | 24 | 21.3 – 88 | 2.29 | 66% / 58% | 49,210 | 152.5 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Rune 2H Sword | 8.9 | 7.9 – 28.3 | 7.33 | 28% / 91% | 127,776 | 396 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Rune 2H Sword | 41.8 | 34.1 – 48.1 | 1.91 | 45% / 44% | 65,046 | 201.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Rune 2H Sword | 31.2 | 25.4 – 35.9 | 1.76 | 29% / 36% | 48,972 | 151.8 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Rune 2H Sword | 29.1 | 23.8 – 33.6 | 2.23 | 35% / 66% | 90,496 | 280.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Rune 2H Sword | 7.4 | 6.6 – 58.5 | 8.77 | 56% / 67% | 92,290 | 286 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Block | Rune 2H Sword | 39.3 | 32 – 45.2 | 2.04 | 42% / 66% | 88,150 | 273.2 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Block | Rune 2H Sword | 11.2 | 9.1 – 12.9 | 7.17 | 16% / 91% | 118,883 | 368.4 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Block | Rune 2H Sword | 14.6 | 11.9 – 16.9 | 5.47 | 2% / 46% | 79,574 | 246.6 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Block | Rune 2H Sword | 0.8 | 0.7 – 23.7 | 79.78 | 27% / 51% | 72,416 | 224.4 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Block | Rune 2H Sword | 19.2 | 15.7 – 22.1 | 4.18 | 25% / 45% | 65,955 | 204.4 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Block | Rune 2H Sword | 9.7 | 7.9 – 11.2 | 8.26 | 15% / 91% | 129,931 | 402.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Block | Rune 2H Sword | 12.1 | 9.8 – 13.9 | 6.64 | 18% / 47% | 74,440 | 230.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Block | Rune 2H Sword | 8.4 | 6.9 – 9.7 | 9.49 | 15% / 91% | 131,627 | 407.9 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Block | Rune 2H Sword | 5.8 | 4.7 – 6.7 | 13.72 | 1% / 92% | 159,976 | 495.7 |  | 5.65 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Block | Rune 2H Sword | 13.8 | 11.3 – 16 | 4.71 | 28% / 72% | 122,111 | 378.4 |  | 0.1 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Accurate | Hard Oak Bow | 472.2 | 353.8 – 603.5 | 0.03 | 92% / 3% | 37 | 0.1 | 622 Rune Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Hard Oak Bow | 478.4 | 357.2 – 613.3 | 0.03 | 91% / 4% | 31 | 0.1 | 615 Rune Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Hard Oak Bow | 485.6 | 361 – 625.7 | 0.03 | 92% / 3% | 14 | 0 | 606 Rune Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Hard Oak Bow | 428.1 | 325.3 – 535.8 | 0.04 | 9% / 5% | 126 | 0.4 | 676 Rune Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Hard Oak Bow | 434.5 | 329.4 – 546.6 | 0.04 | 9% / 5% | 66 | 0.2 | 668 Rune Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Hard Oak Bow | 397.3 | 303.1 – 489.4 | 0.04 | 9% / 6% | 160 | 0.5 | 714 Rune Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Hard Oak Bow | 405.4 | 309.2 – 502.3 | 0.04 | 89% / 6% | 88 | 0.3 | 704 Rune Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Hard Oak Bow | 381.8 | 294 – 475.4 | 0.07 | 83% / 9% | 490 | 1.5 | 733 Rune Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Hard Oak Bow | 350.1 | 270.3 – 425.5 | 0.04 | 88% / 9% | 323 | 1 | 772 Rune Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Hard Oak Bow | 376.5 | 290.6 – 467.4 | 0.07 | 83% / 13% | 663 | 2 | 740 Rune Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Hard Oak Bow | 312.4 | 246.1 – 374 | 0.05 | 81% / 1% | 723 | 2.2 | 818 Rune Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Hard Oak Bow | 367.7 | 284.5 – 454.2 | 0.07 | 84% / 11% | 460 | 1.4 | 750 Rune Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Hard Oak Bow | 262.7 | 210.9 – 308.2 | 0.06 | 81% / 14% | 1,391 | 4.3 | 879 Rune Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Hard Oak Bow | 278.7 | 222.4 – 329.3 | 0.09 | 74% / 26% | 5,367 | 16.6 | 859 Rune Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Hard Oak Bow | 203.9 | 167 – 235.5 | 0.22 | 66% / 23% | 8,306 | 25.7 | 951 Rune Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Hard Oak Bow | 256.4 | 206.1 – 301.1 | 0.14 | 75% / 2% | 5,625 | 17.4 | 886 Rune Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Hard Oak Bow | 135.2 | 110.8 – 154.5 | 0.33 | 52% / 3% | 14,640 | 45.4 | 1,035 Rune Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Hard Oak Bow | 201.5 | 165.2 – 232.5 | 0.22 | 73% / 21% | 4,566 | 14.2 | 954 Rune Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Hard Oak Bow | 235.4 | 191.2 – 274.3 | 0.11 | 73% / 21% | 5,401 | 16.7 | 912 Rune Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Hard Oak Bow | 178.6 | 147.6 – 204.2 | 0.2 | 51% / 34% | 11,309 | 35 | 982 Rune Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Hard Oak Bow | 128.1 | 104.9 – 146.2 | 0.35 | 58% / 42% | 25,698 | 79.6 | 1,043 Rune Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Hard Oak Bow | 119.7 | 97.7 – 136.8 | 0.38 | 55% / 41% | 18,112 | 56.1 | 1,054 Rune Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Hard Oak Bow | 221.2 | 181.2 – 256.4 | 0.16 | 69% / 27% | 8,066 | 25 | 929 Rune Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Hard Oak Bow | 99.3 | 80.7 – 113.8 | 0.45 | 55% / 33% | 26,449 | 82 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Hard Oak Bow | 95.2 | 77.5 – 108.9 | 0.37 | 45% / 3% | 16,334 | 50.6 | 1,084 Rune Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Hard Oak Bow | 57.5 | 46.8 – 66.2 | 0.78 | 34% / 35% | 27,162 | 84.2 | 1,130 Rune Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Hard Oak Bow | 100.2 | 81.4 – 114.7 | 0.45 | 56% / 4% | 31,538 | 97.7 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Hard Oak Bow | 41.9 | 34.2 – 48.2 | 1.55 | 38% / 61% | 46,880 | 145.3 | 1,149 Rune Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Hard Oak Bow | 67.3 | 54.6 – 77.3 | 0.52 | 37% / 35% | 26,166 | 81.1 | 1,118 Rune Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Hard Oak Bow | 92.4 | 75.4 – 105.7 | 0.49 | 54% / 4% | 18,299 | 56.7 | 1,087 Rune Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Hard Oak Bow | 41.3 | 33.7 – 47.6 | 1.09 | 29% / 63% | 54,698 | 169.5 | 1,149 Rune Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Hard Oak Bow | 45.3 | 36.9 – 52.2 | 1.22 | 32% / 4% | 30,080 | 93.2 | 1,145 Rune Arrows | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Hard Oak Bow | 38.4 | 31.3 – 44.2 | 1.69 | 48% / 5% | 42,280 | 131 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Hard Oak Bow | 48.5 | 39.6 – 56 | 1.13 | 38% / 59% | 54,830 | 169.9 | 1,141 Rune Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Hard Oak Bow | 114.4 | 93.3 – 130.9 | 0.57 | 42% / 54% | 55,175 | 171 | 1,060 Rune Arrows | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Hard Oak Bow | 30.2 | 24.6 – 34.8 | 1.82 | 27% / 45% | 50,759 | 157.3 | 1,163 Rune Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Hard Oak Bow | 21.5 | 17.5 – 24.8 | 3.03 | 27% / 7% | 81,813 | 253.5 | 1,174 Rune Arrows | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Hard Oak Bow | 1 | 0.9 – 38.5 | 66.88 | 35% / 53% | 73,762 | 228.6 | 1,199 Rune Arrows | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Hard Oak Bow | 32.5 | 26.5 – 37.4 | 2.46 | 38% / 59% | 55,384 | 171.6 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Accurate | Hard Oak Bow | 6.3 | 5.6 – 54.1 | 8.66 | 49% / 7% | 65,549 | 203.1 | 1,192 Rune Arrows | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Hard Oak Bow | 16.9 | 15 – 54.9 | 3.84 | 52% / 6% | 71,837 | 222.6 | 1,179 Rune Arrows | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Hard Oak Bow | 19.4 | 15.8 – 22.4 | 4.13 | 25% / 62% | 102,290 | 317 | 1,176 Rune Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Hard Oak Bow | 18 | 14.7 – 20.8 | 3.06 | 21% / 55% | 81,456 | 252.4 | 1,178 Rune Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Hard Oak Bow | 13.9 | 11.4 – 16.1 | 4.66 | 21% / 75% | 113,299 | 351.1 | 1,183 Rune Arrows | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Hard Oak Bow | 0.4 | 0.4 – 31.2 | 154.19 | 35% / 76% | 113,602 | 352 | 1,200 Rune Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Accurate | Hard Oak Bow | 14.4 | 11.7 – 16.6 | 5.57 | 18% / 74% | 109,164 | 338.3 | 1,182 Rune Arrows | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Accurate | Hard Oak Bow | 25.2 | 20.5 – 29 | 3.18 | 33% / 63% | 70,051 | 217.1 | 1,169 Rune Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Accurate | Hard Oak Bow | 8.3 | 6.8 – 9.6 | 9.61 | 14% / 63% | 118,480 | 367.1 | 1,190 Rune Arrows | 0.39 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Hard Oak Bow | — | 0 – 32.7 | ∞ | 47% / 68% |  |  | 0 Rune Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Accurate | Hard Oak Bow | 10.8 | 8.8 – 12.5 | 7.39 | 18% / 6% | 94,434 | 292.6 | 1,187 Rune Arrows | 0.01 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Accurate | Hard Oak Bow | 21.7 | 17.7 – 25.1 | 3.69 | 32% / 64% | 78,537 | 243.4 | 1,173 Rune Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Hard Oak Bow | 17.8 | 14.5 – 20.5 | 4.51 | 33% / 65% | 109,142 | 338.2 | 1,178 Rune Arrows | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Accurate | Hard Oak Bow | 18.8 | 15.3 – 21.7 | 4.26 | 31% / 65% | 80,910 | 250.7 | 1,177 Rune Arrows | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Accurate | Hard Oak Bow | 15.1 | 12.3 – 17.4 | 5.31 | 25% / 7% | 106,593 | 330.3 | 1,182 Rune Arrows | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Accurate | Hard Oak Bow | 6.6 | 5.4 – 7.6 | 9.85 | 16% / 79% | 144,780 | 448.6 | 1,192 Rune Arrows | 2.99 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Powerful | Rune 2H Crossbow | 442.9 | 333.4 – 558.3 | 0.03 | 92% / 3% | 39 | 0.1 | 548 Emerald Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Rune 2H Crossbow | 439.3 | 331.4 – 552.5 | 0.03 | 92% / 4% | 33 | 0.1 | 552 Emerald Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Rune 2H Crossbow | 441.6 | 332.8 – 556.4 | 0.03 | 92% / 3% | 15 | 0.1 | 550 Emerald Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Rune 2H Crossbow | 392 | 299.2 – 481.1 | 0.04 | 9% / 5% | 134 | 0.4 | 600 Emerald Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Rune 2H Crossbow | 406.8 | 310.2 – 504.1 | 0.04 | 9% / 5% | 70 | 0.2 | 585 Emerald Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Rune 2H Crossbow | 375.2 | 287.9 – 458.2 | 0.04 | 9% / 6% | 166 | 0.5 | 618 Emerald Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Rune 2H Crossbow | 391 | 298.4 – 479.4 | 0.04 | 9% / 6% | 90 | 0.3 | 601 Emerald Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Rune 2H Crossbow | 379.6 | 292.6 – 467.4 | 0.07 | 88% / 9% | 491 | 1.5 | 613 Emerald Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Rune 2H Crossbow | 335.1 | 259.8 – 405.7 | 0.04 | 86% / 9% | 330 | 1 | 658 Emerald Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Rune 2H Crossbow | 359.3 | 277.7 – 441.6 | 0.07 | 82% / 13% | 682 | 2.1 | 634 Emerald Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Rune 2H Crossbow | 310.7 | 245.1 – 371.8 | 0.05 | 86% / 1% | 725 | 2.2 | 683 Emerald Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Rune 2H Crossbow | 348.4 | 268.9 – 423.9 | 0.07 | 87% / 11% | 474 | 1.5 | 645 Emerald Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Rune 2H Crossbow | 264.9 | 212.2 – 311.1 | 0.06 | 82% / 14% | 1,386 | 4.3 | 730 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Rune 2H Crossbow | 280.8 | 224.3 – 331.6 | 0.09 | 75% / 26% | 5,351 | 16.6 | 714 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Rune 2H Crossbow | 191.3 | 157.2 – 219.7 | 0.23 | 62% / 23% | 8,441 | 26.2 | 805 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Rune 2H Crossbow | 252.1 | 203 – 296.3 | 0.14 | 7% / 2% | 5,659 | 17.5 | 743 Emerald Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Rune 2H Crossbow | 165.5 | 136.4 – 189.3 | 0.27 | 66% / 3% | 14,115 | 43.7 | 831 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Rune 2H Crossbow | 215.1 | 176.2 – 249.2 | 0.21 | 8% / 21% | 4,487 | 13.9 | 781 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Rune 2H Crossbow | 247.8 | 200.1 – 291.2 | 0.1 | 8% / 21% | 5,311 | 16.5 | 747 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Rune 2H Crossbow | 221.6 | 181.5 – 256.9 | 0.16 | 65% / 34% | 10,702 | 33.2 | 774 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Rune 2H Crossbow | 132.4 | 108.5 – 151 | 0.34 | 6% / 42% | 25,568 | 79.2 | 865 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Rune 2H Crossbow | 109.2 | 89 – 125 | 0.41 | 49% / 41% | 18,333 | 56.8 | 889 Emerald Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Rune 2H Crossbow | 241.3 | 195.6 – 282.4 | 0.14 | 77% / 27% | 7,852 | 24.3 | 754 Emerald Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Rune 2H Crossbow | 81.5 | 66.5 – 93.5 | 0.55 | 43% / 33% | 26,983 | 83.6 | 917 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Rune 2H Crossbow | 135 | 110.7 – 154.3 | 0.26 | 68% / 3% | 15,599 | 48.3 | 862 Emerald Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Rune 2H Crossbow | 93.4 | 76.2 – 106.8 | 0.48 | 56% / 35% | 26,108 | 80.9 | 905 Emerald Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Rune 2H Crossbow | 97.6 | 79.4 – 111.7 | 0.46 | 54% / 4% | 31,630 | 98 | 900 Emerald Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Rune 2H Crossbow | 44.9 | 36.7 – 51.8 | 1.45 | 4% / 61% | 46,728 | 144.8 | 954 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Rune 2H Crossbow | 104.3 | 85 – 119.5 | 0.34 | 59% / 35% | 25,105 | 77.8 | 894 Emerald Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Rune 2H Crossbow | 115.6 | 94.3 – 132.2 | 0.39 | 68% / 4% | 17,820 | 55.2 | 882 Emerald Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Rune 2H Crossbow | 60.5 | 49.1 – 69.6 | 0.74 | 44% / 63% | 53,583 | 166.1 | 938 Emerald Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Rune 2H Crossbow | 75 | 61.1 – 86.1 | 0.73 | 53% / 4% | 29,123 | 90.2 | 924 Emerald Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Rune 2H Crossbow | 26.5 | 21.6 – 30.5 | 2.46 | 32% / 5% | 42,814 | 132.7 | 973 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Rune 2H Crossbow | 42.5 | 34.6 – 48.9 | 1.29 | 33% / 59% | 55,183 | 171 | 957 Emerald Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Rune 2H Crossbow | 107.7 | 87.9 – 123.3 | 0.6 | 4% / 54% | 55,602 | 172.3 | 890 Emerald Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Rune 2H Crossbow | 51.2 | 41.8 – 59 | 1.07 | 46% / 45% | 49,639 | 153.8 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Rune 2H Crossbow | 23 | 18.8 – 26.6 | 2.83 | 29% / 7% | 81,684 | 253.1 | 977 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Rune 2H Crossbow | 7.1 | 6.3 – 64.8 | 9.14 | 6% / 53% | 73,300 | 227.2 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Powerful | Rune 2H Crossbow | 22.2 | 18.1 – 25.7 | 3.6 | 25% / 59% | 55,986 | 173.5 | 977 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Powerful | Rune 2H Crossbow | 12.9 | 11.4 – 57.8 | 4.26 | 51% / 7% | 65,108 | 201.8 | 987 Emerald Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Rune 2H Crossbow | 29.1 | 25.8 – 69.8 | 2.24 | 65% / 6% | 70,933 | 219.8 | 970 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Powerful | Rune 2H Crossbow | 14.9 | 12.2 – 17.3 | 5.36 | 19% / 62% | 102,758 | 318.4 | 985 Emerald Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Rune 2H Crossbow | 31.4 | 25.6 – 36.1 | 1.75 | 36% / 55% | 80,319 | 248.9 | 968 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Rune 2H Crossbow | 14.8 | 12.1 – 17.1 | 4.38 | 22% / 75% | 113,195 | 350.8 | 985 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Rune 2H Crossbow | 2.8 | 2.4 – 33.9 | 23.6 | 37% / 76% | 113,332 | 351.2 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Rune 2H Crossbow | 21.8 | 17.8 – 25.1 | 3.68 | 28% / 74% | 108,330 | 335.7 | 978 Emerald Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Rune 2H Crossbow | 38.8 | 31.6 – 44.6 | 2.06 | 51% / 63% | 69,052 | 214 | 960 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Rune 2H Crossbow | 14.8 | 12.1 – 17.2 | 5.39 | 25% / 63% | 117,684 | 364.7 | 985 Emerald Bolts | 0.39 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Rune 2H Crossbow | 0.2 | 0.2 – 23.6 | 303.58 | 33% / 68% | 102,374 | 317.2 | 1,000 Emerald Bolts | 1.44 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Rune 2H Crossbow | 21.4 | 17.4 – 24.7 | 3.75 | 34% / 6% | 93,409 | 289.5 | 978 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Rune 2H Crossbow | 33.9 | 27.6 – 39 | 2.36 | 49% / 64% | 77,543 | 240.3 | 966 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Powerful | Rune 2H Crossbow | 12.2 | 10 – 14.1 | 6.55 | 22% / 65% | 109,770 | 340.2 | 988 Emerald Bolts | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Rune 2H Crossbow | 29.1 | 23.7 – 33.5 | 2.75 | 48% / 65% | 80,042 | 248 | 970 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Powerful | Rune 2H Crossbow | 14.6 | 11.9 – 16.9 | 5.49 | 23% / 7% | 106,648 | 330.5 | 985 Emerald Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Powerful | Rune 2H Crossbow | 7 | 5.7 – 8.2 | 9.21 | 17% / 79% | 144,712 | 448.4 | 993 Emerald Bolts | 2.99 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 442.8 | 333.4 – 558.1 | 0.03 | 92% / 3% | 37 | 0.1 | 549 Emerald Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 437.4 | 331 – 549.9 | 0.03 | 91% / 3% | 32 | 0.1 | 554 Emerald Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 441.4 | 332.8 – 556.2 | 0.03 | 92% / 3% | 14 | 0 | 550 Emerald Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 391.9 | 299.1 – 480.9 | 0.04 | 9% / 5% | 128 | 0.4 | 600 Emerald Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 407.2 | 310.5 – 504.7 | 0.04 | 9% / 5% | 67 | 0.2 | 585 Emerald Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 376.1 | 287.9 – 459.6 | 0.04 | 9% / 6% | 159 | 0.5 | 617 Emerald Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 387.4 | 295.8 – 477.2 | 0.04 | 89% / 5% | 86 | 0.3 | 605 Emerald Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Rune 2H Crossbow | 367.4 | 284.3 – 453.7 | 0.07 | 83% / 8% | 480 | 1.5 | 625 Emerald Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 337.1 | 261 – 408 | 0.04 | 87% / 8% | 316 | 1 | 656 Emerald Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Rune 2H Crossbow | 362.2 | 280.1 – 446 | 0.07 | 83% / 13% | 650 | 2 | 631 Emerald Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 298.1 | 237.3 – 354.8 | 0.05 | 81% / 1% | 708 | 2.2 | 696 Emerald Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Rune 2H Crossbow | 339.3 | 262.3 – 412.3 | 0.07 | 83% / 1% | 461 | 1.4 | 654 Emerald Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Rune 2H Crossbow | 266.2 | 213 – 312.7 | 0.06 | 82% / 13% | 1,326 | 4.1 | 729 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Rune 2H Crossbow | 287.2 | 230.4 – 340.1 | 0.09 | 78% / 25% | 5,081 | 15.8 | 707 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Rune 2H Crossbow | 200.2 | 164.3 – 230.9 | 0.23 | 66% / 22% | 7,997 | 24.8 | 796 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Rune 2H Crossbow | 253 | 203.7 – 297.4 | 0.14 | 71% / 19% | 5,416 | 16.8 | 742 Emerald Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Rune 2H Crossbow | 125.5 | 102.6 – 143.2 | 0.36 | 48% / 29% | 14,192 | 44 | 872 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Rune 2H Crossbow | 196.3 | 161.5 – 226 | 0.23 | 71% / 2% | 4,405 | 13.7 | 800 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Rune 2H Crossbow | 227 | 185.6 – 263.4 | 0.11 | 71% / 2% | 5,234 | 16.2 | 769 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Rune 2H Crossbow | 170.5 | 140.7 – 194.8 | 0.2 | 47% / 32% | 10,947 | 33.9 | 826 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Rune 2H Crossbow | 141.7 | 116.3 – 162.1 | 0.32 | 65% / 4% | 24,235 | 75.1 | 856 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Rune 2H Crossbow | 119.3 | 97.3 – 136.3 | 0.38 | 54% / 4% | 17,366 | 53.8 | 878 Emerald Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Rune 2H Crossbow | 215.9 | 176.9 – 250.2 | 0.16 | 66% / 26% | 7,784 | 24.1 | 780 Emerald Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Rune 2H Crossbow | 83.1 | 67.8 – 95.2 | 0.54 | 44% / 31% | 25,813 | 80 | 915 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Rune 2H Crossbow | 94.9 | 77.3 – 108.5 | 0.37 | 45% / 29% | 15,658 | 48.5 | 903 Emerald Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Rune 2H Crossbow | 56.7 | 46.1 – 65.2 | 0.79 | 33% / 33% | 26,054 | 80.7 | 942 Emerald Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Rune 2H Crossbow | 103 | 83.8 – 118 | 0.44 | 58% / 38% | 30,127 | 93.4 | 895 Emerald Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Rune 2H Crossbow | 52.8 | 43.1 – 60.8 | 1.23 | 47% / 6% | 45,225 | 140.2 | 946 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Rune 2H Crossbow | 66.2 | 53.7 – 76 | 0.53 | 36% / 34% | 25,107 | 77.8 | 933 Emerald Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Rune 2H Crossbow | 87.2 | 71.2 – 99.9 | 0.52 | 5% / 38% | 17,640 | 54.7 | 911 Emerald Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Rune 2H Crossbow | 37.5 | 30.5 – 43.1 | 1.2 | 26% / 62% | 53,718 | 166.5 | 962 Emerald Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Rune 2H Crossbow | 44.5 | 36.3 – 51.3 | 1.24 | 3% / 38% | 28,850 | 89.4 | 955 Emerald Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Rune 2H Crossbow | 31.3 | 25.5 – 36.1 | 2.08 | 38% / 49% | 40,975 | 127 | 968 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Rune 2H Crossbow | 47.6 | 38.9 – 55 | 1.15 | 37% / 57% | 53,429 | 165.6 | 951 Emerald Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Rune 2H Crossbow | 117.7 | 95.9 – 134.5 | 0.55 | 44% / 52% | 53,173 | 164.8 | 880 Emerald Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Rune 2H Crossbow | 29.4 | 24 – 33.9 | 1.87 | 26% / 43% | 48,685 | 150.9 | 970 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Rune 2H Crossbow | 27.3 | 22.3 – 31.5 | 2.38 | 34% / 69% | 80,049 | 248.1 | 972 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Rune 2H Crossbow | 4.2 | 3.7 – 39.6 | 15.37 | 36% / 51% | 70,997 | 220 | 996 Emerald Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 26.4 | 21.6 – 30.5 | 3.02 | 3% / 58% | 54,303 | 168.3 | 973 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Rune 2H Crossbow | 14.3 | 12.7 – 63.8 | 3.85 | 57% / 69% | 64,022 | 198.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Rune 2H Crossbow | 21.4 | 19 – 51.9 | 3.04 | 48% / 59% | 69,729 | 216.1 | 978 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 15.3 | 12.5 – 17.7 | 5.22 | 2% / 61% | 100,404 | 311.1 | 984 Emerald Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Rune 2H Crossbow | 17.7 | 14.4 – 20.4 | 3.11 | 2% / 53% | 78,885 | 244.4 | 982 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Rune 2H Crossbow | 17.7 | 14.5 – 20.5 | 3.67 | 26% / 75% | 111,600 | 345.8 | 982 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Rune 2H Crossbow | 3.2 | 2.9 – 39.4 | 20.2 | 43% / 75% | 112,076 | 347.3 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 13.1 | 10.7 – 15.1 | 6.13 | 16% / 73% | 108,001 | 334.7 | 987 Emerald Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 22.8 | 18.6 – 26.3 | 3.51 | 29% / 61% | 68,660 | 212.8 | 977 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 8.1 | 6.6 – 9.4 | 9.85 | 14% / 62% | 115,968 | 359.4 | 992 Emerald Bolts | 0.39 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Rune 2H Crossbow | 0.2 | 0.2 – 27.7 | 258.2 | 39% / 66% | 100,584 | 311.7 | 1,000 Emerald Bolts | 1.41 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 11.2 | 9.1 – 12.9 | 7.17 | 18% / 58% | 91,981 | 285 | 989 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 19.7 | 16.1 – 22.7 | 4.06 | 28% / 63% | 77,056 | 238.8 | 980 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 14.6 | 11.9 – 16.9 | 5.49 | 26% / 64% | 107,338 | 332.6 | 985 Emerald Bolts | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 16.9 | 13.8 – 19.5 | 4.75 | 27% / 63% | 79,448 | 246.2 | 983 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Rune 2H Crossbow | 16.3 | 13.3 – 18.9 | 4.91 | 26% / 69% | 104,860 | 324.9 | 983 Emerald Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Rune 2H Crossbow | 8.5 | 6.9 – 9.8 | 7.66 | 2% / 79% | 143,301 | 444.1 | 991 Emerald Bolts | 2.96 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 467 | 350.2 – 595.4 | 0.03 | 92% / 5% | 14 | 0 | 4,001 Air Rune, 572 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 456.1 | 342.7 – 582.1 | 0.03 | 9% / 7% | 99 | 0.3 | 4,086 Air Rune, 584 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 464.6 | 348.4 – 596.4 | 0.03 | 9% / 2% | 21 | 0.1 | 4,020 Air Rune, 574 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 441.4 | 333.2 – 557 | 0.03 | 90% / 7% | 62 | 0.2 | 4,200 Air Rune, 600 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 410.9 | 313.2 – 514.4 | 0.04 | 87% / 11% | 200 | 0.6 | 4,437 Air Rune, 634 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 417.6 | 317.9 – 520.2 | 0.04 | 90% / 9% | 88 | 0.3 | 4,385 Air Rune, 626 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Skulls Staff + Fire Surge | 383.5 | 295.1 – 474.1 | 0.04 | 85% / 4% | 114 | 0.3 | 3,987 Fire Rune, 1,329 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Skulls Staff + Air Vortex | 418.8 | 318.8 – 526.1 | 0.06 | 87% / 13% | 285 | 0.9 | 4,376 Air Rune, 625 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 387.8 | 296.8 – 480.3 | 0.04 | 88% / 13% | 186 | 0.6 | 4,618 Air Rune, 660 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Skulls Staff + Water Surge | 323.5 | 252.9 – 389.4 | 0.08 | 68% / 26% | 1,956 | 6.1 | 4,387 Water Rune, 1,462 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Skulls Staff + Air Vortex | 359.3 | 277.7 – 441.6 | 0.04 | 83% / 15% | 500 | 1.6 | 4,839 Air Rune, 691 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Skulls Staff + Earth Surge | 330.4 | 257 – 399.3 | 0.08 | 73% / 8% | 520 | 1.6 | 4,341 Earth Rune, 1,447 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Skulls Staff + Water Surge | 234.9 | 190.8 – 273.6 | 0.06 | 65% / 1% | 1,382 | 4.3 | 4,978 Water Rune, 1,660 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Skulls Staff + Fire Surge | 202.2 | 165.7 – 233.4 | 0.12 | 49% / 52% | 14,776 | 45.8 | 5,196 Fire Rune, 1,732 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 105.8 | 86.3 – 121.2 | 0.42 | 3% / 46% | 22,520 | 69.8 | 5,840 Fire Rune, 1,946 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Skulls Staff + Earth Surge | 297.1 | 236.7 – 353.3 | 0.12 | 71% / 28% | 5,176 | 16 | 4,563 Earth Rune, 1,521 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 63.3 | 51.3 – 72.7 | 0.71 | 22% / 59% | 36,010 | 111.6 | 6,123 Fire Rune, 2,041 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 134.2 | 110 – 153.2 | 0.34 | 45% / 16% | 4,357 | 13.5 | 5,650 Fire Rune, 1,883 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Skulls Staff + Earth Surge | 158.1 | 130 – 181.1 | 0.16 | 45% / 16% | 5,234 | 16.2 | 5,490 Earth Rune, 1,830 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Skulls Staff + Air Vortex | 87.1 | 71.2 – 99.8 | 0.4 | 22% / 62% | 26,617 | 82.5 | 6,958 Air Rune, 994 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 62.9 | 51 – 72.3 | 0.71 | 26% / 69% | 51,924 | 160.9 | 6,126 Fire Rune, 2,042 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Skulls Staff + Air Vortex | 49.9 | 40.8 – 57.5 | 0.9 | 21% / 67% | 36,294 | 112.5 | 7,248 Air Rune, 1,035 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Skulls Staff + Air Vortex | 146.7 | 120.5 – 167.8 | 0.24 | 37% / 19% | 7,444 | 23.1 | 6,495 Air Rune, 928 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 110.2 | 89.8 – 126.2 | 0.41 | 45% / 46% | 28,526 | 88.4 | 5,810 Fire Rune, 1,937 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Skulls Staff + Fire Surge | 170.1 | 140.4 – 194.4 | 0.21 | 67% / 43% | 16,914 | 52.4 | 5,410 Fire Rune, 1,803 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Skulls Staff + Earth Surge | 89.6 | 73.2 – 102.7 | 0.5 | 4% / 51% | 30,765 | 95.3 | 5,948 Earth Rune, 1,983 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 39.5 | 32.2 – 45.5 | 1.14 | 2% / 3% | 27,974 | 86.7 | 6,282 Fire Rune, 2,094 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 18.1 | 14.8 – 20.9 | 3.6 | 15% / 78% | 68,373 | 211.9 | 6,425 Water Rune, 2,142 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Skulls Staff + Air Vortex | 111.9 | 91.2 – 128 | 0.31 | 44% / 52% | 29,622 | 91.8 | 6,766 Air Rune, 966 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Skulls Staff + Fire Surge | 41.5 | 33.9 – 47.8 | 1.08 | 22% / 29% | 15,805 | 49 | 6,268 Fire Rune, 2,089 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Skulls Staff + Air Vortex | 17.1 | 14 – 19.8 | 2.63 | 12% / 79% | 77,464 | 240.1 | 7,503 Air Rune, 1,072 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 68.4 | 55.5 – 78.5 | 0.81 | 37% / 57% | 34,530 | 107 | 7,104 Air Rune, 1,015 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Skulls Staff + Air Vortex | 51.8 | 42.2 – 59.6 | 1.26 | 48% / 64% | 43,789 | 135.7 | 7,234 Air Rune, 1,033 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 18.9 | 15.4 – 21.9 | 2.91 | 14% / 77% | 80,528 | 249.5 | 7,489 Air Rune, 1,070 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 42.2 | 34.4 – 48.6 | 1.54 | 14% / 41% | 49,449 | 153.2 | 6,264 Water Rune, 2,088 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 46.2 | 37.7 – 53.3 | 1.19 | 31% / 61% | 56,790 | 176 | 7,277 Air Rune, 1,040 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 9 | 7.4 – 10.4 | 7.2 | 11% / 83% | 106,831 | 331.1 | 6,485 Water Rune, 2,162 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Skulls Staff + Air Vortex | 17.1 | 15.1 – 83.1 | 3.81 | 59% / 66% | 76,155 | 236 | 7,504 Air Rune, 1,072 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 48.7 | 39.8 – 56.2 | 1.64 | 38% / 7% | 54,770 | 169.7 | 7,257 Air Rune, 1,037 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 6.5 | 5.7 – 28 | 8.53 | 22% / 83% | 83,654 | 259.2 | 7,586 Air Rune, 1,084 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 9.1 | 8 – 25 | 7.17 | 22% / 47% | 61,924 | 191.9 | 6,485 Water Rune, 2,162 Death Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Empowered | Skulls Staff + Fire Surge | 21.2 | 17.3 – 24.5 | 3.77 | 2% / 72% | 100,829 | 312.4 | 6,404 Fire Rune, 2,135 Death Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 28 | 22.9 – 32.3 | 1.96 | 24% / 68% | 85,937 | 266.3 | 7,418 Air Rune, 1,060 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 5.7 | 4.6 – 6.6 | 11.41 | 8% / 85% | 138,995 | 430.7 | 6,507 Water Rune, 2,169 Death Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 0.7 | 0.6 – 13.8 | 99.79 | 15% / 86% | 137,201 | 425.2 | 6,541 Water Rune, 2,180 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 6.6 | 5.4 – 7.7 | 12.06 | 7% / 85% | 134,758 | 417.6 | 7,585 Air Rune, 1,084 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Skulls Staff + Earth Surge | 10 | 8.2 – 11.6 | 7.97 | 13% / 51% | 61,890 | 191.8 | 6,478 Earth Rune, 2,160 Death Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Empowered | Skulls Staff + Fire Surge | 13.5 | 11 – 15.6 | 5.93 | 17% / 74% | 119,203 | 369.4 | 6,456 Fire Rune, 2,152 Death Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 3.2 | 2.9 – 44.8 | 20.04 | 47% / 76% | 100,180 | 310.4 | 6,524 Water Rune, 2,175 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 28.2 | 23 – 32.5 | 2.84 | 35% / 7% | 95,379 | 295.6 | 7,417 Air Rune, 1,060 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Skulls Staff + Earth Surge | 8.6 | 7 – 9.9 | 9.34 | 12% / 52% | 70,111 | 217.3 | 6,488 Earth Rune, 2,163 Death Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 23.8 | 19.4 – 27.5 | 3.36 | 33% / 74% | 108,295 | 335.6 | 7,451 Air Rune, 1,064 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Skulls Staff + Earth Surge | 7.4 | 6 – 8.6 | 10.8 | 12% / 54% | 72,672 | 225.2 | 6,496 Earth Rune, 2,165 Death Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 5.6 | 4.5 – 6.5 | 14.28 | 8% / 62% | 101,037 | 313.1 | 7,593 Air Rune, 1,085 Decay Rune | 0.82 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 2.6 | 2.1 – 3 | 24.84 | 6% / 87% | 170,006 | 526.8 | 6,528 Water Rune, 2,176 Death Rune | 9.84 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 508.1 | 372.8 – 665.2 | 0.03 | 92% / 5% | 13 | 0 | 4,499 Air Rune, 643 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 497.7 | 367.4 – 649 | 0.03 | 9% / 7% | 87 | 0.3 | 4,598 Air Rune, 657 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 501.8 | 369.6 – 655.8 | 0.03 | 9% / 2% | 19 | 0.1 | 4,559 Air Rune, 651 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 475 | 355.3 – 611.5 | 0.03 | 91% / 7% | 56 | 0.2 | 4,814 Air Rune, 688 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 443.8 | 334.4 – 564.1 | 0.03 | 87% / 1% | 180 | 0.6 | 5,111 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 443.6 | 334.4 – 563.3 | 0.03 | 89% / 9% | 80 | 0.2 | 5,112 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Fury Wand + Fire Surge | 413.1 | 314.7 – 518.6 | 0.04 | 83% / 4% | 104 | 0.3 | 4,631 Fire Rune, 1,544 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Water Fury Wand + Air Vortex | 439.4 | 332.1 – 558.3 | 0.06 | 84% / 12% | 263 | 0.8 | 5,153 Air Rune, 736 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 397 | 303.1 – 496.5 | 0.04 | 85% / 12% | 175 | 0.5 | 5,556 Air Rune, 794 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Fury Wand + Water Surge | 352.4 | 272.2 – 431.4 | 0.07 | 69% / 25% | 1,792 | 5.5 | 5,126 Water Rune, 1,709 Death Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Fury Wand + Air Vortex | 389.9 | 298.5 – 483.7 | 0.04 | 86% / 15% | 456 | 1.4 | 5,624 Air Rune, 803 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Water Fury Wand + Earth Surge | 336.6 | 260.7 – 408.2 | 0.07 | 69% / 7% | 494 | 1.5 | 5,255 Earth Rune, 1,752 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Fury Wand + Water Surge | 222.4 | 182 – 257.7 | 0.07 | 61% / 1% | 1,346 | 4.2 | 6,186 Water Rune, 2,062 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Water Fury Wand + Fire Surge | 191 | 156.9 – 219.3 | 0.13 | 43% / 5% | 14,462 | 44.8 | 6,443 Fire Rune, 2,148 Death Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 117.7 | 96 – 134.6 | 0.38 | 32% / 44% | 21,288 | 66 | 7,040 Fire Rune, 2,347 Death Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Water Fury Wand + Earth Surge | 337.9 | 261.5 – 410.1 | 0.1 | 79% / 27% | 4,665 | 14.5 | 5,245 Earth Rune, 1,748 Death Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 69.5 | 56.5 – 79.8 | 0.65 | 23% / 57% | 34,813 | 107.9 | 7,433 Fire Rune, 2,478 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 125.4 | 102.6 – 143.2 | 0.36 | 38% / 15% | 4,218 | 13.1 | 6,977 Fire Rune, 2,326 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Water Fury Wand + Earth Surge | 146.9 | 120.7 – 168.1 | 0.17 | 38% / 15% | 5,084 | 15.8 | 6,802 Earth Rune, 2,267 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Water Fury Wand + Air Vortex | 93.8 | 76.5 – 107.3 | 0.37 | 23% / 61% | 25,823 | 80 | 8,441 Air Rune, 1,206 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 59.4 | 48.3 – 68.4 | 0.76 | 23% / 68% | 51,274 | 158.9 | 7,515 Fire Rune, 2,505 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Water Fury Wand + Air Vortex | 55.4 | 45.1 – 63.7 | 0.81 | 22% / 66% | 35,444 | 109.8 | 8,806 Air Rune, 1,258 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Water Fury Wand + Air Vortex | 132.4 | 108.5 – 151 | 0.26 | 32% / 19% | 7,256 | 22.5 | 8,074 Air Rune, 1,153 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 153.4 | 125.9 – 175.6 | 0.29 | 64% / 44% | 25,984 | 80.5 | 6,749 Fire Rune, 2,250 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Water Fury Wand + Fire Surge | 133.9 | 109.8 – 152.9 | 0.26 | 49% / 41% | 16,933 | 52.5 | 6,908 Fire Rune, 2,303 Death Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Water Fury Wand + Earth Surge | 133.9 | 109.8 – 152.9 | 0.34 | 6% / 49% | 28,155 | 87.2 | 6,908 Earth Rune, 2,303 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 36.2 | 29.5 – 41.6 | 1.24 | 18% / 28% | 26,904 | 83.4 | 7,705 Fire Rune, 2,568 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 16.5 | 13.5 – 19.1 | 3.93 | 14% / 78% | 67,865 | 210.3 | 7,865 Water Rune, 2,622 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Water Fury Wand + Air Vortex | 159.6 | 131.3 – 182.7 | 0.22 | 62% / 5% | 26,985 | 83.6 | 7,815 Air Rune, 1,116 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Water Fury Wand + Fire Surge | 36.3 | 29.6 – 41.8 | 1.24 | 19% / 28% | 15,231 | 47.2 | 7,704 Fire Rune, 2,568 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Water Fury Wand + Air Vortex | 18.8 | 15.3 – 21.7 | 2.4 | 13% / 78% | 76,673 | 237.6 | 9,155 Air Rune, 1,308 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 105.8 | 86.3 – 121.1 | 0.52 | 57% / 55% | 32,150 | 99.6 | 8,327 Air Rune, 1,190 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Water Fury Wand + Air Vortex | 30.1 | 24.6 – 34.7 | 2.16 | 26% / 63% | 43,882 | 136 | 9,047 Air Rune, 1,292 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 20.5 | 16.7 – 23.6 | 2.69 | 15% / 76% | 79,579 | 246.6 | 9,139 Air Rune, 1,306 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 39 | 31.8 – 44.8 | 1.67 | 12% / 39% | 47,552 | 147.4 | 7,682 Water Rune, 2,561 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 75 | 61.1 – 86.1 | 0.73 | 51% / 6% | 53,742 | 166.5 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 8.3 | 6.8 – 9.6 | 7.84 | 1% / 82% | 106,232 | 329.2 | 7,932 Water Rune, 2,644 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Water Fury Wand + Air Vortex | 6.7 | 5.9 – 56.5 | 9.76 | 38% / 64% | 75,496 | 233.9 | 9,270 Air Rune, 1,324 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Focused | Water Fury Wand + Air Vortex | 28.8 | 23.5 – 33.2 | 2.77 | 21% / 69% | 55,098 | 170.7 | 9,059 Air Rune, 1,294 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 3.8 | 3.4 – 26.3 | 14.39 | 19% / 82% | 83,354 | 258.3 | 9,297 Air Rune, 1,328 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 6.5 | 5.8 – 22.6 | 9.96 | 19% / 45% | 59,500 | 184.4 | 7,947 Water Rune, 2,649 Death Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Water Fury Wand + Fire Surge | 36.9 | 30.1 – 42.5 | 2.17 | 34% / 71% | 97,806 | 303.1 | 7,699 Fire Rune, 2,566 Death Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 47.2 | 38.6 – 54.5 | 1.17 | 4% / 67% | 82,750 | 256.4 | 8,884 Air Rune, 1,269 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 5.2 | 4.2 – 6 | 12.6 | 7% / 85% | 138,411 | 428.9 | 7,958 Water Rune, 2,653 Death Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 0.1 | 0.1 – 12.7 | 853.06 | 13% / 85% | 136,656 | 423.5 | 7,999 Water Rune, 2,666 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Focused | Water Fury Wand + Air Vortex | 7.2 | 5.8 – 8.3 | 11.14 | 8% / 84% | 133,992 | 415.2 | 9,265 Air Rune, 1,324 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Focused | Water Fury Wand + Earth Surge | 8.9 | 7.2 – 10.2 | 9.03 | 11% / 49% | 59,622 | 184.8 | 7,928 Earth Rune, 2,643 Death Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Water Fury Wand + Fire Surge | 23.9 | 19.5 – 27.6 | 3.35 | 29% / 73% | 116,456 | 360.9 | 7,805 Fire Rune, 2,602 Death Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 0.5 | 0.5 – 27.6 | 121.24 | 27% / 75% | 99,381 | 308 | 7,996 Water Rune, 2,665 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Focused | Water Fury Wand + Air Vortex | 16.6 | 13.5 – 19.2 | 4.83 | 19% / 69% | 95,080 | 294.6 | 9,176 Air Rune, 1,311 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Focused | Water Fury Wand + Earth Surge | 7.5 | 6.2 – 8.7 | 10.6 | 1% / 51% | 67,732 | 209.9 | 7,938 Earth Rune, 2,646 Death Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Focused | Water Fury Wand + Air Vortex | 13.8 | 11.3 – 16 | 5.78 | 18% / 73% | 108,114 | 335 | 9,202 Air Rune, 1,314 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Focused | Water Fury Wand + Earth Surge | 6.6 | 5.4 – 7.6 | 12.12 | 1% / 52% | 70,321 | 217.9 | 7,946 Earth Rune, 2,649 Death Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Focused | Water Fury Wand + Air Vortex | 5 | 4.1 – 5.8 | 16.03 | 7% / 6% | 98,759 | 306 | 9,286 Air Rune, 1,326 Decay Rune | 0.8 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Focused | Water Fury Wand + Water Surge | 2.4 | 1.9 – 2.8 | 27.18 | 6% / 87% | 169,424 | 525 | 7,980 Water Rune, 2,660 Death Rune | 9.81 | Dragon's Pass |

### Mốc 70

495 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Dawnsteel Spear | 485.3 | 360.8 – 624.1 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Dawnsteel Spear | 488.1 | 362.3 – 628.6 | 0.03 | 93% / 2% | 7 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Dawnsteel Spear | 478.3 | 357.1 – 613.1 | 0.03 | 92% / 22% | 318 | 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Dawnsteel Spear | 452.6 | 339.1 – 573 | 0.03 | 92% / 3% | 43 | 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Dawnsteel Spear | 457.1 | 342.6 – 580.1 | 0.03 | 93% / 3% | 18 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Dawnsteel Spear | 436.1 | 330.3 – 547.9 | 0.03 | 91% / 3% | 53 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Dawnsteel Spear | 400.9 | 306 – 495.5 | 0.04 | 89% / 46% | 1,717 | 1.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Dawnsteel Spear | 427.5 | 324.9 – 538.4 | 0.06 | 87% / 5% | 187 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Dawnsteel Spear | 395.9 | 302.1 – 489 | 0.04 | 89% / 4% | 107 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Dawnsteel Spear | 423.7 | 322.2 – 529.9 | 0.06 | 9% / 8% | 204 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Dawnsteel Spear | 391.4 | 298.7 – 481.1 | 0.04 | 9% / 5% | 225 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Dawnsteel Spear | 367.9 | 284.6 – 454.4 | 0.07 | 83% / 69% | 5,314 | 6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Dawnsteel Spear | 265.3 | 212.5 – 311.9 | 0.06 | 79% / 74% | 11,086 | 12.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Dawnsteel Spear | 359.6 | 278 – 439.8 | 0.07 | 87% / 14% | 1,788 | 2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Dawnsteel Spear | 308 | 243.4 – 367.9 | 0.15 | 84% / 13% | 2,868 | 3.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Dawnsteel Spear | 329.6 | 256.5 – 398.2 | 0.11 | 81% / 1% | 2,008 | 2.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Dawnsteel Spear | 238.5 | 193.2 – 278.4 | 0.19 | 78% / 18% | 5,504 | 6.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Dawnsteel Spear | 198.4 | 163 – 228.6 | 0.23 | 68% / 82% | 23,320 | 26.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Dawnsteel Spear | 228.8 | 186.8 – 265.6 | 0.11 | 68% / 82% | 27,714 | 31.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Dawnsteel Spear | 308.8 | 243.9 – 369.2 | 0.11 | 77% / 2% | 4,224 | 4.8 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Dawnsteel Spear | 218.7 | 179.3 – 253.4 | 0.21 | 82% / 23% | 9,706 | 11 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Dawnsteel Spear | 211.2 | 173.2 – 244.7 | 0.21 | 8% / 24% | 7,301 | 8.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Dawnsteel Spear | 211.6 | 173.4 – 245.1 | 0.17 | 62% / 84% | 31,856 | 36 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Dawnsteel Spear | 153.8 | 126.3 – 176.2 | 0.29 | 66% / 17% | 10,504 | 11.9 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Dawnsteel Spear | 167.4 | 138 – 191.3 | 0.21 | 63% / 17% | 7,157 | 8.1 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Dawnsteel Spear | 162 | 133.4 – 185.4 | 0.28 | 75% / 18% | 10,500 | 11.9 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Dawnsteel Spear | 76.4 | 62.2 – 87.7 | 0.59 | 39% / 87% | 84,097 | 95.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Dawnsteel Spear | 109.2 | 89 – 125 | 0.59 | 74% / 37% | 21,437 | 24.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Dawnsteel Spear | 168.9 | 139.3 – 193 | 0.21 | 77% / 18% | 10,242 | 11.6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Dawnsteel Spear | 75.5 | 61.5 – 86.7 | 0.6 | 41% / 88% | 48,235 | 54.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Dawnsteel Spear | 115.5 | 94.2 – 132.1 | 0.39 | 65% / 41% | 27,496 | 31.1 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Dawnsteel Spear | 134.9 | 110.6 – 154.2 | 0.41 | 73% / 21% | 12,131 | 13.7 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Dawnsteel Spear | 49.3 | 40.3 – 56.9 | 1.32 | 42% / 25% | 18,069 | 20.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Dawnsteel Spear | 122 | 99.7 – 139.4 | 0.45 | 74% / 36% | 25,960 | 29.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Dawnsteel Spear | 79.7 | 65.1 – 91.5 | 0.82 | 27% / 89% | 108,580 | 122.8 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Dawnsteel Spear | 105.1 | 85.7 – 120.4 | 0.52 | 7% / 24% | 21,105 | 23.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Dawnsteel Spear | 71.9 | 58.5 – 82.5 | 0.9 | 67% / 49% | 46,423 | 52.5 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Dawnsteel Spear | 17.6 | 15.6 – 83 | 3.69 | 55% / 31% | 36,699 | 41.5 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Stab | Dawnsteel Spear | 41.3 | 33.7 – 47.5 | 1.94 | 34% / 32% | 25,777 | 29.1 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Stab | Dawnsteel Spear | 37.8 | 33.6 – 115.8 | 1.45 | 77% / 5% | 38,800 | 43.9 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Dawnsteel Spear | 17.6 | 15.6 – 48.5 | 3.7 | 41% / 9% | 120,856 | 136.6 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Stab | Dawnsteel Spear | 37 | 30.2 – 42.6 | 2.16 | 34% / 36% | 50,455 | 57 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Dawnsteel Spear | 75.8 | 61.7 – 87 | 0.73 | 64% / 29% | 35,996 | 40.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Dawnsteel Spear | 53.9 | 44 – 62 | 1.21 | 59% / 6% | 74,413 | 84.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Dawnsteel Spear | 15.6 | 13.8 – 86.8 | 4.18 | 72% / 61% | 77,785 | 87.9 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Stab | Dawnsteel Spear | 51.2 | 41.8 – 59 | 1.56 | 47% / 6% | 73,207 | 82.8 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Stab | Dawnsteel Spear | 19.8 | 16.2 – 22.9 | 4.04 | 24% / 91% | 112,802 | 127.5 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Dawnsteel Spear | 42.8 | 34.9 – 49.3 | 1.87 | 51% / 37% | 59,860 | 67.7 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Stab | Dawnsteel Spear | 3.3 | 3 – 44.5 | 19.47 | 44% / 41% | 55,802 | 63.1 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Stab | Dawnsteel Spear | 25 | 20.4 – 28.8 | 3.2 | 28% / 36% | 50,770 | 57.4 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Stab | Dawnsteel Spear | 16.8 | 13.7 – 19.4 | 4.76 | 22% / 91% | 123,581 | 139.7 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Stab | Dawnsteel Spear | 22.7 | 18.6 – 26.3 | 3.52 | 29% / 38% | 56,563 | 64 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Stab | Dawnsteel Spear | 14.7 | 12 – 16.9 | 5.46 | 22% / 91% | 125,376 | 141.7 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Dawnsteel Spear | 10.3 | 8.4 – 11.9 | 7.76 | 15% / 92% | 152,813 | 172.8 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Dawnsteel Spear | 29 | 23.6 – 33.4 | 2.24 | 49% / 67% | 105,282 | 119 |  | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Slash | Dawnsteel Spear | 484.1 | 360.2 – 622.7 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Dawnsteel Spear | 487.7 | 362.1 – 628 | 0.03 | 93% / 2% | 7 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Dawnsteel Spear | 477.1 | 356.4 – 611.2 | 0.03 | 92% / 22% | 318 | 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Dawnsteel Spear | 450.5 | 338.6 – 572 | 0.03 | 91% / 3% | 43 | 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Dawnsteel Spear | 456.2 | 341.9 – 578.6 | 0.03 | 92% / 3% | 18 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Dawnsteel Spear | 437.4 | 331 – 549.9 | 0.03 | 91% / 3% | 53 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Dawnsteel Spear | 396.5 | 302.6 – 493.1 | 0.04 | 88% / 46% | 1,730 | 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Dawnsteel Spear | 429.7 | 326.4 – 540.8 | 0.06 | 88% / 5% | 186 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Dawnsteel Spear | 398.9 | 304.4 – 491.9 | 0.04 | 9% / 4% | 107 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Dawnsteel Spear | 422 | 321 – 527.2 | 0.06 | 89% / 8% | 204 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Dawnsteel Spear | 381.2 | 293.7 – 470.7 | 0.04 | 86% / 5% | 229 | 0.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Dawnsteel Spear | 356.9 | 275.7 – 438 | 0.07 | 79% / 69% | 5,409 | 6.1 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Dawnsteel Spear | 260 | 208.7 – 305.1 | 0.06 | 77% / 74% | 11,169 | 12.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Dawnsteel Spear | 353.5 | 273 – 433 | 0.07 | 85% / 14% | 1,806 | 2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Dawnsteel Spear | 305.6 | 242 – 364.5 | 0.15 | 83% / 13% | 2,878 | 3.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Dawnsteel Spear | 317.4 | 249.2 – 380.8 | 0.11 | 76% / 1% | 2,046 | 2.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Dawnsteel Spear | 244.2 | 197.7 – 286.4 | 0.18 | 8% / 18% | 5,462 | 6.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Dawnsteel Spear | 176.5 | 145.9 – 201.7 | 0.26 | 59% / 82% | 23,972 | 27.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Dawnsteel Spear | 204.4 | 167.4 – 236.1 | 0.12 | 59% / 82% | 28,612 | 32.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Dawnsteel Spear | 315.2 | 247.9 – 377.9 | 0.11 | 8% / 2% | 4,183 | 4.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Dawnsteel Spear | 210.1 | 172.3 – 243.3 | 0.21 | 78% / 23% | 9,815 | 11.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Dawnsteel Spear | 208.5 | 171 – 241.2 | 0.22 | 79% / 24% | 7,327 | 8.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Dawnsteel Spear | 181.3 | 149.7 – 207.5 | 0.19 | 51% / 84% | 33,107 | 37.4 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Dawnsteel Spear | 134.3 | 110.1 – 153.4 | 0.34 | 56% / 17% | 10,751 | 12.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Dawnsteel Spear | 179.6 | 148.4 – 205.4 | 0.2 | 69% / 17% | 7,049 | 8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Dawnsteel Spear | 121.7 | 99.4 – 139 | 0.37 | 54% / 18% | 11,017 | 12.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Dawnsteel Spear | 68.6 | 55.7 – 78.8 | 0.66 | 35% / 87% | 84,820 | 95.9 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Dawnsteel Spear | 100.4 | 81.6 – 115 | 0.65 | 68% / 37% | 21,654 | 24.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Dawnsteel Spear | 132.2 | 108.3 – 150.8 | 0.27 | 57% / 18% | 10,705 | 12.1 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Dawnsteel Spear | 57.1 | 46.5 – 65.7 | 0.79 | 3% / 88% | 49,214 | 55.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Dawnsteel Spear | 123 | 100.5 – 140.5 | 0.37 | 7% / 41% | 27,257 | 30.8 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Dawnsteel Spear | 96.8 | 78.8 – 110.8 | 0.57 | 5% / 21% | 12,678 | 14.3 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Dawnsteel Spear | 69.9 | 56.9 – 80.3 | 0.93 | 61% / 25% | 17,669 | 20 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Dawnsteel Spear | 119.4 | 97.4 – 136.5 | 0.46 | 72% / 36% | 26,038 | 29.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Dawnsteel Spear | 71.8 | 58.4 – 82.5 | 0.91 | 24% / 89% | 109,525 | 123.8 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Dawnsteel Spear | 67.7 | 55 – 77.8 | 0.81 | 43% / 24% | 22,006 | 24.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Dawnsteel Spear | 62.7 | 50.9 – 72.1 | 1.04 | 58% / 49% | 46,891 | 53 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Dawnsteel Spear | 19.8 | 17.6 – 92.7 | 3.28 | 62% / 31% | 36,615 | 41.4 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Dawnsteel Spear | 63.9 | 51.8 – 73.4 | 1.25 | 53% / 32% | 25,157 | 28.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Slash | Dawnsteel Spear | 35.3 | 31.4 – 108.4 | 1.56 | 72% / 5% | 38,903 | 44 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Dawnsteel Spear | 13.2 | 11.7 – 36.7 | 4.93 | 31% / 9% | 121,406 | 137.3 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Slash | Dawnsteel Spear | 27.9 | 22.8 – 32.2 | 2.86 | 26% / 36% | 50,942 | 57.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Dawnsteel Spear | 41.4 | 33.8 – 47.7 | 1.33 | 34% / 29% | 37,361 | 42.2 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Dawnsteel Spear | 43.3 | 35.3 – 49.8 | 1.5 | 46% / 6% | 75,267 | 85.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Dawnsteel Spear | 14 | 12.4 – 78.7 | 4.63 | 65% / 61% | 77,908 | 88.1 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Dawnsteel Spear | 59.9 | 48.7 – 69 | 1.33 | 56% / 6% | 72,521 | 82 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Slash | Dawnsteel Spear | 14.8 | 12.1 – 17.1 | 5.41 | 17% / 91% | 113,392 | 128.2 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Slash | Dawnsteel Spear | 19.9 | 16.3 – 23 | 4.02 | 23% / 37% | 61,322 | 69.3 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Slash | Dawnsteel Spear | 4.6 | 4.1 – 60.4 | 14.05 | 61% / 41% | 55,728 | 63 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Slash | Dawnsteel Spear | 31.4 | 25.6 – 36.1 | 2.55 | 35% / 36% | 50,429 | 57 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Slash | Dawnsteel Spear | 12.5 | 10.2 – 14.5 | 6.39 | 17% / 91% | 124,130 | 140.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Dawnsteel Spear | 35.9 | 29.2 – 41.2 | 2.23 | 47% / 38% | 55,788 | 63.1 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Slash | Dawnsteel Spear | 10.9 | 8.9 – 12.6 | 7.34 | 16% / 91% | 125,862 | 142.3 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Slash | Dawnsteel Spear | 9.2 | 7.5 – 10.7 | 8.66 | 14% / 92% | 152,980 | 172.9 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Slash | Dawnsteel Spear | 21.8 | 17.8 – 25.2 | 2.98 | 37% / 67% | 106,075 | 119.9 |  | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Crush | Dawnsteel Mallet | 446.3 | 335.8 – 563.4 | 0.03 | 93% / 2% | 13 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Dawnsteel Mallet | 455.2 | 341.1 – 577.1 | 0.03 | 93% / 2% | 8 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Dawnsteel Mallet | 444.3 | 334.4 – 560.4 | 0.03 | 92% / 22% | 339 | 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Dawnsteel Mallet | 419.8 | 319.4 – 521.9 | 0.04 | 92% / 3% | 45 | 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Dawnsteel Mallet | 431.3 | 326.7 – 539.6 | 0.04 | 92% / 3% | 19 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Dawnsteel Mallet | 408.6 | 311.5 – 504.2 | 0.04 | 91% / 3% | 56 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Dawnsteel Mallet | 383.1 | 292.5 – 467.2 | 0.04 | 91% / 46% | 1,770 | 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Dawnsteel Mallet | 408.1 | 311.1 – 506 | 0.06 | 9% / 5% | 193 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Dawnsteel Mallet | 377.7 | 289.9 – 463.2 | 0.04 | 89% / 4% | 111 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Dawnsteel Mallet | 399.9 | 305.1 – 493.6 | 0.06 | 9% / 8% | 212 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Dawnsteel Mallet | 358.3 | 276.9 – 437.9 | 0.04 | 87% / 5% | 238 | 0.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Dawnsteel Mallet | 358.1 | 276.7 – 437.6 | 0.07 | 87% / 69% | 5,398 | 6.1 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Dawnsteel Mallet | 263.5 | 211.3 – 309.3 | 0.06 | 79% / 74% | 11,115 | 12.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Dawnsteel Mallet | 351.4 | 271.3 – 428.1 | 0.07 | 86% / 14% | 1,812 | 2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Dawnsteel Mallet | 291.7 | 233.3 – 345.7 | 0.15 | 84% / 13% | 2,937 | 3.3 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Dawnsteel Mallet | 327.4 | 255.2 – 395.1 | 0.11 | 84% / 1% | 2,015 | 2.3 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Dawnsteel Mallet | 232.4 | 189.2 – 270.4 | 0.19 | 78% / 18% | 5,549 | 6.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Dawnsteel Mallet | 208.4 | 170.9 – 241.1 | 0.22 | 77% / 82% | 23,022 | 26 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Dawnsteel Mallet | 251.1 | 202.3 – 295.2 | 0.1 | 77% / 82% | 26,892 | 30.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Dawnsteel Mallet | 293.8 | 234.6 – 348.6 | 0.12 | 77% / 2% | 4,318 | 4.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Dawnsteel Mallet | 213.3 | 174.7 – 247.2 | 0.21 | 81% / 23% | 9,774 | 11.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Dawnsteel Mallet | 201.3 | 165.1 – 232.2 | 0.22 | 79% / 24% | 7,395 | 8.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Dawnsteel Mallet | 233.9 | 190.2 – 272.4 | 0.15 | 74% / 84% | 30,930 | 35 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Dawnsteel Mallet | 168.3 | 138.8 – 192.4 | 0.27 | 75% / 17% | 10,319 | 11.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Dawnsteel Mallet | 193.8 | 159.5 – 222.9 | 0.18 | 79% / 17% | 6,924 | 7.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Dawnsteel Mallet | 125.3 | 102.4 – 143 | 0.36 | 58% / 18% | 10,971 | 12.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Dawnsteel Mallet | 74.8 | 60.9 – 85.9 | 0.6 | 39% / 87% | 84,246 | 95.2 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Dawnsteel Mallet | 104.5 | 85.1 – 119.7 | 0.62 | 73% / 37% | 21,553 | 24.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Dawnsteel Mallet | 140.4 | 115.3 – 160.7 | 0.25 | 61% / 18% | 10,602 | 12 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Dawnsteel Mallet | 105.7 | 86.2 – 121.1 | 0.43 | 61% / 88% | 46,625 | 52.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Dawnsteel Mallet | 113.9 | 92.9 – 130.3 | 0.4 | 65% / 41% | 27,547 | 31.1 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Dawnsteel Mallet | 103.2 | 84 – 118.3 | 0.53 | 55% / 21% | 12,586 | 14.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Dawnsteel Mallet | 52.9 | 43.2 – 61 | 1.23 | 47% / 25% | 17,999 | 20.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Dawnsteel Mallet | 115.6 | 94.3 – 132.2 | 0.48 | 72% / 36% | 26,154 | 29.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Dawnsteel Mallet | 77.9 | 63.6 – 89.5 | 0.83 | 27% / 89% | 108,791 | 123 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Dawnsteel Mallet | 72.8 | 59.2 – 83.6 | 0.76 | 48% / 24% | 21,883 | 24.7 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Dawnsteel Mallet | 67.7 | 55 – 77.7 | 0.96 | 65% / 49% | 46,636 | 52.7 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Dawnsteel Mallet | 31.2 | 27.7 – 106 | 2.08 | 74% / 31% | 36,182 | 40.9 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Crush | Dawnsteel Mallet | 45 | 36.7 – 51.8 | 1.78 | 37% / 32% | 25,676 | 29 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Dawnsteel Mallet | 43.8 | 38.9 – 111.6 | 1.26 | 76% / 5% | 38,556 | 43.6 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Dawnsteel Mallet | 29.2 | 25.9 – 66.9 | 2.23 | 6% / 9% | 119,394 | 135 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Crush | Dawnsteel Mallet | 53.5 | 43.6 – 61.6 | 1.5 | 51% / 36% | 49,576 | 56 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Dawnsteel Mallet | 44.5 | 36.3 – 51.3 | 1.24 | 37% / 29% | 37,238 | 42.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Dawnsteel Mallet | 50.5 | 41.3 – 58.3 | 1.29 | 55% / 6% | 74,682 | 84.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Dawnsteel Mallet | 20.8 | 18.4 – 83.3 | 3.13 | 7% / 61% | 77,363 | 87.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Crush | Dawnsteel Mallet | 49.8 | 40.7 – 57.5 | 1.61 | 47% / 6% | 73,317 | 82.9 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Dawnsteel Mallet | 31.4 | 25.6 – 36.1 | 2.55 | 39% / 91% | 111,447 | 126 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Crush | Dawnsteel Mallet | 21.6 | 17.6 – 24.9 | 3.71 | 26% / 37% | 61,217 | 69.2 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Crush | Dawnsteel Mallet | 6.5 | 5.8 – 48.3 | 9.97 | 48% / 41% | 55,621 | 62.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Dawnsteel Mallet | 48.7 | 39.8 – 56.2 | 1.64 | 57% / 36% | 49,510 | 56 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Dawnsteel Mallet | 27.4 | 22.4 – 31.6 | 2.92 | 37% / 91% | 122,218 | 138.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Crush | Dawnsteel Mallet | 25.1 | 20.5 – 28.9 | 3.19 | 32% / 38% | 56,424 | 63.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Dawnsteel Mallet | 23.4 | 19.1 – 27.1 | 3.41 | 36% / 91% | 124,234 | 140.4 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Crush | Dawnsteel Mallet | 10.2 | 8.3 – 11.8 | 7.87 | 15% / 92% | 152,836 | 172.8 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Crush | Dawnsteel Mallet | 26 | 21.2 – 29.9 | 2.5 | 45% / 67% | 105,612 | 119.4 |  | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Block | Dawnsteel 2H Sword | 473.1 | 354.3 – 603.6 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Dawnsteel 2H Sword | 467.2 | 350.4 – 595.4 | 0.03 | 93% / 2% | 7 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Dawnsteel 2H Sword | 462.7 | 346.9 – 588.7 | 0.03 | 92% / 21% | 316 | 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Dawnsteel 2H Sword | 442.6 | 333.2 – 557.7 | 0.03 | 93% / 2% | 42 | 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Dawnsteel 2H Sword | 441.2 | 332.2 – 555.6 | 0.03 | 92% / 3% | 18 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Dawnsteel 2H Sword | 424 | 322.4 – 529.7 | 0.04 | 9% / 3% | 52 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Dawnsteel 2H Sword | 396.6 | 302.6 – 489.2 | 0.04 | 89% / 44% | 1,667 | 1.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Dawnsteel 2H Sword | 413.7 | 315.1 – 515.8 | 0.06 | 88% / 5% | 184 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Dawnsteel 2H Sword | 388.4 | 297.1 – 481.2 | 0.04 | 88% / 4% | 105 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Dawnsteel 2H Sword | 415 | 316.1 – 516.3 | 0.06 | 9% / 7% | 199 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Dawnsteel 2H Sword | 369.4 | 285.9 – 453.4 | 0.04 | 87% / 5% | 225 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Dawnsteel 2H Sword | 361.9 | 279.8 – 445.4 | 0.07 | 82% / 68% | 5,288 | 6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Dawnsteel 2H Sword | 263.2 | 211.2 – 308.9 | 0.06 | 78% / 73% | 11,001 | 12.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Dawnsteel 2H Sword | 348.8 | 269.2 – 426.1 | 0.07 | 85% / 14% | 1,753 | 2 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Dawnsteel 2H Sword | 304.2 | 241.1 – 362.4 | 0.15 | 84% / 13% | 2,779 | 3.1 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Dawnsteel 2H Sword | 336.1 | 260.4 – 407.6 | 0.1 | 86% / 1% | 1,915 | 2.2 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Dawnsteel 2H Sword | 238.4 | 193.2 – 278.4 | 0.19 | 8% / 17% | 5,303 | 6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Dawnsteel 2H Sword | 186.5 | 153.4 – 213.8 | 0.24 | 65% / 81% | 23,534 | 26.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Dawnsteel 2H Sword | 217.6 | 178.3 – 252.2 | 0.12 | 65% / 81% | 27,958 | 31.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Dawnsteel 2H Sword | 312.7 | 246.3 – 374.5 | 0.11 | 8% / 19% | 4,046 | 4.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Dawnsteel 2H Sword | 208.1 | 170.7 – 240.8 | 0.22 | 78% / 22% | 9,480 | 10.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Dawnsteel 2H Sword | 207 | 169.7 – 239.4 | 0.22 | 79% / 23% | 7,073 | 8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Dawnsteel 2H Sword | 201.6 | 165.3 – 232.6 | 0.17 | 59% / 84% | 32,120 | 36.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Dawnsteel 2H Sword | 175.2 | 144.8 – 200.2 | 0.26 | 78% / 16% | 9,857 | 11.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Dawnsteel 2H Sword | 179.4 | 148.2 – 205.2 | 0.2 | 69% / 16% | 6,793 | 7.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Dawnsteel 2H Sword | 128.6 | 105.4 – 146.8 | 0.35 | 6% / 17% | 10,528 | 11.9 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Dawnsteel 2H Sword | 68.6 | 55.7 – 78.8 | 0.66 | 36% / 87% | 84,557 | 95.6 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Dawnsteel 2H Sword | 97.7 | 79.5 – 111.8 | 0.67 | 69% / 35% | 20,925 | 23.7 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Dawnsteel 2H Sword | 142 | 116.7 – 162.5 | 0.25 | 63% / 18% | 10,194 | 11.5 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Dawnsteel 2H Sword | 68.8 | 55.9 – 79 | 0.66 | 37% / 88% | 48,450 | 54.8 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Dawnsteel 2H Sword | 120.6 | 98.5 – 137.8 | 0.37 | 69% / 4% | 26,334 | 29.8 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Dawnsteel 2H Sword | 108.6 | 88.5 – 124.3 | 0.51 | 57% / 2% | 12,051 | 13.6 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Dawnsteel 2H Sword | 40.8 | 33.2 – 46.9 | 1.59 | 35% / 24% | 17,568 | 19.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Dawnsteel 2H Sword | 118.7 | 96.8 – 135.7 | 0.46 | 72% / 35% | 25,108 | 28.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Dawnsteel 2H Sword | 73.2 | 59.6 – 84.1 | 0.89 | 25% / 89% | 109,117 | 123.4 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Dawnsteel 2H Sword | 76.2 | 62 – 87.4 | 0.72 | 51% / 23% | 21,004 | 23.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Dawnsteel 2H Sword | 63 | 51.1 – 72.4 | 1.03 | 59% / 48% | 45,237 | 51.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Dawnsteel 2H Sword | 21.3 | 18.9 – 90.4 | 3.05 | 61% / 3% | 35,222 | 39.8 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Block | Dawnsteel 2H Sword | 34.2 | 27.9 – 39.3 | 2.34 | 28% / 31% | 25,022 | 28.3 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Block | Dawnsteel 2H Sword | 38 | 33.8 – 108.5 | 1.45 | 74% / 48% | 37,471 | 42.4 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Dawnsteel 2H Sword | 16.6 | 14.7 – 43.7 | 3.91 | 38% / 9% | 120,757 | 136.5 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Dawnsteel 2H Sword | 60.5 | 49.1 – 69.6 | 1.32 | 58% / 34% | 47,399 | 53.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Dawnsteel 2H Sword | 47.1 | 38.4 – 54.3 | 1.17 | 4% / 28% | 35,778 | 40.5 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Dawnsteel 2H Sword | 45.1 | 36.8 – 51.9 | 1.44 | 48% / 58% | 73,447 | 83 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Dawnsteel 2H Sword | 16.3 | 14.4 – 79 | 4 | 66% / 6% | 76,094 | 86 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Block | Dawnsteel 2H Sword | 57.7 | 46.9 – 66.4 | 1.39 | 55% / 58% | 71,070 | 80.3 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Block | Dawnsteel 2H Sword | 18 | 14.7 – 20.8 | 4.45 | 21% / 91% | 112,832 | 127.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Block | Dawnsteel 2H Sword | 23 | 18.8 – 26.6 | 3.47 | 27% / 36% | 58,888 | 66.6 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Block | Dawnsteel 2H Sword | 3.5 | 3.1 – 37.3 | 18.67 | 37% / 4% | 53,753 | 60.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Block | Dawnsteel 2H Sword | 29.7 | 24.2 – 34.2 | 2.7 | 34% / 35% | 48,672 | 55 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Block | Dawnsteel 2H Sword | 15 | 12.3 – 17.4 | 5.33 | 2% / 91% | 123,615 | 139.8 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Block | Dawnsteel 2H Sword | 19.1 | 15.6 – 22.1 | 4.18 | 24% / 37% | 54,699 | 61.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Block | Dawnsteel 2H Sword | 13.1 | 10.7 – 15.1 | 6.13 | 2% / 91% | 125,391 | 141.8 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Block | Dawnsteel 2H Sword | 9.3 | 7.6 – 10.8 | 8.58 | 14% / 91% | 152,771 | 172.7 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Block | Dawnsteel 2H Sword | 21.6 | 17.6 – 24.9 | 3.01 | 37% / 66% | 104,445 | 118.1 |  | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Accurate | Redwood Bow | 483.7 | 360 – 621.9 | 0.03 | 93% / 3% | 28 | 0 | 608 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Redwood Bow | 486.3 | 361.4 – 627 | 0.03 | 92% / 3% | 24 | 0 | 605 Dawnsteel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Redwood Bow | 491.7 | 364.2 – 636.6 | 0.03 | 92% / 2% | 11 | 0 | 598 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Redwood Bow | 441.9 | 333.5 – 557.1 | 0.03 | 91% / 4% | 96 | 0.1 | 659 Dawnsteel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Redwood Bow | 448 | 337 – 567.6 | 0.03 | 91% / 4% | 51 | 0.1 | 652 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Redwood Bow | 419.6 | 319.3 – 522.4 | 0.04 | 91% / 5% | 121 | 0.1 | 687 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Redwood Bow | 418.9 | 318.8 – 522.1 | 0.04 | 9% / 4% | 67 | 0.1 | 688 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Redwood Bow | 398.4 | 304 – 498.4 | 0.06 | 85% / 7% | 377 | 0.4 | 713 Dawnsteel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Redwood Bow | 377.7 | 289.9 – 463.2 | 0.04 | 89% / 7% | 243 | 0.3 | 738 Dawnsteel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Redwood Bow | 391.7 | 299.5 – 487.5 | 0.06 | 85% / 1% | 484 | 0.6 | 721 Dawnsteel Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Redwood Bow | 346.1 | 267.1 – 422.2 | 0.04 | 84% / 8% | 510 | 0.6 | 777 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Redwood Bow | 385.4 | 296.2 – 477 | 0.07 | 86% / 8% | 290 | 0.3 | 728 Dawnsteel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Redwood Bow | 298.6 | 237.6 – 354.7 | 0.05 | 84% / 11% | 892 | 1 | 835 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Redwood Bow | 309 | 244.1 – 369.5 | 0.08 | 78% / 2% | 3,708 | 4.2 | 822 Dawnsteel Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Redwood Bow | 236.9 | 192.2 – 276.4 | 0.19 | 71% / 18% | 5,698 | 6.4 | 910 Dawnsteel Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Redwood Bow | 294.2 | 234.9 – 349.3 | 0.12 | 78% / 16% | 3,933 | 4.5 | 840 Dawnsteel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Redwood Bow | 175.3 | 144.9 – 200.3 | 0.26 | 6% / 24% | 10,060 | 11.4 | 986 Dawnsteel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Redwood Bow | 231.7 | 188.7 – 269.3 | 0.19 | 77% / 17% | 3,061 | 3.5 | 917 Dawnsteel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Redwood Bow | 265 | 212.3 – 311.5 | 0.09 | 77% / 17% | 3,616 | 4.1 | 876 Dawnsteel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Redwood Bow | 228.8 | 186.8 – 265.6 | 0.15 | 59% / 27% | 7,681 | 8.7 | 920 Dawnsteel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Redwood Bow | 160.3 | 131.8 – 183.5 | 0.28 | 65% / 33% | 18,105 | 20.5 | 1,004 Dawnsteel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Redwood Bow | 148.9 | 122.2 – 170.4 | 0.3 | 62% / 32% | 12,742 | 14.4 | 1,018 Dawnsteel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Redwood Bow | 248.4 | 200.6 – 292.1 | 0.14 | 73% / 21% | 5,504 | 6.2 | 896 Dawnsteel Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Redwood Bow | 127.1 | 104 – 145.1 | 0.35 | 62% / 26% | 19,013 | 21.5 | 1,045 Dawnsteel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Redwood Bow | 127.3 | 104.2 – 145.3 | 0.28 | 54% / 24% | 11,823 | 13.4 | 1,044 Dawnsteel Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Redwood Bow | 79.7 | 65.1 – 91.5 | 0.56 | 41% / 28% | 20,035 | 22.6 | 1,102 Dawnsteel Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Redwood Bow | 127.3 | 104.2 – 145.3 | 0.35 | 63% / 31% | 21,852 | 24.7 | 1,044 Dawnsteel Arrows | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Redwood Bow | 59.8 | 48.6 – 68.9 | 1.09 | 46% / 52% | 36,817 | 41.6 | 1,127 Dawnsteel Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Redwood Bow | 92 | 75.1 – 105.3 | 0.38 | 45% / 28% | 19,270 | 21.8 | 1,087 Dawnsteel Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Redwood Bow | 119.2 | 97.2 – 136.2 | 0.38 | 61% / 31% | 12,718 | 14.4 | 1,054 Dawnsteel Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Redwood Bow | 57.4 | 46.7 – 66.1 | 0.78 | 36% / 54% | 43,533 | 49.2 | 1,130 Dawnsteel Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Redwood Bow | 63.7 | 51.7 – 73.2 | 0.86 | 38% / 32% | 22,368 | 25.3 | 1,122 Dawnsteel Arrows | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Redwood Bow | 53.5 | 43.6 – 61.6 | 1.22 | 56% / 4% | 31,362 | 35.5 | 1,135 Dawnsteel Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Redwood Bow | 68.4 | 55.5 – 78.5 | 0.8 | 46% / 49% | 42,078 | 47.6 | 1,116 Dawnsteel Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Redwood Bow | 153.7 | 126.2 – 176.1 | 0.42 | 5% / 43% | 38,892 | 44 | 1,012 Dawnsteel Arrows | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Redwood Bow | 43 | 35 – 49.5 | 1.28 | 33% / 36% | 38,079 | 43 | 1,148 Dawnsteel Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Redwood Bow | 31.2 | 25.4 – 35.9 | 2.08 | 33% / 63% | 69,177 | 78.2 | 1,162 Dawnsteel Arrows | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Redwood Bow | 5.1 | 4.5 – 55.2 | 12.73 | 43% / 42% | 56,445 | 63.8 | 1,194 Dawnsteel Arrows | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Redwood Bow | 47.1 | 38.4 – 54.3 | 1.7 | 47% / 5% | 43,856 | 49.6 | 1,142 Dawnsteel Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Accurate | Redwood Bow | 15.3 | 13.6 – 72.9 | 3.58 | 57% / 64% | 55,774 | 63.1 | 1,181 Dawnsteel Arrows | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Redwood Bow | 29.2 | 25.9 – 72.9 | 2.23 | 59% / 51% | 55,615 | 62.9 | 1,164 Dawnsteel Arrows | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Redwood Bow | 27.9 | 22.7 – 32.1 | 2.87 | 31% / 53% | 83,309 | 94.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Redwood Bow | 26 | 21.2 – 30 | 2.12 | 25% / 45% | 63,161 | 71.4 | 1,168 Dawnsteel Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Redwood Bow | 20.2 | 16.5 – 23.4 | 3.21 | 25% / 7% | 99,584 | 112.6 | 1,175 Dawnsteel Arrows | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Redwood Bow | 3.2 | 2.9 – 45.6 | 20.04 | 43% / 71% | 100,631 | 113.8 | 1,196 Dawnsteel Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Accurate | Redwood Bow | 20.6 | 16.8 – 23.8 | 3.89 | 22% / 69% | 95,158 | 107.6 | 1,175 Dawnsteel Arrows | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Accurate | Redwood Bow | 36.1 | 29.4 – 41.6 | 2.21 | 4% / 54% | 55,680 | 63 | 1,156 Dawnsteel Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Accurate | Redwood Bow | 12.2 | 10 – 14.1 | 6.55 | 17% / 55% | 99,098 | 112 | 1,185 Dawnsteel Arrows | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Redwood Bow | 0.2 | 0.2 – 46.1 | 287.29 | 56% / 6% | 87,761 | 99.2 | 1,200 Dawnsteel Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Accurate | Redwood Bow | 15.9 | 13 – 18.4 | 5.04 | 22% / 5% | 76,294 | 86.2 | 1,181 Dawnsteel Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Accurate | Redwood Bow | 31.4 | 25.6 – 36.2 | 2.55 | 38% / 55% | 63,250 | 71.5 | 1,162 Dawnsteel Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Redwood Bow | 25.9 | 21.1 – 29.8 | 3.09 | 4% / 57% | 91,307 | 103.2 | 1,168 Dawnsteel Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Accurate | Redwood Bow | 27.2 | 22.2 – 31.4 | 2.94 | 37% / 56% | 65,731 | 74.3 | 1,167 Dawnsteel Arrows | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Accurate | Redwood Bow | 22.1 | 18 – 25.5 | 3.62 | 3% / 64% | 90,017 | 101.8 | 1,173 Dawnsteel Arrows | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Accurate | Redwood Bow | 9.7 | 7.9 – 11.2 | 6.71 | 2% / 75% | 130,744 | 147.8 | 1,188 Dawnsteel Arrows | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 444.1 | 334.2 – 560.1 | 0.03 | 93% / 3% | 30 | 0 | 547 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 447.5 | 336.4 – 565.2 | 0.03 | 93% / 3% | 26 | 0 | 544 Dragon Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 454.4 | 340.5 – 575.8 | 0.03 | 93% / 2% | 12 | 0 | 537 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 406.4 | 309.9 – 501.3 | 0.04 | 91% / 4% | 102 | 0.1 | 586 Dragon Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 418.5 | 318.5 – 520.2 | 0.04 | 91% / 4% | 54 | 0.1 | 573 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 393.2 | 300.1 – 482.9 | 0.04 | 91% / 5% | 127 | 0.1 | 599 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 387.8 | 296 – 474.4 | 0.04 | 91% / 4% | 70 | 0.1 | 605 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Dawnsteel 2H Crossbow | 396.9 | 302.8 – 489.6 | 0.06 | 89% / 7% | 378 | 0.4 | 595 Dragon Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 364.3 | 281.8 – 444.7 | 0.04 | 88% / 7% | 248 | 0.3 | 629 Dragon Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Dawnsteel 2H Crossbow | 378.7 | 292.1 – 467.3 | 0.07 | 85% / 1% | 494 | 0.6 | 614 Dragon Bone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 343.2 | 264.7 – 415.8 | 0.04 | 88% / 8% | 512 | 0.6 | 650 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Dawnsteel 2H Crossbow | 381.2 | 292.2 – 469.3 | 0.07 | 89% / 8% | 292 | 0.3 | 611 Dragon Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Dawnsteel 2H Crossbow | 300.8 | 239 – 357.5 | 0.05 | 85% / 11% | 889 | 1 | 693 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Dawnsteel 2H Crossbow | 305.8 | 242.1 – 365.1 | 0.08 | 8% / 2% | 3,726 | 4.2 | 688 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 236.6 | 192 – 275.9 | 0.19 | 69% / 18% | 5,701 | 6.5 | 759 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Dawnsteel 2H Crossbow | 287.8 | 230.8 – 340.9 | 0.12 | 76% / 16% | 3,969 | 4.5 | 707 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 200.3 | 164.4 – 231 | 0.23 | 72% / 24% | 9,747 | 11 | 796 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 246 | 198.9 – 286.1 | 0.18 | 83% / 17% | 3,002 | 3.4 | 749 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Dawnsteel 2H Crossbow | 281.2 | 224.7 – 331.9 | 0.09 | 83% / 17% | 3,534 | 4 | 713 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Dawnsteel 2H Crossbow | 258.1 | 207.2 – 303 | 0.14 | 72% / 27% | 7,382 | 8.3 | 737 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 171.2 | 141.3 – 195.7 | 0.26 | 68% / 33% | 17,863 | 20.2 | 825 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 145 | 119.2 – 166 | 0.31 | 59% / 32% | 12,802 | 14.5 | 852 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Dawnsteel 2H Crossbow | 274.1 | 218.1 – 322.9 | 0.13 | 81% / 21% | 5,311 | 6 | 720 Dragon Bone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 113.9 | 92.9 – 130.3 | 0.4 | 55% / 26% | 19,307 | 21.8 | 884 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Dawnsteel 2H Crossbow | 166.5 | 137.2 – 190.3 | 0.21 | 74% / 24% | 11,280 | 12.8 | 830 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 120.8 | 98.6 – 138 | 0.37 | 65% / 28% | 19,122 | 21.6 | 877 Dragon Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 128 | 104.8 – 146 | 0.35 | 63% / 31% | 21,836 | 24.7 | 870 Dragon Bone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 66.3 | 53.8 – 76.2 | 0.98 | 51% / 52% | 36,559 | 41.3 | 932 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Dawnsteel 2H Crossbow | 131.7 | 107.9 – 150.2 | 0.27 | 67% / 28% | 18,411 | 20.8 | 866 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 143.8 | 118.1 – 164.5 | 0.31 | 74% / 31% | 12,355 | 14 | 853 Dragon Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Dawnsteel 2H Crossbow | 87.6 | 71.6 – 100.4 | 0.51 | 55% / 54% | 42,111 | 47.6 | 911 Dragon Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 101 | 82.1 – 115.7 | 0.55 | 62% / 32% | 21,459 | 24.3 | 897 Dragon Bone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 40.8 | 33.2 – 46.9 | 1.59 | 41% / 4% | 31,793 | 35.9 | 958 Dragon Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 64.6 | 52.4 – 74.2 | 0.85 | 42% / 49% | 42,252 | 47.8 | 934 Dragon Bone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 147.5 | 121.1 – 168.7 | 0.44 | 51% / 43% | 39,184 | 44.3 | 850 Dragon Bone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 74.2 | 60.4 – 85.2 | 0.74 | 57% / 36% | 36,808 | 41.6 | 924 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 35.8 | 29.1 – 41.1 | 1.82 | 37% / 63% | 68,848 | 77.8 | 964 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 17.4 | 15.4 – 86.5 | 3.73 | 68% / 42% | 55,732 | 63 | 982 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 33.9 | 27.6 – 39 | 2.36 | 33% / 5% | 44,473 | 50.3 | 965 Dragon Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 25.6 | 22.7 – 82.6 | 2.15 | 61% / 64% | 55,180 | 62.4 | 974 Dragon Bone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 43.1 | 38.3 – 90.1 | 1.51 | 72% / 51% | 54,800 | 62 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 23 | 18.8 – 26.6 | 3.48 | 25% / 53% | 83,732 | 94.7 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 48.4 | 39.6 – 55.9 | 1.14 | 46% / 45% | 61,677 | 69.7 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 23.1 | 18.8 – 26.6 | 2.82 | 28% / 7% | 99,290 | 112.2 | 976 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 9 | 7.9 – 52.2 | 7.25 | 48% / 71% | 100,043 | 113.1 | 991 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 33.3 | 27.1 – 38.3 | 2.4 | 36% / 69% | 93,901 | 106.2 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 56 | 45.6 – 64.4 | 1.43 | 6% / 54% | 54,509 | 61.6 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 23.2 | 18.9 – 26.8 | 3.45 | 32% / 55% | 97,974 | 110.8 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 2.5 | 2.2 – 36.5 | 26.36 | 42% / 6% | 87,560 | 99 | 998 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 33.4 | 27.2 – 38.4 | 2.4 | 44% / 5% | 74,914 | 84.7 | 966 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 48.1 | 39.3 – 55.5 | 1.66 | 59% / 55% | 62,136 | 70.2 | 951 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 19.1 | 15.6 – 22.1 | 4.18 | 28% / 57% | 91,951 | 104 | 980 Dragon Bone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 43 | 35.1 – 49.5 | 1.86 | 58% / 56% | 64,643 | 73.1 | 956 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 22.6 | 18.5 – 26.1 | 3.54 | 3% / 64% | 89,968 | 101.7 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 11.2 | 9.1 – 12.9 | 5.81 | 22% / 75% | 130,542 | 147.6 | 989 Dragon Bone Bolts | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 443.9 | 334.1 – 559.8 | 0.03 | 93% / 3% | 29 | 0 | 547 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 446 | 335.6 – 563 | 0.03 | 92% / 3% | 25 | 0 | 545 Dragon Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 454.3 | 340.4 – 575.7 | 0.03 | 93% / 2% | 11 | 0 | 537 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 406.3 | 309.9 – 501.3 | 0.04 | 91% / 4% | 98 | 0.1 | 586 Dragon Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 418.8 | 318.7 – 520.2 | 0.04 | 91% / 4% | 52 | 0.1 | 573 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 393.9 | 300.6 – 484 | 0.04 | 91% / 5% | 122 | 0.1 | 598 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 385 | 293.9 – 471.4 | 0.04 | 9% / 4% | 68 | 0.1 | 608 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Dawnsteel 2H Crossbow | 387.5 | 297.3 – 480.4 | 0.07 | 86% / 7% | 370 | 0.4 | 605 Dragon Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 365.8 | 283 – 444.9 | 0.04 | 89% / 7% | 239 | 0.3 | 627 Dragon Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Dawnsteel 2H Crossbow | 380.9 | 293.5 – 470.3 | 0.07 | 86% / 1% | 474 | 0.5 | 612 Dragon Bone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 333.2 | 258.7 – 403.4 | 0.04 | 84% / 8% | 501 | 0.6 | 660 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Dawnsteel 2H Crossbow | 374 | 289.1 – 460.4 | 0.07 | 86% / 8% | 285 | 0.3 | 619 Dragon Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Dawnsteel 2H Crossbow | 301.7 | 239.6 – 358.9 | 0.05 | 85% / 1% | 856 | 1 | 692 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Dawnsteel 2H Crossbow | 310.7 | 245.1 – 371.7 | 0.08 | 82% / 2% | 3,563 | 4 | 683 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 243.7 | 197.3 – 285.7 | 0.18 | 72% / 17% | 5,440 | 6.2 | 752 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Dawnsteel 2H Crossbow | 288.5 | 231.2 – 341.8 | 0.12 | 76% / 15% | 3,820 | 4.3 | 706 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 167.6 | 138.2 – 191.6 | 0.27 | 58% / 23% | 9,784 | 11.1 | 829 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 230.6 | 188 – 267.9 | 0.2 | 76% / 16% | 2,953 | 3.3 | 765 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Dawnsteel 2H Crossbow | 264.4 | 211.9 – 310.7 | 0.1 | 76% / 16% | 3,486 | 3.9 | 730 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Dawnsteel 2H Crossbow | 218.4 | 179.1 – 253.2 | 0.16 | 58% / 26% | 7,502 | 8.5 | 777 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 179 | 148 – 204.7 | 0.25 | 72% / 32% | 17,044 | 19.3 | 818 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 153.2 | 125.7 – 175.4 | 0.29 | 63% / 31% | 12,214 | 13.8 | 844 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Dawnsteel 2H Crossbow | 253.8 | 204.3 – 298.2 | 0.14 | 73% / 2% | 5,264 | 6 | 741 Dragon Bone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 115.3 | 94.1 – 131.9 | 0.39 | 55% / 25% | 18,570 | 21 | 882 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Dawnsteel 2H Crossbow | 132.5 | 108.6 – 151.1 | 0.26 | 56% / 23% | 11,321 | 12.8 | 865 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 82.1 | 67 – 94.2 | 0.55 | 42% / 27% | 19,250 | 21.8 | 916 Dragon Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 132.4 | 108.5 – 151 | 0.34 | 66% / 3% | 20,927 | 23.7 | 865 Dragon Bone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 74.3 | 60.5 – 85.3 | 0.88 | 58% / 51% | 35,116 | 39.7 | 924 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Dawnsteel 2H Crossbow | 94.7 | 77.2 – 108.3 | 0.37 | 46% / 27% | 18,510 | 20.9 | 904 Dragon Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 119.4 | 97.4 – 136.4 | 0.38 | 6% / 3% | 12,250 | 13.8 | 878 Dragon Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Dawnsteel 2H Crossbow | 56.2 | 45.8 – 64.7 | 0.8 | 34% / 53% | 42,354 | 47.9 | 943 Dragon Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Dawnsteel 2H Crossbow | 65.8 | 53.4 – 75.6 | 0.84 | 39% / 3% | 21,500 | 24.3 | 933 Dragon Bone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 48 | 39.2 – 55.3 | 1.35 | 49% / 38% | 30,395 | 34.4 | 951 Dragon Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Dawnsteel 2H Crossbow | 72.2 | 58.7 – 82.8 | 0.76 | 48% / 47% | 40,426 | 45.7 | 926 Dragon Bone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 157.4 | 129.4 – 180.4 | 0.41 | 55% / 41% | 37,299 | 42.2 | 840 Dragon Bone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Dawnsteel 2H Crossbow | 44.7 | 36.5 – 51.6 | 1.23 | 33% / 35% | 36,616 | 41.4 | 954 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 42.3 | 34.5 – 48.7 | 1.54 | 44% / 62% | 67,074 | 75.8 | 957 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 11.8 | 10.5 – 60 | 5.49 | 46% / 41% | 54,004 | 61 | 988 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 40.2 | 32.8 – 46.3 | 1.99 | 39% / 48% | 42,674 | 48.2 | 959 Dragon Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Dawnsteel 2H Crossbow | 27.4 | 24.3 – 87.9 | 2.01 | 65% / 62% | 54,056 | 61.1 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 35.2 | 31.3 – 74 | 1.84 | 58% / 49% | 53,435 | 60.4 | 964 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 23.6 | 19.2 – 27.2 | 3.4 | 25% / 52% | 81,230 | 91.8 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Dawnsteel 2H Crossbow | 27.4 | 22.4 – 31.6 | 2 | 26% / 43% | 60,759 | 68.7 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 27.5 | 22.4 – 31.7 | 2.37 | 33% / 69% | 97,531 | 110.3 | 972 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 10.2 | 9 – 59 | 6.38 | 55% / 7% | 98,666 | 111.5 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 20 | 16.4 – 23.1 | 4 | 21% / 68% | 93,837 | 106.1 | 980 Dragon Bone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 35.6 | 29 – 40.9 | 2.25 | 38% / 52% | 54,088 | 61.1 | 964 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 12.7 | 10.4 – 14.7 | 6.29 | 17% / 54% | 96,383 | 109 | 987 Dragon Bone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 2.9 | 2.6 – 42.4 | 22.52 | 5% / 59% | 85,622 | 96.8 | 997 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 17.5 | 14.3 – 20.2 | 4.57 | 23% / 49% | 73,616 | 83.2 | 982 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 29.9 | 24.4 – 34.4 | 2.68 | 36% / 54% | 61,639 | 69.7 | 970 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 22.8 | 18.6 – 26.3 | 3.52 | 34% / 56% | 89,313 | 101 | 977 Dragon Bone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 26.4 | 21.5 – 30.4 | 3.04 | 35% / 55% | 64,097 | 72.5 | 973 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Dawnsteel 2H Crossbow | 25.2 | 20.6 – 29.1 | 3.17 | 34% / 62% | 88,054 | 99.5 | 974 Dragon Bone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 13.4 | 10.9 – 15.5 | 4.84 | 26% / 75% | 128,987 | 145.8 | 986 Dragon Bone Bolts | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 473.3 | 354.4 – 605.1 | 0.03 | 93% / 4% | 11 | 0 | 4,517 Air Rune, 1,129 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 466.8 | 350 – 596.4 | 0.03 | 91% / 6% | 80 | 0.1 | 4,574 Air Rune, 1,144 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 467.4 | 350.5 – 597.5 | 0.03 | 91% / 2% | 16 | 0 | 4,569 Air Rune, 1,142 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 455.1 | 341.1 – 579.5 | 0.03 | 91% / 6% | 49 | 0.1 | 4,678 Air Rune, 1,170 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 429.5 | 326.3 – 540.5 | 0.04 | 89% / 8% | 154 | 0.2 | 4,906 Air Rune, 1,227 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 436.5 | 330.5 – 548.5 | 0.03 | 91% / 7% | 68 | 0.1 | 4,844 Air Rune, 1,211 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 406.6 | 310.1 – 508 | 0.04 | 87% / 3% | 83 | 0.1 | 5,110 Air Rune, 1,278 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Water Fury Staff + Air Crush | 427.9 | 325.1 – 537.6 | 0.06 | 89% / 1% | 227 | 0.3 | 4,921 Air Rune, 1,230 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 408.3 | 311.3 – 506.3 | 0.04 | 9% / 10% | 143 | 0.2 | 5,095 Air Rune, 1,274 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Water Fury Staff + Water Vortex | 363.9 | 281.4 – 448.4 | 0.07 | 75% / 21% | 1,410 | 1.6 | 4,804 Water Rune, 686 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Water Fury Staff + Air Crush | 380 | 292.9 – 469 | 0.04 | 86% / 12% | 325 | 0.4 | 5,347 Air Rune, 1,337 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Water Fury Staff + Air Crush | 367.4 | 284.3 – 453.6 | 0.07 | 78% / 6% | 332 | 0.4 | 5,459 Air Rune, 1,365 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Water Fury Staff + Water Vortex | 268.4 | 214.3 – 316.3 | 0.06 | 72% / 8% | 913 | 1 | 5,547 Water Rune, 792 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Water Fury Staff + Air Crush | 263.6 | 211.4 – 309.5 | 0.1 | 61% / 44% | 10,678 | 12.1 | 6,382 Air Rune, 1,596 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 154.9 | 127.3 – 177.6 | 0.29 | 4% / 36% | 15,902 | 18 | 7,349 Air Rune, 1,837 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Water Fury Staff + Air Crush | 333.7 | 259 – 404.1 | 0.1 | 77% / 23% | 3,545 | 4 | 5,759 Air Rune, 1,440 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 97.3 | 79.2 – 111.3 | 0.46 | 3% / 51% | 28,386 | 32.1 | 7,861 Air Rune, 1,965 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 188.1 | 154.7 – 215.8 | 0.24 | 57% / 12% | 2,849 | 3.2 | 7,054 Air Rune, 1,763 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Water Fury Staff + Air Crush | 225.9 | 184.9 – 262.1 | 0.11 | 57% / 12% | 3,354 | 3.8 | 6,717 Air Rune, 1,679 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Water Fury Staff + Air Crush | 136.1 | 111.6 – 155.6 | 0.26 | 3% / 55% | 21,123 | 23.9 | 7,517 Air Rune, 1,879 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 98.8 | 80.3 – 113.2 | 0.46 | 35% / 63% | 43,440 | 49.1 | 7,848 Air Rune, 1,962 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 79.2 | 64.6 – 90.9 | 0.57 | 29% / 6% | 29,862 | 33.8 | 8,023 Air Rune, 2,006 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Water Fury Staff + Air Crush | 216.9 | 177.8 – 251.4 | 0.16 | 5% / 15% | 4,781 | 5.4 | 6,798 Air Rune, 1,699 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 154.6 | 126.9 – 177.2 | 0.29 | 58% / 38% | 19,940 | 22.5 | 7,352 Air Rune, 1,838 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Water Fury Staff + Air Crush | 213.4 | 174.8 – 247.4 | 0.16 | 74% / 35% | 11,843 | 13.4 | 6,828 Air Rune, 1,707 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 130 | 106.5 – 148.4 | 0.35 | 53% / 42% | 21,896 | 24.8 | 7,570 Air Rune, 1,893 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 62.3 | 50.5 – 71.6 | 0.72 | 27% / 22% | 19,440 | 22 | 8,173 Air Rune, 2,043 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 28.7 | 23.4 – 33 | 2.27 | 21% / 75% | 61,528 | 69.6 | 7,413 Water Rune, 1,059 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Water Fury Staff + Air Crush | 159.8 | 131.5 – 183 | 0.22 | 56% / 42% | 21,016 | 23.8 | 7,305 Air Rune, 1,826 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 63.4 | 51.4 – 72.9 | 0.71 | 29% / 22% | 10,967 | 12.4 | 8,163 Air Rune, 2,041 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Water Fury Staff + Air Crush | 28.2 | 23 – 32.5 | 1.59 | 16% / 76% | 69,926 | 79 | 8,476 Air Rune, 2,119 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Water Fury Staff + Air Crush | 108.1 | 88.2 – 123.8 | 0.51 | 49% / 48% | 25,740 | 29.1 | 7,765 Air Rune, 1,941 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Water Fury Staff + Air Crush | 76.8 | 62.6 – 88.2 | 0.85 | 6% / 56% | 34,648 | 39.2 | 8,044 Air Rune, 2,011 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Water Fury Staff + Air Crush | 31.3 | 25.5 – 36 | 1.76 | 19% / 72% | 71,371 | 80.7 | 8,449 Air Rune, 2,112 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 64.3 | 52.2 – 73.9 | 1.01 | 19% / 31% | 34,657 | 39.2 | 7,136 Water Rune, 1,019 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Water Fury Staff + Air Crush | 74.4 | 60.5 – 85.4 | 0.74 | 42% / 54% | 44,670 | 50.5 | 8,066 Air Rune, 2,016 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 14.5 | 11.8 – 16.8 | 4.48 | 15% / 8% | 98,412 | 111.3 | 7,523 Water Rune, 1,075 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Water Fury Staff + Air Crush | 37.7 | 33.4 – 115.1 | 1.73 | 68% / 59% | 62,207 | 70.3 | 8,392 Air Rune, 2,098 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 78.6 | 64.2 – 90.3 | 1.02 | 51% / 64% | 45,151 | 51 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Water Fury Staff + Air Crush | 16.1 | 14.3 – 47.5 | 3.41 | 29% / 8% | 76,936 | 87 | 8,584 Air Rune, 2,146 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 18.6 | 16.5 – 40.2 | 3.5 | 3% / 36% | 44,075 | 49.8 | 7,492 Water Rune, 1,070 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 34.2 | 27.9 – 39.4 | 2.34 | 27% / 66% | 86,098 | 97.3 | 8,423 Air Rune, 2,106 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Water Fury Staff + Air Crush | 46 | 37.6 – 53.1 | 1.2 | 33% / 61% | 71,591 | 80.9 | 8,318 Air Rune, 2,080 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 9.2 | 7.5 – 10.7 | 7.03 | 11% / 83% | 129,827 | 146.8 | 7,564 Water Rune, 1,081 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 3 | 2.7 – 22.5 | 21.57 | 20% / 84% | 128,530 | 145.3 | 7,613 Water Rune, 1,088 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 11.2 | 9.2 – 13 | 7.11 | 1% / 83% | 125,515 | 141.9 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 16.6 | 13.6 – 19.2 | 4.82 | 17% / 39% | 44,588 | 50.4 | 8,580 Air Rune, 2,145 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 22.1 | 18 – 25.5 | 3.62 | 23% / 69% | 103,673 | 117.2 | 8,531 Air Rune, 2,133 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 11.7 | 10.3 – 67 | 5.57 | 59% / 71% | 87,609 | 99 | 7,546 Water Rune, 1,078 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 46.9 | 38.3 – 54.1 | 1.71 | 47% / 64% | 80,732 | 91.3 | 8,310 Air Rune, 2,077 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 14.2 | 11.6 – 16.4 | 5.63 | 16% / 4% | 50,960 | 57.6 | 8,601 Air Rune, 2,150 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 39.9 | 32.5 – 45.9 | 2 | 45% / 69% | 93,285 | 105.5 | 8,372 Air Rune, 2,093 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 12.3 | 10 – 14.2 | 6.53 | 16% / 42% | 53,232 | 60.2 | 8,618 Air Rune, 2,155 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 9.6 | 7.8 – 11.1 | 8.32 | 11% / 51% | 79,893 | 90.3 | 8,642 Air Rune, 2,160 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 4.4 | 3.6 – 5.1 | 14.67 | 8% / 86% | 160,497 | 181.4 | 7,602 Water Rune, 1,086 Decay Rune | 0 | Dragon's Pass |
| Golbin | 1 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 522.7 | 380.3 – 688.3 | 0.03 | 92% / 4% | 10 | 0 | 4,983 Air Rune, 1,246 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 510.5 | 374.1 – 670.1 | 0.03 | 91% / 6% | 70 | 0.1 | 5,115 Air Rune, 1,279 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 513.3 | 375.5 – 675.7 | 0.03 | 9% / 2% | 14 | 0 | 5,085 Air Rune, 1,271 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 485.4 | 360.9 – 625.1 | 0.03 | 91% / 6% | 45 | 0.1 | 5,389 Air Rune, 1,347 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 467.3 | 350.5 – 601.6 | 0.03 | 88% / 8% | 138 | 0.2 | 5,586 Air Rune, 1,396 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 466.8 | 350 – 599.8 | 0.03 | 89% / 7% | 62 | 0.1 | 5,591 Air Rune, 1,398 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 428.9 | 325.9 – 541.5 | 0.04 | 85% / 3% | 77 | 0.1 | 6,003 Air Rune, 1,501 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Water Fury Wand + Air Crush | 461.4 | 346.3 – 593.4 | 0.05 | 85% / 1% | 206 | 0.2 | 5,650 Air Rune, 1,412 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 432.8 | 328.5 – 547.3 | 0.04 | 86% / 1% | 132 | 0.1 | 5,960 Air Rune, 1,490 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Fury Wand + Water Vortex | 388.9 | 298 – 485.8 | 0.06 | 73% / 2% | 1,303 | 1.5 | 5,633 Water Rune, 805 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Fury Wand + Air Crush | 412.6 | 314.3 – 516.9 | 0.04 | 87% / 12% | 296 | 0.3 | 6,180 Air Rune, 1,545 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Water Fury Wand + Air Crush | 369.5 | 286 – 456.8 | 0.07 | 73% / 6% | 318 | 0.4 | 6,649 Air Rune, 1,662 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Water Fury Wand + Water Vortex | 261.3 | 209.9 – 306.6 | 0.06 | 65% / 7% | 888 | 1 | 6,847 Water Rune, 978 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Water Fury Wand + Air Crush | 233.3 | 189.8 – 271.6 | 0.11 | 5% / 42% | 10,722 | 12.1 | 8,129 Air Rune, 2,032 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 144.9 | 119.2 – 165.9 | 0.31 | 36% / 35% | 15,506 | 17.5 | 9,090 Air Rune, 2,273 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Water Fury Wand + Air Crush | 363.8 | 281.4 – 448.3 | 0.1 | 81% / 22% | 3,257 | 3.7 | 6,711 Air Rune, 1,678 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 91.5 | 74.7 – 104.8 | 0.49 | 27% / 49% | 27,645 | 31.2 | 9,672 Air Rune, 2,418 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 157.4 | 129.4 – 180.4 | 0.29 | 44% / 11% | 2,851 | 3.2 | 8,955 Air Rune, 2,239 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Water Fury Wand + Air Crush | 185.7 | 152.9 – 212.8 | 0.14 | 44% / 11% | 3,404 | 3.9 | 8,647 Air Rune, 2,162 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Water Fury Wand + Air Crush | 121.2 | 99 – 138.5 | 0.29 | 27% / 54% | 20,917 | 23.6 | 9,348 Air Rune, 2,337 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 79.3 | 64.7 – 91 | 0.57 | 26% / 62% | 43,576 | 49.3 | 9,804 Air Rune, 2,451 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 73.6 | 59.9 – 84.5 | 0.61 | 26% / 59% | 29,402 | 33.2 | 9,866 Air Rune, 2,466 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Water Fury Wand + Air Crush | 176.6 | 146 – 201.8 | 0.2 | 37% / 14% | 4,849 | 5.5 | 8,746 Air Rune, 2,187 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 181.2 | 149.5 – 207.3 | 0.25 | 68% / 36% | 18,592 | 21 | 8,697 Air Rune, 2,174 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Water Fury Wand + Air Crush | 170.6 | 140.8 – 194.9 | 0.2 | 55% / 33% | 12,047 | 13.6 | 8,812 Air Rune, 2,203 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 158.6 | 130.4 – 181.7 | 0.28 | 64% / 4% | 20,386 | 23.1 | 8,942 Air Rune, 2,235 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 47.6 | 38.9 – 55 | 0.94 | 2% / 22% | 19,027 | 21.5 | 10,149 Air Rune, 2,537 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 21.9 | 17.9 – 25.3 | 2.96 | 16% / 74% | 61,346 | 69.3 | 9,125 Water Rune, 1,304 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Water Fury Wand + Air Crush | 188.7 | 155.1 – 216.6 | 0.18 | 66% / 41% | 19,535 | 22.1 | 8,615 Air Rune, 2,154 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 47.7 | 38.9 – 55 | 0.94 | 21% / 21% | 10,747 | 12.2 | 10,148 Air Rune, 2,537 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Water Fury Wand + Air Crush | 25.5 | 20.8 – 29.4 | 1.77 | 15% / 75% | 69,466 | 78.5 | 10,390 Air Rune, 2,597 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 133.4 | 109.3 – 152.2 | 0.41 | 62% / 46% | 24,083 | 27.2 | 9,216 Air Rune, 2,304 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Water Fury Wand + Air Crush | 40.9 | 33.3 – 47 | 1.59 | 31% / 55% | 35,100 | 39.7 | 10,222 Air Rune, 2,556 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 27.9 | 22.7 – 32.1 | 1.97 | 17% / 71% | 70,778 | 80 | 10,364 Air Rune, 2,591 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 49.3 | 40.3 – 56.9 | 1.32 | 14% / 3% | 33,937 | 38.4 | 8,864 Water Rune, 1,266 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 96.9 | 78.9 – 110.9 | 0.57 | 56% / 52% | 42,292 | 47.8 | 9,613 Air Rune, 2,403 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 10.9 | 8.9 – 12.6 | 5.97 | 11% / 79% | 98,095 | 110.9 | 9,230 Water Rune, 1,318 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Water Fury Wand + Air Crush | 16.5 | 14.6 – 76.6 | 3.94 | 44% / 57% | 62,132 | 70.2 | 10,487 Air Rune, 2,622 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 39 | 31.8 – 44.9 | 2.05 | 24% / 63% | 46,286 | 52.3 | 10,243 Air Rune, 2,561 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 8.6 | 7.6 – 36.2 | 6.41 | 22% / 8% | 77,011 | 87.1 | 10,573 Air Rune, 2,643 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 11 | 9.7 – 30.2 | 5.93 | 22% / 35% | 42,798 | 48.4 | 9,229 Water Rune, 1,318 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 48.5 | 39.6 – 56 | 1.65 | 39% / 65% | 83,431 | 94.3 | 10,139 Air Rune, 2,535 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 64.3 | 52.1 – 73.8 | 0.86 | 46% / 6% | 68,755 | 77.7 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 7 | 5.7 – 8.1 | 9.33 | 8% / 83% | 129,464 | 146.4 | 9,267 Water Rune, 1,324 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 0.8 | 0.7 – 16.7 | 85.8 | 15% / 83% | 128,192 | 144.9 | 9,326 Water Rune, 1,332 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 10 | 8.1 – 11.5 | 8.02 | 9% / 82% | 124,978 | 141.3 | 10,558 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 12.2 | 9.9 – 14.1 | 6.56 | 12% / 37% | 43,153 | 48.8 | 10,534 Air Rune, 2,634 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 31.9 | 26 – 36.7 | 2.51 | 33% / 68% | 101,143 | 114.3 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 2.5 | 2.2 – 36.4 | 25.66 | 32% / 7% | 87,330 | 98.7 | 9,309 Water Rune, 1,330 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 22.9 | 18.7 – 26.5 | 3.49 | 22% / 63% | 81,338 | 92 | 10,418 Air Rune, 2,604 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 10.3 | 8.4 – 11.9 | 7.76 | 12% / 39% | 49,293 | 55.7 | 10,554 Air Rune, 2,639 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 19.2 | 15.7 – 22.1 | 4.17 | 21% / 68% | 94,000 | 106.3 | 10,458 Air Rune, 2,615 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 8.9 | 7.2 – 10.3 | 8.99 | 11% / 4% | 51,463 | 58.2 | 10,570 Air Rune, 2,642 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 6.9 | 5.7 – 8 | 11.53 | 8% / 5% | 77,559 | 87.7 | 10,591 Air Rune, 2,648 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Focused | Water Fury Wand + Water Vortex | 3.2 | 2.6 – 3.7 | 20.17 | 6% / 85% | 160,065 | 181 | 9,303 Water Rune, 1,329 Decay Rune | 0 | Dragon's Pass |

### Mốc 80

585 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Dragon Spear | 491.8 | 364.3 – 634.5 | 0.03 | 93% / 1% | 9 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Dragon Spear | 487.7 | 362.1 – 627.9 | 0.03 | 93% / 2% | 6 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Dragon Spear | 486.4 | 361.4 – 625.9 | 0.03 | 93% / 2% | 277 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Dragon Spear | 457.6 | 343 – 580.7 | 0.03 | 93% / 2% | 34 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Dragon Spear | 466.1 | 349.5 – 593.9 | 0.03 | 93% / 2% | 14 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Dragon Spear | 442.1 | 333.3 – 557.4 | 0.03 | 92% / 3% | 42 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Dragon Spear | 416.9 | 317.4 – 518.3 | 0.04 | 91% / 41% | 1,482 | 1.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Dragon Spear | 436.9 | 330.8 – 551.7 | 0.06 | 89% / 4% | 147 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Dragon Spear | 413.1 | 314.7 – 513.4 | 0.04 | 9% / 3% | 84 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Dragon Spear | 435.2 | 329.8 – 546.5 | 0.06 | 91% / 6% | 159 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Dragon Spear | 408.4 | 311.4 – 504.6 | 0.04 | 91% / 4% | 175 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Dragon Spear | 395.4 | 302.1 – 491.9 | 0.06 | 86% / 65% | 4,713 | 5.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Dragon Spear | 306.1 | 242.3 – 365.2 | 0.05 | 83% / 71% | 9,497 | 10.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Dragon Spear | 383.5 | 293.4 – 472.1 | 0.07 | 89% / 11% | 1,206 | 1.4 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Dragon Spear | 331.7 | 257.8 – 400.6 | 0.14 | 87% / 11% | 1,936 | 2.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Dragon Spear | 357.9 | 276.6 – 439.5 | 0.1 | 84% / 8% | 1,423 | 1.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Dragon Spear | 265.1 | 212.3 – 311.4 | 0.17 | 82% / 14% | 3,806 | 4.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Dragon Spear | 230 | 187.6 – 267.2 | 0.2 | 74% / 8% | 20,692 | 23.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Dragon Spear | 270.4 | 215.5 – 319.1 | 0.09 | 74% / 8% | 24,204 | 27.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Dragon Spear | 349.4 | 269.7 – 426.9 | 0.1 | 82% / 16% | 2,882 | 3.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Dragon Spear | 243.8 | 197.4 – 283.4 | 0.18 | 85% / 19% | 6,796 | 7.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Dragon Spear | 239.3 | 193.9 – 277.6 | 0.19 | 84% / 19% | 5,099 | 5.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Dragon Spear | 257.7 | 207 – 302.6 | 0.14 | 7% / 83% | 28,051 | 31.7 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Dragon Spear | 184.2 | 151.8 – 211 | 0.24 | 73% / 14% | 7,571 | 8.6 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Dragon Spear | 204.1 | 167.2 – 235.8 | 0.17 | 71% / 14% | 5,126 | 5.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Dragon Spear | 185.8 | 152.9 – 212.9 | 0.24 | 80% / 14% | 7,654 | 8.7 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Dragon Spear | 109.4 | 89.2 – 125.3 | 0.41 | 51% / 87% | 76,465 | 86.5 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Dragon Spear | 127.2 | 104.1 – 145.2 | 0.51 | 79% / 29% | 15,503 | 17.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Dragon Spear | 200.7 | 164.7 – 231.5 | 0.17 | 81% / 15% | 7,420 | 8.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Dragon Spear | 107.6 | 87.7 – 123.2 | 0.42 | 53% / 87% | 43,932 | 49.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Dragon Spear | 138.8 | 113.9 – 158.9 | 0.32 | 72% / 33% | 19,950 | 22.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Dragon Spear | 161.2 | 132.7 – 184.6 | 0.34 | 79% / 17% | 8,887 | 10.1 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Dragon Spear | 70.6 | 57.4 – 81.1 | 0.92 | 54% / 2% | 13,390 | 15.1 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Dragon Spear | 145.7 | 119.8 – 166.7 | 0.38 | 79% / 29% | 18,695 | 21.1 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Dragon Spear | 111.8 | 91.1 – 127.9 | 0.58 | 36% / 89% | 99,550 | 112.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Dragon Spear | 123.8 | 101.2 – 141.4 | 0.44 | 76% / 19% | 15,672 | 17.7 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Dragon Spear | 89.4 | 73.1 – 102.5 | 0.73 | 74% / 4% | 34,021 | 38.5 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Dragon Spear | 31.9 | 28.3 – 108.4 | 2.04 | 64% / 25% | 27,467 | 31.1 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Stab | Dragon Spear | 61.3 | 49.7 – 70.5 | 1.31 | 44% / 26% | 19,238 | 21.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Stab | Dragon Spear | 54.5 | 48.5 – 137.9 | 1.01 | 82% / 4% | 28,665 | 32.4 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Dragon Spear | 30.7 | 27.3 – 70.4 | 2.12 | 53% / 9% | 113,782 | 128.6 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Stab | Dragon Spear | 55.1 | 44.9 – 63.4 | 1.45 | 45% / 29% | 37,694 | 42.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Dragon Spear | 96.7 | 78.7 – 110.7 | 0.57 | 71% / 23% | 26,816 | 30.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Dragon Spear | 70.9 | 57.6 – 81.4 | 0.92 | 67% / 51% | 58,593 | 66.2 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Dragon Spear | 27.6 | 24.4 – 105.6 | 2.36 | 77% / 53% | 62,274 | 70.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Stab | Dragon Spear | 71.7 | 58.3 – 82.3 | 1.12 | 59% / 51% | 57,629 | 65.2 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Stab | Dragon Spear | 29.9 | 24.4 – 34.4 | 2.67 | 31% / 9% | 106,872 | 120.8 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Dragon Spear | 58.8 | 47.8 – 67.7 | 1.36 | 62% / 3% | 44,995 | 50.9 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Stab | Dragon Spear | 9.4 | 8.3 – 63.5 | 6.92 | 56% / 33% | 42,523 | 48.1 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Stab | Dragon Spear | 37.1 | 30.2 – 42.7 | 2.16 | 37% / 29% | 38,315 | 43.3 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Stab | Dragon Spear | 25.6 | 20.9 – 29.6 | 3.12 | 3% / 9% | 117,350 | 132.7 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Stab | Dragon Spear | 34.6 | 28.2 – 39.9 | 2.31 | 38% / 31% | 42,856 | 48.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Stab | Dragon Spear | 22.2 | 18.1 – 25.6 | 3.6 | 29% / 91% | 119,272 | 134.8 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Dragon Spear | 15.7 | 12.8 – 18.2 | 5.09 | 2% / 91% | 145,885 | 164.9 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Dragon Spear | 40.5 | 33 – 46.6 | 1.6 | 6% / 6% | 88,236 | 99.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Stab | Dragon Spear | 65.4 | 53.1 – 75.2 | 1.38 | 6% / 58% | 85,327 | 96.5 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Stab | Dragon Spear | 9.3 | 7.6 – 10.8 | 9.63 | 14% / 91% | 219,261 | 247.9 |  | 0.01 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Stab | Dragon Spear | 28.8 | 23.5 – 33.2 | 3.13 | 41% / 64% | 125,794 | 142.2 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Stab | Dragon Spear | 14.3 | 11.7 – 16.6 | 6.27 | 25% / 42% | 83,696 | 94.6 |  | 0.01 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Stab | Dragon Spear | 6 | 4.9 – 6.9 | 15 | 11% / 92% | 245,047 | 277 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Stab | Dragon Spear | 29.8 | 24.3 – 34.3 | 3.02 | 52% / 67% | 124,023 | 140.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Stab | Dragon Spear | 15.7 | 12.8 – 18.1 | 5.75 | 28% / 66% | 149,085 | 168.6 |  | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Stab | Dragon Spear | 7.8 | 6.4 – 9 | 11.52 | 17% / 92% | 206,491 | 233.4 |  | 3.79 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Stab | Dragon Spear | 10.6 | 8.6 – 12.2 | 8.51 | 23% / 45% | 94,384 | 106.7 |  | 0.29 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Stab | Dragon Spear | 23.3 | 19 – 26.9 | 3.86 | 49% / 68% | 132,988 | 150.3 |  | 0 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Slash | Dragon Scimitar | 521.8 | 379.9 – 684.6 | 0.03 | 93% / 1% | 7 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Dragon Scimitar | 534.2 | 386.1 – 708.8 | 0.03 | 93% / 1% | 4 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Dragon Scimitar | 522 | 380 – 688 | 0.03 | 92% / 35% | 450 | 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Dragon Scimitar | 487.7 | 362.1 – 629.9 | 0.03 | 92% / 2% | 25 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Dragon Scimitar | 511.2 | 374.4 – 669.1 | 0.03 | 93% / 2% | 10 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Dragon Scimitar | 483.5 | 359.9 – 621.4 | 0.03 | 92% / 2% | 31 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Dragon Scimitar | 446.9 | 336.2 – 568.1 | 0.03 | 89% / 63% | 2,182 | 2.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Dragon Scimitar | 466.7 | 349.9 – 599.6 | 0.05 | 89% / 3% | 110 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Dragon Scimitar | 455.9 | 341.9 – 581.7 | 0.03 | 91% / 3% | 61 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Dragon Scimitar | 466.1 | 349.5 – 598.7 | 0.05 | 9% / 5% | 118 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Dragon Scimitar | 419.8 | 319.5 – 525.7 | 0.04 | 88% / 3% | 135 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Dragon Scimitar | 414.7 | 315.9 – 522.9 | 0.06 | 82% / 78% | 5,437 | 6.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Dragon Scimitar | 314.4 | 247.4 – 376.8 | 0.05 | 8% / 81% | 10,041 | 11.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Dragon Scimitar | 408.3 | 311.3 – 510.6 | 0.06 | 86% / 9% | 775 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Dragon Scimitar | 344.2 | 265.5 – 419.4 | 0.13 | 86% / 8% | 1,272 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Dragon Scimitar | 368.2 | 284.9 – 454.8 | 0.1 | 8% / 7% | 1,008 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Dragon Scimitar | 288.6 | 231.3 – 341.4 | 0.16 | 83% / 11% | 2,528 | 2.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Dragon Scimitar | 222.3 | 182 – 257.7 | 0.2 | 66% / 86% | 21,282 | 24.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Dragon Scimitar | 257.5 | 206.9 – 302.4 | 0.1 | 66% / 86% | 25,091 | 28.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Dragon Scimitar | 361.6 | 279.6 – 445 | 0.1 | 83% / 13% | 1,967 | 2.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Dragon Scimitar | 251.2 | 202.4 – 295 | 0.18 | 81% / 15% | 4,698 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Dragon Scimitar | 254.8 | 205 – 297.4 | 0.18 | 82% / 15% | 3,498 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Dragon Scimitar | 239.6 | 194.1 – 279.9 | 0.15 | 6% / 88% | 28,762 | 32.5 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Dragon Scimitar | 176.3 | 145.7 – 201.4 | 0.26 | 63% / 11% | 5,591 | 6.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Dragon Scimitar | 221.6 | 181.5 – 256.9 | 0.16 | 74% / 11% | 3,671 | 4.2 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Dragon Scimitar | 160.9 | 132.4 – 184.2 | 0.28 | 62% / 11% | 5,787 | 6.5 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Dragon Scimitar | 101.4 | 82.4 – 116.2 | 0.44 | 43% / 9% | 76,105 | 86 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Dragon Scimitar | 127.8 | 104.7 – 145.9 | 0.51 | 73% / 23% | 11,087 | 12.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Dragon Scimitar | 174.9 | 144.5 – 199.8 | 0.2 | 64% / 12% | 5,623 | 6.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Dragon Scimitar | 85.9 | 70.2 – 98.4 | 0.52 | 37% / 9% | 44,355 | 50.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Dragon Scimitar | 154.2 | 126.6 – 176.7 | 0.29 | 74% / 26% | 14,079 | 15.9 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Dragon Scimitar | 135.3 | 111 – 154.7 | 0.41 | 59% / 13% | 6,752 | 7.6 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Dragon Scimitar | 91.5 | 74.7 – 104.8 | 0.71 | 68% / 16% | 9,700 | 11 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Dragon Scimitar | 150.5 | 123.5 – 172.2 | 0.36 | 76% / 23% | 13,348 | 15.1 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Dragon Scimitar | 106 | 86.4 – 121.4 | 0.61 | 30% / 91% | 98,136 | 111 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Dragon Scimitar | 99.4 | 80.8 – 113.8 | 0.55 | 53% / 15% | 11,914 | 13.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Dragon Scimitar | 83.7 | 68.3 – 95.9 | 0.78 | 65% / 31% | 24,816 | 28.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Dragon Scimitar | 29.3 | 26 – 121.7 | 2.22 | 68% / 19% | 20,436 | 23.1 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Dragon Scimitar | 86.9 | 71 – 99.5 | 0.92 | 61% / 2% | 13,945 | 15.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Slash | Dragon Scimitar | 48 | 42.7 – 137.7 | 1.15 | 76% / 32% | 21,009 | 23.8 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Dragon Scimitar | 20.8 | 18.5 – 54 | 3.12 | 38% / 92% | 112,304 | 127 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Slash | Dragon Scimitar | 41.9 | 34.2 – 48.3 | 1.91 | 32% / 23% | 28,452 | 32.2 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Dragon Scimitar | 62.2 | 50.5 – 71.5 | 0.88 | 41% / 18% | 20,697 | 23.4 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Dragon Scimitar | 63.2 | 51.3 – 72.6 | 1.03 | 56% / 4% | 43,454 | 49.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Dragon Scimitar | 21.1 | 18.8 – 103.9 | 3.07 | 7% / 42% | 46,458 | 52.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Dragon Scimitar | 81.5 | 66.5 – 93.5 | 0.98 | 63% / 4% | 41,904 | 47.4 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Slash | Dragon Scimitar | 22.4 | 18.3 – 25.9 | 3.57 | 22% / 92% | 105,343 | 119.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Slash | Dragon Scimitar | 30.2 | 24.6 – 34.8 | 2.65 | 29% / 24% | 34,573 | 39.1 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Slash | Dragon Scimitar | 7.9 | 7 – 81.1 | 8.26 | 67% / 26% | 31,949 | 36.1 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Slash | Dragon Scimitar | 47.1 | 38.5 – 54.3 | 1.7 | 44% / 23% | 28,313 | 32 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Slash | Dragon Scimitar | 19.3 | 15.8 – 22.3 | 4.14 | 21% / 92% | 115,487 | 130.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Dragon Scimitar | 53 | 43.3 – 61.1 | 1.51 | 56% / 24% | 31,543 | 35.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Slash | Dragon Scimitar | 16.8 | 13.7 – 19.4 | 4.77 | 2% / 92% | 117,245 | 132.6 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Slash | Dragon Scimitar | 14.3 | 11.7 – 16.5 | 5.6 | 17% / 93% | 142,437 | 161 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Slash | Dragon Scimitar | 32.8 | 26.7 – 37.8 | 1.98 | 45% / 51% | 70,397 | 79.6 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Slash | Dragon Scimitar | 65.8 | 53.4 – 75.6 | 1.37 | 55% / 48% | 65,737 | 74.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Slash | Dragon Scimitar | 6.9 | 5.6 – 7.9 | 13.1 | 1% / 93% | 214,294 | 242.3 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Slash | Dragon Scimitar | 21.6 | 17.6 – 25 | 4.17 | 29% / 56% | 103,801 | 117.3 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Slash | Dragon Scimitar | 23.3 | 19.1 – 27 | 3.85 | 38% / 33% | 62,507 | 70.7 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Slash | Dragon Scimitar | 5.4 | 4.4 – 6.2 | 16.75 | 1% / 93% | 238,996 | 270.2 |  | 1.04 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Slash | Dragon Scimitar | 22.7 | 18.5 – 26.2 | 3.97 | 37% / 59% | 104,170 | 117.8 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Slash | Dragon Scimitar | 19.9 | 16.2 – 23 | 4.52 | 34% / 58% | 122,757 | 138.8 |  | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Slash | Dragon Scimitar | 5.8 | 4.7 – 6.7 | 15.43 | 12% / 93% | 201,663 | 228 |  | 1.7 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Slash | Dragon Scimitar | 17.6 | 14.3 – 20.3 | 5.13 | 35% / 36% | 70,738 | 80 |  | 0 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Slash | Dragon Scimitar | 17.5 | 14.3 – 20.3 | 5.13 | 35% / 61% | 112,881 | 127.6 |  | 0 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Crush | Dragon Mallet | 459.1 | 344.1 – 581.6 | 0.03 | 93% / 1% | 10 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Dragon Mallet | 455.3 | 341.2 – 576.6 | 0.03 | 93% / 2% | 6 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Dragon Mallet | 455.1 | 341.1 – 576.9 | 0.03 | 93% / 2% | 295 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Dragon Mallet | 427.8 | 324.4 – 533.3 | 0.04 | 93% / 2% | 36 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Dragon Mallet | 433.8 | 327.4 – 543 | 0.04 | 93% / 2% | 15 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Dragon Mallet | 419.5 | 319.2 – 521.3 | 0.04 | 92% / 3% | 44 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Dragon Mallet | 396.3 | 302.4 – 486.2 | 0.04 | 91% / 41% | 1,536 | 1.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Dragon Mallet | 415.6 | 316.5 – 515.7 | 0.06 | 91% / 4% | 153 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Dragon Mallet | 383.9 | 293.1 – 469.6 | 0.04 | 9% / 3% | 88 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Dragon Mallet | 401.1 | 306.1 – 495.4 | 0.06 | 91% / 6% | 169 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Dragon Mallet | 373.5 | 288.3 – 457.3 | 0.04 | 89% / 4% | 186 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Dragon Mallet | 377.3 | 290.8 – 463.6 | 0.07 | 88% / 65% | 4,859 | 5.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Dragon Mallet | 289.1 | 231.7 – 342.7 | 0.05 | 82% / 71% | 9,736 | 11 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Dragon Mallet | 360.8 | 278.9 – 440.8 | 0.07 | 88% / 11% | 1,252 | 1.4 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Dragon Mallet | 326.6 | 254.8 – 394 | 0.14 | 86% / 11% | 1,951 | 2.2 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Dragon Mallet | 351.1 | 271.1 – 427.7 | 0.1 | 86% / 8% | 1,439 | 1.6 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Dragon Mallet | 261.8 | 210.4 – 307.1 | 0.17 | 81% / 14% | 3,823 | 4.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Dragon Mallet | 232.7 | 189.4 – 270.7 | 0.19 | 81% / 8% | 20,618 | 23.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Dragon Mallet | 274.5 | 218.4 – 323.3 | 0.09 | 81% / 8% | 24,067 | 27.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Dragon Mallet | 324.8 | 253.7 – 391.3 | 0.11 | 81% / 16% | 2,994 | 3.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Dragon Mallet | 231.9 | 188.9 – 269.3 | 0.19 | 84% / 19% | 6,906 | 7.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Dragon Mallet | 219.7 | 180.2 – 254.7 | 0.2 | 82% / 19% | 5,234 | 5.9 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Dragon Mallet | 260.8 | 209.4 – 306 | 0.13 | 78% / 83% | 27,931 | 31.6 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Dragon Mallet | 192.1 | 158 – 220.8 | 0.23 | 79% / 14% | 7,496 | 8.5 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Dragon Mallet | 219.1 | 179.6 – 253.9 | 0.16 | 82% / 14% | 5,027 | 5.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Dragon Mallet | 152.8 | 125.4 – 174.9 | 0.29 | 65% / 14% | 7,971 | 9 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Dragon Mallet | 100.3 | 81.5 – 114.9 | 0.45 | 49% / 87% | 77,264 | 87.3 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Dragon Mallet | 121.2 | 98.9 – 138.4 | 0.54 | 77% / 29% | 15,612 | 17.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Dragon Mallet | 166.4 | 137.2 – 190.2 | 0.21 | 68% / 15% | 7,746 | 8.8 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Dragon Mallet | 129 | 105.7 – 147.2 | 0.35 | 67% / 87% | 42,852 | 48.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Dragon Mallet | 136.4 | 111.9 – 156 | 0.33 | 71% / 33% | 20,007 | 22.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Dragon Mallet | 130.5 | 106.8 – 148.8 | 0.42 | 63% / 17% | 9,221 | 10.4 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Dragon Mallet | 70.8 | 57.5 – 81.3 | 0.92 | 56% / 2% | 13,387 | 15.1 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Dragon Mallet | 135.6 | 111.2 – 155 | 0.41 | 77% / 29% | 18,922 | 21.4 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Dragon Mallet | 102.2 | 83.1 – 117.1 | 0.64 | 34% / 89% | 100,646 | 113.8 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Dragon Mallet | 96.2 | 78.3 – 110.1 | 0.57 | 57% / 19% | 16,177 | 18.3 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Dragon Mallet | 83 | 67.8 – 95.2 | 0.78 | 71% / 4% | 34,264 | 38.7 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Dragon Mallet | 44.8 | 39.8 – 125.1 | 1.45 | 78% / 25% | 27,093 | 30.6 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Crush | Dragon Mallet | 62.7 | 50.8 – 72.1 | 1.28 | 47% / 26% | 19,208 | 21.7 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Dragon Mallet | 59.1 | 52.5 – 133.7 | 0.93 | 8% / 4% | 28,522 | 32.2 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Dragon Mallet | 40.2 | 35.7 – 83.2 | 1.62 | 67% / 9% | 112,650 | 127.4 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Crush | Dragon Mallet | 70.4 | 57.2 – 80.8 | 1.14 | 6% / 29% | 37,073 | 41.9 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Dragon Mallet | 62.6 | 50.8 – 72 | 0.88 | 47% / 23% | 27,851 | 31.5 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Dragon Mallet | 65.5 | 53.2 – 75.3 | 0.99 | 63% / 51% | 58,936 | 66.6 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Dragon Mallet | 32.4 | 28.7 – 101.5 | 2.01 | 75% / 53% | 61,961 | 70 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Crush | Dragon Mallet | 66.3 | 53.9 – 76.2 | 1.21 | 57% / 51% | 57,968 | 65.5 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Dragon Mallet | 44 | 35.9 – 50.6 | 1.82 | 48% / 9% | 105,294 | 119 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Crush | Dragon Mallet | 30.7 | 25 – 35.3 | 2.61 | 32% / 3% | 46,367 | 52.4 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Crush | Dragon Mallet | 13.2 | 11.7 – 64.8 | 4.91 | 58% / 33% | 42,355 | 47.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Dragon Mallet | 61.5 | 49.9 – 70.7 | 1.3 | 65% / 29% | 37,324 | 42.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Dragon Mallet | 38.5 | 31.4 – 44.3 | 2.08 | 46% / 9% | 115,766 | 130.9 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Crush | Dragon Mallet | 35.6 | 29 – 41 | 2.25 | 41% / 31% | 42,813 | 48.4 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Dragon Mallet | 33.5 | 27.3 – 38.5 | 2.39 | 45% / 91% | 117,868 | 133.3 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Crush | Dragon Mallet | 14.6 | 12 – 16.9 | 5.46 | 19% / 91% | 146,045 | 165.1 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Crush | Dragon Mallet | 36.2 | 29.5 – 41.7 | 1.79 | 55% / 6% | 88,639 | 100.2 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Crush | Dragon Mallet | 58.3 | 47.4 – 67.2 | 1.54 | 55% / 58% | 85,989 | 97.2 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Crush | Dragon Mallet | 14.8 | 12.1 – 17.2 | 6.06 | 23% / 91% | 218,018 | 246.5 |  | 0.01 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Crush | Dragon Mallet | 24.4 | 19.9 – 28.1 | 3.7 | 35% / 64% | 126,380 | 142.9 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Crush | Dragon Mallet | 14.6 | 11.9 – 16.9 | 6.17 | 26% / 42% | 83,676 | 94.6 |  | 0.01 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Crush | Dragon Mallet | 5.5 | 4.5 – 6.4 | 16.34 | 11% / 92% | 245,171 | 277.2 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Crush | Dragon Mallet | 25.8 | 21 – 29.7 | 3.5 | 46% / 67% | 124,552 | 140.8 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Crush | Dragon Mallet | 14.8 | 12.1 – 17.1 | 6.08 | 27% / 66% | 149,218 | 168.7 |  | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Crush | Dragon Mallet | 12.2 | 9.9 – 14.1 | 7.41 | 27% / 92% | 205,571 | 232.4 |  | 3.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Crush | Dragon Mallet | 10.9 | 8.9 – 12.6 | 8.25 | 24% / 45% | 94,352 | 106.7 |  | 0.29 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Crush | Dragon Mallet | 19.8 | 16.2 – 22.9 | 4.54 | 43% / 68% | 133,468 | 150.9 |  | 0 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Block | Dragon 2H Sword | 479.2 | 357.6 – 612.9 | 0.03 | 94% / 1% | 9 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Dragon 2H Sword | 484.2 | 360.2 – 622.3 | 0.03 | 93% / 2% | 6 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Dragon 2H Sword | 469 | 351.7 – 598.5 | 0.03 | 93% / 19% | 278 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Dragon 2H Sword | 451.1 | 338.4 – 570.8 | 0.03 | 93% / 2% | 33 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Dragon 2H Sword | 453.1 | 339.5 – 573.8 | 0.03 | 93% / 2% | 14 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Dragon 2H Sword | 429.7 | 326.4 – 538.3 | 0.04 | 91% / 2% | 42 | 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Dragon 2H Sword | 412.8 | 314.5 – 513 | 0.04 | 9% / 39% | 1,444 | 1.6 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Dragon 2H Sword | 430.7 | 327.1 – 540.1 | 0.06 | 9% / 4% | 144 | 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Dragon 2H Sword | 402.8 | 307.4 – 498.1 | 0.04 | 89% / 3% | 82 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Dragon 2H Sword | 429.4 | 326.2 – 537.7 | 0.06 | 91% / 6% | 156 | 0.2 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Dragon 2H Sword | 393.7 | 300.5 – 485 | 0.04 | 89% / 4% | 174 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Dragon 2H Sword | 382.4 | 294.4 – 472.4 | 0.07 | 85% / 64% | 4,745 | 5.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Dragon 2H Sword | 297.7 | 237 – 353.8 | 0.05 | 82% / 7% | 9,510 | 10.8 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Dragon 2H Sword | 367.1 | 284 – 449.9 | 0.07 | 87% / 11% | 1,199 | 1.4 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Dragon 2H Sword | 326.6 | 254.7 – 393.9 | 0.14 | 86% / 1% | 1,887 | 2.1 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Dragon 2H Sword | 364.5 | 281.9 – 446.2 | 0.1 | 88% / 8% | 1,362 | 1.5 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Dragon 2H Sword | 271.8 | 216.3 – 319.7 | 0.17 | 84% / 14% | 3,647 | 4.1 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Dragon 2H Sword | 217.8 | 178.6 – 252.4 | 0.21 | 72% / 8% | 20,900 | 23.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Dragon 2H Sword | 255.9 | 205.8 – 300.6 | 0.1 | 72% / 8% | 24,547 | 27.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Dragon 2H Sword | 342.7 | 264.3 – 417.2 | 0.1 | 83% / 15% | 2,818 | 3.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Dragon 2H Sword | 233.2 | 189.8 – 271.3 | 0.19 | 82% / 18% | 6,669 | 7.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Dragon 2H Sword | 235.6 | 191.3 – 274.1 | 0.19 | 83% / 18% | 4,958 | 5.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Dragon 2H Sword | 244.8 | 198.1 – 287.2 | 0.14 | 68% / 83% | 28,417 | 32.1 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Dragon 2H Sword | 200.8 | 164.8 – 231.7 | 0.22 | 82% / 13% | 7,172 | 8.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Dragon 2H Sword | 208.6 | 171.1 – 241.4 | 0.17 | 75% / 13% | 4,930 | 5.6 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Dragon 2H Sword | 162.2 | 133.5 – 185.6 | 0.28 | 69% / 14% | 7,624 | 8.6 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Dragon 2H Sword | 100.8 | 81.9 – 115.5 | 0.45 | 47% / 86% | 76,980 | 87 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Dragon 2H Sword | 119.9 | 97.8 – 137 | 0.54 | 75% / 28% | 15,126 | 17.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Dragon 2H Sword | 176.2 | 145.7 – 201.3 | 0.2 | 71% / 14% | 7,403 | 8.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Dragon 2H Sword | 98.7 | 80.2 – 113 | 0.46 | 49% / 87% | 44,244 | 50 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Dragon 2H Sword | 143.2 | 117.6 – 163.8 | 0.31 | 75% / 32% | 19,200 | 21.7 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Dragon 2H Sword | 137.1 | 112.5 – 156.9 | 0.4 | 66% / 16% | 8,851 | 10 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Dragon 2H Sword | 60.7 | 49.2 – 69.8 | 1.07 | 47% / 2% | 13,094 | 14.8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Dragon 2H Sword | 141.4 | 116.1 – 161.8 | 0.39 | 78% / 28% | 18,179 | 20.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Dragon 2H Sword | 103.7 | 84.5 – 118.8 | 0.63 | 33% / 89% | 100,250 | 113.3 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Dragon 2H Sword | 101.3 | 82.3 – 116.1 | 0.54 | 61% / 18% | 15,560 | 17.6 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Dragon 2H Sword | 80.9 | 66 – 92.9 | 0.8 | 68% / 38% | 33,226 | 37.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Dragon 2H Sword | 37.2 | 33.1 – 113.9 | 1.75 | 69% / 24% | 26,422 | 29.9 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Block | Dragon 2H Sword | 51.8 | 42.3 – 59.7 | 1.54 | 37% / 25% | 18,801 | 21.3 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Block | Dragon 2H Sword | 57.2 | 50.8 – 131.5 | 0.96 | 79% / 39% | 27,650 | 31.3 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Dragon 2H Sword | 29.3 | 25.9 – 65.2 | 2.22 | 5% / 9% | 113,756 | 128.6 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Dragon 2H Sword | 78.7 | 64.2 – 90.4 | 1.02 | 67% / 28% | 35,535 | 40.2 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Dragon 2H Sword | 70.2 | 57.1 – 80.7 | 0.78 | 52% / 23% | 26,719 | 30.2 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Dragon 2H Sword | 62 | 50.3 – 71.3 | 1.05 | 59% / 5% | 57,455 | 65 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Dragon 2H Sword | 28.4 | 25.2 – 99.3 | 2.29 | 73% / 51% | 60,542 | 68.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Block | Dragon 2H Sword | 78.1 | 63.7 – 89.7 | 1.02 | 65% / 5% | 55,574 | 62.8 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Block | Dragon 2H Sword | 26.8 | 21.9 – 30.9 | 2.98 | 28% / 9% | 107,042 | 121 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Block | Dragon 2H Sword | 35 | 28.5 – 40.3 | 2.28 | 36% / 29% | 44,649 | 50.5 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Block | Dragon 2H Sword | 9.7 | 8.6 – 55.8 | 6.7 | 49% / 32% | 41,123 | 46.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Block | Dragon 2H Sword | 44.7 | 36.5 – 51.5 | 1.79 | 45% / 28% | 36,768 | 41.6 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Block | Dragon 2H Sword | 23.6 | 19.3 – 27.3 | 3.39 | 27% / 9% | 117,411 | 132.7 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Block | Dragon 2H Sword | 29.3 | 23.9 – 33.7 | 2.73 | 32% / 3% | 41,695 | 47.1 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Block | Dragon 2H Sword | 20.2 | 16.5 – 23.3 | 3.96 | 26% / 9% | 119,335 | 134.9 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Block | Dragon 2H Sword | 14.2 | 11.6 – 16.5 | 5.62 | 19% / 91% | 145,916 | 165 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Block | Dragon 2H Sword | 33.5 | 27.3 – 38.6 | 1.94 | 49% / 59% | 87,188 | 98.6 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Block | Dragon 2H Sword | 62.3 | 50.5 – 71.6 | 1.45 | 57% / 56% | 83,776 | 94.7 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Block | Dragon 2H Sword | 8.5 | 6.9 – 9.8 | 10.62 | 13% / 91% | 219,193 | 247.8 |  | 0.01 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Block | Dragon 2H Sword | 21.3 | 17.4 – 24.6 | 4.22 | 31% / 63% | 124,769 | 141.1 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Block | Dragon 2H Sword | 11.7 | 9.5 – 13.5 | 7.72 | 2% / 41% | 81,193 | 91.8 |  | 0.01 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Block | Dragon 2H Sword | 5.4 | 4.4 – 6.2 | 16.65 | 1% / 92% | 244,935 | 276.9 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Block | Dragon 2H Sword | 23 | 18.7 – 26.5 | 3.92 | 4% / 66% | 123,147 | 139.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Block | Dragon 2H Sword | 18.9 | 15.5 – 21.9 | 4.75 | 34% / 65% | 146,363 | 165.5 |  | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Block | Dragon 2H Sword | 7.1 | 5.8 – 8.2 | 12.71 | 16% / 92% | 206,436 | 233.4 |  | 3.79 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Block | Dragon 2H Sword | 8.7 | 7.1 – 10.1 | 10.33 | 19% / 44% | 91,483 | 103.4 |  | 0.28 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Block | Dragon 2H Sword | 17.6 | 14.4 – 20.4 | 5.1 | 37% / 67% | 132,034 | 149.3 |  | 0 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Accurate | Raptor Bow | 489.3 | 362.9 – 630.5 | 0.03 | 93% / 2% | 23 | 0 | 602 Dragon Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Raptor Bow | 489.6 | 363.1 – 632.1 | 0.03 | 92% / 2% | 19 | 0 | 601 Dragon Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Raptor Bow | 490.3 | 363.5 – 632.7 | 0.03 | 93% / 2% | 9 | 0 | 600 Dragon Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Raptor Bow | 452.9 | 339.4 – 574.1 | 0.03 | 92% / 3% | 77 | 0.1 | 646 Dragon Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Raptor Bow | 457.7 | 343.1 – 582 | 0.03 | 92% / 3% | 40 | 0.1 | 640 Dragon Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Raptor Bow | 436.8 | 330.7 – 548.9 | 0.03 | 92% / 4% | 96 | 0.1 | 666 Dragon Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Raptor Bow | 438.5 | 331.6 – 551.6 | 0.03 | 91% / 4% | 52 | 0.1 | 664 Dragon Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Raptor Bow | 417.9 | 318.1 – 524.8 | 0.06 | 87% / 6% | 296 | 0.3 | 689 Dragon Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Raptor Bow | 400.3 | 305.4 – 494.1 | 0.04 | 9% / 6% | 192 | 0.2 | 710 Dragon Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Raptor Bow | 423.6 | 322.1 – 533.4 | 0.06 | 87% / 8% | 369 | 0.4 | 682 Dragon Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Raptor Bow | 373.6 | 288.8 – 459.7 | 0.04 | 85% / 7% | 394 | 0.5 | 743 Dragon Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Raptor Bow | 415.4 | 316.3 – 520.8 | 0.06 | 87% / 7% | 207 | 0.2 | 692 Dragon Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Raptor Bow | 330.1 | 256.9 – 399 | 0.04 | 86% / 9% | 590 | 0.7 | 796 Dragon Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Raptor Bow | 347.7 | 268.4 – 424.5 | 0.07 | 8% / 16% | 2,601 | 2.9 | 775 Dragon Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Raptor Bow | 271.8 | 216.3 – 321.1 | 0.17 | 75% / 14% | 4,020 | 4.5 | 868 Dragon Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Raptor Bow | 334.8 | 259.7 – 405.8 | 0.1 | 81% / 13% | 2,879 | 3.2 | 790 Dragon Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Raptor Bow | 203.3 | 166.5 – 234.7 | 0.22 | 65% / 19% | 7,195 | 8.1 | 951 Dragon Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Raptor Bow | 260.1 | 208.8 – 305.2 | 0.17 | 8% / 13% | 2,109 | 2.4 | 882 Dragon Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Raptor Bow | 301.8 | 239.6 – 359.6 | 0.08 | 8% / 13% | 2,456 | 2.8 | 831 Dragon Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Raptor Bow | 274.3 | 218.2 – 324.4 | 0.13 | 65% / 21% | 5,398 | 6.1 | 864 Dragon Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Raptor Bow | 191.6 | 157.5 – 220.2 | 0.23 | 7% / 27% | 13,128 | 14.8 | 966 Dragon Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Raptor Bow | 180 | 148.7 – 205.8 | 0.25 | 67% / 26% | 9,218 | 10.4 | 980 Dragon Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Raptor Bow | 293.5 | 234.4 – 348.3 | 0.12 | 77% / 17% | 3,764 | 4.3 | 841 Dragon Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Raptor Bow | 152.5 | 125.1 – 174.5 | 0.29 | 67% / 21% | 14,467 | 16.4 | 1,014 Dragon Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Raptor Bow | 156.2 | 128.4 – 179.1 | 0.22 | 6% / 19% | 8,829 | 10 | 1,009 Dragon Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Raptor Bow | 108.7 | 88.6 – 124.4 | 0.41 | 49% / 22% | 14,913 | 16.9 | 1,067 Dragon Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Raptor Bow | 153.7 | 126.2 – 176 | 0.29 | 68% / 25% | 15,604 | 17.6 | 1,012 Dragon Arrows | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Raptor Bow | 78.5 | 64 – 90.1 | 0.83 | 54% / 43% | 27,796 | 31.4 | 1,104 Dragon Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Raptor Bow | 119.2 | 97.3 – 136.3 | 0.29 | 53% / 23% | 14,389 | 16.3 | 1,054 Dragon Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Raptor Bow | 144.6 | 118.8 – 165.4 | 0.31 | 67% / 25% | 9,109 | 10.3 | 1,023 Dragon Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Raptor Bow | 76.5 | 62.3 – 87.8 | 0.59 | 43% / 45% | 33,069 | 37.4 | 1,106 Dragon Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Raptor Bow | 85.6 | 70 – 98.1 | 0.64 | 46% / 25% | 16,852 | 19.1 | 1,095 Dragon Arrows | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Raptor Bow | 67.8 | 55.1 – 77.9 | 0.96 | 62% / 33% | 24,243 | 27.4 | 1,117 Dragon Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Raptor Bow | 89.3 | 73 – 102.3 | 0.62 | 54% / 4% | 31,330 | 35.4 | 1,091 Dragon Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Raptor Bow | 186.8 | 153.7 – 214.1 | 0.35 | 58% / 34% | 27,821 | 31.4 | 972 Dragon Arrows | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Raptor Bow | 58.5 | 47.5 – 67.3 | 0.94 | 39% / 29% | 28,966 | 32.8 | 1,128 Dragon Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Raptor Bow | 43.1 | 35.1 – 49.6 | 1.51 | 4% / 56% | 57,108 | 64.6 | 1,147 Dragon Arrows | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Raptor Bow | 12.6 | 11.1 – 73.5 | 5.18 | 51% / 34% | 43,600 | 49.3 | 1,185 Dragon Arrows | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Raptor Bow | 62.2 | 50.5 – 71.5 | 1.28 | 54% / 41% | 34,095 | 38.5 | 1,124 Dragon Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Accurate | Raptor Bow | 27.2 | 24.1 – 92.3 | 2.02 | 63% / 56% | 46,310 | 52.4 | 1,167 Dragon Arrows | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Raptor Bow | 43.2 | 38.4 – 90.7 | 1.5 | 65% / 41% | 41,327 | 46.7 | 1,147 Dragon Arrows | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Raptor Bow | 39 | 31.7 – 44.8 | 2.05 | 37% / 45% | 66,359 | 75 | 1,152 Dragon Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Raptor Bow | 35.8 | 29.1 – 41.1 | 1.54 | 3% / 36% | 48,495 | 54.8 | 1,156 Dragon Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Raptor Bow | 27.8 | 22.7 – 32.1 | 2.34 | 3% / 65% | 86,351 | 97.6 | 1,166 Dragon Arrows | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Raptor Bow | 8.8 | 7.8 – 61.3 | 7.39 | 51% / 66% | 87,900 | 99.4 | 1,189 Dragon Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Accurate | Raptor Bow | 28.5 | 23.2 – 32.8 | 2.81 | 27% / 62% | 81,519 | 92.2 | 1,165 Dragon Arrows | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Accurate | Raptor Bow | 49.6 | 40.5 – 57.2 | 1.61 | 48% / 44% | 42,173 | 47.7 | 1,139 Dragon Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Accurate | Raptor Bow | 17.1 | 14 – 19.8 | 4.67 | 21% / 46% | 78,958 | 89.3 | 1,179 Dragon Arrows | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Raptor Bow | 2.6 | 2.3 – 58.6 | 24.58 | 62% / 53% | 73,807 | 83.4 | 1,197 Dragon Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Accurate | Raptor Bow | 21.9 | 17.9 – 25.3 | 3.66 | 26% / 41% | 59,502 | 67.3 | 1,173 Dragon Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Accurate | Raptor Bow | 42.6 | 34.7 – 49.1 | 1.88 | 46% / 46% | 48,583 | 54.9 | 1,148 Dragon Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Raptor Bow | 35.8 | 29.2 – 41.2 | 2.23 | 48% / 49% | 74,557 | 84.3 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Accurate | Raptor Bow | 37.3 | 30.4 – 43 | 2.14 | 45% / 47% | 51,084 | 57.8 | 1,154 Dragon Arrows | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Accurate | Raptor Bow | 30.3 | 24.7 – 34.8 | 2.64 | 36% / 56% | 74,023 | 83.7 | 1,163 Dragon Arrows | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Accurate | Raptor Bow | 13.5 | 11 – 15.6 | 4.82 | 24% / 71% | 116,965 | 132.2 | 1,184 Dragon Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Accurate | Raptor Bow | 44.6 | 36.4 – 51.5 | 2.02 | 48% / 68% | 111,925 | 126.5 | 1,145 Dragon Arrows | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Accurate | Raptor Bow | 33.1 | 26.9 – 38.1 | 2.72 | 47% / 57% | 112,994 | 127.8 | 1,160 Dragon Arrows | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Accurate | Raptor Bow | 18.2 | 14.9 – 21 | 4.95 | 31% / 74% | 158,541 | 179.2 | 1,178 Dragon Arrows | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Accurate | Raptor Bow | 14.9 | 12.2 – 17.2 | 6.05 | 32% / 61% | 131,767 | 149 | 1,182 Dragon Arrows | 1.1 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Accurate | Raptor Bow | 23.9 | 19.5 – 27.6 | 3.77 | 43% / 62% | 140,071 | 158.4 | 1,171 Dragon Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Accurate | Raptor Bow | 9.2 | 7.5 – 10.6 | 9.81 | 19% / 75% | 155,137 | 175.4 | 1,189 Dragon Arrows | 0.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Accurate | Raptor Bow | 11.8 | 9.6 – 13.7 | 7.62 | 26% / 73% | 180,385 | 203.9 | 1,186 Dragon Arrows | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Accurate | Raptor Bow | 14.1 | 11.5 – 16.3 | 6.4 | 28% / 63% | 120,722 | 136.5 | 1,183 Dragon Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Accurate | Raptor Bow | 11.2 | 9.1 – 12.9 | 8.04 | 3% / 64% | 142,930 | 161.6 | 1,186 Dragon Arrows | 2.71 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Accurate | Raptor Bow | 6.9 | 5.6 – 8 | 12.97 | 18% / 77% | 163,557 | 184.9 | 1,192 Dragon Arrows | 0.89 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 454.2 | 340.4 – 575.6 | 0.03 | 93% / 2% | 24 | 0 | 537 Diamond Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 454.8 | 340.8 – 576.4 | 0.03 | 93% / 2% | 20 | 0 | 536 Diamond Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 452.6 | 339.1 – 573 | 0.03 | 93% / 2% | 9 | 0 | 539 Diamond Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 419.5 | 319.2 – 521.3 | 0.04 | 92% / 3% | 82 | 0.1 | 572 Diamond Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 428.6 | 325.7 – 536.6 | 0.04 | 92% / 3% | 43 | 0.1 | 563 Diamond Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 405.3 | 309.1 – 498.4 | 0.04 | 92% / 4% | 102 | 0.1 | 587 Diamond Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 415.1 | 316.1 – 514.1 | 0.04 | 92% / 4% | 54 | 0.1 | 577 Diamond Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Dragon 2H Crossbow | 404.3 | 308.4 – 500.5 | 0.06 | 9% / 6% | 303 | 0.3 | 588 Diamond Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 376.5 | 288.5 – 460.1 | 0.04 | 9% / 6% | 200 | 0.2 | 616 Diamond Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Dragon 2H Crossbow | 393.9 | 301.1 – 489.3 | 0.06 | 87% / 8% | 388 | 0.4 | 598 Diamond Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 369 | 284.9 – 450 | 0.04 | 89% / 7% | 397 | 0.5 | 624 Diamond Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Dragon 2H Crossbow | 399.9 | 305.1 – 493.5 | 0.06 | 9% / 7% | 212 | 0.2 | 592 Diamond Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Dragon 2H Crossbow | 323.2 | 252.7 – 389.1 | 0.05 | 87% / 9% | 596 | 0.7 | 670 Diamond Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Dragon 2H Crossbow | 336.5 | 260.6 – 408.1 | 0.07 | 83% / 16% | 2,647 | 3 | 657 Diamond Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Dragon 2H Crossbow | 266.7 | 213.3 – 313.9 | 0.17 | 75% / 14% | 4,048 | 4.6 | 728 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Dragon 2H Crossbow | 313.2 | 246.7 – 375.2 | 0.11 | 8% / 13% | 2,975 | 3.4 | 681 Diamond Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Dragon 2H Crossbow | 232.9 | 189.6 – 271 | 0.19 | 77% / 19% | 6,921 | 7.8 | 763 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Dragon 2H Crossbow | 271.6 | 216.1 – 319.4 | 0.17 | 86% / 13% | 2,075 | 2.4 | 723 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Dragon 2H Crossbow | 311.1 | 245.3 – 372.2 | 0.08 | 86% / 13% | 2,423 | 2.7 | 683 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Dragon 2H Crossbow | 296.5 | 236.3 – 352.5 | 0.12 | 77% / 21% | 5,229 | 5.9 | 698 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Dragon 2H Crossbow | 200.4 | 164.5 – 231.2 | 0.22 | 74% / 27% | 12,982 | 14.7 | 796 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Dragon 2H Crossbow | 177.2 | 146.5 – 202.4 | 0.25 | 67% / 26% | 9,250 | 10.5 | 819 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Dragon 2H Crossbow | 308.1 | 243.5 – 368 | 0.11 | 84% / 17% | 3,685 | 4.2 | 686 Diamond Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Dragon 2H Crossbow | 144.6 | 118.8 – 165.4 | 0.31 | 63% / 21% | 14,604 | 16.5 | 853 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Dragon 2H Crossbow | 195.8 | 161.2 – 225.3 | 0.18 | 78% / 19% | 8,406 | 9.5 | 800 Diamond Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Dragon 2H Crossbow | 148.7 | 122 – 170.1 | 0.3 | 71% / 22% | 14,229 | 16.1 | 848 Diamond Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Dragon 2H Crossbow | 158.9 | 130.7 – 182 | 0.28 | 7% / 25% | 15,506 | 17.5 | 838 Diamond Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Dragon 2H Crossbow | 89.7 | 73.3 – 102.8 | 0.72 | 6% / 43% | 27,451 | 31 | 909 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Dragon 2H Crossbow | 163 | 134.2 – 186.4 | 0.21 | 73% / 23% | 13,659 | 15.4 | 834 Diamond Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Dragon 2H Crossbow | 164.4 | 135.4 – 188 | 0.27 | 78% / 25% | 8,893 | 10.1 | 832 Diamond Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Dragon 2H Crossbow | 113.3 | 92.4 – 129.7 | 0.4 | 63% / 45% | 31,721 | 35.9 | 884 Diamond Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Dragon 2H Crossbow | 126.8 | 103.8 – 144.7 | 0.43 | 69% / 25% | 16,077 | 18.2 | 871 Diamond Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Dragon 2H Crossbow | 58.3 | 47.4 – 67.2 | 1.11 | 52% / 33% | 24,494 | 27.7 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Dragon 2H Crossbow | 91.3 | 74.5 – 104.5 | 0.6 | 53% / 4% | 31,260 | 35.3 | 907 Diamond Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Dragon 2H Crossbow | 193.1 | 158.8 – 221.9 | 0.34 | 6% / 34% | 27,601 | 31.2 | 803 Diamond Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Dragon 2H Crossbow | 93.8 | 76.5 – 107.3 | 0.59 | 65% / 29% | 27,857 | 31.5 | 904 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Dragon 2H Crossbow | 51.2 | 41.8 – 59 | 1.27 | 47% / 56% | 56,613 | 64 | 948 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Dragon 2H Crossbow | 31.4 | 27.8 – 106.7 | 2.07 | 73% / 34% | 42,752 | 48.3 | 968 Diamond Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 49.9 | 40.7 – 57.5 | 1.6 | 41% / 41% | 34,555 | 39.1 | 949 Diamond Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Powerful | Dragon 2H Crossbow | 40.9 | 36.3 – 103.3 | 1.35 | 68% / 56% | 45,647 | 51.6 | 958 Diamond Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Dragon 2H Crossbow | 61.9 | 55 – 108.4 | 1.05 | 77% / 41% | 40,506 | 45.8 | 937 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 33.5 | 27.3 – 38.5 | 2.39 | 31% / 45% | 66,744 | 75.5 | 966 Diamond Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Dragon 2H Crossbow | 68 | 55.2 – 78.1 | 0.81 | 56% / 36% | 46,842 | 53 | 931 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Dragon 2H Crossbow | 33.7 | 27.5 – 38.8 | 1.93 | 35% / 65% | 85,816 | 97 | 966 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Dragon 2H Crossbow | 18.5 | 16.4 – 72.7 | 3.51 | 58% / 66% | 87,020 | 98.4 | 981 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 48.7 | 39.8 – 56.2 | 1.64 | 45% / 62% | 79,789 | 90.2 | 950 Diamond Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 71 | 57.7 – 81.5 | 1.13 | 68% / 44% | 41,202 | 46.6 | 928 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 34.3 | 27.9 – 39.5 | 2.33 | 41% / 46% | 77,553 | 87.7 | 965 Diamond Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Dragon 2H Crossbow | 7.7 | 6.8 – 52.2 | 8.49 | 53% / 53% | 73,429 | 83 | 992 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 46.9 | 38.3 – 54.1 | 1.71 | 55% / 41% | 57,948 | 65.5 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 63.9 | 51.8 – 73.4 | 1.25 | 66% / 46% | 47,482 | 53.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 28 | 22.9 – 32.3 | 2.85 | 36% / 49% | 75,172 | 85 | 971 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 56.6 | 46.1 – 65.1 | 1.41 | 66% / 47% | 50,042 | 56.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 33.1 | 26.9 – 38.1 | 2.42 | 38% / 56% | 73,804 | 83.4 | 966 Diamond Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Powerful | Dragon 2H Crossbow | 16.6 | 13.6 – 19.2 | 3.91 | 28% / 71% | 116,584 | 131.8 | 983 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 46.6 | 38 – 53.8 | 1.93 | 47% / 68% | 111,690 | 126.3 | 952 Diamond Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 48 | 39.2 – 55.3 | 1.88 | 67% / 57% | 111,219 | 125.7 | 951 Diamond Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 22.7 | 18.6 – 26.3 | 3.96 | 37% / 74% | 157,794 | 178.4 | 977 Diamond Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 11.6 | 9.5 – 13.4 | 7.74 | 23% / 61% | 132,212 | 149.5 | 988 Diamond Bolts | 1.1 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 27.3 | 22.3 – 31.5 | 3.29 | 46% / 62% | 139,566 | 157.8 | 972 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 11.2 | 9.2 – 13 | 8.01 | 22% / 75% | 154,808 | 175 | 988 Diamond Bolts | 0.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 33.6 | 27.4 – 38.7 | 2.68 | 7% / 73% | 176,325 | 199.3 | 966 Diamond Bolts | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 26.1 | 21.3 – 30.1 | 3.45 | 5% / 63% | 119,221 | 134.8 | 973 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 8.6 | 7 – 9.9 | 10.52 | 21% / 64% | 143,319 | 162 | 991 Diamond Bolts | 2.72 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 8.6 | 7 – 9.9 | 10.46 | 21% / 77% | 163,278 | 184.6 | 991 Diamond Bolts | 0.89 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 454.1 | 340.3 – 575.4 | 0.03 | 93% / 2% | 24 | 0 | 537 Diamond Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 453.6 | 339.9 – 574.6 | 0.03 | 93% / 2% | 20 | 0 | 538 Diamond Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 452.5 | 339.1 – 572.9 | 0.03 | 93% / 2% | 9 | 0 | 539 Diamond Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 419.4 | 319.1 – 521.1 | 0.04 | 92% / 3% | 80 | 0.1 | 572 Diamond Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 428.8 | 325.8 – 536.9 | 0.04 | 92% / 3% | 41 | 0.1 | 563 Diamond Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 405.8 | 309.5 – 499.1 | 0.04 | 92% / 4% | 99 | 0.1 | 586 Diamond Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 412.9 | 314.6 – 511.3 | 0.04 | 91% / 3% | 52 | 0.1 | 579 Diamond Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Dragon 2H Crossbow | 396.9 | 302.8 – 493.6 | 0.06 | 88% / 5% | 297 | 0.3 | 595 Diamond Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 377.6 | 288.5 – 461.6 | 0.04 | 9% / 5% | 193 | 0.2 | 615 Diamond Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Dragon 2H Crossbow | 395.6 | 301.9 – 491.7 | 0.06 | 87% / 8% | 375 | 0.4 | 597 Diamond Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 360.8 | 278.9 – 441.5 | 0.04 | 86% / 6% | 389 | 0.4 | 632 Diamond Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Dragon 2H Crossbow | 394.1 | 300.8 – 489.6 | 0.06 | 88% / 6% | 207 | 0.2 | 598 Diamond Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Dragon 2H Crossbow | 323.9 | 253.1 – 389.9 | 0.05 | 87% / 8% | 576 | 0.7 | 670 Diamond Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Dragon 2H Crossbow | 340.3 | 262.9 – 413.6 | 0.07 | 84% / 16% | 2,546 | 2.9 | 653 Diamond Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 272.2 | 216.6 – 321.7 | 0.17 | 77% / 14% | 3,886 | 4.4 | 722 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Dragon 2H Crossbow | 313.6 | 246.9 – 375.7 | 0.11 | 8% / 13% | 2,877 | 3.2 | 680 Diamond Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 205.6 | 168.5 – 237.7 | 0.22 | 66% / 19% | 6,940 | 7.8 | 790 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 258.9 | 207.8 – 303.9 | 0.17 | 8% / 13% | 2,043 | 2.3 | 736 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Dragon 2H Crossbow | 297.3 | 236.8 – 353.6 | 0.08 | 8% / 13% | 2,392 | 2.7 | 697 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Dragon 2H Crossbow | 264.3 | 211.8 – 310.4 | 0.13 | 65% / 21% | 5,296 | 6 | 731 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 206.7 | 169.4 – 239 | 0.22 | 76% / 26% | 12,458 | 14.1 | 789 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 183.6 | 151.3 – 210.2 | 0.24 | 7% / 25% | 8,877 | 10 | 813 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Dragon 2H Crossbow | 291.3 | 233 – 345.5 | 0.12 | 77% / 16% | 3,654 | 4.1 | 703 Diamond Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 145.5 | 119.6 – 166.5 | 0.31 | 63% / 21% | 14,113 | 16 | 852 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Dragon 2H Crossbow | 166.8 | 137.5 – 190.7 | 0.21 | 64% / 19% | 8,432 | 9.5 | 830 Diamond Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 114.2 | 93.2 – 130.7 | 0.39 | 52% / 22% | 14,335 | 16.2 | 884 Diamond Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 162.6 | 133.8 – 186 | 0.28 | 72% / 24% | 14,934 | 16.9 | 834 Diamond Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 96.6 | 78.6 – 110.5 | 0.67 | 65% / 41% | 26,350 | 29.8 | 902 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Dragon 2H Crossbow | 130.5 | 106.9 – 148.9 | 0.27 | 56% / 22% | 13,738 | 15.5 | 867 Diamond Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 143.8 | 118.2 – 164.6 | 0.31 | 67% / 24% | 8,819 | 10 | 853 Diamond Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Dragon 2H Crossbow | 79.8 | 65.1 – 91.6 | 0.56 | 43% / 43% | 31,874 | 36 | 919 Diamond Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Dragon 2H Crossbow | 93.4 | 76.2 – 106.9 | 0.59 | 49% / 25% | 16,160 | 18.3 | 905 Diamond Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 65.3 | 53 – 75 | 0.99 | 58% / 32% | 23,516 | 26.6 | 933 Diamond Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Dragon 2H Crossbow | 98.2 | 79.9 – 112.4 | 0.56 | 57% / 38% | 30,004 | 33.9 | 900 Diamond Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 200.9 | 164.8 – 231.8 | 0.32 | 63% / 33% | 26,434 | 29.9 | 795 Diamond Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Dragon 2H Crossbow | 62.5 | 50.7 – 71.9 | 0.88 | 42% / 28% | 27,899 | 31.5 | 936 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 58.9 | 47.9 – 67.8 | 1.1 | 54% / 54% | 54,827 | 62 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 24 | 21.3 – 83.4 | 2.71 | 56% / 33% | 41,678 | 47.1 | 976 Diamond Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 58.6 | 47.6 – 67.5 | 1.36 | 49% / 4% | 33,114 | 37.4 | 940 Diamond Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Dragon 2H Crossbow | 42.7 | 38 – 107.7 | 1.29 | 71% / 55% | 44,512 | 50.3 | 956 Diamond Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 53.5 | 47.7 – 94.5 | 1.22 | 66% / 39% | 39,542 | 44.7 | 946 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 34.1 | 27.8 – 39.3 | 2.34 | 32% / 43% | 64,524 | 73 | 965 Diamond Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Dragon 2H Crossbow | 40 | 32.6 – 46 | 1.37 | 32% / 35% | 46,703 | 52.8 | 959 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 39.9 | 32.5 – 45.9 | 1.63 | 42% / 64% | 83,922 | 94.9 | 959 Diamond Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 20.1 | 17.9 – 78.8 | 3.23 | 63% / 65% | 85,588 | 96.8 | 980 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 29.3 | 23.9 – 33.8 | 2.73 | 27% / 61% | 80,016 | 90.5 | 970 Diamond Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 50.8 | 41.4 – 58.5 | 1.58 | 47% / 42% | 40,746 | 46.1 | 948 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 18.8 | 15.4 – 21.7 | 4.25 | 22% / 45% | 76,251 | 86.2 | 981 Diamond Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 8.5 | 7.5 – 57.8 | 7.63 | 59% / 51% | 71,396 | 80.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 25.2 | 20.6 – 29.1 | 3.17 | 29% / 4% | 57,359 | 64.8 | 974 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 44.3 | 36.2 – 51.1 | 1.8 | 45% / 44% | 46,913 | 53 | 955 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 33.1 | 27 – 38.1 | 2.41 | 43% / 47% | 72,407 | 81.9 | 966 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 38.6 | 31.5 – 44.4 | 2.07 | 44% / 45% | 49,352 | 55.8 | 961 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 36.6 | 29.9 – 42.2 | 2.18 | 42% / 55% | 71,803 | 81.2 | 963 Diamond Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 19.8 | 16.2 – 22.9 | 3.28 | 33% / 7% | 114,896 | 129.9 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 51.1 | 41.7 – 58.9 | 1.76 | 52% / 67% | 109,669 | 124 | 948 Diamond Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 34.5 | 28.1 – 39.6 | 2.61 | 47% / 56% | 110,315 | 124.7 | 965 Diamond Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 42 | 34.3 – 48.4 | 2.14 | 69% / 73% | 153,145 | 173.1 | 957 Diamond Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 13.9 | 11.3 – 16.1 | 6.47 | 28% / 6% | 129,486 | 146.4 | 986 Diamond Bolts | 1.08 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 29.6 | 24.1 – 34 | 3.04 | 5% / 61% | 136,809 | 154.7 | 970 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 13.4 | 11 – 15.6 | 6.69 | 26% / 75% | 153,124 | 173.1 | 986 Diamond Bolts | 0.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 12.8 | 10.4 – 14.8 | 7.04 | 26% / 72% | 178,409 | 201.7 | 987 Diamond Bolts | 0 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 14.3 | 11.7 – 16.5 | 6.3 | 27% / 62% | 118,633 | 134.1 | 985 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 10.3 | 8.4 – 11.9 | 8.76 | 25% / 63% | 140,721 | 159.1 | 990 Diamond Bolts | 2.67 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 10.3 | 8.4 – 11.9 | 8.72 | 25% / 76% | 161,690 | 182.8 | 990 Diamond Bolts | 0.88 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 473.8 | 354.6 – 605.9 | 0.03 | 93% / 3% | 9 | 0 | 4,512 Air Rune, 1,128 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 466.8 | 350.1 – 595 | 0.03 | 92% / 5% | 67 | 0.1 | 4,574 Air Rune, 1,144 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 473.3 | 354.4 – 605.3 | 0.03 | 92% / 1% | 13 | 0 | 4,516 Air Rune, 1,129 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 450.8 | 338.2 – 570.9 | 0.03 | 92% / 5% | 41 | 0.1 | 4,716 Air Rune, 1,179 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 436.2 | 330.4 – 549.6 | 0.03 | 9% / 7% | 129 | 0.1 | 4,847 Air Rune, 1,212 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 435.5 | 329.9 – 546.9 | 0.03 | 92% / 6% | 58 | 0.1 | 4,853 Air Rune, 1,213 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 406.2 | 309.8 – 503.9 | 0.04 | 88% / 2% | 67 | 0.1 | 5,114 Air Rune, 1,278 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Phantom Staff + Air Crush | 443.6 | 334.4 – 560.3 | 0.06 | 9% / 8% | 183 | 0.2 | 4,780 Air Rune, 1,195 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 407.7 | 310.9 – 505.4 | 0.04 | 9% / 8% | 121 | 0.1 | 5,100 Air Rune, 1,275 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Phantom Staff + Water Crush | 387.9 | 297.5 – 484.4 | 0.06 | 78% / 18% | 1,144 | 1.3 | 5,277 Water Rune, 1,319 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Phantom Staff + Air Crush | 386.2 | 296.6 – 478 | 0.04 | 87% / 1% | 267 | 0.3 | 5,291 Air Rune, 1,323 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Phantom Staff + Earth Crush | 378.7 | 292.1 – 470.7 | 0.07 | 81% / 5% | 254 | 0.3 | 5,358 Earth Rune, 1,340 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Phantom Staff + Water Crush | 315.1 | 247.8 – 377.7 | 0.05 | 76% / 6% | 627 | 0.7 | 5,924 Water Rune, 1,481 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Phantom Staff + Air Crush | 278.9 | 222.6 – 329.5 | 0.09 | 66% / 37% | 8,312 | 9.4 | 6,246 Air Rune, 1,562 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 187.4 | 154.1 – 214.9 | 0.24 | 48% / 31% | 12,200 | 13.8 | 7,060 Air Rune, 1,765 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Phantom Staff + Earth Crush | 363.2 | 280.9 – 447.4 | 0.1 | 8% / 19% | 2,459 | 2.8 | 5,496 Earth Rune, 1,374 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 117.2 | 95.5 – 134 | 0.38 | 36% / 43% | 22,149 | 25 | 7,685 Air Rune, 1,921 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 209.6 | 171.9 – 242.6 | 0.21 | 63% / 9% | 2,056 | 2.3 | 6,863 Air Rune, 1,716 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Phantom Staff + Earth Crush | 255.7 | 205.7 – 300.4 | 0.1 | 63% / 9% | 2,391 | 2.7 | 6,452 Earth Rune, 1,613 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Phantom Staff + Air Crush | 162.6 | 133.8 – 186 | 0.21 | 36% / 48% | 16,795 | 19 | 7,281 Air Rune, 1,820 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 118.9 | 97 – 135.9 | 0.38 | 42% / 58% | 36,601 | 41.4 | 7,669 Air Rune, 1,917 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 96.2 | 78.3 – 110.1 | 0.47 | 35% / 54% | 24,934 | 28.2 | 7,871 Air Rune, 1,968 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Phantom Staff + Air Crush | 248.5 | 200.6 – 292.2 | 0.14 | 57% / 12% | 3,444 | 3.9 | 6,516 Air Rune, 1,629 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 175.5 | 145.1 – 200.5 | 0.26 | 64% / 31% | 14,659 | 16.6 | 7,166 Air Rune, 1,791 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Phantom Staff + Air Crush | 223.1 | 182.5 – 258.6 | 0.16 | 78% / 29% | 8,852 | 10 | 6,742 Air Rune, 1,686 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Phantom Staff + Earth Crush | 163.2 | 134.3 – 186.7 | 0.28 | 6% / 35% | 15,978 | 18.1 | 7,276 Earth Rune, 1,819 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 78.6 | 64.1 – 90.2 | 0.57 | 33% / 18% | 14,358 | 16.2 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 40.7 | 33.2 – 46.9 | 1.6 | 25% / 71% | 55,126 | 62.3 | 8,365 Water Rune, 2,091 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Phantom Staff + Air Crush | 183.4 | 151.2 – 209.9 | 0.19 | 63% / 35% | 15,559 | 17.6 | 7,096 Air Rune, 1,774 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 78.6 | 64.2 – 90.3 | 0.57 | 35% / 18% | 8,126 | 9.2 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Phantom Staff + Air Crush | 35.3 | 28.8 – 40.6 | 1.27 | 2% / 72% | 63,215 | 71.5 | 8,413 Air Rune, 2,103 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Phantom Staff + Air Crush | 125.9 | 103 – 143.7 | 0.44 | 57% / 4% | 19,328 | 21.9 | 7,607 Air Rune, 1,902 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Phantom Staff + Air Crush | 88.1 | 72 – 101 | 0.74 | 66% / 49% | 27,737 | 31.4 | 7,944 Air Rune, 1,986 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Phantom Staff + Air Crush | 37.9 | 30.9 – 43.6 | 1.45 | 23% / 68% | 63,917 | 72.3 | 8,390 Air Rune, 2,097 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 86.9 | 71 – 99.6 | 0.75 | 23% / 25% | 25,597 | 28.9 | 7,954 Water Rune, 1,988 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Phantom Staff + Air Crush | 90 | 73.6 – 103.2 | 0.61 | 5% / 45% | 34,310 | 38.8 | 7,926 Air Rune, 1,982 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 20.8 | 16.9 – 24 | 3.13 | 18% / 77% | 90,486 | 102.3 | 8,543 Water Rune, 2,136 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Phantom Staff + Air Crush | 45 | 40 – 126.8 | 1.45 | 73% / 51% | 50,275 | 56.8 | 8,327 Air Rune, 2,082 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 92.5 | 75.5 – 105.9 | 0.86 | 58% / 59% | 37,897 | 42.8 | 7,904 Air Rune, 1,976 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Phantom Staff + Air Crush | 21.4 | 19 – 57.6 | 2.57 | 35% / 78% | 70,979 | 80.2 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 30.7 | 27.3 – 57.5 | 2.12 | 36% / 29% | 33,118 | 37.4 | 8,454 Water Rune, 2,114 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 42.6 | 34.7 – 49 | 1.88 | 32% / 61% | 72,897 | 82.4 | 8,348 Air Rune, 2,087 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Phantom Staff + Air Crush | 57.2 | 46.5 – 65.8 | 0.96 | 39% / 55% | 58,884 | 66.6 | 8,219 Air Rune, 2,055 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 13.3 | 10.8 – 15.4 | 4.89 | 13% / 81% | 121,137 | 136.9 | 8,609 Water Rune, 2,152 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 7.3 | 6.5 – 32.1 | 8.89 | 24% / 82% | 120,227 | 135.9 | 8,662 Water Rune, 2,166 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 13.9 | 11.4 – 16.1 | 5.75 | 12% / 8% | 117,130 | 132.4 | 8,603 Air Rune, 2,151 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Phantom Staff + Earth Crush | 23.4 | 19.1 – 27 | 3.42 | 2% / 31% | 33,827 | 38.2 | 8,519 Earth Rune, 2,130 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 27.8 | 22.7 – 32 | 2.88 | 27% / 63% | 89,416 | 101.1 | 8,480 Air Rune, 2,120 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 24.1 | 21.3 – 86.2 | 2.7 | 65% / 67% | 76,517 | 86.5 | 8,513 Water Rune, 2,128 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 56.7 | 46.2 – 65.3 | 1.41 | 55% / 58% | 67,879 | 76.7 | 8,223 Air Rune, 2,056 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Phantom Staff + Earth Crush | 20.4 | 16.7 – 23.6 | 3.92 | 19% / 32% | 38,721 | 43.8 | 8,546 Earth Rune, 2,136 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 48.9 | 40 – 56.5 | 1.64 | 53% / 64% | 81,146 | 91.7 | 8,292 Air Rune, 2,073 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Phantom Staff + Earth Crush | 17.7 | 14.5 – 20.5 | 4.51 | 19% / 33% | 40,500 | 45.8 | 8,570 Earth Rune, 2,142 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 12.1 | 9.9 – 14 | 6.61 | 13% / 42% | 61,429 | 69.5 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 6.4 | 5.2 – 7.4 | 10.18 | 1% / 84% | 151,466 | 171.2 | 8,670 Water Rune, 2,168 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 8.5 | 6.9 – 9.8 | 10.61 | 9% / 82% | 152,402 | 172.3 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 7.8 | 6.3 – 9 | 11.57 | 11% / 42% | 93,482 | 105.7 | 8,658 Air Rune, 2,164 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 5.8 | 4.7 – 6.7 | 15.64 | 1% / 85% | 200,478 | 226.7 | 8,676 Air Rune, 2,169 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 21.4 | 17.4 – 24.7 | 4.21 | 36% / 73% | 132,613 | 149.9 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 4.9 | 4 – 5.7 | 18.3 | 9% / 5% | 123,627 | 139.8 | 8,684 Air Rune, 2,171 Decay Rune | 0.02 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Empowered | Phantom Staff + Water Crush | 4.3 | 3.5 – 5 | 21.03 | 8% / 86% | 191,489 | 216.5 | 8,689 Water Rune, 2,172 Decay Rune | 2.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 3.8 | 3.1 – 4.3 | 23.93 | 8% / 85% | 227,750 | 257.5 | 8,694 Air Rune, 2,174 Decay Rune | 0.93 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Empowered | Phantom Staff + Water Crush | 6.2 | 5 – 7.1 | 14.63 | 11% / 5% | 104,124 | 117.7 | 8,672 Water Rune, 2,168 Decay Rune | 0.27 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Empowered | Phantom Staff + Water Crush | 18.1 | 14.8 – 20.9 | 4.98 | 33% / 74% | 142,451 | 161.1 | 8,566 Water Rune, 2,142 Decay Rune | 0 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Empowered | Phantom Staff + Water Crush | 3.2 | 2.6 – 3.8 | 27.68 | 8% / 87% | 199,292 | 225.3 | 8,698 Water Rune, 2,175 Decay Rune | 4.81 | Gemstone Pinnacles |
| Golbin | 1 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 518.9 | 378.4 – 680.1 | 0.03 | 93% / 3% | 8 | 0 | 5,025 Air Rune, 1,256 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 506.8 | 372.1 – 662.7 | 0.03 | 92% / 5% | 60 | 0.1 | 5,155 Air Rune, 1,289 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 518.1 | 378 – 682.4 | 0.03 | 91% / 1% | 11 | 0 | 5,033 Air Rune, 1,258 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 490.7 | 363.7 – 635.9 | 0.03 | 92% / 5% | 37 | 0 | 5,331 Air Rune, 1,333 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 474.4 | 355 – 611.9 | 0.03 | 9% / 7% | 116 | 0.1 | 5,508 Air Rune, 1,377 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 464.6 | 348.3 – 596 | 0.03 | 91% / 6% | 53 | 0.1 | 5,615 Air Rune, 1,404 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 440.3 | 332.6 – 558.8 | 0.03 | 87% / 2% | 61 | 0.1 | 5,879 Air Rune, 1,470 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Phantom Wand + Air Crush | 469.4 | 352.1 – 605.9 | 0.05 | 87% / 8% | 168 | 0.2 | 5,563 Air Rune, 1,391 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 431.1 | 327.4 – 543.5 | 0.04 | 88% / 8% | 112 | 0.1 | 5,978 Air Rune, 1,495 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Phantom Wand + Water Crush | 411.9 | 313.9 – 519.1 | 0.06 | 78% / 17% | 1,062 | 1.2 | 6,188 Water Rune, 1,547 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Phantom Wand + Air Crush | 413.8 | 315.2 – 515.6 | 0.04 | 89% / 1% | 246 | 0.3 | 6,167 Air Rune, 1,542 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Phantom Wand + Earth Crush | 409 | 311.8 – 515.3 | 0.06 | 78% / 5% | 233 | 0.3 | 6,219 Earth Rune, 1,555 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Phantom Wand + Water Crush | 311.4 | 245.6 – 372.7 | 0.05 | 72% / 6% | 610 | 0.7 | 7,280 Water Rune, 1,820 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Phantom Wand + Air Crush | 277.5 | 221.2 – 327.9 | 0.09 | 6% / 36% | 8,057 | 9.1 | 7,650 Air Rune, 1,912 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Phantom Wand + Air Crush | 187.6 | 154.2 – 215.1 | 0.24 | 47% / 3% | 11,800 | 13.3 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Phantom Wand + Earth Crush | 396.2 | 302.7 – 495 | 0.09 | 84% / 18% | 2,252 | 2.5 | 6,359 Earth Rune, 1,590 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Phantom Wand + Air Crush | 117.2 | 95.6 – 134 | 0.38 | 34% / 42% | 21,426 | 24.2 | 9,392 Air Rune, 2,348 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Phantom Wand + Air Crush | 193.9 | 159.6 – 223 | 0.23 | 55% / 9% | 2,029 | 2.3 | 8,558 Air Rune, 2,140 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Phantom Wand + Earth Crush | 252.4 | 203.3 – 296.7 | 0.1 | 55% / 9% | 2,323 | 2.6 | 7,922 Earth Rune, 1,980 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Phantom Wand + Air Crush | 161.9 | 133.2 – 185.2 | 0.22 | 34% / 46% | 16,264 | 18.4 | 8,907 Air Rune, 2,227 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Phantom Wand + Air Crush | 102.2 | 83.1 – 117.1 | 0.44 | 34% / 56% | 36,506 | 41.3 | 9,556 Air Rune, 2,389 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Phantom Wand + Air Crush | 96.7 | 78.7 – 110.7 | 0.47 | 33% / 53% | 24,293 | 27.5 | 9,615 Air Rune, 2,404 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Phantom Wand + Air Crush | 227 | 185.6 – 263.4 | 0.15 | 48% / 11% | 3,429 | 3.9 | 8,198 Air Rune, 2,050 Decay Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Phantom Wand + Air Crush | 201.3 | 165.1 – 232.2 | 0.22 | 74% / 3% | 13,727 | 15.5 | 8,478 Air Rune, 2,120 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Phantom Wand + Air Crush | 196.7 | 161.8 – 226.5 | 0.18 | 64% / 28% | 8,862 | 10 | 8,528 Air Rune, 2,132 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Phantom Wand + Earth Crush | 196.5 | 161.7 – 226.3 | 0.23 | 71% / 33% | 14,826 | 16.8 | 8,530 Earth Rune, 2,132 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Phantom Wand + Air Crush | 63.6 | 51.6 – 73.1 | 0.71 | 26% / 17% | 14,120 | 16 | 9,975 Air Rune, 2,494 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Phantom Wand + Water Crush | 33.9 | 27.6 – 39 | 1.92 | 2% / 7% | 54,913 | 62.1 | 10,298 Water Rune, 2,574 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Phantom Wand + Air Crush | 212.9 | 174.4 – 246.8 | 0.16 | 73% / 34% | 14,494 | 16.4 | 8,351 Air Rune, 2,088 Decay Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Phantom Wand + Air Crush | 63.8 | 51.8 – 73.3 | 0.7 | 28% / 17% | 7,990 | 9 | 9,972 Air Rune, 2,493 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Phantom Wand + Air Crush | 34.9 | 28.4 – 40.1 | 1.29 | 19% / 72% | 62,587 | 70.8 | 10,288 Air Rune, 2,572 Decay Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Phantom Wand + Air Crush | 151.8 | 124.6 – 173.7 | 0.36 | 69% / 38% | 18,131 | 20.5 | 9,016 Air Rune, 2,254 Decay Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Phantom Wand + Air Crush | 55.8 | 45.4 – 64.2 | 1.17 | 39% / 48% | 27,853 | 31.5 | 10,060 Air Rune, 2,515 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Phantom Wand + Air Crush | 37.8 | 30.8 – 43.5 | 1.45 | 22% / 67% | 63,080 | 71.3 | 10,255 Air Rune, 2,564 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Phantom Wand + Water Crush | 74.6 | 60.7 – 85.6 | 0.87 | 18% / 24% | 25,105 | 28.4 | 9,856 Water Rune, 2,464 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Phantom Wand + Air Crush | 116.8 | 95.3 – 133.6 | 0.47 | 65% / 44% | 32,192 | 36.4 | 9,396 Air Rune, 2,349 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Phantom Wand + Water Crush | 17.3 | 14.1 – 20 | 3.76 | 14% / 77% | 90,126 | 101.9 | 10,479 Water Rune, 2,620 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Phantom Wand + Air Crush | 24.9 | 22.1 – 99.9 | 2.61 | 55% / 5% | 49,896 | 56.4 | 10,396 Air Rune, 2,599 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 53 | 43.2 – 61 | 1.51 | 31% / 57% | 38,765 | 43.8 | 10,091 Air Rune, 2,523 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Focused | Phantom Wand + Air Crush | 13.4 | 11.9 – 49.2 | 4.11 | 29% / 77% | 71,040 | 80.3 | 10,521 Air Rune, 2,630 Decay Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Phantom Wand + Water Crush | 21.1 | 18.7 – 46.5 | 3.08 | 28% / 28% | 32,362 | 36.6 | 10,437 Water Rune, 2,609 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 65.4 | 53.1 – 75.2 | 1.22 | 5% / 59% | 69,774 | 78.9 | 9,955 Air Rune, 2,489 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Phantom Wand + Air Crush | 82.8 | 67.6 – 94.9 | 0.66 | 57% / 53% | 55,834 | 63.1 | 9,766 Air Rune, 2,442 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Phantom Wand + Water Crush | 11 | 9 – 12.7 | 5.91 | 11% / 81% | 120,750 | 136.5 | 10,547 Water Rune, 2,637 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Phantom Wand + Water Crush | 3.5 | 3.1 – 26.8 | 18.35 | 2% / 81% | 120,052 | 135.7 | 10,628 Water Rune, 2,657 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 13.5 | 11 – 15.6 | 5.92 | 12% / 8% | 116,469 | 131.7 | 10,520 Air Rune, 2,630 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Focused | Phantom Wand + Earth Crush | 18.8 | 15.4 – 21.7 | 4.25 | 16% / 3% | 32,881 | 37.2 | 10,462 Earth Rune, 2,616 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 44.1 | 36 – 50.8 | 1.81 | 43% / 62% | 86,431 | 97.7 | 10,188 Air Rune, 2,547 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Focused | Phantom Wand + Water Crush | 9.8 | 8.7 – 57.2 | 6.64 | 41% / 66% | 76,573 | 86.6 | 10,560 Water Rune, 2,640 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 30.8 | 25.1 – 35.5 | 2.59 | 29% / 57% | 68,307 | 77.2 | 10,331 Air Rune, 2,583 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Focused | Phantom Wand + Earth Crush | 16.2 | 13.3 – 18.8 | 4.93 | 15% / 31% | 37,622 | 42.5 | 10,490 Earth Rune, 2,623 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 26.2 | 21.4 – 30.2 | 3.05 | 27% / 63% | 81,804 | 92.5 | 10,382 Air Rune, 2,595 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Focused | Phantom Wand + Earth Crush | 14.2 | 11.6 – 16.4 | 5.66 | 15% / 32% | 39,324 | 44.5 | 10,513 Earth Rune, 2,628 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Focused | Phantom Wand + Air Crush | 9.7 | 7.9 – 11.2 | 8.28 | 1% / 4% | 59,575 | 67.3 | 10,562 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Focused | Phantom Wand + Water Crush | 5.2 | 4.2 – 6 | 12.45 | 8% / 84% | 151,008 | 170.7 | 10,610 Water Rune, 2,652 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 8.4 | 6.8 – 9.7 | 10.71 | 9% / 82% | 151,621 | 171.4 | 10,575 Air Rune, 2,644 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 6.2 | 5.1 – 7.2 | 14.44 | 9% / 41% | 90,577 | 102.4 | 10,599 Air Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 4.7 | 3.8 – 5.5 | 19.1 | 8% / 85% | 199,956 | 226.1 | 10,615 Air Rune, 2,654 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 10.5 | 8.6 – 12.2 | 8.54 | 17% / 72% | 132,737 | 150.1 | 10,552 Air Rune, 2,638 Decay Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 3.9 | 3.2 – 4.5 | 23.07 | 7% / 48% | 119,999 | 135.7 | 10,624 Air Rune, 2,656 Decay Rune | 0.02 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Focused | Phantom Wand + Water Crush | 3.5 | 2.8 – 4 | 25.92 | 7% / 86% | 191,003 | 215.9 | 10,629 Water Rune, 2,657 Decay Rune | 2.67 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Focused | Phantom Wand + Air Crush | 3.7 | 3 – 4.2 | 24.52 | 8% / 85% | 226,902 | 256.5 | 10,627 Air Rune, 2,657 Decay Rune | 0.93 | Windy Plains |
| Sapphire Dragon | 86 | Telbran | 90 | Focused | Phantom Wand + Water Crush | 4.9 | 4 – 5.7 | 18.37 | 9% / 48% | 101,081 | 114.3 | 10,613 Water Rune, 2,653 Decay Rune | 0.26 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Focused | Phantom Wand + Water Crush | 9.1 | 7.4 – 10.5 | 9.91 | 16% / 73% | 142,442 | 161 | 10,568 Water Rune, 2,642 Decay Rune | 0 | Gemstone Pinnacles |
| Emerald Dragon | 88 | Telbran | 90 | Focused | Phantom Wand + Water Crush | 2.7 | 2.2 – 3.1 | 33.79 | 6% / 86% | 198,784 | 224.7 | 10,638 Water Rune, 2,659 Decay Rune | 4.8 | Gemstone Pinnacles |

### Mốc 90

630 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Black Dragon Spear | 489.4 | 363 – 630.6 | 0.03 | 94% / 1% | 8 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Black Dragon Spear | 494.1 | 365.5 – 638.2 | 0.03 | 94% / 1% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Black Dragon Spear | 489.8 | 363.2 – 631.2 | 0.03 | 93% / 18% | 248 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Black Dragon Spear | 472.5 | 353.9 – 604 | 0.03 | 93% / 2% | 27 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Black Dragon Spear | 464.7 | 348.5 – 590.9 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Black Dragon Spear | 449.8 | 337.6 – 568.7 | 0.03 | 92% / 2% | 34 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Black Dragon Spear | 431.7 | 327.9 – 541.3 | 0.04 | 91% / 37% | 1,297 | 1.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Black Dragon Spear | 444 | 334.5 – 560.7 | 0.06 | 9% / 3% | 119 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Black Dragon Spear | 428.7 | 325.7 – 536.8 | 0.04 | 91% / 3% | 67 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Black Dragon Spear | 451.2 | 338.4 – 572 | 0.06 | 92% / 5% | 126 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Black Dragon Spear | 413.6 | 315.1 – 511.7 | 0.04 | 92% / 4% | 142 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Black Dragon Spear | 405.4 | 309.2 – 506.2 | 0.06 | 87% / 62% | 4,398 | 4.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Black Dragon Spear | 328.4 | 255.8 – 396.5 | 0.05 | 85% / 69% | 8,408 | 9.1 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Black Dragon Spear | 405.7 | 309.5 – 502.6 | 0.06 | 9% / 9% | 835 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Black Dragon Spear | 358.2 | 276.8 – 437.1 | 0.13 | 88% / 9% | 1,335 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Black Dragon Spear | 385.3 | 296.2 – 476.8 | 0.09 | 86% / 7% | 1,034 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Black Dragon Spear | 298.7 | 237.7 – 354.8 | 0.15 | 84% / 12% | 2,650 | 2.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Black Dragon Spear | 251.9 | 202.9 – 296.1 | 0.18 | 77% / 78% | 18,776 | 20.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Black Dragon Spear | 295.8 | 235.8 – 351.5 | 0.09 | 77% / 78% | 21,821 | 23.5 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Black Dragon Spear | 356.5 | 275.5 – 437.5 | 0.1 | 84% / 13% | 2,102 | 2.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Black Dragon Spear | 266.9 | 213.4 – 313.3 | 0.17 | 86% / 15% | 4,892 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Black Dragon Spear | 257.2 | 206.7 – 300.6 | 0.17 | 86% / 16% | 3,708 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Black Dragon Spear | 286.2 | 229.5 – 338.7 | 0.12 | 74% / 82% | 25,296 | 27.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Black Dragon Spear | 207.5 | 170.2 – 240.1 | 0.22 | 76% / 11% | 5,663 | 6.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Black Dragon Spear | 232 | 189 – 269.8 | 0.15 | 75% / 11% | 3,812 | 4.1 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Black Dragon Spear | 210.8 | 172.8 – 244.2 | 0.21 | 82% / 12% | 5,733 | 6.2 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Black Dragon Spear | 134.5 | 110.2 – 153.6 | 0.34 | 58% / 86% | 70,363 | 75.8 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Black Dragon Spear | 147 | 120.8 – 168.2 | 0.44 | 82% / 24% | 11,485 | 12.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Black Dragon Spear | 219.4 | 179.9 – 254 | 0.16 | 83% / 12% | 5,604 | 6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Black Dragon Spear | 134.1 | 109.9 – 153.1 | 0.34 | 6% / 86% | 40,401 | 43.5 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Black Dragon Spear | 162.8 | 134 – 186.2 | 0.28 | 76% / 27% | 14,697 | 15.8 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Black Dragon Spear | 181.7 | 149.9 – 207.9 | 0.3 | 81% / 14% | 6,726 | 7.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Black Dragon Spear | 88.5 | 72.4 – 101.5 | 0.73 | 61% / 17% | 10,147 | 10.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Black Dragon Spear | 163.7 | 134.8 – 187.2 | 0.34 | 81% / 24% | 13,918 | 15 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Black Dragon Spear | 145.1 | 119.3 – 166 | 0.45 | 43% / 88% | 91,318 | 98.4 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Black Dragon Spear | 143 | 117.5 – 163.6 | 0.39 | 79% / 15% | 11,928 | 12.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Black Dragon Spear | 104.3 | 85 – 119.5 | 0.62 | 77% / 32% | 25,637 | 27.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Black Dragon Spear | 47.3 | 42 – 127.3 | 1.37 | 69% / 2% | 21,061 | 22.7 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Stab | Black Dragon Spear | 80 | 65.3 – 91.8 | 1 | 52% / 21% | 14,642 | 15.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Stab | Black Dragon Spear | 74 | 65.9 – 157.1 | 0.74 | 84% / 33% | 21,570 | 23.2 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Black Dragon Spear | 43.2 | 38.4 – 87.7 | 1.5 | 6% / 89% | 107,502 | 115.9 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Stab | Black Dragon Spear | 72.8 | 59.2 – 83.6 | 1.1 | 53% / 23% | 28,886 | 31.1 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Black Dragon Spear | 111.8 | 91.1 – 128 | 0.49 | 75% / 19% | 20,606 | 22.2 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Black Dragon Spear | 86.1 | 70.3 – 98.7 | 0.76 | 72% / 42% | 44,721 | 48.2 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Black Dragon Spear | 41.7 | 37 – 121.3 | 1.56 | 8% / 44% | 47,980 | 51.7 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Stab | Black Dragon Spear | 88.9 | 72.7 – 101.9 | 0.9 | 64% / 42% | 43,713 | 47.1 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Stab | Black Dragon Spear | 40.4 | 32.9 – 46.5 | 1.98 | 37% / 9% | 101,462 | 109.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Black Dragon Spear | 72.9 | 59.3 – 83.7 | 1.1 | 67% / 25% | 34,730 | 37.4 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Stab | Black Dragon Spear | 17.8 | 15.8 – 80.6 | 3.65 | 62% / 27% | 32,913 | 35.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Stab | Black Dragon Spear | 49.8 | 40.7 – 57.5 | 1.6 | 44% / 24% | 29,621 | 31.9 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Stab | Black Dragon Spear | 35.1 | 28.6 – 40.4 | 2.28 | 35% / 9% | 111,602 | 120.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Stab | Black Dragon Spear | 46.9 | 38.2 – 54 | 1.71 | 46% / 25% | 33,051 | 35.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Stab | Black Dragon Spear | 30.6 | 25 – 35.3 | 2.61 | 34% / 9% | 113,617 | 122.5 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Black Dragon Spear | 21.5 | 17.6 – 24.8 | 3.72 | 24% / 91% | 139,614 | 150.5 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Black Dragon Spear | 50.8 | 41.5 – 58.6 | 1.28 | 66% / 53% | 72,284 | 77.9 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Stab | Black Dragon Spear | 81.6 | 66.6 – 93.6 | 1.1 | 65% / 49% | 68,015 | 73.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Stab | Black Dragon Spear | 12.8 | 10.5 – 14.9 | 7.01 | 17% / 91% | 210,462 | 226.8 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Stab | Black Dragon Spear | 38.9 | 31.7 – 44.7 | 2.31 | 49% / 58% | 105,935 | 114.2 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Stab | Black Dragon Spear | 19.3 | 15.8 – 22.3 | 4.66 | 29% / 34% | 65,279 | 70.3 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Stab | Black Dragon Spear | 8.2 | 6.7 – 9.4 | 11.02 | 14% / 91% | 235,943 | 254.3 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Stab | Black Dragon Spear | 39.2 | 32 – 45.1 | 2.29 | 59% / 6% | 105,999 | 114.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Stab | Black Dragon Spear | 21.7 | 17.7 – 25.1 | 4.14 | 33% / 59% | 126,809 | 136.7 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Stab | Black Dragon Spear | 18.4 | 15.1 – 21.3 | 5.97 | 30% / 37% | 69,029 | 74.4 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Stab | Black Dragon Spear | 10.8 | 8.8 – 12.5 | 8.33 | 2% / 92% | 198,798 | 214.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Stab | Black Dragon Spear | 14.5 | 11.9 – 16.8 | 6.19 | 27% / 37% | 73,779 | 79.5 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Stab | Black Dragon Spear | 27.6 | 22.6 – 31.9 | 3.98 | 53% / 35% | 73,766 | 79.5 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Stab | Black Dragon Spear | 31.1 | 25.4 – 35.9 | 2.89 | 56% / 63% | 114,963 | 123.9 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Stab | Black Dragon Spear | 23.3 | 19 – 26.9 | 4.73 | 52% / 36% | 77,812 | 83.9 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Stab | Black Dragon Spear | 21.2 | 17.3 – 24.4 | 5.2 | 43% / 62% | 124,869 | 134.6 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Stab | Black Dragon Spear | 7.7 | 6.3 – 8.9 | 14.27 | 19% / 92% | 221,043 | 238.2 |  | 0.03 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Slash | Dragonrune Greatsword | 464.3 | 348.1 – 588.6 | 0.03 | 94% / 1% | 8 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Dragonrune Greatsword | 466.1 | 349.5 – 590.8 | 0.03 | 94% / 1% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Dragonrune Greatsword | 466.6 | 349.9 – 593.7 | 0.03 | 93% / 18% | 259 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Dragonrune Greatsword | 439.1 | 330.8 – 552.3 | 0.03 | 93% / 2% | 29 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Dragonrune Greatsword | 450.7 | 338.1 – 569 | 0.03 | 94% / 2% | 12 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Dragonrune Greatsword | 433.3 | 326.8 – 542.1 | 0.04 | 93% / 2% | 35 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Dragonrune Greatsword | 415.1 | 316.1 – 514.3 | 0.04 | 91% / 37% | 1,337 | 1.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Dragonrune Greatsword | 432.9 | 328.6 – 543 | 0.06 | 92% / 3% | 122 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Dragonrune Greatsword | 415 | 316.1 – 513.9 | 0.04 | 92% / 3% | 68 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Dragonrune Greatsword | 429.1 | 325.9 – 537.3 | 0.06 | 92% / 5% | 132 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Dragonrune Greatsword | 397.6 | 303.4 – 489.9 | 0.04 | 91% / 4% | 146 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Dragonrune Greatsword | 394.4 | 301 – 490 | 0.06 | 87% / 62% | 4,482 | 4.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Dragonrune Greatsword | 331.5 | 257.7 – 400.9 | 0.04 | 86% / 69% | 8,369 | 9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Dragonrune Greatsword | 384.6 | 293.7 – 471.2 | 0.07 | 9% / 9% | 866 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Dragonrune Greatsword | 351.6 | 271.5 – 424.9 | 0.13 | 9% / 9% | 1,349 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Dragonrune Greatsword | 367.1 | 284 – 450.4 | 0.1 | 86% / 7% | 1,066 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Dragonrune Greatsword | 302.5 | 240.1 – 359.8 | 0.15 | 88% / 12% | 2,635 | 2.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Dragonrune Greatsword | 254.3 | 204.8 – 298.8 | 0.18 | 78% / 78% | 18,712 | 20.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Dragonrune Greatsword | 293.5 | 234.4 – 348.2 | 0.09 | 78% / 78% | 21,894 | 23.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Dragonrune Greatsword | 362.4 | 280.2 – 443.1 | 0.1 | 88% / 13% | 2,082 | 2.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Dragonrune Greatsword | 268.4 | 214.3 – 315.2 | 0.17 | 87% / 15% | 4,882 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Dragonrune Greatsword | 262.6 | 210.8 – 307.6 | 0.17 | 87% / 16% | 3,680 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Dragonrune Greatsword | 273.9 | 217.9 – 324 | 0.13 | 75% / 82% | 25,740 | 27.7 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Dragonrune Greatsword | 212.7 | 174.2 – 246.5 | 0.21 | 77% / 11% | 5,625 | 6.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Dragonrune Greatsword | 239.6 | 194.1 – 279.1 | 0.15 | 83% / 11% | 3,773 | 4.1 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Dragonrune Greatsword | 195.8 | 161.2 – 225.4 | 0.23 | 76% / 12% | 5,844 | 6.3 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Dragonrune Greatsword | 148.9 | 122.2 – 170.4 | 0.3 | 65% / 86% | 69,164 | 74.5 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Dragonrune Greatsword | 148.3 | 121.8 – 169.7 | 0.44 | 82% / 24% | 11,466 | 12.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Dragonrune Greatsword | 207 | 169.7 – 239.4 | 0.17 | 78% / 12% | 5,695 | 6.1 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Dragonrune Greatsword | 136.3 | 111.8 – 155.9 | 0.33 | 61% / 86% | 40,294 | 43.4 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Dragonrune Greatsword | 176.7 | 146.1 – 201.9 | 0.26 | 83% / 27% | 14,446 | 15.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Dragonrune Greatsword | 170.8 | 141 – 195.2 | 0.32 | 74% / 14% | 6,817 | 7.3 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Dragonrune Greatsword | 112.3 | 91.5 – 128.5 | 0.58 | 79% / 17% | 9,877 | 10.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Dragonrune Greatsword | 168.1 | 138.6 – 192.1 | 0.33 | 84% / 24% | 13,842 | 14.9 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Dragonrune Greatsword | 170.2 | 140.4 – 194.5 | 0.38 | 52% / 88% | 88,578 | 95.5 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Dragonrune Greatsword | 133.5 | 109.4 – 152.3 | 0.41 | 71% / 15% | 12,064 | 13 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Dragonrune Greatsword | 106.3 | 86.8 – 121.8 | 0.61 | 78% / 32% | 25,577 | 27.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Dragonrune Greatsword | 63.6 | 56.6 – 143.8 | 1.02 | 8% / 2% | 20,693 | 22.3 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Dragonrune Greatsword | 112.8 | 91.9 – 129 | 0.71 | 76% / 21% | 14,108 | 15.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Slash | Dragonrune Greatsword | 82.7 | 73.7 – 155.8 | 0.67 | 84% / 33% | 21,365 | 23 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Dragonrune Greatsword | 50.3 | 44.8 – 90.1 | 1.29 | 61% / 89% | 106,689 | 115 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Slash | Dragonrune Greatsword | 75.6 | 61.6 – 86.8 | 1.06 | 54% / 23% | 28,796 | 31 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Dragonrune Greatsword | 98.8 | 80.3 – 113.1 | 0.56 | 64% / 19% | 20,916 | 22.5 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Dragonrune Greatsword | 88 | 71.9 – 100.9 | 0.74 | 73% / 42% | 44,626 | 48.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Dragonrune Greatsword | 51.3 | 45.7 – 124.4 | 1.27 | 81% / 44% | 47,487 | 51.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Dragonrune Greatsword | 104 | 84.7 – 119.1 | 0.77 | 77% / 42% | 42,975 | 46.3 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Slash | Dragonrune Greatsword | 42.3 | 34.5 – 48.7 | 1.89 | 38% / 9% | 101,258 | 109.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Slash | Dragonrune Greatsword | 56.6 | 46.1 – 65.1 | 1.41 | 5% / 25% | 35,354 | 38.1 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Slash | Dragonrune Greatsword | 29.8 | 26.4 – 100.3 | 2.18 | 79% / 27% | 32,505 | 35 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Slash | Dragonrune Greatsword | 74.7 | 60.9 – 85.8 | 1.07 | 66% / 24% | 28,829 | 31.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Slash | Dragonrune Greatsword | 36.6 | 29.8 – 42.1 | 2.19 | 36% / 9% | 111,432 | 120.1 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Dragonrune Greatsword | 73.1 | 59.5 – 83.9 | 1.09 | 73% / 25% | 32,123 | 34.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Slash | Dragonrune Greatsword | 31.4 | 25.6 – 36.2 | 2.55 | 35% / 9% | 113,523 | 122.3 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Slash | Dragonrune Greatsword | 27.1 | 22.1 – 31.2 | 2.95 | 3% / 91% | 138,801 | 149.6 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Slash | Dragonrune Greatsword | 52.6 | 42.9 – 60.6 | 1.24 | 67% / 53% | 72,144 | 77.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Slash | Dragonrune Greatsword | 90.1 | 73.6 – 103.2 | 1 | 72% / 49% | 67,370 | 72.6 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Slash | Dragonrune Greatsword | 13.3 | 10.9 – 15.4 | 6.76 | 17% / 91% | 210,358 | 226.7 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Slash | Dragonrune Greatsword | 41.2 | 33.5 – 47.4 | 2.19 | 5% / 58% | 105,678 | 113.9 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 40.5 | 33 – 46.6 | 2.22 | 62% / 34% | 63,839 | 68.8 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 10.5 | 8.5 – 12.1 | 8.6 | 17% / 91% | 235,387 | 253.7 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 40.6 | 33.1 – 46.7 | 2.22 | 6% / 6% | 105,851 | 114.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 37 | 30.1 – 42.6 | 2.43 | 57% / 59% | 124,790 | 134.5 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 19.6 | 16 – 22.6 | 5.63 | 31% / 37% | 68,949 | 74.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Slash | Dragonrune Greatsword | 11.3 | 9.2 – 13 | 7.98 | 21% / 92% | 198,702 | 214.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Slash | Dragonrune Greatsword | 31.7 | 25.8 – 36.5 | 2.84 | 59% / 37% | 72,469 | 78.1 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 17.8 | 14.5 – 20.5 | 6.2 | 33% / 35% | 74,532 | 80.3 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Slash | Dragonrune Greatsword | 32.2 | 26.2 – 37 | 2.8 | 58% / 63% | 114,838 | 123.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 14.8 | 12.1 – 17.1 | 7.44 | 32% / 36% | 78,501 | 84.6 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 31.9 | 26 – 36.7 | 3.45 | 65% / 62% | 123,474 | 133.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 8.1 | 6.6 – 9.4 | 13.54 | 19% / 92% | 220,948 | 238.1 |  | 0.03 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Crush | Dragonrune Greatsword | 464.6 | 348.3 – 588.6 | 0.03 | 94% / 1% | 8 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Dragonrune Greatsword | 465.8 | 349.2 – 590.8 | 0.03 | 94% / 1% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Dragonrune Greatsword | 466.4 | 349.7 – 593.7 | 0.03 | 93% / 18% | 259 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Dragonrune Greatsword | 439.9 | 331.3 – 553.6 | 0.03 | 93% / 2% | 29 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Dragonrune Greatsword | 450.4 | 338 – 569 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Dragonrune Greatsword | 431.8 | 326.8 – 539.9 | 0.04 | 93% / 2% | 35 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Dragonrune Greatsword | 417.4 | 317.8 – 517.9 | 0.04 | 92% / 37% | 1,331 | 1.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Dragonrune Greatsword | 434.2 | 328.7 – 545.1 | 0.06 | 92% / 3% | 121 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Dragonrune Greatsword | 412.4 | 314.2 – 510.4 | 0.04 | 91% / 3% | 68 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Dragonrune Greatsword | 428 | 325.2 – 535.6 | 0.06 | 92% / 5% | 132 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Dragonrune Greatsword | 396.4 | 302.5 – 488 | 0.04 | 9% / 4% | 147 | 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Dragonrune Greatsword | 401.2 | 306.2 – 495.6 | 0.06 | 9% / 62% | 4,430 | 4.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Dragonrune Greatsword | 329.2 | 256.3 – 397.6 | 0.05 | 85% / 69% | 8,399 | 9.1 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Dragonrune Greatsword | 384.3 | 293.4 – 471.2 | 0.07 | 9% / 9% | 866 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Dragonrune Greatsword | 348.5 | 269 – 423.1 | 0.13 | 88% / 9% | 1,356 | 1.5 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Dragonrune Greatsword | 373.8 | 288.2 – 457.8 | 0.09 | 89% / 7% | 1,054 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Dragonrune Greatsword | 294.9 | 235.3 – 350 | 0.15 | 85% / 12% | 2,665 | 2.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Dragonrune Greatsword | 269.6 | 215 – 316.9 | 0.17 | 85% / 78% | 18,318 | 19.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Dragonrune Greatsword | 310.1 | 244.8 – 371 | 0.08 | 85% / 78% | 21,363 | 23 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Dragonrune Greatsword | 354 | 273.4 – 433.8 | 0.1 | 85% / 13% | 2,110 | 2.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Dragonrune Greatsword | 267.9 | 214 – 314.6 | 0.17 | 87% / 15% | 4,886 | 5.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Dragonrune Greatsword | 258.8 | 207.7 – 302.7 | 0.17 | 86% / 16% | 3,700 | 4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Dragonrune Greatsword | 293.9 | 234.7 – 348.8 | 0.12 | 83% / 82% | 25,014 | 27 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Dragonrune Greatsword | 225.8 | 184.7 – 261.6 | 0.2 | 83% / 11% | 5,529 | 6 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Dragonrune Greatsword | 245.4 | 198.5 – 284.4 | 0.14 | 86% / 11% | 3,744 | 4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Dragonrune Greatsword | 190.6 | 156.6 – 218.9 | 0.24 | 73% / 12% | 5,883 | 6.3 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Dragonrune Greatsword | 141.7 | 116.3 – 162.1 | 0.32 | 61% / 86% | 69,768 | 75.2 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Dragonrune Greatsword | 147.8 | 121.4 – 169.1 | 0.44 | 82% / 24% | 11,474 | 12.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Dragonrune Greatsword | 202.2 | 165.7 – 233.3 | 0.17 | 75% / 12% | 5,731 | 6.2 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Dragonrune Greatsword | 163 | 134.2 – 186.5 | 0.28 | 75% / 86% | 39,022 | 42.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Dragonrune Greatsword | 166.5 | 137.2 – 190.3 | 0.27 | 77% / 27% | 14,630 | 15.8 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Dragonrune Greatsword | 165.6 | 136.5 – 189.4 | 0.33 | 72% / 14% | 6,861 | 7.4 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Dragonrune Greatsword | 96.5 | 78.5 – 110.4 | 0.67 | 67% / 17% | 10,057 | 10.8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Dragonrune Greatsword | 163.8 | 134.9 – 187.3 | 0.34 | 82% / 24% | 13,916 | 15 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Dragonrune Greatsword | 155.3 | 127.5 – 178 | 0.42 | 47% / 88% | 90,205 | 97.2 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Dragonrune Greatsword | 128.1 | 104.9 – 146.2 | 0.43 | 68% / 15% | 12,140 | 13.1 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Dragonrune Greatsword | 105.8 | 86.2 – 121.1 | 0.61 | 77% / 32% | 25,594 | 27.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Dragonrune Greatsword | 66.1 | 58.9 – 148.9 | 0.98 | 83% / 2% | 20,636 | 22.2 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Crush | Dragonrune Greatsword | 91.4 | 74.6 – 104.7 | 0.88 | 6% / 21% | 14,456 | 15.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Dragonrune Greatsword | 82.4 | 73.4 – 155.3 | 0.67 | 84% / 33% | 21,371 | 23 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Dragonrune Greatsword | 60.5 | 53.8 – 107.3 | 1.07 | 75% / 89% | 105,520 | 113.7 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Crush | Dragonrune Greatsword | 94.2 | 76.8 – 107.8 | 0.85 | 69% / 23% | 28,205 | 30.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Dragonrune Greatsword | 92.9 | 75.8 – 106.3 | 0.59 | 6% / 19% | 21,056 | 22.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Dragonrune Greatsword | 87.3 | 71.3 – 100 | 0.74 | 72% / 42% | 44,661 | 48.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Dragonrune Greatsword | 51.1 | 45.5 – 123.8 | 1.27 | 8% / 44% | 47,499 | 51.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Crush | Dragonrune Greatsword | 92.2 | 75.2 – 105.5 | 0.87 | 67% / 42% | 43,553 | 46.9 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Dragonrune Greatsword | 66.1 | 53.6 – 75.9 | 1.21 | 61% / 9% | 98,692 | 106.4 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Crush | Dragonrune Greatsword | 50 | 40.9 – 57.7 | 1.6 | 44% / 25% | 35,606 | 38.4 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Crush | Dragonrune Greatsword | 25.6 | 22.7 – 87.2 | 2.54 | 68% / 27% | 32,647 | 35.2 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Dragonrune Greatsword | 82.5 | 67.3 – 94.5 | 0.97 | 73% / 24% | 28,584 | 30.8 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Dragonrune Greatsword | 58.6 | 47.6 – 67.5 | 1.36 | 59% / 9% | 108,835 | 117.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Crush | Dragonrune Greatsword | 56 | 45.6 – 64.4 | 1.43 | 55% / 25% | 32,728 | 35.3 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Dragonrune Greatsword | 51.1 | 41.7 – 58.9 | 1.57 | 58% / 9% | 111,173 | 119.8 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Crush | Dragonrune Greatsword | 24 | 19.6 – 27.7 | 3.33 | 27% / 91% | 139,249 | 150.1 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Crush | Dragonrune Greatsword | 52 | 42.5 – 59.9 | 1.25 | 66% / 53% | 72,190 | 77.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Crush | Dragonrune Greatsword | 82.5 | 67.4 – 94.6 | 1.09 | 66% / 49% | 67,942 | 73.2 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Crush | Dragonrune Greatsword | 24.3 | 19.8 – 28 | 3.71 | 32% / 91% | 207,975 | 224.1 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Crush | Dragonrune Greatsword | 40.2 | 32.7 – 46.2 | 2.24 | 49% / 58% | 105,790 | 114 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Crush | Dragonrune Greatsword | 24 | 19.6 – 27.8 | 3.74 | 36% / 34% | 64,957 | 70 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Crush | Dragonrune Greatsword | 9.2 | 7.5 – 10.7 | 9.76 | 15% / 91% | 235,687 | 254 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Crush | Dragonrune Greatsword | 39.9 | 32.5 – 45.9 | 2.25 | 59% / 6% | 105,923 | 114.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Crush | Dragonrune Greatsword | 24.3 | 19.8 – 28.1 | 3.7 | 37% / 59% | 126,468 | 136.3 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 31 | 25.3 – 35.7 | 3.55 | 5% / 37% | 68,128 | 73.4 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Crush | Dragonrune Greatsword | 20.2 | 16.5 – 23.4 | 4.45 | 38% / 92% | 196,866 | 212.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Crush | Dragonrune Greatsword | 18.1 | 14.8 – 20.9 | 4.98 | 33% / 37% | 73,509 | 79.2 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 15.5 | 12.7 – 18 | 7.08 | 29% / 35% | 74,703 | 80.5 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Crush | Dragonrune Greatsword | 31.6 | 25.8 – 36.4 | 2.85 | 57% / 63% | 114,907 | 123.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 12.9 | 10.6 – 15 | 8.51 | 28% / 36% | 78,651 | 84.8 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 23.7 | 19.4 – 27.4 | 4.64 | 48% / 62% | 124,538 | 134.2 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 14.7 | 12 – 16.9 | 7.5 | 35% / 92% | 219,465 | 236.5 |  | 0.03 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Block | Dragonrune Greatsword | 464.5 | 348.3 – 588.6 | 0.03 | 94% / 1% | 8 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Dragonrune Greatsword | 465.8 | 349.3 – 590.8 | 0.03 | 94% / 1% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Dragonrune Greatsword | 466 | 349.4 – 593.7 | 0.03 | 93% / 17% | 252 | 0.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Dragonrune Greatsword | 440 | 331.4 – 553.7 | 0.03 | 93% / 2% | 28 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Dragonrune Greatsword | 450.2 | 337.9 – 569 | 0.03 | 93% / 2% | 12 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Dragonrune Greatsword | 430.4 | 326.8 – 539.3 | 0.04 | 92% / 2% | 34 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Dragonrune Greatsword | 414.3 | 315.5 – 513.7 | 0.04 | 91% / 35% | 1,299 | 1.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Dragonrune Greatsword | 430.6 | 327 – 539.5 | 0.06 | 91% / 3% | 118 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Dragonrune Greatsword | 409.9 | 312.4 – 508.5 | 0.04 | 9% / 3% | 67 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Dragonrune Greatsword | 427.5 | 324.9 – 534.8 | 0.06 | 92% / 5% | 128 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Dragonrune Greatsword | 396.3 | 302.4 – 487.8 | 0.04 | 9% / 3% | 142 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Dragonrune Greatsword | 392.6 | 300.2 – 487.6 | 0.06 | 87% / 61% | 4,424 | 4.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Dragonrune Greatsword | 325.9 | 254.3 – 392.9 | 0.05 | 84% / 68% | 8,344 | 9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Dragonrune Greatsword | 381.5 | 292.2 – 469.1 | 0.07 | 89% / 9% | 845 | 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Dragonrune Greatsword | 347.5 | 268.2 – 421.7 | 0.13 | 88% / 8% | 1,318 | 1.4 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Dragonrune Greatsword | 374.9 | 288.2 – 459 | 0.09 | 89% / 7% | 1,021 | 1.1 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Dragonrune Greatsword | 297.2 | 236.8 – 352.9 | 0.15 | 86% / 11% | 2,578 | 2.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Dragonrune Greatsword | 250.7 | 202.1 – 294.8 | 0.18 | 77% / 78% | 18,688 | 20.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Dragonrune Greatsword | 289.5 | 231.9 – 343.2 | 0.09 | 77% / 78% | 21,883 | 23.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Dragonrune Greatsword | 356.5 | 275.5 – 435.8 | 0.1 | 86% / 13% | 2,040 | 2.2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Dragonrune Greatsword | 263.5 | 211.3 – 308.8 | 0.17 | 85% / 15% | 4,772 | 5.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Dragonrune Greatsword | 257.6 | 206.9 – 301.1 | 0.17 | 85% / 15% | 3,597 | 3.9 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Dragonrune Greatsword | 269.1 | 214.7 – 317.3 | 0.13 | 73% / 81% | 25,792 | 27.8 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Dragonrune Greatsword | 228.1 | 186.3 – 264.2 | 0.2 | 84% / 11% | 5,350 | 5.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Dragonrune Greatsword | 230.1 | 187.7 – 267.3 | 0.15 | 79% / 11% | 3,709 | 4 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Dragonrune Greatsword | 190.6 | 156.7 – 218.9 | 0.24 | 74% / 12% | 5,710 | 6.2 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Dragonrune Greatsword | 131.3 | 107.6 – 149.8 | 0.34 | 56% / 85% | 70,401 | 75.9 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Dragonrune Greatsword | 142.8 | 117.3 – 163.4 | 0.46 | 79% / 23% | 11,204 | 12.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Dragonrune Greatsword | 202.1 | 165.7 – 233.2 | 0.17 | 75% / 12% | 5,563 | 6 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Dragonrune Greatsword | 130.3 | 106.7 – 148.7 | 0.34 | 58% / 86% | 40,458 | 43.6 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Dragonrune Greatsword | 169.7 | 140 – 193.9 | 0.27 | 79% / 26% | 14,144 | 15.2 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Dragonrune Greatsword | 165.5 | 136.4 – 189.3 | 0.33 | 72% / 13% | 6,660 | 7.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Dragonrune Greatsword | 81.6 | 66.6 – 93.7 | 0.8 | 56% / 16% | 9,925 | 10.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Dragonrune Greatsword | 162.5 | 133.8 – 185.9 | 0.34 | 81% / 23% | 13,528 | 14.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Dragonrune Greatsword | 137.3 | 112.7 – 157.2 | 0.47 | 41% / 88% | 91,958 | 99.1 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Dragonrune Greatsword | 128.1 | 105 – 146.2 | 0.43 | 68% / 15% | 11,782 | 12.7 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Dragonrune Greatsword | 100.1 | 81.3 – 114.7 | 0.65 | 73% / 32% | 25,001 | 26.9 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Dragonrune Greatsword | 59.5 | 53 – 135.5 | 1.09 | 74% / 2% | 20,173 | 21.7 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Block | Dragonrune Greatsword | 71.3 | 58 – 81.8 | 1.12 | 46% / 2% | 14,348 | 15.5 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Block | Dragonrune Greatsword | 80.3 | 71.5 – 151.3 | 0.69 | 82% / 32% | 20,791 | 22.4 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Dragonrune Greatsword | 47.9 | 42.6 – 86 | 1.36 | 58% / 89% | 106,769 | 115.1 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Dragonrune Greatsword | 97.8 | 79.5 – 111.9 | 0.82 | 72% / 23% | 27,266 | 29.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Dragonrune Greatsword | 93 | 75.9 – 106.4 | 0.59 | 6% / 19% | 20,434 | 22 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Dragonrune Greatsword | 80.5 | 65.7 – 92.4 | 0.81 | 66% / 41% | 43,678 | 47.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Dragonrune Greatsword | 49 | 43.6 – 118.9 | 1.33 | 77% / 42% | 46,205 | 49.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Block | Dragonrune Greatsword | 96.1 | 78.3 – 110 | 0.83 | 7% / 41% | 42,085 | 45.4 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Block | Dragonrune Greatsword | 38.9 | 31.7 – 44.7 | 2.06 | 35% / 9% | 101,454 | 109.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Block | Dragonrune Greatsword | 50.2 | 41 – 57.9 | 1.59 | 44% / 24% | 34,551 | 37.2 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Block | Dragonrune Greatsword | 21.8 | 19.3 – 74.8 | 2.98 | 57% / 26% | 31,813 | 34.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Block | Dragonrune Greatsword | 62.5 | 50.7 – 71.9 | 1.28 | 54% / 23% | 28,359 | 30.6 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Block | Dragonrune Greatsword | 33.6 | 27.4 – 38.7 | 2.38 | 33% / 9% | 111,602 | 120.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Block | Dragonrune Greatsword | 41.4 | 33.8 – 47.7 | 1.93 | 4% / 24% | 32,266 | 34.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Block | Dragonrune Greatsword | 28.9 | 23.5 – 33.2 | 2.77 | 32% / 9% | 113,652 | 122.5 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Block | Dragonrune Greatsword | 20.8 | 17 – 24 | 3.85 | 23% / 91% | 139,538 | 150.4 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Block | Dragonrune Greatsword | 46 | 37.5 – 53 | 1.41 | 58% / 52% | 70,911 | 76.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Block | Dragonrune Greatsword | 80.5 | 65.7 – 92.4 | 1.12 | 64% / 48% | 66,212 | 71.4 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Block | Dragonrune Greatsword | 12.2 | 10 – 14.1 | 7.37 | 16% / 91% | 210,343 | 226.7 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Block | Dragonrune Greatsword | 31.4 | 25.6 – 36.1 | 2.87 | 38% / 57% | 104,704 | 112.8 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Block | Dragonrune Greatsword | 17 | 13.9 – 19.7 | 5.29 | 25% / 33% | 63,510 | 68.5 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Block | Dragonrune Greatsword | 8 | 6.5 – 9.2 | 11.32 | 13% / 91% | 235,744 | 254.1 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Block | Dragonrune Greatsword | 33.4 | 27.2 – 38.5 | 2.69 | 49% / 59% | 104,829 | 113 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Block | Dragonrune Greatsword | 27.9 | 22.7 – 32.1 | 3.23 | 42% / 58% | 123,699 | 133.3 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Block | Dragonrune Greatsword | 34.2 | 27.9 – 39.4 | 3.22 | 56% / 36% | 65,901 | 71 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Block | Dragonrune Greatsword | 10.3 | 8.4 – 12 | 8.7 | 19% / 91% | 198,691 | 214.1 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Block | Dragonrune Greatsword | 12.8 | 10.4 – 14.8 | 7.06 | 23% / 36% | 71,741 | 77.3 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Block | Dragonrune Greatsword | 15.6 | 12.7 – 18 | 7.05 | 29% / 34% | 72,502 | 78.1 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Block | Dragonrune Greatsword | 25.9 | 21.1 – 29.9 | 3.48 | 46% / 62% | 113,800 | 122.7 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Block | Dragonrune Greatsword | 13 | 10.6 – 15 | 8.47 | 28% / 35% | 76,334 | 82.3 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Block | Dragonrune Greatsword | 26.5 | 21.6 – 30.6 | 4.15 | 54% / 61% | 122,218 | 131.7 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Block | Dragonrune Greatsword | 7.5 | 6.1 – 8.6 | 14.76 | 18% / 92% | 220,893 | 238.1 |  | 0.03 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Accurate | Black Dragon Bow | 493 | 364.9 – 636.4 | 0.03 | 93% / 2% | 20 | 0 | 597 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Black Dragon Bow | 496.9 | 367 – 643 | 0.03 | 93% / 2% | 16 | 0 | 592 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Black Dragon Bow | 497.5 | 367.3 – 644.1 | 0.03 | 93% / 2% | 7 | 0 | 591 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Black Dragon Bow | 465.9 | 349.4 – 593.7 | 0.03 | 93% / 3% | 65 | 0.1 | 630 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Black Dragon Bow | 472.8 | 354.1 – 604.5 | 0.03 | 93% / 3% | 34 | 0 | 622 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Black Dragon Bow | 437.8 | 330 – 549.8 | 0.03 | 93% / 4% | 83 | 0.1 | 664 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Black Dragon Bow | 453.2 | 339.6 – 574 | 0.03 | 92% / 3% | 43 | 0.1 | 646 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Black Dragon Bow | 441.5 | 333.2 – 558.7 | 0.06 | 89% / 5% | 245 | 0.3 | 660 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Black Dragon Bow | 417.9 | 318.1 – 518.6 | 0.04 | 92% / 5% | 160 | 0.2 | 689 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Black Dragon Bow | 436.7 | 330.6 – 551 | 0.06 | 89% / 7% | 312 | 0.3 | 666 Spectre Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Black Dragon Bow | 401.4 | 306.4 – 497.4 | 0.04 | 88% / 6% | 325 | 0.3 | 709 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Black Dragon Bow | 429.2 | 326.1 – 538.6 | 0.06 | 9% / 6% | 174 | 0.2 | 675 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Black Dragon Bow | 366.8 | 283.8 – 447.1 | 0.04 | 89% / 7% | 453 | 0.5 | 751 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Black Dragon Bow | 378.1 | 291.7 – 466.2 | 0.07 | 85% / 14% | 2,069 | 2.2 | 738 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Black Dragon Bow | 316.4 | 248.6 – 379.5 | 0.14 | 81% / 13% | 3,156 | 3.4 | 813 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Black Dragon Bow | 357.2 | 276 – 436.9 | 0.1 | 86% / 11% | 2,346 | 2.5 | 763 Spectre Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Black Dragon Bow | 240.9 | 195.3 – 281.8 | 0.19 | 75% / 17% | 5,762 | 6.2 | 905 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Black Dragon Bow | 299.1 | 237.9 – 355.2 | 0.15 | 85% / 11% | 1,642 | 1.8 | 834 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Black Dragon Bow | 334.9 | 259.7 – 405.8 | 0.07 | 85% / 11% | 1,923 | 2.1 | 790 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Black Dragon Bow | 319.4 | 250.4 – 383.6 | 0.11 | 75% / 18% | 4,242 | 4.6 | 809 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Black Dragon Bow | 229.7 | 187.4 – 266.8 | 0.2 | 78% / 23% | 10,492 | 11.3 | 919 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Black Dragon Bow | 217.4 | 178.2 – 252 | 0.21 | 76% / 23% | 7,400 | 8 | 934 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Black Dragon Bow | 330.1 | 256.9 – 398.9 | 0.11 | 83% / 14% | 2,953 | 3.2 | 796 Spectre Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Black Dragon Bow | 188.7 | 155.1 – 216.5 | 0.24 | 76% / 18% | 11,722 | 12.6 | 969 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Black Dragon Bow | 196.5 | 161.7 – 226.3 | 0.18 | 72% / 17% | 7,118 | 7.7 | 960 Spectre Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Black Dragon Bow | 152.1 | 124.8 – 174 | 0.3 | 64% / 19% | 12,047 | 13 | 1,014 Spectre Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Black Dragon Bow | 188.4 | 154.8 – 216.1 | 0.24 | 77% / 22% | 12,428 | 13.4 | 970 Spectre Arrows | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Black Dragon Bow | 108.5 | 88.5 – 124.2 | 0.6 | 67% / 37% | 22,661 | 24.4 | 1,067 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Black Dragon Bow | 165.5 | 136.3 – 189.2 | 0.21 | 67% / 2% | 11,576 | 12.5 | 998 Spectre Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Black Dragon Bow | 178.2 | 147.3 – 203.7 | 0.25 | 76% / 22% | 7,281 | 7.8 | 982 Spectre Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Black Dragon Bow | 118.2 | 96.4 – 135.1 | 0.38 | 59% / 39% | 26,624 | 28.7 | 1,055 Spectre Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Black Dragon Bow | 126.1 | 103.2 – 144 | 0.44 | 62% / 22% | 13,673 | 14.7 | 1,046 Spectre Arrows | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Black Dragon Bow | 88.3 | 72.2 – 101.2 | 0.74 | 73% / 28% | 20,071 | 21.6 | 1,092 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Black Dragon Bow | 123.9 | 101.3 – 141.5 | 0.44 | 67% / 34% | 25,473 | 27.4 | 1,048 Spectre Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Black Dragon Bow | 232.9 | 189.5 – 271 | 0.28 | 7% / 3% | 21,887 | 23.6 | 915 Spectre Arrows | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Black Dragon Bow | 92.3 | 75.3 – 105.6 | 0.6 | 56% / 25% | 23,757 | 25.6 | 1,087 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Black Dragon Bow | 70 | 56.9 – 80.4 | 0.93 | 57% / 5% | 48,290 | 52 | 1,114 Spectre Arrows | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Black Dragon Bow | 26.9 | 23.9 – 105.2 | 2.41 | 65% / 3% | 36,495 | 39.3 | 1,167 Spectre Arrows | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Black Dragon Bow | 86.8 | 70.9 – 99.5 | 0.92 | 68% / 35% | 28,132 | 30.3 | 1,094 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Accurate | Black Dragon Bow | 45 | 40 – 121.1 | 1.22 | 73% / 5% | 39,722 | 42.8 | 1,145 Spectre Arrows | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Black Dragon Bow | 64.3 | 57.3 – 118.7 | 1.01 | 75% / 35% | 33,881 | 36.5 | 1,121 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Black Dragon Bow | 63.3 | 51.4 – 72.7 | 1.26 | 54% / 39% | 54,974 | 59.2 | 1,123 Spectre Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Black Dragon Bow | 60.6 | 49.2 – 69.7 | 0.91 | 45% / 31% | 40,254 | 43.4 | 1,126 Spectre Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Black Dragon Bow | 48 | 39.2 – 55.4 | 1.35 | 45% / 6% | 76,760 | 82.7 | 1,141 Spectre Arrows | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Black Dragon Bow | 20.8 | 18.4 – 87.7 | 3.13 | 65% / 61% | 79,194 | 85.3 | 1,175 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Accurate | Black Dragon Bow | 48.7 | 39.8 – 56.2 | 1.64 | 4% / 57% | 71,800 | 77.4 | 1,140 Spectre Arrows | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Accurate | Black Dragon Bow | 74.2 | 60.4 – 85.2 | 1.08 | 63% / 38% | 34,510 | 37.2 | 1,109 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Accurate | Black Dragon Bow | 29.2 | 23.8 – 33.7 | 2.74 | 31% / 4% | 66,508 | 71.7 | 1,164 Spectre Arrows | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Black Dragon Bow | 9.1 | 8 – 79.7 | 7.16 | 73% / 46% | 63,073 | 68 | 1,189 Spectre Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Accurate | Black Dragon Bow | 37.8 | 30.7 – 43.4 | 2.12 | 38% / 35% | 49,807 | 53.7 | 1,154 Spectre Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Accurate | Black Dragon Bow | 66.6 | 54.1 – 76.5 | 1.2 | 62% / 39% | 39,841 | 42.9 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Black Dragon Bow | 54.2 | 44.2 – 62.4 | 1.48 | 64% / 42% | 62,149 | 67 | 1,134 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Accurate | Black Dragon Bow | 59.5 | 48.4 – 68.5 | 1.34 | 61% / 4% | 41,952 | 45.2 | 1,127 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Accurate | Black Dragon Bow | 52 | 42.4 – 59.9 | 1.54 | 53% / 5% | 62,663 | 67.5 | 1,136 Spectre Arrows | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Accurate | Black Dragon Bow | 23.7 | 19.3 – 27.3 | 2.75 | 35% / 67% | 107,658 | 116 | 1,171 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Accurate | Black Dragon Bow | 68.1 | 55.3 – 78.2 | 1.32 | 63% / 64% | 100,551 | 108.4 | 1,117 Spectre Arrows | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Accurate | Black Dragon Bow | 51.3 | 41.9 – 59.1 | 1.75 | 63% / 51% | 96,806 | 104.3 | 1,137 Spectre Arrows | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Accurate | Black Dragon Bow | 32.4 | 26.4 – 37.3 | 2.78 | 47% / 71% | 146,622 | 158 | 1,160 Spectre Arrows | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Accurate | Black Dragon Bow | 26.3 | 21.5 – 30.3 | 3.42 | 48% / 56% | 117,247 | 126.4 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Accurate | Black Dragon Bow | 39.5 | 32.2 – 45.5 | 2.28 | 59% / 57% | 123,469 | 133.1 | 1,152 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Accurate | Black Dragon Bow | 16.4 | 13.4 – 19 | 5.49 | 28% / 72% | 145,268 | 156.6 | 1,180 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Accurate | Black Dragon Bow | 21 | 17.2 – 24.3 | 4.28 | 38% / 7% | 167,468 | 180.5 | 1,174 Spectre Arrows | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Accurate | Black Dragon Bow | 16.2 | 13.2 – 18.7 | 6.81 | 31% / 58% | 120,140 | 129.5 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Accurate | Black Dragon Bow | 25.1 | 20.5 – 29 | 3.58 | 42% / 58% | 107,328 | 115.7 | 1,169 Spectre Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Accurate | Black Dragon Bow | 19.9 | 16.3 – 23 | 4.52 | 44% / 59% | 128,863 | 138.9 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Accurate | Black Dragon Bow | 8.9 | 7.3 – 10.3 | 12.3 | 2% / 55% | 130,858 | 141 | 1,189 Spectre Arrows | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Accurate | Black Dragon Bow | 12.6 | 10.3 – 14.6 | 7.16 | 26% / 74% | 153,931 | 165.9 | 1,185 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Accurate | Black Dragon Bow | 7.5 | 6.1 – 8.6 | 14.74 | 2% / 56% | 136,328 | 146.9 | 1,191 Spectre Arrows | 0.02 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Accurate | Black Dragon Bow | 9.7 | 7.9 – 11.2 | 11.34 | 23% / 72% | 162,280 | 174.9 | 1,188 Spectre Arrows | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Accurate | Black Dragon Bow | 18.2 | 14.9 – 21 | 6.04 | 39% / 6% | 125,742 | 135.5 | 1,178 Spectre Arrows | 0 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 461.6 | 346.1 – 586.1 | 0.03 | 93% / 2% | 21 | 0 | 529 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 460.6 | 345.3 – 584.4 | 0.03 | 93% / 2% | 17 | 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 463.7 | 347.7 – 589.6 | 0.03 | 93% / 2% | 8 | 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 434.8 | 328.8 – 545.5 | 0.04 | 92% / 3% | 69 | 0.1 | 557 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 434.1 | 328.4 – 544.5 | 0.04 | 92% / 3% | 36 | 0 | 558 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 419.4 | 319.2 – 521.2 | 0.04 | 92% / 4% | 86 | 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 422.2 | 321.1 – 525.9 | 0.04 | 92% / 3% | 46 | 0.1 | 570 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Griffin 2H Crossbow | 418.4 | 318.5 – 520.6 | 0.06 | 91% / 5% | 255 | 0.3 | 574 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 397.8 | 303.6 – 490.2 | 0.04 | 9% / 5% | 166 | 0.2 | 594 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Griffin 2H Crossbow | 405.6 | 309.4 – 504.9 | 0.06 | 88% / 7% | 330 | 0.4 | 587 Jadestone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 386.9 | 295.4 – 474 | 0.04 | 9% / 6% | 334 | 0.4 | 606 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Griffin 2H Crossbow | 404.4 | 308.5 – 500.4 | 0.06 | 91% / 6% | 182 | 0.2 | 588 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Griffin 2H Crossbow | 363.2 | 280.8 – 444.3 | 0.04 | 88% / 7% | 455 | 0.5 | 630 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Griffin 2H Crossbow | 368.8 | 285.4 – 455.2 | 0.07 | 85% / 14% | 2,100 | 2.3 | 624 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Griffin 2H Crossbow | 305.1 | 241.6 – 364.1 | 0.15 | 77% / 13% | 3,210 | 3.5 | 689 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Griffin 2H Crossbow | 343.6 | 265 – 418.4 | 0.1 | 82% / 11% | 2,398 | 2.6 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Griffin 2H Crossbow | 277.2 | 221 – 327.6 | 0.16 | 8% / 17% | 5,480 | 5.9 | 717 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Griffin 2H Crossbow | 313.9 | 247.1 – 376.2 | 0.14 | 87% / 11% | 1,606 | 1.7 | 680 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Griffin 2H Crossbow | 346 | 267 – 420.6 | 0.07 | 87% / 11% | 1,890 | 2 | 647 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Griffin 2H Crossbow | 341.3 | 263.5 – 415.2 | 0.1 | 79% / 18% | 4,102 | 4.4 | 652 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Griffin 2H Crossbow | 234 | 190.3 – 272.5 | 0.19 | 77% / 23% | 10,432 | 11.2 | 761 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Griffin 2H Crossbow | 214.7 | 175.9 – 248.8 | 0.21 | 71% / 23% | 7,426 | 8 | 781 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Griffin 2H Crossbow | 343 | 264.6 – 417.6 | 0.1 | 85% / 14% | 2,894 | 3.1 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Griffin 2H Crossbow | 178.9 | 147.8 – 204.5 | 0.25 | 68% / 18% | 11,868 | 12.8 | 818 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Griffin 2H Crossbow | 222.6 | 182.2 – 258 | 0.16 | 81% / 17% | 6,882 | 7.4 | 773 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Griffin 2H Crossbow | 180.7 | 149.2 – 206.8 | 0.25 | 74% / 19% | 11,631 | 12.5 | 816 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Griffin 2H Crossbow | 192.9 | 158.7 – 221.7 | 0.23 | 73% / 22% | 12,357 | 13.3 | 803 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Griffin 2H Crossbow | 114.1 | 93 – 130.5 | 0.57 | 65% / 37% | 22,516 | 24.3 | 884 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Griffin 2H Crossbow | 194.1 | 159.8 – 223.2 | 0.18 | 76% / 2% | 11,170 | 12 | 802 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Griffin 2H Crossbow | 197.4 | 162.3 – 227.4 | 0.23 | 81% / 22% | 7,107 | 7.7 | 799 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Griffin 2H Crossbow | 140.3 | 115.2 – 160.5 | 0.32 | 68% / 39% | 25,943 | 28 | 857 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Griffin 2H Crossbow | 157.8 | 129.7 – 180.7 | 0.35 | 73% / 22% | 13,166 | 14.2 | 839 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Griffin 2H Crossbow | 78.1 | 63.7 – 89.6 | 0.83 | 58% / 28% | 20,301 | 21.9 | 920 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Griffin 2H Crossbow | 118.1 | 96.3 – 135 | 0.47 | 59% / 34% | 25,645 | 27.6 | 880 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Griffin 2H Crossbow | 237.8 | 192.8 – 277.6 | 0.27 | 65% / 3% | 21,744 | 23.4 | 758 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Griffin 2H Crossbow | 122.1 | 99.8 – 139.5 | 0.45 | 69% / 25% | 22,959 | 24.7 | 876 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Griffin 2H Crossbow | 72.1 | 58.7 – 82.8 | 0.9 | 54% / 5% | 48,175 | 51.9 | 926 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Griffin 2H Crossbow | 53.4 | 47.6 – 132.5 | 1.22 | 76% / 3% | 35,484 | 38.2 | 946 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 70.8 | 57.6 – 81.3 | 1.13 | 48% / 35% | 28,635 | 30.9 | 928 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Powerful | Griffin 2H Crossbow | 66.6 | 59.3 – 131.7 | 0.83 | 72% / 5% | 38,809 | 41.8 | 932 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Griffin 2H Crossbow | 85.2 | 75.9 – 137.2 | 0.76 | 79% / 35% | 33,108 | 35.7 | 913 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 47.9 | 39.1 – 55.3 | 1.67 | 36% / 39% | 55,895 | 60.2 | 951 Jadestone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Griffin 2H Crossbow | 87.6 | 71.6 – 100.3 | 0.63 | 62% / 31% | 39,073 | 42.1 | 911 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Griffin 2H Crossbow | 48.5 | 39.6 – 55.9 | 1.34 | 41% / 6% | 76,726 | 82.7 | 951 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Griffin 2H Crossbow | 36.1 | 32 – 94.3 | 1.8 | 63% / 61% | 77,933 | 84 | 963 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 67.9 | 55.2 – 78 | 1.18 | 52% / 57% | 70,320 | 75.8 | 931 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 91.9 | 75 – 105.2 | 0.87 | 72% / 38% | 33,835 | 36.5 | 906 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 49.2 | 40.2 – 56.8 | 1.63 | 48% / 4% | 65,113 | 70.2 | 950 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Griffin 2H Crossbow | 18.9 | 16.7 – 70.7 | 3.45 | 59% / 46% | 62,437 | 67.3 | 981 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 63.7 | 51.7 – 73.2 | 1.26 | 6% / 35% | 48,438 | 52.2 | 935 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 80.6 | 65.8 – 92.5 | 0.99 | 71% / 39% | 39,233 | 42.3 | 918 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 40.3 | 32.8 – 46.4 | 1.99 | 42% / 42% | 63,084 | 68 | 959 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 73.5 | 59.8 – 84.4 | 1.09 | 7% / 4% | 41,315 | 44.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Powerful | Griffin 2H Crossbow | 47.6 | 38.9 – 54.9 | 1.68 | 44% / 5% | 62,958 | 67.8 | 952 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Powerful | Griffin 2H Crossbow | 24 | 19.6 – 27.7 | 2.71 | 32% / 67% | 107,622 | 116 | 976 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 65 | 52.8 – 74.7 | 1.38 | 54% / 64% | 100,890 | 108.7 | 934 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 62.7 | 50.8 – 72 | 1.44 | 71% / 51% | 95,621 | 103.1 | 936 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 32.3 | 26.4 – 37.2 | 2.78 | 43% / 71% | 146,632 | 158 | 967 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 16.6 | 13.6 – 19.2 | 5.41 | 27% / 56% | 118,435 | 127.6 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 38.8 | 31.6 – 44.6 | 2.32 | 53% / 57% | 123,562 | 133.2 | 960 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 16.5 | 13.5 – 19.1 | 5.45 | 26% / 72% | 145,251 | 156.5 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 43.5 | 35.5 – 50.2 | 2.07 | 73% / 7% | 163,538 | 176.2 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 11.7 | 9.5 – 13.5 | 9.43 | 2% / 58% | 120,700 | 130.1 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 37 | 30.1 – 42.6 | 2.43 | 57% / 58% | 105,992 | 114.2 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 12.5 | 10.2 – 14.5 | 7.18 | 25% / 59% | 129,855 | 139.9 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 15.4 | 12.6 – 17.8 | 7.13 | 31% / 55% | 129,984 | 140.1 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 12.6 | 10.3 – 14.6 | 7.12 | 24% / 74% | 153,920 | 165.9 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 12.7 | 10.4 – 14.7 | 8.64 | 31% / 56% | 135,590 | 146.1 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 14.3 | 11.7 – 16.6 | 7.67 | 31% / 72% | 161,505 | 174.1 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 27.5 | 22.4 – 31.7 | 4 | 54% / 6% | 124,530 | 134.2 | 972 Jadestone Bolts | 0 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 461.5 | 346 – 586.1 | 0.03 | 93% / 2% | 20 | 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 459.6 | 344.5 – 583.8 | 0.03 | 93% / 2% | 17 | 0 | 532 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 463.6 | 347.6 – 589.6 | 0.03 | 93% / 1% | 8 | 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 434.6 | 328.8 – 545.5 | 0.04 | 92% / 3% | 67 | 0.1 | 557 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 434.2 | 328.4 – 544.5 | 0.04 | 92% / 3% | 35 | 0 | 557 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 419.9 | 319.5 – 521.9 | 0.04 | 92% / 3% | 83 | 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 420.3 | 319.8 – 522.6 | 0.04 | 92% / 3% | 45 | 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Griffin 2H Crossbow | 412 | 313.9 – 513 | 0.06 | 89% / 5% | 250 | 0.3 | 580 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 398.8 | 304.3 – 491.8 | 0.04 | 91% / 5% | 161 | 0.2 | 594 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Griffin 2H Crossbow | 407 | 310.3 – 504.9 | 0.06 | 88% / 7% | 319 | 0.3 | 585 Jadestone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 379.9 | 292.8 – 468.3 | 0.04 | 87% / 6% | 328 | 0.3 | 613 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Griffin 2H Crossbow | 399.5 | 304.8 – 493.7 | 0.06 | 89% / 6% | 178 | 0.2 | 593 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Griffin 2H Crossbow | 363.8 | 281.3 – 444.7 | 0.04 | 88% / 7% | 442 | 0.5 | 629 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Griffin 2H Crossbow | 372.1 | 287.8 – 457.6 | 0.07 | 86% / 14% | 2,028 | 2.2 | 621 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 309.9 | 244.6 – 370.7 | 0.14 | 79% / 12% | 3,093 | 3.3 | 684 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Griffin 2H Crossbow | 343.9 | 265.2 – 418.8 | 0.1 | 82% / 11% | 2,326 | 2.5 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 251.9 | 202.9 – 296.1 | 0.18 | 7% / 16% | 5,510 | 5.9 | 743 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 302.3 | 239.9 – 359.7 | 0.15 | 82% / 11% | 1,586 | 1.7 | 692 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Griffin 2H Crossbow | 333.8 | 259.1 – 404.3 | 0.07 | 82% / 11% | 1,869 | 2 | 660 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Griffin 2H Crossbow | 312.8 | 246.4 – 374.5 | 0.11 | 7% / 18% | 4,159 | 4.5 | 681 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 239.7 | 194.2 – 280.2 | 0.19 | 79% / 23% | 10,047 | 10.8 | 756 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 220.7 | 180.8 – 255.8 | 0.2 | 73% / 22% | 7,152 | 7.7 | 775 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Griffin 2H Crossbow | 328.2 | 255.7 – 396.2 | 0.11 | 8% / 14% | 2,874 | 3.1 | 666 Jadestone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 179.7 | 148.4 – 205.5 | 0.25 | 68% / 18% | 11,507 | 12.4 | 817 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Griffin 2H Crossbow | 196.3 | 161.5 – 225.9 | 0.18 | 69% / 16% | 6,911 | 7.5 | 800 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 147.9 | 121.4 – 169.2 | 0.3 | 59% / 19% | 11,752 | 12.7 | 849 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 196.3 | 161.5 – 226 | 0.23 | 75% / 21% | 11,942 | 12.9 | 800 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 120.8 | 98.6 – 138.1 | 0.54 | 7% / 36% | 21,684 | 23.4 | 877 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Griffin 2H Crossbow | 163.7 | 134.8 – 187.2 | 0.21 | 62% / 19% | 11,260 | 12.1 | 833 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 177.8 | 147.1 – 203.2 | 0.25 | 71% / 21% | 7,070 | 7.6 | 819 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Griffin 2H Crossbow | 107.4 | 87.6 – 123 | 0.42 | 5% / 37% | 26,163 | 28.2 | 890 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Griffin 2H Crossbow | 125.3 | 102.5 – 143.1 | 0.44 | 56% / 21% | 13,283 | 14.3 | 872 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 85 | 69.4 – 97.4 | 0.76 | 63% / 27% | 19,552 | 21.1 | 913 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Griffin 2H Crossbow | 124.8 | 102 – 142.5 | 0.44 | 63% / 33% | 24,698 | 26.6 | 873 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 245 | 198.2 – 287.4 | 0.27 | 68% / 29% | 20,900 | 22.5 | 750 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Griffin 2H Crossbow | 89.4 | 73.1 – 102.5 | 0.61 | 49% / 24% | 23,132 | 24.9 | 909 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 80 | 65.3 – 91.8 | 0.81 | 6% / 48% | 46,448 | 50.1 | 918 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 43.3 | 38.5 – 108.2 | 1.5 | 61% / 29% | 34,813 | 37.5 | 956 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 80.7 | 65.9 – 92.6 | 0.99 | 56% / 34% | 27,491 | 29.6 | 918 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Griffin 2H Crossbow | 68.9 | 61.4 – 136.1 | 0.8 | 75% / 49% | 37,674 | 40.6 | 930 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 75.9 | 67.6 – 122.6 | 0.86 | 7% / 34% | 32,468 | 35 | 923 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 48.8 | 39.9 – 56.3 | 1.64 | 37% / 38% | 54,199 | 58.4 | 950 Jadestone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Griffin 2H Crossbow | 55.1 | 44.9 – 63.4 | 1 | 38% / 3% | 39,300 | 42.4 | 944 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 57.1 | 46.5 – 65.7 | 1.14 | 49% / 59% | 74,680 | 80.5 | 942 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 38.5 | 34.1 – 100.1 | 1.69 | 67% / 6% | 76,448 | 82.4 | 961 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 41.7 | 34 – 48 | 1.92 | 31% / 56% | 70,904 | 76.4 | 958 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 71.2 | 57.9 – 81.8 | 1.12 | 54% / 37% | 33,606 | 36.2 | 927 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 27.2 | 22.2 – 31.3 | 2.94 | 26% / 39% | 64,692 | 69.7 | 972 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 20.5 | 18.1 – 76.4 | 3.17 | 64% / 45% | 60,500 | 65.2 | 979 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 36.5 | 29.7 – 42 | 2.19 | 34% / 34% | 48,408 | 52.2 | 963 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 61 | 49.5 – 70.1 | 1.31 | 52% / 38% | 38,907 | 41.9 | 938 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 47.4 | 38.7 – 54.6 | 1.69 | 5% / 41% | 60,768 | 65.5 | 952 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 54.9 | 44.7 – 63.1 | 1.46 | 51% / 39% | 40,925 | 44.1 | 944 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Griffin 2H Crossbow | 52.5 | 42.9 – 60.5 | 1.52 | 49% / 48% | 60,895 | 65.6 | 946 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Griffin 2H Crossbow | 28.6 | 23.3 – 32.9 | 2.27 | 38% / 66% | 105,791 | 114 | 971 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 69.6 | 56.6 – 79.9 | 1.29 | 58% / 63% | 98,904 | 106.6 | 929 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 48.7 | 39.8 – 56.1 | 1.85 | 54% / 5% | 94,556 | 101.9 | 950 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 53.7 | 43.8 – 61.8 | 1.68 | 73% / 7% | 141,850 | 152.9 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 19.9 | 16.2 – 23 | 4.52 | 32% / 55% | 115,568 | 124.5 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 41.1 | 33.5 – 47.4 | 2.19 | 56% / 56% | 120,800 | 130.2 | 958 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 19.7 | 16.1 – 22.8 | 4.56 | 31% / 72% | 143,413 | 154.6 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 18.5 | 15.1 – 21.4 | 4.87 | 3% / 69% | 166,085 | 179 | 981 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Long-Range | Griffin 2H Crossbow | 11.9 | 9.7 – 13.8 | 9.22 | 21% / 57% | 118,346 | 127.5 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 21.1 | 17.2 – 24.4 | 4.26 | 32% / 57% | 105,685 | 113.9 | 978 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 15 | 12.3 – 17.4 | 5.99 | 3% / 58% | 127,119 | 137 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Long-Range | Griffin 2H Crossbow | 8.3 | 6.8 – 9.6 | 13.27 | 17% / 54% | 128,105 | 138.1 | 992 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 15.2 | 12.4 – 17.5 | 5.94 | 29% / 73% | 152,198 | 164 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Long-Range | Griffin 2H Crossbow | 6.8 | 5.5 – 7.9 | 16.12 | 16% / 55% | 133,587 | 144 | 993 Jadestone Bolts | 0.02 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Long-Range | Griffin 2H Crossbow | 8.4 | 6.8 – 9.7 | 13.1 | 18% / 71% | 160,943 | 173.5 | 991 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Long-Range | Griffin 2H Crossbow | 15.3 | 12.5 – 17.7 | 7.2 | 3% / 59% | 123,952 | 133.6 | 984 Jadestone Bolts | 0 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 477.4 | 356.6 – 609.4 | 0.03 | 94% / 2% | 6 | 0 | 5,040 Air Rune, 560 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 476.1 | 355.9 – 609.3 | 0.03 | 93% / 2% | 29 | 0 | 5,053 Air Rune, 562 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 473.8 | 354.7 – 605.9 | 0.03 | 93% / 1% | 14 | 0 | 5,076 Air Rune, 564 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 460.8 | 345.4 – 585.7 | 0.03 | 93% / 3% | 26 | 0 | 5,206 Air Rune, 578 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 445.6 | 335.3 – 563 | 0.03 | 92% / 3% | 59 | 0.1 | 5,358 Air Rune, 595 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 448.2 | 336.8 – 566.4 | 0.03 | 93% / 4% | 35 | 0 | 5,332 Air Rune, 592 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Spectre Staff + Fire Crush | 427.5 | 324.8 – 534.7 | 0.04 | 91% / 3% | 71 | 0.1 | 4,924 Fire Rune, 1,231 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Spectre Staff + Air Torrent | 442.2 | 333.2 – 557.5 | 0.06 | 92% / 5% | 115 | 0.1 | 5,393 Air Rune, 599 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 422.6 | 321.4 – 526.6 | 0.04 | 92% / 5% | 73 | 0.1 | 5,588 Air Rune, 621 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Spectre Staff + Water Crush | 403.2 | 307.6 – 504.6 | 0.06 | 85% / 8% | 522 | 0.6 | 5,140 Water Rune, 1,285 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Spectre Staff + Air Torrent | 413.5 | 315 – 514 | 0.04 | 9% / 6% | 155 | 0.2 | 5,680 Air Rune, 631 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Spectre Staff + Earth Crush | 408 | 311.1 – 510.1 | 0.06 | 87% / 5% | 266 | 0.3 | 5,097 Earth Rune, 1,274 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Spectre Staff + Water Crush | 334.7 | 259.6 – 405.6 | 0.04 | 84% / 7% | 638 | 0.7 | 5,749 Water Rune, 1,437 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Spectre Staff + Fire Crush | 338.7 | 261.9 – 411.3 | 0.07 | 78% / 16% | 3,309 | 3.6 | 5,714 Fire Rune, 1,429 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 262.6 | 210.9 – 308.2 | 0.17 | 67% / 14% | 5,059 | 5.5 | 6,391 Fire Rune, 1,598 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Spectre Staff + Earth Crush | 380.8 | 293.4 – 470.1 | 0.09 | 86% / 12% | 1,452 | 1.6 | 5,340 Earth Rune, 1,335 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 196.2 | 161.5 – 225.9 | 0.23 | 57% / 19% | 8,773 | 9.5 | 6,981 Fire Rune, 1,745 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 267.6 | 213.8 – 315.1 | 0.17 | 76% / 1% | 2,032 | 2.2 | 6,347 Fire Rune, 1,587 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Spectre Staff + Earth Crush | 306.4 | 242.4 – 365.8 | 0.08 | 76% / 1% | 2,376 | 2.6 | 6,002 Earth Rune, 1,500 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Spectre Staff + Air Torrent | 251.6 | 202.7 – 295.8 | 0.14 | 57% / 21% | 6,532 | 7 | 7,300 Air Rune, 811 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 184.2 | 151.8 – 211 | 0.24 | 63% / 27% | 15,485 | 16.7 | 7,088 Fire Rune, 1,772 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Spectre Staff + Air Torrent | 160.5 | 132 – 183.7 | 0.28 | 56% / 26% | 10,850 | 11.7 | 8,212 Air Rune, 912 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Spectre Staff + Air Torrent | 305.5 | 241.9 – 364.7 | 0.12 | 72% / 13% | 3,404 | 3.7 | 6,761 Air Rune, 751 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 219.6 | 180.1 – 254.5 | 0.2 | 77% / 2% | 8,522 | 9.2 | 6,774 Fire Rune, 1,694 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Spectre Staff + Fire Crush | 260.8 | 209.4 – 305.4 | 0.13 | 85% / 18% | 5,076 | 5.5 | 6,407 Fire Rune, 1,602 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Spectre Staff + Earth Crush | 200.1 | 164.2 – 230.7 | 0.23 | 74% / 21% | 8,979 | 9.7 | 6,947 Earth Rune, 1,737 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 136.2 | 111.7 – 155.8 | 0.33 | 54% / 2% | 14,245 | 15.3 | 7,516 Fire Rune, 1,879 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 68.1 | 55.3 – 78.2 | 0.95 | 42% / 43% | 31,451 | 33.9 | 8,121 Water Rune, 2,030 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Spectre Staff + Air Torrent | 222.8 | 182.3 – 258.2 | 0.16 | 76% / 21% | 8,730 | 9.4 | 7,588 Air Rune, 843 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Spectre Staff + Fire Crush | 135.3 | 111 – 154.7 | 0.33 | 57% / 2% | 8,197 | 8.8 | 7,524 Fire Rune, 1,881 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Spectre Staff + Air Torrent | 62.8 | 50.9 – 72.2 | 0.72 | 33% / 45% | 37,158 | 40 | 9,190 Air Rune, 1,021 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Spectre Staff + Air Torrent | 166.8 | 137.5 – 190.7 | 0.33 | 72% / 24% | 10,875 | 11.7 | 8,148 Air Rune, 905 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Spectre Staff + Air Torrent | 110.3 | 89.9 – 126.2 | 0.59 | 77% / 31% | 16,322 | 17.6 | 8,714 Air Rune, 968 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Spectre Staff + Air Torrent | 70.4 | 57.2 – 80.8 | 0.78 | 39% / 39% | 35,119 | 37.9 | 9,114 Air Rune, 1,013 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 141.5 | 116.2 – 161.9 | 0.46 | 38% / 27% | 25,560 | 27.6 | 7,468 Water Rune, 1,867 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Spectre Staff + Air Torrent | 131.5 | 107.7 – 150 | 0.42 | 68% / 28% | 19,446 | 21 | 8,502 Air Rune, 945 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 35.5 | 28.9 – 40.9 | 1.83 | 3% / 56% | 63,102 | 68 | 8,411 Water Rune, 2,103 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Spectre Staff + Air Torrent | 62.6 | 55.7 – 151.8 | 1.04 | 82% / 32% | 30,416 | 32.8 | 9,191 Air Rune, 1,021 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Spectre Staff + Air Torrent | 122 | 99.7 – 139.4 | 0.66 | 73% / 39% | 23,485 | 25.3 | 8,597 Air Rune, 955 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Spectre Staff + Air Torrent | 43.2 | 38.4 – 98.3 | 1.27 | 57% / 56% | 49,502 | 53.4 | 9,386 Air Rune, 1,043 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 50.7 | 45.2 – 90.6 | 1.28 | 57% / 32% | 34,984 | 37.7 | 8,276 Water Rune, 2,069 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Empowered | Spectre Staff + Fire Crush | 79 | 64.5 – 90.7 | 1.01 | 54% / 42% | 47,288 | 51 | 8,025 Fire Rune, 2,006 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Spectre Staff + Air Torrent | 93.5 | 76.3 – 107 | 0.59 | 61% / 34% | 34,418 | 37.1 | 8,882 Air Rune, 987 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 23.3 | 19 – 26.9 | 2.79 | 22% / 65% | 93,810 | 101.1 | 8,520 Water Rune, 2,130 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 13.4 | 11.9 – 55.6 | 4.85 | 41% / 66% | 94,403 | 101.7 | 8,608 Water Rune, 2,152 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Spectre Staff + Air Torrent | 25.8 | 21.1 – 29.8 | 3.1 | 2% / 62% | 88,264 | 95.1 | 9,560 Air Rune, 1,062 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Spectre Staff + Earth Crush | 40.4 | 32.9 – 46.5 | 1.98 | 34% / 34% | 35,907 | 38.7 | 8,368 Earth Rune, 2,092 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Empowered | Spectre Staff + Fire Crush | 53.6 | 43.7 – 61.7 | 1.49 | 46% / 44% | 58,527 | 63.1 | 8,250 Fire Rune, 2,063 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 30.8 | 27.3 – 104.2 | 2.11 | 77% / 5% | 55,408 | 59.7 | 8,453 Water Rune, 2,113 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Spectre Staff + Air Torrent | 79.9 | 65.2 – 91.7 | 1 | 71% / 39% | 42,788 | 46.1 | 9,018 Air Rune, 1,002 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Spectre Staff + Earth Crush | 35.1 | 28.6 – 40.4 | 2.28 | 33% / 36% | 41,235 | 44.4 | 8,415 Earth Rune, 2,104 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Spectre Staff + Air Torrent | 72.1 | 58.7 – 82.8 | 1.11 | 7% / 46% | 55,132 | 59.4 | 9,096 Air Rune, 1,011 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Spectre Staff + Earth Crush | 30.5 | 24.9 – 35.1 | 2.62 | 32% / 37% | 43,210 | 46.6 | 8,456 Earth Rune, 2,114 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Spectre Staff + Air Torrent | 22.9 | 18.6 – 26.4 | 3.5 | 22% / 45% | 64,853 | 69.9 | 9,590 Air Rune, 1,066 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Spectre Staff + Water Crush | 11.2 | 9.1 – 12.9 | 5.8 | 17% / 71% | 125,364 | 135.1 | 8,628 Water Rune, 2,157 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 16.6 | 13.6 – 19.2 | 5.41 | 15% / 68% | 122,896 | 132.4 | 8,579 Fire Rune, 2,145 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 15.7 | 12.8 – 18.2 | 5.73 | 19% / 46% | 100,328 | 108.1 | 8,587 Fire Rune, 2,147 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 11.6 | 9.5 – 13.4 | 7.76 | 17% / 74% | 169,832 | 183 | 8,624 Fire Rune, 2,156 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Empowered | Spectre Staff + Air Torrent | 38.6 | 31.4 – 44.4 | 2.33 | 57% / 59% | 103,852 | 111.9 | 9,432 Air Rune, 1,048 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 9.7 | 7.9 – 11.3 | 9.24 | 15% / 53% | 129,672 | 139.8 | 8,641 Fire Rune, 2,160 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 7.5 | 6.1 – 8.7 | 11.93 | 14% / 75% | 164,846 | 177.7 | 8,660 Water Rune, 2,165 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 7.7 | 6.2 – 8.9 | 11.73 | 14% / 73% | 192,238 | 207.2 | 8,659 Fire Rune, 2,165 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Empowered | Spectre Staff + Fire Crush | 20.4 | 16.7 – 23.6 | 5.39 | 31% / 61% | 107,124 | 115.5 | 8,546 Fire Rune, 2,136 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 10.8 | 8.8 – 12.5 | 8.3 | 19% / 54% | 110,372 | 119 | 8,631 Water Rune, 2,158 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 31.3 | 25.5 – 36 | 2.88 | 54% / 62% | 114,407 | 123.3 | 8,449 Water Rune, 2,112 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Empowered | Spectre Staff + Air Torrent | 16.4 | 13.4 – 18.9 | 6.72 | 3% / 59% | 118,229 | 127.4 | 9,654 Air Rune, 1,073 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 5.8 | 4.7 – 6.7 | 15.51 | 13% / 76% | 173,317 | 186.8 | 8,676 Water Rune, 2,169 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Empowered | Spectre Staff + Earth Crush | 14.1 | 11.5 – 16.3 | 7.8 | 29% / 6% | 123,279 | 132.9 | 8,602 Earth Rune, 2,150 Decay Rune | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Empowered | Spectre Staff + Air Torrent | 4.4 | 3.5 – 5 | 25.22 | 11% / 75% | 183,017 | 197.2 | 9,774 Air Rune, 1,086 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Empowered | Spectre Staff + Earth Crush | 7.8 | 6.3 – 9 | 14.11 | 17% / 57% | 129,346 | 139.4 | 8,658 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |
| Golbin | 1 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 521.1 | 379.5 – 682 | 0.03 | 93% / 2% | 5 | 0 | 5,625 Air Rune, 625 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 515.7 | 376.7 – 677.2 | 0.03 | 92% / 2% | 26 | 0 | 5,692 Air Rune, 632 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 517.5 | 377.7 – 681.3 | 0.03 | 92% / 1% | 12 | 0 | 5,669 Air Rune, 630 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 493.9 | 365.4 – 638 | 0.03 | 93% / 3% | 23 | 0 | 5,958 Air Rune, 662 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 482.4 | 359.3 – 621.4 | 0.03 | 91% / 3% | 54 | 0.1 | 6,098 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 486 | 361.2 – 626.4 | 0.03 | 92% / 4% | 32 | 0 | 6,055 Air Rune, 673 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Spectre Wand + Fire Crush | 468.9 | 351.6 – 603.1 | 0.03 | 89% / 3% | 64 | 0.1 | 5,568 Fire Rune, 1,392 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Spectre Wand + Air Torrent | 488.1 | 362.3 – 632.9 | 0.05 | 89% / 5% | 102 | 0.1 | 6,030 Air Rune, 670 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 448.8 | 337.6 – 569.1 | 0.03 | 9% / 5% | 68 | 0.1 | 6,510 Air Rune, 723 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Spectre Wand + Water Crush | 436.4 | 330.5 – 553.2 | 0.06 | 82% / 8% | 478 | 0.5 | 5,921 Water Rune, 1,480 Decay Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 440.9 | 332.9 – 555.2 | 0.03 | 9% / 6% | 143 | 0.1 | 6,607 Air Rune, 734 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Spectre Wand + Earth Crush | 429.9 | 326.6 – 543.3 | 0.06 | 82% / 5% | 248 | 0.3 | 5,992 Earth Rune, 1,498 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Spectre Wand + Water Crush | 332.2 | 258.1 – 401.9 | 0.04 | 78% / 7% | 621 | 0.7 | 7,055 Water Rune, 1,764 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Spectre Wand + Fire Crush | 330.5 | 257.1 – 399.5 | 0.08 | 69% / 16% | 3,253 | 3.5 | 7,073 Fire Rune, 1,768 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 249.7 | 201.4 – 293.6 | 0.18 | 59% / 14% | 4,999 | 5.4 | 7,952 Fire Rune, 1,988 Decay Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Spectre Wand + Earth Crush | 400.2 | 305.4 – 498.5 | 0.09 | 87% / 12% | 1,363 | 1.5 | 6,315 Earth Rune, 1,579 Decay Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 172.8 | 142.7 – 197.5 | 0.26 | 46% / 19% | 8,770 | 9.4 | 8,788 Fire Rune, 2,197 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 248.9 | 200.9 – 292.8 | 0.18 | 66% / 1% | 2,024 | 2.2 | 7,960 Fire Rune, 1,990 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Spectre Wand + Earth Crush | 292.5 | 233.8 – 347 | 0.09 | 66% / 1% | 2,354 | 2.5 | 7,486 Earth Rune, 1,872 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 221.8 | 181.6 – 257.1 | 0.16 | 46% / 21% | 6,599 | 7.1 | 9,286 Air Rune, 1,032 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 150.1 | 123.2 – 171.8 | 0.3 | 46% / 26% | 15,673 | 16.9 | 9,034 Fire Rune, 2,258 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Spectre Wand + Air Torrent | 137.8 | 113.1 – 157.8 | 0.33 | 45% / 25% | 10,822 | 11.7 | 10,314 Air Rune, 1,146 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 285.4 | 228.8 – 337.8 | 0.12 | 6% / 13% | 3,402 | 3.7 | 8,508 Air Rune, 945 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 232.6 | 189.4 – 270.6 | 0.19 | 79% / 19% | 8,129 | 8.8 | 8,137 Fire Rune, 2,034 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Spectre Wand + Fire Crush | 243.1 | 196.9 – 284.8 | 0.14 | 72% / 18% | 5,048 | 5.4 | 8,024 Fire Rune, 2,006 Decay Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Spectre Wand + Earth Crush | 216.7 | 177.6 – 251.1 | 0.21 | 77% / 2% | 8,530 | 9.2 | 8,311 Earth Rune, 2,078 Decay Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 96.9 | 78.8 – 110.9 | 0.46 | 35% / 19% | 14,469 | 15.6 | 9,613 Fire Rune, 2,403 Decay Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Spectre Wand + Water Crush | 46.6 | 38.1 – 53.8 | 1.39 | 27% / 41% | 31,245 | 33.7 | 10,160 Water Rune, 2,540 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 238.9 | 193.5 – 279 | 0.15 | 78% / 21% | 8,294 | 8.9 | 9,078 Air Rune, 1,009 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Spectre Wand + Fire Crush | 98.8 | 80.3 – 113 | 0.46 | 37% / 19% | 8,300 | 8.9 | 9,593 Fire Rune, 2,398 Decay Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Spectre Wand + Air Torrent | 51.6 | 42.1 – 59.4 | 0.87 | 26% / 43% | 36,507 | 39.4 | 11,369 Air Rune, 1,263 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 180.7 | 149.2 – 206.7 | 0.3 | 76% / 23% | 10,376 | 11.2 | 9,790 Air Rune, 1,088 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Spectre Wand + Air Torrent | 81.2 | 66.2 – 93.2 | 0.8 | 53% / 3% | 16,372 | 17.6 | 11,007 Air Rune, 1,223 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 56.5 | 46 – 65 | 0.97 | 3% / 38% | 34,607 | 37.3 | 11,309 Air Rune, 1,257 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Spectre Wand + Water Crush | 100.4 | 81.5 – 115 | 0.65 | 24% / 26% | 26,023 | 28.1 | 9,575 Water Rune, 2,394 Decay Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 140.8 | 115.6 – 161.2 | 0.39 | 73% / 27% | 18,666 | 20.1 | 10,277 Air Rune, 1,142 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Spectre Wand + Water Crush | 24 | 19.6 – 27.8 | 2.7 | 19% / 55% | 62,516 | 67.4 | 10,405 Water Rune, 2,601 Decay Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Spectre Wand + Air Torrent | 41.5 | 36.9 – 130.6 | 1.57 | 65% / 32% | 30,200 | 32.5 | 11,492 Air Rune, 1,277 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 77.5 | 63.2 – 89 | 1.03 | 42% / 37% | 23,974 | 25.8 | 11,052 Air Rune, 1,228 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 25.1 | 22.2 – 72.8 | 2.19 | 38% / 55% | 49,416 | 53.3 | 11,693 Air Rune, 1,299 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Spectre Wand + Water Crush | 31.2 | 27.7 – 63.7 | 2.08 | 38% / 31% | 34,667 | 37.4 | 10,328 Water Rune, 2,582 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Spectre Wand + Fire Crush | 93.9 | 76.6 – 107.4 | 0.85 | 62% / 41% | 45,136 | 48.6 | 9,645 Fire Rune, 2,411 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 107.7 | 87.8 – 123.3 | 0.51 | 67% / 33% | 32,872 | 35.4 | 10,682 Air Rune, 1,187 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Spectre Wand + Water Crush | 15.7 | 12.8 – 18.2 | 4.14 | 14% / 64% | 93,220 | 100.5 | 10,496 Water Rune, 2,624 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Spectre Wand + Water Crush | 5.8 | 5.1 – 37.2 | 11.2 | 26% / 65% | 93,874 | 101.2 | 10,604 Water Rune, 2,651 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 20.9 | 17 – 24.1 | 3.84 | 16% / 61% | 87,323 | 94.1 | 11,745 Air Rune, 1,305 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Focused | Spectre Wand + Earth Crush | 26.6 | 21.7 – 30.7 | 3.01 | 21% / 33% | 35,363 | 38.1 | 10,377 Earth Rune, 2,594 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Spectre Wand + Fire Crush | 66.8 | 54.2 – 76.7 | 1.2 | 56% / 42% | 55,998 | 60.4 | 9,940 Fire Rune, 2,485 Decay Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Focused | Spectre Wand + Water Crush | 15.7 | 13.9 – 78.3 | 4.13 | 54% / 49% | 54,763 | 59 | 10,496 Water Rune, 2,624 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 47.1 | 38.5 – 54.4 | 1.7 | 39% / 37% | 43,041 | 46.4 | 11,424 Air Rune, 1,269 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Focused | Spectre Wand + Earth Crush | 23 | 18.8 – 26.6 | 3.48 | 2% / 35% | 40,535 | 43.7 | 10,417 Earth Rune, 2,604 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 39.8 | 32.4 – 45.8 | 2.01 | 37% / 45% | 55,413 | 59.7 | 11,513 Air Rune, 1,279 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Focused | Spectre Wand + Earth Crush | 19.9 | 16.2 – 23 | 4.03 | 2% / 36% | 42,408 | 45.7 | 10,450 Earth Rune, 2,613 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 15.1 | 12.3 – 17.4 | 5.3 | 14% / 44% | 63,456 | 68.4 | 11,816 Air Rune, 1,313 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Focused | Spectre Wand + Water Crush | 7.5 | 6.1 – 8.7 | 8.65 | 11% / 7% | 124,570 | 134.3 | 10,585 Water Rune, 2,646 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Focused | Spectre Wand + Fire Crush | 13.5 | 11 – 15.7 | 6.65 | 12% / 67% | 121,803 | 131.3 | 10,520 Fire Rune, 2,630 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Focused | Spectre Wand + Fire Crush | 10.1 | 8.2 – 11.7 | 8.89 | 12% / 45% | 97,942 | 105.6 | 10,557 Fire Rune, 2,639 Decay Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Focused | Spectre Wand + Fire Crush | 7.6 | 6.2 – 8.8 | 11.8 | 11% / 73% | 169,066 | 182.2 | 10,584 Fire Rune, 2,646 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Focused | Spectre Wand + Air Torrent | 16.4 | 13.4 – 19 | 5.47 | 24% / 58% | 104,359 | 112.5 | 11,799 Air Rune, 1,311 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Focused | Spectre Wand + Fire Crush | 6.5 | 5.2 – 7.5 | 13.95 | 9% / 52% | 127,069 | 136.9 | 10,596 Fire Rune, 2,649 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Focused | Spectre Wand + Water Crush | 5 | 4.1 – 5.8 | 17.91 | 9% / 75% | 163,990 | 176.7 | 10,612 Water Rune, 2,653 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Focused | Spectre Wand + Fire Crush | 6.1 | 5 – 7.1 | 14.7 | 11% / 72% | 190,818 | 205.7 | 10,600 Fire Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Focused | Spectre Wand + Fire Crush | 26.6 | 21.7 – 30.7 | 4.13 | 4% / 6% | 104,634 | 112.8 | 10,377 Fire Rune, 2,594 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Focused | Spectre Wand + Water Crush | 7 | 5.7 – 8.1 | 12.81 | 12% / 53% | 108,265 | 116.7 | 10,590 Water Rune, 2,648 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Focused | Spectre Wand + Water Crush | 13.2 | 10.8 – 15.3 | 6.81 | 22% / 61% | 114,699 | 123.6 | 10,523 Water Rune, 2,631 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Focused | Spectre Wand + Air Torrent | 21.3 | 17.4 – 24.6 | 5.16 | 38% / 57% | 115,427 | 124.4 | 11,739 Air Rune, 1,304 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Focused | Spectre Wand + Water Crush | 3.8 | 3.1 – 4.4 | 23.41 | 8% / 76% | 172,416 | 185.8 | 10,625 Water Rune, 2,656 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Focused | Spectre Wand + Earth Crush | 18.8 | 15.3 – 21.7 | 5.87 | 38% / 58% | 120,495 | 129.9 | 10,463 Earth Rune, 2,616 Decay Rune | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Focused | Spectre Wand + Air Torrent | 3.5 | 2.8 – 4 | 31.73 | 9% / 74% | 181,731 | 195.9 | 11,958 Air Rune, 1,329 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Focused | Spectre Wand + Earth Crush | 5 | 4.1 – 5.8 | 21.85 | 11% / 56% | 127,092 | 137 | 10,612 Earth Rune, 2,653 Decay Rune | 0 | Bloodlands |

### Mốc 99

720 dòng.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Stab | Black Dragon Spear | 494.8 | 365.8 – 638.9 | 0.03 | 94% / 1% | 9 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Stab | Black Dragon Spear | 495.9 | 366.4 – 640.8 | 0.03 | 94% / 2% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Stab | Black Dragon Spear | 487.9 | 362.2 – 628.3 | 0.03 | 93% / 2% | 24 | 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Stab | Black Dragon Spear | 469.4 | 352 – 599 | 0.03 | 93% / 2% | 34 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Stab | Black Dragon Spear | 473.8 | 354.7 – 604.2 | 0.03 | 93% / 2% | 13 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Stab | Black Dragon Spear | 459.9 | 344.8 – 584.4 | 0.03 | 92% / 3% | 42 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Stab | Black Dragon Spear | 439.7 | 332.2 – 553.3 | 0.03 | 91% / 3% | 118 | 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Stab | Black Dragon Spear | 460 | 344.8 – 588.9 | 0.05 | 9% / 4% | 134 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Stab | Black Dragon Spear | 440.6 | 332.7 – 554.8 | 0.03 | 91% / 4% | 83 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Stab | Black Dragon Spear | 454.4 | 340.6 – 575.9 | 0.06 | 92% / 6% | 144 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Black Dragon Spear | 429 | 325.9 – 537.2 | 0.04 | 92% / 4% | 171 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Stab | Black Dragon Spear | 422.3 | 321.2 – 529.8 | 0.06 | 88% / 6% | 437 | 0.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Stab | Black Dragon Spear | 345.4 | 266.4 – 421.1 | 0.04 | 85% / 8% | 973 | 0.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Black Dragon Spear | 405.5 | 309.3 – 502.2 | 0.06 | 9% / 11% | 970 | 0.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Black Dragon Spear | 363.9 | 281.4 – 442.9 | 0.12 | 89% / 1% | 1,478 | 0.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Stab | Black Dragon Spear | 383.1 | 294.9 – 473.6 | 0.09 | 86% / 8% | 1,284 | 0.8 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Stab | Black Dragon Spear | 316.4 | 248.6 – 379.6 | 0.14 | 85% / 13% | 2,868 | 1.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Stab | Black Dragon Spear | 279.9 | 223.5 – 330.6 | 0.16 | 79% / 13% | 2,926 | 1.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Stab | Black Dragon Spear | 311.6 | 245.7 – 373 | 0.08 | 79% / 13% | 3,454 | 2.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Stab | Black Dragon Spear | 375.3 | 289.9 – 463.5 | 0.09 | 85% / 15% | 2,272 | 1.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Black Dragon Spear | 289.4 | 231.8 – 342.4 | 0.16 | 87% / 18% | 5,546 | 3.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Black Dragon Spear | 269.9 | 215.1 – 317.1 | 0.17 | 86% / 18% | 4,095 | 2.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Stab | Black Dragon Spear | 301.4 | 239.3 – 359.1 | 0.12 | 76% / 16% | 4,833 | 3.1 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Stab | Black Dragon Spear | 225.7 | 184.7 – 261.8 | 0.2 | 78% / 14% | 6,836 | 4.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Stab | Black Dragon Spear | 244 | 197.5 – 286 | 0.14 | 76% / 13% | 4,298 | 2.8 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Stab | Black Dragon Spear | 225.4 | 184.4 – 261.2 | 0.2 | 83% / 15% | 6,870 | 4.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Black Dragon Spear | 147.9 | 121.5 – 169.3 | 0.3 | 61% / 24% | 19,191 | 12.3 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Black Dragon Spear | 156.7 | 128.8 – 179.4 | 0.41 | 83% / 29% | 13,311 | 8.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Black Dragon Spear | 234.4 | 190.5 – 271.6 | 0.15 | 84% / 15% | 6,712 | 4.3 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Stab | Black Dragon Spear | 148.4 | 121.8 – 169.8 | 0.3 | 62% / 24% | 11,053 | 7.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Stab | Black Dragon Spear | 175.9 | 145.4 – 200.9 | 0.26 | 77% / 31% | 16,155 | 10.4 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Black Dragon Spear | 194.3 | 160 – 223.5 | 0.28 | 82% / 17% | 8,096 | 5.2 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Stab | Black Dragon Spear | 97.5 | 79.3 – 111.6 | 0.67 | 64% / 21% | 12,740 | 8.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Black Dragon Spear | 174.8 | 144.5 – 199.8 | 0.32 | 82% / 27% | 15,496 | 10 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Black Dragon Spear | 164.1 | 135.2 – 187.7 | 0.4 | 46% / 33% | 33,173 | 21.3 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Black Dragon Spear | 156.8 | 128.9 – 179.7 | 0.35 | 8% / 19% | 14,346 | 9.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Black Dragon Spear | 113.9 | 92.8 – 130.2 | 0.57 | 78% / 39% | 29,786 | 19.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Stab | Black Dragon Spear | 57.9 | 51.5 – 140.8 | 1.12 | 71% / 23% | 23,898 | 15.4 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Stab | Black Dragon Spear | 90.6 | 74 – 103.8 | 0.88 | 56% / 27% | 18,356 | 11.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Stab | Black Dragon Spear | 86.5 | 77 – 169.4 | 0.64 | 85% / 39% | 25,012 | 16.1 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Stab | Black Dragon Spear | 51.5 | 45.9 – 97.5 | 1.26 | 63% / 39% | 46,443 | 29.9 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Stab | Black Dragon Spear | 84.7 | 69.2 – 97.1 | 0.94 | 56% / 29% | 35,351 | 22.7 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Black Dragon Spear | 119.6 | 97.6 – 136.7 | 0.46 | 76% / 24% | 24,990 | 16.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Black Dragon Spear | 93.6 | 76.3 – 107 | 0.69 | 74% / 5% | 52,008 | 33.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Stab | Black Dragon Spear | 50 | 44.5 – 134.4 | 1.3 | 81% / 52% | 55,500 | 35.7 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Stab | Black Dragon Spear | 98.5 | 80.1 – 112.8 | 0.81 | 67% / 47% | 48,415 | 31.1 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Stab | Black Dragon Spear | 46.6 | 38 – 53.7 | 1.72 | 4% / 42% | 46,923 | 30.2 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Black Dragon Spear | 80.3 | 65.5 – 92.2 | 1 | 69% / 3% | 42,177 | 27.1 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Stab | Black Dragon Spear | 23.7 | 21 – 89.6 | 2.75 | 65% / 35% | 41,538 | 26.7 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Stab | Black Dragon Spear | 58.2 | 47.3 – 67 | 1.37 | 48% / 28% | 33,722 | 21.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Stab | Black Dragon Spear | 40.9 | 33.4 – 47.1 | 1.95 | 38% / 44% | 53,775 | 34.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Stab | Black Dragon Spear | 54.3 | 44.2 – 62.5 | 1.47 | 5% / 32% | 41,632 | 26.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Stab | Black Dragon Spear | 35.4 | 28.8 – 40.7 | 2.26 | 37% / 45% | 56,362 | 36.2 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Black Dragon Spear | 25 | 20.4 – 28.9 | 3.19 | 26% / 54% | 82,328 | 52.9 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Black Dragon Spear | 57.2 | 46.5 – 65.8 | 1.14 | 68% / 59% | 80,056 | 51.5 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Stab | Black Dragon Spear | 89.6 | 73.2 – 102.7 | 1 | 68% / 55% | 74,374 | 47.8 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Stab | Black Dragon Spear | 14.8 | 12.1 – 17.1 | 6.07 | 18% / 55% | 127,243 | 81.8 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Stab | Black Dragon Spear | 45.4 | 37 – 52.3 | 1.98 | 52% / 64% | 114,842 | 73.8 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Stab | Black Dragon Spear | 22.7 | 18.6 – 26.3 | 3.96 | 32% / 44% | 82,646 | 53.1 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Stab | Black Dragon Spear | 9.7 | 7.9 – 11.2 | 9.26 | 15% / 61% | 156,054 | 100.3 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Stab | Black Dragon Spear | 43.9 | 35.8 – 50.5 | 2.05 | 62% / 66% | 113,933 | 73.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Stab | Black Dragon Spear | 25.6 | 20.9 – 29.6 | 3.51 | 36% / 63% | 133,960 | 86.1 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Stab | Black Dragon Spear | 21.7 | 17.7 – 25 | 5.08 | 33% / 46% | 85,443 | 54.9 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Stab | Black Dragon Spear | 12.7 | 10.3 – 14.7 | 7.1 | 22% / 62% | 132,590 | 85.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Stab | Black Dragon Spear | 17.3 | 14.2 – 20 | 5.19 | 29% / 47% | 93,485 | 60.1 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Stab | Black Dragon Spear | 31.6 | 25.8 – 36.4 | 3.48 | 56% / 43% | 90,031 | 57.9 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Stab | Black Dragon Spear | 34.9 | 28.4 – 40.1 | 2.58 | 6% / 68% | 122,804 | 79 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Stab | Black Dragon Spear | 26.7 | 21.8 – 30.8 | 4.12 | 56% / 44% | 95,028 | 61.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Stab | Black Dragon Spear | 37.6 | 30.6 – 43.3 | 3.32 | 62% / 39% | 87,099 | 56 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Stab | Black Dragon Spear | 25.2 | 20.6 – 29.1 | 4.36 | 47% / 66% | 130,746 | 84.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Stab | Black Dragon Spear | 9.1 | 7.4 – 10.5 | 12.16 | 21% / 64% | 152,826 | 98.2 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Stab | Black Dragon Spear | 40.5 | 33 – 46.6 | 3.09 | 64% / 6% | 112,559 | 72.4 |  | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Stab | Black Dragon Spear | 11.6 | 9.4 – 13.4 | 10.79 | 23% / 61% | 147,187 | 94.6 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Stab | Black Dragon Spear | 34 | 27.7 – 39.2 | 3.67 | 61% / 4% | 94,315 | 60.6 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Stab | Black Dragon Spear | 16.2 | 13.2 – 18.7 | 7.72 | 3% / 41% | 100,335 | 64.5 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Stab | Black Dragon Spear | 9.4 | 7.7 – 10.9 | 13.22 | 25% / 52% | 99,509 | 64 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Stab | Black Dragon Spear | 19.7 | 16.1 – 22.7 | 6.35 | 52% / 49% | 117,911 | 75.8 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Stab | Black Dragon Spear | 7.5 | 6.1 – 8.7 | 16.7 | 19% / 67% | 176,771 | 113.7 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Stab | Black Dragon Spear | 26.3 | 21.4 – 30.3 | 4.76 | 55% / 67% | 119,412 | 76.8 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Stab | Black Dragon Spear | 6.1 | 4.9 – 7 | 20.63 | 18% / 67% | 155,617 | 100 |  | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Slash | Dragonrune Greatsword | 476 | 355.8 – 606.6 | 0.03 | 94% / 1% | 10 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Slash | Dragonrune Greatsword | 468.9 | 351.6 – 594.8 | 0.03 | 94% / 2% | 6 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Slash | Dragonrune Greatsword | 468.4 | 351.3 – 596 | 0.03 | 93% / 2% | 25 | 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Slash | Dragonrune Greatsword | 446 | 335.6 – 562.9 | 0.03 | 93% / 2% | 36 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Slash | Dragonrune Greatsword | 451.3 | 338.4 – 569.6 | 0.03 | 94% / 2% | 14 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Dragonrune Greatsword | 443.2 | 333.6 – 558.7 | 0.03 | 93% / 3% | 44 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Slash | Dragonrune Greatsword | 412.4 | 314.2 – 509.6 | 0.04 | 92% / 3% | 124 | 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Slash | Dragonrune Greatsword | 436.6 | 330.3 – 548.6 | 0.06 | 92% / 4% | 140 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Dragonrune Greatsword | 417.9 | 318.1 – 518.7 | 0.04 | 93% / 4% | 87 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Slash | Dragonrune Greatsword | 434.2 | 328.3 – 544.1 | 0.06 | 92% / 6% | 149 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Slash | Dragonrune Greatsword | 409.8 | 312.4 – 506.4 | 0.04 | 91% / 4% | 177 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Slash | Dragonrune Greatsword | 398.1 | 303.7 – 494.3 | 0.06 | 88% / 6% | 456 | 0.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Slash | Dragonrune Greatsword | 335.9 | 260.3 – 406.5 | 0.04 | 87% / 8% | 987 | 0.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Slash | Dragonrune Greatsword | 393.8 | 300.5 – 483.9 | 0.06 | 9% / 11% | 990 | 0.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Slash | Dragonrune Greatsword | 360.5 | 278.7 – 437.2 | 0.12 | 9% / 1% | 1,486 | 1 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Slash | Dragonrune Greatsword | 367.2 | 284.1 – 450.3 | 0.1 | 87% / 8% | 1,318 | 0.8 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Dragonrune Greatsword | 316.5 | 248.7 – 378.8 | 0.14 | 89% / 13% | 2,867 | 1.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Slash | Dragonrune Greatsword | 273.7 | 217.7 – 323.7 | 0.16 | 8% / 13% | 2,951 | 1.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Slash | Dragonrune Greatsword | 309.8 | 244.6 – 370.5 | 0.08 | 8% / 13% | 3,463 | 2.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Slash | Dragonrune Greatsword | 371.6 | 287.5 – 454.2 | 0.09 | 88% / 15% | 2,286 | 1.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Slash | Dragonrune Greatsword | 282.9 | 226.4 – 334 | 0.16 | 87% / 18% | 5,598 | 3.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Slash | Dragonrune Greatsword | 276.9 | 220.7 – 326.4 | 0.16 | 88% / 18% | 4,054 | 2.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Slash | Dragonrune Greatsword | 295.9 | 235.9 – 351.8 | 0.12 | 76% / 16% | 4,871 | 3.1 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Slash | Dragonrune Greatsword | 223 | 182.4 – 258.4 | 0.2 | 78% / 14% | 6,861 | 4.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Slash | Dragonrune Greatsword | 257.8 | 207.1 – 301.4 | 0.14 | 84% / 13% | 4,217 | 2.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Slash | Dragonrune Greatsword | 205.5 | 168.4 – 237.5 | 0.22 | 78% / 15% | 7,051 | 4.5 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Slash | Dragonrune Greatsword | 162.5 | 133.8 – 185.9 | 0.28 | 68% / 24% | 18,856 | 12.1 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Slash | Dragonrune Greatsword | 158.2 | 130.1 – 180.9 | 0.41 | 83% / 29% | 13,287 | 8.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Slash | Dragonrune Greatsword | 215 | 176.2 – 249.2 | 0.16 | 79% / 15% | 6,886 | 4.4 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Slash | Dragonrune Greatsword | 148 | 121.5 – 169.3 | 0.3 | 64% / 24% | 11,059 | 7.1 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Dragonrune Greatsword | 185.7 | 152.9 – 212.9 | 0.24 | 84% / 31% | 15,957 | 10.3 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Slash | Dragonrune Greatsword | 179.7 | 148.4 – 205.5 | 0.31 | 76% / 17% | 8,247 | 5.3 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Slash | Dragonrune Greatsword | 120.6 | 98.4 – 137.8 | 0.54 | 81% / 21% | 12,407 | 8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Slash | Dragonrune Greatsword | 181.9 | 150.1 – 208.1 | 0.3 | 85% / 27% | 15,361 | 9.9 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Slash | Dragonrune Greatsword | 192.7 | 158.5 – 221.5 | 0.34 | 56% / 33% | 32,010 | 20.6 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Slash | Dragonrune Greatsword | 143.3 | 117.8 – 164 | 0.38 | 73% / 19% | 14,580 | 9.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Slash | Dragonrune Greatsword | 114.3 | 93.2 – 130.8 | 0.57 | 79% / 39% | 29,771 | 19.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Slash | Dragonrune Greatsword | 74 | 65.9 – 159.3 | 0.88 | 81% / 23% | 23,481 | 15.1 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Dragonrune Greatsword | 122.3 | 99.9 – 139.7 | 0.65 | 77% / 27% | 17,702 | 11.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Slash | Dragonrune Greatsword | 92.1 | 82 – 172.6 | 0.6 | 85% / 39% | 24,856 | 16 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Slash | Dragonrune Greatsword | 58.6 | 52.1 – 99.9 | 1.11 | 64% / 39% | 46,090 | 29.6 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Slash | Dragonrune Greatsword | 86.1 | 70.3 – 98.6 | 0.93 | 58% / 29% | 35,298 | 22.7 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Slash | Dragonrune Greatsword | 107.2 | 87.4 – 122.7 | 0.51 | 67% / 24% | 25,352 | 16.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Slash | Dragonrune Greatsword | 96 | 78.1 – 109.8 | 0.68 | 74% / 5% | 51,867 | 33.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Slash | Dragonrune Greatsword | 59.2 | 52.7 – 135.5 | 1.1 | 82% / 52% | 54,951 | 35.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Dragonrune Greatsword | 113.6 | 92.6 – 129.9 | 0.7 | 78% / 47% | 47,591 | 30.6 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Slash | Dragonrune Greatsword | 49.2 | 40.2 – 56.7 | 1.63 | 42% / 42% | 46,793 | 30.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Slash | Dragonrune Greatsword | 63 | 51.1 – 72.3 | 1.27 | 54% / 3% | 42,988 | 27.6 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Slash | Dragonrune Greatsword | 36.3 | 32.2 – 109 | 1.79 | 8% / 35% | 40,990 | 26.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Slash | Dragonrune Greatsword | 80.8 | 66 – 92.8 | 0.99 | 68% / 28% | 32,896 | 21.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Slash | Dragonrune Greatsword | 42 | 34.2 – 48.3 | 1.91 | 4% / 44% | 53,715 | 34.5 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Dragonrune Greatsword | 80.8 | 65.9 – 92.7 | 0.99 | 75% / 32% | 40,442 | 26 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Slash | Dragonrune Greatsword | 36.8 | 29.9 – 42.3 | 2.18 | 38% / 45% | 56,281 | 36.2 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Slash | Dragonrune Greatsword | 31.9 | 26 – 36.7 | 2.5 | 33% / 54% | 81,735 | 52.5 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Slash | Dragonrune Greatsword | 57.9 | 47.1 – 66.7 | 1.12 | 69% / 59% | 79,996 | 51.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Slash | Dragonrune Greatsword | 98.5 | 80.1 – 112.7 | 0.91 | 74% / 55% | 73,632 | 47.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Slash | Dragonrune Greatsword | 15.6 | 12.7 – 18 | 5.78 | 19% / 55% | 127,145 | 81.7 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Slash | Dragonrune Greatsword | 46.6 | 38 – 53.7 | 1.93 | 54% / 64% | 114,693 | 73.7 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 45.5 | 37.2 – 52.5 | 1.98 | 64% / 44% | 80,679 | 51.9 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 12.2 | 9.9 – 14.1 | 7.39 | 19% / 61% | 155,659 | 100.1 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 45.6 | 37.2 – 52.6 | 1.97 | 63% / 66% | 113,723 | 73.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 41.9 | 34.1 – 48.2 | 2.15 | 6% / 63% | 131,680 | 84.7 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 23 | 18.8 – 26.6 | 4.78 | 34% / 46% | 85,322 | 54.9 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Slash | Dragonrune Greatsword | 13.3 | 10.9 – 15.4 | 6.75 | 23% / 62% | 132,500 | 85.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Slash | Dragonrune Greatsword | 36 | 29.4 – 41.5 | 2.5 | 62% / 47% | 91,669 | 58.9 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 21.1 | 17.2 – 24.4 | 5.22 | 36% / 43% | 91,029 | 58.5 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Slash | Dragonrune Greatsword | 36.3 | 29.6 – 41.8 | 2.48 | 61% / 68% | 122,621 | 78.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 17.5 | 14.3 – 20.2 | 6.3 | 35% / 44% | 95,951 | 61.7 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Slash | Dragonrune Greatsword | 26.7 | 21.8 – 30.8 | 4.68 | 43% / 39% | 88,110 | 56.6 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 35.9 | 29.2 – 41.3 | 3.06 | 67% / 66% | 129,289 | 83.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 9.6 | 7.8 – 11.1 | 11.47 | 21% / 64% | 152,740 | 98.2 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Slash | Dragonrune Greatsword | 45.5 | 37.2 – 52.5 | 2.74 | 71% / 6% | 111,949 | 72 |  | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Slash | Dragonrune Greatsword | 14.8 | 12.1 – 17.1 | 8.47 | 28% / 61% | 146,707 | 94.3 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Slash | Dragonrune Greatsword | 24 | 19.6 – 27.8 | 5.2 | 42% / 4% | 95,312 | 61.3 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Slash | Dragonrune Greatsword | 28.5 | 23.2 – 32.8 | 4.38 | 53% / 41% | 99,054 | 63.7 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Slash | Dragonrune Greatsword | 21.3 | 17.4 – 24.6 | 5.86 | 57% / 52% | 98,292 | 63.2 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Slash | Dragonrune Greatsword | 12.4 | 10.1 – 14.4 | 10.06 | 32% / 49% | 118,801 | 76.4 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Slash | Dragonrune Greatsword | 7.9 | 6.4 – 9.1 | 15.81 | 19% / 67% | 176,694 | 113.6 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Slash | Dragonrune Greatsword | 30.9 | 25.2 – 35.5 | 4.05 | 65% / 67% | 118,836 | 76.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Slash | Dragonrune Greatsword | 6.4 | 5.2 – 7.4 | 19.56 | 19% / 67% | 155,564 | 100 |  | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Crush | Dragonrune Greatsword | 476.2 | 356 – 607 | 0.03 | 94% / 1% | 10 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Crush | Dragonrune Greatsword | 468.6 | 351.4 – 594.8 | 0.03 | 94% / 2% | 6 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Crush | Dragonrune Greatsword | 468.2 | 351.1 – 596 | 0.03 | 93% / 2% | 25 | 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Crush | Dragonrune Greatsword | 446.7 | 336 – 563.3 | 0.03 | 93% / 2% | 36 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Dragonrune Greatsword | 451.1 | 338.3 – 569.6 | 0.03 | 94% / 2% | 14 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Crush | Dragonrune Greatsword | 441.9 | 332.7 – 556.8 | 0.03 | 93% / 3% | 44 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Dragonrune Greatsword | 414.6 | 315.8 – 513.2 | 0.04 | 93% / 3% | 124 | 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Crush | Dragonrune Greatsword | 437.8 | 330.3 – 549.9 | 0.06 | 92% / 4% | 140 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Crush | Dragonrune Greatsword | 415.5 | 316.4 – 514.7 | 0.04 | 92% / 4% | 87 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Crush | Dragonrune Greatsword | 433.2 | 328.3 – 543.5 | 0.06 | 92% / 6% | 149 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Crush | Dragonrune Greatsword | 408.7 | 311.6 – 506.4 | 0.04 | 91% / 4% | 177 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Dragonrune Greatsword | 404.2 | 308.4 – 500.4 | 0.06 | 9% / 6% | 452 | 0.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Crush | Dragonrune Greatsword | 333.8 | 259.1 – 404.3 | 0.04 | 86% / 8% | 990 | 0.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Crush | Dragonrune Greatsword | 393.5 | 300.3 – 483.4 | 0.06 | 9% / 11% | 990 | 0.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Crush | Dragonrune Greatsword | 357.6 | 276.3 – 434.1 | 0.13 | 89% / 1% | 1,492 | 1 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Crush | Dragonrune Greatsword | 373.3 | 287.3 – 456.6 | 0.09 | 89% / 8% | 1,305 | 0.8 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Crush | Dragonrune Greatsword | 309.4 | 244.3 – 369.9 | 0.14 | 86% / 13% | 2,898 | 1.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Dragonrune Greatsword | 288.2 | 231.1 – 340.9 | 0.16 | 85% / 13% | 2,891 | 1.9 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Dragonrune Greatsword | 325.3 | 254 – 392.1 | 0.08 | 85% / 13% | 3,383 | 2.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Crush | Dragonrune Greatsword | 363.9 | 281.4 – 445.8 | 0.1 | 85% / 15% | 2,314 | 1.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Crush | Dragonrune Greatsword | 282.4 | 225.9 – 333.4 | 0.16 | 87% / 18% | 5,602 | 3.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Crush | Dragonrune Greatsword | 273.4 | 217.3 – 321.8 | 0.17 | 87% / 18% | 4,075 | 2.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Dragonrune Greatsword | 314.7 | 247.5 – 377.1 | 0.11 | 84% / 16% | 4,738 | 3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Crush | Dragonrune Greatsword | 235.1 | 191 – 272.4 | 0.19 | 84% / 14% | 6,751 | 4.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Dragonrune Greatsword | 263.4 | 211.3 – 308.6 | 0.13 | 86% / 13% | 4,185 | 2.7 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Crush | Dragonrune Greatsword | 200.6 | 164.6 – 231.4 | 0.22 | 75% / 15% | 7,095 | 4.6 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Crush | Dragonrune Greatsword | 155.6 | 127.8 – 178.4 | 0.29 | 64% / 24% | 19,015 | 12.2 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Crush | Dragonrune Greatsword | 157.7 | 129.6 – 180.3 | 0.41 | 83% / 29% | 13,296 | 8.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Crush | Dragonrune Greatsword | 210.5 | 172.6 – 243.8 | 0.17 | 77% / 15% | 6,927 | 4.5 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Dragonrune Greatsword | 173 | 142.9 – 197.7 | 0.26 | 77% / 24% | 10,726 | 6.9 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Crush | Dragonrune Greatsword | 176.1 | 145.6 – 201.2 | 0.26 | 79% / 31% | 16,151 | 10.4 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Crush | Dragonrune Greatsword | 174.8 | 144.5 – 199.8 | 0.32 | 74% / 17% | 8,297 | 5.3 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Crush | Dragonrune Greatsword | 105.4 | 86 – 120.8 | 0.62 | 69% / 21% | 12,626 | 8.1 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Crush | Dragonrune Greatsword | 177.7 | 147 – 203.1 | 0.31 | 83% / 27% | 15,441 | 9.9 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Crush | Dragonrune Greatsword | 178.6 | 147.7 – 204.2 | 0.36 | 51% / 33% | 32,582 | 20.9 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Crush | Dragonrune Greatsword | 138.3 | 113.5 – 158.3 | 0.4 | 7% / 19% | 14,668 | 9.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Crush | Dragonrune Greatsword | 113.8 | 92.8 – 130.1 | 0.57 | 79% / 39% | 29,790 | 19.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Dragonrune Greatsword | 76.6 | 68.2 – 164.6 | 0.85 | 84% / 23% | 23,414 | 15.1 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Crush | Dragonrune Greatsword | 101.7 | 82.7 – 116.5 | 0.79 | 63% / 27% | 18,126 | 11.7 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Dragonrune Greatsword | 91.8 | 81.8 – 172.2 | 0.6 | 85% / 39% | 24,863 | 16 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Crush | Dragonrune Greatsword | 68.9 | 61.3 – 117 | 0.94 | 76% / 39% | 45,574 | 29.3 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Crush | Dragonrune Greatsword | 104.1 | 84.8 – 119.3 | 0.77 | 71% / 29% | 34,586 | 22.2 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Crush | Dragonrune Greatsword | 101.6 | 82.5 – 116.4 | 0.54 | 63% / 24% | 25,514 | 16.4 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Crush | Dragonrune Greatsword | 95.3 | 77.6 – 109 | 0.68 | 74% / 5% | 51,907 | 33.4 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Dragonrune Greatsword | 59 | 52.4 – 135.5 | 1.1 | 82% / 52% | 54,965 | 35.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Crush | Dragonrune Greatsword | 102.1 | 83 – 117 | 0.78 | 7% / 47% | 48,220 | 31 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Dragonrune Greatsword | 73.6 | 59.9 – 84.5 | 1.09 | 64% / 42% | 45,567 | 29.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Crush | Dragonrune Greatsword | 56.5 | 46 – 65 | 1.42 | 48% / 3% | 43,289 | 27.8 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Crush | Dragonrune Greatsword | 31.7 | 28.1 – 96.3 | 2.05 | 7% / 35% | 41,188 | 26.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Dragonrune Greatsword | 88.2 | 72.1 – 101 | 0.91 | 75% / 28% | 32,628 | 21 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Dragonrune Greatsword | 64.6 | 52.4 – 74.2 | 1.24 | 62% / 44% | 52,421 | 33.7 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Crush | Dragonrune Greatsword | 64 | 52 – 73.5 | 1.25 | 58% / 32% | 41,194 | 26.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Dragonrune Greatsword | 57.5 | 46.8 – 66.2 | 1.39 | 62% / 45% | 55,043 | 35.4 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Crush | Dragonrune Greatsword | 28.3 | 23.1 – 32.6 | 2.83 | 29% / 54% | 82,046 | 52.8 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Crush | Dragonrune Greatsword | 57.3 | 46.6 – 66 | 1.13 | 68% / 59% | 80,046 | 51.5 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Crush | Dragonrune Greatsword | 91.2 | 74.5 – 104.4 | 0.99 | 68% / 55% | 74,242 | 47.7 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Crush | Dragonrune Greatsword | 28.3 | 23.1 – 32.6 | 3.18 | 35% / 55% | 125,464 | 80.7 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Crush | Dragonrune Greatsword | 45.6 | 37.2 – 52.6 | 1.97 | 53% / 64% | 114,811 | 73.8 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Crush | Dragonrune Greatsword | 28.2 | 23 – 32.5 | 3.19 | 39% / 44% | 82,170 | 52.8 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Crush | Dragonrune Greatsword | 10.7 | 8.8 – 12.4 | 8.38 | 16% / 61% | 155,890 | 100.2 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Crush | Dragonrune Greatsword | 45 | 36.7 – 51.8 | 2 | 62% / 66% | 113,799 | 73.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Crush | Dragonrune Greatsword | 28.5 | 23.2 – 32.8 | 3.16 | 4% / 63% | 133,561 | 85.9 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 35.9 | 29.2 – 41.2 | 3.07 | 54% / 46% | 84,178 | 54.1 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Crush | Dragonrune Greatsword | 23.9 | 19.5 – 27.6 | 3.77 | 41% / 62% | 131,054 | 84.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Crush | Dragonrune Greatsword | 21.4 | 17.4 – 24.7 | 4.21 | 36% / 47% | 93,094 | 59.9 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 18.5 | 15.1 – 21.3 | 5.96 | 32% / 43% | 91,277 | 58.7 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Crush | Dragonrune Greatsword | 35.7 | 29.1 – 41.1 | 2.52 | 6% / 68% | 122,692 | 78.9 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 15.3 | 12.5 – 17.7 | 7.2 | 31% / 44% | 96,168 | 61.8 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Crush | Dragonrune Greatsword | 23.4 | 19.1 – 27 | 5.35 | 38% / 39% | 88,415 | 56.8 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 27.8 | 22.7 – 32 | 3.96 | 52% / 66% | 130,397 | 83.8 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 17.3 | 14.1 – 20 | 6.37 | 39% / 64% | 151,532 | 97.4 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Crush | Dragonrune Greatsword | 41.4 | 33.8 – 47.7 | 3.02 | 65% / 6% | 112,444 | 72.3 |  | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Crush | Dragonrune Greatsword | 13.1 | 10.7 – 15.1 | 9.57 | 25% / 61% | 146,963 | 94.5 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Crush | Dragonrune Greatsword | 21.1 | 17.2 – 24.4 | 5.92 | 36% / 4% | 95,605 | 61.5 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Crush | Dragonrune Greatsword | 34.4 | 28 – 39.5 | 3.64 | 64% / 41% | 98,445 | 63.3 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Crush | Dragonrune Greatsword | 11.8 | 9.7 – 13.7 | 10.57 | 31% / 52% | 99,266 | 63.8 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Crush | Dragonrune Greatsword | 10.8 | 8.8 – 12.6 | 11.52 | 28% / 49% | 118,994 | 76.5 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Crush | Dragonrune Greatsword | 14.3 | 11.7 – 16.6 | 8.73 | 35% / 67% | 175,529 | 112.8 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Crush | Dragonrune Greatsword | 26.7 | 21.8 – 30.8 | 4.68 | 56% / 67% | 119,357 | 76.7 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Crush | Dragonrune Greatsword | 11.6 | 9.4 – 13.4 | 10.79 | 34% / 67% | 154,735 | 99.5 |  | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Block | Storm Fang 2H Sword | 483.2 | 359.7 – 619.8 | 0.03 | 94% / 1% | 9 | 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Storm Fang 2H Sword | 483.4 | 359.8 – 620.4 | 0.03 | 94% / 2% | 5 | 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Block | Storm Fang 2H Sword | 477.6 | 356.7 – 609.8 | 0.03 | 93% / 2% | 24 | 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Storm Fang 2H Sword | 467.6 | 350.6 – 593.8 | 0.03 | 94% / 2% | 33 | 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Block | Storm Fang 2H Sword | 464.7 | 348.4 – 589.5 | 0.03 | 94% / 2% | 13 | 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Block | Storm Fang 2H Sword | 448.5 | 336.9 – 566.7 | 0.03 | 93% / 3% | 42 | 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Block | Storm Fang 2H Sword | 439.3 | 331.7 – 552.8 | 0.03 | 92% / 3% | 115 | 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Block | Storm Fang 2H Sword | 442.5 | 333.7 – 558 | 0.06 | 92% / 4% | 135 | 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Block | Storm Fang 2H Sword | 436.1 | 330.3 – 547.8 | 0.03 | 91% / 4% | 82 | 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Storm Fang 2H Sword | 449.8 | 337.6 – 568.8 | 0.06 | 92% / 5% | 141 | 0.1 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Block | Storm Fang 2H Sword | 411.2 | 313.3 – 508.3 | 0.04 | 91% / 4% | 172 | 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Block | Storm Fang 2H Sword | 413.6 | 315.1 – 515.6 | 0.06 | 89% / 6% | 432 | 0.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Block | Storm Fang 2H Sword | 344.4 | 265.6 – 418.3 | 0.04 | 87% / 8% | 948 | 0.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Block | Storm Fang 2H Sword | 409.8 | 312.4 – 508.6 | 0.06 | 9% / 11% | 937 | 0.6 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Block | Storm Fang 2H Sword | 372.8 | 286.8 – 455.5 | 0.12 | 89% / 1% | 1,417 | 0.9 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Storm Fang 2H Sword | 396.8 | 302.8 – 488.6 | 0.09 | 9% / 8% | 1,220 | 0.8 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Block | Storm Fang 2H Sword | 327.4 | 255.2 – 394.6 | 0.14 | 88% / 13% | 2,744 | 1.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Block | Storm Fang 2H Sword | 280.6 | 224.2 – 331.3 | 0.16 | 81% / 12% | 2,844 | 1.8 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Block | Storm Fang 2H Sword | 322.4 | 252.2 – 387.9 | 0.08 | 81% / 12% | 3,306 | 2.1 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Block | Storm Fang 2H Sword | 382.6 | 294.4 – 472.3 | 0.09 | 88% / 14% | 2,184 | 1.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Block | Storm Fang 2H Sword | 283.4 | 226.9 – 334.8 | 0.16 | 87% / 18% | 5,442 | 3.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Block | Storm Fang 2H Sword | 279 | 222.7 – 329.1 | 0.16 | 87% / 17% | 3,933 | 2.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Block | Storm Fang 2H Sword | 311.3 | 245.5 – 372.5 | 0.11 | 78% / 16% | 4,633 | 3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Storm Fang 2H Sword | 240.4 | 194.8 – 277.8 | 0.19 | 86% / 13% | 6,522 | 4.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Block | Storm Fang 2H Sword | 255.7 | 205.7 – 298.7 | 0.14 | 82% / 13% | 4,116 | 2.6 |  | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Block | Storm Fang 2H Sword | 212.7 | 174.2 – 246.5 | 0.21 | 78% / 14% | 6,797 | 4.4 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Block | Storm Fang 2H Sword | 158.7 | 130.5 – 181.8 | 0.28 | 65% / 23% | 18,431 | 11.8 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Block | Storm Fang 2H Sword | 159.9 | 131.5 – 183 | 0.41 | 82% / 28% | 12,902 | 8.3 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Block | Storm Fang 2H Sword | 223.7 | 183 – 259.3 | 0.16 | 8% / 14% | 6,624 | 4.3 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Block | Storm Fang 2H Sword | 155.7 | 127.9 – 178.5 | 0.29 | 66% / 23% | 10,660 | 6.8 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Block | Storm Fang 2H Sword | 189.3 | 155.6 – 217.3 | 0.24 | 83% / 3% | 15,456 | 9.9 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Block | Storm Fang 2H Sword | 187.2 | 153.9 – 214.6 | 0.29 | 77% / 16% | 7,949 | 5.1 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Block | Storm Fang 2H Sword | 100.6 | 81.7 – 115.3 | 0.65 | 64% / 21% | 12,352 | 7.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Block | Storm Fang 2H Sword | 181.9 | 150.1 – 208.2 | 0.3 | 84% / 26% | 14,944 | 9.6 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Block | Storm Fang 2H Sword | 182.6 | 150.6 – 209 | 0.36 | 52% / 32% | 31,546 | 20.3 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Block | Storm Fang 2H Sword | 145 | 119.2 – 166 | 0.38 | 74% / 19% | 14,158 | 9.1 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Block | Storm Fang 2H Sword | 115.4 | 94.1 – 132 | 0.56 | 78% / 38% | 28,930 | 18.6 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Block | Storm Fang 2H Sword | 70.3 | 62.6 – 154.8 | 0.92 | 79% / 23% | 22,939 | 14.8 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Block | Storm Fang 2H Sword | 92.8 | 75.8 – 106.2 | 0.86 | 56% / 26% | 17,814 | 11.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Block | Storm Fang 2H Sword | 93.6 | 83.3 – 172.8 | 0.59 | 85% / 38% | 24,144 | 15.5 |  | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Block | Storm Fang 2H Sword | 59 | 52.5 – 106.5 | 1.1 | 66% / 38% | 44,824 | 28.8 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Storm Fang 2H Sword | 111.8 | 91.1 – 127.9 | 0.72 | 77% / 28% | 33,358 | 21.4 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Block | Storm Fang 2H Sword | 111.2 | 90.6 – 127.3 | 0.49 | 68% / 23% | 24,552 | 15.8 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Block | Storm Fang 2H Sword | 93.6 | 76.3 – 107 | 0.69 | 72% / 49% | 50,712 | 32.6 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Block | Storm Fang 2H Sword | 57.1 | 50.8 – 135.2 | 1.14 | 81% / 5% | 53,799 | 34.6 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Block | Storm Fang 2H Sword | 112.5 | 91.7 – 128.7 | 0.71 | 76% / 46% | 46,361 | 29.8 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Block | Storm Fang 2H Sword | 53.8 | 43.9 – 61.9 | 1.49 | 45% / 41% | 45,303 | 29.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Block | Storm Fang 2H Sword | 66.3 | 53.9 – 76.2 | 1.21 | 55% / 3% | 41,671 | 26.8 |  | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Block | Storm Fang 2H Sword | 28.9 | 25.6 – 93.2 | 2.25 | 66% / 34% | 40,195 | 25.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Block | Storm Fang 2H Sword | 77.7 | 63.3 – 89.2 | 1.03 | 63% / 27% | 32,119 | 20.6 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Block | Storm Fang 2H Sword | 46.4 | 37.8 – 53.5 | 1.73 | 43% / 43% | 52,020 | 33.4 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Block | Storm Fang 2H Sword | 57.5 | 46.8 – 66.2 | 1.39 | 51% / 31% | 40,364 | 25.9 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Block | Storm Fang 2H Sword | 41.1 | 33.5 – 47.3 | 1.95 | 41% / 44% | 54,507 | 35 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Block | Storm Fang 2H Sword | 28.8 | 23.5 – 33.2 | 2.78 | 29% / 53% | 80,296 | 51.6 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Block | Storm Fang 2H Sword | 56.4 | 45.9 – 64.9 | 1.15 | 66% / 58% | 78,807 | 50.7 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Block | Storm Fang 2H Sword | 96 | 78.2 – 109.8 | 0.94 | 71% / 54% | 72,368 | 46.5 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Block | Storm Fang 2H Sword | 17.2 | 14 – 19.8 | 5.24 | 2% / 54% | 124,443 | 80 |  | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Block | Storm Fang 2H Sword | 43.3 | 35.3 – 49.9 | 2.08 | 49% / 63% | 113,532 | 73 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Block | Storm Fang 2H Sword | 23.8 | 19.5 – 27.5 | 3.78 | 32% / 43% | 80,319 | 51.6 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Block | Storm Fang 2H Sword | 11.2 | 9.2 – 13 | 8 | 17% / 6% | 153,409 | 98.6 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Block | Storm Fang 2H Sword | 43.8 | 35.7 – 50.4 | 2.06 | 59% / 65% | 112,566 | 72.4 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Block | Storm Fang 2H Sword | 38.3 | 31.2 – 44.1 | 2.35 | 54% / 62% | 130,353 | 83.8 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Block | Storm Fang 2H Sword | 42.9 | 35 – 49.5 | 2.56 | 64% / 45% | 81,290 | 52.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Block | Storm Fang 2H Sword | 14.6 | 11.9 – 16.9 | 6.18 | 25% / 61% | 130,353 | 83.8 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Block | Storm Fang 2H Sword | 18.2 | 14.9 – 21 | 4.94 | 3% / 46% | 90,875 | 58.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Block | Storm Fang 2H Sword | 21.9 | 17.9 – 25.3 | 5.03 | 37% / 42% | 88,494 | 56.9 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Block | Storm Fang 2H Sword | 34.7 | 28.3 – 39.9 | 2.59 | 57% / 67% | 121,462 | 78.1 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Block | Storm Fang 2H Sword | 18.4 | 15.1 – 21.3 | 5.97 | 36% / 43% | 93,266 | 60 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Block | Storm Fang 2H Sword | 28.4 | 23.1 – 32.7 | 4.41 | 45% / 38% | 85,579 | 55 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Block | Storm Fang 2H Sword | 34.2 | 27.9 – 39.4 | 3.21 | 63% / 65% | 127,961 | 82.3 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Block | Storm Fang 2H Sword | 10.5 | 8.5 – 12.1 | 10.52 | 23% / 63% | 150,562 | 96.8 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Block | Storm Fang 2H Sword | 44 | 35.9 – 50.7 | 2.84 | 68% / 59% | 110,298 | 70.9 |  | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Block | Storm Fang 2H Sword | 13.6 | 11.1 – 15.8 | 9.17 | 25% / 6% | 144,636 | 93 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Block | Storm Fang 2H Sword | 24.6 | 20.1 – 28.4 | 5.09 | 43% / 39% | 92,684 | 59.6 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Block | Storm Fang 2H Sword | 24.8 | 20.2 – 28.6 | 5.04 | 45% / 4% | 96,754 | 62.2 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Block | Storm Fang 2H Sword | 10 | 8.2 – 11.6 | 12.49 | 26% / 51% | 97,186 | 62.5 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Block | Storm Fang 2H Sword | 13.2 | 10.7 – 15.2 | 9.51 | 33% / 47% | 115,581 | 74.3 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Block | Storm Fang 2H Sword | 8.8 | 7.1 – 10.1 | 14.27 | 21% / 66% | 174,478 | 112.2 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Block | Storm Fang 2H Sword | 29.1 | 23.8 – 33.6 | 4.29 | 6% / 66% | 117,694 | 75.7 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Block | Storm Fang 2H Sword | 7 | 5.7 – 8.1 | 17.89 | 2% / 66% | 153,702 | 98.8 |  | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Accurate | Black Dragon Bow | 493.6 | 365.2 – 637.4 | 0.03 | 94% / 2% | 17 | 0 | 596 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Black Dragon Bow | 504.4 | 370.9 – 655.7 | 0.03 | 93% / 2% | 14 | 0 | 583 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Accurate | Black Dragon Bow | 501.2 | 369.2 – 650.3 | 0.03 | 93% / 1% | 6 | 0 | 587 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Black Dragon Bow | 467.6 | 350.7 – 596.4 | 0.03 | 93% / 2% | 57 | 0 | 628 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Black Dragon Bow | 473.6 | 354.6 – 605.7 | 0.03 | 93% / 3% | 30 | 0 | 621 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Black Dragon Bow | 451.2 | 338.4 – 571 | 0.03 | 93% / 3% | 72 | 0.1 | 648 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Black Dragon Bow | 459.1 | 344.2 – 583.1 | 0.03 | 92% / 3% | 38 | 0 | 638 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Accurate | Black Dragon Bow | 449.8 | 338.3 – 570.9 | 0.06 | 9% / 4% | 212 | 0.1 | 650 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Black Dragon Bow | 432.3 | 328.2 – 542.1 | 0.04 | 92% / 4% | 139 | 0.1 | 671 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Black Dragon Bow | 445.5 | 335.4 – 564.1 | 0.06 | 9% / 6% | 267 | 0.2 | 655 Spectre Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Accurate | Black Dragon Bow | 401.8 | 306.7 – 496.8 | 0.04 | 89% / 5% | 285 | 0.2 | 708 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Accurate | Black Dragon Bow | 435 | 329.7 – 547.4 | 0.06 | 9% / 5% | 151 | 0.1 | 668 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Accurate | Black Dragon Bow | 371.6 | 286.6 – 454.2 | 0.04 | 89% / 6% | 363 | 0.2 | 746 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Accurate | Black Dragon Bow | 381.2 | 293.6 – 470.7 | 0.07 | 86% / 12% | 1,724 | 1.1 | 734 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Black Dragon Bow | 331 | 257.4 – 400.2 | 0.14 | 82% / 11% | 2,546 | 1.6 | 795 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Black Dragon Bow | 373.9 | 289 – 460.2 | 0.09 | 86% / 1% | 1,948 | 1.2 | 743 Spectre Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Accurate | Black Dragon Bow | 266.2 | 213 – 313.2 | 0.17 | 77% / 15% | 4,686 | 3 | 874 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Accurate | Black Dragon Bow | 315.9 | 248.3 – 378.9 | 0.14 | 85% / 1% | 1,318 | 0.8 | 814 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Accurate | Black Dragon Bow | 350.9 | 270.9 – 428.8 | 0.07 | 85% / 1% | 1,544 | 1 | 771 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Accurate | Black Dragon Bow | 331.8 | 257.9 – 401.4 | 0.1 | 76% / 16% | 3,518 | 2.3 | 794 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Accurate | Black Dragon Bow | 238.9 | 193.5 – 279 | 0.19 | 79% / 21% | 8,747 | 5.6 | 908 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Black Dragon Bow | 230.9 | 188.2 – 268.3 | 0.2 | 78% / 2% | 6,097 | 3.9 | 918 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Accurate | Black Dragon Bow | 348.1 | 268.7 – 425.1 | 0.1 | 84% / 13% | 2,387 | 1.5 | 774 Spectre Arrows | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Black Dragon Bow | 202.6 | 166 – 233.8 | 0.22 | 78% / 16% | 9,844 | 6.3 | 952 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Accurate | Black Dragon Bow | 216.1 | 177.1 – 250.4 | 0.16 | 74% / 15% | 5,938 | 3.8 | 936 Spectre Arrows | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Accurate | Black Dragon Bow | 162.8 | 134.1 – 186.3 | 0.28 | 67% / 17% | 10,146 | 6.5 | 1,001 Spectre Arrows | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Accurate | Black Dragon Bow | 202 | 165.6 – 233.1 | 0.22 | 78% / 19% | 10,212 | 6.6 | 953 Spectre Arrows | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Accurate | Black Dragon Bow | 120.4 | 98.3 – 137.6 | 0.54 | 7% / 32% | 18,952 | 12.2 | 1,053 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Accurate | Black Dragon Bow | 180 | 148.7 – 205.9 | 0.19 | 69% / 17% | 9,713 | 6.2 | 980 Spectre Arrows | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Accurate | Black Dragon Bow | 191 | 157 – 219.4 | 0.24 | 78% / 19% | 5,995 | 3.9 | 966 Spectre Arrows | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Accurate | Black Dragon Bow | 130.3 | 106.7 – 148.6 | 0.34 | 62% / 34% | 22,339 | 14.4 | 1,041 Spectre Arrows | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Accurate | Black Dragon Bow | 138.3 | 113.5 – 158.3 | 0.4 | 65% / 19% | 11,538 | 7.4 | 1,031 Spectre Arrows | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Black Dragon Bow | 97 | 78.9 – 111 | 0.67 | 75% / 25% | 17,238 | 11.1 | 1,081 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Black Dragon Bow | 135.4 | 111.1 – 154.8 | 0.41 | 69% / 3% | 21,211 | 13.6 | 1,034 Spectre Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Accurate | Black Dragon Bow | 253.3 | 203.8 – 297.6 | 0.26 | 72% / 26% | 17,896 | 11.5 | 890 Spectre Arrows | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Accurate | Black Dragon Bow | 104.6 | 85.2 – 119.8 | 0.53 | 59% / 22% | 20,052 | 12.9 | 1,072 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Accurate | Black Dragon Bow | 77.4 | 63.1 – 88.9 | 0.84 | 6% / 44% | 40,888 | 26.3 | 1,105 Spectre Arrows | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Accurate | Black Dragon Bow | 35.5 | 31.5 – 117.4 | 1.83 | 68% / 26% | 31,056 | 20 | 1,157 Spectre Arrows | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Black Dragon Bow | 95.3 | 77.6 – 109 | 0.84 | 7% / 32% | 24,218 | 15.6 | 1,084 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Accurate | Black Dragon Bow | 55.1 | 49 – 136.5 | 1 | 75% / 44% | 33,650 | 21.6 | 1,133 Spectre Arrows | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Accurate | Black Dragon Bow | 74.2 | 66 – 128.8 | 0.88 | 76% / 31% | 28,307 | 18.2 | 1,109 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Black Dragon Bow | 72 | 58.6 – 82.7 | 1.11 | 57% / 34% | 46,779 | 30.1 | 1,112 Spectre Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Accurate | Black Dragon Bow | 69.9 | 56.8 – 80.3 | 0.79 | 49% / 27% | 34,170 | 22 | 1,114 Spectre Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Accurate | Black Dragon Bow | 56 | 45.6 – 64.5 | 1.16 | 49% / 55% | 68,049 | 43.8 | 1,131 Spectre Arrows | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Accurate | Black Dragon Bow | 26.6 | 23.6 – 99.2 | 2.44 | 68% / 57% | 70,757 | 45.5 | 1,167 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Accurate | Black Dragon Bow | 56.4 | 45.9 – 64.9 | 1.42 | 43% / 52% | 63,000 | 40.5 | 1,131 Spectre Arrows | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Accurate | Black Dragon Bow | 83.3 | 68 – 95.5 | 0.96 | 66% / 33% | 28,953 | 18.6 | 1,098 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Accurate | Black Dragon Bow | 34.9 | 28.4 – 40.1 | 2.29 | 34% / 35% | 56,736 | 36.5 | 1,157 Spectre Arrows | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Accurate | Black Dragon Bow | 13.3 | 11.8 – 87 | 4.87 | 75% / 41% | 54,683 | 35.2 | 1,184 Spectre Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Accurate | Black Dragon Bow | 44.3 | 36.1 – 51 | 1.81 | 42% / 31% | 42,556 | 27.4 | 1,146 Spectre Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Accurate | Black Dragon Bow | 75.7 | 61.6 – 86.9 | 1.06 | 65% / 34% | 33,452 | 21.5 | 1,107 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Black Dragon Bow | 60.5 | 49.1 – 69.6 | 1.32 | 66% / 37% | 53,762 | 34.6 | 1,126 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Accurate | Black Dragon Bow | 66.6 | 54.1 – 76.5 | 1.2 | 64% / 36% | 35,322 | 22.7 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Accurate | Black Dragon Bow | 58.5 | 47.5 – 67.3 | 1.37 | 57% / 43% | 52,853 | 34 | 1,128 Spectre Arrows | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Accurate | Black Dragon Bow | 28 | 22.8 – 32.2 | 2.32 | 38% / 64% | 98,553 | 63.4 | 1,166 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Accurate | Black Dragon Bow | 76.7 | 62.5 – 88 | 1.17 | 66% / 59% | 90,107 | 57.9 | 1,106 Spectre Arrows | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Accurate | Black Dragon Bow | 57.4 | 46.7 – 66 | 1.57 | 66% / 45% | 82,200 | 52.9 | 1,130 Spectre Arrows | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Accurate | Black Dragon Bow | 37.5 | 30.5 – 43.1 | 2.4 | 51% / 67% | 135,544 | 87.1 | 1,154 Spectre Arrows | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Accurate | Black Dragon Bow | 30.3 | 24.7 – 34.9 | 2.97 | 52% / 51% | 104,696 | 67.3 | 1,163 Spectre Arrows | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Accurate | Black Dragon Bow | 44.2 | 36.1 – 51 | 2.03 | 62% / 52% | 108,081 | 69.5 | 1,146 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Accurate | Black Dragon Bow | 19.2 | 15.7 – 22.2 | 4.69 | 31% / 69% | 135,377 | 87 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Accurate | Black Dragon Bow | 24.7 | 20.1 – 28.5 | 3.65 | 42% / 66% | 154,834 | 99.5 | 1,170 Spectre Arrows | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Accurate | Black Dragon Bow | 19.1 | 15.6 – 22 | 5.77 | 34% / 53% | 107,204 | 68.9 | 1,177 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Accurate | Black Dragon Bow | 29.4 | 23.9 – 33.8 | 3.07 | 46% / 53% | 94,433 | 60.7 | 1,164 Spectre Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Accurate | Black Dragon Bow | 23.5 | 19.2 – 27.1 | 3.83 | 48% / 54% | 116,401 | 74.8 | 1,171 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Accurate | Black Dragon Bow | 10.6 | 8.7 – 12.3 | 10.35 | 22% / 5% | 115,287 | 74.1 | 1,187 Spectre Arrows | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Accurate | Black Dragon Bow | 14.8 | 12.1 – 17.1 | 6.08 | 29% / 71% | 144,101 | 92.6 | 1,182 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Accurate | Black Dragon Bow | 8.9 | 7.3 – 10.3 | 12.32 | 22% / 51% | 120,741 | 77.6 | 1,189 Spectre Arrows | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Accurate | Black Dragon Bow | 13.8 | 11.2 – 15.9 | 9.08 | 26% / 45% | 112,018 | 72 | 1,183 Spectre Arrows | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Accurate | Black Dragon Bow | 11.3 | 9.2 – 13.1 | 9.71 | 25% / 69% | 151,442 | 97.4 | 1,186 Spectre Arrows | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Accurate | Black Dragon Bow | 21.2 | 17.3 – 24.5 | 5.19 | 43% / 56% | 112,100 | 72.1 | 1,174 Spectre Arrows | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Accurate | Black Dragon Bow | 18.6 | 15.2 – 21.5 | 6.73 | 34% / 63% | 133,671 | 85.9 | 1,177 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Accurate | Black Dragon Bow | 28.6 | 23.3 – 33 | 4.37 | 5% / 52% | 105,557 | 67.9 | 1,165 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Accurate | Black Dragon Bow | 12.1 | 9.9 – 14 | 10.3 | 25% / 46% | 120,846 | 77.7 | 1,185 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Accurate | Black Dragon Bow | 11.9 | 9.7 – 13.8 | 10.48 | 26% / 46% | 122,505 | 78.8 | 1,185 Spectre Arrows | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Accurate | Black Dragon Bow | 13 | 10.6 – 15 | 9.62 | 42% / 58% | 120,474 | 77.5 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Accurate | Black Dragon Bow | 6.3 | 5.1 – 7.3 | 19.89 | 19% / 55% | 145,772 | 93.7 | 1,192 Spectre Arrows | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Accurate | Black Dragon Bow | 17.7 | 14.5 – 20.5 | 7.06 | 39% / 59% | 133,536 | 85.8 | 1,178 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Accurate | Black Dragon Bow | 10.4 | 8.5 – 12.1 | 11.97 | 26% / 7% | 137,831 | 88.6 | 1,187 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Accurate | Black Dragon Bow | 14.2 | 11.6 – 16.4 | 8.81 | 38% / 6% | 118,394 | 76.1 | 1,183 Spectre Arrows | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 460.5 | 345.2 – 583.9 | 0.03 | 93% / 2% | 18 | 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 459.1 | 344.2 – 581.6 | 0.03 | 94% / 2% | 15 | 0 | 532 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 463.8 | 347.8 – 589 | 0.03 | 93% / 1% | 7 | 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 443.6 | 333.9 – 559.2 | 0.03 | 93% / 2% | 60 | 0 | 548 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 441.1 | 332.1 – 555.5 | 0.03 | 93% / 3% | 31 | 0 | 550 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 426.5 | 324.1 – 533 | 0.04 | 92% / 3% | 75 | 0.1 | 565 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 430.5 | 326.1 – 538.1 | 0.04 | 93% / 3% | 40 | 0 | 561 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Powerful | Storm Lynx 2H Crossbow | 420.9 | 320.2 – 523.7 | 0.06 | 91% / 4% | 223 | 0.1 | 571 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 413.8 | 315.2 – 512.9 | 0.04 | 91% / 4% | 144 | 0.1 | 578 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Powerful | Storm Lynx 2H Crossbow | 412 | 313.9 – 512.9 | 0.06 | 89% / 6% | 284 | 0.2 | 580 Jadestone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 389.2 | 297.1 – 476.7 | 0.04 | 91% / 5% | 291 | 0.2 | 603 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Storm Lynx 2H Crossbow | 412.5 | 314.2 – 510.6 | 0.06 | 91% / 5% | 157 | 0.1 | 580 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Powerful | Storm Lynx 2H Crossbow | 365.9 | 283.1 – 445.4 | 0.04 | 89% / 6% | 366 | 0.2 | 627 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Powerful | Storm Lynx 2H Crossbow | 383.1 | 294.9 – 473.5 | 0.07 | 86% / 12% | 1,718 | 1.1 | 610 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 317.3 | 249.1 – 380.7 | 0.14 | 8% / 11% | 2,600 | 1.7 | 676 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Powerful | Storm Lynx 2H Crossbow | 358.1 | 276.8 – 439.9 | 0.1 | 83% / 1% | 1,999 | 1.3 | 635 Jadestone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 296.1 | 236 – 352 | 0.15 | 81% / 15% | 4,490 | 2.9 | 698 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 326.9 | 255 – 394 | 0.14 | 88% / 1% | 1,296 | 0.8 | 667 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Storm Lynx 2H Crossbow | 353.5 | 273 – 430.3 | 0.07 | 88% / 1% | 1,537 | 1 | 640 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Storm Lynx 2H Crossbow | 342.6 | 264.2 – 417 | 0.1 | 81% / 16% | 3,460 | 2.2 | 651 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 252.3 | 203.2 – 296.6 | 0.18 | 79% / 21% | 8,589 | 5.5 | 743 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 237.5 | 192.6 – 277.1 | 0.19 | 74% / 2% | 6,044 | 3.9 | 758 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Storm Lynx 2H Crossbow | 346.8 | 267.6 – 421.7 | 0.1 | 86% / 13% | 2,392 | 1.5 | 646 Jadestone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 192.7 | 158.5 – 221.5 | 0.23 | 71% / 16% | 9,969 | 6.4 | 804 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Storm Lynx 2H Crossbow | 239.9 | 194.4 – 279.9 | 0.15 | 82% / 15% | 5,753 | 3.7 | 755 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 196.2 | 161.5 – 225.9 | 0.23 | 77% / 17% | 9,731 | 6.3 | 800 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 204.4 | 167.4 – 236.2 | 0.22 | 76% / 19% | 10,180 | 6.5 | 792 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 128.5 | 105.3 – 146.6 | 0.51 | 69% / 32% | 18,774 | 12.1 | 869 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Storm Lynx 2H Crossbow | 206.6 | 169.3 – 238.9 | 0.17 | 78% / 17% | 9,391 | 6 | 789 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 211.4 | 173.3 – 245 | 0.21 | 82% / 19% | 5,840 | 3.8 | 784 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Storm Lynx 2H Crossbow | 155.7 | 127.9 – 178.4 | 0.29 | 71% / 34% | 21,673 | 13.9 | 841 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Storm Lynx 2H Crossbow | 171.9 | 141.9 – 196.4 | 0.32 | 75% / 19% | 11,078 | 7.1 | 825 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 90.6 | 74 – 103.8 | 0.72 | 62% / 25% | 17,363 | 11.2 | 908 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Powerful | Storm Lynx 2H Crossbow | 137 | 112.4 – 156.8 | 0.4 | 63% / 3% | 21,172 | 13.6 | 860 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 259.7 | 208.4 – 304.8 | 0.25 | 69% / 26% | 17,736 | 11.4 | 735 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Storm Lynx 2H Crossbow | 132.4 | 108.5 – 151 | 0.41 | 72% / 22% | 19,416 | 12.5 | 865 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 85.4 | 69.7 – 97.8 | 0.76 | 59% / 44% | 40,528 | 26.1 | 913 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 64.9 | 57.9 – 143.8 | 1 | 79% / 26% | 30,089 | 19.3 | 934 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 82.7 | 67.5 – 94.7 | 0.97 | 54% / 32% | 24,563 | 15.8 | 916 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Powerful | Storm Lynx 2H Crossbow | 78.2 | 69.7 – 144.7 | 0.7 | 75% / 44% | 32,809 | 21.1 | 920 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 98.3 | 87.4 – 146.4 | 0.66 | 81% / 31% | 27,554 | 17.7 | 900 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 58.6 | 47.6 – 67.5 | 1.36 | 42% / 34% | 47,469 | 30.5 | 940 Jadestone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Storm Lynx 2H Crossbow | 100.7 | 81.8 – 115.4 | 0.55 | 66% / 27% | 33,014 | 21.2 | 897 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 59.5 | 48.3 – 68.4 | 1.09 | 47% / 55% | 67,798 | 43.6 | 939 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 45.1 | 40 – 106.3 | 1.44 | 67% / 57% | 69,387 | 44.6 | 954 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 81.3 | 66.4 – 93.3 | 0.98 | 57% / 52% | 61,303 | 39.4 | 917 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 101.9 | 82.8 – 116.7 | 0.79 | 74% / 33% | 28,355 | 18.2 | 896 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 59.3 | 48.1 – 68.2 | 1.35 | 54% / 35% | 55,274 | 35.5 | 940 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 25.6 | 22.7 – 83.4 | 2.54 | 63% / 41% | 53,988 | 34.7 | 974 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 73.5 | 59.8 – 84.3 | 1.09 | 65% / 31% | 41,230 | 26.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 93.3 | 76.1 – 106.7 | 0.86 | 74% / 34% | 32,801 | 21.1 | 905 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 50.4 | 41.1 – 58.1 | 1.59 | 48% / 37% | 54,356 | 35 | 949 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 83.2 | 67.9 – 95.3 | 0.96 | 73% / 36% | 34,681 | 22.3 | 915 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Powerful | Storm Lynx 2H Crossbow | 58.1 | 47.3 – 66.9 | 1.38 | 51% / 43% | 52,872 | 34 | 941 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Powerful | Storm Lynx 2H Crossbow | 30.2 | 24.6 – 34.8 | 2.15 | 37% / 64% | 98,323 | 63.2 | 969 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 76.5 | 62.4 – 87.9 | 1.18 | 59% / 59% | 90,119 | 57.9 | 922 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 71.7 | 58.3 – 82.3 | 1.26 | 74% / 45% | 80,930 | 52 | 927 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 40.9 | 33.4 – 47.1 | 2.2 | 49% / 67% | 135,044 | 86.8 | 958 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 20.9 | 17.1 – 24.1 | 4.31 | 31% / 51% | 105,733 | 68 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 46.9 | 38.3 – 54.1 | 1.92 | 58% / 52% | 107,774 | 69.3 | 952 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 20.6 | 16.8 – 23.8 | 4.37 | 3% / 69% | 135,182 | 86.9 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 49.1 | 40.1 – 56.7 | 1.83 | 76% / 66% | 150,880 | 97 | 950 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Powerful | Storm Lynx 2H Crossbow | 14.7 | 12 – 16.9 | 7.51 | 23% / 53% | 107,696 | 69.2 | 985 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 43.9 | 35.8 – 50.5 | 2.05 | 62% / 53% | 92,995 | 59.8 | 955 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 16 | 13 – 18.5 | 5.64 | 28% / 54% | 117,313 | 75.4 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Powerful | Storm Lynx 2H Crossbow | 19.4 | 15.8 – 22.4 | 5.68 | 36% / 5% | 114,248 | 73.5 | 980 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Powerful | Storm Lynx 2H Crossbow | 16.1 | 13.2 – 18.6 | 5.58 | 28% / 71% | 143,904 | 92.5 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Powerful | Storm Lynx 2H Crossbow | 16.3 | 13.3 – 18.8 | 6.75 | 35% / 51% | 119,826 | 77 | 983 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 24.9 | 20.3 – 28.7 | 5.03 | 43% / 45% | 110,732 | 71.2 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Powerful | Storm Lynx 2H Crossbow | 18.1 | 14.8 – 20.9 | 6.07 | 35% / 69% | 150,381 | 96.7 | 982 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Powerful | Storm Lynx 2H Crossbow | 32.8 | 26.8 – 37.8 | 3.35 | 59% / 56% | 110,744 | 71.2 | 966 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 16.5 | 13.4 – 19 | 7.59 | 27% / 63% | 133,964 | 86.1 | 983 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 28.3 | 23.1 – 32.6 | 4.42 | 44% / 52% | 105,596 | 67.9 | 971 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 21.6 | 17.6 – 25 | 5.79 | 41% / 46% | 119,666 | 76.9 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 24.3 | 19.9 – 28.1 | 5.14 | 48% / 46% | 120,936 | 77.8 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 8.8 | 7.1 – 10.2 | 14.25 | 25% / 58% | 120,999 | 77.8 | 991 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 11.6 | 9.5 – 13.4 | 10.75 | 32% / 55% | 144,973 | 93.2 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 28.3 | 23.1 – 32.6 | 4.42 | 56% / 59% | 132,069 | 84.9 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 9.3 | 7.6 – 10.8 | 13.4 | 2% / 7% | 137,989 | 88.7 | 990 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 23.1 | 18.9 – 26.7 | 5.41 | 55% / 6% | 117,304 | 75.4 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 460.4 | 345.2 – 583.9 | 0.03 | 93% / 2% | 18 | 0 | 531 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 458.2 | 343.5 – 581.6 | 0.03 | 93% / 2% | 15 | 0 | 533 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 463.7 | 347.7 – 589 | 0.03 | 93% / 1% | 7 | 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 443.4 | 333.8 – 559 | 0.03 | 93% / 2% | 58 | 0 | 548 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 441.2 | 332.2 – 555.7 | 0.03 | 93% / 2% | 30 | 0 | 550 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 426.9 | 324.4 – 533.3 | 0.04 | 92% / 3% | 73 | 0.1 | 565 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 428.9 | 325.8 – 537 | 0.04 | 92% / 3% | 39 | 0 | 563 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Long-Range | Storm Lynx 2H Crossbow | 415.4 | 316.3 – 516.8 | 0.06 | 89% / 4% | 219 | 0.1 | 577 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 414.6 | 315.8 – 514.3 | 0.04 | 91% / 4% | 140 | 0.1 | 577 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Long-Range | Storm Lynx 2H Crossbow | 413.2 | 314.7 – 513.5 | 0.06 | 89% / 6% | 276 | 0.2 | 579 Jadestone Bolts | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 383.1 | 293.7 – 473 | 0.04 | 88% / 5% | 286 | 0.2 | 609 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Long-Range | Storm Lynx 2H Crossbow | 408.2 | 311.2 – 506.2 | 0.06 | 89% / 5% | 154 | 0.1 | 584 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Storm Lynx 2H Crossbow | 366.4 | 283.5 – 445.9 | 0.04 | 89% / 6% | 356 | 0.2 | 626 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Storm Lynx 2H Crossbow | 386 | 296.5 – 477.8 | 0.07 | 87% / 12% | 1,664 | 1.1 | 606 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 321.5 | 251.7 – 386.7 | 0.14 | 81% / 11% | 2,513 | 1.6 | 672 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Long-Range | Storm Lynx 2H Crossbow | 358.4 | 277 – 440.2 | 0.1 | 84% / 1% | 1,944 | 1.2 | 635 Jadestone Bolts | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 273.7 | 217.7 – 323.7 | 0.16 | 73% / 14% | 4,511 | 2.9 | 721 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 316.7 | 248.8 – 379.9 | 0.14 | 84% / 1% | 1,281 | 0.8 | 677 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Long-Range | Storm Lynx 2H Crossbow | 342.9 | 264.4 – 417.4 | 0.07 | 84% / 1% | 1,521 | 1 | 650 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Long-Range | Storm Lynx 2H Crossbow | 318.3 | 249.8 – 382.2 | 0.11 | 73% / 16% | 3,494 | 2.2 | 676 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 257.4 | 206.8 – 301.5 | 0.17 | 81% / 2% | 8,299 | 5.3 | 738 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 242.8 | 196.7 – 284.4 | 0.18 | 76% / 19% | 5,838 | 3.8 | 752 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Long-Range | Storm Lynx 2H Crossbow | 334 | 259.2 – 404.5 | 0.1 | 82% / 12% | 2,374 | 1.5 | 660 Jadestone Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 193.4 | 159.1 – 222.4 | 0.23 | 71% / 16% | 9,691 | 6.2 | 803 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Long-Range | Storm Lynx 2H Crossbow | 216.3 | 177.2 – 250.7 | 0.16 | 72% / 14% | 5,776 | 3.7 | 780 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 166.8 | 137.5 – 190.7 | 0.27 | 63% / 16% | 9,824 | 6.3 | 830 Jadestone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 207.4 | 170.1 – 239.9 | 0.22 | 78% / 18% | 9,866 | 6.3 | 788 Jadestone Bolts | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 134.7 | 110.4 – 153.8 | 0.48 | 73% / 32% | 18,135 | 11.7 | 863 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Long-Range | Storm Lynx 2H Crossbow | 179.7 | 148.5 – 205.5 | 0.2 | 66% / 17% | 9,454 | 6.1 | 817 Jadestone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 193.8 | 159.5 – 222.9 | 0.23 | 74% / 18% | 5,812 | 3.7 | 802 Jadestone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Long-Range | Storm Lynx 2H Crossbow | 126 | 103 – 143.8 | 0.36 | 56% / 33% | 21,845 | 14 | 872 Jadestone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Long-Range | Storm Lynx 2H Crossbow | 142.8 | 117.3 – 163.4 | 0.39 | 6% / 19% | 11,167 | 7.2 | 854 Jadestone Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 97 | 78.9 – 111 | 0.67 | 67% / 24% | 16,772 | 10.8 | 901 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Long-Range | Storm Lynx 2H Crossbow | 143.1 | 117.6 – 163.8 | 0.38 | 67% / 29% | 20,450 | 13.2 | 854 Jadestone Bolts | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 266 | 212.9 – 312.9 | 0.24 | 71% / 25% | 17,106 | 11 | 729 Jadestone Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Long-Range | Storm Lynx 2H Crossbow | 103.2 | 84 – 118.3 | 0.53 | 54% / 21% | 19,540 | 12.6 | 895 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 92.7 | 75.6 – 106 | 0.7 | 65% / 43% | 39,112 | 25.1 | 906 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 54.7 | 48.7 – 122.4 | 1.19 | 66% / 25% | 29,603 | 19 | 944 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 91.5 | 74.7 – 104.8 | 0.87 | 61% / 31% | 23,663 | 15.2 | 907 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Storm Lynx 2H Crossbow | 80.5 | 71.7 – 148.7 | 0.68 | 77% / 43% | 31,840 | 20.5 | 918 Jadestone Bolts | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 89.3 | 79.3 – 133.9 | 0.73 | 73% / 3% | 27,083 | 17.4 | 909 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 59.7 | 48.5 – 68.7 | 1.34 | 42% / 33% | 46,133 | 29.7 | 939 Jadestone Bolts | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Long-Range | Storm Lynx 2H Crossbow | 68.1 | 55.3 – 78.2 | 0.81 | 43% / 27% | 33,313 | 21.4 | 931 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 68.3 | 55.5 – 78.5 | 0.95 | 55% / 54% | 65,807 | 42.3 | 930 Jadestone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 47.5 | 42.3 – 111.8 | 1.37 | 71% / 56% | 67,914 | 43.7 | 952 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 52 | 42.4 – 59.9 | 1.54 | 36% / 51% | 61,863 | 39.8 | 947 Jadestone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 82.8 | 67.6 – 94.9 | 0.97 | 59% / 32% | 28,186 | 18.1 | 916 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 33.4 | 27.2 – 38.5 | 2.39 | 29% / 34% | 55,287 | 35.5 | 966 Jadestone Bolts | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 27.4 | 24.3 – 88.8 | 2.37 | 68% / 4% | 52,432 | 33.7 | 972 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 45 | 36.7 – 51.9 | 1.78 | 39% / 3% | 41,373 | 26.6 | 954 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 74.5 | 60.7 – 85.6 | 1.07 | 58% / 34% | 32,588 | 20.9 | 924 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 57.6 | 46.8 – 66.3 | 1.39 | 55% / 36% | 52,476 | 33.7 | 941 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 65.8 | 53.4 – 75.5 | 1.22 | 57% / 35% | 34,400 | 22.1 | 933 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Storm Lynx 2H Crossbow | 62.9 | 51 – 72.3 | 1.27 | 55% / 42% | 51,177 | 32.9 | 936 Jadestone Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Storm Lynx 2H Crossbow | 35.9 | 29.2 – 41.3 | 1.81 | 44% / 63% | 96,406 | 62 | 963 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 80.8 | 65.9 – 92.7 | 1.11 | 63% / 58% | 88,198 | 56.7 | 918 Jadestone Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 58.4 | 47.5 – 67.2 | 1.54 | 59% / 44% | 79,894 | 51.4 | 940 Jadestone Bolts | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 61.7 | 50 – 70.9 | 1.46 | 76% / 66% | 130,567 | 83.9 | 937 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 24.9 | 20.4 – 28.8 | 3.61 | 37% / 5% | 102,805 | 66.1 | 975 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 49.1 | 40.1 – 56.7 | 1.83 | 61% / 51% | 105,049 | 67.5 | 950 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 24.6 | 20.1 – 28.4 | 3.66 | 35% / 69% | 133,249 | 85.7 | 975 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 23.1 | 18.8 – 26.6 | 3.9 | 35% / 65% | 153,253 | 98.5 | 976 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Long-Range | Storm Lynx 2H Crossbow | 15 | 12.2 – 17.3 | 7.34 | 24% / 52% | 105,291 | 67.7 | 985 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 26.5 | 21.6 – 30.5 | 3.4 | 37% / 51% | 92,613 | 59.5 | 973 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 19.1 | 15.6 – 22.1 | 4.7 | 34% / 53% | 114,509 | 73.6 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Long-Range | Storm Lynx 2H Crossbow | 10.4 | 8.5 – 12.1 | 10.56 | 19% / 48% | 112,401 | 72.3 | 989 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Long-Range | Storm Lynx 2H Crossbow | 19.3 | 15.8 – 22.3 | 4.67 | 33% / 7% | 142,087 | 91.3 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Long-Range | Storm Lynx 2H Crossbow | 8.8 | 7.1 – 10.1 | 12.57 | 19% / 5% | 117,863 | 75.8 | 991 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 13.6 | 11.1 – 15.8 | 9.19 | 23% / 44% | 109,009 | 70.1 | 986 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Long-Range | Storm Lynx 2H Crossbow | 10.6 | 8.7 – 12.3 | 10.34 | 2% / 68% | 149,971 | 96.4 | 989 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Long-Range | Storm Lynx 2H Crossbow | 19.1 | 15.6 – 22.1 | 5.75 | 34% / 54% | 110,149 | 70.8 | 980 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 18.6 | 15.2 – 21.6 | 6.7 | 3% / 62% | 131,803 | 84.7 | 981 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 31.2 | 25.4 – 35.9 | 4 | 48% / 51% | 102,880 | 66.1 | 968 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 11.8 | 9.6 – 13.6 | 10.63 | 22% / 45% | 117,625 | 75.6 | 988 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 12.4 | 10.1 – 14.3 | 10.09 | 24% / 45% | 119,136 | 76.6 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 10.5 | 8.6 – 12.2 | 11.86 | 3% / 57% | 118,692 | 76.3 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 6.2 | 5.1 – 7.2 | 20.1 | 17% / 54% | 142,821 | 91.8 | 994 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 15.9 | 13 – 18.3 | 7.88 | 31% / 58% | 131,552 | 84.6 | 984 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 10.6 | 8.7 – 12.3 | 11.76 | 23% / 69% | 136,447 | 87.7 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 12.8 | 10.5 – 14.9 | 9.73 | 3% / 59% | 116,633 | 75 | 987 Jadestone Bolts | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 481.5 | 358.8 – 617.5 | 0.03 | 94% / 2% | 5 | 0 | 4,999 Air Rune, 555 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 474.1 | 354.8 – 605.3 | 0.03 | 93% / 2% | 26 | 0 | 5,073 Air Rune, 564 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 481.5 | 358.8 – 617.5 | 0.03 | 93% / 1% | 12 | 0 | 4,999 Air Rune, 555 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 464.2 | 348.1 – 590.6 | 0.03 | 93% / 3% | 22 | 0 | 5,172 Air Rune, 575 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 448.6 | 337 – 567 | 0.03 | 92% / 3% | 51 | 0 | 5,328 Air Rune, 592 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 443.3 | 333.7 – 558.8 | 0.03 | 93% / 3% | 31 | 0 | 5,381 Air Rune, 598 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Storm Elemental Staff + Fire Torrent | 441.1 | 333 – 555.6 | 0.03 | 91% / 2% | 61 | 0 | 5,403 Fire Rune, 600 Blood Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Empowered | Storm Elemental Staff + Air Torrent | 453.5 | 339.8 – 574.4 | 0.06 | 92% / 5% | 99 | 0.1 | 5,280 Air Rune, 587 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 423.2 | 321.9 – 527.6 | 0.04 | 92% / 5% | 65 | 0 | 5,582 Air Rune, 620 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Empowered | Storm Elemental Staff + Water Torrent | 433 | 328.6 – 547.7 | 0.06 | 86% / 7% | 429 | 0.3 | 5,484 Water Rune, 609 Blood Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Empowered | Storm Elemental Staff + Air Torrent | 415.3 | 316.3 – 515.5 | 0.04 | 91% / 5% | 135 | 0.1 | 5,661 Air Rune, 629 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Storm Elemental Staff + Earth Torrent | 426.3 | 324 – 536.4 | 0.06 | 88% / 5% | 227 | 0.1 | 5,552 Earth Rune, 617 Blood Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Storm Elemental Staff + Water Torrent | 370.8 | 287 – 455.8 | 0.04 | 85% / 6% | 505 | 0.3 | 6,107 Water Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Storm Elemental Staff + Fire Torrent | 368.6 | 285.2 – 455.5 | 0.07 | 8% / 14% | 2,670 | 1.7 | 6,129 Fire Rune, 681 Blood Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 295.6 | 235.7 – 351.3 | 0.15 | 71% / 12% | 4,048 | 2.6 | 6,860 Fire Rune, 762 Blood Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Empowered | Storm Elemental Staff + Earth Torrent | 397 | 303 – 493.9 | 0.09 | 87% / 11% | 1,152 | 0.7 | 5,844 Earth Rune, 649 Blood Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 233.9 | 190.2 – 272.3 | 0.19 | 62% / 17% | 7,089 | 4.6 | 7,478 Fire Rune, 831 Blood Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 308.5 | 243.7 – 368.7 | 0.15 | 79% / 9% | 1,617 | 1 | 6,731 Fire Rune, 748 Blood Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Storm Elemental Staff + Earth Torrent | 331.9 | 257.9 – 401.6 | 0.07 | 79% / 9% | 1,930 | 1.2 | 6,496 Earth Rune, 722 Blood Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Empowered | Storm Elemental Staff + Air Torrent | 281.7 | 225.2 – 332.8 | 0.12 | 62% / 19% | 5,285 | 3.4 | 6,999 Air Rune, 778 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 219.4 | 179.9 – 254.3 | 0.2 | 67% / 24% | 12,479 | 8 | 7,622 Fire Rune, 847 Blood Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Empowered | Storm Elemental Staff + Air Torrent | 180.3 | 148.9 – 206.2 | 0.25 | 62% / 22% | 8,914 | 5.7 | 8,014 Air Rune, 890 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Storm Elemental Staff + Air Torrent | 322.3 | 252.2 – 387.8 | 0.11 | 75% / 12% | 2,816 | 1.8 | 6,592 Air Rune, 732 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 251.9 | 202.9 – 296.2 | 0.18 | 79% / 17% | 6,772 | 4.3 | 7,296 Fire Rune, 811 Blood Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Storm Elemental Staff + Fire Torrent | 291.9 | 233.4 – 346 | 0.12 | 86% / 16% | 4,054 | 2.6 | 6,896 Fire Rune, 766 Blood Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Empowered | Storm Elemental Staff + Earth Torrent | 231.1 | 188.4 – 268.6 | 0.2 | 77% / 18% | 7,162 | 4.6 | 7,505 Earth Rune, 834 Blood Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 168.4 | 138.9 – 192.5 | 0.27 | 6% / 17% | 11,644 | 7.5 | 8,132 Fire Rune, 904 Blood Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 92.4 | 75.4 – 105.7 | 0.7 | 49% / 37% | 26,054 | 16.8 | 8,894 Water Rune, 988 Blood Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Empowered | Storm Elemental Staff + Air Torrent | 239.3 | 193.9 – 279.6 | 0.15 | 78% / 19% | 7,109 | 4.6 | 7,423 Air Rune, 825 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 166.3 | 137.1 – 190.1 | 0.27 | 62% / 17% | 6,705 | 4.3 | 8,154 Fire Rune, 906 Blood Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Storm Elemental Staff + Air Torrent | 79.5 | 64.9 – 91.3 | 0.57 | 38% / 39% | 31,124 | 20 | 9,022 Air Rune, 1,002 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Empowered | Storm Elemental Staff + Air Torrent | 189.9 | 156.1 – 218.1 | 0.29 | 75% / 21% | 8,824 | 5.7 | 7,917 Air Rune, 880 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Storm Elemental Staff + Air Torrent | 126.1 | 103.1 – 143.9 | 0.52 | 8% / 27% | 13,604 | 8.8 | 8,556 Air Rune, 951 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Empowered | Storm Elemental Staff + Air Torrent | 85.6 | 70 – 98.1 | 0.64 | 45% / 34% | 29,165 | 18.8 | 8,961 Air Rune, 996 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 180.9 | 149.3 – 207 | 0.36 | 44% / 24% | 20,764 | 13.3 | 8,008 Water Rune, 890 Blood Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Empowered | Storm Elemental Staff + Air Torrent | 146.2 | 120.2 – 167.3 | 0.38 | 72% / 24% | 16,005 | 10.3 | 8,355 Air Rune, 928 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 49 | 40 – 56.5 | 1.33 | 34% / 5% | 54,582 | 35.1 | 9,328 Water Rune, 1,036 Blood Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Storm Elemental Staff + Air Torrent | 77.8 | 69.3 – 169 | 0.83 | 83% / 28% | 25,085 | 16.1 | 9,039 Air Rune, 1,004 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Storm Elemental Staff + Air Torrent | 140.7 | 115.5 – 161 | 0.57 | 76% / 34% | 19,587 | 12.6 | 8,410 Air Rune, 934 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Storm Elemental Staff + Air Torrent | 57.7 | 51.3 – 117.5 | 0.95 | 62% / 51% | 42,911 | 27.6 | 9,240 Air Rune, 1,027 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 72.8 | 64.8 – 114.5 | 0.89 | 62% / 28% | 29,222 | 18.8 | 9,089 Water Rune, 1,010 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Empowered | Storm Elemental Staff + Fire Torrent | 100.8 | 82 – 115.6 | 0.79 | 59% / 37% | 38,910 | 25 | 8,809 Fire Rune, 979 Blood Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Empowered | Storm Elemental Staff + Air Torrent | 110.3 | 89.8 – 126.2 | 0.5 | 65% / 3% | 28,404 | 18.3 | 8,714 Air Rune, 968 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 31.7 | 25.9 – 36.5 | 2.05 | 26% / 6% | 84,798 | 54.5 | 9,501 Water Rune, 1,056 Blood Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 25.9 | 23 – 73.3 | 2.51 | 47% / 61% | 85,342 | 54.9 | 9,559 Water Rune, 1,062 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Storm Elemental Staff + Air Torrent | 32.5 | 26.5 – 37.4 | 2.46 | 23% / 58% | 79,311 | 51 | 9,493 Air Rune, 1,055 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Storm Elemental Staff + Earth Torrent | 55.3 | 45 – 63.6 | 1.45 | 39% / 3% | 30,305 | 19.5 | 9,265 Earth Rune, 1,030 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Empowered | Storm Elemental Staff + Fire Torrent | 72.4 | 58.9 – 83.2 | 1.1 | 52% / 38% | 48,332 | 31.1 | 9,093 Fire Rune, 1,010 Blood Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 49.5 | 44.1 – 126 | 1.31 | 8% / 44% | 46,688 | 30 | 9,322 Water Rune, 1,036 Blood Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Storm Elemental Staff + Air Torrent | 94.3 | 76.9 – 107.9 | 0.85 | 74% / 34% | 35,606 | 22.9 | 8,874 Air Rune, 986 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Storm Elemental Staff + Earth Torrent | 48.5 | 39.6 – 56 | 1.65 | 38% / 31% | 34,850 | 22.4 | 9,333 Earth Rune, 1,037 Blood Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Storm Elemental Staff + Air Torrent | 82 | 66.9 – 94 | 0.98 | 73% / 41% | 46,754 | 30.1 | 8,998 Air Rune, 1,000 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Storm Elemental Staff + Earth Torrent | 41.9 | 34.1 – 48.2 | 1.91 | 37% / 32% | 36,632 | 23.6 | 9,399 Earth Rune, 1,044 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Storm Elemental Staff + Air Torrent | 29.5 | 24.1 – 34 | 2.71 | 25% / 4% | 55,191 | 35.5 | 9,523 Air Rune, 1,058 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Storm Elemental Staff + Water Torrent | 15.8 | 12.9 – 18.3 | 4.11 | 2% / 68% | 116,362 | 74.8 | 9,660 Water Rune, 1,073 Blood Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Empowered | Storm Elemental Staff + Fire Torrent | 23.4 | 19.1 – 27 | 3.85 | 18% / 63% | 112,190 | 72.1 | 9,584 Fire Rune, 1,065 Blood Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Empowered | Storm Elemental Staff + Fire Torrent | 22 | 18 – 25.4 | 4.09 | 22% / 41% | 85,611 | 55 | 9,598 Fire Rune, 1,066 Blood Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Empowered | Storm Elemental Staff + Fire Torrent | 16.3 | 13.3 – 18.8 | 5.53 | 2% / 71% | 158,933 | 102.2 | 9,655 Fire Rune, 1,073 Blood Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Empowered | Storm Elemental Staff + Air Torrent | 46.5 | 38 – 53.6 | 1.94 | 63% / 55% | 92,214 | 59.3 | 9,353 Air Rune, 1,039 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Empowered | Storm Elemental Staff + Fire Torrent | 13.7 | 11.2 – 15.9 | 6.56 | 17% / 48% | 112,726 | 72.5 | 9,681 Fire Rune, 1,076 Blood Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Empowered | Storm Elemental Staff + Water Torrent | 10.8 | 8.8 – 12.5 | 8.36 | 16% / 73% | 155,206 | 99.8 | 9,710 Water Rune, 1,079 Blood Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Empowered | Storm Elemental Staff + Fire Torrent | 10.7 | 8.8 – 12.4 | 8.38 | 17% / 7% | 179,992 | 115.7 | 9,711 Fire Rune, 1,079 Blood Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Empowered | Storm Elemental Staff + Fire Torrent | 28.7 | 23.4 – 33.1 | 3.83 | 36% / 56% | 94,857 | 61 | 9,531 Fire Rune, 1,059 Blood Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Empowered | Storm Elemental Staff + Water Torrent | 15.4 | 12.6 – 17.9 | 5.83 | 22% / 48% | 96,300 | 61.9 | 9,664 Water Rune, 1,074 Blood Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Empowered | Storm Elemental Staff + Water Torrent | 42.1 | 34.3 – 48.5 | 2.14 | 6% / 57% | 102,284 | 65.8 | 9,397 Water Rune, 1,044 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Empowered | Storm Elemental Staff + Air Torrent | 21 | 17.1 – 24.2 | 5.25 | 35% / 53% | 104,008 | 66.9 | 9,608 Air Rune, 1,068 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Empowered | Storm Elemental Staff + Water Torrent | 8.2 | 6.7 – 9.4 | 11.02 | 15% / 74% | 163,855 | 105.3 | 9,736 Water Rune, 1,082 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Empowered | Storm Elemental Staff + Earth Torrent | 20.2 | 16.5 – 23.4 | 5.43 | 34% / 54% | 108,754 | 69.9 | 9,616 Earth Rune, 1,068 Blood Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 30.7 | 25.1 – 35.4 | 4.07 | 41% / 49% | 101,880 | 65.5 | 9,511 Earth Rune, 1,057 Blood Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Empowered | Storm Elemental Staff + Air Torrent | 5.7 | 4.6 – 6.6 | 19.32 | 13% / 72% | 172,651 | 111 | 9,761 Air Rune, 1,085 Blood Rune | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Empowered | Storm Elemental Staff + Earth Torrent | 11.1 | 9 – 12.8 | 9.93 | 2% / 52% | 114,630 | 73.7 | 9,707 Earth Rune, 1,079 Blood Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 9.7 | 7.9 – 11.2 | 12.91 | 16% / 67% | 154,733 | 99.5 | 9,721 Earth Rune, 1,080 Blood Rune | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 13.8 | 11.2 – 16 | 9.06 | 22% / 48% | 107,510 | 69.1 | 9,680 Earth Rune, 1,076 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 27.5 | 22.4 – 31.7 | 4.55 | 4% / 5% | 110,190 | 70.8 | 9,543 Earth Rune, 1,060 Blood Rune | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 40.7 | 33.2 – 46.9 | 3.07 | 63% / 5% | 109,735 | 70.5 | 9,411 Earth Rune, 1,046 Blood Rune | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 24.6 | 20 – 28.3 | 5.09 | 55% / 61% | 107,105 | 68.9 | 9,572 Earth Rune, 1,064 Blood Rune | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 14.4 | 11.8 – 16.6 | 8.69 | 31% / 58% | 131,525 | 84.6 | 9,674 Earth Rune, 1,075 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 9.2 | 7.5 – 10.7 | 13.58 | 18% / 56% | 137,135 | 88.2 | 9,726 Earth Rune, 1,081 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 5.3 | 4.3 – 6.2 | 23.42 | 12% / 73% | 155,653 | 100.1 | 9,765 Earth Rune, 1,085 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 7.4 | 6 – 8.6 | 16.86 | 18% / 56% | 121,488 | 78.1 | 9,744 Earth Rune, 1,083 Blood Rune | 0 | Drowned Abyss |
| Golbin | 1 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 519.2 | 378.5 – 678.9 | 0.03 | 93% / 2% | 5 | 0 | 5,649 Air Rune, 628 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 515.4 | 376.6 – 676.1 | 0.03 | 93% / 2% | 23 | 0 | 5,695 Air Rune, 633 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 524.7 | 381.3 – 691.9 | 0.03 | 92% / 1% | 11 | 0 | 5,582 Air Rune, 620 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 502.7 | 370 – 654.4 | 0.03 | 93% / 3% | 20 | 0 | 5,850 Air Rune, 650 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 482.3 | 359.2 – 620 | 0.03 | 91% / 3% | 46 | 0 | 6,100 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 488.6 | 362.6 – 631.6 | 0.03 | 92% / 3% | 28 | 0 | 6,023 Air Rune, 669 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Focused | Spectre Wand + Fire Torrent | 464.1 | 348 – 595.6 | 0.03 | 9% / 2% | 57 | 0 | 6,323 Fire Rune, 702 Blood Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Allevia | 25 | Focused | Spectre Wand + Air Torrent | 479.2 | 357.6 – 619.4 | 0.05 | 9% / 5% | 91 | 0.1 | 6,138 Air Rune, 682 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 446.9 | 336.2 – 565.7 | 0.03 | 9% / 5% | 60 | 0 | 6,534 Air Rune, 726 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Spectre Wand + Water Torrent | 440.4 | 332.6 – 559.9 | 0.06 | 83% / 7% | 411 | 0.3 | 6,613 Water Rune, 735 Blood Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Spectre Wand + Air Torrent | 448.1 | 337.1 – 567.9 | 0.03 | 91% / 5% | 124 | 0.1 | 6,518 Air Rune, 724 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Focused | Spectre Wand + Earth Torrent | 438.7 | 331.7 – 557 | 0.06 | 83% / 4% | 216 | 0.1 | 6,634 Earth Rune, 737 Blood Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Focused | Spectre Wand + Water Torrent | 359.7 | 278 – 442.1 | 0.04 | 79% / 6% | 500 | 0.3 | 7,600 Water Rune, 844 Blood Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Focused | Spectre Wand + Fire Torrent | 352.4 | 272.1 – 431.3 | 0.07 | 71% / 14% | 2,667 | 1.7 | 7,689 Fire Rune, 854 Blood Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 285.1 | 228.5 – 337.2 | 0.16 | 62% / 12% | 3,999 | 2.6 | 8,513 Fire Rune, 946 Blood Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Spectre Wand + Earth Torrent | 424.8 | 322.9 – 533.9 | 0.08 | 87% / 1% | 1,068 | 0.7 | 6,804 Earth Rune, 756 Blood Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 193.2 | 158.9 – 222.1 | 0.23 | 5% / 16% | 7,272 | 4.7 | 9,636 Fire Rune, 1,071 Blood Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 274.3 | 218.2 – 324.4 | 0.16 | 68% / 9% | 1,654 | 1.1 | 8,645 Fire Rune, 960 Blood Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Focused | Spectre Wand + Earth Torrent | 310.3 | 244.9 – 371.2 | 0.08 | 68% / 9% | 1,941 | 1.2 | 8,204 Earth Rune, 912 Blood Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 240.7 | 195 – 281.4 | 0.14 | 5% / 18% | 5,444 | 3.5 | 9,056 Air Rune, 1,006 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 173.6 | 143.4 – 198.4 | 0.26 | 5% / 23% | 12,871 | 8.3 | 9,876 Fire Rune, 1,097 Blood Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Spectre Wand + Air Torrent | 151.7 | 124.5 – 173.5 | 0.3 | 49% / 22% | 8,983 | 5.8 | 10,144 Air Rune, 1,127 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 297.5 | 236.9 – 353.8 | 0.12 | 63% / 11% | 2,843 | 1.8 | 8,361 Air Rune, 929 Blood Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 258.6 | 207.6 – 303.5 | 0.17 | 81% / 17% | 6,529 | 4.2 | 8,837 Fire Rune, 982 Blood Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Focused | Spectre Wand + Fire Torrent | 260.7 | 209.4 – 305.9 | 0.13 | 74% / 15% | 4,123 | 2.6 | 8,810 Fire Rune, 979 Blood Rune | 0 | Green Mangroves |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Spectre Wand + Earth Torrent | 235.2 | 191.1 – 274 | 0.19 | 79% / 18% | 6,931 | 4.5 | 9,123 Earth Rune, 1,014 Blood Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 114.5 | 93.4 – 130.9 | 0.39 | 38% / 17% | 12,081 | 7.8 | 10,600 Fire Rune, 1,178 Blood Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 56.9 | 46.3 – 65.5 | 1.14 | 3% / 36% | 26,361 | 16.9 | 11,304 Water Rune, 1,256 Blood Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Spectre Wand + Air Torrent | 251.1 | 202.4 – 295.2 | 0.14 | 8% / 18% | 6,807 | 4.4 | 8,928 Air Rune, 992 Blood Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Focused | Spectre Wand + Fire Torrent | 113.7 | 92.7 – 130.1 | 0.4 | 41% / 17% | 6,945 | 4.5 | 10,609 Fire Rune, 1,179 Blood Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Focused | Spectre Wand + Air Torrent | 57.9 | 47.1 – 66.6 | 0.78 | 28% / 38% | 31,010 | 19.9 | 11,292 Air Rune, 1,255 Blood Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 189.9 | 156 – 218.1 | 0.29 | 77% / 21% | 8,586 | 5.5 | 9,676 Air Rune, 1,075 Blood Rune | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Focused | Spectre Wand + Air Torrent | 89.7 | 73.3 – 102.8 | 0.72 | 56% / 27% | 13,800 | 8.9 | 10,903 Air Rune, 1,211 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 62.5 | 50.7 – 71.8 | 0.88 | 33% / 33% | 29,110 | 18.7 | 11,235 Air Rune, 1,248 Blood Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 115.2 | 93.9 – 131.7 | 0.56 | 27% / 23% | 21,863 | 14.1 | 10,591 Water Rune, 1,177 Blood Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 148.2 | 121.6 – 169.5 | 0.37 | 74% / 23% | 15,537 | 10 | 10,188 Air Rune, 1,132 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 29.7 | 24.2 – 34.2 | 2.19 | 21% / 49% | 54,332 | 34.9 | 11,636 Water Rune, 1,293 Blood Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Focused | Spectre Wand + Air Torrent | 47.4 | 42.1 – 138.5 | 1.37 | 68% / 28% | 25,230 | 16.2 | 11,421 Air Rune, 1,269 Blood Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 87.2 | 71.3 – 99.9 | 0.92 | 46% / 33% | 20,271 | 13 | 10,933 Air Rune, 1,215 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 29.2 | 25.9 – 80.9 | 1.88 | 42% / 49% | 43,169 | 27.8 | 11,642 Air Rune, 1,294 Blood Rune | 0 | Towering Divide |
| Spiky Slug | 61 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 40.8 | 36.2 – 77.3 | 1.59 | 42% / 27% | 29,434 | 18.9 | 11,501 Water Rune, 1,278 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Spectre Wand + Fire Torrent | 107.7 | 87.8 – 123.3 | 0.74 | 65% / 36% | 37,564 | 24.1 | 10,683 Fire Rune, 1,187 Blood Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Spectre Wand + Air Torrent | 112.5 | 91.7 – 128.8 | 0.49 | 69% / 29% | 27,564 | 17.7 | 10,623 Air Rune, 1,180 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 18.9 | 15.5 – 21.9 | 3.43 | 16% / 59% | 84,575 | 54.4 | 11,768 Water Rune, 1,308 Blood Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 9.8 | 8.7 – 45.4 | 6.61 | 29% / 61% | 85,478 | 55 | 11,880 Water Rune, 1,320 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 23.3 | 19 – 26.9 | 3.44 | 17% / 57% | 78,649 | 50.6 | 11,716 Air Rune, 1,302 Blood Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Focused | Spectre Wand + Earth Torrent | 32.3 | 26.3 – 37.2 | 2.48 | 23% / 29% | 30,217 | 19.4 | 11,605 Earth Rune, 1,289 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Spectre Wand + Fire Torrent | 79.2 | 64.7 – 91 | 1.01 | 59% / 37% | 46,673 | 30 | 11,031 Fire Rune, 1,226 Blood Rune | 0 | Desert Plains |
| Blackstone Golem | 71 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 23.6 | 20.9 – 91.6 | 2.75 | 57% / 43% | 46,691 | 30 | 11,711 Water Rune, 1,301 Blood Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 52.8 | 43.1 – 60.8 | 1.51 | 42% / 33% | 36,267 | 23.3 | 11,354 Air Rune, 1,262 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Focused | Spectre Wand + Earth Torrent | 28.1 | 23 – 32.4 | 2.84 | 22% / 31% | 34,649 | 22.3 | 11,656 Earth Rune, 1,295 Blood Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 45.2 | 36.9 – 52.1 | 1.77 | 4% / 4% | 47,351 | 30.4 | 11,447 Air Rune, 1,272 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Focused | Spectre Wand + Earth Torrent | 24.3 | 19.8 – 28 | 3.29 | 22% / 31% | 36,309 | 23.3 | 11,703 Earth Rune, 1,300 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Focused | Spectre Wand + Air Torrent | 16.8 | 13.8 – 19.5 | 4.75 | 15% / 39% | 54,414 | 35 | 11,794 Air Rune, 1,310 Blood Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Focused | Spectre Wand + Water Torrent | 9.2 | 7.5 – 10.6 | 7.1 | 12% / 67% | 115,862 | 74.5 | 11,888 Water Rune, 1,321 Blood Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Focused | Spectre Wand + Fire Torrent | 16.6 | 13.6 – 19.2 | 5.42 | 13% / 63% | 111,437 | 71.6 | 11,797 Fire Rune, 1,311 Blood Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Focused | Spectre Wand + Fire Torrent | 12.4 | 10.1 – 14.4 | 7.24 | 13% / 4% | 84,128 | 54.1 | 11,848 Fire Rune, 1,316 Blood Rune | 0 | Windy Plains |
| Zephyr | 81 | Telbran | 90 | Focused | Spectre Wand + Fire Torrent | 9.5 | 7.7 – 10.9 | 9.51 | 12% / 7% | 158,552 | 101.9 | 11,884 Fire Rune, 1,320 Blood Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Focused | Spectre Wand + Air Torrent | 18.4 | 15.1 – 21.3 | 4.88 | 26% / 54% | 93,054 | 59.8 | 11,774 Air Rune, 1,308 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Focused | Spectre Wand + Fire Torrent | 7.9 | 6.4 – 9.1 | 11.45 | 1% / 46% | 110,354 | 71 | 11,904 Fire Rune, 1,323 Blood Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Focused | Spectre Wand + Water Torrent | 6.2 | 5 – 7.2 | 14.54 | 1% / 72% | 154,620 | 99.4 | 11,924 Water Rune, 1,325 Blood Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Focused | Spectre Wand + Fire Torrent | 7.5 | 6.1 – 8.7 | 12.02 | 12% / 69% | 178,821 | 115 | 11,908 Fire Rune, 1,323 Blood Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Focused | Spectre Wand + Fire Torrent | 32.4 | 26.4 – 37.3 | 3.39 | 43% / 55% | 92,669 | 59.6 | 11,603 Fire Rune, 1,289 Blood Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Focused | Spectre Wand + Water Torrent | 8.6 | 7 – 9.9 | 10.51 | 13% / 47% | 94,410 | 60.7 | 11,895 Water Rune, 1,322 Blood Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Focused | Spectre Wand + Water Torrent | 15.9 | 13 – 18.4 | 5.64 | 24% / 56% | 103,247 | 66.4 | 11,805 Water Rune, 1,312 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Focused | Spectre Wand + Air Torrent | 23.8 | 19.4 – 27.4 | 4.63 | 42% / 52% | 101,476 | 65.2 | 11,709 Air Rune, 1,301 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Focused | Spectre Wand + Water Torrent | 4.7 | 3.8 – 5.4 | 19.11 | 9% / 73% | 163,152 | 104.9 | 11,942 Water Rune, 1,327 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Focused | Spectre Wand + Earth Torrent | 23.1 | 18.9 – 26.7 | 4.75 | 41% / 53% | 106,202 | 68.3 | 11,717 Earth Rune, 1,302 Blood Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 34.4 | 28 – 39.6 | 3.63 | 49% / 48% | 98,838 | 63.5 | 11,579 Earth Rune, 1,287 Blood Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Mariabelle | 110 | Focused | Spectre Wand + Air Torrent | 3.9 | 3.2 – 4.5 | 28.3 | 1% / 72% | 171,474 | 110.2 | 11,952 Air Rune, 1,328 Blood Rune | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Focused | Spectre Wand + Earth Torrent | 6.2 | 5 – 7.1 | 17.88 | 12% / 5% | 112,551 | 72.4 | 11,925 Earth Rune, 1,325 Blood Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 6.6 | 5.3 – 7.6 | 18.99 | 12% / 66% | 153,445 | 98.7 | 11,920 Earth Rune, 1,324 Blood Rune | 0 | Shipwreck Isles |
| Drowned Possessor | 91 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 7.8 | 6.4 – 9.1 | 15.98 | 13% / 47% | 105,276 | 67.7 | 11,904 Earth Rune, 1,323 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 30.6 | 25 – 35.3 | 4.08 | 47% / 49% | 107,128 | 68.9 | 11,625 Earth Rune, 1,292 Blood Rune | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 16.4 | 13.4 – 19 | 7.61 | 26% / 49% | 109,801 | 70.6 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 8.8 | 7.2 – 10.2 | 14.12 | 2% / 6% | 107,215 | 68.9 | 11,892 Earth Rune, 1,321 Blood Rune | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 16.4 | 13.4 – 19 | 7.62 | 37% / 57% | 128,948 | 82.9 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 5.1 | 4.2 – 5.9 | 24.45 | 11% / 54% | 135,016 | 86.8 | 11,938 Earth Rune, 1,326 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 3.6 | 3 – 4.2 | 34.26 | 9% / 72% | 154,632 | 99.4 | 11,955 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 4.1 | 3.3 – 4.7 | 30.63 | 11% / 55% | 119,592 | 76.9 | 11,950 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |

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
