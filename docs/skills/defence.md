# Defence

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Aaron

Check the stance XP mapping before beginning a long block. Equipment protection, stance-specific defense and elemental interactions change survivability. Train against enemies that let you keep dealing damage while food demand stays sustainable. A defensive gear upgrade can improve uptime even when its nominal attack bonuses are smaller.

## Liên quan trong data

Tăng evasion; dùng được giáp theo level.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Block | Melee | 0.4 |
| Long-Range | Ranged | 0.12 |
| Focused | Magic | 0.12 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stone Sword |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Normal Bow + Stone Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

6 dòng: quái lv 1–1 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Block | Stone Sword | 0.61 | 0.596 – 0.67 | 0.495 – 0.867 | Defence (0.61), Hitpoints (0.203) | 274.7 | 64% / 4% | 1,920 | 165.4 | 128.7 – 218.9 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Block | Stone Sword | 0.609 | 0.595 – 0.668 | 0.493 – 0.876 | Defence (0.609), Hitpoints (0.202) | 273.9 | 6% / 51% | 2,792 | 240.5 | 187.2 – 318.2 |  | 0 | Golbin Forest |
| Golbin | 1 | Long-Range | Normal Bow | 0.134 | 0.132 – 0.144 | 0.111 – 0.18 | Defence (0.134), Ranged (0.313), Hitpoints (0.149) | 201.1 | 58% / 44% | 2,335 | 201.2 | 159.1 – 263.1 | 954 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Normal Bow | 0.13 | 0.129 – 0.14 | 0.108 – 0.181 | Defence (0.13), Ranged (0.303), Hitpoints (0.144) | 194.8 | 51% / 54% | 3,280 | 282.6 | 222.3 – 369.2 | 962 Stone Arrows | 0 | Golbin Forest |
| Golbin | 1 | Focused | Water Wand + Air Strike | 0.187 | 0.183 – 0.206 | 0.151 – 0.259 | Defence (0.187), Magic (0.437), Hitpoints (0.208) | 281 | 62% / 46% | 2,225 | 191.7 | 148.6 – 254.3 | 1,903 Air Rune, 951 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Wand + Air Strike | 0.113 | 0.111 – 0.121 | 0.094 – 0.152 | Defence (0.113), Magic (0.263), Hitpoints (0.125) | 169.3 | 38% / 58% | 3,641 | 313.6 | 244.6 – 408.4 | 2,206 Air Rune, 1,103 Mind Rune | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper 2H Sword |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Oak Bow + Copper Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

15 dòng: quái lv 2–10 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Block | Copper 2H Sword | 0.73 | 0.709 – 0.817 | 0.588 – 1.269 | Defence (0.73), Hitpoints (0.243) | 328.5 | 73% / 67% | 3,703 | 90.3 | 69.3 – 124.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Block | Copper 2H Sword | 1.189 | 1.164 – 1.302 | 0.965 – 1.657 | Defence (1.189), Hitpoints (0.395) | 267.6 | 77% / 26% | 2,419 | 59 | 45.7 – 77.9 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Block | Copper 2H Sword | 1.241 | 1.211 – 1.366 | 1.004 – 1.757 | Defence (1.241), Hitpoints (0.413) | 279.2 | 77% / 33% | 2,312 | 56.4 | 43.8 – 74.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Block | Copper 2H Sword | 1.029 | 1.02 – 1.111 | 0.856 – 1.437 | Defence (1.029), Hitpoints (0.342) | 185.3 | 6% / 31% | 2,973 | 72.5 | 57 – 94.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Block | Copper 2H Sword | 0.85 | 0.841 – 0.905 | 0.707 – 1.081 | Defence (0.85), Hitpoints (0.282) | 127.5 | 46% / 81% | 12,200 | 297.4 | 235.2 – 384.9 |  | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Long-Range | Oak Bow | 0.236 | 0.229 – 0.266 | 0.186 – 0.369 | Defence (0.236), Ranged (0.55), Hitpoints (0.261) | 353.6 | 77% / 29% | 1,573 | 38.4 | 29.2 – 52.9 | 767 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Oak Bow | 0.251 | 0.247 – 0.27 | 0.209 – 0.327 | Defence (0.251), Ranged (0.586), Hitpoints (0.278) | 188.3 | 66% / 38% | 3,935 | 95.9 | 75.4 – 125.2 | 970 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Oak Bow | 0.283 | 0.279 – 0.305 | 0.234 – 0.366 | Defence (0.283), Ranged (0.662), Hitpoints (0.314) | 212.7 | 67% / 5% | 3,804 | 92.8 | 73.1 – 121.1 | 940 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Oak Bow | 0.271 | 0.266 – 0.287 | 0.226 – 0.334 | Defence (0.271), Ranged (0.631), Hitpoints (0.3) | 162.4 | 65% / 45% | 4,433 | 108.1 | 84.6 – 140.6 | 1,001 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Oak Bow | 0.302 | 0.297 – 0.321 | 0.252 – 0.375 | Defence (0.302), Ranged (0.705), Hitpoints (0.335) | 151 | 58% / 58% | 8,443 | 205.8 | 162.2 – 267.2 | 1,015 Copper Arrows | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Focused | Water Wand + Air Strike | 0.189 | 0.184 – 0.208 | 0.153 – 0.273 | Defence (0.189), Magic (0.441), Hitpoints (0.209) | 283.2 | 61% / 28% | 1,662 | 40.5 | 31.4 – 53.9 | 1,897 Air Rune, 948 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Wand + Air Strike | 0.258 | 0.253 – 0.277 | 0.214 – 0.326 | Defence (0.258), Magic (0.601), Hitpoints (0.286) | 193.2 | 67% / 4% | 4,151 | 101.2 | 79.5 – 132.2 | 2,141 Air Rune, 1,071 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Wand + Air Strike | 0.16 | 0.158 – 0.169 | 0.133 – 0.194 | Defence (0.16), Magic (0.372), Hitpoints (0.177) | 119.6 | 44% / 54% | 4,589 | 111.9 | 88.4 – 144.6 | 2,342 Air Rune, 1,171 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Wand + Air Strike | 0.227 | 0.224 – 0.241 | 0.189 – 0.277 | Defence (0.227), Magic (0.53), Hitpoints (0.252) | 136.2 | 53% / 48% | 4,855 | 118.4 | 93.7 – 153.4 | 2,296 Air Rune, 1,148 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Wand + Air Strike | 0.128 | 0.127 – 0.136 | 0.106 – 0.153 | Defence (0.128), Magic (0.299), Hitpoints (0.142) | 64 | 29% / 56% | 9,012 | 219.7 | 176.7 – 285.3 | 2,493 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron 2H Sword |
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Willow Bow + Iron Arrows |
| Magic | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Water Battlewand |

18 dòng: quái lv 11–20 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Block | Iron 2H Sword | 1.374 | 1.349 – 1.493 | 1.123 – 1.902 | Defence (1.374), Hitpoints (0.457) | 247.2 | 63% / 27% | 2,488 | 32.5 | 25.3 – 42.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Block | Iron 2H Sword | 1.469 | 1.444 – 1.58 | 1.222 – 1.981 | Defence (1.469), Hitpoints (0.489) | 188.9 | 6% / 23% | 1,447 | 18.9 | 14.8 – 24.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Block | Iron 2H Sword | 1.619 | 1.59 – 1.76 | 1.325 – 2.292 | Defence (1.619), Hitpoints (0.538) | 242.8 | 7% / 42% | 4,395 | 57.4 | 44.7 – 75.5 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Block | Iron 2H Sword | 1.058 | 1.048 – 1.114 | 0.882 – 1.245 | Defence (1.058), Hitpoints (0.352) | 59.5 | 4% / 35% | 4,269 | 55.7 | 44.8 – 72.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Block | Iron 2H Sword | 1.484 | 1.463 – 1.594 | 1.237 – 1.946 | Defence (1.484), Hitpoints (0.493) | 166.9 | 58% / 28% | 3,355 | 43.8 | 34.2 – 57 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Block | Iron 2H Sword | 0.845 | 0.843 – 0.903 | 0.702 – 1.096 | Defence (0.845), Hitpoints (0.281) | 108.6 | 35% / 84% | 15,100 | 197.1 | 155.6 – 253.4 |  | 0 | Slime Forest |
| Green Slime | 12 | Long-Range | Willow Bow | 0.274 | 0.27 – 0.294 | 0.228 – 0.362 | Defence (0.274), Ranged (0.639), Hitpoints (0.303) | 164.3 | 5% / 33% | 3,884 | 50.7 | 39.6 – 66 | 999 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Willow Bow | 0.387 | 0.38 – 0.41 | 0.322 – 0.478 | Defence (0.387), Ranged (0.902), Hitpoints (0.428) | 165.7 | 66% / 3% | 2,257 | 29.5 | 23 – 38.3 | 997 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Willow Bow | 0.303 | 0.299 – 0.325 | 0.253 – 0.398 | Defence (0.303), Ranged (0.706), Hitpoints (0.336) | 151.3 | 49% / 51% | 6,748 | 88.1 | 69.4 – 114.4 | 1,015 Iron Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Willow Bow | 0.295 | 0.291 – 0.309 | 0.245 – 0.344 | Defence (0.295), Ranged (0.689), Hitpoints (0.327) | 55.4 | 5% / 47% | 6,298 | 82.2 | 66.1 – 107 | 1,132 Iron Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Willow Bow | 0.268 | 0.265 – 0.283 | 0.222 – 0.328 | Defence (0.268), Ranged (0.624), Hitpoints (0.297) | 100.3 | 42% / 38% | 5,372 | 70.1 | 55.6 – 90.4 | 1,077 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Willow Bow | 0.354 | 0.349 – 0.379 | 0.295 – 0.448 | Defence (0.354), Ranged (0.826), Hitpoints (0.392) | 151.7 | 51% / 44% | 6,098 | 79.6 | 62.7 – 103.3 | 1,014 Iron Arrows | 0 | Slime Forest |
| Green Slime | 12 | Focused | Water Battlewand + Air Bolt | 0.401 | 0.394 – 0.434 | 0.329 – 0.548 | Defence (0.401), Magic (0.936), Hitpoints (0.445) | 240.7 | 55% / 4% | 3,289 | 42.9 | 33.4 – 56.5 | 3,018 Air Rune, 1,006 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Battlewand + Air Bolt | 0.439 | 0.431 – 0.471 | 0.365 – 0.557 | Defence (0.439), Magic (1.024), Hitpoints (0.487) | 188.2 | 59% / 38% | 2,044 | 26.7 | 21 – 34.8 | 3,233 Air Rune, 1,078 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Battlewand + Air Bolt | 0.148 | 0.147 – 0.157 | 0.123 – 0.182 | Defence (0.148), Magic (0.346), Hitpoints (0.164) | 74.1 | 24% / 66% | 10,648 | 139 | 111.2 – 181.2 | 3,698 Air Rune, 1,233 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Battlewand + Air Bolt | 0.306 | 0.303 – 0.321 | 0.255 – 0.36 | Defence (0.306), Magic (0.714), Hitpoints (0.339) | 57.4 | 4% / 56% | 6,068 | 79.2 | 63.7 – 103 | 3,766 Air Rune, 1,255 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Battlewand + Air Bolt | 0.477 | 0.468 – 0.51 | 0.397 – 0.597 | Defence (0.477), Magic (1.112), Hitpoints (0.528) | 178.8 | 63% / 47% | 4,941 | 64.5 | 50.7 – 84.1 | 3,271 Air Rune, 1,090 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Battlewand + Air Bolt | 0.194 | 0.192 – 0.206 | 0.161 – 0.238 | Defence (0.194), Magic (0.452), Hitpoints (0.215) | 83.1 | 25% / 36% | 6,154 | 80.3 | 63.9 – 104.5 | 3,661 Air Rune, 1,220 Chaos Rune | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel 2H Sword |
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Maple Bow + Steel Arrows |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Water Battlewand |

27 dòng: quái lv 21–30 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Block | Steel 2H Sword | 1.341 | 1.326 – 1.418 | 1.112 – 1.644 | Defence (1.341), Hitpoints (0.446) | 92.8 | 39% / 84% | 21,535 | 97.3 | 77.1 – 125.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Block | Steel 2H Sword | 2.121 | 2.086 – 2.283 | 1.765 – 2.827 | Defence (2.121), Hitpoints (0.705) | 190.9 | 63% / 47% | 13,945 | 63 | 49.5 – 82.3 |  | 0 | Slime Forest |
| Bee | 23 | Block | Steel 2H Sword | 2.241 | 2.208 – 2.384 | 1.865 – 2.769 | Defence (2.241), Hitpoints (0.745) | 144.1 | 58% / 45% | 22,003 | 99.4 | 78.7 – 128.9 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Block | Steel 2H Sword | 2.693 | 2.646 – 2.86 | 2.248 – 3.322 | Defence (2.693), Hitpoints (0.895) | 161.6 | 76% / 29% | 5,862 | 26.5 | 20.7 – 34.4 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Block | Steel 2H Sword | 2.06 | 2.024 – 2.213 | 1.713 – 2.661 | Defence (2.06), Hitpoints (0.685) | 185.4 | 65% / 34% | 12,060 | 54.5 | 42.9 – 71.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Block | Steel 2H Sword | 0.688 | 0.682 – 0.722 | 0.567 – 0.805 | Defence (0.688), Hitpoints (0.229) | 20.6 | 22% / 88% | 36,383 | 164.4 | 132.9 – 214.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Block | Steel 2H Sword | 1.919 | 1.896 – 2.03 | 1.589 – 2.339 | Defence (1.919), Hitpoints (0.638) | 90.9 | 47% / 57% | 35,664 | 161.1 | 127.6 – 208.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Block | Steel 2H Sword | 0.834 | 0.831 – 0.886 | 0.696 – 1.003 | Defence (0.834), Hitpoints (0.277) | 41.7 | 23% / 88% | 40,100 | 181.2 | 145.5 – 235.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Block | Steel 2H Sword | 0.808 | 0.803 – 0.858 | 0.676 – 0.987 | Defence (0.808), Hitpoints (0.269) | 51.9 | 23% / 88% | 49,059 | 221.7 | 178.1 – 287.6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Maple Bow | 0.61 | 0.6 – 0.648 | 0.507 – 0.748 | Defence (0.61), Ranged (1.422), Hitpoints (0.676) | 140.7 | 62% / 35% | 6,842 | 30.9 | 24.5 – 40.1 | 1,028 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Maple Bow | 0.454 | 0.448 – 0.483 | 0.378 – 0.558 | Defence (0.454), Ranged (1.06), Hitpoints (0.503) | 136.3 | 51% / 58% | 20,713 | 93.6 | 74.1 – 121.2 | 1,033 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Long-Range | Maple Bow | 0.298 | 0.295 – 0.316 | 0.248 – 0.358 | Defence (0.298), Ranged (0.695), Hitpoints (0.33) | 63.9 | 3% / 55% | 33,208 | 150 | 120.7 – 194.8 | 1,122 Steel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Maple Bow | 0.518 | 0.507 – 0.542 | 0.429 – 0.613 | Defence (0.518), Ranged (1.208), Hitpoints (0.574) | 103.5 | 57% / 4% | 9,540 | 43.1 | 34.1 – 55.6 | 1,073 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Maple Bow | 0.304 | 0.3 – 0.321 | 0.252 – 0.372 | Defence (0.304), Ranged (0.709), Hitpoints (0.337) | 91.1 | 36% / 47% | 20,303 | 91.7 | 72.7 – 118.6 | 1,088 Steel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Maple Bow | 0.421 | 0.416 – 0.439 | 0.346 – 0.489 | Defence (0.421), Ranged (0.983), Hitpoints (0.467) | 42.1 | 45% / 55% | 18,332 | 82.8 | 66.5 – 108.4 | 1,148 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Maple Bow | 0.194 | 0.193 – 0.205 | 0.161 – 0.23 | Defence (0.194), Ranged (0.454), Hitpoints (0.215) | 30.7 | 18% / 65% | 47,567 | 214.9 | 172.8 – 281.6 | 1,162 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Maple Bow | 0.412 | 0.407 – 0.432 | 0.341 – 0.485 | Defence (0.412), Ranged (0.961), Hitpoints (0.457) | 68.6 | 37% / 54% | 20,286 | 91.7 | 73.6 – 119.2 | 1,116 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Maple Bow | 0.388 | 0.383 – 0.41 | 0.32 – 0.47 | Defence (0.388), Ranged (0.904), Hitpoints (0.43) | 83.1 | 37% / 54% | 24,693 | 111.6 | 88.8 – 145.1 | 1,098 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Battlewand + Water Bolt | 0.242 | 0.241 – 0.257 | 0.202 – 0.29 | Defence (0.242), Magic (0.566), Hitpoints (0.269) | 55.9 | 24% / 29% | 6,904 | 31.2 | 25.1 – 40.6 | 3,772 Water Rune, 1,257 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Battlewand + Air Blast | 0.165 | 0.164 – 0.175 | 0.138 – 0.201 | Defence (0.165), Magic (0.386), Hitpoints (0.183) | 49.6 | 16% / 73% | 31,750 | 143.5 | 115.2 – 187.3 | 5,064 Air Rune, 2,532 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Water Battlewand + Air Blast | 0.127 | 0.127 – 0.134 | 0.105 – 0.152 | Defence (0.127), Magic (0.296), Hitpoints (0.141) | 27.2 | 12% / 71% | 48,800 | 220.5 | 177.5 – 288.2 | 5,185 Air Rune, 2,593 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Battlewand + Air Blast | 0.769 | 0.755 – 0.816 | 0.64 – 0.932 | Defence (0.769), Magic (1.795), Hitpoints (0.853) | 153.9 | 67% / 53% | 9,567 | 43.2 | 34 – 56.1 | 4,497 Air Rune, 2,248 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Battlewand + Air Blast | 0.538 | 0.529 – 0.572 | 0.45 – 0.668 | Defence (0.538), Magic (1.256), Hitpoints (0.597) | 161.5 | 51% / 58% | 19,517 | 88.2 | 69.1 – 114.7 | 4,455 Air Rune, 2,228 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Battlewand + Water Bolt | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | Defence (0.106), Magic (0.246), Hitpoints (0.117) | 10.6 | 14% / 45% | 17,412 | 78.7 | 63.6 – 103 | 3,957 Water Rune, 1,319 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Battlewand + Air Blast | 0.094 | 0.093 – 0.099 | 0.078 – 0.111 | Defence (0.094), Magic (0.219), Hitpoints (0.104) | 14.8 | 9% / 77% | 62,692 | 283.3 | 229 – 371.9 | 5,253 Air Rune, 2,626 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Battlewand + Air Blast | 0.171 | 0.17 – 0.181 | 0.142 – 0.205 | Defence (0.171), Magic (0.399), Hitpoints (0.19) | 28.5 | 14% / 44% | 18,846 | 85.2 | 68.5 – 111.4 | 5,178 Air Rune, 2,589 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Battlewand + Air Blast | 0.166 | 0.166 – 0.176 | 0.138 – 0.2 | Defence (0.166), Magic (0.388), Hitpoints (0.184) | 35.6 | 14% / 44% | 23,137 | 104.5 | 84 – 137.2 | 5,140 Air Rune, 2,570 Chaos Rune | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril 2H Sword |
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Yew Bow + Mithril Arrows |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Mystic Water Wand |

