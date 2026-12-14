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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Nguồn XP

Data không có công thức Slayer XP (master chỉ có độ dài task và Slayer Coins): chưa tính XP/s. Bảng dưới là tốc độ làm task: quái thuộc khu được master giao, master mở ở Slayer ≤ mốc. Giờ/task = độ dài task gốc / Giết/giờ (chưa tính đi lại, reroll). Khi có số đo, đặt `slayer_xp_per_hp` trong `scripts/combat_rates.py`.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stone Sword, Stone Mallet |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Normal Bow + Stone Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

6 dòng: quái lv 1–1 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Kuren | 15 | Block | Stone Sword | 274.7 | 218.6 – 324.8 | 0.06 | Defence (0.61), Hitpoints (0.203) | 64% / 4% | 1,920 | 165.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Block | Stone Sword | 273.9 | 217.8 – 323.9 | 0.06 | Defence (0.609), Hitpoints (0.202) | 6% / 51% | 2,792 | 240.5 |  | 0 | Golbin Forest |
| Golbin | 1 | Kuren | 15 | Accurate | Normal Bow | 210.4 | 172.5 – 243.6 | 0.07 | Ranged (0.468), Hitpoints (0.155) | 62% / 55% | 2,920 | 251.5 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Accurate | Normal Bow | 204.2 | 167.2 – 235.8 | 0.07 | Ranged (0.454), Hitpoints (0.151) | 54% / 63% | 3,810 | 328.2 | 950 Stone Arrows | 0 | Golbin Forest |
| Golbin | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 281 | 224.6 – 331.9 | 0.05 | Defence (0.187), Magic (0.437), Hitpoints (0.208) | 62% / 46% | 2,225 | 191.7 | 1,903 Air Rune, 951 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Kuren | 15 | Focused | Water Wand + Air Strike | 169.3 | 139.7 – 193.5 | 0.09 | Defence (0.113), Magic (0.263), Hitpoints (0.125) | 38% / 58% | 3,641 | 313.6 | 2,206 Air Rune, 1,103 Mind Rune | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper Dagger, Copper 2H Sword, Copper Mallet |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Oak Bow + Copper Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

15 dòng: quái lv 2–10 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Kuren | 15 | Block | Copper 2H Sword | 328.5 | 255.9 – 396.6 | 0.05 | Defence (0.73), Hitpoints (0.243) | 73% / 67% | 3,703 | 90.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Block | Copper 2H Sword | 267.6 | 213.8 – 315.1 | 0.06 | Defence (1.189), Hitpoints (0.395) | 77% / 26% | 2,419 | 59 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Crush | Copper Mallet | 282 | 225.5 – 333.1 | 0.05 | Strength (1.253), Hitpoints (0.417) | 77% / 38% | 2,666 | 65 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Slash | Copper 2H Sword | 210.4 | 172.6 – 243.7 | 0.07 | Attack (0.351), Strength (0.818), Hitpoints (0.389) | 7% / 36% | 3,334 | 81.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Crush | Copper Mallet | 157.9 | 129.8 – 180.9 | 0.1 | Strength (1.053), Hitpoints (0.35) | 61% / 83% | 12,034 | 293.4 |  | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Kuren | 15 | Long-Range | Oak Bow | 353.6 | 273.1 – 433.2 | 0.04 | Defence (0.236), Ranged (0.55), Hitpoints (0.261) | 77% / 29% | 1,573 | 38.4 | 767 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Accurate | Oak Bow | 196.7 | 161.8 – 226.4 | 0.08 | Ranged (0.874), Hitpoints (0.291) | 69% / 44% | 4,508 | 109.9 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Accurate | Oak Bow | 214.2 | 175.5 – 248.3 | 0.07 | Ranged (0.952), Hitpoints (0.317) | 68% / 56% | 4,262 | 103.9 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Accurate | Oak Bow | 168.9 | 139.3 – 193 | 0.09 | Ranged (0.938), Hitpoints (0.312) | 68% / 52% | 5,048 | 123.1 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Accurate | Oak Bow | 155.9 | 128.1 – 178.6 | 0.1 | Ranged (1.039), Hitpoints (0.345) | 6% / 63% | 9,127 | 222.5 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Kuren | 15 | Empowered | Water Wand + Air Strike | 284.3 | 227.7 – 336.2 | 0.05 | Magic (0.632), Hitpoints (0.21) | 61% / 32% | 1,922 | 46.9 | 1,894 Air Rune, 947 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Kuren | 15 | Focused | Water Wand + Air Strike | 193.2 | 159 – 222.2 | 0.08 | Defence (0.258), Magic (0.601), Hitpoints (0.286) | 67% / 4% | 4,151 | 101.2 | 2,141 Air Rune, 1,071 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Kuren | 15 | Focused | Water Wand + Air Strike | 119.6 | 97.6 – 136.7 | 0.12 | Defence (0.16), Magic (0.372), Hitpoints (0.177) | 44% / 54% | 4,589 | 111.9 | 2,342 Air Rune, 1,171 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Kuren | 15 | Empowered | Water Wand + Air Strike | 151.5 | 124.3 – 173.3 | 0.1 | Magic (0.842), Hitpoints (0.28) | 6% / 54% | 5,405 | 131.8 | 2,255 Air Rune, 1,128 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Kuren | 15 | Empowered | Water Wand + Air Strike | 66.2 | 53.8 – 76.1 | 0.23 | Magic (0.442), Hitpoints (0.147) | 3% / 61% | 9,847 | 240.1 | 2,487 Air Rune, 1,243 Mind Rune | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron Dagger, Iron 2H Sword, Iron Mallet |
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Willow Bow + Iron Arrows, Iron 2H Crossbow + Topaz Bolts |
| Magic | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Air Staff, Water Battlewand |