27 dòng: quái lv 31–40 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Block | Mithril 2H Sword | 2.434 | 2.396 – 2.614 | 2.026 – 3.283 | Defence (2.434), Hitpoints (0.809) | 182.5 | 6% / 45% | 16,068 | 72.6 | 57.2 – 94.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Block | Mithril 2H Sword | 2.819 | 2.786 – 2.979 | 2.341 – 3.407 | Defence (2.819), Hitpoints (0.938) | 110.3 | 56% / 52% | 34,692 | 156.7 | 123.8 – 202.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Block | Mithril 2H Sword | 2.929 | 2.895 – 3.095 | 2.432 – 3.539 | Defence (2.929), Hitpoints (0.974) | 109.9 | 58% / 53% | 25,480 | 115.1 | 90.9 – 148.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Block | Mithril 2H Sword | 1.083 | 1.074 – 1.154 | 0.901 – 1.35 | Defence (1.083), Hitpoints (0.36) | 69.7 | 27% / 88% | 47,190 | 213.2 | 171 – 275.4 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Block | Mithril 2H Sword | 2.886 | 2.852 – 3.045 | 2.393 – 3.494 | Defence (2.886), Hitpoints (0.96) | 103.9 | 63% / 33% | 14,145 | 63.9 | 50.5 – 82.4 |  | 0 | Murkwoods |
| Treant | 36 | Block | Mithril 2H Sword | 0.943 | 1.047 – 2.968 | 0.847 – 3.856 | Defence (0.943), Hitpoints (0.314) | 33.9 | 69% / 53% | 16,024 | 72.4 | 54 – 92.5 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Block | Mithril 2H Sword | 2.618 | 2.578 – 2.741 | 2.159 – 3.105 | Defence (2.618), Hitpoints (0.871) | 87.3 | 54% / 38% | 32,104 | 145.1 | 115.2 – 188.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Block | Mithril 2H Sword | 1.73 | 1.713 – 1.832 | 1.438 – 2.075 | Defence (1.73), Hitpoints (0.575) | 67.7 | 36% / 38% | 22,506 | 101.7 | 81.7 – 132.2 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Block | Mithril 2H Sword | 2.43 | 2.401 – 2.558 | 2.015 – 2.885 | Defence (2.43), Hitpoints (0.808) | 72.9 | 51% / 37% | 24,374 | 110.1 | 88.2 – 143.5 |  | 0 | Silted Oasis |
| Bug Swarm | 32 | Long-Range | Yew Bow | 0.302 | 0.299 – 0.321 | 0.251 – 0.372 | Defence (0.302), Ranged (0.705), Hitpoints (0.335) | 75.5 | 25% / 55% | 24,902 | 112.5 | 89.9 – 146.8 | 1,108 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Yew Bow | 0.517 | 0.512 – 0.546 | 0.429 – 0.614 | Defence (0.517), Ranged (1.208), Hitpoints (0.574) | 67.5 | 41% / 63% | 49,557 | 223.9 | 179.8 – 291.1 | 1,117 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Yew Bow | 0.39 | 0.386 – 0.409 | 0.323 – 0.459 | Defence (0.39), Ranged (0.91), Hitpoints (0.432) | 48.7 | 3% / 63% | 35,427 | 160.1 | 128.6 – 209.1 | 1,140 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Yew Bow | 0.53 | 0.525 – 0.561 | 0.441 – 0.651 | Defence (0.53), Ranged (1.237), Hitpoints (0.588) | 113.6 | 43% / 47% | 20,099 | 90.8 | 71.7 – 117.3 | 1,061 Mithril Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Yew Bow | 0.367 | 0.363 – 0.386 | 0.304 – 0.432 | Defence (0.367), Ranged (0.856), Hitpoints (0.406) | 44 | 31% / 48% | 23,978 | 108.3 | 87 – 141.8 | 1,146 Mithril Arrows | 0 | Murkwoods |
| Treant | 36 | Long-Range | Yew Bow | 0.062 | 0.069 – 0.639 | 0.056 – 0.825 | Defence (0.062), Ranged (0.145), Hitpoints (0.069) | 7.5 | 59% / 65% | 21,950 | 99.2 | 74.8 – 127.4 | 1,191 Mithril Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Yew Bow | 0.287 | 0.284 – 0.301 | 0.237 – 0.336 | Defence (0.287), Ranged (0.669), Hitpoints (0.318) | 31.9 | 24% / 54% | 52,939 | 239.2 | 192.3 – 313.6 | 1,161 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Yew Bow | 0.28 | 0.279 – 0.296 | 0.232 – 0.335 | Defence (0.28), Ranged (0.654), Hitpoints (0.31) | 36.5 | 24% / 51% | 33,393 | 150.9 | 121.2 – 197.9 | 1,155 Mithril Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Yew Bow | 0.816 | 0.803 – 0.851 | 0.675 – 0.954 | Defence (0.816), Ranged (1.905), Hitpoints (0.905) | 81.6 | 73% / 49% | 34,781 | 157.2 | 125.2 – 204.7 | 1,100 Mithril Arrows | 0 | Silted Oasis |
| Bug Swarm | 32 | Focused | Mystic Water Wand + Air Wave | 0.169 | 0.168 – 0.18 | 0.141 – 0.209 | Defence (0.169), Magic (0.394), Hitpoints (0.187) | 42.2 | 13% / 75% | 41,708 | 188.4 | 151.3 – 246.6 | 6,380 Air Rune, 1,276 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Mystic Water Wand + Air Wave | 0.187 | 0.186 – 0.197 | 0.155 – 0.222 | Defence (0.187), Magic (0.436), Hitpoints (0.207) | 24.4 | 13% / 78% | 76,161 | 344.1 | 277.3 – 450.3 | 6,501 Air Rune, 1,300 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Mystic Water Wand + Air Wave | 0.183 | 0.182 – 0.192 | 0.151 – 0.217 | Defence (0.183), Magic (0.427), Hitpoints (0.203) | 22.9 | 12% / 78% | 53,151 | 240.2 | 193.8 – 314.4 | 6,511 Air Rune, 1,302 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Mystic Water Wand + Air Wave | 0.281 | 0.279 – 0.299 | 0.234 – 0.356 | Defence (0.281), Magic (0.655), Hitpoints (0.311) | 60.2 | 18% / 45% | 24,505 | 110.7 | 89 – 143.7 | 6,258 Air Rune, 1,252 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Mystic Water Wand + Air Wave | 0.814 | 0.802 – 0.854 | 0.672 – 0.969 | Defence (0.814), Magic (1.899), Hitpoints (0.902) | 97.7 | 5% / 63% | 28,220 | 127.5 | 101.2 – 164.3 | 6,003 Air Rune, 1,201 Death Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Mystic Water Wand + Air Wave | 0.054 | 0.06 – 0.322 | 0.048 – 0.423 | Defence (0.054), Magic (0.127), Hitpoints (0.06) | 6.5 | 23% / 79% | 31,523 | 142.4 | 111.5 – 183.4 | 6,622 Air Rune, 1,324 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Mystic Water Wand + Air Wave | 0.669 | 0.661 – 0.703 | 0.555 – 0.794 | Defence (0.669), Magic (1.561), Hitpoints (0.742) | 74.3 | 4% / 67% | 59,742 | 269.9 | 215.9 – 351.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Mystic Water Wand + Air Wave | 0.444 | 0.441 – 0.471 | 0.37 – 0.533 | Defence (0.444), Magic (1.036), Hitpoints (0.492) | 57.9 | 27% / 66% | 40,473 | 182.9 | 147 – 237.7 | 6,273 Air Rune, 1,255 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Mystic Water Wand + Air Wave | 0.348 | 0.345 – 0.366 | 0.288 – 0.408 | Defence (0.348), Magic (0.811), Hitpoints (0.386) | 34.8 | 2% / 65% | 46,090 | 208.2 | 167.3 – 273.4 | 6,430 Air Rune, 1,286 Death Rune | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Adamant 2H Sword |
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Magic Bow + Sea Griffin Arrow |
| Magic | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Mystic Water Wand |

63 dòng: quái lv 41–50 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Block | Adamant 2H Sword | 0.614 | 0.645 – 0.716 | 0.529 – 1.69 | Defence (0.614), Hitpoints (0.204) | 18.4 | 28% / 88% | 52,976 | 193.9 | 154.9 – 252.7 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Block | Adamant 2H Sword | 3.886 | 3.84 – 4.105 | 3.226 – 4.685 | Defence (3.886), Hitpoints (1.292) | 109.3 | 64% / 46% | 31,169 | 114.1 | 90.1 – 147.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Block | Adamant 2H Sword | 2.122 | 2.103 – 2.248 | 1.763 – 2.528 | Defence (2.122), Hitpoints (0.706) | 63.7 | 36% / 3% | 22,237 | 81.4 | 65.5 – 105.7 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Block | Adamant 2H Sword | 1.448 | 1.44 – 1.536 | 1.209 – 1.736 | Defence (1.448), Hitpoints (0.481) | 48.3 | 27% / 88% | 50,139 | 183.5 | 147.4 – 237.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Block | Adamant 2H Sword | 3.692 | 3.646 – 3.918 | 3.072 – 4.519 | Defence (3.692), Hitpoints (1.228) | 127.8 | 63% / 46% | 21,030 | 77 | 60.9 – 99.6 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Block | Adamant 2H Sword | 3.599 | 3.553 – 3.805 | 2.983 – 4.333 | Defence (3.599), Hitpoints (1.197) | 101.2 | 64% / 29% | 13,998 | 51.2 | 40.6 – 66 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Block | Adamant 2H Sword | 3.674 | 3.631 – 3.882 | 3.05 – 4.439 | Defence (3.674), Hitpoints (1.222) | 110.2 | 61% / 48% | 24,840 | 90.9 | 71.8 – 117.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Block | Adamant 2H Sword | 1.099 | 1.093 – 1.159 | 0.91 – 1.307 | Defence (1.099), Hitpoints (0.365) | 30 | 2% / 89% | 100,122 | 366.5 | 294.8 – 474.3 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Block | Adamant 2H Sword | 2.863 | 2.826 – 2.976 | 2.348 – 3.33 | Defence (2.863), Hitpoints (0.952) | 31.4 | 5% / 61% | 41,190 | 150.8 | 121.2 – 197.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Block | Adamant 2H Sword | 3.114 | 3.084 – 3.268 | 2.587 – 3.646 | Defence (3.114), Hitpoints (1.035) | 52.9 | 47% / 57% | 42,613 | 156 | 125.4 – 203.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Block | Adamant 2H Sword | 2.26 | 2.233 – 2.389 | 1.875 – 2.712 | Defence (2.26), Hitpoints (0.751) | 72.6 | 39% / 3% | 21,533 | 78.8 | 63.1 – 102.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Block | Adamant 2H Sword | 3.514 | 3.457 – 3.674 | 2.898 – 4.152 | Defence (3.514), Hitpoints (1.169) | 87.8 | 55% / 52% | 40,804 | 149.4 | 118.5 – 193.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Block | Adamant 2H Sword | 1.504 | 1.59 – 1.812 | 1.312 – 3.942 | Defence (1.504), Hitpoints (0.5) | 54.1 | 61% / 5% | 43,444 | 159 | 121.2 – 207 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Block | Adamant 2H Sword | 1.138 | 1.133 – 1.202 | 0.943 – 1.356 | Defence (1.138), Hitpoints (0.379) | 29.3 | 2% / 89% | 57,287 | 209.7 | 168.7 – 271.3 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Block | Adamant 2H Sword | 0.762 | 0.849 – 2.937 | 0.682 – 3.798 | Defence (0.762), Hitpoints (0.253) | 19.1 | 58% / 32% | 15,423 | 56.5 | 43.3 – 72.7 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Block | Adamant 2H Sword | 3.571 | 3.526 – 3.783 | 2.949 – 4.303 | Defence (3.571), Hitpoints (1.188) | 84.6 | 58% / 51% | 26,196 | 95.9 | 76.2 – 124.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Block | Adamant 2H Sword | 2.219 | 2.197 – 2.329 | 1.843 – 2.611 | Defence (2.219), Hitpoints (0.738) | 52.5 | 36% / 33% | 25,103 | 91.9 | 73.8 – 119.8 |  | 0 | Silted Oasis |
| Sailfish | 48 | Block | Adamant 2H Sword | 0.834 | 0.876 – 0.977 | 0.723 – 2.2 | Defence (0.834), Hitpoints (0.277) | 26.8 | 34% / 32% | 32,696 | 119.7 | 95 – 156.3 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Block | Adamant 2H Sword | 3.122 | 3.082 – 3.28 | 2.589 – 3.678 | Defence (3.122), Hitpoints (1.038) | 66.9 | 48% / 61% | 50,928 | 186.4 | 149.8 – 242.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Block | Adamant 2H Sword | 1.427 | 1.489 – 1.647 | 1.238 – 3.586 | Defence (1.427), Hitpoints (0.475) | 34.7 | 56% / 36% | 25,828 | 94.5 | 74 – 123.6 |  | 0 | Misty Thicket |
| Wolf | 50 | Block | Adamant 2H Sword | 1.942 | 1.931 – 2.06 | 1.61 – 2.321 | Defence (1.942), Hitpoints (0.646) | 48.5 | 33% / 34% | 24,921 | 91.2 | 73.3 – 119.2 |  | 0 | Towering Divide |
| Will O Wisp | 41 | Long-Range | Magic Bow | 0.335 | 0.354 – 0.393 | 0.291 – 0.879 | Defence (0.335), Ranged (0.782), Hitpoints (0.371) | 33.5 | 48% / 41% | 20,045 | 73.4 | 57.4 – 95.9 | 1,159 Sea Griffin Arrow | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Magic Bow | 0.492 | 0.489 – 0.519 | 0.407 – 0.585 | Defence (0.492), Ranged (1.148), Hitpoints (0.545) | 46.1 | 31% / 58% | 46,316 | 169.6 | 136.2 – 221.8 | 1,144 Sea Griffin Arrow | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Magic Bow | 0.351 | 0.348 – 0.369 | 0.29 – 0.413 | Defence (0.351), Ranged (0.818), Hitpoints (0.389) | 35.1 | 24% / 43% | 36,820 | 134.8 | 108.3 – 176.9 | 1,157 Sea Griffin Arrow | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Magic Bow | 0.778 | 0.766 – 0.814 | 0.642 – 0.919 | Defence (0.778), Ranged (1.815), Hitpoints (0.862) | 86.4 | 46% / 42% | 18,761 | 68.7 | 54.5 – 89.1 | 1,094 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Magic Bow | 0.469 | 0.466 – 0.497 | 0.39 – 0.561 | Defence (0.469), Ranged (1.094), Hitpoints (0.52) | 54.1 | 3% / 58% | 31,812 | 116.5 | 93.6 – 151.8 | 1,134 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Magic Bow | 0.479 | 0.477 – 0.506 | 0.397 – 0.569 | Defence (0.479), Ranged (1.119), Hitpoints (0.531) | 45 | 34% / 43% | 24,179 | 88.5 | 71.1 – 115.8 | 1,145 Sea Griffin Arrow | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Magic Bow | 0.448 | 0.445 – 0.472 | 0.371 – 0.531 | Defence (0.448), Ranged (1.045), Hitpoints (0.496) | 44.8 | 28% / 59% | 36,427 | 133.3 | 107.1 – 174.5 | 1,145 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Magic Bow | 0.758 | 0.748 – 0.797 | 0.628 – 0.894 | Defence (0.758), Ranged (1.768), Hitpoints (0.84) | 68.9 | 44% / 5% | 45,120 | 165.2 | 132.5 – 214.9 | 1,116 Sea Griffin Arrow | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Magic Bow | 0.281 | 0.276 – 0.292 | 0.229 – 0.326 | Defence (0.281), Ranged (0.655), Hitpoints (0.311) | 10.3 | 2% / 69% | 52,546 | 192.3 | 155.4 – 251.8 | 1,187 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Magic Bow | 0.576 | 0.569 – 0.599 | 0.473 – 0.669 | Defence (0.576), Ranged (1.345), Hitpoints (0.639) | 32.6 | 35% / 68% | 56,305 | 206.1 | 165.7 – 270.4 | 1,160 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Magic Bow | 0.384 | 0.38 – 0.404 | 0.318 – 0.452 | Defence (0.384), Ranged (0.895), Hitpoints (0.425) | 41.1 | 26% / 44% | 35,536 | 130.1 | 104.4 – 170.3 | 1,150 Sea Griffin Arrow | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Magic Bow | 0.669 | 0.662 – 0.7 | 0.556 – 0.785 | Defence (0.669), Ranged (1.56), Hitpoints (0.741) | 55.7 | 42% / 64% | 56,678 | 207.5 | 166.8 – 270.1 | 1,132 Sea Griffin Arrow | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Magic Bow | 0.208 | 0.218 – 0.243 | 0.18 – 0.48 | Defence (0.208), Ranged (0.485), Hitpoints (0.231) | 25 | 28% / 61% | 59,768 | 218.8 | 175 – 285.9 | 1,170 Sea Griffin Arrow | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Magic Bow | 0.642 | 0.636 – 0.673 | 0.534 – 0.754 | Defence (0.642), Ranged (1.498), Hitpoints (0.712) | 55 | 36% / 51% | 26,594 | 97.3 | 78.2 – 126.8 | 1,133 Sea Griffin Arrow | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Magic Bow | 0.03 | 0.033 – 0.545 | 0.027 – 0.715 | Defence (0.03), Ranged (0.07), Hitpoints (0.033) | 2.5 | 45% / 43% | 22,849 | 83.6 | 65 – 107.4 | 1,197 Sea Griffin Arrow | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Magic Bow | 0.505 | 0.5 – 0.528 | 0.417 – 0.589 | Defence (0.505), Ranged (1.177), Hitpoints (0.559) | 39.8 | 31% / 62% | 36,317 | 132.9 | 106.7 – 174.1 | 1,151 Sea Griffin Arrow | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Magic Bow | 0.375 | 0.372 – 0.394 | 0.31 – 0.439 | Defence (0.375), Ranged (0.875), Hitpoints (0.416) | 29.6 | 26% / 44% | 37,386 | 136.9 | 110.1 – 179.2 | 1,164 Sea Griffin Arrow | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Magic Bow | 0.164 | 0.172 – 0.191 | 0.142 – 0.363 | Defence (0.164), Ranged (0.383), Hitpoints (0.182) | 17.6 | 23% / 47% | 52,360 | 191.7 | 154 – 250.4 | 1,178 Sea Griffin Arrow | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Magic Bow | 0.321 | 0.318 – 0.336 | 0.265 – 0.375 | Defence (0.321), Ranged (0.748), Hitpoints (0.355) | 22.9 | 19% / 69% | 65,859 | 241.1 | 194.5 – 315.7 | 1,172 Sea Griffin Arrow | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Magic Bow | 0.193 | 0.201 – 0.224 | 0.166 – 0.411 | Defence (0.193), Ranged (0.451), Hitpoints (0.214) | 15.7 | 26% / 53% | 41,720 | 152.7 | 123.2 – 199.5 | 1,181 Sea Griffin Arrow | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Magic Bow | 0.322 | 0.319 – 0.338 | 0.267 – 0.378 | Defence (0.322), Ranged (0.751), Hitpoints (0.357) | 26.8 | 22% / 49% | 40,292 | 147.5 | 118.7 – 192.8 | 1,167 Sea Griffin Arrow | 0 | Towering Divide |
| Will O Wisp | 41 | Focused | Mystic Water Wand + Water Wave | 0.137 | 0.143 – 0.159 | 0.118 – 0.366 | Defence (0.137), Magic (0.32), Hitpoints (0.152) | 13.7 | 17% / 3% | 16,378 | 60 | 48.2 – 78.3 | 6,574 Water Rune, 1,315 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Mystic Water Wand + Air Surge | 0.242 | 0.24 – 0.255 | 0.2 – 0.287 | Defence (0.242), Magic (0.564), Hitpoints (0.268) | 22.7 | 14% / 76% | 67,636 | 247.6 | 199.8 – 324.2 | 7,815 Air Rune, 2,605 Death Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Mystic Water Wand + Earth Wave | 0.864 | 0.851 – 0.904 | 0.713 – 1.021 | Defence (0.864), Magic (2.016), Hitpoints (0.957) | 86.4 | 44% / 59% | 39,083 | 143.1 | 113.6 – 185.6 | 6,080 Earth Rune, 1,216 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Mystic Water Wand + Earth Wave | 0.311 | 0.31 – 0.33 | 0.258 – 0.373 | Defence (0.311), Magic (0.725), Hitpoints (0.344) | 34.5 | 17% / 3% | 15,851 | 58 | 46.6 – 76.2 | 6,432 Earth Rune, 1,286 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Mystic Water Wand + Air Surge | 0.236 | 0.235 – 0.249 | 0.195 – 0.281 | Defence (0.236), Magic (0.55), Hitpoints (0.261) | 27.2 | 14% / 75% | 46,906 | 171.7 | 138.2 – 224.5 | 7,778 Air Rune, 2,593 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Mystic Water Wand + Fire Wave | 0.985 | 0.968 – 1.029 | 0.811 – 1.165 | Defence (0.985), Magic (2.298), Hitpoints (1.092) | 92.3 | 5% / 57% | 25,301 | 92.6 | 73.4 – 119.6 | 6,039 Fire Rune, 1,208 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Mystic Water Wand + Air Surge | 0.216 | 0.215 – 0.229 | 0.179 – 0.258 | Defence (0.216), Magic (0.505), Hitpoints (0.24) | 21.6 | 13% / 76% | 52,411 | 191.9 | 155 – 251.3 | 7,824 Air Rune, 2,608 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Mystic Water Wand + Fire Wave | 0.231 | 0.23 – 0.243 | 0.191 – 0.273 | Defence (0.231), Magic (0.539), Hitpoints (0.256) | 21 | 12% / 37% | 38,944 | 142.6 | 115.2 – 186.8 | 6,524 Fire Rune, 1,305 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Mystic Water Wand + Air Surge | 0.125 | 0.122 – 0.13 | 0.101 – 0.145 | Defence (0.125), Magic (0.291), Hitpoints (0.138) | 4.6 | 9% / 81% | 67,778 | 248.1 | 200.2 – 324.6 | 7,963 Air Rune, 2,654 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Mystic Water Wand + Water Wave | 0.162 | 0.16 – 0.17 | 0.133 – 0.19 | Defence (0.162), Magic (0.378), Hitpoints (0.179) | 9.2 | 9% / 81% | 75,382 | 275.9 | 222.8 – 360.9 | 6,604 Water Rune, 1,321 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Mystic Water Wand + Air Surge | 0.993 | 0.981 – 1.048 | 0.823 – 1.196 | Defence (0.993), Magic (2.316), Hitpoints (1.1) | 106.3 | 46% / 59% | 37,475 | 137.2 | 108.3 – 177 | 7,133 Air Rune, 2,378 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Mystic Water Wand + Fire Wave | 0.206 | 0.204 – 0.216 | 0.17 – 0.241 | Defence (0.206), Magic (0.48), Hitpoints (0.228) | 17.1 | 12% / 79% | 79,712 | 291.8 | 236.1 – 383 | 6,550 Fire Rune, 1,310 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Mystic Water Wand + Earth Wave | 0.104 | 0.109 – 0.122 | 0.089 – 0.239 | Defence (0.104), Magic (0.243), Hitpoints (0.115) | 12.5 | 13% / 77% | 83,220 | 304.6 | 246 – 397.8 | 6,582 Earth Rune, 1,316 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Mystic Water Wand + Fire Wave | 0.242 | 0.241 – 0.256 | 0.2 – 0.288 | Defence (0.242), Magic (0.565), Hitpoints (0.268) | 20.7 | 13% / 37% | 22,020 | 80.6 | 65.2 – 105.6 | 6,526 Fire Rune, 1,305 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Mystic Water Wand + Air Surge | 0.234 | 0.258 – 0.827 | 0.21 – 1.069 | Defence (0.234), Magic (0.547), Hitpoints (0.26) | 19.5 | 43% / 58% | 25,287 | 92.6 | 71.3 – 119.2 | 7,841 Air Rune, 2,614 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Mystic Water Wand + Fire Wave | 0.208 | 0.205 – 0.218 | 0.171 – 0.243 | Defence (0.208), Magic (0.485), Hitpoints (0.231) | 16.4 | 12% / 77% | 50,245 | 183.9 | 148.8 – 241.5 | 6,555 Fire Rune, 1,311 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Mystic Water Wand + Air Surge | 0.51 | 0.507 – 0.538 | 0.423 – 0.605 | Defence (0.51), Magic (1.191), Hitpoints (0.566) | 40.3 | 26% / 59% | 41,322 | 151.3 | 121.4 – 198.1 | 7,671 Air Rune, 2,557 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Mystic Water Wand + Earth Wave | 0.352 | 0.373 – 0.416 | 0.307 – 0.87 | Defence (0.352), Magic (0.822), Hitpoints (0.391) | 37.8 | 41% / 62% | 56,758 | 207.8 | 162.3 – 271.7 | 6,410 Earth Rune, 1,282 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Mystic Water Wand + Air Surge | 0.147 | 0.146 – 0.154 | 0.12 – 0.173 | Defence (0.147), Magic (0.342), Hitpoints (0.163) | 10.5 | 9% / 82% | 84,658 | 309.9 | 250.4 – 404.9 | 7,914 Air Rune, 2,638 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Mystic Water Wand + Air Surge | 0.356 | 0.373 – 0.412 | 0.308 – 0.85 | Defence (0.356), Magic (0.83), Hitpoints (0.394) | 28.9 | 4% / 64% | 42,801 | 156.7 | 124.7 – 204.6 | 7,765 Air Rune, 2,588 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Mystic Water Wand + Air Surge | 0.764 | 0.757 – 0.809 | 0.634 – 0.911 | Defence (0.764), Magic (1.782), Hitpoints (0.846) | 63.6 | 4% / 63% | 42,188 | 154.4 | 124.2 – 200.5 | 7,481 Air Rune, 2,494 Death Rune | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune 2H Sword |
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Rune 2H Crossbow + Emerald Bolts |
| Magic | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Water Fury Wand |

60 dòng: quái lv 51–60 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Block | Rune 2H Sword | 1.69 | 1.786 – 2.008 | 1.477 – 4.577 | Defence (1.69), Hitpoints (0.562) | 46.1 | 65% / 28% | 30,365 | 94.1 | 71.9 – 122.9 |  | 0 | Crescent Lake |
| Wyvern | 51 | Block | Rune 2H Sword | 1.897 | 1.881 – 1.992 | 1.566 – 2.216 | Defence (1.897), Hitpoints (0.631) | 26.3 | 26% / 32% | 24,405 | 75.6 | 60.9 – 98.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Block | Rune 2H Sword | 4.776 | 4.69 – 4.994 | 3.937 – 5.641 | Defence (4.776), Hitpoints (1.588) | 95.5 | 64% / 45% | 35,703 | 110.6 | 87.7 – 142.5 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Block | Rune 2H Sword | 3.13 | 3.094 – 3.307 | 2.594 – 3.809 | Defence (3.13), Hitpoints (1.041) | 100.6 | 44% / 47% | 48,779 | 151.2 | 119.8 – 194.8 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Block | Rune 2H Sword | 4.352 | 4.285 – 4.546 | 3.591 – 5.113 | Defence (4.352), Hitpoints (1.447) | 85.2 | 64% / 3% | 22,650 | 70.2 | 55.8 – 91.2 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Block | Rune 2H Sword | 0.718 | 0.716 – 0.76 | 0.594 – 0.858 | Defence (0.718), Hitpoints (0.239) | 16.1 | 1% / 3% | 31,038 | 96.2 | 77.8 – 126.3 |  | 0 | Sea Cliffside |
| Culfish | 54 | Block | Rune 2H Sword | 0.631 | 0.661 – 0.733 | 0.544 – 1.742 | Defence (0.631), Hitpoints (0.21) | 16.2 | 25% / 89% | 103,667 | 321.2 | 257.1 – 417.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Block | Rune 2H Sword | 1.072 | 1.068 – 1.143 | 0.898 – 1.335 | Defence (1.072), Hitpoints (0.356) | 48.2 | 19% / 9% | 118,230 | 366.4 | 294.3 – 474.1 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Block | Rune 2H Sword | 0.411 | 0.453 – 2.235 | 0.366 – 2.925 | Defence (0.411), Hitpoints (0.137) | 7.7 | 42% / 89% | 64,886 | 201.1 | 157.3 – 257.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Block | Rune 2H Sword | 2.687 | 2.662 – 2.823 | 2.231 – 3.17 | Defence (2.687), Hitpoints (0.893) | 51.5 | 38% / 29% | 29,147 | 90.3 | 72.6 – 117.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Block | Rune 2H Sword | 3.617 | 3.575 – 3.781 | 2.972 – 4.202 | Defence (3.617), Hitpoints (1.202) | 44 | 46% / 58% | 60,333 | 187 | 150.1 – 244.8 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Block | Rune 2H Sword | 1.425 | 1.412 – 1.495 | 1.177 – 1.663 | Defence (1.425), Hitpoints (0.474) | 25.1 | 21% / 9% | 71,315 | 221 | 178 – 286.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Block | Rune 2H Sword | 3.589 | 3.549 – 3.786 | 2.976 – 4.243 | Defence (3.589), Hitpoints (1.193) | 67.3 | 48% / 5% | 54,088 | 167.6 | 134.6 – 217.9 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Block | Rune 2H Sword | 0.915 | 0.964 – 1.071 | 0.793 – 2.731 | Defence (0.915), Hitpoints (0.304) | 21.1 | 37% / 33% | 34,361 | 106.5 | 84.5 – 138.8 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Block | Rune 2H Sword | 3.73 | 3.693 – 3.904 | 3.107 – 4.359 | Defence (3.73), Hitpoints (1.24) | 58.9 | 5% / 56% | 56,145 | 174 | 139.9 – 226 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Block | Rune 2H Sword | 0.59 | 0.651 – 2.923 | 0.526 – 3.813 | Defence (0.59), Hitpoints (0.196) | 10.2 | 5% / 38% | 48,061 | 148.9 | 115.6 – 191.5 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Block | Rune 2H Sword | 1.408 | 1.391 – 1.474 | 1.157 – 1.649 | Defence (1.408), Hitpoints (0.468) | 15.8 | 22% / 9% | 112,732 | 349.3 | 282.5 – 451.3 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Block | Rune 2H Sword | 1.476 | 1.464 – 1.55 | 1.221 – 1.727 | Defence (1.476), Hitpoints (0.491) | 21.8 | 21% / 4% | 34,472 | 106.8 | 86.3 – 139.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Block | Rune 2H Sword | 1.469 | 1.615 – 4.238 | 1.316 – 5.505 | Defence (1.469), Hitpoints (0.488) | 24 | 66% / 58% | 49,210 | 152.5 | 117.5 – 195.9 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Block | Rune 2H Sword | 1.152 | 1.278 – 3.076 | 1.032 – 4.014 | Defence (1.152), Hitpoints (0.383) | 20.7 | 53% / 33% | 36,449 | 113 | 88.2 – 145.6 |  | 0 | Mausoleum |
| Nightfang Fish | 51 | Long-Range | Rune 2H Crossbow | 0.243 | 0.255 – 0.282 | 0.21 – 0.648 | Defence (0.243), Ranged (0.567), Hitpoints (0.269) | 22.1 | 34% / 43% | 51,817 | 160.6 | 127.9 – 209.4 | 978 Emerald Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Rune 2H Crossbow | 0.679 | 0.673 – 0.712 | 0.559 – 0.795 | Defence (0.679), Ranged (1.584), Hitpoints (0.752) | 31.3 | 38% / 49% | 40,975 | 127 | 102.1 – 166.4 | 968 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Rune 2H Crossbow | 0.715 | 0.71 – 0.757 | 0.592 – 0.85 | Defence (0.715), Ranged (1.668), Hitpoints (0.792) | 47.6 | 37% / 57% | 53,429 | 165.6 | 133 – 216.5 | 951 Emerald Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Rune 2H Crossbow | 0.315 | 0.314 – 0.336 | 0.262 – 0.386 | Defence (0.315), Ranged (0.734), Hitpoints (0.349) | 33.7 | 17% / 59% | 72,299 | 224 | 180 – 294.1 | 966 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Rune 2H Crossbow | 0.59 | 0.585 – 0.619 | 0.488 – 0.691 | Defence (0.59), Ranged (1.376), Hitpoints (0.654) | 38.5 | 32% / 46% | 39,569 | 122.6 | 98.4 – 160.7 | 961 Emerald Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Rune 2H Crossbow | 0.125 | 0.125 – 0.132 | 0.104 – 0.149 | Defence (0.125), Ranged (0.292), Hitpoints (0.139) | 9.4 | 7% / 4% | 46,527 | 144.2 | 116.4 – 188.6 | 990 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Rune 2H Crossbow | 0.323 | 0.342 – 0.383 | 0.28 – 0.972 | Defence (0.323), Ranged (0.754), Hitpoints (0.358) | 27.7 | 44% / 45% | 43,136 | 133.7 | 104.8 – 174.5 | 972 Emerald Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Rune 2H Crossbow | 0.784 | 0.781 – 0.836 | 0.653 – 1.006 | Defence (0.784), Ranged (1.83), Hitpoints (0.869) | 117.7 | 44% / 52% | 53,173 | 164.8 | 130.2 – 212.9 | 880 Emerald Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Rune 2H Crossbow | 0.33 | 0.366 – 1.068 | 0.296 – 1.382 | Defence (0.33), Ranged (0.771), Hitpoints (0.366) | 20.6 | 61% / 45% | 26,946 | 83.5 | 64.4 – 107.4 | 979 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Rune 2H Crossbow | 0.461 | 0.458 – 0.485 | 0.382 – 0.544 | Defence (0.461), Ranged (1.075), Hitpoints (0.511) | 29.4 | 26% / 43% | 48,685 | 150.9 | 121.4 – 197.5 | 970 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Rune 2H Crossbow | 0.674 | 0.667 – 0.707 | 0.556 – 0.787 | Defence (0.674), Ranged (1.572), Hitpoints (0.747) | 27.3 | 34% / 69% | 80,049 | 248.1 | 199.7 – 324.3 | 972 Emerald Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Rune 2H Crossbow | 1.01 | 1 – 1.063 | 0.842 – 1.188 | Defence (1.01), Ranged (2.357), Hitpoints (1.119) | 59.4 | 49% / 5% | 32,238 | 99.9 | 80.3 – 129.7 | 939 Emerald Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Rune 2H Crossbow | 0.45 | 0.447 – 0.473 | 0.372 – 0.532 | Defence (0.45), Ranged (1.049), Hitpoints (0.498) | 28.1 | 23% / 61% | 76,072 | 235.7 | 189.7 – 308.3 | 971 Emerald Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Rune 2H Crossbow | 0.174 | 0.182 – 0.203 | 0.15 – 0.499 | Defence (0.174), Ranged (0.406), Hitpoints (0.193) | 13.4 | 26% / 45% | 51,224 | 158.7 | 127.2 – 207.2 | 986 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Rune 2H Crossbow | 0.712 | 0.705 – 0.747 | 0.588 – 0.834 | Defence (0.712), Ranged (1.661), Hitpoints (0.789) | 37.5 | 37% / 68% | 75,219 | 233.1 | 187.1 – 305.6 | 962 Emerald Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Rune 2H Crossbow | 0.073 | 0.081 – 0.532 | 0.065 – 0.7 | Defence (0.073), Ranged (0.171), Hitpoints (0.081) | 4.2 | 36% / 51% | 70,997 | 220 | 174.3 – 284.2 | 996 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Rune 2H Crossbow | 0.838 | 0.829 – 0.877 | 0.69 – 0.975 | Defence (0.838), Ranged (1.955), Hitpoints (0.928) | 31.4 | 39% / 5% | 52,200 | 161.8 | 130.1 – 212.1 | 968 Emerald Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Rune 2H Crossbow | 0.538 | 0.533 – 0.565 | 0.444 – 0.628 | Defence (0.538), Ranged (1.255), Hitpoints (0.596) | 26.4 | 3% / 58% | 54,303 | 168.3 | 135.5 – 220 | 973 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Rune 2H Crossbow | 0.262 | 0.289 – 0.919 | 0.234 – 1.202 | Defence (0.262), Ranged (0.611), Hitpoints (0.29) | 14.3 | 57% / 69% | 64,022 | 198.4 | 154.6 – 255.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Rune 2H Crossbow | 0.167 | 0.185 – 0.548 | 0.149 – 0.719 | Defence (0.167), Ranged (0.39), Hitpoints (0.185) | 10 | 37% / 49% | 59,609 | 184.7 | 146.6 – 238.9 | 990 Emerald Bolts | 0 | Mausoleum |
| Nightfang Fish | 51 | Focused | Water Fury Wand + Earth Surge | 0.516 | 0.544 – 0.604 | 0.45 – 1.357 | Defence (0.516), Magic (1.204), Hitpoints (0.572) | 46.9 | 54% / 58% | 56,034 | 173.6 | 132.7 – 226.7 | 7,617 Earth Rune, 2,539 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Water Fury Wand + Air Vortex | 0.653 | 0.646 – 0.685 | 0.538 – 0.761 | Defence (0.653), Magic (1.523), Hitpoints (0.723) | 30.1 | 26% / 63% | 43,882 | 136 | 109.4 – 178.1 | 9,047 Air Rune, 1,292 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Water Fury Wand + Air Vortex | 0.307 | 0.304 – 0.322 | 0.254 – 0.359 | Defence (0.307), Magic (0.716), Hitpoints (0.34) | 20.5 | 15% / 76% | 79,579 | 246.6 | 199.4 – 323.2 | 9,139 Air Rune, 1,306 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Fury Wand + Air Vortex | 0.158 | 0.158 – 0.167 | 0.131 – 0.189 | Defence (0.158), Magic (0.368), Hitpoints (0.175) | 16.9 | 8% / 77% | 105,727 | 327.6 | 265.1 – 430.1 | 9,172 Air Rune, 1,310 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Fury Wand + Fire Surge | 1.251 | 1.233 – 1.31 | 1.034 – 1.478 | Defence (1.251), Magic (2.918), Hitpoints (1.386) | 81.6 | 53% / 6% | 41,099 | 127.4 | 101.4 – 165.9 | 7,335 Fire Rune, 2,445 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Fury Wand + Air Vortex | 0.186 | 0.186 – 0.197 | 0.154 – 0.223 | Defence (0.186), Magic (0.434), Hitpoints (0.206) | 14 | 8% / 56% | 53,640 | 166.2 | 134.4 – 218.1 | 9,200 Air Rune, 1,314 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Water Fury Wand + Earth Surge | 0.153 | 0.161 – 0.178 | 0.132 – 0.412 | Defence (0.153), Magic (0.357), Hitpoints (0.17) | 13.1 | 17% / 33% | 35,054 | 108.6 | 87.3 – 141.8 | 7,893 Earth Rune, 2,631 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Fury Wand + Water Surge | 0.26 | 0.259 – 0.277 | 0.217 – 0.319 | Defence (0.26), Magic (0.606), Hitpoints (0.288) | 39 | 12% / 39% | 47,552 | 147.4 | 118.3 – 193.1 | 7,682 Water Rune, 2,561 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Fury Wand + Air Vortex | 0.131 | 0.144 – 0.596 | 0.116 – 0.781 | Defence (0.131), Magic (0.304), Hitpoints (0.145) | 8.2 | 28% / 33% | 21,849 | 67.7 | 53.2 – 87.4 | 9,256 Air Rune, 1,322 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Fury Wand + Air Vortex | 1.175 | 1.16 – 1.229 | 0.974 – 1.379 | Defence (1.175), Magic (2.741), Hitpoints (1.302) | 75 | 51% / 6% | 53,742 | 166.5 | 133.2 – 217.2 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Water Fury Wand + Water Surge | 0.204 | 0.202 – 0.213 | 0.167 – 0.238 | Defence (0.204), Magic (0.477), Hitpoints (0.227) | 8.3 | 1% / 82% | 106,232 | 329.2 | 265.8 – 430.3 | 7,932 Water Rune, 2,644 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Fury Wand + Fire Surge | 0.324 | 0.322 – 0.34 | 0.268 – 0.38 | Defence (0.324), Magic (0.757), Hitpoints (0.359) | 19.1 | 14% / 37% | 27,243 | 84.4 | 68.3 – 110.7 | 7,844 Fire Rune, 2,615 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Fury Wand + Air Vortex | 0.182 | 0.18 – 0.191 | 0.149 – 0.214 | Defence (0.182), Magic (0.425), Hitpoints (0.202) | 11.4 | 9% / 78% | 106,770 | 330.9 | 267.4 – 433.4 | 9,225 Air Rune, 1,318 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Fury Wand + Earth Surge | 0.255 | 0.266 – 0.296 | 0.22 – 0.745 | Defence (0.255), Magic (0.594), Hitpoints (0.282) | 19.6 | 28% / 6% | 57,326 | 177.6 | 141.3 – 231.5 | 7,840 Earth Rune, 2,613 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Fury Wand + Water Surge | 0.219 | 0.216 – 0.229 | 0.179 – 0.257 | Defence (0.219), Magic (0.511), Hitpoints (0.243) | 11.5 | 11% / 82% | 100,953 | 312.8 | 252.8 – 408.6 | 7,906 Water Rune, 2,635 Death Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Fury Wand + Air Vortex | 0.115 | 0.128 – 0.767 | 0.103 – 1.007 | Defence (0.115), Magic (0.269), Hitpoints (0.128) | 6.7 | 38% / 64% | 75,496 | 233.9 | 182.9 – 300.9 | 9,270 Air Rune, 1,324 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Fury Wand + Earth Surge | 0.338 | 0.334 – 0.353 | 0.276 – 0.395 | Defence (0.338), Magic (0.789), Hitpoints (0.375) | 12.7 | 15% / 37% | 42,456 | 131.6 | 106.3 – 172.5 | 7,897 Earth Rune, 2,632 Death Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Fury Wand + Air Vortex | 0.586 | 0.581 – 0.615 | 0.483 – 0.685 | Defence (0.586), Magic (1.368), Hitpoints (0.65) | 28.8 | 21% / 69% | 55,098 | 170.7 | 137.4 – 223.4 | 9,059 Air Rune, 1,294 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Fury Wand + Air Vortex | 0.07 | 0.077 – 0.372 | 0.062 – 0.492 | Defence (0.07), Magic (0.164), Hitpoints (0.078) | 3.8 | 19% / 82% | 83,354 | 258.3 | 208 – 335.5 | 9,297 Air Rune, 1,328 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Fury Wand + Air Vortex | 0.562 | 0.617 – 1.354 | 0.504 – 1.751 | Defence (0.562), Magic (1.312), Hitpoints (0.623) | 33.7 | 61% / 64% | 64,353 | 199.4 | 153.1 – 255.9 | 9,012 Air Rune, 1,288 Decay Rune | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel 2H Sword |
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Dawnsteel 2H Crossbow + Dragon Bone Bolts |
| Magic | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Water Fury Wand |