15 dòng: quái lv 11–20 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Allevia | 25 | Crush | Iron Mallet | 271.5 | 216.1 – 320.7 | 0.09 | Strength (1.508), Hitpoints (0.501) | 73% / 29% | 2,654 | 34.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Slash | Iron 2H Sword | 217 | 177.8 – 251.5 | 0.07 | Attack (0.506), Strength (1.181), Hitpoints (0.561) | 72% / 25% | 1,540 | 20.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Block | Iron 2H Sword | 242.8 | 196.7 – 284.4 | 0.1 | Defence (1.619), Hitpoints (0.538) | 7% / 42% | 4,395 | 57.4 |  | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Stab | Iron Dagger | 179.2 | 148.1 – 205 | 0.08 | Attack (1.593), Hitpoints (0.53) | 61% / 26% | 2,908 | 38 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Crush | Iron Mallet | 156.7 | 128.8 – 179.5 | 0.16 | Strength (1.218), Hitpoints (0.405) | 54% / 85% | 14,436 | 188.4 |  | 0 | Slime Forest |
| Green Slime | 12 | Allevia | 25 | Powerful | Iron 2H Crossbow | 188.6 | 155 – 216.4 | 0.13 | Ranged (0.734), Strength (0.314), Hitpoints (0.348) | 65% / 36% | 4,158 | 54.3 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Accurate | Willow Bow | 173.9 | 143.6 – 198.7 | 0.09 | Ranged (1.353), Hitpoints (0.45) | 7% / 34% | 2,465 | 32.2 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Accurate | Willow Bow | 157.7 | 129.7 – 180.7 | 0.16 | Ranged (1.051), Hitpoints (0.35) | 52% / 55% | 7,234 | 94.4 | 1,007 Iron Arrows | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Powerful | Iron 2H Crossbow | 126.3 | 103.4 – 144.2 | 0.12 | Ranged (0.786), Strength (0.337), Hitpoints (0.373) | 58% / 41% | 5,752 | 75.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Powerful | Iron 2H Crossbow | 166.6 | 137.4 – 190.5 | 0.15 | Ranged (0.907), Strength (0.389), Hitpoints (0.431) | 62% / 48% | 6,606 | 86.2 | 830 Topaz Bolts | 0 | Slime Forest |
| Green Slime | 12 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 272.4 | 216.7 – 322 | 0.09 | Magic (1.513), Hitpoints (0.503) | 7% / 45% | 3,474 | 45.3 | 2,364 Air Rune, 788 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Kuren | 15 | Empowered | Air Staff + Air Bolt | 205.6 | 168.5 – 237.7 | 0.07 | Magic (1.599), Hitpoints (0.532) | 72% / 41% | 2,206 | 28.8 | 2,587 Air Rune, 862 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Allevia | 25 | Focused | Water Battlewand + Air Bolt | 74.1 | 60.3 – 85.1 | 0.34 | Defence (0.148), Magic (0.346), Hitpoints (0.164) | 24% / 66% | 10,648 | 139 | 3,698 Air Rune, 1,233 Chaos Rune | 0 | Slime Forest |
| Scarecrow | 15 | Kuren | 15 | Focused | Water Battlewand + Air Bolt | 178.8 | 147.8 – 204.4 | 0.08 | Defence (0.477), Magic (1.112), Hitpoints (0.528) | 63% / 47% | 4,941 | 64.5 | 3,271 Air Rune, 1,090 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Allevia | 25 | Empowered | Air Staff + Air Bolt | 92.7 | 75.7 – 106.1 | 0.27 | Magic (0.721), Hitpoints (0.24) | 31% / 4% | 6,718 | 87.7 | 2,963 Air Rune, 988 Chaos Rune | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel Spear, Steel Mallet, Steel 2H Sword |
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Maple Bow + Steel Arrows, Steel 2H Crossbow + Sapphire Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Air Battlestaff, Water Battlewand |

21 dòng: quái lv 21–30 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Kuren | 15 | Stab | Steel Spear | 98.9 | 80.4 – 113.2 | 0.15 | Attack (1.429), Hitpoints (0.475) | 42% / 84% | 21,589 | 97.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Stab | Steel Spear | 210.4 | 172.5 – 243.7 | 0.12 | Attack (2.338), Hitpoints (0.777) | 69% / 5% | 14,589 | 65.9 |  | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Stab | Steel Spear | 147.3 | 121 – 168.5 | 0.31 | Attack (2.291), Hitpoints (0.762) | 6% / 48% | 23,597 | 106.6 |  | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Block | Steel 2H Sword | 185.4 | 152.7 – 212.5 | 0.19 | Defence (2.06), Hitpoints (0.685) | 65% / 34% | 12,060 | 54.5 |  | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Slash | Steel Spear | 97.3 | 79.2 – 111.4 | 0.46 | Attack (0.617), Strength (1.439), Hitpoints (0.683) | 49% / 59% | 37,101 | 167.6 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Crush | Steel Mallet | 68.2 | 55.4 – 78.3 | 0.66 | Strength (1.364), Hitpoints (0.453) | 39% / 88% | 39,187 | 177.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Crush | Steel Mallet | 81.8 | 66.7 – 93.8 | 0.31 | Strength (1.272), Hitpoints (0.423) | 39% / 88% | 47,750 | 215.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Long-Range | Maple Bow | 140.7 | 115.5 – 161 | 0.11 | Defence (0.61), Ranged (1.422), Hitpoints (0.676) | 62% / 35% | 6,842 | 30.9 | 1,028 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Long-Range | Maple Bow | 136.3 | 111.8 – 155.9 | 0.18 | Defence (0.454), Ranged (1.06), Hitpoints (0.503) | 51% / 58% | 20,713 | 93.6 | 1,033 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Accurate | Maple Bow | 67.5 | 54.8 – 77.5 | 0.67 | Ranged (1.05), Hitpoints (0.349) | 32% / 58% | 34,762 | 157.1 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Accurate | Maple Bow | 112.9 | 92 – 129.1 | 0.31 | Ranged (1.254), Hitpoints (0.417) | 46% / 5% | 21,265 | 96.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Powerful | Steel 2H Crossbow | 44.3 | 36.1 – 51.1 | 1.02 | Ranged (0.655), Strength (0.281), Hitpoints (0.311) | 28% / 67% | 48,443 | 218.9 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Powerful | Steel 2H Crossbow | 92 | 75.1 – 105.3 | 0.49 | Ranged (1.288), Strength (0.552), Hitpoints (0.612) | 54% / 57% | 20,823 | 94.1 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Powerful | Steel 2H Crossbow | 109.7 | 89.4 – 125.6 | 0.23 | Ranged (1.195), Strength (0.512), Hitpoints (0.568) | 54% / 57% | 25,240 | 114 | 888 Sapphire Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Kuren | 15 | Empowered | Air Battlestaff + Water Bolt | 76.5 | 62.3 – 87.8 | 0.2 | Magic (1.105), Hitpoints (0.367) | 36% / 31% | 7,270 | 32.9 | 3,018 Water Rune, 1,006 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 66.1 | 53.7 – 76 | 0.38 | Magic (0.735), Hitpoints (0.244) | 23% / 74% | 31,849 | 143.9 | 4,070 Air Rune, 2,035 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 31.5 | 25.7 – 36.3 | 1.43 | Magic (0.491), Hitpoints (0.163) | 14% / 72% | 49,760 | 224.8 | 4,223 Air Rune, 2,112 Chaos Rune | 0 | Stinging Nest |
| Mangrove Strider | 26 | Satsgar | 35 | Focused | Water Battlewand + Air Blast | 161.5 | 132.9 – 184.9 | 0.22 | Defence (0.538), Magic (1.256), Hitpoints (0.597) | 51% / 58% | 19,517 | 88.2 | 4,455 Air Rune, 2,228 Chaos Rune | 0 | Green Mangroves |
| Giant Bee | 27 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 17.5 | 14.3 – 20.3 | 2.57 | Magic (0.37), Hitpoints (0.123) | 1% / 78% | 63,542 | 287.1 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Fells | 45 | Empowered | Air Battlestaff + Air Blast | 41 | 33.4 – 47.2 | 1.1 | Magic (0.819), Hitpoints (0.272) | 21% / 47% | 20,030 | 90.5 | 4,181 Air Rune, 2,091 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Allevia | 25 | Empowered | Air Battlestaff + Air Blast | 50.4 | 41.1 – 58.1 | 0.5 | Magic (0.783), Hitpoints (0.26) | 21% / 47% | 24,528 | 110.8 | 4,140 Air Rune, 2,070 Chaos Rune | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril Spear, Mithril Mallet, Mithril 2H Sword |
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Yew Bow + Mithril Arrows, Mithril 2H Crossbow + Ruby Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Water Battlestaff, Mystic Water Wand |