54 dòng: quái lv 61–70 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Block | Dawnsteel 2H Sword | 1.165 | 1.288 – 2.362 | 1.043 – 3.091 | Defence (1.165), Hitpoints (0.387) | 16.6 | 38% / 9% | 120,757 | 136.5 | 108.9 – 174.5 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Block | Dawnsteel 2H Sword | 1.522 | 1.584 – 1.765 | 1.315 – 3.769 | Defence (1.522), Hitpoints (0.506) | 22.4 | 44% / 3% | 37,174 | 42 | 33.5 – 54.9 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Block | Dawnsteel 2H Sword | 0.82 | 0.857 – 0.95 | 0.705 – 1.941 | Defence (0.82), Hitpoints (0.273) | 12.1 | 24% / 9% | 123,523 | 139.7 | 112.7 – 180.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Block | Dawnsteel 2H Sword | 2.32 | 2.428 – 2.684 | 2.011 – 5.964 | Defence (2.32), Hitpoints (0.771) | 34.2 | 65% / 48% | 46,893 | 53 | 41.4 – 69.3 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Block | Dawnsteel 2H Sword | 1.774 | 1.758 – 1.863 | 1.467 – 2.075 | Defence (1.774), Hitpoints (0.59) | 26.6 | 24% / 9% | 112,106 | 126.7 | 102 – 164.1 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Block | Dawnsteel 2H Sword | 4.156 | 4.105 – 4.314 | 3.409 – 4.816 | Defence (4.156), Hitpoints (1.382) | 34 | 58% / 39% | 39,557 | 44.7 | 35.9 – 58.7 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Block | Dawnsteel 2H Sword | 4.574 | 4.526 – 4.787 | 3.808 – 5.335 | Defence (4.574), Hitpoints (1.521) | 60.5 | 58% / 34% | 47,399 | 53.6 | 43.1 – 69.5 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Block | Dawnsteel 2H Sword | 0.827 | 0.862 – 0.953 | 0.711 – 1.988 | Defence (0.827), Hitpoints (0.275) | 11.6 | 25% / 9% | 128,632 | 145.4 | 117.3 – 187.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Block | Dawnsteel 2H Sword | 3.139 | 3.111 – 3.307 | 2.601 – 3.706 | Defence (3.139), Hitpoints (1.044) | 47.1 | 4% / 28% | 35,778 | 40.5 | 32.5 – 52.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Block | Dawnsteel 2H Sword | 4.256 | 4.2 – 4.433 | 3.489 – 4.928 | Defence (4.256), Hitpoints (1.415) | 45.1 | 48% / 58% | 73,447 | 83 | 66.7 – 108.7 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Block | Dawnsteel 2H Sword | 4.726 | 4.677 – 4.95 | 3.934 – 5.543 | Defence (4.726), Hitpoints (1.571) | 60.8 | 55% / 57% | 72,715 | 82.2 | 66.1 – 106.7 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Block | Dawnsteel 2H Sword | 1.247 | 1.375 – 4.767 | 1.116 – 6.206 | Defence (1.247), Hitpoints (0.414) | 16.3 | 66% / 6% | 76,094 | 86 | 66.4 – 110.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Block | Dawnsteel 2H Sword | 4.742 | 4.696 – 4.961 | 3.948 – 5.561 | Defence (4.742), Hitpoints (1.577) | 57.7 | 55% / 58% | 71,070 | 80.3 | 64.6 – 104.5 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Block | Dawnsteel 2H Sword | 4.562 | 4.517 – 4.777 | 3.796 – 5.311 | Defence (4.562), Hitpoints (1.517) | 56.2 | 53% / 54% | 69,506 | 78.6 | 63.2 – 102.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Block | Dawnsteel 2H Sword | 2.214 | 2.193 – 2.323 | 1.828 – 2.586 | Defence (2.214), Hitpoints (0.736) | 25.2 | 28% / 34% | 46,178 | 52.2 | 42 – 68.3 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Block | Dawnsteel 2H Sword | 1.598 | 1.574 – 1.666 | 1.306 – 1.856 | Defence (1.598), Hitpoints (0.531) | 18 | 21% / 91% | 112,832 | 127.6 | 103.2 – 163.8 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Block | Dawnsteel 2H Sword | 2.2 | 2.173 – 2.294 | 1.806 – 2.567 | Defence (2.2), Hitpoints (0.732) | 23 | 27% / 36% | 58,888 | 66.6 | 53.7 – 87.2 |  | 0 | Desert Plains |
| Sea Drake | 70 | Block | Dawnsteel 2H Sword | 1.452 | 1.431 – 1.515 | 1.184 – 1.689 | Defence (1.452), Hitpoints (0.483) | 10.7 | 18% / 32% | 49,337 | 55.8 | 45.1 – 73 |  | 0 | Sea Cliffside |
| Spiky Slug | 61 | Long-Range | Dawnsteel 2H Crossbow | 0.74 | 0.828 – 1.226 | 0.671 – 1.598 | Defence (0.74), Ranged (1.727), Hitpoints (0.82) | 35.2 | 58% / 49% | 53,435 | 60.4 | 47.4 – 78 | 964 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.277 | 0.289 – 0.321 | 0.239 – 0.667 | Defence (0.277), Ranged (0.647), Hitpoints (0.307) | 13.6 | 29% / 41% | 56,667 | 64.1 | 51.6 – 83.6 | 986 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.532 | 0.559 – 0.617 | 0.461 – 1.414 | Defence (0.532), Ranged (1.242), Hitpoints (0.59) | 26.2 | 53% / 45% | 50,954 | 57.6 | 45.7 – 75.2 | 973 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.289 | 0.302 – 0.335 | 0.249 – 0.739 | Defence (0.289), Ranged (0.675), Hitpoints (0.321) | 14.2 | 29% / 6% | 65,795 | 74.4 | 59.7 – 97.1 | 986 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Dawnsteel 2H Crossbow | 1.298 | 1.284 – 1.358 | 1.078 – 1.517 | Defence (1.298), Ranged (3.03), Hitpoints (1.439) | 64.9 | 52% / 46% | 45,754 | 51.7 | 41.6 – 67.2 | 934 Dragon Bone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.466 | 0.46 – 0.486 | 0.381 – 0.543 | Defence (0.466), Ranged (1.087), Hitpoints (0.516) | 12.7 | 25% / 57% | 64,368 | 72.8 | 58.8 – 95.4 | 987 Dragon Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Dawnsteel 2H Crossbow | 0.534 | 0.53 – 0.56 | 0.441 – 0.624 | Defence (0.534), Ranged (1.246), Hitpoints (0.592) | 23.6 | 25% / 52% | 81,230 | 91.8 | 74 – 120.2 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Dawnsteel 2H Crossbow | 0.43 | 0.449 – 0.499 | 0.371 – 1.169 | Defence (0.43), Ranged (1.003), Hitpoints (0.476) | 20.1 | 43% / 46% | 54,785 | 61.9 | 49.4 – 80.7 | 980 Dragon Bone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Dawnsteel 2H Crossbow | 0.548 | 0.543 – 0.576 | 0.453 – 0.641 | Defence (0.548), Ranged (1.28), Hitpoints (0.608) | 27.4 | 26% / 43% | 60,759 | 68.7 | 55.3 – 89.8 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Dawnsteel 2H Crossbow | 0.779 | 0.771 – 0.816 | 0.642 – 0.908 | Defence (0.779), Ranged (1.817), Hitpoints (0.863) | 27.5 | 33% / 69% | 97,531 | 110.3 | 88.7 – 144.2 | 972 Dragon Bone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Dawnsteel 2H Crossbow | 0.502 | 0.497 – 0.526 | 0.414 – 0.587 | Defence (0.502), Ranged (1.171), Hitpoints (0.556) | 21.5 | 21% / 67% | 97,234 | 109.9 | 88.8 – 144 | 978 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Dawnsteel 2H Crossbow | 0.234 | 0.259 – 1.064 | 0.209 – 1.381 | Defence (0.234), Ranged (0.547), Hitpoints (0.26) | 10.2 | 55% / 7% | 98,666 | 111.5 | 87.2 – 143.4 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Dawnsteel 2H Crossbow | 0.494 | 0.49 – 0.518 | 0.407 – 0.578 | Defence (0.494), Ranged (1.152), Hitpoints (0.547) | 20 | 21% / 68% | 93,837 | 106.1 | 85.8 – 139.1 | 980 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Dawnsteel 2H Crossbow | 0.873 | 0.865 – 0.915 | 0.72 – 1.018 | Defence (0.873), Ranged (2.038), Hitpoints (0.968) | 35.9 | 38% / 66% | 95,883 | 108.4 | 87 – 142.2 | 963 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Dawnsteel 2H Crossbow | 0.373 | 0.368 – 0.39 | 0.306 – 0.437 | Defence (0.373), Ranged (0.87), Hitpoints (0.413) | 14.2 | 18% / 52% | 76,534 | 86.5 | 70 – 113.5 | 986 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Dawnsteel 2H Crossbow | 0.949 | 0.937 – 0.989 | 0.78 – 1.103 | Defence (0.949), Ranged (2.214), Hitpoints (1.052) | 35.6 | 38% / 52% | 54,088 | 61.1 | 49.1 – 80.2 | 964 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Dawnsteel 2H Crossbow | 0.365 | 0.36 – 0.381 | 0.299 – 0.427 | Defence (0.365), Ranged (0.851), Hitpoints (0.404) | 12.7 | 17% / 54% | 96,383 | 109 | 88.1 – 142.8 | 987 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Long-Range | Dawnsteel 2H Crossbow | 0.238 | 0.235 – 0.248 | 0.193 – 0.277 | Defence (0.238), Ranged (0.555), Hitpoints (0.264) | 5.8 | 12% / 49% | 81,740 | 92.4 | 74.6 – 120.9 | 994 Dragon Bone Bolts | 0 | Sea Cliffside |
| Spiky Slug | 61 | Focused | Water Fury Wand + Water Vortex | 0.23 | 0.254 – 0.487 | 0.205 – 0.641 | Defence (0.23), Magic (0.537), Hitpoints (0.255) | 11 | 22% / 35% | 42,798 | 48.4 | 39.1 – 63 | 9,229 Water Rune, 1,318 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Fury Wand + Air Crush | 0.361 | 0.377 – 0.416 | 0.311 – 0.878 | Defence (0.361), Magic (0.842), Hitpoints (0.4) | 17.8 | 28% / 58% | 65,893 | 74.5 | 59.7 – 97.2 | 10,474 Air Rune, 2,618 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Fury Wand + Air Crush | 0.17 | 0.177 – 0.196 | 0.146 – 0.399 | Defence (0.17), Magic (0.396), Hitpoints (0.188) | 8.3 | 14% / 32% | 41,142 | 46.5 | 37.5 – 60.7 | 10,576 Air Rune, 2,644 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Fury Wand + Air Crush | 0.149 | 0.154 – 0.172 | 0.128 – 0.334 | Defence (0.149), Magic (0.348), Hitpoints (0.165) | 7.3 | 13% / 79% | 94,674 | 107 | 86.3 – 139.9 | 10,587 Air Rune, 2,647 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Fury Wand + Air Crush | 0.358 | 0.355 – 0.376 | 0.296 – 0.419 | Defence (0.358), Magic (0.835), Hitpoints (0.396) | 17.9 | 14% / 33% | 38,088 | 43.1 | 34.8 – 56.5 | 10,472 Air Rune, 2,618 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Fury Wand + Air Crush | 0.981 | 0.967 – 1.018 | 0.8 – 1.135 | Defence (0.981), Magic (2.288), Hitpoints (1.087) | 26.8 | 39% / 69% | 63,725 | 72 | 58 – 94.2 | 10,376 Air Rune, 2,594 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Fury Wand + Air Crush | 1.099 | 1.089 – 1.154 | 0.911 – 1.287 | Defence (1.099), Magic (2.564), Hitpoints (1.218) | 48.5 | 39% / 65% | 83,431 | 94.3 | 75.8 – 123.2 | 10,139 Air Rune, 2,535 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Fury Wand + Air Crush | 0.174 | 0.181 – 0.2 | 0.15 – 0.417 | Defence (0.174), Magic (0.406), Hitpoints (0.193) | 8.2 | 14% / 33% | 43,088 | 48.7 | 39.3 – 63.6 | 10,578 Air Rune, 2,644 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Fury Wand + Air Crush | 1.285 | 1.271 – 1.344 | 1.068 – 1.5 | Defence (1.285), Magic (2.999), Hitpoints (1.425) | 64.3 | 46% / 6% | 68,755 | 77.7 | 62.5 – 100.9 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Fury Wand + Water Vortex | 0.197 | 0.195 – 0.206 | 0.161 – 0.23 | Defence (0.197), Magic (0.461), Hitpoints (0.219) | 7 | 8% / 83% | 129,464 | 146.4 | 118.1 – 191.1 | 9,267 Water Rune, 1,324 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Fury Wand + Air Crush | 0.249 | 0.245 – 0.26 | 0.204 – 0.292 | Defence (0.249), Magic (0.58), Hitpoints (0.276) | 10.7 | 9% / 82% | 131,077 | 148.2 | 119.7 – 193.6 | 10,551 Air Rune, 2,638 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Fury Wand + Water Vortex | 0.017 | 0.019 – 0.295 | 0.015 – 0.392 | Defence (0.017), Magic (0.041), Hitpoints (0.019) | 0.8 | 15% / 83% | 128,192 | 144.9 | 116.5 – 188.3 | 9,326 Water Rune, 1,332 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Fury Wand + Air Crush | 0.246 | 0.243 – 0.258 | 0.202 – 0.289 | Defence (0.246), Magic (0.574), Hitpoints (0.273) | 10 | 9% / 82% | 124,978 | 141.3 | 114.1 – 184.6 | 10,558 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Fury Wand + Water Vortex | 0.23 | 0.227 – 0.24 | 0.188 – 0.268 | Defence (0.23), Magic (0.537), Hitpoints (0.255) | 9.5 | 1% / 81% | 131,831 | 149 | 120.4 – 194.9 | 9,243 Water Rune, 1,320 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Fury Wand + Air Crush | 0.942 | 0.931 – 0.983 | 0.777 – 1.095 | Defence (0.942), Magic (2.199), Hitpoints (1.044) | 35.8 | 34% / 67% | 80,990 | 91.6 | 73.5 – 120.2 | 10,278 Air Rune, 2,569 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Fury Wand + Air Crush | 0.325 | 0.321 – 0.339 | 0.265 – 0.379 | Defence (0.325), Magic (0.759), Hitpoints (0.36) | 12.2 | 12% / 37% | 43,153 | 48.8 | 39.4 – 63.9 | 10,534 Air Rune, 2,634 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Fury Wand + Air Crush | 0.915 | 0.905 – 0.957 | 0.753 – 1.065 | Defence (0.915), Magic (2.135), Hitpoints (1.014) | 31.9 | 33% / 68% | 101,143 | 114.3 | 91.9 – 149.9 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Water Fury Wand + Air Crush | 0.636 | 0.626 – 0.663 | 0.52 – 0.739 | Defence (0.636), Magic (1.485), Hitpoints (0.705) | 15.7 | 23% / 65% | 90,678 | 102.5 | 82.9 – 134.7 | 10,496 Air Rune, 2,624 Decay Rune | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon 2H Sword |
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Dragon 2H Crossbow + Diamond Bolts |
| Magic | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Phantom Wand |

63 dòng: quái lv 71–80 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Block | Dragon 2H Sword | 0.841 | 0.928 – 3.781 | 0.75 – 4.953 | Defence (0.841), Hitpoints (0.28) | 9.7 | 49% / 32% | 41,123 | 46.5 | 36.4 – 59.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Block | Dragon 2H Sword | 4.12 | 4.082 – 4.322 | 3.413 – 4.811 | Defence (4.12), Hitpoints (1.37) | 44.7 | 45% / 28% | 36,768 | 41.6 | 33.4 – 54.4 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Block | Dragon 2H Sword | 2.308 | 2.28 – 2.403 | 1.887 – 2.685 | Defence (2.308), Hitpoints (0.767) | 23.6 | 27% / 9% | 117,411 | 132.7 | 107 – 171.4 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Block | Dragon 2H Sword | 3.024 | 2.991 – 3.151 | 2.489 – 3.524 | Defence (3.024), Hitpoints (1.005) | 29.3 | 32% / 3% | 41,695 | 47.1 | 37.9 – 61.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Block | Dragon 2H Sword | 2.2 | 2.17 – 2.299 | 1.81 – 2.571 | Defence (2.2), Hitpoints (0.732) | 20.2 | 26% / 9% | 119,335 | 134.9 | 109.1 – 173.7 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Block | Dragon 2H Sword | 3.182 | 3.148 – 3.337 | 2.62 – 3.706 | Defence (3.182), Hitpoints (1.058) | 31.5 | 34% / 34% | 59,855 | 67.7 | 54.4 – 88.7 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Block | Dragon 2H Sword | 2.122 | 2.087 – 2.21 | 1.733 – 2.462 | Defence (2.122), Hitpoints (0.706) | 15.3 | 25% / 9% | 122,611 | 138.6 | 112.1 – 178 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Block | Dragon 2H Sword | 0.189 | 0.209 – 2.889 | 0.168 – 3.799 | Defence (0.189), Hitpoints (0.063) | 0.8 | 41% / 4% | 46,020 | 52 | 41.8 – 67.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Block | Dragon 2H Sword | 1.567 | 1.547 – 1.641 | 1.286 – 1.834 | Defence (1.567), Hitpoints (0.521) | 14.2 | 19% / 91% | 145,916 | 165 | 133.4 – 211.8 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Block | Dragon 2H Sword | 1.314 | 1.288 – 1.361 | 1.068 – 1.525 | Defence (1.314), Hitpoints (0.437) | 3.1 | 17% / 92% | 127,627 | 144.3 | 116.4 – 185.6 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Block | Dragon 2H Sword | 4.84 | 4.779 – 5.021 | 3.97 – 5.615 | Defence (4.84), Hitpoints (1.609) | 33.5 | 49% / 59% | 87,188 | 98.6 | 79.2 – 129.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Block | Dragon 2H Sword | 5.537 | 5.481 – 5.792 | 4.605 – 6.46 | Defence (5.537), Hitpoints (1.841) | 62.3 | 57% / 56% | 83,776 | 94.7 | 76.2 – 122.9 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Block | Dragon 2H Sword | 0.693 | 0.718 – 0.799 | 0.597 – 1.591 | Defence (0.693), Hitpoints (0.23) | 6.7 | 17% / 91% | 163,283 | 184.6 | 148.9 – 237.3 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Block | Dragon 2H Sword | 1.083 | 1.067 – 1.129 | 0.881 – 1.256 | Defence (1.083), Hitpoints (0.36) | 8.5 | 13% / 91% | 219,193 | 247.8 | 200.1 – 318.4 |  | 0.01 | Windy Plains |
| Baby Wurm | 79 | Block | Dragon 2H Sword | 0.044 | 0.049 – 2.832 | 0.039 – 3.714 | Defence (0.044), Hitpoints (0.015) | 0.2 | 39% / 38% | 76,121 | 86.1 | 69.2 – 112.3 |  | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Block | Dragon 2H Sword | 0.805 | 0.838 – 0.928 | 0.694 – 1.86 | Defence (0.805), Hitpoints (0.268) | 8.1 | 21% / 91% | 148,632 | 168 | 135.6 – 215.9 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Block | Dragon 2H Sword | 4.482 | 4.923 – 6.034 | 4.015 – 7.834 | Defence (4.482), Hitpoints (1.49) | 45.3 | 74% / 56% | 75,453 | 85.3 | 67.1 – 110.5 |  | 0 | Dreary Barrens |
| Vampire | 79 | Block | Dragon 2H Sword | 5.496 | 5.428 – 5.748 | 4.561 – 6.398 | Defence (5.496), Hitpoints (1.827) | 56.2 | 62% / 34% | 48,330 | 54.6 | 43.9 – 71.1 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Block | Dragon 2H Sword | 1.299 | 1.281 – 1.355 | 1.057 – 1.507 | Defence (1.299), Hitpoints (0.432) | 7.8 | 16% / 91% | 189,345 | 214.1 | 172.8 – 275.1 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Block | Dragon 2H Sword | 5.005 | 4.939 – 5.196 | 4.097 – 5.807 | Defence (5.005), Hitpoints (1.664) | 30 | 53% / 62% | 98,758 | 111.7 | 89.8 – 146.2 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Block | Dragon 2H Sword | 7.262 | 7.149 – 7.543 | 5.949 – 8.398 | Defence (7.262), Hitpoints (2.415) | 43.6 | 84% / 74% | 148,141 | 167.5 | 134.5 – 219.2 |  | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Long-Range | Dragon 2H Crossbow | 0.221 | 0.244 – 1.179 | 0.197 – 1.546 | Defence (0.221), Ranged (0.517), Hitpoints (0.245) | 8.5 | 59% / 51% | 71,396 | 80.7 | 63.1 – 103.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Dragon 2H Crossbow | 0.699 | 0.693 – 0.733 | 0.577 – 0.817 | Defence (0.699), Ranged (1.63), Hitpoints (0.774) | 25.2 | 29% / 4% | 57,359 | 64.8 | 52.2 – 84.8 | 974 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Dragon 2H Crossbow | 1.3 | 1.287 – 1.361 | 1.077 – 1.515 | Defence (1.3), Ranged (3.034), Hitpoints (1.441) | 44.3 | 45% / 44% | 46,913 | 53 | 42.6 – 69.4 | 955 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Dragon 2H Crossbow | 1.027 | 1.018 – 1.077 | 0.846 – 1.197 | Defence (1.027), Ranged (2.397), Hitpoints (1.139) | 33.1 | 43% / 47% | 72,407 | 81.9 | 65.8 – 107.4 | 966 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Dragon 2H Crossbow | 1.262 | 1.249 – 1.321 | 1.04 – 1.471 | Defence (1.262), Ranged (2.944), Hitpoints (1.398) | 38.6 | 44% / 45% | 49,352 | 55.8 | 44.8 – 73.1 | 961 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Dragon 2H Crossbow | 0.539 | 0.532 – 0.563 | 0.443 – 0.629 | Defence (0.539), Ranged (1.257), Hitpoints (0.597) | 17.8 | 22% / 47% | 92,572 | 104.7 | 84.7 – 137.3 | 982 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Dragon 2H Crossbow | 1.229 | 1.213 – 1.276 | 1.005 – 1.426 | Defence (1.229), Ranged (2.868), Hitpoints (1.363) | 29.5 | 43% / 47% | 52,300 | 59.1 | 47.6 – 77.4 | 970 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Dragon 2H Crossbow | 0.041 | 0.045 – 0.954 | 0.036 – 1.257 | Defence (0.041), Ranged (0.095), Hitpoints (0.045) | 0.6 | 53% / 6% | 74,602 | 84.3 | 67.8 – 109.7 | 999 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Dragon 2H Crossbow | 1.21 | 1.198 – 1.267 | 0.997 – 1.413 | Defence (1.21), Ranged (2.822), Hitpoints (1.341) | 36.6 | 42% / 55% | 71,803 | 81.2 | 65.2 – 106.5 | 963 Diamond Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Dragon 2H Crossbow | 0.807 | 0.792 – 0.839 | 0.657 – 0.936 | Defence (0.807), Ranged (1.884), Hitpoints (0.895) | 6.5 | 31% / 6% | 70,636 | 79.9 | 64.5 – 104.4 | 993 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Dragon 2H Crossbow | 0.86 | 0.848 – 0.897 | 0.704 – 1 | Defence (0.86), Ranged (2.006), Hitpoints (0.953) | 19.8 | 33% / 7% | 114,896 | 129.9 | 105.1 – 170.3 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Dragon 2H Crossbow | 1.363 | 1.35 – 1.431 | 1.131 – 1.585 | Defence (1.363), Ranged (3.18), Hitpoints (1.511) | 51.1 | 52% / 67% | 109,669 | 124 | 99.6 – 161.7 | 948 Diamond Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Dragon 2H Crossbow | 0.478 | 0.498 – 0.551 | 0.412 – 1.229 | Defence (0.478), Ranged (1.116), Hitpoints (0.53) | 15.4 | 4% / 56% | 84,709 | 95.8 | 76.7 – 125 | 984 Diamond Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Dragon 2H Crossbow | 1.321 | 1.309 – 1.384 | 1.088 – 1.541 | Defence (1.321), Ranged (3.082), Hitpoints (1.464) | 34.5 | 47% / 56% | 110,315 | 124.7 | 100.2 – 163.8 | 965 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Dragon 2H Crossbow | 0.004 | 0.005 – 0.941 | 0.004 – 1.238 | Defence (0.004), Ranged (0.01), Hitpoints (0.005) | 0.1 | 51% / 58% | 125,298 | 141.7 | 113.9 – 184.7 | 1,000 Diamond Bolts | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Dragon 2H Crossbow | 0.534 | 0.557 – 0.619 | 0.461 – 1.379 | Defence (0.534), Ranged (1.246), Hitpoints (0.592) | 17.8 | 46% / 54% | 73,736 | 83.4 | 66.7 – 108.7 | 982 Diamond Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Dragon 2H Crossbow | 0.676 | 0.749 – 0.935 | 0.606 – 1.226 | Defence (0.676), Ranged (1.578), Hitpoints (0.75) | 22.8 | 42% / 66% | 98,765 | 111.7 | 89.9 – 145.4 | 977 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Dragon 2H Crossbow | 0.639 | 0.633 – 0.67 | 0.527 – 0.747 | Defence (0.639), Ranged (1.49), Hitpoints (0.708) | 21.8 | 27% / 53% | 84,050 | 95 | 76.7 – 124.5 | 978 Diamond Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Dragon 2H Crossbow | 1.023 | 1.009 – 1.066 | 0.835 – 1.19 | Defence (1.023), Ranged (2.386), Hitpoints (1.133) | 20.4 | 37% / 59% | 102,681 | 116.1 | 93.9 – 152.2 | 979 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Dragon 2H Crossbow | 0.476 | 0.469 – 0.496 | 0.388 – 0.554 | Defence (0.476), Ranged (1.111), Hitpoints (0.528) | 9.5 | 19% / 7% | 124,864 | 141.2 | 114 – 184.7 | 990 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Dragon 2H Crossbow | 0.431 | 0.425 – 0.449 | 0.351 – 0.5 | Defence (0.431), Ranged (1.006), Hitpoints (0.478) | 8.6 | 19% / 80% | 179,158 | 202.6 | 163.5 – 264.8 | 991 Diamond Bolts | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Focused | Phantom Wand + Water Crush | 0.255 | 0.281 – 1.165 | 0.227 – 1.519 | Defence (0.255), Magic (0.594), Hitpoints (0.282) | 9.8 | 41% / 66% | 76,573 | 86.6 | 67.7 – 111.3 | 10,560 Water Rune, 2,640 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Phantom Wand + Air Crush | 0.853 | 0.846 – 0.895 | 0.703 – 0.999 | Defence (0.853), Magic (1.991), Hitpoints (0.946) | 30.8 | 29% / 57% | 68,307 | 77.2 | 62.1 – 101.2 | 10,331 Air Rune, 2,583 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Phantom Wand + Earth Crush | 0.476 | 0.47 – 0.498 | 0.391 – 0.557 | Defence (0.476), Magic (1.111), Hitpoints (0.527) | 16.2 | 15% / 31% | 37,622 | 42.5 | 34.4 – 55.9 | 10,490 Earth Rune, 2,623 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Phantom Wand + Air Crush | 0.813 | 0.805 – 0.851 | 0.671 – 0.949 | Defence (0.813), Magic (1.897), Hitpoints (0.901) | 26.2 | 27% / 63% | 81,804 | 92.5 | 74.5 – 120.9 | 10,382 Air Rune, 2,595 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Phantom Wand + Earth Crush | 0.462 | 0.456 – 0.482 | 0.378 – 0.539 | Defence (0.462), Magic (1.078), Hitpoints (0.512) | 14.2 | 15% / 32% | 39,324 | 44.5 | 35.9 – 58.3 | 10,513 Earth Rune, 2,628 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Phantom Wand + Air Crush | 0.752 | 0.745 – 0.789 | 0.621 – 0.878 | Defence (0.752), Magic (1.755), Hitpoints (0.834) | 24.8 | 22% / 63% | 102,955 | 116.4 | 93.8 – 152.3 | 10,397 Air Rune, 2,599 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Phantom Wand + Earth Crush | 0.44 | 0.433 – 0.459 | 0.359 – 0.511 | Defence (0.44), Magic (1.027), Hitpoints (0.488) | 10.6 | 14% / 33% | 41,369 | 46.8 | 37.8 – 61.2 | 10,552 Earth Rune, 2,638 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Phantom Wand + Water Crush | 0.055 | 0.06 – 0.883 | 0.049 – 1.162 | Defence (0.055), Magic (0.128), Hitpoints (0.061) | 0.8 | 35% / 72% | 75,034 | 84.8 | 68.2 – 110.6 | 10,658 Water Rune, 2,664 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Phantom Wand + Air Crush | 0.319 | 0.315 – 0.334 | 0.261 – 0.374 | Defence (0.319), Magic (0.744), Hitpoints (0.353) | 9.7 | 1% / 4% | 59,575 | 67.3 | 54.4 – 88.1 | 10,562 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Phantom Wand + Earth Crush | 0.269 | 0.264 – 0.28 | 0.219 – 0.312 | Defence (0.269), Magic (0.628), Hitpoints (0.298) | 2.1 | 1% / 46% | 59,492 | 67.3 | 54.2 – 87.8 | 10,643 Earth Rune, 2,661 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Phantom Wand + Water Crush | 0.226 | 0.223 – 0.236 | 0.184 – 0.263 | Defence (0.226), Magic (0.528), Hitpoints (0.251) | 5.2 | 8% / 84% | 151,008 | 170.7 | 137.7 – 222.9 | 10,610 Water Rune, 2,652 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Phantom Wand + Air Crush | 0.224 | 0.221 – 0.234 | 0.183 – 0.262 | Defence (0.224), Magic (0.523), Hitpoints (0.248) | 8.4 | 9% / 82% | 151,621 | 171.4 | 138.4 – 224.1 | 10,575 Air Rune, 2,644 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Focused | Phantom Wand + Air Crush | 0.14 | 0.145 – 0.161 | 0.121 – 0.322 | Defence (0.14), Magic (0.326), Hitpoints (0.155) | 4.5 | 1% / 42% | 69,907 | 79 | 63.7 – 103.4 | 10,618 Air Rune, 2,654 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Focused | Phantom Wand + Air Crush | 0.239 | 0.235 – 0.249 | 0.194 – 0.278 | Defence (0.239), Magic (0.557), Hitpoints (0.265) | 6.2 | 9% / 41% | 90,577 | 102.4 | 82.6 – 133.9 | 10,599 Air Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Focused | Phantom Wand + Air Crush | 0.012 | 0.013 – 0.862 | 0.011 – 1.133 | Defence (0.012), Magic (0.028), Hitpoints (0.013) | 0.2 | 33% / 7% | 129,460 | 146.4 | 117.7 – 191 | 10,665 Air Rune, 2,666 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Phantom Wand + Water Crush | 0.165 | 0.17 – 0.19 | 0.142 – 0.386 | Defence (0.165), Magic (0.384), Hitpoints (0.182) | 5.5 | 11% / 39% | 59,537 | 67.3 | 54.2 – 88 | 10,607 Water Rune, 2,652 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Focused | Phantom Wand + Air Crush | 0.21 | 0.233 – 0.398 | 0.187 – 0.526 | Defence (0.21), Magic (0.489), Hitpoints (0.232) | 7.1 | 19% / 82% | 134,413 | 152 | 122.6 – 198.4 | 10,590 Air Rune, 2,647 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Phantom Wand + Air Crush | 1.23 | 1.217 – 1.285 | 1.011 – 1.428 | Defence (1.23), Magic (2.871), Hitpoints (1.364) | 42 | 42% / 66% | 87,767 | 99.2 | 79.7 – 129.8 | 10,210 Air Rune, 2,553 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Phantom Wand + Earth Crush | 0.263 | 0.259 – 0.274 | 0.214 – 0.306 | Defence (0.263), Magic (0.614), Hitpoints (0.291) | 5.3 | 9% / 45% | 87,037 | 98.4 | 79.4 – 128.7 | 10,610 Earth Rune, 2,652 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Phantom Wand + Water Crush | 0.213 | 0.21 – 0.222 | 0.173 – 0.247 | Defence (0.213), Magic (0.497), Hitpoints (0.236) | 4.3 | 8% / 84% | 161,951 | 183.1 | 147.7 – 239 | 10,620 Water Rune, 2,655 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Phantom Wand + Air Crush | 0.6 | 0.592 – 0.626 | 0.489 – 0.698 | Defence (0.6), Magic (1.401), Hitpoints (0.665) | 12 | 19% / 85% | 161,172 | 182.2 | 147.2 – 238 | 10,536 Air Rune, 2,634 Decay Rune | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Dragonrune Greatsword |
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Griffin 2H Crossbow + Jadestone Bolts |
| Magic | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Wand |

69 dòng: quái lv 81–90 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Block | Dragonrune Greatsword | 5.481 | 6.062 – 7.507 | 4.923 – 9.73 | Defence (5.481), Hitpoints (1.822) | 53.6 | 77% / 46% | 73,130 | 78.8 | 61.9 – 101.9 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Block | Dragonrune Greatsword | 1.034 | 1.071 – 1.184 | 0.892 – 2.067 | Defence (1.034), Hitpoints (0.344) | 6.2 | 19% / 91% | 106,042 | 114.3 | 92.1 – 146.9 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Block | Dragonrune Greatsword | 4.361 | 4.311 – 4.549 | 3.591 – 5.077 | Defence (4.361), Hitpoints (1.45) | 31.4 | 38% / 57% | 104,704 | 112.8 | 90.7 – 147.9 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Block | Dragonrune Greatsword | 6.917 | 6.834 – 7.214 | 5.679 – 8.03 | Defence (6.917), Hitpoints (2.3) | 51.9 | 67% / 29% | 61,246 | 66 | 53 – 86 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Block | Dragonrune Greatsword | 1.03 | 1.137 – 4.104 | 0.917 – 5.375 | Defence (1.03), Hitpoints (0.342) | 7.4 | 46% / 33% | 52,857 | 57 | 45.4 – 73.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Block | Dragonrune Greatsword | 2.647 | 2.613 – 2.762 | 2.169 – 3.089 | Defence (2.647), Hitpoints (0.88) | 17 | 25% / 33% | 63,510 | 68.5 | 55.4 – 89.8 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Block | Dragonrune Greatsword | 1.886 | 2.175 – 3.326 | 1.73 – 4.488 | Defence (1.886), Hitpoints (0.627) | 4.7 | 51% / 37% | 72,167 | 77.8 | 62.7 – 101.6 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Block | Dragonrune Greatsword | 0.93 | 0.961 – 1.058 | 0.801 – 1.538 | Defence (0.93), Hitpoints (0.309) | 3 | 16% / 92% | 198,024 | 213.4 | 171.9 – 274.5 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Block | Dragonrune Greatsword | 1.064 | 1.11 – 1.231 | 0.916 – 2.64 | Defence (1.064), Hitpoints (0.354) | 10 | 26% / 91% | 181,246 | 195.3 | 157.7 – 251 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Block | Dragonrune Greatsword | 1.236 | 1.22 – 1.29 | 1.006 – 1.438 | Defence (1.236), Hitpoints (0.411) | 8 | 13% / 91% | 235,744 | 254.1 | 205.1 – 326.4 |  | 0 | Windy Plains |
| Black Dragon | 85 | Block | Dragonrune Greatsword | 5.498 | 5.429 – 5.711 | 4.509 – 6.394 | Defence (5.498), Hitpoints (1.828) | 33.4 | 49% / 59% | 104,829 | 113 | 90.8 – 148.3 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Block | Dragonrune Greatsword | 4.735 | 4.681 – 4.925 | 3.882 – 5.502 | Defence (4.735), Hitpoints (1.574) | 27.9 | 42% / 58% | 123,699 | 133.3 | 107.3 – 174.3 |  | 0 | Windy Plains |
| Blood Imp | 86 | Block | Dragonrune Greatsword | 5.625 | 5.555 – 5.854 | 4.622 – 6.54 | Defence (5.625), Hitpoints (1.87) | 34.2 | 56% / 36% | 65,901 | 71 | 57.1 – 93.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Block | Dragonrune Greatsword | 1.781 | 1.755 – 1.857 | 1.451 – 2.074 | Defence (1.781), Hitpoints (0.592) | 10.3 | 19% / 91% | 198,691 | 214.1 | 173 – 274.5 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Block | Dragonrune Greatsword | 2.338 | 2.308 – 2.438 | 1.915 – 2.728 | Defence (2.338), Hitpoints (0.777) | 12.8 | 23% / 36% | 71,741 | 77.3 | 62.5 – 101.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Block | Dragonrune Greatsword | 2.945 | 2.905 – 3.071 | 2.406 – 3.425 | Defence (2.945), Hitpoints (0.979) | 15.6 | 29% / 34% | 72,502 | 78.1 | 63.2 – 102.6 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Block | Dragonrune Greatsword | 5.034 | 4.968 – 5.229 | 4.109 – 5.84 | Defence (5.034), Hitpoints (1.674) | 25.9 | 46% / 62% | 113,800 | 122.7 | 98.8 – 160.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Block | Dragonrune Greatsword | 2.812 | 2.773 – 2.933 | 2.295 – 3.27 | Defence (2.812), Hitpoints (0.935) | 13 | 28% / 35% | 76,334 | 82.3 | 66.5 – 107.9 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Block | Dragonrune Greatsword | 3.502 | 3.454 – 3.653 | 2.861 – 4.075 | Defence (3.502), Hitpoints (1.165) | 20.1 | 35% / 31% | 70,251 | 75.7 | 61.2 – 99.2 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Block | Dragonrune Greatsword | 5.746 | 5.684 – 5.971 | 4.705 – 6.671 | Defence (5.746), Hitpoints (1.911) | 26.5 | 54% / 61% | 122,218 | 131.7 | 106 – 172.2 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Block | Dragonrune Greatsword | 1.615 | 1.589 – 1.681 | 1.314 – 1.873 | Defence (1.615), Hitpoints (0.537) | 7.5 | 18% / 92% | 220,893 | 238.1 | 192.2 – 306 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Block | Dragonrune Greatsword | 6.365 | 6.288 – 6.639 | 5.245 – 7.397 | Defence (6.365), Hitpoints (2.116) | 35.4 | 6% / 53% | 102,208 | 110.2 | 88.5 – 144.6 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Block | Dragonrune Greatsword | 4.333 | 4.246 – 4.487 | 3.524 – 5.026 | Defence (4.333), Hitpoints (1.441) | 5.9 | 41% / 68% | 125,630 | 135.4 | 109.3 – 177.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Long-Range | Griffin 2H Crossbow | 1.097 | 1.217 – 1.516 | 0.985 – 1.988 | Defence (1.097), Ranged (2.56), Hitpoints (1.216) | 35.8 | 56% / 61% | 111,763 | 120.5 | 96 – 156.2 | 964 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Griffin 2H Crossbow | 0.734 | 0.764 – 0.839 | 0.632 – 1.635 | Defence (0.734), Ranged (1.713), Hitpoints (0.814) | 14.7 | 42% / 54% | 30,037 | 32.4 | 26.1 – 42.3 | 985 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Griffin 2H Crossbow | 2.236 | 2.215 – 2.346 | 1.858 – 2.602 | Defence (2.236), Ranged (5.218), Hitpoints (2.478) | 53.7 | 73% / 7% | 141,850 | 152.9 | 122.9 – 199.3 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Griffin 2H Crossbow | 0.875 | 0.864 – 0.912 | 0.718 – 1.021 | Defence (0.875), Ranged (2.042), Hitpoints (0.97) | 21.9 | 3% / 48% | 115,966 | 125 | 100.9 – 163.7 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Griffin 2H Crossbow | 0.28 | 0.309 – 1.327 | 0.249 – 1.73 | Defence (0.28), Ranged (0.653), Hitpoints (0.31) | 6.7 | 55% / 54% | 96,932 | 104.5 | 82.8 – 135.1 | 993 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Griffin 2H Crossbow | 0.928 | 0.916 – 0.968 | 0.758 – 1.08 | Defence (0.928), Ranged (2.166), Hitpoints (1.029) | 19.9 | 32% / 55% | 115,568 | 124.5 | 100.8 – 163.3 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Griffin 2H Crossbow | 0.282 | 0.323 – 0.539 | 0.26 – 0.732 | Defence (0.282), Ranged (0.659), Hitpoints (0.313) | 2.4 | 3% / 57% | 124,355 | 134 | 107.8 – 175 | 998 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Griffin 2H Crossbow | 0.69 | 0.712 – 0.784 | 0.593 – 1.247 | Defence (0.69), Ranged (1.609), Hitpoints (0.764) | 7.5 | 36% / 63% | 116,240 | 125.3 | 101.1 – 163.8 | 992 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Griffin 2H Crossbow | 0.547 | 0.572 – 0.635 | 0.471 – 1.552 | Defence (0.547), Ranged (1.276), Hitpoints (0.606) | 17.1 | 42% / 49% | 83,897 | 90.4 | 72.2 – 117.9 | 983 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Griffin 2H Crossbow | 1.921 | 1.898 – 2.004 | 1.579 – 2.228 | Defence (1.921), Ranged (4.481), Hitpoints (2.128) | 41.1 | 56% / 56% | 120,800 | 130.2 | 104.5 – 170.4 | 958 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | Griffin 2H Crossbow | 0.974 | 0.961 – 1.016 | 0.796 – 1.134 | Defence (0.974), Ranged (2.273), Hitpoints (1.08) | 19.7 | 31% / 72% | 143,413 | 154.6 | 125.1 – 202.7 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Griffin 2H Crossbow | 0.943 | 0.93 – 0.985 | 0.77 – 1.099 | Defence (0.943), Ranged (2.2), Hitpoints (1.045) | 18.5 | 3% / 69% | 166,085 | 179 | 144.9 – 234.8 | 981 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Long-Range | Griffin 2H Crossbow | 0.589 | 0.58 – 0.614 | 0.48 – 0.684 | Defence (0.589), Ranged (1.373), Hitpoints (0.652) | 11.9 | 21% / 57% | 118,346 | 127.5 | 103.1 – 167.1 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Griffin 2H Crossbow | 1.091 | 1.076 – 1.137 | 0.891 – 1.268 | Defence (1.091), Ranged (2.546), Hitpoints (1.209) | 21.1 | 32% / 57% | 105,685 | 113.9 | 92 – 149.2 | 978 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Griffin 2H Crossbow | 0.826 | 0.815 – 0.861 | 0.675 – 0.959 | Defence (0.826), Ranged (1.928), Hitpoints (0.916) | 15 | 3% / 58% | 127,119 | 137 | 110.8 – 179.9 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Griffin 2H Crossbow | 0.47 | 0.462 – 0.49 | 0.382 – 0.545 | Defence (0.47), Ranged (1.096), Hitpoints (0.52) | 8.3 | 17% / 54% | 128,105 | 138.1 | 111.5 – 180.5 | 992 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Griffin 2H Crossbow | 0.884 | 0.872 – 0.921 | 0.722 – 1.027 | Defence (0.884), Ranged (2.062), Hitpoints (0.979) | 15.2 | 29% / 73% | 152,198 | 164 | 132.7 – 215.4 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Griffin 2H Crossbow | 0.444 | 0.437 – 0.463 | 0.361 – 0.516 | Defence (0.444), Ranged (1.035), Hitpoints (0.492) | 6.8 | 16% / 55% | 133,587 | 144 | 116.2 – 188.3 | 993 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Griffin 2H Crossbow | 0.565 | 0.556 – 0.589 | 0.461 – 0.656 | Defence (0.565), Ranged (1.319), Hitpoints (0.626) | 10.8 | 2% / 49% | 126,494 | 136.3 | 110.2 – 178.5 | 989 Jadestone Bolts | 0.05 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Griffin 2H Crossbow | 0.546 | 0.537 – 0.567 | 0.444 – 0.633 | Defence (0.546), Ranged (1.274), Hitpoints (0.605) | 8.4 | 18% / 71% | 160,943 | 173.5 | 140.1 – 226.7 | 991 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Griffin 2H Crossbow | 0.993 | 0.976 – 1.034 | 0.811 – 1.151 | Defence (0.993), Ranged (2.316), Hitpoints (1.1) | 15.3 | 3% / 59% | 123,952 | 133.6 | 108 – 175.4 | 984 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Griffin 2H Crossbow | 0.789 | 0.779 – 0.825 | 0.647 – 0.922 | Defence (0.789), Ranged (1.841), Hitpoints (0.874) | 14.6 | 26% / 66% | 144,325 | 155.6 | 125.8 – 204.2 | 985 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Griffin 2H Crossbow | 0.755 | 0.739 – 0.781 | 0.613 – 0.876 | Defence (0.755), Ranged (1.761), Hitpoints (0.837) | 3.4 | 26% / 77% | 158,739 | 171.1 | 138 – 223.7 | 996 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Focused | Spectre Wand + Air Torrent | 0.294 | 0.325 – 0.601 | 0.262 – 0.791 | Defence (0.294), Magic (0.686), Hitpoints (0.326) | 9.6 | 25% / 65% | 133,309 | 143.7 | 116 – 187.6 | 11,883 Air Rune, 1,320 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Spectre Wand + Air Torrent | 0.231 | 0.239 – 0.265 | 0.199 – 0.446 | Defence (0.231), Magic (0.539), Hitpoints (0.256) | 4.6 | 12% / 5% | 43,502 | 46.9 | 37.8 – 61.3 | 11,944 Air Rune, 1,327 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Spectre Wand + Fire Crush | 0.318 | 0.314 – 0.332 | 0.259 – 0.37 | Defence (0.318), Magic (0.742), Hitpoints (0.352) | 7.6 | 11% / 73% | 169,066 | 182.2 | 147.1 – 238.2 | 10,584 Fire Rune, 2,646 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | Spectre Wand + Air Torrent | 1.744 | 1.722 – 1.816 | 1.431 – 2.023 | Defence (1.744), Magic (4.069), Hitpoints (1.933) | 43.6 | 54% / 52% | 103,126 | 111.1 | 89.2 – 145.5 | 11,467 Air Rune, 1,274 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Focused | Spectre Wand + Air Torrent | 0.259 | 0.286 – 1.318 | 0.231 – 1.719 | Defence (0.259), Magic (0.605), Hitpoints (0.287) | 6.2 | 43% / 58% | 87,329 | 94.1 | 74.6 – 121.7 | 11,924 Air Rune, 1,325 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Spectre Wand + Air Torrent | 0.768 | 0.757 – 0.8 | 0.627 – 0.893 | Defence (0.768), Magic (1.791), Hitpoints (0.851) | 16.4 | 24% / 58% | 104,359 | 112.5 | 91 – 147.7 | 11,799 Air Rune, 1,311 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Spectre Wand + Air Torrent | 0.721 | 0.819 – 1.413 | 0.662 – 1.886 | Defence (0.721), Magic (1.681), Hitpoints (0.799) | 6 | 6% / 6% | 111,310 | 120 | 96.7 – 156.7 | 11,927 Air Rune, 1,325 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Spectre Wand + Air Torrent | 0.204 | 0.211 – 0.232 | 0.176 – 0.329 | Defence (0.204), Magic (0.477), Hitpoints (0.227) | 2.2 | 1% / 59% | 120,745 | 130.1 | 104.8 – 170 | 11,973 Air Rune, 1,330 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Spectre Wand + Air Torrent | 0.247 | 0.257 – 0.285 | 0.213 – 0.594 | Defence (0.247), Magic (0.577), Hitpoints (0.274) | 7.7 | 16% / 44% | 83,594 | 90.1 | 72.7 – 117.6 | 11,906 Air Rune, 1,323 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Spectre Wand + Fire Crush | 0.301 | 0.297 – 0.314 | 0.245 – 0.349 | Defence (0.301), Magic (0.703), Hitpoints (0.334) | 6.5 | 9% / 52% | 127,069 | 136.9 | 110.5 – 179.1 | 10,596 Fire Rune, 2,649 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Focused | Spectre Wand + Water Crush | 0.248 | 0.244 – 0.259 | 0.202 – 0.288 | Defence (0.248), Magic (0.578), Hitpoints (0.275) | 5 | 9% / 75% | 163,990 | 176.7 | 142.6 – 231.2 | 10,612 Water Rune, 2,653 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Spectre Wand + Fire Crush | 0.312 | 0.307 – 0.325 | 0.254 – 0.362 | Defence (0.312), Magic (0.729), Hitpoints (0.346) | 6.1 | 11% / 72% | 190,818 | 205.7 | 166 – 269 | 10,600 Fire Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Focused | Spectre Wand + Fire Crush | 1.313 | 1.299 – 1.366 | 1.076 – 1.526 | Defence (1.313), Magic (3.064), Hitpoints (1.455) | 26.6 | 4% / 6% | 104,634 | 112.8 | 90.8 – 147.4 | 10,377 Fire Rune, 2,594 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Spectre Wand + Water Crush | 0.363 | 0.358 – 0.379 | 0.295 – 0.421 | Defence (0.363), Magic (0.847), Hitpoints (0.402) | 7 | 12% / 53% | 108,265 | 116.7 | 94.2 – 152.6 | 10,590 Water Rune, 2,648 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Spectre Wand + Water Crush | 0.727 | 0.714 – 0.756 | 0.593 – 0.842 | Defence (0.727), Magic (1.695), Hitpoints (0.805) | 13.2 | 22% / 61% | 114,699 | 123.6 | 99.9 – 162.1 | 10,523 Water Rune, 2,631 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Spectre Wand + Air Torrent | 1.209 | 1.187 – 1.257 | 0.987 – 1.403 | Defence (1.209), Magic (2.821), Hitpoints (1.34) | 21.3 | 38% / 57% | 115,427 | 124.4 | 100.5 – 163 | 11,739 Air Rune, 1,304 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Focused | Spectre Wand + Water Crush | 0.224 | 0.22 – 0.234 | 0.182 – 0.26 | Defence (0.224), Magic (0.523), Hitpoints (0.248) | 3.8 | 8% / 76% | 172,416 | 185.8 | 149.9 – 243 | 10,625 Water Rune, 2,656 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Spectre Wand + Earth Crush | 1.219 | 1.2 – 1.271 | 0.996 – 1.414 | Defence (1.219), Magic (2.845), Hitpoints (1.351) | 18.8 | 38% / 58% | 120,495 | 129.9 | 105.1 – 170.3 | 10,463 Earth Rune, 2,616 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | Spectre Wand + Earth Crush | 1.495 | 1.463 – 1.549 | 1.219 – 1.73 | Defence (1.495), Magic (3.488), Hitpoints (1.657) | 28.6 | 45% / 53% | 115,096 | 124 | 99.8 – 162.3 | 10,356 Earth Rune, 2,589 Decay Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Spectre Wand + Air Torrent | 0.225 | 0.222 – 0.235 | 0.183 – 0.262 | Defence (0.225), Magic (0.526), Hitpoints (0.25) | 3.5 | 9% / 74% | 181,731 | 195.9 | 158 – 256.1 | 11,958 Air Rune, 1,329 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Focused | Spectre Wand + Earth Crush | 0.327 | 0.321 – 0.341 | 0.266 – 0.38 | Defence (0.327), Magic (0.763), Hitpoints (0.363) | 5 | 11% / 56% | 127,092 | 137 | 110.5 – 179.2 | 10,612 Earth Rune, 2,653 Decay Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Spectre Wand + Earth Crush | 0.293 | 0.288 – 0.305 | 0.238 – 0.34 | Defence (0.293), Magic (0.684), Hitpoints (0.325) | 5.4 | 11% / 7% | 165,388 | 178.2 | 143.8 – 233.2 | 10,608 Earth Rune, 2,652 Decay Rune | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Spectre Wand + Water Crush | 0.185 | 0.181 – 0.192 | 0.15 – 0.215 | Defence (0.185), Magic (0.431), Hitpoints (0.205) | 0.8 | 7% / 8% | 176,298 | 190 | 153.1 – 248.2 | 10,658 Water Rune, 2,664 Decay Rune | 0.04 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Storm Fang 2H Sword |
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Storm Lynx 2H Crossbow + Jadestone Bolts |
| Magic | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Wand |