18 dòng: quái lv 31–40 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Satsgar | 35 | Slash | Mithril Spear | 190.4 | 156.5 – 218.7 | 0.18 | Attack (0.762), Strength (1.777), Hitpoints (0.844) | 61% / 48% | 16,883 | 76.3 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Stab | Mithril Spear | 126.7 | 103.7 – 144.7 | 0.35 | Attack (3.239), Hitpoints (1.077) | 64% / 54% | 35,671 | 161.2 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Stab | Mithril Spear | 116.2 | 94.8 – 132.8 | 0.39 | Attack (3.098), Hitpoints (1.03) | 61% / 56% | 26,426 | 119.4 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Crush | Mithril Mallet | 111.6 | 91 – 127.7 | 0.31 | Strength (1.736), Hitpoints (0.577) | 45% / 88% | 45,216 | 204.3 |  | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Block | Mithril 2H Sword | 87.3 | 71.3 – 100 | 0.52 | Defence (2.618), Hitpoints (0.871) | 54% / 38% | 32,104 | 145.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Crush | Mithril Mallet | 106.1 | 86.6 – 121.5 | 0.33 | Strength (2.712), Hitpoints (0.902) | 57% / 4% | 22,879 | 103.4 |  | 0 | Green Mangroves |
| Bug Swarm | 32 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 104.7 | 85.3 – 119.9 | 0.33 | Ranged (0.977), Strength (0.419), Hitpoints (0.464) | 38% / 58% | 25,087 | 113.3 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Long-Range | Yew Bow | 67.5 | 54.8 – 77.5 | 0.67 | Defence (0.517), Ranged (1.208), Hitpoints (0.574) | 41% / 63% | 49,557 | 223.9 | 1,117 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Accurate | Yew Bow | 51.3 | 41.9 – 59.2 | 0.88 | Ranged (1.369), Hitpoints (0.455) | 31% / 65% | 36,356 | 164.3 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 150.3 | 123.2 – 171.9 | 0.23 | Ranged (1.636), Strength (0.701), Hitpoints (0.777) | 59% / 5% | 20,377 | 92.1 | 847 Ruby Bolts | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Accurate | Yew Bow | 41.6 | 34 – 48 | 1.08 | Ranged (1.25), Hitpoints (0.415) | 31% / 56% | 54,684 | 247.1 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Powerful | Mithril 2H Crossbow | 62.7 | 50.9 – 72.1 | 0.56 | Ranged (1.122), Strength (0.481), Hitpoints (0.533) | 42% / 53% | 34,093 | 154 | 936 Ruby Bolts | 0 | Green Mangroves |
| Bug Swarm | 32 | Satsgar | 35 | Focused | Mystic Water Wand + Air Wave | 42.2 | 34.4 – 48.6 | 0.83 | Defence (0.169), Magic (0.394), Hitpoints (0.187) | 13% / 75% | 41,708 | 188.4 | 6,380 Air Rune, 1,276 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Fells | 45 | Empowered | Water Battlestaff + Air Wave | 27.4 | 22.4 – 31.6 | 1.64 | Magic (0.701), Hitpoints (0.233) | 16% / 79% | 76,834 | 347.2 | 5,302 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 22.9 | 18.7 – 26.4 | 1.97 | Defence (0.183), Magic (0.427), Hitpoints (0.203) | 12% / 78% | 53,151 | 240.2 | 6,511 Air Rune, 1,302 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 67.2 | 54.6 – 77.2 | 0.52 | Magic (1.046), Hitpoints (0.348) | 22% / 47% | 25,806 | 116.6 | 5,081 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Angry Wasp | 38 | Fells | 45 | Focused | Mystic Water Wand + Air Wave | 74.3 | 60.5 – 85.4 | 0.6 | Defence (0.669), Magic (1.561), Hitpoints (0.742) | 4% / 67% | 59,742 | 269.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Satsgar | 35 | Empowered | Water Battlestaff + Air Wave | 94.1 | 76.7 – 107.6 | 0.37 | Magic (2.404), Hitpoints (0.799) | 49% / 68% | 39,858 | 180.1 | 4,932 Air Rune, 986 Death Rune | 0 | Green Mangroves |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Ironsteel Polearm, Adamant Mallet, Adamant 2H Sword |
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Magic Bow + Sea Griffin Arrow, Adamant 2H Crossbow + Bone Bolts |
| Magic | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Mystic Water Staff, Mystic Water Wand |

21 dòng: quái lv 41–50 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Toxic Razorfish | 42 | Fells | 45 | Stab | Ironsteel Polearm | 103.9 | 84.6 – 119 | 0.43 | Attack (3.463), Hitpoints (1.151) | 62% / 31% | 22,343 | 81.8 |  | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Stab | Ironsteel Polearm | 34.5 | 28.1 – 39.7 | 1.3 | Attack (1.264), Hitpoints (0.42) | 23% / 89% | 99,951 | 365.9 |  | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Stab | Ironsteel Polearm | 66.4 | 53.9 – 76.3 | 0.98 | Attack (3.911), Hitpoints (1.3) | 6% / 59% | 43,313 | 158.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Stab | Ironsteel Polearm | 115.4 | 94.2 – 132 | 0.3 | Attack (3.591), Hitpoints (1.194) | 64% / 31% | 21,562 | 78.9 |  | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Crush | Adamant Mallet | 50.2 | 41 – 57.9 | 0.9 | Strength (1.951), Hitpoints (0.649) | 36% / 9% | 56,192 | 205.7 |  | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Slash | Ironsteel Polearm | 75 | 61.1 – 86.2 | 0.6 | Attack (1.051), Strength (2.452), Hitpoints (1.165) | 55% / 63% | 51,800 | 189.6 |  | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Stab | Ironsteel Polearm | 85.5 | 69.8 – 97.9 | 0.64 | Attack (3.42), Hitpoints (1.137) | 59% / 36% | 25,150 | 92.1 |  | 0 | Towering Divide |
| Toxic Razorfish | 42 | Fells | 45 | Powerful | Adamant 2H Crossbow | 55.7 | 45.3 – 64 | 0.81 | Ranged (1.299), Strength (0.557), Hitpoints (0.617) | 39% / 45% | 37,849 | 138.6 | 943 Bone Bolts | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Long-Range | Magic Bow | 68.9 | 56 – 79.1 | 0.65 | Defence (0.758), Ranged (1.768), Hitpoints (0.84) | 44% / 5% | 45,120 | 165.2 | 1,116 Sea Griffin Arrow | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Long-Range | Magic Bow | 32.6 | 26.6 – 37.5 | 1.99 | Defence (0.576), Ranged (1.345), Hitpoints (0.639) | 35% / 68% | 56,305 | 206.1 | 1,160 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Powerful | Adamant 2H Crossbow | 63.8 | 51.7 – 73.3 | 0.55 | Ranged (1.389), Strength (0.595), Hitpoints (0.66) | 43% / 46% | 36,442 | 133.4 | 935 Bone Bolts | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Powerful | Adamant 2H Crossbow | 78.8 | 64.3 – 90.5 | 0.57 | Ranged (2.146), Strength (0.919), Hitpoints (1.019) | 55% / 53% | 26,985 | 98.8 | 920 Bone Bolts | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Powerful | Adamant 2H Crossbow | 33.8 | 27.5 – 38.9 | 1.33 | Ranged (1.104), Strength (0.473), Hitpoints (0.524) | 3% / 71% | 66,250 | 242.5 | 966 Bone Bolts | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Powerful | Adamant 2H Crossbow | 43 | 35.1 – 49.6 | 1.28 | Ranged (1.205), Strength (0.516), Hitpoints (0.572) | 36% / 52% | 41,359 | 151.4 | 956 Bone Bolts | 0 | Towering Divide |
| Toxic Razorfish | 42 | Fells | 45 | Focused | Mystic Water Wand + Earth Wave | 86.4 | 70.6 – 99 | 0.52 | Defence (0.864), Magic (2.016), Hitpoints (0.957) | 44% / 59% | 39,083 | 143.1 | 6,080 Earth Rune, 1,216 Death Rune | 0 | Toxic Bog |
| Royal Bee | 43 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 28 | 22.8 – 32.2 | 1.61 | Magic (1.026), Hitpoints (0.341) | 17% / 39% | 40,628 | 148.7 | 5,299 Fire Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Drake | 45 | Hans | 65 | Empowered | Mystic Water Staff + Water Wave | 12.5 | 10.2 – 14.5 | 5.2 | Magic (0.736), Hitpoints (0.245) | 13% / 82% | 75,735 | 277.2 | 5,385 Water Rune, 1,077 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Satsgar | 35 | Focused | Mystic Water Wand + Air Surge | 106.3 | 86.8 – 121.8 | 0.33 | Defence (0.993), Magic (2.316), Hitpoints (1.1) | 46% / 59% | 37,475 | 137.2 | 7,133 Air Rune, 2,378 Death Rune | 0 | Green Mangroves |
| Toxic Moth | 45 | Fells | 45 | Empowered | Mystic Water Staff + Fire Wave | 28.7 | 23.4 – 33 | 1.57 | Magic (1.116), Hitpoints (0.371) | 18% / 39% | 22,949 | 84 | 5,295 Fire Rune, 1,059 Death Rune | 0 | Toxic Bog |
| Plaguewing | 50 | Fells | 45 | Empowered | Mystic Water Staff + Air Surge | 12 | 9.8 – 13.9 | 3.74 | Magic (0.562), Hitpoints (0.187) | 1% / 82% | 85,178 | 311.8 | 6,465 Air Rune, 2,155 Death Rune | 0 | Toxic Bog |
| Wolf | 50 | Galan | 55 | Focused | Mystic Water Wand + Air Surge | 63.6 | 51.6 – 73.1 | 0.86 | Defence (0.764), Magic (1.782), Hitpoints (0.846) | 4% / 63% | 42,188 | 154.4 | 7,481 Air Rune, 2,494 Death Rune | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune Spear, Rune 2H Sword, Rune Mallet |
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Hard Oak Bow + Rune Arrows, Rune 2H Crossbow + Emerald Bolts |
| Magic | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Skulls Staff, Water Fury Wand |

24 dòng: quái lv 51–60 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wyvern | 51 | Hans | 65 | Slash | Rune 2H Sword | 49.1 | 40.1 – 56.7 | 1.32 | Attack (1.064), Strength (2.483), Hitpoints (1.179) | 5% / 33% | 24,857 | 77 |  | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Stab | Rune Spear | 97.3 | 79.2 – 111.3 | 0.56 | Attack (4.864), Hitpoints (1.617) | 67% / 46% | 37,182 | 115.2 |  | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Stab | Rune Spear | 54.1 | 44.1 – 62.3 | 1.2 | Attack (1.202), Hitpoints (0.4) | 2% / 9% | 117,748 | 364.9 |  | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Stab | Rune Spear | 79.9 | 65.2 – 91.7 | 0.69 | Attack (4.172), Hitpoints (1.387) | 62% / 3% | 29,484 | 91.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Stab | Rune Spear | 53 | 43.2 – 61 | 1.23 | Attack (4.358), Hitpoints (1.449) | 57% / 59% | 61,347 | 190.1 |  | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Crush | Rune Mallet | 17.9 | 15.8 – 86.5 | 3.64 | Strength (1.031), Hitpoints (0.343) | 67% / 39% | 49,756 | 154.2 |  | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Slash | Rune 2H Sword | 41.6 | 33.9 – 47.9 | 1.93 | Attack (0.845), Strength (1.972), Hitpoints (0.937) | 4% / 41% | 35,229 | 109.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Crush | Rune Mallet | 29.1 | 25.8 – 91.2 | 1.89 | Strength (1.777), Hitpoints (0.591) | 7% / 6% | 50,227 | 155.6 |  | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Accurate | Hard Oak Bow | 38.4 | 31.3 – 44.2 | 1.69 | Ranged (2.773), Hitpoints (0.922) | 48% / 5% | 42,280 | 131 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Accurate | Hard Oak Bow | 48.5 | 39.6 – 56 | 1.13 | Ranged (2.425), Hitpoints (0.806) | 38% / 59% | 54,830 | 169.9 | 1,141 Rune Arrows | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Long-Range | Rune 2H Crossbow | 117.7 | 95.9 – 134.5 | 0.55 | Defence (0.784), Ranged (1.83), Hitpoints (0.869) | 44% / 52% | 53,173 | 164.8 | 880 Emerald Bolts | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Powerful | Rune 2H Crossbow | 51.2 | 41.8 – 59 | 1.07 | Ranged (1.871), Strength (0.802), Hitpoints (0.889) | 46% / 45% | 49,639 | 153.8 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Long-Range | Rune 2H Crossbow | 27.3 | 22.3 – 31.5 | 2.38 | Defence (0.674), Ranged (1.572), Hitpoints (0.747) | 34% / 69% | 80,049 | 248.1 | 972 Emerald Bolts | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Powerful | Rune 2H Crossbow | 7.1 | 6.3 – 64.8 | 9.14 | Ranged (0.287), Strength (0.123), Hitpoints (0.137) | 6% / 53% | 73,300 | 227.2 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Accurate | Hard Oak Bow | 32.5 | 26.5 – 37.4 | 2.46 | Ranged (2.204), Hitpoints (0.733) | 38% / 59% | 55,384 | 171.6 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Long-Range | Rune 2H Crossbow | 14.3 | 12.7 – 63.8 | 3.85 | Defence (0.262), Ranged (0.611), Hitpoints (0.29) | 57% / 69% | 64,022 | 198.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Wyvern | 51 | Hans | 65 | Empowered | Skulls Staff + Air Vortex | 51.8 | 42.2 – 59.6 | 1.26 | Magic (3.738), Hitpoints (1.243) | 48% / 64% | 43,789 | 135.7 | 7,234 Air Rune, 1,033 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 20.5 | 16.7 – 23.6 | 2.69 | Defence (0.307), Magic (0.716), Hitpoints (0.34) | 15% / 76% | 79,579 | 246.6 | 9,139 Air Rune, 1,306 Decay Rune | 0 | Towering Divide |
| Gas Ball | 54 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 42.2 | 34.4 – 48.6 | 1.54 | Magic (0.938), Hitpoints (0.312) | 14% / 41% | 49,449 | 153.2 | 6,264 Water Rune, 2,088 Death Rune | 0 | Blackstone Basin |
| Dire Wolf | 55 | Galan | 55 | Focused | Water Fury Wand + Air Vortex | 75 | 61.1 – 86.1 | 0.73 | Defence (1.175), Magic (2.741), Hitpoints (1.302) | 51% / 6% | 53,742 | 166.5 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Hans | 65 | Empowered | Skulls Staff + Water Surge | 9 | 7.4 – 10.4 | 7.2 | Magic (0.743), Hitpoints (0.247) | 11% / 83% | 106,831 | 331.1 | 6,485 Water Rune, 2,162 Death Rune | 0 | Dragon's Pass |
| Blackstone Roller | 58 | Hans | 65 | Empowered | Skulls Staff + Air Vortex | 17.1 | 15.1 – 83.1 | 3.81 | Magic (0.986), Hitpoints (0.328) | 59% / 66% | 76,155 | 236 | 7,504 Air Rune, 1,072 Decay Rune | 0 | Blackstone Basin |
| Sand Scorpion | 60 | Feriken | 80 | Empowered | Skulls Staff + Air Vortex | 48.7 | 39.8 – 56.2 | 1.64 | Magic (3.301), Hitpoints (1.098) | 38% / 7% | 54,770 | 169.7 | 7,257 Air Rune, 1,037 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Galan | 55 | Empowered | Skulls Staff + Air Vortex | 6.5 | 5.7 – 28 | 8.53 | Magic (0.394), Hitpoints (0.131) | 22% / 83% | 83,654 | 259.2 | 7,586 Air Rune, 1,084 Decay Rune | 0 | Towering Divide |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel Spear, Dawnsteel Mallet, Dawnsteel 2H Sword |
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Redwood Bow + Dawnsteel Arrows, Dawnsteel 2H Crossbow + Dragon Bone Bolts |
| Magic | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Water Fury Staff, Water Fury Wand |