78 dòng: quái lv 91–99 × style, stance cho Defence XP/s P50 cao nhất.

| Quái | Lv | Stance | Đồ | Defence XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Block | Storm Fang 2H Sword | 2.545 | 2.502 – 2.648 | 2.077 – 2.951 | Defence (2.545), Hitpoints (0.846) | 13.6 | 25% / 6% | 144,636 | 93 | 75.2 – 122 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Block | Storm Fang 2H Sword | 4.587 | 4.545 – 4.811 | 3.789 – 5.354 | Defence (4.587), Hitpoints (1.525) | 24.6 | 43% / 39% | 92,684 | 59.6 | 48 – 78 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Block | Storm Fang 2H Sword | 4.083 | 4.006 – 4.242 | 3.327 – 4.73 | Defence (4.083), Hitpoints (1.358) | 9.9 | 43% / 69% | 144,481 | 92.9 | 75 – 121.5 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Block | Storm Fang 2H Sword | 4.818 | 4.749 – 5.006 | 3.933 – 5.59 | Defence (4.818), Hitpoints (1.602) | 24.8 | 45% / 4% | 96,754 | 62.2 | 50.1 – 81.4 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Block | Storm Fang 2H Sword | 7.25 | 7.154 – 7.545 | 5.938 – 8.396 | Defence (7.25), Hitpoints (2.411) | 44.1 | 6% / 67% | 169,760 | 109.1 | 87.6 – 142.9 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Block | Storm Fang 2H Sword | 0 | 0 – 3.87 | 0 – 5.076 | Defence (0), Hitpoints (0) | — | 44% / 57% |  |  | 52.9 – 87.9 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Block | Storm Fang 2H Sword | 0.859 | 0.951 – 2.451 | 0.764 – 3.244 | Defence (0.859), Hitpoints (0.286) | 4.7 | 27% / 5% | 103,079 | 66.3 | 53.4 – 86.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Block | Storm Fang 2H Sword | 6.394 | 6.285 – 6.655 | 5.219 – 7.415 | Defence (6.394), Hitpoints (2.126) | 13.7 | 53% / 69% | 121,876 | 78.3 | 63.3 – 102.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Block | Storm Fang 2H Sword | 2 | 1.971 – 2.085 | 1.63 – 2.331 | Defence (2), Hitpoints (0.665) | 11.5 | 2% / 65% | 118,400 | 76.1 | 61.5 – 99.7 |  | 0 | Storm Valley |
| Storm Fang | 92 | Block | Storm Fang 2H Sword | 6.709 | 6.615 – 6.969 | 5.503 – 7.774 | Defence (6.709), Hitpoints (2.231) | 40.8 | 61% / 5% | 113,400 | 72.9 | 58.5 – 95.5 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Block | Storm Fang 2H Sword | 6.558 | 6.476 – 6.825 | 5.375 – 7.607 | Defence (6.558), Hitpoints (2.18) | 42.2 | 54% / 69% | 132,900 | 85.4 | 68.6 – 111.8 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Block | Storm Fang 2H Sword | 7.133 | 7.05 – 7.423 | 5.855 – 8.274 | Defence (7.133), Hitpoints (2.372) | 41.1 | 6% / 65% | 149,286 | 96 | 77 – 125.6 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Block | Storm Fang 2H Sword | 2.904 | 2.866 – 3.029 | 2.373 – 3.386 | Defence (2.904), Hitpoints (0.966) | 17.2 | 26% / 51% | 107,262 | 69 | 55.8 – 90.5 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Block | Storm Fang 2H Sword | 3.713 | 3.676 – 3.891 | 3.065 – 4.337 | Defence (3.713), Hitpoints (1.235) | 23.1 | 34% / 46% | 95,134 | 61.2 | 49.3 – 80.1 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Block | Storm Fang 2H Sword | 4.037 | 4.439 – 7.5 | 3.617 – 9.703 | Defence (4.037), Hitpoints (1.342) | 29.1 | 74% / 66% | 116,449 | 74.9 | 58.7 – 96.8 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Block | Storm Fang 2H Sword | 1.266 | 1.398 – 3.636 | 1.129 – 4.787 | Defence (1.266), Hitpoints (0.421) | 8.9 | 43% / 62% | 130,867 | 84.1 | 67.5 – 109.4 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Block | Storm Fang 2H Sword | 1.912 | 1.887 – 1.994 | 1.56 – 2.23 | Defence (1.912), Hitpoints (0.636) | 10.8 | 19% / 66% | 183,380 | 117.9 | 95.3 – 154.4 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Block | Storm Fang 2H Sword | 2.834 | 2.781 – 2.945 | 2.309 – 3.284 | Defence (2.834), Hitpoints (0.943) | 10 | 26% / 51% | 97,186 | 62.5 | 50.5 – 81.8 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Block | Storm Fang 2H Sword | 1.569 | 1.731 – 5.074 | 1.401 – 6.625 | Defence (1.569), Hitpoints (0.522) | 10.6 | 56% / 47% | 91,954 | 59.1 | 46.8 – 76.4 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Block | Storm Fang 2H Sword | 2.79 | 3.074 – 7.683 | 2.498 – 9.982 | Defence (2.79), Hitpoints (0.928) | 18.5 | 77% / 64% | 115,551 | 74.3 | 58.1 – 95.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Block | Storm Fang 2H Sword | 0.799 | 0.884 – 3.526 | 0.711 – 4.642 | Defence (0.799), Hitpoints (0.266) | 4.9 | 42% / 63% | 108,091 | 69.5 | 56 – 90.3 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Block | Storm Fang 2H Sword | 3.608 | 3.547 – 3.756 | 2.944 – 4.183 | Defence (3.608), Hitpoints (1.2) | 13.2 | 33% / 47% | 115,581 | 74.3 | 60.1 – 97.4 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Block | Storm Fang 2H Sword | 2.044 | 2.004 – 2.122 | 1.664 – 2.369 | Defence (2.044), Hitpoints (0.679) | 8.8 | 21% / 66% | 174,478 | 112.2 | 90.6 – 146.7 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Block | Storm Fang 2H Sword | 6.961 | 6.867 – 7.224 | 5.676 – 8.058 | Defence (6.961), Hitpoints (2.314) | 29.1 | 6% / 66% | 117,694 | 75.7 | 60.9 – 99 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Block | Storm Fang 2H Sword | 2.018 | 1.98 – 2.097 | 1.642 – 2.34 | Defence (2.018), Hitpoints (0.671) | 7 | 2% / 66% | 153,702 | 98.8 | 79.8 – 129.2 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Block | Storm Fang 2H Sword | 1.552 | 1.518 – 1.606 | 1.26 – 1.798 | Defence (1.552), Hitpoints (0.516) | 0.7 | 16% / 72% | 101,529 | 65.3 | 52.6 – 85.3 |  | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Long-Range | Storm Lynx 2H Crossbow | 1.748 | 1.725 – 1.817 | 1.433 – 2.034 | Defence (1.748), Ranged (4.078), Hitpoints (1.937) | 31.2 | 48% / 51% | 102,880 | 66.1 | 53.2 – 86.7 | 968 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Storm Lynx 2H Crossbow | 0.659 | 0.65 – 0.69 | 0.54 – 0.773 | Defence (0.659), Ranged (1.537), Hitpoints (0.73) | 11.8 | 22% / 45% | 117,625 | 75.6 | 61.1 – 99.1 | 988 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Storm Lynx 2H Crossbow | 1.052 | 1.033 – 1.091 | 0.856 – 1.219 | Defence (1.052), Ranged (2.453), Hitpoints (1.165) | 8.5 | 3% / 62% | 111,281 | 71.5 | 57.8 – 93.5 | 991 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.723 | 0.713 – 0.753 | 0.59 – 0.84 | Defence (0.723), Ranged (1.687), Hitpoints (0.801) | 12.4 | 24% / 45% | 119,136 | 76.6 | 61.9 – 100.4 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.645 | 0.637 – 0.676 | 0.529 – 0.757 | Defence (0.645), Ranged (1.506), Hitpoints (0.715) | 13.1 | 19% / 69% | 199,336 | 128.2 | 103.6 – 168.1 | 987 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Storm Lynx 2H Crossbow | 0 | 0 – 1.186 | 0 – 1.555 | Defence (0), Ranged (0), Hitpoints (0) | — | 48% / 63% |  |  | 63 – 104.7 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.271 | 0.3 – 0.773 | 0.241 – 1.023 | Defence (0.271), Ranged (0.633), Hitpoints (0.301) | 4.9 | 31% / 57% | 126,453 | 81.3 | 65.5 – 106 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.025 | 1.006 – 1.065 | 0.834 – 1.189 | Defence (1.025), Ranged (2.392), Hitpoints (1.136) | 7.3 | 3% / 72% | 139,793 | 89.9 | 72.5 – 117.5 | 992 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.439 | 1.423 – 1.502 | 1.185 – 1.679 | Defence (1.439), Ranged (3.358), Hitpoints (1.595) | 27.7 | 39% / 57% | 87,727 | 56.4 | 45.4 – 73.8 | 972 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.664 | 0.654 – 0.692 | 0.541 – 0.771 | Defence (0.664), Ranged (1.548), Hitpoints (0.736) | 13.4 | 21% / 56% | 142,628 | 91.7 | 74.1 – 120.3 | 986 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.06 | 1.046 – 1.107 | 0.872 – 1.238 | Defence (1.06), Ranged (2.473), Hitpoints (1.175) | 22.7 | 31% / 72% | 154,737 | 99.5 | 80.3 – 130.3 | 977 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Storm Lynx 2H Crossbow | 0.789 | 0.779 – 0.823 | 0.646 – 0.921 | Defence (0.789), Ranged (1.842), Hitpoints (0.875) | 15.2 | 23% / 68% | 175,073 | 112.5 | 91 – 147.8 | 984 Jadestone Bolts | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Storm Lynx 2H Crossbow | 0.917 | 0.905 – 0.957 | 0.749 – 1.069 | Defence (0.917), Ranged (2.14), Hitpoints (1.016) | 18.1 | 3% / 58% | 130,653 | 84 | 68 – 110.2 | 982 Jadestone Bolts | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Storm Lynx 2H Crossbow | 0.53 | 0.523 – 0.555 | 0.434 – 0.622 | Defence (0.53), Ranged (1.238), Hitpoints (0.588) | 11 | 17% / 52% | 119,210 | 76.6 | 61.9 – 100.3 | 989 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Storm Lynx 2H Crossbow | 0.905 | 1.004 – 1.655 | 0.811 – 2.179 | Defence (0.905), Ranged (2.112), Hitpoints (1.003) | 21.7 | 59% / 69% | 134,621 | 86.5 | 68.7 – 112.4 | 978 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Storm Lynx 2H Crossbow | 1.047 | 1.157 – 1.989 | 0.938 – 2.583 | Defence (1.047), Ranged (2.442), Hitpoints (1.16) | 24.5 | 64% / 53% | 95,003 | 61.1 | 48.3 – 79 | 975 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Storm Lynx 2H Crossbow | 1.373 | 1.36 – 1.44 | 1.134 – 1.603 | Defence (1.373), Ranged (3.204), Hitpoints (1.522) | 25.9 | 38% / 59% | 137,415 | 88.3 | 71.1 – 115.5 | 974 Jadestone Bolts | 0 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Storm Lynx 2H Crossbow | 0.896 | 0.879 – 0.931 | 0.73 – 1.037 | Defence (0.896), Ranged (2.09), Hitpoints (0.993) | 10.5 | 3% / 57% | 118,692 | 76.3 | 61.6 – 99.9 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.455 | 0.502 – 1.474 | 0.406 – 1.923 | Defence (0.455), Ranged (1.062), Hitpoints (0.504) | 10.3 | 59% / 54% | 114,808 | 73.8 | 58.5 – 95.5 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.427 | 0.472 – 1.166 | 0.381 – 1.535 | Defence (0.427), Ranged (0.998), Hitpoints (0.474) | 9.4 | 41% / 67% | 133,092 | 85.6 | 68.7 – 111.3 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.814 | 0.898 – 1.932 | 0.729 – 2.527 | Defence (0.814), Ranged (1.899), Hitpoints (0.902) | 16.5 | 63% / 54% | 79,502 | 51.1 | 40.3 – 66.3 | 983 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.512 | 0.503 – 0.532 | 0.416 – 0.594 | Defence (0.512), Ranged (1.195), Hitpoints (0.567) | 6.2 | 17% / 54% | 142,821 | 91.8 | 74.1 – 120.1 | 994 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.11 | 1.096 – 1.157 | 0.908 – 1.296 | Defence (1.11), Ranged (2.59), Hitpoints (1.23) | 15.9 | 31% / 58% | 131,552 | 84.6 | 68.4 – 111.1 | 984 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.762 | 0.75 – 0.793 | 0.621 – 0.884 | Defence (0.762), Ranged (1.778), Hitpoints (0.845) | 10.6 | 23% / 69% | 136,447 | 87.7 | 70.9 – 114.8 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Storm Lynx 2H Crossbow | 1.113 | 1.096 – 1.159 | 0.908 – 1.292 | Defence (1.113), Ranged (2.598), Hitpoints (1.234) | 12.8 | 3% / 59% | 116,633 | 75 | 60.6 – 98.3 | 987 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Storm Lynx 2H Crossbow | 1.167 | 1.142 – 1.207 | 0.947 – 1.353 | Defence (1.167), Ranged (2.723), Hitpoints (1.293) | 1.8 | 33% / 66% | 80,242 | 51.6 | 41.6 – 67.4 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Focused | Spectre Wand + Earth Torrent | 0.438 | 0.431 – 0.457 | 0.357 – 0.508 | Defence (0.438), Magic (1.022), Hitpoints (0.486) | 7.8 | 13% / 47% | 105,276 | 67.7 | 54.6 – 88.5 | 11,904 Earth Rune, 1,323 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Spectre Wand + Earth Torrent | 1.716 | 1.694 – 1.782 | 1.404 – 1.991 | Defence (1.716), Magic (4.004), Hitpoints (1.902) | 30.6 | 47% / 49% | 107,128 | 68.9 | 55.4 – 90.2 | 11,625 Earth Rune, 1,292 Blood Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Spectre Wand + Earth Torrent | 0.329 | 0.322 – 0.34 | 0.267 – 0.381 | Defence (0.329), Magic (0.767), Hitpoints (0.364) | 2.7 | 1% / 59% | 115,246 | 74.1 | 59.7 – 96.8 | 11,967 Earth Rune, 1,330 Blood Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Spectre Wand + Earth Torrent | 0.958 | 0.945 – 0.999 | 0.783 – 1.113 | Defence (0.958), Magic (2.235), Hitpoints (1.062) | 16.4 | 26% / 49% | 109,801 | 70.6 | 57.1 – 92.7 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Spectre Wand + Air Torrent | 0.281 | 0.276 – 0.292 | 0.228 – 0.326 | Defence (0.281), Magic (0.655), Hitpoints (0.311) | 5.7 | 9% / 73% | 226,748 | 145.8 | 117.6 – 190.7 | 11,930 Air Rune, 1,326 Blood Rune | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Spectre Wand + Air Torrent | 0 | 0 – 1.011 | 0 – 1.326 | Defence (0), Magic (0), Hitpoints (0) | — | 34% / 65% |  |  | 56 – 93.1 | 0 Air Rune, 0 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Spectre Wand + Air Torrent | 0.116 | 0.129 – 0.579 | 0.103 – 0.762 | Defence (0.116), Magic (0.272), Hitpoints (0.129) | 2.1 | 21% / 6% | 114,064 | 73.3 | 59 – 95.7 | 11,974 Air Rune, 1,330 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Spectre Wand + Fire Torrent | 0.246 | 0.241 – 0.256 | 0.2 – 0.286 | Defence (0.246), Magic (0.575), Hitpoints (0.273) | 1.8 | 8% / 75% | 157,672 | 101.4 | 81.7 – 132.4 | 11,978 Fire Rune, 1,331 Blood Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Focused | Spectre Wand + Fire Torrent | 0.349 | 0.344 – 0.364 | 0.284 – 0.405 | Defence (0.349), Magic (0.814), Hitpoints (0.387) | 6.7 | 1% / 54% | 91,382 | 58.8 | 47.4 – 76.8 | 11,918 Fire Rune, 1,324 Blood Rune | 0 | Storm Valley |
| Storm Fang | 92 | Focused | Spectre Wand + Fire Torrent | 1.443 | 1.425 – 1.498 | 1.182 – 1.675 | Defence (1.443), Magic (3.368), Hitpoints (1.6) | 29.3 | 39% / 59% | 125,913 | 81 | 65.1 – 106 | 11,642 Fire Rune, 1,294 Blood Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Focused | Spectre Wand + Fire Torrent | 0.26 | 0.256 – 0.272 | 0.212 – 0.303 | Defence (0.26), Magic (0.607), Hitpoints (0.288) | 5.6 | 8% / 75% | 176,874 | 113.7 | 91.8 – 148.8 | 11,932 Fire Rune, 1,326 Blood Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Spectre Wand + Air Torrent | 0.275 | 0.271 – 0.287 | 0.224 – 0.32 | Defence (0.275), Magic (0.643), Hitpoints (0.305) | 5.3 | 9% / 72% | 199,653 | 128.4 | 103.6 – 167.9 | 11,935 Air Rune, 1,326 Blood Rune | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Spectre Wand + Air Torrent | 0.779 | 0.768 – 0.812 | 0.636 – 0.904 | Defence (0.779), Magic (1.818), Hitpoints (0.864) | 15.4 | 21% / 61% | 117,850 | 75.8 | 61.3 – 99.5 | 11,812 Air Rune, 1,312 Blood Rune | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Spectre Wand + Air Torrent | 1.248 | 1.227 – 1.296 | 1.018 – 1.445 | Defence (1.248), Magic (2.911), Hitpoints (1.383) | 25.8 | 38% / 56% | 107,164 | 68.9 | 55.5 – 90.1 | 11,684 Air Rune, 1,298 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Spectre Wand + Water Torrent | 0.151 | 0.168 – 0.5 | 0.135 – 0.662 | Defence (0.151), Magic (0.353), Hitpoints (0.168) | 3.6 | 19% / 72% | 154,750 | 99.5 | 80.1 – 129.8 | 11,956 Water Rune, 1,328 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Spectre Wand + Water Torrent | 0.19 | 0.21 – 0.643 | 0.168 – 0.85 | Defence (0.19), Magic (0.442), Hitpoints (0.21) | 4.4 | 22% / 49% | 97,378 | 62.6 | 50.4 – 81.7 | 11,946 Water Rune, 1,327 Blood Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Spectre Wand + Air Torrent | 0.335 | 0.33 – 0.348 | 0.273 – 0.389 | Defence (0.335), Magic (0.782), Hitpoints (0.371) | 6.3 | 1% / 55% | 143,193 | 92.1 | 74.3 – 120.4 | 11,923 Air Rune, 1,325 Blood Rune | 0 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Spectre Wand + Earth Torrent | 0.752 | 0.738 – 0.781 | 0.613 – 0.872 | Defence (0.752), Magic (1.755), Hitpoints (0.834) | 8.8 | 2% / 6% | 107,215 | 68.9 | 55.7 – 90.1 | 11,892 Earth Rune, 1,321 Blood Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Spectre Wand + Water Torrent | 0.341 | 0.377 – 1.384 | 0.304 – 1.807 | Defence (0.341), Magic (0.797), Hitpoints (0.378) | 7.7 | 44% / 57% | 104,763 | 67.3 | 53.5 – 87.2 | 11,906 Water Rune, 1,323 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Spectre Wand + Water Torrent | 0.066 | 0.073 – 0.526 | 0.059 – 0.696 | Defence (0.066), Magic (0.154), Hitpoints (0.073) | 1.5 | 2% / 7% | 152,242 | 97.9 | 78.7 – 127.8 | 11,982 Water Rune, 1,331 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Spectre Wand + Water Torrent | 0.108 | 0.119 – 0.609 | 0.096 – 0.805 | Defence (0.108), Magic (0.251), Hitpoints (0.119) | 2.2 | 22% / 5% | 81,194 | 52.2 | 42 – 68.1 | 11,973 Water Rune, 1,330 Blood Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Spectre Wand + Earth Torrent | 1.351 | 1.329 – 1.407 | 1.104 – 1.567 | Defence (1.351), Magic (3.153), Hitpoints (1.498) | 16.4 | 37% / 57% | 128,948 | 82.9 | 67.1 – 108.8 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Focused | Spectre Wand + Earth Torrent | 0.358 | 0.351 – 0.372 | 0.291 – 0.415 | Defence (0.358), Magic (0.835), Hitpoints (0.397) | 5.1 | 11% / 54% | 135,016 | 86.8 | 70 – 113.6 | 11,938 Earth Rune, 1,326 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Spectre Wand + Earth Torrent | 0.262 | 0.256 – 0.271 | 0.212 – 0.303 | Defence (0.262), Magic (0.61), Hitpoints (0.29) | 3.6 | 9% / 72% | 154,632 | 99.4 | 80.2 – 130 | 11,955 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Spectre Wand + Earth Torrent | 0.354 | 0.347 – 0.368 | 0.287 – 0.41 | Defence (0.354), Magic (0.825), Hitpoints (0.392) | 4.1 | 11% / 55% | 119,592 | 76.9 | 62 – 100.6 | 11,950 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Spectre Wand + Earth Torrent | 0.265 | 0.259 – 0.274 | 0.215 – 0.307 | Defence (0.265), Magic (0.619), Hitpoints (0.294) | 0.4 | 8% / 63% | 83,357 | 53.6 | 43.2 – 70 | 11,995 Earth Rune, 1,333 Blood Rune | 0 | Kraken's Domain (dungeon) |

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
| Defence Initiate | 0% |  |
| Apprentice Guard | 5% | +10% Defence XP |
| Journeyman Guard | 10% | +15% Evasion Rating; +5% Protection Rating |
| Skilled Guard | 20% | -10% Accuracy Rating [khi: Đang đánh ở Combat Areas]; -10% Accuracy Rating [khi: Đang đánh ở Slayer Zones] |
| Veteran Guard | 40% | Another bonus coming soon; +10% Defence XP |
| Prime Guard | 65% | Coming Soon |
| Expert Guard | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 49 |
| Easy | 2 | 56 |
| Adept | 3 | 41 |
| Intermediate | 5 | 20 |
| Hard | 8 | 36 |
| Expert | 12 | 2 |
| **Tổng** |  | 204 |