24 dòng: quái lv 61–70 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Hans | 65 | Crush | Dawnsteel Mallet | 29.2 | 25.9 – 66.9 | 2.23 | Strength (2.045), Hitpoints (0.68) | 6% / 9% | 119,394 | 135 |  | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Block | Dawnsteel 2H Sword | 60.5 | 49.1 – 69.6 | 1.32 | Defence (4.574), Hitpoints (1.521) | 58% / 34% | 47,399 | 53.6 |  | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Stab | Dawnsteel Spear | 75.8 | 61.7 – 87 | 0.73 | Attack (5.051), Hitpoints (1.679) | 64% / 29% | 35,996 | 40.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Stab | Dawnsteel Spear | 53.9 | 44 – 62 | 1.21 | Attack (5.091), Hitpoints (1.693) | 59% / 6% | 74,413 | 84.1 |  | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Crush | Dawnsteel Mallet | 20.8 | 18.4 – 83.3 | 3.13 | Strength (1.594), Hitpoints (0.53) | 7% / 61% | 77,363 | 87.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Slash | Dawnsteel Spear | 59.9 | 48.7 – 69 | 1.33 | Attack (1.478), Strength (3.449), Hitpoints (1.639) | 56% / 6% | 72,521 | 82 |  | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Crush | Dawnsteel Mallet | 31.4 | 25.6 – 36.1 | 2.55 | Strength (2.788), Hitpoints (0.927) | 39% / 91% | 111,447 | 126 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Stab | Dawnsteel Spear | 42.8 | 34.9 – 49.3 | 1.87 | Attack (4.093), Hitpoints (1.361) | 51% / 37% | 59,860 | 67.7 |  | 0 | Desert Plains |
| Spiky Slug | 61 | Hans | 65 | Powerful | Dawnsteel 2H Crossbow | 43.1 | 38.3 – 90.1 | 1.51 | Ranged (2.114), Strength (0.906), Hitpoints (1.004) | 72% / 51% | 54,800 | 62 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Accurate | Redwood Bow | 27.9 | 22.7 – 32.1 | 2.87 | Ranged (2.104), Hitpoints (0.7) | 31% / 53% | 83,309 | 94.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Powerful | Dawnsteel 2H Crossbow | 48.4 | 39.6 – 55.9 | 1.14 | Ranged (2.26), Strength (0.969), Hitpoints (1.074) | 46% / 45% | 61,677 | 69.7 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 27.5 | 22.4 – 31.7 | 2.37 | Defence (0.779), Ranged (1.817), Hitpoints (0.863) | 33% / 69% | 97,531 | 110.3 | 972 Dragon Bone Bolts | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Long-Range | Dawnsteel 2H Crossbow | 10.2 | 9 – 59 | 6.38 | Defence (0.234), Ranged (0.547), Hitpoints (0.26) | 55% / 7% | 98,666 | 111.5 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 33.3 | 27.1 – 38.3 | 2.4 | Ranged (1.915), Strength (0.821), Hitpoints (0.91) | 36% / 69% | 93,901 | 106.2 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 56 | 45.6 – 64.4 | 1.43 | Ranged (3.485), Strength (1.493), Hitpoints (1.655) | 6% / 54% | 54,509 | 61.6 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Powerful | Dawnsteel 2H Crossbow | 23.2 | 18.9 – 26.8 | 3.45 | Ranged (1.552), Strength (0.665), Hitpoints (0.737) | 32% / 55% | 97,974 | 110.8 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Spiky Slug | 61 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 18.6 | 16.5 – 40.2 | 3.5 | Magic (1.3), Hitpoints (0.432) | 3% / 36% | 44,075 | 49.8 | 7,492 Water Rune, 1,070 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad | 63 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 48.5 | 39.6 – 56 | 1.65 | Defence (1.099), Magic (2.564), Hitpoints (1.218) | 39% / 65% | 83,431 | 94.3 | 10,139 Air Rune, 2,535 Decay Rune | 0 | Desert Plains |
| Savage Dire Wolf | 64 | Galan | 55 | Focused | Water Fury Wand + Air Crush | 64.3 | 52.1 – 73.8 | 0.86 | Defence (1.285), Magic (2.999), Hitpoints (1.425) | 46% / 6% | 68,755 | 77.7 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 9.2 | 7.5 – 10.7 | 7.03 | Magic (0.873), Hitpoints (0.29) | 11% / 83% | 129,827 | 146.8 | 7,564 Water Rune, 1,081 Decay Rune | 0 | Dragon's Pass |
| Blackstone Shooter | 66 | Hans | 65 | Empowered | Water Fury Staff + Water Vortex | 3 | 2.7 – 22.5 | 21.57 | Magic (0.231), Hitpoints (0.077) | 20% / 84% | 128,530 | 145.3 | 7,613 Water Rune, 1,088 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 11.2 | 9.2 – 13 | 7.11 | Magic (0.925), Hitpoints (0.307) | 1% / 83% | 125,515 | 141.9 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Desert Plains |
| Glowing Jellyfish | 70 | Feriken | 80 | Empowered | Water Fury Staff + Air Crush | 16.6 | 13.6 – 19.2 | 4.82 | Magic (1.476), Hitpoints (0.491) | 17% / 39% | 44,588 | 50.4 | 8,580 Air Rune, 2,145 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Feriken | 80 | Focused | Water Fury Wand + Air Crush | 31.9 | 26 – 36.7 | 2.51 | Defence (0.915), Magic (2.135), Hitpoints (1.014) | 33% / 68% | 101,143 | 114.3 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon Spear, Dragon Scimitar, Dragon Mallet, Dragon 2H Sword |
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Raptor Bow + Dragon Arrows, Dragon 2H Crossbow + Diamond Bolts |
| Magic | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Phantom Staff, Phantom Wand |

27 dòng: quái lv 71–80 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Hans | 65 | Crush | Dragon Mallet | 13.2 | 11.7 – 64.8 | 4.91 | Strength (1.147), Hitpoints (0.382) | 58% / 33% | 42,355 | 47.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Crush | Dragon Mallet | 61.5 | 49.9 – 70.7 | 1.3 | Strength (5.673), Hitpoints (1.886) | 65% / 29% | 37,324 | 42.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Crush | Dragon Mallet | 38.5 | 31.4 – 44.3 | 2.08 | Strength (3.766), Hitpoints (1.252) | 46% / 9% | 115,766 | 130.9 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Slash | Dragon Scimitar | 53 | 43.3 – 61.1 | 1.51 | Attack (1.644), Strength (3.837), Hitpoints (1.822) | 56% / 24% | 31,543 | 35.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Crush | Dragon Mallet | 33.5 | 27.3 – 38.5 | 2.39 | Strength (3.645), Hitpoints (1.212) | 45% / 91% | 117,868 | 133.3 |  | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Stab | Dragon Spear | 15.7 | 12.8 – 18.2 | 5.09 | Attack (1.728), Hitpoints (0.574) | 2% / 91% | 145,885 | 164.9 |  | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Stab | Dragon Spear | 40.5 | 33 – 46.6 | 1.6 | Attack (5.851), Hitpoints (1.946) | 6% / 6% | 88,236 | 99.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Slash | Dragon Scimitar | 65.8 | 53.4 – 75.6 | 1.37 | Attack (1.754), Strength (4.093), Hitpoints (1.944) | 55% / 48% | 65,737 | 74.3 |  | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Crush | Dragon Mallet | 14.8 | 12.1 – 17.2 | 6.06 | Strength (1.898), Hitpoints (0.631) | 23% / 91% | 218,018 | 246.5 |  | 0.01 | Windy Plains |
| Blackstone Golem | 71 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 8.5 | 7.5 – 57.8 | 7.63 | Defence (0.221), Ranged (0.517), Hitpoints (0.245) | 59% / 51% | 71,396 | 80.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 46.9 | 38.3 – 54.1 | 1.71 | Ranged (3.029), Strength (1.298), Hitpoints (1.439) | 55% / 41% | 57,948 | 65.5 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 63.9 | 51.8 – 73.4 | 1.25 | Ranged (4.372), Strength (1.874), Hitpoints (2.077) | 66% / 46% | 47,482 | 53.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Accurate | Raptor Bow | 35.8 | 29.2 – 41.2 | 2.23 | Ranged (3.703), Hitpoints (1.231) | 48% / 49% | 74,557 | 84.3 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Powerful | Dragon 2H Crossbow | 56.6 | 46.1 – 65.1 | 1.41 | Ranged (4.315), Strength (1.849), Hitpoints (2.05) | 66% / 47% | 50,042 | 56.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Long-Range | Dragon 2H Crossbow | 36.6 | 29.9 – 42.2 | 2.18 | Defence (1.21), Ranged (2.822), Hitpoints (1.341) | 42% / 55% | 71,803 | 81.2 | 963 Diamond Bolts | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Long-Range | Dragon 2H Crossbow | 19.8 | 16.2 – 22.9 | 3.28 | Defence (0.86), Ranged (2.006), Hitpoints (0.953) | 33% / 7% | 114,896 | 129.9 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Long-Range | Dragon 2H Crossbow | 51.1 | 41.7 – 58.9 | 1.76 | Defence (1.363), Ranged (3.18), Hitpoints (1.511) | 52% / 67% | 109,669 | 124 | 948 Diamond Bolts | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Powerful | Dragon 2H Crossbow | 48 | 39.2 – 55.3 | 1.88 | Ranged (4.29), Strength (1.839), Hitpoints (2.038) | 67% / 57% | 111,219 | 125.7 | 951 Diamond Bolts | 0 | Windy Plains |
| Blackstone Golem | 71 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 24.1 | 21.3 – 86.2 | 2.7 | Magic (2.086), Hitpoints (0.693) | 65% / 67% | 76,517 | 86.5 | 8,513 Water Rune, 2,128 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 56.7 | 46.2 – 65.3 | 1.41 | Magic (5.231), Hitpoints (1.739) | 55% / 58% | 67,879 | 76.7 | 8,223 Air Rune, 2,056 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Feriken | 80 | Empowered | Phantom Staff + Earth Crush | 20.4 | 16.7 – 23.6 | 3.92 | Magic (1.995), Hitpoints (0.663) | 19% / 32% | 38,721 | 43.8 | 8,546 Earth Rune, 2,136 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 48.9 | 40 – 56.5 | 1.64 | Magic (5.054), Hitpoints (1.681) | 53% / 64% | 81,146 | 91.7 | 8,292 Air Rune, 2,073 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Feriken | 80 | Empowered | Phantom Staff + Earth Crush | 17.7 | 14.5 – 20.5 | 4.51 | Magic (1.929), Hitpoints (0.641) | 19% / 33% | 40,500 | 45.8 | 8,570 Earth Rune, 2,142 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Mage | 74 | Feriken | 80 | Empowered | Phantom Staff + Air Crush | 12.1 | 9.9 – 14 | 6.61 | Magic (1.331), Hitpoints (0.443) | 13% / 42% | 61,429 | 69.5 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Desert Plains |
| Red Dragon | 75 | Hans | 65 | Empowered | Phantom Staff + Water Crush | 6.4 | 5.2 – 7.4 | 10.18 | Magic (0.922), Hitpoints (0.307) | 1% / 84% | 151,466 | 171.2 | 8,670 Water Rune, 2,168 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 8.5 | 6.9 – 9.8 | 10.61 | Magic (0.754), Hitpoints (0.251) | 9% / 82% | 152,402 | 172.3 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Windy Plains |
| Wind Elemental | 78 | Telbran | 90 | Empowered | Phantom Staff + Air Crush | 7.8 | 6.3 – 9 | 11.57 | Magic (0.994), Hitpoints (0.33) | 11% / 42% | 93,482 | 105.7 | 8,658 Air Rune, 2,164 Decay Rune | 0 | Windy Plains |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword |
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Griffin 2H Crossbow + Jadestone Bolts |
| Magic | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Staff, Spectre Wand |