### Danh sách task

#### Novice (49 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 10 |
| 2 | Combat Kill Enemy ×50 [Quái combat lv 1–9; Dùng stance Block] |
| 3 | Combat Kill Enemy ×30 [Quái combat lv 10–19; Dùng stance Block] |
| 4 | Combat Kill Enemy ×30 [Quái combat lv 20–29; Dùng stance Block] |
| 5 | Combat Kill Enemy ×30 [Quái combat lv 30–39; Dùng stance Block] |
| 6 | Combat Kill Enemy ×20 [Quái combat lv 40–49; Dùng stance Block] |
| 7 | Combat Kill Enemy ×20 [Quái combat lv 50–59; Dùng stance Block] |
| 8 | Combat Kill Enemy ×20 [Quái combat lv 60–69; Dùng stance Block] |
| 9 | Combat Kill Enemy ×20 [Quái combat lv 70–79; Dùng stance Block] |
| 10 | Combat Kill Enemy ×20 [Quái combat lv 80–89; Dùng stance Block] |
| 11 | Combat Kill Enemy ×10 [Quái combat lv 90–94; Dùng stance Block] |
| 12 | Combat Kill Enemy ×10 [Quái combat lv 95–99; Dùng stance Block] |
| 13 | Combat Kill Enemy ×40 [Quái combat lv 1–9; Dùng stance Long-Range] |
| 14 | Combat Kill Enemy ×40 [Quái combat lv 10–19; Dùng stance Long-Range] |
| 15 | Combat Kill Enemy ×30 [Quái combat lv 20–29; Dùng stance Long-Range] |
| 16 | Combat Kill Enemy ×30 [Quái combat lv 30–39; Dùng stance Long-Range] |
| 17 | Combat Kill Enemy ×20 [Quái combat lv 40–49; Dùng stance Long-Range] |
| 18 | Combat Kill Enemy ×20 [Quái combat lv 50–59; Dùng stance Long-Range] |
| 19 | Combat Kill Enemy ×20 [Quái combat lv 60–69; Dùng stance Long-Range] |
| 20 | Combat Kill Enemy ×20 [Quái combat lv 70–79; Dùng stance Long-Range] |
| 21 | Combat Kill Enemy ×20 [Quái combat lv 80–89; Dùng stance Long-Range] |
| 22 | Combat Kill Enemy ×10 [Quái combat lv 90–94; Dùng stance Long-Range] |
| 23 | Combat Kill Enemy ×10 [Quái combat lv 95–99; Dùng stance Long-Range] |
| 24 | Combat Kill Enemy ×40 [Quái combat lv 1–9; Dùng stance Focused] |
| 25 | Combat Kill Enemy ×30 [Quái combat lv 10–19; Dùng stance Focused] |
| 26 | Combat Kill Enemy ×30 [Quái combat lv 20–29; Dùng stance Focused] |
| 27 | Combat Kill Enemy ×20 [Quái combat lv 30–39; Dùng stance Focused] |
| 28 | Combat Kill Enemy ×20 [Quái combat lv 40–49; Dùng stance Focused] |
| 29 | Combat Kill Enemy ×20 [Quái combat lv 50–59; Dùng stance Focused] |
| 30 | Combat Kill Enemy ×20 [Quái combat lv 60–69; Dùng stance Focused] |
| 31 | Combat Kill Enemy ×20 [Quái combat lv 70–79; Dùng stance Focused] |
| 32 | Combat Kill Enemy ×20 [Quái combat lv 80–89; Dùng stance Focused] |
| 33 | Combat Kill Enemy ×10 [Quái combat lv 90–94; Dùng stance Focused] |
| 34 | Combat Kill Enemy ×10 [Quái combat lv 95–99; Dùng stance Focused] |
| 35 | Combat Evade Attacks ×100 [Quái combat lv 1–24; Dùng style Melee] |
| 36 | Combat Evade Attacks ×100 [Quái combat lv 25–49; Dùng style Melee] |
| 37 | Combat Evade Attacks ×100 [Quái combat lv 50–74; Dùng style Melee] |
| 38 | Combat Evade Attacks ×100 [Quái combat lv 75–90; Dùng style Melee] |
| 39 | Combat Evade Attacks ×100 [Quái combat lv 91–99; Dùng style Melee] |
| 40 | Combat Evade Attacks ×100 [Quái combat lv 1–24; Dùng style Ranged] |
| 41 | Combat Evade Attacks ×100 [Quái combat lv 25–49; Dùng style Ranged] |
| 42 | Combat Evade Attacks ×100 [Quái combat lv 50–74; Dùng style Ranged] |
| 43 | Combat Evade Attacks ×100 [Quái combat lv 75–90; Dùng style Ranged] |
| 44 | Combat Evade Attacks ×100 [Quái combat lv 91–99; Dùng style Ranged] |
| 45 | Combat Evade Attacks ×100 [Quái combat lv 1–24; Dùng style Magic] |
| 46 | Combat Evade Attacks ×100 [Quái combat lv 25–49; Dùng style Magic] |
| 47 | Combat Evade Attacks ×100 [Quái combat lv 50–74; Dùng style Magic] |
| 48 | Combat Evade Attacks ×100 [Quái combat lv 75–90; Dùng style Magic] |
| 49 | Combat Evade Attacks ×100 [Quái combat lv 91–99; Dùng style Magic] |


#### Easy (56 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 30 |
| 2 | Combat Kill Enemy ×800 [Quái combat lv 1–9; Dùng stance Block] |
| 3 | Combat Kill Enemy ×600 [Quái combat lv 10–19; Dùng stance Block] |
| 4 | Combat Kill Enemy ×500 [Quái combat lv 20–29; Dùng stance Block] |
| 5 | Combat Kill Enemy ×500 [Quái combat lv 30–39; Dùng stance Block] |
| 6 | Combat Kill Enemy ×400 [Quái combat lv 40–49; Dùng stance Block] |
| 7 | Combat Kill Enemy ×400 [Quái combat lv 50–59; Dùng stance Block] |
| 8 | Combat Kill Enemy ×300 [Quái combat lv 60–69; Dùng stance Block] |
| 9 | Combat Kill Enemy ×300 [Quái combat lv 70–79; Dùng stance Block] |
| 10 | Combat Kill Enemy ×300 [Quái combat lv 80–89; Dùng stance Block] |
| 11 | Combat Kill Enemy ×200 [Quái combat lv 90–94; Dùng stance Block] |
| 12 | Combat Kill Enemy ×200 [Quái combat lv 95–99; Dùng stance Block] |
| 13 | Combat Kill Enemy ×700 [Quái combat lv 1–9; Dùng stance Long-Range] |
| 14 | Combat Kill Enemy ×600 [Quái combat lv 10–19; Dùng stance Long-Range] |
| 15 | Combat Kill Enemy ×500 [Quái combat lv 20–29; Dùng stance Long-Range] |
| 16 | Combat Kill Enemy ×500 [Quái combat lv 30–39; Dùng stance Long-Range] |
| 17 | Combat Kill Enemy ×400 [Quái combat lv 40–49; Dùng stance Long-Range] |
| 18 | Combat Kill Enemy ×400 [Quái combat lv 50–59; Dùng stance Long-Range] |
| 19 | Combat Kill Enemy ×300 [Quái combat lv 60–69; Dùng stance Long-Range] |
| 20 | Combat Kill Enemy ×300 [Quái combat lv 70–79; Dùng stance Long-Range] |
| 21 | Combat Kill Enemy ×300 [Quái combat lv 80–89; Dùng stance Long-Range] |
| 22 | Combat Kill Enemy ×200 [Quái combat lv 90–94; Dùng stance Long-Range] |
| 23 | Combat Kill Enemy ×200 [Quái combat lv 95–99; Dùng stance Long-Range] |
| 24 | Combat Kill Enemy ×700 [Quái combat lv 1–9; Dùng stance Focused] |
| 25 | Combat Kill Enemy ×600 [Quái combat lv 10–19; Dùng stance Focused] |
| 26 | Combat Kill Enemy ×500 [Quái combat lv 20–29; Dùng stance Focused] |
| 27 | Combat Kill Enemy ×400 [Quái combat lv 30–39; Dùng stance Focused] |
| 28 | Combat Kill Enemy ×400 [Quái combat lv 40–49; Dùng stance Focused] |
| 29 | Combat Kill Enemy ×400 [Quái combat lv 50–59; Dùng stance Focused] |
| 30 | Combat Kill Enemy ×300 [Quái combat lv 60–69; Dùng stance Focused] |
| 31 | Combat Kill Enemy ×300 [Quái combat lv 70–79; Dùng stance Focused] |
| 32 | Combat Kill Enemy ×300 [Quái combat lv 80–89; Dùng stance Focused] |
| 33 | Combat Kill Enemy ×200 [Quái combat lv 90–94; Dùng stance Focused] |
| 34 | Combat Kill Enemy ×200 [Quái combat lv 95–99; Dùng stance Focused] |
| 35 | Combat Evade Attacks ×2,000 [Quái combat lv 1–24; Dùng style Melee] |
| 36 | Combat Evade Attacks ×2,000 [Quái combat lv 25–49; Dùng style Melee] |
| 37 | Combat Evade Attacks ×2,000 [Quái combat lv 50–74; Dùng style Melee] |
| 38 | Combat Evade Attacks ×2,000 [Quái combat lv 75–90; Dùng style Melee] |
| 39 | Combat Evade Attacks ×2,000 [Quái combat lv 91–99; Dùng style Melee] |
| 40 | Combat Evade Attacks ×2,000 [Quái combat lv 1–24; Dùng style Ranged] |
| 41 | Combat Evade Attacks ×2,000 [Quái combat lv 25–49; Dùng style Ranged] |
| 42 | Combat Evade Attacks ×2,000 [Quái combat lv 50–74; Dùng style Ranged] |
| 43 | Combat Evade Attacks ×2,000 [Quái combat lv 75–90; Dùng style Ranged] |
| 44 | Combat Evade Attacks ×2,000 [Quái combat lv 91–99; Dùng style Ranged] |
| 45 | Combat Evade Attacks ×2,000 [Quái combat lv 1–24; Dùng style Magic] |
| 46 | Combat Evade Attacks ×2,000 [Quái combat lv 25–49; Dùng style Magic] |
| 47 | Combat Evade Attacks ×2,000 [Quái combat lv 50–74; Dùng style Magic] |
| 48 | Combat Evade Attacks ×2,000 [Quái combat lv 75–90; Dùng style Magic] |
| 49 | Combat Evade Attacks ×2,000 [Quái combat lv 91–99; Dùng style Magic] |
| 50 | Khi: Đang trang bị Pumpkin Head |
| 51 | Khi: Đang trang bị Ensnaring Boots |
| 52 | Khi: Đang trang bị Spider Silk Vambraces |
| 53 | Khi: Đang trang bị Spider Silk Boots |
| 54 | Khi: Đang trang bị Venom Queen Body |
| 55 | Khi: Đang trang bị Harpy Boots |
| 56 | Khi: Đang trang bị Toxic Weaver Hat |