39 dòng: quái lv 81–90 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zephyr | 81 | Telbran | 90 | Slash | Dragonrune Greatsword | 41.2 | 33.5 – 47.4 | 2.19 | Attack (1.715), Strength (4.002), Hitpoints (1.901) | 5% / 58% | 105,678 | 113.9 |  | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 40.5 | 33 – 46.6 | 2.22 | Attack (1.891), Strength (4.412), Hitpoints (2.096) | 62% / 34% | 63,839 | 68.8 |  | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Slash | Dragonrune Greatsword | 10.5 | 8.5 – 12.1 | 8.6 | Attack (0.488), Strength (1.139), Hitpoints (0.541) | 17% / 91% | 235,387 | 253.7 |  | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 40.6 | 33.1 – 46.7 | 2.22 | Attack (2.001), Strength (4.669), Hitpoints (2.218) | 6% / 6% | 105,851 | 114.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Slash | Dragonrune Greatsword | 37 | 30.1 – 42.6 | 2.43 | Attack (1.887), Strength (4.402), Hitpoints (2.091) | 57% / 59% | 124,790 | 134.5 |  | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Block | Dragonrune Greatsword | 34.2 | 27.9 – 39.4 | 3.22 | Defence (5.625), Hitpoints (1.87) | 56% / 36% | 65,901 | 71 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Crush | Dragonrune Greatsword | 20.2 | 16.5 – 23.4 | 4.45 | Strength (3.485), Hitpoints (1.159) | 38% / 92% | 196,866 | 212.2 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Slash | Dragonrune Greatsword | 31.7 | 25.8 – 36.5 | 2.84 | Attack (1.743), Strength (4.067), Hitpoints (1.932) | 59% / 37% | 72,469 | 78.1 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Stab | Black Dragon Spear | 27.6 | 22.6 – 31.9 | 3.98 | Attack (5.222), Hitpoints (1.736) | 53% / 35% | 73,766 | 79.5 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Slash | Dragonrune Greatsword | 32.2 | 26.2 – 37 | 2.8 | Attack (1.877), Strength (4.38), Hitpoints (2.081) | 58% / 63% | 114,838 | 123.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Stab | Black Dragon Spear | 23.3 | 19 – 26.9 | 4.73 | Attack (5.039), Hitpoints (1.676) | 52% / 36% | 77,812 | 83.9 |  | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Slash | Dragonrune Greatsword | 31.9 | 26 – 36.7 | 3.45 | Attack (2.072), Strength (4.836), Hitpoints (2.297) | 65% / 62% | 123,474 | 133.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Crush | Dragonrune Greatsword | 14.7 | 12 – 16.9 | 7.5 | Strength (3.176), Hitpoints (1.056) | 35% / 92% | 219,465 | 236.5 |  | 0.03 | Bloodlands |
| Zephyr | 81 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 53.7 | 43.8 – 61.8 | 1.68 | Defence (2.236), Ranged (5.218), Hitpoints (2.478) | 73% / 7% | 141,850 | 152.9 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Accurate | Black Dragon Bow | 26.3 | 21.5 – 30.3 | 3.42 | Ranged (4.094), Hitpoints (1.361) | 48% / 56% | 117,247 | 126.4 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 41.1 | 33.5 – 47.4 | 2.19 | Defence (1.921), Ranged (4.481), Hitpoints (2.128) | 56% / 56% | 120,800 | 130.2 | 958 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 19.7 | 16.1 – 22.8 | 4.56 | Defence (0.974), Ranged (2.273), Hitpoints (1.08) | 31% / 72% | 143,413 | 154.6 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 43.5 | 35.5 – 50.2 | 2.07 | Ranged (5.182), Strength (2.221), Hitpoints (2.461) | 73% / 7% | 163,538 | 176.2 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Accurate | Black Dragon Bow | 16.2 | 13.2 – 18.7 | 6.81 | Ranged (2.657), Hitpoints (0.883) | 31% / 58% | 120,140 | 129.5 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Powerful | Griffin 2H Crossbow | 37 | 30.1 – 42.6 | 2.43 | Ranged (4.461), Strength (1.912), Hitpoints (2.119) | 57% / 58% | 105,992 | 114.2 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Accurate | Black Dragon Bow | 19.9 | 16.3 – 23 | 4.52 | Ranged (3.654), Hitpoints (1.215) | 44% / 59% | 128,863 | 138.9 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 15.4 | 12.6 – 17.8 | 7.13 | Ranged (2.04), Strength (0.874), Hitpoints (0.969) | 31% / 55% | 129,984 | 140.1 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Long-Range | Griffin 2H Crossbow | 15.2 | 12.4 – 17.5 | 5.94 | Defence (0.884), Ranged (2.062), Hitpoints (0.979) | 29% / 73% | 152,198 | 164 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 12.7 | 10.4 – 14.7 | 8.64 | Ranged (1.93), Strength (0.827), Hitpoints (0.917) | 31% / 56% | 135,590 | 146.1 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 14.3 | 11.7 – 16.6 | 7.67 | Ranged (2.174), Strength (0.932), Hitpoints (1.033) | 31% / 72% | 161,505 | 174.1 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Powerful | Griffin 2H Crossbow | 27.5 | 22.4 – 31.7 | 4 | Ranged (4.168), Strength (1.786), Hitpoints (1.98) | 54% / 6% | 124,530 | 134.2 | 972 Jadestone Bolts | 0 | Bloodlands |
| Zephyr | 81 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 11.6 | 9.5 – 13.4 | 7.76 | Magic (1.611), Hitpoints (0.535) | 17% / 74% | 169,832 | 183 | 8,624 Fire Rune, 2,156 Decay Rune | 0 | Windy Plains |
| Elder Wyvern | 83 | Telbran | 90 | Empowered | Spectre Staff + Air Torrent | 38.6 | 31.4 – 44.4 | 2.33 | Magic (5.998), Hitpoints (1.994) | 57% / 59% | 103,852 | 111.9 | 9,432 Air Rune, 1,048 Blood Rune | 0 | Gemstone Pinnacles |
| Tornadic Elemental | 83 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 9.7 | 7.9 – 11.3 | 9.24 | Magic (1.515), Hitpoints (0.504) | 15% / 53% | 129,672 | 139.8 | 8,641 Fire Rune, 2,160 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 7.5 | 6.1 – 8.7 | 11.93 | Magic (1.24), Hitpoints (0.412) | 14% / 75% | 164,846 | 177.7 | 8,660 Water Rune, 2,165 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Telbran | 90 | Empowered | Spectre Staff + Fire Crush | 7.7 | 6.2 – 8.9 | 11.73 | Magic (1.304), Hitpoints (0.434) | 14% / 73% | 192,238 | 207.2 | 8,659 Fire Rune, 2,165 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Mariabelle | 110 | Focused | Spectre Wand + Fire Crush | 26.6 | 21.7 – 30.7 | 4.13 | Defence (1.313), Magic (3.064), Hitpoints (1.455) | 4% / 6% | 104,634 | 112.8 | 10,377 Fire Rune, 2,594 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 10.8 | 8.8 – 12.5 | 8.3 | Magic (1.867), Hitpoints (0.621) | 19% / 54% | 110,372 | 119 | 8,631 Water Rune, 2,158 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 31.3 | 25.5 – 36 | 2.88 | Magic (5.738), Hitpoints (1.908) | 54% / 62% | 114,407 | 123.3 | 8,449 Water Rune, 2,112 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Mariabelle | 110 | Focused | Spectre Wand + Air Torrent | 21.3 | 17.4 – 24.6 | 5.16 | Defence (1.209), Magic (2.821), Hitpoints (1.34) | 38% / 57% | 115,427 | 124.4 | 11,739 Air Rune, 1,304 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Telbran | 90 | Empowered | Spectre Staff + Water Crush | 5.8 | 4.7 – 6.7 | 15.51 | Magic (1.128), Hitpoints (0.375) | 13% / 76% | 173,317 | 186.8 | 8,676 Water Rune, 2,169 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Mariabelle | 110 | Focused | Spectre Wand + Earth Crush | 18.8 | 15.3 – 21.7 | 5.87 | Defence (1.219), Magic (2.845), Hitpoints (1.351) | 38% / 58% | 120,495 | 129.9 | 10,463 Earth Rune, 2,616 Decay Rune | 0 | Bloodlands |
| Blood Fiend | 90 | Mariabelle | 110 | Empowered | Spectre Staff + Air Torrent | 4.4 | 3.5 – 5 | 25.22 | Magic (0.945), Hitpoints (0.314) | 11% / 75% | 183,017 | 197.2 | 9,774 Air Rune, 1,086 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Mariabelle | 110 | Empowered | Spectre Staff + Earth Crush | 7.8 | 6.3 – 9 | 14.11 | Magic (1.689), Hitpoints (0.562) | 17% / 57% | 129,346 | 139.4 | 8,658 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword, Storm Fang 2H Sword |
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Storm Lynx 2H Crossbow + Jadestone Bolts |
| Magic | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Storm Elemental Staff, Spectre Wand |