#### Adept (41 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 60 |
| 2 | Combat Kill Enemy ×2,000 [Quái combat lv 20–29; Dùng stance Block] |
| 3 | Combat Kill Enemy ×2,000 [Quái combat lv 30–39; Dùng stance Block] |
| 4 | Combat Kill Enemy ×2,000 [Quái combat lv 40–49; Dùng stance Block] |
| 5 | Combat Kill Enemy ×2,000 [Quái combat lv 50–59; Dùng stance Block] |
| 6 | Combat Kill Enemy ×1,000 [Quái combat lv 60–69; Dùng stance Block] |
| 7 | Combat Kill Enemy ×1,000 [Quái combat lv 70–79; Dùng stance Block] |
| 8 | Combat Kill Enemy ×1,000 [Quái combat lv 80–89; Dùng stance Block] |
| 9 | Combat Kill Enemy ×1,000 [Quái combat lv 90–94; Dùng stance Block] |
| 10 | Combat Kill Enemy ×900 [Quái combat lv 95–99; Dùng stance Block] |
| 11 | Combat Kill Enemy ×2,000 [Quái combat lv 20–29; Dùng stance Long-Range] |
| 12 | Combat Kill Enemy ×2,000 [Quái combat lv 30–39; Dùng stance Long-Range] |
| 13 | Combat Kill Enemy ×2,000 [Quái combat lv 40–49; Dùng stance Long-Range] |
| 14 | Combat Kill Enemy ×2,000 [Quái combat lv 50–59; Dùng stance Long-Range] |
| 15 | Combat Kill Enemy ×1,000 [Quái combat lv 60–69; Dùng stance Long-Range] |
| 16 | Combat Kill Enemy ×1,000 [Quái combat lv 70–79; Dùng stance Long-Range] |
| 17 | Combat Kill Enemy ×1,000 [Quái combat lv 80–89; Dùng stance Long-Range] |
| 18 | Combat Kill Enemy ×1,000 [Quái combat lv 90–94; Dùng stance Long-Range] |
| 19 | Combat Kill Enemy ×900 [Quái combat lv 95–99; Dùng stance Long-Range] |
| 20 | Combat Kill Enemy ×2,000 [Quái combat lv 20–29; Dùng stance Focused] |
| 21 | Combat Kill Enemy ×2,000 [Quái combat lv 30–39; Dùng stance Focused] |
| 22 | Combat Kill Enemy ×2,000 [Quái combat lv 40–49; Dùng stance Focused] |
| 23 | Combat Kill Enemy ×2,000 [Quái combat lv 50–59; Dùng stance Focused] |
| 24 | Combat Kill Enemy ×1,000 [Quái combat lv 60–69; Dùng stance Focused] |
| 25 | Combat Kill Enemy ×1,000 [Quái combat lv 70–79; Dùng stance Focused] |
| 26 | Combat Kill Enemy ×1,000 [Quái combat lv 80–89; Dùng stance Focused] |
| 27 | Combat Kill Enemy ×1,000 [Quái combat lv 90–94; Dùng stance Focused] |
| 28 | Combat Kill Enemy ×1,000 [Quái combat lv 95–99; Dùng stance Focused] |
| 29 | Combat Evade Attacks ×9,000 [Quái combat lv 25–49; Dùng style Melee] |
| 30 | Combat Evade Attacks ×9,000 [Quái combat lv 50–74; Dùng style Melee] |
| 31 | Combat Evade Attacks ×9,000 [Quái combat lv 75–90; Dùng style Melee] |
| 32 | Combat Evade Attacks ×9,000 [Quái combat lv 91–99; Dùng style Melee] |
| 33 | Combat Evade Attacks ×9,000 [Quái combat lv 25–49; Dùng style Ranged] |
| 34 | Combat Evade Attacks ×9,000 [Quái combat lv 50–74; Dùng style Ranged] |
| 35 | Combat Evade Attacks ×9,000 [Quái combat lv 75–90; Dùng style Ranged] |
| 36 | Combat Evade Attacks ×9,000 [Quái combat lv 91–99; Dùng style Ranged] |
| 37 | Combat Evade Attacks ×9,000 [Quái combat lv 25–49; Dùng style Magic] |
| 38 | Combat Evade Attacks ×9,000 [Quái combat lv 50–74; Dùng style Magic] |
| 39 | Combat Evade Attacks ×9,000 [Quái combat lv 75–90; Dùng style Magic] |
| 40 | Combat Evade Attacks ×9,000 [Quái combat lv 91–99; Dùng style Magic] |
| 41 | Khi: Đang trang bị Mantis Defender |


#### Intermediate (20 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 80 |
| 2 | Combat Kill Enemy ×2,000 [Quái combat lv 90–94; Dùng stance Block] |
| 3 | Combat Kill Enemy ×2,000 [Quái combat lv 95–99; Dùng stance Block] |
| 4 | Combat Kill Enemy ×2,000 [Quái combat lv 90–94; Dùng stance Long-Range] |
| 5 | Combat Kill Enemy ×2,000 [Quái combat lv 95–99; Dùng stance Long-Range] |
| 6 | Combat Kill Enemy ×2,000 [Quái combat lv 90–94; Dùng stance Focused] |
| 7 | Combat Kill Enemy ×2,000 [Quái combat lv 95–99; Dùng stance Focused] |
| 8 | Combat Evade Attacks ×20,000 [Quái combat lv 75–90; Dùng style Melee] |
| 9 | Combat Evade Attacks ×20,000 [Quái combat lv 91–99; Dùng style Melee] |
| 10 | Combat Evade Attacks ×20,000 [Quái combat lv 75–90; Dùng style Ranged] |
| 11 | Combat Evade Attacks ×20,000 [Quái combat lv 91–99; Dùng style Ranged] |
| 12 | Combat Evade Attacks ×20,000 [Quái combat lv 75–90; Dùng style Magic] |
| 13 | Combat Evade Attacks ×20,000 [Quái combat lv 91–99; Dùng style Magic] |
| 14 | Khi: Đang trang bị Spirit Stag Helmet |
| 15 | Khi: Đang trang bị Torfish Platebody |
| 16 | Khi: Đang trang bị Phantasm Shield |
| 17 | Khi: Đang trang bị Sand Glider Boots |
| 18 | Khi: Đang trang bị Blackstone Platebody |
| 19 | Khi: Đang trang bị Blackstone Gauntlet |
| 20 | Khi: Đang trang bị Starblighted Gauntlets |


#### Hard (36 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 92 |
| 2 | Combat Kill Enemy ×4,000 [Quái combat lv 95–99; Dùng stance Block] |
| 3 | Combat Kill Enemy ×4,000 [Quái combat lv 95–99; Dùng stance Long-Range] |
| 4 | Combat Kill Enemy ×5,000 [Quái combat lv 95–99; Dùng stance Focused] |
| 5 | Combat Evade Attacks ×40,000 [Quái combat lv 91–99; Dùng style Melee] |
| 6 | Combat Evade Attacks ×40,000 [Quái combat lv 91–99; Dùng style Ranged] |
| 7 | Combat Evade Attacks ×40,000 [Quái combat lv 91–99; Dùng style Magic] |
| 8 | Khi: Đang trang bị Gem Dragonscale Shield |
| 9 | Khi: Đang trang bị Drowned Defender |
| 10 | Khi: Đang trang bị Blood Helmet |
| 11 | Khi: Đang trang bị Blood Platebody |
| 12 | Khi: Đang trang bị Blood Platelegs |
| 13 | Khi: Đang trang bị Blood Boots |
| 14 | Khi: Đang trang bị Blood Hat |
| 15 | Khi: Đang trang bị Blood Robe |
| 16 | Khi: Đang trang bị Blood Bottoms |
| 17 | Khi: Đang trang bị Blood Heart Gloves |
| 18 | Khi: Đang trang bị Blood Cowl |
| 19 | Khi: Đang trang bị Blood Body |
| 20 | Khi: Đang trang bị Blood Chaps |
| 21 | Khi: Đang trang bị Drowned Boots |
| 22 | Khi: Đang trang bị Kelsarin Gloves |
| 23 | Khi: Đang trang bị Drowned Helmet |
| 24 | Khi: Đang trang bị Hivemind Hat |
| 25 | Khi: Đang trang bị Drowned Platebody |
| 26 | Khi: Đang trang bị Drowned Platelegs |
| 27 | Khi: Đang trang bị Krakeling Shield |
| 28 | Khi: Đang trang bị Drowned Hat |
| 29 | Khi: Đang trang bị Drowned Robe |
| 30 | Khi: Đang trang bị Drowned Bottoms |
| 31 | Khi: Đang trang bị Drowned Vambraces |
| 32 | Khi: Đang trang bị Drowned Cowl |
| 33 | Khi: Đang trang bị Drowned Body |
| 34 | Khi: Đang trang bị Drowned Chaps |
| 35 | Khi: Đang trang bị Dracolith Boots |
| 36 | Khi: Đang trang bị Dracolith Gauntlets |


#### Expert (2 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Defence 99 |
| 2 | Đạt: Có pet Aaron |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Aaron |  | Ngẫu nhiên khi nhận XP Defence (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +10 Normal Damage Protection Rating |


## Astrology liên quan

4 node Astrology có bonus cho Defence (xem [astrology](astrology.md)).

| Constellation | Node | Loại | Bonus | Yêu cầu mở |
|---|---|---|---|---|
| Tellus | D1 | Minor | +2% Defence XP |  |
| Tellus | D2 | Minor | +2% Defence XP | Defence 20 |
| Tellus | D3 | Minor | +2% Defence XP | Defence 50 |
| Tellus | D4 | Minor | +2% Defence XP | Defence 80 |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Defence (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Trang bị**: Stone Boots, Stone Gloves, Stone Helmet, Stone Platebody, Stone Platelegs |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Tellus |
| 10 | **Trang bị**: Adept Wizard Boots, Adept Wizard Bottoms, Adept Wizard Hat, Adept Wizard Robe, Copper Boots, Copper Defender, Copper Gloves, Copper Helmet, Copper Platebody, Copper Platelegs, Copper Shield, Hard Leather Body, Hard Leather Boots, Hard Leather Chaps, Hard Leather Cowl, Hard Leather Shield, Hard Leather Vambraces |
| 20 | **Astrology node**: Tellus A2, Tellus B2, Tellus D2<br>**Trang bị**: Air Wizard Boots, Air Wizard Boots (u), Air Wizard Bottoms, Air Wizard Bottoms (u), Air Wizard Hat, Air Wizard Hat (u), Air Wizard Robe, Air Wizard Robes (u), Earth Wizard Boots, Earth Wizard Boots (u), Earth Wizard Bottoms, Earth Wizard Bottoms (u), Earth Wizard Hat, Earth Wizard Hat (u), Earth Wizard Robe, Earth Wizard Robes (u), Fire Wizard Boots, Fire Wizard Boots (u), Fire Wizard Bottoms, Fire Wizard Bottoms (u), Fire Wizard Hat, Fire Wizard Hat (u), Fire Wizard Robe, Fire Wizard Robes (u), Iron Boots, Iron Defender, Iron Gloves, Iron Helmet, Iron Platebody, Iron Platelegs, Iron Shield, Silver Ruby Amulet, Silver Ruby Ring, Studded Leather Body, Studded Leather Boots, Studded Leather Chaps, Studded Leather Cowl, Studded Leather Shield, Studded Leather Vambraces, Water Wizard Boots, Water Wizard Boots (u), Water Wizard Bottoms, Water Wizard Bottoms (u), Water Wizard Hat, Water Wizard Hat (u), Water Wizard Robe, Water Wizard Robes (u) |
| 22 | **Trang bị**: Pumpkin Head |
| 30 | **Trang bị**: Chainmail Body, Chainmail Body (u), Chainmail Boots, Chainmail Boots (u), Chainmail Chaps, Chainmail Chaps (u), Chainmail Cowl, Chainmail Cowl (u), Chainmail Shield, Chainmail Vambraces, Ensnaring Boots, Steel Boots, Steel Defender, Steel Gloves, Steel Helmet, Steel Platebody, Steel Platelegs, Steel Shield |
| 32 | **Trang bị**: Siltspinner Coif |
| 35 | **Trang bị**: Spider Silk Boots, Spider Silk Vambraces, Venom Queen Body |
| 40 | **Trang bị**: Dust Wizard Boots, Dust Wizard Boots (u), Dust Wizard Bottoms, Dust Wizard Bottoms (u), Dust Wizard Hat, Dust Wizard Hat (u), Dust Wizard Robe, Dust Wizard Robes (u), Elk Leather Body, Elk Leather Body (u), Elk Leather Boots, Elk Leather Boots (u), Elk Leather Chaps, Elk Leather Chaps (u), Elk Leather Cowl, Elk Leather Cowl (u), Elk Leather Shield, Elk Leather Vambraces, Mithril Boots, Mithril Boots (c), Mithril Boots (u), Mithril Defender, Mithril Gloves, Mithril Helmet, Mithril Helmet (c), Mithril Helmet (u), Mithril Platebody, Mithril Platebody (c), Mithril Platebody (u), Mithril Platelegs, Mithril Platelegs (c), Mithril Platelegs (u), Mithril Shield |
| 42 | **Trang bị**: Harpy Boots |
| 45 | **Trang bị**: Elk Antler Helmet, Mantis Defender, Steam Wizard Boots, Steam Wizard Boots (u), Steam Wizard Bottoms, Steam Wizard Bottoms (u), Steam Wizard Hat, Steam Wizard Hat (u), Steam Wizard Robe, Steam Wizard Robes (u), Toxic Weaver Hat |
| 47 | **Trang bị**: Silt Shell Shield |
| 48 | **Trang bị**: Silt Mass Robe |
| 50 | **Astrology node**: Tellus A3, Tellus B3, Tellus D3<br>**Trang bị**: Adamant Boots, Adamant Boots (c), Adamant Boots (u), Adamant Defender, Adamant Gloves, Adamant Helmet, Adamant Helmet (c), Adamant Helmet (u), Adamant Platebody, Adamant Platebody (c), Adamant Platebody (u), Adamant Platelegs, Adamant Platelegs (c), Adamant Platelegs (u), Adamant Shield, Hard Elk Leather Body, Hard Elk Leather Body (u), Hard Elk Leather Boots, Hard Elk Leather Boots (u), Hard Elk Leather Chaps, Hard Elk Leather Chaps (u), Hard Elk Leather Cowl, Hard Elk Leather Cowl (u), Hard Elk Leather Shield, Hard Elk Leather Vambraces, Ironsteel Boots, Ironsteel Gloves, Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Spike Shield, Mud Wizard Boots, Mud Wizard Boots (u), Mud Wizard Bottoms, Mud Wizard Bottoms (u), Mud Wizard Hat, Mud Wizard Hat (u), Mud Wizard Robe, Mud Wizard Robes (u), Rock Barrage Gloves, Silver Diamond Ring, Spirit Stag Helmet |
| 55 | **Trang bị**: Beastslayer Body I, Beastslayer Bottoms I, Beastslayer Helmet I, Green Dragonhide Body, Green Dragonhide Chaps, Green Dragonhide Cowl, Green Dragonscale Shield, Smoke Wizard Boots, Smoke Wizard Boots (u), Smoke Wizard Bottoms, Smoke Wizard Bottoms (u), Smoke Wizard Hat, Smoke Wizard Hat (u), Smoke Wizard Robe, Smoke Wizard Robes (u) |
| 58 | **Trang bị**: Torfish Platebody |
| 60 | **Trang bị**: Mist Wizard Boots, Mist Wizard Boots (u), Mist Wizard Bottoms, Mist Wizard Bottoms (u), Mist Wizard Hat, Mist Wizard Hat (u), Mist Wizard Robe, Mist Wizard Robes (u), Rune Boots, Rune Boots (c), Rune Boots (u), Rune Defender, Rune Gloves, Rune Helmet, Rune Helmet (c), Rune Helmet (u), Rune Platebody, Rune Platebody (c), Rune Platebody (u), Rune Platelegs, Rune Platelegs (c), Rune Platelegs (u), Rune Shield, Studded Elk Leather Body, Studded Elk Leather Body (u), Studded Elk Leather Boots, Studded Elk Leather Boots (u), Studded Elk Leather Chaps, Studded Elk Leather Chaps (u), Studded Elk Leather Cowl, Studded Elk Leather Cowl (u), Studded Elk Leather Shield, Studded Elk Leather Vambraces |
| 63 | **Trang bị**: Phantasm Shield |
| 65 | **Distraction**: Blockade<br>**Trang bị**: Beastslayer Body II, Beastslayer Bottoms II, Beastslayer Helmet II, Blue Dragonhide Body, Blue Dragonhide Chaps, Blue Dragonhide Cowl, Blue Dragonscale Shield, Lava Wizard Boots, Lava Wizard Boots (u), Lava Wizard Bottoms, Lava Wizard Bottoms (u), Lava Wizard Hat, Lava Wizard Hat (u), Lava Wizard Robe, Lava Wizard Robes (u), Silver Diamond Amulet, Striped Fur Boots |
| 70 | **Nâng cấp item**: Blackstone Platebody<br>**Trang bị**: Caribou Leather Body, Caribou Leather Body (u), Caribou Leather Boots, Caribou Leather Boots (u), Caribou Leather Chaps, Caribou Leather Chaps (u), Caribou Leather Cowl, Caribou Leather Cowl (u), Caribou Leather Shield, Caribou Leather Vambraces, Dawnsteel Boots, Dawnsteel Boots (c), Dawnsteel Boots (u), Dawnsteel Defender, Dawnsteel Gloves, Dawnsteel Helmet, Dawnsteel Helmet (c), Dawnsteel Helmet (u), Dawnsteel Platebody, Dawnsteel Platebody (c), Dawnsteel Platebody (u), Dawnsteel Platelegs, Dawnsteel Platelegs (c), Dawnsteel Platelegs (u), Dawnsteel Shield, Elemental Wizard Boots, Elemental Wizard Boots (u), Elemental Wizard Bottoms, Elemental Wizard Bottoms (u), Elemental Wizard Hat, Elemental Wizard Hat (u), Elemental Wizard Robe, Elemental Wizard Robes (u), Sea Drake Helmet |
| 73 | **Trang bị**: Sand Glider Boots |
| 74 | **Trang bị**: Blackstone Gauntlet, Blackstone Platebody |
| 75 | **Trang bị**: Beastslayer Body III, Beastslayer Bottoms III, Beastslayer Helmet III, Caribou Antler Helmet, Griffin Vambraces, Meteorite Boots, Meteorite Gloves, Meteorite Helmet, Meteorite Platebody, Meteorite Platelegs, Nightscale Bottoms, Nightscale Hat, Nightscale Robe, Red Dragonhide Body, Red Dragonhide Chaps, Red Dragonhide Cowl, Red Dragonscale Shield, Spectre Mitts, Wind Drifter Amulet |
| 80 | **Astrology node**: Tellus A4, Tellus B4, Tellus D4<br>**Trang bị**: Black Dragon Boots, Blood Body, Blood Bottoms, Blood Chaps, Blood Cowl, Blood Hat, Blood Heart Gloves, Blood Robe, Dragon Boots, Dragon Boots (c), Dragon Boots (u), Dragon Defender, Dragon Gloves, Dragon Helmet, Dragon Helmet (c), Dragon Helmet (u), Dragon Platebody, Dragon Platebody (c), Dragon Platebody (u), Dragon Platelegs, Dragon Platelegs (c), Dragon Platelegs (u), Dragon Shield, Starblighted Gauntlets |
| 82 | **Trang bị**: Shocking Nova Defender |
| 85 | **Trang bị**: Beastslayer Body IV, Beastslayer Bottoms IV, Beastslayer Helmet IV, Black Dragonhide Body, Black Dragonhide Chaps, Black Dragonhide Cowl, Black Dragonscale Shield, Scabjaw Beast Gauntlets |
| 86 | **Trang bị**: Cloak of Shadows |
| 88 | **Trang bị**: Gem Dragonscale Shield |
| 90 | **Trang bị**: Blood Boots, Blood Helmet, Blood Platebody, Blood Platelegs, Dragonrune Boots, Dragonrune Gloves, Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Drowned Body, Drowned Bottoms, Drowned Chaps, Drowned Cowl, Drowned Defender, Drowned Hat, Drowned Robe, Drowned Vambraces, Refined Meteorite Boots, Refined Meteorite Gloves, Refined Meteorite Helmet, Refined Meteorite Platebody, Refined Meteorite Platelegs |
| 92 | **Trang bị**: Beastslayer Body V, Beastslayer Bottoms V, Beastslayer Helmet V, Drowned Boots, Kelsarin Gloves, Storm Dragonhide Body, Storm Dragonhide Chaps, Storm Dragonhide Cowl |
| 95 | **Trang bị**: Dracolith Boots, Dracolith Gauntlets, Drowned Helmet, Drowned Platebody, Drowned Platelegs, Hivemind Hat, Krakeling Shield |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Choose a Defence XP stance and safe target

Check the stance XP mapping before beginning a long block. Equipment protection, stance-specific defense and elemental interactions change survivability. Train against enemies that let you keep dealing damage while food demand stays sustainable. A defensive gear upgrade can improve uptime even when its nominal attack bonuses are smaller.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Defence Rank 2: +10% XP gained. Defence Rank 5: +10% XP gained. D1: +2% XP gained. D2: +2% XP gained. D3: +2% XP gained. D4: +2% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