24 dòng: quái lv 91–99 có task × style, stance giết nhanh nhất.

| Quái | Lv | Master | Task | Stance | Đồ | Giết/giờ | P10–P90 | Giờ/task | XP/s P50 từng skill | Trúng / bị trúng | Máu mất/giờ | Food/giờ | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Zaos | 125 | Slash | Dragonrune Greatsword | 14.8 | 12.1 – 17.1 | 8.47 | Attack (0.826), Strength (1.928), Hitpoints (0.916) | 28% / 61% | 146,707 | 94.3 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Stab | Black Dragon Spear | 34 | 27.7 – 39.2 | 3.67 | Attack (6.356), Hitpoints (2.114) | 61% / 4% | 94,315 | 60.6 |  | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Crush | Dragonrune Greatsword | 34.4 | 28 – 39.5 | 3.64 | Strength (6.683), Hitpoints (2.222) | 64% / 41% | 98,445 | 63.3 |  | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Slash | Dragonrune Greatsword | 21.3 | 17.4 – 24.6 | 5.86 | Attack (1.813), Strength (4.231), Hitpoints (2.01) | 57% / 52% | 98,292 | 63.2 |  | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Stab | Black Dragon Spear | 19.7 | 16.1 – 22.7 | 6.35 | Attack (5.402), Hitpoints (1.796) | 52% / 49% | 117,911 | 75.8 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Crush | Dragonrune Greatsword | 14.3 | 11.7 – 16.6 | 8.73 | Strength (3.342), Hitpoints (1.111) | 35% / 67% | 175,529 | 112.8 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Slash | Dragonrune Greatsword | 30.9 | 25.2 – 35.5 | 4.05 | Attack (2.212), Strength (5.162), Hitpoints (2.452) | 65% / 67% | 118,836 | 76.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Crush | Dragonrune Greatsword | 11.6 | 9.4 – 13.4 | 10.79 | Strength (3.346), Hitpoints (1.113) | 34% / 67% | 154,735 | 99.5 |  | 0 | Drowned Abyss |
| Drowned Possessor | 91 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 31.2 | 25.4 – 35.9 | 4 | Defence (1.748), Ranged (4.078), Hitpoints (1.937) | 48% / 51% | 102,880 | 66.1 | 968 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 21.6 | 17.6 – 25 | 5.79 | Ranged (2.822), Strength (1.21), Hitpoints (1.341) | 41% / 46% | 119,666 | 76.9 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 24.3 | 19.9 – 28.1 | 5.14 | Ranged (3.312), Strength (1.419), Hitpoints (1.573) | 48% / 46% | 120,936 | 77.8 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Accurate | Black Dragon Bow | 13 | 10.6 – 15 | 9.62 | Ranged (3.682), Hitpoints (1.224) | 42% / 58% | 120,474 | 77.5 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 11.6 | 9.5 – 13.4 | 10.75 | Ranged (2.233), Strength (0.957), Hitpoints (1.061) | 32% / 55% | 144,973 | 93.2 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 28.3 | 23.1 – 32.6 | 4.42 | Ranged (4.62), Strength (1.98), Hitpoints (2.195) | 56% / 59% | 132,069 | 84.9 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Long-Range | Storm Lynx 2H Crossbow | 10.6 | 8.7 – 12.3 | 11.76 | Defence (0.762), Ranged (1.778), Hitpoints (0.845) | 23% / 69% | 136,447 | 87.7 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Powerful | Storm Lynx 2H Crossbow | 23.1 | 18.9 – 26.7 | 5.41 | Ranged (4.67), Strength (2.002), Hitpoints (2.218) | 55% / 6% | 117,304 | 75.4 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Possessor | 91 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 13.8 | 11.2 – 16 | 9.06 | Magic (2.574), Hitpoints (0.856) | 22% / 48% | 107,510 | 69.1 | 9,680 Earth Rune, 1,076 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 30.6 | 25 – 35.3 | 4.08 | Defence (1.716), Magic (4.004), Hitpoints (1.902) | 47% / 49% | 107,128 | 68.9 | 11,625 Earth Rune, 1,292 Blood Rune | 0 | Shipwreck Isles |
| Drowned Pirate Captain | 92 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 40.7 | 33.2 – 46.9 | 3.07 | Magic (7.916), Hitpoints (2.632) | 63% / 5% | 109,735 | 70.5 | 9,411 Earth Rune, 1,046 Blood Rune | 0 | Shipwreck Isles |
| Krakeling | 94 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 24.6 | 20 – 28.3 | 5.09 | Magic (6.958), Hitpoints (2.314) | 55% / 61% | 107,105 | 68.9 | 9,572 Earth Rune, 1,064 Blood Rune | 0 | Drowned Abyss |
| Drowned Flayer | 95 | Zaos | 125 | Focused | Spectre Wand + Earth Torrent | 16.4 | 13.4 – 19 | 7.62 | Defence (1.351), Magic (3.153), Hitpoints (1.498) | 37% / 57% | 128,948 | 82.9 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 9.2 | 7.5 – 10.7 | 13.58 | Magic (2.148), Hitpoints (0.714) | 18% / 56% | 137,135 | 88.2 | 9,726 Earth Rune, 1,081 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 5.3 | 4.3 – 6.2 | 23.42 | Magic (1.275), Hitpoints (0.424) | 12% / 73% | 155,653 | 100.1 | 9,765 Earth Rune, 1,085 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Zaos | 125 | Empowered | Storm Elemental Staff + Earth Torrent | 7.4 | 6 – 8.6 | 16.86 | Magic (2.142), Hitpoints (0.712) | 18% / 56% | 121,488 | 78.1 | 9,744 Earth Rune, 1,083 Blood Rune | 0 | Drowned Abyss |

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
