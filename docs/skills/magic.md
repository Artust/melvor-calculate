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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Bảng không xếp hạng: bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, stance).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`.

### Mốc 1

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Water Wand + Air Strike | 0.586 | 0.573 – 0.64 | 0.476 – 0.81 | 263.5 | 56% / 57% | 2,832 | 243.9 | 189.4 – 321.9 | 1,950 Air Rune, 975 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Water Wand + Air Strike | 0.35 | 0.345 – 0.376 | 0.293 – 0.471 | 157.5 | 35% / 66% | 4,237 | 365 | 286.6 – 474.4 | 2,238 Air Rune, 1,119 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Water Wand + Air Strike | 0.401 | 0.397 – 0.433 | 0.334 – 0.579 | 180.4 | 35% / 58% | 3,972 | 342.2 | 269.6 – 446.2 | 2,176 Air Rune, 1,088 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Water Wand + Air Strike | 0.483 | 0.478 – 0.51 | 0.401 – 0.593 | 108.6 | 34% / 69% | 7,926 | 682.9 | 539.1 – 881.2 | 2,371 Air Rune, 1,186 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Water Wand + Air Strike | 0.259 | 0.257 – 0.275 | 0.216 – 0.313 | 58.3 | 21% / 76% | 6,968 | 600.3 | 482.6 – 780.2 | 2,508 Air Rune, 1,254 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Water Wand + Air Strike | 0.501 | 0.495 – 0.53 | 0.414 – 0.608 | 90.1 | 34% / 73% | 7,856 | 676.8 | 536.3 – 875.4 | 2,422 Air Rune, 1,211 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Water Wand + Air Strike | 0.233 | 0.233 – 0.247 | 0.193 – 0.279 | 35 | 16% / 77% | 12,842 | 1,106.3 | 888.6 – 1,452.3 | 2,572 Air Rune, 1,286 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Water Wand + Air Strike | 0.28 | 0.279 – 0.298 | 0.235 – 0.338 | 50.5 | 21% / 81% | 18,943 | 1,631.9 | 1,311.2 – 2,127.4 | 2,530 Air Rune, 1,265 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Water Wand + Air Strike | 0.288 | 0.285 – 0.303 | 0.238 – 0.338 | 37 | 23% / 79% | 11,902 | 1,025.3 | 823.1 – 1,344.8 | 2,566 Air Rune, 1,283 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Water Wand + Air Strike | 0.053 | 0.052 – 0.056 | 0.043 – 0.062 | 8 | 6% / 87% | 24,730 | 2,130.5 | 1,720 – 2,775.8 | 2,645 Air Rune, 1,322 Mind Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Water Wand + Air Strike | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 4.9 | 16% / 84% | 19,033 | 1,639.6 | 1,322.8 – 2,138.6 | 2,653 Air Rune, 1,327 Mind Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Water Wand + Air Strike | 0.158 | 0.157 – 0.166 | 0.13 – 0.185 | 17.8 | 13% / 83% | 20,819 | 1,793.5 | 1,451.2 – 2,343 | 2,618 Air Rune, 1,309 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Water Wand + Air Strike | 0.078 | 0.077 – 0.082 | 0.064 – 0.092 | 10.1 | 7% / 85% | 26,910 | 2,318.2 | 1,872.5 – 3,027.3 | 2,639 Air Rune, 1,320 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Water Wand + Air Strike | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 2.9 | 5% / 87% | 39,651 | 3,415.8 | 2,754.4 – 4,448.1 | 2,659 Air Rune, 1,329 Mind Rune | 236.38 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Water Wand + Air Strike | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 2.4 | 3% / 9% | 64,804 | 5,582.7 | 4,501.2 – 7,208.9 | 2,660 Air Rune, 1,330 Mind Rune | 409.73 | Slime Forest |
| Bee | 23 | Empowered | Water Wand + Air Strike | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 1.1 | 2% / 9% | 99,751 | 8,593.3 | 6,926.5 – 11,110.2 | 2,664 Air Rune, 1,332 Mind Rune | 630.27 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Water Wand + Air Strike | 0.123 | 0.122 – 0.129 | 0.1 – 0.143 | 7.4 | 11% / 87% | 35,977 | 3,099.4 | 2,501.8 – 4,039 | 2,646 Air Rune, 1,323 Mind Rune | 177.69 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Water Wand + Air Strike | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 5.3 | 7% / 88% | 63,215 | 5,445.9 | 4,393.8 – 7,102.2 | 2,652 Air Rune, 1,326 Mind Rune | 394.96 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Water Wand + Air Strike | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.4 | 3% / 9% | 57,194 | 4,927.1 | 3,970.8 – 6,374.5 | 2,666 Air Rune, 1,333 Mind Rune | 358.45 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Water Wand + Air Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.5 | 2% / 91% | 110,846 | 9,549.1 | 7,695.8 – 12,288.1 | 2,665 Air Rune, 1,333 Mind Rune | 711.91 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Water Wand + Air Strike | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 1.3 | 3% / 9% | 62,382 | 5,374.1 | 4,331.9 – 6,947 | 2,663 Air Rune, 1,332 Mind Rune | 400.65 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Water Wand + Air Strike | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 1.6 | 3% / 9% | 77,163 | 6,647.5 | 5,358.7 – 8,590.3 | 2,662 Air Rune, 1,331 Mind Rune | 491.53 | Slime Forest |
| Bug Swarm | 32 | Empowered | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.8 | 2% / 92% | 74,902 | 6,452.6 | 5,200.6 – 8,303 | 2,665 Air Rune, 1,332 Mind Rune | 468.6 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Water Wand + Air Strike | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.4 | 2% / 92% | 128,468 | 11,067.2 | 8,919.1 – 14,241.8 | 2,666 Air Rune, 1,333 Mind Rune | 841.81 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 2% / 92% | 88,095 | 7,589.2 | 6,116 – 9,766.4 | 2,666 Air Rune, 1,333 Mind Rune | 575.41 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Water Wand + Air Strike | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 1.3 | 3% / 91% | 77,315 | 6,660.6 | 5,368.9 – 8,587 | 2,663 Air Rune, 1,332 Mind Rune | 506.55 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Water Wand + Air Strike | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 1 | 4% / 9% | 69,837 | 6,016.3 | 4,849.2 – 7,779 | 2,664 Air Rune, 1,332 Mind Rune | 452.32 | Murkwoods |
| Treant | 36 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.017 | 0 – 0.023 | — | 3% / 92% |  |  | 3,383.2 – 5,393.4 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Water Wand + Air Strike | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.7 | 3% / 91% | 134,208 | 11,561.8 | 9,318.3 – 14,933.3 | 2,665 Air Rune, 1,332 Mind Rune | 868.14 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Water Wand + Air Strike | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 1.4 | 6% / 91% | 88,535 | 7,627.1 | 6,148.1 – 9,852.3 | 2,663 Air Rune, 1,331 Mind Rune | 569.8 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Water Wand + Air Strike | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.8 | 5% / 91% | 99,876 | 8,604.1 | 6,934.6 – 11,127.7 | 2,665 Air Rune, 1,332 Mind Rune | 600.62 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 92% | 84,900 | 7,314 | 5,894 – 9,412.2 | 2,666 Air Rune, 1,333 Mind Rune | 555.87 | Misty Thicket |
| Siltspinner | 42 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 1% / 93% | 126,688 | 10,913.9 | 8,795.1 – 14,045.1 | 2,666 Air Rune, 1,333 Mind Rune | 725.11 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Water Wand + Air Strike | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.5 | 3% / 91% | 120,934 | 10,418.2 | 8,396.1 – 13,406.5 | 2,665 Air Rune, 1,333 Mind Rune | 746.43 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Water Wand + Air Strike | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.4 | 2% / 92% | 82,390 | 7,097.7 | 5,720 – 9,133.8 | 2,666 Air Rune, 1,333 Mind Rune | 537.31 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.2 | 1% / 93% | 89,002 | 7,667.4 | 6,178.9 – 9,867 | 2,666 Air Rune, 1,333 Mind Rune | 580.9 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Water Wand + Air Strike | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.5 | 3% / 91% | 80,571 | 6,941 | 5,593.9 – 8,943 | 2,665 Air Rune, 1,333 Mind Rune | 528.36 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 1% / 93% | 96,794 | 8,338.6 | 6,719.7 – 10,731 | 2,666 Air Rune, 1,333 Mind Rune | 623.78 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 1% / 92% | 158,687 | 13,670.6 | 11,016.6 – 17,592.6 | 2,666 Air Rune, 1,333 Mind Rune | 969.93 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 115,000 | 9,907.1 | 7,983.4 – 12,704.9 | 2,666 Air Rune, 1,333 Mind Rune | 688.7 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 93% | 128,478 | 11,068.1 | 8,919.1 – 14,229.1 | 2,666 Air Rune, 1,333 Mind Rune | 769.41 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Water Wand + Air Strike | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.7 | 3% / 91% | 113,552 | 9,782.3 | 7,884 – 12,587.8 | 2,665 Air Rune, 1,332 Mind Rune | 696.8 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 139,668 | 12,032.1 | 9,696.1 – 15,484.2 | 2,666 Air Rune, 1,333 Mind Rune | 776.66 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 1% / 93% | 148,718 | 12,811.7 | 10,324.3 – 16,487.3 | 2,666 Air Rune, 1,333 Mind Rune | 866.24 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 92% | 90,033 | 7,756.2 | 6,250.4 – 9,981.4 | 2,666 Air Rune, 1,333 Mind Rune | 579.44 | Toxic Bog |
| Oak Treant | 46 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.038 | 0 – 0.05 | — | 7% / 91% |  |  | 4,731.4 – 7,541.2 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 89,323 | 7,695 | 6,201 – 9,902.8 | 2,666 Air Rune, 1,333 Mind Rune | 582.99 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Water Wand + Air Strike | 0.025 | 0.025 – 0.026 | 0.021 – 0.03 | 0.6 | 5% / 91% | 115,078 | 9,913.7 | 7,989.8 – 12,757 | 2,665 Air Rune, 1,332 Mind Rune | 642.78 | Silted Oasis |
| Sailfish | 48 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 3% / 91% | 148,082 | 12,757 | 10,280.6 – 16,416.2 | 2,666 Air Rune, 1,333 Mind Rune | 858.79 | Crescent Lake |
| Plaguewing | 50 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 93% | 139,774 | 12,041.3 | 9,703.3 – 15,439.4 | 2,666 Air Rune, 1,333 Mind Rune | 822.99 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.3 | 3% / 92% | 105,709 | 9,106.6 | 7,338.7 – 11,719 | 2,666 Air Rune, 1,333 Mind Rune | 657.41 | Misty Thicket |
| Wolf | 50 | Empowered | Water Wand + Air Strike | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.4 | 3% / 92% | 109,861 | 9,464.3 | 7,627.2 – 12,179.2 | 2,666 Air Rune, 1,333 Mind Rune | 698.79 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Water Wand + Air Strike | 0.012 | 0.012 – 0.013 | 0.011 – 0.015 | 0.3 | 2% / 92% | 167,948 | 14,468.4 | 11,659.5 – 18,618.8 | 2,666 Air Rune, 1,333 Mind Rune | 897.05 | Crescent Lake |
| Wyvern | 51 | Empowered | Water Wand + Air Strike | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.3 | 3% / 92% | 120,289 | 10,362.6 | 8,351 – 13,335.5 | 2,666 Air Rune, 1,333 Mind Rune | 724.87 | Dragon's Pass |
| Harpy | 52 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 93% | 148,458 | 12,789.3 | 10,306.2 – 16,421.8 | 2,666 Air Rune, 1,333 Mind Rune | 883.48 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 93% | 193,392 | 16,660.4 | 13,425.6 – 21,390.8 | 2,666 Air Rune, 1,333 Mind Rune | 1,010.14 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.3 | 2% / 92% | 122,067 | 10,515.9 | 8,474.4 – 13,532.6 | 2,666 Air Rune, 1,333 Mind Rune | 753.43 | Murkwoods |
| Sea Pelican | 53 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 92% | 157,939 | 13,606.2 | 10,964.5 – 17,509.9 | 2,666 Air Rune, 1,333 Mind Rune | 784.07 | Sea Cliffside |
| Culfish | 54 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.2 | 1% / 93% | 160,516 | 13,828.1 | 11,143.3 – 17,795.4 | 2,666 Air Rune, 1,333 Mind Rune | 863.13 | Crescent Lake |
| Gas Ball | 54 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.2 | 1% / 93% | 188,721 | 16,257.9 | 13,101.6 – 20,922.2 | 2,666 Air Rune, 1,333 Mind Rune | 972.67 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.011 | 0 – 0.014 | — | 2% / 93% |  |  | 6,660.4 – 10,620.8 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Water Wand + Air Strike | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 2% / 92% | 155,834 | 13,424.8 | 10,818.6 – 17,276.1 | 2,666 Air Rune, 1,333 Mind Rune | 866.55 | Towering Divide |
| Green Dragon | 55 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 178,426 | 15,371.1 | 12,386.5 – 19,668.3 | 2,667 Air Rune, 1,333 Mind Rune | 887.72 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 110,188 | 9,492.4 | 7,649.4 – 12,216 | 2,666 Air Rune, 1,333 Mind Rune | 669.45 | Murkwoods |
| SeaGullwing | 56 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 93% | 187,941 | 16,190.8 | 13,047.1 – 20,751.2 | 2,666 Air Rune, 1,333 Mind Rune | 926.92 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Water Wand + Air Strike | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.4 | 4% / 92% | 153,392 | 13,214.5 | 10,649.1 – 17,005 | 2,666 Air Rune, 1,333 Mind Rune | 792.34 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 93% | 167,992 | 14,472.2 | 11,662.2 – 18,527.8 | 2,666 Air Rune, 1,333 Mind Rune | 828.53 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.021 | 0 – 0.027 | — | 5% / 92% |  |  | 12,380.1 – 19,739.7 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 170,256 | 14,667.2 | 11,819.4 – 18,875.6 | 2,666 Air Rune, 1,333 Mind Rune | 794.07 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Water Wand + Air Strike | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 3% / 92% | 127,427 | 10,977.6 | 8,846.6 – 14,126.9 | 2,666 Air Rune, 1,333 Mind Rune | 714.94 | Desert Plains |
| Stone Elemental | 60 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.009 | — | 2% / 93% |  |  | 9,045.9 – 14,425.6 | 0 Air Rune, 0 Mind Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.017 | 0 – 0.022 | — | 3% / 92% |  |  | 10,689.6 – 17,044.8 | 0 Air Rune, 0 Mind Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 93% |  |  | 12,497.3 – 19,930 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 3% / 92% | 191,078 | 16,461 | 13,265.3 – 21,183.5 | 2,666 Air Rune, 1,333 Mind Rune | 883.7 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 93% | 191,393 | 16,488.2 | 13,286.7 – 21,203.7 | 2,666 Air Rune, 1,333 Mind Rune | 887.02 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 93% | 167,649 | 14,442.6 | 11,638.3 – 18,468.1 | 2,666 Air Rune, 1,333 Mind Rune | 776.97 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 175,644 | 15,131.4 | 12,193.5 – 19,453.8 | 2,666 Air Rune, 1,333 Mind Rune | 803.84 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 93% | 156,287 | 13,463.8 | 10,849.6 – 17,292.4 | 2,666 Air Rune, 1,333 Mind Rune | 819.97 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 93% | 218,515 | 18,824.6 | 15,169.7 – 24,225.7 | 2,666 Air Rune, 1,333 Mind Rune | 1,002.14 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 196,564 | 16,933.6 | 13,645.7 – 21,752.7 | 2,666 Air Rune, 1,333 Mind Rune | 895.84 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Water Wand + Air Strike | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 92% | 196,942 | 16,966.1 | 13,672.2 – 21,833.8 | 2,666 Air Rune, 1,333 Mind Rune | 962.89 | Towering Divide |
| Blue Dragon | 65 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 214,642 | 18,491 | 14,900.6 – 23,587.9 | 2,667 Air Rune, 1,333 Mind Rune | 950.38 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 221,773 | 19,105.3 | 15,395.6 – 24,371.6 | 2,667 Air Rune, 1,333 Mind Rune | 960.31 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 13,925.9 – 22,208.8 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 208,884 | 17,995 | 14,500.9 – 22,946.4 | 2,667 Air Rune, 1,333 Mind Rune | 942.16 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 221,890 | 19,115.4 | 15,403.8 – 24,417.5 | 2,667 Air Rune, 1,333 Mind Rune | 911.05 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Water Wand + Air Strike | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 93% | 198,924 | 17,137 | 13,809.6 – 22,047.6 | 2,666 Air Rune, 1,333 Mind Rune | 836.07 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 93% | 168,898 | 14,550.2 | 11,725.1 – 18,651.3 | 2,666 Air Rune, 1,333 Mind Rune | 794.44 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Water Wand + Air Strike | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 93% | 239,797 | 20,658 | 16,647 – 26,556.1 | 2,666 Air Rune, 1,333 Mind Rune | 1,034.19 | Desert Plains |
| Sea Drake | 70 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 220,887 | 19,029 | 15,334.1 – 24,489 | 2,667 Air Rune, 1,333 Mind Rune | 952.64 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 93% |  |  | 12,813.8 – 20,433.8 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Water Wand + Air Strike | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 93% | 203,544 | 17,535 | 14,130.6 – 22,565.8 | 2,666 Air Rune, 1,333 Mind Rune | 904.94 | Glowing Depths |
| Glowsquid | 72 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 93% | 182,878 | 15,754.6 | 12,695.6 – 20,182.2 | 2,666 Air Rune, 1,333 Mind Rune | 854.74 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.1 | 2% / 93% | 215,297 | 18,547.4 | 14,946.4 – 23,868.8 | 2,666 Air Rune, 1,333 Mind Rune | 945.54 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 184,156 | 15,864.7 | 12,784.3 – 20,314.7 | 2,667 Air Rune, 1,333 Mind Rune | 857.08 | Glowing Depths |
| Sand Drake | 73 | Empowered | Water Wand + Air Strike | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 93% | 272,990 | 23,517.5 | 18,951.5 – 30,182.9 | 2,666 Air Rune, 1,333 Mind Rune | 1,075.03 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 187,223 | 16,128.9 | 12,997.1 – 20,645.7 | 2,667 Air Rune, 1,333 Mind Rune | 862.23 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.011 | 0 – 0.015 | — | 3% / 93% |  |  | 11,322.3 – 18,056.4 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 221,233 | 19,058.8 | 15,358.2 – 24,351.3 | 2,667 Air Rune, 1,333 Mind Rune | 910.11 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 189,780 | 16,349.2 | 13,174.6 – 20,844.6 | 2,667 Air Rune, 1,333 Mind Rune | 868.54 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 246,965 | 21,275.6 | 17,144.4 – 27,080.1 | 2,667 Air Rune, 1,333 Mind Rune | 992.88 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 254,233 | 21,901.7 | 17,649 – 27,873.1 | 2,667 Air Rune, 1,333 Mind Rune | 1,092.07 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 243,016 | 20,935.4 | 16,870.3 – 26,733.6 | 2,667 Air Rune, 1,333 Mind Rune | 934.29 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | % / 94% | 325,697 | 28,058.2 | 22,610 – 35,821.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,127.53 | Windy Plains |
| Baby Wurm | 79 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.015 | 0 – 0.019 | — | 3% / 93% |  |  | 19,207.8 – 30,631.8 | 0 Air Rune, 0 Mind Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 219,971 | 18,950 | 15,270.5 – 24,219.1 | 2,667 Air Rune, 1,333 Mind Rune | 908.43 | Dreary Barrens |
| Nightwing | 79 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 14,760.4 – 23,539.8 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Water Wand + Air Strike | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 93% | 217,336 | 18,723 | 15,087.7 – 24,019.6 | 2,666 Air Rune, 1,333 Mind Rune | 902.79 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | % / 94% | 278,436 | 23,986.7 | 19,329.2 – 30,606.2 | 2,667 Air Rune, 1,333 Mind Rune | 993.73 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 260,092 | 22,406.4 | 18,055.7 – 28,495.6 | 2,667 Air Rune, 1,333 Mind Rune | 928.26 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Water Wand + Air Strike | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 303,050 | 26,107.2 | 21,038.1 – 33,127.3 | 2,666 Air Rune, 1,333 Mind Rune | 1,079.72 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 18,558.3 – 29,596.7 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | % / 94% | 272,176 | 23,447.4 | 18,894.6 – 29,910.2 | 2,667 Air Rune, 1,333 Mind Rune | 961.49 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 315,477 | 27,177.8 | 21,900.6 – 34,559.6 | 2,667 Air Rune, 1,333 Mind Rune | 1,159.68 | Windy Plains |
| Elder Vampire | 82 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 93% | 327,856 | 28,244.2 | 22,760.1 – 36,206.6 | 2,666 Air Rune, 1,333 Mind Rune | 1,125.61 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.014 | 0 – 0.018 | — | 3% / 93% |  |  | 16,025.8 – 25,556.6 | 0 Air Rune, 0 Mind Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 287,321 | 24,752.2 | 19,946.2 – 31,688.8 | 2,666 Air Rune, 1,333 Mind Rune | 944.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.007 | 0 – 0.01 | — | 1% / 94% |  |  | 19,416.2 – 30,965.1 | 0 Air Rune, 0 Mind Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 295,076 | 25,420.3 | 20,484.3 – 32,358.8 | 2,667 Air Rune, 1,333 Mind Rune | 980.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 274,306 | 23,630.9 | 19,042.5 – 30,174.4 | 2,667 Air Rune, 1,333 Mind Rune | 962.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 354,914 | 30,575.2 | 24,638.3 – 38,987 | 2,667 Air Rune, 1,333 Mind Rune | 1,149.73 | Windy Plains |
| Black Dragon | 85 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 294,694 | 25,387.3 | 20,457.8 – 32,265.2 | 2,667 Air Rune, 1,333 Mind Rune | 954.65 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 354,647 | 30,552.2 | 24,619.7 – 38,829.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,191.89 | Windy Plains |
| Blood Imp | 86 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 279,702 | 24,095.8 | 19,417.1 – 30,803.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,085.24 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 296,780 | 25,567.1 | 20,602.6 – 32,584.6 | 2,667 Air Rune, 1,333 Mind Rune | 953.91 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0 | 1% / 93% | 295,728 | 25,476.4 | 20,529.7 – 32,583.8 | 2,667 Air Rune, 1,333 Mind Rune | 950.53 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 93% | 315,069 | 27,142.6 | 21,872.3 – 34,704.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,050.33 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 301,815 | 26,000.8 | 20,952.1 – 33,032 | 2,667 Air Rune, 1,333 Mind Rune | 959.6 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 320,328 | 27,595.6 | 22,237.3 – 35,272.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,023.2 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 338,528 | 29,163.6 | 23,500.9 – 37,341.4 | 2,667 Air Rune, 1,333 Mind Rune | 1,064.81 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 322,986 | 27,824.6 | 22,421.8 – 35,341.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,030.1 | Bloodlands |
| Blood Summoner | 90 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 324,609 | 27,964.4 | 22,534.5 – 35,615.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,028.89 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 312,641 | 26,933.4 | 21,703.7 – 34,245.8 | 2,667 Air Rune, 1,333 Mind Rune | 965.64 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 291,565 | 25,117.8 | 20,240.5 – 31,869.3 | 2,667 Air Rune, 1,333 Mind Rune | 928.45 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Water Wand + Air Strike | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | % / 94% | 325,919 | 28,077.3 | 22,625.4 – 35,799.6 | 2,667 Air Rune, 1,333 Mind Rune | 999.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 350,961 | 30,234.6 | 24,363.9 – 38,695.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,072.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 284,526 | 24,511.3 | 19,751.9 – 31,167.8 | 2,667 Air Rune, 1,333 Mind Rune | 973.62 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 353,749 | 30,474.8 | 24,557.6 – 38,979.9 | 2,666 Air Rune, 1,333 Mind Rune | 1,074.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 417,112 | 35,933.4 | 28,956.1 – 45,626.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,189.61 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.011 | 0 – 0.014 | — | 2% / 94% |  |  | 17,926.1 – 28,588.7 | 0 Air Rune, 0 Mind Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 1% / 94% |  |  | 19,722.8 – 31,453.6 | 0 Air Rune, 0 Mind Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 280,053 | 24,126 | 19,441.3 – 30,634 | 2,667 Air Rune, 1,333 Mind Rune | 920.23 | Storm Valley |
| Storm Elemental | 92 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 245,549 | 21,153.6 | 17,046.1 – 26,932.5 | 2,667 Air Rune, 1,333 Mind Rune | 938.88 | Storm Valley |
| Storm Fang | 92 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 342,526 | 29,508 | 23,778.4 – 37,674.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,140.03 | Storm Valley |
| Storm Lynx | 92 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 317,246 | 27,330.1 | 22,023.3 – 34,705.4 | 2,667 Air Rune, 1,333 Mind Rune | 1,057.59 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 372,635 | 32,101.8 | 25,868.5 – 40,762.8 | 2,667 Air Rune, 1,333 Mind Rune | 1,058.33 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 1% / 94% | 303,642 | 26,158.2 | 21,079.1 – 33,406.3 | 2,666 Air Rune, 1,333 Mind Rune | 861.18 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 305,686 | 26,334.2 | 21,220.9 – 33,635.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,044.3 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 94% |  |  | 18,936 – 30,199.3 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 18,881.1 – 30,111.6 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 371,751 | 32,025.6 | 25,807.1 – 40,762.7 | 2,667 Air Rune, 1,333 Mind Rune | 1,055.82 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 1% / 94% | 275,587 | 23,741.3 | 19,131.5 – 30,324.6 | 2,667 Air Rune, 1,333 Mind Rune | 912.82 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.01 | 0 – 0.013 | — | 2% / 93% |  |  | 18,886.9 – 30,120 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 94% |  |  | 19,079.8 – 30,428.7 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 15,263.5 – 24,342.3 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 353,102 | 30,419.1 | 24,512.5 – 38,838.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,076.03 | Drowned Abyss |
| Drowned One | 95 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 354,259 | 30,518.7 | 24,592.8 – 38,838.6 | 2,667 Air Rune, 1,333 Mind Rune | 1,079.56 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 284,090 | 24,473.8 | 19,721.6 – 31,071 | 2,667 Air Rune, 1,333 Mind Rune | 1,031.58 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 308,197 | 26,550.6 | 21,395.2 – 33,783.7 | 2,667 Air Rune, 1,333 Mind Rune | 936.41 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 186,193 | 16,040.1 | 12,925.5 – 20,381.5 | 2,667 Air Rune, 1,333 Mind Rune | 646.74 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Wand + Air Strike | 0.437 | 0.427 – 0.48 | 0.353 – 0.604 | 281 | 62% / 46% | 2,225 | 191.7 | 148.6 – 254.3 | 1,903 Air Rune, 951 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Wand + Air Strike | 0.263 | 0.26 – 0.283 | 0.22 – 0.354 | 169.3 | 38% / 58% | 3,641 | 313.6 | 244.6 – 408.4 | 2,206 Air Rune, 1,103 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Wand + Air Strike | 0.278 | 0.275 – 0.3 | 0.232 – 0.402 | 179 | 35% / 47% | 3,233 | 278.5 | 219.1 – 363.3 | 2,180 Air Rune, 1,090 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Wand + Air Strike | 0.411 | 0.406 – 0.436 | 0.341 – 0.505 | 132 | 43% / 62% | 6,869 | 591.7 | 468.1 – 766.1 | 2,308 Air Rune, 1,154 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Wand + Air Strike | 0.2 | 0.198 – 0.211 | 0.166 – 0.241 | 64.1 | 23% / 7% | 6,415 | 552.6 | 444.5 – 717.6 | 2,492 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Wand + Air Strike | 0.296 | 0.292 – 0.312 | 0.245 – 0.359 | 76 | 28% / 67% | 7,286 | 627.6 | 501.5 – 818.9 | 2,460 Air Rune, 1,230 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Wand + Air Strike | 0.158 | 0.157 – 0.167 | 0.131 – 0.189 | 33.8 | 15% / 72% | 11,971 | 1,031.2 | 828.6 – 1,354 | 2,575 Air Rune, 1,287 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Wand + Air Strike | 0.147 | 0.146 – 0.156 | 0.122 – 0.176 | 37.8 | 16% / 77% | 18,262 | 1,573.2 | 1,262.8 – 2,062.7 | 2,564 Air Rune, 1,282 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Wand + Air Strike | 0.155 | 0.154 – 0.163 | 0.128 – 0.181 | 28.4 | 18% / 74% | 11,290 | 972.6 | 782.6 – 1,272.5 | 2,589 Air Rune, 1,295 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Wand + Air Strike | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 8.9 | 7% / 85% | 24,061 | 2,072.8 | 1,673.8 – 2,706.7 | 2,642 Air Rune, 1,321 Mind Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Wand + Air Strike | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 3.4 | 11% / 81% | 18,373 | 1,582.8 | 1,276.5 – 2,069.2 | 2,657 Air Rune, 1,329 Mind Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Wand + Air Strike | 0.161 | 0.159 – 0.169 | 0.133 – 0.188 | 25.9 | 2% / 79% | 19,756 | 1,702 | 1,370.4 – 2,225.5 | 2,596 Air Rune, 1,298 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Wand + Air Strike | 0.052 | 0.051 – 0.054 | 0.043 – 0.061 | 9.5 | 7% / 82% | 26,029 | 2,242.4 | 1,811 – 2,930.3 | 2,641 Air Rune, 1,320 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Wand + Air Strike | 0.028 | 0.027 – 0.029 | 0.023 – 0.032 | 2.8 | 5% / 85% | 38,631 | 3,328 | 2,683.5 – 4,344 | 2,659 Air Rune, 1,330 Mind Rune | 230.3 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Wand + Air Strike | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 2.3 | 3% / 89% | 63,860 | 5,501.4 | 4,435.6 – 7,138 | 2,660 Air Rune, 1,330 Mind Rune | 403.76 | Slime Forest |
| Bee | 23 | Focused | Water Wand + Air Strike | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 1.2 | 2% / 89% | 98,302 | 8,468.6 | 6,826.1 – 10,977.1 | 2,663 Air Rune, 1,332 Mind Rune | 621.12 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Wand + Air Strike | 0.131 | 0.129 – 0.136 | 0.106 – 0.152 | 11.2 | 17% / 85% | 34,929 | 3,009.1 | 2,431.9 – 3,929.8 | 2,636 Air Rune, 1,318 Mind Rune | 172.51 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Wand + Air Strike | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 8.4 | 11% / 86% | 61,650 | 5,311 | 4,288.1 – 6,918.8 | 2,644 Air Rune, 1,322 Mind Rune | 385.18 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.4 | 3% / 88% | 56,290 | 4,849.3 | 3,908 – 6,303.8 | 2,666 Air Rune, 1,333 Mind Rune | 352.79 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.5 | 2% / 9% | 109,612 | 9,442.9 | 7,610.2 – 12,214.8 | 2,665 Air Rune, 1,333 Mind Rune | 703.98 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Wand + Air Strike | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 1.2 | 3% / 89% | 61,416 | 5,290.8 | 4,264.6 – 6,880.8 | 2,664 Air Rune, 1,332 Mind Rune | 394.44 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 1.5 | 3% / 89% | 75,969 | 6,544.6 | 5,275.6 – 8,512.8 | 2,663 Air Rune, 1,331 Mind Rune | 483.92 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.9 | 2% / 91% | 74,152 | 6,388.1 | 5,148.7 – 8,254.1 | 2,664 Air Rune, 1,332 Mind Rune | 463.91 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.4 | 2% / 91% | 127,345 | 10,970.5 | 8,841.1 – 14,117.4 | 2,666 Air Rune, 1,333 Mind Rune | 834.45 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Wand + Air Strike | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.4 | 2% / 92% | 87,403 | 7,529.6 | 6,068.1 – 9,689.5 | 2,666 Air Rune, 1,333 Mind Rune | 570.89 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 1.2 | 2% / 9% | 76,372 | 6,579.3 | 5,303.2 – 8,505.2 | 2,663 Air Rune, 1,332 Mind Rune | 500.37 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Wand + Air Strike | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 1.7 | 7% / 89% | 68,748 | 5,922.5 | 4,774.4 – 7,693.5 | 2,662 Air Rune, 1,331 Mind Rune | 445.27 | Murkwoods |
| Treant | 36 | Focused | Water Wand + Air Strike | 0 | 0 – 0.012 | 0 – 0.015 | — | 3% / 91% |  |  | 3,354.6 – 5,348 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Wand + Air Strike | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 1.2 | 6% / 9% | 132,411 | 11,407 | 9,194.6 – 14,746.3 | 2,663 Air Rune, 1,332 Mind Rune | 856.52 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Wand + Air Strike | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.9 | 4% / 9% | 87,438 | 7,532.6 | 6,071.3 – 9,740.4 | 2,664 Air Rune, 1,332 Mind Rune | 562.74 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Wand + Air Strike | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.5 | 3% / 89% | 98,568 | 8,491.5 | 6,843.4 – 10,985 | 2,665 Air Rune, 1,333 Mind Rune | 592.76 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 2% / 91% | 84,039 | 7,239.8 | 5,834.2 – 9,364.8 | 2,666 Air Rune, 1,333 Mind Rune | 550.23 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 2% / 92% | 125,821 | 10,839.3 | 8,734.9 – 13,949 | 2,666 Air Rune, 1,333 Mind Rune | 720.15 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Wand + Air Strike | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.8 | 5% / 9% | 119,498 | 10,294.5 | 8,297.2 – 13,313.1 | 2,664 Air Rune, 1,332 Mind Rune | 737.57 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.3 | 2% / 91% | 81,565 | 7,026.7 | 5,662.7 – 9,084.3 | 2,666 Air Rune, 1,333 Mind Rune | 531.93 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 2% / 92% | 88,384 | 7,614.1 | 6,136 – 9,798.5 | 2,666 Air Rune, 1,333 Mind Rune | 576.87 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Wand + Air Strike | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.9 | 6% / 9% | 79,566 | 6,854.4 | 5,524.6 – 8,863.8 | 2,664 Air Rune, 1,332 Mind Rune | 521.77 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 1% / 92% | 96,154 | 8,283.5 | 6,675.4 – 10,660 | 2,666 Air Rune, 1,333 Mind Rune | 619.66 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 1% / 91% | 157,351 | 13,555.5 | 10,923.8 – 17,444.5 | 2,666 Air Rune, 1,333 Mind Rune | 961.76 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 93% | 114,457 | 9,860.3 | 7,945.7 – 12,689.5 | 2,666 Air Rune, 1,333 Mind Rune | 685.45 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 92% | 127,775 | 11,007.5 | 8,870.3 – 14,165.9 | 2,666 Air Rune, 1,333 Mind Rune | 765.2 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Wand + Air Strike | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 1.1 | 5% / 9% | 112,206 | 9,666.4 | 7,791.4 – 12,497 | 2,664 Air Rune, 1,332 Mind Rune | 688.54 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 138,799 | 11,957.2 | 9,635.8 – 15,387.8 | 2,666 Air Rune, 1,333 Mind Rune | 771.82 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.2 | 1% / 92% | 147,786 | 12,731.5 | 10,259.7 – 16,384.1 | 2,666 Air Rune, 1,333 Mind Rune | 860.82 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 1% / 91% | 89,307 | 7,693.6 | 6,200 – 9,900.9 | 2,666 Air Rune, 1,333 Mind Rune | 574.77 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Wand + Air Strike | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 9% |  |  | 4,680.6 – 7,477.4 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 88,800 | 7,649.9 | 6,164.7 – 9,844.7 | 2,666 Air Rune, 1,333 Mind Rune | 579.58 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Wand + Air Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.4 | 3% / 9% | 113,875 | 9,810.1 | 7,905.9 – 12,691.7 | 2,666 Air Rune, 1,333 Mind Rune | 636.06 | Silted Oasis |
| Sailfish | 48 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.014 – 0.019 | 0.7 | 5% / 9% | 146,485 | 12,619.4 | 10,170.1 – 16,320.7 | 2,665 Air Rune, 1,332 Mind Rune | 849.53 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 93% | 139,120 | 11,984.9 | 9,658 – 15,423.6 | 2,666 Air Rune, 1,333 Mind Rune | 819.14 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.6 | 5% / 91% | 104,661 | 9,016.4 | 7,266.2 – 11,638.9 | 2,665 Air Rune, 1,333 Mind Rune | 650.9 | Misty Thicket |
| Wolf | 50 | Focused | Water Wand + Air Strike | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.6 | 5% / 91% | 108,732 | 9,367.1 | 7,549.3 – 12,109 | 2,665 Air Rune, 1,332 Mind Rune | 691.61 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Wand + Air Strike | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.6 | 4% / 91% | 166,350 | 14,330.7 | 11,549 – 18,466.9 | 2,665 Air Rune, 1,332 Mind Rune | 888.51 | Crescent Lake |
| Wyvern | 51 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 91% | 119,247 | 10,272.9 | 8,278.5 – 13,220.3 | 2,666 Air Rune, 1,333 Mind Rune | 718.6 | Dragon's Pass |
| Harpy | 52 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 93% | 147,698 | 12,723.9 | 10,253.5 – 16,374.6 | 2,666 Air Rune, 1,333 Mind Rune | 878.96 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 93% | 192,408 | 16,575.6 | 13,357.3 – 21,331.5 | 2,666 Air Rune, 1,333 Mind Rune | 1,005 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.5 | 4% / 91% | 120,983 | 10,422.4 | 8,399.5 – 13,412 | 2,666 Air Rune, 1,333 Mind Rune | 746.74 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 91% | 156,522 | 13,484.1 | 10,866 – 17,358.5 | 2,666 Air Rune, 1,333 Mind Rune | 777.04 | Sea Cliffside |
| Culfish | 54 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 1% / 92% | 159,414 | 13,733.2 | 11,066.8 – 17,673.3 | 2,666 Air Rune, 1,333 Mind Rune | 857.2 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.2 | 1% / 92% | 187,578 | 16,159.5 | 13,022.2 – 20,795.6 | 2,666 Air Rune, 1,333 Mind Rune | 966.78 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Wand + Air Strike | 0 | 0 – 0.007 | 0 – 0.009 | — | 2% / 92% |  |  | 6,614.7 – 10,548 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Wand + Air Strike | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.4 | 4% / 91% | 154,443 | 13,304.9 | 10,722.5 – 17,121.4 | 2,666 Air Rune, 1,333 Mind Rune | 858.81 | Towering Divide |
| Green Dragon | 55 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 177,705 | 15,308.9 | 12,336.4 – 19,668.3 | 2,667 Air Rune, 1,333 Mind Rune | 884.13 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 92% | 109,482 | 9,431.6 | 7,600.4 – 12,137.7 | 2,666 Air Rune, 1,333 Mind Rune | 665.16 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 93% | 187,086 | 16,117.1 | 12,987.7 – 20,741.5 | 2,666 Air Rune, 1,333 Mind Rune | 922.7 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 91% | 152,181 | 13,110.1 | 10,564.8 – 16,871.1 | 2,666 Air Rune, 1,333 Mind Rune | 786.08 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 93% | 167,287 | 14,411.4 | 11,613.2 – 18,527.9 | 2,666 Air Rune, 1,333 Mind Rune | 825.05 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Wand + Air Strike | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 92% |  |  | 12,294.4 – 19,604.6 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 169,209 | 14,577 | 11,746.7 – 18,759.5 | 2,666 Air Rune, 1,333 Mind Rune | 789.18 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.009 | 0.1 | 2% / 92% | 126,557 | 10,902.6 | 8,785.9 – 14,030.6 | 2,666 Air Rune, 1,333 Mind Rune | 710.05 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Wand + Air Strike | 0 | 0 – 0.004 | 0 – 0.006 | — | 1% / 93% |  |  | 9,009.9 – 14,368.2 | 0 Air Rune, 0 Mind Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Wand + Air Strike | 0 | 0 – 0.019 | 0 – 0.025 | — | 5% / 92% |  |  | 10,606.3 – 16,910.1 | 0 Air Rune, 0 Mind Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Wand + Air Strike | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 12,435.9 – 19,832.1 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 189,757 | 16,347.2 | 13,173.3 – 21,037.2 | 2,666 Air Rune, 1,333 Mind Rune | 877.58 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 92% | 190,328 | 16,396.4 | 13,212.8 – 21,100.9 | 2,666 Air Rune, 1,333 Mind Rune | 882.08 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 93% | 167,004 | 14,387.1 | 11,593.6 – 18,468 | 2,666 Air Rune, 1,333 Mind Rune | 773.98 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 92% | 174,681 | 15,048.4 | 12,126.6 – 19,366.1 | 2,666 Air Rune, 1,333 Mind Rune | 799.44 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 3% / 93% | 155,468 | 13,393.3 | 10,792.9 – 17,236 | 2,666 Air Rune, 1,333 Mind Rune | 815.68 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 3% / 92% | 217,193 | 18,710.8 | 15,078.2 – 24,078.8 | 2,666 Air Rune, 1,333 Mind Rune | 996.08 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 93% | 195,536 | 16,845.1 | 13,574.3 – 21,678.3 | 2,666 Air Rune, 1,333 Mind Rune | 891.16 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Wand + Air Strike | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.3 | 3% / 92% | 195,535 | 16,845 | 13,574.9 – 21,677.4 | 2,666 Air Rune, 1,333 Mind Rune | 956.01 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 213,975 | 18,433.5 | 14,854.2 – 23,588 | 2,667 Air Rune, 1,333 Mind Rune | 947.42 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 221,082 | 19,045.8 | 15,347.7 – 24,371.5 | 2,667 Air Rune, 1,333 Mind Rune | 957.32 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 13,884.2 – 22,142.3 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 208,257 | 17,941 | 14,457.4 – 22,946.3 | 2,667 Air Rune, 1,333 Mind Rune | 939.33 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 221,109 | 19,048.1 | 15,349.5 – 24,417.5 | 2,667 Air Rune, 1,333 Mind Rune | 907.84 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 197,777 | 17,038.1 | 13,730.2 – 21,926.4 | 2,666 Air Rune, 1,333 Mind Rune | 831.25 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 93% | 168,124 | 14,483.5 | 11,671.3 – 18,639.3 | 2,666 Air Rune, 1,333 Mind Rune | 790.8 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Wand + Air Strike | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 238,474 | 20,544.1 | 16,555.4 – 26,438.4 | 2,666 Air Rune, 1,333 Mind Rune | 1,028.49 | Desert Plains |
| Sea Drake | 70 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 219,531 | 18,912.2 | 15,240.1 – 24,338.5 | 2,666 Air Rune, 1,333 Mind Rune | 946.79 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.007 | — | 2% / 92% |  |  | 12,746.4 – 20,327 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 92% | 202,356 | 17,432.6 | 14,047.9 – 22,434.2 | 2,666 Air Rune, 1,333 Mind Rune | 899.65 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 182,075 | 15,685.5 | 12,639.8 – 20,182.3 | 2,667 Air Rune, 1,333 Mind Rune | 850.99 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1% / 92% | 214,057 | 18,440.6 | 14,860.2 – 23,731.6 | 2,666 Air Rune, 1,333 Mind Rune | 940.1 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 183,372 | 15,797.1 | 12,729.8 – 20,314.7 | 2,667 Air Rune, 1,333 Mind Rune | 853.43 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 271,651 | 23,402.2 | 18,858.4 – 30,116.8 | 2,666 Air Rune, 1,333 Mind Rune | 1,069.76 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 186,445 | 16,061.9 | 12,943.1 – 20,645.7 | 2,667 Air Rune, 1,333 Mind Rune | 858.65 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Wand + Air Strike | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 11,274.3 – 17,980.1 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 220,438 | 18,990.3 | 15,302.9 – 24,351.4 | 2,667 Air Rune, 1,333 Mind Rune | 906.84 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 93% | 189,221 | 16,301 | 13,135.8 – 20,844.7 | 2,667 Air Rune, 1,333 Mind Rune | 865.98 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 246,362 | 21,223.6 | 17,102.5 – 27,080.1 | 2,667 Air Rune, 1,333 Mind Rune | 990.46 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 253,622 | 21,849 | 17,606.6 – 27,873 | 2,667 Air Rune, 1,333 Mind Rune | 1,089.45 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 93% | 242,185 | 20,863.8 | 16,812.6 – 26,733.6 | 2,667 Air Rune, 1,333 Mind Rune | 931.09 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 93% | 324,603 | 27,963.9 | 22,534.1 – 35,821.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,123.75 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 93% |  |  | 19,121.8 – 30,495.2 | 0 Air Rune, 0 Mind Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 219,161 | 18,880.3 | 15,214.3 – 24,219.1 | 2,667 Air Rune, 1,333 Mind Rune | 905.08 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.003 | — | 1% / 94% |  |  | 14,722.8 – 23,479.7 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Water Wand + Air Strike | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 216,273 | 18,631.5 | 15,014.1 – 23,977 | 2,666 Air Rune, 1,333 Mind Rune | 898.38 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 93% | 277,548 | 23,910.3 | 19,267.5 – 30,606.2 | 2,667 Air Rune, 1,333 Mind Rune | 990.56 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 259,522 | 22,357.3 | 18,016.1 – 28,495.6 | 2,667 Air Rune, 1,333 Mind Rune | 926.22 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 94% | 302,601 | 26,068.5 | 21,006.8 – 33,128.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,078.12 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Wand + Air Strike | 0 | 0 – 0.003 | 0 – 0.003 | — | 1% / 94% |  |  | 18,511.5 – 29,521.9 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 93% | 271,330 | 23,374.6 | 18,835.9 – 29,910.2 | 2,667 Air Rune, 1,333 Mind Rune | 958.5 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 314,798 | 27,119.2 | 21,853.4 – 34,559.6 | 2,667 Air Rune, 1,333 Mind Rune | 1,157.18 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.1 | 2% / 93% | 326,334 | 28,113.1 | 22,654.7 – 36,179.2 | 2,666 Air Rune, 1,333 Mind Rune | 1,120.38 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 93% |  |  | 15,958 – 25,449.2 | 0 Air Rune, 0 Mind Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Wand + Air Strike | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 286,120 | 24,648.7 | 19,862.7 – 31,689.5 | 2,667 Air Rune, 1,333 Mind Rune | 940.17 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Wand + Air Strike | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 93% |  |  | 19,347.8 – 30,855.7 | 0 Air Rune, 0 Mind Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 294,347 | 25,357.4 | 20,433.7 – 32,358.8 | 2,667 Air Rune, 1,333 Mind Rune | 978.1 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 273,371 | 23,550.3 | 18,977.5 – 30,174.4 | 2,667 Air Rune, 1,333 Mind Rune | 959.18 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 93% | 353,854 | 30,483.9 | 24,564.7 – 38,987 | 2,667 Air Rune, 1,333 Mind Rune | 1,146.3 | Windy Plains |
| Black Dragon | 85 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 294,108 | 25,336.8 | 20,417.1 – 32,265.2 | 2,667 Air Rune, 1,333 Mind Rune | 952.75 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 353,941 | 30,491.4 | 24,570.7 – 38,829.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,189.52 | Windy Plains |
| Blood Imp | 86 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 278,644 | 24,004.6 | 19,343.7 – 30,802.5 | 2,666 Air Rune, 1,333 Mind Rune | 1,081.14 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 93% | 295,940 | 25,494.6 | 20,544.2 – 32,584.6 | 2,667 Air Rune, 1,333 Mind Rune | 951.2 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 294,578 | 25,377.4 | 20,449.8 – 32,584.3 | 2,667 Air Rune, 1,333 Mind Rune | 946.83 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 93% | 313,859 | 27,038.4 | 21,788.4 – 34,704.3 | 2,666 Air Rune, 1,333 Mind Rune | 1,046.3 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 301,250 | 25,952.2 | 20,912.9 – 33,032 | 2,667 Air Rune, 1,333 Mind Rune | 957.81 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Wand + Air Strike | 0.006 | 0.005 – 0.006 | 0.005 – 0.006 | 0 | 1% / 93% | 319,131 | 27,492.6 | 22,154.4 – 35,271.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,019.38 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Wand + Air Strike | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 93% | 337,083 | 29,039 | 23,400.7 – 37,340.6 | 2,666 Air Rune, 1,333 Mind Rune | 1,060.26 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 322,402 | 27,774.3 | 22,381.2 – 35,341.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,028.23 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 323,755 | 27,890.9 | 22,475.2 – 35,615.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,026.19 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 311,976 | 26,876.1 | 21,657.5 – 34,245.8 | 2,667 Air Rune, 1,333 Mind Rune | 963.58 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 291,132 | 25,080.5 | 20,210.4 – 31,869.3 | 2,667 Air Rune, 1,333 Mind Rune | 927.07 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 93% | 324,952 | 27,994 | 22,558.3 – 35,799.7 | 2,667 Air Rune, 1,333 Mind Rune | 996.17 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 2% / 93% | 349,511 | 30,109.7 | 24,263.4 – 38,694.7 | 2,666 Air Rune, 1,333 Mind Rune | 1,068.26 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 283,916 | 24,458.8 | 19,709.5 – 31,167.8 | 2,667 Air Rune, 1,333 Mind Rune | 971.53 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 352,366 | 30,355.7 | 24,461.5 – 38,980.6 | 2,667 Air Rune, 1,333 Mind Rune | 1,070.61 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 416,398 | 35,871.9 | 28,906.5 – 45,626.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,187.58 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Wand + Air Strike | 0 | 0 – 0.004 | 0 – 0.006 | — | 1% / 93% |  |  | 17,872.5 – 28,503.4 | 0 Air Rune, 0 Mind Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 19,653.1 – 31,342.9 | 0 Air Rune, 0 Mind Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 279,573 | 24,084.7 | 19,408 – 30,634 | 2,667 Air Rune, 1,333 Mind Rune | 918.65 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 244,929 | 21,100.2 | 17,003 – 26,932.5 | 2,667 Air Rune, 1,333 Mind Rune | 936.5 | Storm Valley |
| Storm Fang | 92 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 341,364 | 29,407.8 | 23,697.8 – 37,673.4 | 2,666 Air Rune, 1,333 Mind Rune | 1,136.16 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 316,694 | 27,282.6 | 21,985 – 34,705.4 | 2,667 Air Rune, 1,333 Mind Rune | 1,055.75 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 371,993 | 32,046.5 | 25,823.9 – 40,762.8 | 2,667 Air Rune, 1,333 Mind Rune | 1,056.51 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 302,600 | 26,068.4 | 21,006.7 – 33,406.9 | 2,667 Air Rune, 1,333 Mind Rune | 858.23 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 304,610 | 26,241.5 | 21,146.3 – 33,635.3 | 2,666 Air Rune, 1,333 Mind Rune | 1,040.62 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.002 | — | 1% / 94% |  |  | 18,899.2 – 30,140.7 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 94% |  |  | 18,827.9 – 30,026.8 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 370,844 | 31,947.5 | 25,744.1 – 40,762.7 | 2,667 Air Rune, 1,333 Mind Rune | 1,053.24 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 274,625 | 23,658.4 | 19,064.6 – 30,324.9 | 2,667 Air Rune, 1,333 Mind Rune | 909.64 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Wand + Air Strike | 0 | 0 – 0.004 | 0 – 0.005 | — | 2% / 93% |  |  | 18,814.7 – 30,005.4 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.002 | — | 1% / 94% |  |  | 19,043.5 – 30,370.8 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Wand + Air Strike | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 94% |  |  | 15,221.6 – 24,275.5 | 0 Air Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 351,904 | 30,315.8 | 24,429.4 – 38,838 | 2,667 Air Rune, 1,333 Mind Rune | 1,072.38 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 353,411 | 30,445.7 | 24,533.9 – 38,838.7 | 2,667 Air Rune, 1,333 Mind Rune | 1,076.97 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 283,616 | 24,433 | 19,688.7 – 31,071 | 2,667 Air Rune, 1,333 Mind Rune | 1,029.86 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 307,474 | 26,488.3 | 21,344.9 – 33,783.8 | 2,667 Air Rune, 1,333 Mind Rune | 934.21 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Wand + Air Strike | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 185,834 | 16,009.2 | 12,900.6 – 20,381.5 | 2,667 Air Rune, 1,333 Mind Rune | 645.49 | Kraken's Domain (dungeon) |

### Mốc 10

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Water Wand + Air Strike | 0.707 | 0.689 – 0.783 | 0.571 – 1.023 | 318.1 | 75% / 32% | 1,442 | 35.1 | 27.2 – 48 | 1,802 Air Rune, 901 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Water Wand + Air Strike | 0.546 | 0.535 – 0.593 | 0.446 – 0.764 | 245.5 | 61% / 42% | 2,373 | 57.9 | 45.1 – 76.2 | 1,999 Air Rune, 1,000 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Water Wand + Air Strike | 0.632 | 0.618 – 0.696 | 0.51 – 0.913 | 284.3 | 61% / 32% | 1,922 | 46.9 | 36.2 – 62.3 | 1,894 Air Rune, 947 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Water Wand + Air Strike | 0.787 | 0.773 – 0.841 | 0.656 – 0.994 | 177.1 | 6% / 47% | 4,905 | 119.6 | 93.9 – 156.2 | 2,185 Air Rune, 1,093 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Water Wand + Air Strike | 0.486 | 0.481 – 0.514 | 0.404 – 0.591 | 109.4 | 39% / 59% | 5,128 | 125 | 98.7 – 161.4 | 2,369 Air Rune, 1,185 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Water Wand + Air Strike | 0.842 | 0.827 – 0.893 | 0.702 – 1.025 | 151.5 | 6% / 54% | 5,405 | 131.8 | 103.8 – 171.1 | 2,255 Air Rune, 1,128 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Water Wand + Air Strike | 0.442 | 0.437 – 0.467 | 0.366 – 0.528 | 66.2 | 3% / 61% | 9,847 | 240.1 | 193 – 312 | 2,487 Air Rune, 1,243 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Water Wand + Air Strike | 0.522 | 0.515 – 0.551 | 0.432 – 0.633 | 93.9 | 4% / 69% | 15,406 | 375.6 | 297.7 – 484.4 | 2,411 Air Rune, 1,206 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Water Wand + Air Strike | 0.557 | 0.55 – 0.581 | 0.462 – 0.647 | 71.6 | 44% / 65% | 9,406 | 229.3 | 183.7 – 298.7 | 2,472 Air Rune, 1,236 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Water Wand + Water Strike | 0.133 | 0.132 – 0.139 | 0.11 – 0.157 | 19.9 | 12% / 8% | 22,515 | 549 | 444.1 – 719.7 | 2,613 Water Rune, 1,306 Mind Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Water Wand + Air Strike | 0.172 | 0.168 – 0.178 | 0.14 – 0.199 | 9.7 | 3% / 75% | 16,887 | 411.7 | 332.5 – 538.6 | 2,640 Air Rune, 1,320 Mind Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Water Wand + Air Strike | 0.311 | 0.308 – 0.325 | 0.256 – 0.362 | 34.9 | 26% / 72% | 17,810 | 434.2 | 348.8 – 570 | 2,572 Air Rune, 1,286 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Water Wand + Earth Strike | 0.168 | 0.167 – 0.176 | 0.139 – 0.197 | 21.6 | 14% / 77% | 23,940 | 583.7 | 471.5 – 764.7 | 2,608 Earth Rune, 1,304 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Water Wand + Water Strike | 0.108 | 0.107 – 0.113 | 0.088 – 0.126 | 7.5 | 1% / 8% | 36,403 | 887.6 | 716.5 – 1,160.5 | 2,646 Water Rune, 1,323 Mind Rune | 140.23 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Water Wand + Air Strike | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 4.9 | 7% / 86% | 61,794 | 1,506.6 | 1,215.5 – 1,964.6 | 2,653 Air Rune, 1,327 Mind Rune | 316.28 | Slime Forest |
| Bee | 23 | Empowered | Water Wand + Air Strike | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 2.2 | 4% / 86% | 95,347 | 2,324.7 | 1,874.2 – 3,025.7 | 2,661 Air Rune, 1,330 Mind Rune | 479.07 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Water Wand + Air Strike | 0.243 | 0.239 – 0.253 | 0.199 – 0.282 | 14.6 | 21% / 81% | 32,997 | 804.5 | 650.5 – 1,056.1 | 2,627 Air Rune, 1,314 Mind Rune | 77.35 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Water Wand + Earth Strike | 0.132 | 0.131 – 0.138 | 0.108 – 0.154 | 11.9 | 13% / 83% | 58,708 | 1,431.4 | 1,156.7 – 1,869.4 | 2,634 Earth Rune, 1,317 Mind Rune | 272.79 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Water Wand + Water Strike | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 1 | 6% / 86% | 54,445 | 1,327.5 | 1,069.9 – 1,726.4 | 2,664 Water Rune, 1,332 Mind Rune | 296.16 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Water Wand + Air Strike | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.9 | 3% / 88% | 107,116 | 2,611.7 | 2,105 – 3,396.3 | 2,664 Air Rune, 1,332 Mind Rune | 617.97 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Water Wand + Air Strike | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 2.5 | 6% / 86% | 59,390 | 1,448 | 1,167.5 – 1,885.1 | 2,660 Air Rune, 1,330 Mind Rune | 342.63 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Water Wand + Earth Strike | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 3.6 | 6% / 86% | 73,408 | 1,789.8 | 1,443.5 – 2,331.7 | 2,657 Earth Rune, 1,328 Mind Rune | 415.94 | Slime Forest |
| Bug Swarm | 32 | Empowered | Water Wand + Air Strike | 0.02 | 0.02 – 0.021 | 0.016 – 0.024 | 1.5 | 3% / 89% | 72,622 | 1,770.6 | 1,427.3 – 2,298 | 2,662 Air Rune, 1,331 Mind Rune | 396.26 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Water Wand + Air Strike | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.8 | 4% / 9% | 125,040 | 3,048.7 | 2,457.2 – 3,942.6 | 2,664 Air Rune, 1,332 Mind Rune | 771.58 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Water Wand + Air Strike | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.6 | 3% / 9% | 86,003 | 2,096.9 | 1,690 – 2,712.2 | 2,665 Air Rune, 1,332 Mind Rune | 532.63 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Water Wand + Air Strike | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 2.6 | 5% / 88% | 74,368 | 1,813.2 | 1,462 – 2,360.6 | 2,660 Air Rune, 1,330 Mind Rune | 452.87 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Water Wand + Air Strike | 0.056 | 0.054 – 0.058 | 0.045 – 0.065 | 2 | 8% / 86% | 66,645 | 1,624.9 | 1,310 – 2,114.7 | 2,661 Air Rune, 1,331 Mind Rune | 392.1 | Murkwoods |
| Treant | 36 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.034 | 0 – 0.045 | — | 6% / 9% |  |  | 932.7 – 1,498.7 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Water Wand + Air Strike | 0.041 | 0.04 – 0.043 | 0.033 – 0.048 | 1.4 | 6% / 87% | 128,936 | 3,143.7 | 2,534 – 4,089.4 | 2,663 Air Rune, 1,332 Mind Rune | 797.97 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Water Wand + Air Strike | 0.073 | 0.071 – 0.075 | 0.059 – 0.085 | 2.9 | 11% / 87% | 84,986 | 2,072.1 | 1,670.8 – 2,698.2 | 2,659 Air Rune, 1,330 Mind Rune | 524.86 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Water Wand + Air Strike | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 1.5 | 9% / 87% | 95,794 | 2,335.6 | 1,882.7 – 3,038.5 | 2,663 Air Rune, 1,331 Mind Rune | 562.65 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Water Wand + Water Strike | 0.021 | 0.021 – 0.023 | 0.018 – 0.026 | 0.6 | 4% / 89% | 82,279 | 2,006.1 | 1,616.7 – 2,605.7 | 2,665 Water Rune, 1,332 Mind Rune | 508.54 | Misty Thicket |
| Siltspinner | 42 | Empowered | Water Wand + Air Strike | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 3% / 91% | 124,075 | 3,025.1 | 2,437.9 – 3,911.6 | 2,666 Air Rune, 1,333 Mind Rune | 697.55 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Water Wand + Earth Strike | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 1.1 | 5% / 88% | 116,684 | 2,844.9 | 2,293.1 – 3,700 | 2,664 Earth Rune, 1,332 Mind Rune | 700.29 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Water Wand + Earth Strike | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 0.8 | 4% / 89% | 79,873 | 1,947.4 | 1,569.6 – 2,529.5 | 2,664 Earth Rune, 1,332 Mind Rune | 494.9 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.5 | 3% / 91% | 87,137 | 2,124.5 | 1,712.2 – 2,748.4 | 2,665 Air Rune, 1,333 Mind Rune | 539.8 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Water Wand + Air Strike | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 1 | 6% / 88% | 77,604 | 1,892.1 | 1,525.1 – 2,460.8 | 2,664 Air Rune, 1,332 Mind Rune | 476.69 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Water Wand + Air Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 2% / 91% | 94,865 | 2,313 | 1,864 – 2,986.3 | 2,666 Air Rune, 1,333 Mind Rune | 586.24 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Water Wand + Air Strike | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.4 | 3% / 9% | 154,642 | 3,770.4 | 3,038.6 – 4,877.9 | 2,666 Air Rune, 1,333 Mind Rune | 920.78 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 92% | 113,368 | 2,764.1 | 2,227.4 – 3,557.2 | 2,666 Air Rune, 1,333 Mind Rune | 663.51 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Water Wand + Water Strike | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 2% / 91% | 126,352 | 3,080.7 | 2,482.6 – 3,964.5 | 2,666 Water Rune, 1,333 Mind Rune | 739.5 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Water Wand + Air Strike | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 1.3 | 6% / 88% | 109,605 | 2,672.3 | 2,154.1 – 3,476.1 | 2,663 Air Rune, 1,332 Mind Rune | 654.73 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Water Wand + Air Strike | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 3% / 91% | 137,036 | 3,341.1 | 2,692.6 – 4,304.2 | 2,666 Air Rune, 1,333 Mind Rune | 750.24 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Water Wand + Earth Strike | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.4 | 2% / 91% | 145,901 | 3,557.3 | 2,866.7 – 4,582.7 | 2,666 Earth Rune, 1,333 Mind Rune | 833.33 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Water Wand + Air Strike | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.4 | 3% / 9% | 87,833 | 2,141.5 | 1,725.8 – 2,770.5 | 2,666 Air Rune, 1,333 Mind Rune | 542.44 | Toxic Bog |
| Oak Treant | 46 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.074 | 0 – 0.097 | — | 14% / 88% |  |  | 1,293.8 – 2,082.5 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 2% / 91% | 87,747 | 2,139.4 | 1,724.1 – 2,753.2 | 2,666 Air Rune, 1,333 Mind Rune | 543.58 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Water Wand + Air Strike | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1.2 | 9% / 88% | 111,324 | 2,714.2 | 2,187.8 – 3,530.4 | 2,663 Air Rune, 1,332 Mind Rune | 612 | Silted Oasis |
| Sailfish | 48 | Empowered | Water Wand + Earth Strike | 0.03 | 0.03 – 0.032 | 0.026 – 0.036 | 1 | 5% / 89% | 143,352 | 3,495.1 | 2,816.8 – 4,544.4 | 2,664 Earth Rune, 1,332 Mind Rune | 815.57 | Crescent Lake |
| Plaguewing | 50 | Empowered | Water Wand + Air Strike | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 92% | 137,805 | 3,359.9 | 2,707.6 – 4,323.9 | 2,666 Air Rune, 1,333 Mind Rune | 794.68 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Water Wand + Air Strike | 0.026 | 0.026 – 0.028 | 0.022 – 0.031 | 0.6 | 5% / 89% | 102,609 | 2,501.8 | 2,016.2 – 3,243.1 | 2,665 Air Rune, 1,332 Mind Rune | 619.48 | Misty Thicket |
| Wolf | 50 | Empowered | Water Wand + Air Strike | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.7 | 5% / 89% | 106,524 | 2,597.2 | 2,093.2 – 3,373.5 | 2,665 Air Rune, 1,332 Mind Rune | 653.52 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Water Wand + Earth Strike | 0.028 | 0.028 – 0.03 | 0.024 – 0.033 | 0.8 | 5% / 89% | 163,211 | 3,979.3 | 3,207 – 5,146.4 | 2,665 Earth Rune, 1,332 Mind Rune | 860.46 | Crescent Lake |
| Wyvern | 51 | Empowered | Water Wand + Air Strike | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.5 | 6% / 9% | 117,097 | 2,855 | 2,300.9 – 3,693.2 | 2,665 Air Rune, 1,333 Mind Rune | 688.99 | Dragon's Pass |
| Harpy | 52 | Empowered | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 92% | 146,173 | 3,563.9 | 2,872 – 4,586.4 | 2,666 Air Rune, 1,333 Mind Rune | 850.84 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Water Wand + Air Strike | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 92% | 190,432 | 4,643 | 3,741.6 – 5,975.1 | 2,666 Air Rune, 1,333 Mind Rune | 982.93 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Water Wand + Air Strike | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.5 | 4% / 9% | 118,854 | 2,897.8 | 2,335.4 – 3,748.6 | 2,665 Air Rune, 1,333 Mind Rune | 713.32 | Murkwoods |
| Sea Pelican | 53 | Empowered | Water Wand + Air Strike | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.3 | 2% / 89% | 153,638 | 3,745.9 | 3,018.8 – 4,846.8 | 2,666 Air Rune, 1,333 Mind Rune | 755.32 | Sea Cliffside |
| Culfish | 54 | Empowered | Water Wand + Earth Strike | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.4 | 3% / 91% | 157,174 | 3,832.1 | 3,088.2 – 4,956.8 | 2,666 Earth Rune, 1,333 Mind Rune | 833.9 | Crescent Lake |
| Gas Ball | 54 | Empowered | Water Wand + Water Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.5 | 2% / 91% | 185,227 | 4,516.1 | 3,639.6 – 5,811.8 | 2,665 Water Rune, 1,333 Mind Rune | 943.97 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.022 | 0 – 0.028 | — | 4% / 91% |  |  | 1,845.8 – 2,943.3 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Water Wand + Air Strike | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.5 | 4% / 9% | 151,708 | 3,698.9 | 2,981 – 4,785 | 2,665 Air Rune, 1,333 Mind Rune | 830.57 | Towering Divide |
| Green Dragon | 55 | Empowered | Water Wand + Water Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 92% | 176,251 | 4,297.3 | 3,462.9 – 5,530.2 | 2,666 Water Rune, 1,333 Mind Rune | 868.32 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Water Wand + Air Strike | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 2% / 91% | 108,056 | 2,634.6 | 2,123.1 – 3,397.8 | 2,666 Air Rune, 1,333 Mind Rune | 640.2 | Murkwoods |
| SeaGullwing | 56 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 92% | 185,371 | 4,519.6 | 3,642.1 – 5,816.4 | 2,666 Air Rune, 1,333 Mind Rune | 905.59 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Water Wand + Earth Strike | 0.039 | 0.039 – 0.042 | 0.033 – 0.048 | 0.9 | 7% / 9% | 149,608 | 3,647.7 | 2,939.7 – 4,716.9 | 2,664 Earth Rune, 1,332 Mind Rune | 764.07 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Water Wand + Water Strike | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 165,860 | 4,043.9 | 3,258.8 – 5,204.1 | 2,666 Water Rune, 1,333 Mind Rune | 810.27 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.041 | 0 – 0.054 | — | 9% / 91% |  |  | 3,428.7 – 5,471.8 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Water Wand + Earth Strike | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 2% / 91% | 167,098 | 4,074.1 | 3,283.1 – 5,245.8 | 2,666 Earth Rune, 1,333 Mind Rune | 773.29 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Water Wand + Air Strike | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 0.5 | 5% / 91% | 124,744 | 3,041.4 | 2,451.2 – 3,934.4 | 2,665 Air Rune, 1,333 Mind Rune | 688.6 | Desert Plains |
| Stone Elemental | 60 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 92% |  |  | 2,529.3 – 4,033.3 | 0 Air Rune, 0 Mind Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.033 | 0 – 0.043 | — | 6% / 9% |  |  | 2,955.4 – 4,726.9 | 0 Air Rune, 0 Mind Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.015 | 0 – 0.019 | — | 3% / 92% |  |  | 3,484.3 – 5,556.1 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Water Wand + Earth Strike | 0.036 | 0.036 – 0.039 | 0.031 – 0.043 | 0.5 | 6% / 91% | 187,003 | 4,559.4 | 3,674.4 – 5,897.9 | 2,665 Earth Rune, 1,333 Mind Rune | 858.32 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Water Wand + Earth Strike | 0.01 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 91% | 188,179 | 4,588.1 | 3,697.3 – 5,904.4 | 2,666 Earth Rune, 1,333 Mind Rune | 865.5 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Water Wand + Earth Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 92% | 165,707 | 4,040.2 | 3,255.7 – 5,199.4 | 2,666 Earth Rune, 1,333 Mind Rune | 762.14 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Water Wand + Air Strike | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 91% | 172,739 | 4,211.6 | 3,394 – 5,420 | 2,666 Air Rune, 1,333 Mind Rune | 784.8 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Water Wand + Air Strike | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.1 | 3% / 92% | 153,847 | 3,751 | 3,022.8 – 4,827.2 | 2,666 Air Rune, 1,333 Mind Rune | 797.47 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Water Wand + Air Strike | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.2 | 3% / 91% | 214,585 | 5,231.9 | 4,216.2 – 6,732.9 | 2,666 Air Rune, 1,333 Mind Rune | 976.9 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Water Wand + Earth Strike | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 92% | 193,461 | 4,716.9 | 3,801.1 – 6,070.2 | 2,666 Earth Rune, 1,333 Mind Rune | 875.37 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Water Wand + Air Strike | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.3 | 3% / 91% | 192,761 | 4,699.8 | 3,787.5 – 6,080.9 | 2,666 Air Rune, 1,333 Mind Rune | 933.81 | Towering Divide |
| Blue Dragon | 65 | Empowered | Water Wand + Water Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 212,630 | 5,184.3 | 4,177.7 – 6,671.7 | 2,666 Water Rune, 1,333 Mind Rune | 935.33 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 219,695 | 5,356.5 | 4,316.5 – 6,893.4 | 2,666 Air Rune, 1,333 Mind Rune | 945.54 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 93% |  |  | 3,905.6 – 6,228.3 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 207,000 | 5,047 | 4,067 – 6,494.1 | 2,666 Air Rune, 1,333 Mind Rune | 927.19 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Water Wand + Water Strike | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 93% | 219,534 | 5,352.6 | 4,313.3 – 6,888.3 | 2,666 Water Rune, 1,333 Mind Rune | 896.74 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 2% / 91% | 195,507 | 4,766.8 | 3,841.3 – 6,134.4 | 2,666 Air Rune, 1,333 Mind Rune | 817.17 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Water Wand + Earth Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.1 | 2% / 92% | 166,563 | 4,061.1 | 3,272.6 – 5,226.2 | 2,666 Earth Rune, 1,333 Mind Rune | 777.2 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.1 | 2% / 91% | 235,857 | 5,750.6 | 4,634.1 – 7,400.4 | 2,666 Air Rune, 1,333 Mind Rune | 1,011.11 | Desert Plains |
| Sea Drake | 70 | Empowered | Water Wand + Earth Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.1 | 2% / 91% | 216,830 | 5,286.7 | 4,260.2 – 6,805 | 2,666 Earth Rune, 1,333 Mind Rune | 929.54 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.035 | 0 – 0.046 | — | 6% / 92% |  |  | 3,567.9 – 5,688.7 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Water Wand + Air Strike | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.3 | 5% / 91% | 199,912 | 4,874.1 | 3,928 – 6,272.4 | 2,666 Air Rune, 1,333 Mind Rune | 882.91 | Glowing Depths |
| Glowsquid | 72 | Empowered | Water Wand + Earth Strike | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 92% | 180,458 | 4,399.9 | 3,545.6 – 5,662.2 | 2,666 Earth Rune, 1,333 Mind Rune | 836.84 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Water Wand + Air Strike | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.2 | 4% / 91% | 211,518 | 5,157.1 | 4,156 – 6,636.6 | 2,666 Air Rune, 1,333 Mind Rune | 923.05 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Water Wand + Earth Strike | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 92% | 181,792 | 4,432.4 | 3,571.8 – 5,704.1 | 2,666 Earth Rune, 1,333 Mind Rune | 839.56 | Glowing Depths |
| Sand Drake | 73 | Empowered | Water Wand + Air Strike | 0.025 | 0.024 – 0.025 | 0.02 – 0.029 | 0.2 | 4% / 92% | 268,898 | 6,556.1 | 5,283.4 – 8,437 | 2,666 Air Rune, 1,333 Mind Rune | 1,054.12 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Water Wand + Earth Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 92% | 184,881 | 4,507.7 | 3,632.4 – 5,801 | 2,666 Earth Rune, 1,333 Mind Rune | 845.12 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.031 | 0 – 0.04 | — | 6% / 92% |  |  | 3,163.2 – 5,044.4 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 93% | 218,839 | 5,335.6 | 4,299.6 – 6,866.5 | 2,666 Air Rune, 1,333 Mind Rune | 895.61 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Water Wand + Earth Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 93% | 188,099 | 4,586.1 | 3,695.6 – 5,899.4 | 2,667 Earth Rune, 1,333 Mind Rune | 854.58 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Water Wand + Water Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 245,151 | 5,977.1 | 4,816.6 – 7,664 | 2,667 Water Rune, 1,333 Mind Rune | 980.84 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 252,398 | 6,153.8 | 4,959 – 7,888.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,077.78 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 240,514 | 5,864.1 | 4,725.5 – 7,546.7 | 2,666 Air Rune, 1,333 Mind Rune | 920.77 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 322,408 | 7,860.8 | 6,334.5 – 10,116.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,112.65 | Windy Plains |
| Baby Wurm | 79 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.029 | 0 – 0.038 | — | 5% / 92% |  |  | 5,362.6 – 8,551.7 | 0 Air Rune, 0 Mind Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Water Wand + Water Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 92% | 217,531 | 5,303.7 | 4,273.9 – 6,825.5 | 2,666 Water Rune, 1,333 Mind Rune | 893.65 | Dreary Barrens |
| Nightwing | 79 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.009 | — | 2% / 93% |  |  | 4,145.5 – 6,611 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 2% / 92% | 214,170 | 5,221.8 | 4,208 – 6,720 | 2,666 Air Rune, 1,333 Mind Rune | 884.91 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Water Wand + Earth Strike | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 275,768 | 6,723.6 | 5,418.1 – 8,652.8 | 2,667 Earth Rune, 1,333 Mind Rune | 980.85 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Water Wand + Water Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 258,379 | 6,299.7 | 5,076.5 – 8,064.7 | 2,667 Water Rune, 1,333 Mind Rune | 919 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Water Wand + Air Strike | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.1 | 3% / 94% | 301,660 | 7,354.9 | 5,927 – 9,375.1 | 2,666 Air Rune, 1,333 Mind Rune | 1,071.13 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 93% |  |  | 5,212.5 – 8,312.7 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Water Wand + Air Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 269,634 | 6,574.1 | 5,297.6 – 8,460.4 | 2,667 Air Rune, 1,333 Mind Rune | 949.35 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 313,434 | 7,642 | 6,158.2 – 9,780.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,147.9 | Windy Plains |
| Elder Vampire | 82 | Empowered | Water Wand + Air Strike | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 92% | 323,316 | 7,882.9 | 6,352.4 – 10,144.7 | 2,666 Air Rune, 1,333 Mind Rune | 1,106.62 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.028 | 0 – 0.036 | — | 5% / 92% |  |  | 4,477.2 – 7,139.4 | 0 Air Rune, 0 Mind Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Water Wand + Air Strike | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 92% | 283,682 | 6,916.6 | 5,573.7 – 8,901.1 | 2,666 Air Rune, 1,333 Mind Rune | 929.63 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.014 | 0 – 0.019 | — | 3% / 93% |  |  | 5,437.2 – 8,671.1 | 0 Air Rune, 0 Mind Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 292,885 | 7,141 | 5,754.4 – 9,158.1 | 2,667 Air Rune, 1,333 Mind Rune | 970.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 93% | 271,490 | 6,619.3 | 5,334.1 – 8,518.6 | 2,666 Air Rune, 1,333 Mind Rune | 949.49 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 351,729 | 8,575.7 | 6,910.6 – 11,033.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,136.43 | Windy Plains |
| Black Dragon | 85 | Empowered | Water Wand + Water Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 292,931 | 7,142.1 | 5,755.3 – 9,131.5 | 2,667 Water Rune, 1,333 Mind Rune | 946.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 352,527 | 8,595.2 | 6,926.2 – 10,989.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,181.34 | Windy Plains |
| Blood Imp | 86 | Empowered | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 276,541 | 6,742.5 | 5,433.3 – 8,677.1 | 2,666 Air Rune, 1,333 Mind Rune | 1,068.33 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Water Wand + Water Strike | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 294,251 | 7,174.3 | 5,781.3 – 9,221.9 | 2,667 Water Rune, 1,333 Mind Rune | 943.36 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Water Wand + Water Strike | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.1 | 3% / 92% | 292,246 | 7,125.4 | 5,742 – 9,169.8 | 2,666 Water Rune, 1,333 Mind Rune | 936.93 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Water Wand + Air Strike | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 1% / 92% | 311,453 | 7,593.7 | 6,119.2 – 9,772.5 | 2,666 Air Rune, 1,333 Mind Rune | 1,035.35 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Water Wand + Water Strike | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 300,117 | 7,317.3 | 5,896.5 – 9,348.6 | 2,667 Water Rune, 1,333 Mind Rune | 951.83 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Water Wand + Earth Strike | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0 | 1% / 92% | 316,748 | 7,722.8 | 6,223.3 – 9,938.7 | 2,666 Earth Rune, 1,333 Mind Rune | 1,009.22 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Water Wand + Earth Strike | 0.012 | 0.011 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 92% | 334,205 | 8,148.4 | 6,566.3 – 10,486.4 | 2,666 Earth Rune, 1,333 Mind Rune | 1,048.67 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 321,232 | 7,832.1 | 6,311.4 – 10,002.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,021.94 | Bloodlands |
| Blood Summoner | 90 | Empowered | Water Wand + Earth Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 322,043 | 7,851.9 | 6,327.3 – 10,079.9 | 2,667 Earth Rune, 1,333 Mind Rune | 1,018.24 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Water Wand + Earth Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 310,642 | 7,573.9 | 6,103.3 – 9,692.1 | 2,667 Earth Rune, 1,333 Mind Rune | 957.26 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Water Wand + Water Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 290,265 | 7,077.1 | 5,702.9 – 9,019.6 | 2,667 Water Rune, 1,333 Mind Rune | 922 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Water Wand + Earth Strike | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 323,011 | 7,875.5 | 6,346.3 – 10,131.8 | 2,667 Earth Rune, 1,333 Mind Rune | 987.98 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Water Wand + Earth Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 92% | 346,623 | 8,451.2 | 6,810.3 – 10,876 | 2,666 Earth Rune, 1,333 Mind Rune | 1,057.06 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Water Wand + Earth Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 282,695 | 6,892.5 | 5,554.2 – 8,821 | 2,667 Earth Rune, 1,333 Mind Rune | 964.42 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Water Wand + Earth Strike | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 92% | 349,559 | 8,522.8 | 6,868 – 10,968.1 | 2,666 Earth Rune, 1,333 Mind Rune | 1,059.74 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 414,966 | 10,117.5 | 8,153 – 12,913.1 | 2,667 Air Rune, 1,333 Mind Rune | 1,181.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.021 | 0 – 0.028 | — | 4% / 93% |  |  | 5,027.9 – 8,018.5 | 0 Air Rune, 0 Mind Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Water Wand + Air Strike | 0 | 0 – 0.012 | 0 – 0.016 | — | 2% / 93% |  |  | 5,522.4 – 8,806.9 | 0 Air Rune, 0 Mind Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 278,613 | 6,793 | 5,474 – 8,670 | 2,667 Air Rune, 1,333 Mind Rune | 913.01 | Storm Valley |
| Storm Elemental | 92 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 243,684 | 5,941.4 | 4,787.8 – 7,622.3 | 2,667 Air Rune, 1,333 Mind Rune | 927.88 | Storm Valley |
| Storm Fang | 92 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 93% | 339,052 | 8,266.6 | 6,661.5 – 10,638.5 | 2,666 Air Rune, 1,333 Mind Rune | 1,125.3 | Storm Valley |
| Storm Lynx | 92 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 315,589 | 7,694.5 | 6,200.5 – 9,822.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,049.1 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 370,706 | 9,038.4 | 7,283.4 – 11,536.6 | 2,667 Air Rune, 1,333 Mind Rune | 1,050.9 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 93% | 300,482 | 7,326.2 | 5,903.8 – 9,428.2 | 2,666 Air Rune, 1,333 Mind Rune | 850.65 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 93% | 302,470 | 7,374.7 | 5,942.8 – 9,490.7 | 2,666 Air Rune, 1,333 Mind Rune | 1,030.2 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 1% / 93% |  |  | 5,327.9 – 8,496.8 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.008 | 0 – 0.01 | — | 2% / 93% |  |  | 5,298.3 – 8,449.6 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 369,026 | 8,997.4 | 7,250.4 – 11,536.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,046.14 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Water Wand + Earth Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.1 | 2% / 93% | 272,682 | 6,648.4 | 5,357.5 – 8,556 | 2,666 Earth Rune, 1,333 Mind Rune | 900.7 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.026 | 0 – 0.035 | — | 5% / 92% |  |  | 5,283.2 – 8,424.8 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 1% / 94% |  |  | 5,369.1 – 8,562.5 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Water Wand + Water Strike | 0 | 0 – 0.008 | 0 – 0.01 | — | 2% / 93% |  |  | 4,284.2 – 6,832.3 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Water Wand + Earth Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 1% / 93% | 349,513 | 8,521.7 | 6,867 – 10,966.8 | 2,667 Earth Rune, 1,333 Mind Rune | 1,062.73 | Drowned Abyss |
| Drowned One | 95 | Empowered | Water Wand + Earth Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 351,711 | 8,575.3 | 6,910.2 – 10,992 | 2,667 Earth Rune, 1,333 Mind Rune | 1,069.41 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 282,668 | 6,891.9 | 5,553.6 – 8,793.6 | 2,667 Earth Rune, 1,333 Mind Rune | 1,022.74 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Water Wand + Earth Strike | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 306,024 | 7,461.3 | 6,012.5 – 9,561.4 | 2,667 Earth Rune, 1,333 Mind Rune | 927.75 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Water Wand + Earth Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 185,116 | 4,513.4 | 3,637 – 5,768.4 | 2,667 Earth Rune, 1,333 Mind Rune | 640.97 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Wand + Air Strike | 0.507 | 0.493 – 0.561 | 0.409 – 0.733 | 326 | 77% / 27% | 1,230 | 30 | 23.1 – 41.2 | 1,780 Air Rune, 890 Mind Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Wand + Air Strike | 0.395 | 0.387 – 0.43 | 0.322 – 0.553 | 253.7 | 64% / 36% | 2,026 | 49.4 | 38.5 – 65.1 | 1,977 Air Rune, 988 Mind Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Wand + Air Strike | 0.441 | 0.43 – 0.485 | 0.356 – 0.636 | 283.2 | 61% / 28% | 1,662 | 40.5 | 31.4 – 53.9 | 1,897 Air Rune, 948 Mind Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Wand + Air Strike | 0.601 | 0.59 – 0.645 | 0.5 – 0.759 | 193.2 | 67% / 4% | 4,151 | 101.2 | 79.5 – 132.2 | 2,141 Air Rune, 1,071 Mind Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Wand + Air Strike | 0.372 | 0.368 – 0.394 | 0.309 – 0.451 | 119.6 | 44% / 54% | 4,589 | 111.9 | 88.4 – 144.6 | 2,342 Air Rune, 1,171 Mind Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Wand + Air Strike | 0.53 | 0.522 – 0.563 | 0.44 – 0.646 | 136.2 | 53% / 48% | 4,855 | 118.4 | 93.7 – 153.4 | 2,296 Air Rune, 1,148 Mind Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Wand + Air Strike | 0.299 | 0.296 – 0.316 | 0.248 – 0.357 | 64 | 29% / 56% | 9,012 | 219.7 | 176.7 – 285.3 | 2,493 Air Rune, 1,246 Mind Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Wand + Air Strike | 0.277 | 0.274 – 0.292 | 0.23 – 0.335 | 71.1 | 3% / 65% | 14,895 | 363.2 | 291 – 472.9 | 2,473 Air Rune, 1,237 Mind Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Wand + Air Strike | 0.302 | 0.299 – 0.317 | 0.251 – 0.352 | 55.5 | 34% / 6% | 8,873 | 216.3 | 173.9 – 281.6 | 2,516 Air Rune, 1,258 Mind Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Wand + Water Strike | 0.104 | 0.103 – 0.109 | 0.086 – 0.123 | 22.3 | 13% / 78% | 21,823 | 532.1 | 429.5 – 696.8 | 2,606 Water Rune, 1,303 Mind Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Wand + Air Strike | 0.084 | 0.083 – 0.087 | 0.069 – 0.098 | 6.8 | 21% / 72% | 16,251 | 396.2 | 319.8 – 518.1 | 2,648 Air Rune, 1,324 Mind Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Wand + Air Strike | 0.313 | 0.31 – 0.327 | 0.259 – 0.364 | 50.4 | 37% / 69% | 16,654 | 406.1 | 326.2 – 529.8 | 2,530 Air Rune, 1,265 Mind Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Wand + Earth Strike | 0.111 | 0.111 – 0.117 | 0.092 – 0.131 | 20.5 | 13% / 74% | 23,083 | 562.8 | 455.1 – 737.7 | 2,611 Earth Rune, 1,306 Mind Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Wand + Water Strike | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 7.1 | 1% / 78% | 35,396 | 863 | 696.6 – 1,128.5 | 2,647 Water Rune, 1,324 Mind Rune | 136.35 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Wand + Air Strike | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 4.7 | 6% / 85% | 60,858 | 1,483.8 | 1,197 – 1,935.5 | 2,654 Air Rune, 1,327 Mind Rune | 311.49 | Slime Forest |
| Bee | 23 | Focused | Water Wand + Air Strike | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 2.5 | 5% / 85% | 93,887 | 2,289.1 | 1,845.7 – 2,980.5 | 2,660 Air Rune, 1,330 Mind Rune | 471.74 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Wand + Air Strike | 0.257 | 0.253 – 0.267 | 0.209 – 0.298 | 22 | 32% / 78% | 31,846 | 776.5 | 627 – 1,017 | 2,607 Air Rune, 1,303 Mind Rune | 74.65 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Wand + Earth Strike | 0.147 | 0.145 – 0.153 | 0.12 – 0.171 | 18.9 | 2% / 81% | 56,938 | 1,388.2 | 1,123.6 – 1,820.8 | 2,615 Earth Rune, 1,308 Mind Rune | 264.57 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Wand + Water Strike | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 1 | 5% / 84% | 53,544 | 1,305.5 | 1,052.2 – 1,704.1 | 2,664 Water Rune, 1,332 Mind Rune | 291.26 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Wand + Air Strike | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 1.1 | 3% / 87% | 105,876 | 2,581.4 | 2,080.7 – 3,357.3 | 2,664 Air Rune, 1,332 Mind Rune | 610.81 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Wand + Air Strike | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 2.4 | 6% / 84% | 58,429 | 1,424.6 | 1,148.6 – 1,859.7 | 2,660 Air Rune, 1,330 Mind Rune | 337.09 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Wand + Earth Strike | 0.036 | 0.036 – 0.038 | 0.03 – 0.042 | 3.3 | 6% / 84% | 72,225 | 1,761 | 1,420.1 – 2,298.1 | 2,658 Earth Rune, 1,329 Mind Rune | 409.24 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 1.7 | 3% / 88% | 71,867 | 1,752.2 | 1,412.5 – 2,279.9 | 2,662 Air Rune, 1,331 Mind Rune | 392.13 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Wand + Air Strike | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0.8 | 3% / 89% | 123,920 | 3,021.3 | 2,435.1 – 3,924.4 | 2,664 Air Rune, 1,332 Mind Rune | 764.67 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Wand + Air Strike | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.7 | 3% / 89% | 85,308 | 2,079.9 | 1,676.3 – 2,690.1 | 2,665 Air Rune, 1,332 Mind Rune | 528.32 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Wand + Air Strike | 0.026 | 0.026 – 0.028 | 0.021 – 0.031 | 2.4 | 5% / 86% | 73,431 | 1,790.4 | 1,443.5 – 2,330.7 | 2,660 Air Rune, 1,330 Mind Rune | 447.17 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Wand + Air Strike | 0.065 | 0.063 – 0.067 | 0.053 – 0.075 | 3.3 | 13% / 85% | 65,516 | 1,597.4 | 1,288.2 – 2,084.7 | 2,658 Air Rune, 1,329 Mind Rune | 385.46 | Murkwoods |
| Treant | 36 | Focused | Water Wand + Air Strike | 0 | 0 – 0.023 | 0 – 0.03 | — | 6% / 89% |  |  | 924.6 – 1,487.4 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Wand + Air Strike | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 2.4 | 11% / 86% | 127,078 | 3,098.4 | 2,498.1 – 4,033.2 | 2,660 Air Rune, 1,330 Mind Rune | 786.48 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Wand + Air Strike | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 1.8 | 7% / 86% | 83,932 | 2,046.4 | 1,649.7 – 2,662.9 | 2,662 Air Rune, 1,331 Mind Rune | 518.36 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Wand + Air Strike | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.9 | 5% / 86% | 94,514 | 2,304.4 | 1,857.3 – 2,996.7 | 2,664 Air Rune, 1,332 Mind Rune | 555.14 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Wand + Water Strike | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.6 | 4% / 88% | 81,421 | 1,985.2 | 1,599.8 – 2,580.9 | 2,665 Water Rune, 1,332 Mind Rune | 503.23 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.4 | 3% / 9% | 123,205 | 3,003.9 | 2,420.9 – 3,886.2 | 2,666 Air Rune, 1,333 Mind Rune | 692.66 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Wand + Earth Strike | 0.043 | 0.043 – 0.045 | 0.035 – 0.05 | 1.9 | 9% / 87% | 115,199 | 2,808.7 | 2,264.3 – 3,654.9 | 2,662 Earth Rune, 1,331 Mind Rune | 691.38 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Wand + Earth Strike | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.8 | 4% / 88% | 79,051 | 1,927.4 | 1,553.4 – 2,506.2 | 2,665 Earth Rune, 1,332 Mind Rune | 489.8 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.5 | 3% / 9% | 86,516 | 2,109.4 | 1,700 – 2,728.7 | 2,665 Air Rune, 1,333 Mind Rune | 535.95 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Wand + Air Strike | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 1.7 | 11% / 87% | 76,574 | 1,867 | 1,505.1 – 2,429.2 | 2,662 Air Rune, 1,331 Mind Rune | 470.36 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Wand + Air Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.4 | 3% / 9% | 94,224 | 2,297.3 | 1,851.4 – 2,972.1 | 2,666 Air Rune, 1,333 Mind Rune | 582.27 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Wand + Air Strike | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.4 | 3% / 89% | 153,308 | 3,737.9 | 3,012.3 – 4,850 | 2,666 Air Rune, 1,333 Mind Rune | 912.84 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 91% | 112,824 | 2,750.8 | 2,216.7 – 3,540.1 | 2,666 Air Rune, 1,333 Mind Rune | 660.32 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Wand + Water Strike | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 91% | 125,650 | 3,063.5 | 2,468.8 – 3,949.7 | 2,666 Water Rune, 1,333 Mind Rune | 735.39 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Wand + Air Strike | 0.049 | 0.048 – 0.05 | 0.04 – 0.057 | 2.2 | 1% / 87% | 108,211 | 2,638.4 | 2,127.2 – 3,434.1 | 2,661 Air Rune, 1,330 Mind Rune | 646.4 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.3 | 3% / 9% | 136,167 | 3,320 | 2,675.5 – 4,295.5 | 2,666 Air Rune, 1,333 Mind Rune | 745.49 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Wand + Earth Strike | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.5 | 3% / 9% | 144,966 | 3,534.5 | 2,848.4 – 4,572.2 | 2,665 Earth Rune, 1,333 Mind Rune | 827.98 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.4 | 3% / 89% | 87,108 | 2,123.8 | 1,711.6 – 2,748.6 | 2,666 Air Rune, 1,333 Mind Rune | 537.97 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Wand + Air Strike | 0 | 0 – 0.036 | 0 – 0.047 | — | 9% / 87% |  |  | 1,279.7 – 2,083.6 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Wand + Air Strike | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.3 | 3% / 91% | 87,222 | 2,126.6 | 1,713.8 – 2,749.2 | 2,666 Air Rune, 1,333 Mind Rune | 540.33 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Wand + Air Strike | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.8 | 6% / 87% | 110,145 | 2,685.5 | 2,164.4 – 3,491.9 | 2,665 Air Rune, 1,332 Mind Rune | 605.52 | Silted Oasis |
| Sailfish | 48 | Focused | Water Wand + Earth Strike | 0.036 | 0.036 – 0.039 | 0.031 – 0.044 | 1.7 | 9% / 88% | 141,700 | 3,454.9 | 2,784.6 – 4,494.8 | 2,662 Earth Rune, 1,331 Mind Rune | 806.18 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 91% | 137,149 | 3,343.9 | 2,694.7 – 4,303.3 | 2,666 Air Rune, 1,333 Mind Rune | 790.9 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Wand + Air Strike | 0.031 | 0.031 – 0.033 | 0.027 – 0.037 | 1.1 | 9% / 88% | 101,539 | 2,475.7 | 1,995.3 – 3,219.7 | 2,664 Air Rune, 1,332 Mind Rune | 613.02 | Misty Thicket |
| Wolf | 50 | Focused | Water Wand + Air Strike | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 1.2 | 9% / 88% | 105,369 | 2,569.1 | 2,070.8 – 3,341.6 | 2,663 Air Rune, 1,332 Mind Rune | 646.43 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Wand + Earth Strike | 0.034 | 0.034 – 0.036 | 0.029 – 0.041 | 1.3 | 8% / 88% | 161,564 | 3,939.2 | 3,174.8 – 5,123.7 | 2,663 Earth Rune, 1,332 Mind Rune | 851.77 | Crescent Lake |
| Wyvern | 51 | Focused | Water Wand + Air Strike | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 4% / 89% | 116,068 | 2,829.9 | 2,280.6 – 3,676.1 | 2,666 Air Rune, 1,333 Mind Rune | 682.94 | Dragon's Pass |
| Harpy | 52 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 2% / 91% | 145,412 | 3,545.4 | 2,857.1 – 4,562.5 | 2,666 Air Rune, 1,333 Mind Rune | 846.42 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 1% / 91% | 189,446 | 4,619 | 3,722.2 – 5,944.2 | 2,666 Air Rune, 1,333 Mind Rune | 977.84 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Wand + Air Strike | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.9 | 8% / 89% | 117,748 | 2,870.9 | 2,313.9 – 3,729.1 | 2,664 Air Rune, 1,332 Mind Rune | 706.68 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 89% | 152,230 | 3,711.6 | 2,991 – 4,824.2 | 2,666 Air Rune, 1,333 Mind Rune | 748.4 | Sea Cliffside |
| Culfish | 54 | Focused | Water Wand + Earth Strike | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 2% / 9% | 156,075 | 3,805.3 | 3,066.6 – 4,923.3 | 2,666 Earth Rune, 1,333 Mind Rune | 828.07 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Wand + Water Strike | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.5 | 2% / 91% | 184,088 | 4,488.4 | 3,617.2 – 5,806.3 | 2,665 Water Rune, 1,333 Mind Rune | 938.17 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Wand + Air Strike | 0 | 0 – 0.014 | 0 – 0.019 | — | 4% / 9% |  |  | 1,832.9 – 2,939 | 0 Air Rune, 0 Mind Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Wand + Air Strike | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.8 | 7% / 89% | 150,292 | 3,664.3 | 2,953.4 – 4,759.6 | 2,664 Air Rune, 1,332 Mind Rune | 822.82 | Towering Divide |
| Green Dragon | 55 | Focused | Water Wand + Water Strike | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 92% | 175,530 | 4,279.7 | 3,448.8 – 5,507.6 | 2,666 Water Rune, 1,333 Mind Rune | 864.77 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Wand + Air Strike | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 9% | 107,351 | 2,617.4 | 2,109.2 – 3,386.8 | 2,666 Air Rune, 1,333 Mind Rune | 636.02 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 184,515 | 4,498.8 | 3,625.3 – 5,789.5 | 2,666 Air Rune, 1,333 Mind Rune | 901.4 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Wand + Earth Strike | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.6 | 4% / 89% | 148,426 | 3,618.8 | 2,916.3 – 4,682.3 | 2,665 Earth Rune, 1,333 Mind Rune | 758.03 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Wand + Water Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 165,155 | 4,026.7 | 3,244.9 – 5,182 | 2,666 Water Rune, 1,333 Mind Rune | 806.83 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Wand + Air Strike | 0 | 0 – 0.019 | 0 – 0.024 | — | 6% / 9% |  |  | 3,404.9 – 5,465.8 | 0 Air Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Wand + Earth Strike | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 9% | 166,052 | 4,048.6 | 3,262.6 – 5,239 | 2,666 Earth Rune, 1,333 Mind Rune | 768.45 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Wand + Air Strike | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 3% / 9% | 123,886 | 3,020.5 | 2,434.2 – 3,908.1 | 2,666 Air Rune, 1,333 Mind Rune | 683.87 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Wand + Air Strike | 0 | 0 – 0.009 | 0 – 0.011 | — | 3% / 92% |  |  | 2,519.1 – 4,017.1 | 0 Air Rune, 0 Mind Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Wand + Air Strike | 0 | 0 – 0.037 | 0 – 0.049 | — | 1% / 89% |  |  | 2,931.4 – 4,711.9 | 0 Air Rune, 0 Mind Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Wand + Water Strike | 0 | 0 – 0.01 | 0 – 0.013 | — | 3% / 91% |  |  | 3,467 – 5,528.5 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Wand + Earth Strike | 0.015 | 0.015 – 0.017 | 0.013 – 0.018 | 0.3 | 4% / 9% | 185,703 | 4,527.7 | 3,648.7 – 5,858 | 2,666 Earth Rune, 1,333 Mind Rune | 852.36 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Wand + Earth Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 91% | 187,115 | 4,562.2 | 3,676.4 – 5,885.9 | 2,666 Earth Rune, 1,333 Mind Rune | 860.6 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Wand + Earth Strike | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 165,060 | 4,024.4 | 3,243.1 – 5,179.1 | 2,666 Earth Rune, 1,333 Mind Rune | 759.17 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 2% / 91% | 171,776 | 4,188.2 | 3,375 – 5,400.2 | 2,666 Air Rune, 1,333 Mind Rune | 780.42 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Wand + Air Strike | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.2 | 5% / 91% | 153,021 | 3,730.9 | 3,006.6 – 4,801.2 | 2,666 Air Rune, 1,333 Mind Rune | 793.18 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Wand + Air Strike | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.4 | 5% / 91% | 213,246 | 5,199.2 | 4,190.1 – 6,726.5 | 2,666 Air Rune, 1,333 Mind Rune | 970.8 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Wand + Earth Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 91% | 192,435 | 4,691.9 | 3,780.9 – 6,038.3 | 2,666 Earth Rune, 1,333 Mind Rune | 870.73 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Wand + Air Strike | 0.024 | 0.023 – 0.024 | 0.019 – 0.027 | 0.5 | 6% / 9% | 191,334 | 4,665 | 3,759.6 – 6,034.6 | 2,665 Air Rune, 1,333 Mind Rune | 926.89 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Wand + Water Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 92% | 211,963 | 5,168 | 4,164.6 – 6,650.8 | 2,666 Water Rune, 1,333 Mind Rune | 932.4 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 219,003 | 5,339.6 | 4,302.9 – 6,871.7 | 2,666 Air Rune, 1,333 Mind Rune | 942.56 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Wand + Water Strike | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 93% |  |  | 3,893.8 – 6,209.5 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 93% | 206,373 | 5,031.7 | 4,054.7 – 6,475.4 | 2,666 Air Rune, 1,333 Mind Rune | 924.38 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Wand + Water Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 92% | 218,753 | 5,333.5 | 4,298 – 6,863.8 | 2,666 Water Rune, 1,333 Mind Rune | 893.56 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Wand + Air Strike | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 4% / 91% | 194,347 | 4,738.5 | 3,818.6 – 6,119.4 | 2,666 Air Rune, 1,333 Mind Rune | 812.32 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Wand + Earth Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 92% | 165,790 | 4,042.2 | 3,257.4 – 5,202 | 2,666 Earth Rune, 1,333 Mind Rune | 773.59 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Wand + Air Strike | 0.017 | 0.017 – 0.017 | 0.014 – 0.019 | 0.2 | 4% / 91% | 234,521 | 5,718 | 4,608 – 7,370.9 | 2,666 Air Rune, 1,333 Mind Rune | 1,005.38 | Desert Plains |
| Sea Drake | 70 | Focused | Water Wand + Earth Strike | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 3% / 9% | 215,466 | 5,253.4 | 4,233.5 – 6,798 | 2,666 Earth Rune, 1,333 Mind Rune | 923.69 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Wand + Water Strike | 0 | 0 – 0.015 | 0 – 0.02 | — | 4% / 91% |  |  | 3,549.1 – 5,659.3 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Wand + Air Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 3% / 91% | 198,735 | 4,845.5 | 3,904.8 – 6,266.6 | 2,666 Air Rune, 1,333 Mind Rune | 877.71 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Wand + Earth Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 92% | 179,656 | 4,380.3 | 3,529.8 – 5,637.1 | 2,666 Earth Rune, 1,333 Mind Rune | 833.12 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Wand + Air Strike | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 3% / 91% | 210,289 | 5,127.2 | 4,131.7 – 6,626.5 | 2,666 Air Rune, 1,333 Mind Rune | 917.68 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Wand + Earth Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 92% | 181,009 | 4,413.3 | 3,556.4 – 5,679.5 | 2,666 Earth Rune, 1,333 Mind Rune | 835.94 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.1 | 2% / 91% | 267,572 | 6,523.8 | 5,257.2 – 8,395.5 | 2,666 Air Rune, 1,333 Mind Rune | 1,048.93 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Wand + Earth Strike | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 92% | 184,103 | 4,488.7 | 3,617.2 – 5,776.6 | 2,666 Earth Rune, 1,333 Mind Rune | 841.56 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Wand + Water Strike | 0 | 0 – 0.013 | 0 – 0.018 | — | 3% / 92% |  |  | 3,149.8 – 5,023 | 0 Water Rune, 0 Mind Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 92% | 218,044 | 5,316.2 | 4,284 – 6,841.6 | 2,666 Air Rune, 1,333 Mind Rune | 892.35 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Wand + Earth Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 187,540 | 4,572.5 | 3,684.7 – 5,884.5 | 2,667 Earth Rune, 1,333 Mind Rune | 852.04 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Wand + Water Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 244,548 | 5,962.4 | 4,804.7 – 7,664.1 | 2,667 Water Rune, 1,333 Mind Rune | 978.43 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 93% | 251,786 | 6,138.9 | 4,946.9 – 7,888.4 | 2,666 Air Rune, 1,333 Mind Rune | 1,075.17 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 92% | 239,683 | 5,843.9 | 4,709.2 – 7,520.6 | 2,666 Air Rune, 1,333 Mind Rune | 917.59 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 92% | 321,315 | 7,834.1 | 6,313 – 10,082 | 2,667 Air Rune, 1,333 Mind Rune | 1,108.88 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Wand + Air Strike | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 92% |  |  | 5,338.4 – 8,513.4 | 0 Air Rune, 0 Mind Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Wand + Water Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 92% | 216,722 | 5,284 | 4,258 – 6,800.1 | 2,666 Water Rune, 1,333 Mind Rune | 890.33 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Wand + Air Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 93% |  |  | 4,134.8 – 6,594 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Water Wand + Air Strike | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.2 | 4% / 91% | 213,096 | 5,195.6 | 4,187 – 6,686.1 | 2,666 Air Rune, 1,333 Mind Rune | 880.47 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Wand + Earth Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 92% | 274,880 | 6,702 | 5,400.7 – 8,625 | 2,667 Earth Rune, 1,333 Mind Rune | 977.7 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Wand + Water Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 257,809 | 6,285.8 | 5,065.3 – 8,064.7 | 2,667 Water Rune, 1,333 Mind Rune | 916.98 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Wand + Air Strike | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 301,219 | 7,344.2 | 5,918.2 – 9,375.6 | 2,666 Air Rune, 1,333 Mind Rune | 1,069.56 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Wand + Air Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 93% |  |  | 5,199.2 – 8,291.5 | 0 Air Rune, 0 Mind Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 268,789 | 6,553.5 | 5,281 – 8,433.9 | 2,667 Air Rune, 1,333 Mind Rune | 946.38 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 312,755 | 7,625.4 | 6,144.8 – 9,780.9 | 2,667 Air Rune, 1,333 Mind Rune | 1,145.41 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Wand + Air Strike | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 4% / 92% | 321,782 | 7,845.5 | 6,322.4 – 10,096.4 | 2,666 Air Rune, 1,333 Mind Rune | 1,101.37 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Wand + Air Strike | 0 | 0 – 0.012 | 0 – 0.016 | — | 3% / 92% |  |  | 4,458.1 – 7,109.4 | 0 Air Rune, 0 Mind Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Wand + Air Strike | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 282,488 | 6,887.5 | 5,550.2 – 8,863.7 | 2,666 Air Rune, 1,333 Mind Rune | 925.71 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Wand + Air Strike | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 92% |  |  | 5,417.7 – 8,640 | 0 Air Rune, 0 Mind Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 292,156 | 7,123.2 | 5,740.1 – 9,158.1 | 2,667 Air Rune, 1,333 Mind Rune | 968.1 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Wand + Air Strike | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 92% | 270,556 | 6,596.6 | 5,315.7 – 8,489.3 | 2,666 Air Rune, 1,333 Mind Rune | 946.22 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 350,670 | 8,549.9 | 6,889.7 – 11,003.1 | 2,667 Air Rune, 1,333 Mind Rune | 1,133.01 | Windy Plains |
| Black Dragon | 85 | Focused | Water Wand + Water Strike | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 292,346 | 7,127.8 | 5,743.8 – 9,131.6 | 2,667 Water Rune, 1,333 Mind Rune | 944.57 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 351,821 | 8,577.9 | 6,912.3 – 10,989.3 | 2,667 Air Rune, 1,333 Mind Rune | 1,178.98 | Windy Plains |
| Blood Imp | 86 | Focused | Water Wand + Air Strike | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 92% | 275,476 | 6,716.5 | 5,412.5 – 8,643.6 | 2,666 Air Rune, 1,333 Mind Rune | 1,064.22 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Wand + Water Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 293,411 | 7,153.8 | 5,764.8 – 9,206.5 | 2,667 Water Rune, 1,333 Mind Rune | 940.66 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Wand + Water Strike | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 92% | 291,104 | 7,097.6 | 5,719.5 – 9,134 | 2,666 Water Rune, 1,333 Mind Rune | 933.27 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Wand + Air Strike | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 92% | 310,237 | 7,564.1 | 6,095.4 – 9,734.3 | 2,666 Air Rune, 1,333 Mind Rune | 1,031.31 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Wand + Water Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 299,553 | 7,303.6 | 5,885.4 – 9,348.6 | 2,667 Water Rune, 1,333 Mind Rune | 950.04 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Wand + Earth Strike | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.1 | 3% / 92% | 315,544 | 7,693.4 | 6,199.7 – 9,900.8 | 2,666 Earth Rune, 1,333 Mind Rune | 1,005.39 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Wand + Earth Strike | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.1 | 3% / 92% | 332,749 | 8,112.9 | 6,537.8 – 10,440.6 | 2,666 Earth Rune, 1,333 Mind Rune | 1,044.1 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 320,648 | 7,817.9 | 6,299.9 – 10,002.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,020.08 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 321,190 | 7,831.1 | 6,310.5 – 10,078.1 | 2,667 Earth Rune, 1,333 Mind Rune | 1,015.55 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 309,976 | 7,557.7 | 6,090.2 – 9,692.1 | 2,667 Earth Rune, 1,333 Mind Rune | 955.2 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Wand + Water Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 289,832 | 7,066.6 | 5,694.4 – 9,019.6 | 2,667 Water Rune, 1,333 Mind Rune | 920.63 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Wand + Earth Strike | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 322,044 | 7,851.9 | 6,327.3 – 10,104.9 | 2,667 Earth Rune, 1,333 Mind Rune | 985.03 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Wand + Earth Strike | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 3% / 92% | 345,162 | 8,415.6 | 6,781.7 – 10,830.1 | 2,666 Earth Rune, 1,333 Mind Rune | 1,052.61 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 282,086 | 6,877.7 | 5,542.2 – 8,821 | 2,667 Earth Rune, 1,333 Mind Rune | 962.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Wand + Earth Strike | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 2% / 92% | 348,185 | 8,489.3 | 6,841 – 10,925.1 | 2,666 Earth Rune, 1,333 Mind Rune | 1,055.57 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 414,251 | 10,100.1 | 8,138.9 – 12,913 | 2,667 Air Rune, 1,333 Mind Rune | 1,179.24 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Wand + Air Strike | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 93% |  |  | 5,012.8 – 7,994.4 | 0 Air Rune, 0 Mind Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Wand + Air Strike | 0 | 0 – 0.005 | 0 – 0.006 | — | 1% / 92% |  |  | 5,502.8 – 8,775.7 | 0 Air Rune, 0 Mind Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 278,134 | 6,781.3 | 5,464.6 – 8,670 | 2,667 Air Rune, 1,333 Mind Rune | 911.44 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 243,064 | 5,926.3 | 4,775.6 – 7,622.3 | 2,667 Air Rune, 1,333 Mind Rune | 925.52 | Storm Valley |
| Storm Fang | 92 | Focused | Water Wand + Air Strike | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 3% / 92% | 337,882 | 8,238.1 | 6,638.6 – 10,601.7 | 2,666 Air Rune, 1,333 Mind Rune | 1,121.41 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 315,038 | 7,681.1 | 6,189.6 – 9,822.2 | 2,667 Air Rune, 1,333 Mind Rune | 1,047.27 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Wand + Air Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 370,064 | 9,022.7 | 7,270.8 – 11,536.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,049.08 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Wand + Air Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 92% | 299,446 | 7,300.9 | 5,883.4 – 9,395.8 | 2,666 Air Rune, 1,333 Mind Rune | 847.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Wand + Air Strike | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 3% / 92% | 301,388 | 7,348.3 | 5,921.6 – 9,456.6 | 2,666 Air Rune, 1,333 Mind Rune | 1,026.51 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Wand + Water Strike | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 5,317.5 – 8,480.2 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Wand + Water Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 1% / 93% |  |  | 5,283.3 – 8,425.6 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Wand + Air Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 368,119 | 8,975.3 | 7,232.6 – 11,536.5 | 2,667 Air Rune, 1,333 Mind Rune | 1,043.57 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Wand + Earth Strike | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 92% | 271,724 | 6,625 | 5,338.7 – 8,526 | 2,667 Earth Rune, 1,333 Mind Rune | 897.53 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Wand + Water Strike | 0 | 0 – 0.011 | 0 – 0.015 | — | 3% / 92% |  |  | 5,263 – 8,392.9 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Wand + Water Strike | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 5,358.8 – 8,546.1 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Wand + Water Strike | 0 | 0 – 0.005 | 0 – 0.007 | — | 1% / 93% |  |  | 4,272.4 – 6,813.4 | 0 Water Rune, 0 Mind Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Wand + Earth Strike | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 92% | 348,309 | 8,492.3 | 6,843.4 – 10,929 | 2,666 Earth Rune, 1,333 Mind Rune | 1,059.07 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 93% | 350,864 | 8,554.6 | 6,893.5 – 10,992 | 2,667 Earth Rune, 1,333 Mind Rune | 1,066.84 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Wand + Earth Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 282,194 | 6,880.3 | 5,544.3 – 8,793.6 | 2,667 Earth Rune, 1,333 Mind Rune | 1,021.03 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Wand + Earth Strike | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 305,300 | 7,443.7 | 5,998.3 – 9,561.4 | 2,667 Earth Rune, 1,333 Mind Rune | 925.56 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Wand + Earth Strike | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 184,757 | 4,504.6 | 3,630 – 5,768.4 | 2,667 Earth Rune, 1,333 Mind Rune | 639.73 | Kraken's Domain (dungeon) |

### Mốc 20

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Air Staff + Air Bolt | 0.895 | 0.87 – 1.016 | 0.693 – 1.862 | 402.6 | 86% / 17% | 55 | 0.7 | 0.6 – 1 | 1,930 Air Rune, 643 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Air Staff + Air Bolt | 0.814 | 0.791 – 0.923 | 0.638 – 1.512 | 366.2 | 8% / 23% | 363 | 4.7 | 3.6 – 6.6 | 2,051 Air Rune, 684 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Air Staff + Air Bolt | 0.871 | 0.85 – 0.995 | 0.676 – 1.833 | 392.1 | 8% / 11% | 125 | 1.6 | 1.2 – 2.3 | 1,965 Air Rune, 655 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Air Staff + Air Bolt | 1.359 | 1.328 – 1.507 | 1.101 – 2.031 | 305.8 | 79% / 24% | 371 | 4.8 | 3.8 – 6.6 | 2,253 Air Rune, 751 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Air Staff + Air Bolt | 1.139 | 1.116 – 1.242 | 0.928 – 1.582 | 256.2 | 69% / 35% | 936 | 12.2 | 9.5 – 16.1 | 2,418 Air Rune, 806 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Air Staff + Air Bolt | 1.549 | 1.512 – 1.701 | 1.254 – 2.137 | 278.8 | 79% / 31% | 771 | 10.1 | 7.8 – 13.3 | 2,342 Air Rune, 781 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Air Staff + Air Bolt | 1.246 | 1.23 – 1.344 | 1.036 – 1.729 | 186.9 | 62% / 21% | 1,290 | 16.8 | 13.2 – 22 | 2,649 Air Rune, 883 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Air Staff + Air Bolt | 1.513 | 1.479 – 1.66 | 1.227 – 2.151 | 272.4 | 7% / 45% | 3,474 | 45.3 | 35.3 – 60 | 2,364 Air Rune, 788 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Air Staff + Air Bolt | 1.599 | 1.575 – 1.723 | 1.326 – 2.102 | 205.6 | 72% / 41% | 2,206 | 28.8 | 22.7 – 37.6 | 2,587 Air Rune, 862 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Air Staff + Air Bolt | 0.49 | 0.485 – 0.523 | 0.406 – 0.608 | 73.5 | 26% / 69% | 11,090 | 144.8 | 115.8 – 188.7 | 3,028 Air Rune, 1,009 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Air Staff + Air Bolt | 1.456 | 1.432 – 1.519 | 1.203 – 1.712 | 81.9 | 62% / 6% | 6,287 | 82.1 | 65.3 – 106.8 | 3,000 Air Rune, 1,000 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Air Staff + Air Bolt | 1.347 | 1.329 – 1.441 | 1.124 – 1.728 | 151.6 | 55% / 52% | 5,588 | 72.9 | 57.5 – 94.7 | 2,767 Air Rune, 922 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Air Staff + Air Bolt | 0.721 | 0.718 – 0.77 | 0.598 – 0.917 | 92.7 | 31% / 4% | 6,718 | 87.7 | 69.5 – 113.2 | 2,963 Air Rune, 988 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Air Staff + Air Bolt | 0.536 | 0.531 – 0.564 | 0.444 – 0.631 | 37.1 | 23% / 52% | 14,765 | 192.7 | 154.7 – 252.8 | 3,149 Air Rune, 1,050 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Air Staff + Air Bolt | 0.352 | 0.351 – 0.375 | 0.292 – 0.425 | 31.7 | 15% / 8% | 39,972 | 521.8 | 419.5 – 684.1 | 3,167 Air Rune, 1,056 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Air Staff + Air Bolt | 0.228 | 0.227 – 0.241 | 0.188 – 0.272 | 14.6 | 9% / 8% | 62,433 | 814.9 | 658.9 – 1,069.8 | 3,224 Air Rune, 1,075 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Air Staff + Air Bolt | 1.341 | 1.326 – 1.418 | 1.109 – 1.615 | 80.4 | 47% / 68% | 16,101 | 210.2 | 167.5 – 273.9 | 3,004 Air Rune, 1,001 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Air Staff + Air Bolt | 0.761 | 0.754 – 0.808 | 0.633 – 0.935 | 68.5 | 29% / 72% | 31,181 | 407 | 326.7 – 529.4 | 3,044 Air Rune, 1,015 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Air Staff + Air Bolt | 0.224 | 0.221 – 0.234 | 0.182 – 0.261 | 6.7 | 13% / 68% | 29,712 | 387.8 | 313 – 507.2 | 3,250 Air Rune, 1,083 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Air Staff + Air Bolt | 0.166 | 0.165 – 0.175 | 0.137 – 0.196 | 7.9 | 7% / 83% | 75,389 | 984 | 794.4 – 1,285.8 | 3,246 Air Rune, 1,082 Chaos Rune | 0.15 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Air Staff + Air Bolt | 0.374 | 0.371 – 0.394 | 0.31 – 0.443 | 18.7 | 13% / 67% | 32,699 | 426.8 | 345.4 – 559.9 | 3,210 Air Rune, 1,070 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Air Staff + Air Bolt | 0.365 | 0.363 – 0.386 | 0.302 – 0.437 | 23.4 | 13% / 67% | 40,250 | 525.4 | 423.7 – 687.7 | 3,194 Air Rune, 1,065 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Air Staff + Air Bolt | 0.164 | 0.163 – 0.173 | 0.135 – 0.194 | 12.3 | 7% / 84% | 52,963 | 691.3 | 558.7 – 902.8 | 3,232 Air Rune, 1,077 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Air Staff + Air Bolt | 0.196 | 0.194 – 0.205 | 0.161 – 0.23 | 7.7 | 8% / 86% | 93,109 | 1,215.3 | 981.1 – 1,583.6 | 3,247 Air Rune, 1,082 Chaos Rune | 52.52 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Air Staff + Air Bolt | 0.163 | 0.161 – 0.17 | 0.133 – 0.19 | 6.1 | 6% / 86% | 65,137 | 850.2 | 686.1 – 1,108.5 | 3,252 Air Rune, 1,084 Chaos Rune | 55.21 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Air Staff + Air Bolt | 0.328 | 0.327 – 0.348 | 0.271 – 0.394 | 21.1 | 11% / 73% | 46,100 | 601.7 | 486.3 – 788.5 | 3,202 Air Rune, 1,068 Chaos Rune | 10.42 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Air Staff + Air Bolt | 0.525 | 0.521 – 0.551 | 0.432 – 0.615 | 18.9 | 18% / 78% | 43,349 | 565.8 | 458 – 742.1 | 3,210 Air Rune, 1,070 Chaos Rune | 0.11 | Murkwoods |
| Treant | 36 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.337 | 0 – 0.446 | — | 14% / 86% |  |  | 377.3 – 611.2 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Air Staff + Air Bolt | 0.4 | 0.396 – 0.419 | 0.328 – 0.47 | 13.3 | 14% / 81% | 86,444 | 1,128.3 | 912.1 – 1,479.8 | 3,228 Air Rune, 1,076 Chaos Rune | 70.17 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Air Staff + Air Bolt | 0.717 | 0.71 – 0.753 | 0.591 – 0.836 | 28.1 | 25% / 8% | 56,792 | 741.3 | 596.5 – 969.6 | 3,179 Air Rune, 1,060 Chaos Rune | 58.82 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Air Staff + Air Bolt | 0.546 | 0.54 – 0.572 | 0.449 – 0.64 | 16.4 | 19% / 79% | 64,458 | 841.4 | 680.6 – 1,104.8 | 3,218 Air Rune, 1,073 Chaos Rune | 131.51 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Air Staff + Air Bolt | 0.126 | 0.131 – 0.145 | 0.109 – 0.218 | 3.8 | 9% / 76% | 55,285 | 721.6 | 581.1 – 943.6 | 3,260 Air Rune, 1,087 Chaos Rune | 36.14 | Misty Thicket |
| Siltspinner | 42 | Empowered | Air Staff + Air Bolt | 0.144 | 0.142 – 0.15 | 0.117 – 0.168 | 4 | 6% / 87% | 97,881 | 1,277.6 | 1,030.5 – 1,665 | 3,259 Air Rune, 1,086 Chaos Rune | 255.37 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Air Staff + Air Bolt | 0.348 | 0.344 – 0.363 | 0.284 – 0.406 | 10.4 | 12% / 82% | 81,322 | 1,061.5 | 857.6 – 1,386.8 | 3,238 Air Rune, 1,079 Chaos Rune | 147.1 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Air Staff + Air Bolt | 0.233 | 0.23 – 0.243 | 0.191 – 0.272 | 7.8 | 9% / 77% | 53,796 | 702.2 | 566.9 – 918 | 3,247 Air Rune, 1,082 Chaos Rune | 47.28 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Air Staff + Air Bolt | 0.141 | 0.139 – 0.147 | 0.115 – 0.166 | 4.9 | 6% / 87% | 68,380 | 892.5 | 720 – 1,163.8 | 3,256 Air Rune, 1,086 Chaos Rune | 69.76 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Air Staff + Air Bolt | 0.408 | 0.403 – 0.425 | 0.334 – 0.476 | 11.5 | 14% / 81% | 53,914 | 703.7 | 568.8 – 920.7 | 3,234 Air Rune, 1,078 Chaos Rune | 18.39 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Air Staff + Air Bolt | 0.129 | 0.127 – 0.135 | 0.105 – 0.15 | 3.9 | 5% / 88% | 75,114 | 980.4 | 790.8 – 1,277.6 | 3,260 Air Rune, 1,087 Chaos Rune | 110.75 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Air Staff + Air Bolt | 0.162 | 0.16 – 0.169 | 0.132 – 0.189 | 4.4 | 6% / 8% | 108,786 | 1,420 | 1,145.4 – 1,857.6 | 3,258 Air Rune, 1,086 Chaos Rune | 227.01 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Air Staff + Air Bolt | 0.059 | 0.057 – 0.061 | 0.048 – 0.068 | 0.6 | 4% / 9% | 91,409 | 1,193.1 | 961.6 – 1,543.2 | 3,271 Air Rune, 1,090 Chaos Rune | 217.57 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Air Staff + Air Bolt | 0.09 | 0.089 – 0.094 | 0.073 – 0.105 | 1.5 | 5% / 89% | 101,834 | 1,329.2 | 1,071.5 – 1,719.6 | 3,268 Air Rune, 1,089 Chaos Rune | 243.3 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Air Staff + Air Bolt | 0.44 | 0.434 – 0.46 | 0.361 – 0.515 | 14.1 | 13% / 82% | 77,601 | 1,012.9 | 818.9 – 1,323 | 3,226 Air Rune, 1,075 Chaos Rune | 150.47 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Air Staff + Air Bolt | 0.141 | 0.139 – 0.147 | 0.114 – 0.163 | 3.5 | 6% / 88% | 109,961 | 1,435.3 | 1,157.5 – 1,869.8 | 3,261 Air Rune, 1,087 Chaos Rune | 298.19 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Air Staff + Air Bolt | 0.084 | 0.087 – 0.096 | 0.072 – 0.14 | 3 | 5% / 88% | 116,615 | 1,522.1 | 1,225.8 – 1,981.1 | 3,263 Air Rune, 1,088 Chaos Rune | 297.87 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Air Staff + Air Bolt | 0.172 | 0.17 – 0.18 | 0.141 – 0.202 | 4.4 | 7% / 8% | 61,955 | 808.7 | 652.3 – 1,057.9 | 3,258 Air Rune, 1,086 Chaos Rune | 84.25 | Toxic Bog |
| Oak Treant | 46 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.813 | 0 – 1.075 | — | 3% / 82% |  |  | 488 – 803.3 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Air Staff + Air Bolt | 0.115 | 0.113 – 0.12 | 0.093 – 0.134 | 2.7 | 5% / 88% | 70,696 | 922.8 | 744.1 – 1,201.5 | 3,264 Air Rune, 1,088 Chaos Rune | 79.67 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Air Staff + Air Bolt | 0.542 | 0.535 – 0.566 | 0.443 – 0.631 | 12.8 | 2% / 82% | 79,653 | 1,039.7 | 840.3 – 1,357.9 | 3,230 Air Rune, 1,077 Chaos Rune | 207.53 | Silted Oasis |
| Sailfish | 48 | Empowered | Air Staff + Air Bolt | 0.196 | 0.203 – 0.226 | 0.169 – 0.354 | 6.3 | 12% / 83% | 104,605 | 1,365.4 | 1,100.9 – 1,782.7 | 3,252 Air Rune, 1,084 Chaos Rune | 255.31 | Crescent Lake |
| Plaguewing | 50 | Empowered | Air Staff + Air Bolt | 0.084 | 0.083 – 0.087 | 0.068 – 0.097 | 1.8 | 4% / 9% | 113,032 | 1,475.4 | 1,189.4 – 1,906.3 | 3,267 Air Rune, 1,089 Chaos Rune | 286.29 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Air Staff + Air Bolt | 0.192 | 0.199 – 0.22 | 0.166 – 0.335 | 4.7 | 11% / 84% | 75,772 | 989 | 796.8 – 1,291.2 | 3,257 Air Rune, 1,086 Chaos Rune | 141.74 | Misty Thicket |
| Wolf | 50 | Empowered | Air Staff + Air Bolt | 0.311 | 0.307 – 0.325 | 0.254 – 0.363 | 7.8 | 11% / 84% | 78,200 | 1,020.7 | 824 – 1,333.6 | 3,247 Air Rune, 1,082 Chaos Rune | 120.27 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Air Staff + Air Bolt | 0.179 | 0.186 – 0.206 | 0.155 – 0.313 | 4.9 | 1% / 84% | 121,816 | 1,590 | 1,281.1 – 2,073.9 | 3,256 Air Rune, 1,086 Chaos Rune | 334.27 | Crescent Lake |
| Wyvern | 51 | Empowered | Air Staff + Air Bolt | 0.371 | 0.366 – 0.387 | 0.302 – 0.432 | 5.1 | 14% / 85% | 87,736 | 1,145.2 | 923.9 – 1,493.5 | 3,256 Air Rune, 1,085 Chaos Rune | 192.6 | Dragon's Pass |
| Harpy | 52 | Empowered | Air Staff + Air Bolt | 0.098 | 0.096 – 0.102 | 0.079 – 0.114 | 1.9 | 4% / 89% | 120,143 | 1,568.2 | 1,264.3 – 2,028.1 | 3,266 Air Rune, 1,089 Chaos Rune | 299.29 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Air Staff + Air Bolt | 0.054 | 0.053 – 0.057 | 0.044 – 0.063 | 1.8 | 2% / 89% | 156,782 | 2,046.4 | 1,649.7 – 2,644.2 | 3,267 Air Rune, 1,089 Chaos Rune | 454.89 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Air Staff + Air Bolt | 0.272 | 0.269 – 0.284 | 0.222 – 0.317 | 5.3 | 1% / 85% | 89,369 | 1,166.5 | 941.2 – 1,521.5 | 3,255 Air Rune, 1,085 Chaos Rune | 179.17 | Murkwoods |
| Sea Pelican | 53 | Empowered | Air Staff + Air Bolt | 0.125 | 0.123 – 0.131 | 0.102 – 0.146 | 2.8 | 5% / 84% | 115,293 | 1,504.9 | 1,213.5 – 1,964.3 | 3,263 Air Rune, 1,088 Chaos Rune | 339.64 | Sea Cliffside |
| Culfish | 54 | Empowered | Air Staff + Air Bolt | 0.093 | 0.096 – 0.107 | 0.081 – 0.16 | 2.4 | 6% / 82% | 117,444 | 1,533 | 1,234.6 – 2,001.3 | 3,265 Air Rune, 1,088 Chaos Rune | 323.88 | Crescent Lake |
| Gas Ball | 54 | Empowered | Air Staff + Air Bolt | 0.094 | 0.093 – 0.098 | 0.077 – 0.11 | 4.2 | 4% / 84% | 140,514 | 1,834.1 | 1,479.4 – 2,394.5 | 3,259 Air Rune, 1,086 Chaos Rune | 407.11 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.227 | 0 – 0.301 | — | 1% / 82% |  |  | 735.7 – 1,220.8 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Air Staff + Air Bolt | 0.255 | 0.252 – 0.267 | 0.208 – 0.297 | 4.9 | 9% / 85% | 115,108 | 1,502.5 | 1,212.1 – 1,959.7 | 3,256 Air Rune, 1,086 Chaos Rune | 307.5 | Towering Divide |
| Green Dragon | 55 | Empowered | Air Staff + Air Bolt | 0.057 | 0.056 – 0.06 | 0.047 – 0.067 | 0.7 | 3% / 91% | 147,726 | 1,928.2 | 1,554.1 – 2,493.9 | 3,270 Air Rune, 1,090 Chaos Rune | 446.55 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Air Staff + Air Bolt | 0.119 | 0.118 – 0.124 | 0.097 – 0.139 | 2.1 | 5% / 83% | 82,163 | 1,072.5 | 864.6 – 1,400.2 | 3,266 Air Rune, 1,089 Chaos Rune | 188.16 | Murkwoods |
| SeaGullwing | 56 | Empowered | Air Staff + Air Bolt | 0.055 | 0.054 – 0.058 | 0.045 – 0.064 | 1 | 3% / 9% | 154,881 | 2,021.6 | 1,629.5 – 2,613.9 | 3,269 Air Rune, 1,090 Chaos Rune | 471.01 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Air Staff + Air Bolt | 0.238 | 0.247 – 0.273 | 0.205 – 0.425 | 5.5 | 15% / 85% | 114,454 | 1,493.9 | 1,204 – 1,946.4 | 3,254 Air Rune, 1,085 Chaos Rune | 327.74 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Air Staff + Air Bolt | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 1 | 4% / 9% | 140,074 | 1,828.3 | 1,473.7 – 2,364.1 | 3,269 Air Rune, 1,090 Chaos Rune | 425.96 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.416 | 0 – 0.549 | — | 19% / 86% |  |  | 1,415.7 – 2,306.3 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Air Staff + Air Bolt | 0.115 | 0.112 – 0.119 | 0.093 – 0.133 | 1.3 | 5% / 83% | 127,934 | 1,669.9 | 1,346 – 2,179.8 | 3,268 Air Rune, 1,090 Chaos Rune | 394.31 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Air Staff + Air Bolt | 0.337 | 0.331 – 0.351 | 0.274 – 0.39 | 5 | 12% / 87% | 97,667 | 1,274.8 | 1,028.5 – 1,662.4 | 3,256 Air Rune, 1,085 Chaos Rune | 260.59 | Desert Plains |
| Stone Elemental | 60 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.132 | 0 – 0.174 | — | 7% / 91% |  |  | 1,146.6 – 1,826.2 | 0 Air Rune, 0 Chaos Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.33 | 0 – 0.437 | — | 13% / 86% |  |  | 1,229.3 – 2,012.9 | 0 Air Rune, 0 Chaos Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.107 | 0 – 0.141 | — | 7% / 86% |  |  | 1,467.5 – 2,434.6 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Air Staff + Air Bolt | 0.235 | 0.243 – 0.263 | 0.202 – 0.349 | 3.5 | 13% / 86% | 146,327 | 1,910 | 1,538.6 – 2,486.9 | 3,261 Air Rune, 1,087 Chaos Rune | 450.71 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Air Staff + Air Bolt | 0.07 | 0.072 – 0.078 | 0.06 – 0.102 | 1 | 4% / 85% | 147,416 | 1,924.2 | 1,550.5 – 2,511.3 | 3,269 Air Rune, 1,090 Chaos Rune | 456.29 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Air Staff + Air Bolt | 0.049 | 0.05 – 0.054 | 0.042 – 0.069 | 0.7 | 3% / 91% | 140,854 | 1,838.5 | 1,481.5 – 2,377.8 | 3,270 Air Rune, 1,090 Chaos Rune | 437.14 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Air Staff + Air Bolt | 0.093 | 0.092 – 0.097 | 0.076 – 0.108 | 1.4 | 4% / 85% | 135,682 | 1,771 | 1,427.6 – 2,308.6 | 3,268 Air Rune, 1,089 Chaos Rune | 420.44 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Air Staff + Air Bolt | 0.1 | 0.098 – 0.104 | 0.082 – 0.117 | 0.8 | 6% / 89% | 122,523 | 1,599.3 | 1,289 – 2,077.3 | 3,270 Air Rune, 1,090 Chaos Rune | 347.19 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Air Staff + Air Bolt | 0.146 | 0.143 – 0.152 | 0.118 – 0.169 | 1.9 | 6% / 88% | 170,657 | 2,227.6 | 1,795.8 – 2,898.8 | 3,266 Air Rune, 1,089 Chaos Rune | 527.15 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Air Staff + Air Bolt | 0.072 | 0.075 – 0.081 | 0.062 – 0.106 | 1 | 4% / 85% | 152,522 | 1,990.8 | 1,604.1 – 2,591.8 | 3,269 Air Rune, 1,090 Chaos Rune | 473.12 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Air Staff + Air Bolt | 0.18 | 0.177 – 0.188 | 0.146 – 0.209 | 2.7 | 7% / 87% | 152,502 | 1,990.6 | 1,605 – 2,591.8 | 3,264 Air Rune, 1,088 Chaos Rune | 461.02 | Towering Divide |
| Blue Dragon | 65 | Empowered | Air Staff + Air Bolt | 0.039 | 0.039 – 0.041 | 0.032 – 0.046 | 0.4 | 2% / 92% | 182,912 | 2,387.5 | 1,924.1 – 3,072.3 | 3,271 Air Rune, 1,090 Chaos Rune | 567.94 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Air Staff + Air Bolt | 0.05 | 0.049 – 0.052 | 0.04 – 0.058 | 0.6 | 2% / 91% | 188,603 | 2,461.8 | 1,984.1 – 3,167.8 | 3,271 Air Rune, 1,090 Chaos Rune | 584.41 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.061 | 0 – 0.081 | — | 4% / 92% |  |  | 1,803.5 – 2,874.9 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Air Staff + Air Bolt | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.6 | 2% / 91% | 178,239 | 2,326.5 | 1,875 – 2,993.8 | 3,271 Air Rune, 1,090 Chaos Rune | 553.97 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Air Staff + Air Bolt | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 0.6 | 3% / 91% | 188,869 | 2,465.3 | 1,986.8 – 3,172.3 | 3,271 Air Rune, 1,090 Chaos Rune | 578.21 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Air Staff + Air Bolt | 0.115 | 0.113 – 0.12 | 0.093 – 0.133 | 1.3 | 5% / 88% | 157,776 | 2,059.4 | 1,660 – 2,678.8 | 3,268 Air Rune, 1,090 Chaos Rune | 488.74 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Air Staff + Air Bolt | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 0.9 | 4% / 86% | 134,154 | 1,751.1 | 1,411.3 – 2,277.1 | 3,270 Air Rune, 1,090 Chaos Rune | 415.07 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Air Staff + Air Bolt | 0.111 | 0.108 – 0.115 | 0.09 – 0.129 | 1.2 | 5% / 89% | 191,652 | 2,501.6 | 2,016.4 – 3,253.7 | 3,269 Air Rune, 1,090 Chaos Rune | 594.49 | Desert Plains |
| Sea Drake | 70 | Empowered | Air Staff + Air Bolt | 0.068 | 0.066 – 0.07 | 0.055 – 0.079 | 0.5 | 3% / 88% | 175,692 | 2,293.3 | 1,848.2 – 2,981.4 | 3,271 Air Rune, 1,090 Chaos Rune | 544.78 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.228 | 0 – 0.299 | — | 14% / 89% |  |  | 1,561.4 – 2,511.4 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Air Staff + Air Bolt | 0.235 | 0.23 – 0.243 | 0.191 – 0.273 | 2.5 | 11% / 88% | 161,397 | 2,106.7 | 1,698.6 – 2,742.7 | 3,264 Air Rune, 1,088 Chaos Rune | 500.55 | Glowing Depths |
| Glowsquid | 72 | Empowered | Air Staff + Air Bolt | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.7 | 4% / 87% | 146,321 | 1,909.9 | 1,539.3 – 2,483.4 | 3,270 Air Rune, 1,090 Chaos Rune | 453.24 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Air Staff + Air Bolt | 0.215 | 0.21 – 0.223 | 0.174 – 0.249 | 2.1 | 1% / 88% | 172,948 | 2,257.4 | 1,820 – 2,938 | 3,266 Air Rune, 1,089 Chaos Rune | 537.64 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Air Staff + Air Bolt | 0.067 | 0.066 – 0.069 | 0.054 – 0.078 | 0.6 | 4% / 87% | 148,028 | 1,932.2 | 1,557.2 – 2,512.1 | 3,271 Air Rune, 1,090 Chaos Rune | 458.5 | Glowing Depths |
| Sand Drake | 73 | Empowered | Air Staff + Air Bolt | 0.204 | 0.201 – 0.213 | 0.166 – 0.237 | 2 | 8% / 89% | 219,701 | 2,867.7 | 2,311.9 – 3,724.3 | 3,266 Air Rune, 1,089 Chaos Rune | 671.02 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Air Staff + Air Bolt | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 0.4 | 3% / 87% | 151,131 | 1,972.7 | 1,589.8 – 2,564.5 | 3,271 Air Rune, 1,090 Chaos Rune | 469.47 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.127 | 0 – 0.167 | — | 12% / 9% |  |  | 1,401.9 – 2,244.6 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Air Staff + Air Bolt | 0.052 | 0.051 – 0.054 | 0.042 – 0.061 | 0.5 | 2% / 88% | 181,010 | 2,362.7 | 1,904.1 – 3,071.6 | 3,271 Air Rune, 1,090 Chaos Rune | 556.77 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Air Staff + Air Bolt | 0.03 | 0.03 – 0.032 | 0.025 – 0.035 | 0.1 | 2% / 89% | 156,829 | 2,047 | 1,649.6 – 2,649.1 | 3,272 Air Rune, 1,091 Chaos Rune | 486.78 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Air Staff + Air Bolt | 0.025 | 0.024 – 0.025 | 0.02 – 0.029 | 0.2 | 2% / 92% | 215,208 | 2,809.1 | 2,263.7 – 3,615 | 3,272 Air Rune, 1,091 Chaos Rune | 654.01 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Air Staff + Air Bolt | 0.031 | 0.03 – 0.032 | 0.025 – 0.035 | 0.3 | 2% / 92% | 221,567 | 2,892.1 | 2,330.7 – 3,721.7 | 3,272 Air Rune, 1,090 Chaos Rune | 683.46 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Air Staff + Air Bolt | 0.038 | 0.039 – 0.042 | 0.033 – 0.052 | 0.4 | 2% / 89% | 200,305 | 2,614.5 | 2,106.8 – 3,398.6 | 3,272 Air Rune, 1,090 Chaos Rune | 602.59 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Air Staff + Air Bolt | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.3 | 2% / 88% | 268,463 | 3,504.2 | 2,823.9 – 4,555 | 3,272 Air Rune, 1,091 Chaos Rune | 770.43 | Windy Plains |
| Baby Wurm | 79 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.174 | 0 – 0.229 | — | 12% / 9% |  |  | 2,401 – 3,854.6 | 0 Air Rune, 0 Chaos Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Air Staff + Air Bolt | 0.035 | 0.036 – 0.039 | 0.03 – 0.046 | 0.3 | 3% / 88% | 181,243 | 2,365.7 | 1,906.4 – 3,075.2 | 3,272 Air Rune, 1,090 Chaos Rune | 557.03 | Dreary Barrens |
| Nightwing | 79 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.053 | 0 – 0.07 | — | 4% / 92% |  |  | 1,955.5 – 3,117.7 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Air Staff + Air Bolt | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 1.1 | 5% / 89% | 178,058 | 2,324.1 | 1,873.3 – 3,005.9 | 3,269 Air Rune, 1,090 Chaos Rune | 549.54 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Air Staff + Air Bolt | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.2 | 2% / 89% | 231,635 | 3,023.5 | 2,436.5 – 3,921.9 | 3,272 Air Rune, 1,091 Chaos Rune | 673.84 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Air Staff + Air Bolt | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.1 | 2% / 92% | 228,435 | 2,981.7 | 2,402.8 – 3,837.2 | 3,272 Air Rune, 1,091 Chaos Rune | 658.65 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Air Staff + Air Bolt | 0.141 | 0.138 – 0.146 | 0.114 – 0.164 | 0.8 | 7% / 93% | 256,016 | 3,341.7 | 2,693.3 – 4,299.9 | 3,270 Air Rune, 1,090 Chaos Rune | 749.69 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.052 | 0 – 0.068 | — | 4% / 92% |  |  | 2,462.6 – 3,926.1 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Air Staff + Air Bolt | 0.035 | 0.036 – 0.038 | 0.03 – 0.044 | 0.2 | 2% / 89% | 109,647 | 1,431.2 | 1,153.3 – 1,853.5 | 3,272 Air Rune, 1,091 Chaos Rune | 300.24 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Air Staff + Air Bolt | 0.028 | 0.027 – 0.029 | 0.023 – 0.033 | 0.2 | 2% / 92% | 277,736 | 3,625.2 | 2,921.4 – 4,665.2 | 3,272 Air Rune, 1,091 Chaos Rune | 813.13 | Windy Plains |
| Elder Vampire | 82 | Empowered | Air Staff + Air Bolt | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.7 | 5% / 89% | 270,480 | 3,530.5 | 2,845.4 – 4,566.3 | 3,270 Air Rune, 1,090 Chaos Rune | 777.74 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.194 | 0 – 0.254 | — | 11% / 9% |  |  | 2,016.2 – 3,225.9 | 0 Air Rune, 0 Chaos Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Air Staff + Air Bolt | 0.115 | 0.113 – 0.119 | 0.094 – 0.134 | 0.7 | 7% / 9% | 238,971 | 3,119.2 | 2,514 – 4,034.1 | 3,270 Air Rune, 1,090 Chaos Rune | 670.54 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.074 | 0 – 0.096 | — | 6% / 91% |  |  | 2,459.1 – 3,921.4 | 0 Air Rune, 0 Chaos Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Air Staff + Air Bolt | 0.022 | 0.022 – 0.024 | 0.019 – 0.026 | 0.1 | 2% / 9% | 249,662 | 3,258.8 | 2,626 – 4,217.2 | 3,272 Air Rune, 1,091 Chaos Rune | 698.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Air Staff + Air Bolt | 0.045 | 0.046 – 0.05 | 0.039 – 0.06 | 0.4 | 3% / 88% | 227,834 | 2,973.9 | 2,396.4 – 3,865.9 | 3,271 Air Rune, 1,090 Chaos Rune | 656.15 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Air Staff + Air Bolt | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.2 | 2% / 89% | 297,702 | 3,885.8 | 3,131.4 – 5,028.2 | 3,272 Air Rune, 1,091 Chaos Rune | 821.12 | Windy Plains |
| Black Dragon | 85 | Empowered | Air Staff + Air Bolt | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 93% | 261,092 | 3,408 | 2,746.3 – 4,385.8 | 3,272 Air Rune, 1,091 Chaos Rune | 713.02 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Air Staff + Air Bolt | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.1 | 2% / 93% | 313,784 | 4,095.8 | 3,300.6 – 5,270.9 | 3,272 Air Rune, 1,091 Chaos Rune | 875.49 | Windy Plains |
| Blood Imp | 86 | Empowered | Air Staff + Air Bolt | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.3 | 3% / 9% | 234,007 | 3,054.4 | 2,461.5 – 3,951.8 | 3,272 Air Rune, 1,090 Chaos Rune | 707.22 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Air Staff + Air Bolt | 0.026 | 0.025 – 0.026 | 0.021 – 0.03 | 0.1 | 2% / 89% | 249,957 | 3,262.6 | 2,629.2 – 4,221.9 | 3,272 Air Rune, 1,091 Chaos Rune | 685.16 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Air Staff + Air Bolt | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.4 | 6% / 9% | 248,198 | 3,239.7 | 2,610.9 – 4,191 | 3,271 Air Rune, 1,090 Chaos Rune | 685.13 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Air Staff + Air Bolt | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 0.3 | 3% / 9% | 264,494 | 3,452.4 | 2,782.2 – 4,466.9 | 3,272 Air Rune, 1,091 Chaos Rune | 745.57 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Air Staff + Air Bolt | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 1% / 93% | 268,587 | 3,505.8 | 2,825.1 – 4,511.7 | 3,272 Air Rune, 1,091 Chaos Rune | 722.89 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Air Staff + Air Bolt | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 0.2 | 3% / 9% | 269,801 | 3,521.7 | 2,838 – 4,556.8 | 3,272 Air Rune, 1,091 Chaos Rune | 740.85 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Air Staff + Air Bolt | 0.061 | 0.06 – 0.064 | 0.05 – 0.071 | 0.3 | 4% / 9% | 283,560 | 3,701.2 | 2,982.8 – 4,788.6 | 3,272 Air Rune, 1,090 Chaos Rune | 771.98 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Air Staff + Air Bolt | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 1% / 93% | 287,756 | 3,756 | 3,026.7 – 4,833.7 | 3,272 Air Rune, 1,091 Chaos Rune | 776.18 | Bloodlands |
| Blood Summoner | 90 | Empowered | Air Staff + Air Bolt | 0.026 | 0.025 – 0.026 | 0.021 – 0.03 | 0.1 | 2% / 9% | 275,657 | 3,598.1 | 2,899.5 – 4,656.1 | 3,272 Air Rune, 1,091 Chaos Rune | 747.74 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Air Staff + Air Bolt | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.1 | 2% / 92% | 277,819 | 3,626.3 | 2,922.2 – 4,666.7 | 3,272 Air Rune, 1,091 Chaos Rune | 734.33 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Air Staff + Air Bolt | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0 | 1% / 93% | 260,744 | 3,403.4 | 2,742.6 – 4,366.2 | 3,273 Air Rune, 1,091 Chaos Rune | 702.53 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Air Staff + Air Bolt | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.1 | 2% / 89% | 276,287 | 3,606.3 | 2,906.2 – 4,666.6 | 3,272 Air Rune, 1,091 Chaos Rune | 732.93 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Air Staff + Air Bolt | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.3 | 4% / 9% | 295,246 | 3,853.8 | 3,105.7 – 4,986.1 | 3,272 Air Rune, 1,091 Chaos Rune | 789.46 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Air Staff + Air Bolt | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.1 | 2% / 91% | 243,945 | 3,184.2 | 2,565.9 – 4,115.8 | 3,273 Air Rune, 1,091 Chaos Rune | 690.45 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Air Staff + Air Bolt | 0.098 | 0.096 – 0.101 | 0.079 – 0.114 | 0.5 | 7% / 9% | 297,652 | 3,885.2 | 3,131.1 – 5,025.8 | 3,271 Air Rune, 1,090 Chaos Rune | 792.37 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Air Staff + Air Bolt | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 1% / 93% | 373,064 | 4,869.5 | 3,924.1 – 6,266.6 | 3,272 Air Rune, 1,091 Chaos Rune | 932.94 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.103 | 0 – 0.135 | — | 8% / 91% |  |  | 2,315.2 – 3,692.1 | 0 Air Rune, 0 Chaos Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.069 | 0 – 0.091 | — | 6% / 91% |  |  | 2,535.4 – 4,042.6 | 0 Air Rune, 0 Chaos Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Air Staff + Air Bolt | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0 | 1% / 93% | 250,664 | 3,271.8 | 2,636.6 – 4,207.7 | 3,273 Air Rune, 1,091 Chaos Rune | 686.67 | Storm Valley |
| Storm Elemental | 92 | Empowered | Air Staff + Air Bolt | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.1 | 2% / 9% | 209,703 | 2,737.2 | 2,205.8 – 3,542 | 3,272 Air Rune, 1,091 Chaos Rune | 624.91 | Storm Valley |
| Storm Fang | 92 | Empowered | Air Staff + Air Bolt | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 0.3 | 3% / 91% | 290,307 | 3,789.3 | 3,053.7 – 4,889.2 | 3,272 Air Rune, 1,091 Chaos Rune | 815.37 | Storm Valley |
| Storm Lynx | 92 | Empowered | Air Staff + Air Bolt | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 1% / 93% | 283,674 | 3,702.7 | 2,983.8 – 4,763.2 | 3,272 Air Rune, 1,091 Chaos Rune | 784.22 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Air Staff + Air Bolt | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 1% / 93% | 333,318 | 4,350.7 | 3,506 – 5,599 | 3,272 Air Rune, 1,091 Chaos Rune | 830.83 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Air Staff + Air Bolt | 0.098 | 0.096 – 0.101 | 0.079 – 0.113 | 0.6 | 5% / 91% | 258,279 | 3,371.2 | 2,717 – 4,345 | 3,271 Air Rune, 1,090 Chaos Rune | 657.16 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Air Staff + Air Bolt | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.3 | 3% / 91% | 259,087 | 3,381.8 | 2,725.3 – 4,370.1 | 3,272 Air Rune, 1,091 Chaos Rune | 737 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.028 | 0 – 0.037 | — | 3% / 93% |  |  | 2,566.7 – 4,093 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.038 | 0 – 0.05 | — | 4% / 9% |  |  | 2,438.4 – 3,921.5 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Air Staff + Air Bolt | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.1 | 2% / 9% | 318,926 | 4,162.9 | 3,354.6 – 5,386.8 | 3,272 Air Rune, 1,091 Chaos Rune | 803.65 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Air Staff + Air Bolt | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.3 | 5% / 91% | 234,567 | 3,061.7 | 2,467.4 – 3,948.3 | 3,272 Air Rune, 1,091 Chaos Rune | 656.29 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.121 | 0 – 0.158 | — | 11% / 91% |  |  | 2,430 – 3,877.2 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.025 | 0 – 0.032 | — | 3% / 93% |  |  | 2,587.1 – 4,125.5 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Air Staff + Air Bolt | 0 | 0 – 0.034 | 0 – 0.045 | — | 3% / 9% |  |  | 1,976 – 3,176.6 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Air Staff + Air Bolt | 0.041 | 0.04 – 0.043 | 0.033 – 0.048 | 0.1 | 3% / 91% | 300,452 | 3,921.7 | 3,160.3 – 5,060.6 | 3,272 Air Rune, 1,091 Chaos Rune | 799.87 | Drowned Abyss |
| Drowned One | 95 | Empowered | Air Staff + Air Bolt | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 2% / 9% | 303,871 | 3,966.3 | 3,196.2 – 5,132.8 | 3,272 Air Rune, 1,091 Chaos Rune | 801.58 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Air Staff + Air Bolt | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.1 | 1% / 93% | 254,504 | 3,322 | 2,677 – 4,275.1 | 3,272 Air Rune, 1,091 Chaos Rune | 736.52 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Air Staff + Air Bolt | 0.022 | 0.022 – 0.023 | 0.018 – 0.025 | 0.1 | 2% / 9% | 264,863 | 3,457.2 | 2,785.9 – 4,473.9 | 3,272 Air Rune, 1,091 Chaos Rune | 696.61 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Air Staff + Air Bolt | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0 | 1% / 91% | 161,422 | 2,107 | 1,697.9 – 2,711.6 | 3,273 Air Rune, 1,091 Chaos Rune | 459.08 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Battlewand + Air Bolt | 0.685 | 0.66 – 0.784 | 0.521 – 1.254 | 440.2 | 85% / 15% | 47 | 0.6 | 0.5 – 0.8 | 2,205 Air Rune, 735 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Battlewand + Air Bolt | 0.614 | 0.599 – 0.701 | 0.477 – 1.045 | 394.6 | 78% / 21% | 314 | 4.1 | 3.1 – 5.7 | 2,391 Air Rune, 797 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Battlewand + Air Bolt | 0.652 | 0.632 – 0.749 | 0.499 – 1.24 | 419.1 | 77% / 1% | 108 | 1.4 | 1.1 – 2 | 2,291 Air Rune, 764 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Battlewand + Air Bolt | 1.052 | 1.018 – 1.162 | 0.842 – 1.438 | 338 | 8% / 22% | 320 | 4.2 | 3.2 – 5.8 | 2,622 Air Rune, 874 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Battlewand + Air Bolt | 0.811 | 0.793 – 0.885 | 0.66 – 1.127 | 260.6 | 67% / 32% | 843 | 11 | 8.6 – 14.5 | 2,937 Air Rune, 979 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Battlewand + Air Bolt | 1.052 | 1.028 – 1.152 | 0.853 – 1.448 | 270.4 | 73% / 28% | 707 | 9.2 | 7.2 – 12.2 | 2,897 Air Rune, 966 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Battlewand + Air Bolt | 0.853 | 0.84 – 0.916 | 0.71 – 1.122 | 182.8 | 54% / 19% | 1,175 | 15.3 | 12.1 – 20 | 3,255 Air Rune, 1,085 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Battlewand + Air Bolt | 0.936 | 0.92 – 1.013 | 0.768 – 1.278 | 240.7 | 55% / 4% | 3,289 | 42.9 | 33.4 – 56.5 | 3,018 Air Rune, 1,006 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Battlewand + Air Bolt | 1.024 | 1.005 – 1.099 | 0.852 – 1.301 | 188.2 | 59% / 38% | 2,044 | 26.7 | 21 – 34.8 | 3,233 Air Rune, 1,078 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Battlewand + Air Bolt | 0.346 | 0.342 – 0.367 | 0.287 – 0.426 | 74.1 | 24% / 66% | 10,648 | 139 | 111.2 – 181.2 | 3,698 Air Rune, 1,233 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Battlewand + Air Bolt | 0.714 | 0.707 – 0.749 | 0.594 – 0.839 | 57.4 | 4% / 56% | 6,068 | 79.2 | 63.7 – 103 | 3,766 Air Rune, 1,255 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Battlewand + Air Bolt | 1.112 | 1.093 – 1.189 | 0.926 – 1.392 | 178.8 | 63% / 47% | 4,941 | 64.5 | 50.7 – 84.1 | 3,271 Air Rune, 1,090 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Battlewand + Air Bolt | 0.452 | 0.448 – 0.48 | 0.375 – 0.556 | 83.1 | 25% / 36% | 6,154 | 80.3 | 63.9 – 104.5 | 3,661 Air Rune, 1,220 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Battlewand + Air Bolt | 0.315 | 0.312 – 0.331 | 0.26 – 0.372 | 31.1 | 18% / 47% | 13,593 | 177.4 | 142.7 – 232.5 | 3,873 Air Rune, 1,291 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Battlewand + Air Bolt | 0.217 | 0.216 – 0.23 | 0.18 – 0.26 | 27.9 | 12% / 79% | 39,401 | 514.3 | 413.9 – 672.6 | 3,886 Air Rune, 1,295 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Water Battlewand + Air Bolt | 0.162 | 0.161 – 0.171 | 0.134 – 0.193 | 14.9 | 9% / 78% | 61,212 | 799 | 646.1 – 1,049 | 3,939 Air Rune, 1,313 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Battlewand + Air Bolt | 1.194 | 1.175 – 1.252 | 0.988 – 1.42 | 102.3 | 58% / 65% | 15,073 | 196.8 | 155.8 – 253.7 | 3,583 Air Rune, 1,194 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Battlewand + Air Bolt | 0.745 | 0.736 – 0.786 | 0.616 – 0.904 | 95.7 | 38% / 69% | 29,245 | 381.7 | 302.7 – 491.7 | 3,610 Air Rune, 1,203 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Battlewand + Air Bolt | 0.131 | 0.129 – 0.137 | 0.107 – 0.152 | 5.6 | 1% / 65% | 28,519 | 372.2 | 300.4 – 486.9 | 3,977 Air Rune, 1,326 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Battlewand + Air Bolt | 0.12 | 0.118 – 0.126 | 0.098 – 0.141 | 8.1 | 6% / 82% | 74,298 | 969.8 | 783 – 1,267.4 | 3,967 Air Rune, 1,322 Chaos Rune | 0.14 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Battlewand + Air Bolt | 0.223 | 0.221 – 0.233 | 0.183 – 0.261 | 15.9 | 11% / 64% | 31,396 | 409.8 | 331.4 – 538.2 | 3,935 Air Rune, 1,312 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Battlewand + Air Bolt | 0.217 | 0.215 – 0.228 | 0.179 – 0.256 | 19.9 | 11% / 64% | 38,677 | 504.8 | 408.4 – 661.9 | 3,919 Air Rune, 1,306 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Battlewand + Air Bolt | 0.115 | 0.115 – 0.122 | 0.096 – 0.137 | 12.4 | 6% / 83% | 52,291 | 682.5 | 551.6 – 891.4 | 3,950 Air Rune, 1,316 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Battlewand + Air Bolt | 0.118 | 0.116 – 0.123 | 0.096 – 0.138 | 6.6 | 6% / 85% | 92,245 | 1,204 | 971.7 – 1,571.9 | 3,973 Air Rune, 1,324 Chaos Rune | 52.03 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Battlewand + Air Bolt | 0.114 | 0.112 – 0.119 | 0.093 – 0.134 | 6.1 | 6% / 86% | 64,493 | 841.8 | 679.3 – 1,097.5 | 3,975 Air Rune, 1,325 Chaos Rune | 54.66 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Battlewand + Air Bolt | 0.199 | 0.198 – 0.21 | 0.164 – 0.237 | 18.2 | 9% / 7% | 44,786 | 584.6 | 473.1 – 767 | 3,926 Air Rune, 1,308 Chaos Rune | 10.12 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Battlewand + Air Bolt | 0.54 | 0.535 – 0.567 | 0.446 – 0.63 | 27.8 | 25% / 77% | 42,032 | 548.6 | 441.5 – 717.5 | 3,887 Air Rune, 1,296 Chaos Rune | 0.1 | Murkwoods |
| Treant | 36 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.202 | 0 – 0.268 | — | 12% / 85% |  |  | 374.1 – 613.8 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Battlewand + Air Bolt | 0.429 | 0.425 – 0.45 | 0.354 – 0.502 | 20.4 | 2% / 79% | 84,259 | 1,099.8 | 889.3 – 1,441.5 | 3,917 Air Rune, 1,306 Chaos Rune | 68.4 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Battlewand + Air Bolt | 0.284 | 0.282 – 0.298 | 0.233 – 0.333 | 15.9 | 13% / 78% | 56,420 | 736.4 | 595.6 – 967.2 | 3,935 Air Rune, 1,312 Chaos Rune | 58.43 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Battlewand + Air Bolt | 0.211 | 0.208 – 0.22 | 0.172 – 0.246 | 9 | 1% / 78% | 63,657 | 830.9 | 671 – 1,086.5 | 3,963 Air Rune, 1,321 Chaos Rune | 129.87 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Battlewand + Air Bolt | 0.077 | 0.08 – 0.088 | 0.066 – 0.126 | 3.3 | 7% / 74% | 53,939 | 704.1 | 567 – 920.3 | 3,986 Air Rune, 1,329 Chaos Rune | 35.26 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Battlewand + Air Bolt | 0.103 | 0.101 – 0.107 | 0.084 – 0.12 | 4.1 | 6% / 87% | 97,046 | 1,266.7 | 1,021.7 – 1,650.9 | 3,983 Air Rune, 1,328 Chaos Rune | 253.19 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Battlewand + Air Bolt | 0.375 | 0.37 – 0.391 | 0.307 – 0.438 | 16.1 | 18% / 81% | 79,559 | 1,038.5 | 840 – 1,363.8 | 3,934 Air Rune, 1,312 Chaos Rune | 143.91 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Battlewand + Air Bolt | 0.134 | 0.133 – 0.141 | 0.11 – 0.158 | 6.4 | 7% / 75% | 52,553 | 686 | 553.6 – 897.1 | 3,974 Air Rune, 1,325 Chaos Rune | 46.19 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Battlewand + Air Bolt | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 5 | 6% / 87% | 67,788 | 884.8 | 713.8 – 1,153.8 | 3,980 Air Rune, 1,327 Chaos Rune | 69.15 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Battlewand + Air Bolt | 0.427 | 0.422 – 0.446 | 0.349 – 0.498 | 17.2 | 2% / 80% | 52,694 | 687.8 | 556.5 – 902.8 | 3,930 Air Rune, 1,310 Chaos Rune | 17.98 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Battlewand + Air Bolt | 0.092 | 0.091 – 0.096 | 0.075 – 0.107 | 4 | 5% / 87% | 74,495 | 972.4 | 784.3 – 1,267.1 | 3,984 Air Rune, 1,328 Chaos Rune | 109.84 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Battlewand + Air Bolt | 0.095 | 0.094 – 0.099 | 0.077 – 0.111 | 3.7 | 5% / 78% | 106,791 | 1,393.9 | 1,124.2 – 1,822.6 | 3,985 Air Rune, 1,328 Chaos Rune | 222.85 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Battlewand + Air Bolt | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.7 | 4% / 89% | 90,883 | 1,186.3 | 956.1 – 1,535.7 | 3,997 Air Rune, 1,332 Chaos Rune | 216.32 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Battlewand + Air Bolt | 0.054 | 0.053 – 0.056 | 0.044 – 0.062 | 1.3 | 4% / 89% | 101,213 | 1,321.1 | 1,064.9 – 1,717.2 | 3,995 Air Rune, 1,332 Chaos Rune | 241.82 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Battlewand + Air Bolt | 0.458 | 0.454 – 0.48 | 0.377 – 0.535 | 21 | 19% / 81% | 75,836 | 989.9 | 800 – 1,297.1 | 3,914 Air Rune, 1,305 Chaos Rune | 147.05 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Battlewand + Air Bolt | 0.083 | 0.082 – 0.087 | 0.068 – 0.097 | 3 | 5% / 88% | 109,225 | 1,425.7 | 1,149.6 – 1,856.6 | 3,988 Air Rune, 1,329 Chaos Rune | 296.2 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Battlewand + Air Bolt | 0.062 | 0.065 – 0.071 | 0.054 – 0.099 | 3.2 | 5% / 87% | 115,696 | 1,510.1 | 1,216.3 – 1,965.9 | 3,987 Air Rune, 1,329 Chaos Rune | 295.52 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Battlewand + Air Bolt | 0.1 | 0.099 – 0.104 | 0.082 – 0.117 | 3.7 | 5% / 78% | 60,826 | 794 | 640.3 – 1,038.1 | 3,985 Air Rune, 1,328 Chaos Rune | 82.72 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.352 | 0 – 0.466 | — | 18% / 81% |  |  | 483.7 – 799.3 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Battlewand + Air Bolt | 0.081 | 0.08 – 0.085 | 0.066 – 0.095 | 2.8 | 5% / 88% | 70,180 | 916 | 738.6 – 1,192.8 | 3,989 Air Rune, 1,330 Chaos Rune | 79.09 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Battlewand + Air Bolt | 0.212 | 0.209 – 0.221 | 0.172 – 0.246 | 7.2 | 1% / 81% | 78,883 | 1,029.6 | 831.1 – 1,346.3 | 3,971 Air Rune, 1,324 Chaos Rune | 205.52 | Silted Oasis |
| Sailfish | 48 | Focused | Water Battlewand + Air Bolt | 0.223 | 0.232 – 0.256 | 0.192 – 0.378 | 10.2 | 17% / 82% | 102,687 | 1,340.3 | 1,082.8 – 1,750.6 | 3,958 Air Rune, 1,319 Chaos Rune | 250.63 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Battlewand + Air Bolt | 0.059 | 0.059 – 0.062 | 0.048 – 0.069 | 1.8 | 4% / 89% | 112,387 | 1,467 | 1,182.6 – 1,897.3 | 3,993 Air Rune, 1,331 Chaos Rune | 284.66 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Battlewand + Air Bolt | 0.218 | 0.226 – 0.248 | 0.187 – 0.356 | 7.6 | 16% / 83% | 74,552 | 973.1 | 785.1 – 1,270.6 | 3,969 Air Rune, 1,323 Chaos Rune | 139.46 | Misty Thicket |
| Wolf | 50 | Focused | Water Battlewand + Air Bolt | 0.334 | 0.329 – 0.348 | 0.272 – 0.388 | 11.9 | 16% / 82% | 76,803 | 1,002.5 | 810.1 – 1,309.3 | 3,951 Air Rune, 1,317 Chaos Rune | 118.12 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Battlewand + Air Bolt | 0.203 | 0.21 – 0.232 | 0.175 – 0.334 | 7.9 | 15% / 83% | 119,915 | 1,565.2 | 1,263 – 2,043.8 | 3,968 Air Rune, 1,323 Chaos Rune | 329.05 | Crescent Lake |
| Wyvern | 51 | Focused | Water Battlewand + Air Bolt | 0.14 | 0.138 – 0.146 | 0.114 – 0.163 | 2.8 | 7% / 84% | 86,966 | 1,135.1 | 915.3 – 1,481.7 | 3,989 Air Rune, 1,330 Chaos Rune | 190.91 | Dragon's Pass |
| Harpy | 52 | Focused | Water Battlewand + Air Bolt | 0.07 | 0.069 – 0.072 | 0.057 – 0.081 | 2 | 4% / 89% | 119,381 | 1,558.2 | 1,256.2 – 2,025.6 | 3,992 Air Rune, 1,331 Chaos Rune | 297.4 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Battlewand + Air Bolt | 0.038 | 0.038 – 0.04 | 0.031 – 0.044 | 1.8 | 2% / 89% | 155,807 | 2,033.7 | 1,639.5 – 2,642.1 | 3,993 Air Rune, 1,331 Chaos Rune | 452.06 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Battlewand + Air Bolt | 0.3 | 0.294 – 0.311 | 0.244 – 0.347 | 8.4 | 15% / 84% | 88,046 | 1,149.2 | 927.9 – 1,500.7 | 3,966 Air Rune, 1,322 Chaos Rune | 176.51 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Battlewand + Air Bolt | 0.042 | 0.042 – 0.044 | 0.034 – 0.049 | 1.4 | 2% / 83% | 113,982 | 1,487.8 | 1,199.3 – 1,942.2 | 3,994 Air Rune, 1,332 Chaos Rune | 335.77 | Sea Cliffside |
| Culfish | 54 | Focused | Water Battlewand + Air Bolt | 0.057 | 0.059 – 0.065 | 0.049 – 0.092 | 2.1 | 5% / 81% | 115,627 | 1,509.2 | 1,215.7 – 1,971.2 | 3,992 Air Rune, 1,330 Chaos Rune | 318.86 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Battlewand + Air Bolt | 0.054 | 0.054 – 0.057 | 0.044 – 0.064 | 3.5 | 3% / 83% | 138,769 | 1,811.3 | 1,460.8 – 2,364.6 | 3,986 Air Rune, 1,329 Chaos Rune | 402.05 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.133 | 0 – 0.176 | — | 8% / 81% |  |  | 724.5 – 1,202.7 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Battlewand + Air Bolt | 0.279 | 0.275 – 0.291 | 0.227 – 0.324 | 7.6 | 14% / 84% | 113,430 | 1,480.6 | 1,195.2 – 1,933.2 | 3,969 Air Rune, 1,323 Chaos Rune | 303.02 | Towering Divide |
| Green Dragon | 55 | Focused | Water Battlewand + Air Bolt | 0.034 | 0.033 – 0.035 | 0.028 – 0.04 | 0.6 | 3% / 9% | 147,059 | 1,919.5 | 1,547 – 2,482.9 | 3,998 Air Rune, 1,332 Chaos Rune | 444.53 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Battlewand + Air Bolt | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.8 | 4% / 82% | 81,042 | 1,057.8 | 852.8 – 1,381.3 | 3,993 Air Rune, 1,331 Chaos Rune | 185.59 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Battlewand + Air Bolt | 0.039 | 0.039 – 0.041 | 0.032 – 0.046 | 1.1 | 2% / 89% | 154,013 | 2,010.3 | 1,620.3 – 2,599.2 | 3,996 Air Rune, 1,332 Chaos Rune | 468.37 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Battlewand + Air Bolt | 0.097 | 0.1 – 0.11 | 0.083 – 0.163 | 3.2 | 8% / 84% | 113,423 | 1,480.5 | 1,192.1 – 1,932.2 | 3,987 Air Rune, 1,329 Chaos Rune | 324.79 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Battlewand + Air Bolt | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 0.8 | 3% / 90% | 139,422 | 1,819.8 | 1,466.8 – 2,353.4 | 3,997 Air Rune, 1,332 Chaos Rune | 423.98 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.169 | 0 – 0.221 | — | 11% / 86% |  |  | 1,405.7 – 2,323.4 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Battlewand + Air Bolt | 0.066 | 0.065 – 0.068 | 0.053 – 0.076 | 1.1 | 4% / 82% | 126,180 | 1,647 | 1,327.5 – 2,149.9 | 3,996 Air Rune, 1,332 Chaos Rune | 388.9 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Battlewand + Air Bolt | 0.123 | 0.121 – 0.128 | 0.1 – 0.142 | 2.6 | 6% / 87% | 97,052 | 1,266.8 | 1,021.4 – 1,649.3 | 3,990 Air Rune, 1,330 Chaos Rune | 258.95 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.079 | 0 – 0.104 | — | 5% / 9% |  |  | 1,141.7 – 1,822.9 | 0 Air Rune, 0 Chaos Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.327 | 0 – 0.43 | — | 18% / 85% |  |  | 1,214 – 2,000.9 | 0 Air Rune, 0 Chaos Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.062 | 0 – 0.082 | — | 5% / 85% |  |  | 1,451.8 – 2,412.8 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Battlewand + Air Bolt | 0.092 | 0.095 – 0.103 | 0.08 – 0.132 | 1.9 | 7% / 86% | 145,124 | 1,894.3 | 1,526.3 – 2,464.5 | 3,992 Air Rune, 1,331 Chaos Rune | 447 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Battlewand + Air Bolt | 0.042 | 0.043 – 0.047 | 0.036 – 0.059 | 0.9 | 3% / 84% | 145,671 | 1,901.4 | 1,532.2 – 2,481.9 | 3,996 Air Rune, 1,332 Chaos Rune | 450.89 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Battlewand + Air Bolt | 0.036 | 0.037 – 0.04 | 0.031 – 0.049 | 0.8 | 3% / 9% | 140,195 | 1,829.9 | 1,474.6 – 2,366.6 | 3,997 Air Rune, 1,332 Chaos Rune | 435.1 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Battlewand + Air Bolt | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 1.2 | 3% / 84% | 134,113 | 1,750.5 | 1,411 – 2,285.1 | 3,995 Air Rune, 1,332 Chaos Rune | 415.58 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Battlewand + Air Bolt | 0.115 | 0.113 – 0.119 | 0.094 – 0.133 | 1.4 | 9% / 88% | 121,629 | 1,587.6 | 1,279.7 – 2,065.2 | 3,994 Air Rune, 1,332 Chaos Rune | 344.66 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Battlewand + Air Bolt | 0.167 | 0.163 – 0.172 | 0.135 – 0.193 | 3.1 | 9% / 87% | 169,109 | 2,207.3 | 1,780 – 2,874.9 | 3,987 Air Rune, 1,329 Chaos Rune | 522.37 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Battlewand + Air Bolt | 0.044 | 0.045 – 0.048 | 0.038 – 0.061 | 0.9 | 3% / 84% | 150,764 | 1,967.9 | 1,585.7 – 2,568.7 | 3,996 Air Rune, 1,332 Chaos Rune | 467.67 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Battlewand + Air Bolt | 0.201 | 0.197 – 0.208 | 0.163 – 0.233 | 4.3 | 11% / 86% | 150,833 | 1,968.8 | 1,588.1 – 2,566.2 | 3,982 Air Rune, 1,328 Chaos Rune | 455.97 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Battlewand + Air Bolt | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.3 | 2% / 91% | 182,278 | 2,379.2 | 1,917.4 – 3,061.7 | 3,999 Air Rune, 1,333 Chaos Rune | 565.97 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Battlewand + Air Bolt | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.7 | 2% / 91% | 187,896 | 2,452.6 | 1,976.6 – 3,159 | 3,997 Air Rune, 1,332 Chaos Rune | 582.22 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.036 | 0 – 0.048 | — | 4% / 91% |  |  | 1,797.6 – 2,865.7 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Battlewand + Air Bolt | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.6 | 2% / 91% | 177,596 | 2,318.1 | 1,868.2 – 2,982.9 | 3,998 Air Rune, 1,332 Chaos Rune | 551.97 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Battlewand + Air Bolt | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.5 | 2% / 91% | 188,128 | 2,455.6 | 1,979 – 3,171.8 | 3,998 Air Rune, 1,333 Chaos Rune | 575.94 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Battlewand + Air Bolt | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 2.1 | 8% / 88% | 156,463 | 2,042.3 | 1,646.5 – 2,658.1 | 3,991 Air Rune, 1,330 Chaos Rune | 484.67 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Battlewand + Air Bolt | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 0.7 | 3% / 85% | 132,820 | 1,733.7 | 1,397.3 – 2,254.2 | 3,997 Air Rune, 1,332 Chaos Rune | 410.95 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Battlewand + Air Bolt | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 1.9 | 8% / 88% | 190,144 | 2,481.9 | 2,000.8 – 3,229.7 | 3,992 Air Rune, 1,331 Chaos Rune | 589.81 | Desert Plains |
| Sea Drake | 70 | Focused | Water Battlewand + Air Bolt | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 0.8 | 6% / 87% | 174,218 | 2,274 | 1,832.8 – 2,957.1 | 3,996 Air Rune, 1,332 Chaos Rune | 540.21 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.088 | 0 – 0.115 | — | 8% / 88% |  |  | 1,552.8 – 2,500.4 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Battlewand + Air Bolt | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 1.4 | 5% / 87% | 160,280 | 2,092.1 | 1,686.4 – 2,721.4 | 3,994 Air Rune, 1,332 Chaos Rune | 497.09 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Battlewand + Air Bolt | 0.041 | 0.04 – 0.042 | 0.033 – 0.048 | 0.6 | 3% / 86% | 144,930 | 1,891.7 | 1,524.6 – 2,459.5 | 3,998 Air Rune, 1,332 Chaos Rune | 448.93 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Battlewand + Air Bolt | 0.079 | 0.077 – 0.082 | 0.064 – 0.092 | 1.1 | 5% / 88% | 171,872 | 2,243.4 | 1,808.2 – 2,917.8 | 3,996 Air Rune, 1,332 Chaos Rune | 534.3 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Battlewand + Air Bolt | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.5 | 3% / 86% | 146,662 | 1,914.3 | 1,542.8 – 2,488.8 | 3,998 Air Rune, 1,333 Chaos Rune | 454.27 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Battlewand + Air Bolt | 0.073 | 0.071 – 0.075 | 0.059 – 0.084 | 1 | 4% / 88% | 218,436 | 2,851.2 | 2,298.1 – 3,708.1 | 3,996 Air Rune, 1,332 Chaos Rune | 667.15 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Battlewand + Air Bolt | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 0.3 | 3% / 86% | 149,769 | 1,954.9 | 1,575.4 – 2,541.2 | 3,999 Air Rune, 1,333 Chaos Rune | 465.24 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.048 | 0 – 0.063 | — | 6% / 9% |  |  | 1,394.9 – 2,243.3 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Battlewand + Air Bolt | 0.03 | 0.03 – 0.032 | 0.025 – 0.035 | 0.4 | 2% / 88% | 179,670 | 2,345.2 | 1,890 – 3,048.7 | 3,998 Air Rune, 1,333 Chaos Rune | 552.65 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Battlewand + Air Bolt | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 89% | 155,841 | 2,034.2 | 1,639.2 – 2,643.7 | 4,000 Air Rune, 1,333 Chaos Rune | 483.71 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Battlewand + Air Bolt | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 92% | 214,620 | 2,801.4 | 2,257.5 – 3,605.1 | 3,999 Air Rune, 1,333 Chaos Rune | 652.22 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Battlewand + Air Bolt | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.3 | 2% / 92% | 220,923 | 2,883.7 | 2,323.9 – 3,710.8 | 3,999 Air Rune, 1,333 Chaos Rune | 681.47 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Battlewand + Air Bolt | 0.023 | 0.023 – 0.025 | 0.02 – 0.03 | 0.3 | 2% / 88% | 198,894 | 2,596.1 | 2,092 – 3,374.6 | 3,999 Air Rune, 1,333 Chaos Rune | 598.35 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Battlewand + Air Bolt | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.2 | 2% / 88% | 266,533 | 3,479 | 2,803.6 – 4,522.1 | 3,999 Air Rune, 1,333 Chaos Rune | 764.89 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.066 | 0 – 0.087 | — | 6% / 89% |  |  | 2,388.5 – 3,840.9 | 0 Air Rune, 0 Chaos Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Battlewand + Air Bolt | 0.021 | 0.021 – 0.023 | 0.018 – 0.026 | 0.3 | 2% / 87% | 179,863 | 2,347.7 | 1,891.9 – 3,051.7 | 3,999 Air Rune, 1,333 Chaos Rune | 552.79 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.037 | 0 – 0.049 | — | 4% / 92% |  |  | 1,949.6 – 3,108.2 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Water Battlewand + Air Bolt | 0.119 | 0.117 – 0.124 | 0.097 – 0.139 | 1.7 | 8% / 89% | 176,819 | 2,308 | 1,860.6 – 2,999.3 | 3,993 Air Rune, 1,331 Chaos Rune | 545.71 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Battlewand + Air Bolt | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.2 | 2% / 88% | 230,117 | 3,003.7 | 2,420.5 – 3,904.1 | 3,999 Air Rune, 1,333 Chaos Rune | 669.43 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.1 | 1% / 92% | 227,838 | 2,973.9 | 2,396.5 – 3,827.2 | 4,000 Air Rune, 1,333 Chaos Rune | 656.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Battlewand + Air Bolt | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 0.4 | 3% / 93% | 255,615 | 3,336.5 | 2,688.9 – 4,293.5 | 3,998 Air Rune, 1,333 Chaos Rune | 748.52 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.036 | 0 – 0.048 | — | 4% / 92% |  |  | 2,455.1 – 3,914.1 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Battlewand + Air Bolt | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 2% / 89% | 108,947 | 1,422.1 | 1,146 – 1,848.4 | 3,999 Air Rune, 1,333 Chaos Rune | 298.33 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Battlewand + Air Bolt | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 2% / 92% | 277,070 | 3,616.5 | 2,914.4 – 4,654.1 | 3,999 Air Rune, 1,333 Chaos Rune | 811.18 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Battlewand + Air Bolt | 0.103 | 0.101 – 0.107 | 0.084 – 0.12 | 1.1 | 8% / 89% | 268,749 | 3,507.9 | 2,827.5 – 4,551.1 | 3,996 Air Rune, 1,332 Chaos Rune | 772.76 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.073 | 0 – 0.096 | — | 6% / 9% |  |  | 2,006.8 – 3,226.2 | 0 Air Rune, 0 Chaos Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Battlewand + Air Bolt | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 0.4 | 3% / 9% | 237,828 | 3,104.3 | 2,501.7 – 4,016.2 | 3,998 Air Rune, 1,333 Chaos Rune | 667.34 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.081 | 0 – 0.105 | — | 9% / 9% |  |  | 2,447.8 – 3,912.4 | 0 Air Rune, 0 Chaos Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 1% / 9% | 248,404 | 3,242.4 | 2,612.8 – 4,196 | 4,000 Air Rune, 1,333 Chaos Rune | 695 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Battlewand + Air Bolt | 0.027 | 0.027 – 0.029 | 0.023 – 0.035 | 0.4 | 2% / 88% | 226,172 | 2,952.2 | 2,379 – 3,837.5 | 3,998 Air Rune, 1,333 Chaos Rune | 651.36 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Battlewand + Air Bolt | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.1 | 1% / 89% | 295,880 | 3,862 | 3,112.2 – 5,015.8 | 3,999 Air Rune, 1,333 Chaos Rune | 816.1 | Windy Plains |
| Black Dragon | 85 | Focused | Water Battlewand + Air Bolt | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.1 | 1% / 92% | 260,512 | 3,400.4 | 2,740.2 – 4,376 | 4,000 Air Rune, 1,333 Chaos Rune | 711.43 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Battlewand + Air Bolt | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 92% | 313,041 | 4,086 | 3,292.7 – 5,258.4 | 4,000 Air Rune, 1,333 Chaos Rune | 873.41 | Windy Plains |
| Blood Imp | 86 | Focused | Water Battlewand + Air Bolt | 0.065 | 0.064 – 0.067 | 0.053 – 0.075 | 0.6 | 5% / 9% | 232,821 | 3,038.9 | 2,449.2 – 3,930.9 | 3,998 Air Rune, 1,333 Chaos Rune | 703.63 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Battlewand + Air Bolt | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 89% | 248,451 | 3,243 | 2,613.3 – 4,211.8 | 4,000 Air Rune, 1,333 Chaos Rune | 681.03 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Battlewand + Air Bolt | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 3% / 9% | 247,069 | 3,224.9 | 2,598.8 – 4,172.8 | 3,999 Air Rune, 1,333 Chaos Rune | 682.01 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Battlewand + Air Bolt | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 0.5 | 5% / 9% | 263,144 | 3,434.8 | 2,768.1 – 4,443.4 | 3,998 Air Rune, 1,333 Chaos Rune | 741.77 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Battlewand + Air Bolt | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 1% / 93% | 268,025 | 3,498.5 | 2,819.2 – 4,502.2 | 4,000 Air Rune, 1,333 Chaos Rune | 721.38 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Battlewand + Air Bolt | 0.055 | 0.053 – 0.057 | 0.044 – 0.063 | 0.4 | 5% / 9% | 268,470 | 3,504.3 | 2,824.1 – 4,533.7 | 3,998 Air Rune, 1,333 Chaos Rune | 737.19 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Battlewand + Air Bolt | 0.07 | 0.069 – 0.072 | 0.057 – 0.081 | 0.6 | 6% / 89% | 281,938 | 3,680.1 | 2,965.9 – 4,760.2 | 3,998 Air Rune, 1,333 Chaos Rune | 767.57 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Battlewand + Air Bolt | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 1% / 93% | 287,137 | 3,747.9 | 3,020.2 – 4,823.3 | 4,000 Air Rune, 1,333 Chaos Rune | 774.51 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Battlewand + Air Bolt | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 89% | 274,119 | 3,578 | 2,883.3 – 4,630.2 | 4,000 Air Rune, 1,333 Chaos Rune | 743.57 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 1% / 92% | 277,107 | 3,617 | 2,914.7 – 4,654.8 | 4,000 Air Rune, 1,333 Chaos Rune | 732.45 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Battlewand + Air Bolt | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 93% | 260,311 | 3,397.8 | 2,738 – 4,366.2 | 4,000 Air Rune, 1,333 Chaos Rune | 701.36 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Battlewand + Air Bolt | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 89% | 274,607 | 3,584.4 | 2,888.4 – 4,655.2 | 4,000 Air Rune, 1,333 Chaos Rune | 728.48 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Battlewand + Air Bolt | 0.065 | 0.064 – 0.067 | 0.053 – 0.075 | 0.5 | 6% / 9% | 293,620 | 3,832.6 | 3,088.7 – 4,957.8 | 3,998 Air Rune, 1,333 Chaos Rune | 785.11 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Battlewand + Air Bolt | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0 | 1% / 9% | 242,844 | 3,169.8 | 2,554.3 – 4,102.1 | 4,000 Air Rune, 1,333 Chaos Rune | 687.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Battlewand + Air Bolt | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.3 | 3% / 9% | 296,145 | 3,865.5 | 3,115.1 – 5,001.5 | 3,999 Air Rune, 1,333 Chaos Rune | 788.36 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Battlewand + Air Bolt | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 1% / 93% | 372,304 | 4,859.6 | 3,916.1 – 6,253.9 | 4,000 Air Rune, 1,333 Chaos Rune | 931.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.038 | 0 – 0.05 | — | 4% / 91% |  |  | 2,306.9 – 3,678.9 | 0 Air Rune, 0 Chaos Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.024 | 0 – 0.032 | — | 3% / 9% |  |  | 2,524.9 – 4,030.8 | 0 Air Rune, 0 Chaos Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Battlewand + Air Bolt | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 1% / 93% | 250,183 | 3,265.6 | 2,631.5 – 4,202.6 | 4,000 Air Rune, 1,333 Chaos Rune | 685.35 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 1% / 9% | 208,625 | 2,723.1 | 2,194.4 – 3,523.9 | 4,000 Air Rune, 1,333 Chaos Rune | 621.7 | Storm Valley |
| Storm Fang | 92 | Focused | Water Battlewand + Air Bolt | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.5 | 5% / 9% | 288,991 | 3,772.1 | 3,040 – 4,879.6 | 3,998 Air Rune, 1,333 Chaos Rune | 811.67 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Battlewand + Air Bolt | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 1% / 93% | 283,126 | 3,695.6 | 2,978 – 4,755.9 | 4,000 Air Rune, 1,333 Chaos Rune | 782.7 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Battlewand + Air Bolt | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 1% / 93% | 332,627 | 4,341.7 | 3,498.7 – 5,587.4 | 4,000 Air Rune, 1,333 Chaos Rune | 829.1 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Battlewand + Air Bolt | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 0.3 | 3% / 91% | 257,269 | 3,358.1 | 2,706.2 – 4,344.8 | 3,999 Air Rune, 1,333 Chaos Rune | 654.58 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Battlewand + Air Bolt | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 0.5 | 5% / 9% | 257,871 | 3,365.9 | 2,712.7 – 4,354.2 | 3,998 Air Rune, 1,333 Chaos Rune | 733.53 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.017 | 0 – 0.022 | — | 2% / 92% |  |  | 2,561.2 – 4,084.2 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.022 | 0 – 0.029 | — | 3% / 89% |  |  | 2,424.4 – 3,899.1 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Battlewand + Air Bolt | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 1% / 9% | 317,346 | 4,142.2 | 3,338 – 5,360.3 | 4,000 Air Rune, 1,333 Chaos Rune | 799.67 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Battlewand + Air Bolt | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.1 | 3% / 9% | 233,596 | 3,049.1 | 2,457.1 – 3,945.6 | 4,000 Air Rune, 1,333 Chaos Rune | 653.58 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.046 | 0 – 0.06 | — | 6% / 9% |  |  | 2,419.4 – 3,873.7 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.017 | 0 – 0.023 | — | 3% / 92% |  |  | 2,581.2 – 4,116.2 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Battlewand + Air Bolt | 0 | 0 – 0.02 | 0 – 0.026 | — | 3% / 89% |  |  | 1,964.9 – 3,160.3 | 0 Air Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Battlewand + Air Bolt | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.2 | 5% / 9% | 299,117 | 3,904.3 | 3,146.4 – 5,051.8 | 3,999 Air Rune, 1,333 Chaos Rune | 796.31 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 1% / 9% | 302,335 | 3,946.3 | 3,180.1 – 5,106.9 | 4,000 Air Rune, 1,333 Chaos Rune | 797.52 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Battlewand + Air Bolt | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 1% / 93% | 253,995 | 3,315.3 | 2,671.6 – 4,266.6 | 4,000 Air Rune, 1,333 Chaos Rune | 735.04 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Battlewand + Air Bolt | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 1% / 9% | 263,549 | 3,440 | 2,772.1 – 4,451.8 | 4,000 Air Rune, 1,333 Chaos Rune | 693.15 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Battlewand + Air Bolt | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0 | 1% / 91% | 160,792 | 2,098.8 | 1,691.2 – 2,707.7 | 4,000 Air Rune, 1,333 Chaos Rune | 457.29 | Kraken's Domain (dungeon) |

### Mốc 30

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Air Battlestaff + Air Blast | 0.978 | 0.941 – 1.116 | 0.745 – 2.582 | 440.1 | 89% / 11% | 35 | 0.2 | 0.1 – 0.2 | 2,406 Air Rune, 1,203 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Air Battlestaff + Air Blast | 0.921 | 0.894 – 1.048 | 0.708 – 2.101 | 414.6 | 85% / 16% | 233 | 1.1 | 0.8 – 1.5 | 2,519 Air Rune, 1,260 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Air Battlestaff + Air Blast | 0.951 | 0.919 – 1.086 | 0.725 – 2.642 | 428 | 85% / 6% | 69 | 0.3 | 0.2 – 0.4 | 2,460 Air Rune, 1,230 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Air Battlestaff + Air Blast | 1.63 | 1.585 – 1.843 | 1.278 – 2.801 | 366.8 | 85% / 17% | 167 | 0.8 | 0.6 – 1 | 2,732 Air Rune, 1,366 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Air Battlestaff + Air Blast | 1.446 | 1.406 – 1.619 | 1.166 – 2.268 | 325.4 | 78% / 23% | 505 | 2.3 | 1.8 – 3.1 | 2,916 Air Rune, 1,458 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Air Battlestaff + Air Blast | 1.939 | 1.878 – 2.172 | 1.538 – 2.953 | 349.1 | 85% / 2% | 281 | 1.3 | 1 – 1.7 | 2,811 Air Rune, 1,406 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Air Battlestaff + Air Blast | 1.833 | 1.791 – 2.014 | 1.486 – 2.616 | 275 | 74% / 13% | 531 | 2.4 | 1.9 – 3.2 | 3,140 Air Rune, 1,570 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Air Battlestaff + Air Blast | 1.872 | 1.812 – 2.101 | 1.501 – 3.128 | 337 | 79% / 31% | 1,625 | 7.3 | 5.6 – 10.1 | 2,865 Air Rune, 1,432 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Air Battlestaff + Air Blast | 2.18 | 2.128 – 2.399 | 1.764 – 3.061 | 280.3 | 8% / 28% | 984 | 4.5 | 3.5 – 5.9 | 3,117 Air Rune, 1,558 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Air Battlestaff + Water Bolt | 0.942 | 0.933 – 1.016 | 0.783 – 1.281 | 141.3 | 41% / 56% | 7,210 | 32.6 | 25.8 – 42.2 | 2,801 Water Rune, 934 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Air Battlestaff + Air Blast | 2.457 | 2.411 – 2.596 | 2.04 – 2.957 | 138.2 | 74% / 43% | 3,293 | 14.9 | 11.8 – 19.3 | 3,749 Air Rune, 1,874 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Air Battlestaff + Air Blast | 2.085 | 2.05 – 2.26 | 1.715 – 2.829 | 234.6 | 7% / 36% | 2,698 | 12.2 | 9.5 – 16 | 3,320 Air Rune, 1,660 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Air Battlestaff + Air Blast | 1.387 | 1.369 – 1.497 | 1.156 – 1.901 | 178.3 | 48% / 24% | 2,991 | 13.5 | 10.6 – 17.6 | 3,570 Air Rune, 1,785 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Air Battlestaff + Water Bolt | 1.105 | 1.093 – 1.167 | 0.916 – 1.351 | 76.5 | 36% / 31% | 7,270 | 32.9 | 26.2 – 42.9 | 3,018 Water Rune, 1,006 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Air Battlestaff + Air Blast | 0.735 | 0.729 – 0.781 | 0.612 – 0.907 | 66.1 | 23% / 74% | 31,849 | 143.9 | 115.7 – 187 | 4,070 Air Rune, 2,035 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Air Battlestaff + Air Blast | 0.491 | 0.489 – 0.523 | 0.407 – 0.592 | 31.5 | 14% / 72% | 49,760 | 224.8 | 180.8 – 294.7 | 4,223 Air Rune, 2,112 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Air Battlestaff + Air Blast | 2.39 | 2.354 – 2.54 | 1.989 – 2.948 | 143.4 | 65% / 56% | 10,238 | 46.3 | 36.6 – 60 | 3,726 Air Rune, 1,863 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Air Battlestaff + Air Blast | 1.508 | 1.492 – 1.614 | 1.253 – 1.969 | 135.7 | 45% / 61% | 21,023 | 95 | 75.2 – 123 | 3,760 Air Rune, 1,880 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Air Battlestaff + Water Bolt | 0.565 | 0.557 – 0.589 | 0.462 – 0.659 | 16.9 | 2% / 49% | 18,608 | 84.1 | 68 – 110.4 | 3,216 Water Rune, 1,072 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Air Battlestaff + Air Blast | 0.37 | 0.369 – 0.392 | 0.306 – 0.443 | 17.5 | 1% / 78% | 63,542 | 287.1 | 232.3 – 376.8 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Air Battlestaff + Air Blast | 0.819 | 0.816 – 0.869 | 0.678 – 0.979 | 41 | 21% / 47% | 20,030 | 90.5 | 72.7 – 118.5 | 4,181 Air Rune, 2,091 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Air Battlestaff + Air Blast | 0.783 | 0.779 – 0.831 | 0.655 – 0.953 | 50.4 | 21% / 47% | 24,528 | 110.8 | 89 – 144.6 | 4,140 Air Rune, 2,070 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Air Battlestaff + Air Blast | 0.337 | 0.336 – 0.361 | 0.28 – 0.416 | 25.2 | 1% / 8% | 45,244 | 204.4 | 164.6 – 267.4 | 4,251 Air Rune, 2,126 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Air Battlestaff + Air Blast | 0.444 | 0.44 – 0.466 | 0.366 – 0.52 | 17.4 | 12% / 82% | 80,728 | 364.8 | 295.1 – 476.5 | 4,286 Air Rune, 2,143 Chaos Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Air Battlestaff + Air Blast | 0.368 | 0.365 – 0.386 | 0.302 – 0.432 | 13.8 | 1% / 82% | 56,490 | 255.2 | 206.3 – 333.4 | 4,302 Air Rune, 2,151 Chaos Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Air Battlestaff + Air Blast | 0.723 | 0.72 – 0.769 | 0.606 – 0.887 | 46.5 | 18% / 57% | 31,756 | 143.5 | 115.2 – 187.7 | 4,157 Air Rune, 2,078 Chaos Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Air Battlestaff + Air Blast | 1.173 | 1.168 – 1.243 | 0.972 – 1.4 | 42.2 | 28% / 71% | 33,739 | 152.4 | 122.4 – 199.5 | 4,176 Air Rune, 2,088 Chaos Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Air Battlestaff + Air Blast | 0.068 | 0.075 – 0.758 | 0.06 – 0.995 | 2.4 | 23% / 83% | 33,241 | 150.2 | 119.5 – 193.9 | 4,353 Air Rune, 2,176 Chaos Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Air Battlestaff + Air Blast | 0.922 | 0.914 – 0.969 | 0.763 – 1.085 | 30.7 | 22% / 74% | 69,003 | 311.8 | 250.7 – 408.5 | 4,227 Air Rune, 2,114 Chaos Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Air Battlestaff + Air Blast | 1.576 | 1.56 – 1.663 | 1.311 – 1.863 | 61.6 | 39% / 73% | 44,671 | 201.8 | 162.3 – 261.8 | 4,089 Air Rune, 2,045 Chaos Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Air Battlestaff + Air Blast | 1.25 | 1.239 – 1.315 | 1.035 – 1.473 | 37.5 | 3% / 72% | 51,189 | 231.3 | 185.7 – 303.3 | 4,197 Air Rune, 2,098 Chaos Rune | 0.52 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Air Battlestaff + Water Bolt | 0.248 | 0.258 – 0.285 | 0.213 – 0.512 | 7.4 | 14% / 63% | 41,604 | 188 | 151.6 – 245.8 | 3,248 Water Rune, 1,083 Chaos Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Air Battlestaff + Air Blast | 0.329 | 0.326 – 0.345 | 0.27 – 0.388 | 9.3 | 9% / 84% | 87,080 | 393.4 | 317.7 – 513.8 | 4,322 Air Rune, 2,161 Chaos Rune | 27.06 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Air Battlestaff + Air Blast | 0.8 | 0.794 – 0.839 | 0.661 – 0.935 | 24 | 19% / 76% | 66,481 | 300.4 | 242.1 – 393.1 | 4,257 Air Rune, 2,128 Chaos Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Air Battlestaff + Air Blast | 0.532 | 0.528 – 0.558 | 0.438 – 0.624 | 17.7 | 14% / 64% | 40,390 | 182.5 | 147.7 – 239.5 | 4,285 Air Rune, 2,142 Chaos Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Air Battlestaff + Air Blast | 0.322 | 0.321 – 0.338 | 0.266 – 0.379 | 11.2 | 9% / 84% | 60,680 | 274.2 | 221.6 – 358.1 | 4,314 Air Rune, 2,157 Chaos Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Air Battlestaff + Air Blast | 0.948 | 0.939 – 0.995 | 0.782 – 1.107 | 26.7 | 22% / 75% | 43,908 | 198.4 | 159.7 – 259.3 | 4,245 Air Rune, 2,122 Chaos Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Air Battlestaff + Air Blast | 0.296 | 0.293 – 0.311 | 0.243 – 0.349 | 8.9 | 9% / 85% | 67,017 | 302.8 | 244.5 – 395.4 | 4,324 Air Rune, 2,162 Chaos Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Air Battlestaff + Air Blast | 0.378 | 0.373 – 0.395 | 0.309 – 0.443 | 10.3 | 1% / 7% | 86,066 | 388.9 | 314.1 – 508.9 | 4,318 Air Rune, 2,159 Chaos Rune | 2.76 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Air Battlestaff + Air Blast | 0.154 | 0.151 – 0.16 | 0.125 – 0.178 | 1.7 | 6% / 88% | 82,858 | 374.4 | 301.8 – 487.1 | 4,356 Air Rune, 2,178 Chaos Rune | 12.4 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Air Battlestaff + Water Bolt | 0.22 | 0.217 – 0.229 | 0.179 – 0.255 | 3.7 | 7% / 87% | 92,184 | 416.5 | 335.9 – 542.7 | 3,260 Water Rune, 1,087 Chaos Rune | 14.11 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Air Battlestaff + Air Blast | 0.992 | 0.985 – 1.044 | 0.821 – 1.169 | 31.9 | 21% / 76% | 63,648 | 287.6 | 231.2 – 377.1 | 4,222 Air Rune, 2,111 Chaos Rune | 0.17 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Air Battlestaff + Air Blast | 0.325 | 0.32 – 0.34 | 0.266 – 0.381 | 8.1 | 9% / 86% | 98,904 | 446.9 | 360.8 – 582.2 | 4,328 Air Rune, 2,164 Chaos Rune | 46.32 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Air Battlestaff + Air Blast | 0.164 | 0.171 – 0.19 | 0.141 – 0.32 | 5.9 | 8% / 85% | 104,780 | 473.4 | 381.6 – 617 | 4,337 Air Rune, 2,169 Chaos Rune | 27.23 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Air Battlestaff + Air Blast | 0.403 | 0.398 – 0.422 | 0.33 – 0.473 | 10.4 | 1% / 7% | 48,998 | 221.4 | 178.8 – 289.8 | 4,318 Air Rune, 2,159 Chaos Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Air Battlestaff + Air Blast | 0.161 | 0.178 – 1.869 | 0.143 – 2.441 | 4 | 47% / 76% | 41,053 | 185.5 | 144 – 238.4 | 4,346 Air Rune, 2,173 Chaos Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Air Battlestaff + Air Blast | 0.269 | 0.265 – 0.281 | 0.22 – 0.315 | 6.4 | 8% / 85% | 63,366 | 286.3 | 231.1 – 373.2 | 4,335 Air Rune, 2,168 Chaos Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Air Battlestaff + Air Blast | 1.274 | 1.262 – 1.336 | 1.05 – 1.486 | 30.2 | 31% / 77% | 65,787 | 297.2 | 239.1 – 389.3 | 4,229 Air Rune, 2,115 Chaos Rune | 16.26 | Silted Oasis |
| Sailfish | 48 | Empowered | Air Battlestaff + Air Blast | 0.378 | 0.396 – 0.44 | 0.325 – 0.815 | 12.2 | 18% / 78% | 87,971 | 397.5 | 321.2 – 519.1 | 4,310 Air Rune, 2,155 Chaos Rune | 12.27 | Crescent Lake |
| Plaguewing | 50 | Empowered | Air Battlestaff + Air Blast | 0.199 | 0.196 – 0.208 | 0.162 – 0.232 | 4.3 | 6% / 88% | 102,906 | 464.9 | 375 – 606 | 4,345 Air Rune, 2,172 Chaos Rune | 25.98 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Air Battlestaff + Air Blast | 0.379 | 0.394 – 0.437 | 0.327 – 0.792 | 9.2 | 17% / 79% | 64,330 | 290.7 | 234.7 – 379.6 | 4,323 Air Rune, 2,161 Chaos Rune | 0.14 | Misty Thicket |
| Wolf | 50 | Empowered | Air Battlestaff + Air Blast | 0.734 | 0.726 – 0.768 | 0.604 – 0.858 | 18.3 | 17% / 78% | 65,822 | 297.4 | 240.7 – 390.2 | 4,282 Air Rune, 2,141 Chaos Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Air Battlestaff + Air Blast | 0.351 | 0.367 – 0.407 | 0.302 – 0.727 | 9.6 | 16% / 8% | 103,976 | 469.8 | 379.4 – 613.5 | 4,321 Air Rune, 2,160 Chaos Rune | 50.74 | Crescent Lake |
| Wyvern | 51 | Empowered | Air Battlestaff + Air Blast | 0.915 | 0.902 – 0.954 | 0.747 – 1.064 | 12.7 | 23% / 81% | 74,715 | 337.6 | 272.8 – 442.6 | 4,307 Air Rune, 2,154 Chaos Rune | 3.88 | Dragon's Pass |
| Harpy | 52 | Empowered | Air Battlestaff + Air Blast | 0.233 | 0.23 – 0.244 | 0.19 – 0.272 | 4.7 | 7% / 86% | 108,798 | 491.6 | 396.6 – 640.9 | 4,343 Air Rune, 2,171 Chaos Rune | 23.68 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Air Battlestaff + Air Blast | 0.123 | 0.122 – 0.129 | 0.101 – 0.145 | 4 | 4% / 87% | 142,711 | 644.8 | 520.1 – 840.3 | 4,346 Air Rune, 2,173 Chaos Rune | 100.57 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Air Battlestaff + Air Blast | 0.659 | 0.65 – 0.687 | 0.54 – 0.769 | 12.9 | 16% / 81% | 76,489 | 345.6 | 279.3 – 453.1 | 4,306 Air Rune, 2,153 Chaos Rune | 1.16 | Murkwoods |
| Sea Pelican | 53 | Empowered | Air Battlestaff + Air Blast | 0.299 | 0.295 – 0.313 | 0.245 – 0.351 | 6.7 | 7% / 79% | 98,694 | 445.9 | 359.9 – 583.1 | 4,334 Air Rune, 2,167 Chaos Rune | 69.57 | Sea Cliffside |
| Culfish | 54 | Empowered | Air Battlestaff + Air Blast | 0.186 | 0.192 – 0.214 | 0.16 – 0.383 | 4.8 | 9% / 73% | 96,726 | 437 | 352.1 – 571.8 | 4,342 Air Rune, 2,171 Chaos Rune | 55.49 | Crescent Lake |
| Gas Ball | 54 | Empowered | Air Battlestaff + Water Bolt | 0.217 | 0.215 – 0.228 | 0.179 – 0.255 | 9.8 | 7% / 77% | 117,878 | 532.6 | 430.2 – 696.8 | 3,240 Water Rune, 1,080 Chaos Rune | 80.57 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.544 | 0 – 0.721 | — | 15% / 73% |  |  | 209.1 – 345.9 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Air Battlestaff + Air Blast | 0.615 | 0.607 – 0.643 | 0.504 – 0.718 | 11.8 | 15% / 8% | 98,869 | 446.7 | 361 – 585.3 | 4,311 Air Rune, 2,156 Chaos Rune | 35.44 | Towering Divide |
| Green Dragon | 55 | Empowered | Air Battlestaff + Water Bolt | 0.145 | 0.142 – 0.151 | 0.117 – 0.168 | 1.8 | 5% / 89% | 136,009 | 614.5 | 495.4 – 797.6 | 3,267 Water Rune, 1,089 Chaos Rune | 110.06 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Air Battlestaff + Air Blast | 0.287 | 0.283 – 0.3 | 0.234 – 0.335 | 5.1 | 8% / 76% | 68,855 | 311.1 | 251 – 407 | 4,341 Air Rune, 2,170 Chaos Rune | 7.39 | Murkwoods |
| SeaGullwing | 56 | Empowered | Air Battlestaff + Air Blast | 0.135 | 0.133 – 0.14 | 0.109 – 0.156 | 2.5 | 4% / 87% | 141,486 | 639.3 | 515.4 – 832.2 | 4,352 Air Rune, 2,176 Chaos Rune | 117.04 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Air Battlestaff + Air Blast | 0.471 | 0.49 – 0.543 | 0.406 – 1.023 | 10.9 | 24% / 81% | 99,069 | 447.6 | 361.7 – 584.6 | 4,315 Air Rune, 2,158 Chaos Rune | 63.6 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Air Battlestaff + Water Bolt | 0.16 | 0.156 – 0.165 | 0.13 – 0.185 | 2.5 | 6% / 89% | 129,194 | 583.7 | 470.7 – 758.8 | 3,264 Water Rune, 1,088 Chaos Rune | 108.04 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 1 | 0 – 1.319 | — | 3% / 83% |  |  | 425.9 – 702 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Air Battlestaff + Air Blast | 0.284 | 0.28 – 0.296 | 0.231 – 0.331 | 3.2 | 8% / 75% | 107,390 | 485.2 | 391.3 – 634.2 | 4,349 Air Rune, 2,175 Chaos Rune | 94.38 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Air Battlestaff + Air Blast | 0.813 | 0.802 – 0.848 | 0.666 – 0.949 | 12 | 18% / 84% | 85,323 | 385.5 | 311.5 – 503.5 | 4,310 Air Rune, 2,155 Chaos Rune | 31.41 | Desert Plains |
| Stone Elemental | 60 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.323 | 0 – 0.429 | — | 1% / 89% |  |  | 366.5 – 588 | 0 Air Rune, 0 Chaos Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Air Battlestaff + Air Blast | 0.06 | 0.067 – 0.789 | 0.053 – 1.044 | 1.1 | 21% / 82% | 107,243 | 484.6 | 389.7 – 629.5 | 4,359 Air Rune, 2,179 Chaos Rune | 65.59 | Mausoleum |
| Spiky Slug | 61 | Empowered | Air Battlestaff + Water Bolt | 0.001 | 0.001 – 0.268 | 0.001 – 0.356 | 0 | 1% / 79% | 125,568 | 567.4 | 456 – 741.3 | 3,273 Water Rune, 1,091 Chaos Rune | 110.28 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Air Battlestaff + Air Blast | 0.497 | 0.515 – 0.569 | 0.429 – 0.865 | 7.3 | 21% / 83% | 128,453 | 580.4 | 468.2 – 757.8 | 4,331 Air Rune, 2,166 Chaos Rune | 111.35 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Air Battlestaff + Air Blast | 0.15 | 0.155 – 0.171 | 0.129 – 0.253 | 2.2 | 7% / 78% | 126,312 | 570.7 | 459.6 – 745.5 | 4,354 Air Rune, 2,177 Chaos Rune | 114.03 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Air Battlestaff + Air Blast | 0.105 | 0.109 – 0.119 | 0.09 – 0.17 | 1.6 | 5% / 89% | 130,338 | 588.9 | 474.4 – 765 | 4,357 Air Rune, 2,178 Chaos Rune | 123.25 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Air Battlestaff + Air Blast | 0.229 | 0.226 – 0.239 | 0.186 – 0.267 | 3.4 | 6% / 78% | 116,394 | 525.9 | 424.1 – 687.5 | 4,348 Air Rune, 2,174 Chaos Rune | 107.89 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Air Battlestaff + Air Blast | 0.276 | 0.271 – 0.286 | 0.224 – 0.32 | 2.3 | 1% / 86% | 109,286 | 493.8 | 398.1 – 642.7 | 4,354 Air Rune, 2,177 Chaos Rune | 68.56 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Air Battlestaff + Air Blast | 0.367 | 0.362 – 0.383 | 0.299 – 0.426 | 4.9 | 1% / 85% | 151,455 | 684.3 | 552.1 – 892.6 | 4,342 Air Rune, 2,171 Chaos Rune | 133.85 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Air Battlestaff + Air Blast | 0.155 | 0.16 – 0.177 | 0.134 – 0.264 | 2.2 | 7% / 78% | 131,072 | 592.2 | 477 – 773.5 | 4,354 Air Rune, 2,177 Chaos Rune | 122.79 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Air Battlestaff + Air Blast | 0.447 | 0.441 – 0.466 | 0.363 – 0.52 | 6.7 | 12% / 83% | 134,381 | 607.2 | 490 – 792.8 | 4,334 Air Rune, 2,167 Chaos Rune | 105.57 | Towering Divide |
| Blue Dragon | 65 | Empowered | Air Battlestaff + Water Bolt | 0.102 | 0.1 – 0.105 | 0.082 – 0.118 | 1.1 | 4% / 9% | 170,501 | 770.4 | 620.9 – 996 | 3,269 Water Rune, 1,090 Chaos Rune | 177.11 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Air Battlestaff + Air Blast | 0.126 | 0.124 – 0.131 | 0.102 – 0.146 | 1.6 | 4% / 9% | 175,510 | 793 | 639.3 – 1,024.8 | 4,356 Air Rune, 2,178 Chaos Rune | 191.23 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.157 | 0 – 0.206 | — | 7% / 9% |  |  | 582.6 – 929 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Air Battlestaff + Air Blast | 0.124 | 0.122 – 0.129 | 0.1 – 0.144 | 1.5 | 3% / 9% | 166,155 | 750.7 | 605.2 – 970.2 | 4,357 Air Rune, 2,178 Chaos Rune | 166.63 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Air Battlestaff + Water Bolt | 0.118 | 0.116 – 0.123 | 0.096 – 0.137 | 1.5 | 4% / 9% | 175,796 | 794.3 | 640.3 – 1,026.6 | 3,268 Water Rune, 1,089 Chaos Rune | 218.99 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Air Battlestaff + Air Blast | 0.297 | 0.292 – 0.309 | 0.241 – 0.344 | 3.4 | 8% / 85% | 141,041 | 637.3 | 513.9 – 830.1 | 4,349 Air Rune, 2,174 Chaos Rune | 148.79 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Air Battlestaff + Air Blast | 0.197 | 0.194 – 0.205 | 0.16 – 0.229 | 2.2 | 6% / 8% | 117,120 | 529.2 | 426.6 – 691.2 | 4,354 Air Rune, 2,177 Chaos Rune | 105.95 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Air Battlestaff + Air Blast | 0.284 | 0.279 – 0.296 | 0.231 – 0.33 | 3 | 8% / 86% | 172,006 | 777.2 | 626.7 – 1,012.1 | 4,350 Air Rune, 2,175 Chaos Rune | 174.21 | Desert Plains |
| Sea Drake | 70 | Empowered | Air Battlestaff + Air Blast | 0.179 | 0.176 – 0.186 | 0.145 – 0.208 | 1.3 | 5% / 85% | 157,220 | 710.4 | 572.6 – 927.3 | 4,358 Air Rune, 2,179 Chaos Rune | 159.11 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.574 | 0 – 0.753 | — | 22% / 86% |  |  | 484.7 – 793 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Air Battlestaff + Air Blast | 0.599 | 0.589 – 0.624 | 0.487 – 0.695 | 6.5 | 17% / 85% | 144,014 | 650.7 | 525.1 – 849.4 | 4,335 Air Rune, 2,167 Chaos Rune | 138.12 | Glowing Depths |
| Glowsquid | 72 | Empowered | Air Battlestaff + Air Blast | 0.183 | 0.18 – 0.191 | 0.148 – 0.212 | 1.9 | 6% / 81% | 128,388 | 580.1 | 467.6 – 757.5 | 4,355 Air Rune, 2,178 Chaos Rune | 118.35 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Air Battlestaff + Air Blast | 0.556 | 0.546 – 0.578 | 0.452 – 0.645 | 5.4 | 16% / 85% | 154,808 | 699.5 | 564.4 – 912.2 | 4,340 Air Rune, 2,170 Chaos Rune | 152.66 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Air Battlestaff + Air Blast | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 1.6 | 6% / 81% | 130,305 | 588.8 | 474.6 – 768.8 | 4,356 Air Rune, 2,178 Chaos Rune | 121.22 | Glowing Depths |
| Sand Drake | 73 | Empowered | Air Battlestaff + Air Blast | 0.525 | 0.515 – 0.546 | 0.427 – 0.609 | 5.2 | 13% / 86% | 197,780 | 893.6 | 721 – 1,165.5 | 4,340 Air Rune, 2,170 Chaos Rune | 250.45 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Air Battlestaff + Air Blast | 0.156 | 0.153 – 0.162 | 0.127 – 0.181 | 1.1 | 5% / 82% | 133,431 | 602.9 | 485.9 – 787.4 | 4,359 Air Rune, 2,179 Chaos Rune | 126.6 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.356 | 0 – 0.468 | — | 2% / 88% |  |  | 440.3 – 712.1 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Air Battlestaff + Air Blast | 0.136 | 0.134 – 0.142 | 0.11 – 0.158 | 1.2 | 4% / 84% | 161,857 | 731.3 | 589.5 – 954.6 | 4,358 Air Rune, 2,179 Chaos Rune | 194.15 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Air Battlestaff + Air Blast | 0.086 | 0.084 – 0.088 | 0.069 – 0.099 | 0.2 | 4% / 85% | 141,469 | 639.2 | 515.1 – 830.8 | 4,363 Air Rune, 2,181 Chaos Rune | 136.55 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Air Battlestaff + Water Bolt | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.5 | 3% / 91% | 202,585 | 915.3 | 737.7 – 1,177.9 | 3,271 Water Rune, 1,090 Chaos Rune | 282.09 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Air Battlestaff + Air Blast | 0.078 | 0.077 – 0.081 | 0.063 – 0.091 | 0.9 | 3% / 91% | 208,066 | 940.1 | 757.7 – 1,214 | 4,360 Air Rune, 2,180 Chaos Rune | 238.87 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Air Battlestaff + Air Blast | 0.086 | 0.089 – 0.098 | 0.074 – 0.135 | 0.8 | 4% / 84% | 179,936 | 813 | 655 – 1,061.2 | 4,360 Air Rune, 2,180 Chaos Rune | 265.42 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Air Battlestaff + Air Blast | 0.098 | 0.096 – 0.102 | 0.08 – 0.114 | 0.8 | 3% / 84% | 240,818 | 1,088.1 | 877 – 1,420.3 | 4,360 Air Rune, 2,180 Chaos Rune | 414.65 | Windy Plains |
| Baby Wurm | 79 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.484 | 0 – 0.635 | — | 18% / 87% |  |  | 756 – 1,227.2 | 0 Air Rune, 0 Chaos Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Air Battlestaff + Water Bolt | 0.083 | 0.085 – 0.092 | 0.071 – 0.12 | 0.8 | 4% / 84% | 162,409 | 733.8 | 591.3 – 957.9 | 3,270 Water Rune, 1,090 Chaos Rune | 198.02 | Dreary Barrens |
| Nightwing | 79 | Empowered | Air Battlestaff + Air Blast | 0.004 | 0.004 – 0.138 | 0.004 – 0.181 | 0 | 6% / 91% | 182,493 | 824.5 | 663.6 – 1,064.8 | 4,364 Air Rune, 2,182 Chaos Rune | 240.82 | Dreary Barrens |
| Vampire | 79 | Empowered | Air Battlestaff + Air Blast | 0.274 | 0.27 – 0.286 | 0.223 – 0.318 | 2.8 | 8% / 87% | 161,657 | 730.4 | 589 – 951.1 | 4,351 Air Rune, 2,176 Chaos Rune | 183.83 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Air Battlestaff + Air Blast | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.5 | 3% / 85% | 209,266 | 945.5 | 762 – 1,230.8 | 4,361 Air Rune, 2,181 Chaos Rune | 349.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Air Battlestaff + Water Bolt | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.3 | 2% / 91% | 215,657 | 974.4 | 785.2 – 1,253.9 | 3,272 Water Rune, 1,091 Chaos Rune | 370.35 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Air Battlestaff + Air Blast | 0.379 | 0.371 – 0.393 | 0.307 – 0.439 | 2.3 | 11% / 92% | 237,224 | 1,071.8 | 864.2 – 1,378.8 | 4,354 Air Rune, 2,177 Chaos Rune | 386.33 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.133 | 0 – 0.175 | — | 6% / 91% |  |  | 801.4 – 1,277.5 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Air Battlestaff + Air Blast | 0.086 | 0.087 – 0.095 | 0.074 – 0.116 | 0.5 | 3% / 85% | 82,493 | 372.7 | 300.4 – 484.6 | 4,361 Air Rune, 2,181 Chaos Rune | 14.91 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Air Battlestaff + Air Blast | 0.075 | 0.073 – 0.077 | 0.06 – 0.086 | 0.5 | 3% / 92% | 262,518 | 1,186.1 | 955.9 – 1,526.3 | 4,361 Air Rune, 2,181 Chaos Rune | 436.41 | Windy Plains |
| Elder Vampire | 82 | Empowered | Air Battlestaff + Air Blast | 0.245 | 0.24 – 0.254 | 0.199 – 0.284 | 1.8 | 8% / 87% | 246,457 | 1,113.6 | 897.7 – 1,449 | 4,356 Air Rune, 2,178 Chaos Rune | 420.42 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.516 | 0 – 0.678 | — | 18% / 88% |  |  | 636.5 – 1,026.3 | 0 Air Rune, 0 Chaos Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Air Battlestaff + Air Blast | 0.314 | 0.308 – 0.325 | 0.255 – 0.364 | 2 | 1% / 88% | 218,228 | 986 | 794.9 – 1,283.2 | 4,355 Air Rune, 2,177 Chaos Rune | 387.38 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.205 | 0 – 0.262 | — | 9% / 89% |  |  | 782.4 – 1,259.3 | 0 Air Rune, 0 Chaos Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Air Battlestaff + Air Blast | 0.06 | 0.06 – 0.065 | 0.051 – 0.074 | 0.2 | 3% / 87% | 228,513 | 1,032.5 | 832 – 1,342 | 4,363 Air Rune, 2,181 Chaos Rune | 409.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Air Battlestaff + Air Blast | 0.104 | 0.108 – 0.118 | 0.09 – 0.16 | 1 | 4% / 84% | 204,906 | 925.8 | 746 – 1,208.5 | 4,359 Air Rune, 2,180 Chaos Rune | 351.86 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Air Battlestaff + Air Blast | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.5 | 3% / 86% | 270,280 | 1,221.2 | 984.2 – 1,587.6 | 4,362 Air Rune, 2,181 Chaos Rune | 491.61 | Windy Plains |
| Black Dragon | 85 | Empowered | Air Battlestaff + Water Bolt | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.3 | 2% / 92% | 247,477 | 1,118.2 | 901.1 – 1,438.9 | 3,272 Water Rune, 1,091 Chaos Rune | 455.04 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Air Battlestaff + Air Blast | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.3 | 2% / 92% | 297,162 | 1,342.7 | 1,082 – 1,727.8 | 4,362 Air Rune, 2,181 Chaos Rune | 536.96 | Windy Plains |
| Blood Imp | 86 | Empowered | Air Battlestaff + Air Blast | 0.154 | 0.151 – 0.16 | 0.125 – 0.178 | 0.9 | 5% / 88% | 215,006 | 971.5 | 783 – 1,263.3 | 4,360 Air Rune, 2,180 Chaos Rune | 304.71 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Air Battlestaff + Water Bolt | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.4 | 3% / 86% | 227,238 | 1,026.7 | 827.4 – 1,334.7 | 3,271 Water Rune, 1,090 Chaos Rune | 415.11 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Air Battlestaff + Water Bolt | 0.224 | 0.22 – 0.232 | 0.182 – 0.26 | 1.2 | 1% / 88% | 227,786 | 1,029.2 | 829.6 – 1,338.7 | 3,269 Water Rune, 1,090 Chaos Rune | 411.5 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Air Battlestaff + Air Blast | 0.142 | 0.139 – 0.147 | 0.116 – 0.165 | 0.8 | 5% / 88% | 243,306 | 1,099.3 | 886 – 1,429.4 | 4,360 Air Rune, 2,180 Chaos Rune | 429.78 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Air Battlestaff + Water Bolt | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.2 | 2% / 92% | 255,067 | 1,152.5 | 928.7 – 1,483.1 | 3,272 Water Rune, 1,091 Chaos Rune | 471.99 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Air Battlestaff + Air Blast | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 0.6 | 5% / 89% | 248,595 | 1,123.2 | 905.2 – 1,460.4 | 4,361 Air Rune, 2,180 Chaos Rune | 452.65 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Air Battlestaff + Air Blast | 0.171 | 0.168 – 0.177 | 0.139 – 0.199 | 1 | 6% / 88% | 260,298 | 1,176.1 | 947.9 – 1,529.5 | 4,359 Air Rune, 2,180 Chaos Rune | 476.37 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Air Battlestaff + Air Blast | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.2 | 2% / 92% | 273,337 | 1,235 | 995.2 – 1,589.3 | 4,363 Air Rune, 2,181 Chaos Rune | 505.93 | Bloodlands |
| Blood Summoner | 90 | Empowered | Air Battlestaff + Air Blast | 0.072 | 0.07 – 0.074 | 0.058 – 0.084 | 0.3 | 3% / 86% | 251,905 | 1,138.2 | 917.2 – 1,479.5 | 4,362 Air Rune, 2,181 Chaos Rune | 464.51 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Air Battlestaff + Air Blast | 0.052 | 0.051 – 0.054 | 0.043 – 0.061 | 0.3 | 2% / 91% | 263,006 | 1,188.3 | 957.6 – 1,529.2 | 4,362 Air Rune, 2,181 Chaos Rune | 490.55 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Air Battlestaff + Water Bolt | 0.032 | 0.031 – 0.033 | 0.026 – 0.036 | 0 | 2% / 93% | 248,291 | 1,121.8 | 904 – 1,443.7 | 3,273 Water Rune, 1,091 Chaos Rune | 459.76 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Air Battlestaff + Air Blast | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 0.4 | 3% / 86% | 251,915 | 1,138.2 | 917.3 – 1,479.7 | 4,362 Air Rune, 2,181 Chaos Rune | 469.21 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Air Battlestaff + Air Blast | 0.16 | 0.157 – 0.166 | 0.13 – 0.186 | 0.9 | 6% / 88% | 271,611 | 1,227.2 | 989.1 – 1,595.8 | 4,360 Air Rune, 2,180 Chaos Rune | 503.22 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Air Battlestaff + Air Blast | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 0.1 | 3% / 88% | 224,794 | 1,015.7 | 818.5 – 1,320.1 | 4,363 Air Rune, 2,182 Chaos Rune | 397.18 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Air Battlestaff + Air Blast | 0.277 | 0.271 – 0.287 | 0.225 – 0.321 | 1.4 | 11% / 88% | 273,907 | 1,237.6 | 997.6 – 1,610 | 4,357 Air Rune, 2,179 Chaos Rune | 508.14 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Air Battlestaff + Air Blast | 0.048 | 0.046 – 0.049 | 0.038 – 0.055 | 0.3 | 2% / 92% | 354,929 | 1,603.7 | 1,292.4 – 2,063.7 | 4,362 Air Rune, 2,181 Chaos Rune | 665.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.294 | 0 – 0.386 | — | 13% / 9% |  |  | 742.4 – 1,192.7 | 0 Air Rune, 0 Chaos Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Air Battlestaff + Air Blast | 0 | 0 – 0.195 | 0 – 0.256 | — | 9% / 89% |  |  | 810 – 1,302.8 | 0 Air Rune, 0 Chaos Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Air Battlestaff + Air Blast | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.1 | 2% / 92% | 238,685 | 1,078.4 | 869 – 1,387.9 | 4,363 Air Rune, 2,182 Chaos Rune | 438.19 | Storm Valley |
| Storm Elemental | 92 | Empowered | Air Battlestaff + Air Blast | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 0.4 | 3% / 87% | 192,539 | 869.9 | 701.1 – 1,130.9 | 4,362 Air Rune, 2,181 Chaos Rune | 298.97 | Storm Valley |
| Storm Fang | 92 | Empowered | Air Battlestaff + Air Blast | 0.135 | 0.132 – 0.14 | 0.109 – 0.156 | 0.8 | 5% / 89% | 268,371 | 1,212.6 | 977.3 – 1,570.7 | 4,360 Air Rune, 2,180 Chaos Rune | 477.26 | Storm Valley |
| Storm Lynx | 92 | Empowered | Air Battlestaff + Air Blast | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.3 | 2% / 92% | 269,968 | 1,219.8 | 983 – 1,569.7 | 4,362 Air Rune, 2,181 Chaos Rune | 491.49 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Air Battlestaff + Air Blast | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 0.3 | 2% / 92% | 316,723 | 1,431 | 1,153.2 – 1,841.6 | 4,362 Air Rune, 2,181 Chaos Rune | 593.74 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Air Battlestaff + Air Blast | 0.27 | 0.264 – 0.28 | 0.219 – 0.313 | 1.6 | 9% / 89% | 238,581 | 1,078 | 869 – 1,396.1 | 4,356 Air Rune, 2,178 Chaos Rune | 447.06 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Air Battlestaff + Air Blast | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 0.8 | 5% / 89% | 239,443 | 1,081.9 | 872 – 1,404.6 | 4,360 Air Rune, 2,180 Chaos Rune | 417.73 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.079 | 0 – 0.104 | — | 5% / 92% |  |  | 845.2 – 1,347.5 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.104 | 0 – 0.137 | — | 6% / 86% |  |  | 772.2 – 1,274.9 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Air Battlestaff + Air Blast | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 0.4 | 2% / 87% | 293,477 | 1,326 | 1,068.6 – 1,723.8 | 4,362 Air Rune, 2,181 Chaos Rune | 550.32 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Air Battlestaff + Air Blast | 0.214 | 0.209 – 0.221 | 0.173 – 0.248 | 0.8 | 8% / 89% | 216,827 | 979.7 | 789.6 – 1,270.2 | 4,360 Air Rune, 2,180 Chaos Rune | 388.04 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.329 | 0 – 0.433 | — | 17% / 88% |  |  | 775.5 – 1,247.8 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.069 | 0 – 0.09 | — | 4% / 92% |  |  | 851.7 – 1,358 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Air Battlestaff + Water Bolt | 0 | 0 – 0.096 | 0 – 0.126 | — | 5% / 86% |  |  | 626.9 – 1,032.5 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Air Battlestaff + Air Blast | 0.117 | 0.115 – 0.121 | 0.095 – 0.136 | 0.4 | 5% / 89% | 278,228 | 1,257.1 | 1,013.1 – 1,628.8 | 4,362 Air Rune, 2,181 Chaos Rune | 516.32 | Drowned Abyss |
| Drowned One | 95 | Empowered | Air Battlestaff + Air Blast | 0.063 | 0.062 – 0.065 | 0.051 – 0.073 | 0.3 | 3% / 87% | 279,421 | 1,262.5 | 1,017.4 – 1,641.1 | 4,362 Air Rune, 2,181 Chaos Rune | 521.59 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Air Battlestaff + Air Blast | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 0.1 | 2% / 92% | 242,038 | 1,093.6 | 881.3 – 1,407.3 | 4,363 Air Rune, 2,182 Chaos Rune | 414.62 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Air Battlestaff + Air Blast | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 0.2 | 3% / 87% | 243,824 | 1,101.7 | 887.8 – 1,432 | 4,363 Air Rune, 2,181 Chaos Rune | 455.22 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Air Battlestaff + Air Blast | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0 | 2% / 89% | 149,852 | 677.1 | 545.6 – 879.3 | 4,364 Air Rune, 2,182 Chaos Rune | 262.98 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Battlewand + Air Blast | 0.72 | 0.696 – 0.831 | 0.542 – 1.769 | 462.7 | 88% / 11% | 31 | 0.1 | 0.1 – 0.2 | 2,818 Air Rune, 1,409 Chaos Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Battlewand + Air Blast | 0.688 | 0.662 – 0.788 | 0.524 – 1.422 | 442 | 83% / 15% | 206 | 0.9 | 0.7 – 1.3 | 2,930 Air Rune, 1,465 Chaos Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Battlewand + Air Blast | 0.704 | 0.676 – 0.813 | 0.533 – 1.757 | 452.3 | 81% / 6% | 62 | 0.3 | 0.2 – 0.4 | 2,874 Air Rune, 1,437 Chaos Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Battlewand + Air Blast | 1.243 | 1.214 – 1.41 | 0.965 – 1.922 | 399.7 | 84% / 16% | 147 | 0.7 | 0.5 – 0.9 | 3,160 Air Rune, 1,580 Chaos Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Battlewand + Air Blast | 1.043 | 1.011 – 1.161 | 0.838 – 1.57 | 335.4 | 74% / 22% | 462 | 2.1 | 1.6 – 2.9 | 3,510 Air Rune, 1,755 Chaos Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Battlewand + Air Blast | 1.352 | 1.309 – 1.509 | 1.073 – 1.966 | 347.6 | 78% / 19% | 261 | 1.2 | 0.9 – 1.6 | 3,444 Air Rune, 1,722 Chaos Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Battlewand + Air Blast | 1.209 | 1.184 – 1.32 | 0.985 – 1.705 | 259.1 | 64% / 12% | 504 | 2.3 | 1.8 – 3 | 3,925 Air Rune, 1,962 Chaos Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Battlewand + Air Blast | 1.213 | 1.184 – 1.357 | 0.981 – 1.923 | 311.9 | 65% / 28% | 1,568 | 7.1 | 5.5 – 9.6 | 3,638 Air Rune, 1,819 Chaos Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Battlewand + Air Blast | 1.407 | 1.378 – 1.536 | 1.146 – 1.921 | 258.5 | 68% / 26% | 943 | 4.3 | 3.3 – 5.6 | 3,928 Air Rune, 1,964 Chaos Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Battlewand + Water Bolt | 0.579 | 0.576 – 0.617 | 0.482 – 0.746 | 124 | 33% / 53% | 6,960 | 31.4 | 24.9 – 40.7 | 3,494 Water Rune, 1,165 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Battlewand + Air Blast | 1.238 | 1.22 – 1.304 | 1.024 – 1.478 | 99.5 | 53% / 4% | 3,198 | 14.4 | 11.5 – 18.6 | 4,792 Air Rune, 2,396 Chaos Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Battlewand + Air Blast | 1.509 | 1.482 – 1.633 | 1.236 – 2.024 | 242.6 | 71% / 33% | 2,479 | 11.2 | 8.7 – 14.7 | 4,014 Air Rune, 2,007 Chaos Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Battlewand + Air Blast | 0.729 | 0.722 – 0.783 | 0.606 – 0.975 | 134 | 33% / 22% | 2,931 | 13.2 | 10.5 – 17.1 | 4,605 Air Rune, 2,302 Chaos Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Battlewand + Water Bolt | 0.566 | 0.561 – 0.599 | 0.47 – 0.676 | 55.9 | 24% / 29% | 6,904 | 31.2 | 25.1 – 40.6 | 3,772 Water Rune, 1,257 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Battlewand + Air Blast | 0.386 | 0.383 – 0.409 | 0.323 – 0.468 | 49.6 | 16% / 73% | 31,750 | 143.5 | 115.2 – 187.3 | 5,064 Air Rune, 2,532 Chaos Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Water Battlewand + Air Blast | 0.296 | 0.295 – 0.314 | 0.245 – 0.356 | 27.2 | 12% / 71% | 48,800 | 220.5 | 177.5 – 288.2 | 5,185 Air Rune, 2,593 Chaos Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Battlewand + Air Blast | 1.795 | 1.761 – 1.904 | 1.494 – 2.174 | 153.9 | 67% / 53% | 9,567 | 43.2 | 34 – 56.1 | 4,497 Air Rune, 2,248 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Battlewand + Air Blast | 1.256 | 1.235 – 1.335 | 1.049 – 1.559 | 161.5 | 51% / 58% | 19,517 | 88.2 | 69.1 – 114.7 | 4,455 Air Rune, 2,228 Chaos Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Battlewand + Water Bolt | 0.246 | 0.243 – 0.257 | 0.201 – 0.287 | 10.6 | 14% / 45% | 17,412 | 78.7 | 63.6 – 103 | 3,957 Water Rune, 1,319 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Battlewand + Air Blast | 0.219 | 0.218 – 0.231 | 0.181 – 0.259 | 14.8 | 9% / 77% | 62,692 | 283.3 | 229 – 371.9 | 5,253 Air Rune, 2,626 Chaos Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Battlewand + Air Blast | 0.399 | 0.398 – 0.423 | 0.331 – 0.479 | 28.5 | 14% / 44% | 18,846 | 85.2 | 68.5 – 111.4 | 5,178 Air Rune, 2,589 Chaos Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Battlewand + Air Blast | 0.388 | 0.386 – 0.411 | 0.323 – 0.466 | 35.6 | 14% / 44% | 23,137 | 104.5 | 84 – 137.2 | 5,140 Air Rune, 2,570 Chaos Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Battlewand + Air Blast | 0.207 | 0.206 – 0.22 | 0.172 – 0.249 | 22.2 | 9% / 79% | 44,744 | 202.2 | 163.2 – 264.8 | 5,213 Air Rune, 2,606 Chaos Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Battlewand + Air Blast | 0.218 | 0.216 – 0.229 | 0.179 – 0.256 | 12.2 | 9% / 81% | 80,229 | 362.5 | 292.9 – 473.9 | 5,267 Air Rune, 2,634 Chaos Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Battlewand + Air Blast | 0.212 | 0.21 – 0.222 | 0.173 – 0.249 | 11.3 | 8% / 81% | 55,978 | 252.9 | 204.4 – 331.2 | 5,272 Air Rune, 2,636 Chaos Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Battlewand + Air Blast | 0.364 | 0.363 – 0.386 | 0.301 – 0.437 | 33.4 | 12% / 54% | 30,568 | 138.1 | 111 – 181.3 | 5,152 Air Rune, 2,576 Chaos Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Battlewand + Air Blast | 0.988 | 0.979 – 1.038 | 0.82 – 1.157 | 50.8 | 34% / 69% | 32,574 | 147.2 | 118.2 – 192 | 5,057 Air Rune, 2,528 Chaos Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Water Battlewand + Air Blast | 0.004 | 0.005 – 0.378 | 0.004 – 0.497 | 0.2 | 16% / 82% | 32,950 | 148.9 | 119.7 – 193.3 | 5,332 Air Rune, 2,666 Chaos Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Battlewand + Air Blast | 0.793 | 0.786 – 0.834 | 0.657 – 0.929 | 37.8 | 27% / 72% | 67,029 | 302.9 | 243.1 – 397.1 | 5,128 Air Rune, 2,564 Chaos Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Battlewand + Air Blast | 0.524 | 0.52 – 0.551 | 0.434 – 0.619 | 29.3 | 18% / 72% | 45,202 | 204.2 | 164.3 – 267.3 | 5,174 Air Rune, 2,587 Chaos Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Battlewand + Air Blast | 0.394 | 0.39 – 0.412 | 0.324 – 0.462 | 16.9 | 13% / 71% | 51,073 | 230.8 | 186.7 – 302.9 | 5,242 Air Rune, 2,621 Chaos Rune | 0.52 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Battlewand + Water Bolt | 0.128 | 0.132 – 0.146 | 0.11 – 0.238 | 5.5 | 1% / 61% | 40,104 | 181.2 | 146 – 237 | 3,978 Water Rune, 1,326 Chaos Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Battlewand + Air Blast | 0.192 | 0.189 – 0.2 | 0.157 – 0.224 | 7.7 | 8% / 84% | 86,404 | 390.4 | 315.1 – 510.1 | 5,291 Air Rune, 2,646 Chaos Rune | 26.85 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Battlewand + Air Blast | 0.694 | 0.687 – 0.728 | 0.572 – 0.809 | 29.7 | 24% / 75% | 64,849 | 293 | 235.7 – 383.7 | 5,172 Air Rune, 2,586 Chaos Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Battlewand + Air Blast | 0.253 | 0.249 – 0.265 | 0.207 – 0.296 | 12 | 9% / 61% | 39,113 | 176.7 | 142.8 – 231.6 | 5,268 Air Rune, 2,634 Chaos Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Battlewand + Air Blast | 0.188 | 0.185 – 0.197 | 0.154 – 0.22 | 9.3 | 8% / 83% | 60,220 | 272.1 | 219.7 – 355.6 | 5,283 Air Rune, 2,641 Chaos Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Battlewand + Air Blast | 0.79 | 0.783 – 0.828 | 0.65 – 0.921 | 31.7 | 27% / 74% | 42,809 | 193.4 | 155.5 – 253.6 | 5,161 Air Rune, 2,580 Chaos Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Battlewand + Air Blast | 0.172 | 0.17 – 0.179 | 0.14 – 0.2 | 7.4 | 7% / 84% | 66,519 | 300.6 | 242.6 – 392.4 | 5,293 Air Rune, 2,647 Chaos Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Battlewand + Air Blast | 0.177 | 0.175 – 0.186 | 0.145 – 0.208 | 6.9 | 7% / 68% | 83,983 | 379.5 | 306.3 – 496.2 | 5,296 Air Rune, 2,648 Chaos Rune | 2.69 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Battlewand + Air Blast | 0.078 | 0.077 – 0.081 | 0.064 – 0.091 | 1.2 | 5% / 87% | 82,377 | 372.2 | 300 – 484.1 | 5,327 Air Rune, 2,663 Chaos Rune | 12.33 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Battlewand + Water Bolt | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 2.5 | 5% / 86% | 91,672 | 414.2 | 334 – 539.2 | 3,990 Water Rune, 1,330 Chaos Rune | 14.03 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Battlewand + Air Blast | 0.848 | 0.84 – 0.892 | 0.702 – 0.994 | 38.9 | 26% / 75% | 62,014 | 280.2 | 224.9 – 367.2 | 5,122 Air Rune, 2,561 Chaos Rune | 0.17 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Battlewand + Air Blast | 0.154 | 0.152 – 0.162 | 0.126 – 0.181 | 5.5 | 6% / 85% | 98,386 | 444.5 | 358.7 – 579.8 | 5,303 Air Rune, 2,652 Chaos Rune | 46.08 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Battlewand + Air Blast | 0.103 | 0.107 – 0.118 | 0.089 – 0.185 | 5.3 | 7% / 85% | 103,957 | 469.7 | 378.5 – 612.6 | 5,305 Air Rune, 2,652 Chaos Rune | 27.02 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Battlewand + Air Blast | 0.185 | 0.183 – 0.194 | 0.151 – 0.217 | 6.8 | 7% / 68% | 47,816 | 216 | 174.4 – 282.5 | 5,296 Air Rune, 2,648 Chaos Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Battlewand + Air Blast | 0.004 | 0.004 – 0.657 | 0.004 – 0.867 | 0.1 | 24% / 75% | 40,451 | 182.8 | 146.1 – 236.5 | 5,333 Air Rune, 2,666 Chaos Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Battlewand + Air Blast | 0.152 | 0.15 – 0.159 | 0.124 – 0.177 | 5.2 | 6% / 85% | 62,911 | 284.2 | 229.3 – 370.7 | 5,305 Air Rune, 2,653 Chaos Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Battlewand + Air Blast | 0.4 | 0.394 – 0.417 | 0.326 – 0.466 | 13.5 | 14% / 75% | 65,740 | 297 | 240.1 – 389.6 | 5,260 Air Rune, 2,630 Chaos Rune | 16.25 | Silted Oasis |
| Sailfish | 48 | Focused | Water Battlewand + Air Blast | 0.359 | 0.375 – 0.417 | 0.31 – 0.689 | 16.5 | 23% / 76% | 86,118 | 389.1 | 314.1 – 508.3 | 5,244 Air Rune, 2,622 Chaos Rune | 12.01 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Battlewand + Air Blast | 0.111 | 0.11 – 0.116 | 0.09 – 0.129 | 3.4 | 5% / 87% | 102,356 | 462.5 | 373 – 602.4 | 5,315 Air Rune, 2,657 Chaos Rune | 25.84 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Battlewand + Air Blast | 0.358 | 0.372 – 0.411 | 0.308 – 0.669 | 12.4 | 22% / 78% | 63,144 | 285.3 | 230.5 – 372.6 | 5,266 Air Rune, 2,633 Chaos Rune | 0.14 | Misty Thicket |
| Wolf | 50 | Focused | Water Battlewand + Air Blast | 0.619 | 0.613 – 0.648 | 0.511 – 0.723 | 22.1 | 22% / 77% | 64,528 | 291.6 | 235.4 – 381.9 | 5,213 Air Rune, 2,607 Chaos Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Battlewand + Air Blast | 0.333 | 0.347 – 0.383 | 0.286 – 0.619 | 13 | 21% / 79% | 102,115 | 461.4 | 372.7 – 602.6 | 5,263 Air Rune, 2,631 Chaos Rune | 49.83 | Crescent Lake |
| Wyvern | 51 | Focused | Water Battlewand + Air Blast | 0.264 | 0.26 – 0.275 | 0.215 – 0.306 | 5.2 | 1% / 8% | 74,296 | 335.7 | 270.8 – 439.2 | 5,305 Air Rune, 2,652 Chaos Rune | 3.85 | Dragon's Pass |
| Harpy | 52 | Focused | Water Battlewand + Air Blast | 0.13 | 0.128 – 0.135 | 0.105 – 0.151 | 3.7 | 6% / 86% | 108,114 | 488.5 | 394 – 636.5 | 5,313 Air Rune, 2,657 Chaos Rune | 23.53 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Battlewand + Air Blast | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 3.3 | 3% / 86% | 141,843 | 640.9 | 516.8 – 834.8 | 5,316 Air Rune, 2,658 Chaos Rune | 99.96 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Battlewand + Air Blast | 0.558 | 0.55 – 0.582 | 0.456 – 0.648 | 15.6 | 2% / 79% | 75,251 | 340 | 275 – 446.6 | 5,249 Air Rune, 2,624 Chaos Rune | 1.14 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Battlewand + Air Blast | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 2.6 | 3% / 78% | 97,658 | 441.2 | 355.8 – 576.5 | 5,319 Air Rune, 2,660 Chaos Rune | 68.84 | Sea Cliffside |
| Culfish | 54 | Focused | Water Battlewand + Air Blast | 0.094 | 0.097 – 0.108 | 0.081 – 0.174 | 3.5 | 6% / 72% | 94,682 | 427.8 | 344.4 – 559.3 | 5,315 Air Rune, 2,657 Chaos Rune | 54.32 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Battlewand + Water Bolt | 0.1 | 0.1 – 0.105 | 0.082 – 0.118 | 6.5 | 5% / 75% | 116,127 | 524.7 | 423.4 – 686.2 | 3,974 Water Rune, 1,325 Chaos Rune | 79.37 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.249 | 0 – 0.331 | — | 1% / 72% |  |  | 205.1 – 339.8 | 0 Air Rune, 0 Chaos Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Battlewand + Air Blast | 0.52 | 0.513 – 0.542 | 0.424 – 0.606 | 14.2 | 19% / 79% | 97,286 | 439.6 | 355.4 – 576.9 | 5,256 Air Rune, 2,628 Chaos Rune | 34.87 | Towering Divide |
| Green Dragon | 55 | Focused | Water Battlewand + Water Bolt | 0.064 | 0.063 – 0.067 | 0.052 – 0.075 | 1.1 | 4% / 88% | 135,421 | 611.9 | 493.2 – 795.8 | 3,995 Water Rune, 1,332 Chaos Rune | 109.59 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Battlewand + Air Blast | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 3.3 | 5% / 74% | 67,635 | 305.6 | 246.4 – 399.5 | 5,315 Air Rune, 2,658 Chaos Rune | 7.26 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Battlewand + Air Blast | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 2 | 3% / 87% | 140,656 | 635.5 | 512.4 – 827.1 | 5,322 Air Rune, 2,661 Chaos Rune | 116.36 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Battlewand + Air Blast | 0.158 | 0.163 – 0.181 | 0.136 – 0.306 | 5.2 | 1% / 8% | 98,362 | 444.4 | 358.1 – 581.4 | 5,305 Air Rune, 2,652 Chaos Rune | 63.15 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Battlewand + Water Bolt | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.6 | 4% / 88% | 128,646 | 581.3 | 468.6 – 756.2 | 3,994 Water Rune, 1,331 Chaos Rune | 107.58 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.314 | 0 – 0.417 | — | 14% / 82% |  |  | 424.9 – 703.8 | 0 Air Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Battlewand + Air Blast | 0.124 | 0.122 – 0.13 | 0.101 – 0.145 | 2 | 5% / 74% | 105,417 | 476.3 | 384 – 622 | 5,322 Air Rune, 2,661 Chaos Rune | 92.64 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Battlewand + Air Blast | 0.235 | 0.231 – 0.245 | 0.191 – 0.273 | 5 | 8% / 83% | 85,070 | 384.4 | 310.1 – 501.8 | 5,306 Air Rune, 2,653 Chaos Rune | 31.32 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.15 | 0 – 0.199 | — | 7% / 89% |  |  | 365.3 – 587.1 | 0 Air Rune, 0 Chaos Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.614 | 0 – 0.811 | 0 | 24% / 81% | 106,119 | 479.5 | 385.4 – 623.2 | 5,333 Air Rune, 2,667 Chaos Rune | 64.9 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.118 | 0 – 0.155 | — | 7% / 78% |  |  | 431.5 – 716.8 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Battlewand + Air Blast | 0.159 | 0.164 – 0.18 | 0.137 – 0.25 | 3.3 | 9% / 82% | 127,557 | 576.3 | 464.2 – 752.4 | 5,315 Air Rune, 2,658 Chaos Rune | 110.58 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Battlewand + Air Blast | 0.073 | 0.075 – 0.082 | 0.063 – 0.112 | 1.5 | 4% / 77% | 124,323 | 561.7 | 452.6 – 733.5 | 5,325 Air Rune, 2,662 Chaos Rune | 112.23 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Battlewand + Air Blast | 0.062 | 0.064 – 0.07 | 0.053 – 0.092 | 1.3 | 4% / 88% | 129,710 | 586.1 | 472.2 – 762.2 | 5,326 Air Rune, 2,663 Chaos Rune | 122.66 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Battlewand + Air Blast | 0.102 | 0.101 – 0.107 | 0.083 – 0.119 | 2.2 | 4% / 77% | 114,661 | 518.1 | 417.7 – 676.7 | 5,321 Air Rune, 2,661 Chaos Rune | 106.29 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Battlewand + Air Blast | 0.219 | 0.215 – 0.227 | 0.178 – 0.254 | 2.6 | 13% / 86% | 108,424 | 489.9 | 395 – 637.8 | 5,319 Air Rune, 2,660 Chaos Rune | 68.02 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Battlewand + Air Blast | 0.313 | 0.307 – 0.326 | 0.255 – 0.363 | 5.9 | 13% / 84% | 149,958 | 677.5 | 546.7 – 884.1 | 5,301 Air Rune, 2,651 Chaos Rune | 132.53 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Battlewand + Air Blast | 0.074 | 0.077 – 0.084 | 0.064 – 0.115 | 1.5 | 5% / 77% | 129,052 | 583.1 | 469.8 – 761.5 | 5,325 Air Rune, 2,663 Chaos Rune | 120.89 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Battlewand + Air Blast | 0.375 | 0.369 – 0.391 | 0.305 – 0.435 | 8 | 15% / 82% | 132,778 | 599.9 | 484.3 – 784 | 5,290 Air Rune, 2,645 Chaos Rune | 104.31 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Battlewand + Water Bolt | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.7 | 3% / 9% | 169,926 | 767.8 | 618.8 – 993 | 3,997 Water Rune, 1,332 Chaos Rune | 176.51 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Battlewand + Air Blast | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 1.2 | 3% / 9% | 174,868 | 790.1 | 636.9 – 1,021.4 | 5,327 Air Rune, 2,663 Chaos Rune | 190.53 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.069 | 0 – 0.091 | — | 5% / 9% |  |  | 580.9 – 930 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Battlewand + Air Blast | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 1.2 | 3% / 9% | 165,565 | 748.1 | 603 – 967.1 | 5,327 Air Rune, 2,664 Chaos Rune | 166.04 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Battlewand + Water Bolt | 0.051 | 0.051 – 0.053 | 0.042 – 0.06 | 0.9 | 3% / 89% | 175,137 | 791.3 | 637.8 – 1,023.3 | 3,996 Water Rune, 1,332 Chaos Rune | 218.17 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Battlewand + Air Blast | 0.249 | 0.244 – 0.259 | 0.202 – 0.289 | 4 | 11% / 85% | 139,761 | 631.5 | 509.3 – 823.9 | 5,311 Air Rune, 2,656 Chaos Rune | 147.44 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Battlewand + Air Blast | 0.085 | 0.083 – 0.088 | 0.069 – 0.098 | 1.4 | 4% / 79% | 115,606 | 522.3 | 421 – 682.1 | 5,326 Air Rune, 2,663 Chaos Rune | 104.58 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Battlewand + Air Blast | 0.24 | 0.236 – 0.249 | 0.195 – 0.279 | 3.6 | 11% / 85% | 170,520 | 770.5 | 621.4 – 1,005 | 5,314 Air Rune, 2,657 Chaos Rune | 172.71 | Desert Plains |
| Sea Drake | 70 | Focused | Water Battlewand + Air Blast | 0.153 | 0.15 – 0.159 | 0.124 – 0.178 | 1.6 | 7% / 84% | 155,749 | 703.7 | 567.3 – 918.8 | 5,325 Air Rune, 2,662 Chaos Rune | 157.62 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.168 | 0 – 0.221 | — | 1% / 85% |  |  | 482.7 – 800.5 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Battlewand + Air Blast | 0.164 | 0.161 – 0.171 | 0.134 – 0.191 | 2.5 | 7% / 84% | 143,278 | 647.4 | 522 – 845.1 | 5,320 Air Rune, 2,660 Chaos Rune | 137.42 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Battlewand + Air Blast | 0.077 | 0.076 – 0.08 | 0.063 – 0.089 | 1.1 | 4% / 8% | 126,801 | 572.9 | 461.8 – 748.3 | 5,327 Air Rune, 2,664 Chaos Rune | 116.89 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Battlewand + Air Blast | 0.15 | 0.147 – 0.156 | 0.122 – 0.174 | 2.1 | 7% / 85% | 154,034 | 696 | 561.1 – 908.5 | 5,322 Air Rune, 2,661 Chaos Rune | 151.9 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Battlewand + Air Blast | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.9 | 4% / 8% | 128,740 | 581.7 | 468.8 – 759.8 | 5,328 Air Rune, 2,664 Chaos Rune | 119.76 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Battlewand + Air Blast | 0.139 | 0.137 – 0.145 | 0.113 – 0.161 | 2 | 5% / 86% | 196,938 | 889.8 | 717.4 – 1,158 | 5,323 Air Rune, 2,661 Chaos Rune | 249.38 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Battlewand + Air Blast | 0.064 | 0.063 – 0.066 | 0.052 – 0.074 | 0.7 | 4% / 81% | 131,851 | 595.7 | 480.1 – 778.2 | 5,330 Air Rune, 2,665 Chaos Rune | 125.1 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.093 | 0 – 0.122 | — | 9% / 87% |  |  | 438 – 713.8 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Battlewand + Air Blast | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.8 | 3% / 83% | 160,328 | 724.4 | 583.8 – 945.6 | 5,329 Air Rune, 2,665 Chaos Rune | 192.31 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Battlewand + Air Blast | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.1 | 2% / 85% | 140,296 | 633.9 | 510.8 – 826.8 | 5,333 Air Rune, 2,666 Chaos Rune | 135.42 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Battlewand + Water Bolt | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.3 | 2% / 91% | 202,027 | 912.8 | 735.6 – 1,177.2 | 3,999 Water Rune, 1,333 Chaos Rune | 281.31 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Battlewand + Air Blast | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.7 | 2% / 9% | 207,427 | 937.2 | 755.3 – 1,212.2 | 5,330 Air Rune, 2,665 Chaos Rune | 238.13 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Battlewand + Air Blast | 0.04 | 0.041 – 0.045 | 0.035 – 0.057 | 0.6 | 2% / 84% | 178,296 | 805.6 | 649.1 – 1,051.5 | 5,330 Air Rune, 2,665 Chaos Rune | 263 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Battlewand + Air Blast | 0.04 | 0.039 – 0.042 | 0.033 – 0.047 | 0.5 | 2% / 83% | 238,564 | 1,077.9 | 868.7 – 1,407 | 5,331 Air Rune, 2,665 Chaos Rune | 410.77 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.128 | 0 – 0.167 | — | 8% / 87% |  |  | 752 – 1,231 | 0 Air Rune, 0 Chaos Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Battlewand + Water Bolt | 0.037 | 0.038 – 0.042 | 0.032 – 0.05 | 0.5 | 3% / 83% | 160,800 | 726.5 | 585.5 – 948.4 | 3,998 Water Rune, 1,333 Chaos Rune | 196.06 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.072 | 0 – 0.094 | — | 5% / 9% |  |  | 635.4 – 1,013.8 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Water Battlewand + Air Blast | 0.227 | 0.223 – 0.235 | 0.185 – 0.264 | 3.3 | 11% / 86% | 160,436 | 724.9 | 584.6 – 944.2 | 5,315 Air Rune, 2,658 Chaos Rune | 182.44 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Battlewand + Air Blast | 0.036 | 0.035 – 0.038 | 0.029 – 0.042 | 0.3 | 2% / 84% | 207,495 | 937.5 | 755.5 – 1,223.7 | 5,332 Air Rune, 2,666 Chaos Rune | 346.85 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Battlewand + Water Bolt | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.2 | 2% / 91% | 215,070 | 971.7 | 783.1 – 1,251 | 3,999 Water Rune, 1,333 Chaos Rune | 369.34 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Battlewand + Air Blast | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.8 | 5% / 92% | 237,060 | 1,071.1 | 863.3 – 1,378.2 | 5,329 Air Rune, 2,664 Chaos Rune | 386.07 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.07 | 0 – 0.091 | — | 5% / 9% |  |  | 798.8 – 1,276.2 | 0 Air Rune, 0 Chaos Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Battlewand + Air Blast | 0.038 | 0.038 – 0.041 | 0.033 – 0.048 | 0.3 | 2% / 85% | 81,812 | 369.6 | 297.9 – 482.2 | 5,332 Air Rune, 2,666 Chaos Rune | 14.79 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Battlewand + Air Blast | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.3 | 2% / 91% | 261,894 | 1,183.3 | 953.6 – 1,522.8 | 5,332 Air Rune, 2,666 Chaos Rune | 435.37 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Battlewand + Air Blast | 0.196 | 0.192 – 0.203 | 0.159 – 0.228 | 2.1 | 1% / 87% | 244,747 | 1,105.8 | 891.5 – 1,439.2 | 5,322 Air Rune, 2,661 Chaos Rune | 417.51 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.141 | 0 – 0.186 | — | 8% / 87% |  |  | 634 – 1,032 | 0 Air Rune, 0 Chaos Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Battlewand + Air Blast | 0.078 | 0.076 – 0.081 | 0.063 – 0.091 | 0.7 | 4% / 87% | 217,227 | 981.5 | 791 – 1,276.2 | 5,329 Air Rune, 2,665 Chaos Rune | 385.6 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.155 | 0 – 0.199 | — | 12% / 88% |  |  | 778.5 – 1,254.7 | 0 Air Rune, 0 Chaos Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Battlewand + Air Blast | 0.024 | 0.024 – 0.026 | 0.021 – 0.029 | 0.1 | 2% / 87% | 227,026 | 1,025.8 | 826.6 – 1,333.2 | 5,333 Air Rune, 2,666 Chaos Rune | 407.17 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Battlewand + Air Blast | 0.047 | 0.049 – 0.052 | 0.041 – 0.066 | 0.6 | 3% / 83% | 202,961 | 917 | 739 – 1,197 | 5,330 Air Rune, 2,665 Chaos Rune | 348.52 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Battlewand + Air Blast | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.3 | 2% / 85% | 268,146 | 1,211.5 | 976.4 – 1,578.5 | 5,332 Air Rune, 2,666 Chaos Rune | 487.72 | Windy Plains |
| Black Dragon | 85 | Focused | Water Battlewand + Water Bolt | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.2 | 2% / 92% | 246,918 | 1,115.6 | 899 – 1,435.7 | 3,999 Water Rune, 1,333 Chaos Rune | 454.01 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Battlewand + Air Blast | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 2% / 91% | 296,434 | 1,339.4 | 1,079.3 – 1,723.6 | 5,332 Air Rune, 2,666 Chaos Rune | 535.65 | Windy Plains |
| Blood Imp | 86 | Focused | Water Battlewand + Air Blast | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 1.1 | 7% / 88% | 213,818 | 966.1 | 778.7 – 1,256.5 | 5,328 Air Rune, 2,664 Chaos Rune | 303.02 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Battlewand + Water Bolt | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.2 | 2% / 85% | 225,458 | 1,018.7 | 820.9 – 1,326 | 3,999 Water Rune, 1,333 Chaos Rune | 411.86 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Battlewand + Water Bolt | 0.055 | 0.053 – 0.057 | 0.044 – 0.063 | 0.4 | 4% / 88% | 226,726 | 1,024.4 | 825.6 – 1,331.7 | 3,998 Water Rune, 1,333 Chaos Rune | 409.58 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Battlewand + Air Blast | 0.113 | 0.111 – 0.117 | 0.092 – 0.132 | 0.9 | 7% / 88% | 241,950 | 1,093.2 | 881.1 – 1,421.6 | 5,329 Air Rune, 2,664 Chaos Rune | 427.39 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Battlewand + Water Bolt | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 92% | 254,520 | 1,150 | 926.7 – 1,479.9 | 4,000 Water Rune, 1,333 Chaos Rune | 470.97 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Battlewand + Air Blast | 0.105 | 0.102 – 0.108 | 0.085 – 0.121 | 0.7 | 7% / 88% | 247,254 | 1,117.2 | 900.4 – 1,452.6 | 5,330 Air Rune, 2,665 Chaos Rune | 450.21 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Battlewand + Air Blast | 0.134 | 0.131 – 0.139 | 0.109 – 0.155 | 1.1 | 8% / 87% | 258,676 | 1,168.8 | 942.1 – 1,520.1 | 5,327 Air Rune, 2,664 Chaos Rune | 473.4 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Battlewand + Air Blast | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 2% / 92% | 272,721 | 1,232.2 | 993 – 1,585.8 | 5,333 Air Rune, 2,666 Chaos Rune | 504.79 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Battlewand + Air Blast | 0.028 | 0.027 – 0.029 | 0.023 – 0.032 | 0.2 | 2% / 86% | 250,080 | 1,129.9 | 910.6 – 1,468.7 | 5,332 Air Rune, 2,666 Chaos Rune | 461.14 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Battlewand + Air Blast | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.2 | 2% / 91% | 262,268 | 1,185 | 954.9 – 1,527.3 | 5,332 Air Rune, 2,666 Chaos Rune | 489.17 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Battlewand + Water Bolt | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0 | 1% / 92% | 247,856 | 1,119.9 | 902.4 – 1,441.2 | 4,000 Water Rune, 1,333 Chaos Rune | 458.96 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Battlewand + Air Blast | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 2% / 85% | 249,939 | 1,129.3 | 910.1 – 1,470.2 | 5,332 Air Rune, 2,666 Chaos Rune | 465.53 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Battlewand + Air Blast | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.9 | 8% / 87% | 269,981 | 1,219.8 | 983.2 – 1,586.4 | 5,328 Air Rune, 2,664 Chaos Rune | 500.2 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Battlewand + Air Blast | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 0.1 | 2% / 87% | 223,476 | 1,009.7 | 813.7 – 1,312.4 | 5,333 Air Rune, 2,666 Chaos Rune | 394.85 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Battlewand + Air Blast | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 0.5 | 4% / 87% | 272,554 | 1,231.5 | 992.5 – 1,601 | 5,331 Air Rune, 2,665 Chaos Rune | 505.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Battlewand + Air Blast | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.2 | 2% / 92% | 354,184 | 1,600.3 | 1,289.6 – 2,059.4 | 5,332 Air Rune, 2,666 Chaos Rune | 664.41 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.073 | 0 – 0.096 | — | 6% / 89% |  |  | 739.5 – 1,189.4 | 0 Air Rune, 0 Chaos Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Battlewand + Air Blast | 0 | 0 – 0.047 | 0 – 0.061 | — | 4% / 88% |  |  | 806.5 – 1,300.1 | 0 Air Rune, 0 Chaos Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Battlewand + Air Blast | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 1% / 92% | 238,205 | 1,076.3 | 867.3 – 1,385.1 | 5,333 Air Rune, 2,666 Chaos Rune | 437.31 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Battlewand + Air Blast | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.2 | 2% / 86% | 191,271 | 864.2 | 696.4 – 1,123.3 | 5,332 Air Rune, 2,666 Chaos Rune | 297 | Storm Valley |
| Storm Fang | 92 | Focused | Water Battlewand + Air Blast | 0.108 | 0.106 – 0.112 | 0.088 – 0.126 | 0.9 | 7% / 89% | 267,050 | 1,206.6 | 972.5 – 1,567.6 | 5,328 Air Rune, 2,664 Chaos Rune | 474.91 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Battlewand + Air Blast | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.2 | 1% / 92% | 269,442 | 1,217.4 | 981.1 – 1,566.7 | 5,332 Air Rune, 2,666 Chaos Rune | 490.53 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Battlewand + Air Blast | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 2% / 92% | 316,009 | 1,427.8 | 1,150.6 – 1,837.4 | 5,332 Air Rune, 2,666 Chaos Rune | 592.4 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Battlewand + Air Blast | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 0.6 | 4% / 89% | 237,689 | 1,073.9 | 865.5 – 1,395.5 | 5,330 Air Rune, 2,665 Chaos Rune | 445.39 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Battlewand + Air Blast | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 0.9 | 6% / 88% | 238,219 | 1,076.3 | 867.5 – 1,399.7 | 5,328 Air Rune, 2,664 Chaos Rune | 415.6 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.032 | 0 – 0.042 | — | 3% / 92% |  |  | 843.5 – 1,344.9 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.042 | 0 – 0.055 | — | 4% / 85% |  |  | 766.5 – 1,274.5 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Battlewand + Air Blast | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.2 | 2% / 87% | 291,622 | 1,317.6 | 1,061.8 – 1,712.7 | 5,332 Air Rune, 2,666 Chaos Rune | 546.84 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Battlewand + Air Blast | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.2 | 3% / 89% | 215,881 | 975.4 | 786 – 1,267.8 | 5,332 Air Rune, 2,666 Chaos Rune | 386.35 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.089 | 0 – 0.117 | — | 8% / 88% |  |  | 772.3 – 1,248 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.033 | 0 – 0.043 | — | 3% / 92% |  |  | 849.8 – 1,355 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Battlewand + Water Bolt | 0 | 0 – 0.038 | 0 – 0.05 | — | 4% / 86% |  |  | 622.4 – 1,033.2 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Battlewand + Air Blast | 0.092 | 0.09 – 0.095 | 0.075 – 0.107 | 0.5 | 6% / 89% | 276,874 | 1,251 | 1,008.2 – 1,625.7 | 5,331 Air Rune, 2,665 Chaos Rune | 513.81 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Battlewand + Air Blast | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.1 | 2% / 86% | 277,590 | 1,254.2 | 1,010.7 – 1,630.2 | 5,332 Air Rune, 2,666 Chaos Rune | 518.17 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Battlewand + Air Blast | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 1% / 92% | 241,503 | 1,091.2 | 879.3 – 1,404.2 | 5,333 Air Rune, 2,666 Chaos Rune | 413.71 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Battlewand + Air Blast | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.1 | 2% / 87% | 242,253 | 1,094.6 | 882 – 1,422.6 | 5,333 Air Rune, 2,666 Chaos Rune | 452.29 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Battlewand + Air Blast | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0 | 1% / 88% | 149,096 | 673.6 | 542.9 – 875.6 | 5,333 Air Rune, 2,667 Chaos Rune | 261.65 | Kraken's Domain (dungeon) |

### Mốc 40

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Water Battlestaff + Air Wave | 0.994 | 0.953 – 1.139 | 0.753 – 3.35 | 447.3 | 9% / 9% | 28 | 0.1 | 0.1 – 0.2 | 2,967 Air Rune, 593 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Water Battlestaff + Air Wave | 0.957 | 0.925 – 1.089 | 0.729 – 2.719 | 430.8 | 87% / 13% | 180 | 0.8 | 0.6 – 1.1 | 3,059 Air Rune, 612 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Water Battlestaff + Air Wave | 1.001 | 0.961 – 1.15 | 0.759 – 3.362 | 450.3 | 87% / 5% | 53 | 0.2 | 0.2 – 0.3 | 2,951 Air Rune, 590 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Water Battlestaff + Air Wave | 1.79 | 1.729 – 2.034 | 1.386 – 3.505 | 402.8 | 87% / 13% | 125 | 0.6 | 0.4 – 0.8 | 3,215 Air Rune, 643 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Water Battlestaff + Air Wave | 1.643 | 1.597 – 1.864 | 1.284 – 2.865 | 369.7 | 82% / 19% | 375 | 1.7 | 1.3 – 2.4 | 3,399 Air Rune, 680 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Water Battlestaff + Air Wave | 2.098 | 2.042 – 2.372 | 1.627 – 3.648 | 377.6 | 87% / 16% | 213 | 1 | 0.7 – 1.3 | 3,355 Air Rune, 671 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Water Battlestaff + Air Wave | 2.093 | 2.041 – 2.342 | 1.692 – 3.325 | 313.9 | 78% / 1% | 399 | 1.8 | 1.4 – 2.5 | 3,709 Air Rune, 742 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Water Battlestaff + Air Wave | 2.079 | 2.024 – 2.36 | 1.619 – 3.938 | 374.2 | 82% / 24% | 1,219 | 5.5 | 4.2 – 7.6 | 3,374 Air Rune, 675 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Water Battlestaff + Air Wave | 2.525 | 2.456 – 2.813 | 2.036 – 3.825 | 324.7 | 83% / 22% | 734 | 3.3 | 2.5 – 4.5 | 3,649 Air Rune, 730 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Water Battlestaff + Water Blast | 1.41 | 1.389 – 1.532 | 1.167 – 2.042 | 211.5 | 51% / 46% | 5,423 | 24.5 | 19.3 – 32 | 3,423 Water Rune, 1,711 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Water Battlestaff + Air Wave | 3.077 | 3.026 – 3.275 | 2.573 – 3.817 | 173.1 | 78% / 34% | 2,513 | 11.3 | 8.9 – 14.8 | 4,492 Air Rune, 898 Death Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Water Battlestaff + Air Wave | 2.558 | 2.503 – 2.827 | 2.064 – 3.632 | 287.8 | 75% / 28% | 1,994 | 9 | 7 – 12 | 3,854 Air Rune, 771 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Water Battlestaff + Air Wave | 1.87 | 1.838 – 2.034 | 1.535 – 2.71 | 240.4 | 58% / 19% | 2,197 | 9.9 | 7.7 – 13.1 | 4,118 Air Rune, 824 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Water Battlestaff + Water Blast | 1.743 | 1.733 – 1.857 | 1.452 – 2.232 | 120.7 | 45% / 25% | 5,504 | 24.9 | 19.6 – 32.1 | 3,827 Water Rune, 1,914 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Water Battlestaff + Air Wave | 1.091 | 1.087 – 1.166 | 0.905 – 1.426 | 98.2 | 29% / 69% | 28,601 | 129.2 | 102.5 – 166.5 | 4,909 Air Rune, 982 Death Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Water Battlestaff + Air Wave | 0.765 | 0.762 – 0.815 | 0.641 – 0.942 | 49.2 | 18% / 67% | 44,970 | 203.2 | 163.2 – 265.3 | 5,181 Air Rune, 1,036 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Water Battlestaff + Air Wave | 3.054 | 3.005 – 3.279 | 2.543 – 3.949 | 183.3 | 71% / 46% | 8,014 | 36.2 | 28.5 – 47.2 | 4,436 Air Rune, 887 Death Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Water Battlestaff + Air Wave | 2.106 | 2.086 – 2.271 | 1.752 – 2.956 | 189.6 | 55% / 52% | 16,903 | 76.4 | 60 – 99.7 | 4,400 Air Rune, 880 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Water Battlestaff + Water Blast | 0.972 | 0.963 – 1.02 | 0.801 – 1.136 | 29.2 | 25% / 39% | 14,639 | 66.1 | 53.2 – 86.6 | 4,234 Water Rune, 2,117 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Water Battlestaff + Air Wave | 0.594 | 0.591 – 0.629 | 0.492 – 0.714 | 28.1 | 13% / 74% | 59,463 | 268.7 | 216.2 – 351.4 | 5,298 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Water Battlestaff + Air Wave | 1.246 | 1.237 – 1.322 | 1.04 – 1.534 | 62.3 | 27% / 38% | 15,581 | 70.4 | 56.6 – 91.3 | 5,108 Air Rune, 1,022 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Water Battlestaff + Air Wave | 1.185 | 1.173 – 1.263 | 0.982 – 1.476 | 76.2 | 27% / 38% | 18,981 | 85.8 | 68.5 – 111.9 | 5,031 Air Rune, 1,006 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Water Battlestaff + Air Wave | 0.542 | 0.541 – 0.579 | 0.453 – 0.672 | 40.6 | 13% / 76% | 42,409 | 191.6 | 153.8 – 250.9 | 5,228 Air Rune, 1,046 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Water Battlestaff + Air Wave | 0.701 | 0.698 – 0.742 | 0.58 – 0.84 | 27.4 | 16% / 79% | 76,834 | 347.2 | 279.4 – 453.9 | 5,302 Air Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Water Battlestaff + Air Wave | 0.576 | 0.574 – 0.61 | 0.477 – 0.689 | 21.6 | 13% / 79% | 53,870 | 243.4 | 196.6 – 318.9 | 5,334 Air Rune, 1,067 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Water Battlestaff + Air Wave | 1.046 | 1.04 – 1.119 | 0.871 – 1.383 | 67.2 | 22% / 47% | 25,806 | 116.6 | 93.7 – 151.6 | 5,081 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Water Battlestaff + Air Wave | 1.841 | 1.824 – 1.946 | 1.527 – 2.204 | 66.3 | 35% / 65% | 30,065 | 135.8 | 109.2 – 176.6 | 5,086 Air Rune, 1,017 Death Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Water Battlestaff + Air Wave | 0.299 | 0.333 – 1.203 | 0.267 – 1.579 | 10.8 | 28% / 8% | 31,749 | 143.4 | 112.2 – 184.7 | 5,395 Air Rune, 1,079 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Water Battlestaff + Air Wave | 1.42 | 1.413 – 1.506 | 1.182 – 1.7 | 47.3 | 27% / 69% | 62,971 | 284.5 | 228.5 – 372.1 | 5,191 Air Rune, 1,038 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Water Battlestaff + Air Wave | 2.404 | 2.371 – 2.539 | 1.988 – 2.91 | 94.1 | 49% / 68% | 39,858 | 180.1 | 142.8 – 232.2 | 4,932 Air Rune, 986 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Water Battlestaff + Air Wave | 1.961 | 1.943 – 2.073 | 1.633 – 2.329 | 58.8 | 38% / 67% | 46,098 | 208.3 | 167.5 – 270.6 | 5,128 Air Rune, 1,026 Death Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Water Battlestaff + Water Blast | 0.363 | 0.379 – 0.42 | 0.312 – 0.881 | 10.9 | 18% / 55% | 36,207 | 163.6 | 132 – 213.6 | 4,315 Water Rune, 2,158 Chaos Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Water Battlestaff + Air Wave | 0.532 | 0.529 – 0.56 | 0.44 – 0.628 | 15 | 12% / 82% | 83,872 | 378.9 | 306.4 – 495 | 5,371 Air Rune, 1,074 Death Rune | 0.02 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Water Battlestaff + Air Wave | 1.241 | 1.236 – 1.315 | 1.028 – 1.488 | 37.2 | 24% / 71% | 61,484 | 277.8 | 223 – 364.3 | 5,248 Air Rune, 1,050 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Water Battlestaff + Air Wave | 0.838 | 0.834 – 0.886 | 0.694 – 1.003 | 27.9 | 17% / 56% | 34,992 | 158.1 | 127.2 – 206.8 | 5,299 Air Rune, 1,060 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Water Battlestaff + Air Wave | 0.518 | 0.516 – 0.548 | 0.428 – 0.618 | 17.9 | 12% / 82% | 58,351 | 263.6 | 213.3 – 344.4 | 5,355 Air Rune, 1,071 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Water Battlestaff + Air Wave | 1.473 | 1.466 – 1.558 | 1.22 – 1.757 | 41.4 | 28% / 7% | 40,373 | 182.4 | 146.4 – 238.8 | 5,224 Air Rune, 1,045 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Water Battlestaff + Air Wave | 0.484 | 0.48 – 0.508 | 0.399 – 0.569 | 14.5 | 11% / 82% | 64,630 | 292 | 236.1 – 381.4 | 5,374 Air Rune, 1,075 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Water Battlestaff + Air Wave | 0.594 | 0.592 – 0.628 | 0.492 – 0.707 | 16.2 | 12% / 63% | 77,677 | 351 | 283.9 – 460.9 | 5,364 Air Rune, 1,073 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Water Battlestaff + Air Wave | 0.257 | 0.253 – 0.268 | 0.208 – 0.298 | 2.8 | 7% / 86% | 81,030 | 366.1 | 295.2 – 476.7 | 5,439 Air Rune, 1,088 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Water Battlestaff + Water Blast | 0.382 | 0.377 – 0.399 | 0.311 – 0.445 | 6.5 | 9% / 85% | 89,821 | 405.8 | 327.5 – 529.8 | 4,335 Water Rune, 2,167 Chaos Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Water Battlestaff + Air Wave | 1.526 | 1.518 – 1.619 | 1.276 – 1.833 | 49.1 | 26% / 72% | 58,666 | 265.1 | 212.9 – 346.1 | 5,182 Air Rune, 1,036 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Water Battlestaff + Air Wave | 0.521 | 0.517 – 0.547 | 0.429 – 0.613 | 13 | 12% / 84% | 95,816 | 432.9 | 349.9 – 565.2 | 5,382 Air Rune, 1,076 Death Rune | 1.75 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Water Battlestaff + Air Wave | 0.234 | 0.245 – 0.272 | 0.202 – 0.519 | 8.4 | 11% / 83% | 101,556 | 458.9 | 370.3 – 599.2 | 5,408 Air Rune, 1,082 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Water Battlestaff + Air Wave | 0.653 | 0.648 – 0.685 | 0.537 – 0.766 | 16.8 | 13% / 63% | 44,180 | 199.6 | 161.5 – 262.1 | 5,361 Air Rune, 1,072 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Water Battlestaff + Air Wave | 0.694 | 0.766 – 2.839 | 0.622 – 3.663 | 17.4 | 57% / 72% | 37,986 | 171.6 | 131.8 – 221.2 | 5,358 Air Rune, 1,072 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Water Battlestaff + Air Wave | 0.437 | 0.432 – 0.458 | 0.358 – 0.513 | 10.3 | 1% / 83% | 61,337 | 277.1 | 223.9 – 362.1 | 5,397 Air Rune, 1,079 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Water Battlestaff + Air Wave | 2.019 | 2 – 2.121 | 1.673 – 2.369 | 47.8 | 39% / 72% | 60,710 | 274.3 | 220.3 – 358.6 | 5,189 Air Rune, 1,038 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Water Battlestaff + Air Wave | 0.53 | 0.558 – 0.619 | 0.457 – 1.303 | 17 | 23% / 73% | 82,665 | 373.5 | 299.3 – 487.5 | 5,360 Air Rune, 1,072 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Water Battlestaff + Air Wave | 0.325 | 0.321 – 0.34 | 0.266 – 0.381 | 7 | 7% / 86% | 100,496 | 454.1 | 366.5 – 591.8 | 5,416 Air Rune, 1,083 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Water Battlestaff + Air Wave | 0.533 | 0.557 – 0.618 | 0.459 – 1.259 | 13 | 22% / 75% | 60,836 | 274.9 | 221.6 – 358.9 | 5,382 Air Rune, 1,076 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Water Battlestaff + Air Wave | 1.151 | 1.146 – 1.212 | 0.954 – 1.366 | 28.8 | 22% / 74% | 61,676 | 278.7 | 224.2 – 364.7 | 5,294 Air Rune, 1,059 Death Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Water Battlestaff + Air Wave | 0.492 | 0.516 – 0.572 | 0.423 – 1.161 | 13.4 | 21% / 76% | 98,577 | 445.4 | 359.1 – 581.5 | 5,380 Air Rune, 1,076 Death Rune | 2.35 | Crescent Lake |
| Wyvern | 51 | Empowered | Water Battlestaff + Air Wave | 1.483 | 1.463 – 1.546 | 1.211 – 1.726 | 20.5 | 28% / 77% | 70,849 | 320.1 | 258.8 – 419.6 | 5,340 Air Rune, 1,068 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Water Battlestaff + Air Wave | 0.379 | 0.374 – 0.397 | 0.31 – 0.446 | 7.6 | 9% / 84% | 105,847 | 478.2 | 386.1 – 624.5 | 5,412 Air Rune, 1,082 Death Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Water Battlestaff + Air Wave | 0.199 | 0.197 – 0.209 | 0.164 – 0.235 | 6.4 | 4% / 85% | 139,133 | 628.6 | 507.3 – 820.6 | 5,419 Air Rune, 1,084 Death Rune | 22.68 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Water Battlestaff + Air Wave | 1.048 | 1.039 – 1.1 | 0.863 – 1.227 | 20.5 | 2% / 77% | 72,491 | 327.5 | 264.8 – 429.3 | 5,341 Air Rune, 1,068 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Water Battlestaff + Air Wave | 0.474 | 0.472 – 0.498 | 0.391 – 0.558 | 10.7 | 9% / 76% | 93,472 | 422.3 | 341.2 – 552.9 | 5,395 Air Rune, 1,079 Death Rune | 15.24 | Sea Cliffside |
| Culfish | 54 | Empowered | Water Battlestaff + Air Wave | 0.263 | 0.275 – 0.305 | 0.227 – 0.61 | 6.8 | 12% / 68% | 89,300 | 403.5 | 325.4 – 527.4 | 5,417 Air Rune, 1,083 Death Rune | 5.33 | Crescent Lake |
| Gas Ball | 54 | Empowered | Water Battlestaff + Water Blast | 0.363 | 0.363 – 0.385 | 0.301 – 0.438 | 16.4 | 8% / 72% | 109,975 | 496.9 | 401.9 – 652.5 | 4,291 Water Rune, 2,145 Chaos Rune | 15.75 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Water Battlestaff + Air Wave | 0.059 | 0.065 – 0.874 | 0.052 – 1.146 | 1.1 | 19% / 68% | 55,777 | 252 | 202.7 – 327.8 | 5,448 Air Rune, 1,090 Death Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Water Battlestaff + Air Wave | 0.994 | 0.983 – 1.039 | 0.818 – 1.163 | 19 | 19% / 77% | 93,703 | 423.4 | 342.7 – 555.3 | 5,349 Air Rune, 1,070 Death Rune | 0.06 | Towering Divide |
| Green Dragon | 55 | Empowered | Water Battlestaff + Water Blast | 0.253 | 0.249 – 0.264 | 0.205 – 0.294 | 3.1 | 7% / 87% | 133,573 | 603.5 | 486.7 – 786 | 4,350 Water Rune, 2,175 Chaos Rune | 38.43 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Water Battlestaff + Air Wave | 0.467 | 0.46 – 0.489 | 0.382 – 0.548 | 8.2 | 1% / 71% | 64,175 | 290 | 234.1 – 379 | 5,409 Air Rune, 1,082 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Water Battlestaff + Air Wave | 0.218 | 0.215 – 0.228 | 0.178 – 0.256 | 4.1 | 5% / 85% | 138,240 | 624.6 | 503.8 – 814 | 5,432 Air Rune, 1,086 Death Rune | 43.12 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Water Battlestaff + Air Wave | 0.66 | 0.689 – 0.766 | 0.569 – 1.623 | 15.2 | 3% / 78% | 94,378 | 426.4 | 342.3 – 556.4 | 5,370 Air Rune, 1,074 Death Rune | 9.83 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Water Battlestaff + Water Blast | 0.274 | 0.27 – 0.286 | 0.223 – 0.319 | 4.3 | 7% / 87% | 126,727 | 572.6 | 461.9 – 746.4 | 4,344 Water Rune, 2,172 Chaos Rune | 40.95 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Water Battlestaff + Air Wave | 0.036 | 0.039 – 1.621 | 0.032 – 2.129 | 0.6 | 38% / 8% | 119,120 | 538.2 | 426.7 – 694.5 | 5,451 Air Rune, 1,090 Death Rune | 24.19 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Water Battlestaff + Air Wave | 0.466 | 0.46 – 0.486 | 0.379 – 0.542 | 5.2 | 1% / 71% | 100,174 | 452.6 | 365.2 – 592.1 | 5,425 Air Rune, 1,085 Death Rune | 38.64 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Water Battlestaff + Air Wave | 1.328 | 1.31 – 1.388 | 1.092 – 1.552 | 19.6 | 23% / 81% | 81,787 | 369.5 | 299 – 484.5 | 5,346 Air Rune, 1,069 Death Rune | 0.04 | Desert Plains |
| Stone Elemental | 60 | Empowered | Water Battlestaff + Air Wave | 0.022 | 0.025 – 0.531 | 0.02 – 0.703 | 0.4 | 13% / 88% | 103,566 | 467.9 | 376.2 – 608.3 | 5,452 Air Rune, 1,090 Death Rune | 6.32 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Water Battlestaff + Air Wave | 0.29 | 0.32 – 1.267 | 0.258 – 1.667 | 5.2 | 26% / 79% | 102,672 | 463.9 | 373.2 – 603 | 5,426 Air Rune, 1,085 Death Rune | 8.55 | Mausoleum |
| Spiky Slug | 61 | Empowered | Water Battlestaff + Water Blast | 0.062 | 0.069 – 0.474 | 0.055 – 0.629 | 0.9 | 13% / 75% | 119,196 | 538.6 | 433.1 – 703.5 | 4,360 Water Rune, 2,180 Chaos Rune | 45.83 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Water Battlestaff + Air Wave | 0.727 | 0.755 – 0.832 | 0.625 – 1.414 | 10.7 | 26% / 8% | 123,296 | 557.1 | 450.1 – 727.5 | 5,395 Air Rune, 1,079 Death Rune | 45.1 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Water Battlestaff + Air Wave | 0.221 | 0.228 – 0.253 | 0.19 – 0.414 | 3.2 | 8% / 74% | 119,269 | 538.9 | 433.8 – 704.4 | 5,436 Air Rune, 1,087 Death Rune | 49.88 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Water Battlestaff + Air Wave | 0.156 | 0.162 – 0.179 | 0.135 – 0.281 | 2.3 | 6% / 87% | 128,043 | 578.5 | 465.9 – 752.6 | 5,442 Air Rune, 1,088 Death Rune | 60.45 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Water Battlestaff + Air Wave | 0.376 | 0.371 – 0.393 | 0.307 – 0.439 | 5.6 | 8% / 74% | 109,882 | 496.5 | 400.6 – 649.4 | 5,423 Air Rune, 1,085 Death Rune | 49.22 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Water Battlestaff + Air Wave | 0.46 | 0.451 – 0.478 | 0.373 – 0.533 | 3.8 | 12% / 84% | 106,363 | 480.6 | 387.6 – 627.4 | 5,434 Air Rune, 1,087 Death Rune | 10.27 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Water Battlestaff + Air Wave | 0.597 | 0.589 – 0.623 | 0.487 – 0.696 | 7.9 | 12% / 82% | 146,546 | 662.1 | 534.5 – 865.2 | 5,411 Air Rune, 1,082 Death Rune | 57.51 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Water Battlestaff + Air Wave | 0.228 | 0.236 – 0.262 | 0.196 – 0.433 | 3.2 | 9% / 74% | 123,910 | 559.9 | 450.7 – 731.8 | 5,437 Air Rune, 1,087 Death Rune | 57.68 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Water Battlestaff + Air Wave | 0.731 | 0.721 – 0.762 | 0.596 – 0.852 | 11 | 14% / 8% | 129,077 | 583.2 | 471.3 – 763.6 | 5,394 Air Rune, 1,079 Death Rune | 33.74 | Towering Divide |
| Blue Dragon | 65 | Empowered | Water Battlestaff + Water Blast | 0.178 | 0.175 – 0.185 | 0.144 – 0.207 | 1.9 | 5% / 89% | 168,210 | 760 | 612.7 – 984.5 | 4,355 Water Rune, 2,178 Chaos Rune | 98.37 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Water Battlestaff + Air Wave | 0.206 | 0.203 – 0.215 | 0.167 – 0.239 | 2.6 | 4% / 89% | 172,958 | 781.5 | 630.1 – 1,015.6 | 5,440 Air Rune, 1,088 Death Rune | 110.09 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.277 | 0 – 0.366 | — | 9% / 89% |  |  | 574.7 – 922.2 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Water Battlestaff + Air Wave | 0.206 | 0.203 – 0.215 | 0.168 – 0.24 | 2.5 | 4% / 89% | 163,829 | 740.2 | 596.8 – 960.3 | 5,441 Air Rune, 1,088 Death Rune | 90.01 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Water Battlestaff + Water Blast | 0.208 | 0.205 – 0.217 | 0.169 – 0.242 | 2.6 | 6% / 88% | 173,076 | 782 | 630.5 – 1,018.1 | 4,352 Water Rune, 2,176 Chaos Rune | 132.15 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Water Battlestaff + Air Wave | 0.483 | 0.476 – 0.504 | 0.393 – 0.562 | 5.5 | 1% / 83% | 136,794 | 618.1 | 498.7 – 807 | 5,424 Air Rune, 1,085 Death Rune | 82.64 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Water Battlestaff + Air Wave | 0.324 | 0.319 – 0.338 | 0.263 – 0.377 | 3.6 | 7% / 77% | 111,574 | 504.1 | 406.6 – 659.1 | 5,434 Air Rune, 1,087 Death Rune | 46.69 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Water Battlestaff + Air Wave | 0.467 | 0.46 – 0.487 | 0.379 – 0.543 | 4.9 | 1% / 83% | 167,088 | 754.9 | 609 – 985.6 | 5,427 Air Rune, 1,086 Death Rune | 93.32 | Desert Plains |
| Sea Drake | 70 | Empowered | Water Battlestaff + Air Wave | 0.295 | 0.29 – 0.307 | 0.239 – 0.343 | 2.2 | 7% / 82% | 152,340 | 688.3 | 554.9 – 898.6 | 5,442 Air Rune, 1,088 Death Rune | 85.15 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 1.025 | 0 – 1.353 | — | 28% / 84% |  |  | 470.1 – 777.1 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Water Battlestaff + Air Wave | 0.989 | 0.974 – 1.03 | 0.806 – 1.148 | 10.7 | 21% / 82% | 139,028 | 628.2 | 507.6 – 820.6 | 5,395 Air Rune, 1,079 Death Rune | 68.71 | Glowing Depths |
| Glowsquid | 72 | Empowered | Water Battlestaff + Air Wave | 0.303 | 0.298 – 0.316 | 0.246 – 0.352 | 3.1 | 7% / 77% | 122,623 | 554 | 446.8 – 724.1 | 5,437 Air Rune, 1,088 Death Rune | 53.96 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Water Battlestaff + Air Wave | 0.911 | 0.898 – 0.95 | 0.742 – 1.057 | 8.8 | 2% / 83% | 149,964 | 677.6 | 547.1 – 885.6 | 5,406 Air Rune, 1,081 Death Rune | 79.54 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Water Battlestaff + Air Wave | 0.288 | 0.283 – 0.3 | 0.234 – 0.334 | 2.6 | 7% / 78% | 124,669 | 563.3 | 454.2 – 736 | 5,440 Air Rune, 1,088 Death Rune | 56.66 | Glowing Depths |
| Sand Drake | 73 | Empowered | Water Battlestaff + Air Wave | 0.859 | 0.847 – 0.896 | 0.699 – 0.999 | 8.5 | 16% / 84% | 192,154 | 868.2 | 701 – 1,133.7 | 5,407 Air Rune, 1,082 Death Rune | 148.66 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Water Battlestaff + Air Wave | 0.26 | 0.255 – 0.271 | 0.211 – 0.302 | 1.9 | 7% / 78% | 127,859 | 577.7 | 465.7 – 754.4 | 5,444 Air Rune, 1,089 Death Rune | 61.58 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.653 | 0 – 0.857 | — | 25% / 86% |  |  | 430.9 – 709.8 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Water Battlestaff + Air Wave | 0.224 | 0.221 – 0.234 | 0.182 – 0.261 | 2 | 5% / 81% | 156,368 | 706.5 | 569.6 – 922.7 | 5,443 Air Rune, 1,089 Death Rune | 115.25 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Water Battlestaff + Air Wave | 0.145 | 0.142 – 0.151 | 0.118 – 0.169 | 0.3 | 5% / 83% | 137,495 | 621.2 | 500.6 – 810.9 | 5,453 Air Rune, 1,090 Death Rune | 68.65 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Water Battlestaff + Water Blast | 0.119 | 0.116 – 0.123 | 0.096 – 0.138 | 0.8 | 4% / 9% | 200,521 | 906 | 730.2 – 1,171.7 | 4,360 Water Rune, 2,180 Chaos Rune | 169.16 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Water Battlestaff + Air Wave | 0.131 | 0.129 – 0.136 | 0.106 – 0.152 | 1.5 | 3% / 9% | 205,664 | 929.2 | 749.1 – 1,201 | 5,446 Air Rune, 1,089 Death Rune | 143 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Water Battlestaff + Air Wave | 0.13 | 0.134 – 0.148 | 0.112 – 0.226 | 1.3 | 4% / 82% | 174,222 | 787.2 | 634.1 – 1,027.5 | 5,448 Air Rune, 1,090 Death Rune | 156.36 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Water Battlestaff + Air Wave | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 1.3 | 4% / 81% | 232,929 | 1,052.4 | 848.3 – 1,374.5 | 5,448 Air Rune, 1,090 Death Rune | 256.08 | Windy Plains |
| Baby Wurm | 79 | Empowered | Water Battlestaff + Air Wave | 0 | 0 – 0.807 | 0 – 1.058 | — | 23% / 86% |  |  | 739.1 – 1,223.3 | 0 Air Rune, 0 Death Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Water Battlestaff + Water Blast | 0.132 | 0.137 – 0.15 | 0.114 – 0.214 | 1.3 | 5% / 81% | 156,809 | 708.5 | 570.8 – 925.3 | 4,358 Water Rune, 2,179 Chaos Rune | 117.16 | Dreary Barrens |
| Nightwing | 79 | Empowered | Water Battlestaff + Air Wave | 0.038 | 0.042 – 0.228 | 0.033 – 0.303 | 0.4 | 7% / 9% | 180,429 | 815.2 | 655.8 – 1,054.7 | 5,452 Air Rune, 1,090 Death Rune | 144.34 | Dreary Barrens |
| Vampire | 79 | Empowered | Water Battlestaff + Air Wave | 0.46 | 0.451 – 0.478 | 0.374 – 0.533 | 4.7 | 1% / 85% | 157,564 | 711.9 | 574.3 – 928.6 | 5,428 Air Rune, 1,086 Death Rune | 107.63 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Water Battlestaff + Air Wave | 0.15 | 0.146 – 0.155 | 0.121 – 0.174 | 0.9 | 4% / 83% | 203,129 | 917.8 | 739.7 – 1,198 | 5,450 Air Rune, 1,090 Death Rune | 214.32 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Water Battlestaff + Water Blast | 0.089 | 0.088 – 0.093 | 0.072 – 0.104 | 0.5 | 3% / 9% | 213,580 | 965 | 777.7 – 1,248.3 | 4,361 Water Rune, 2,181 Chaos Rune | 233.7 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Water Battlestaff + Air Wave | 0.632 | 0.62 – 0.656 | 0.513 – 0.733 | 3.8 | 14% / 91% | 235,140 | 1,062.4 | 856.9 – 1,366.4 | 5,434 Air Rune, 1,087 Death Rune | 238.53 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Water Battlestaff + Air Wave | 0.011 | 0.012 – 0.224 | 0.01 – 0.295 | 0.1 | 7% / 9% | 226,791 | 1,024.7 | 824.1 – 1,326 | 5,454 Air Rune, 1,091 Death Rune | 194.09 | Dreary Barrens |
| Moongazer | 81 | Empowered | Water Battlestaff + Air Wave | 0.132 | 0.135 – 0.147 | 0.114 – 0.191 | 0.8 | 4% / 83% | 80,147 | 362.1 | 291.8 – 472.7 | 5,450 Air Rune, 1,090 Death Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Water Battlestaff + Air Wave | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 0.9 | 4% / 91% | 260,153 | 1,175.4 | 947.4 – 1,517.9 | 5,450 Air Rune, 1,090 Death Rune | 271.7 | Windy Plains |
| Elder Vampire | 82 | Empowered | Water Battlestaff + Air Wave | 0.405 | 0.398 – 0.422 | 0.329 – 0.469 | 3 | 1% / 85% | 240,685 | 1,087.5 | 876.9 – 1,416.2 | 5,438 Air Rune, 1,088 Death Rune | 261.33 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Water Battlestaff + Air Wave | 0 | 0 – 0.859 | 0 – 1.13 | — | 22% / 86% |  |  | 622.3 – 1,020.1 | 0 Air Rune, 0 Death Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Water Battlestaff + Air Wave | 0.522 | 0.512 – 0.543 | 0.424 – 0.606 | 3.4 | 13% / 86% | 213,640 | 965.3 | 778.5 – 1,257.4 | 5,436 Air Rune, 1,087 Death Rune | 246.9 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Water Battlestaff + Air Wave | 0.001 | 0.001 – 0.339 | 0.001 – 0.432 | 0 | 12% / 87% | 220,137 | 994.6 | 800.8 – 1,292.8 | 5,454 Air Rune, 1,091 Death Rune | 238.93 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Water Battlestaff + Air Wave | 0.096 | 0.097 – 0.105 | 0.083 – 0.122 | 0.3 | 3% / 85% | 223,466 | 1,009.7 | 813.6 – 1,312.5 | 5,453 Air Rune, 1,091 Death Rune | 264.63 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Water Battlestaff + Air Wave | 0.158 | 0.163 – 0.18 | 0.136 – 0.266 | 1.5 | 5% / 81% | 198,083 | 895 | 721 – 1,168.8 | 5,446 Air Rune, 1,089 Death Rune | 216.57 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Water Battlestaff + Air Wave | 0.12 | 0.118 – 0.124 | 0.098 – 0.139 | 0.8 | 3% / 83% | 262,907 | 1,187.9 | 957.4 – 1,550.5 | 5,450 Air Rune, 1,090 Death Rune | 324.18 | Windy Plains |
| Black Dragon | 85 | Empowered | Water Battlestaff + Water Blast | 0.086 | 0.084 – 0.089 | 0.07 – 0.1 | 0.5 | 3% / 91% | 245,450 | 1,109 | 893.8 – 1,427.4 | 4,361 Water Rune, 2,181 Chaos Rune | 313.24 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Water Battlestaff + Air Wave | 0.097 | 0.095 – 0.1 | 0.079 – 0.112 | 0.6 | 3% / 91% | 294,564 | 1,330.9 | 1,072.6 – 1,717.6 | 5,451 Air Rune, 1,090 Death Rune | 356.62 | Windy Plains |
| Blood Imp | 86 | Empowered | Water Battlestaff + Air Wave | 0.257 | 0.252 – 0.266 | 0.208 – 0.298 | 1.6 | 7% / 87% | 211,018 | 953.4 | 768.6 – 1,240.4 | 5,446 Air Rune, 1,089 Death Rune | 181.32 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Water Battlestaff + Water Blast | 0.129 | 0.126 – 0.134 | 0.105 – 0.15 | 0.8 | 4% / 83% | 221,087 | 998.9 | 805.1 – 1,303.9 | 4,360 Water Rune, 2,180 Chaos Rune | 276.99 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Water Battlestaff + Water Blast | 0.407 | 0.4 – 0.423 | 0.331 – 0.473 | 2.2 | 12% / 87% | 223,412 | 1,009.4 | 813.8 – 1,313.9 | 4,354 Water Rune, 2,177 Chaos Rune | 271.1 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Water Battlestaff + Air Wave | 0.238 | 0.233 – 0.247 | 0.193 – 0.276 | 1.3 | 7% / 87% | 238,749 | 1,078.7 | 869.5 – 1,403.2 | 5,448 Air Rune, 1,090 Death Rune | 273.59 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Water Battlestaff + Water Blast | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 0.4 | 3% / 91% | 253,116 | 1,143.7 | 921.7 – 1,471.7 | 4,362 Water Rune, 2,181 Chaos Rune | 331.55 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Water Battlestaff + Air Wave | 0.223 | 0.218 – 0.231 | 0.181 – 0.258 | 1 | 6% / 87% | 244,087 | 1,102.8 | 888.9 – 1,434.3 | 5,449 Air Rune, 1,090 Death Rune | 301.37 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Water Battlestaff + Air Wave | 0.286 | 0.28 – 0.296 | 0.232 – 0.331 | 1.6 | 8% / 86% | 254,820 | 1,151.3 | 928.1 – 1,498 | 5,445 Air Rune, 1,089 Death Rune | 320.85 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Water Battlestaff + Air Wave | 0.071 | 0.069 – 0.073 | 0.057 – 0.082 | 0.3 | 2% / 91% | 271,192 | 1,225.3 | 987.5 – 1,576.8 | 5,453 Air Rune, 1,090 Death Rune | 354.63 | Bloodlands |
| Blood Summoner | 90 | Empowered | Water Battlestaff + Air Wave | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 0.6 | 4% / 84% | 245,638 | 1,109.9 | 894.5 – 1,448.7 | 5,451 Air Rune, 1,090 Death Rune | 315.64 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Water Battlestaff + Air Wave | 0.088 | 0.086 – 0.091 | 0.072 – 0.102 | 0.5 | 3% / 9% | 260,411 | 1,176.6 | 948.2 – 1,522.1 | 5,452 Air Rune, 1,090 Death Rune | 351.39 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Water Battlestaff + Water Blast | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.1 | 2% / 92% | 246,816 | 1,115.2 | 898.6 – 1,435.1 | 4,363 Water Rune, 2,182 Chaos Rune | 323.21 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Water Battlestaff + Air Wave | 0.133 | 0.13 – 0.138 | 0.108 – 0.154 | 0.7 | 4% / 83% | 245,097 | 1,107.4 | 892.5 – 1,445.5 | 5,451 Air Rune, 1,090 Death Rune | 327.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Water Battlestaff + Air Wave | 0.267 | 0.262 – 0.277 | 0.217 – 0.31 | 1.4 | 8% / 86% | 266,106 | 1,202.3 | 969.2 – 1,564.1 | 5,447 Air Rune, 1,089 Death Rune | 348.21 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Water Battlestaff + Air Wave | 0.093 | 0.091 – 0.097 | 0.076 – 0.108 | 0.2 | 3% / 86% | 220,330 | 995.5 | 802.2 – 1,294 | 5,453 Air Rune, 1,091 Death Rune | 252.37 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Water Battlestaff + Air Wave | 0.465 | 0.456 – 0.482 | 0.378 – 0.54 | 2.4 | 13% / 86% | 268,271 | 1,212.1 | 977.3 – 1,577.9 | 5,441 Air Rune, 1,088 Death Rune | 353.73 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Water Battlestaff + Air Wave | 0.081 | 0.079 – 0.083 | 0.065 – 0.093 | 0.5 | 2% / 91% | 352,268 | 1,591.6 | 1,282.7 – 2,048.2 | 5,452 Air Rune, 1,090 Death Rune | 502.54 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Water Battlestaff + Air Wave | 0 | 0 – 0.497 | 0 – 0.653 | — | 17% / 89% |  |  | 732.1 – 1,180.1 | 0 Air Rune, 0 Death Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Water Battlestaff + Air Wave | 0 | 0 – 0.327 | 0 – 0.429 | — | 11% / 87% |  |  | 796.2 – 1,292.2 | 0 Air Rune, 0 Death Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Water Battlestaff + Air Wave | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 0.1 | 3% / 92% | 237,040 | 1,071 | 863.1 – 1,378.3 | 5,454 Air Rune, 1,091 Death Rune | 300.32 | Storm Valley |
| Storm Elemental | 92 | Empowered | Water Battlestaff + Air Wave | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 0.6 | 3% / 85% | 188,160 | 850.1 | 685.2 – 1,106.5 | 5,451 Air Rune, 1,090 Death Rune | 179.58 | Storm Valley |
| Storm Fang | 92 | Empowered | Water Battlestaff + Air Wave | 0.225 | 0.221 – 0.234 | 0.183 – 0.262 | 1.4 | 6% / 88% | 263,931 | 1,192.5 | 961.3 – 1,551.3 | 5,447 Air Rune, 1,089 Death Rune | 306.05 | Storm Valley |
| Storm Lynx | 92 | Empowered | Water Battlestaff + Air Wave | 0.08 | 0.078 – 0.083 | 0.065 – 0.093 | 0.5 | 3% / 92% | 268,040 | 1,211.1 | 976 – 1,558.4 | 5,452 Air Rune, 1,090 Death Rune | 332.22 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Water Battlestaff + Air Wave | 0.078 | 0.077 – 0.081 | 0.064 – 0.091 | 0.5 | 2% / 91% | 314,198 | 1,419.6 | 1,144.1 – 1,826.8 | 5,452 Air Rune, 1,090 Death Rune | 449.16 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Water Battlestaff + Air Wave | 0.448 | 0.44 – 0.466 | 0.364 – 0.52 | 2.6 | 11% / 88% | 234,511 | 1,059.6 | 854.4 – 1,379.5 | 5,440 Air Rune, 1,088 Death Rune | 327.89 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Water Battlestaff + Air Wave | 0.22 | 0.215 – 0.228 | 0.178 – 0.255 | 1.4 | 6% / 87% | 235,333 | 1,063.3 | 857.1 – 1,383.2 | 5,447 Air Rune, 1,089 Death Rune | 264.04 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.141 | 0 – 0.186 | — | 6% / 91% |  |  | 838.3 – 1,336.1 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.188 | 0 – 0.248 | — | 7% / 84% |  |  | 752.2 – 1,250.1 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Water Battlestaff + Air Wave | 0.116 | 0.114 – 0.12 | 0.094 – 0.135 | 0.7 | 3% / 85% | 287,047 | 1,297 | 1,045.3 – 1,686.3 | 5,451 Air Rune, 1,090 Death Rune | 406.6 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Water Battlestaff + Air Wave | 0.359 | 0.352 – 0.372 | 0.292 – 0.417 | 1.3 | 11% / 88% | 213,194 | 963.3 | 776.5 – 1,253 | 5,448 Air Rune, 1,090 Death Rune | 251 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.603 | 0 – 0.79 | — | 21% / 87% |  |  | 760.3 – 1,238.2 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.123 | 0 – 0.162 | — | 5% / 91% |  |  | 844.5 – 1,346.2 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Water Battlestaff + Water Blast | 0 | 0 – 0.173 | 0 – 0.228 | — | 7% / 84% |  |  | 611.2 – 1,015.9 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Water Battlestaff + Air Wave | 0.197 | 0.193 – 0.204 | 0.16 – 0.228 | 0.7 | 6% / 88% | 273,685 | 1,236.6 | 996.6 – 1,607.9 | 5,451 Air Rune, 1,090 Death Rune | 361.66 | Drowned Abyss |
| Drowned One | 95 | Empowered | Water Battlestaff + Air Wave | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 0.5 | 3% / 85% | 273,150 | 1,234.2 | 994.6 – 1,604.5 | 5,452 Air Rune, 1,090 Death Rune | 368.12 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Water Battlestaff + Air Wave | 0.062 | 0.06 – 0.064 | 0.05 – 0.072 | 0.3 | 2% / 91% | 240,190 | 1,085.2 | 874.6 – 1,396.6 | 5,453 Air Rune, 1,091 Death Rune | 262.56 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Water Battlestaff + Air Wave | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.4 | 3% / 85% | 238,472 | 1,077.5 | 868.3 – 1,400.7 | 5,452 Air Rune, 1,090 Death Rune | 322.73 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Water Battlestaff + Air Wave | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 0 | 3% / 87% | 147,326 | 665.7 | 536.4 – 865.2 | 5,454 Air Rune, 1,091 Death Rune | 167.14 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Mystic Water Wand + Air Wave | 0.766 | 0.74 – 0.893 | 0.569 – 2.278 | 492.6 | 9% / 9% | 24 | 0.1 | 0.1 – 0.1 | 3,319 Air Rune, 664 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Mystic Water Wand + Air Wave | 0.722 | 0.699 – 0.835 | 0.544 – 1.879 | 464.3 | 87% / 12% | 160 | 0.7 | 0.5 – 1 | 3,511 Air Rune, 702 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Mystic Water Wand + Air Wave | 0.756 | 0.736 – 0.882 | 0.563 – 2.281 | 485.9 | 86% / 5% | 46 | 0.2 | 0.1 – 0.3 | 3,364 Air Rune, 673 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Mystic Water Wand + Air Wave | 1.352 | 1.305 – 1.541 | 1.03 – 2.442 | 434.4 | 87% / 13% | 111 | 0.5 | 0.4 – 0.7 | 3,714 Air Rune, 743 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Mystic Water Wand + Air Wave | 1.232 | 1.203 – 1.407 | 0.957 – 2.003 | 395.9 | 81% / 17% | 338 | 1.5 | 1.2 – 2.1 | 3,976 Air Rune, 795 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Mystic Water Wand + Air Wave | 1.545 | 1.509 – 1.755 | 1.2 – 2.527 | 397.3 | 84% / 15% | 194 | 0.9 | 0.7 – 1.2 | 3,966 Air Rune, 793 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Mystic Water Wand + Air Wave | 1.55 | 1.503 – 1.719 | 1.247 – 2.299 | 332.1 | 74% / 9% | 366 | 1.6 | 1.3 – 2.3 | 4,410 Air Rune, 882 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Mystic Water Wand + Air Wave | 1.482 | 1.443 – 1.686 | 1.149 – 2.596 | 381.1 | 75% / 23% | 1,136 | 5.1 | 3.9 – 7.1 | 4,077 Air Rune, 815 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Mystic Water Wand + Air Wave | 1.79 | 1.738 – 1.984 | 1.442 – 2.61 | 328.8 | 77% / 21% | 687 | 3.1 | 2.4 – 4.3 | 4,432 Air Rune, 886 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Mystic Water Wand + Water Blast | 1.001 | 0.986 – 1.087 | 0.828 – 1.449 | 214.6 | 49% / 43% | 5,090 | 23 | 18.1 – 30.1 | 4,167 Water Rune, 2,083 Chaos Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Mystic Water Wand + Air Wave | 2.06 | 2.027 – 2.187 | 1.716 – 2.523 | 165.5 | 67% / 32% | 2,390 | 10.8 | 8.4 – 14.1 | 5,542 Air Rune, 1,108 Death Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Mystic Water Wand + Air Wave | 1.938 | 1.891 – 2.143 | 1.567 – 2.732 | 311.4 | 79% / 27% | 1,815 | 8.2 | 6.4 – 11.1 | 4,550 Air Rune, 910 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Mystic Water Wand + Air Wave | 1.237 | 1.219 – 1.342 | 1.018 – 1.733 | 227.2 | 49% / 18% | 2,107 | 9.5 | 7.5 – 12.5 | 5,123 Air Rune, 1,025 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Mystic Water Wand + Water Blast | 1.076 | 1.067 – 1.145 | 0.893 – 1.355 | 106.4 | 36% / 23% | 5,272 | 23.8 | 18.8 – 30.7 | 4,755 Water Rune, 2,378 Chaos Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Mystic Water Wand + Air Wave | 0.7 | 0.695 – 0.746 | 0.581 – 0.881 | 90 | 24% / 68% | 28,218 | 127.5 | 101 – 164.9 | 6,055 Air Rune, 1,211 Death Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Mystic Water Wand + Air Wave | 0.564 | 0.56 – 0.598 | 0.472 – 0.687 | 51.8 | 17% / 65% | 43,688 | 197.4 | 158.6 – 257.4 | 6,315 Air Rune, 1,263 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Mystic Water Wand + Air Wave | 2.453 | 2.407 – 2.63 | 2.032 – 3.071 | 210.2 | 76% / 43% | 7,296 | 33 | 26 – 43 | 5,238 Air Rune, 1,048 Death Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Mystic Water Wand + Air Wave | 1.813 | 1.785 – 1.966 | 1.491 – 2.485 | 233.1 | 65% / 5% | 15,184 | 68.6 | 53.7 – 90.1 | 5,082 Air Rune, 1,016 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Mystic Water Wand + Water Blast | 0.614 | 0.608 – 0.642 | 0.506 – 0.716 | 26.3 | 2% / 37% | 13,836 | 62.5 | 50.3 – 81.7 | 5,190 Water Rune, 2,595 Chaos Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Mystic Water Wand + Air Wave | 0.424 | 0.422 – 0.451 | 0.351 – 0.511 | 28.7 | 13% / 73% | 58,414 | 263.9 | 212.3 – 345.4 | 6,472 Air Rune, 1,294 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Mystic Water Wand + Air Wave | 0.775 | 0.77 – 0.822 | 0.646 – 0.928 | 55.4 | 21% / 36% | 14,793 | 66.8 | 53.7 – 87 | 6,290 Air Rune, 1,258 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Mystic Water Wand + Air Wave | 0.718 | 0.712 – 0.763 | 0.598 – 0.886 | 65.9 | 21% / 36% | 18,089 | 81.7 | 65.7 – 106.2 | 6,219 Air Rune, 1,244 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Mystic Water Wand + Air Wave | 0.394 | 0.393 – 0.421 | 0.329 – 0.488 | 42.2 | 13% / 75% | 41,708 | 188.4 | 151.3 – 246.6 | 6,380 Air Rune, 1,276 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Mystic Water Wand + Air Wave | 0.436 | 0.433 – 0.46 | 0.361 – 0.517 | 24.4 | 13% / 78% | 76,161 | 344.1 | 277.3 – 450.3 | 6,501 Air Rune, 1,300 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Mystic Water Wand + Air Wave | 0.427 | 0.424 – 0.449 | 0.353 – 0.506 | 22.9 | 12% / 78% | 53,151 | 240.2 | 193.8 – 314.4 | 6,511 Air Rune, 1,302 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Mystic Water Wand + Air Wave | 0.655 | 0.651 – 0.698 | 0.546 – 0.831 | 60.2 | 18% / 45% | 24,505 | 110.7 | 89 – 143.7 | 6,258 Air Rune, 1,252 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Mystic Water Wand + Air Wave | 1.899 | 1.871 – 1.993 | 1.567 – 2.261 | 97.7 | 5% / 63% | 28,220 | 127.5 | 101.2 – 164.3 | 6,003 Air Rune, 1,201 Death Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Mystic Water Wand + Air Wave | 0.127 | 0.14 – 0.752 | 0.113 – 0.987 | 6.5 | 23% / 79% | 31,523 | 142.4 | 111.5 – 183.4 | 6,622 Air Rune, 1,324 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Mystic Water Wand + Air Wave | 1.561 | 1.542 – 1.641 | 1.294 – 1.852 | 74.3 | 4% / 67% | 59,742 | 269.9 | 215.9 – 351.9 | 6,161 Air Rune, 1,232 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Mystic Water Wand + Air Wave | 1.036 | 1.028 – 1.099 | 0.864 – 1.244 | 57.9 | 27% / 66% | 40,473 | 182.9 | 147 – 237.7 | 6,273 Air Rune, 1,255 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Mystic Water Wand + Air Wave | 0.811 | 0.806 – 0.854 | 0.672 – 0.952 | 34.8 | 2% / 65% | 46,090 | 208.2 | 167.3 – 273.4 | 6,430 Air Rune, 1,286 Death Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Mystic Water Wand + Water Blast | 0.233 | 0.243 – 0.27 | 0.201 – 0.53 | 10 | 14% / 53% | 34,663 | 156.6 | 126.5 – 204.5 | 5,279 Water Rune, 2,640 Chaos Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Mystic Water Wand + Air Wave | 0.396 | 0.393 – 0.416 | 0.326 – 0.465 | 15.9 | 12% / 81% | 82,980 | 374.9 | 303.2 – 492.4 | 6,558 Air Rune, 1,312 Death Rune | 0.02 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Mystic Water Wand + Air Wave | 1.38 | 1.367 – 1.459 | 1.15 – 1.64 | 59.1 | 36% / 7% | 58,862 | 265.9 | 213.8 – 345.5 | 6,265 Air Rune, 1,253 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Mystic Water Wand + Air Wave | 0.516 | 0.512 – 0.541 | 0.426 – 0.604 | 24.6 | 14% / 53% | 33,619 | 151.9 | 122.4 – 198.7 | 6,500 Air Rune, 1,300 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Mystic Water Wand + Air Wave | 0.384 | 0.381 – 0.403 | 0.317 – 0.451 | 19 | 11% / 81% | 57,717 | 260.8 | 211.1 – 342 | 6,538 Air Rune, 1,308 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Mystic Water Wand + Air Wave | 1.599 | 1.582 – 1.679 | 1.329 – 1.883 | 64.3 | 41% / 69% | 38,557 | 174.2 | 140.1 – 226.2 | 6,230 Air Rune, 1,246 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Mystic Water Wand + Air Wave | 0.355 | 0.352 – 0.372 | 0.292 – 0.416 | 15.2 | 1% / 81% | 63,986 | 289.1 | 233.8 – 377.8 | 6,563 Air Rune, 1,313 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Mystic Water Wand + Air Wave | 0.369 | 0.365 – 0.387 | 0.303 – 0.433 | 14.4 | 1% / 61% | 75,462 | 341 | 275.7 – 447.5 | 6,569 Air Rune, 1,314 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Mystic Water Wand + Air Wave | 0.2 | 0.196 – 0.207 | 0.162 – 0.232 | 3.1 | 7% / 85% | 80,484 | 363.6 | 293.2 – 473.7 | 6,645 Air Rune, 1,329 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Mystic Water Wand + Water Blast | 0.238 | 0.234 – 0.248 | 0.193 – 0.277 | 5.8 | 7% / 84% | 89,256 | 403.3 | 325.4 – 526.2 | 5,302 Water Rune, 2,651 Chaos Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Mystic Water Wand + Air Wave | 1.649 | 1.632 – 1.734 | 1.367 – 1.97 | 75.7 | 38% / 7% | 55,871 | 252.4 | 201.8 – 329.3 | 6,152 Air Rune, 1,230 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Mystic Water Wand + Air Wave | 0.321 | 0.319 – 0.336 | 0.265 – 0.377 | 11.4 | 9% / 83% | 95,194 | 430.1 | 347.6 – 561.8 | 6,589 Air Rune, 1,318 Death Rune | 1.74 | Sea Cliffside |
| Spitterfish | 45 | Focused | Mystic Water Wand + Air Wave | 0.183 | 0.192 – 0.212 | 0.158 – 0.381 | 9.4 | 1% / 82% | 100,567 | 454.4 | 366.9 – 593.4 | 6,603 Air Rune, 1,320 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Mystic Water Wand + Air Wave | 0.391 | 0.387 – 0.41 | 0.321 – 0.459 | 14.3 | 1% / 61% | 42,940 | 194 | 156.9 – 254.6 | 6,569 Air Rune, 1,314 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Mystic Water Wand + Air Wave | 0.22 | 0.243 – 1.339 | 0.196 – 1.749 | 7.9 | 35% / 7% | 37,601 | 169.9 | 132.1 – 218.3 | 6,613 Air Rune, 1,323 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Mystic Water Wand + Air Wave | 0.328 | 0.324 – 0.342 | 0.268 – 0.382 | 11.1 | 1% / 82% | 60,760 | 274.5 | 221.9 – 358.6 | 6,591 Air Rune, 1,318 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Mystic Water Wand + Air Wave | 0.858 | 0.849 – 0.898 | 0.707 – 1 | 29 | 21% / 71% | 60,753 | 274.5 | 220.8 – 359.3 | 6,469 Air Rune, 1,294 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Mystic Water Wand + Air Wave | 0.629 | 0.662 – 0.73 | 0.546 – 1.43 | 28.9 | 33% / 72% | 80,207 | 362.4 | 289.2 – 473.2 | 6,470 Air Rune, 1,294 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Mystic Water Wand + Air Wave | 0.239 | 0.236 – 0.251 | 0.196 – 0.281 | 7.3 | 7% / 85% | 99,822 | 451 | 364.1 – 588.6 | 6,617 Air Rune, 1,323 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Mystic Water Wand + Air Wave | 0.637 | 0.663 – 0.734 | 0.55 – 1.399 | 22.1 | 32% / 74% | 59,296 | 267.9 | 214.8 – 350.1 | 6,516 Air Rune, 1,303 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Mystic Water Wand + Air Wave | 1.305 | 1.292 – 1.367 | 1.081 – 1.517 | 46.6 | 32% / 73% | 59,512 | 268.9 | 216 – 351.8 | 6,350 Air Rune, 1,270 Death Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Mystic Water Wand + Air Wave | 0.592 | 0.619 – 0.687 | 0.512 – 1.301 | 23.1 | 31% / 75% | 96,112 | 434.3 | 348.1 – 567.5 | 6,510 Air Rune, 1,302 Death Rune | 2.3 | Crescent Lake |
| Wyvern | 51 | Focused | Mystic Water Wand + Air Wave | 0.593 | 0.584 – 0.618 | 0.483 – 0.689 | 11.7 | 15% / 76% | 70,512 | 318.6 | 257.5 – 417.4 | 6,587 Air Rune, 1,317 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Mystic Water Wand + Air Wave | 0.283 | 0.28 – 0.296 | 0.231 – 0.33 | 8.1 | 8% / 84% | 105,004 | 474.4 | 383 – 619.5 | 6,612 Air Rune, 1,322 Death Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Mystic Water Wand + Air Wave | 0.147 | 0.146 – 0.154 | 0.121 – 0.174 | 6.8 | 4% / 84% | 138,113 | 624 | 503.6 – 814.8 | 6,621 Air Rune, 1,324 Death Rune | 22.52 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Mystic Water Wand + Air Wave | 1.196 | 1.183 – 1.252 | 0.985 – 1.391 | 33.4 | 3% / 76% | 70,510 | 318.6 | 256 – 418.2 | 6,440 Air Rune, 1,288 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Mystic Water Wand + Air Wave | 0.171 | 0.169 – 0.179 | 0.14 – 0.201 | 5.5 | 4% / 74% | 92,517 | 418 | 337.3 – 546.8 | 6,629 Air Rune, 1,326 Death Rune | 15.09 | Sea Cliffside |
| Culfish | 54 | Focused | Mystic Water Wand + Air Wave | 0.169 | 0.176 – 0.195 | 0.146 – 0.371 | 6.2 | 9% / 66% | 87,182 | 393.9 | 317.6 – 515.2 | 6,624 Air Rune, 1,325 Death Rune | 5.2 | Crescent Lake |
| Gas Ball | 54 | Focused | Mystic Water Wand + Water Blast | 0.226 | 0.225 – 0.239 | 0.187 – 0.269 | 14.5 | 7% / 7% | 108,049 | 488.2 | 394.7 – 640.8 | 5,254 Water Rune, 2,627 Chaos Rune | 15.48 | Blackstone Basin |
| Willow Treant | 54 | Focused | Mystic Water Wand + Air Wave | 0.013 | 0.014 – 0.542 | 0.011 – 0.718 | 0.3 | 16% / 66% | 54,465 | 246.1 | 197.8 – 320 | 6,664 Air Rune, 1,333 Death Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Mystic Water Wand + Air Wave | 1.13 | 1.117 – 1.178 | 0.93 – 1.316 | 30.9 | 28% / 76% | 91,235 | 412.2 | 331.5 – 540.2 | 6,457 Air Rune, 1,291 Death Rune | 0.06 | Towering Divide |
| Green Dragon | 55 | Focused | Mystic Water Wand + Water Blast | 0.16 | 0.157 – 0.167 | 0.13 – 0.186 | 2.8 | 5% / 87% | 132,936 | 600.6 | 484.3 – 782.1 | 5,318 Water Rune, 2,659 Chaos Rune | 38.24 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Mystic Water Wand + Air Wave | 0.288 | 0.284 – 0.301 | 0.235 – 0.336 | 7.3 | 8% / 69% | 62,901 | 284.2 | 229.4 – 371.6 | 6,617 Air Rune, 1,324 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Mystic Water Wand + Air Wave | 0.164 | 0.162 – 0.171 | 0.134 – 0.191 | 4.4 | 5% / 85% | 137,292 | 620.3 | 500.4 – 809.2 | 6,637 Air Rune, 1,327 Death Rune | 42.82 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Mystic Water Wand + Air Wave | 0.283 | 0.295 – 0.327 | 0.244 – 0.662 | 9.3 | 16% / 76% | 93,674 | 423.2 | 341.8 – 552.7 | 6,603 Air Rune, 1,321 Death Rune | 9.76 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Mystic Water Wand + Water Blast | 0.173 | 0.17 – 0.18 | 0.14 – 0.201 | 3.9 | 6% / 87% | 126,114 | 569.8 | 459.6 – 742.5 | 5,312 Water Rune, 2,656 Chaos Rune | 40.75 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Mystic Water Wand + Air Wave | 0.001 | 0.001 – 0.7 | 0.001 – 0.923 | 0 | 21% / 79% | 117,821 | 532.4 | 427.9 – 691.9 | 6,667 Air Rune, 1,333 Death Rune | 23.92 | Blackstone Basin |
| Silt Mass | 58 | Focused | Mystic Water Wand + Air Wave | 0.287 | 0.283 – 0.299 | 0.233 – 0.334 | 4.6 | 8% / 69% | 98,139 | 443.4 | 357.7 – 580.2 | 6,635 Air Rune, 1,327 Death Rune | 37.86 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Mystic Water Wand + Air Wave | 0.526 | 0.518 – 0.549 | 0.429 – 0.612 | 11.1 | 12% / 8% | 81,644 | 368.9 | 298.1 – 483.1 | 6,591 Air Rune, 1,318 Death Rune | 0.04 | Desert Plains |
| Stone Elemental | 60 | Focused | Mystic Water Wand + Air Wave | 0.004 | 0.004 – 0.332 | 0.003 – 0.441 | 0.1 | 11% / 87% | 103,080 | 465.7 | 374.4 – 605.4 | 6,666 Air Rune, 1,333 Death Rune | 6.29 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Mystic Water Wand + Air Wave | 0.218 | 0.241 – 1.336 | 0.194 – 1.742 | 5.6 | 36% / 78% | 101,394 | 458.1 | 360.9 – 590.8 | 6,628 Air Rune, 1,326 Death Rune | 8.45 | Mausoleum |
| Spiky Slug | 61 | Focused | Mystic Water Wand + Water Blast | 0.022 | 0.024 – 0.288 | 0.019 – 0.382 | 0.4 | 1% / 74% | 117,372 | 530.3 | 426.4 – 692.8 | 5,331 Water Rune, 2,666 Chaos Rune | 45.13 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Mystic Water Wand + Air Wave | 0.307 | 0.318 – 0.351 | 0.265 – 0.572 | 6.5 | 14% / 79% | 122,418 | 553.1 | 446 – 723.4 | 6,623 Air Rune, 1,324 Death Rune | 44.78 | Mausoleum |
| Phantasm Orb | 62 | Focused | Mystic Water Wand + Air Wave | 0.142 | 0.147 – 0.163 | 0.122 – 0.255 | 3 | 7% / 72% | 117,229 | 529.7 | 426.4 – 692.2 | 6,646 Air Rune, 1,329 Death Rune | 49.03 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Mystic Water Wand + Air Wave | 0.122 | 0.126 – 0.14 | 0.105 – 0.21 | 2.6 | 6% / 87% | 127,351 | 575.4 | 463.4 – 748.7 | 6,649 Air Rune, 1,330 Death Rune | 60.12 | Mausoleum |
| Sea Pegasus | 62 | Focused | Mystic Water Wand + Air Wave | 0.233 | 0.229 – 0.243 | 0.189 – 0.271 | 5 | 6% / 73% | 108,081 | 488.3 | 394 – 638.9 | 6,633 Air Rune, 1,327 Death Rune | 48.42 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Mystic Water Wand + Air Wave | 0.581 | 0.57 – 0.604 | 0.473 – 0.674 | 6.8 | 19% / 83% | 105,209 | 475.4 | 383.7 – 620.7 | 6,620 Air Rune, 1,324 Death Rune | 10.16 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Mystic Water Wand + Air Wave | 0.723 | 0.713 – 0.753 | 0.59 – 0.84 | 13.7 | 19% / 82% | 144,354 | 652.2 | 527.2 – 851.9 | 6,574 Air Rune, 1,315 Death Rune | 56.65 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Mystic Water Wand + Air Wave | 0.145 | 0.15 – 0.167 | 0.125 – 0.264 | 2.9 | 7% / 73% | 121,837 | 550.5 | 443.2 – 719.4 | 6,647 Air Rune, 1,329 Death Rune | 56.72 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Mystic Water Wand + Air Wave | 0.852 | 0.841 – 0.89 | 0.697 – 0.993 | 18.3 | 22% / 79% | 126,700 | 572.5 | 463.3 – 751.1 | 6,542 Air Rune, 1,308 Death Rune | 33.12 | Towering Divide |
| Blue Dragon | 65 | Focused | Mystic Water Wand + Water Blast | 0.113 | 0.111 – 0.118 | 0.092 – 0.131 | 1.7 | 4% / 89% | 167,595 | 757.2 | 610.4 – 983.7 | 5,324 Water Rune, 2,662 Chaos Rune | 98.01 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Mystic Water Wand + Air Wave | 0.158 | 0.155 – 0.164 | 0.128 – 0.183 | 2.9 | 4% / 88% | 172,204 | 778.1 | 627.4 – 1,013.2 | 6,647 Air Rune, 1,329 Death Rune | 109.61 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.175 | 0 – 0.231 | — | 7% / 89% |  |  | 572.8 – 920.7 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Mystic Water Wand + Air Wave | 0.154 | 0.152 – 0.161 | 0.125 – 0.179 | 2.7 | 4% / 89% | 163,154 | 737.2 | 594.4 – 959.5 | 6,648 Air Rune, 1,330 Death Rune | 89.64 | Desert Plains |
| Young Black Dragon | 66 | Focused | Mystic Water Wand + Water Blast | 0.132 | 0.13 – 0.137 | 0.107 – 0.153 | 2.3 | 5% / 88% | 172,363 | 778.8 | 627.9 – 1,013.7 | 5,321 Water Rune, 2,660 Chaos Rune | 131.6 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Mystic Water Wand + Air Wave | 0.595 | 0.586 – 0.62 | 0.484 – 0.691 | 9.7 | 16% / 82% | 135,030 | 610.1 | 492.7 – 797.2 | 6,601 Air Rune, 1,320 Death Rune | 81.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Mystic Water Wand + Air Wave | 0.201 | 0.197 – 0.209 | 0.163 – 0.233 | 3.2 | 6% / 75% | 110,010 | 497.1 | 400.8 – 649.7 | 6,645 Air Rune, 1,329 Death Rune | 46.04 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Mystic Water Wand + Air Wave | 0.582 | 0.572 – 0.604 | 0.474 – 0.675 | 8.7 | 16% / 83% | 165,064 | 745.8 | 602.2 – 974.8 | 6,608 Air Rune, 1,322 Death Rune | 92.19 | Desert Plains |
| Sea Drake | 70 | Focused | Mystic Water Wand + Air Wave | 0.383 | 0.376 – 0.399 | 0.311 – 0.444 | 4 | 11% / 81% | 150,631 | 680.6 | 549 – 890.1 | 6,639 Air Rune, 1,328 Death Rune | 84.19 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.432 | 0 – 0.57 | — | 15% / 83% |  |  | 468.5 – 776.3 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Mystic Water Wand + Air Wave | 0.392 | 0.387 – 0.409 | 0.319 – 0.456 | 6.1 | 11% / 81% | 138,381 | 625.2 | 504.5 – 817.8 | 6,625 Air Rune, 1,325 Death Rune | 68.39 | Glowing Depths |
| Glowsquid | 72 | Focused | Mystic Water Wand + Air Wave | 0.186 | 0.183 – 0.194 | 0.151 – 0.216 | 2.7 | 6% / 76% | 120,988 | 546.7 | 440.8 – 714.3 | 6,648 Air Rune, 1,330 Death Rune | 53.24 | Glowing Depths |
| Glowing Eel | 73 | Focused | Mystic Water Wand + Air Wave | 0.369 | 0.362 – 0.384 | 0.3 – 0.428 | 5.1 | 1% / 82% | 149,242 | 674.3 | 544 – 880.4 | 6,632 Air Rune, 1,326 Death Rune | 79.16 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Mystic Water Wand + Air Wave | 0.178 | 0.175 – 0.185 | 0.145 – 0.207 | 2.3 | 5% / 77% | 123,058 | 556 | 448.3 – 726.3 | 6,651 Air Rune, 1,330 Death Rune | 55.93 | Glowing Depths |
| Sand Drake | 73 | Focused | Mystic Water Wand + Air Wave | 0.334 | 0.329 – 0.349 | 0.272 – 0.388 | 4.7 | 8% / 83% | 191,406 | 864.8 | 697.7 – 1,129.1 | 6,635 Air Rune, 1,327 Death Rune | 148.08 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Mystic Water Wand + Air Wave | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 1.7 | 5% / 77% | 126,244 | 570.4 | 459.8 – 744.8 | 6,655 Air Rune, 1,331 Death Rune | 60.8 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.282 | 0 – 0.37 | — | 13% / 86% |  |  | 428.8 – 711.7 | 0 Water Rune, 0 Chaos Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Mystic Water Wand + Air Wave | 0.14 | 0.138 – 0.146 | 0.114 – 0.163 | 1.8 | 4% / 8% | 154,795 | 699.4 | 563.8 – 913.3 | 6,654 Air Rune, 1,331 Death Rune | 114.09 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Mystic Water Wand + Air Wave | 0.092 | 0.09 – 0.095 | 0.075 – 0.107 | 0.3 | 4% / 82% | 136,314 | 615.9 | 496.4 – 803.9 | 6,664 Air Rune, 1,333 Death Rune | 68.06 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Mystic Water Wand + Water Blast | 0.076 | 0.075 – 0.079 | 0.062 – 0.088 | 0.8 | 3% / 9% | 199,937 | 903.4 | 728.1 – 1,168.3 | 5,329 Water Rune, 2,665 Chaos Rune | 168.67 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Mystic Water Wand + Air Wave | 0.099 | 0.098 – 0.103 | 0.08 – 0.115 | 1.6 | 3% / 89% | 204,956 | 926 | 746.5 – 1,196.7 | 6,656 Air Rune, 1,331 Death Rune | 142.51 | Windy Plains |
| Sand Sentinel | 77 | Focused | Mystic Water Wand + Air Wave | 0.084 | 0.086 – 0.096 | 0.072 – 0.141 | 1.2 | 4% / 81% | 172,550 | 779.6 | 628.1 – 1,018.2 | 6,659 Air Rune, 1,332 Death Rune | 154.86 | Sea of Sand |
| Wind Elemental | 78 | Focused | Mystic Water Wand + Air Wave | 0.101 | 0.099 – 0.105 | 0.082 – 0.118 | 1.1 | 3% / 81% | 230,632 | 1,042 | 839.9 – 1,361 | 6,659 Air Rune, 1,332 Death Rune | 253.56 | Windy Plains |
| Baby Wurm | 79 | Focused | Mystic Water Wand + Air Wave | 0 | 0 – 0.346 | 0 – 0.454 | — | 12% / 85% |  |  | 735.1 – 1,221.3 | 0 Air Rune, 0 Death Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Mystic Water Wand + Water Blast | 0.085 | 0.088 – 0.097 | 0.074 – 0.134 | 1.2 | 4% / 8% | 155,170 | 701.1 | 564.9 – 915.6 | 5,327 Water Rune, 2,663 Chaos Rune | 115.93 | Dreary Barrens |
| Nightwing | 79 | Focused | Mystic Water Wand + Air Wave | 0.021 | 0.023 – 0.175 | 0.018 – 0.23 | 0.3 | 7% / 89% | 179,844 | 812.6 | 653.4 – 1,051.3 | 6,665 Air Rune, 1,333 Death Rune | 143.87 | Dreary Barrens |
| Vampire | 79 | Focused | Mystic Water Wand + Air Wave | 0.555 | 0.547 – 0.579 | 0.452 – 0.645 | 8.1 | 16% / 84% | 155,885 | 704.3 | 568.6 – 919.7 | 6,612 Air Rune, 1,322 Death Rune | 106.48 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Mystic Water Wand + Air Wave | 0.095 | 0.093 – 0.099 | 0.077 – 0.111 | 0.8 | 3% / 82% | 201,328 | 909.6 | 733.2 – 1,187.4 | 6,661 Air Rune, 1,332 Death Rune | 212.42 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Mystic Water Wand + Water Blast | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 0.6 | 3% / 9% | 212,959 | 962.2 | 775.5 – 1,244.6 | 5,330 Water Rune, 2,665 Chaos Rune | 233.02 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Mystic Water Wand + Air Wave | 0.249 | 0.244 – 0.258 | 0.202 – 0.289 | 2.1 | 7% / 91% | 235,023 | 1,061.9 | 856.1 – 1,366.1 | 6,652 Air Rune, 1,330 Death Rune | 238.41 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Mystic Water Wand + Air Wave | 0.004 | 0.004 – 0.172 | 0.003 – 0.225 | 0.1 | 7% / 89% | 226,012 | 1,021.2 | 821.1 – 1,321.5 | 6,666 Air Rune, 1,333 Death Rune | 193.42 | Dreary Barrens |
| Moongazer | 81 | Focused | Mystic Water Wand + Air Wave | 0.085 | 0.087 – 0.095 | 0.073 – 0.121 | 0.7 | 3% / 82% | 79,455 | 359 | 289.3 – 468.6 | 6,662 Air Rune, 1,332 Death Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Mystic Water Wand + Air Wave | 0.082 | 0.08 – 0.085 | 0.067 – 0.095 | 0.8 | 3% / 91% | 259,490 | 1,172.4 | 945 – 1,516.2 | 6,661 Air Rune, 1,332 Death Rune | 271.01 | Windy Plains |
| Elder Vampire | 82 | Focused | Mystic Water Wand + Air Wave | 0.503 | 0.494 – 0.523 | 0.409 – 0.584 | 5.4 | 15% / 85% | 238,469 | 1,077.5 | 869.3 – 1,405.5 | 6,630 Air Rune, 1,326 Death Rune | 258.93 | Dreary Barrens |
| Scar Golem | 82 | Focused | Mystic Water Wand + Air Wave | 0 | 0 – 0.361 | 0 – 0.476 | — | 12% / 86% |  |  | 619.9 – 1,026.3 | 0 Air Rune, 0 Death Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Mystic Water Wand + Air Wave | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 1.9 | 6% / 86% | 212,672 | 960.9 | 774.7 – 1,250.4 | 6,654 Air Rune, 1,331 Death Rune | 245.78 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Mystic Water Wand + Air Wave | 0 | 0 – 0.423 | 0 – 0.541 | — | 18% / 87% |  |  | 764.7 – 1,249.9 | 0 Air Rune, 0 Death Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Mystic Water Wand + Air Wave | 0.063 | 0.064 – 0.069 | 0.054 – 0.08 | 0.3 | 3% / 85% | 221,965 | 1,002.9 | 808.2 – 1,308.2 | 6,665 Air Rune, 1,333 Death Rune | 262.86 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Mystic Water Wand + Air Wave | 0.101 | 0.104 – 0.115 | 0.087 – 0.165 | 1.4 | 4% / 8% | 196,092 | 886 | 713.8 – 1,157.1 | 6,658 Air Rune, 1,332 Death Rune | 214.39 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Mystic Water Wand + Air Wave | 0.076 | 0.074 – 0.079 | 0.061 – 0.088 | 0.7 | 3% / 83% | 260,742 | 1,178.1 | 949.5 – 1,537.8 | 6,662 Air Rune, 1,332 Death Rune | 321.51 | Windy Plains |
| Black Dragon | 85 | Focused | Mystic Water Wand + Water Blast | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.5 | 2% / 91% | 244,868 | 1,106.4 | 891.6 – 1,427.5 | 5,331 Water Rune, 2,665 Chaos Rune | 312.5 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Mystic Water Wand + Air Wave | 0.076 | 0.074 – 0.079 | 0.062 – 0.088 | 0.6 | 3% / 91% | 293,785 | 1,327.4 | 1,069.8 – 1,716.9 | 6,662 Air Rune, 1,332 Death Rune | 355.68 | Windy Plains |
| Blood Imp | 86 | Focused | Mystic Water Wand + Air Wave | 0.332 | 0.326 – 0.345 | 0.27 – 0.386 | 2.9 | 11% / 86% | 209,579 | 946.9 | 763.6 – 1,233.1 | 6,647 Air Rune, 1,329 Death Rune | 180.09 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Mystic Water Wand + Water Blast | 0.081 | 0.08 – 0.084 | 0.066 – 0.094 | 0.7 | 3% / 83% | 219,281 | 990.8 | 798.5 – 1,293.2 | 5,330 Water Rune, 2,665 Chaos Rune | 274.73 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Mystic Water Wand + Water Blast | 0.162 | 0.158 – 0.168 | 0.131 – 0.188 | 1.3 | 6% / 86% | 222,387 | 1,004.8 | 809.9 – 1,307 | 5,326 Water Rune, 2,663 Chaos Rune | 269.86 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Mystic Water Wand + Air Wave | 0.311 | 0.305 – 0.323 | 0.253 – 0.361 | 2.4 | 11% / 86% | 237,155 | 1,071.5 | 863.9 – 1,394.8 | 6,651 Air Rune, 1,330 Death Rune | 271.76 | Bloodlands |
| Emerald Dragon | 88 | Focused | Mystic Water Wand + Water Blast | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.4 | 2% / 91% | 252,550 | 1,141.1 | 919.6 – 1,468.6 | 5,331 Water Rune, 2,666 Chaos Rune | 330.8 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Mystic Water Wand + Air Wave | 0.292 | 0.286 – 0.303 | 0.237 – 0.339 | 1.9 | 1% / 86% | 242,544 | 1,095.9 | 883.5 – 1,426.1 | 6,654 Air Rune, 1,331 Death Rune | 299.47 | Bloodlands |
| Drowned Crewman | 89 | Focused | Mystic Water Wand + Air Wave | 0.365 | 0.358 – 0.379 | 0.296 – 0.423 | 3 | 12% / 85% | 252,880 | 1,142.6 | 921.4 – 1,488 | 6,646 Air Rune, 1,329 Death Rune | 318.41 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Mystic Water Wand + Air Wave | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.4 | 2% / 91% | 270,548 | 1,222.4 | 985.1 – 1,575.2 | 6,664 Air Rune, 1,333 Death Rune | 353.79 | Bloodlands |
| Blood Summoner | 90 | Focused | Mystic Water Wand + Air Wave | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 0.5 | 3% / 84% | 243,790 | 1,101.5 | 887.7 – 1,437.8 | 6,663 Air Rune, 1,333 Death Rune | 313.27 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Mystic Water Wand + Air Wave | 0.07 | 0.069 – 0.072 | 0.057 – 0.081 | 0.6 | 3% / 9% | 259,631 | 1,173.1 | 945.4 – 1,517.4 | 6,663 Air Rune, 1,333 Death Rune | 350.34 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Mystic Water Wand + Water Blast | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.1 | 2% / 92% | 246,377 | 1,113.2 | 897 – 1,432.6 | 5,333 Water Rune, 2,666 Chaos Rune | 322.64 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Mystic Water Wand + Air Wave | 0.086 | 0.084 – 0.089 | 0.069 – 0.099 | 0.7 | 3% / 83% | 243,087 | 1,098.3 | 885.2 – 1,433.7 | 6,662 Air Rune, 1,332 Death Rune | 324.72 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Mystic Water Wand + Air Wave | 0.344 | 0.337 – 0.357 | 0.28 – 0.399 | 2.6 | 12% / 86% | 264,177 | 1,193.6 | 962.4 – 1,554 | 6,649 Air Rune, 1,330 Death Rune | 345.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Mystic Water Wand + Air Wave | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 0.2 | 3% / 86% | 219,002 | 989.5 | 797.4 – 1,286.2 | 6,665 Air Rune, 1,333 Death Rune | 250.84 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Mystic Water Wand + Air Wave | 0.188 | 0.184 – 0.195 | 0.153 – 0.218 | 1.4 | 7% / 86% | 266,937 | 1,206.1 | 972.2 – 1,568.9 | 6,657 Air Rune, 1,332 Death Rune | 351.97 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Mystic Water Wand + Air Wave | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 0.6 | 2% / 91% | 351,470 | 1,588 | 1,279.8 – 2,043.5 | 6,663 Air Rune, 1,333 Death Rune | 501.4 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Mystic Water Wand + Air Wave | 0 | 0 – 0.209 | 0 – 0.275 | — | 9% / 88% |  |  | 729.2 – 1,176.3 | 0 Air Rune, 0 Death Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Mystic Water Wand + Air Wave | 0 | 0 – 0.129 | 0 – 0.169 | — | 5% / 87% |  |  | 792.7 – 1,294.7 | 0 Air Rune, 0 Death Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Mystic Water Wand + Air Wave | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 0.1 | 2% / 91% | 236,553 | 1,068.8 | 861.3 – 1,375.5 | 6,666 Air Rune, 1,333 Death Rune | 299.71 | Storm Valley |
| Storm Elemental | 92 | Focused | Mystic Water Wand + Air Wave | 0.069 | 0.067 – 0.071 | 0.056 – 0.08 | 0.6 | 3% / 84% | 186,870 | 844.3 | 680.5 – 1,101.6 | 6,663 Air Rune, 1,333 Death Rune | 178.35 | Storm Valley |
| Storm Fang | 92 | Focused | Mystic Water Wand + Air Wave | 0.294 | 0.288 – 0.305 | 0.239 – 0.341 | 2.5 | 1% / 87% | 262,326 | 1,185.3 | 955.7 – 1,543.1 | 6,649 Air Rune, 1,330 Death Rune | 304.19 | Storm Valley |
| Storm Lynx | 92 | Focused | Mystic Water Wand + Air Wave | 0.053 | 0.052 – 0.054 | 0.043 – 0.061 | 0.5 | 2% / 91% | 267,487 | 1,208.6 | 974 – 1,555.2 | 6,663 Air Rune, 1,333 Death Rune | 331.54 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Mystic Water Wand + Air Wave | 0.062 | 0.061 – 0.064 | 0.05 – 0.072 | 0.5 | 2% / 91% | 313,440 | 1,416.2 | 1,141.3 – 1,825.6 | 6,663 Air Rune, 1,333 Death Rune | 448.07 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Mystic Water Wand + Air Wave | 0.175 | 0.172 – 0.183 | 0.142 – 0.203 | 1.5 | 5% / 87% | 233,646 | 1,055.7 | 851 – 1,373.4 | 6,657 Air Rune, 1,331 Death Rune | 326.69 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Mystic Water Wand + Air Wave | 0.288 | 0.283 – 0.299 | 0.234 – 0.335 | 2.6 | 1% / 87% | 233,855 | 1,056.6 | 852 – 1,375.6 | 6,649 Air Rune, 1,330 Death Rune | 262.38 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.092 | 0 – 0.122 | — | 5% / 91% |  |  | 836.4 – 1,333.1 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.121 | 0 – 0.159 | — | 6% / 83% |  |  | 746.4 – 1,240.5 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Mystic Water Wand + Air Wave | 0.075 | 0.073 – 0.078 | 0.061 – 0.087 | 0.6 | 2% / 85% | 285,156 | 1,288.4 | 1,038.4 – 1,681 | 6,662 Air Rune, 1,332 Death Rune | 403.93 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Mystic Water Wand + Air Wave | 0.143 | 0.14 – 0.148 | 0.116 – 0.166 | 0.7 | 5% / 87% | 212,257 | 959 | 772.9 – 1,247 | 6,662 Air Rune, 1,332 Death Rune | 249.9 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.259 | 0 – 0.341 | — | 11% / 86% |  |  | 757.3 – 1,243 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.096 | 0 – 0.126 | — | 5% / 91% |  |  | 842.4 – 1,342.7 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Mystic Water Wand + Water Blast | 0 | 0 – 0.111 | 0 – 0.147 | — | 5% / 84% |  |  | 606.7 – 1,008.4 | 0 Water Rune, 0 Chaos Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Mystic Water Wand + Air Wave | 0.261 | 0.256 – 0.27 | 0.212 – 0.303 | 1.4 | 9% / 87% | 272,169 | 1,229.7 | 991.3 – 1,599.7 | 6,657 Air Rune, 1,332 Death Rune | 359.66 | Drowned Abyss |
| Drowned One | 95 | Focused | Mystic Water Wand + Air Wave | 0.068 | 0.066 – 0.07 | 0.055 – 0.079 | 0.4 | 3% / 85% | 271,297 | 1,225.8 | 987.9 – 1,599.1 | 6,664 Air Rune, 1,333 Death Rune | 365.62 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Mystic Water Wand + Air Wave | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.3 | 2% / 91% | 239,635 | 1,082.7 | 872.5 – 1,393.9 | 6,665 Air Rune, 1,333 Death Rune | 261.95 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Mystic Water Wand + Air Wave | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 0.3 | 3% / 85% | 236,885 | 1,070.3 | 862.5 – 1,396.2 | 6,664 Air Rune, 1,333 Death Rune | 320.59 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Mystic Water Wand + Air Wave | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0 | 2% / 87% | 146,569 | 662.2 | 533.6 – 860.8 | 6,666 Air Rune, 1,333 Death Rune | 166.28 | Kraken's Domain (dungeon) |

### Mốc 50

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Mystic Water Staff + Air Surge | 1.03 | 0.987 – 1.187 | 0.775 – 4.036 | 463.3 | 91% / 6% | 18 | 0.1 | 0.1 – 0.1 | 3,454 Air Rune, 1,151 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Mystic Water Staff + Air Surge | 0.999 | 0.959 – 1.147 | 0.757 – 3.305 | 449.7 | 89% / 9% | 124 | 0.5 | 0.3 – 0.6 | 3,545 Air Rune, 1,182 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Mystic Water Staff + Air Surge | 1.008 | 0.97 – 1.159 | 0.763 – 4.205 | 453.7 | 89% / 3% | 29 | 0.1 | 0.1 – 0.1 | 3,518 Air Rune, 1,173 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Mystic Water Staff + Air Surge | 1.849 | 1.778 – 2.101 | 1.419 – 4.262 | 415.9 | 89% / 9% | 84 | 0.3 | 0.2 – 0.4 | 3,770 Air Rune, 1,257 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Mystic Water Staff + Air Surge | 1.74 | 1.697 – 1.969 | 1.35 – 3.507 | 391.4 | 85% / 13% | 256 | 0.9 | 0.7 – 1.3 | 3,934 Air Rune, 1,311 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Mystic Water Staff + Air Surge | 2.222 | 2.146 – 2.515 | 1.724 – 4.37 | 399.9 | 89% / 11% | 112 | 0.4 | 0.3 – 0.6 | 3,877 Air Rune, 1,292 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Mystic Water Staff + Fire Wave | 2.35 | 2.278 – 2.65 | 1.858 – 4.093 | 352.5 | 83% / 5% | 160 | 0.6 | 0.4 – 0.8 | 3,494 Fire Rune, 699 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Mystic Water Staff + Air Surge | 2.249 | 2.187 – 2.556 | 1.739 – 4.799 | 404.9 | 86% / 16% | 454 | 1.7 | 1.3 – 2.3 | 3,844 Air Rune, 1,281 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Mystic Water Staff + Air Surge | 2.812 | 2.731 – 3.159 | 2.214 – 4.575 | 361.5 | 86% / 16% | 289 | 1.1 | 0.8 – 1.5 | 4,133 Air Rune, 1,378 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Mystic Water Staff + Water Wave | 1.909 | 1.867 – 2.116 | 1.541 – 3.045 | 286.3 | 63% / 32% | 2,770 | 10.1 | 7.8 – 13.5 | 3,863 Water Rune, 772 Death Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Mystic Water Staff + Air Surge | 3.854 | 3.792 – 4.139 | 3.183 – 4.881 | 216.8 | 83% / 24% | 1,086 | 4 | 3.1 – 5.2 | 5,099 Air Rune, 1,700 Death Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Mystic Water Staff + Air Surge | 2.934 | 2.848 – 3.284 | 2.362 – 4.477 | 330.1 | 8% / 19% | 823 | 3 | 2.3 – 4.2 | 4,343 Air Rune, 1,448 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Mystic Water Staff + Earth Wave | 2.308 | 2.261 – 2.569 | 1.864 – 3.601 | 296.7 | 68% / 1% | 822 | 3 | 2.3 – 4 | 3,805 Earth Rune, 761 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Mystic Water Staff + Water Wave | 2.623 | 2.592 – 2.833 | 2.184 – 3.635 | 181.6 | 58% / 14% | 2,197 | 8 | 6.3 – 10.5 | 4,445 Water Rune, 889 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Mystic Water Staff + Fire Wave | 1.731 | 1.708 – 1.859 | 1.446 – 2.331 | 155.8 | 4% / 61% | 19,622 | 71.8 | 56.5 – 93.3 | 4,588 Fire Rune, 918 Death Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Mystic Water Staff + Fire Wave | 1.204 | 1.195 – 1.287 | 0.998 – 1.537 | 77.4 | 25% / 55% | 30,182 | 110.5 | 88.2 – 144.2 | 5,024 Fire Rune, 1,005 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Mystic Water Staff + Air Surge | 3.768 | 3.709 – 4.071 | 3.102 – 5.026 | 226.1 | 77% / 31% | 3,768 | 13.8 | 10.8 – 18.1 | 5,037 Air Rune, 1,679 Death Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Mystic Water Staff + Earth Wave | 2.844 | 2.788 – 3.101 | 2.319 – 4.047 | 256 | 66% / 36% | 7,980 | 29.2 | 22.8 – 38.5 | 4,031 Earth Rune, 806 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Mystic Water Staff + Water Wave | 1.813 | 1.801 – 1.922 | 1.507 – 2.169 | 54.4 | 35% / 22% | 6,265 | 22.9 | 18.4 – 29.9 | 5,152 Water Rune, 1,030 Death Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Mystic Water Staff + Fire Wave | 0.957 | 0.953 – 1.02 | 0.802 – 1.177 | 45.4 | 18% / 66% | 44,050 | 161.2 | 129.5 – 211 | 5,202 Fire Rune, 1,040 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Mystic Water Staff + Fire Wave | 2.043 | 2.023 – 2.169 | 1.696 – 2.526 | 102.2 | 37% / 21% | 6,610 | 24.2 | 19.2 – 31.2 | 4,886 Fire Rune, 977 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Mystic Water Staff + Earth Wave | 1.876 | 1.87 – 2.002 | 1.563 – 2.412 | 120.6 | 37% / 21% | 8,006 | 29.3 | 23.2 – 37.9 | 4,784 Earth Rune, 957 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Mystic Water Staff + Air Surge | 0.859 | 0.857 – 0.919 | 0.716 – 1.137 | 64.4 | 18% / 69% | 32,064 | 117.4 | 94.4 – 152.4 | 6,116 Air Rune, 2,038 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Mystic Water Staff + Fire Wave | 1.145 | 1.14 – 1.217 | 0.956 – 1.394 | 44.8 | 22% / 74% | 60,710 | 222.2 | 178.5 – 290.8 | 5,205 Fire Rune, 1,041 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Mystic Water Staff + Air Surge | 0.963 | 0.96 – 1.024 | 0.801 – 1.163 | 36.1 | 18% / 73% | 42,218 | 154.6 | 124.1 – 202.8 | 6,304 Air Rune, 2,102 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Mystic Water Staff + Air Surge | 1.685 | 1.681 – 1.818 | 1.399 – 2.297 | 108.3 | 31% / 26% | 11,253 | 41.2 | 32.5 – 53.1 | 5,823 Air Rune, 1,941 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Mystic Water Staff + Fire Wave | 2.956 | 2.925 – 3.121 | 2.454 – 3.617 | 106.4 | 49% / 51% | 17,998 | 65.9 | 52 – 85 | 4,863 Fire Rune, 973 Death Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Mystic Water Staff + Air Surge | 0.805 | 0.898 – 1.963 | 0.725 – 2.609 | 29 | 39% / 75% | 25,344 | 92.8 | 71.4 – 119.2 | 6,352 Air Rune, 2,117 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Mystic Water Staff + Fire Wave | 2.305 | 2.281 – 2.448 | 1.911 – 2.835 | 76.8 | 38% / 57% | 40,294 | 147.5 | 117.8 – 192.5 | 5,027 Fire Rune, 1,006 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Mystic Water Staff + Fire Wave | 3.525 | 3.476 – 3.747 | 2.929 – 4.335 | 137.9 | 62% / 54% | 24,386 | 89.3 | 70.7 – 115.7 | 4,688 Fire Rune, 938 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Mystic Water Staff + Air Surge | 3.175 | 3.133 – 3.351 | 2.627 – 3.848 | 95.2 | 52% / 52% | 28,085 | 102.8 | 81.5 – 132.4 | 5,910 Air Rune, 1,970 Death Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Mystic Water Staff + Water Wave | 0.559 | 0.59 – 0.653 | 0.484 – 1.626 | 16.8 | 25% / 31% | 17,157 | 62.8 | 50.2 – 81.9 | 5,361 Water Rune, 1,072 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Mystic Water Staff + Air Surge | 0.915 | 0.91 – 0.968 | 0.757 – 1.095 | 25.7 | 16% / 77% | 68,236 | 249.8 | 201.1 – 326.6 | 6,374 Air Rune, 2,125 Death Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Mystic Water Staff + Earth Wave | 2.098 | 2.079 – 2.224 | 1.747 – 2.527 | 62.9 | 33% / 61% | 41,284 | 151.1 | 121.5 – 196.2 | 5,105 Earth Rune, 1,021 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Mystic Water Staff + Earth Wave | 1.388 | 1.382 – 1.476 | 1.16 – 1.672 | 46.3 | 24% / 32% | 16,450 | 60.2 | 48.4 – 78.8 | 5,197 Earth Rune, 1,040 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Mystic Water Staff + Air Surge | 0.873 | 0.87 – 0.925 | 0.724 – 1.051 | 30.2 | 16% / 76% | 47,334 | 173.3 | 139.4 – 227 | 6,344 Air Rune, 2,115 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Mystic Water Staff + Fire Wave | 2.454 | 2.429 – 2.597 | 2.038 – 2.95 | 69 | 39% / 59% | 26,789 | 98.1 | 78.7 – 127.6 | 5,071 Fire Rune, 1,014 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Mystic Water Staff + Air Surge | 0.824 | 0.821 – 0.872 | 0.682 – 0.987 | 24.7 | 15% / 77% | 52,849 | 193.5 | 155.8 – 253.1 | 6,380 Air Rune, 2,127 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Mystic Water Staff + Fire Wave | 1.026 | 1.022 – 1.086 | 0.85 – 1.23 | 28 | 17% / 39% | 40,628 | 148.7 | 119.7 – 194.5 | 5,299 Fire Rune, 1,060 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Mystic Water Staff + Air Surge | 0.488 | 0.481 – 0.509 | 0.397 – 0.568 | 5.4 | 1% / 82% | 68,253 | 249.8 | 201.6 – 326.2 | 6,510 Air Rune, 2,170 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Mystic Water Staff + Water Wave | 0.736 | 0.727 – 0.77 | 0.603 – 0.86 | 12.5 | 13% / 82% | 75,735 | 277.2 | 224.1 – 362.1 | 5,385 Water Rune, 1,077 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Mystic Water Staff + Air Surge | 2.464 | 2.438 – 2.62 | 2.043 – 3.036 | 79.2 | 36% / 61% | 39,749 | 145.5 | 116 – 189.9 | 6,017 Air Rune, 2,006 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Mystic Water Staff + Fire Wave | 0.903 | 0.897 – 0.949 | 0.747 – 1.068 | 22.6 | 16% / 8% | 80,014 | 292.9 | 236.4 – 383.6 | 5,329 Fire Rune, 1,066 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Mystic Water Staff + Earth Wave | 0.356 | 0.375 – 0.416 | 0.308 – 0.893 | 12.8 | 15% / 78% | 84,096 | 307.9 | 248 – 401.9 | 5,383 Earth Rune, 1,077 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Mystic Water Staff + Fire Wave | 1.116 | 1.109 – 1.174 | 0.924 – 1.321 | 28.7 | 18% / 39% | 22,949 | 84 | 67.6 – 109.9 | 5,295 Fire Rune, 1,059 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Mystic Water Staff + Air Surge | 1.637 | 1.808 – 4.035 | 1.469 – 5.22 | 40.9 | 68% / 6% | 25,486 | 93.3 | 70.5 – 119.9 | 6,272 Air Rune, 2,091 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Mystic Water Staff + Fire Wave | 0.754 | 0.749 – 0.794 | 0.624 – 0.892 | 17.9 | 14% / 78% | 50,717 | 185.7 | 150.2 – 243.6 | 5,355 Fire Rune, 1,071 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Mystic Water Staff + Air Surge | 3.304 | 3.266 – 3.467 | 2.735 – 3.929 | 78.3 | 53% / 61% | 40,819 | 149.4 | 119.2 – 195.1 | 6,023 Air Rune, 2,008 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Mystic Water Staff + Earth Wave | 0.8 | 0.846 – 0.947 | 0.693 – 2.202 | 25.7 | 31% / 64% | 58,944 | 215.8 | 171 – 281.5 | 5,312 Earth Rune, 1,062 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Mystic Water Staff + Air Surge | 0.562 | 0.558 – 0.589 | 0.464 – 0.66 | 12 | 1% / 82% | 85,178 | 311.8 | 252 – 407.2 | 6,465 Air Rune, 2,155 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Mystic Water Staff + Air Surge | 0.807 | 0.846 – 0.939 | 0.697 – 2.173 | 19.6 | 3% / 66% | 44,194 | 161.8 | 129.2 – 210.9 | 6,414 Air Rune, 2,138 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Mystic Water Staff + Air Surge | 1.959 | 1.948 – 2.077 | 1.625 – 2.341 | 49 | 3% / 65% | 43,881 | 160.6 | 129 – 209.8 | 6,219 Air Rune, 2,073 Death Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Mystic Water Staff + Earth Wave | 0.75 | 0.79 – 0.876 | 0.65 – 2.008 | 20.4 | 29% / 67% | 72,531 | 265.5 | 211.9 – 346.3 | 5,341 Earth Rune, 1,068 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Mystic Water Staff + Air Surge | 2.605 | 2.574 – 2.722 | 2.148 – 3.026 | 36.1 | 39% / 7% | 52,814 | 193.3 | 155.3 – 253.7 | 6,305 Air Rune, 2,102 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Mystic Water Staff + Air Surge | 0.668 | 0.661 – 0.7 | 0.548 – 0.783 | 13.4 | 12% / 8% | 89,074 | 326.1 | 263.6 – 427.7 | 6,456 Air Rune, 2,152 Death Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Mystic Water Staff + Air Surge | 0.343 | 0.341 – 0.362 | 0.283 – 0.409 | 11 | 6% / 81% | 117,815 | 431.3 | 348.5 – 564.7 | 6,472 Air Rune, 2,157 Death Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Mystic Water Staff + Fire Wave | 1.857 | 1.841 – 1.947 | 1.532 – 2.176 | 36.3 | 28% / 69% | 53,544 | 196 | 157.4 – 257.2 | 5,252 Fire Rune, 1,050 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Mystic Water Staff + Air Surge | 0.835 | 0.829 – 0.878 | 0.691 – 0.988 | 18.8 | 13% / 66% | 67,855 | 248.4 | 201 – 325.8 | 6,420 Air Rune, 2,140 Death Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Mystic Water Staff + Earth Wave | 0.404 | 0.422 – 0.468 | 0.348 – 1.069 | 10.4 | 16% / 46% | 52,120 | 190.8 | 153.8 – 249.2 | 5,397 Earth Rune, 1,079 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Mystic Water Staff + Water Wave | 0.651 | 0.65 – 0.699 | 0.541 – 0.805 | 29.3 | 12% / 53% | 70,121 | 256.7 | 206.5 – 336 | 5,292 Water Rune, 1,058 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Mystic Water Staff + Air Surge | 0.327 | 0.362 – 1.568 | 0.291 – 2.058 | 6.1 | 27% / 46% | 32,477 | 118.9 | 94.6 – 154 | 6,505 Air Rune, 2,168 Death Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Mystic Water Staff + Air Surge | 1.726 | 1.713 – 1.815 | 1.427 – 2.022 | 33.1 | 26% / 69% | 69,660 | 255 | 204.9 – 334.6 | 6,325 Air Rune, 2,108 Death Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Mystic Water Staff + Water Wave | 0.499 | 0.492 – 0.521 | 0.406 – 0.581 | 6.1 | 9% / 85% | 115,929 | 424.4 | 342.5 – 553.8 | 5,421 Water Rune, 1,084 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Mystic Water Staff + Fire Wave | 0.832 | 0.821 – 0.871 | 0.683 – 0.975 | 14.7 | 13% / 51% | 40,284 | 147.5 | 119.2 – 193.6 | 5,373 Fire Rune, 1,075 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Mystic Water Staff + Air Surge | 0.395 | 0.39 – 0.412 | 0.323 – 0.461 | 7.4 | 7% / 82% | 118,047 | 432.1 | 348.8 – 564.5 | 6,496 Air Rune, 2,165 Death Rune | 0.02 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Mystic Water Staff + Earth Wave | 1.003 | 1.051 – 1.163 | 0.867 – 2.845 | 23.1 | 41% / 69% | 70,537 | 258.2 | 204.7 – 336.8 | 5,326 Earth Rune, 1,065 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Mystic Water Staff + Water Wave | 0.538 | 0.53 – 0.563 | 0.44 – 0.632 | 8.5 | 1% / 85% | 110,248 | 403.6 | 325.9 – 527 | 5,407 Water Rune, 1,082 Death Rune | 0.03 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Mystic Water Staff + Air Surge | 0.389 | 0.432 – 2.782 | 0.346 – 3.635 | 6.7 | 52% / 72% | 91,018 | 333.2 | 258.5 – 428.6 | 6,500 Air Rune, 2,167 Death Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Mystic Water Staff + Earth Wave | 0.852 | 0.839 – 0.888 | 0.694 – 0.992 | 9.6 | 14% / 51% | 62,666 | 229.4 | 185.3 – 300.1 | 5,401 Earth Rune, 1,080 Death Rune | 0.03 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Mystic Water Staff + Air Surge | 2.345 | 2.324 – 2.458 | 1.932 – 2.74 | 34.6 | 32% / 75% | 63,874 | 233.8 | 187.8 – 307 | 6,315 Air Rune, 2,105 Death Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Mystic Water Staff + Air Surge | 0.167 | 0.185 – 0.933 | 0.149 – 1.231 | 2.7 | 18% / 85% | 90,568 | 331.5 | 266.8 – 430.8 | 6,527 Air Rune, 2,176 Death Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Mystic Water Staff + Air Surge | 0.891 | 0.984 – 2.268 | 0.798 – 2.97 | 16 | 36% / 72% | 78,866 | 288.7 | 227.4 – 373.5 | 6,438 Air Rune, 2,146 Death Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Mystic Water Staff + Water Wave | 0.322 | 0.356 – 0.908 | 0.286 – 1.206 | 4.6 | 18% / 59% | 82,339 | 301.4 | 242.8 – 393.2 | 5,429 Water Rune, 1,086 Death Rune | 0.12 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Mystic Water Staff + Earth Wave | 1.148 | 1.196 – 1.322 | 0.99 – 2.513 | 16.9 | 36% / 72% | 94,920 | 347.5 | 279.5 – 453.9 | 5,360 Earth Rune, 1,072 Death Rune | 0.01 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Mystic Water Staff + Earth Wave | 0.348 | 0.362 – 0.402 | 0.301 – 0.742 | 5.1 | 11% / 57% | 80,702 | 295.4 | 238.1 – 386.5 | 5,426 Earth Rune, 1,085 Death Rune | 0.71 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Mystic Water Staff + Earth Wave | 0.252 | 0.261 – 0.29 | 0.217 – 0.512 | 3.7 | 9% / 84% | 111,536 | 408.3 | 328.8 – 532.8 | 5,434 Earth Rune, 1,087 Death Rune | 4.62 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Mystic Water Staff + Fire Wave | 0.667 | 0.659 – 0.699 | 0.546 – 0.783 | 10 | 11% / 57% | 74,616 | 273.1 | 220.6 – 357.4 | 5,399 Fire Rune, 1,080 Death Rune | 1.36 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Mystic Water Staff + Fire Wave | 0.898 | 0.882 – 0.933 | 0.731 – 1.041 | 7.3 | 17% / 79% | 85,554 | 313.2 | 252.8 – 409.5 | 5,414 Fire Rune, 1,083 Death Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Mystic Water Staff + Fire Wave | 1.079 | 1.065 – 1.129 | 0.885 – 1.264 | 14.3 | 17% / 77% | 116,603 | 426.9 | 345.1 – 560.2 | 5,375 Fire Rune, 1,075 Death Rune | 0.06 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Mystic Water Staff + Earth Wave | 0.363 | 0.376 – 0.418 | 0.313 – 0.786 | 5.1 | 12% / 57% | 84,234 | 308.4 | 248.5 – 403.4 | 5,426 Earth Rune, 1,085 Death Rune | 2.17 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Mystic Water Staff + Air Surge | 1.298 | 1.285 – 1.359 | 1.069 – 1.518 | 19.5 | 2% / 74% | 101,044 | 369.9 | 299.4 – 485 | 6,416 Air Rune, 2,138 Death Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Mystic Water Staff + Water Wave | 0.359 | 0.354 – 0.374 | 0.292 – 0.417 | 3.8 | 7% / 87% | 148,900 | 545.1 | 439.6 – 710.2 | 5,433 Water Rune, 1,087 Death Rune | 16.62 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Mystic Water Staff + Air Surge | 0.377 | 0.372 – 0.393 | 0.308 – 0.44 | 4.8 | 6% / 86% | 152,129 | 556.9 | 449.3 – 726.1 | 6,513 Air Rune, 2,171 Death Rune | 22.06 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Mystic Water Staff + Water Wave | 0.001 | 0.001 – 0.549 | 0.001 – 0.729 | 0 | 12% / 87% | 146,587 | 536.6 | 431.3 – 697.5 | 5,454 Water Rune, 1,091 Death Rune | 12.97 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Mystic Water Staff + Air Surge | 0.371 | 0.366 – 0.388 | 0.303 – 0.436 | 4.5 | 6% / 87% | 144,476 | 528.9 | 426.6 – 689.5 | 6,515 Air Rune, 2,172 Death Rune | 12.79 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Mystic Water Staff + Water Wave | 0.411 | 0.406 – 0.43 | 0.337 – 0.481 | 5.1 | 8% / 86% | 152,810 | 559.4 | 451.3 – 729.5 | 5,426 Water Rune, 1,085 Death Rune | 35.11 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Mystic Water Staff + Air Surge | 0.889 | 0.876 – 0.927 | 0.724 – 1.034 | 10.1 | 14% / 78% | 110,349 | 403.9 | 326.3 – 528.6 | 6,478 Air Rune, 2,159 Death Rune | 8.88 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Mystic Water Staff + Earth Wave | 0.594 | 0.586 – 0.62 | 0.486 – 0.693 | 6.7 | 1% / 62% | 79,759 | 292 | 235.6 – 381.8 | 5,417 Earth Rune, 1,084 Death Rune | 1.01 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Mystic Water Staff + Fire Wave | 0.866 | 0.853 – 0.903 | 0.705 – 1.009 | 9.1 | 14% / 78% | 135,794 | 497.1 | 401.4 – 650 | 5,404 Fire Rune, 1,081 Death Rune | 7.74 | Desert Plains |
| Sea Drake | 70 | Empowered | Mystic Water Staff + Earth Wave | 0.558 | 0.55 – 0.582 | 0.454 – 0.65 | 4.1 | 9% / 76% | 123,028 | 450.4 | 363.3 – 589 | 5,432 Earth Rune, 1,086 Death Rune | 7.27 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Mystic Water Staff + Water Wave | 0.022 | 0.024 – 2.022 | 0.019 – 2.662 | 0.2 | 39% / 8% | 112,280 | 411 | 328.5 – 531.8 | 5,453 Water Rune, 1,091 Death Rune | 10.51 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Mystic Water Staff + Air Surge | 1.81 | 1.784 – 1.887 | 1.478 – 2.101 | 19.6 | 29% / 76% | 110,512 | 404.6 | 327.4 – 530.4 | 6,414 Air Rune, 2,138 Death Rune | 3.19 | Glowing Depths |
| Glowsquid | 72 | Empowered | Mystic Water Staff + Earth Wave | 0.558 | 0.55 – 0.582 | 0.454 – 0.649 | 5.7 | 1% / 63% | 89,001 | 325.8 | 262.9 – 426.2 | 5,423 Earth Rune, 1,085 Death Rune | 1.91 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Mystic Water Staff + Air Surge | 1.687 | 1.664 – 1.759 | 1.378 – 1.959 | 16.3 | 28% / 78% | 122,493 | 448.4 | 362.7 – 588.8 | 6,436 Air Rune, 2,146 Death Rune | 5.81 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Mystic Water Staff + Earth Wave | 0.54 | 0.531 – 0.562 | 0.439 – 0.627 | 5 | 1% / 64% | 91,365 | 334.5 | 269.8 – 437.6 | 5,427 Earth Rune, 1,085 Death Rune | 2.58 | Glowing Depths |
| Sand Drake | 73 | Empowered | Mystic Water Staff + Air Surge | 1.594 | 1.572 – 1.662 | 1.302 – 1.853 | 15.8 | 23% / 79% | 155,854 | 570.5 | 461.4 – 749.4 | 6,440 Air Rune, 2,147 Death Rune | 30.81 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Mystic Water Staff + Earth Wave | 0.496 | 0.488 – 0.517 | 0.403 – 0.576 | 3.6 | 9% / 65% | 94,492 | 345.9 | 279 – 452.2 | 5,435 Earth Rune, 1,087 Death Rune | 3.86 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 1.43 | 0 – 1.87 | — | 34% / 82% |  |  | 292.1 – 484.1 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Mystic Water Staff + Air Surge | 0.416 | 0.411 – 0.435 | 0.341 – 0.487 | 3.8 | 7% / 7% | 120,757 | 442.1 | 356.5 – 578 | 6,520 Air Rune, 2,173 Death Rune | 24.06 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Mystic Water Staff + Earth Wave | 0.289 | 0.283 – 0.299 | 0.234 – 0.335 | 0.7 | 6% / 73% | 108,904 | 398.7 | 321.3 – 520.8 | 5,451 Earth Rune, 1,090 Death Rune | 5.46 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Mystic Water Staff + Water Wave | 0.247 | 0.243 – 0.257 | 0.2 – 0.287 | 1.7 | 5% / 89% | 180,274 | 659.9 | 532 – 857.3 | 5,445 Water Rune, 1,089 Death Rune | 52.88 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Mystic Water Staff + Fire Wave | 0.241 | 0.238 – 0.252 | 0.196 – 0.281 | 2.7 | 5% / 88% | 183,876 | 673.1 | 542.8 – 876.4 | 5,439 Fire Rune, 1,088 Death Rune | 35.99 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Mystic Water Staff + Air Surge | 0.213 | 0.221 – 0.245 | 0.184 – 0.422 | 2.1 | 6% / 71% | 136,238 | 498.7 | 401.5 – 651.4 | 6,532 Air Rune, 2,177 Death Rune | 42.41 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Mystic Water Staff + Fire Wave | 0.31 | 0.305 – 0.323 | 0.252 – 0.36 | 2.4 | 6% / 7% | 180,917 | 662.3 | 534 – 865.2 | 5,441 Fire Rune, 1,088 Death Rune | 86.93 | Windy Plains |
| Baby Wurm | 79 | Empowered | Mystic Water Staff + Air Surge | 0 | 0 – 1.597 | 0 – 2.084 | — | 32% / 82% |  |  | 503.6 – 834.7 | 0 Air Rune, 0 Death Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Mystic Water Staff + Water Wave | 0.234 | 0.241 – 0.267 | 0.201 – 0.44 | 2.3 | 7% / 69% | 121,338 | 444.2 | 357.6 – 580.2 | 5,442 Water Rune, 1,088 Death Rune | 25.71 | Dreary Barrens |
| Nightwing | 79 | Empowered | Mystic Water Staff + Air Surge | 0.151 | 0.167 – 0.425 | 0.134 – 0.565 | 1.5 | 1% / 88% | 161,887 | 592.6 | 476.7 – 771 | 6,535 Air Rune, 2,178 Death Rune | 43.38 | Dreary Barrens |
| Vampire | 79 | Empowered | Mystic Water Staff + Air Surge | 0.845 | 0.834 – 0.882 | 0.688 – 0.983 | 8.7 | 14% / 8% | 130,901 | 479.2 | 386.9 – 626.5 | 6,488 Air Rune, 2,163 Death Rune | 19.39 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Mystic Water Staff + Earth Wave | 0.29 | 0.285 – 0.302 | 0.235 – 0.336 | 1.7 | 6% / 73% | 161,191 | 590.1 | 475.7 – 770.5 | 5,445 Earth Rune, 1,089 Death Rune | 70.99 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Mystic Water Staff + Water Wave | 0.192 | 0.189 – 0.199 | 0.156 – 0.223 | 1.1 | 4% / 89% | 192,430 | 704.4 | 567.8 – 915 | 5,448 Water Rune, 1,090 Death Rune | 96.7 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Mystic Water Staff + Air Surge | 1.218 | 1.2 – 1.27 | 0.991 – 1.413 | 7.3 | 19% / 9% | 203,037 | 743.3 | 600 – 957.6 | 6,497 Air Rune, 2,166 Death Rune | 77.27 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Mystic Water Staff + Air Surge | 0.089 | 0.099 – 0.419 | 0.079 – 0.556 | 0.9 | 1% / 87% | 203,364 | 744.5 | 598.6 – 968.1 | 6,540 Air Rune, 2,180 Death Rune | 62.7 | Dreary Barrens |
| Moongazer | 81 | Empowered | Mystic Water Staff + Air Surge | 0.228 | 0.236 – 0.259 | 0.197 – 0.367 | 1.4 | 6% / 73% | 63,398 | 232.1 | 187 – 303.1 | 6,536 Air Rune, 2,179 Death Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Mystic Water Staff + Fire Wave | 0.243 | 0.239 – 0.253 | 0.197 – 0.282 | 1.8 | 5% / 89% | 235,538 | 862.2 | 695.1 – 1,114.1 | 5,445 Fire Rune, 1,089 Death Rune | 107.42 | Windy Plains |
| Elder Vampire | 82 | Empowered | Mystic Water Staff + Air Surge | 0.762 | 0.751 – 0.795 | 0.619 – 0.886 | 5.7 | 13% / 81% | 201,378 | 737.2 | 594.8 – 964.3 | 6,507 Air Rune, 2,169 Death Rune | 89.74 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Mystic Water Staff + Air Surge | 0 | 0 – 1.643 | 0 – 2.171 | — | 31% / 82% |  |  | 425.8 – 703.9 | 0 Air Rune, 0 Death Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Mystic Water Staff + Air Surge | 1.009 | 0.991 – 1.049 | 0.821 – 1.17 | 6.5 | 18% / 83% | 180,955 | 662.4 | 534.6 – 864.9 | 6,502 Air Rune, 2,167 Death Rune | 94.62 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Mystic Water Staff + Air Surge | 0.101 | 0.112 – 0.663 | 0.09 – 0.849 | 0.2 | 16% / 84% | 187,582 | 686.7 | 552.5 – 896.3 | 6,544 Air Rune, 2,181 Death Rune | 84.18 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Mystic Water Staff + Air Surge | 0.181 | 0.185 – 0.201 | 0.156 – 0.249 | 0.6 | 5% / 78% | 183,968 | 673.5 | 542.7 – 879.7 | 6,542 Air Rune, 2,180 Death Rune | 105.19 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Mystic Water Staff + Air Surge | 0.262 | 0.271 – 0.301 | 0.226 – 0.503 | 2.5 | 8% / 70% | 154,366 | 565.1 | 454.9 – 738.2 | 6,529 Air Rune, 2,176 Death Rune | 74.23 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Mystic Water Staff + Fire Wave | 0.231 | 0.227 – 0.24 | 0.188 – 0.268 | 1.5 | 5% / 74% | 211,325 | 773.6 | 623.6 – 1,010.2 | 5,446 Fire Rune, 1,089 Death Rune | 129.72 | Windy Plains |
| Black Dragon | 85 | Empowered | Mystic Water Staff + Water Wave | 0.185 | 0.181 – 0.192 | 0.15 – 0.214 | 1.1 | 4% / 9% | 223,171 | 817 | 658.5 – 1,056.2 | 5,448 Water Rune, 1,090 Death Rune | 151.8 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Mystic Water Staff + Fire Wave | 0.191 | 0.187 – 0.199 | 0.155 – 0.222 | 1.1 | 4% / 89% | 266,825 | 976.8 | 787.3 – 1,262.8 | 5,448 Fire Rune, 1,090 Death Rune | 165.17 | Windy Plains |
| Blood Imp | 86 | Empowered | Mystic Water Staff + Fire Wave | 0.507 | 0.497 – 0.526 | 0.412 – 0.589 | 3.1 | 9% / 83% | 179,505 | 657.1 | 529.9 – 857.8 | 5,437 Fire Rune, 1,088 Death Rune | 48.83 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Mystic Water Staff + Water Wave | 0.274 | 0.27 – 0.286 | 0.223 – 0.319 | 1.6 | 6% / 74% | 177,950 | 651.4 | 525.1 – 850.7 | 5,446 Water Rune, 1,089 Death Rune | 113.41 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Mystic Water Staff + Water Wave | 0.88 | 0.863 – 0.915 | 0.715 – 1.021 | 4.8 | 17% / 84% | 190,842 | 698.6 | 563.6 – 912.1 | 5,428 Water Rune, 1,086 Death Rune | 110.01 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Mystic Water Staff + Air Surge | 0.47 | 0.461 – 0.488 | 0.382 – 0.545 | 2.5 | 9% / 83% | 203,513 | 745 | 600.7 – 972.5 | 6,529 Air Rune, 2,176 Death Rune | 106.06 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Mystic Water Staff + Water Wave | 0.161 | 0.158 – 0.168 | 0.131 – 0.187 | 0.8 | 4% / 9% | 230,894 | 845.2 | 681.2 – 1,093 | 5,450 Water Rune, 1,090 Death Rune | 166.21 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Mystic Water Staff + Earth Wave | 0.445 | 0.436 – 0.462 | 0.361 – 0.516 | 2 | 9% / 83% | 208,709 | 764 | 616 – 997.5 | 5,443 Earth Rune, 1,089 Death Rune | 124.9 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Mystic Water Staff + Earth Wave | 0.567 | 0.556 – 0.59 | 0.461 – 0.658 | 3.2 | 11% / 82% | 216,220 | 791.5 | 638.3 – 1,033.3 | 5,436 Earth Rune, 1,087 Death Rune | 134.43 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Mystic Water Staff + Air Surge | 0.141 | 0.138 – 0.146 | 0.115 – 0.164 | 0.7 | 3% / 9% | 246,950 | 904 | 728.6 – 1,169.2 | 6,541 Air Rune, 2,180 Death Rune | 177.73 | Bloodlands |
| Blood Summoner | 90 | Empowered | Mystic Water Staff + Earth Wave | 0.242 | 0.237 – 0.251 | 0.196 – 0.281 | 1.1 | 5% / 76% | 200,387 | 733.5 | 591.3 – 958.1 | 5,448 Earth Rune, 1,090 Death Rune | 134.71 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Mystic Water Staff + Earth Wave | 0.176 | 0.172 – 0.182 | 0.143 – 0.204 | 1 | 4% / 89% | 236,027 | 864 | 696.4 – 1,123.7 | 5,449 Earth Rune, 1,090 Death Rune | 181.78 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Mystic Water Staff + Water Wave | 0.128 | 0.125 – 0.132 | 0.104 – 0.148 | 0.2 | 3% / 91% | 226,103 | 827.7 | 667 – 1,065.2 | 5,454 Water Rune, 1,091 Death Rune | 163.3 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Mystic Water Staff + Earth Wave | 0.264 | 0.258 – 0.274 | 0.214 – 0.306 | 1.4 | 6% / 74% | 198,559 | 726.9 | 585.9 – 949.2 | 5,447 Earth Rune, 1,089 Death Rune | 145.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Mystic Water Staff + Earth Wave | 0.534 | 0.523 – 0.553 | 0.434 – 0.62 | 2.9 | 1% / 82% | 226,727 | 830 | 669.3 – 1,083.5 | 5,439 Earth Rune, 1,088 Death Rune | 153.59 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Mystic Water Staff + Earth Wave | 0.191 | 0.187 – 0.198 | 0.155 – 0.222 | 0.5 | 5% / 79% | 184,118 | 674 | 543.2 – 880.5 | 5,452 Earth Rune, 1,090 Death Rune | 100.99 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Mystic Water Staff + Earth Wave | 0.929 | 0.911 – 0.963 | 0.755 – 1.078 | 4.8 | 19% / 82% | 227,364 | 832.3 | 671.4 – 1,086.6 | 5,428 Earth Rune, 1,086 Death Rune | 156.85 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Mystic Water Staff + Air Surge | 0.159 | 0.156 – 0.165 | 0.129 – 0.185 | 1 | 3% / 9% | 321,598 | 1,177.3 | 948.9 – 1,522.2 | 6,539 Air Rune, 2,180 Death Rune | 284.84 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Mystic Water Staff + Air Surge | 0 | 0 – 1.018 | 0 – 1.336 | — | 23% / 86% |  |  | 515.6 – 851.8 | 0 Air Rune, 0 Death Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Mystic Water Staff + Air Surge | 0 | 0 – 0.651 | 0 – 0.854 | — | 15% / 85% |  |  | 556.9 – 924.4 | 0 Air Rune, 0 Death Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Mystic Water Staff + Fire Wave | 0.142 | 0.139 – 0.147 | 0.115 – 0.165 | 0.3 | 4% / 91% | 217,169 | 795 | 640.7 – 1,028.6 | 5,453 Fire Rune, 1,091 Death Rune | 147.26 | Storm Valley |
| Storm Elemental | 92 | Empowered | Mystic Water Staff + Fire Wave | 0.212 | 0.208 – 0.22 | 0.172 – 0.246 | 1.2 | 4% / 77% | 155,601 | 569.6 | 459.1 – 743.9 | 5,448 Fire Rune, 1,090 Death Rune | 57.4 | Storm Valley |
| Storm Fang | 92 | Empowered | Mystic Water Staff + Fire Wave | 0.443 | 0.436 – 0.462 | 0.36 – 0.515 | 2.7 | 8% / 84% | 227,146 | 831.5 | 670.5 – 1,085.4 | 5,440 Fire Rune, 1,088 Death Rune | 122.53 | Storm Valley |
| Storm Lynx | 92 | Empowered | Mystic Water Staff + Fire Wave | 0.157 | 0.154 – 0.164 | 0.128 – 0.183 | 1 | 4% / 9% | 245,335 | 898.1 | 723.9 – 1,161.2 | 5,449 Fire Rune, 1,090 Death Rune | 160.22 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Mystic Water Staff + Air Surge | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 0.9 | 3% / 9% | 286,506 | 1,048.8 | 845.3 – 1,356.2 | 6,540 Air Rune, 2,180 Death Rune | 255.58 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Mystic Water Staff + Air Surge | 0.884 | 0.868 – 0.92 | 0.719 – 1.026 | 5.2 | 15% / 85% | 202,702 | 742 | 598.7 – 967.8 | 6,510 Air Rune, 2,170 Death Rune | 162.28 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Mystic Water Staff + Air Surge | 0.434 | 0.425 – 0.45 | 0.352 – 0.503 | 2.7 | 8% / 84% | 202,383 | 740.9 | 597.4 – 967.1 | 6,528 Air Rune, 2,176 Death Rune | 101.1 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 0.301 | 0 – 0.397 | — | 8% / 9% |  |  | 621.2 – 994.4 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 0.401 | 0 – 0.528 | — | 1% / 75% |  |  | 497.9 – 826.8 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Mystic Water Staff + Air Surge | 0.231 | 0.227 – 0.24 | 0.187 – 0.268 | 1.3 | 4% / 78% | 238,680 | 873.7 | 704.3 – 1,141.1 | 6,537 Air Rune, 2,179 Death Rune | 202.84 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Mystic Water Staff + Earth Wave | 0.725 | 0.71 – 0.751 | 0.589 – 0.841 | 2.6 | 15% / 85% | 184,570 | 675.6 | 544.8 – 882 | 5,440 Earth Rune, 1,088 Death Rune | 102.68 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 1.278 | 0 – 1.687 | — | 29% / 84% |  |  | 530.2 – 877.8 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 0.267 | 0 – 0.351 | — | 7% / 9% |  |  | 624.4 – 1,003.1 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Mystic Water Staff + Water Wave | 0 | 0 – 0.373 | 0 – 0.49 | — | 9% / 76% |  |  | 406.5 – 675.2 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Mystic Water Staff + Earth Wave | 0.397 | 0.388 – 0.411 | 0.322 – 0.46 | 1.4 | 8% / 84% | 236,281 | 865 | 697.2 – 1,129.1 | 5,446 Earth Rune, 1,089 Death Rune | 164.32 | Drowned Abyss |
| Drowned One | 95 | Empowered | Mystic Water Staff + Earth Wave | 0.214 | 0.21 – 0.222 | 0.174 – 0.249 | 0.9 | 5% / 77% | 226,315 | 828.5 | 667.7 – 1,082.1 | 5,449 Earth Rune, 1,090 Death Rune | 170 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Mystic Water Staff + Earth Wave | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.5 | 3% / 9% | 219,418 | 803.2 | 647.3 – 1,039 | 5,452 Earth Rune, 1,090 Death Rune | 112.91 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Mystic Water Staff + Earth Wave | 0.211 | 0.207 – 0.219 | 0.171 – 0.245 | 0.7 | 5% / 78% | 198,161 | 725.4 | 584.6 – 947.6 | 5,450 Earth Rune, 1,090 Death Rune | 150.19 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Mystic Water Staff + Earth Wave | 0.15 | 0.147 – 0.155 | 0.122 – 0.174 | 0.1 | 4% / 81% | 125,477 | 459.3 | 370.1 – 600.1 | 5,454 Earth Rune, 1,091 Death Rune | 67.71 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Mystic Water Wand + Air Surge | 0.786 | 0.761 – 0.919 | 0.58 – 2.675 | 505.2 | 91% / 6% | 16 | 0.1 | 0 – 0.1 | 3,880 Air Rune, 1,293 Death Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Mystic Water Wand + Air Surge | 0.748 | 0.726 – 0.873 | 0.559 – 2.228 | 481 | 88% / 9% | 111 | 0.4 | 0.3 – 0.6 | 4,077 Air Rune, 1,359 Death Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Mystic Water Wand + Air Surge | 0.761 | 0.738 – 0.888 | 0.566 – 2.789 | 488.9 | 87% / 3% | 26 | 0.1 | 0.1 – 0.1 | 4,012 Air Rune, 1,338 Death Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Mystic Water Wand + Air Surge | 1.408 | 1.354 – 1.619 | 1.067 – 2.873 | 452.7 | 89% / 9% | 74 | 0.3 | 0.2 – 0.4 | 4,308 Air Rune, 1,436 Death Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Mystic Water Wand + Air Surge | 1.304 | 1.265 – 1.485 | 0.999 – 2.361 | 419.1 | 84% / 12% | 232 | 0.8 | 0.6 – 1.2 | 4,582 Air Rune, 1,527 Death Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Mystic Water Wand + Air Surge | 1.633 | 1.577 – 1.859 | 1.25 – 2.947 | 419.8 | 86% / 11% | 103 | 0.4 | 0.3 – 0.5 | 4,577 Air Rune, 1,526 Death Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Mystic Water Wand + Fire Wave | 1.756 | 1.71 – 1.993 | 1.365 – 2.744 | 376.4 | 78% / 5% | 146 | 0.5 | 0.4 – 0.7 | 4,109 Fire Rune, 822 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Mystic Water Wand + Air Surge | 1.627 | 1.579 – 1.867 | 1.247 – 3.074 | 418.4 | 78% / 15% | 422 | 1.5 | 1.2 – 2.2 | 4,588 Air Rune, 1,529 Death Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Mystic Water Wand + Air Surge | 2.028 | 1.973 – 2.291 | 1.581 – 3.008 | 372.5 | 8% / 15% | 270 | 1 | 0.8 – 1.4 | 4,962 Air Rune, 1,654 Death Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Mystic Water Wand + Water Wave | 1.369 | 1.341 – 1.515 | 1.103 – 2.015 | 293.3 | 57% / 31% | 2,609 | 9.6 | 7.4 – 12.8 | 4,674 Water Rune, 935 Death Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Mystic Water Wand + Air Surge | 2.506 | 2.454 – 2.682 | 2.08 – 3.1 | 201.4 | 72% / 23% | 1,054 | 3.9 | 3 – 5 | 6,358 Air Rune, 2,119 Death Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Mystic Water Wand + Air Surge | 2.186 | 2.118 – 2.444 | 1.73 – 3.168 | 351.3 | 82% / 18% | 758 | 2.8 | 2.1 – 3.8 | 5,135 Air Rune, 1,712 Death Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Mystic Water Wand + Earth Wave | 1.513 | 1.477 – 1.669 | 1.224 – 2.286 | 277.8 | 57% / 1% | 804 | 2.9 | 2.3 – 3.9 | 4,778 Earth Rune, 956 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Mystic Water Wand + Water Wave | 1.596 | 1.574 – 1.711 | 1.334 – 2.095 | 157.8 | 44% / 13% | 2,153 | 7.9 | 6.2 – 10.2 | 5,594 Water Rune, 1,119 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Mystic Water Wand + Fire Wave | 0.946 | 0.942 – 1.018 | 0.788 – 1.258 | 121.6 | 29% / 59% | 19,859 | 72.7 | 57.5 – 94 | 5,840 Fire Rune, 1,168 Death Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Mystic Water Wand + Fire Wave | 0.801 | 0.793 – 0.852 | 0.665 – 0.991 | 73.6 | 21% / 53% | 29,197 | 106.9 | 85.5 – 139.3 | 6,166 Fire Rune, 1,233 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Mystic Water Wand + Air Surge | 2.826 | 2.772 – 3.052 | 2.315 – 3.633 | 242.2 | 8% / 3% | 3,509 | 12.8 | 10 – 16.9 | 6,025 Air Rune, 2,008 Death Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Mystic Water Wand + Earth Wave | 2.207 | 2.156 – 2.425 | 1.783 – 3.051 | 283.7 | 71% / 34% | 7,304 | 26.7 | 20.7 – 35.5 | 4,739 Earth Rune, 948 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Mystic Water Wand + Water Wave | 0.951 | 0.946 – 1.004 | 0.787 – 1.132 | 40.8 | 25% / 2% | 6,050 | 22.1 | 17.8 – 29 | 6,390 Water Rune, 1,278 Death Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Mystic Water Wand + Fire Wave | 0.612 | 0.61 – 0.65 | 0.51 – 0.747 | 41.4 | 16% / 64% | 43,248 | 158.3 | 127.1 – 207.2 | 6,385 Fire Rune, 1,277 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Mystic Water Wand + Fire Wave | 1.062 | 1.052 – 1.132 | 0.881 – 1.321 | 75.9 | 26% / 2% | 6,479 | 23.7 | 18.9 – 30.9 | 6,151 Fire Rune, 1,230 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Mystic Water Wand + Earth Wave | 1.013 | 1.008 – 1.081 | 0.84 – 1.277 | 93 | 26% / 2% | 7,863 | 28.8 | 22.8 – 37.1 | 6,034 Earth Rune, 1,207 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Mystic Water Wand + Air Surge | 0.552 | 0.549 – 0.589 | 0.461 – 0.699 | 59.2 | 16% / 67% | 31,629 | 115.8 | 93.1 – 150.4 | 7,517 Air Rune, 2,506 Death Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Mystic Water Wand + Fire Wave | 0.631 | 0.629 – 0.669 | 0.522 – 0.758 | 35.3 | 16% / 73% | 60,463 | 221.3 | 177.8 – 290.5 | 6,427 Fire Rune, 1,285 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Mystic Water Wand + Air Surge | 0.607 | 0.605 – 0.642 | 0.503 – 0.729 | 32.5 | 15% / 72% | 41,724 | 152.7 | 122.8 – 200.4 | 7,735 Air Rune, 2,578 Death Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Mystic Water Wand + Air Surge | 0.92 | 0.914 – 0.984 | 0.763 – 1.186 | 84.5 | 22% / 25% | 11,001 | 40.3 | 32 – 52.3 | 7,311 Air Rune, 2,437 Death Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Mystic Water Wand + Fire Wave | 2.534 | 2.502 – 2.69 | 2.106 – 3.076 | 130.3 | 58% / 49% | 16,748 | 61.3 | 48.5 – 79.4 | 5,781 Fire Rune, 1,156 Death Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Mystic Water Wand + Air Surge | 0.298 | 0.332 – 1.059 | 0.267 – 1.403 | 15.3 | 29% / 74% | 25,362 | 92.8 | 72.2 – 119.6 | 7,875 Air Rune, 2,625 Death Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Mystic Water Wand + Fire Wave | 2.208 | 2.183 – 2.331 | 1.831 – 2.661 | 105.2 | 49% / 55% | 37,710 | 138.1 | 109.1 – 178.1 | 5,952 Fire Rune, 1,190 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Mystic Water Wand + Fire Wave | 1.497 | 1.478 – 1.585 | 1.237 – 1.813 | 83.7 | 33% / 52% | 24,954 | 91.3 | 72.7 – 118.8 | 6,098 Fire Rune, 1,220 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Mystic Water Wand + Air Surge | 1.143 | 1.136 – 1.208 | 0.948 – 1.355 | 49 | 24% / 5% | 28,338 | 103.7 | 83.3 – 135.5 | 7,600 Air Rune, 2,534 Death Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Mystic Water Wand + Water Wave | 0.32 | 0.335 – 0.372 | 0.275 – 0.853 | 13.7 | 17% / 3% | 16,378 | 60 | 48.2 – 78.3 | 6,574 Water Rune, 1,315 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Mystic Water Wand + Air Surge | 0.564 | 0.56 – 0.594 | 0.467 – 0.669 | 22.7 | 14% / 76% | 67,636 | 247.6 | 199.8 – 324.2 | 7,815 Air Rune, 2,605 Death Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Mystic Water Wand + Earth Wave | 2.016 | 1.985 – 2.109 | 1.663 – 2.383 | 86.4 | 44% / 59% | 39,083 | 143.1 | 113.6 – 185.6 | 6,080 Earth Rune, 1,216 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Mystic Water Wand + Earth Wave | 0.725 | 0.723 – 0.769 | 0.603 – 0.871 | 34.5 | 17% / 3% | 15,851 | 58 | 46.6 – 76.2 | 6,432 Earth Rune, 1,286 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Mystic Water Wand + Air Surge | 0.55 | 0.547 – 0.582 | 0.455 – 0.655 | 27.2 | 14% / 75% | 46,906 | 171.7 | 138.2 – 224.5 | 7,778 Air Rune, 2,593 Death Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Mystic Water Wand + Fire Wave | 2.298 | 2.258 – 2.401 | 1.892 – 2.717 | 92.3 | 5% / 57% | 25,301 | 92.6 | 73.4 – 119.6 | 6,039 Fire Rune, 1,208 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Mystic Water Wand + Air Surge | 0.505 | 0.502 – 0.534 | 0.418 – 0.602 | 21.6 | 13% / 76% | 52,411 | 191.9 | 155 – 251.3 | 7,824 Air Rune, 2,608 Death Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Mystic Water Wand + Fire Wave | 0.539 | 0.536 – 0.567 | 0.446 – 0.637 | 21 | 12% / 37% | 38,944 | 142.6 | 115.2 – 186.8 | 6,524 Fire Rune, 1,305 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Mystic Water Wand + Air Surge | 0.291 | 0.286 – 0.303 | 0.236 – 0.338 | 4.6 | 9% / 81% | 67,778 | 248.1 | 200.2 – 324.6 | 7,963 Air Rune, 2,654 Death Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Mystic Water Wand + Water Wave | 0.378 | 0.373 – 0.396 | 0.309 – 0.444 | 9.2 | 9% / 81% | 75,382 | 275.9 | 222.8 – 360.9 | 6,604 Water Rune, 1,321 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Mystic Water Wand + Air Surge | 2.316 | 2.289 – 2.445 | 1.921 – 2.791 | 106.3 | 46% / 59% | 37,475 | 137.2 | 108.3 – 177 | 7,133 Air Rune, 2,378 Death Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Mystic Water Wand + Fire Wave | 0.48 | 0.476 – 0.504 | 0.396 – 0.563 | 17.1 | 12% / 79% | 79,712 | 291.8 | 236.1 – 383 | 6,550 Fire Rune, 1,310 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Mystic Water Wand + Earth Wave | 0.243 | 0.255 – 0.284 | 0.209 – 0.557 | 12.5 | 13% / 77% | 83,220 | 304.6 | 246 – 397.8 | 6,582 Earth Rune, 1,316 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Mystic Water Wand + Fire Wave | 0.565 | 0.562 – 0.597 | 0.467 – 0.672 | 20.7 | 13% / 37% | 22,020 | 80.6 | 65.2 – 105.6 | 6,526 Fire Rune, 1,305 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Mystic Water Wand + Air Surge | 0.547 | 0.603 – 1.929 | 0.49 – 2.495 | 19.5 | 43% / 58% | 25,287 | 92.6 | 71.3 – 119.2 | 7,841 Air Rune, 2,614 Death Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Mystic Water Wand + Fire Wave | 0.485 | 0.479 – 0.508 | 0.399 – 0.567 | 16.4 | 12% / 77% | 50,245 | 183.9 | 148.8 – 241.5 | 6,555 Fire Rune, 1,311 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Mystic Water Wand + Air Surge | 1.191 | 1.184 – 1.256 | 0.986 – 1.411 | 40.3 | 26% / 59% | 41,322 | 151.3 | 121.4 – 198.1 | 7,671 Air Rune, 2,557 Death Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Mystic Water Wand + Earth Wave | 0.822 | 0.87 – 0.971 | 0.716 – 2.03 | 37.8 | 41% / 62% | 56,758 | 207.8 | 162.3 – 271.7 | 6,410 Earth Rune, 1,282 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Mystic Water Wand + Air Surge | 0.342 | 0.34 – 0.359 | 0.281 – 0.403 | 10.5 | 9% / 82% | 84,658 | 309.9 | 250.4 – 404.9 | 7,914 Air Rune, 2,638 Death Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Mystic Water Wand + Air Surge | 0.83 | 0.87 – 0.963 | 0.72 – 1.982 | 28.9 | 4% / 64% | 42,801 | 156.7 | 124.7 – 204.6 | 7,765 Air Rune, 2,588 Death Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Mystic Water Wand + Air Surge | 1.782 | 1.766 – 1.887 | 1.481 – 2.125 | 63.6 | 4% / 63% | 42,188 | 154.4 | 124.2 – 200.5 | 7,481 Air Rune, 2,494 Death Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Mystic Water Wand + Earth Wave | 0.784 | 0.824 – 0.909 | 0.68 – 1.895 | 30.5 | 38% / 66% | 70,272 | 257.2 | 204.2 – 335.9 | 6,459 Earth Rune, 1,292 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Mystic Water Wand + Air Surge | 0.843 | 0.833 – 0.882 | 0.693 – 0.987 | 16.7 | 18% / 69% | 52,935 | 193.8 | 156.8 – 254.4 | 7,864 Air Rune, 2,621 Death Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Mystic Water Wand + Air Surge | 0.404 | 0.4 – 0.423 | 0.331 – 0.474 | 11.5 | 1% / 79% | 88,421 | 323.7 | 261.6 – 424 | 7,906 Air Rune, 2,635 Death Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Mystic Water Wand + Air Surge | 0.211 | 0.21 – 0.223 | 0.174 – 0.251 | 9.7 | 5% / 8% | 116,979 | 428.2 | 345.9 – 560.2 | 7,921 Air Rune, 2,640 Death Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Mystic Water Wand + Fire Wave | 1.74 | 1.724 – 1.827 | 1.443 – 2.029 | 48.6 | 36% / 67% | 51,836 | 189.8 | 152.4 – 247.9 | 6,336 Fire Rune, 1,267 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Mystic Water Wand + Air Surge | 0.247 | 0.246 – 0.259 | 0.204 – 0.291 | 8 | 5% / 64% | 67,083 | 245.6 | 198.2 – 321 | 7,935 Air Rune, 2,645 Death Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Mystic Water Wand + Earth Wave | 0.224 | 0.235 – 0.26 | 0.193 – 0.542 | 8.2 | 11% / 43% | 49,709 | 182 | 146.8 – 237.6 | 6,611 Earth Rune, 1,322 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Mystic Water Wand + Water Wave | 0.355 | 0.354 – 0.377 | 0.294 – 0.427 | 22.8 | 8% / 51% | 67,830 | 248.3 | 200.3 – 325.1 | 6,512 Water Rune, 1,302 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Mystic Water Wand + Air Surge | 0.08 | 0.088 – 0.787 | 0.071 – 1.037 | 2.1 | 19% / 43% | 31,032 | 113.6 | 91.4 – 147.5 | 7,983 Air Rune, 2,661 Death Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Mystic Water Wand + Air Surge | 1.601 | 1.585 – 1.677 | 1.326 – 1.867 | 43.8 | 34% / 67% | 67,542 | 247.2 | 198.5 – 323.7 | 7,643 Air Rune, 2,548 Death Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Mystic Water Wand + Water Wave | 0.258 | 0.254 – 0.269 | 0.209 – 0.3 | 4.5 | 6% / 85% | 115,450 | 422.6 | 340.9 – 551.3 | 6,636 Water Rune, 1,327 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Mystic Water Wand + Fire Wave | 0.422 | 0.417 – 0.442 | 0.346 – 0.495 | 10.6 | 1% / 49% | 38,700 | 141.7 | 114.5 – 185.5 | 6,594 Fire Rune, 1,319 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Mystic Water Wand + Air Surge | 0.236 | 0.233 – 0.247 | 0.193 – 0.278 | 6.3 | 6% / 81% | 117,226 | 429.1 | 346.3 – 561.2 | 7,948 Air Rune, 2,650 Death Rune | 0.02 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Mystic Water Wand + Earth Wave | 0.377 | 0.393 – 0.436 | 0.324 – 0.975 | 12.4 | 19% / 67% | 69,960 | 256.1 | 206 – 334.4 | 6,582 Earth Rune, 1,316 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Mystic Water Wand + Water Wave | 0.282 | 0.278 – 0.294 | 0.229 – 0.328 | 6.3 | 7% / 84% | 109,827 | 402 | 324.4 – 524.8 | 6,624 Water Rune, 1,325 Death Rune | 0.03 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Mystic Water Wand + Air Surge | 0.044 | 0.049 – 0.999 | 0.039 – 1.315 | 1.1 | 26% / 71% | 90,078 | 329.8 | 263.2 – 426.4 | 7,991 Air Rune, 2,664 Death Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Mystic Water Wand + Earth Wave | 0.425 | 0.419 – 0.443 | 0.346 – 0.495 | 6.8 | 1% / 48% | 60,060 | 219.9 | 177.4 – 287.5 | 6,620 Earth Rune, 1,324 Death Rune | 0.03 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Mystic Water Wand + Air Surge | 0.765 | 0.755 – 0.797 | 0.626 – 0.893 | 16.1 | 14% / 74% | 64,256 | 235.2 | 190.3 – 308.9 | 7,868 Air Rune, 2,623 Death Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Mystic Water Wand + Air Surge | 0.035 | 0.038 – 0.479 | 0.031 – 0.635 | 0.8 | 13% / 85% | 90,232 | 330.3 | 265.6 – 429.2 | 7,993 Air Rune, 2,664 Death Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Mystic Water Wand + Air Surge | 0.523 | 0.583 – 1.934 | 0.468 – 2.52 | 13.5 | 44% / 71% | 77,803 | 284.8 | 221.9 – 366.6 | 7,890 Air Rune, 2,630 Death Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Mystic Water Wand + Water Wave | 0.112 | 0.124 – 0.471 | 0.099 – 0.623 | 2.3 | 13% / 57% | 80,030 | 293 | 235.7 – 382.4 | 6,651 Water Rune, 1,330 Death Rune | 0.11 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Mystic Water Wand + Earth Wave | 0.416 | 0.432 – 0.48 | 0.358 – 0.85 | 8.8 | 17% / 71% | 94,196 | 344.8 | 278.4 – 450.6 | 6,607 Earth Rune, 1,321 Death Rune | 0.01 | Mausoleum |
| Phantasm Orb | 62 | Focused | Mystic Water Wand + Earth Wave | 0.194 | 0.2 – 0.223 | 0.167 – 0.38 | 4.1 | 8% / 55% | 78,044 | 285.7 | 230.1 – 373.7 | 6,639 Earth Rune, 1,328 Death Rune | 0.69 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Mystic Water Wand + Earth Wave | 0.168 | 0.174 – 0.193 | 0.145 – 0.315 | 3.5 | 7% / 84% | 110,866 | 405.8 | 326.8 – 529.8 | 6,643 Earth Rune, 1,328 Death Rune | 4.6 | Mausoleum |
| Sea Pegasus | 62 | Focused | Mystic Water Wand + Fire Wave | 0.345 | 0.34 – 0.36 | 0.282 – 0.402 | 7.4 | 8% / 55% | 72,333 | 264.8 | 213.7 – 346.2 | 6,616 Fire Rune, 1,323 Death Rune | 1.32 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Mystic Water Wand + Fire Wave | 0.872 | 0.855 – 0.905 | 0.711 – 1.01 | 10.2 | 23% / 78% | 84,447 | 309.1 | 249.7 – 404.6 | 6,597 Fire Rune, 1,320 Death Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Mystic Water Wand + Fire Wave | 1.063 | 1.049 – 1.11 | 0.873 – 1.242 | 20.1 | 23% / 76% | 114,525 | 419.2 | 339.1 – 549.6 | 6,530 Fire Rune, 1,306 Death Rune | 0.05 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Mystic Water Wand + Earth Wave | 0.199 | 0.206 – 0.228 | 0.171 – 0.393 | 4 | 8% / 55% | 81,506 | 298.4 | 240.3 – 390.2 | 6,640 Earth Rune, 1,328 Death Rune | 2.1 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Mystic Water Wand + Air Surge | 1.232 | 1.218 – 1.284 | 1.011 – 1.437 | 26.4 | 27% / 73% | 98,858 | 361.9 | 291.3 – 473.1 | 7,785 Air Rune, 2,595 Death Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Mystic Water Wand + Water Wave | 0.182 | 0.18 – 0.19 | 0.148 – 0.212 | 2.8 | 5% / 87% | 148,414 | 543.3 | 438.1 – 707.4 | 6,648 Water Rune, 1,330 Death Rune | 16.56 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Mystic Water Wand + Air Surge | 0.226 | 0.223 – 0.235 | 0.184 – 0.263 | 4.1 | 5% / 86% | 151,491 | 554.6 | 447.3 – 722.8 | 7,966 Air Rune, 2,655 Death Rune | 21.97 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.281 | 0 – 0.374 | — | 9% / 87% |  |  | 411.6 – 667.2 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Mystic Water Wand + Air Surge | 0.227 | 0.223 – 0.236 | 0.184 – 0.263 | 3.9 | 5% / 86% | 143,880 | 526.7 | 424.8 – 686.4 | 7,968 Air Rune, 2,656 Death Rune | 12.74 | Desert Plains |
| Young Black Dragon | 66 | Focused | Mystic Water Wand + Water Wave | 0.213 | 0.21 – 0.223 | 0.173 – 0.248 | 3.8 | 6% / 86% | 152,258 | 557.4 | 449.5 – 726.2 | 6,641 Water Rune, 1,328 Death Rune | 34.98 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Mystic Water Wand + Air Surge | 0.861 | 0.849 – 0.897 | 0.702 – 1.001 | 14 | 2% / 77% | 108,672 | 397.8 | 321.6 – 522 | 7,886 Air Rune, 2,629 Death Rune | 8.75 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Mystic Water Wand + Earth Wave | 0.298 | 0.294 – 0.311 | 0.242 – 0.347 | 4.8 | 7% / 6% | 77,738 | 284.6 | 229.6 – 372.3 | 6,634 Earth Rune, 1,327 Death Rune | 0.98 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Mystic Water Wand + Fire Wave | 0.858 | 0.844 – 0.894 | 0.7 – 0.995 | 12.8 | 19% / 77% | 133,825 | 489.9 | 395.9 – 642.3 | 6,580 Fire Rune, 1,316 Death Rune | 7.63 | Desert Plains |
| Sea Drake | 70 | Focused | Mystic Water Wand + Earth Wave | 0.574 | 0.563 – 0.597 | 0.467 – 0.665 | 6 | 13% / 75% | 121,285 | 444 | 358.3 – 580.7 | 6,626 Earth Rune, 1,325 Death Rune | 7.16 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.69 | 0 – 0.913 | — | 18% / 79% |  |  | 311.8 – 515.5 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Mystic Water Wand + Air Surge | 0.573 | 0.565 – 0.598 | 0.467 – 0.665 | 8.9 | 13% / 75% | 110,312 | 403.8 | 326.1 – 528 | 7,928 Air Rune, 2,642 Death Rune | 3.19 | Glowing Depths |
| Glowsquid | 72 | Focused | Mystic Water Wand + Earth Wave | 0.279 | 0.274 – 0.291 | 0.227 – 0.324 | 4.1 | 7% / 61% | 86,875 | 318 | 256.5 – 415.9 | 6,639 Earth Rune, 1,328 Death Rune | 1.86 | Glowing Depths |
| Glowing Eel | 73 | Focused | Mystic Water Wand + Air Surge | 0.536 | 0.527 – 0.558 | 0.436 – 0.622 | 7.4 | 12% / 77% | 122,300 | 447.7 | 361.4 – 585.4 | 7,940 Air Rune, 2,646 Death Rune | 5.8 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Mystic Water Wand + Earth Wave | 0.263 | 0.259 – 0.274 | 0.214 – 0.306 | 3.5 | 7% / 62% | 89,272 | 326.8 | 263.6 – 427.2 | 6,643 Earth Rune, 1,329 Death Rune | 2.52 | Glowing Depths |
| Sand Drake | 73 | Focused | Mystic Water Wand + Air Surge | 0.491 | 0.484 – 0.512 | 0.399 – 0.571 | 6.9 | 1% / 78% | 155,642 | 569.8 | 459.9 – 745 | 7,944 Air Rune, 2,648 Death Rune | 30.77 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Mystic Water Wand + Earth Wave | 0.245 | 0.24 – 0.254 | 0.199 – 0.284 | 2.5 | 6% / 63% | 92,367 | 338.1 | 272.6 – 441.8 | 6,650 Earth Rune, 1,330 Death Rune | 3.77 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.457 | 0 – 0.6 | — | 16% / 82% |  |  | 290.8 – 482.9 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Mystic Water Wand + Air Surge | 0.207 | 0.204 – 0.216 | 0.168 – 0.24 | 2.7 | 5% / 69% | 118,727 | 434.6 | 350.4 – 567.9 | 7,978 Air Rune, 2,659 Death Rune | 23.66 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Mystic Water Wand + Earth Wave | 0.138 | 0.135 – 0.143 | 0.112 – 0.16 | 0.5 | 4% / 72% | 107,315 | 392.9 | 316.6 – 513.2 | 6,664 Earth Rune, 1,333 Death Rune | 5.38 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Mystic Water Wand + Water Wave | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 1.2 | 4% / 88% | 179,755 | 658 | 530.4 – 855.9 | 6,658 Water Rune, 1,332 Death Rune | 52.73 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Mystic Water Wand + Fire Wave | 0.148 | 0.146 – 0.155 | 0.12 – 0.172 | 2.4 | 4% / 87% | 183,205 | 670.6 | 540.7 – 873 | 6,650 Fire Rune, 1,330 Death Rune | 35.86 | Windy Plains |
| Sand Sentinel | 77 | Focused | Mystic Water Wand + Air Surge | 0.114 | 0.118 – 0.131 | 0.099 – 0.206 | 1.6 | 4% / 7% | 134,020 | 490.6 | 395.1 – 640.7 | 7,987 Air Rune, 2,662 Death Rune | 41.72 | Sea of Sand |
| Wind Elemental | 78 | Focused | Mystic Water Wand + Fire Wave | 0.151 | 0.149 – 0.158 | 0.123 – 0.176 | 1.7 | 4% / 69% | 177,878 | 651.2 | 524.9 – 850.3 | 6,655 Fire Rune, 1,331 Death Rune | 85.47 | Windy Plains |
| Baby Wurm | 79 | Focused | Mystic Water Wand + Air Surge | 0 | 0 – 0.506 | 0 – 0.664 | — | 15% / 81% |  |  | 501.2 – 832.3 | 0 Air Rune, 0 Death Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Mystic Water Wand + Water Wave | 0.126 | 0.13 – 0.144 | 0.108 – 0.219 | 1.8 | 5% / 68% | 119,161 | 436.2 | 351.3 – 569.6 | 6,654 Water Rune, 1,331 Death Rune | 25.25 | Dreary Barrens |
| Nightwing | 79 | Focused | Mystic Water Wand + Air Surge | 0.056 | 0.062 – 0.255 | 0.05 – 0.337 | 0.8 | 9% / 87% | 161,365 | 590.7 | 475 – 768.1 | 7,993 Air Rune, 2,664 Death Rune | 43.24 | Dreary Barrens |
| Vampire | 79 | Focused | Mystic Water Wand + Air Surge | 0.81 | 0.798 – 0.844 | 0.661 – 0.94 | 11.8 | 19% / 79% | 129,264 | 473.2 | 382.4 – 620 | 7,903 Air Rune, 2,634 Death Rune | 19.15 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Mystic Water Wand + Earth Wave | 0.143 | 0.14 – 0.148 | 0.116 – 0.166 | 1.2 | 4% / 72% | 158,810 | 581.4 | 468.6 – 759.3 | 6,658 Earth Rune, 1,332 Death Rune | 69.95 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Mystic Water Wand + Water Wave | 0.115 | 0.112 – 0.119 | 0.093 – 0.133 | 1 | 4% / 88% | 191,815 | 702.2 | 566 – 913.2 | 6,660 Water Rune, 1,332 Death Rune | 96.39 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Mystic Water Wand + Air Surge | 0.363 | 0.357 – 0.378 | 0.295 – 0.421 | 3.1 | 8% / 89% | 203,340 | 744.4 | 600.3 – 960.6 | 7,975 Air Rune, 2,658 Death Rune | 77.38 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Mystic Water Wand + Air Surge | 0.024 | 0.026 – 0.25 | 0.021 – 0.329 | 0.3 | 9% / 87% | 202,621 | 741.7 | 596.3 – 964.2 | 7,997 Air Rune, 2,666 Death Rune | 62.47 | Dreary Barrens |
| Moongazer | 81 | Focused | Mystic Water Wand + Air Surge | 0.119 | 0.123 – 0.134 | 0.102 – 0.178 | 1 | 4% / 72% | 62,483 | 228.7 | 184.3 – 298.8 | 7,992 Air Rune, 2,664 Death Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Mystic Water Wand + Fire Wave | 0.123 | 0.12 – 0.127 | 0.1 – 0.143 | 1.3 | 4% / 89% | 234,962 | 860.1 | 693.3 – 1,112.4 | 6,658 Fire Rune, 1,332 Death Rune | 107.16 | Windy Plains |
| Elder Vampire | 82 | Focused | Mystic Water Wand + Air Surge | 0.737 | 0.722 – 0.764 | 0.6 – 0.854 | 7.9 | 18% / 8% | 199,171 | 729.1 | 588.6 – 953.2 | 7,936 Air Rune, 2,645 Death Rune | 88.76 | Dreary Barrens |
| Scar Golem | 82 | Focused | Mystic Water Wand + Air Surge | 0 | 0 – 0.533 | 0 – 0.701 | — | 14% / 82% |  |  | 425.1 – 705 | 0 Air Rune, 0 Death Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Mystic Water Wand + Air Surge | 0.302 | 0.296 – 0.313 | 0.245 – 0.351 | 2.8 | 8% / 82% | 180,304 | 660 | 532.2 – 861.6 | 7,977 Air Rune, 2,659 Death Rune | 94.28 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Mystic Water Wand + Air Surge | 0.021 | 0.024 – 0.623 | 0.019 – 0.785 | 0.1 | 22% / 83% | 186,408 | 682.4 | 548.7 – 890.7 | 7,999 Air Rune, 2,666 Death Rune | 83.65 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Mystic Water Wand + Air Surge | 0.09 | 0.091 – 0.099 | 0.078 – 0.118 | 0.4 | 3% / 77% | 181,951 | 666.1 | 536.7 – 870.1 | 7,997 Air Rune, 2,666 Death Rune | 104.03 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Mystic Water Wand + Air Surge | 0.139 | 0.143 – 0.158 | 0.12 – 0.243 | 1.9 | 5% / 69% | 151,696 | 555.3 | 447.2 – 725.2 | 7,985 Air Rune, 2,662 Death Rune | 72.95 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Mystic Water Wand + Fire Wave | 0.113 | 0.111 – 0.117 | 0.092 – 0.131 | 1 | 3% / 73% | 208,448 | 763.1 | 615 – 996.6 | 6,660 Fire Rune, 1,332 Death Rune | 127.96 | Windy Plains |
| Black Dragon | 85 | Focused | Mystic Water Wand + Water Wave | 0.092 | 0.09 – 0.095 | 0.074 – 0.106 | 0.8 | 3% / 9% | 222,643 | 815 | 656.9 – 1,054 | 6,661 Water Rune, 1,332 Death Rune | 151.44 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Mystic Water Wand + Fire Wave | 0.115 | 0.112 – 0.119 | 0.093 – 0.133 | 1 | 4% / 89% | 266,057 | 974 | 785 – 1,262.4 | 6,660 Fire Rune, 1,332 Death Rune | 164.7 | Windy Plains |
| Blood Imp | 86 | Focused | Mystic Water Wand + Fire Wave | 0.499 | 0.49 – 0.517 | 0.406 – 0.579 | 4.3 | 13% / 83% | 178,030 | 651.7 | 525.7 – 850.8 | 6,637 Fire Rune, 1,327 Death Rune | 48.42 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Mystic Water Wand + Water Wave | 0.134 | 0.131 – 0.139 | 0.109 – 0.155 | 1.1 | 4% / 73% | 175,532 | 642.6 | 517.9 – 839.2 | 6,659 Water Rune, 1,332 Death Rune | 111.87 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Mystic Water Wand + Water Wave | 0.262 | 0.257 – 0.272 | 0.213 – 0.304 | 2 | 7% / 83% | 190,082 | 695.8 | 561 – 908.5 | 6,653 Water Rune, 1,331 Death Rune | 109.57 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Mystic Water Wand + Air Surge | 0.454 | 0.445 – 0.47 | 0.368 – 0.526 | 3.4 | 13% / 82% | 201,880 | 739 | 596 – 964.8 | 7,972 Air Rune, 2,657 Death Rune | 105.21 | Bloodlands |
| Emerald Dragon | 88 | Focused | Mystic Water Wand + Water Wave | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 0.6 | 3% / 9% | 230,365 | 843.3 | 679.6 – 1,090.8 | 6,663 Water Rune, 1,332 Death Rune | 165.83 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Mystic Water Wand + Earth Wave | 0.439 | 0.43 – 0.455 | 0.357 – 0.509 | 2.9 | 13% / 83% | 207,099 | 758.1 | 611.3 – 989.7 | 6,647 Earth Rune, 1,329 Death Rune | 123.94 | Bloodlands |
| Drowned Crewman | 89 | Focused | Mystic Water Wand + Earth Wave | 0.551 | 0.54 – 0.571 | 0.448 – 0.639 | 4.5 | 15% / 81% | 214,220 | 784.2 | 632.6 – 1,025.9 | 6,636 Earth Rune, 1,327 Death Rune | 133.19 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Mystic Water Wand + Air Surge | 0.082 | 0.08 – 0.085 | 0.066 – 0.095 | 0.5 | 3% / 9% | 246,298 | 901.6 | 726.6 – 1,166.3 | 7,996 Air Rune, 2,665 Death Rune | 177.26 | Bloodlands |
| Blood Summoner | 90 | Focused | Mystic Water Wand + Earth Wave | 0.115 | 0.113 – 0.12 | 0.094 – 0.134 | 0.8 | 4% / 75% | 197,891 | 724.4 | 583.9 – 946.3 | 6,662 Earth Rune, 1,332 Death Rune | 133.03 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Mystic Water Wand + Earth Wave | 0.105 | 0.102 – 0.108 | 0.085 – 0.121 | 0.8 | 4% / 88% | 235,234 | 861.1 | 694 – 1,119.8 | 6,661 Earth Rune, 1,332 Death Rune | 181.17 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Mystic Water Wand + Water Wave | 0.063 | 0.061 – 0.065 | 0.051 – 0.072 | 0.1 | 2% / 91% | 225,664 | 826.1 | 665.7 – 1,065.2 | 6,666 Water Rune, 1,333 Death Rune | 162.98 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Mystic Water Wand + Earth Wave | 0.129 | 0.126 – 0.133 | 0.104 – 0.149 | 1 | 4% / 73% | 195,874 | 717 | 577.9 – 936.5 | 6,660 Earth Rune, 1,332 Death Rune | 143.26 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Mystic Water Wand + Earth Wave | 0.514 | 0.504 – 0.533 | 0.418 – 0.597 | 3.9 | 15% / 82% | 224,739 | 822.7 | 663.5 – 1,074.4 | 6,640 Earth Rune, 1,328 Death Rune | 152.24 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Mystic Water Wand + Earth Wave | 0.09 | 0.088 – 0.094 | 0.073 – 0.105 | 0.3 | 3% / 78% | 182,306 | 667.4 | 537.8 – 871.9 | 6,664 Earth Rune, 1,333 Death Rune | 99.99 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Mystic Water Wand + Earth Wave | 0.281 | 0.275 – 0.291 | 0.228 – 0.326 | 2.1 | 8% / 81% | 226,184 | 828 | 667.5 – 1,081.4 | 6,653 Earth Rune, 1,330 Death Rune | 156.03 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Mystic Water Wand + Air Surge | 0.092 | 0.09 – 0.096 | 0.075 – 0.107 | 0.8 | 3% / 9% | 320,817 | 1,174.4 | 946.5 – 1,518.8 | 7,994 Air Rune, 2,664 Death Rune | 284.15 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Mystic Water Wand + Air Surge | 0 | 0 – 0.309 | 0 – 0.406 | — | 11% / 86% |  |  | 513.2 – 852.7 | 0 Air Rune, 0 Death Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Mystic Water Wand + Air Surge | 0 | 0 – 0.189 | 0 – 0.248 | — | 7% / 84% |  |  | 554.5 – 921.5 | 0 Air Rune, 0 Death Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Mystic Water Wand + Fire Wave | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 0.2 | 3% / 9% | 216,688 | 793.2 | 639.2 – 1,026.4 | 6,665 Fire Rune, 1,333 Death Rune | 146.93 | Storm Valley |
| Storm Elemental | 92 | Focused | Mystic Water Wand + Fire Wave | 0.103 | 0.101 – 0.107 | 0.083 – 0.119 | 0.8 | 3% / 76% | 153,880 | 563.3 | 454 – 735.8 | 6,661 Fire Rune, 1,332 Death Rune | 56.76 | Storm Valley |
| Storm Fang | 92 | Focused | Mystic Water Wand + Fire Wave | 0.44 | 0.431 – 0.457 | 0.357 – 0.51 | 3.8 | 12% / 84% | 225,488 | 825.4 | 665.8 – 1,077.6 | 6,641 Fire Rune, 1,328 Death Rune | 121.64 | Storm Valley |
| Storm Lynx | 92 | Focused | Mystic Water Wand + Fire Wave | 0.079 | 0.077 – 0.082 | 0.064 – 0.091 | 0.7 | 3% / 9% | 244,833 | 896.2 | 722.3 – 1,159.2 | 6,662 Fire Rune, 1,332 Death Rune | 159.89 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Mystic Water Wand + Air Surge | 0.09 | 0.089 – 0.094 | 0.073 – 0.105 | 0.8 | 3% / 89% | 285,744 | 1,046 | 843 – 1,352.8 | 7,994 Air Rune, 2,665 Death Rune | 254.91 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Mystic Water Wand + Air Surge | 0.258 | 0.254 – 0.269 | 0.21 – 0.3 | 2.2 | 6% / 84% | 202,131 | 739.9 | 596.6 – 965.9 | 7,982 Air Rune, 2,661 Death Rune | 161.82 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Mystic Water Wand + Air Surge | 0.417 | 0.41 – 0.434 | 0.339 – 0.484 | 3.7 | 12% / 84% | 200,879 | 735.4 | 593.1 – 960 | 7,970 Air Rune, 2,657 Death Rune | 100.35 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.151 | 0 – 0.199 | — | 6% / 9% |  |  | 620 – 995.5 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.198 | 0 – 0.261 | — | 7% / 74% |  |  | 491.8 – 816.9 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Mystic Water Wand + Air Surge | 0.111 | 0.108 – 0.115 | 0.09 – 0.129 | 0.9 | 3% / 77% | 236,164 | 864.5 | 696.8 – 1,129.2 | 7,993 Air Rune, 2,664 Death Rune | 200.7 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Mystic Water Wand + Earth Wave | 0.214 | 0.209 – 0.222 | 0.174 – 0.248 | 1.1 | 6% / 84% | 183,737 | 672.6 | 542.1 – 878 | 6,659 Earth Rune, 1,332 Death Rune | 102.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.421 | 0 – 0.555 | — | 14% / 83% |  |  | 528.9 – 877.6 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.158 | 0 – 0.208 | — | 6% / 89% |  |  | 622.8 – 1,000.6 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Mystic Water Wand + Water Wave | 0 | 0 – 0.183 | 0 – 0.241 | — | 7% / 75% |  |  | 401.6 – 667.4 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Mystic Water Wand + Earth Wave | 0.39 | 0.382 – 0.404 | 0.317 – 0.453 | 2 | 12% / 84% | 234,682 | 859.1 | 692.6 – 1,121.7 | 6,653 Earth Rune, 1,331 Death Rune | 163.2 | Drowned Abyss |
| Drowned One | 95 | Focused | Mystic Water Wand + Earth Wave | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 0.6 | 3% / 76% | 223,800 | 819.3 | 660.3 – 1,070.2 | 6,662 Earth Rune, 1,332 Death Rune | 168.11 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Mystic Water Wand + Earth Wave | 0.074 | 0.072 – 0.076 | 0.06 – 0.086 | 0.4 | 3% / 9% | 218,841 | 801.1 | 645.6 – 1,036.4 | 6,664 Earth Rune, 1,333 Death Rune | 112.62 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Mystic Water Wand + Earth Wave | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 0.5 | 3% / 77% | 195,999 | 717.5 | 578.2 – 937.3 | 6,663 Earth Rune, 1,333 Death Rune | 148.55 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Mystic Water Wand + Earth Wave | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.1 | 3% / 81% | 124,439 | 455.5 | 367.1 – 595.2 | 6,666 Earth Rune, 1,333 Death Rune | 67.15 | Kraken's Domain (dungeon) |

### Mốc 60

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Skulls Staff + Air Vortex | 1.038 | 0.996 – 1.198 | 0.78 – 4.794 | 467 | 92% / 5% | 14 | 0 | 0 – 0.1 | 4,001 Air Rune, 572 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Skulls Staff + Air Vortex | 1.014 | 0.976 – 1.167 | 0.766 – 3.889 | 456.1 | 9% / 7% | 99 | 0.3 | 0.2 – 0.4 | 4,086 Air Rune, 584 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Skulls Staff + Air Vortex | 1.032 | 0.996 – 1.192 | 0.777 – 4.916 | 464.6 | 9% / 2% | 21 | 0.1 | 0.1 – 0.1 | 4,020 Air Rune, 574 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Skulls Staff + Air Vortex | 1.962 | 1.876 – 2.24 | 1.491 – 4.888 | 441.4 | 90% / 7% | 62 | 0.2 | 0.1 – 0.3 | 4,200 Air Rune, 600 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Skulls Staff + Air Vortex | 1.826 | 1.758 – 2.075 | 1.407 – 4.055 | 410.9 | 87% / 11% | 200 | 0.6 | 0.5 – 0.9 | 4,437 Air Rune, 634 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Skulls Staff + Air Vortex | 2.32 | 2.23 – 2.631 | 1.779 – 5.1 | 417.6 | 90% / 9% | 88 | 0.3 | 0.2 – 0.4 | 4,385 Air Rune, 626 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Skulls Staff + Fire Surge | 2.557 | 2.491 – 2.892 | 1.982 – 4.756 | 383.5 | 85% / 4% | 114 | 0.3 | 0.3 – 0.5 | 3,987 Fire Rune, 1,329 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Skulls Staff + Air Vortex | 2.327 | 2.237 – 2.646 | 1.783 – 5.618 | 418.8 | 87% / 13% | 285 | 0.9 | 0.7 – 1.2 | 4,376 Air Rune, 625 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Skulls Staff + Air Vortex | 3.016 | 2.925 – 3.407 | 2.34 – 5.198 | 387.8 | 88% / 13% | 186 | 0.6 | 0.4 – 0.8 | 4,618 Air Rune, 660 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Skulls Staff + Water Surge | 2.156 | 2.098 – 2.413 | 1.739 – 3.796 | 323.5 | 68% / 26% | 1,956 | 6.1 | 4.7 – 8.3 | 4,387 Water Rune, 1,462 Death Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Skulls Staff + Air Vortex | 4.341 | 4.257 – 4.7 | 3.553 – 5.815 | 244.2 | 85% / 19% | 685 | 2.1 | 1.6 – 2.8 | 5,735 Air Rune, 819 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Skulls Staff + Air Vortex | 3.194 | 3.103 – 3.612 | 2.519 – 5.221 | 359.3 | 83% / 15% | 500 | 1.6 | 1.2 – 2.1 | 4,839 Air Rune, 691 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Skulls Staff + Earth Surge | 2.57 | 2.494 – 2.877 | 2.069 – 4.459 | 330.4 | 73% / 8% | 520 | 1.6 | 1.2 – 2.2 | 4,341 Earth Rune, 1,447 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Skulls Staff + Water Surge | 3.392 | 3.335 – 3.676 | 2.791 – 4.588 | 234.9 | 65% / 1% | 1,382 | 4.3 | 3.4 – 5.6 | 4,978 Water Rune, 1,660 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Skulls Staff + Fire Surge | 2.247 | 2.219 – 2.442 | 1.864 – 3.202 | 202.2 | 49% / 52% | 14,776 | 45.8 | 36.2 – 59.9 | 5,196 Fire Rune, 1,732 Death Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Skulls Staff + Fire Surge | 1.645 | 1.642 – 1.764 | 1.365 – 2.2 | 105.8 | 3% / 46% | 22,520 | 69.8 | 55.1 – 90 | 5,840 Fire Rune, 1,946 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Skulls Staff + Air Vortex | 4.245 | 4.162 – 4.625 | 3.462 – 5.966 | 254.7 | 8% / 24% | 2,456 | 7.6 | 5.9 – 10 | 5,654 Air Rune, 808 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Skulls Staff + Earth Surge | 3.301 | 3.234 – 3.658 | 2.667 – 4.916 | 297.1 | 71% / 28% | 5,176 | 16 | 12.4 – 21.6 | 4,563 Earth Rune, 1,521 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Skulls Staff + Water Surge | 2.585 | 2.557 – 2.731 | 2.141 – 3.148 | 77.5 | 42% / 16% | 4,171 | 12.9 | 10.3 – 16.9 | 6,028 Water Rune, 2,009 Death Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Skulls Staff + Fire Surge | 1.335 | 1.326 – 1.42 | 1.114 – 1.68 | 63.3 | 22% / 59% | 36,010 | 111.6 | 89.8 – 144.8 | 6,123 Fire Rune, 2,041 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Skulls Staff + Fire Surge | 2.683 | 2.655 – 2.868 | 2.23 – 3.511 | 134.2 | 45% / 16% | 4,357 | 13.5 | 10.7 – 17.5 | 5,650 Fire Rune, 1,883 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Skulls Staff + Earth Surge | 2.46 | 2.434 – 2.659 | 2.056 – 3.424 | 158.1 | 45% / 16% | 5,234 | 16.2 | 12.7 – 21.1 | 5,490 Earth Rune, 1,830 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Skulls Staff + Air Vortex | 1.161 | 1.156 – 1.248 | 0.964 – 1.578 | 87.1 | 22% / 62% | 26,617 | 82.5 | 65.5 – 106.9 | 6,958 Air Rune, 994 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Skulls Staff + Fire Surge | 1.608 | 1.597 – 1.709 | 1.342 – 1.984 | 62.9 | 26% / 69% | 51,924 | 160.9 | 129.4 – 208.8 | 6,126 Fire Rune, 2,042 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Skulls Staff + Air Vortex | 1.33 | 1.323 – 1.414 | 1.113 – 1.63 | 49.9 | 21% / 67% | 36,294 | 112.5 | 90.4 – 146.8 | 7,248 Air Rune, 1,035 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Skulls Staff + Air Vortex | 2.281 | 2.26 – 2.467 | 1.9 – 3.186 | 146.7 | 37% / 19% | 7,444 | 23.1 | 18.2 – 29.9 | 6,495 Air Rune, 928 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Skulls Staff + Fire Surge | 3.861 | 3.811 – 4.115 | 3.208 – 4.88 | 139 | 57% / 4% | 12,277 | 38 | 30.1 – 49.3 | 5,618 Fire Rune, 1,873 Death Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Skulls Staff + Air Vortex | 1.385 | 1.559 – 2.755 | 1.247 – 3.641 | 49.9 | 48% / 7% | 21,736 | 67.4 | 51.4 – 86.5 | 7,248 Air Rune, 1,036 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Skulls Staff + Fire Surge | 3.307 | 3.277 – 3.494 | 2.748 – 4.045 | 110.2 | 45% / 46% | 28,526 | 88.4 | 69.8 – 114.1 | 5,810 Fire Rune, 1,937 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Skulls Staff + Fire Surge | 4.348 | 4.284 – 4.646 | 3.63 – 5.53 | 170.1 | 67% / 43% | 16,914 | 52.4 | 40.9 – 68.3 | 5,410 Fire Rune, 1,803 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Skulls Staff + Air Vortex | 4.128 | 4.084 – 4.381 | 3.443 – 5.049 | 123.8 | 59% / 41% | 19,469 | 60.3 | 47.7 – 78 | 6,672 Air Rune, 953 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Skulls Staff + Water Surge | 0.716 | 0.758 – 0.85 | 0.621 – 2.319 | 21.5 | 3% / 23% | 11,882 | 36.8 | 29.1 – 48 | 6,402 Water Rune, 2,134 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Skulls Staff + Air Vortex | 1.297 | 1.292 – 1.373 | 1.074 – 1.552 | 36.5 | 2% / 72% | 60,058 | 186.1 | 149.4 – 244.2 | 7,352 Air Rune, 1,050 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Skulls Staff + Earth Surge | 2.986 | 2.948 – 3.161 | 2.466 – 3.625 | 89.6 | 4% / 51% | 30,765 | 95.3 | 75.6 – 123.4 | 5,948 Earth Rune, 1,983 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Skulls Staff + Earth Surge | 1.968 | 1.951 – 2.089 | 1.64 – 2.417 | 65.6 | 29% / 24% | 11,238 | 34.8 | 28 – 45.2 | 6,108 Earth Rune, 2,036 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Skulls Staff + Air Vortex | 1.215 | 1.211 – 1.291 | 1.014 – 1.475 | 42.1 | 19% / 72% | 41,547 | 128.8 | 103.4 – 168.5 | 7,309 Air Rune, 1,044 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Skulls Staff + Fire Surge | 3.469 | 3.427 – 3.658 | 2.872 – 4.218 | 97.6 | 47% / 49% | 19,641 | 60.9 | 48.3 – 78.4 | 5,894 Fire Rune, 1,965 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Skulls Staff + Air Vortex | 1.158 | 1.155 – 1.227 | 0.959 – 1.392 | 34.8 | 18% / 73% | 46,702 | 144.7 | 116.3 – 190 | 7,366 Air Rune, 1,052 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Skulls Staff + Fire Surge | 1.45 | 1.444 – 1.539 | 1.209 – 1.753 | 39.5 | 2% / 3% | 27,974 | 86.7 | 69.6 – 113.6 | 6,282 Fire Rune, 2,094 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Skulls Staff + Air Vortex | 0.725 | 0.715 – 0.756 | 0.59 – 0.841 | 8 | 13% / 79% | 61,980 | 192.1 | 155.1 – 251.1 | 7,574 Air Rune, 1,082 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Skulls Staff + Water Surge | 1.065 | 1.056 – 1.117 | 0.876 – 1.248 | 18.1 | 15% / 78% | 68,373 | 211.9 | 171.4 – 278 | 6,425 Water Rune, 2,142 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Skulls Staff + Air Vortex | 3.481 | 3.447 – 3.685 | 2.893 – 4.276 | 111.9 | 44% / 52% | 29,622 | 91.8 | 72.5 – 118.5 | 6,766 Air Rune, 966 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Skulls Staff + Fire Surge | 1.295 | 1.291 – 1.37 | 1.072 – 1.554 | 32.4 | 19% / 76% | 71,434 | 221.4 | 177.9 – 290.4 | 6,329 Fire Rune, 2,110 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Skulls Staff + Earth Surge | 0.456 | 0.485 – 0.549 | 0.396 – 1.267 | 16.4 | 18% / 74% | 75,185 | 233 | 186.7 – 303.9 | 6,436 Earth Rune, 2,145 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Skulls Staff + Fire Surge | 1.616 | 1.608 – 1.709 | 1.338 – 1.929 | 41.5 | 22% / 29% | 15,805 | 49 | 39.3 – 64.1 | 6,268 Fire Rune, 2,089 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Skulls Staff + Air Vortex | 2.559 | 2.868 – 4.845 | 2.308 – 6.431 | 64 | 72% / 5% | 18,997 | 58.9 | 44.1 – 75.2 | 7,138 Air Rune, 1,020 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Skulls Staff + Fire Surge | 1.107 | 1.101 – 1.166 | 0.916 – 1.313 | 26.2 | 16% / 74% | 45,223 | 140.1 | 112.8 – 183.2 | 6,370 Fire Rune, 2,124 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Skulls Staff + Air Vortex | 4.344 | 4.278 – 4.583 | 3.602 – 5.21 | 102.9 | 6% / 51% | 30,666 | 95 | 75.2 – 122.5 | 6,835 Air Rune, 976 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Skulls Staff + Earth Surge | 1.028 | 1.087 – 1.224 | 0.893 – 3.158 | 33 | 38% / 55% | 46,379 | 143.7 | 111.1 – 187.3 | 6,325 Earth Rune, 2,108 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Skulls Staff + Air Vortex | 0.799 | 0.793 – 0.841 | 0.661 – 0.946 | 17.1 | 12% / 79% | 77,464 | 240.1 | 194.2 – 315.1 | 7,503 Air Rune, 1,072 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Skulls Staff + Air Vortex | 1.029 | 1.089 – 1.218 | 0.89 – 3.018 | 25 | 37% / 58% | 35,552 | 110.2 | 87.1 – 143.7 | 7,442 Air Rune, 1,063 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Skulls Staff + Air Vortex | 2.735 | 2.707 – 2.894 | 2.272 – 3.293 | 68.4 | 37% / 57% | 34,530 | 107 | 85.9 – 139.2 | 7,104 Air Rune, 1,015 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Skulls Staff + Earth Surge | 0.972 | 1.022 – 1.141 | 0.842 – 2.906 | 26.5 | 35% / 59% | 58,772 | 182.1 | 143.4 – 237.7 | 6,369 Earth Rune, 2,123 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Skulls Staff + Air Vortex | 3.738 | 3.693 – 3.901 | 3.088 – 4.347 | 51.8 | 48% / 64% | 43,789 | 135.7 | 109 – 176.9 | 7,234 Air Rune, 1,033 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Skulls Staff + Air Vortex | 0.946 | 0.939 – 0.993 | 0.782 – 1.108 | 18.9 | 14% / 77% | 80,528 | 249.5 | 202 – 327.3 | 7,489 Air Rune, 1,070 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Skulls Staff + Air Vortex | 0.477 | 0.476 – 0.509 | 0.396 – 0.575 | 15.3 | 7% / 78% | 106,902 | 331.3 | 267.9 – 435.1 | 7,517 Air Rune, 1,074 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Skulls Staff + Fire Surge | 2.605 | 2.588 – 2.762 | 2.162 – 3.105 | 51 | 33% / 62% | 43,514 | 134.8 | 108.3 – 175.9 | 6,205 Fire Rune, 2,068 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Skulls Staff + Air Vortex | 1.17 | 1.166 – 1.239 | 0.971 – 1.405 | 26.3 | 15% / 58% | 54,476 | 168.8 | 135.9 – 220.7 | 7,431 Air Rune, 1,062 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Skulls Staff + Earth Surge | 0.52 | 0.546 – 0.607 | 0.448 – 1.551 | 13.4 | 19% / 34% | 36,568 | 113.3 | 90.8 – 147.9 | 6,456 Earth Rune, 2,152 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Skulls Staff + Water Surge | 0.938 | 0.935 – 1.003 | 0.784 – 1.171 | 42.2 | 14% / 41% | 49,449 | 153.2 | 123 – 200.5 | 6,264 Water Rune, 2,088 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Skulls Staff + Air Vortex | 0.717 | 0.798 – 2.219 | 0.641 – 2.904 | 13.4 | 32% / 34% | 22,675 | 70.3 | 55.2 – 90.7 | 7,532 Air Rune, 1,076 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Skulls Staff + Air Vortex | 2.413 | 2.399 – 2.55 | 1.998 – 2.867 | 46.2 | 31% / 61% | 56,790 | 176 | 141.3 – 230.2 | 7,277 Air Rune, 1,040 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Skulls Staff + Water Surge | 0.743 | 0.732 – 0.775 | 0.607 – 0.866 | 9 | 11% / 83% | 106,831 | 331.1 | 267.3 – 432.7 | 6,485 Water Rune, 2,162 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Skulls Staff + Fire Surge | 1.213 | 1.203 – 1.273 | 1.003 – 1.419 | 21.4 | 16% / 39% | 28,358 | 87.9 | 71 – 115.1 | 6,403 Fire Rune, 2,134 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Skulls Staff + Air Vortex | 0.551 | 0.548 – 0.578 | 0.455 – 0.648 | 10.3 | 8% / 79% | 107,842 | 334.2 | 270 – 437.4 | 7,556 Air Rune, 1,079 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Skulls Staff + Earth Surge | 1.276 | 1.343 – 1.494 | 1.107 – 4.02 | 29.4 | 5% / 62% | 58,099 | 180 | 139.4 – 235.1 | 6,349 Earth Rune, 2,116 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Skulls Staff + Water Surge | 0.786 | 0.78 – 0.825 | 0.647 – 0.925 | 12.4 | 12% / 82% | 101,535 | 314.6 | 254.3 – 410.9 | 6,463 Water Rune, 2,154 Death Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Skulls Staff + Air Vortex | 0.986 | 1.087 – 3.803 | 0.883 – 4.916 | 17.1 | 59% / 66% | 76,155 | 236 | 181.8 – 304.1 | 7,504 Air Rune, 1,072 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Skulls Staff + Earth Surge | 1.254 | 1.238 – 1.313 | 1.029 – 1.47 | 14.1 | 17% / 38% | 44,237 | 137.1 | 110.8 – 179.9 | 6,451 Earth Rune, 2,150 Death Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Skulls Staff + Air Vortex | 3.301 | 3.274 – 3.475 | 2.737 – 3.902 | 48.7 | 38% / 7% | 54,770 | 169.7 | 136.3 – 221.7 | 7,257 Air Rune, 1,037 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Skulls Staff + Air Vortex | 0.394 | 0.437 – 1.336 | 0.351 – 1.753 | 6.5 | 22% / 83% | 83,654 | 259.2 | 209 – 337.1 | 7,586 Air Rune, 1,084 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Skulls Staff + Air Vortex | 1.621 | 1.806 – 3.161 | 1.454 – 4.117 | 29.2 | 44% / 66% | 65,937 | 204.3 | 160.2 – 264.2 | 7,409 Air Rune, 1,058 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Skulls Staff + Water Surge | 0.635 | 0.706 – 1.352 | 0.568 – 1.786 | 9.1 | 22% / 47% | 61,924 | 191.9 | 154.9 – 250.6 | 6,485 Water Rune, 2,162 Death Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Skulls Staff + Earth Surge | 1.506 | 1.571 – 1.748 | 1.302 – 3.639 | 22.2 | 44% / 66% | 80,137 | 248.3 | 198.5 – 324.4 | 6,397 Earth Rune, 2,132 Death Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Skulls Staff + Earth Surge | 0.465 | 0.485 – 0.537 | 0.401 – 1.096 | 6.8 | 14% / 44% | 59,304 | 183.8 | 148.2 – 240.1 | 6,500 Earth Rune, 2,167 Death Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Skulls Staff + Earth Surge | 0.337 | 0.349 – 0.389 | 0.291 – 0.762 | 5 | 1% / 82% | 103,210 | 319.8 | 257.7 – 417.6 | 6,512 Earth Rune, 2,171 Death Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Skulls Staff + Fire Surge | 1.009 | 0.996 – 1.056 | 0.829 – 1.182 | 15.1 | 14% / 45% | 54,949 | 170.3 | 137.7 – 223.6 | 6,444 Fire Rune, 2,148 Death Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Skulls Staff + Fire Surge | 1.355 | 1.334 – 1.412 | 1.104 – 1.575 | 11.1 | 2% / 75% | 74,948 | 232.2 | 187.7 – 304.1 | 6,472 Fire Rune, 2,157 Death Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Skulls Staff + Fire Surge | 1.604 | 1.588 – 1.679 | 1.323 – 1.875 | 21.2 | 2% / 72% | 100,829 | 312.4 | 252.5 – 409.4 | 6,404 Fire Rune, 2,135 Death Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Skulls Staff + Earth Surge | 0.483 | 0.501 – 0.557 | 0.416 – 1.166 | 6.8 | 15% / 45% | 62,322 | 193.1 | 155.8 – 252.3 | 6,500 Earth Rune, 2,167 Death Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Skulls Staff + Air Vortex | 1.868 | 1.852 – 1.963 | 1.546 – 2.185 | 28 | 24% / 68% | 85,937 | 266.3 | 214.3 – 348.3 | 7,418 Air Rune, 1,060 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Skulls Staff + Water Surge | 0.538 | 0.53 – 0.562 | 0.438 – 0.626 | 5.7 | 8% / 85% | 138,995 | 430.7 | 347.6 – 561.6 | 6,507 Water Rune, 2,169 Death Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Skulls Staff + Air Vortex | 0.543 | 0.536 – 0.568 | 0.444 – 0.638 | 7 | 7% / 84% | 141,685 | 439.1 | 354.4 – 573.3 | 7,582 Air Rune, 1,083 Decay Rune | 0.07 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Skulls Staff + Water Surge | 0.05 | 0.055 – 0.814 | 0.044 – 1.078 | 0.7 | 15% / 86% | 137,201 | 425.2 | 341.9 – 552.5 | 6,541 Water Rune, 2,180 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Skulls Staff + Air Vortex | 0.545 | 0.538 – 0.57 | 0.447 – 0.639 | 6.6 | 7% / 85% | 134,758 | 417.6 | 337 – 545.2 | 7,585 Air Rune, 1,084 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Skulls Staff + Water Surge | 0.617 | 0.609 – 0.645 | 0.505 – 0.723 | 7.6 | 9% / 84% | 142,165 | 440.6 | 355.6 – 575.2 | 6,495 Water Rune, 2,165 Death Rune | 3.03 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Skulls Staff + Air Vortex | 1.291 | 1.275 – 1.351 | 1.06 – 1.51 | 14.7 | 17% / 73% | 96,362 | 298.6 | 241.4 – 392 | 7,522 Air Rune, 1,075 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Skulls Staff + Earth Surge | 0.892 | 0.88 – 0.933 | 0.73 – 1.043 | 10 | 13% / 51% | 61,890 | 191.8 | 154.9 – 251 | 6,478 Earth Rune, 2,160 Death Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Skulls Staff + Fire Surge | 1.288 | 1.272 – 1.347 | 1.056 – 1.507 | 13.5 | 17% / 74% | 119,203 | 369.4 | 298.6 – 484.5 | 6,456 Fire Rune, 2,152 Death Rune | 0 | Desert Plains |
| Sea Drake | 70 | Empowered | Skulls Staff + Earth Surge | 0.849 | 0.837 – 0.886 | 0.691 – 0.985 | 6.3 | 11% / 71% | 107,291 | 332.5 | 268.3 – 434.8 | 6,504 Earth Rune, 2,168 Death Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Skulls Staff + Water Surge | 0.281 | 0.311 – 2.995 | 0.25 – 3.897 | 3.2 | 47% / 76% | 100,180 | 310.4 | 243.8 – 400.6 | 6,524 Water Rune, 2,175 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Skulls Staff + Air Vortex | 2.598 | 2.572 – 2.722 | 2.143 – 3.03 | 28.2 | 35% / 7% | 95,379 | 295.6 | 237.8 – 386.6 | 7,417 Air Rune, 1,060 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Skulls Staff + Earth Surge | 0.838 | 0.826 – 0.874 | 0.685 – 0.977 | 8.6 | 12% / 52% | 70,111 | 217.3 | 175.4 – 284 | 6,488 Earth Rune, 2,163 Death Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Skulls Staff + Air Vortex | 2.462 | 2.432 – 2.566 | 2.018 – 2.87 | 23.8 | 33% / 74% | 108,295 | 335.6 | 270.5 – 439.2 | 7,451 Air Rune, 1,064 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Skulls Staff + Earth Surge | 0.806 | 0.796 – 0.842 | 0.656 – 0.938 | 7.4 | 12% / 54% | 72,672 | 225.2 | 181.8 – 294.4 | 6,496 Earth Rune, 2,165 Death Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Skulls Staff + Air Vortex | 2.306 | 2.286 – 2.416 | 1.903 – 2.695 | 22.8 | 27% / 74% | 136,867 | 424.1 | 342.2 – 555.3 | 7,459 Air Rune, 1,066 Decay Rune | 0.6 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Skulls Staff + Earth Surge | 0.756 | 0.744 – 0.788 | 0.614 – 0.877 | 5.4 | 11% / 55% | 75,757 | 234.8 | 189.4 – 307.1 | 6,509 Earth Rune, 2,170 Death Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Skulls Staff + Water Surge | 0 | 0 – 2.205 | 0 – 2.88 | — | 41% / 8% |  |  | 223.3 – 369.4 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Skulls Staff + Air Vortex | 0.616 | 0.608 – 0.643 | 0.503 – 0.718 | 5.6 | 8% / 62% | 101,037 | 313.1 | 252.6 – 409.6 | 7,593 Air Rune, 1,085 Decay Rune | 0.82 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Skulls Staff + Earth Surge | 0.451 | 0.441 – 0.467 | 0.366 – 0.523 | 1.1 | 8% / 66% | 93,440 | 289.6 | 233.4 – 378.2 | 6,538 Earth Rune, 2,179 Death Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Skulls Staff + Water Surge | 0.378 | 0.372 – 0.394 | 0.307 – 0.439 | 2.6 | 6% / 87% | 170,006 | 526.8 | 424.8 – 685.9 | 6,528 Water Rune, 2,176 Death Rune | 9.84 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Skulls Staff + Fire Surge | 0.359 | 0.355 – 0.376 | 0.294 – 0.422 | 4 | 6% / 86% | 173,049 | 536.2 | 432.5 – 698.9 | 6,518 Fire Rune, 2,173 Death Rune | 1.61 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Skulls Staff + Air Vortex | 0.284 | 0.294 – 0.327 | 0.246 – 0.623 | 2.8 | 7% / 63% | 115,235 | 357.1 | 287.4 – 466.6 | 7,615 Air Rune, 1,088 Decay Rune | 7.22 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Skulls Staff + Fire Surge | 0.467 | 0.461 – 0.488 | 0.38 – 0.544 | 3.7 | 7% / 62% | 152,179 | 471.6 | 380.3 – 616.6 | 6,521 Fire Rune, 2,174 Death Rune | 27.75 | Windy Plains |
| Baby Wurm | 79 | Empowered | Skulls Staff + Air Vortex | 0 | 0 – 2.381 | 0 – 3.136 | — | 39% / 79% |  |  | 385.6 – 638 | 0 Air Rune, 0 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Skulls Staff + Water Surge | 0.317 | 0.328 – 0.364 | 0.274 – 0.663 | 3.2 | 9% / 61% | 101,438 | 314.3 | 253.1 – 410.9 | 6,524 Water Rune, 2,175 Death Rune | 1.1 | Dreary Barrens |
| Nightwing | 79 | Empowered | Skulls Staff + Air Vortex | 0.294 | 0.326 – 0.632 | 0.261 – 0.839 | 3 | 12% / 86% | 152,469 | 472.5 | 380.3 – 615.3 | 7,613 Air Rune, 1,088 Decay Rune | 6.55 | Dreary Barrens |
| Vampire | 79 | Empowered | Skulls Staff + Air Vortex | 1.244 | 1.228 – 1.298 | 1.017 – 1.452 | 12.7 | 17% / 76% | 116,619 | 361.4 | 292.1 – 473.8 | 7,537 Air Rune, 1,077 Decay Rune | 0.03 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Skulls Staff + Earth Surge | 0.443 | 0.436 – 0.461 | 0.359 – 0.514 | 2.7 | 7% / 65% | 138,002 | 427.6 | 344.8 – 558.8 | 6,528 Earth Rune, 2,176 Death Rune | 21.37 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Skulls Staff + Water Surge | 0.293 | 0.288 – 0.305 | 0.238 – 0.34 | 1.8 | 5% / 87% | 181,942 | 563.8 | 454.5 – 733.6 | 6,534 Water Rune, 2,178 Death Rune | 37.64 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Skulls Staff + Air Vortex | 1.816 | 1.788 – 1.893 | 1.48 – 2.109 | 10.9 | 23% / 88% | 187,753 | 581.8 | 470.1 – 757.3 | 7,552 Air Rune, 1,079 Decay Rune | 19.5 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Skulls Staff + Air Vortex | 0.203 | 0.224 – 0.614 | 0.18 – 0.815 | 2 | 12% / 86% | 191,535 | 593.5 | 477.5 – 772.4 | 7,621 Air Rune, 1,089 Decay Rune | 13.13 | Dreary Barrens |
| Moongazer | 81 | Empowered | Skulls Staff + Air Vortex | 0.314 | 0.326 – 0.36 | 0.271 – 0.543 | 1.9 | 7% / 66% | 57,203 | 177.3 | 142.8 – 231.5 | 7,622 Air Rune, 1,089 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Skulls Staff + Fire Surge | 0.368 | 0.362 – 0.384 | 0.299 – 0.428 | 2.6 | 6% / 88% | 223,042 | 691.2 | 557.3 – 899.9 | 6,528 Fire Rune, 2,176 Death Rune | 38.98 | Windy Plains |
| Elder Vampire | 82 | Empowered | Skulls Staff + Air Vortex | 1.146 | 1.13 – 1.195 | 0.933 – 1.33 | 8.6 | 16% / 77% | 180,366 | 558.9 | 451.3 – 730.7 | 7,570 Air Rune, 1,081 Decay Rune | 27.29 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Skulls Staff + Air Vortex | 0.119 | 0.132 – 2.421 | 0.106 – 3.193 | 0.9 | 37% / 8% | 138,267 | 428.5 | 344.5 – 557.1 | 7,630 Air Rune, 1,090 Decay Rune | 18.42 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Skulls Staff + Air Vortex | 1.513 | 1.488 – 1.572 | 1.233 – 1.753 | 9.7 | 22% / 8% | 164,375 | 509.4 | 411.4 – 666.4 | 7,561 Air Rune, 1,080 Decay Rune | 33.55 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Skulls Staff + Air Vortex | 0.294 | 0.326 – 0.975 | 0.264 – 1.273 | 0.7 | 19% / 81% | 170,817 | 529.3 | 425.8 – 691.5 | 7,631 Air Rune, 1,090 Decay Rune | 26.33 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Skulls Staff + Air Vortex | 0.258 | 0.265 – 0.288 | 0.223 – 0.375 | 0.8 | 6% / 72% | 162,616 | 503.9 | 406.1 – 658.2 | 7,630 Air Rune, 1,090 Decay Rune | 40.51 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Skulls Staff + Air Vortex | 0.353 | 0.365 – 0.405 | 0.304 – 0.744 | 3.3 | 9% / 62% | 129,876 | 402.5 | 324 – 526.1 | 7,611 Air Rune, 1,087 Decay Rune | 23.97 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Skulls Staff + Fire Surge | 0.353 | 0.348 – 0.368 | 0.287 – 0.41 | 2.3 | 5% / 67% | 182,800 | 566.5 | 456.7 – 740 | 6,530 Fire Rune, 2,177 Death Rune | 51.44 | Windy Plains |
| Black Dragon | 85 | Empowered | Skulls Staff + Water Surge | 0.281 | 0.276 – 0.292 | 0.228 – 0.326 | 1.7 | 5% / 89% | 211,913 | 656.7 | 529.4 – 853.4 | 6,534 Water Rune, 2,178 Death Rune | 72.35 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Skulls Staff + Fire Surge | 0.292 | 0.288 – 0.305 | 0.237 – 0.34 | 1.7 | 5% / 88% | 253,059 | 784.2 | 632.2 – 1,020.4 | 6,534 Fire Rune, 2,178 Death Rune | 74.52 | Windy Plains |
| Blood Imp | 86 | Empowered | Skulls Staff + Fire Surge | 0.779 | 0.764 – 0.808 | 0.633 – 0.904 | 4.7 | 11% / 8% | 162,987 | 505.1 | 407.4 – 660.8 | 6,514 Fire Rune, 2,171 Death Rune | 5.83 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Skulls Staff + Water Surge | 0.425 | 0.418 – 0.442 | 0.345 – 0.493 | 2.5 | 7% / 67% | 154,153 | 477.7 | 385.2 – 624.1 | 6,529 Water Rune, 2,176 Death Rune | 46.21 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Skulls Staff + Water Surge | 1.353 | 1.327 – 1.405 | 1.101 – 1.568 | 7.4 | 2% / 81% | 174,313 | 540.2 | 436 – 706.3 | 6,496 Water Rune, 2,165 Death Rune | 42.63 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Skulls Staff + Air Vortex | 0.712 | 0.698 – 0.74 | 0.578 – 0.826 | 3.8 | 11% / 8% | 184,936 | 573.1 | 462.2 – 749.4 | 7,607 Air Rune, 1,087 Decay Rune | 38.02 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Skulls Staff + Water Surge | 0.251 | 0.246 – 0.26 | 0.204 – 0.291 | 1.3 | 5% / 89% | 219,658 | 680.7 | 548.7 – 882.4 | 6,537 Water Rune, 2,179 Death Rune | 82.26 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Skulls Staff + Earth Surge | 0.688 | 0.675 – 0.716 | 0.559 – 0.799 | 3.2 | 11% / 8% | 190,059 | 589 | 474.9 – 769.8 | 6,524 Earth Rune, 2,175 Death Rune | 49.95 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Skulls Staff + Earth Surge | 0.877 | 0.859 – 0.909 | 0.713 – 1.017 | 5 | 13% / 78% | 195,481 | 605.8 | 488.7 – 792.5 | 6,512 Earth Rune, 2,171 Death Rune | 54.83 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Skulls Staff + Air Vortex | 0.213 | 0.209 – 0.221 | 0.173 – 0.248 | 1 | 4% / 89% | 234,933 | 728 | 586.8 – 946.4 | 7,629 Air Rune, 1,090 Decay Rune | 87.94 | Bloodlands |
| Blood Summoner | 90 | Empowered | Skulls Staff + Earth Surge | 0.374 | 0.367 – 0.389 | 0.303 – 0.433 | 1.7 | 6% / 69% | 175,432 | 543.6 | 438.2 – 709.9 | 6,534 Earth Rune, 2,178 Death Rune | 57.54 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Skulls Staff + Earth Surge | 0.271 | 0.266 – 0.282 | 0.22 – 0.315 | 1.5 | 5% / 87% | 223,783 | 693.5 | 559 – 902.2 | 6,535 Earth Rune, 2,178 Death Rune | 93.68 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Skulls Staff + Water Surge | 0.2 | 0.196 – 0.207 | 0.162 – 0.232 | 0.3 | 4% / 9% | 215,878 | 669 | 539.1 – 865.6 | 6,544 Water Rune, 2,181 Death Rune | 81.34 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Skulls Staff + Earth Surge | 0.405 | 0.399 – 0.422 | 0.329 – 0.47 | 2.2 | 7% / 67% | 172,425 | 534.3 | 430.8 – 697.9 | 6,531 Earth Rune, 2,177 Death Rune | 64.73 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Skulls Staff + Earth Surge | 0.818 | 0.804 – 0.852 | 0.665 – 0.949 | 4.4 | 13% / 79% | 205,579 | 637.1 | 513.9 – 833.4 | 6,516 Earth Rune, 2,172 Death Rune | 66.39 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Skulls Staff + Earth Surge | 0.3 | 0.293 – 0.31 | 0.243 – 0.348 | 0.7 | 6% / 74% | 164,570 | 510 | 411 – 666.2 | 6,541 Earth Rune, 2,180 Death Rune | 38.71 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Skulls Staff + Earth Surge | 1.433 | 1.406 – 1.489 | 1.167 – 1.662 | 7.4 | 22% / 78% | 205,657 | 637.3 | 514.4 – 833.3 | 6,496 Earth Rune, 2,165 Death Rune | 68.39 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Skulls Staff + Air Vortex | 0.238 | 0.234 – 0.248 | 0.193 – 0.277 | 1.4 | 4% / 89% | 306,393 | 949.5 | 765.4 – 1,232.2 | 7,625 Air Rune, 1,089 Decay Rune | 163.64 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Skulls Staff + Air Vortex | 0 | 0 – 1.565 | 0 – 2.053 | — | 28% / 84% |  |  | 403.9 – 671.3 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Skulls Staff + Air Vortex | 0.032 | 0.035 – 0.978 | 0.028 – 1.287 | 0.2 | 19% / 82% | 181,672 | 563 | 452.6 – 734.8 | 7,635 Air Rune, 1,091 Decay Rune | 41.65 | Storm Valley |
| Storm Dragon | 92 | Empowered | Skulls Staff + Fire Surge | 0.222 | 0.217 – 0.229 | 0.18 – 0.257 | 0.5 | 4% / 89% | 207,173 | 642 | 517.4 – 830.5 | 6,542 Fire Rune, 2,181 Death Rune | 70.9 | Storm Valley |
| Storm Elemental | 92 | Empowered | Skulls Staff + Fire Surge | 0.328 | 0.322 – 0.34 | 0.266 – 0.381 | 1.9 | 5% / 71% | 137,625 | 426.5 | 343.8 – 557 | 6,533 Fire Rune, 2,178 Death Rune | 14.82 | Storm Valley |
| Storm Fang | 92 | Empowered | Skulls Staff + Fire Surge | 0.68 | 0.668 – 0.708 | 0.552 – 0.789 | 4.1 | 1% / 82% | 207,826 | 644 | 519.5 – 841.2 | 6,518 Fire Rune, 2,173 Death Rune | 45.78 | Storm Valley |
| Storm Lynx | 92 | Empowered | Skulls Staff + Fire Surge | 0.242 | 0.238 – 0.252 | 0.196 – 0.281 | 1.6 | 4% / 89% | 233,859 | 724.7 | 584.2 – 936.5 | 6,535 Fire Rune, 2,178 Death Rune | 75.25 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Skulls Staff + Air Vortex | 0.234 | 0.23 – 0.243 | 0.19 – 0.271 | 1.4 | 4% / 88% | 272,810 | 845.4 | 681.5 – 1,099.7 | 7,626 Air Rune, 1,089 Decay Rune | 147.55 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Skulls Staff + Air Vortex | 1.328 | 1.31 – 1.385 | 1.081 – 1.541 | 7.9 | 18% / 82% | 186,510 | 578 | 466.6 – 755.2 | 7,575 Air Rune, 1,082 Decay Rune | 79.81 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Skulls Staff + Air Vortex | 0.652 | 0.641 – 0.679 | 0.53 – 0.756 | 4 | 1% / 81% | 185,008 | 573.3 | 462.4 – 749.8 | 7,605 Air Rune, 1,086 Decay Rune | 35.65 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Skulls Staff + Water Surge | 0.027 | 0.029 – 0.461 | 0.024 – 0.611 | 0.2 | 1% / 89% | 209,337 | 648.7 | 521.5 – 842.5 | 6,544 Water Rune, 2,181 Death Rune | 90.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Skulls Staff + Water Surge | 0.032 | 0.035 – 0.614 | 0.028 – 0.811 | 0.2 | 12% / 69% | 154,215 | 477.9 | 384.2 – 624.4 | 6,544 Water Rune, 2,181 Death Rune | 57.95 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Skulls Staff + Air Vortex | 0.349 | 0.342 – 0.362 | 0.283 – 0.405 | 2 | 5% / 72% | 211,988 | 656.9 | 529.6 – 857.9 | 7,621 Air Rune, 1,089 Decay Rune | 103.2 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Skulls Staff + Earth Surge | 1.124 | 1.102 – 1.163 | 0.913 – 1.304 | 4 | 18% / 82% | 170,031 | 526.9 | 425 – 687.9 | 6,519 Earth Rune, 2,173 Death Rune | 39.74 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Skulls Staff + Water Surge | 0.04 | 0.044 – 1.964 | 0.036 – 2.584 | 0.3 | 35% / 81% | 173,482 | 537.6 | 432.2 – 700.5 | 6,544 Water Rune, 2,181 Death Rune | 56.84 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Skulls Staff + Water Surge | 0 | 0 – 0.406 | 0 – 0.538 | — | 9% / 88% |  |  | 503 – 809 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Skulls Staff + Water Surge | 0 | 0 – 0.574 | 0 – 0.756 | 0 | 11% / 7% | 126,332 | 391.5 | 314.7 – 511.5 | 6,545 Water Rune, 2,182 Death Rune | 21.73 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Skulls Staff + Earth Surge | 0.613 | 0.601 – 0.636 | 0.498 – 0.711 | 2.2 | 1% / 82% | 216,595 | 671.2 | 541.1 – 876.7 | 6,531 Earth Rune, 2,177 Death Rune | 73.34 | Drowned Abyss |
| Drowned One | 95 | Empowered | Skulls Staff + Earth Surge | 0.333 | 0.326 – 0.345 | 0.27 – 0.386 | 1.4 | 6% / 72% | 200,498 | 621.3 | 500.8 – 811.4 | 6,536 Earth Rune, 2,179 Death Rune | 79.08 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Skulls Staff + Earth Surge | 0.195 | 0.191 – 0.202 | 0.158 – 0.226 | 0.8 | 4% / 89% | 209,139 | 648.1 | 522.4 – 842 | 6,540 Earth Rune, 2,180 Death Rune | 45.86 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Skulls Staff + Earth Surge | 0.327 | 0.321 – 0.34 | 0.266 – 0.38 | 1.1 | 6% / 72% | 175,955 | 545.3 | 439.5 – 712.1 | 6,538 Earth Rune, 2,179 Death Rune | 70.54 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Skulls Staff + Earth Surge | 0.236 | 0.231 – 0.244 | 0.192 – 0.274 | 0.1 | 4% / 77% | 113,701 | 352.3 | 283.9 – 460.4 | 6,545 Earth Rune, 2,182 Death Rune | 26.25 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Fury Wand + Air Vortex | 0.79 | 0.761 – 0.926 | 0.582 – 3.154 | 508.1 | 92% / 5% | 13 | 0 | 0 – 0.1 | 4,499 Air Rune, 643 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Fury Wand + Air Vortex | 0.774 | 0.749 – 0.903 | 0.573 – 2.582 | 497.7 | 9% / 7% | 87 | 0.3 | 0.2 – 0.4 | 4,598 Air Rune, 657 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Fury Wand + Air Vortex | 0.781 | 0.756 – 0.913 | 0.577 – 3.249 | 501.8 | 9% / 2% | 19 | 0.1 | 0 – 0.1 | 4,559 Air Rune, 651 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Fury Wand + Air Vortex | 1.478 | 1.421 – 1.713 | 1.107 – 3.309 | 475 | 91% / 7% | 56 | 0.2 | 0.1 – 0.2 | 4,814 Air Rune, 688 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Fury Wand + Air Vortex | 1.381 | 1.329 – 1.584 | 1.051 – 2.737 | 443.8 | 87% / 1% | 180 | 0.6 | 0.4 – 0.8 | 5,111 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Fury Wand + Air Vortex | 1.725 | 1.66 – 1.972 | 1.313 – 3.405 | 443.6 | 89% / 9% | 80 | 0.2 | 0.2 – 0.3 | 5,112 Air Rune, 730 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Fury Wand + Fire Surge | 1.928 | 1.874 – 2.192 | 1.483 – 3.202 | 413.1 | 83% / 4% | 104 | 0.3 | 0.2 – 0.5 | 4,631 Fire Rune, 1,544 Death Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Fury Wand + Air Vortex | 1.709 | 1.647 – 1.958 | 1.301 – 3.716 | 439.4 | 84% / 12% | 263 | 0.8 | 0.6 – 1.1 | 5,153 Air Rune, 736 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Fury Wand + Air Vortex | 2.162 | 2.111 – 2.454 | 1.679 – 3.562 | 397 | 85% / 12% | 175 | 0.5 | 0.4 – 0.8 | 5,556 Air Rune, 794 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Fury Wand + Water Surge | 1.645 | 1.594 – 1.855 | 1.301 – 2.65 | 352.4 | 69% / 25% | 1,792 | 5.5 | 4.2 – 7.7 | 5,126 Water Rune, 1,709 Death Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Fury Wand + Air Vortex | 3.054 | 2.995 – 3.3 | 2.499 – 3.911 | 245.4 | 79% / 19% | 655 | 2 | 1.6 – 2.7 | 6,998 Air Rune, 1,000 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Fury Wand + Air Vortex | 2.426 | 2.366 – 2.738 | 1.883 – 3.648 | 389.9 | 86% / 15% | 456 | 1.4 | 1.1 – 2 | 5,624 Air Rune, 803 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Fury Wand + Earth Surge | 1.832 | 1.774 – 2.056 | 1.47 – 3.012 | 336.6 | 69% / 7% | 494 | 1.5 | 1.2 – 2.1 | 5,255 Earth Rune, 1,752 Death Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Fury Wand + Water Surge | 2.249 | 2.218 – 2.438 | 1.852 – 3.112 | 222.4 | 61% / 1% | 1,346 | 4.2 | 3.3 – 5.5 | 6,186 Water Rune, 2,062 Death Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Fury Wand + Fire Surge | 1.485 | 1.471 – 1.602 | 1.236 – 2.07 | 191 | 43% / 5% | 14,462 | 44.8 | 35.2 – 58.5 | 6,443 Fire Rune, 2,148 Death Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Water Fury Wand + Fire Surge | 1.282 | 1.277 – 1.367 | 1.067 – 1.644 | 117.7 | 32% / 44% | 21,288 | 66 | 52.1 – 85.2 | 7,040 Fire Rune, 2,347 Death Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Fury Wand + Air Vortex | 3.259 | 3.175 – 3.543 | 2.637 – 4.308 | 279.3 | 84% / 23% | 2,274 | 7 | 5.5 – 9.3 | 6,676 Air Rune, 954 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Fury Wand + Earth Surge | 2.628 | 2.543 – 2.919 | 2.105 – 3.711 | 337.9 | 79% / 27% | 4,665 | 14.5 | 11 – 19.9 | 5,245 Earth Rune, 1,748 Death Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Fury Wand + Water Surge | 1.704 | 1.683 – 1.792 | 1.412 – 2.02 | 73 | 37% / 15% | 4,018 | 12.4 | 10 – 16.2 | 7,405 Water Rune, 2,468 Death Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Fury Wand + Fire Surge | 1.027 | 1.017 – 1.092 | 0.854 – 1.27 | 69.5 | 23% / 57% | 34,813 | 107.9 | 86.5 – 140.4 | 7,433 Fire Rune, 2,478 Death Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Fury Wand + Fire Surge | 1.756 | 1.74 – 1.87 | 1.464 – 2.222 | 125.4 | 38% / 15% | 4,218 | 13.1 | 10.3 – 16.9 | 6,977 Fire Rune, 2,326 Death Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Fury Wand + Earth Surge | 1.6 | 1.579 – 1.726 | 1.333 – 2.143 | 146.9 | 38% / 15% | 5,084 | 15.8 | 12.4 – 20.5 | 6,802 Earth Rune, 2,267 Death Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Fury Wand + Air Vortex | 0.875 | 0.872 – 0.94 | 0.726 – 1.181 | 93.8 | 23% / 61% | 25,823 | 80 | 63.4 – 103.2 | 8,441 Air Rune, 1,206 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Fury Wand + Fire Surge | 1.063 | 1.055 – 1.128 | 0.886 – 1.287 | 59.4 | 23% / 68% | 51,274 | 158.9 | 127.8 – 206.3 | 7,515 Fire Rune, 2,505 Death Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Fury Wand + Air Vortex | 1.034 | 1.027 – 1.096 | 0.863 – 1.24 | 55.4 | 22% / 66% | 35,444 | 109.8 | 88.3 – 143 | 8,806 Air Rune, 1,258 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Fury Wand + Air Vortex | 1.441 | 1.429 – 1.557 | 1.198 – 1.978 | 132.4 | 32% / 19% | 7,256 | 22.5 | 17.8 – 29.1 | 8,074 Air Rune, 1,153 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Fury Wand + Fire Surge | 3.395 | 3.337 – 3.603 | 2.836 – 4.167 | 174.6 | 7% / 39% | 11,268 | 34.9 | 27.4 – 45.6 | 6,576 Fire Rune, 2,192 Death Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Water Fury Wand + Air Vortex | 0.731 | 0.813 – 1.785 | 0.658 – 2.355 | 37.6 | 42% / 69% | 21,681 | 67.2 | 51.3 – 86.3 | 8,976 Air Rune, 1,282 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Fury Wand + Fire Surge | 3.221 | 3.163 – 3.418 | 2.688 – 3.911 | 153.4 | 64% / 44% | 25,984 | 80.5 | 63.4 – 104.6 | 6,749 Fire Rune, 2,250 Death Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Fury Wand + Fire Surge | 2.396 | 2.367 – 2.55 | 1.991 – 2.999 | 133.9 | 49% / 41% | 16,933 | 52.5 | 41.5 – 68 | 6,908 Fire Rune, 2,303 Death Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Fury Wand + Air Vortex | 1.908 | 1.884 – 2.019 | 1.577 – 2.305 | 81.8 | 36% / 4% | 19,573 | 60.6 | 48.3 – 79 | 8,555 Air Rune, 1,222 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Fury Wand + Water Surge | 0.501 | 0.528 – 0.586 | 0.433 – 1.472 | 21.5 | 26% / 22% | 11,387 | 35.3 | 28 – 46 | 7,825 Water Rune, 2,608 Death Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Fury Wand + Air Vortex | 1.007 | 0.998 – 1.06 | 0.834 – 1.181 | 40.5 | 21% / 71% | 58,996 | 182.8 | 146.8 – 239.4 | 8,948 Air Rune, 1,278 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Fury Wand + Earth Surge | 3.125 | 3.075 – 3.304 | 2.592 – 3.756 | 133.9 | 6% / 49% | 28,155 | 87.2 | 69 – 113 | 6,908 Earth Rune, 2,303 Death Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Fury Wand + Earth Surge | 1.244 | 1.234 – 1.321 | 1.037 – 1.509 | 59.2 | 25% / 23% | 10,845 | 33.6 | 27 – 43.6 | 7,517 Earth Rune, 2,506 Death Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Fury Wand + Air Vortex | 0.934 | 0.93 – 0.991 | 0.778 – 1.119 | 46.2 | 2% / 71% | 40,795 | 126.4 | 101.5 – 165.4 | 8,894 Air Rune, 1,271 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Fury Wand + Fire Surge | 3.285 | 3.243 – 3.487 | 2.729 – 3.996 | 132 | 64% / 47% | 18,113 | 56.1 | 44.4 – 72.7 | 6,924 Fire Rune, 2,308 Death Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Fury Wand + Air Vortex | 0.906 | 0.898 – 0.954 | 0.75 – 1.062 | 38.8 | 19% / 72% | 45,899 | 142.2 | 114.2 – 186.4 | 8,964 Air Rune, 1,280 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Fury Wand + Fire Surge | 0.929 | 0.925 – 0.984 | 0.769 – 1.115 | 36.2 | 18% / 28% | 26,904 | 83.4 | 67 – 109.4 | 7,705 Fire Rune, 2,568 Death Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Fury Wand + Air Vortex | 0.553 | 0.546 – 0.577 | 0.451 – 0.644 | 8.7 | 13% / 78% | 61,401 | 190.3 | 153.6 – 248.8 | 9,251 Air Rune, 1,322 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Fury Wand + Water Surge | 0.681 | 0.673 – 0.713 | 0.56 – 0.797 | 16.5 | 14% / 78% | 67,865 | 210.3 | 170.1 – 276.1 | 7,865 Water Rune, 2,622 Death Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Fury Wand + Air Vortex | 3.475 | 3.409 – 3.683 | 2.896 – 4.204 | 159.6 | 62% / 5% | 26,985 | 83.6 | 65.6 – 108.7 | 7,815 Air Rune, 1,116 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Fury Wand + Fire Surge | 0.834 | 0.83 – 0.88 | 0.691 – 0.993 | 29.8 | 17% / 75% | 70,875 | 219.6 | 176.7 – 287.6 | 7,757 Fire Rune, 2,586 Death Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Fury Wand + Earth Surge | 0.386 | 0.407 – 0.454 | 0.335 – 0.963 | 19.9 | 19% / 73% | 74,014 | 229.4 | 183.7 – 299.5 | 7,838 Earth Rune, 2,613 Death Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Fury Wand + Fire Surge | 0.988 | 0.985 – 1.046 | 0.818 – 1.185 | 36.3 | 19% / 28% | 15,231 | 47.2 | 37.9 – 61.9 | 7,704 Fire Rune, 2,568 Death Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Fury Wand + Air Vortex | 1.254 | 1.385 – 3.037 | 1.124 – 3.949 | 44.8 | 6% / 48% | 18,636 | 57.8 | 43.3 – 73.8 | 8,907 Air Rune, 1,272 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Fury Wand + Fire Surge | 0.833 | 0.829 – 0.877 | 0.69 – 0.988 | 28.2 | 17% / 73% | 44,586 | 138.2 | 111.2 – 180.7 | 7,770 Fire Rune, 2,590 Death Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Fury Wand + Air Vortex | 2.087 | 2.06 – 2.187 | 1.73 – 2.461 | 70.6 | 38% / 49% | 30,616 | 94.9 | 76 – 123.5 | 8,661 Air Rune, 1,237 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Water Fury Wand + Earth Surge | 1.225 | 1.291 – 1.453 | 1.068 – 3.268 | 56.2 | 58% / 53% | 43,827 | 135.8 | 103.3 – 176.6 | 7,541 Earth Rune, 2,514 Death Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Fury Wand + Air Vortex | 0.613 | 0.609 – 0.644 | 0.506 – 0.719 | 18.8 | 13% / 78% | 76,673 | 237.6 | 192.3 – 311.6 | 9,155 Air Rune, 1,308 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Fury Wand + Air Vortex | 1.258 | 1.321 – 1.46 | 1.088 – 3.261 | 43.7 | 57% / 56% | 33,895 | 105 | 80.8 – 137.3 | 8,917 Air Rune, 1,274 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Water Fury Wand + Air Vortex | 2.962 | 2.912 – 3.11 | 2.455 – 3.528 | 105.8 | 57% / 55% | 32,150 | 99.6 | 78.7 – 128.5 | 8,327 Air Rune, 1,190 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Fury Wand + Earth Surge | 1.204 | 1.27 – 1.408 | 1.05 – 3.165 | 46.9 | 54% / 58% | 56,034 | 173.6 | 132.7 – 226.7 | 7,617 Earth Rune, 2,539 Death Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Water Fury Wand + Air Vortex | 1.523 | 1.508 – 1.597 | 1.255 – 1.776 | 30.1 | 26% / 63% | 43,882 | 136 | 109.4 – 178.1 | 9,047 Air Rune, 1,292 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Water Fury Wand + Air Vortex | 0.716 | 0.711 – 0.752 | 0.593 – 0.839 | 20.5 | 15% / 76% | 79,579 | 246.6 | 199.4 – 323.2 | 9,139 Air Rune, 1,306 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Fury Wand + Air Vortex | 0.368 | 0.367 – 0.39 | 0.305 – 0.441 | 16.9 | 8% / 77% | 105,727 | 327.6 | 265.1 – 430.1 | 9,172 Air Rune, 1,310 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Fury Wand + Fire Surge | 2.918 | 2.878 – 3.056 | 2.412 – 3.45 | 81.6 | 53% / 6% | 41,099 | 127.4 | 101.4 – 165.9 | 7,335 Fire Rune, 2,445 Death Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Fury Wand + Air Vortex | 0.434 | 0.433 – 0.46 | 0.359 – 0.519 | 14 | 8% / 56% | 53,640 | 166.2 | 134.4 – 218.1 | 9,200 Air Rune, 1,314 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Water Fury Wand + Earth Surge | 0.357 | 0.375 – 0.415 | 0.307 – 0.96 | 13.1 | 17% / 33% | 35,054 | 108.6 | 87.3 – 141.8 | 7,893 Earth Rune, 2,631 Death Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Fury Wand + Water Surge | 0.606 | 0.605 – 0.646 | 0.505 – 0.745 | 39 | 12% / 39% | 47,552 | 147.4 | 118.3 – 193.1 | 7,682 Water Rune, 2,561 Death Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Fury Wand + Air Vortex | 0.304 | 0.336 – 1.391 | 0.271 – 1.822 | 8.2 | 28% / 33% | 21,849 | 67.7 | 53.2 – 87.4 | 9,256 Air Rune, 1,322 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Fury Wand + Air Vortex | 2.741 | 2.706 – 2.868 | 2.272 – 3.218 | 75 | 51% / 6% | 53,742 | 166.5 | 133.2 – 217.2 | 8,620 Air Rune, 1,231 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Water Fury Wand + Water Surge | 0.477 | 0.47 – 0.497 | 0.388 – 0.555 | 8.3 | 1% / 82% | 106,232 | 329.2 | 265.8 – 430.3 | 7,932 Water Rune, 2,644 Death Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Fury Wand + Fire Surge | 0.757 | 0.751 – 0.794 | 0.625 – 0.886 | 19.1 | 14% / 37% | 27,243 | 84.4 | 68.3 – 110.7 | 7,844 Fire Rune, 2,615 Death Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Fury Wand + Air Vortex | 0.425 | 0.421 – 0.445 | 0.348 – 0.499 | 11.4 | 9% / 78% | 106,770 | 330.9 | 267.4 – 433.4 | 9,225 Air Rune, 1,318 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Fury Wand + Earth Surge | 0.594 | 0.621 – 0.691 | 0.513 – 1.738 | 19.6 | 28% / 6% | 57,326 | 177.6 | 141.3 – 231.5 | 7,840 Earth Rune, 2,613 Death Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Fury Wand + Water Surge | 0.511 | 0.504 – 0.535 | 0.419 – 0.6 | 11.5 | 11% / 82% | 100,953 | 312.8 | 252.8 – 408.6 | 7,906 Water Rune, 2,635 Death Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Fury Wand + Air Vortex | 0.269 | 0.298 – 1.789 | 0.24 – 2.351 | 6.7 | 38% / 64% | 75,496 | 233.9 | 182.9 – 300.9 | 9,270 Air Rune, 1,324 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Fury Wand + Earth Surge | 0.789 | 0.779 – 0.823 | 0.644 – 0.921 | 12.7 | 15% / 37% | 42,456 | 131.6 | 106.3 – 172.5 | 7,897 Earth Rune, 2,632 Death Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Fury Wand + Air Vortex | 1.368 | 1.355 – 1.436 | 1.128 – 1.599 | 28.8 | 21% / 69% | 55,098 | 170.7 | 137.4 – 223.4 | 9,059 Air Rune, 1,294 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Fury Wand + Air Vortex | 0.164 | 0.181 – 0.868 | 0.145 – 1.148 | 3.8 | 19% / 82% | 83,354 | 258.3 | 208 – 335.5 | 9,297 Air Rune, 1,328 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Fury Wand + Air Vortex | 1.312 | 1.44 – 3.16 | 1.175 – 4.086 | 33.7 | 61% / 64% | 64,353 | 199.4 | 153.1 – 255.9 | 9,012 Air Rune, 1,288 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Fury Wand + Water Surge | 0.32 | 0.354 – 0.851 | 0.285 – 1.123 | 6.5 | 19% / 45% | 59,500 | 184.4 | 148.7 – 240.4 | 7,947 Water Rune, 2,649 Death Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Fury Wand + Earth Surge | 0.683 | 0.712 – 0.787 | 0.588 – 1.532 | 14.4 | 25% / 64% | 79,246 | 245.6 | 197.9 – 320.5 | 7,882 Earth Rune, 2,628 Death Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Fury Wand + Earth Surge | 0.318 | 0.331 – 0.367 | 0.275 – 0.692 | 6.7 | 12% / 42% | 56,841 | 176.1 | 142 – 230.3 | 7,945 Earth Rune, 2,648 Death Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Fury Wand + Earth Surge | 0.277 | 0.288 – 0.32 | 0.239 – 0.574 | 5.8 | 11% / 81% | 102,418 | 317.4 | 255.8 – 414.4 | 7,952 Earth Rune, 2,651 Death Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Fury Wand + Fire Surge | 0.634 | 0.626 – 0.661 | 0.519 – 0.74 | 13.6 | 12% / 43% | 52,744 | 163.4 | 132.1 – 214.4 | 7,889 Fire Rune, 2,630 Death Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Fury Wand + Fire Surge | 1.681 | 1.657 – 1.752 | 1.373 – 1.951 | 19.6 | 34% / 74% | 73,424 | 227.5 | 184.1 – 298.3 | 7,840 Fire Rune, 2,613 Death Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Fury Wand + Fire Surge | 1.952 | 1.929 – 2.034 | 1.606 – 2.267 | 36.9 | 34% / 71% | 97,806 | 303.1 | 243.3 – 397.5 | 7,699 Fire Rune, 2,566 Death Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Fury Wand + Earth Surge | 0.326 | 0.338 – 0.375 | 0.281 – 0.718 | 6.5 | 12% / 43% | 59,740 | 185.1 | 149.3 – 242.1 | 7,947 Earth Rune, 2,649 Death Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Fury Wand + Air Vortex | 2.204 | 2.176 – 2.303 | 1.818 – 2.561 | 47.2 | 4% / 67% | 82,750 | 256.4 | 206 – 335.4 | 8,884 Air Rune, 1,269 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Fury Wand + Water Surge | 0.341 | 0.336 – 0.356 | 0.277 – 0.397 | 5.2 | 7% / 85% | 138,411 | 428.9 | 346 – 559.4 | 7,958 Water Rune, 2,653 Death Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Fury Wand + Air Vortex | 0.419 | 0.414 – 0.438 | 0.343 – 0.489 | 7.7 | 8% / 84% | 140,823 | 436.4 | 352.3 – 569.8 | 9,260 Air Rune, 1,323 Decay Rune | 0.07 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Fury Wand + Water Surge | 0.004 | 0.004 – 0.525 | 0.004 – 0.695 | 0.1 | 13% / 85% | 136,656 | 423.5 | 340.4 – 550.4 | 7,999 Water Rune, 2,666 Death Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Fury Wand + Air Vortex | 0.413 | 0.408 – 0.432 | 0.339 – 0.484 | 7.2 | 8% / 84% | 133,992 | 415.2 | 335.1 – 542.2 | 9,265 Air Rune, 1,324 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Fury Wand + Water Surge | 0.393 | 0.388 – 0.411 | 0.322 – 0.461 | 6.9 | 8% / 84% | 141,490 | 438.5 | 353.9 – 572.5 | 7,944 Water Rune, 2,648 Death Rune | 3.02 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Fury Wand + Air Vortex | 1.576 | 1.561 – 1.65 | 1.301 – 1.839 | 25.6 | 29% / 72% | 94,022 | 291.4 | 234.6 – 381 | 9,089 Air Rune, 1,298 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Fury Wand + Earth Surge | 0.551 | 0.544 – 0.577 | 0.451 – 0.645 | 8.9 | 11% / 49% | 59,622 | 184.8 | 149.2 – 241.6 | 7,928 Earth Rune, 2,643 Death Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Fury Wand + Fire Surge | 1.6 | 1.581 – 1.665 | 1.307 – 1.86 | 23.9 | 29% / 73% | 116,456 | 360.9 | 290.9 – 472.3 | 7,805 Fire Rune, 2,602 Death Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Water Fury Wand + Earth Surge | 1.088 | 1.071 – 1.134 | 0.887 – 1.262 | 11.5 | 2% / 7% | 105,190 | 326 | 263.4 – 427 | 7,906 Earth Rune, 2,636 Death Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Fury Wand + Water Surge | 0.033 | 0.036 – 1.288 | 0.029 – 1.695 | 0.5 | 27% / 75% | 99,381 | 308 | 247.2 – 399.3 | 7,996 Water Rune, 2,665 Death Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Fury Wand + Air Vortex | 1.07 | 1.055 – 1.115 | 0.874 – 1.242 | 16.6 | 19% / 69% | 95,080 | 294.6 | 238.3 – 386.9 | 9,176 Air Rune, 1,311 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Fury Wand + Earth Surge | 0.517 | 0.51 – 0.539 | 0.423 – 0.603 | 7.5 | 1% / 51% | 67,732 | 209.9 | 169.4 – 274.4 | 7,938 Earth Rune, 2,646 Death Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Fury Wand + Air Vortex | 1.002 | 0.988 – 1.044 | 0.818 – 1.164 | 13.8 | 18% / 73% | 108,114 | 335 | 270.8 – 439.6 | 9,202 Air Rune, 1,314 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Fury Wand + Earth Surge | 0.503 | 0.496 – 0.525 | 0.409 – 0.584 | 6.6 | 1% / 52% | 70,321 | 217.9 | 175.9 – 285 | 7,946 Earth Rune, 2,649 Death Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Fury Wand + Air Vortex | 0.914 | 0.902 – 0.954 | 0.748 – 1.066 | 12.9 | 15% / 73% | 136,610 | 423.3 | 342.2 – 555 | 9,210 Air Rune, 1,316 Decay Rune | 0.6 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Fury Wand + Earth Surge | 0.473 | 0.464 – 0.492 | 0.385 – 0.549 | 4.9 | 1% / 53% | 73,395 | 227.4 | 183.5 – 297.6 | 7,960 Earth Rune, 2,653 Death Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Fury Wand + Water Surge | 0 | 0 – 0.922 | 0 – 1.211 | — | 23% / 79% |  |  | 222.2 – 368.5 | 0 Water Rune, 0 Death Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Fury Wand + Air Vortex | 0.384 | 0.38 – 0.401 | 0.314 – 0.449 | 5 | 7% / 6% | 98,759 | 306 | 246.9 – 400.4 | 9,286 Air Rune, 1,326 Decay Rune | 0.8 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Fury Wand + Earth Surge | 0.281 | 0.275 – 0.291 | 0.228 – 0.326 | 1 | 7% / 65% | 91,704 | 284.2 | 229.1 – 371.2 | 7,992 Earth Rune, 2,664 Death Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Fury Wand + Water Surge | 0.242 | 0.238 – 0.252 | 0.196 – 0.281 | 2.4 | 6% / 87% | 169,424 | 525 | 423.3 – 683.4 | 7,980 Water Rune, 2,660 Death Rune | 9.81 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Fury Wand + Fire Surge | 0.279 | 0.275 – 0.291 | 0.227 – 0.325 | 4.5 | 6% / 86% | 172,226 | 533.7 | 430.5 – 695.7 | 7,964 Fire Rune, 2,654 Death Rune | 1.6 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Fury Wand + Air Vortex | 0.193 | 0.2 – 0.222 | 0.167 – 0.389 | 2.7 | 6% / 62% | 112,767 | 349.4 | 281.2 – 456.6 | 9,308 Air Rune, 1,330 Decay Rune | 7.07 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Fury Wand + Fire Surge | 0.293 | 0.288 – 0.305 | 0.238 – 0.34 | 3.3 | 6% / 61% | 148,799 | 461.1 | 371.9 – 602.7 | 7,973 Fire Rune, 2,658 Death Rune | 27.13 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Fury Wand + Air Vortex | 0 | 0 – 1.011 | 0 – 1.327 | — | 22% / 78% |  |  | 383.6 – 635.9 | 0 Air Rune, 0 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Fury Wand + Water Surge | 0.215 | 0.223 – 0.246 | 0.185 – 0.416 | 3.1 | 8% / 6% | 99,014 | 306.8 | 247 – 401 | 7,975 Water Rune, 2,658 Death Rune | 1.07 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Fury Wand + Air Vortex | 0.178 | 0.197 – 0.478 | 0.158 – 0.635 | 2.6 | 13% / 86% | 151,877 | 470.6 | 378.8 – 612.7 | 9,309 Air Rune, 1,330 Decay Rune | 6.53 | Dreary Barrens |
| Vampire | 79 | Focused | Water Fury Wand + Air Vortex | 1.514 | 1.494 – 1.578 | 1.236 – 1.763 | 22.1 | 29% / 75% | 114,257 | 354.1 | 285.9 – 463.7 | 9,123 Air Rune, 1,303 Decay Rune | 0.03 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Fury Wand + Earth Surge | 0.281 | 0.275 – 0.292 | 0.228 – 0.326 | 2.4 | 6% / 64% | 135,361 | 419.5 | 338.2 – 548 | 7,980 Earth Rune, 2,660 Death Rune | 20.96 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Fury Wand + Water Surge | 0.226 | 0.222 – 0.235 | 0.184 – 0.263 | 1.9 | 5% / 87% | 181,245 | 561.6 | 452.8 – 730.9 | 7,984 Water Rune, 2,661 Death Rune | 37.49 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Fury Wand + Air Vortex | 0.718 | 0.705 – 0.746 | 0.584 – 0.833 | 6.2 | 12% / 88% | 188,083 | 582.8 | 470.3 – 759.9 | 9,275 Air Rune, 1,325 Decay Rune | 19.54 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Fury Wand + Air Vortex | 0.111 | 0.123 – 0.47 | 0.099 – 0.624 | 1.6 | 13% / 85% | 190,749 | 591.1 | 475.5 – 769 | 9,319 Air Rune, 1,331 Decay Rune | 13.07 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Fury Wand + Air Vortex | 0.209 | 0.216 – 0.238 | 0.18 – 0.341 | 1.8 | 6% / 65% | 56,139 | 174 | 140.1 – 227.2 | 9,316 Air Rune, 1,331 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Fury Wand + Fire Surge | 0.238 | 0.234 – 0.248 | 0.193 – 0.277 | 2.5 | 6% / 88% | 222,376 | 689.1 | 555.6 – 897.1 | 7,980 Fire Rune, 2,660 Death Rune | 38.86 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Fury Wand + Air Vortex | 1.403 | 1.38 – 1.462 | 1.145 – 1.628 | 15 | 27% / 76% | 177,373 | 549.6 | 444.5 – 721.7 | 9,190 Air Rune, 1,313 Decay Rune | 26.84 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Fury Wand + Air Vortex | 0.004 | 0.005 – 1.024 | 0.004 – 1.354 | 0 | 21% / 79% | 137,243 | 425.3 | 341.9 – 555.1 | 9,333 Air Rune, 1,333 Decay Rune | 18.29 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Fury Wand + Air Vortex | 0.583 | 0.574 – 0.608 | 0.474 – 0.677 | 5.3 | 12% / 79% | 163,779 | 507.5 | 409.5 – 663.9 | 9,282 Air Rune, 1,326 Decay Rune | 33.43 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Fury Wand + Air Vortex | 0.248 | 0.274 – 1.206 | 0.222 – 1.566 | 0.9 | 32% / 8% | 169,544 | 525.4 | 422.5 – 686.3 | 9,325 Air Rune, 1,332 Decay Rune | 26.14 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Fury Wand + Air Vortex | 0.171 | 0.175 – 0.189 | 0.147 – 0.239 | 0.8 | 5% / 71% | 160,394 | 497 | 400.5 – 649.2 | 9,326 Air Rune, 1,332 Decay Rune | 39.95 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Fury Wand + Air Vortex | 0.235 | 0.243 – 0.27 | 0.203 – 0.46 | 3.1 | 8% / 6% | 126,895 | 393.2 | 316.6 – 514 | 9,303 Air Rune, 1,329 Decay Rune | 23.42 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Fury Wand + Fire Surge | 0.221 | 0.218 – 0.23 | 0.179 – 0.257 | 2 | 5% / 66% | 179,612 | 556.6 | 448.7 – 726.9 | 7,983 Fire Rune, 2,661 Death Rune | 50.54 | Windy Plains |
| Black Dragon | 85 | Focused | Water Fury Wand + Water Surge | 0.182 | 0.179 – 0.189 | 0.148 – 0.211 | 1.6 | 4% / 88% | 211,318 | 654.8 | 527.9 – 852 | 7,987 Water Rune, 2,662 Death Rune | 72.15 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Fury Wand + Fire Surge | 0.227 | 0.222 – 0.235 | 0.184 – 0.263 | 1.9 | 6% / 88% | 252,179 | 781.5 | 630 – 1,016.9 | 7,984 Fire Rune, 2,662 Death Rune | 74.26 | Windy Plains |
| Blood Imp | 86 | Focused | Water Fury Wand + Fire Surge | 0.983 | 0.967 – 1.021 | 0.801 – 1.14 | 8.5 | 2% / 79% | 161,070 | 499.1 | 403 – 652.5 | 7,930 Fire Rune, 2,643 Death Rune | 5.76 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Fury Wand + Water Surge | 0.266 | 0.261 – 0.276 | 0.216 – 0.308 | 2.2 | 6% / 66% | 151,470 | 469.4 | 378.4 – 613.1 | 7,982 Water Rune, 2,661 Death Rune | 45.41 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Fury Wand + Water Surge | 0.527 | 0.517 – 0.548 | 0.428 – 0.612 | 4.1 | 11% / 8% | 173,599 | 538 | 433.9 – 703.6 | 7,966 Water Rune, 2,656 Death Rune | 42.46 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Fury Wand + Air Vortex | 0.901 | 0.885 – 0.937 | 0.733 – 1.045 | 6.8 | 19% / 79% | 182,877 | 566.7 | 457.4 – 741.1 | 9,268 Air Rune, 1,324 Decay Rune | 37.6 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Fury Wand + Water Surge | 0.162 | 0.159 – 0.168 | 0.132 – 0.188 | 1.2 | 4% / 89% | 219,076 | 678.9 | 547.2 – 881.9 | 7,990 Water Rune, 2,663 Death Rune | 82.04 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Fury Wand + Earth Surge | 0.883 | 0.866 – 0.918 | 0.718 – 1.024 | 5.8 | 19% / 8% | 188,068 | 582.8 | 470.3 – 762.3 | 7,952 Earth Rune, 2,651 Death Rune | 49.42 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Fury Wand + Earth Surge | 1.089 | 1.069 – 1.13 | 0.887 – 1.262 | 8.9 | 22% / 78% | 192,927 | 597.9 | 482.8 – 781.7 | 7,927 Earth Rune, 2,642 Death Rune | 54.11 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Fury Wand + Air Vortex | 0.165 | 0.162 – 0.172 | 0.134 – 0.192 | 1.1 | 4% / 88% | 234,210 | 725.8 | 585 – 944 | 9,323 Air Rune, 1,332 Decay Rune | 87.67 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Fury Wand + Earth Surge | 0.233 | 0.229 – 0.242 | 0.189 – 0.27 | 1.5 | 5% / 68% | 172,668 | 535.1 | 431.3 – 698.7 | 7,988 Earth Rune, 2,662 Death Rune | 56.63 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Fury Wand + Earth Surge | 0.211 | 0.207 – 0.219 | 0.171 – 0.245 | 1.7 | 5% / 87% | 222,898 | 690.7 | 556.8 – 898.7 | 7,986 Earth Rune, 2,662 Death Rune | 93.31 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Fury Wand + Water Surge | 0.13 | 0.127 – 0.134 | 0.105 – 0.15 | 0.2 | 4% / 9% | 215,417 | 667.5 | 538 – 863.7 | 7,998 Water Rune, 2,666 Death Rune | 81.17 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Fury Wand + Earth Surge | 0.257 | 0.252 – 0.267 | 0.209 – 0.298 | 2 | 6% / 66% | 169,438 | 525.1 | 423.3 – 685.7 | 7,984 Earth Rune, 2,661 Death Rune | 63.61 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Fury Wand + Earth Surge | 1.028 | 1.01 – 1.068 | 0.837 – 1.192 | 7.9 | 22% / 78% | 203,048 | 629.2 | 508 – 822.6 | 7,936 Earth Rune, 2,645 Death Rune | 65.57 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Fury Wand + Earth Surge | 0.188 | 0.184 – 0.194 | 0.152 – 0.218 | 0.7 | 5% / 73% | 162,577 | 503.8 | 406 – 658.1 | 7,995 Earth Rune, 2,665 Death Rune | 38.24 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Fury Wand + Earth Surge | 0.568 | 0.557 – 0.591 | 0.462 – 0.659 | 4.2 | 12% / 78% | 204,456 | 633.6 | 511.1 – 828.7 | 7,966 Earth Rune, 2,655 Death Rune | 67.99 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Fury Wand + Air Vortex | 0.184 | 0.181 – 0.191 | 0.149 – 0.213 | 1.6 | 4% / 89% | 305,488 | 946.7 | 763.1 – 1,230.1 | 9,318 Air Rune, 1,331 Decay Rune | 163.16 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Fury Wand + Air Vortex | 0 | 0 – 0.64 | 0 – 0.84 | — | 16% / 84% |  |  | 401.9 – 668.1 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Fury Wand + Air Vortex | 0 | 0 – 0.377 | 0 – 0.498 | 0 | 1% / 82% | 180,496 | 559.3 | 449.6 – 730.8 | 9,333 Air Rune, 1,333 Decay Rune | 41.38 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Fury Wand + Fire Surge | 0.142 | 0.139 – 0.147 | 0.115 – 0.165 | 0.4 | 4% / 89% | 206,663 | 640.4 | 516.1 – 828.5 | 7,996 Fire Rune, 2,666 Death Rune | 70.72 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Fury Wand + Fire Surge | 0.206 | 0.202 – 0.214 | 0.167 – 0.239 | 1.7 | 5% / 7% | 135,710 | 420.5 | 339 – 549.1 | 7,986 Fire Rune, 2,662 Death Rune | 14.61 | Storm Valley |
| Storm Fang | 92 | Focused | Water Fury Wand + Fire Surge | 0.871 | 0.857 – 0.906 | 0.709 – 1.01 | 7.6 | 18% / 81% | 205,654 | 637.3 | 514.5 – 833.2 | 7,938 Fire Rune, 2,646 Death Rune | 45.3 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Fury Wand + Fire Surge | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 1.4 | 4% / 89% | 233,296 | 723 | 582.8 – 935.3 | 7,988 Fire Rune, 2,663 Death Rune | 75.07 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Fury Wand + Air Vortex | 0.18 | 0.177 – 0.188 | 0.146 – 0.209 | 1.5 | 4% / 88% | 271,950 | 842.7 | 679.3 – 1,096.3 | 9,319 Air Rune, 1,331 Decay Rune | 147.09 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Fury Wand + Air Vortex | 0.517 | 0.508 – 0.538 | 0.42 – 0.6 | 4.4 | 1% / 82% | 185,971 | 576.3 | 464.9 – 752.4 | 9,292 Air Rune, 1,327 Decay Rune | 79.58 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Fury Wand + Air Vortex | 0.832 | 0.817 – 0.864 | 0.677 – 0.964 | 7.4 | 17% / 8% | 183,038 | 567.2 | 457.9 – 741.6 | 9,263 Air Rune, 1,323 Decay Rune | 35.27 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Fury Wand + Water Surge | 0.003 | 0.003 – 0.298 | 0.002 – 0.394 | 0 | 9% / 89% | 208,773 | 647 | 520 – 840.9 | 8,000 Water Rune, 2,667 Death Rune | 89.8 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Fury Wand + Water Surge | 0.002 | 0.002 – 0.387 | 0.002 – 0.514 | 0 | 1% / 68% | 151,728 | 470.2 | 377.9 – 614.3 | 8,000 Water Rune, 2,667 Death Rune | 57.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Fury Wand + Air Vortex | 0.219 | 0.215 – 0.228 | 0.177 – 0.254 | 1.8 | 4% / 71% | 209,176 | 648.2 | 522.5 – 846.4 | 9,316 Air Rune, 1,331 Decay Rune | 101.83 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Fury Wand + Earth Surge | 0.435 | 0.426 – 0.451 | 0.353 – 0.505 | 2.2 | 9% / 82% | 169,222 | 524.4 | 422.8 – 684.6 | 7,982 Earth Rune, 2,661 Death Rune | 39.55 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Fury Wand + Water Surge | 0 | 0 – 0.836 | 0 – 1.102 | — | 2% / 8% |  |  | 410 – 679.1 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Fury Wand + Water Surge | 0 | 0 – 0.314 | 0 – 0.413 | — | 9% / 88% |  |  | 501.3 – 807.3 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Fury Wand + Water Surge | 0 | 0 – 0.369 | 0 – 0.484 | — | 1% / 68% |  |  | 297.3 – 493.6 | 0 Water Rune, 0 Death Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Fury Wand + Earth Surge | 0.794 | 0.778 – 0.822 | 0.645 – 0.921 | 4.1 | 17% / 81% | 214,665 | 665.2 | 536.6 – 870.1 | 7,966 Earth Rune, 2,655 Death Rune | 72.69 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Fury Wand + Earth Surge | 0.208 | 0.204 – 0.215 | 0.169 – 0.241 | 1.3 | 5% / 71% | 197,710 | 612.7 | 493.9 – 800.1 | 7,990 Earth Rune, 2,663 Death Rune | 77.98 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Fury Wand + Earth Surge | 0.15 | 0.147 – 0.156 | 0.122 – 0.175 | 0.9 | 4% / 88% | 208,512 | 646.1 | 520.8 – 840.3 | 7,993 Earth Rune, 2,664 Death Rune | 45.72 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Fury Wand + Earth Surge | 0.205 | 0.201 – 0.213 | 0.167 – 0.238 | 1 | 5% / 71% | 173,563 | 537.9 | 433.5 – 702.5 | 7,992 Earth Rune, 2,664 Death Rune | 69.58 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Fury Wand + Earth Surge | 0.15 | 0.146 – 0.155 | 0.121 – 0.173 | 0.1 | 4% / 76% | 112,564 | 348.8 | 281.1 – 455.8 | 7,999 Earth Rune, 2,666 Death Rune | 25.99 | Kraken's Domain (dungeon) |

### Mốc 70

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Water Fury Staff + Air Crush | 1.052 | 1.011 – 1.218 | 0.788 – 5.906 | 473.3 | 93% / 4% | 11 | 0 | 0 – 0 | 4,517 Air Rune, 1,129 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Water Fury Staff + Air Crush | 1.037 | 0.995 – 1.198 | 0.78 – 4.821 | 466.8 | 91% / 6% | 80 | 0.1 | 0.1 – 0.1 | 4,574 Air Rune, 1,144 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Water Fury Staff + Air Crush | 1.039 | 0.997 – 1.2 | 0.78 – 6.168 | 467.4 | 91% / 2% | 16 | 0 | 0 – 0 | 4,569 Air Rune, 1,142 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Water Fury Staff + Air Crush | 2.023 | 1.944 – 2.326 | 1.53 – 6 | 455.1 | 91% / 6% | 49 | 0.1 | 0 – 0.1 | 4,678 Air Rune, 1,170 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Water Fury Staff + Air Crush | 1.909 | 1.842 – 2.171 | 1.454 – 4.998 | 429.5 | 89% / 8% | 154 | 0.2 | 0.1 – 0.2 | 4,906 Air Rune, 1,227 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Water Fury Staff + Air Crush | 2.425 | 2.322 – 2.763 | 1.84 – 6.18 | 436.5 | 91% / 7% | 68 | 0.1 | 0.1 – 0.1 | 4,844 Air Rune, 1,211 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Water Fury Staff + Air Crush | 2.711 | 2.612 – 3.075 | 2.094 – 5.687 | 406.6 | 87% / 3% | 83 | 0.1 | 0.1 – 0.1 | 5,110 Air Rune, 1,278 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Water Fury Staff + Air Crush | 2.377 | 2.293 – 2.703 | 1.811 – 7.006 | 427.9 | 89% / 1% | 227 | 0.3 | 0.2 – 0.4 | 4,921 Air Rune, 1,230 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Water Fury Staff + Air Crush | 3.175 | 3.059 – 3.596 | 2.45 – 6.318 | 408.3 | 9% / 10% | 143 | 0.2 | 0.1 – 0.2 | 5,095 Air Rune, 1,274 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Water Fury Staff + Water Vortex | 2.426 | 2.357 – 2.746 | 1.906 – 4.719 | 363.9 | 75% / 21% | 1,410 | 1.6 | 1.2 – 2.2 | 4,804 Water Rune, 686 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Water Fury Staff + Air Crush | 5.164 | 5.057 – 5.654 | 4.163 – 6.992 | 290.4 | 87% / 15% | 420 | 0.5 | 0.4 – 0.6 | 6,143 Air Rune, 1,536 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Water Fury Staff + Air Crush | 3.378 | 3.289 – 3.821 | 2.618 – 6.361 | 380 | 86% / 12% | 325 | 0.4 | 0.3 – 0.5 | 5,347 Air Rune, 1,337 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Water Fury Staff + Air Crush | 2.857 | 2.777 – 3.241 | 2.238 – 5.45 | 367.4 | 78% / 6% | 332 | 0.4 | 0.3 – 0.5 | 5,459 Air Rune, 1,365 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Water Fury Staff + Water Vortex | 3.877 | 3.791 – 4.256 | 3.144 – 5.807 | 268.4 | 72% / 8% | 913 | 1 | 0.8 – 1.4 | 5,547 Water Rune, 792 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Water Fury Staff + Air Crush | 2.929 | 2.865 – 3.207 | 2.381 – 4.418 | 263.6 | 61% / 44% | 10,678 | 12.1 | 9.4 – 15.9 | 6,382 Air Rune, 1,596 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Water Fury Staff + Air Crush | 2.41 | 2.387 – 2.608 | 2.013 – 3.429 | 154.9 | 4% / 36% | 15,902 | 18 | 14.1 – 23.4 | 7,349 Air Rune, 1,837 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Water Fury Staff + Air Crush | 5.049 | 4.939 – 5.573 | 4.092 – 7.184 | 302.9 | 84% / 2% | 1,622 | 1.8 | 1.4 – 2.5 | 6,032 Air Rune, 1,508 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Water Fury Staff + Air Crush | 3.708 | 3.594 – 4.156 | 2.981 – 6.152 | 333.7 | 77% / 23% | 3,545 | 4 | 3.1 – 5.5 | 5,759 Air Rune, 1,440 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Water Fury Staff + Water Vortex | 3.952 | 3.906 – 4.185 | 3.291 – 4.841 | 118.5 | 55% / 12% | 2,779 | 3.1 | 2.5 – 4.1 | 6,714 Water Rune, 959 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Water Fury Staff + Air Crush | 2.055 | 2.047 – 2.193 | 1.705 – 2.648 | 97.3 | 3% / 51% | 28,386 | 32.1 | 25.5 – 41.3 | 7,861 Air Rune, 1,965 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Water Fury Staff + Air Crush | 3.762 | 3.707 – 4.056 | 3.128 – 5.191 | 188.1 | 57% / 12% | 2,849 | 3.2 | 2.5 – 4.2 | 7,054 Air Rune, 1,763 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Water Fury Staff + Air Crush | 3.515 | 3.466 – 3.812 | 2.894 – 4.913 | 225.9 | 57% / 12% | 3,354 | 3.8 | 3 – 5 | 6,717 Air Rune, 1,679 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Water Fury Staff + Air Crush | 1.814 | 1.801 – 1.964 | 1.507 – 2.525 | 136.1 | 3% / 55% | 21,123 | 23.9 | 18.9 – 30.9 | 7,517 Air Rune, 1,879 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Water Fury Staff + Air Crush | 2.526 | 2.499 – 2.687 | 2.096 – 3.152 | 98.8 | 35% / 63% | 43,440 | 49.1 | 39 – 63.3 | 7,848 Air Rune, 1,962 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Water Fury Staff + Air Crush | 2.111 | 2.093 – 2.249 | 1.751 – 2.633 | 79.2 | 29% / 6% | 29,862 | 33.8 | 26.9 – 44 | 8,023 Air Rune, 2,006 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Water Fury Staff + Air Crush | 3.374 | 3.326 – 3.661 | 2.786 – 4.908 | 216.9 | 5% / 15% | 4,781 | 5.4 | 4.3 – 7.1 | 6,798 Air Rune, 1,699 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Water Fury Staff + Air Crush | 5.081 | 5.002 – 5.455 | 4.23 – 6.57 | 182.9 | 67% / 33% | 8,543 | 9.7 | 7.6 – 12.6 | 7,100 Air Rune, 1,775 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Water Fury Staff + Air Crush | 2.542 | 2.877 – 3.907 | 2.301 – 5.233 | 91.5 | 6% / 65% | 18,188 | 20.6 | 15.4 – 26.2 | 7,913 Air Rune, 1,978 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Water Fury Staff + Air Crush | 4.637 | 4.572 – 4.959 | 3.871 – 5.92 | 154.6 | 58% / 38% | 19,940 | 22.5 | 17.7 – 29.3 | 7,352 Air Rune, 1,838 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Water Fury Staff + Air Crush | 5.454 | 5.367 – 5.863 | 4.509 – 6.997 | 213.4 | 74% / 35% | 11,843 | 13.4 | 10.5 – 17.5 | 6,828 Air Rune, 1,707 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Water Fury Staff + Air Crush | 5.491 | 5.401 – 5.848 | 4.576 – 6.858 | 164.7 | 68% / 34% | 13,702 | 15.5 | 12.1 – 20.1 | 7,262 Air Rune, 1,815 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Water Fury Staff + Water Vortex | 1.006 | 1.066 – 1.214 | 0.873 – 3.63 | 30.2 | 4% / 18% | 8,343 | 9.4 | 7.2 – 12.3 | 7,401 Water Rune, 1,057 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Water Fury Staff + Air Crush | 2.087 | 2.071 – 2.215 | 1.74 – 2.517 | 58.7 | 27% / 67% | 51,998 | 58.8 | 47.3 – 76.4 | 8,205 Air Rune, 2,051 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Water Fury Staff + Air Crush | 4.335 | 4.284 – 4.62 | 3.602 – 5.498 | 130 | 53% / 42% | 21,896 | 24.8 | 19.6 – 32 | 7,570 Air Rune, 1,893 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Water Fury Staff + Air Crush | 3.007 | 2.98 – 3.203 | 2.496 – 3.788 | 100.2 | 38% / 18% | 7,659 | 8.7 | 6.9 – 11.2 | 7,836 Air Rune, 1,959 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Water Fury Staff + Air Crush | 1.967 | 1.949 – 2.088 | 1.637 – 2.419 | 68.1 | 26% / 67% | 35,766 | 40.4 | 32.5 – 52.6 | 8,122 Air Rune, 2,030 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Water Fury Staff + Air Crush | 4.931 | 4.864 – 5.244 | 4.098 – 6.118 | 138.7 | 59% / 4% | 13,888 | 15.7 | 12.4 – 20.4 | 7,493 Air Rune, 1,873 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Water Fury Staff + Air Crush | 1.838 | 1.826 – 1.953 | 1.536 – 2.256 | 55.1 | 24% / 68% | 40,658 | 46 | 37 – 59.9 | 8,237 Air Rune, 2,059 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Water Fury Staff + Air Crush | 2.284 | 2.264 – 2.424 | 1.906 – 2.795 | 62.3 | 27% / 22% | 19,440 | 22 | 17.7 – 28.5 | 8,173 Air Rune, 2,043 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Water Fury Staff + Air Crush | 1.246 | 1.229 – 1.299 | 1.02 – 1.454 | 13.7 | 17% / 76% | 56,110 | 63.4 | 51.3 – 83.2 | 8,606 Air Rune, 2,151 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Water Fury Staff + Water Vortex | 1.688 | 1.68 – 1.783 | 1.398 – 2.011 | 28.7 | 21% / 75% | 61,528 | 69.6 | 56 – 91 | 7,413 Water Rune, 1,059 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Water Fury Staff + Air Crush | 4.973 | 4.905 – 5.329 | 4.156 – 6.527 | 159.8 | 56% / 42% | 21,016 | 23.8 | 18.6 – 30.9 | 7,305 Air Rune, 1,826 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Water Fury Staff + Air Crush | 2.033 | 2.021 – 2.157 | 1.701 – 2.451 | 50.8 | 26% / 72% | 63,247 | 71.5 | 57.5 – 93.3 | 8,275 Air Rune, 2,069 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Water Fury Staff + Air Crush | 0.656 | 0.697 – 0.791 | 0.568 – 2.038 | 23.6 | 24% / 7% | 66,756 | 75.5 | 59.7 – 98.4 | 8,517 Air Rune, 2,129 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Water Fury Staff + Air Crush | 2.466 | 2.444 – 2.616 | 2.053 – 3.01 | 63.4 | 29% / 22% | 10,967 | 12.4 | 10 – 16.1 | 8,163 Air Rune, 2,041 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Water Fury Staff + Air Crush | 4.053 | 4.557 – 6.232 | 3.658 – 8.265 | 101.3 | 78% / 4% | 13,606 | 15.4 | 11.4 – 19.5 | 7,826 Air Rune, 1,956 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Water Fury Staff + Air Crush | 1.771 | 1.762 – 1.877 | 1.466 – 2.113 | 41.9 | 22% / 69% | 39,401 | 44.5 | 35.8 – 58.3 | 8,354 Air Rune, 2,088 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Water Fury Staff + Air Crush | 5.854 | 5.767 – 6.223 | 4.865 – 7.112 | 138.7 | 69% / 42% | 22,074 | 25 | 19.8 – 32.3 | 7,494 Air Rune, 1,873 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Water Fury Staff + Air Crush | 1.426 | 1.513 – 1.736 | 1.247 – 4.73 | 45.8 | 51% / 46% | 35,200 | 39.8 | 29.9 – 51.8 | 8,320 Air Rune, 2,080 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Water Fury Staff + Air Crush | 1.317 | 1.311 – 1.394 | 1.09 – 1.578 | 28.2 | 16% / 76% | 69,926 | 79 | 63.6 – 103.4 | 8,476 Air Rune, 2,119 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Water Fury Staff + Air Crush | 1.466 | 1.551 – 1.753 | 1.276 – 4.861 | 35.7 | 49% / 49% | 27,677 | 31.3 | 23.9 – 40.7 | 8,410 Air Rune, 2,102 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Water Fury Staff + Air Crush | 4.324 | 4.277 – 4.567 | 3.591 – 5.279 | 108.1 | 49% / 48% | 25,740 | 29.1 | 23 – 37.5 | 7,765 Air Rune, 1,941 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Water Fury Staff + Air Crush | 1.36 | 1.443 – 1.643 | 1.183 – 4.445 | 37.1 | 47% / 51% | 46,352 | 52.4 | 40.1 – 68.2 | 8,397 Air Rune, 2,099 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Water Fury Staff + Air Crush | 5.547 | 5.47 – 5.811 | 4.594 – 6.535 | 76.8 | 6% / 56% | 34,648 | 39.2 | 31.3 – 51.1 | 8,044 Air Rune, 2,011 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Water Fury Staff + Air Crush | 1.563 | 1.554 – 1.65 | 1.294 – 1.863 | 31.3 | 19% / 72% | 71,371 | 80.7 | 64.9 – 105.8 | 8,449 Air Rune, 2,112 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Water Fury Staff + Air Crush | 0.787 | 0.784 – 0.842 | 0.653 – 0.959 | 25.3 | 1% / 74% | 96,281 | 108.8 | 87.7 – 142.4 | 8,502 Air Rune, 2,126 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Water Fury Staff + Air Crush | 4.128 | 4.081 – 4.345 | 3.414 – 4.927 | 80.8 | 45% / 54% | 34,132 | 38.6 | 30.8 – 50.3 | 8,009 Air Rune, 2,002 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Water Fury Staff + Air Crush | 1.914 | 1.906 – 2.035 | 1.597 – 2.304 | 43.1 | 2% / 49% | 42,142 | 47.6 | 38.3 – 62.4 | 8,344 Air Rune, 2,086 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Water Fury Staff + Air Crush | 0.734 | 0.78 – 0.88 | 0.637 – 2.446 | 18.9 | 26% / 26% | 26,014 | 29.4 | 23.3 – 38.3 | 8,559 Air Rune, 2,140 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Water Fury Staff + Water Vortex | 1.429 | 1.426 – 1.528 | 1.192 – 1.877 | 64.3 | 19% / 31% | 34,657 | 39.2 | 31.5 – 50.9 | 7,136 Water Rune, 1,019 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Water Fury Staff + Air Crush | 1.71 | 1.901 – 3.57 | 1.543 – 4.696 | 32.1 | 44% / 26% | 15,907 | 18 | 14 – 23.2 | 8,442 Air Rune, 2,110 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Water Fury Staff + Air Crush | 3.884 | 3.842 – 4.097 | 3.22 – 4.656 | 74.4 | 42% / 54% | 44,670 | 50.5 | 40.4 – 65.8 | 8,066 Air Rune, 2,016 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Water Fury Staff + Water Vortex | 1.193 | 1.183 – 1.25 | 0.979 – 1.401 | 14.5 | 15% / 8% | 98,412 | 111.3 | 90 – 146 | 7,523 Water Rune, 1,075 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Water Fury Staff + Air Crush | 1.914 | 1.908 – 2.026 | 1.585 – 2.297 | 33.8 | 22% / 29% | 20,121 | 22.8 | 18.3 – 29.9 | 8,427 Air Rune, 2,107 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Water Fury Staff + Air Crush | 0.922 | 0.918 – 0.976 | 0.763 – 1.098 | 17.3 | 11% / 75% | 97,102 | 109.8 | 88.8 – 144.1 | 8,573 Air Rune, 2,143 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Water Fury Staff + Air Crush | 1.648 | 1.744 – 1.964 | 1.435 – 5.79 | 38 | 61% / 54% | 46,821 | 52.9 | 40.1 – 68.8 | 8,389 Air Rune, 2,097 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Water Fury Staff + Water Vortex | 1.273 | 1.264 – 1.342 | 1.053 – 1.51 | 20.1 | 16% / 79% | 93,349 | 105.5 | 85.4 – 138.3 | 7,480 Water Rune, 1,069 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Water Fury Staff + Air Crush | 2.176 | 2.409 – 5.317 | 1.95 – 6.872 | 37.7 | 68% / 59% | 62,207 | 70.3 | 53.6 – 90.4 | 8,392 Air Rune, 2,098 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Water Fury Staff + Air Crush | 2.065 | 2.047 – 2.167 | 1.704 – 2.414 | 23.2 | 23% / 29% | 31,434 | 35.5 | 28.7 – 46.5 | 8,521 Air Rune, 2,130 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Water Fury Staff + Air Crush | 5.329 | 5.263 – 5.591 | 4.41 – 6.33 | 78.6 | 51% / 64% | 45,151 | 51 | 40.7 – 66.6 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Water Fury Staff + Air Crush | 0.987 | 1.099 – 2.262 | 0.883 – 2.963 | 16.1 | 29% / 8% | 76,936 | 87 | 69 – 112.9 | 8,584 Air Rune, 2,146 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Water Fury Staff + Air Crush | 3.208 | 3.542 – 4.962 | 2.875 – 6.431 | 57.7 | 57% / 59% | 53,448 | 60.4 | 46.5 – 78 | 8,214 Air Rune, 2,053 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Water Fury Staff + Water Vortex | 1.3 | 1.448 – 2.183 | 1.165 – 2.867 | 18.6 | 3% / 36% | 44,075 | 49.8 | 40 – 64.8 | 7,492 Water Rune, 1,070 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Water Fury Staff + Air Crush | 2.099 | 2.183 – 2.421 | 1.821 – 5.639 | 31 | 57% / 59% | 66,520 | 75.2 | 58.9 – 98.1 | 8,452 Air Rune, 2,113 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Water Fury Staff + Air Crush | 0.681 | 0.711 – 0.788 | 0.586 – 1.791 | 10 | 19% / 34% | 42,630 | 48.2 | 38.9 – 62.9 | 8,638 Air Rune, 2,160 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Water Fury Staff + Air Crush | 0.494 | 0.516 – 0.572 | 0.426 – 1.231 | 7.3 | 14% / 79% | 95,388 | 107.8 | 87 – 140.8 | 8,662 Air Rune, 2,166 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Water Fury Staff + Air Crush | 1.615 | 1.604 – 1.696 | 1.336 – 1.903 | 24.2 | 18% / 34% | 39,274 | 44.4 | 35.8 – 58.1 | 8,512 Air Rune, 2,128 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Water Fury Staff + Air Crush | 2.305 | 2.273 – 2.404 | 1.884 – 2.678 | 18.9 | 27% / 7% | 65,120 | 73.6 | 59.6 – 96.6 | 8,560 Air Rune, 2,140 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Water Fury Staff + Air Crush | 2.585 | 2.566 – 2.721 | 2.14 – 3.03 | 34.2 | 27% / 66% | 86,098 | 97.3 | 78.2 – 127.8 | 8,423 Air Rune, 2,106 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Water Fury Staff + Air Crush | 0.702 | 0.734 – 0.814 | 0.604 – 1.879 | 9.9 | 2% / 34% | 44,644 | 50.5 | 40.7 – 65.9 | 8,639 Air Rune, 2,160 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Water Fury Staff + Air Crush | 3.068 | 3.048 – 3.232 | 2.541 – 3.632 | 46 | 33% / 61% | 71,591 | 80.9 | 65 – 105.9 | 8,318 Air Rune, 2,080 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Water Fury Staff + Water Vortex | 0.873 | 0.863 – 0.914 | 0.715 – 1.025 | 9.2 | 11% / 83% | 129,827 | 146.8 | 118.5 – 191.8 | 7,564 Water Rune, 1,081 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Water Fury Staff + Air Crush | 0.934 | 0.922 – 0.978 | 0.765 – 1.095 | 12 | 10% / 82% | 131,662 | 148.8 | 120.3 – 194.4 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Water Fury Staff + Water Vortex | 0.231 | 0.256 – 1.328 | 0.205 – 1.76 | 3 | 20% / 84% | 128,530 | 145.3 | 117 – 188.8 | 7,613 Water Rune, 1,088 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Water Fury Staff + Air Crush | 0.925 | 0.913 – 0.968 | 0.757 – 1.085 | 11.2 | 1% / 83% | 125,515 | 141.9 | 114.7 – 185.3 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Water Fury Staff + Water Vortex | 1.014 | 1.001 – 1.062 | 0.831 – 1.189 | 12.5 | 13% / 82% | 132,200 | 149.5 | 120.8 – 195.2 | 7,539 Water Rune, 1,077 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Water Fury Staff + Air Crush | 2.172 | 2.153 – 2.279 | 1.794 – 2.538 | 24.8 | 23% / 68% | 83,199 | 94.1 | 75.8 – 123 | 8,507 Air Rune, 2,127 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Water Fury Staff + Air Crush | 1.476 | 1.459 – 1.544 | 1.213 – 1.728 | 16.6 | 17% / 39% | 44,588 | 50.4 | 40.8 – 66.2 | 8,580 Air Rune, 2,145 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Water Fury Staff + Air Crush | 2.11 | 2.092 – 2.213 | 1.74 – 2.467 | 22.1 | 23% / 69% | 103,673 | 117.2 | 94.6 – 153.5 | 8,531 Air Rune, 2,133 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Empowered | Water Fury Staff + Air Crush | 1.417 | 1.396 – 1.478 | 1.155 – 1.649 | 10.4 | 15% / 66% | 92,716 | 104.8 | 84.7 – 137.2 | 8,634 Air Rune, 2,159 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Water Fury Staff + Water Vortex | 1.011 | 1.115 – 4.561 | 0.903 – 5.944 | 11.7 | 59% / 71% | 87,609 | 99 | 76.8 – 127.4 | 7,546 Water Rune, 1,078 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Water Fury Staff + Air Crush | 4.328 | 4.287 – 4.541 | 3.586 – 5.047 | 46.9 | 47% / 64% | 80,732 | 91.3 | 73.3 – 119.4 | 8,310 Air Rune, 2,077 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Water Fury Staff + Air Crush | 1.389 | 1.371 – 1.454 | 1.14 – 1.628 | 14.2 | 16% / 4% | 50,960 | 57.6 | 46.6 – 75.6 | 8,601 Air Rune, 2,150 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Water Fury Staff + Air Crush | 4.123 | 4.077 – 4.315 | 3.392 – 4.796 | 39.9 | 45% / 69% | 93,285 | 105.5 | 84.7 – 138.1 | 8,372 Air Rune, 2,093 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Water Fury Staff + Air Crush | 1.335 | 1.318 – 1.398 | 1.094 – 1.565 | 12.3 | 16% / 42% | 53,232 | 60.2 | 48.6 – 78.9 | 8,618 Air Rune, 2,155 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Water Fury Staff + Air Crush | 3.842 | 3.808 – 4.043 | 3.181 – 4.503 | 38 | 37% / 69% | 118,543 | 134 | 107.6 – 175.7 | 8,389 Air Rune, 2,097 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Water Fury Staff + Air Crush | 1.267 | 1.249 – 1.322 | 1.032 – 1.473 | 9.1 | 15% / 43% | 55,934 | 63.2 | 51.1 – 82.7 | 8,646 Air Rune, 2,162 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Water Fury Staff + Water Vortex | 0.198 | 0.219 – 3.63 | 0.175 – 4.793 | 0.9 | 54% / 76% | 84,223 | 95.2 | 76.6 – 123.8 | 7,629 Water Rune, 1,090 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Water Fury Staff + Air Crush | 1.058 | 1.044 – 1.107 | 0.866 – 1.241 | 9.6 | 11% / 51% | 79,893 | 90.3 | 73 – 118.2 | 8,642 Air Rune, 2,160 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Water Fury Staff + Air Crush | 0.781 | 0.765 – 0.809 | 0.634 – 0.906 | 1.9 | 1% / 57% | 76,865 | 86.9 | 70.1 – 113.5 | 8,711 Air Rune, 2,178 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Water Fury Staff + Water Vortex | 0.64 | 0.629 – 0.666 | 0.52 – 0.743 | 4.4 | 8% / 86% | 160,497 | 181.4 | 146.4 – 236.5 | 7,602 Water Rune, 1,086 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Water Fury Staff + Air Crush | 0.595 | 0.588 – 0.623 | 0.487 – 0.699 | 6.7 | 8% / 84% | 162,080 | 183.2 | 147.9 – 239.2 | 8,668 Air Rune, 2,167 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Water Fury Staff + Air Crush | 0.426 | 0.445 – 0.492 | 0.368 – 1.061 | 4.1 | 1% / 54% | 92,789 | 104.9 | 84.5 – 137.2 | 8,691 Air Rune, 2,173 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Water Fury Staff + Air Crush | 0.794 | 0.783 – 0.829 | 0.646 – 0.924 | 6.2 | 9% / 52% | 120,955 | 136.8 | 110.3 – 178.8 | 8,672 Air Rune, 2,168 Decay Rune | 1.65 | Windy Plains |
| Baby Wurm | 79 | Empowered | Water Fury Staff + Air Crush | 0.236 | 0.261 – 4.134 | 0.209 – 5.456 | 1 | 52% / 75% | 145,382 | 164.4 | 132.2 – 213.8 | 8,719 Air Rune, 2,180 Decay Rune | 3.8 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Water Fury Staff + Water Vortex | 0.473 | 0.489 – 0.543 | 0.408 – 1.109 | 4.7 | 12% / 5% | 80,011 | 90.5 | 72.9 – 118.3 | 7,600 Water Rune, 1,086 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Water Fury Staff + Air Crush | 0.653 | 0.723 – 1.089 | 0.582 – 1.441 | 6.6 | 17% / 84% | 143,342 | 162.1 | 130.7 – 211.6 | 8,668 Air Rune, 2,167 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Water Fury Staff + Air Crush | 2.083 | 2.066 – 2.184 | 1.717 – 2.436 | 21.3 | 23% / 72% | 102,983 | 116.4 | 94.1 – 152.6 | 8,538 Air Rune, 2,134 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Water Fury Staff + Air Crush | 0.76 | 0.747 – 0.792 | 0.618 – 0.882 | 4.6 | 9% / 56% | 113,204 | 128 | 103.2 – 167.4 | 8,687 Air Rune, 2,172 Decay Rune | 0.67 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Water Fury Staff + Water Vortex | 0.495 | 0.487 – 0.516 | 0.402 – 0.575 | 3 | 7% / 86% | 172,064 | 194.5 | 156.9 – 253.3 | 7,613 Water Rune, 1,088 Decay Rune | 4.57 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Water Fury Staff + Air Crush | 3.167 | 3.122 – 3.302 | 2.588 – 3.678 | 19 | 32% / 87% | 173,042 | 195.6 | 158.3 – 254.9 | 8,558 Air Rune, 2,140 Decay Rune | 0.01 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Water Fury Staff + Air Crush | 0.512 | 0.567 – 1.059 | 0.456 – 1.401 | 5 | 16% / 83% | 179,295 | 202.7 | 163.3 – 264.4 | 8,683 Air Rune, 2,171 Decay Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Water Fury Staff + Air Crush | 0.491 | 0.508 – 0.564 | 0.423 – 0.945 | 3 | 9% / 57% | 49,445 | 55.9 | 45 – 73 | 8,701 Air Rune, 2,175 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Water Fury Staff + Air Crush | 0.627 | 0.618 – 0.654 | 0.51 – 0.73 | 4.5 | 8% / 87% | 211,397 | 239 | 192.8 – 311.6 | 8,687 Air Rune, 2,172 Decay Rune | 2.97 | Windy Plains |
| Elder Vampire | 82 | Empowered | Water Fury Staff + Air Crush | 1.958 | 1.933 – 2.042 | 1.602 – 2.285 | 14.7 | 22% / 73% | 160,458 | 181.4 | 146.7 – 238.1 | 8,597 Air Rune, 2,149 Decay Rune | 0.61 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Water Fury Staff + Air Crush | 0.764 | 0.844 – 4.131 | 0.679 – 5.407 | 5.5 | 5% / 76% | 124,044 | 140.2 | 111.4 – 181.5 | 8,678 Air Rune, 2,170 Decay Rune | 0.11 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Water Fury Staff + Air Crush | 2.616 | 2.575 – 2.727 | 2.138 – 3.038 | 16.8 | 3% / 76% | 147,230 | 166.4 | 134.7 – 218.5 | 8,578 Air Rune, 2,144 Decay Rune | 2.81 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Water Fury Staff + Air Crush | 0.79 | 0.898 – 1.642 | 0.726 – 2.201 | 2 | 26% / 78% | 155,238 | 175.5 | 141.2 – 229.2 | 8,710 Air Rune, 2,177 Decay Rune | 0.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Water Fury Staff + Air Crush | 0.427 | 0.44 – 0.483 | 0.368 – 0.679 | 1.4 | 8% / 65% | 140,111 | 158.4 | 127.6 – 206.9 | 8,715 Air Rune, 2,179 Decay Rune | 5.73 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Water Fury Staff + Air Crush | 0.531 | 0.55 – 0.612 | 0.458 – 1.281 | 5 | 12% / 51% | 103,083 | 116.5 | 93.9 – 152.5 | 8,683 Air Rune, 2,171 Decay Rune | 1.55 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Water Fury Staff + Air Crush | 0.598 | 0.589 – 0.624 | 0.486 – 0.696 | 3.9 | 7% / 59% | 152,328 | 172.2 | 138.9 – 225.2 | 8,693 Air Rune, 2,173 Decay Rune | 8.34 | Windy Plains |
| Black Dragon | 85 | Empowered | Water Fury Staff + Water Vortex | 0.48 | 0.472 – 0.5 | 0.39 – 0.557 | 2.9 | 7% / 87% | 201,454 | 227.8 | 183.7 – 296.6 | 7,614 Water Rune, 1,088 Decay Rune | 19.79 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Water Fury Staff + Air Crush | 0.5 | 0.493 – 0.522 | 0.406 – 0.581 | 2.9 | 7% / 87% | 240,056 | 271.4 | 218.8 – 353.4 | 8,701 Air Rune, 2,175 Decay Rune | 15.95 | Windy Plains |
| Blood Imp | 86 | Empowered | Water Fury Staff + Air Crush | 1.316 | 1.297 – 1.373 | 1.071 – 1.527 | 8 | 15% / 77% | 147,475 | 166.7 | 134.6 – 218 | 8,656 Air Rune, 2,164 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Water Fury Staff + Water Vortex | 0.72 | 0.709 – 0.751 | 0.585 – 0.838 | 4.2 | 9% / 59% | 128,296 | 145.1 | 117 – 189.7 | 7,604 Water Rune, 1,086 Decay Rune | 8.26 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Water Fury Staff + Water Vortex | 2.279 | 2.244 – 2.376 | 1.859 – 2.644 | 12.4 | 27% / 77% | 157,397 | 177.9 | 143.8 – 233.2 | 7,540 Water Rune, 1,077 Decay Rune | 5.59 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Water Fury Staff + Air Crush | 1.246 | 1.225 – 1.295 | 1.014 – 1.446 | 6.6 | 15% / 76% | 167,460 | 189.3 | 152.8 – 247.6 | 8,669 Air Rune, 2,167 Decay Rune | 3.43 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Water Fury Staff + Water Vortex | 0.43 | 0.422 – 0.448 | 0.349 – 0.499 | 2.2 | 6% / 88% | 209,236 | 236.6 | 190.7 – 307.9 | 7,619 Water Rune, 1,088 Decay Rune | 26.57 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Water Fury Staff + Air Crush | 1.183 | 1.163 – 1.231 | 0.962 – 1.373 | 5.5 | 14% / 77% | 172,550 | 195.1 | 157.4 – 255.2 | 8,679 Air Rune, 2,170 Decay Rune | 7.43 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Water Fury Staff + Air Crush | 1.499 | 1.472 – 1.556 | 1.22 – 1.737 | 8.6 | 18% / 74% | 175,895 | 198.9 | 160.6 – 260 | 8,651 Air Rune, 2,163 Decay Rune | 8.97 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Water Fury Staff + Air Crush | 0.382 | 0.374 – 0.396 | 0.31 – 0.443 | 1.8 | 6% / 87% | 223,581 | 252.8 | 203.8 – 328.9 | 8,712 Air Rune, 2,178 Decay Rune | 28.56 | Bloodlands |
| Blood Summoner | 90 | Empowered | Water Fury Staff + Air Crush | 0.645 | 0.635 – 0.673 | 0.524 – 0.749 | 3 | 9% / 61% | 148,397 | 167.8 | 135.3 – 219.3 | 8,701 Air Rune, 2,175 Decay Rune | 12.3 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Water Fury Staff + Air Crush | 0.465 | 0.458 – 0.485 | 0.378 – 0.54 | 2.6 | 7% / 85% | 211,284 | 238.9 | 192.6 – 311 | 8,704 Air Rune, 2,176 Decay Rune | 36.1 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Water Fury Staff + Water Vortex | 0.348 | 0.341 – 0.361 | 0.283 – 0.404 | 0.5 | 5% / 89% | 206,428 | 233.4 | 188.1 – 301.9 | 7,633 Water Rune, 1,090 Decay Rune | 27 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Water Fury Staff + Air Crush | 0.701 | 0.69 – 0.731 | 0.57 – 0.814 | 3.8 | 9% / 59% | 144,260 | 163.1 | 131.5 – 213.3 | 8,694 Air Rune, 2,174 Decay Rune | 17.57 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Water Fury Staff + Air Crush | 1.409 | 1.385 – 1.464 | 1.146 – 1.634 | 7.5 | 17% / 75% | 185,583 | 209.8 | 169.4 – 274.3 | 8,660 Air Rune, 2,165 Decay Rune | 13.63 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Water Fury Staff + Air Crush | 0.523 | 0.512 – 0.542 | 0.424 – 0.607 | 1.3 | 7% / 67% | 143,699 | 162.5 | 130.9 – 212.2 | 8,716 Air Rune, 2,179 Decay Rune | 5.21 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Water Fury Staff + Air Crush | 2.427 | 2.392 – 2.529 | 1.979 – 2.821 | 12.5 | 3% / 74% | 184,848 | 209 | 168.9 – 273.9 | 8,616 Air Rune, 2,154 Decay Rune | 14.77 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Water Fury Staff + Air Crush | 0.418 | 0.411 – 0.436 | 0.339 – 0.485 | 2.5 | 5% / 88% | 291,980 | 330.1 | 266.2 – 429.8 | 8,705 Air Rune, 2,176 Decay Rune | 76.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Water Fury Staff + Air Crush | 0 | 0 – 2.807 | 0 – 3.682 | — | 38% / 81% |  |  | 135.4 – 224.9 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Water Fury Staff + Air Crush | 0.28 | 0.31 – 1.714 | 0.248 – 2.269 | 1.5 | 25% / 79% | 165,866 | 187.5 | 150.8 – 244.8 | 8,714 Air Rune, 2,178 Decay Rune | 4.95 | Storm Valley |
| Storm Dragon | 92 | Empowered | Water Fury Staff + Air Crush | 0.385 | 0.377 – 0.399 | 0.312 – 0.447 | 0.8 | 6% / 88% | 197,929 | 223.8 | 180.3 – 291 | 8,720 Air Rune, 2,180 Decay Rune | 19.81 | Storm Valley |
| Storm Elemental | 92 | Empowered | Water Fury Staff + Air Crush | 0.558 | 0.55 – 0.582 | 0.453 – 0.648 | 3.2 | 7% / 64% | 118,442 | 133.9 | 108 – 175 | 8,699 Air Rune, 2,175 Decay Rune | 0.01 | Storm Valley |
| Storm Fang | 92 | Empowered | Water Fury Staff + Air Crush | 1.155 | 1.139 – 1.206 | 0.94 – 1.344 | 7 | 14% / 79% | 189,455 | 214.2 | 172.9 – 280.1 | 8,665 Air Rune, 2,166 Decay Rune | 4.93 | Storm Valley |
| Storm Lynx | 92 | Empowered | Water Fury Staff + Air Crush | 0.416 | 0.409 – 0.434 | 0.338 – 0.483 | 2.7 | 6% / 88% | 223,167 | 252.3 | 203.4 – 328.5 | 8,704 Air Rune, 2,176 Decay Rune | 18.98 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Water Fury Staff + Air Crush | 0.409 | 0.403 – 0.426 | 0.332 – 0.476 | 2.4 | 5% / 87% | 259,066 | 292.9 | 236.1 – 381.3 | 8,706 Air Rune, 2,177 Decay Rune | 68.77 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Water Fury Staff + Air Crush | 2.333 | 2.296 – 2.431 | 1.904 – 2.707 | 13.8 | 24% / 79% | 169,755 | 191.9 | 155.2 – 251.8 | 8,604 Air Rune, 2,151 Decay Rune | 27.65 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Water Fury Staff + Air Crush | 1.137 | 1.121 – 1.186 | 0.925 – 1.319 | 7.1 | 13% / 78% | 168,582 | 190.6 | 153.8 – 249.2 | 8,664 Air Rune, 2,166 Decay Rune | 2.69 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Water Fury Staff + Water Vortex | 0.142 | 0.157 – 0.784 | 0.126 – 1.042 | 1 | 13% / 88% | 199,609 | 225.7 | 181.5 – 293.5 | 7,628 Water Rune, 1,090 Decay Rune | 36.63 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Water Fury Staff + Water Vortex | 0.178 | 0.197 – 1.037 | 0.158 – 1.376 | 1.2 | 16% / 61% | 130,524 | 147.6 | 118.7 – 192.7 | 7,627 Water Rune, 1,090 Decay Rune | 16.09 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Water Fury Staff + Air Crush | 0.612 | 0.603 – 0.638 | 0.497 – 0.711 | 3.5 | 7% / 65% | 183,511 | 207.5 | 167.3 – 271.2 | 8,696 Air Rune, 2,174 Decay Rune | 42.24 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Water Fury Staff + Air Crush | 1.947 | 1.908 – 2.018 | 1.584 – 2.258 | 6.9 | 24% / 79% | 155,196 | 175.5 | 141.6 – 229.4 | 8,666 Air Rune, 2,166 Decay Rune | 4.93 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Water Fury Staff + Water Vortex | 0.41 | 0.454 – 3.299 | 0.364 – 4.344 | 2.8 | 47% / 78% | 157,752 | 178.3 | 143.2 – 231.5 | 7,615 Water Rune, 1,088 Decay Rune | 12.18 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Water Fury Staff + Water Vortex | 0.023 | 0.025 – 0.693 | 0.02 – 0.92 | 0.1 | 12% / 87% | 200,358 | 226.5 | 182.1 – 294.4 | 7,635 Water Rune, 1,091 Decay Rune | 39.16 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Water Fury Staff + Water Vortex | 0.066 | 0.073 – 0.981 | 0.059 – 1.296 | 0.4 | 15% / 62% | 107,533 | 121.6 | 97.7 – 158.8 | 7,633 Water Rune, 1,090 Decay Rune | 1.33 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Water Fury Staff + Air Crush | 1.066 | 1.045 – 1.107 | 0.866 – 1.236 | 3.9 | 13% / 78% | 198,094 | 224 | 180.6 – 292.9 | 8,693 Air Rune, 2,173 Decay Rune | 16.96 | Drowned Abyss |
| Drowned One | 95 | Empowered | Water Fury Staff + Air Crush | 0.577 | 0.566 – 0.6 | 0.469 – 0.669 | 2.5 | 8% / 64% | 172,568 | 195.1 | 157.3 – 254.9 | 8,705 Air Rune, 2,176 Decay Rune | 24.19 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Water Fury Staff + Air Crush | 0.338 | 0.331 – 0.351 | 0.274 – 0.392 | 1.4 | 5% / 87% | 198,885 | 224.8 | 181.2 – 292.5 | 8,715 Air Rune, 2,179 Decay Rune | 6.54 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Water Fury Staff + Air Crush | 0.573 | 0.561 – 0.594 | 0.465 – 0.664 | 2 | 8% / 65% | 151,952 | 171.8 | 138.5 – 224.3 | 8,710 Air Rune, 2,177 Decay Rune | 22.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Water Fury Staff + Air Crush | 0.415 | 0.406 – 0.429 | 0.337 – 0.48 | 0.2 | 6% / 71% | 101,342 | 114.6 | 92.3 – 149.7 | 8,726 Air Rune, 2,181 Decay Rune | 3.54 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Water Fury Wand + Air Crush | 0.813 | 0.79 – 0.96 | 0.595 – 3.736 | 522.7 | 92% / 4% | 10 | 0 | 0 – 0 | 4,983 Air Rune, 1,246 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Water Fury Wand + Air Crush | 0.794 | 0.768 – 0.931 | 0.584 – 3.069 | 510.5 | 91% / 6% | 70 | 0.1 | 0.1 – 0.1 | 5,115 Air Rune, 1,279 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Water Fury Wand + Air Crush | 0.798 | 0.773 – 0.938 | 0.587 – 3.883 | 513.3 | 9% / 2% | 14 | 0 | 0 – 0 | 5,085 Air Rune, 1,271 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Water Fury Wand + Air Crush | 1.51 | 1.456 – 1.755 | 1.125 – 3.982 | 485.4 | 91% / 6% | 45 | 0.1 | 0 – 0.1 | 5,389 Air Rune, 1,347 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Water Fury Wand + Air Crush | 1.454 | 1.409 – 1.683 | 1.093 – 3.239 | 467.3 | 88% / 8% | 138 | 0.2 | 0.1 – 0.2 | 5,586 Air Rune, 1,396 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Water Fury Wand + Air Crush | 1.815 | 1.755 – 2.1 | 1.364 – 4.038 | 466.8 | 89% / 7% | 62 | 0.1 | 0.1 – 0.1 | 5,591 Air Rune, 1,398 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Water Fury Wand + Air Crush | 2.002 | 1.934 – 2.286 | 1.525 – 3.723 | 428.9 | 85% / 3% | 77 | 0.1 | 0.1 – 0.1 | 6,003 Air Rune, 1,501 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Water Fury Wand + Air Crush | 1.794 | 1.733 – 2.072 | 1.353 – 4.414 | 461.4 | 85% / 1% | 206 | 0.2 | 0.2 – 0.3 | 5,650 Air Rune, 1,412 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Water Fury Wand + Air Crush | 2.356 | 2.276 – 2.687 | 1.795 – 4.093 | 432.8 | 86% / 1% | 132 | 0.1 | 0.1 – 0.2 | 5,960 Air Rune, 1,490 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Water Fury Wand + Water Vortex | 1.815 | 1.77 – 2.07 | 1.408 – 3.053 | 388.9 | 73% / 2% | 1,303 | 1.5 | 1.1 – 2 | 5,633 Water Rune, 805 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Water Fury Wand + Air Crush | 3.418 | 3.339 – 3.736 | 2.77 – 4.662 | 274.7 | 81% / 15% | 414 | 0.5 | 0.4 – 0.6 | 7,680 Air Rune, 1,920 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Water Fury Wand + Air Crush | 2.567 | 2.47 – 2.917 | 1.975 – 4.269 | 412.6 | 87% / 12% | 296 | 0.3 | 0.2 – 0.5 | 6,180 Air Rune, 1,545 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Water Fury Wand + Air Crush | 2.012 | 1.956 – 2.282 | 1.573 – 3.524 | 369.5 | 73% / 6% | 318 | 0.4 | 0.3 – 0.5 | 6,649 Air Rune, 1,662 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Water Fury Wand + Water Vortex | 2.642 | 2.584 – 2.885 | 2.15 – 3.707 | 261.3 | 65% / 7% | 888 | 1 | 0.8 – 1.3 | 6,847 Water Rune, 978 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Water Fury Wand + Air Crush | 1.815 | 1.786 – 1.973 | 1.493 – 2.646 | 233.3 | 5% / 42% | 10,722 | 12.1 | 9.5 – 15.9 | 8,129 Air Rune, 2,032 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Water Fury Wand + Air Crush | 1.578 | 1.564 – 1.702 | 1.314 – 2.163 | 144.9 | 36% / 35% | 15,506 | 17.5 | 13.9 – 22.7 | 9,090 Air Rune, 2,273 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Water Fury Wand + Air Crush | 3.647 | 3.558 – 4.022 | 2.949 – 5.049 | 312.6 | 86% / 19% | 1,540 | 1.7 | 1.4 – 2.4 | 7,267 Air Rune, 1,817 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Water Fury Wand + Air Crush | 2.829 | 2.75 – 3.202 | 2.223 – 4.315 | 363.8 | 81% / 22% | 3,257 | 3.7 | 2.8 – 5.1 | 6,711 Air Rune, 1,678 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Water Fury Wand + Water Vortex | 2.208 | 2.179 – 2.332 | 1.827 – 2.655 | 94.6 | 42% / 12% | 2,751 | 3.1 | 2.5 – 4 | 8,433 Water Rune, 1,205 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Water Fury Wand + Air Crush | 1.352 | 1.339 – 1.44 | 1.122 – 1.689 | 91.5 | 27% / 49% | 27,645 | 31.2 | 24.8 – 40.4 | 9,672 Air Rune, 2,418 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Water Fury Wand + Air Crush | 2.204 | 2.174 – 2.364 | 1.842 – 2.915 | 157.4 | 44% / 11% | 2,851 | 3.2 | 2.5 – 4.2 | 8,955 Air Rune, 2,239 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Water Fury Wand + Air Crush | 2.022 | 1.993 – 2.183 | 1.681 – 2.799 | 185.7 | 44% / 11% | 3,404 | 3.9 | 3 – 5 | 8,647 Air Rune, 2,162 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Water Fury Wand + Air Crush | 1.132 | 1.129 – 1.222 | 0.943 – 1.59 | 121.2 | 27% / 54% | 20,917 | 23.6 | 18.7 – 30.6 | 9,348 Air Rune, 2,337 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Water Fury Wand + Air Crush | 1.418 | 1.403 – 1.5 | 1.174 – 1.726 | 79.3 | 26% / 62% | 43,576 | 49.3 | 39.3 – 64.3 | 9,804 Air Rune, 2,451 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Water Fury Wand + Air Crush | 1.374 | 1.36 – 1.452 | 1.141 – 1.681 | 73.6 | 26% / 59% | 29,402 | 33.2 | 26.6 – 43.3 | 9,866 Air Rune, 2,466 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Water Fury Wand + Air Crush | 1.923 | 1.9 – 2.074 | 1.604 – 2.661 | 176.6 | 37% / 14% | 4,849 | 5.5 | 4.3 – 7.2 | 8,746 Air Rune, 2,187 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Water Fury Wand + Air Crush | 3.946 | 3.869 – 4.231 | 3.273 – 4.934 | 202.9 | 73% / 31% | 8,024 | 9.1 | 7.2 – 11.9 | 8,460 Air Rune, 2,115 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Water Fury Wand + Air Crush | 1.268 | 1.422 – 2.336 | 1.143 – 3.109 | 65.2 | 49% / 63% | 18,395 | 20.8 | 15.7 – 26.6 | 9,958 Air Rune, 2,489 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Water Fury Wand + Air Crush | 3.805 | 3.735 – 4.068 | 3.167 – 4.711 | 181.2 | 68% / 36% | 18,592 | 21 | 16.6 – 27.4 | 8,697 Air Rune, 2,174 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Water Fury Wand + Air Crush | 3.051 | 3.005 – 3.249 | 2.549 – 3.827 | 170.6 | 55% / 33% | 12,047 | 13.6 | 10.6 – 17.8 | 8,812 Air Rune, 2,203 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Water Fury Wand + Air Crush | 2.517 | 2.493 – 2.658 | 2.09 – 3.087 | 107.9 | 41% / 32% | 14,121 | 16 | 12.6 – 20.6 | 9,494 Air Rune, 2,373 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Water Fury Wand + Water Vortex | 0.603 | 0.638 – 0.715 | 0.523 – 1.922 | 25.9 | 3% / 17% | 8,075 | 9.1 | 7.2 – 11.9 | 9,087 Water Rune, 1,298 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Water Fury Wand + Air Crush | 1.322 | 1.314 – 1.402 | 1.101 – 1.584 | 53.1 | 24% / 66% | 51,508 | 58.2 | 46.8 – 75.9 | 10,089 Air Rune, 2,522 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Water Fury Wand + Air Crush | 3.701 | 3.639 – 3.933 | 3.095 – 4.54 | 158.6 | 64% / 4% | 20,386 | 23.1 | 18.1 – 30 | 8,942 Air Rune, 2,235 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Water Fury Wand + Air Crush | 1.642 | 1.625 – 1.735 | 1.362 – 2.009 | 78.2 | 28% / 17% | 7,563 | 8.6 | 6.8 – 11.2 | 9,816 Air Rune, 2,454 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Water Fury Wand + Air Crush | 1.254 | 1.243 – 1.33 | 1.044 – 1.523 | 62 | 23% / 66% | 35,440 | 40.1 | 32.2 – 52 | 9,992 Air Rune, 2,498 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Water Fury Wand + Air Crush | 3.965 | 3.891 – 4.213 | 3.315 – 4.824 | 159.3 | 68% / 38% | 13,052 | 14.8 | 11.6 – 19.2 | 8,934 Air Rune, 2,234 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Water Fury Wand + Air Crush | 1.225 | 1.216 – 1.292 | 1.018 – 1.449 | 52.5 | 22% / 67% | 40,176 | 45.4 | 36.5 – 59.2 | 10,096 Air Rune, 2,524 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Water Fury Wand + Air Crush | 1.223 | 1.216 – 1.3 | 1.022 – 1.473 | 47.6 | 2% / 22% | 19,027 | 21.5 | 17.3 – 28.1 | 10,149 Air Rune, 2,537 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Water Fury Wand + Air Crush | 0.758 | 0.749 – 0.794 | 0.621 – 0.888 | 11.9 | 15% / 75% | 55,677 | 63 | 50.9 – 82.5 | 10,537 Air Rune, 2,634 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Water Fury Wand + Water Vortex | 0.904 | 0.896 – 0.949 | 0.747 – 1.057 | 21.9 | 16% / 74% | 61,346 | 69.3 | 56 – 90.8 | 9,125 Water Rune, 1,304 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Water Fury Wand + Air Crush | 4.11 | 4.032 – 4.408 | 3.418 – 5.177 | 188.7 | 66% / 41% | 19,535 | 22.1 | 17.4 – 28.8 | 8,615 Air Rune, 2,154 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Water Fury Wand + Air Crush | 1.082 | 1.078 – 1.149 | 0.902 – 1.3 | 38.6 | 2% / 71% | 63,322 | 71.6 | 57.5 – 93.8 | 10,246 Air Rune, 2,562 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Water Fury Wand + Air Crush | 0.471 | 0.499 – 0.559 | 0.408 – 1.279 | 24.2 | 22% / 69% | 65,807 | 74.4 | 59.1 – 97.1 | 10,403 Air Rune, 2,601 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Water Fury Wand + Air Crush | 1.298 | 1.291 – 1.379 | 1.085 – 1.562 | 47.7 | 21% / 21% | 10,747 | 12.2 | 9.8 – 15.9 | 10,148 Air Rune, 2,537 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Water Fury Wand + Air Crush | 1.981 | 2.217 – 3.722 | 1.786 – 4.952 | 70.8 | 64% / 39% | 13,564 | 15.3 | 11.4 – 19.6 | 9,897 Air Rune, 2,474 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Water Fury Wand + Air Crush | 1.101 | 1.097 – 1.167 | 0.911 – 1.32 | 37.2 | 2% / 68% | 39,037 | 44.1 | 35.4 – 57.9 | 10,262 Air Rune, 2,565 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Water Fury Wand + Air Crush | 2.817 | 2.776 – 2.947 | 2.321 – 3.339 | 95.3 | 44% / 4% | 22,360 | 25.3 | 20 – 32.6 | 9,630 Air Rune, 2,408 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Water Fury Wand + Air Crush | 1.399 | 1.468 – 1.667 | 1.216 – 4.011 | 64.2 | 63% / 44% | 33,246 | 37.6 | 27.9 – 48.4 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Water Fury Wand + Air Crush | 0.833 | 0.828 – 0.879 | 0.689 – 0.99 | 25.5 | 15% / 75% | 69,466 | 78.5 | 63.2 – 102.7 | 10,390 Air Rune, 2,597 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Water Fury Wand + Air Crush | 1.449 | 1.528 – 1.714 | 1.266 – 4.114 | 50.4 | 62% / 48% | 26,298 | 29.7 | 22.6 – 38.8 | 10,119 Air Rune, 2,530 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Water Fury Wand + Air Crush | 3.735 | 3.678 – 3.95 | 3.098 – 4.508 | 133.4 | 62% / 46% | 24,083 | 27.2 | 21.5 – 35.3 | 9,216 Air Rune, 2,304 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Water Fury Wand + Air Crush | 1.386 | 1.461 – 1.642 | 1.209 – 3.921 | 54 | 6% / 5% | 44,057 | 49.8 | 37.7 – 64.8 | 10,080 Air Rune, 2,520 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Water Fury Wand + Air Crush | 2.066 | 2.047 – 2.175 | 1.711 – 2.426 | 40.9 | 31% / 55% | 35,100 | 39.7 | 31.9 – 52 | 10,222 Air Rune, 2,556 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Water Fury Wand + Air Crush | 0.975 | 0.97 – 1.028 | 0.807 – 1.158 | 27.9 | 17% / 71% | 70,778 | 80 | 64.4 – 104.7 | 10,364 Air Rune, 2,591 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Water Fury Wand + Air Crush | 0.497 | 0.495 – 0.531 | 0.412 – 0.602 | 22.8 | 9% / 73% | 95,523 | 108 | 87.1 – 141.4 | 10,419 Air Rune, 2,605 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Water Fury Wand + Air Crush | 3.749 | 3.672 – 3.927 | 3.107 – 4.425 | 104.8 | 59% / 52% | 32,265 | 36.5 | 28.8 – 47 | 9,527 Air Rune, 2,382 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Water Fury Wand + Air Crush | 0.613 | 0.609 – 0.646 | 0.507 – 0.727 | 19.7 | 9% / 47% | 41,661 | 47.1 | 38.1 – 61.8 | 10,452 Air Rune, 2,613 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Water Fury Wand + Air Crush | 0.435 | 0.459 – 0.508 | 0.376 – 1.284 | 16 | 19% / 25% | 25,138 | 28.4 | 22.7 – 37.1 | 10,493 Air Rune, 2,623 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Water Fury Wand + Water Vortex | 0.767 | 0.765 – 0.817 | 0.642 – 0.968 | 49.3 | 14% / 3% | 33,937 | 38.4 | 30.8 – 50.1 | 8,864 Water Rune, 1,266 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Water Fury Wand + Air Crush | 0.645 | 0.719 – 1.9 | 0.578 – 2.474 | 17.3 | 32% / 25% | 15,563 | 17.6 | 13.8 – 22.7 | 10,479 Air Rune, 2,620 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Water Fury Wand + Air Crush | 3.543 | 3.491 – 3.723 | 2.922 – 4.219 | 96.9 | 56% / 52% | 42,292 | 47.8 | 37.9 – 61.6 | 9,613 Air Rune, 2,403 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Water Fury Wand + Water Vortex | 0.627 | 0.619 – 0.656 | 0.514 – 0.736 | 10.9 | 11% / 79% | 98,095 | 110.9 | 89.6 – 145.2 | 9,230 Water Rune, 1,318 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Water Fury Wand + Air Crush | 1.035 | 1.025 – 1.087 | 0.854 – 1.209 | 26.1 | 16% / 28% | 19,542 | 22.1 | 17.8 – 28.9 | 10,383 Air Rune, 2,596 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Water Fury Wand + Air Crush | 0.58 | 0.576 – 0.61 | 0.479 – 0.684 | 15.5 | 1% / 74% | 96,286 | 108.9 | 88 – 143 | 10,498 Air Rune, 2,624 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Water Fury Wand + Air Crush | 0.719 | 0.755 – 0.838 | 0.622 – 2.304 | 23.7 | 32% / 52% | 46,159 | 52.2 | 41.1 – 68.1 | 10,409 Air Rune, 2,602 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Water Fury Wand + Water Vortex | 0.688 | 0.679 – 0.72 | 0.565 – 0.805 | 15.5 | 12% / 79% | 93,114 | 105.3 | 85.1 – 138.3 | 9,186 Water Rune, 1,312 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Water Fury Wand + Air Crush | 0.667 | 0.741 – 2.463 | 0.597 – 3.182 | 16.5 | 44% / 57% | 62,132 | 70.2 | 54.3 – 90.5 | 10,487 Air Rune, 2,622 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Water Fury Wand + Air Crush | 1.057 | 1.045 – 1.106 | 0.869 – 1.238 | 17 | 17% / 28% | 30,481 | 34.5 | 27.9 – 45.2 | 10,482 Air Rune, 2,620 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Water Fury Wand + Air Crush | 1.85 | 1.834 – 1.947 | 1.532 – 2.182 | 39 | 24% / 63% | 46,286 | 52.3 | 42 – 68.6 | 10,243 Air Rune, 2,561 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Water Fury Wand + Air Crush | 0.367 | 0.408 – 1.2 | 0.327 – 1.576 | 8.6 | 22% / 8% | 77,011 | 87.1 | 69.6 – 113 | 10,573 Air Rune, 2,643 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Water Fury Wand + Air Crush | 2.101 | 2.323 – 3.888 | 1.883 – 5.016 | 54 | 65% / 57% | 52,418 | 59.3 | 45.2 – 76.3 | 10,079 Air Rune, 2,520 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Water Fury Wand + Water Vortex | 0.537 | 0.593 – 1.137 | 0.479 – 1.497 | 11 | 22% / 35% | 42,798 | 48.4 | 39.1 – 63 | 9,229 Water Rune, 1,318 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Water Fury Wand + Air Crush | 0.842 | 0.879 – 0.971 | 0.726 – 2.05 | 17.8 | 28% / 58% | 65,893 | 74.5 | 59.7 – 97.2 | 10,474 Air Rune, 2,618 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Water Fury Wand + Air Crush | 0.396 | 0.413 – 0.457 | 0.341 – 0.93 | 8.3 | 14% / 32% | 41,142 | 46.5 | 37.5 – 60.7 | 10,576 Air Rune, 2,644 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Water Fury Wand + Air Crush | 0.348 | 0.361 – 0.401 | 0.3 – 0.78 | 7.3 | 13% / 79% | 94,674 | 107 | 86.3 – 139.9 | 10,587 Air Rune, 2,647 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Water Fury Wand + Air Crush | 0.835 | 0.828 – 0.876 | 0.69 – 0.978 | 17.9 | 14% / 33% | 38,088 | 43.1 | 34.8 – 56.5 | 10,472 Air Rune, 2,618 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Water Fury Wand + Air Crush | 2.288 | 2.256 – 2.376 | 1.867 – 2.648 | 26.8 | 39% / 69% | 63,725 | 72 | 58 – 94.2 | 10,376 Air Rune, 2,594 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Water Fury Wand + Air Crush | 2.564 | 2.541 – 2.693 | 2.126 – 3.002 | 48.5 | 39% / 65% | 83,431 | 94.3 | 75.8 – 123.2 | 10,139 Air Rune, 2,535 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Water Fury Wand + Air Crush | 0.406 | 0.421 – 0.468 | 0.35 – 0.974 | 8.2 | 14% / 33% | 43,088 | 48.7 | 39.3 – 63.6 | 10,578 Air Rune, 2,644 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Water Fury Wand + Air Crush | 2.999 | 2.966 – 3.136 | 2.491 – 3.5 | 64.3 | 46% / 6% | 68,755 | 77.7 | 62.5 – 100.9 | 9,968 Air Rune, 2,492 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Water Fury Wand + Water Vortex | 0.461 | 0.454 – 0.48 | 0.375 – 0.536 | 7 | 8% / 83% | 129,464 | 146.4 | 118.1 – 191.1 | 9,267 Water Rune, 1,324 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Water Fury Wand + Air Crush | 0.58 | 0.573 – 0.607 | 0.475 – 0.681 | 10.7 | 9% / 82% | 131,077 | 148.2 | 119.7 – 193.6 | 10,551 Air Rune, 2,638 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Water Fury Wand + Water Vortex | 0.041 | 0.045 – 0.689 | 0.036 – 0.916 | 0.8 | 15% / 83% | 128,192 | 144.9 | 116.5 – 188.3 | 9,326 Water Rune, 1,332 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Water Fury Wand + Air Crush | 0.574 | 0.566 – 0.601 | 0.47 – 0.674 | 10 | 9% / 82% | 124,978 | 141.3 | 114.1 – 184.6 | 10,558 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Water Fury Wand + Water Vortex | 0.537 | 0.529 – 0.56 | 0.438 – 0.625 | 9.5 | 1% / 81% | 131,831 | 149 | 120.4 – 194.9 | 9,243 Water Rune, 1,320 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Water Fury Wand + Air Crush | 2.199 | 2.172 – 2.294 | 1.813 – 2.555 | 35.8 | 34% / 67% | 80,990 | 91.6 | 73.5 – 120.2 | 10,278 Air Rune, 2,569 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Water Fury Wand + Air Crush | 0.759 | 0.748 – 0.791 | 0.619 – 0.884 | 12.2 | 12% / 37% | 43,153 | 48.8 | 39.4 – 63.9 | 10,534 Air Rune, 2,634 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Water Fury Wand + Air Crush | 2.135 | 2.111 – 2.234 | 1.758 – 2.485 | 31.9 | 33% / 68% | 101,143 | 114.3 | 91.9 – 149.9 | 10,320 Air Rune, 2,580 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Water Fury Wand + Air Crush | 1.485 | 1.461 – 1.548 | 1.213 – 1.724 | 15.7 | 23% / 65% | 90,678 | 102.5 | 82.9 – 134.7 | 10,496 Air Rune, 2,624 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Water Fury Wand + Water Vortex | 0.154 | 0.17 – 1.7 | 0.136 – 2.235 | 2.5 | 32% / 7% | 87,330 | 98.7 | 78.4 – 127.5 | 9,309 Water Rune, 1,330 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Water Fury Wand + Air Crush | 1.479 | 1.461 – 1.542 | 1.212 – 1.724 | 22.9 | 22% / 63% | 81,338 | 92 | 74.2 – 120.4 | 10,418 Air Rune, 2,604 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Water Fury Wand + Air Crush | 0.706 | 0.697 – 0.736 | 0.577 – 0.823 | 10.3 | 12% / 39% | 49,293 | 55.7 | 45 – 72.9 | 10,554 Air Rune, 2,639 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Water Fury Wand + Air Crush | 1.386 | 1.368 – 1.447 | 1.134 – 1.614 | 19.2 | 21% / 68% | 94,000 | 106.3 | 86 – 139.4 | 10,458 Air Rune, 2,615 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Water Fury Wand + Air Crush | 0.678 | 0.669 – 0.708 | 0.553 – 0.791 | 8.9 | 11% / 4% | 51,463 | 58.2 | 47 – 76.1 | 10,570 Air Rune, 2,642 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Water Fury Wand + Air Crush | 1.266 | 1.249 – 1.323 | 1.041 – 1.478 | 17.9 | 17% / 68% | 119,384 | 135 | 109.2 – 177.1 | 10,472 Air Rune, 2,618 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Water Fury Wand + Air Crush | 0.635 | 0.625 – 0.662 | 0.516 – 0.738 | 6.5 | 11% / 41% | 54,032 | 61.1 | 49.3 – 79.9 | 10,596 Air Rune, 2,649 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Water Fury Wand + Water Vortex | 0 | 0 – 1.238 | 0 – 1.625 | — | 27% / 75% |  |  | 72.5 – 120.1 | 0 Water Rune, 0 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Water Fury Wand + Air Crush | 0.534 | 0.527 – 0.559 | 0.437 – 0.627 | 6.9 | 8% / 5% | 77,559 | 87.7 | 70.8 – 114.7 | 10,591 Air Rune, 2,648 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Water Fury Wand + Air Crush | 0.383 | 0.375 – 0.397 | 0.311 – 0.444 | 1.3 | 8% / 56% | 74,993 | 84.8 | 68.3 – 110.7 | 10,652 Air Rune, 2,663 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Water Fury Wand + Water Vortex | 0.326 | 0.321 – 0.34 | 0.265 – 0.378 | 3.2 | 6% / 85% | 160,065 | 181 | 145.9 – 235.7 | 9,303 Water Rune, 1,329 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Water Fury Wand + Air Crush | 0.379 | 0.374 – 0.395 | 0.308 – 0.441 | 6.1 | 7% / 84% | 161,397 | 182.5 | 147.2 – 238.2 | 10,600 Air Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Focused | Water Fury Wand + Air Crush | 0.245 | 0.253 – 0.282 | 0.211 – 0.544 | 3.4 | 7% / 52% | 90,150 | 101.9 | 82.1 – 133.2 | 10,630 Air Rune, 2,658 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Focused | Water Fury Wand + Air Crush | 0.399 | 0.393 – 0.416 | 0.325 – 0.463 | 4.5 | 7% / 5% | 117,399 | 132.7 | 107.1 – 173.6 | 10,618 Air Rune, 2,654 Decay Rune | 1.6 | Windy Plains |
| Baby Wurm | 79 | Focused | Water Fury Wand + Air Crush | 0 | 0 – 1.402 | 0 – 1.848 | — | 26% / 74% |  |  | 125.1 – 207.2 | 0 Air Rune, 0 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Water Fury Wand + Water Vortex | 0.267 | 0.276 – 0.308 | 0.231 – 0.559 | 3.8 | 9% / 49% | 77,421 | 87.5 | 70.5 – 114.5 | 9,297 Water Rune, 1,328 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Focused | Water Fury Wand + Air Crush | 0.324 | 0.358 – 0.664 | 0.288 – 0.879 | 4.7 | 15% / 84% | 142,959 | 161.6 | 130.2 – 210.8 | 10,616 Air Rune, 2,654 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Water Fury Wand + Air Crush | 2.087 | 2.063 – 2.179 | 1.719 – 2.431 | 30.5 | 33% / 71% | 100,756 | 113.9 | 91.6 – 149.2 | 10,335 Air Rune, 2,584 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Water Fury Wand + Air Crush | 0.381 | 0.374 – 0.397 | 0.309 – 0.442 | 3.3 | 7% / 55% | 110,425 | 124.8 | 100.7 – 163.2 | 10,631 Air Rune, 2,658 Decay Rune | 0.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Water Fury Wand + Water Vortex | 0.3 | 0.296 – 0.313 | 0.244 – 0.35 | 2.6 | 6% / 85% | 171,455 | 193.8 | 156.3 – 252.4 | 9,309 Water Rune, 1,330 Decay Rune | 4.56 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Water Fury Wand + Air Crush | 1.002 | 0.985 – 1.04 | 0.816 – 1.161 | 8.6 | 14% / 87% | 174,318 | 197.1 | 159.1 – 256.7 | 10,573 Air Rune, 2,643 Decay Rune | 0.01 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Water Fury Wand + Air Crush | 0.229 | 0.253 – 0.655 | 0.203 – 0.867 | 3.2 | 15% / 83% | 178,713 | 202 | 162.7 – 263.4 | 10,632 Air Rune, 2,658 Decay Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Water Fury Wand + Air Crush | 0.271 | 0.281 – 0.311 | 0.234 – 0.473 | 2.3 | 7% / 56% | 48,250 | 54.5 | 43.9 – 71.3 | 10,641 Air Rune, 2,660 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Water Fury Wand + Air Crush | 0.324 | 0.319 – 0.338 | 0.263 – 0.376 | 3.3 | 6% / 87% | 210,928 | 238.5 | 192.3 – 310.6 | 10,630 Air Rune, 2,658 Decay Rune | 2.96 | Windy Plains |
| Elder Vampire | 82 | Focused | Water Fury Wand + Air Crush | 1.935 | 1.908 – 2.017 | 1.58 – 2.252 | 20.7 | 32% / 72% | 157,633 | 178.2 | 144.1 – 233.6 | 10,441 Air Rune, 2,610 Decay Rune | 0.6 | Dreary Barrens |
| Scar Golem | 82 | Focused | Water Fury Wand + Air Crush | 0.089 | 0.099 – 1.421 | 0.079 – 1.88 | 0.9 | 24% / 75% | 123,449 | 139.6 | 112.2 – 181.6 | 10,657 Air Rune, 2,664 Decay Rune | 0.11 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Water Fury Wand + Air Crush | 0.817 | 0.806 – 0.852 | 0.665 – 0.948 | 7.5 | 14% / 75% | 147,271 | 166.5 | 134.4 – 217.7 | 10,585 Air Rune, 2,646 Decay Rune | 2.81 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Water Fury Wand + Air Crush | 0.54 | 0.603 – 1.642 | 0.49 – 2.149 | 1.9 | 37% / 77% | 153,976 | 174.1 | 140.1 – 227.3 | 10,646 Air Rune, 2,661 Decay Rune | 0.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Water Fury Wand + Air Crush | 0.228 | 0.234 – 0.253 | 0.196 – 0.335 | 1.1 | 6% / 64% | 137,713 | 155.7 | 125.5 – 203.3 | 10,655 Air Rune, 2,664 Decay Rune | 5.64 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Water Fury Wand + Air Crush | 0.299 | 0.31 – 0.345 | 0.259 – 0.643 | 4 | 9% / 5% | 99,883 | 112.9 | 90.9 – 147.7 | 10,623 Air Rune, 2,656 Decay Rune | 1.5 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Water Fury Wand + Air Crush | 0.303 | 0.298 – 0.315 | 0.246 – 0.351 | 2.8 | 5% / 57% | 148,950 | 168.4 | 135.8 – 220 | 10,636 Air Rune, 2,659 Decay Rune | 8.16 | Windy Plains |
| Black Dragon | 85 | Focused | Water Fury Wand + Water Vortex | 0.245 | 0.241 – 0.255 | 0.199 – 0.284 | 2.1 | 5% / 87% | 200,983 | 227.2 | 183.2 – 295.7 | 9,313 Water Rune, 1,330 Decay Rune | 19.74 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Water Fury Wand + Air Crush | 0.309 | 0.303 – 0.32 | 0.251 – 0.359 | 2.6 | 6% / 86% | 239,289 | 270.5 | 218.1 – 352.2 | 10,638 Air Rune, 2,660 Decay Rune | 15.9 | Windy Plains |
| Blood Imp | 86 | Focused | Water Fury Wand + Air Crush | 1.339 | 1.316 – 1.392 | 1.092 – 1.551 | 11.6 | 23% / 76% | 145,621 | 164.6 | 133.1 – 215.7 | 10,540 Air Rune, 2,635 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Water Fury Wand + Water Vortex | 0.357 | 0.35 – 0.372 | 0.29 – 0.414 | 3 | 7% / 57% | 125,457 | 141.8 | 114.4 – 185.4 | 9,305 Water Rune, 1,329 Decay Rune | 8.08 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Water Fury Wand + Water Vortex | 0.706 | 0.693 – 0.734 | 0.574 – 0.819 | 5.5 | 12% / 77% | 157,179 | 177.7 | 143.4 – 232.4 | 9,281 Water Rune, 1,326 Decay Rune | 5.58 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Water Fury Wand + Air Crush | 1.246 | 1.228 – 1.3 | 1.015 – 1.449 | 9.4 | 22% / 76% | 165,463 | 187.1 | 151.1 – 244.7 | 10,564 Air Rune, 2,641 Decay Rune | 3.38 | Bloodlands |
| Emerald Dragon | 88 | Focused | Water Fury Wand + Water Vortex | 0.219 | 0.215 – 0.227 | 0.178 – 0.254 | 1.6 | 5% / 88% | 208,748 | 236 | 190.2 – 307.1 | 9,318 Water Rune, 1,331 Decay Rune | 26.51 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Water Fury Wand + Air Crush | 1.197 | 1.177 – 1.243 | 0.974 – 1.389 | 7.9 | 22% / 76% | 170,613 | 192.9 | 155.7 – 252.2 | 10,581 Air Rune, 2,645 Decay Rune | 7.34 | Bloodlands |
| Drowned Crewman | 89 | Focused | Water Fury Wand + Air Crush | 1.477 | 1.452 – 1.536 | 1.204 – 1.711 | 12.1 | 26% / 74% | 173,453 | 196.1 | 158.5 – 257 | 10,535 Air Rune, 2,634 Decay Rune | 8.85 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Water Fury Wand + Air Crush | 0.231 | 0.226 – 0.24 | 0.188 – 0.268 | 1.5 | 5% / 87% | 222,920 | 252 | 203.2 – 327.9 | 10,650 Air Rune, 2,662 Decay Rune | 28.47 | Bloodlands |
| Blood Summoner | 90 | Focused | Water Fury Wand + Air Crush | 0.32 | 0.314 – 0.332 | 0.26 – 0.372 | 2.1 | 6% / 6% | 145,443 | 164.4 | 132.6 – 214.8 | 10,644 Air Rune, 2,661 Decay Rune | 12.06 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Water Fury Wand + Air Crush | 0.285 | 0.281 – 0.297 | 0.232 – 0.331 | 2.3 | 6% / 85% | 210,460 | 237.9 | 191.8 – 310.6 | 10,642 Air Rune, 2,660 Decay Rune | 35.96 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Water Fury Wand + Water Vortex | 0.175 | 0.171 – 0.181 | 0.142 – 0.203 | 0.3 | 4% / 89% | 205,981 | 232.9 | 187.7 – 301.9 | 9,330 Water Rune, 1,333 Decay Rune | 26.94 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Water Fury Wand + Air Crush | 0.354 | 0.347 – 0.367 | 0.288 – 0.411 | 2.7 | 7% / 58% | 141,091 | 159.5 | 128.6 – 208.4 | 10,637 Air Rune, 2,659 Decay Rune | 17.19 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Water Fury Wand + Air Crush | 1.401 | 1.376 – 1.456 | 1.142 – 1.622 | 10.7 | 25% / 74% | 183,146 | 207.1 | 167.3 – 271.1 | 10,550 Air Rune, 2,638 Decay Rune | 13.45 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Water Fury Wand + Air Crush | 0.256 | 0.251 – 0.265 | 0.208 – 0.297 | 0.9 | 5% / 66% | 141,541 | 160 | 129 – 209 | 10,657 Air Rune, 2,664 Decay Rune | 5.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Water Fury Wand + Air Crush | 0.767 | 0.755 – 0.799 | 0.624 – 0.889 | 5.6 | 14% / 74% | 184,236 | 208.3 | 168.1 – 272.5 | 10,605 Air Rune, 2,651 Decay Rune | 14.72 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Water Fury Wand + Air Crush | 0.256 | 0.252 – 0.267 | 0.208 – 0.297 | 2.2 | 5% / 87% | 291,194 | 329.2 | 265.4 – 428.5 | 10,642 Air Rune, 2,661 Decay Rune | 75.99 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Water Fury Wand + Air Crush | 0 | 0 – 0.896 | 0 – 1.175 | — | 18% / 81% |  |  | 134.7 – 223.9 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Water Fury Wand + Air Crush | 0.025 | 0.028 – 0.527 | 0.022 – 0.699 | 0.2 | 11% / 78% | 164,836 | 186.4 | 149.8 – 243.5 | 10,664 Air Rune, 2,666 Decay Rune | 4.92 | Storm Valley |
| Storm Dragon | 92 | Focused | Water Fury Wand + Air Crush | 0.194 | 0.19 – 0.201 | 0.157 – 0.225 | 0.6 | 4% / 88% | 197,446 | 223.2 | 179.9 – 290.2 | 10,660 Air Rune, 2,665 Decay Rune | 19.76 | Storm Valley |
| Storm Elemental | 92 | Focused | Water Fury Wand + Air Crush | 0.28 | 0.276 – 0.292 | 0.228 – 0.326 | 2.3 | 5% / 63% | 116,416 | 131.6 | 106.1 – 171.9 | 10,642 Air Rune, 2,660 Decay Rune | 0.01 | Storm Valley |
| Storm Fang | 92 | Focused | Water Fury Wand + Air Crush | 1.183 | 1.165 – 1.233 | 0.964 – 1.373 | 10.3 | 2% / 78% | 187,351 | 211.8 | 171.1 – 277.2 | 10,555 Air Rune, 2,639 Decay Rune | 4.88 | Storm Valley |
| Storm Lynx | 92 | Focused | Water Fury Wand + Air Crush | 0.21 | 0.207 – 0.219 | 0.171 – 0.244 | 1.9 | 4% / 88% | 222,730 | 251.8 | 203 – 327.7 | 10,646 Air Rune, 2,661 Decay Rune | 18.94 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Water Fury Wand + Air Crush | 0.253 | 0.248 – 0.263 | 0.205 – 0.293 | 2.1 | 5% / 87% | 258,268 | 292 | 235.4 – 380 | 10,644 Air Rune, 2,661 Decay Rune | 68.56 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Water Fury Wand + Air Crush | 0.722 | 0.709 – 0.751 | 0.588 – 0.838 | 6.1 | 11% / 79% | 169,853 | 192 | 155 – 251.2 | 10,600 Air Rune, 2,650 Decay Rune | 27.66 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Water Fury Wand + Air Crush | 1.152 | 1.134 – 1.201 | 0.939 – 1.337 | 10.2 | 2% / 77% | 166,668 | 188.4 | 152.2 – 246.6 | 10,556 Air Rune, 2,639 Decay Rune | 2.66 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Water Fury Wand + Water Vortex | 0.024 | 0.026 – 0.404 | 0.021 – 0.532 | 0.2 | 1% / 87% | 199,155 | 225.2 | 181 – 292.7 | 9,331 Water Rune, 1,333 Decay Rune | 36.54 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Water Fury Wand + Water Vortex | 0.027 | 0.03 – 0.519 | 0.024 – 0.69 | 0.3 | 12% / 59% | 127,882 | 144.6 | 116.2 – 188.9 | 9,331 Water Rune, 1,333 Decay Rune | 15.76 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Water Fury Wand + Air Crush | 0.305 | 0.3 – 0.318 | 0.248 – 0.354 | 2.5 | 5% / 64% | 180,555 | 204.1 | 164.6 – 266.7 | 10,640 Air Rune, 2,660 Decay Rune | 41.56 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Water Fury Wand + Air Crush | 0.592 | 0.58 – 0.614 | 0.481 – 0.687 | 3 | 11% / 79% | 154,653 | 174.8 | 141 – 228.5 | 10,634 Air Rune, 2,659 Decay Rune | 4.91 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Water Fury Wand + Water Vortex | 0.024 | 0.026 – 1.117 | 0.021 – 1.477 | 0.2 | 23% / 77% | 156,846 | 177.3 | 142.6 – 231.4 | 9,331 Water Rune, 1,333 Decay Rune | 12.11 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Water Fury Wand + Water Vortex | 0 | 0 – 0.422 | 0 – 0.557 | — | 11% / 87% |  |  | 174.1 – 284.4 | 0 Water Rune, 0 Decay Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Water Fury Wand + Water Vortex | 0 | 0 – 0.491 | 0 – 0.648 | 0 | 11% / 6% | 105,388 | 119.2 | 95.8 – 155.7 | 9,333 Water Rune, 1,333 Decay Rune | 1.31 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Water Fury Wand + Air Crush | 1.08 | 1.058 – 1.119 | 0.878 – 1.253 | 5.6 | 2% / 78% | 196,195 | 221.8 | 179 – 290.1 | 10,606 Air Rune, 2,651 Decay Rune | 16.79 | Drowned Abyss |
| Drowned One | 95 | Focused | Water Fury Wand + Air Crush | 0.283 | 0.278 – 0.293 | 0.23 – 0.328 | 1.7 | 6% / 63% | 169,584 | 191.7 | 154.6 – 250.3 | 10,648 Air Rune, 2,662 Decay Rune | 23.77 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Water Fury Wand + Air Crush | 0.205 | 0.201 – 0.212 | 0.166 – 0.238 | 1.2 | 5% / 87% | 198,279 | 224.2 | 180.7 – 291.6 | 10,653 Air Rune, 2,663 Decay Rune | 6.52 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Water Fury Wand + Air Crush | 0.281 | 0.275 – 0.291 | 0.228 – 0.326 | 1.4 | 6% / 64% | 149,376 | 168.9 | 136.1 – 220.6 | 10,652 Air Rune, 2,663 Decay Rune | 21.98 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Water Fury Wand + Air Crush | 0.205 | 0.2 – 0.211 | 0.166 – 0.237 | 0.1 | 4% / 7% | 100,093 | 113.2 | 91.2 – 147.8 | 10,665 Air Rune, 2,666 Decay Rune | 3.5 | Kraken's Domain (dungeon) |

### Mốc 80

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Phantom Staff + Air Crush | 1.053 | 1.012 – 1.219 | 0.789 – 6.154 | 473.8 | 93% / 3% | 9 | 0 | 0 – 0 | 4,512 Air Rune, 1,128 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Phantom Staff + Air Crush | 1.037 | 0.995 – 1.198 | 0.78 – 5.024 | 466.8 | 92% / 5% | 67 | 0.1 | 0.1 – 0.1 | 4,574 Air Rune, 1,144 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Phantom Staff + Air Crush | 1.052 | 1.011 – 1.218 | 0.788 – 6.37 | 473.3 | 92% / 1% | 13 | 0 | 0 – 0 | 4,516 Air Rune, 1,129 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Phantom Staff + Air Crush | 2.004 | 1.923 – 2.297 | 1.516 – 6.314 | 450.8 | 92% / 5% | 41 | 0.1 | 0 – 0.1 | 4,716 Air Rune, 1,179 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Phantom Staff + Air Crush | 1.939 | 1.857 – 2.208 | 1.477 – 5.169 | 436.2 | 9% / 7% | 129 | 0.1 | 0.1 – 0.2 | 4,847 Air Rune, 1,212 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Phantom Staff + Air Crush | 2.419 | 2.317 – 2.756 | 1.836 – 6.475 | 435.5 | 92% / 6% | 58 | 0.1 | 0.1 – 0.1 | 4,853 Air Rune, 1,213 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Phantom Staff + Air Crush | 2.708 | 2.61 – 3.071 | 2.092 – 5.969 | 406.2 | 88% / 2% | 67 | 0.1 | 0.1 – 0.1 | 5,114 Air Rune, 1,278 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Phantom Staff + Air Crush | 2.465 | 2.358 – 2.818 | 1.87 – 7.147 | 443.6 | 9% / 8% | 183 | 0.2 | 0.1 – 0.3 | 4,780 Air Rune, 1,195 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Phantom Staff + Air Crush | 3.171 | 3.055 – 3.588 | 2.447 – 6.642 | 407.7 | 9% / 8% | 121 | 0.1 | 0.1 – 0.2 | 5,100 Air Rune, 1,275 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Phantom Staff + Water Crush | 2.586 | 2.521 – 2.948 | 2.006 – 5.609 | 387.9 | 78% / 18% | 1,144 | 1.3 | 1 – 1.8 | 5,277 Water Rune, 1,319 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Phantom Staff + Air Crush | 5.406 | 5.286 – 5.91 | 4.38 – 7.303 | 304.1 | 88% / 13% | 347 | 0.4 | 0.3 – 0.5 | 6,022 Air Rune, 1,506 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Phantom Staff + Air Crush | 3.433 | 3.331 – 3.877 | 2.663 – 6.66 | 386.2 | 87% / 1% | 267 | 0.3 | 0.2 – 0.4 | 5,291 Air Rune, 1,323 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Phantom Staff + Earth Crush | 2.946 | 2.868 – 3.349 | 2.284 – 6.574 | 378.7 | 81% / 5% | 254 | 0.3 | 0.2 – 0.4 | 5,358 Earth Rune, 1,340 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Phantom Staff + Water Crush | 4.551 | 4.437 – 5.072 | 3.678 – 6.858 | 315.1 | 76% / 6% | 627 | 0.7 | 0.6 – 1 | 5,924 Water Rune, 1,481 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Phantom Staff + Air Crush | 3.099 | 3.024 – 3.421 | 2.507 – 4.881 | 278.9 | 66% / 37% | 8,312 | 9.4 | 7.3 – 12.4 | 6,246 Air Rune, 1,562 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Phantom Staff + Air Crush | 2.915 | 2.888 – 3.144 | 2.423 – 4.088 | 187.4 | 48% / 31% | 12,200 | 13.8 | 10.8 – 18 | 7,060 Air Rune, 1,765 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Phantom Staff + Air Crush | 5.198 | 5.072 – 5.75 | 4.203 – 7.524 | 311.9 | 86% / 16% | 1,155 | 1.3 | 1 – 1.8 | 5,953 Air Rune, 1,488 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Phantom Staff + Earth Crush | 4.036 | 3.922 – 4.569 | 3.173 – 7.268 | 363.2 | 8% / 19% | 2,459 | 2.8 | 2.1 – 3.9 | 5,496 Earth Rune, 1,374 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Phantom Staff + Water Crush | 5.119 | 5.035 – 5.433 | 4.272 – 6.3 | 153.6 | 61% / 1% | 1,969 | 2.2 | 1.8 – 2.9 | 7,361 Water Rune, 1,840 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Phantom Staff + Air Crush | 2.474 | 2.467 – 2.639 | 2.059 – 3.215 | 117.2 | 36% / 43% | 22,149 | 25 | 19.8 – 32.4 | 7,685 Air Rune, 1,921 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Phantom Staff + Air Crush | 4.191 | 4.131 – 4.551 | 3.474 – 5.806 | 209.6 | 63% / 9% | 2,056 | 2.3 | 1.8 – 3 | 6,863 Air Rune, 1,716 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Phantom Staff + Earth Crush | 3.978 | 3.901 – 4.351 | 3.243 – 6.155 | 255.7 | 63% / 9% | 2,391 | 2.7 | 2.1 – 3.6 | 6,452 Earth Rune, 1,613 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Phantom Staff + Air Crush | 2.167 | 2.141 – 2.34 | 1.808 – 3.056 | 162.6 | 36% / 48% | 16,795 | 19 | 14.9 – 24.7 | 7,281 Air Rune, 1,820 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Phantom Staff + Air Crush | 3.039 | 3.023 – 3.236 | 2.531 – 3.85 | 118.9 | 42% / 58% | 36,601 | 41.4 | 32.7 – 53.5 | 7,669 Air Rune, 1,917 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Phantom Staff + Air Crush | 2.566 | 2.544 – 2.735 | 2.129 – 3.234 | 96.2 | 35% / 54% | 24,934 | 28.2 | 22.4 – 36.3 | 7,871 Air Rune, 1,968 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Phantom Staff + Air Crush | 3.865 | 3.793 – 4.214 | 3.159 – 5.601 | 248.5 | 57% / 12% | 3,444 | 3.9 | 3 – 5.1 | 6,516 Air Rune, 1,629 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Phantom Staff + Air Crush | 5.591 | 5.506 – 6.004 | 4.641 – 7.169 | 201.3 | 71% / 27% | 6,285 | 7.1 | 5.6 – 9.3 | 6,936 Air Rune, 1,734 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Phantom Staff + Air Crush | 2.888 | 3.302 – 4.349 | 2.612 – 5.851 | 104 | 65% / 59% | 15,580 | 17.6 | 13.1 – 22.3 | 7,802 Air Rune, 1,951 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Phantom Staff + Air Crush | 5.265 | 5.179 – 5.629 | 4.395 – 6.672 | 175.5 | 64% / 31% | 14,659 | 16.6 | 13 – 21.6 | 7,166 Air Rune, 1,791 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Phantom Staff + Air Crush | 5.701 | 5.616 – 6.159 | 4.697 – 7.539 | 223.1 | 78% / 29% | 8,852 | 10 | 7.9 – 13.1 | 6,742 Air Rune, 1,686 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Phantom Staff + Air Crush | 5.848 | 5.752 – 6.27 | 4.882 – 7.504 | 175.4 | 73% / 28% | 10,236 | 11.6 | 9.1 – 15.1 | 7,166 Air Rune, 1,792 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Phantom Staff + Water Crush | 1.248 | 1.325 – 1.528 | 1.086 – 4.899 | 37.4 | 48% / 14% | 6,210 | 7 | 5.3 – 9.1 | 8,394 Water Rune, 2,099 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Phantom Staff + Air Crush | 2.558 | 2.529 – 2.704 | 2.123 – 3.1 | 72 | 32% / 62% | 45,076 | 51 | 40.8 – 66.4 | 8,087 Air Rune, 2,022 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Phantom Staff + Earth Crush | 5.438 | 5.364 – 5.84 | 4.536 – 7.167 | 163.2 | 6% / 35% | 15,978 | 18.1 | 14.1 – 23.5 | 7,276 Earth Rune, 1,819 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Phantom Staff + Earth Crush | 4.076 | 4.034 – 4.36 | 3.388 – 5.235 | 135.9 | 46% / 14% | 5,546 | 6.3 | 5 – 8.1 | 7,518 Earth Rune, 1,880 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Phantom Staff + Air Crush | 2.372 | 2.349 – 2.523 | 1.967 – 2.94 | 82.1 | 31% / 62% | 30,923 | 35 | 27.8 – 45.5 | 7,997 Air Rune, 1,999 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Phantom Staff + Air Crush | 5.473 | 5.383 – 5.839 | 4.568 – 6.863 | 153.9 | 65% / 33% | 10,345 | 11.7 | 9.2 – 15.2 | 7,358 Air Rune, 1,840 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Phantom Staff + Air Crush | 2.288 | 2.265 – 2.421 | 1.901 – 2.796 | 68.6 | 29% / 63% | 35,387 | 40 | 32.1 – 52 | 8,117 Air Rune, 2,029 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Phantom Staff + Air Crush | 2.882 | 2.851 – 3.046 | 2.386 – 3.484 | 78.6 | 33% / 18% | 14,358 | 16.2 | 12.9 – 21.2 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Phantom Staff + Air Crush | 1.56 | 1.542 – 1.632 | 1.283 – 1.827 | 17.1 | 2% / 72% | 50,781 | 57.4 | 46.5 – 75.4 | 8,575 Air Rune, 2,144 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Phantom Staff + Water Crush | 2.398 | 2.387 – 2.54 | 1.986 – 2.863 | 40.7 | 25% / 71% | 55,126 | 62.3 | 50 – 81.6 | 8,365 Water Rune, 2,091 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Phantom Staff + Air Crush | 5.705 | 5.601 – 6.122 | 4.749 – 7.35 | 183.4 | 63% / 35% | 15,559 | 17.6 | 13.8 – 22.9 | 7,096 Air Rune, 1,774 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Phantom Staff + Air Crush | 2.518 | 2.495 – 2.67 | 2.096 – 3.04 | 62.9 | 31% / 68% | 56,133 | 63.5 | 51 – 82.4 | 8,167 Air Rune, 2,042 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Phantom Staff + Earth Crush | 0.818 | 0.867 – 1.007 | 0.71 – 2.736 | 29.4 | 29% / 65% | 58,985 | 66.7 | 51.6 – 87.1 | 8,465 Earth Rune, 2,116 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Phantom Staff + Air Crush | 3.058 | 3.025 – 3.232 | 2.531 – 3.722 | 78.6 | 35% / 18% | 8,126 | 9.2 | 7.3 – 12 | 8,028 Air Rune, 2,007 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Phantom Staff + Air Crush | 4.417 | 4.982 – 6.478 | 3.989 – 8.694 | 110.4 | 81% / 34% | 10,268 | 11.6 | 8.6 – 14.7 | 7,745 Air Rune, 1,936 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Phantom Staff + Air Crush | 2.165 | 2.152 – 2.296 | 1.802 – 2.591 | 51.3 | 27% / 64% | 34,624 | 39.1 | 31.4 – 51 | 8,271 Air Rune, 2,068 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Phantom Staff + Air Crush | 6.212 | 6.124 – 6.605 | 5.174 – 7.72 | 147.1 | 73% / 34% | 16,694 | 18.9 | 14.9 – 24.5 | 7,418 Air Rune, 1,855 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Phantom Staff + Earth Crush | 1.68 | 1.78 – 2.07 | 1.471 – 6.01 | 54 | 58% / 38% | 26,666 | 30.1 | 22.3 – 38.9 | 8,247 Earth Rune, 2,062 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Phantom Staff + Air Crush | 1.649 | 1.642 – 1.744 | 1.365 – 1.971 | 35.3 | 2% / 72% | 63,215 | 71.5 | 57.4 – 93.8 | 8,413 Air Rune, 2,103 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Phantom Staff + Air Crush | 1.694 | 1.796 – 2.036 | 1.478 – 5.669 | 41.2 | 57% / 41% | 21,127 | 23.9 | 18.1 – 31 | 8,361 Air Rune, 2,090 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Phantom Staff + Air Crush | 5.036 | 4.973 – 5.347 | 4.196 – 6.184 | 125.9 | 57% / 4% | 19,328 | 21.9 | 17.3 – 28.3 | 7,607 Air Rune, 1,902 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Phantom Staff + Earth Crush | 1.652 | 1.754 – 2.025 | 1.444 – 5.877 | 45.1 | 55% / 43% | 35,537 | 40.2 | 30 – 52.2 | 8,326 Earth Rune, 2,082 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Phantom Staff + Air Crush | 6.361 | 6.258 – 6.639 | 5.245 – 7.465 | 88.1 | 66% / 49% | 27,737 | 31.4 | 24.9 – 40.6 | 7,944 Air Rune, 1,986 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Phantom Staff + Air Crush | 1.897 | 1.89 – 2.011 | 1.575 – 2.273 | 37.9 | 23% / 68% | 63,917 | 72.3 | 58 – 94.7 | 8,390 Air Rune, 2,097 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Phantom Staff + Air Crush | 0.971 | 0.968 – 1.037 | 0.806 – 1.189 | 31.2 | 12% / 7% | 86,741 | 98.1 | 78.8 – 128.5 | 8,450 Air Rune, 2,112 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Phantom Staff + Air Crush | 4.956 | 4.894 – 5.227 | 4.103 – 6.002 | 97 | 53% / 45% | 26,276 | 29.7 | 23.6 – 38.3 | 7,865 Air Rune, 1,966 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Phantom Staff + Air Crush | 2.362 | 2.348 – 2.507 | 1.975 – 2.861 | 53.1 | 24% / 41% | 32,081 | 36.3 | 29.1 – 47.3 | 8,254 Air Rune, 2,064 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Phantom Staff + Earth Crush | 0.922 | 0.978 – 1.111 | 0.798 – 3.435 | 23.7 | 31% / 21% | 19,618 | 22.2 | 17.2 – 28.9 | 8,516 Earth Rune, 2,129 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Phantom Staff + Water Crush | 1.932 | 1.923 – 2.079 | 1.602 – 2.633 | 86.9 | 23% / 25% | 25,597 | 28.9 | 23 – 37.5 | 7,954 Water Rune, 1,988 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Phantom Staff + Air Crush | 2.214 | 2.465 – 4.367 | 2.004 – 5.695 | 41.5 | 52% / 21% | 11,934 | 13.5 | 10.4 – 17.4 | 8,358 Air Rune, 2,090 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Phantom Staff + Air Crush | 4.703 | 4.641 – 4.978 | 3.885 – 5.706 | 90 | 5% / 45% | 34,310 | 38.8 | 30.7 – 50.2 | 7,926 Air Rune, 1,982 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Phantom Staff + Water Crush | 1.707 | 1.694 – 1.792 | 1.412 – 2 | 20.8 | 18% / 77% | 90,486 | 102.3 | 82.7 – 134.1 | 8,543 Water Rune, 2,136 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Phantom Staff + Air Crush | 2.422 | 2.409 – 2.557 | 2.006 – 2.876 | 42.7 | 26% / 24% | 15,108 | 17.1 | 13.7 – 22.4 | 8,347 Air Rune, 2,087 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Phantom Staff + Air Crush | 1.155 | 1.147 – 1.218 | 0.955 – 1.371 | 21.6 | 14% / 71% | 88,061 | 99.6 | 80.4 – 130.4 | 8,535 Air Rune, 2,134 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Phantom Staff + Earth Crush | 1.87 | 1.983 – 2.248 | 1.632 – 7.223 | 43.1 | 67% / 45% | 36,613 | 41.4 | 30.8 – 53.7 | 8,343 Earth Rune, 2,086 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Phantom Staff + Water Crush | 1.865 | 1.849 – 1.96 | 1.544 – 2.182 | 29.4 | 19% / 77% | 85,504 | 96.7 | 77.8 – 126.5 | 8,465 Water Rune, 2,116 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Phantom Staff + Air Crush | 2.6 | 2.867 – 5.835 | 2.329 – 7.526 | 45 | 73% / 51% | 50,275 | 56.8 | 43.1 – 73.1 | 8,327 Air Rune, 2,082 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Phantom Staff + Earth Crush | 2.953 | 2.929 – 3.095 | 2.436 – 3.458 | 33.2 | 28% / 23% | 23,630 | 26.7 | 21.5 – 35.1 | 8,432 Earth Rune, 2,108 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Phantom Staff + Air Crush | 6.273 | 6.183 – 6.591 | 5.164 – 7.439 | 92.5 | 58% / 59% | 37,897 | 42.8 | 34 – 55.3 | 7,904 Air Rune, 1,976 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Phantom Staff + Air Crush | 1.307 | 1.457 – 2.772 | 1.171 – 3.626 | 21.4 | 35% / 78% | 70,979 | 80.2 | 63.3 – 103.6 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Phantom Staff + Air Crush | 3.659 | 4.109 – 5.605 | 3.3 – 7.29 | 65.8 | 63% / 51% | 43,224 | 48.9 | 37.4 – 63 | 8,141 Air Rune, 2,035 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Phantom Staff + Water Crush | 2.151 | 2.394 – 3.166 | 1.931 – 4.136 | 30.7 | 36% / 29% | 33,118 | 37.4 | 29.8 – 48.7 | 8,454 Water Rune, 2,114 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Phantom Staff + Earth Crush | 2.457 | 2.589 – 2.869 | 2.129 – 7.341 | 36.2 | 63% / 52% | 54,086 | 61.1 | 47 – 79.6 | 8,405 Earth Rune, 2,101 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Phantom Staff + Earth Crush | 0.867 | 0.908 – 1.008 | 0.746 – 2.562 | 12.8 | 22% / 27% | 32,332 | 36.5 | 29.3 – 47.7 | 8,613 Earth Rune, 2,153 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Phantom Staff + Earth Crush | 0.632 | 0.662 – 0.735 | 0.544 – 1.756 | 9.3 | 17% / 76% | 87,978 | 99.5 | 80.2 – 129.9 | 8,644 Earth Rune, 2,161 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Phantom Staff + Air Crush | 2.021 | 2.007 – 2.125 | 1.673 – 2.383 | 30.3 | 22% / 27% | 29,692 | 33.6 | 27 – 44 | 8,458 Air Rune, 2,114 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Phantom Staff + Air Crush | 2.938 | 2.896 – 3.053 | 2.398 – 3.409 | 24 | 32% / 65% | 56,201 | 63.5 | 51.2 – 83.2 | 8,513 Air Rune, 2,128 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Phantom Staff + Air Crush | 3.218 | 3.188 – 3.385 | 2.665 – 3.79 | 42.6 | 32% / 61% | 72,897 | 82.4 | 66.2 – 107.9 | 8,348 Air Rune, 2,087 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Phantom Staff + Earth Crush | 0.893 | 0.935 – 1.038 | 0.768 – 2.683 | 12.6 | 24% / 27% | 33,933 | 38.4 | 30.7 – 50.1 | 8,616 Earth Rune, 2,154 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Phantom Staff + Air Crush | 3.812 | 3.779 – 4.019 | 3.173 – 4.49 | 57.2 | 39% / 55% | 58,884 | 66.6 | 53.5 – 86.6 | 8,219 Air Rune, 2,055 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Phantom Staff + Water Crush | 1.255 | 1.243 – 1.316 | 1.029 – 1.474 | 13.3 | 13% / 81% | 121,137 | 136.9 | 110.7 – 179.4 | 8,609 Water Rune, 2,152 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Phantom Staff + Air Crush | 1.148 | 1.139 – 1.204 | 0.947 – 1.348 | 14.8 | 12% / 8% | 122,494 | 138.5 | 112 – 181.8 | 8,596 Air Rune, 2,149 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Phantom Staff + Water Crush | 0.561 | 0.62 – 1.915 | 0.499 – 2.509 | 7.3 | 24% / 82% | 120,227 | 135.9 | 109.1 – 176.8 | 8,662 Water Rune, 2,166 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Phantom Staff + Air Crush | 1.145 | 1.135 – 1.201 | 0.939 – 1.345 | 13.9 | 12% / 8% | 117,130 | 132.4 | 107 – 173.8 | 8,603 Air Rune, 2,151 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Phantom Staff + Water Crush | 1.452 | 1.441 – 1.524 | 1.195 – 1.703 | 17.9 | 15% / 8% | 122,729 | 138.8 | 112.3 – 182.1 | 8,568 Water Rune, 2,142 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Phantom Staff + Air Crush | 2.714 | 2.692 – 2.852 | 2.244 – 3.176 | 30.9 | 27% / 62% | 71,254 | 80.6 | 64.8 – 105.6 | 8,452 Air Rune, 2,113 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Phantom Staff + Earth Crush | 2.079 | 2.064 – 2.184 | 1.721 – 2.441 | 23.4 | 2% / 31% | 33,827 | 38.2 | 30.8 – 50.1 | 8,519 Earth Rune, 2,130 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Phantom Staff + Air Crush | 2.657 | 2.634 – 2.789 | 2.192 – 3.105 | 27.8 | 27% / 63% | 89,416 | 101.1 | 81.3 – 132.2 | 8,480 Air Rune, 2,120 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Empowered | Phantom Staff + Earth Crush | 2.04 | 2.014 – 2.135 | 1.674 – 2.383 | 15.1 | 18% / 6% | 78,943 | 89.2 | 72.2 – 117.2 | 8,593 Earth Rune, 2,148 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Phantom Staff + Water Crush | 2.086 | 2.297 – 5.919 | 1.868 – 7.654 | 24.1 | 65% / 67% | 76,517 | 86.5 | 66.7 – 111.1 | 8,513 Water Rune, 2,128 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Phantom Staff + Air Crush | 5.231 | 5.18 – 5.476 | 4.354 – 6.137 | 56.7 | 55% / 58% | 67,879 | 76.7 | 61.7 – 99.8 | 8,223 Air Rune, 2,056 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Phantom Staff + Earth Crush | 1.995 | 1.977 – 2.091 | 1.644 – 2.334 | 20.4 | 19% / 32% | 38,721 | 43.8 | 35.4 – 57.4 | 8,546 Earth Rune, 2,136 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Phantom Staff + Air Crush | 5.054 | 5.008 – 5.307 | 4.191 – 5.891 | 48.9 | 53% / 64% | 81,146 | 91.7 | 73.7 – 119.8 | 8,292 Air Rune, 2,073 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Phantom Staff + Earth Crush | 1.929 | 1.907 – 2.018 | 1.587 – 2.258 | 17.7 | 19% / 33% | 40,500 | 45.8 | 37 – 60.1 | 8,570 Earth Rune, 2,142 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Phantom Staff + Air Crush | 4.862 | 4.816 – 5.107 | 4.03 – 5.672 | 48.1 | 44% / 64% | 102,099 | 115.4 | 92.7 – 150.9 | 8,300 Air Rune, 2,075 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Phantom Staff + Earth Crush | 1.837 | 1.814 – 1.916 | 1.5 – 2.144 | 13.2 | 18% / 34% | 42,646 | 48.2 | 39 – 63.2 | 8,610 Earth Rune, 2,152 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Phantom Staff + Water Crush | 0.829 | 0.918 – 5.022 | 0.737 – 6.612 | 3.7 | 61% / 72% | 75,596 | 85.5 | 68.7 – 111 | 8,694 Water Rune, 2,174 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Phantom Staff + Air Crush | 1.331 | 1.315 – 1.395 | 1.091 – 1.562 | 12.1 | 13% / 42% | 61,429 | 69.5 | 56.1 – 91 | 8,620 Air Rune, 2,155 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Phantom Staff + Earth Crush | 1.157 | 1.134 – 1.199 | 0.94 – 1.343 | 2.8 | 12% / 48% | 61,450 | 69.5 | 56 – 90.8 | 8,703 Earth Rune, 2,176 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Phantom Staff + Water Crush | 0.922 | 0.91 – 0.963 | 0.75 – 1.074 | 6.4 | 1% / 84% | 151,466 | 171.2 | 138.2 – 223.5 | 8,670 Water Rune, 2,168 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Phantom Staff + Air Crush | 0.754 | 0.745 – 0.79 | 0.618 – 0.885 | 8.5 | 9% / 82% | 152,402 | 172.3 | 139.1 – 225.2 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Phantom Staff + Air Crush | 0.523 | 0.545 – 0.603 | 0.452 – 1.342 | 5.1 | 12% / 44% | 72,222 | 81.7 | 65.8 – 106.8 | 8,682 Air Rune, 2,171 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Phantom Staff + Air Crush | 0.994 | 0.98 – 1.041 | 0.813 – 1.166 | 7.8 | 11% / 42% | 93,482 | 105.7 | 85.3 – 138.2 | 8,658 Air Rune, 2,164 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | Phantom Staff + Air Crush | 0.446 | 0.493 – 5.01 | 0.395 – 6.596 | 1.8 | 59% / 71% | 130,699 | 147.8 | 118.9 – 191.9 | 8,711 Air Rune, 2,178 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Phantom Staff + Water Crush | 0.614 | 0.636 – 0.708 | 0.53 – 1.606 | 6.1 | 14% / 41% | 61,502 | 69.5 | 56.1 – 90.8 | 8,673 Water Rune, 2,168 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Phantom Staff + Air Crush | 0.87 | 0.96 – 1.347 | 0.775 – 1.79 | 8.8 | 2% / 82% | 134,854 | 152.5 | 123.1 – 199.1 | 8,649 Air Rune, 2,162 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Phantom Staff + Air Crush | 2.639 | 2.613 – 2.77 | 2.177 – 3.082 | 27 | 27% / 67% | 90,428 | 102.2 | 82.3 – 133.6 | 8,487 Air Rune, 2,122 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Phantom Staff + Earth Crush | 1.108 | 1.092 – 1.155 | 0.901 – 1.285 | 6.7 | 11% / 47% | 89,843 | 101.6 | 82 – 132.8 | 8,668 Earth Rune, 2,167 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Phantom Staff + Water Crush | 0.726 | 0.715 – 0.757 | 0.59 – 0.844 | 4.3 | 8% / 84% | 162,627 | 183.9 | 148.3 – 239.9 | 8,688 Water Rune, 2,172 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Phantom Staff + Air Crush | 3.975 | 3.927 – 4.144 | 3.258 – 4.635 | 23.9 | 38% / 85% | 159,799 | 180.7 | 145.6 – 235.6 | 8,515 Air Rune, 2,129 Decay Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Phantom Staff + Air Crush | 0.7 | 0.774 – 1.319 | 0.624 – 1.749 | 6.8 | 2% / 81% | 168,566 | 190.6 | 153.7 – 248.8 | 8,666 Air Rune, 2,167 Decay Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Phantom Staff + Air Crush | 0.609 | 0.63 – 0.697 | 0.524 – 1.202 | 3.6 | 11% / 48% | 41,417 | 46.8 | 37.7 – 61.2 | 8,695 Air Rune, 2,174 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Phantom Staff + Air Crush | 0.799 | 0.788 – 0.834 | 0.65 – 0.929 | 5.8 | 1% / 85% | 200,478 | 226.7 | 182.9 – 295.5 | 8,676 Air Rune, 2,169 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Empowered | Phantom Staff + Air Crush | 2.503 | 2.468 – 2.61 | 2.045 – 2.912 | 18.8 | 26% / 68% | 141,916 | 160.4 | 129.8 – 210.4 | 8,560 Air Rune, 2,140 Decay Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Phantom Staff + Air Crush | 1.119 | 1.236 – 5.087 | 0.997 – 6.635 | 8.1 | 57% / 72% | 111,858 | 126.5 | 99.4 – 163.2 | 8,656 Air Rune, 2,164 Decay Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Phantom Staff + Air Crush | 3.323 | 3.275 – 3.462 | 2.713 – 3.857 | 21.4 | 36% / 73% | 132,613 | 149.9 | 121.1 – 196.4 | 8,537 Air Rune, 2,134 Decay Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Phantom Staff + Air Crush | 1.092 | 1.252 – 2.061 | 1.004 – 2.797 | 2.7 | 31% / 74% | 140,492 | 158.8 | 127.8 – 207.3 | 8,703 Air Rune, 2,176 Decay Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Phantom Staff + Air Crush | 0.533 | 0.55 – 0.605 | 0.459 – 0.869 | 1.7 | 9% / 57% | 118,874 | 134.4 | 108.3 – 175.5 | 8,712 Air Rune, 2,178 Decay Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Phantom Staff + Air Crush | 0.652 | 0.676 – 0.752 | 0.563 – 1.624 | 6.1 | 15% / 41% | 79,674 | 90.1 | 72.6 – 117.7 | 8,673 Air Rune, 2,168 Decay Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Phantom Staff + Air Crush | 0.765 | 0.754 – 0.798 | 0.622 – 0.888 | 4.9 | 9% / 5% | 123,627 | 139.8 | 112.8 – 182.9 | 8,684 Air Rune, 2,171 Decay Rune | 0.02 | Windy Plains |
| Black Dragon | 85 | Empowered | Phantom Staff + Water Crush | 0.704 | 0.693 – 0.734 | 0.572 – 0.817 | 4.3 | 8% / 86% | 191,489 | 216.5 | 174.6 – 282.2 | 8,689 Water Rune, 2,172 Decay Rune | 2.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Phantom Staff + Air Crush | 0.639 | 0.63 – 0.667 | 0.52 – 0.742 | 3.8 | 8% / 85% | 227,750 | 257.5 | 207.7 – 336 | 8,694 Air Rune, 2,174 Decay Rune | 0.93 | Windy Plains |
| Blood Imp | 86 | Empowered | Phantom Staff + Air Crush | 1.673 | 1.647 – 1.744 | 1.363 – 1.945 | 10.2 | 18% / 73% | 132,886 | 150.2 | 121.4 – 196.6 | 8,637 Air Rune, 2,159 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Phantom Staff + Water Crush | 1.06 | 1.045 – 1.106 | 0.862 – 1.233 | 6.2 | 11% / 5% | 104,124 | 117.7 | 95 – 154 | 8,672 Water Rune, 2,168 Decay Rune | 0.27 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Phantom Staff + Water Crush | 3.313 | 3.269 – 3.458 | 2.716 – 3.865 | 18.1 | 33% / 74% | 142,451 | 161.1 | 130.3 – 211.3 | 8,566 Water Rune, 2,142 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Phantom Staff + Air Crush | 1.587 | 1.565 – 1.655 | 1.292 – 1.841 | 8.4 | 18% / 73% | 150,948 | 170.7 | 137.8 – 223.1 | 8,652 Air Rune, 2,163 Decay Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Phantom Staff + Water Crush | 0.632 | 0.623 – 0.659 | 0.513 – 0.734 | 3.2 | 8% / 87% | 199,292 | 225.3 | 181.7 – 293.5 | 8,698 Water Rune, 2,175 Decay Rune | 4.81 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Phantom Staff + Earth Crush | 1.743 | 1.717 – 1.817 | 1.419 – 2.022 | 8 | 17% / 73% | 155,779 | 176.1 | 142.2 – 230.2 | 8,656 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Phantom Staff + Earth Crush | 2.16 | 2.13 – 2.252 | 1.762 – 2.519 | 12.4 | 21% / 7% | 157,158 | 177.7 | 143.6 – 232.9 | 8,617 Earth Rune, 2,154 Decay Rune | 0.01 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Phantom Staff + Air Crush | 0.487 | 0.478 – 0.506 | 0.395 – 0.565 | 2.2 | 7% / 86% | 212,829 | 240.6 | 194 – 313.2 | 8,707 Air Rune, 2,177 Decay Rune | 5.14 | Bloodlands |
| Blood Summoner | 90 | Empowered | Phantom Staff + Earth Crush | 0.943 | 0.929 – 0.984 | 0.766 – 1.098 | 4.3 | 1% / 53% | 123,026 | 139.1 | 112.2 – 181.9 | 8,688 Earth Rune, 2,172 Decay Rune | 0.95 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Phantom Staff + Earth Crush | 0.681 | 0.671 – 0.71 | 0.553 – 0.792 | 3.8 | 8% / 83% | 200,143 | 226.3 | 182.5 – 295.4 | 8,694 Earth Rune, 2,173 Decay Rune | 7.73 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Phantom Staff + Water Crush | 0.516 | 0.506 – 0.536 | 0.419 – 0.599 | 0.7 | 7% / 88% | 197,559 | 223.3 | 180 – 290.4 | 8,721 Water Rune, 2,180 Decay Rune | 4.87 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Phantom Staff + Earth Crush | 1.032 | 1.014 – 1.073 | 0.839 – 1.197 | 5.5 | 11% / 5% | 117,497 | 132.8 | 107.2 – 173.8 | 8,678 Earth Rune, 2,170 Decay Rune | 2.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Phantom Staff + Earth Crush | 2.051 | 2.021 – 2.139 | 1.672 – 2.385 | 11 | 2% / 71% | 166,418 | 188.1 | 152 – 246.4 | 8,630 Earth Rune, 2,157 Decay Rune | 0.59 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Phantom Staff + Earth Crush | 0.774 | 0.759 – 0.803 | 0.629 – 0.898 | 1.9 | 9% / 61% | 124,075 | 140.3 | 113.1 – 183.2 | 8,710 Earth Rune, 2,178 Decay Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Phantom Staff + Earth Crush | 3.607 | 3.55 – 3.76 | 2.947 – 4.184 | 18.6 | 36% / 7% | 164,996 | 186.5 | 151 – 244.7 | 8,562 Earth Rune, 2,141 Decay Rune | 0.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Phantom Staff + Air Crush | 0.534 | 0.526 – 0.556 | 0.434 – 0.62 | 3.2 | 6% / 86% | 278,283 | 314.6 | 253.7 – 409.8 | 8,698 Air Rune, 2,175 Decay Rune | 26.63 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Phantom Staff + Air Crush | 0 | 0 – 3.631 | 0 – 4.761 | — | 45% / 79% |  |  | 125 – 207.6 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Phantom Staff + Air Crush | 0.451 | 0.499 – 2.189 | 0.4 – 2.896 | 2.5 | 3% / 76% | 151,898 | 171.7 | 138.2 – 224.2 | 8,705 Air Rune, 2,176 Decay Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Phantom Staff + Air Crush | 0.493 | 0.482 – 0.51 | 0.4 – 0.572 | 1.1 | 7% / 87% | 189,118 | 213.8 | 172.3 – 278.1 | 8,718 Air Rune, 2,180 Decay Rune | 2.93 | Storm Valley |
| Storm Elemental | 92 | Empowered | Phantom Staff + Air Crush | 0.715 | 0.704 – 0.745 | 0.581 – 0.83 | 4.1 | 9% / 57% | 100,279 | 113.4 | 91.4 – 148.3 | 8,691 Air Rune, 2,173 Decay Rune | 0 | Storm Valley |
| Storm Fang | 92 | Empowered | Phantom Staff + Air Crush | 1.494 | 1.47 – 1.557 | 1.217 – 1.734 | 9.1 | 16% / 75% | 172,406 | 194.9 | 157.4 – 254.9 | 8,646 Air Rune, 2,162 Decay Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | Phantom Staff + Air Crush | 0.529 | 0.52 – 0.551 | 0.43 – 0.614 | 3.4 | 7% / 87% | 213,057 | 240.9 | 194.2 – 313.8 | 8,697 Air Rune, 2,174 Decay Rune | 2.22 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Phantom Staff + Air Crush | 0.524 | 0.517 – 0.546 | 0.426 – 0.61 | 3 | 6% / 86% | 246,680 | 278.9 | 224.9 – 363.2 | 8,700 Air Rune, 2,175 Decay Rune | 24.88 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Phantom Staff + Air Crush | 2.971 | 2.93 – 3.097 | 2.428 – 3.452 | 17.6 | 29% / 76% | 155,262 | 175.5 | 142 – 230.4 | 8,571 Air Rune, 2,143 Decay Rune | 4.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Phantom Staff + Air Crush | 1.451 | 1.43 – 1.513 | 1.181 – 1.687 | 9 | 16% / 74% | 153,036 | 173 | 139.7 – 226.2 | 8,647 Air Rune, 2,162 Decay Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Phantom Staff + Water Crush | 0.35 | 0.388 – 1.143 | 0.311 – 1.515 | 2.5 | 16% / 86% | 190,169 | 215 | 173 – 279.9 | 8,705 Water Rune, 2,176 Decay Rune | 8.32 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Phantom Staff + Water Crush | 0.457 | 0.506 – 1.523 | 0.406 – 2.013 | 3.2 | 19% / 52% | 107,811 | 121.9 | 98.1 – 159.1 | 8,699 Water Rune, 2,175 Decay Rune | 2.2 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Phantom Staff + Air Crush | 0.778 | 0.768 – 0.813 | 0.633 – 0.906 | 4.4 | 8% / 58% | 156,471 | 176.9 | 142.7 – 231.4 | 8,688 Air Rune, 2,172 Decay Rune | 9.18 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Phantom Staff + Earth Crush | 2.852 | 2.802 – 2.963 | 2.324 – 3.304 | 10.1 | 29% / 76% | 141,994 | 160.5 | 129.7 – 210.1 | 8,638 Earth Rune, 2,159 Decay Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Phantom Staff + Water Crush | 1.175 | 1.298 – 4.696 | 1.047 – 6.122 | 8 | 55% / 74% | 143,450 | 162.2 | 128.7 – 210 | 8,656 Water Rune, 2,164 Decay Rune | 0.65 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Phantom Staff + Water Crush | 0.131 | 0.145 – 1.02 | 0.116 – 1.353 | 0.9 | 14% / 85% | 190,710 | 215.6 | 173.4 – 280.4 | 8,720 Water Rune, 2,180 Decay Rune | 9.14 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Phantom Staff + Water Crush | 0.259 | 0.286 – 1.437 | 0.229 – 1.905 | 1.6 | 18% / 53% | 89,539 | 101.2 | 81.4 – 132.1 | 8,713 Water Rune, 2,178 Decay Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Phantom Staff + Earth Crush | 1.574 | 1.545 – 1.638 | 1.28 – 1.826 | 5.7 | 16% / 75% | 180,319 | 203.9 | 164.5 – 266.7 | 8,676 Earth Rune, 2,169 Decay Rune | 1.22 | Drowned Abyss |
| Drowned One | 95 | Empowered | Phantom Staff + Earth Crush | 0.849 | 0.835 – 0.885 | 0.69 – 0.986 | 3.6 | 9% / 57% | 146,267 | 165.4 | 133.4 – 216.2 | 8,695 Earth Rune, 2,174 Decay Rune | 3.79 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Phantom Staff + Earth Crush | 0.497 | 0.488 – 0.517 | 0.404 – 0.577 | 2.1 | 6% / 86% | 189,540 | 214.3 | 172.8 – 278.9 | 8,709 Earth Rune, 2,177 Decay Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Phantom Staff + Earth Crush | 0.84 | 0.824 – 0.874 | 0.682 – 0.974 | 2.9 | 9% / 57% | 129,326 | 146.2 | 117.9 – 191.1 | 8,701 Earth Rune, 2,175 Decay Rune | 3.65 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Phantom Staff + Earth Crush | 0.617 | 0.604 – 0.638 | 0.501 – 0.715 | 0.3 | 7% / 66% | 89,570 | 101.3 | 81.6 – 132.3 | 8,725 Earth Rune, 2,181 Decay Rune | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Phantom Wand + Air Crush | 0.807 | 0.783 – 0.951 | 0.592 – 3.924 | 518.9 | 93% / 3% | 8 | 0 | 0 – 0 | 5,025 Air Rune, 1,256 Decay Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Phantom Wand + Air Crush | 0.788 | 0.76 – 0.923 | 0.581 – 3.261 | 506.8 | 92% / 5% | 60 | 0.1 | 0.1 – 0.1 | 5,155 Air Rune, 1,289 Decay Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Phantom Wand + Air Crush | 0.806 | 0.781 – 0.949 | 0.591 – 4.04 | 518.1 | 91% / 1% | 11 | 0 | 0 – 0 | 5,033 Air Rune, 1,258 Decay Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Phantom Wand + Air Crush | 1.527 | 1.474 – 1.777 | 1.135 – 4.12 | 490.7 | 92% / 5% | 37 | 0 | 0 – 0.1 | 5,331 Air Rune, 1,333 Decay Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Phantom Wand + Air Crush | 1.476 | 1.423 – 1.718 | 1.106 – 3.395 | 474.4 | 9% / 7% | 116 | 0.1 | 0.1 – 0.2 | 5,508 Air Rune, 1,377 Decay Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Phantom Wand + Air Crush | 1.807 | 1.738 – 2.086 | 1.36 – 4.253 | 464.6 | 91% / 6% | 53 | 0.1 | 0 – 0.1 | 5,615 Air Rune, 1,404 Decay Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Phantom Wand + Air Crush | 2.055 | 1.98 – 2.353 | 1.565 – 3.883 | 440.3 | 87% / 2% | 61 | 0.1 | 0.1 – 0.1 | 5,879 Air Rune, 1,470 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Phantom Wand + Air Crush | 1.825 | 1.771 – 2.117 | 1.37 – 4.668 | 469.4 | 87% / 8% | 168 | 0.2 | 0.1 – 0.3 | 5,563 Air Rune, 1,391 Decay Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Phantom Wand + Air Crush | 2.347 | 2.268 – 2.671 | 1.788 – 4.35 | 431.1 | 88% / 8% | 112 | 0.1 | 0.1 – 0.2 | 5,978 Air Rune, 1,495 Decay Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Phantom Wand + Water Crush | 1.922 | 1.87 – 2.199 | 1.48 – 3.76 | 411.9 | 78% / 17% | 1,062 | 1.2 | 0.9 – 1.7 | 6,188 Water Rune, 1,547 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Phantom Wand + Air Crush | 3.643 | 3.57 – 3.994 | 2.935 – 4.968 | 292.7 | 84% / 13% | 342 | 0.4 | 0.3 – 0.5 | 7,484 Air Rune, 1,871 Decay Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Phantom Wand + Air Crush | 2.575 | 2.477 – 2.927 | 1.979 – 4.501 | 413.8 | 89% / 1% | 246 | 0.3 | 0.2 – 0.4 | 6,167 Air Rune, 1,542 Decay Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Phantom Wand + Earth Crush | 2.227 | 2.168 – 2.544 | 1.717 – 4.191 | 409 | 78% / 5% | 233 | 0.3 | 0.2 – 0.4 | 6,219 Earth Rune, 1,555 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Phantom Wand + Water Crush | 3.149 | 3.073 – 3.483 | 2.547 – 4.589 | 311.4 | 72% / 6% | 610 | 0.7 | 0.5 – 0.9 | 7,280 Water Rune, 1,820 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Phantom Wand + Air Crush | 2.158 | 2.107 – 2.374 | 1.747 – 3.124 | 277.5 | 6% / 36% | 8,057 | 9.1 | 7.1 – 12.1 | 7,650 Air Rune, 1,912 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Phantom Wand + Air Crush | 2.042 | 2.012 – 2.203 | 1.698 – 2.805 | 187.6 | 47% / 3% | 11,800 | 13.3 | 10.5 – 17.4 | 8,627 Air Rune, 2,157 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Phantom Wand + Air Crush | 3.863 | 3.748 – 4.238 | 3.106 – 5.213 | 331.1 | 88% / 16% | 1,085 | 1.2 | 0.9 – 1.7 | 7,066 Air Rune, 1,766 Decay Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Phantom Wand + Earth Crush | 3.081 | 3.009 – 3.497 | 2.393 – 5.058 | 396.2 | 84% / 18% | 2,252 | 2.5 | 1.9 – 3.5 | 6,359 Earth Rune, 1,590 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Phantom Wand + Water Crush | 3.204 | 3.157 – 3.406 | 2.663 – 3.912 | 137.3 | 54% / 1% | 1,942 | 2.2 | 1.7 – 2.8 | 9,173 Water Rune, 2,293 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Phantom Wand + Air Crush | 1.732 | 1.726 – 1.847 | 1.442 – 2.221 | 117.2 | 34% / 42% | 21,426 | 24.2 | 19.1 – 31.3 | 9,392 Air Rune, 2,348 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Phantom Wand + Air Crush | 2.715 | 2.673 – 2.923 | 2.259 – 3.647 | 193.9 | 55% / 9% | 2,029 | 2.3 | 1.8 – 3 | 8,558 Air Rune, 2,140 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Phantom Wand + Earth Crush | 2.749 | 2.695 – 2.991 | 2.244 – 3.846 | 252.4 | 55% / 9% | 2,323 | 2.6 | 2 – 3.5 | 7,922 Earth Rune, 1,980 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Phantom Wand + Air Crush | 1.511 | 1.491 – 1.63 | 1.261 – 2.078 | 161.9 | 34% / 46% | 16,264 | 18.4 | 14.4 – 23.9 | 8,907 Air Rune, 2,227 Decay Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Phantom Wand + Air Crush | 1.828 | 1.809 – 1.935 | 1.517 – 2.25 | 102.2 | 34% / 56% | 36,506 | 41.3 | 32.7 – 53.2 | 9,556 Air Rune, 2,389 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Phantom Wand + Air Crush | 1.805 | 1.785 – 1.904 | 1.498 – 2.212 | 96.7 | 33% / 53% | 24,293 | 27.5 | 21.8 – 35.4 | 9,615 Air Rune, 2,404 Decay Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Phantom Wand + Air Crush | 2.472 | 2.435 – 2.681 | 2.034 – 3.393 | 227 | 48% / 11% | 3,429 | 3.9 | 3 – 5.1 | 8,198 Air Rune, 2,050 Decay Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Phantom Wand + Air Crush | 4.339 | 4.253 – 4.659 | 3.575 – 5.413 | 223.2 | 78% / 26% | 5,910 | 6.7 | 5.3 – 8.8 | 8,240 Air Rune, 2,060 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Phantom Wand + Air Crush | 1.633 | 1.835 – 2.885 | 1.476 – 3.829 | 84 | 59% / 58% | 15,611 | 17.6 | 13 – 22.5 | 9,754 Air Rune, 2,438 Decay Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Phantom Wand + Air Crush | 4.227 | 4.139 – 4.527 | 3.509 – 5.243 | 201.3 | 74% / 3% | 13,727 | 15.5 | 12.3 – 20.3 | 8,478 Air Rune, 2,120 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Phantom Wand + Air Crush | 3.519 | 3.463 – 3.777 | 2.927 – 4.494 | 196.7 | 64% / 28% | 8,862 | 10 | 7.9 – 13.1 | 8,528 Air Rune, 2,132 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Phantom Wand + Air Crush | 3.243 | 3.195 – 3.447 | 2.695 – 3.99 | 139 | 53% / 27% | 10,350 | 11.7 | 9.3 – 15.2 | 9,156 Air Rune, 2,289 Decay Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Phantom Wand + Water Crush | 0.816 | 0.864 – 0.979 | 0.709 – 2.879 | 35 | 38% / 14% | 6,023 | 6.8 | 5.2 – 8.9 | 10,287 Water Rune, 2,572 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Phantom Wand + Air Crush | 1.711 | 1.695 – 1.812 | 1.423 – 2.094 | 68.7 | 31% / 61% | 44,439 | 50.2 | 40.3 – 65.4 | 9,919 Air Rune, 2,480 Decay Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Phantom Wand + Earth Crush | 4.586 | 4.501 – 4.922 | 3.814 – 5.758 | 196.5 | 71% / 33% | 14,826 | 16.8 | 13.2 – 21.9 | 8,530 Earth Rune, 2,132 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Phantom Wand + Earth Crush | 2.371 | 2.352 – 2.526 | 1.971 – 2.985 | 112.9 | 37% / 14% | 5,511 | 6.2 | 4.9 – 8 | 9,439 Earth Rune, 2,360 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Phantom Wand + Air Crush | 1.661 | 1.643 – 1.759 | 1.378 – 2.033 | 82.1 | 3% / 61% | 30,366 | 34.3 | 27.3 – 44.7 | 9,774 Air Rune, 2,443 Decay Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Phantom Wand + Air Crush | 4.461 | 4.372 – 4.718 | 3.714 – 5.39 | 179.2 | 74% / 32% | 9,702 | 11 | 8.6 – 14.3 | 8,718 Air Rune, 2,179 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Phantom Wand + Air Crush | 1.577 | 1.561 – 1.669 | 1.311 – 1.909 | 67.6 | 28% / 62% | 34,835 | 39.4 | 31.6 – 51.2 | 9,932 Air Rune, 2,483 Decay Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Phantom Wand + Air Crush | 1.633 | 1.619 – 1.733 | 1.36 – 1.978 | 63.6 | 26% / 17% | 14,120 | 16 | 12.8 – 20.7 | 9,975 Air Rune, 2,494 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Phantom Wand + Air Crush | 1.093 | 1.076 – 1.139 | 0.893 – 1.269 | 17.1 | 2% / 71% | 50,243 | 56.8 | 46 – 74.6 | 10,480 Air Rune, 2,620 Decay Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Phantom Wand + Water Crush | 1.398 | 1.388 – 1.472 | 1.157 – 1.653 | 33.9 | 2% / 7% | 54,913 | 62.1 | 49.9 – 81.5 | 10,298 Water Rune, 2,574 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Phantom Wand + Air Crush | 4.637 | 4.56 – 4.976 | 3.834 – 5.801 | 212.9 | 73% / 34% | 14,494 | 16.4 | 12.9 – 21.4 | 8,351 Air Rune, 2,088 Decay Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Phantom Wand + Air Crush | 1.491 | 1.482 – 1.581 | 1.239 – 1.783 | 53.3 | 25% / 67% | 55,981 | 63.3 | 50.9 – 82.5 | 10,088 Air Rune, 2,522 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Phantom Wand + Earth Crush | 0.641 | 0.679 – 0.773 | 0.557 – 1.932 | 33 | 28% / 64% | 57,860 | 65.4 | 50.7 – 85.3 | 10,308 Earth Rune, 2,577 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Phantom Wand + Air Crush | 1.738 | 1.722 – 1.843 | 1.447 – 2.099 | 63.8 | 28% / 17% | 7,990 | 9 | 7.3 – 11.7 | 9,972 Air Rune, 2,493 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Phantom Wand + Air Crush | 2.449 | 2.739 – 4.298 | 2.208 – 5.668 | 87.5 | 71% / 32% | 10,195 | 11.5 | 8.4 – 14.7 | 9,716 Air Rune, 2,429 Decay Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Phantom Wand + Air Crush | 1.515 | 1.504 – 1.598 | 1.258 – 1.792 | 51.3 | 26% / 63% | 34,071 | 38.5 | 30.9 – 50.2 | 10,109 Air Rune, 2,527 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Phantom Wand + Air Crush | 3.55 | 3.503 – 3.758 | 2.949 – 4.287 | 120.1 | 55% / 33% | 16,673 | 18.9 | 14.9 – 24.4 | 9,360 Air Rune, 2,340 Decay Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Phantom Wand + Earth Crush | 1.63 | 1.704 – 1.972 | 1.411 – 5.088 | 74.8 | 7% / 37% | 25,215 | 28.5 | 20.7 – 36.5 | 9,853 Earth Rune, 2,463 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Phantom Wand + Air Crush | 1.138 | 1.13 – 1.2 | 0.942 – 1.349 | 34.9 | 19% / 72% | 62,587 | 70.8 | 56.8 – 92.9 | 10,288 Air Rune, 2,572 Decay Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Phantom Wand + Air Crush | 1.632 | 1.72 – 1.936 | 1.423 – 4.701 | 56.7 | 69% / 4% | 20,101 | 22.7 | 17.1 – 29.5 | 10,050 Air Rune, 2,512 Decay Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Phantom Wand + Air Crush | 4.251 | 4.17 – 4.509 | 3.543 – 5.156 | 151.8 | 69% / 38% | 18,131 | 20.5 | 16.1 – 26.6 | 9,016 Air Rune, 2,254 Decay Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Phantom Wand + Earth Crush | 1.641 | 1.728 – 1.981 | 1.427 – 5.075 | 63.9 | 68% / 41% | 33,686 | 38.1 | 28.1 – 49.1 | 9,972 Earth Rune, 2,493 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Phantom Wand + Air Crush | 2.821 | 2.793 – 2.954 | 2.347 – 3.284 | 55.8 | 39% / 48% | 27,853 | 31.5 | 25.3 – 41 | 10,060 Air Rune, 2,515 Decay Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Phantom Wand + Air Crush | 1.324 | 1.317 – 1.397 | 1.096 – 1.577 | 37.8 | 22% / 67% | 63,080 | 71.3 | 57.2 – 93.5 | 10,255 Air Rune, 2,564 Decay Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Phantom Wand + Air Crush | 0.686 | 0.684 – 0.728 | 0.57 – 0.827 | 31.5 | 12% / 7% | 85,701 | 96.9 | 77.9 – 127 | 10,324 Air Rune, 2,581 Decay Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Phantom Wand + Air Crush | 4.286 | 4.228 – 4.536 | 3.559 – 5.175 | 119.8 | 67% / 44% | 24,763 | 28 | 22.1 – 36.2 | 9,364 Air Rune, 2,341 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Phantom Wand + Air Crush | 0.82 | 0.816 – 0.868 | 0.679 – 0.983 | 26.4 | 11% / 39% | 31,931 | 36.1 | 29.1 – 47.2 | 10,380 Air Rune, 2,595 Decay Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Phantom Wand + Earth Crush | 0.59 | 0.625 – 0.7 | 0.511 – 1.924 | 21.7 | 25% / 2% | 19,019 | 21.5 | 17 – 28 | 10,431 Earth Rune, 2,608 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Phantom Wand + Water Crush | 1.16 | 1.153 – 1.24 | 0.962 – 1.485 | 74.6 | 18% / 24% | 25,105 | 28.4 | 22.7 – 37 | 9,856 Water Rune, 2,464 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Phantom Wand + Air Crush | 0.991 | 1.098 – 2.551 | 0.888 – 3.306 | 26.6 | 42% / 2% | 11,729 | 13.3 | 10.2 – 17 | 10,378 Air Rune, 2,594 Decay Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Phantom Wand + Air Crush | 4.272 | 4.191 – 4.487 | 3.524 – 5.077 | 116.8 | 65% / 44% | 32,192 | 36.4 | 28.8 – 47 | 9,396 Air Rune, 2,349 Decay Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Phantom Wand + Water Crush | 0.996 | 0.984 – 1.041 | 0.819 – 1.165 | 17.3 | 14% / 77% | 90,126 | 101.9 | 82.4 – 133.7 | 10,479 Water Rune, 2,620 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Phantom Wand + Air Crush | 1.38 | 1.37 – 1.454 | 1.142 – 1.631 | 34.8 | 21% / 23% | 14,739 | 16.7 | 13.4 – 21.9 | 10,288 Air Rune, 2,572 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Phantom Wand + Air Crush | 0.808 | 0.802 – 0.849 | 0.666 – 0.946 | 21.6 | 13% / 7% | 87,065 | 98.4 | 79.5 – 128.9 | 10,431 Air Rune, 2,608 Decay Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Phantom Wand + Earth Crush | 0.968 | 1.024 – 1.151 | 0.841 – 3.433 | 31.9 | 42% / 44% | 35,843 | 40.5 | 31 – 52.9 | 10,320 Earth Rune, 2,580 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Phantom Wand + Water Crush | 1.077 | 1.068 – 1.13 | 0.89 – 1.259 | 24.3 | 16% / 76% | 85,286 | 96.4 | 77.7 – 126.2 | 10,402 Water Rune, 2,601 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Phantom Wand + Air Crush | 1.007 | 1.112 – 3.215 | 0.902 – 4.145 | 24.9 | 55% / 5% | 49,896 | 56.4 | 43.2 – 72.4 | 10,396 Air Rune, 2,599 Decay Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Phantom Wand + Earth Crush | 1.652 | 1.636 – 1.734 | 1.363 – 1.929 | 26.6 | 22% / 22% | 23,020 | 26 | 20.9 – 34 | 10,378 Earth Rune, 2,594 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Phantom Wand + Air Crush | 2.514 | 2.489 – 2.641 | 2.088 – 2.967 | 53 | 31% / 57% | 38,765 | 43.8 | 35.2 – 57.1 | 10,091 Air Rune, 2,523 Decay Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Phantom Wand + Air Crush | 0.573 | 0.632 – 1.638 | 0.512 – 2.154 | 13.4 | 29% / 77% | 71,040 | 80.3 | 63.3 – 104 | 10,521 Air Rune, 2,630 Decay Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Phantom Wand + Air Crush | 2.637 | 2.89 – 4.419 | 2.364 – 5.77 | 67.8 | 72% / 5% | 41,904 | 47.4 | 35.9 – 60.8 | 9,929 Air Rune, 2,482 Decay Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Phantom Wand + Water Crush | 1.035 | 1.153 – 1.776 | 0.927 – 2.327 | 21.1 | 28% / 28% | 32,362 | 36.6 | 29.2 – 47.6 | 10,437 Water Rune, 2,609 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Phantom Wand + Earth Crush | 1.16 | 1.216 – 1.345 | 1.003 – 3.152 | 24.4 | 37% / 5% | 53,216 | 60.2 | 47.8 – 78.5 | 10,401 Earth Rune, 2,600 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Phantom Wand + Earth Crush | 0.553 | 0.577 – 0.64 | 0.475 – 1.44 | 11.7 | 18% / 26% | 31,315 | 35.4 | 28.5 – 46.2 | 10,540 Earth Rune, 2,635 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Phantom Wand + Earth Crush | 0.488 | 0.509 – 0.564 | 0.42 – 1.204 | 10.3 | 16% / 76% | 87,172 | 98.5 | 79.5 – 128.7 | 10,555 Earth Rune, 2,639 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Phantom Wand + Air Crush | 1.159 | 1.149 – 1.215 | 0.957 – 1.354 | 24.8 | 17% / 26% | 28,890 | 32.7 | 26.3 – 42.7 | 10,397 Air Rune, 2,599 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Phantom Wand + Air Crush | 3.178 | 3.135 – 3.304 | 2.607 – 3.684 | 37.1 | 51% / 64% | 54,577 | 61.7 | 49.5 – 80.9 | 10,263 Air Rune, 2,566 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Phantom Wand + Air Crush | 3.46 | 3.419 – 3.619 | 2.872 – 4.038 | 65.4 | 5% / 59% | 69,774 | 78.9 | 63.4 – 102.5 | 9,955 Air Rune, 2,489 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Phantom Wand + Earth Crush | 0.562 | 0.588 – 0.651 | 0.483 – 1.493 | 11.3 | 19% / 26% | 32,869 | 37.2 | 29.9 – 48.5 | 10,544 Earth Rune, 2,636 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Phantom Wand + Air Crush | 3.864 | 3.801 – 4.029 | 3.192 – 4.525 | 82.8 | 57% / 53% | 55,834 | 63.1 | 50.2 – 82.1 | 9,766 Air Rune, 2,442 Decay Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Phantom Wand + Water Crush | 0.727 | 0.717 – 0.761 | 0.595 – 0.852 | 11 | 11% / 81% | 120,750 | 136.5 | 110.3 – 178.8 | 10,547 Water Rune, 2,637 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Phantom Wand + Air Crush | 0.78 | 0.776 – 0.819 | 0.645 – 0.917 | 14.3 | 12% / 79% | 121,770 | 137.7 | 111.3 – 180.7 | 10,511 Air Rune, 2,628 Decay Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Phantom Wand + Water Crush | 0.19 | 0.21 – 1.105 | 0.169 – 1.464 | 3.5 | 2% / 81% | 120,052 | 135.7 | 109.3 – 176.4 | 10,628 Water Rune, 2,657 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Phantom Wand + Air Crush | 0.778 | 0.771 – 0.816 | 0.639 – 0.914 | 13.5 | 12% / 8% | 116,469 | 131.7 | 106.4 – 172.7 | 10,520 Air Rune, 2,630 Decay Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Phantom Wand + Water Crush | 0.841 | 0.831 – 0.88 | 0.69 – 0.985 | 14.8 | 12% / 79% | 122,334 | 138.3 | 111.8 – 181.6 | 10,506 Water Rune, 2,626 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Phantom Wand + Air Crush | 3.014 | 2.977 – 3.139 | 2.474 – 3.496 | 49.1 | 43% / 61% | 68,653 | 77.6 | 62.4 – 101.3 | 10,133 Air Rune, 2,533 Decay Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Phantom Wand + Earth Crush | 1.17 | 1.16 – 1.226 | 0.963 – 1.369 | 18.8 | 16% / 3% | 32,881 | 37.2 | 30.1 – 48.8 | 10,462 Earth Rune, 2,616 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Phantom Wand + Air Crush | 2.948 | 2.909 – 3.071 | 2.419 – 3.422 | 44.1 | 43% / 62% | 86,431 | 97.7 | 78.5 – 127.9 | 10,188 Air Rune, 2,547 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Phantom Wand + Earth Crush | 2.339 | 2.312 – 2.438 | 1.917 – 2.728 | 24.6 | 3% / 59% | 76,619 | 86.6 | 69.8 – 113.3 | 10,399 Earth Rune, 2,600 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Phantom Wand + Water Crush | 0.594 | 0.656 – 2.717 | 0.53 – 3.543 | 9.8 | 41% / 66% | 76,573 | 86.6 | 67.7 – 111.3 | 10,560 Water Rune, 2,640 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Phantom Wand + Air Crush | 1.991 | 1.974 – 2.088 | 1.64 – 2.33 | 30.8 | 29% / 57% | 68,307 | 77.2 | 62.1 – 101.2 | 10,331 Air Rune, 2,583 Decay Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Phantom Wand + Earth Crush | 1.111 | 1.097 – 1.162 | 0.912 – 1.3 | 16.2 | 15% / 31% | 37,622 | 42.5 | 34.4 – 55.9 | 10,490 Earth Rune, 2,623 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Phantom Wand + Air Crush | 1.897 | 1.878 – 1.986 | 1.565 – 2.214 | 26.2 | 27% / 63% | 81,804 | 92.5 | 74.5 – 120.9 | 10,382 Air Rune, 2,595 Decay Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Phantom Wand + Earth Crush | 1.078 | 1.064 – 1.124 | 0.882 – 1.258 | 14.2 | 15% / 32% | 39,324 | 44.5 | 35.9 – 58.3 | 10,513 Earth Rune, 2,628 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Phantom Wand + Air Crush | 1.755 | 1.738 – 1.841 | 1.449 – 2.048 | 24.8 | 22% / 63% | 102,955 | 116.4 | 93.8 – 152.3 | 10,397 Air Rune, 2,599 Decay Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Phantom Wand + Earth Crush | 1.027 | 1.011 – 1.07 | 0.837 – 1.191 | 10.6 | 14% / 33% | 41,369 | 46.8 | 37.8 – 61.2 | 10,552 Earth Rune, 2,638 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Phantom Wand + Water Crush | 0.128 | 0.141 – 2.06 | 0.113 – 2.711 | 0.8 | 35% / 72% | 75,034 | 84.8 | 68.2 – 110.6 | 10,658 Water Rune, 2,664 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Phantom Wand + Air Crush | 0.744 | 0.734 – 0.779 | 0.609 – 0.873 | 9.7 | 1% / 4% | 59,575 | 67.3 | 54.4 – 88.1 | 10,562 Air Rune, 2,640 Decay Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Phantom Wand + Earth Crush | 0.628 | 0.616 – 0.652 | 0.51 – 0.729 | 2.1 | 1% / 46% | 59,492 | 67.3 | 54.2 – 87.8 | 10,643 Earth Rune, 2,661 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Phantom Wand + Water Crush | 0.528 | 0.52 – 0.55 | 0.429 – 0.614 | 5.2 | 8% / 84% | 151,008 | 170.7 | 137.7 – 222.9 | 10,610 Water Rune, 2,652 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Phantom Wand + Air Crush | 0.523 | 0.516 – 0.546 | 0.428 – 0.611 | 8.4 | 9% / 82% | 151,621 | 171.4 | 138.4 – 224.1 | 10,575 Air Rune, 2,644 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Focused | Phantom Wand + Air Crush | 0.326 | 0.338 – 0.376 | 0.282 – 0.751 | 4.5 | 1% / 42% | 69,907 | 79 | 63.7 – 103.4 | 10,618 Air Rune, 2,654 Decay Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Focused | Phantom Wand + Air Crush | 0.557 | 0.549 – 0.582 | 0.454 – 0.649 | 6.2 | 9% / 41% | 90,577 | 102.4 | 82.6 – 133.9 | 10,599 Air Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Focused | Phantom Wand + Air Crush | 0.028 | 0.031 – 2.012 | 0.025 – 2.643 | 0.2 | 33% / 7% | 129,460 | 146.4 | 117.7 – 191 | 10,665 Air Rune, 2,666 Decay Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Phantom Wand + Water Crush | 0.384 | 0.398 – 0.443 | 0.331 – 0.9 | 5.5 | 11% / 39% | 59,537 | 67.3 | 54.2 – 88 | 10,607 Water Rune, 2,652 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Focused | Phantom Wand + Air Crush | 0.489 | 0.542 – 0.928 | 0.436 – 1.229 | 7.1 | 19% / 82% | 134,413 | 152 | 122.6 – 198.4 | 10,590 Air Rune, 2,647 Decay Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Phantom Wand + Air Crush | 2.871 | 2.84 – 2.997 | 2.359 – 3.332 | 42 | 42% / 66% | 87,767 | 99.2 | 79.7 – 129.8 | 10,210 Air Rune, 2,553 Decay Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Phantom Wand + Earth Crush | 0.614 | 0.605 – 0.64 | 0.499 – 0.714 | 5.3 | 9% / 45% | 87,037 | 98.4 | 79.4 – 128.7 | 10,610 Earth Rune, 2,652 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Phantom Wand + Water Crush | 0.497 | 0.49 – 0.518 | 0.404 – 0.577 | 4.3 | 8% / 84% | 161,951 | 183.1 | 147.7 – 239 | 10,620 Water Rune, 2,655 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Phantom Wand + Air Crush | 1.401 | 1.38 – 1.46 | 1.142 – 1.628 | 12 | 19% / 85% | 161,172 | 182.2 | 147.2 – 238 | 10,536 Air Rune, 2,634 Decay Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Phantom Wand + Air Crush | 0.371 | 0.41 – 0.913 | 0.33 – 1.209 | 5.2 | 19% / 81% | 167,926 | 189.8 | 153 – 247.7 | 10,610 Air Rune, 2,653 Decay Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Phantom Wand + Air Crush | 0.369 | 0.382 – 0.423 | 0.318 – 0.666 | 3.2 | 9% / 46% | 40,095 | 45.3 | 36.5 – 59.2 | 10,632 Air Rune, 2,658 Decay Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Phantom Wand + Air Crush | 0.458 | 0.451 – 0.478 | 0.372 – 0.532 | 4.7 | 8% / 85% | 199,956 | 226.1 | 182.4 – 294.9 | 10,615 Air Rune, 2,654 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | Phantom Wand + Air Crush | 2.712 | 2.676 – 2.815 | 2.214 – 3.146 | 29.1 | 41% / 67% | 138,566 | 156.7 | 126 – 205 | 10,351 Air Rune, 2,588 Decay Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Focused | Phantom Wand + Air Crush | 0.217 | 0.24 – 2.001 | 0.193 – 2.634 | 2.2 | 32% / 72% | 111,355 | 125.9 | 101.3 – 163.5 | 10,642 Air Rune, 2,661 Decay Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Phantom Wand + Air Crush | 1.148 | 1.131 – 1.197 | 0.936 – 1.335 | 10.5 | 17% / 72% | 132,737 | 150.1 | 121.2 – 196.4 | 10,552 Air Rune, 2,638 Decay Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Phantom Wand + Air Crush | 0.941 | 1.063 – 2.307 | 0.861 – 3.051 | 3.4 | 48% / 74% | 139,114 | 157.3 | 126.6 – 205.3 | 10,630 Air Rune, 2,658 Decay Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Phantom Wand + Air Crush | 0.317 | 0.327 – 0.358 | 0.273 – 0.483 | 1.5 | 7% / 56% | 116,312 | 131.5 | 105.9 – 171.7 | 10,650 Air Rune, 2,663 Decay Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Phantom Wand + Air Crush | 0.4 | 0.415 – 0.461 | 0.345 – 0.894 | 5.4 | 12% / 4% | 77,135 | 87.2 | 70.3 – 114.1 | 10,608 Air Rune, 2,652 Decay Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Phantom Wand + Air Crush | 0.425 | 0.418 – 0.443 | 0.345 – 0.494 | 3.9 | 7% / 48% | 119,999 | 135.7 | 109.4 – 177.4 | 10,624 Air Rune, 2,656 Decay Rune | 0.02 | Windy Plains |
| Black Dragon | 85 | Focused | Phantom Wand + Water Crush | 0.4 | 0.394 – 0.417 | 0.325 – 0.465 | 3.5 | 7% / 86% | 191,003 | 215.9 | 174.2 – 281.3 | 10,629 Water Rune, 2,657 Decay Rune | 2.67 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Phantom Wand + Air Crush | 0.437 | 0.43 – 0.455 | 0.355 – 0.507 | 3.7 | 8% / 85% | 226,902 | 256.5 | 206.9 – 334.7 | 10,627 Air Rune, 2,657 Decay Rune | 0.93 | Windy Plains |
| Blood Imp | 86 | Focused | Phantom Wand + Air Crush | 1.876 | 1.846 – 1.955 | 1.532 – 2.178 | 16.3 | 29% / 72% | 130,728 | 147.8 | 119.5 – 194.1 | 10,490 Air Rune, 2,622 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Phantom Wand + Water Crush | 0.591 | 0.58 – 0.615 | 0.48 – 0.685 | 4.9 | 9% / 48% | 101,081 | 114.3 | 92.2 – 149.5 | 10,613 Water Rune, 2,653 Decay Rune | 0.26 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Phantom Wand + Water Crush | 1.166 | 1.149 – 1.215 | 0.95 – 1.353 | 9.1 | 16% / 73% | 142,442 | 161 | 130 – 210.6 | 10,568 Water Rune, 2,642 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Phantom Wand + Air Crush | 1.778 | 1.749 – 1.853 | 1.451 – 2.063 | 13.4 | 29% / 72% | 148,634 | 168 | 135.8 – 220.4 | 10,520 Air Rune, 2,630 Decay Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Focused | Phantom Wand + Water Crush | 0.362 | 0.356 – 0.378 | 0.294 – 0.421 | 2.7 | 6% / 86% | 198,784 | 224.7 | 181.2 – 292.6 | 10,638 Water Rune, 2,659 Decay Rune | 4.8 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Phantom Wand + Earth Crush | 1.969 | 1.936 – 2.049 | 1.606 – 2.284 | 13 | 28% / 73% | 153,461 | 173.5 | 140.2 – 227.5 | 10,526 Earth Rune, 2,631 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | Phantom Wand + Earth Crush | 2.425 | 2.38 – 2.519 | 1.981 – 2.814 | 19.9 | 33% / 69% | 154,117 | 174.2 | 141 – 228.4 | 10,451 Earth Rune, 2,613 Decay Rune | 0.01 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Phantom Wand + Air Crush | 0.332 | 0.326 – 0.345 | 0.269 – 0.385 | 2.2 | 7% / 86% | 212,112 | 239.8 | 193.3 – 312.1 | 10,643 Air Rune, 2,661 Decay Rune | 5.12 | Bloodlands |
| Blood Summoner | 90 | Focused | Phantom Wand + Earth Crush | 0.523 | 0.514 – 0.545 | 0.425 – 0.607 | 3.5 | 8% / 52% | 119,867 | 135.5 | 109.3 – 177.2 | 10,629 Earth Rune, 2,657 Decay Rune | 0.93 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Phantom Wand + Earth Crush | 0.47 | 0.462 – 0.49 | 0.382 – 0.546 | 3.7 | 8% / 83% | 199,246 | 225.3 | 181.7 – 294.1 | 10,626 Earth Rune, 2,656 Decay Rune | 7.69 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Phantom Wand + Water Crush | 0.295 | 0.289 – 0.305 | 0.239 – 0.342 | 0.6 | 5% / 88% | 197,101 | 222.8 | 179.6 – 289.7 | 10,660 Water Rune, 2,665 Decay Rune | 4.86 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Phantom Wand + Earth Crush | 0.573 | 0.564 – 0.597 | 0.466 – 0.665 | 4.4 | 9% / 49% | 114,105 | 129 | 104.1 – 168.8 | 10,619 Earth Rune, 2,655 Decay Rune | 2.27 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Phantom Wand + Earth Crush | 2.299 | 2.258 – 2.393 | 1.879 – 2.667 | 17.6 | 32% / 7% | 163,430 | 184.8 | 149.5 – 242.5 | 10,475 Earth Rune, 2,619 Decay Rune | 0.58 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Phantom Wand + Earth Crush | 0.426 | 0.417 – 0.441 | 0.345 – 0.494 | 1.5 | 7% / 59% | 121,774 | 137.7 | 111 – 179.8 | 10,651 Earth Rune, 2,663 Decay Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Phantom Wand + Earth Crush | 1.266 | 1.247 – 1.319 | 1.031 – 1.469 | 9.3 | 18% / 69% | 164,630 | 186.1 | 150.3 – 243.4 | 10,566 Earth Rune, 2,641 Decay Rune | 0.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Phantom Wand + Air Crush | 0.367 | 0.361 – 0.383 | 0.299 – 0.426 | 3.2 | 6% / 86% | 277,398 | 313.6 | 252.9 – 408.5 | 10,632 Air Rune, 2,658 Decay Rune | 26.54 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Phantom Wand + Air Crush | 0 | 0 – 1.308 | 0 – 1.715 | — | 23% / 78% |  |  | 124.3 – 206.6 | 0 Air Rune, 0 Decay Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Phantom Wand + Air Crush | 0.07 | 0.078 – 0.758 | 0.062 – 0.997 | 0.6 | 15% / 75% | 150,939 | 170.6 | 137.2 – 222.9 | 10,661 Air Rune, 2,665 Decay Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Phantom Wand + Air Crush | 0.281 | 0.275 – 0.291 | 0.228 – 0.326 | 0.9 | 6% / 87% | 188,615 | 213.2 | 171.9 – 277.3 | 10,657 Air Rune, 2,664 Decay Rune | 2.92 | Storm Valley |
| Storm Elemental | 92 | Focused | Phantom Wand + Air Crush | 0.401 | 0.394 – 0.418 | 0.326 – 0.465 | 3.3 | 7% / 55% | 98,092 | 110.9 | 89.4 – 145 | 10,631 Air Rune, 2,658 Decay Rune | 0 | Storm Valley |
| Storm Fang | 92 | Focused | Phantom Wand + Air Crush | 1.666 | 1.642 – 1.736 | 1.36 – 1.933 | 14.5 | 26% / 75% | 169,956 | 192.1 | 155.4 – 252.2 | 10,509 Air Rune, 2,627 Decay Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Focused | Phantom Wand + Air Crush | 0.3 | 0.296 – 0.313 | 0.244 – 0.349 | 2.8 | 6% / 87% | 212,578 | 240.3 | 193.8 – 312.9 | 10,637 Air Rune, 2,659 Decay Rune | 2.21 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Phantom Wand + Air Crush | 0.36 | 0.354 – 0.375 | 0.292 – 0.417 | 3 | 6% / 85% | 245,810 | 277.9 | 224.1 – 361.9 | 10,634 Air Rune, 2,659 Decay Rune | 24.8 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Phantom Wand + Air Crush | 1.031 | 1.015 – 1.075 | 0.839 – 1.196 | 8.7 | 14% / 76% | 155,440 | 175.7 | 141.9 – 229.8 | 10,572 Air Rune, 2,643 Decay Rune | 4.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Phantom Wand + Air Crush | 1.635 | 1.609 – 1.703 | 1.335 – 1.897 | 14.5 | 26% / 74% | 150,783 | 170.5 | 137.8 – 223.8 | 10,509 Air Rune, 2,627 Decay Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Phantom Wand + Water Crush | 0.123 | 0.137 – 0.659 | 0.11 – 0.875 | 1.3 | 13% / 86% | 189,788 | 214.6 | 172.6 – 279.1 | 10,653 Water Rune, 2,663 Decay Rune | 8.3 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Phantom Wand + Water Crush | 0.151 | 0.167 – 0.862 | 0.134 – 1.142 | 1.5 | 15% / 51% | 105,051 | 118.8 | 95.5 – 155 | 10,650 Water Rune, 2,662 Decay Rune | 2.15 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Phantom Wand + Air Crush | 0.434 | 0.428 – 0.453 | 0.353 – 0.505 | 3.5 | 7% / 57% | 153,273 | 173.3 | 139.8 – 226.6 | 10,628 Air Rune, 2,657 Decay Rune | 8.99 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Phantom Wand + Earth Crush | 0.972 | 0.956 – 1.012 | 0.79 – 1.127 | 4.9 | 14% / 76% | 141,589 | 160.1 | 129.1 – 209.4 | 10,613 Earth Rune, 2,653 Decay Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Phantom Wand + Water Crush | 0.243 | 0.269 – 1.821 | 0.216 – 2.401 | 2.4 | 3% / 74% | 142,961 | 161.6 | 130.1 – 210.4 | 10,641 Water Rune, 2,660 Decay Rune | 0.65 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Phantom Wand + Water Crush | 0.026 | 0.029 – 0.695 | 0.023 – 0.921 | 0.2 | 14% / 85% | 190,139 | 215 | 172.8 – 279.4 | 10,664 Water Rune, 2,666 Decay Rune | 9.11 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Phantom Wand + Water Crush | 0.059 | 0.065 – 0.802 | 0.052 – 1.065 | 0.5 | 15% / 52% | 87,306 | 98.7 | 79.4 – 128.9 | 10,661 Water Rune, 2,665 Decay Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Phantom Wand + Earth Crush | 1.782 | 1.748 – 1.85 | 1.451 – 2.064 | 9.3 | 25% / 74% | 178,093 | 201.3 | 162.6 – 263.3 | 10,566 Earth Rune, 2,642 Decay Rune | 1.2 | Drowned Abyss |
| Drowned One | 95 | Focused | Phantom Wand + Earth Crush | 0.464 | 0.456 – 0.483 | 0.377 – 0.538 | 2.8 | 7% / 55% | 143,077 | 161.8 | 130.4 – 211.4 | 10,636 Earth Rune, 2,659 Decay Rune | 3.71 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Phantom Wand + Earth Crush | 0.339 | 0.333 – 0.352 | 0.275 – 0.393 | 2 | 6% / 86% | 188,895 | 213.6 | 172.2 – 277.9 | 10,645 Earth Rune, 2,661 Decay Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Phantom Wand + Earth Crush | 0.459 | 0.451 – 0.478 | 0.373 – 0.533 | 2.3 | 7% / 56% | 126,574 | 143.1 | 115.4 – 186.9 | 10,642 Earth Rune, 2,660 Decay Rune | 3.58 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Phantom Wand + Earth Crush | 0.342 | 0.334 – 0.353 | 0.277 – 0.396 | 0.2 | 6% / 65% | 88,239 | 99.8 | 80.4 – 130.3 | 10,664 Earth Rune, 2,666 Decay Rune | 0 | Kraken's Domain (dungeon) |

### Mốc 90

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Spectre Staff + Air Torrent | 1.061 | 1.02 – 1.23 | 0.794 – 6.798 | 477.4 | 94% / 2% | 6 | 0 | 0 – 0 | 5,040 Air Rune, 560 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Spectre Staff + Air Torrent | 1.058 | 1.017 – 1.226 | 0.792 – 5.524 | 476.1 | 93% / 2% | 29 | 0 | 0 – 0 | 5,053 Air Rune, 562 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Spectre Staff + Air Torrent | 1.053 | 1.012 – 1.219 | 0.789 – 7.113 | 473.8 | 93% / 1% | 14 | 0 | 0 – 0 | 5,076 Air Rune, 564 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Spectre Staff + Air Torrent | 2.048 | 1.962 – 2.357 | 1.545 – 6.939 | 460.8 | 93% / 3% | 26 | 0 | 0 – 0 | 5,206 Air Rune, 578 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Spectre Staff + Air Torrent | 1.981 | 1.897 – 2.267 | 1.5 – 5.735 | 445.6 | 92% / 3% | 59 | 0.1 | 0.1 – 0.1 | 5,358 Air Rune, 595 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Spectre Staff + Air Torrent | 2.49 | 2.378 – 2.845 | 1.886 – 7.085 | 448.2 | 93% / 4% | 35 | 0 | 0 – 0.1 | 5,332 Air Rune, 592 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Spectre Staff + Fire Crush | 2.85 | 2.734 – 3.232 | 2.172 – 6.883 | 427.5 | 91% / 3% | 71 | 0.1 | 0.1 – 0.1 | 4,924 Fire Rune, 1,231 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Spectre Staff + Air Torrent | 2.457 | 2.349 – 2.806 | 1.862 – 8.077 | 442.2 | 92% / 5% | 115 | 0.1 | 0.1 – 0.2 | 5,393 Air Rune, 599 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Spectre Staff + Air Torrent | 3.287 | 3.156 – 3.72 | 2.509 – 7.306 | 422.6 | 92% / 5% | 73 | 0.1 | 0.1 – 0.1 | 5,588 Air Rune, 621 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Spectre Staff + Water Crush | 2.688 | 2.622 – 3.055 | 2.081 – 6.046 | 403.2 | 85% / 8% | 522 | 0.6 | 0.4 – 0.8 | 5,140 Water Rune, 1,285 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Spectre Staff + Air Torrent | 5.745 | 5.567 – 6.294 | 4.573 – 8.053 | 323.1 | 91% / 8% | 210 | 0.2 | 0.2 – 0.3 | 6,584 Air Rune, 732 Blood Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Spectre Staff + Air Torrent | 3.675 | 3.536 – 4.164 | 2.826 – 7.25 | 413.5 | 9% / 6% | 155 | 0.2 | 0.1 – 0.2 | 5,680 Air Rune, 631 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Spectre Staff + Earth Crush | 3.173 | 3.064 – 3.607 | 2.449 – 6.745 | 408 | 87% / 5% | 266 | 0.3 | 0.2 – 0.4 | 5,097 Earth Rune, 1,274 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Spectre Staff + Water Crush | 4.835 | 4.684 – 5.421 | 3.884 – 7.444 | 334.7 | 84% / 7% | 638 | 0.7 | 0.5 – 0.9 | 5,749 Water Rune, 1,437 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Spectre Staff + Fire Crush | 3.763 | 3.64 – 4.225 | 3.012 – 6.152 | 338.7 | 78% / 16% | 3,309 | 3.6 | 2.7 – 4.9 | 5,714 Fire Rune, 1,429 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Spectre Staff + Fire Crush | 4.086 | 3.994 – 4.468 | 3.322 – 5.946 | 262.6 | 67% / 14% | 5,059 | 5.5 | 4.2 – 7.2 | 6,391 Fire Rune, 1,598 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Spectre Staff + Air Torrent | 5.633 | 5.451 – 6.218 | 4.464 – 8.206 | 338 | 89% / 1% | 678 | 0.7 | 0.6 – 1 | 6,436 Air Rune, 715 Blood Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Spectre Staff + Earth Crush | 4.231 | 4.12 – 4.786 | 3.279 – 7.595 | 380.8 | 86% / 12% | 1,452 | 1.6 | 1.2 – 2.2 | 5,340 Earth Rune, 1,335 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Spectre Staff + Water Crush | 6.02 | 5.913 – 6.445 | 5.011 – 7.609 | 180.6 | 75% / 11% | 2,006 | 2.2 | 1.7 – 2.8 | 7,120 Water Rune, 1,780 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Spectre Staff + Fire Crush | 4.143 | 4.081 – 4.463 | 3.446 – 5.597 | 196.2 | 57% / 19% | 8,773 | 9.5 | 7.5 – 12.4 | 6,981 Fire Rune, 1,745 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Spectre Staff + Fire Crush | 5.351 | 5.236 – 5.859 | 4.341 – 7.511 | 267.6 | 76% / 1% | 2,032 | 2.2 | 1.7 – 2.9 | 6,347 Fire Rune, 1,587 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Spectre Staff + Earth Crush | 4.765 | 4.657 – 5.265 | 3.859 – 7.064 | 306.4 | 76% / 1% | 2,376 | 2.6 | 2 – 3.5 | 6,002 Earth Rune, 1,500 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Spectre Staff + Air Torrent | 3.355 | 3.289 – 3.659 | 2.739 – 4.866 | 251.6 | 57% / 21% | 6,532 | 7 | 5.5 – 9.3 | 7,300 Air Rune, 811 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Spectre Staff + Fire Crush | 4.708 | 4.631 – 5.058 | 3.918 – 6.219 | 184.2 | 63% / 27% | 15,485 | 16.7 | 13.1 – 21.8 | 7,088 Fire Rune, 1,772 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Spectre Staff + Air Torrent | 4.279 | 4.216 – 4.579 | 3.575 – 5.435 | 160.5 | 56% / 26% | 10,850 | 11.7 | 9.2 – 15.2 | 8,212 Air Rune, 912 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Spectre Staff + Air Torrent | 4.752 | 4.645 – 5.316 | 3.849 – 7.221 | 305.5 | 72% / 13% | 3,404 | 3.7 | 2.8 – 5 | 6,761 Air Rune, 751 Blood Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Spectre Staff + Fire Crush | 6.69 | 6.57 – 7.232 | 5.489 – 8.971 | 240.8 | 81% / 17% | 3,665 | 4 | 3.1 – 5.2 | 6,585 Fire Rune, 1,646 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Spectre Staff + Air Torrent | 3.771 | 4.344 – 5.272 | 3.4 – 7.141 | 135.8 | 77% / 28% | 6,957 | 7.5 | 5.6 – 9.4 | 8,460 Air Rune, 940 Blood Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Spectre Staff + Fire Crush | 6.587 | 6.491 – 7.125 | 5.43 – 8.741 | 219.6 | 77% / 2% | 8,522 | 9.2 | 7.2 – 12 | 6,774 Fire Rune, 1,694 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Spectre Staff + Fire Crush | 6.666 | 6.517 – 7.272 | 5.425 – 9.087 | 260.8 | 85% / 18% | 5,076 | 5.5 | 4.3 – 7.2 | 6,407 Fire Rune, 1,602 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Spectre Staff + Air Torrent | 6.881 | 6.77 – 7.414 | 5.706 – 8.958 | 206.4 | 82% / 17% | 5,955 | 6.4 | 5.1 – 8.4 | 7,752 Air Rune, 861 Blood Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Spectre Staff + Water Crush | 1.718 | 1.82 – 2.106 | 1.506 – 6.569 | 51.5 | 67% / 16% | 6,577 | 7.1 | 5.2 – 9.2 | 8,269 Water Rune, 2,067 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Spectre Staff + Air Torrent | 4.354 | 4.31 – 4.618 | 3.63 – 5.348 | 122.5 | 53% / 31% | 20,647 | 22.2 | 17.6 – 28.8 | 8,592 Air Rune, 955 Blood Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Spectre Staff + Earth Crush | 6.669 | 6.568 – 7.177 | 5.539 – 8.595 | 200.1 | 74% / 21% | 8,979 | 9.7 | 7.7 – 12.7 | 6,947 Earth Rune, 1,737 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Spectre Staff + Earth Crush | 5.562 | 5.46 – 5.97 | 4.625 – 7.14 | 185.4 | 66% / 16% | 5,581 | 6 | 4.7 – 7.8 | 7,078 Earth Rune, 1,770 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Spectre Staff + Air Torrent | 4.096 | 4.04 – 4.359 | 3.406 – 5.137 | 141.8 | 52% / 3% | 13,904 | 15 | 11.9 – 19.4 | 8,399 Air Rune, 933 Blood Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Spectre Staff + Fire Crush | 7.117 | 7.009 – 7.634 | 5.911 – 8.996 | 200.2 | 77% / 21% | 6,039 | 6.5 | 5.1 – 8.5 | 6,946 Fire Rune, 1,737 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Spectre Staff + Air Torrent | 4.037 | 3.992 – 4.28 | 3.364 – 4.947 | 121.1 | 49% / 32% | 16,424 | 17.7 | 14 – 22.9 | 8,606 Air Rune, 956 Blood Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Spectre Staff + Fire Crush | 4.994 | 4.933 – 5.31 | 4.15 – 6.22 | 136.2 | 54% / 2% | 14,245 | 15.3 | 12.2 – 19.9 | 7,516 Fire Rune, 1,879 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Spectre Staff + Air Torrent | 2.942 | 2.916 – 3.085 | 2.422 – 3.445 | 32.3 | 34% / 44% | 30,045 | 32.4 | 26 – 42.5 | 9,495 Air Rune, 1,055 Blood Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Spectre Staff + Water Crush | 4.01 | 3.97 – 4.234 | 3.324 – 4.76 | 68.1 | 42% / 43% | 31,451 | 33.9 | 27.2 – 44.1 | 8,121 Water Rune, 2,030 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Spectre Staff + Air Torrent | 6.932 | 6.828 – 7.511 | 5.71 – 9.352 | 222.8 | 76% / 21% | 8,730 | 9.4 | 7.4 – 12.3 | 7,588 Air Rune, 843 Blood Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Spectre Staff + Fire Crush | 4.605 | 4.55 – 4.871 | 3.832 – 5.621 | 115.1 | 52% / 38% | 28,668 | 30.9 | 24.4 – 39.9 | 7,703 Fire Rune, 1,926 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Spectre Staff + Earth Crush | 1.368 | 1.452 – 1.676 | 1.198 – 4.427 | 49.3 | 49% / 34% | 29,306 | 31.6 | 23.7 – 41.1 | 8,289 Earth Rune, 2,072 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Spectre Staff + Fire Crush | 5.262 | 5.198 – 5.596 | 4.373 – 6.534 | 135.3 | 57% / 2% | 8,197 | 8.8 | 7 – 11.4 | 7,524 Fire Rune, 1,881 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Spectre Staff + Air Torrent | 5.343 | 6.033 – 7.393 | 4.825 – 9.827 | 133.6 | 86% / 21% | 6,070 | 6.5 | 4.9 – 8.2 | 8,481 Air Rune, 942 Blood Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Spectre Staff + Fire Crush | 3.979 | 3.938 – 4.203 | 3.302 – 4.875 | 94.2 | 45% / 34% | 17,443 | 18.8 | 14.9 – 24.2 | 7,889 Fire Rune, 1,972 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Spectre Staff + Air Torrent | 7.583 | 7.448 – 8.064 | 6.312 – 9.306 | 179.6 | 82% / 22% | 9,748 | 10.5 | 8.3 – 13.7 | 8,020 Air Rune, 891 Blood Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Spectre Staff + Earth Crush | 2.086 | 2.201 – 2.605 | 1.812 – 7.382 | 67 | 73% / 23% | 15,527 | 16.7 | 12.1 – 21.5 | 8,131 Earth Rune, 2,033 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Spectre Staff + Air Torrent | 2.931 | 2.905 – 3.108 | 2.441 – 3.539 | 62.8 | 33% / 45% | 37,158 | 40 | 32.2 – 52 | 9,190 Air Rune, 1,021 Blood Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Spectre Staff + Air Torrent | 2.183 | 2.313 – 2.656 | 1.905 – 7.497 | 53.1 | 72% / 26% | 12,912 | 13.9 | 10.3 – 18 | 9,287 Air Rune, 1,032 Blood Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Spectre Staff + Air Torrent | 6.674 | 6.569 – 7.098 | 5.565 – 8.331 | 166.8 | 72% / 24% | 10,875 | 11.7 | 9.2 – 15.2 | 8,148 Air Rune, 905 Blood Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Spectre Staff + Earth Crush | 2.137 | 2.261 – 2.616 | 1.862 – 7.509 | 58.3 | 71% / 27% | 21,704 | 23.4 | 17.2 – 30.2 | 8,209 Earth Rune, 2,052 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Spectre Staff + Air Torrent | 7.967 | 7.826 – 8.381 | 6.59 – 9.545 | 110.3 | 77% / 31% | 16,322 | 17.6 | 13.9 – 22.7 | 8,714 Air Rune, 968 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Spectre Staff + Air Torrent | 3.519 | 3.478 – 3.706 | 2.917 – 4.169 | 70.4 | 39% / 39% | 35,119 | 37.9 | 30.3 – 49.3 | 9,114 Air Rune, 1,013 Blood Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Spectre Staff + Air Torrent | 1.71 | 1.701 – 1.823 | 1.429 – 2.136 | 55 | 2% / 41% | 48,478 | 52.2 | 42 – 68 | 9,268 Air Rune, 1,030 Blood Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Spectre Staff + Fire Crush | 7.154 | 7.041 – 7.606 | 5.946 – 8.698 | 140 | 7% / 29% | 15,497 | 16.7 | 13.2 – 21.6 | 7,482 Fire Rune, 1,870 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Spectre Staff + Air Torrent | 4.223 | 4.179 – 4.459 | 3.504 – 5.174 | 95 | 41% / 25% | 18,660 | 20.1 | 15.9 – 25.9 | 8,867 Air Rune, 985 Blood Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Spectre Staff + Earth Crush | 1.53 | 1.622 – 1.838 | 1.333 – 5.506 | 39.3 | 52% / 23% | 20,790 | 22.4 | 16.9 – 29.1 | 8,377 Earth Rune, 2,094 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Spectre Staff + Water Crush | 3.144 | 3.114 – 3.393 | 2.614 – 4.292 | 141.5 | 38% / 27% | 25,560 | 27.6 | 21.8 – 35.7 | 7,468 Water Rune, 1,867 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Spectre Staff + Air Torrent | 3.613 | 4.03 – 6.123 | 3.255 – 8.097 | 67.7 | 69% / 23% | 12,497 | 13.5 | 10.2 – 17.3 | 9,140 Air Rune, 1,016 Blood Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Spectre Staff + Air Torrent | 6.865 | 6.768 – 7.277 | 5.699 – 8.294 | 131.5 | 68% / 28% | 19,446 | 21 | 16.6 – 27.1 | 8,502 Air Rune, 945 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Spectre Staff + Water Crush | 2.922 | 2.9 – 3.074 | 2.419 – 3.431 | 35.5 | 3% / 56% | 63,102 | 68 | 54.6 – 89.3 | 8,411 Water Rune, 2,103 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Spectre Staff + Fire Crush | 4.593 | 4.53 – 4.81 | 3.797 – 5.447 | 81 | 44% / 26% | 15,422 | 16.6 | 13.2 – 21.6 | 8,006 Fire Rune, 2,002 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Spectre Staff + Air Torrent | 2.095 | 2.087 – 2.222 | 1.737 – 2.507 | 39.3 | 23% / 44% | 52,931 | 57 | 45.8 – 74.7 | 9,425 Air Rune, 1,047 Blood Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Spectre Staff + Earth Crush | 2.188 | 2.316 – 2.627 | 1.912 – 8.414 | 50.5 | 78% / 28% | 22,143 | 23.9 | 17.6 – 30.9 | 8,278 Earth Rune, 2,070 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Spectre Staff + Water Crush | 3.136 | 3.108 – 3.299 | 2.602 – 3.707 | 49.5 | 33% / 54% | 58,216 | 62.7 | 50.4 – 81.9 | 8,287 Water Rune, 2,072 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Spectre Staff + Air Torrent | 3.618 | 4.026 – 6.957 | 3.246 – 9.092 | 62.6 | 82% / 32% | 30,416 | 32.8 | 24.6 – 41.9 | 9,191 Air Rune, 1,021 Blood Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Spectre Staff + Earth Crush | 4.968 | 4.92 – 5.203 | 4.133 – 5.821 | 55.9 | 47% / 26% | 24,871 | 26.8 | 21.6 – 34.9 | 8,230 Earth Rune, 2,058 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Spectre Staff + Air Torrent | 8.27 | 8.167 – 8.77 | 6.869 – 9.992 | 122 | 73% / 39% | 23,485 | 25.3 | 20 – 32.7 | 8,597 Air Rune, 955 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Spectre Staff + Air Torrent | 2.641 | 2.915 – 4.771 | 2.369 – 6.249 | 43.2 | 57% / 56% | 49,502 | 53.4 | 41.2 – 68.7 | 9,386 Air Rune, 1,043 Blood Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Spectre Staff + Air Torrent | 5.263 | 5.838 – 7.265 | 4.744 – 9.539 | 94.7 | 76% / 32% | 25,023 | 27 | 20.4 – 34.4 | 8,870 Air Rune, 986 Blood Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Spectre Staff + Water Crush | 3.549 | 3.93 – 5.029 | 3.186 – 6.487 | 50.7 | 57% / 32% | 34,984 | 37.7 | 29.6 – 48.7 | 8,276 Water Rune, 2,069 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Spectre Staff + Earth Crush | 2.955 | 3.122 – 3.467 | 2.578 – 8.842 | 43.6 | 76% / 33% | 33,040 | 35.6 | 27.1 – 46.3 | 8,339 Earth Rune, 2,085 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Spectre Staff + Earth Crush | 1.465 | 1.536 – 1.702 | 1.266 – 4.322 | 21.6 | 38% / 29% | 34,127 | 36.8 | 29.2 – 48 | 8,535 Earth Rune, 2,134 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Spectre Staff + Earth Crush | 1.075 | 1.125 – 1.248 | 0.927 – 3.004 | 15.9 | 29% / 53% | 60,011 | 64.7 | 51.8 – 84.4 | 8,586 Earth Rune, 2,146 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Spectre Staff + Fire Crush | 3.819 | 3.79 – 4.047 | 3.179 – 4.559 | 57.3 | 37% / 3% | 30,734 | 33.1 | 26.6 – 43.1 | 8,218 Fire Rune, 2,054 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Spectre Staff + Fire Crush | 5.689 | 5.617 – 5.923 | 4.67 – 6.599 | 46.5 | 54% / 48% | 39,597 | 42.7 | 34.3 – 55.8 | 8,313 Fire Rune, 2,078 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Spectre Staff + Fire Crush | 5.967 | 5.889 – 6.257 | 4.938 – 7.056 | 79 | 54% / 42% | 47,288 | 51 | 40.6 – 66.5 | 8,025 Fire Rune, 2,006 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Spectre Staff + Earth Crush | 1.51 | 1.583 – 1.755 | 1.304 – 4.533 | 21.2 | 4% / 3% | 36,301 | 39.1 | 31 – 51 | 8,538 Earth Rune, 2,135 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Spectre Staff + Air Torrent | 6.236 | 6.149 – 6.573 | 5.157 – 7.481 | 93.5 | 61% / 34% | 34,418 | 37.1 | 29.4 – 47.9 | 8,882 Air Rune, 987 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Spectre Staff + Water Crush | 2.201 | 2.179 – 2.307 | 1.817 – 2.57 | 23.3 | 22% / 65% | 93,810 | 101.1 | 81.5 – 132.3 | 8,520 Water Rune, 2,130 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Spectre Staff + Air Torrent | 2.16 | 2.142 – 2.27 | 1.788 – 2.527 | 27.8 | 2% / 61% | 91,100 | 98.2 | 79 – 128.4 | 9,540 Air Rune, 1,060 Blood Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Spectre Staff + Water Crush | 1.028 | 1.139 – 3.335 | 0.919 – 4.341 | 13.4 | 41% / 66% | 94,403 | 101.7 | 79.7 – 131.3 | 8,608 Water Rune, 2,152 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Spectre Staff + Air Torrent | 2.123 | 2.11 – 2.23 | 1.757 – 2.506 | 25.8 | 2% / 62% | 88,264 | 95.1 | 76.6 – 124.4 | 9,560 Air Rune, 1,062 Blood Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Spectre Staff + Water Crush | 2.468 | 2.451 – 2.597 | 2.043 – 2.913 | 30.4 | 26% / 61% | 90,993 | 98.1 | 78.9 – 128.5 | 8,457 Water Rune, 2,114 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Spectre Staff + Air Torrent | 4.98 | 4.931 – 5.218 | 4.144 – 5.856 | 56.7 | 46% / 42% | 45,621 | 49.2 | 39.5 – 64 | 9,250 Air Rune, 1,028 Blood Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Spectre Staff + Earth Crush | 3.593 | 3.56 – 3.782 | 2.975 – 4.213 | 40.4 | 34% / 34% | 35,907 | 38.7 | 31.1 – 50.7 | 8,368 Earth Rune, 2,092 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Spectre Staff + Fire Crush | 5.122 | 5.073 – 5.374 | 4.257 – 6.037 | 53.6 | 46% / 44% | 58,527 | 63.1 | 50.7 – 82.2 | 8,250 Fire Rune, 2,063 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Empowered | Spectre Staff + Earth Crush | 3.514 | 3.481 – 3.689 | 2.901 – 4.103 | 25.9 | 31% / 39% | 49,877 | 53.8 | 43.3 – 70.3 | 8,497 Earth Rune, 2,124 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Spectre Staff + Water Crush | 2.668 | 2.936 – 7.205 | 2.39 – 9.277 | 30.8 | 77% / 5% | 55,408 | 59.7 | 45.8 – 76.5 | 8,453 Water Rune, 2,113 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Spectre Staff + Air Torrent | 7.37 | 7.258 – 7.71 | 6.097 – 8.672 | 79.9 | 71% / 39% | 42,788 | 46.1 | 36.8 – 60.1 | 9,018 Air Rune, 1,002 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Spectre Staff + Earth Crush | 3.43 | 3.4 – 3.594 | 2.832 – 4.019 | 35.1 | 33% / 36% | 41,235 | 44.4 | 35.7 – 58.3 | 8,415 Earth Rune, 2,104 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Spectre Staff + Air Torrent | 7.452 | 7.359 – 7.76 | 6.178 – 8.643 | 72.1 | 7% / 46% | 55,132 | 59.4 | 47.6 – 77.4 | 9,096 Air Rune, 1,011 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Spectre Staff + Earth Crush | 3.324 | 3.294 – 3.486 | 2.739 – 3.886 | 30.5 | 32% / 37% | 43,210 | 46.6 | 37.5 – 61 | 8,456 Earth Rune, 2,114 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Spectre Staff + Air Torrent | 7.639 | 7.537 – 8.006 | 6.329 – 8.974 | 75.5 | 65% / 46% | 69,257 | 74.6 | 59.7 – 97.4 | 9,062 Air Rune, 1,007 Blood Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Spectre Staff + Earth Crush | 3.182 | 3.142 – 3.326 | 2.622 – 3.716 | 22.9 | 31% / 38% | 45,658 | 49.2 | 39.7 – 64.4 | 8,524 Earth Rune, 2,131 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Spectre Staff + Water Crush | 1.273 | 1.406 – 6.471 | 1.132 – 8.481 | 5.7 | 75% / 59% | 59,809 | 64.5 | 51.3 – 83.5 | 8,676 Water Rune, 2,169 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Spectre Staff + Air Torrent | 2.513 | 2.492 – 2.637 | 2.074 – 2.938 | 22.9 | 22% / 45% | 64,853 | 69.9 | 56.4 – 91.5 | 9,590 Air Rune, 1,066 Blood Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Spectre Staff + Earth Crush | 2.055 | 2.014 – 2.128 | 1.671 – 2.384 | 4.9 | 21% / 52% | 65,621 | 70.7 | 57.1 – 92.5 | 8,683 Earth Rune, 2,171 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Spectre Staff + Water Crush | 1.617 | 1.595 – 1.687 | 1.319 – 1.887 | 11.2 | 17% / 71% | 125,364 | 135.1 | 109.2 – 176.9 | 8,628 Water Rune, 2,157 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Spectre Staff + Fire Crush | 1.48 | 1.469 – 1.553 | 1.224 – 1.736 | 16.6 | 15% / 68% | 122,896 | 132.4 | 107.2 – 173.9 | 8,579 Fire Rune, 2,145 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Spectre Staff + Air Torrent | 0.925 | 0.966 – 1.069 | 0.797 – 2.514 | 9 | 2% / 47% | 76,824 | 82.8 | 66.8 – 108.1 | 9,728 Air Rune, 1,081 Blood Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Spectre Staff + Fire Crush | 2.008 | 1.982 – 2.094 | 1.645 – 2.345 | 15.7 | 19% / 46% | 100,328 | 108.1 | 87.5 – 142 | 8,587 Fire Rune, 2,147 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | Spectre Staff + Air Torrent | 1.171 | 1.295 – 7.165 | 1.041 – 9.384 | 4.8 | 73% / 57% | 101,696 | 109.6 | 87.1 – 141.8 | 9,770 Air Rune, 1,086 Blood Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Spectre Staff + Water Crush | 1.044 | 1.089 – 1.204 | 0.898 – 2.734 | 10.4 | 24% / 44% | 65,423 | 70.5 | 56.8 – 92.1 | 8,634 Water Rune, 2,159 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Spectre Staff + Air Torrent | 1.778 | 1.975 – 2.593 | 1.592 – 3.414 | 18 | 34% / 67% | 107,241 | 115.6 | 93.2 – 150.7 | 9,638 Air Rune, 1,071 Blood Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Spectre Staff + Air Torrent | 4.926 | 4.879 – 5.171 | 4.088 – 5.729 | 50.4 | 46% / 51% | 66,028 | 71.2 | 57.2 – 92.8 | 9,314 Air Rune, 1,035 Blood Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Spectre Staff + Earth Crush | 1.93 | 1.901 – 2.012 | 1.573 – 2.246 | 11.6 | 19% / 51% | 95,037 | 102.4 | 82.8 – 134.2 | 8,624 Earth Rune, 2,156 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Spectre Staff + Water Crush | 1.29 | 1.272 – 1.346 | 1.05 – 1.497 | 7.7 | 14% / 71% | 134,753 | 145.2 | 117.2 – 189.9 | 8,658 Water Rune, 2,165 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Spectre Staff + Air Torrent | 7.046 | 6.961 – 7.334 | 5.782 – 8.174 | 42.3 | 6% / 8% | 143,246 | 154.4 | 124 – 202 | 9,395 Air Rune, 1,044 Blood Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Spectre Staff + Air Torrent | 1.488 | 1.642 – 2.513 | 1.332 – 3.308 | 14.6 | 33% / 66% | 134,368 | 144.8 | 116.9 – 188.8 | 9,672 Air Rune, 1,075 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Spectre Staff + Air Torrent | 1.095 | 1.134 – 1.253 | 0.944 – 2.291 | 6.6 | 18% / 52% | 44,533 | 48 | 38.7 – 62.8 | 9,752 Air Rune, 1,084 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Spectre Staff + Fire Crush | 1.611 | 1.587 – 1.679 | 1.313 – 1.872 | 11.6 | 17% / 74% | 169,832 | 183 | 147.9 – 239.8 | 8,624 Fire Rune, 2,156 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Empowered | Spectre Staff + Air Torrent | 4.658 | 4.616 – 4.88 | 3.838 – 5.426 | 34.9 | 44% / 53% | 106,587 | 114.9 | 92.3 – 150.8 | 9,469 Air Rune, 1,052 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Spectre Staff + Air Torrent | 2.201 | 2.427 – 7.124 | 1.971 – 9.274 | 15.8 | 73% / 59% | 88,102 | 95 | 74 – 122.3 | 9,660 Air Rune, 1,073 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Spectre Staff + Air Torrent | 5.998 | 5.915 – 6.234 | 4.921 – 6.955 | 38.6 | 57% / 59% | 103,852 | 111.9 | 89.8 – 146.7 | 9,432 Air Rune, 1,048 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Spectre Staff + Air Torrent | 2.342 | 2.725 – 3.816 | 2.165 – 5.192 | 5.9 | 52% / 61% | 113,179 | 122 | 98.3 – 159.5 | 9,760 Air Rune, 1,084 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Spectre Staff + Air Torrent | 0.99 | 1.023 – 1.127 | 0.852 – 1.699 | 3.2 | 16% / 6% | 122,722 | 132.3 | 106.5 – 172.9 | 9,786 Air Rune, 1,087 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Spectre Staff + Air Torrent | 1.148 | 1.199 – 1.329 | 0.987 – 3.007 | 10.8 | 25% / 46% | 85,859 | 92.5 | 74.6 – 120.8 | 9,710 Air Rune, 1,079 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Spectre Staff + Fire Crush | 1.515 | 1.495 – 1.585 | 1.24 – 1.776 | 9.7 | 15% / 53% | 129,672 | 139.8 | 112.9 – 182.8 | 8,641 Fire Rune, 2,160 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Empowered | Spectre Staff + Water Crush | 1.24 | 1.223 – 1.294 | 1.009 – 1.443 | 7.5 | 14% / 75% | 164,846 | 177.7 | 143.4 – 232.3 | 8,660 Water Rune, 2,165 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Spectre Staff + Fire Crush | 1.304 | 1.285 – 1.36 | 1.062 – 1.513 | 7.7 | 14% / 73% | 192,238 | 207.2 | 167.2 – 270.9 | 8,659 Fire Rune, 2,165 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Empowered | Spectre Staff + Fire Crush | 3.358 | 3.312 – 3.501 | 2.743 – 3.908 | 20.4 | 31% / 61% | 107,124 | 115.5 | 93.4 – 151.3 | 8,546 Fire Rune, 2,136 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Spectre Staff + Water Crush | 1.867 | 1.839 – 1.947 | 1.522 – 2.175 | 10.8 | 19% / 54% | 110,372 | 119 | 96.1 – 155.7 | 8,631 Water Rune, 2,158 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Spectre Staff + Water Crush | 5.738 | 5.663 – 5.958 | 4.705 – 6.656 | 31.3 | 54% / 62% | 114,407 | 123.3 | 99.1 – 161.6 | 8,449 Water Rune, 2,112 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Spectre Staff + Air Torrent | 3.091 | 3.038 – 3.218 | 2.526 – 3.586 | 16.4 | 3% / 59% | 118,229 | 127.4 | 103.1 – 167.3 | 9,654 Air Rune, 1,073 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Spectre Staff + Water Crush | 1.128 | 1.11 – 1.174 | 0.917 – 1.309 | 5.8 | 13% / 76% | 173,317 | 186.8 | 150.7 – 244.3 | 8,676 Water Rune, 2,169 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Spectre Staff + Earth Crush | 3.057 | 3.017 – 3.188 | 2.496 – 3.558 | 14.1 | 29% / 6% | 123,279 | 132.9 | 107.4 – 174.3 | 8,602 Earth Rune, 2,150 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Spectre Staff + Earth Crush | 3.812 | 3.762 – 3.97 | 3.113 – 4.435 | 21.9 | 36% / 55% | 118,539 | 127.8 | 103.2 – 167.3 | 8,533 Earth Rune, 2,133 Decay Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Spectre Staff + Air Torrent | 0.945 | 0.929 – 0.984 | 0.768 – 1.097 | 4.4 | 11% / 75% | 183,017 | 197.2 | 159.1 – 258 | 9,774 Air Rune, 1,086 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Empowered | Spectre Staff + Earth Crush | 1.689 | 1.665 – 1.762 | 1.375 – 1.96 | 7.8 | 17% / 57% | 129,346 | 139.4 | 112.5 – 182.2 | 8,658 Earth Rune, 2,164 Decay Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Spectre Staff + Earth Crush | 1.22 | 1.203 – 1.273 | 0.993 – 1.416 | 6.8 | 14% / 71% | 166,872 | 179.8 | 145.2 – 235.2 | 8,667 Earth Rune, 2,167 Decay Rune | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Spectre Staff + Water Crush | 0.934 | 0.915 – 0.967 | 0.758 – 1.084 | 1.3 | 11% / 8% | 177,186 | 191 | 153.9 – 249.4 | 8,716 Water Rune, 2,179 Decay Rune | 0.04 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Spectre Staff + Earth Crush | 1.825 | 1.797 – 1.902 | 1.487 – 2.118 | 9.8 | 19% / 54% | 123,351 | 132.9 | 107.4 – 173.9 | 8,640 Earth Rune, 2,160 Decay Rune | 0.01 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Spectre Staff + Earth Crush | 3.626 | 3.574 – 3.78 | 2.962 – 4.21 | 19.4 | 34% / 56% | 127,218 | 137.1 | 111 – 179.8 | 8,554 Earth Rune, 2,139 Decay Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Spectre Staff + Earth Crush | 1.389 | 1.363 – 1.443 | 1.129 – 1.612 | 3.4 | 15% / 64% | 128,205 | 138.2 | 111.4 – 180.6 | 8,697 Earth Rune, 2,174 Decay Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Spectre Staff + Earth Crush | 5.994 | 5.911 – 6.223 | 4.887 – 6.94 | 30.8 | 58% / 56% | 126,690 | 136.5 | 109.8 – 178.9 | 8,453 Earth Rune, 2,113 Decay Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Spectre Staff + Air Torrent | 1.038 | 1.023 – 1.083 | 0.844 – 1.204 | 6.3 | 11% / 76% | 241,128 | 259.9 | 209.7 – 339.9 | 9,755 Air Rune, 1,084 Blood Rune | 6.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Spectre Staff + Air Torrent | 0.007 | 0.008 – 6.083 | 0.006 – 7.962 | 0 | 65% / 69% | 123,308 | 132.9 | 106.8 – 173.6 | 9,818 Air Rune, 1,091 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Spectre Staff + Air Torrent | 1.227 | 1.355 – 4.225 | 1.092 – 5.562 | 6.7 | 5% / 65% | 126,094 | 135.9 | 109.4 – 176.8 | 9,751 Air Rune, 1,084 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Spectre Staff + Fire Crush | 1.012 | 0.991 – 1.048 | 0.822 – 1.174 | 2.2 | 12% / 78% | 166,771 | 179.7 | 144.9 – 234.8 | 8,708 Fire Rune, 2,177 Decay Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Empowered | Spectre Staff + Fire Crush | 1.454 | 1.433 – 1.516 | 1.184 – 1.689 | 8.4 | 15% / 6% | 103,545 | 111.6 | 90.1 – 145.9 | 8,653 Fire Rune, 2,163 Decay Rune | 0 | Storm Valley |
| Storm Fang | 92 | Empowered | Spectre Staff + Fire Crush | 2.977 | 2.937 – 3.107 | 2.432 – 3.469 | 18.1 | 28% / 64% | 142,893 | 154 | 124.6 – 202.1 | 8,566 Fire Rune, 2,142 Decay Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | Spectre Staff + Fire Crush | 1.056 | 1.042 – 1.102 | 0.863 – 1.231 | 6.8 | 12% / 78% | 187,072 | 201.6 | 162.7 – 263.6 | 8,667 Fire Rune, 2,167 Decay Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Spectre Staff + Air Torrent | 1.011 | 0.997 – 1.055 | 0.822 – 1.177 | 5.8 | 11% / 75% | 213,512 | 230.1 | 185.7 – 301 | 9,760 Air Rune, 1,084 Blood Rune | 6.26 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Spectre Staff + Air Torrent | 5.647 | 5.576 – 5.863 | 4.631 – 6.563 | 33.4 | 5% / 65% | 128,038 | 138 | 110.9 – 181.1 | 9,484 Air Rune, 1,054 Blood Rune | 0.04 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Spectre Staff + Air Torrent | 2.791 | 2.753 – 2.91 | 2.281 – 3.244 | 17.3 | 27% / 62% | 122,941 | 132.5 | 107.2 – 173.9 | 9,645 Air Rune, 1,072 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Spectre Staff + Water Crush | 0.683 | 0.755 – 2.018 | 0.607 – 2.67 | 4.9 | 27% / 76% | 164,588 | 177.4 | 142.9 – 231.4 | 8,684 Water Rune, 2,171 Decay Rune | 0.76 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Spectre Staff + Water Crush | 0.875 | 0.966 – 2.666 | 0.778 – 3.511 | 6.2 | 32% / 56% | 112,682 | 121.4 | 97.9 – 158.3 | 8,673 Water Rune, 2,168 Decay Rune | 0.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Spectre Staff + Air Torrent | 1.498 | 1.478 – 1.564 | 1.226 – 1.747 | 8.5 | 14% / 61% | 161,161 | 173.7 | 140.2 – 227 | 9,733 Air Rune, 1,082 Blood Rune | 1.71 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Spectre Staff + Earth Crush | 5.039 | 4.953 – 5.245 | 4.118 – 5.846 | 17.8 | 49% / 65% | 117,775 | 126.9 | 102.7 – 166.6 | 8,569 Earth Rune, 2,142 Decay Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Spectre Staff + Water Crush | 1.762 | 1.945 – 6.267 | 1.575 – 8.206 | 11.9 | 71% / 62% | 116,959 | 126 | 98.7 – 162.6 | 8,621 Water Rune, 2,155 Decay Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Spectre Staff + Water Crush | 0.282 | 0.312 – 1.815 | 0.25 – 2.401 | 1.9 | 24% / 74% | 162,917 | 175.6 | 141.3 – 229.2 | 8,711 Water Rune, 2,178 Decay Rune | 1.05 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Spectre Staff + Water Crush | 0.535 | 0.592 – 2.552 | 0.475 – 3.373 | 3.2 | 31% / 57% | 93,447 | 100.7 | 81.1 – 131.2 | 8,698 Water Rune, 2,175 Decay Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Spectre Staff + Earth Crush | 2.775 | 2.732 – 2.892 | 2.261 – 3.22 | 10.1 | 27% / 63% | 146,772 | 158.2 | 127.8 – 207 | 8,637 Earth Rune, 2,159 Decay Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Empowered | Spectre Staff + Earth Crush | 1.504 | 1.482 – 1.569 | 1.223 – 1.745 | 6.4 | 16% / 6% | 152,440 | 164.3 | 132.6 – 214.9 | 8,670 Earth Rune, 2,168 Decay Rune | 0.03 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Spectre Staff + Earth Crush | 0.879 | 0.866 – 0.916 | 0.714 – 1.02 | 3.7 | 1% / 76% | 165,085 | 177.9 | 143.5 – 232.6 | 8,694 Earth Rune, 2,174 Decay Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Spectre Staff + Earth Crush | 1.495 | 1.468 – 1.556 | 1.215 – 1.734 | 5.2 | 16% / 61% | 134,643 | 145.1 | 117.1 – 189.8 | 8,681 Earth Rune, 2,170 Decay Rune | 0.03 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Spectre Staff + Earth Crush | 1.113 | 1.088 – 1.151 | 0.903 – 1.289 | 0.5 | 12% / 68% | 91,290 | 98.4 | 79.3 – 128.5 | 8,723 Earth Rune, 2,181 Decay Rune | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Spectre Wand + Air Torrent | 0.811 | 0.785 – 0.957 | 0.593 – 4.422 | 521.1 | 93% / 2% | 5 | 0 | 0 – 0 | 5,625 Air Rune, 625 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Spectre Wand + Air Torrent | 0.802 | 0.776 – 0.944 | 0.589 – 3.635 | 515.7 | 92% / 2% | 26 | 0 | 0 – 0 | 5,692 Air Rune, 632 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Spectre Wand + Air Torrent | 0.805 | 0.78 – 0.948 | 0.59 – 4.602 | 517.5 | 92% / 1% | 12 | 0 | 0 – 0 | 5,669 Air Rune, 630 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Spectre Wand + Air Torrent | 1.537 | 1.479 – 1.791 | 1.14 – 4.651 | 493.9 | 93% / 3% | 23 | 0 | 0 – 0 | 5,958 Air Rune, 662 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Spectre Wand + Air Torrent | 1.501 | 1.446 – 1.743 | 1.12 – 3.825 | 482.4 | 91% / 3% | 54 | 0.1 | 0 – 0.1 | 6,098 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Spectre Wand + Air Torrent | 1.89 | 1.822 – 2.197 | 1.408 – 4.669 | 486 | 92% / 4% | 32 | 0 | 0 – 0.1 | 6,055 Air Rune, 673 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Spectre Wand + Fire Crush | 2.188 | 2.118 – 2.537 | 1.643 – 4.488 | 468.9 | 89% / 3% | 64 | 0.1 | 0.1 – 0.1 | 5,568 Fire Rune, 1,392 Decay Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Spectre Wand + Air Torrent | 1.898 | 1.831 – 2.216 | 1.412 – 5.194 | 488.1 | 89% / 5% | 102 | 0.1 | 0.1 – 0.2 | 6,030 Air Rune, 670 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Spectre Wand + Air Torrent | 2.444 | 2.344 – 2.802 | 1.85 – 4.853 | 448.8 | 9% / 5% | 68 | 0.1 | 0.1 – 0.1 | 6,510 Air Rune, 723 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Spectre Wand + Water Crush | 2.037 | 1.965 – 2.331 | 1.551 – 3.907 | 436.4 | 82% / 8% | 478 | 0.5 | 0.4 – 0.7 | 5,921 Water Rune, 1,480 Decay Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Spectre Wand + Air Torrent | 4.024 | 3.915 – 4.44 | 3.245 – 5.579 | 323.4 | 87% / 8% | 203 | 0.2 | 0.2 – 0.3 | 8,044 Air Rune, 894 Blood Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Spectre Wand + Air Torrent | 2.743 | 2.624 – 3.131 | 2.083 – 4.929 | 440.9 | 9% / 6% | 143 | 0.1 | 0.1 – 0.2 | 6,607 Air Rune, 734 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Spectre Wand + Earth Crush | 2.341 | 2.263 – 2.674 | 1.783 – 4.388 | 429.9 | 82% / 5% | 248 | 0.3 | 0.2 – 0.4 | 5,992 Earth Rune, 1,498 Decay Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Spectre Wand + Water Crush | 3.359 | 3.257 – 3.726 | 2.703 – 4.98 | 332.2 | 78% / 7% | 621 | 0.7 | 0.5 – 0.9 | 7,055 Water Rune, 1,764 Decay Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Spectre Wand + Fire Crush | 2.571 | 2.495 – 2.879 | 2.07 – 3.941 | 330.5 | 69% / 16% | 3,253 | 3.5 | 2.7 – 4.8 | 7,073 Fire Rune, 1,768 Decay Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Spectre Wand + Fire Crush | 2.718 | 2.666 – 2.954 | 2.221 – 3.853 | 249.7 | 59% / 14% | 4,999 | 5.4 | 4.2 – 7.1 | 7,952 Fire Rune, 1,988 Decay Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Spectre Wand + Air Torrent | 4.109 | 3.982 – 4.562 | 3.214 – 5.788 | 352.2 | 9% / 1% | 644 | 0.7 | 0.5 – 1 | 7,692 Air Rune, 855 Blood Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Spectre Wand + Earth Crush | 3.113 | 3.014 – 3.536 | 2.415 – 5.336 | 400.2 | 87% / 12% | 1,363 | 1.5 | 1.1 – 2 | 6,315 Earth Rune, 1,579 Decay Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Spectre Wand + Water Crush | 3.859 | 3.797 – 4.098 | 3.215 – 4.762 | 165.4 | 64% / 1% | 1,984 | 2.1 | 1.7 – 2.8 | 8,868 Water Rune, 2,217 Decay Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Spectre Wand + Fire Crush | 2.554 | 2.518 – 2.745 | 2.135 – 3.355 | 172.8 | 46% / 19% | 8,770 | 9.4 | 7.4 – 12.3 | 8,788 Fire Rune, 2,197 Decay Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Spectre Wand + Fire Crush | 3.485 | 3.419 – 3.784 | 2.848 – 4.745 | 248.9 | 66% / 1% | 2,024 | 2.2 | 1.7 – 2.9 | 7,960 Fire Rune, 1,990 Decay Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Spectre Wand + Earth Crush | 3.185 | 3.121 – 3.523 | 2.566 – 4.443 | 292.5 | 66% / 1% | 2,354 | 2.5 | 2 – 3.4 | 7,486 Earth Rune, 1,872 Decay Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Spectre Wand + Air Torrent | 2.071 | 2.043 – 2.244 | 1.705 – 2.952 | 221.8 | 46% / 21% | 6,599 | 7.1 | 5.6 – 9.3 | 9,286 Air Rune, 1,032 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Spectre Wand + Fire Crush | 2.686 | 2.65 – 2.87 | 2.239 – 3.398 | 150.1 | 46% / 26% | 15,673 | 16.9 | 13.3 – 21.9 | 9,034 Fire Rune, 2,258 Decay Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Spectre Wand + Air Torrent | 2.572 | 2.539 – 2.737 | 2.138 – 3.223 | 137.8 | 45% / 25% | 10,822 | 11.7 | 9.2 – 15.1 | 10,314 Air Rune, 1,146 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Spectre Wand + Air Torrent | 3.108 | 3.039 – 3.428 | 2.51 – 4.431 | 285.4 | 6% / 13% | 3,402 | 3.7 | 2.8 – 4.9 | 8,508 Air Rune, 945 Blood Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Spectre Wand + Fire Crush | 4.954 | 4.836 – 5.374 | 4.04 – 6.439 | 254.8 | 82% / 17% | 3,490 | 3.8 | 2.9 – 5 | 7,896 Fire Rune, 1,974 Decay Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Spectre Wand + Air Torrent | 2.226 | 2.546 – 3.51 | 2.017 – 4.717 | 114.5 | 68% / 27% | 6,922 | 7.5 | 5.5 – 9.4 | 10,600 Air Rune, 1,178 Blood Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Spectre Wand + Fire Crush | 4.885 | 4.805 – 5.266 | 4.017 – 6.383 | 232.6 | 79% / 19% | 8,129 | 8.8 | 6.9 – 11.5 | 8,137 Fire Rune, 2,034 Decay Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Spectre Wand + Fire Crush | 4.348 | 4.265 – 4.698 | 3.56 – 5.679 | 243.1 | 72% / 18% | 5,048 | 5.4 | 4.2 – 7.2 | 8,024 Fire Rune, 2,006 Decay Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Spectre Wand + Air Torrent | 4.21 | 4.134 – 4.487 | 3.505 – 5.205 | 180.4 | 63% / 17% | 5,974 | 6.4 | 5.1 – 8.4 | 9,793 Air Rune, 1,088 Blood Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Spectre Wand + Water Crush | 1.086 | 1.152 – 1.309 | 0.95 – 3.813 | 46.5 | 51% / 15% | 6,418 | 6.9 | 5.2 – 9 | 10,161 Water Rune, 2,540 Decay Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Spectre Wand + Air Torrent | 2.584 | 2.555 – 2.726 | 2.143 – 3.133 | 103.8 | 42% / 3% | 20,475 | 22.1 | 17.4 – 28.5 | 10,730 Air Rune, 1,192 Blood Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Spectre Wand + Earth Crush | 5.056 | 4.97 – 5.428 | 4.175 – 6.333 | 216.7 | 77% / 2% | 8,530 | 9.2 | 7.2 – 12 | 8,311 Earth Rune, 2,078 Decay Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Spectre Wand + Earth Crush | 3.224 | 3.17 – 3.426 | 2.69 – 4.012 | 153.5 | 49% / 15% | 5,634 | 6.1 | 4.8 – 7.9 | 8,998 Earth Rune, 2,249 Decay Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Spectre Wand + Air Torrent | 2.373 | 2.353 – 2.525 | 1.975 – 2.953 | 117.3 | 41% / 29% | 13,888 | 15 | 11.8 – 19.3 | 10,565 Air Rune, 1,174 Blood Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Spectre Wand + Fire Crush | 5.405 | 5.281 – 5.747 | 4.463 – 6.625 | 217.2 | 8% / 2% | 5,734 | 6.2 | 4.9 – 8.1 | 8,305 Fire Rune, 2,076 Decay Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Spectre Wand + Air Torrent | 2.294 | 2.268 – 2.42 | 1.903 – 2.809 | 98.3 | 38% / 31% | 16,364 | 17.6 | 14 – 22.7 | 10,797 Air Rune, 1,200 Blood Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Spectre Wand + Fire Crush | 2.487 | 2.459 – 2.623 | 2.064 – 3.046 | 96.9 | 35% / 19% | 14,469 | 15.6 | 12.4 – 20.1 | 9,613 Fire Rune, 2,403 Decay Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Spectre Wand + Air Torrent | 1.657 | 1.641 – 1.736 | 1.368 – 1.934 | 26 | 26% / 43% | 29,356 | 31.6 | 25.5 – 41.4 | 11,682 Air Rune, 1,298 Blood Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Spectre Wand + Water Crush | 1.922 | 1.91 – 2.028 | 1.592 – 2.283 | 46.6 | 27% / 41% | 31,245 | 33.7 | 27.1 – 44 | 10,160 Water Rune, 2,540 Decay Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Spectre Wand + Air Torrent | 5.202 | 5.109 – 5.615 | 4.277 – 6.785 | 238.9 | 78% / 21% | 8,294 | 8.9 | 7 – 11.8 | 9,078 Air Rune, 1,009 Blood Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Spectre Wand + Fire Crush | 2.292 | 2.264 – 2.427 | 1.895 – 2.753 | 81.9 | 34% / 36% | 28,894 | 31.1 | 24.8 – 40.5 | 9,776 Fire Rune, 2,444 Decay Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Spectre Wand + Earth Crush | 0.859 | 0.913 – 1.044 | 0.75 – 2.565 | 44.2 | 37% / 33% | 28,600 | 30.8 | 23.6 – 40.2 | 10,186 Earth Rune, 2,547 Decay Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Spectre Wand + Fire Crush | 2.688 | 2.657 – 2.837 | 2.226 – 3.263 | 98.8 | 37% / 19% | 8,300 | 8.9 | 7.1 – 11.5 | 9,593 Fire Rune, 2,398 Decay Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Spectre Wand + Air Torrent | 3.245 | 3.624 – 4.929 | 2.921 – 6.525 | 115.9 | 77% / 2% | 6,014 | 6.5 | 4.8 – 8.2 | 10,582 Air Rune, 1,176 Blood Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Spectre Wand + Fire Crush | 2.26 | 2.236 – 2.386 | 1.873 – 2.753 | 76.5 | 35% / 33% | 17,270 | 18.6 | 14.9 – 24.3 | 9,835 Fire Rune, 2,459 Decay Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Spectre Wand + Air Torrent | 4.552 | 4.46 – 4.82 | 3.785 – 5.513 | 154 | 65% / 21% | 9,763 | 10.5 | 8.3 – 13.7 | 10,116 Air Rune, 1,124 Blood Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Spectre Wand + Earth Crush | 1.763 | 1.842 – 2.148 | 1.528 – 5.544 | 81 | 76% / 22% | 14,841 | 16 | 11.5 – 20.4 | 9,786 Earth Rune, 2,447 Decay Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Spectre Wand + Air Torrent | 1.685 | 1.674 – 1.785 | 1.399 – 2.011 | 51.6 | 26% / 43% | 36,507 | 39.4 | 31.6 – 51.3 | 11,369 Air Rune, 1,263 Blood Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Spectre Wand + Air Torrent | 1.843 | 1.941 – 2.219 | 1.603 – 5.623 | 64.1 | 76% / 25% | 12,384 | 13.3 | 9.8 – 17.2 | 11,216 Air Rune, 1,246 Blood Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Spectre Wand + Air Torrent | 5.059 | 4.966 – 5.381 | 4.211 – 6.161 | 180.7 | 76% / 23% | 10,376 | 11.2 | 8.8 – 14.6 | 9,790 Air Rune, 1,088 Blood Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Spectre Wand + Earth Crush | 1.811 | 1.907 – 2.2 | 1.568 – 5.659 | 70.6 | 75% / 26% | 20,785 | 22.4 | 16.5 – 28.7 | 9,899 Earth Rune, 2,475 Decay Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Spectre Wand + Air Torrent | 4.104 | 4.04 – 4.287 | 3.393 – 4.828 | 81.2 | 53% / 3% | 16,372 | 17.6 | 14.1 – 23 | 11,007 Air Rune, 1,223 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Spectre Wand + Air Torrent | 1.977 | 1.96 – 2.089 | 1.645 – 2.345 | 56.5 | 3% / 38% | 34,607 | 37.3 | 30 – 48.5 | 11,309 Air Rune, 1,257 Blood Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Spectre Wand + Air Torrent | 1.011 | 1.006 – 1.075 | 0.845 – 1.231 | 46.4 | 16% / 4% | 47,486 | 51.2 | 41.1 – 67 | 11,432 Air Rune, 1,270 Blood Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Spectre Wand + Fire Crush | 5.505 | 5.392 – 5.811 | 4.578 – 6.589 | 153.9 | 74% / 28% | 14,792 | 15.9 | 12.5 – 20.7 | 8,993 Fire Rune, 2,248 Decay Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Spectre Wand + Air Torrent | 1.222 | 1.217 – 1.296 | 1.017 – 1.466 | 39.3 | 15% / 25% | 19,250 | 20.8 | 16.6 – 27.2 | 11,519 Air Rune, 1,280 Blood Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Spectre Wand + Earth Crush | 0.8 | 0.847 – 0.957 | 0.694 – 2.661 | 29.4 | 33% / 22% | 20,391 | 22 | 17 – 28.7 | 10,347 Earth Rune, 2,587 Decay Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Spectre Wand + Water Crush | 1.561 | 1.556 – 1.669 | 1.296 – 2.036 | 100.4 | 24% / 26% | 26,023 | 28.1 | 22.2 – 36.1 | 9,575 Water Rune, 2,394 Decay Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Spectre Wand + Air Torrent | 1.73 | 1.919 – 3.658 | 1.556 – 4.724 | 46.4 | 55% / 22% | 12,414 | 13.4 | 10.2 – 17.2 | 11,433 Air Rune, 1,270 Blood Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Spectre Wand + Air Torrent | 5.148 | 5.058 – 5.443 | 4.279 – 6.205 | 140.8 | 73% / 27% | 18,666 | 20.1 | 15.9 – 26.1 | 10,277 Air Rune, 1,142 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Spectre Wand + Water Crush | 1.384 | 1.372 – 1.452 | 1.143 – 1.617 | 24 | 19% / 55% | 62,516 | 67.4 | 54.3 – 88.2 | 10,405 Water Rune, 2,601 Decay Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Spectre Wand + Fire Crush | 2.155 | 2.138 – 2.278 | 1.792 – 2.555 | 54.3 | 28% / 25% | 15,412 | 16.6 | 13.3 – 21.6 | 10,076 Fire Rune, 2,519 Decay Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Spectre Wand + Air Torrent | 1.207 | 1.197 – 1.272 | 0.999 – 1.428 | 32.3 | 18% / 43% | 51,754 | 55.8 | 44.8 – 73.2 | 11,605 Air Rune, 1,289 Blood Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Spectre Wand + Earth Crush | 1.278 | 1.353 – 1.508 | 1.115 – 4.521 | 42.1 | 55% / 28% | 21,685 | 23.4 | 17.5 – 30.4 | 10,209 Earth Rune, 2,552 Decay Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Spectre Wand + Water Crush | 1.463 | 1.453 – 1.544 | 1.211 – 1.744 | 33 | 21% / 53% | 57,910 | 62.4 | 50.2 – 81.9 | 10,308 Water Rune, 2,577 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Spectre Wand + Air Torrent | 1.679 | 1.855 – 4.204 | 1.504 – 5.426 | 41.5 | 65% / 32% | 30,200 | 32.5 | 24.5 – 41.6 | 11,492 Air Rune, 1,277 Blood Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Spectre Wand + Earth Crush | 2.324 | 2.3 – 2.433 | 1.915 – 2.705 | 37.3 | 3% / 25% | 24,623 | 26.5 | 21.3 – 34.8 | 10,261 Earth Rune, 2,565 Decay Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Spectre Wand + Air Torrent | 3.679 | 3.637 – 3.862 | 3.046 – 4.393 | 77.5 | 42% / 37% | 23,974 | 25.8 | 20.6 – 33.7 | 11,052 Air Rune, 1,228 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Spectre Wand + Air Torrent | 1.073 | 1.186 – 2.473 | 0.961 – 3.204 | 25.1 | 38% / 55% | 49,416 | 53.3 | 41.7 – 68.8 | 11,693 Air Rune, 1,299 Blood Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Spectre Wand + Air Torrent | 3.5 | 3.862 – 5.27 | 3.142 – 6.944 | 90 | 78% / 31% | 24,417 | 26.3 | 19.8 – 33.6 | 10,899 Air Rune, 1,211 Blood Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Spectre Wand + Water Crush | 1.529 | 1.688 – 2.464 | 1.369 – 3.21 | 31.2 | 38% / 31% | 34,667 | 37.4 | 29.6 – 48.4 | 10,328 Water Rune, 2,582 Decay Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Spectre Wand + Earth Crush | 1.57 | 1.652 – 1.824 | 1.361 – 4.306 | 33.1 | 49% / 32% | 32,428 | 35 | 27.2 – 45.6 | 10,307 Earth Rune, 2,577 Decay Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Spectre Wand + Earth Crush | 0.751 | 0.786 – 0.872 | 0.647 – 2.015 | 15.8 | 24% / 29% | 33,323 | 35.9 | 28.8 – 46.9 | 10,495 Earth Rune, 2,624 Decay Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Spectre Wand + Earth Crush | 0.663 | 0.693 – 0.769 | 0.57 – 1.674 | 14 | 22% / 52% | 58,708 | 63.3 | 50.9 – 82.6 | 10,515 Earth Rune, 2,629 Decay Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Spectre Wand + Fire Crush | 1.806 | 1.794 – 1.904 | 1.495 – 2.141 | 38.7 | 24% / 29% | 30,431 | 32.8 | 26.3 – 43 | 10,246 Fire Rune, 2,562 Decay Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Spectre Wand + Fire Crush | 4.707 | 4.635 – 4.892 | 3.852 – 5.451 | 55 | 62% / 47% | 38,096 | 41.1 | 33 – 53.5 | 10,068 Fire Rune, 2,517 Decay Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Spectre Wand + Fire Crush | 4.968 | 4.88 – 5.183 | 4.091 – 5.803 | 93.9 | 62% / 41% | 45,136 | 48.6 | 38.6 – 62.7 | 9,645 Fire Rune, 2,411 Decay Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Spectre Wand + Earth Crush | 0.769 | 0.804 – 0.892 | 0.662 – 2.092 | 15.4 | 25% / 29% | 35,446 | 38.2 | 30.6 – 49.9 | 10,499 Earth Rune, 2,625 Decay Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Spectre Wand + Air Torrent | 5.027 | 4.926 – 5.264 | 4.164 – 5.875 | 107.7 | 67% / 33% | 32,872 | 35.4 | 28 – 45.7 | 10,682 Air Rune, 1,187 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Spectre Wand + Water Crush | 1.039 | 1.025 – 1.083 | 0.849 – 1.213 | 15.7 | 14% / 64% | 93,220 | 100.5 | 81.3 – 132 | 10,496 Water Rune, 2,624 Decay Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Spectre Wand + Air Torrent | 1.213 | 1.203 – 1.274 | 1.001 – 1.419 | 22.3 | 16% / 6% | 90,093 | 97.1 | 78.4 – 127.2 | 11,728 Air Rune, 1,303 Blood Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Spectre Wand + Water Crush | 0.311 | 0.345 – 1.544 | 0.277 – 2.03 | 5.8 | 26% / 65% | 93,874 | 101.2 | 80.5 – 131.1 | 10,604 Water Rune, 2,651 Decay Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Spectre Wand + Air Torrent | 1.2 | 1.19 – 1.26 | 0.989 – 1.405 | 20.9 | 16% / 61% | 87,323 | 94.1 | 76.1 – 123.3 | 11,745 Air Rune, 1,305 Blood Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Spectre Wand + Water Crush | 1.189 | 1.177 – 1.244 | 0.98 – 1.39 | 20.9 | 17% / 6% | 90,341 | 97.4 | 78.7 – 127.6 | 10,439 Water Rune, 2,610 Decay Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Spectre Wand + Air Torrent | 4.336 | 4.28 – 4.527 | 3.595 – 5.036 | 70.6 | 56% / 41% | 43,616 | 47 | 37.7 – 61.2 | 11,137 Air Rune, 1,237 Blood Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Spectre Wand + Earth Crush | 1.656 | 1.64 – 1.738 | 1.367 – 1.934 | 26.6 | 21% / 33% | 35,363 | 38.1 | 30.7 – 49.8 | 10,377 Earth Rune, 2,594 Decay Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Spectre Wand + Fire Crush | 4.467 | 4.41 – 4.67 | 3.705 – 5.212 | 66.8 | 56% / 42% | 55,998 | 60.4 | 48.5 – 78.5 | 9,940 Fire Rune, 2,485 Decay Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Spectre Wand + Earth Crush | 3.316 | 3.274 – 3.444 | 2.72 – 3.854 | 35 | 4% / 38% | 47,952 | 51.7 | 41.5 – 67.8 | 10,287 Earth Rune, 2,572 Decay Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Spectre Wand + Water Crush | 0.955 | 1.051 – 3.744 | 0.855 – 4.84 | 15.7 | 54% / 49% | 54,763 | 59 | 45.5 – 76 | 10,496 Water Rune, 2,624 Decay Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Spectre Wand + Air Torrent | 3.042 | 3.013 – 3.188 | 2.52 – 3.535 | 47.1 | 39% / 37% | 43,041 | 46.4 | 37.3 – 60.7 | 11,424 Air Rune, 1,269 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Spectre Wand + Earth Crush | 1.573 | 1.557 – 1.648 | 1.298 – 1.837 | 23 | 2% / 35% | 40,535 | 43.7 | 35.2 – 57.2 | 10,417 Earth Rune, 2,604 Decay Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Spectre Wand + Air Torrent | 2.88 | 2.852 – 3.014 | 2.378 – 3.361 | 39.8 | 37% / 45% | 55,413 | 59.7 | 47.9 – 78.2 | 11,513 Air Rune, 1,279 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Spectre Wand + Earth Crush | 1.515 | 1.499 – 1.584 | 1.248 – 1.772 | 19.9 | 2% / 36% | 42,408 | 45.7 | 37 – 59.9 | 10,450 Earth Rune, 2,613 Decay Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Spectre Wand + Air Torrent | 2.669 | 2.643 – 2.795 | 2.2 – 3.115 | 37.7 | 3% / 44% | 70,029 | 75.5 | 60.6 – 99 | 11,539 Air Rune, 1,282 Blood Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Spectre Wand + Earth Crush | 1.446 | 1.427 – 1.507 | 1.184 – 1.688 | 14.9 | 19% / 36% | 44,687 | 48.2 | 38.9 – 63.2 | 10,505 Earth Rune, 2,626 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Spectre Wand + Water Crush | 0.289 | 0.319 – 2.954 | 0.256 – 3.89 | 1.9 | 47% / 58% | 58,935 | 63.5 | 51.1 – 82.6 | 10,646 Water Rune, 2,662 Decay Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Spectre Wand + Air Torrent | 1.161 | 1.146 – 1.214 | 0.952 – 1.356 | 15.1 | 14% / 44% | 63,456 | 68.4 | 55.3 – 89.8 | 11,816 Air Rune, 1,313 Blood Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Spectre Wand + Earth Crush | 0.914 | 0.897 – 0.951 | 0.743 – 1.061 | 3.1 | 13% / 51% | 64,123 | 69.1 | 55.7 – 90.3 | 10,633 Earth Rune, 2,658 Decay Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Spectre Wand + Water Crush | 0.76 | 0.749 – 0.793 | 0.619 – 0.882 | 7.5 | 11% / 7% | 124,570 | 134.3 | 108.4 – 175.5 | 10,585 Water Rune, 2,646 Decay Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Spectre Wand + Fire Crush | 0.842 | 0.831 – 0.881 | 0.691 – 0.987 | 13.5 | 12% / 67% | 121,803 | 131.3 | 106.1 – 172.2 | 10,520 Fire Rune, 2,630 Decay Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Focused | Spectre Wand + Air Torrent | 0.47 | 0.487 – 0.542 | 0.405 – 1.169 | 6.5 | 13% / 46% | 74,754 | 80.6 | 65 – 105.2 | 11,920 Air Rune, 1,324 Blood Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Focused | Spectre Wand + Fire Crush | 0.905 | 0.893 – 0.944 | 0.739 – 1.056 | 10.1 | 12% / 45% | 97,942 | 105.6 | 85.3 – 138.1 | 10,557 Fire Rune, 2,639 Decay Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Focused | Spectre Wand + Air Torrent | 0.222 | 0.245 – 3.158 | 0.197 – 4.151 | 1.3 | 45% / 56% | 99,997 | 107.8 | 86.7 – 140.1 | 11,984 Air Rune, 1,332 Blood Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Spectre Wand + Water Crush | 0.532 | 0.552 – 0.611 | 0.459 – 1.282 | 7.6 | 15% / 43% | 63,685 | 68.6 | 55.4 – 89.6 | 10,584 Water Rune, 2,646 Decay Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Focused | Spectre Wand + Air Torrent | 0.878 | 0.969 – 1.429 | 0.785 – 1.881 | 12.7 | 26% / 66% | 106,486 | 114.8 | 92.7 – 149.8 | 11,845 Air Rune, 1,316 Blood Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Spectre Wand + Air Torrent | 4.152 | 4.109 – 4.346 | 3.457 – 4.865 | 60.7 | 56% / 5% | 63,621 | 68.6 | 55.1 – 89 | 11,258 Air Rune, 1,251 Blood Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Spectre Wand + Earth Crush | 0.89 | 0.876 – 0.927 | 0.725 – 1.033 | 7.6 | 12% / 49% | 92,915 | 100.1 | 80.8 – 130.9 | 10,584 Earth Rune, 2,646 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Spectre Wand + Water Crush | 0.711 | 0.701 – 0.742 | 0.578 – 0.827 | 6.1 | 11% / 7% | 133,610 | 144 | 116.2 – 188.3 | 10,600 Water Rune, 2,650 Decay Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Spectre Wand + Air Torrent | 2.204 | 2.172 – 2.298 | 1.801 – 2.558 | 18.9 | 25% / 79% | 145,973 | 157.3 | 127.3 – 206.3 | 11,769 Air Rune, 1,308 Blood Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Spectre Wand + Air Torrent | 0.686 | 0.758 – 1.402 | 0.612 – 1.846 | 9.6 | 25% / 65% | 133,309 | 143.7 | 116 – 187.6 | 11,883 Air Rune, 1,320 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Spectre Wand + Air Torrent | 0.539 | 0.558 – 0.618 | 0.465 – 1.04 | 4.6 | 12% / 5% | 43,502 | 46.9 | 37.8 – 61.3 | 11,944 Air Rune, 1,327 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Spectre Wand + Fire Crush | 0.742 | 0.732 – 0.774 | 0.604 – 0.865 | 7.6 | 11% / 73% | 169,066 | 182.2 | 147.1 – 238.2 | 10,584 Fire Rune, 2,646 Decay Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | Spectre Wand + Air Torrent | 4.069 | 4.017 – 4.236 | 3.34 – 4.72 | 43.6 | 54% / 52% | 103,126 | 111.1 | 89.2 – 145.5 | 11,467 Air Rune, 1,274 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Focused | Spectre Wand + Air Torrent | 0.605 | 0.668 – 3.075 | 0.538 – 4.01 | 6.2 | 43% / 58% | 87,329 | 94.1 | 74.6 – 121.7 | 11,924 Air Rune, 1,325 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Spectre Wand + Air Torrent | 1.791 | 1.767 – 1.868 | 1.464 – 2.084 | 16.4 | 24% / 58% | 104,359 | 112.5 | 91 – 147.7 | 11,799 Air Rune, 1,311 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Spectre Wand + Air Torrent | 1.681 | 1.91 – 3.297 | 1.544 – 4.4 | 6 | 6% / 6% | 111,310 | 120 | 96.7 – 156.7 | 11,927 Air Rune, 1,325 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Spectre Wand + Air Torrent | 0.477 | 0.493 – 0.541 | 0.411 – 0.768 | 2.2 | 1% / 59% | 120,745 | 130.1 | 104.8 – 170 | 11,973 Air Rune, 1,330 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Spectre Wand + Air Torrent | 0.577 | 0.599 – 0.665 | 0.497 – 1.387 | 7.7 | 16% / 44% | 83,594 | 90.1 | 72.7 – 117.6 | 11,906 Air Rune, 1,323 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Spectre Wand + Fire Crush | 0.703 | 0.693 – 0.733 | 0.572 – 0.815 | 6.5 | 9% / 52% | 127,069 | 136.9 | 110.5 – 179.1 | 10,596 Fire Rune, 2,649 Decay Rune | 0 | Windy Plains |
| Black Dragon | 85 | Focused | Spectre Wand + Water Crush | 0.578 | 0.57 – 0.603 | 0.47 – 0.671 | 5 | 9% / 75% | 163,990 | 176.7 | 142.6 – 231.2 | 10,612 Water Rune, 2,653 Decay Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Spectre Wand + Fire Crush | 0.729 | 0.715 – 0.758 | 0.593 – 0.845 | 6.1 | 11% / 72% | 190,818 | 205.7 | 166 – 269 | 10,600 Fire Rune, 2,650 Decay Rune | 0 | Windy Plains |
| Blood Imp | 86 | Focused | Spectre Wand + Fire Crush | 3.064 | 3.031 – 3.187 | 2.511 – 3.56 | 26.6 | 4% / 6% | 104,634 | 112.8 | 90.8 – 147.4 | 10,377 Fire Rune, 2,594 Decay Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Spectre Wand + Water Crush | 0.847 | 0.835 – 0.884 | 0.689 – 0.983 | 7 | 12% / 53% | 108,265 | 116.7 | 94.2 – 152.6 | 10,590 Water Rune, 2,648 Decay Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Spectre Wand + Water Crush | 1.695 | 1.666 – 1.765 | 1.383 – 1.965 | 13.2 | 22% / 61% | 114,699 | 123.6 | 99.9 – 162.1 | 10,523 Water Rune, 2,631 Decay Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Spectre Wand + Air Torrent | 2.821 | 2.769 – 2.932 | 2.304 – 3.272 | 21.3 | 38% / 57% | 115,427 | 124.4 | 100.5 – 163 | 11,739 Air Rune, 1,304 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Focused | Spectre Wand + Water Crush | 0.523 | 0.514 – 0.545 | 0.425 – 0.607 | 3.8 | 8% / 76% | 172,416 | 185.8 | 149.9 – 243 | 10,625 Water Rune, 2,656 Decay Rune | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Spectre Wand + Earth Crush | 2.845 | 2.8 – 2.966 | 2.324 – 3.3 | 18.8 | 38% / 58% | 120,495 | 129.9 | 105.1 – 170.3 | 10,463 Earth Rune, 2,616 Decay Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | Spectre Wand + Earth Crush | 3.488 | 3.413 – 3.614 | 2.845 – 4.036 | 28.6 | 45% / 53% | 115,096 | 124 | 99.8 – 162.3 | 10,356 Earth Rune, 2,589 Decay Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Spectre Wand + Air Torrent | 0.526 | 0.517 – 0.548 | 0.427 – 0.61 | 3.5 | 9% / 74% | 181,731 | 195.9 | 158 – 256.1 | 11,958 Air Rune, 1,329 Blood Rune | 0.04 | Bloodlands |
| Blood Summoner | 90 | Focused | Spectre Wand + Earth Crush | 0.763 | 0.749 – 0.795 | 0.621 – 0.886 | 5 | 11% / 56% | 127,092 | 137 | 110.5 – 179.2 | 10,612 Earth Rune, 2,653 Decay Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Spectre Wand + Earth Crush | 0.684 | 0.671 – 0.711 | 0.556 – 0.793 | 5.4 | 11% / 7% | 165,388 | 178.2 | 143.8 – 233.2 | 10,608 Earth Rune, 2,652 Decay Rune | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Spectre Wand + Water Crush | 0.431 | 0.422 – 0.447 | 0.35 – 0.501 | 0.8 | 7% / 8% | 176,298 | 190 | 153.1 – 248.2 | 10,658 Water Rune, 2,664 Decay Rune | 0.04 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Spectre Wand + Earth Crush | 0.828 | 0.816 – 0.863 | 0.673 – 0.961 | 6.3 | 12% / 52% | 120,926 | 130.3 | 105.2 – 170.4 | 10,598 Earth Rune, 2,650 Decay Rune | 0.01 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Spectre Wand + Earth Crush | 3.311 | 3.245 – 3.437 | 2.702 – 3.836 | 25.3 | 44% / 55% | 123,778 | 133.4 | 107.4 – 174.5 | 10,391 Earth Rune, 2,598 Decay Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Spectre Wand + Earth Crush | 0.62 | 0.608 – 0.644 | 0.504 – 0.72 | 2.2 | 9% / 63% | 126,480 | 136.3 | 109.9 – 178.1 | 10,643 Earth Rune, 2,661 Decay Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Spectre Wand + Earth Crush | 1.841 | 1.81 – 1.917 | 1.503 – 2.135 | 13.5 | 24% / 55% | 126,268 | 136.1 | 110 – 178.5 | 10,520 Earth Rune, 2,630 Decay Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Spectre Wand + Air Torrent | 0.575 | 0.566 – 0.599 | 0.467 – 0.668 | 5 | 8% / 75% | 239,663 | 258.3 | 208.4 – 337.9 | 11,939 Air Rune, 1,326 Blood Rune | 6.56 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Spectre Wand + Air Torrent | 0 | 0 – 2.089 | 0 – 2.74 | — | 31% / 69% |  |  | 101.5 – 168.6 | 0 Air Rune, 0 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Spectre Wand + Air Torrent | 0.216 | 0.239 – 1.193 | 0.192 – 1.576 | 1.7 | 2% / 64% | 124,964 | 134.7 | 108.3 – 175.8 | 11,979 Air Rune, 1,331 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Spectre Wand + Fire Crush | 0.469 | 0.459 – 0.485 | 0.381 – 0.544 | 1.4 | 7% / 78% | 165,819 | 178.7 | 144.1 – 233.4 | 10,651 Fire Rune, 2,663 Decay Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Focused | Spectre Wand + Fire Crush | 0.656 | 0.647 – 0.685 | 0.534 – 0.764 | 5.4 | 9% / 59% | 102,020 | 110 | 88.7 – 143.8 | 10,608 Fire Rune, 2,652 Decay Rune | 0 | Storm Valley |
| Storm Fang | 92 | Focused | Spectre Wand + Fire Crush | 2.735 | 2.701 – 2.851 | 2.239 – 3.186 | 23.8 | 36% / 63% | 140,012 | 150.9 | 121.7 – 197.5 | 10,408 Fire Rune, 2,602 Decay Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Focused | Spectre Wand + Fire Crush | 0.501 | 0.492 – 0.522 | 0.407 – 0.582 | 4.6 | 8% / 77% | 186,260 | 200.7 | 161.9 – 262.6 | 10,617 Fire Rune, 2,654 Decay Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Spectre Wand + Air Torrent | 0.571 | 0.561 – 0.594 | 0.464 – 0.662 | 4.7 | 8% / 75% | 212,086 | 228.6 | 184.4 – 299.1 | 11,942 Air Rune, 1,327 Blood Rune | 6.22 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Spectre Wand + Air Torrent | 1.592 | 1.572 – 1.66 | 1.304 – 1.858 | 13.5 | 19% / 65% | 128,969 | 139 | 112.4 – 182.3 | 11,835 Air Rune, 1,315 Blood Rune | 0.04 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Spectre Wand + Air Torrent | 2.566 | 2.53 – 2.67 | 2.095 – 2.978 | 22.8 | 35% / 61% | 120,259 | 129.6 | 104.6 – 169.7 | 11,722 Air Rune, 1,302 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Spectre Wand + Water Crush | 0.217 | 0.24 – 0.948 | 0.192 – 1.254 | 2.2 | 17% / 75% | 163,799 | 176.5 | 142.1 – 230.4 | 10,642 Water Rune, 2,661 Decay Rune | 0.76 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Spectre Wand + Water Crush | 0.272 | 0.3 – 1.236 | 0.241 – 1.635 | 2.7 | 2% / 55% | 110,684 | 119.3 | 96 – 155.7 | 10,637 Water Rune, 2,659 Decay Rune | 0.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Spectre Wand + Air Torrent | 0.692 | 0.682 – 0.721 | 0.563 – 0.803 | 5.6 | 9% / 6% | 158,927 | 171.3 | 138.2 – 224.1 | 11,932 Air Rune, 1,326 Blood Rune | 1.68 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Spectre Wand + Earth Crush | 1.415 | 1.391 – 1.471 | 1.152 – 1.642 | 7.1 | 19% / 64% | 117,434 | 126.6 | 102.2 – 165.5 | 10,589 Earth Rune, 2,647 Decay Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Spectre Wand + Water Crush | 0.454 | 0.502 – 2.614 | 0.403 – 3.441 | 4.4 | 41% / 61% | 116,006 | 125 | 100 – 162.1 | 10,619 Water Rune, 2,655 Decay Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Spectre Wand + Water Crush | 0.065 | 0.072 – 0.996 | 0.058 – 1.319 | 0.6 | 19% / 73% | 161,747 | 174.3 | 140.2 – 227.5 | 10,660 Water Rune, 2,665 Decay Rune | 1.05 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Spectre Wand + Water Crush | 0.128 | 0.141 – 1.174 | 0.113 – 1.553 | 1.1 | 2% / 56% | 91,758 | 98.9 | 79.5 – 129.1 | 10,655 Water Rune, 2,664 Decay Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Spectre Wand + Earth Crush | 2.576 | 2.532 – 2.681 | 2.102 – 2.987 | 13.4 | 34% / 62% | 144,012 | 155.2 | 125.5 – 203.6 | 10,521 Earth Rune, 2,630 Decay Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Focused | Spectre Wand + Earth Crush | 0.682 | 0.669 – 0.708 | 0.554 – 0.791 | 4.2 | 1% / 59% | 150,142 | 161.8 | 130.5 – 211.7 | 10,621 Earth Rune, 2,655 Decay Rune | 0.03 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Spectre Wand + Earth Crush | 0.497 | 0.487 – 0.515 | 0.404 – 0.576 | 3 | 8% / 75% | 163,964 | 176.7 | 142.5 – 230.9 | 10,634 Earth Rune, 2,659 Decay Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Spectre Wand + Earth Crush | 0.671 | 0.658 – 0.698 | 0.545 – 0.778 | 3.3 | 1% / 6% | 132,624 | 142.9 | 115.3 – 186.8 | 10,631 Earth Rune, 2,658 Decay Rune | 0.03 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Spectre Wand + Earth Crush | 0.503 | 0.492 – 0.52 | 0.408 – 0.582 | 0.3 | 8% / 67% | 90,220 | 97.2 | 78.4 – 127 | 10,663 Earth Rune, 2,666 Decay Rune | 0 | Kraken's Domain (dungeon) |

### Mốc 99

320 dòng (quái × stance cho Magic XP).

| Quái | Lv | Stance | Đồ | Magic XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Empowered | Storm Elemental Staff + Air Torrent | 1.07 | 1.027 – 1.242 | 0.799 – 7.479 | 481.5 | 94% / 2% | 5 | 0 | 0 – 0 | 4,999 Air Rune, 555 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Empowered | Storm Elemental Staff + Air Torrent | 1.054 | 1.012 – 1.22 | 0.789 – 6.168 | 474.1 | 93% / 2% | 26 | 0 | 0 – 0 | 5,073 Air Rune, 564 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Empowered | Storm Elemental Staff + Air Torrent | 1.07 | 1.03 – 1.242 | 0.799 – 7.777 | 481.5 | 93% / 1% | 12 | 0 | 0 – 0 | 4,999 Air Rune, 555 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Empowered | Storm Elemental Staff + Air Torrent | 2.063 | 1.978 – 2.38 | 1.553 – 7.66 | 464.2 | 93% / 3% | 22 | 0 | 0 – 0 | 5,172 Air Rune, 575 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Empowered | Storm Elemental Staff + Air Torrent | 1.994 | 1.91 – 2.282 | 1.51 – 6.364 | 448.6 | 92% / 3% | 51 | 0 | 0 – 0.1 | 5,328 Air Rune, 592 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Storm Elemental Staff + Air Torrent | 2.463 | 2.354 – 2.81 | 1.866 – 7.917 | 443.3 | 93% / 3% | 31 | 0 | 0 – 0 | 5,381 Air Rune, 598 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Storm Elemental Staff + Fire Torrent | 2.941 | 2.812 – 3.357 | 2.229 – 8.165 | 441.1 | 91% / 2% | 61 | 0 | 0 – 0.1 | 5,403 Fire Rune, 600 Blood Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Empowered | Storm Elemental Staff + Air Torrent | 2.519 | 2.41 – 2.885 | 1.906 – 8.84 | 453.5 | 92% / 5% | 99 | 0.1 | 0.1 – 0.1 | 5,280 Air Rune, 587 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Storm Elemental Staff + Air Torrent | 3.292 | 3.16 – 3.726 | 2.509 – 8.112 | 423.2 | 92% / 5% | 65 | 0 | 0 – 0.1 | 5,582 Air Rune, 620 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Empowered | Storm Elemental Staff + Water Torrent | 2.887 | 2.788 – 3.288 | 2.199 – 7.001 | 433 | 86% / 7% | 429 | 0.3 | 0.2 – 0.4 | 5,484 Water Rune, 609 Blood Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Storm Elemental Staff + Air Torrent | 6.078 | 5.876 – 6.716 | 4.766 – 8.673 | 341.9 | 91% / 7% | 181 | 0.1 | 0.1 – 0.2 | 6,396 Air Rune, 711 Blood Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Empowered | Storm Elemental Staff + Air Torrent | 3.692 | 3.545 – 4.167 | 2.835 – 8.058 | 415.3 | 91% / 5% | 135 | 0.1 | 0.1 – 0.1 | 5,661 Air Rune, 629 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Storm Elemental Staff + Earth Torrent | 3.316 | 3.198 – 3.772 | 2.527 – 7.979 | 426.3 | 88% / 5% | 227 | 0.1 | 0.1 – 0.2 | 5,552 Earth Rune, 617 Blood Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Storm Elemental Staff + Water Torrent | 5.356 | 5.207 – 6.045 | 4.183 – 8.624 | 370.8 | 85% / 6% | 505 | 0.3 | 0.2 – 0.5 | 6,107 Water Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Storm Elemental Staff + Fire Torrent | 4.096 | 3.98 – 4.646 | 3.204 – 7.274 | 368.6 | 8% / 14% | 2,670 | 1.7 | 1.3 – 2.4 | 6,129 Fire Rune, 681 Blood Rune | 0 | Slime Forest |
| Bee | 23 | Empowered | Storm Elemental Staff + Fire Torrent | 4.598 | 4.507 – 5.115 | 3.712 – 7.225 | 295.6 | 71% / 12% | 4,048 | 2.6 | 2 – 3.5 | 6,860 Fire Rune, 762 Blood Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Empowered | Storm Elemental Staff + Air Torrent | 5.971 | 5.795 – 6.651 | 4.647 – 8.787 | 358.3 | 9% / 9% | 526 | 0.3 | 0.3 – 0.5 | 6,232 Air Rune, 692 Blood Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Empowered | Storm Elemental Staff + Earth Torrent | 4.412 | 4.265 – 5.005 | 3.427 – 9.113 | 397 | 87% / 11% | 1,152 | 0.7 | 0.6 – 1 | 5,844 Earth Rune, 649 Blood Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Storm Elemental Staff + Water Torrent | 7.009 | 6.9 – 7.557 | 5.807 – 9.19 | 210.3 | 78% / 9% | 1,626 | 1.1 | 0.8 – 1.4 | 7,714 Water Rune, 857 Blood Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Storm Elemental Staff + Fire Torrent | 4.937 | 4.859 – 5.364 | 4.061 – 6.968 | 233.9 | 62% / 17% | 7,089 | 4.6 | 3.6 – 6 | 7,478 Fire Rune, 831 Blood Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Storm Elemental Staff + Fire Torrent | 6.17 | 6.026 – 6.819 | 4.993 – 8.832 | 308.5 | 79% / 9% | 1,617 | 1 | 0.8 – 1.4 | 6,731 Fire Rune, 748 Blood Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Storm Elemental Staff + Earth Torrent | 5.163 | 5.008 – 5.785 | 4.155 – 8.432 | 331.9 | 79% / 9% | 1,930 | 1.2 | 0.9 – 1.7 | 6,496 Earth Rune, 722 Blood Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Empowered | Storm Elemental Staff + Air Torrent | 3.756 | 3.668 – 4.153 | 3.037 – 5.599 | 281.7 | 62% / 19% | 5,285 | 3.4 | 2.6 – 4.5 | 6,999 Air Rune, 778 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Storm Elemental Staff + Fire Torrent | 5.607 | 5.527 – 6.072 | 4.622 – 7.699 | 219.4 | 67% / 24% | 12,479 | 8 | 6.3 – 10.5 | 7,622 Fire Rune, 847 Blood Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Empowered | Storm Elemental Staff + Air Torrent | 4.807 | 4.738 – 5.164 | 4.001 – 6.442 | 180.3 | 62% / 22% | 8,914 | 5.7 | 4.5 – 7.5 | 8,014 Air Rune, 890 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Storm Elemental Staff + Air Torrent | 5.013 | 4.878 – 5.611 | 4.044 – 8.091 | 322.3 | 75% / 12% | 2,816 | 1.8 | 1.4 – 2.5 | 6,592 Air Rune, 732 Blood Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Empowered | Storm Elemental Staff + Fire Torrent | 7.563 | 7.39 – 8.294 | 6.133 – 10.65 | 272.3 | 83% / 15% | 2,909 | 1.9 | 1.4 – 2.5 | 7,093 Fire Rune, 788 Blood Rune | 0 | Murkwoods |
| Treant | 36 | Empowered | Storm Elemental Staff + Air Torrent | 4.511 | 5.099 – 5.961 | 4.053 – 7.841 | 162.4 | 8% / 24% | 5,724 | 3.7 | 2.8 – 4.6 | 8,193 Air Rune, 910 Blood Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Empowered | Storm Elemental Staff + Fire Torrent | 7.559 | 7.41 – 8.222 | 6.17 – 10.465 | 251.9 | 79% / 17% | 6,772 | 4.3 | 3.4 – 5.7 | 7,296 Fire Rune, 811 Blood Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Storm Elemental Staff + Fire Torrent | 7.461 | 7.31 – 8.215 | 6.012 – 10.664 | 291.9 | 86% / 16% | 4,054 | 2.6 | 2 – 3.5 | 6,896 Fire Rune, 766 Blood Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Storm Elemental Staff + Air Torrent | 7.717 | 7.55 – 8.311 | 6.345 – 9.845 | 231.5 | 83% / 15% | 4,795 | 3.1 | 2.4 – 4 | 7,501 Air Rune, 833 Blood Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Empowered | Storm Elemental Staff + Water Torrent | 1.879 | 1.99 – 2.316 | 1.643 – 7.975 | 56.4 | 71% / 14% | 5,562 | 3.6 | 2.5 – 4.6 | 9,254 Water Rune, 1,028 Blood Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Storm Elemental Staff + Air Torrent | 5.171 | 5.092 – 5.5 | 4.305 – 6.41 | 145.4 | 59% / 27% | 17,104 | 11 | 8.7 – 14.3 | 8,362 Air Rune, 929 Blood Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Empowered | Storm Elemental Staff + Earth Torrent | 7.704 | 7.579 – 8.338 | 6.333 – 10.39 | 231.1 | 77% / 18% | 7,162 | 4.6 | 3.6 – 6 | 7,505 Earth Rune, 834 Blood Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Storm Elemental Staff + Earth Torrent | 6.501 | 6.399 – 7.032 | 5.369 – 8.783 | 216.7 | 7% / 14% | 4,558 | 2.9 | 2.3 – 3.8 | 7,649 Earth Rune, 850 Blood Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Storm Elemental Staff + Air Torrent | 4.635 | 4.571 – 4.974 | 3.872 – 6.168 | 160.4 | 58% / 26% | 11,567 | 7.4 | 5.8 – 9.7 | 8,212 Air Rune, 912 Blood Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Empowered | Storm Elemental Staff + Fire Torrent | 8.016 | 7.893 – 8.685 | 6.601 – 10.829 | 225.5 | 8% / 18% | 4,868 | 3.1 | 2.5 – 4.1 | 7,562 Fire Rune, 840 Blood Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Storm Elemental Staff + Air Torrent | 4.804 | 4.732 – 5.11 | 3.998 – 6.001 | 144.1 | 55% / 28% | 13,630 | 8.8 | 6.9 – 11.4 | 8,376 Air Rune, 931 Blood Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Storm Elemental Staff + Fire Torrent | 6.176 | 6.088 – 6.618 | 5.153 – 7.98 | 168.4 | 6% / 17% | 11,644 | 7.5 | 5.8 – 9.8 | 8,132 Fire Rune, 904 Blood Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Storm Elemental Staff + Air Torrent | 3.785 | 3.75 – 3.971 | 3.134 – 4.431 | 41.5 | 39% / 39% | 25,333 | 16.3 | 13.1 – 21.3 | 9,402 Air Rune, 1,045 Blood Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Storm Elemental Staff + Water Torrent | 5.439 | 5.364 – 5.737 | 4.496 – 6.526 | 92.4 | 49% / 37% | 26,054 | 16.8 | 13.3 – 21.6 | 8,894 Water Rune, 988 Blood Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Empowered | Storm Elemental Staff + Air Torrent | 7.446 | 7.322 – 8.096 | 6.119 – 10.5 | 239.3 | 78% / 19% | 7,109 | 4.6 | 3.6 – 6 | 7,423 Air Rune, 825 Blood Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 5.715 | 5.633 – 6.097 | 4.754 – 7.221 | 142.9 | 58% / 33% | 23,614 | 15.2 | 12 – 19.7 | 8,388 Fire Rune, 932 Blood Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Storm Elemental Staff + Earth Torrent | 1.59 | 1.683 – 2.043 | 1.389 – 5.63 | 57.2 | 55% / 29% | 24,746 | 15.9 | 11.8 – 20.5 | 9,245 Earth Rune, 1,027 Blood Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Storm Elemental Staff + Fire Torrent | 6.467 | 6.374 – 6.926 | 5.39 – 8.298 | 166.3 | 62% / 17% | 6,705 | 4.3 | 3.4 – 5.6 | 8,154 Fire Rune, 906 Blood Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Storm Elemental Staff + Air Torrent | 6.433 | 7.069 – 8.092 | 5.779 – 10.583 | 160.8 | 88% / 18% | 4,910 | 3.2 | 2.4 – 4 | 8,209 Air Rune, 912 Blood Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Storm Elemental Staff + Fire Torrent | 5.327 | 5.261 – 5.656 | 4.438 – 6.534 | 126.2 | 52% / 3% | 14,191 | 9.1 | 7.2 – 11.8 | 8,556 Fire Rune, 951 Blood Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Storm Elemental Staff + Air Torrent | 8.111 | 7.955 – 8.704 | 6.752 – 10.257 | 192.1 | 84% / 19% | 8,025 | 5.2 | 4 – 6.7 | 7,895 Air Rune, 877 Blood Rune | 0 | Silted Oasis |
| Sailfish | 48 | Empowered | Storm Elemental Staff + Earth Torrent | 2.235 | 2.354 – 2.976 | 1.939 – 8.688 | 71.8 | 76% / 2% | 12,891 | 8.3 | 5.8 – 10.6 | 9,099 Earth Rune, 1,011 Blood Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Storm Elemental Staff + Air Torrent | 3.711 | 3.67 – 3.923 | 3.07 – 4.49 | 79.5 | 38% / 39% | 31,124 | 20 | 16 – 26.1 | 9,022 Air Rune, 1,002 Blood Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Empowered | Storm Elemental Staff + Air Torrent | 2.333 | 2.471 – 2.833 | 2.034 – 8.489 | 56.8 | 75% / 23% | 10,771 | 6.9 | 5.1 – 8.9 | 9,250 Air Rune, 1,028 Blood Rune | 0 | Misty Thicket |
| Wolf | 50 | Empowered | Storm Elemental Staff + Air Torrent | 7.598 | 7.446 – 8.119 | 6.321 – 9.423 | 189.9 | 75% / 21% | 8,824 | 5.7 | 4.5 – 7.4 | 7,917 Air Rune, 880 Blood Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Empowered | Storm Elemental Staff + Earth Torrent | 2.296 | 2.433 – 2.936 | 1.999 – 8.913 | 62.6 | 74% / 24% | 18,112 | 11.6 | 8.4 – 15 | 9,191 Earth Rune, 1,021 Blood Rune | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Storm Elemental Staff + Air Torrent | 9.105 | 8.922 – 9.585 | 7.533 – 10.799 | 126.1 | 8% / 27% | 13,604 | 8.8 | 6.9 – 11.3 | 8,556 Air Rune, 951 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Empowered | Storm Elemental Staff + Air Torrent | 4.282 | 4.229 – 4.535 | 3.544 – 5.218 | 85.6 | 45% / 34% | 29,165 | 18.8 | 14.9 – 24.3 | 8,961 Air Rune, 996 Blood Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Empowered | Storm Elemental Staff + Air Torrent | 2.175 | 2.155 – 2.317 | 1.808 – 2.712 | 69.9 | 23% / 36% | 40,680 | 26.1 | 21 – 34 | 9,119 Air Rune, 1,013 Blood Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Empowered | Storm Elemental Staff + Fire Torrent | 8.66 | 8.53 – 9.194 | 7.229 – 10.681 | 169.4 | 73% / 25% | 12,544 | 8.1 | 6.3 – 10.5 | 8,122 Fire Rune, 902 Blood Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Storm Elemental Staff + Air Torrent | 5.14 | 5.098 – 5.474 | 4.277 – 6.421 | 115.7 | 48% / 22% | 15,299 | 9.8 | 7.8 – 12.7 | 8,661 Air Rune, 962 Blood Rune | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Storm Elemental Staff + Earth Torrent | 1.754 | 1.862 – 2.157 | 1.535 – 6.91 | 45.1 | 58% / 2% | 17,644 | 11.3 | 8.4 – 14.7 | 9,367 Earth Rune, 1,041 Blood Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Storm Elemental Staff + Water Torrent | 4.02 | 3.979 – 4.342 | 3.346 – 5.773 | 180.9 | 44% / 24% | 20,764 | 13.3 | 10.5 – 17.4 | 8,008 Water Rune, 890 Blood Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Storm Elemental Staff + Air Torrent | 4.421 | 4.968 – 7.003 | 3.997 – 9.302 | 82.9 | 73% / 2% | 10,491 | 6.7 | 5.1 – 8.7 | 8,989 Air Rune, 999 Blood Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Empowered | Storm Elemental Staff + Air Torrent | 7.636 | 7.516 – 8.107 | 6.358 – 9.372 | 146.2 | 72% / 24% | 16,005 | 10.3 | 8.1 – 13.3 | 8,355 Air Rune, 928 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Storm Elemental Staff + Water Torrent | 4.028 | 3.994 – 4.242 | 3.341 – 4.772 | 49 | 34% / 5% | 54,582 | 35.1 | 28.2 – 45.8 | 9,328 Water Rune, 1,036 Blood Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Storm Elemental Staff + Fire Torrent | 6.052 | 5.981 – 6.389 | 5.021 – 7.319 | 106.8 | 51% / 23% | 12,777 | 8.2 | 6.5 – 10.6 | 8,749 Fire Rune, 972 Blood Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Empowered | Storm Elemental Staff + Air Torrent | 2.684 | 2.668 – 2.847 | 2.227 – 3.208 | 50.3 | 27% / 38% | 44,223 | 28.4 | 22.8 – 37.1 | 9,314 Air Rune, 1,035 Blood Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Storm Elemental Staff + Earth Torrent | 2.316 | 2.455 – 2.852 | 2.029 – 9.831 | 53.4 | 8% / 25% | 18,577 | 11.9 | 8.6 – 15.4 | 9,283 Earth Rune, 1,032 Blood Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Storm Elemental Staff + Water Torrent | 4.284 | 4.236 – 4.516 | 3.551 – 5.063 | 67.6 | 38% / 48% | 49,735 | 32 | 25.7 – 41.6 | 9,141 Water Rune, 1,016 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Storm Elemental Staff + Air Torrent | 4.496 | 5.005 – 7.72 | 4.056 – 10.18 | 77.8 | 83% / 28% | 25,085 | 16.1 | 12 – 20.7 | 9,039 Air Rune, 1,004 Blood Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Storm Elemental Staff + Earth Torrent | 6.655 | 6.568 – 6.976 | 5.515 – 7.839 | 74.9 | 53% / 23% | 20,824 | 13.4 | 10.7 – 17.5 | 9,069 Earth Rune, 1,008 Blood Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Storm Elemental Staff + Air Torrent | 9.537 | 9.357 – 10.074 | 7.926 – 11.468 | 140.7 | 76% / 34% | 19,587 | 12.6 | 10 – 16.3 | 8,410 Air Rune, 934 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Storm Elemental Staff + Air Torrent | 3.527 | 3.895 – 5.737 | 3.162 – 7.438 | 57.7 | 62% / 51% | 42,911 | 27.6 | 21.1 – 35.6 | 9,240 Air Rune, 1,027 Blood Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Empowered | Storm Elemental Staff + Air Torrent | 6.225 | 6.924 – 8.015 | 5.619 – 10.579 | 112 | 79% / 28% | 20,596 | 13.2 | 10 – 16.8 | 8,697 Air Rune, 966 Blood Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Empowered | Storm Elemental Staff + Water Torrent | 5.097 | 5.573 – 6.43 | 4.58 – 8.29 | 72.8 | 62% / 28% | 29,222 | 18.8 | 14.5 – 24.2 | 9,089 Water Rune, 1,010 Blood Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Storm Elemental Staff + Earth Torrent | 3.226 | 3.41 – 3.809 | 2.821 – 10.671 | 47.6 | 78% / 29% | 27,711 | 17.8 | 13.3 – 23.1 | 9,342 Earth Rune, 1,038 Blood Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Storm Elemental Staff + Earth Torrent | 1.794 | 1.885 – 2.095 | 1.554 – 5.92 | 26.5 | 44% / 26% | 29,007 | 18.6 | 14.5 – 24.3 | 9,553 Earth Rune, 1,062 Blood Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Empowered | Storm Elemental Staff + Earth Torrent | 1.322 | 1.387 – 1.539 | 1.141 – 4.134 | 19.5 | 33% / 47% | 51,891 | 33.4 | 26.5 – 43.5 | 9,623 Earth Rune, 1,069 Blood Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Storm Elemental Staff + Fire Torrent | 5.193 | 5.135 – 5.486 | 4.3 – 6.234 | 77.9 | 43% / 26% | 25,679 | 16.5 | 13.2 – 21.6 | 9,039 Fire Rune, 1,004 Blood Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Empowered | Storm Elemental Staff + Fire Torrent | 7.453 | 7.376 – 7.8 | 6.204 – 8.69 | 61 | 59% / 42% | 32,804 | 21.1 | 17 – 27.4 | 9,208 Fire Rune, 1,023 Blood Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Empowered | Storm Elemental Staff + Fire Torrent | 7.62 | 7.526 – 8.053 | 6.314 – 9.206 | 100.8 | 59% / 37% | 38,910 | 25 | 19.8 – 32.2 | 8,809 Fire Rune, 979 Blood Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Storm Elemental Staff + Earth Torrent | 1.85 | 1.943 – 2.156 | 1.602 – 6.219 | 26 | 46% / 26% | 30,928 | 19.9 | 15.4 – 25.9 | 9,558 Earth Rune, 1,062 Blood Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Empowered | Storm Elemental Staff + Air Torrent | 7.351 | 7.221 – 7.747 | 6.103 – 8.845 | 110.3 | 65% / 3% | 28,404 | 18.3 | 14.4 – 23.6 | 8,714 Air Rune, 968 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Storm Elemental Staff + Water Torrent | 2.997 | 2.974 – 3.155 | 2.481 – 3.54 | 31.7 | 26% / 6% | 84,798 | 54.5 | 43.8 – 71.5 | 9,501 Water Rune, 1,056 Blood Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Storm Elemental Staff + Air Torrent | 2.741 | 2.722 – 2.889 | 2.269 – 3.245 | 35.2 | 23% / 56% | 81,363 | 52.3 | 42 – 68.7 | 9,466 Air Rune, 1,052 Blood Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Storm Elemental Staff + Water Torrent | 1.986 | 2.204 – 4.461 | 1.779 – 5.801 | 25.9 | 47% / 61% | 85,342 | 54.9 | 43 – 70.9 | 9,559 Water Rune, 1,062 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Storm Elemental Staff + Air Torrent | 2.673 | 2.663 – 2.827 | 2.212 – 3.203 | 32.5 | 23% / 58% | 79,311 | 51 | 41 – 66.9 | 9,493 Air Rune, 1,055 Blood Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Storm Elemental Staff + Water Torrent | 3.421 | 3.403 – 3.612 | 2.833 – 4.067 | 42.2 | 3% / 56% | 80,775 | 51.9 | 41.7 – 68 | 9,396 Water Rune, 1,044 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Empowered | Storm Elemental Staff + Air Torrent | 6.176 | 6.103 – 6.499 | 5.12 – 7.293 | 70.4 | 53% / 37% | 37,858 | 24.3 | 19.5 – 31.7 | 9,114 Air Rune, 1,013 Blood Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Storm Elemental Staff + Earth Torrent | 4.912 | 4.872 – 5.177 | 4.085 – 5.786 | 55.3 | 39% / 3% | 30,305 | 19.5 | 15.7 – 25.4 | 9,265 Earth Rune, 1,030 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Empowered | Storm Elemental Staff + Fire Torrent | 6.92 | 6.836 – 7.276 | 5.737 – 8.165 | 72.4 | 52% / 38% | 48,332 | 31.1 | 24.9 – 40.5 | 9,093 Fire Rune, 1,010 Blood Rune | 0 | Desert Plains |
| Sea Drake | 70 | Empowered | Storm Elemental Staff + Earth Torrent | 4.951 | 4.903 – 5.185 | 4.082 – 5.765 | 36.5 | 35% / 34% | 41,587 | 26.7 | 21.5 – 35.1 | 9,453 Earth Rune, 1,050 Blood Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Empowered | Storm Elemental Staff + Water Torrent | 4.295 | 4.758 – 8.703 | 3.865 – 11.228 | 49.5 | 8% / 44% | 46,688 | 30 | 22.9 – 38.5 | 9,322 Water Rune, 1,036 Blood Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Storm Elemental Staff + Air Torrent | 8.7 | 8.545 – 9.069 | 7.165 – 10.132 | 94.3 | 74% / 34% | 35,606 | 22.9 | 18.1 – 29.5 | 8,874 Air Rune, 986 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Storm Elemental Staff + Earth Torrent | 4.744 | 4.7 – 4.983 | 3.933 – 5.571 | 48.5 | 38% / 31% | 34,850 | 22.4 | 18 – 29.3 | 9,333 Earth Rune, 1,037 Blood Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Storm Elemental Staff + Air Torrent | 8.468 | 8.332 – 8.827 | 6.998 – 9.922 | 82 | 73% / 41% | 46,754 | 30.1 | 23.9 – 39.1 | 8,998 Air Rune, 1,000 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Storm Elemental Staff + Earth Torrent | 4.561 | 4.519 – 4.799 | 3.777 – 5.364 | 41.9 | 37% / 32% | 36,632 | 23.6 | 18.9 – 30.8 | 9,399 Earth Rune, 1,044 Blood Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Storm Elemental Staff + Air Torrent | 8.977 | 8.83 – 9.372 | 7.4 – 10.548 | 88.8 | 69% / 4% | 57,754 | 37.1 | 29.4 – 48.1 | 8,930 Air Rune, 992 Blood Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Storm Elemental Staff + Earth Torrent | 4.445 | 4.405 – 4.66 | 3.659 – 5.182 | 32 | 36% / 33% | 38,814 | 24.9 | 20.1 – 32.7 | 9,498 Earth Rune, 1,055 Blood Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Storm Elemental Staff + Water Torrent | 2.728 | 3.007 – 8.277 | 2.434 – 10.803 | 12.3 | 77% / 54% | 52,972 | 34.1 | 26.9 – 44.1 | 9,695 Water Rune, 1,077 Blood Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Storm Elemental Staff + Air Torrent | 3.246 | 3.216 – 3.405 | 2.675 – 3.793 | 29.5 | 25% / 4% | 55,191 | 35.5 | 28.5 – 46.5 | 9,523 Air Rune, 1,058 Blood Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Storm Elemental Staff + Earth Torrent | 2.931 | 2.873 – 3.045 | 2.385 – 3.399 | 7 | 24% / 47% | 56,819 | 36.5 | 29.5 – 47.8 | 9,748 Earth Rune, 1,083 Blood Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Storm Elemental Staff + Water Torrent | 2.286 | 2.256 – 2.384 | 1.873 – 2.668 | 15.8 | 2% / 68% | 116,362 | 74.8 | 60.5 – 98.2 | 9,660 Water Rune, 1,073 Blood Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Storm Elemental Staff + Fire Torrent | 2.077 | 2.062 – 2.181 | 1.718 – 2.445 | 23.4 | 18% / 63% | 112,190 | 72.1 | 58.2 – 94.4 | 9,584 Fire Rune, 1,065 Blood Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Storm Elemental Staff + Air Torrent | 1.112 | 1.161 – 1.287 | 0.956 – 3.219 | 10.8 | 24% / 42% | 65,767 | 42.3 | 34 – 55.2 | 9,710 Air Rune, 1,079 Blood Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Storm Elemental Staff + Fire Torrent | 2.811 | 2.782 – 2.943 | 2.318 – 3.284 | 22 | 22% / 41% | 85,611 | 55 | 44.4 – 72.1 | 9,598 Fire Rune, 1,066 Blood Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | Storm Elemental Staff + Air Torrent | 1.992 | 2.199 – 8.324 | 1.774 – 10.824 | 8.2 | 76% / 52% | 89,817 | 57.7 | 45.6 – 74.7 | 9,737 Air Rune, 1,082 Blood Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Storm Elemental Staff + Water Torrent | 1.298 | 1.355 – 1.503 | 1.117 – 3.809 | 13 | 28% / 39% | 55,974 | 36 | 28.8 – 47 | 9,688 Water Rune, 1,076 Blood Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Storm Elemental Staff + Air Torrent | 2.474 | 2.725 – 3.325 | 2.216 – 4.33 | 25 | 39% / 63% | 98,177 | 63.1 | 50.7 – 82.2 | 9,568 Air Rune, 1,063 Blood Rune | 0 | Dreary Barrens |
| Vampire | 79 | Empowered | Storm Elemental Staff + Air Torrent | 6.131 | 6.068 – 6.422 | 5.098 – 7.196 | 62.7 | 53% / 45% | 55,620 | 35.8 | 28.8 – 46.4 | 9,191 Air Rune, 1,021 Blood Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Storm Elemental Staff + Earth Torrent | 2.728 | 2.692 – 2.844 | 2.229 – 3.183 | 16.4 | 22% / 45% | 81,539 | 52.4 | 42.4 – 68.8 | 9,654 Earth Rune, 1,073 Blood Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Storm Elemental Staff + Water Torrent | 1.799 | 1.775 – 1.881 | 1.473 – 2.103 | 10.8 | 16% / 67% | 125,339 | 80.6 | 65.1 – 105.5 | 9,710 Water Rune, 1,079 Blood Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Storm Elemental Staff + Air Torrent | 8.395 | 8.293 – 8.765 | 6.929 – 9.761 | 50.4 | 64% / 77% | 133,892 | 86.1 | 69.2 – 112.3 | 9,314 Air Rune, 1,035 Blood Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Empowered | Storm Elemental Staff + Air Torrent | 2.09 | 2.315 – 3.228 | 1.872 – 4.228 | 20.4 | 38% / 62% | 122,260 | 78.6 | 63.1 – 102.3 | 9,614 Air Rune, 1,068 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Storm Elemental Staff + Air Torrent | 1.333 | 1.383 – 1.536 | 1.149 – 2.964 | 8 | 21% / 46% | 39,468 | 25.4 | 20.5 – 33.1 | 9,738 Air Rune, 1,082 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Storm Elemental Staff + Fire Torrent | 2.26 | 2.231 – 2.357 | 1.852 – 2.638 | 16.3 | 2% / 71% | 158,933 | 102.2 | 82.7 – 134.2 | 9,655 Fire Rune, 1,073 Blood Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Empowered | Storm Elemental Staff + Air Torrent | 5.96 | 5.89 – 6.234 | 4.909 – 6.924 | 44.7 | 51% / 47% | 90,934 | 58.5 | 47 – 76.5 | 9,371 Air Rune, 1,041 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Storm Elemental Staff + Air Torrent | 3.198 | 3.516 – 8.405 | 2.864 – 10.861 | 23 | 76% / 54% | 78,158 | 50.2 | 39.1 – 64.7 | 9,588 Air Rune, 1,065 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Storm Elemental Staff + Air Torrent | 7.236 | 7.143 – 7.534 | 5.939 – 8.394 | 46.5 | 63% / 55% | 92,214 | 59.3 | 47.6 – 77.6 | 9,353 Air Rune, 1,039 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Empowered | Storm Elemental Staff + Air Torrent | 3.142 | 3.655 – 4.731 | 2.932 – 6.503 | 7.9 | 58% / 57% | 100,918 | 64.9 | 52.4 – 84.8 | 9,740 Air Rune, 1,082 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Storm Elemental Staff + Air Torrent | 1.231 | 1.273 – 1.403 | 1.06 – 2.226 | 4 | 18% / 56% | 110,431 | 71 | 57.2 – 92.8 | 9,778 Air Rune, 1,086 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Storm Elemental Staff + Air Torrent | 1.381 | 1.444 – 1.601 | 1.188 – 3.871 | 12.9 | 29% / 4% | 73,674 | 47.4 | 38 – 61.8 | 9,689 Air Rune, 1,076 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Storm Elemental Staff + Fire Torrent | 2.135 | 2.108 – 2.235 | 1.751 – 2.503 | 13.7 | 17% / 48% | 112,726 | 72.5 | 58.6 – 95.1 | 9,681 Fire Rune, 1,076 Blood Rune | 0 | Windy Plains |
| Black Dragon | 85 | Empowered | Storm Elemental Staff + Water Torrent | 1.771 | 1.745 – 1.847 | 1.444 – 2.059 | 10.8 | 16% / 73% | 155,206 | 99.8 | 80.6 – 130.6 | 9,710 Water Rune, 1,079 Blood Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Storm Elemental Staff + Fire Torrent | 1.826 | 1.802 – 1.907 | 1.495 – 2.13 | 10.7 | 17% / 7% | 179,992 | 115.7 | 93.5 – 151.5 | 9,711 Fire Rune, 1,079 Blood Rune | 0 | Windy Plains |
| Blood Imp | 86 | Empowered | Storm Elemental Staff + Fire Torrent | 4.719 | 4.666 – 4.921 | 3.884 – 5.502 | 28.7 | 36% / 56% | 94,857 | 61 | 49.1 – 79.8 | 9,531 Fire Rune, 1,059 Blood Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Storm Elemental Staff + Water Torrent | 2.658 | 2.623 – 2.771 | 2.171 – 3.095 | 15.4 | 22% / 48% | 96,300 | 61.9 | 50.1 – 81.3 | 9,664 Water Rune, 1,074 Blood Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Storm Elemental Staff + Water Torrent | 7.721 | 7.616 – 8.027 | 6.329 – 8.948 | 42.1 | 6% / 57% | 102,284 | 65.8 | 52.8 – 86 | 9,397 Water Rune, 1,044 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Empowered | Storm Elemental Staff + Air Torrent | 3.961 | 3.907 – 4.128 | 3.235 – 4.61 | 21 | 35% / 53% | 104,008 | 66.9 | 54 – 87.6 | 9,608 Air Rune, 1,068 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Storm Elemental Staff + Water Torrent | 1.589 | 1.567 – 1.658 | 1.295 – 1.852 | 8.2 | 15% / 74% | 163,855 | 105.3 | 85 – 137.7 | 9,736 Water Rune, 1,082 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Empowered | Storm Elemental Staff + Earth Torrent | 4.388 | 4.327 – 4.574 | 3.584 – 5.094 | 20.2 | 34% / 54% | 108,754 | 69.9 | 56.5 – 91.7 | 9,616 Earth Rune, 1,068 Blood Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Empowered | Storm Elemental Staff + Earth Torrent | 5.361 | 5.301 – 5.588 | 4.413 – 6.244 | 30.7 | 41% / 49% | 101,880 | 65.5 | 52.7 – 85.8 | 9,511 Earth Rune, 1,057 Blood Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Storm Elemental Staff + Air Torrent | 1.234 | 1.216 – 1.287 | 1.003 – 1.431 | 5.7 | 13% / 72% | 172,651 | 111 | 89.6 – 145.2 | 9,761 Air Rune, 1,085 Blood Rune | 0 | Bloodlands |
| Blood Summoner | 90 | Empowered | Storm Elemental Staff + Earth Torrent | 2.399 | 2.363 – 2.502 | 1.956 – 2.787 | 11.1 | 2% / 52% | 114,630 | 73.7 | 59.6 – 96.5 | 9,707 Earth Rune, 1,079 Blood Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Storm Elemental Staff + Earth Torrent | 1.743 | 1.717 – 1.817 | 1.42 – 2.022 | 9.7 | 16% / 67% | 154,733 | 99.5 | 80.3 – 130.1 | 9,721 Earth Rune, 1,080 Blood Rune | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Storm Elemental Staff + Water Torrent | 1.353 | 1.323 – 1.399 | 1.098 – 1.568 | 1.9 | 13% / 78% | 169,317 | 108.8 | 87.8 – 142.2 | 9,800 Water Rune, 1,089 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 2.574 | 2.539 – 2.684 | 2.101 – 2.997 | 13.8 | 22% / 48% | 107,510 | 69.1 | 55.9 – 90.7 | 9,680 Earth Rune, 1,076 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 5.13 | 5.074 – 5.338 | 4.206 – 5.963 | 27.5 | 4% / 5% | 110,190 | 70.8 | 57 – 92.6 | 9,543 Earth Rune, 1,060 Blood Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Storm Elemental Staff + Earth Torrent | 1.993 | 1.955 – 2.074 | 1.62 – 2.312 | 4.8 | 17% / 6% | 116,901 | 75.2 | 60.6 – 98.3 | 9,770 Earth Rune, 1,086 Blood Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Storm Elemental Staff + Earth Torrent | 7.916 | 7.809 – 8.236 | 6.493 – 9.182 | 40.7 | 63% / 5% | 109,735 | 70.5 | 56.6 – 92.4 | 9,411 Earth Rune, 1,046 Blood Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Storm Elemental Staff + Air Torrent | 1.351 | 1.332 – 1.409 | 1.099 – 1.571 | 8.2 | 12% / 73% | 228,000 | 146.6 | 118.3 – 191.6 | 9,736 Air Rune, 1,082 Blood Rune | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Storm Elemental Staff + Air Torrent | 0.202 | 0.223 – 7.345 | 0.179 – 9.598 | 0.1 | 69% / 66% | 114,234 | 73.4 | 59 – 96 | 9,817 Air Rune, 1,091 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Storm Elemental Staff + Air Torrent | 1.957 | 2.159 – 5.275 | 1.747 – 6.919 | 10.7 | 56% / 61% | 114,837 | 73.8 | 59.1 – 95.9 | 9,711 Air Rune, 1,079 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 1.456 | 1.426 – 1.507 | 1.182 – 1.689 | 3.1 | 13% / 76% | 158,562 | 101.9 | 82.2 – 133.2 | 9,787 Fire Rune, 1,087 Blood Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 2.057 | 2.027 – 2.145 | 1.678 – 2.395 | 11.9 | 17% / 55% | 92,761 | 59.6 | 48.2 – 78.1 | 9,699 Fire Rune, 1,078 Blood Rune | 0 | Storm Valley |
| Storm Fang | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 4.192 | 4.147 – 4.383 | 3.457 – 4.891 | 25.5 | 32% / 6% | 128,486 | 82.6 | 66.5 – 108 | 9,563 Fire Rune, 1,063 Blood Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | Storm Elemental Staff + Fire Torrent | 1.523 | 1.501 – 1.588 | 1.24 – 1.771 | 9.8 | 14% / 75% | 177,373 | 114 | 92.1 – 149.2 | 9,720 Fire Rune, 1,080 Blood Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Storm Elemental Staff + Air Torrent | 1.33 | 1.312 – 1.388 | 1.083 – 1.548 | 7.7 | 12% / 72% | 200,902 | 129.2 | 104.3 – 168.9 | 9,741 Air Rune, 1,082 Blood Rune | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Storm Elemental Staff + Air Torrent | 7.072 | 6.988 – 7.375 | 5.812 – 8.208 | 41.9 | 56% / 62% | 116,340 | 74.8 | 60 – 97.9 | 9,399 Air Rune, 1,044 Blood Rune | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Empowered | Storm Elemental Staff + Air Torrent | 3.618 | 3.571 – 3.772 | 2.957 – 4.214 | 22.5 | 31% / 57% | 109,572 | 70.4 | 56.9 – 92.2 | 9,593 Air Rune, 1,066 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Storm Elemental Staff + Water Torrent | 1.35 | 1.49 – 2.856 | 1.204 – 3.76 | 9.7 | 31% / 73% | 155,059 | 99.7 | 80.5 – 130.2 | 9,721 Water Rune, 1,080 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Storm Elemental Staff + Water Torrent | 1.695 | 1.876 – 3.708 | 1.514 – 4.884 | 11.9 | 37% / 5% | 99,048 | 63.7 | 51.2 – 82.9 | 9,699 Water Rune, 1,078 Blood Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Storm Elemental Staff + Air Torrent | 1.96 | 1.934 – 2.044 | 1.602 – 2.286 | 11.1 | 16% / 56% | 145,240 | 93.4 | 75.5 – 122.3 | 9,707 Air Rune, 1,079 Blood Rune | 0 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Storm Elemental Staff + Earth Torrent | 6.958 | 6.858 – 7.229 | 5.679 – 8.072 | 24.6 | 55% / 61% | 107,105 | 68.9 | 55.5 – 90.1 | 9,572 Earth Rune, 1,064 Blood Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Storm Elemental Staff + Water Torrent | 3.292 | 3.622 – 7.986 | 2.949 – 10.331 | 22.3 | 74% / 58% | 105,033 | 67.5 | 52.9 – 87.2 | 9,595 Water Rune, 1,066 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Storm Elemental Staff + Water Torrent | 0.728 | 0.805 – 2.589 | 0.647 – 3.417 | 4.8 | 28% / 71% | 153,134 | 98.5 | 79.3 – 128.4 | 9,770 Water Rune, 1,086 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Storm Elemental Staff + Water Torrent | 1.217 | 1.345 – 3.556 | 1.084 – 4.682 | 7.4 | 36% / 52% | 82,679 | 53.1 | 42.9 – 69.2 | 9,744 Water Rune, 1,083 Blood Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 3.95 | 3.885 – 4.115 | 3.225 – 4.582 | 14.4 | 31% / 58% | 131,525 | 84.6 | 68.4 – 111 | 9,674 Earth Rune, 1,075 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 2.148 | 2.116 – 2.239 | 1.749 – 2.492 | 9.2 | 18% / 56% | 137,135 | 88.2 | 71.2 – 115.3 | 9,726 Earth Rune, 1,081 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Storm Elemental Staff + Earth Torrent | 1.275 | 1.252 – 1.327 | 1.037 – 1.479 | 5.3 | 12% / 73% | 155,653 | 100.1 | 80.7 – 130.9 | 9,765 Earth Rune, 1,085 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Storm Elemental Staff + Earth Torrent | 2.142 | 2.104 – 2.225 | 1.743 – 2.483 | 7.4 | 18% / 56% | 121,488 | 78.1 | 63 – 102.1 | 9,744 Earth Rune, 1,083 Blood Rune | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Storm Elemental Staff + Earth Torrent | 1.601 | 1.565 – 1.657 | 1.299 – 1.856 | 0.8 | 14% / 64% | 84,435 | 54.3 | 43.8 – 70.9 | 9,811 Earth Rune, 1,090 Blood Rune | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Focused | Spectre Wand + Air Torrent | 0.808 | 0.782 – 0.952 | 0.592 – 4.605 | 519.2 | 93% / 2% | 5 | 0 | 0 – 0 | 5,649 Air Rune, 628 Blood Rune | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Spectre Wand + Air Torrent | 0.802 | 0.775 – 0.943 | 0.589 – 3.758 | 515.4 | 93% / 2% | 23 | 0 | 0 – 0 | 5,695 Air Rune, 633 Blood Rune | 0 | Golbin Forest |
| Mind Golbin | 2 | Focused | Spectre Wand + Air Torrent | 0.816 | 0.793 – 0.965 | 0.597 – 4.694 | 524.7 | 92% / 1% | 11 | 0 | 0 – 0 | 5,582 Air Rune, 620 Blood Rune | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Spectre Wand + Air Torrent | 1.564 | 1.504 – 1.828 | 1.155 – 4.742 | 502.7 | 93% / 3% | 20 | 0 | 0 – 0 | 5,850 Air Rune, 650 Blood Rune | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Spectre Wand + Air Torrent | 1.5 | 1.445 – 1.742 | 1.12 – 3.959 | 482.3 | 91% / 3% | 46 | 0 | 0 – 0 | 6,100 Air Rune, 678 Blood Rune | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Focused | Spectre Wand + Air Torrent | 1.9 | 1.833 – 2.211 | 1.414 – 4.826 | 488.6 | 92% / 3% | 28 | 0 | 0 – 0 | 6,023 Air Rune, 669 Blood Rune | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Focused | Spectre Wand + Fire Torrent | 2.166 | 2.095 – 2.501 | 1.631 – 5.13 | 464.1 | 9% / 2% | 57 | 0 | 0 – 0.1 | 6,323 Fire Rune, 702 Blood Rune | 0 | Corrupted Farmlands |
| Green Slime | 12 | Focused | Spectre Wand + Air Torrent | 1.863 | 1.794 – 2.17 | 1.393 – 5.494 | 479.2 | 9% / 5% | 91 | 0.1 | 0 – 0.1 | 6,138 Air Rune, 682 Blood Rune | 0 | Slime Forest |
| Hobgolbin | 12 | Focused | Spectre Wand + Air Torrent | 2.433 | 2.332 – 2.787 | 1.843 – 5.064 | 446.9 | 9% / 5% | 60 | 0 | 0 – 0.1 | 6,534 Air Rune, 726 Blood Rune | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Spectre Wand + Water Torrent | 2.055 | 1.98 – 2.355 | 1.565 – 4.445 | 440.4 | 83% / 7% | 411 | 0.3 | 0.2 – 0.4 | 6,613 Water Rune, 735 Blood Rune | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Focused | Spectre Wand + Air Torrent | 4.095 | 3.977 – 4.519 | 3.298 – 5.749 | 329.1 | 88% / 7% | 179 | 0.1 | 0.1 – 0.2 | 7,974 Air Rune, 886 Blood Rune | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Spectre Wand + Air Torrent | 2.788 | 2.674 – 3.196 | 2.111 – 5.068 | 448.1 | 91% / 5% | 124 | 0.1 | 0.1 – 0.1 | 6,518 Air Rune, 724 Blood Rune | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Focused | Spectre Wand + Earth Torrent | 2.388 | 2.303 – 2.736 | 1.819 – 4.939 | 438.7 | 83% / 4% | 216 | 0.1 | 0.1 – 0.2 | 6,634 Earth Rune, 737 Blood Rune | 0 | Slime Forest |
| Jack O Lantern | 21 | Focused | Spectre Wand + Water Torrent | 3.637 | 3.533 – 4.082 | 2.868 – 5.465 | 359.7 | 79% / 6% | 500 | 0.3 | 0.2 – 0.4 | 7,600 Water Rune, 844 Blood Rune | 0 | Corrupted Farmlands |
| Black Slime | 22 | Focused | Spectre Wand + Fire Torrent | 2.741 | 2.656 – 3.09 | 2.168 – 4.444 | 352.4 | 71% / 14% | 2,667 | 1.7 | 1.3 – 2.4 | 7,689 Fire Rune, 854 Blood Rune | 0 | Slime Forest |
| Bee | 23 | Focused | Spectre Wand + Fire Torrent | 3.104 | 3.034 – 3.422 | 2.507 – 4.354 | 285.1 | 62% / 12% | 3,999 | 2.6 | 2 – 3.4 | 8,513 Fire Rune, 946 Blood Rune | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Spectre Wand + Air Torrent | 4.24 | 4.117 – 4.709 | 3.292 – 5.922 | 363.4 | 9% / 9% | 507 | 0.3 | 0.2 – 0.5 | 7,554 Air Rune, 839 Blood Rune | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Spectre Wand + Earth Torrent | 3.304 | 3.184 – 3.758 | 2.521 – 5.789 | 424.8 | 87% / 1% | 1,068 | 0.7 | 0.5 – 1 | 6,804 Earth Rune, 756 Blood Rune | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Focused | Spectre Wand + Water Torrent | 4.379 | 4.294 – 4.686 | 3.641 – 5.43 | 187.7 | 67% / 9% | 1,628 | 1.1 | 0.8 – 1.4 | 9,704 Water Rune, 1,078 Blood Rune | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Focused | Spectre Wand + Fire Torrent | 2.855 | 2.826 – 3.079 | 2.376 – 3.966 | 193.2 | 5% / 16% | 7,272 | 4.7 | 3.7 – 6.1 | 9,636 Fire Rune, 1,071 Blood Rune | 0 | Stinging Nest |
| Bog Bloomer | 28 | Focused | Spectre Wand + Fire Torrent | 3.84 | 3.751 – 4.216 | 3.112 – 5.345 | 274.3 | 68% / 9% | 1,654 | 1.1 | 0.8 – 1.4 | 8,645 Fire Rune, 960 Blood Rune | 0 | Toxic Bog |
| Rainbow Slime | 28 | Focused | Spectre Wand + Earth Torrent | 3.379 | 3.299 – 3.736 | 2.733 – 5.048 | 310.3 | 68% / 9% | 1,941 | 1.2 | 1 – 1.7 | 8,204 Earth Rune, 912 Blood Rune | 0 | Slime Forest |
| Bug Swarm | 32 | Focused | Spectre Wand + Air Torrent | 2.246 | 2.208 – 2.442 | 1.843 – 3.209 | 240.7 | 5% / 18% | 5,444 | 3.5 | 2.7 – 4.6 | 9,056 Air Rune, 1,006 Blood Rune | 0 | Green Mangroves |
| Giant Hornet | 33 | Focused | Spectre Wand + Fire Torrent | 3.106 | 3.062 – 3.331 | 2.596 – 4.062 | 173.6 | 5% / 23% | 12,871 | 8.3 | 6.5 – 10.8 | 9,876 Fire Rune, 1,097 Blood Rune | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Spectre Wand + Air Torrent | 2.832 | 2.785 – 3.02 | 2.362 – 3.553 | 151.7 | 49% / 22% | 8,983 | 5.8 | 4.5 – 7.5 | 10,144 Air Rune, 1,127 Blood Rune | 0 | Toxic Bog |
| Creeper Vines | 36 | Focused | Spectre Wand + Air Torrent | 3.239 | 3.173 – 3.585 | 2.618 – 4.715 | 297.5 | 63% / 11% | 2,843 | 1.8 | 1.4 – 2.5 | 8,361 Air Rune, 929 Blood Rune | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Spectre Wand + Fire Torrent | 5.33 | 5.203 – 5.811 | 4.318 – 7.152 | 274.1 | 83% / 15% | 2,823 | 1.8 | 1.4 – 2.4 | 8,647 Fire Rune, 961 Blood Rune | 0 | Murkwoods |
| Treant | 36 | Focused | Spectre Wand + Air Torrent | 2.423 | 2.755 – 3.683 | 2.204 – 4.96 | 124.6 | 7% / 24% | 5,826 | 3.8 | 2.8 – 4.7 | 10,476 Air Rune, 1,164 Blood Rune | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Spectre Wand + Fire Torrent | 5.43 | 5.303 – 5.894 | 4.423 – 7.061 | 258.6 | 81% / 17% | 6,529 | 4.2 | 3.3 – 5.5 | 8,837 Fire Rune, 982 Blood Rune | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Focused | Spectre Wand + Fire Torrent | 4.664 | 4.563 – 5.095 | 3.796 – 6.407 | 260.7 | 74% / 15% | 4,123 | 2.6 | 2.1 – 3.5 | 8,810 Fire Rune, 979 Blood Rune | 0 | Green Mangroves |
| Silkback Scarab | 40 | Focused | Spectre Wand + Air Torrent | 4.398 | 4.314 – 4.717 | 3.657 – 5.523 | 188.5 | 66% / 15% | 4,933 | 3.2 | 2.5 – 4.1 | 9,694 Air Rune, 1,077 Blood Rune | 0 | Silted Oasis |
| Will O Wisp | 41 | Focused | Spectre Wand + Water Torrent | 1.192 | 1.264 – 1.448 | 1.042 – 4.43 | 51.1 | 55% / 13% | 5,442 | 3.5 | 2.6 – 4.5 | 11,375 Water Rune, 1,264 Blood Rune | 0 | Misty Thicket |
| Siltspinner | 42 | Focused | Spectre Wand + Air Torrent | 2.831 | 2.797 – 2.995 | 2.354 – 3.458 | 113.8 | 46% / 26% | 17,273 | 11.1 | 8.8 – 14.3 | 10,608 Air Rune, 1,179 Blood Rune | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Spectre Wand + Earth Torrent | 5.487 | 5.394 – 5.915 | 4.515 – 7.065 | 235.2 | 79% / 18% | 6,931 | 4.5 | 3.5 – 5.9 | 9,123 Earth Rune, 1,014 Blood Rune | 0 | Toxic Bog |
| Toxic Sludge | 42 | Focused | Spectre Wand + Earth Torrent | 3.702 | 3.64 – 3.961 | 3.089 – 4.707 | 176.3 | 53% / 14% | 4,670 | 3 | 2.4 – 3.9 | 9,843 Earth Rune, 1,094 Blood Rune | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Focused | Spectre Wand + Air Torrent | 2.584 | 2.559 – 2.752 | 2.151 – 3.275 | 127.8 | 44% / 26% | 11,702 | 7.5 | 6 – 9.7 | 10,437 Air Rune, 1,160 Blood Rune | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Spectre Wand + Fire Torrent | 5.764 | 5.669 – 6.207 | 4.739 – 7.311 | 231.6 | 81% / 18% | 4,698 | 3 | 2.4 – 4 | 9,167 Fire Rune, 1,019 Blood Rune | 0 | Murkwoods |
| Poisonous Serpent | 43 | Focused | Spectre Wand + Air Torrent | 2.538 | 2.515 – 2.681 | 2.108 – 3.111 | 108.8 | 41% / 27% | 13,821 | 8.9 | 7 – 11.5 | 10,669 Air Rune, 1,186 Blood Rune | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Focused | Spectre Wand + Fire Torrent | 2.939 | 2.908 – 3.125 | 2.444 – 3.65 | 114.5 | 38% / 17% | 12,081 | 7.8 | 6.1 – 10 | 10,600 Fire Rune, 1,178 Blood Rune | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Focused | Spectre Wand + Air Torrent | 1.843 | 1.826 – 1.934 | 1.52 – 2.155 | 28.9 | 29% / 38% | 24,980 | 16.1 | 12.9 – 21 | 11,646 Air Rune, 1,294 Blood Rune | 0 | Venom Pit (dungeon) |
| Drake | 45 | Focused | Spectre Wand + Water Torrent | 2.346 | 2.326 – 2.474 | 1.952 – 2.766 | 56.9 | 3% / 36% | 26,361 | 16.9 | 13.6 – 22 | 11,304 Water Rune, 1,256 Blood Rune | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Spectre Wand + Air Torrent | 5.469 | 5.357 – 5.921 | 4.465 – 7.029 | 251.1 | 8% / 18% | 6,807 | 4.4 | 3.4 – 5.8 | 8,928 Air Rune, 992 Blood Rune | 0 | Green Mangroves |
| Sea Griffin | 45 | Focused | Spectre Wand + Fire Torrent | 2.696 | 2.666 – 2.845 | 2.237 – 3.303 | 96.3 | 37% / 32% | 24,253 | 15.6 | 12.4 – 20.1 | 10,822 Fire Rune, 1,202 Blood Rune | 0 | Sea Cliffside |
| Spitterfish | 45 | Focused | Spectre Wand + Earth Torrent | 0.968 | 1.027 – 1.183 | 0.846 – 3.032 | 49.8 | 41% / 29% | 24,272 | 15.6 | 11.8 – 20.3 | 11,391 Earth Rune, 1,266 Blood Rune | 0 | Crescent Lake |
| Toxic Moth | 45 | Focused | Spectre Wand + Fire Torrent | 3.096 | 3.071 – 3.296 | 2.575 – 3.86 | 113.7 | 41% / 17% | 6,945 | 4.5 | 3.5 – 5.8 | 10,609 Fire Rune, 1,179 Blood Rune | 0 | Toxic Bog |
| Oak Treant | 46 | Focused | Spectre Wand + Air Torrent | 3.459 | 3.881 – 5.154 | 3.13 – 6.848 | 123.5 | 79% / 18% | 4,995 | 3.2 | 2.4 – 4 | 10,489 Air Rune, 1,165 Blood Rune | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Focused | Spectre Wand + Fire Torrent | 2.735 | 2.704 – 2.891 | 2.264 – 3.33 | 92.5 | 38% / 29% | 14,351 | 9.2 | 7.3 – 11.9 | 10,868 Fire Rune, 1,208 Blood Rune | 0 | Murkwoods |
| Silt Scuttler | 47 | Focused | Spectre Wand + Air Torrent | 4.785 | 4.701 – 5.082 | 3.994 – 5.819 | 161.9 | 68% / 18% | 8,107 | 5.2 | 4.1 – 6.8 | 10,019 Air Rune, 1,113 Blood Rune | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Spectre Wand + Earth Torrent | 1.847 | 1.929 – 2.279 | 1.602 – 6.208 | 84.8 | 78% / 2% | 12,364 | 8 | 5.6 – 10.1 | 10,963 Earth Rune, 1,218 Blood Rune | 0 | Crescent Lake |
| Plaguewing | 50 | Focused | Spectre Wand + Air Torrent | 1.89 | 1.874 – 1.999 | 1.574 – 2.244 | 57.9 | 28% / 38% | 31,010 | 19.9 | 16 – 25.9 | 11,292 Air Rune, 1,255 Blood Rune | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Spectre Wand + Air Torrent | 1.905 | 1.998 – 2.272 | 1.654 – 5.87 | 66.2 | 77% / 22% | 10,373 | 6.7 | 4.9 – 8.6 | 11,190 Air Rune, 1,243 Blood Rune | 0 | Misty Thicket |
| Wolf | 50 | Focused | Spectre Wand + Air Torrent | 5.319 | 5.211 – 5.633 | 4.424 – 6.455 | 189.9 | 77% / 21% | 8,586 | 5.5 | 4.3 – 7.2 | 9,676 Air Rune, 1,075 Blood Rune | 0 | Towering Divide |
| Nightfang Fish | 51 | Focused | Spectre Wand + Earth Torrent | 1.9 | 1.995 – 2.319 | 1.647 – 6.277 | 74 | 76% / 23% | 17,404 | 11.2 | 8.1 – 14.3 | 11,094 Earth Rune, 1,233 Blood Rune | 0 | Crescent Lake |
| Wyvern | 51 | Focused | Spectre Wand + Air Torrent | 4.535 | 4.46 – 4.732 | 3.737 – 5.318 | 89.7 | 56% / 27% | 13,800 | 8.9 | 7 – 11.5 | 10,903 Air Rune, 1,211 Blood Rune | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Spectre Wand + Air Torrent | 2.188 | 2.168 – 2.319 | 1.819 – 2.616 | 62.5 | 33% / 33% | 29,110 | 18.7 | 15.1 – 24.3 | 11,235 Air Rune, 1,248 Blood Rune | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Spectre Wand + Air Torrent | 1.124 | 1.118 – 1.195 | 0.941 – 1.374 | 51.6 | 17% / 35% | 40,374 | 26 | 20.9 – 33.8 | 11,368 Air Rune, 1,263 Blood Rune | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Spectre Wand + Fire Torrent | 6.051 | 5.953 – 6.424 | 5.051 – 7.358 | 169.1 | 76% / 25% | 12,210 | 7.8 | 6.1 – 10.2 | 9,931 Fire Rune, 1,104 Blood Rune | 0 | Murkwoods |
| Sea Pelican | 53 | Focused | Spectre Wand + Air Torrent | 1.35 | 1.343 – 1.435 | 1.126 – 1.629 | 43.4 | 17% / 22% | 16,129 | 10.4 | 8.3 – 13.6 | 11,469 Air Rune, 1,274 Blood Rune | 0 | Sea Cliffside |
| Culfish | 54 | Focused | Spectre Wand + Earth Torrent | 0.894 | 0.948 – 1.078 | 0.776 – 3.133 | 32.8 | 36% / 2% | 17,392 | 11.2 | 8.6 – 14.6 | 11,598 Earth Rune, 1,289 Blood Rune | 0 | Crescent Lake |
| Gas Ball | 54 | Focused | Spectre Wand + Water Torrent | 1.791 | 1.789 – 1.938 | 1.49 – 2.455 | 115.2 | 27% / 23% | 21,863 | 14.1 | 11.1 – 18.1 | 10,591 Water Rune, 1,177 Blood Rune | 0 | Blackstone Basin |
| Willow Treant | 54 | Focused | Spectre Wand + Air Torrent | 1.927 | 2.151 – 3.99 | 1.734 – 5.165 | 51.6 | 58% / 2% | 10,563 | 6.8 | 5.1 – 8.7 | 11,369 Air Rune, 1,263 Blood Rune | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Spectre Wand + Air Torrent | 5.416 | 5.313 – 5.724 | 4.502 – 6.532 | 148.2 | 74% / 23% | 15,537 | 10 | 7.9 – 13 | 10,188 Air Rune, 1,132 Blood Rune | 0 | Towering Divide |
| Green Dragon | 55 | Focused | Spectre Wand + Water Torrent | 1.711 | 1.695 – 1.795 | 1.41 – 2.001 | 29.7 | 21% / 49% | 54,332 | 34.9 | 28.1 – 45.7 | 11,636 Water Rune, 1,293 Blood Rune | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Focused | Spectre Wand + Fire Torrent | 2.579 | 2.555 – 2.728 | 2.141 – 3.088 | 65 | 31% / 22% | 13,026 | 8.4 | 6.7 – 10.9 | 11,205 Fire Rune, 1,245 Blood Rune | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Spectre Wand + Air Torrent | 1.332 | 1.327 – 1.409 | 1.103 – 1.592 | 35.7 | 2% / 37% | 43,704 | 28.1 | 22.6 – 36.9 | 11,564 Air Rune, 1,285 Blood Rune | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Focused | Spectre Wand + Earth Torrent | 1.381 | 1.465 – 1.661 | 1.207 – 5.197 | 45.5 | 58% / 24% | 18,229 | 11.7 | 8.7 – 15.2 | 11,443 Earth Rune, 1,272 Blood Rune | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Focused | Spectre Wand + Water Torrent | 1.814 | 1.797 – 1.909 | 1.502 – 2.136 | 40.9 | 23% / 47% | 49,829 | 32 | 25.7 – 41.9 | 11,499 Water Rune, 1,278 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Focused | Spectre Wand + Air Torrent | 1.916 | 2.103 – 4.455 | 1.714 – 5.774 | 47.4 | 68% / 28% | 25,230 | 16.2 | 12.2 – 20.8 | 11,421 Air Rune, 1,269 Blood Rune | 0 | Blackstone Basin |
| Silt Mass | 58 | Focused | Spectre Wand + Earth Torrent | 2.767 | 2.742 – 2.91 | 2.292 – 3.262 | 44.5 | 32% / 22% | 20,941 | 13.5 | 10.8 – 17.6 | 11,456 Earth Rune, 1,273 Blood Rune | 0 | Silted Oasis |
| Sand Scorpion | 60 | Focused | Spectre Wand + Air Torrent | 4.137 | 4.074 – 4.335 | 3.413 – 4.915 | 87.2 | 46% / 33% | 20,271 | 13 | 10.3 – 16.9 | 10,933 Air Rune, 1,215 Blood Rune | 0 | Desert Plains |
| Stone Elemental | 60 | Focused | Spectre Wand + Air Torrent | 1.251 | 1.381 – 2.746 | 1.121 – 3.546 | 29.2 | 42% / 49% | 43,169 | 27.8 | 21.6 – 35.9 | 11,642 Air Rune, 1,294 Blood Rune | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Spectre Wand + Air Torrent | 3.694 | 4.115 – 5.521 | 3.314 – 7.272 | 95 | 79% / 27% | 20,432 | 13.1 | 9.9 – 16.7 | 10,838 Air Rune, 1,204 Blood Rune | 0 | Mausoleum |
| Spiky Slug | 61 | Focused | Spectre Wand + Water Torrent | 2 | 2.219 – 3.014 | 1.798 – 3.891 | 40.8 | 42% / 27% | 29,434 | 18.9 | 14.8 – 24.5 | 11,501 Water Rune, 1,278 Blood Rune | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Focused | Spectre Wand + Earth Torrent | 1.762 | 1.851 – 2.04 | 1.526 – 5.154 | 37.1 | 53% / 28% | 27,264 | 17.5 | 13.5 – 22.8 | 11,546 Earth Rune, 1,283 Blood Rune | 0 | Mausoleum |
| Phantasm Orb | 62 | Focused | Spectre Wand + Earth Torrent | 0.857 | 0.896 – 0.996 | 0.739 – 2.457 | 18.1 | 26% / 25% | 28,472 | 18.3 | 14.6 – 23.9 | 11,779 Earth Rune, 1,309 Blood Rune | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Spectre Wand + Earth Torrent | 0.759 | 0.794 – 0.881 | 0.654 – 2.049 | 16 | 24% / 46% | 50,673 | 32.6 | 26.1 – 42.5 | 11,804 Earth Rune, 1,312 Blood Rune | 0 | Mausoleum |
| Sea Pegasus | 62 | Focused | Spectre Wand + Fire Torrent | 2.183 | 2.17 – 2.307 | 1.808 – 2.592 | 46.8 | 26% / 26% | 25,846 | 16.6 | 13.3 – 21.7 | 11,428 Fire Rune, 1,270 Blood Rune | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Spectre Wand + Fire Torrent | 5.391 | 5.324 – 5.629 | 4.482 – 6.29 | 63 | 65% / 41% | 31,847 | 20.5 | 16.5 – 26.6 | 11,229 Fire Rune, 1,248 Blood Rune | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Spectre Wand + Fire Torrent | 5.695 | 5.581 – 5.974 | 4.717 – 6.705 | 107.7 | 65% / 36% | 37,564 | 24.1 | 19.1 – 31.2 | 10,683 Fire Rune, 1,187 Blood Rune | 0 | Desert Plains |
| Phantasm Guardian | 64 | Focused | Spectre Wand + Earth Torrent | 0.873 | 0.913 – 1.014 | 0.752 – 2.551 | 17.5 | 27% / 26% | 30,360 | 19.5 | 15.6 – 25.4 | 11,786 Earth Rune, 1,310 Blood Rune | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Spectre Wand + Air Torrent | 5.252 | 5.154 – 5.508 | 4.339 – 6.22 | 112.5 | 69% / 29% | 27,564 | 17.7 | 14 – 22.9 | 10,623 Air Rune, 1,180 Blood Rune | 0 | Towering Divide |
| Blue Dragon | 65 | Focused | Spectre Wand + Water Torrent | 1.253 | 1.24 – 1.312 | 1.031 – 1.466 | 18.9 | 16% / 59% | 84,575 | 54.4 | 44 – 71.3 | 11,768 Water Rune, 1,308 Blood Rune | 0 | Dragon's Pass |
| Sand Spitter | 65 | Focused | Spectre Wand + Air Torrent | 1.365 | 1.353 – 1.433 | 1.128 – 1.595 | 25.1 | 17% / 55% | 80,669 | 51.9 | 41.8 – 67.8 | 11,693 Air Rune, 1,299 Blood Rune | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Focused | Spectre Wand + Water Torrent | 0.528 | 0.582 – 1.896 | 0.471 – 2.483 | 9.8 | 29% / 61% | 85,478 | 55 | 43.4 – 71.1 | 11,880 Water Rune, 1,320 Blood Rune | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Focused | Spectre Wand + Air Torrent | 1.339 | 1.329 – 1.405 | 1.106 – 1.567 | 23.3 | 17% / 57% | 78,649 | 50.6 | 40.8 – 66.2 | 11,716 Air Rune, 1,302 Blood Rune | 0 | Desert Plains |
| Young Black Dragon | 66 | Focused | Spectre Wand + Water Torrent | 1.429 | 1.417 – 1.5 | 1.181 – 1.671 | 25.2 | 18% / 55% | 80,643 | 51.9 | 41.8 – 67.8 | 11,692 Water Rune, 1,299 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Spectre Wand + Air Torrent | 4.692 | 4.628 – 4.889 | 3.887 – 5.466 | 76.4 | 59% / 36% | 36,592 | 23.5 | 18.8 – 30.7 | 11,066 Air Rune, 1,230 Blood Rune | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Focused | Spectre Wand + Earth Torrent | 2.011 | 1.996 – 2.115 | 1.663 – 2.355 | 32.3 | 23% / 29% | 30,217 | 19.4 | 15.6 – 25.5 | 11,605 Earth Rune, 1,289 Blood Rune | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Spectre Wand + Fire Torrent | 5.301 | 5.222 – 5.518 | 4.386 – 6.173 | 79.2 | 59% / 37% | 46,673 | 30 | 23.9 – 39.1 | 11,031 Fire Rune, 1,226 Blood Rune | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Spectre Wand + Earth Torrent | 4.013 | 3.97 – 4.191 | 3.297 – 4.662 | 42.3 | 44% / 33% | 40,216 | 25.9 | 20.8 – 33.8 | 11,483 Earth Rune, 1,276 Blood Rune | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Focused | Spectre Wand + Water Torrent | 1.433 | 1.593 – 4.389 | 1.284 – 5.685 | 23.6 | 57% / 43% | 46,691 | 30 | 23.1 – 38.6 | 11,711 Water Rune, 1,301 Blood Rune | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Focused | Spectre Wand + Air Torrent | 3.408 | 3.375 – 3.575 | 2.831 – 3.964 | 52.8 | 42% / 33% | 36,267 | 23.3 | 18.7 – 30.4 | 11,354 Air Rune, 1,262 Blood Rune | 0 | Glowing Depths |
| Glowsquid | 72 | Focused | Spectre Wand + Earth Torrent | 1.927 | 1.907 – 2.019 | 1.589 – 2.247 | 28.1 | 22% / 31% | 34,649 | 22.3 | 17.9 – 29.1 | 11,656 Earth Rune, 1,295 Blood Rune | 0 | Glowing Depths |
| Glowing Eel | 73 | Focused | Spectre Wand + Air Torrent | 3.269 | 3.23 – 3.417 | 2.683 – 3.797 | 45.2 | 4% / 4% | 47,351 | 30.4 | 24.4 – 39.8 | 11,447 Air Rune, 1,272 Blood Rune | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Focused | Spectre Wand + Earth Torrent | 1.852 | 1.835 – 1.942 | 1.53 – 2.164 | 24.3 | 22% / 31% | 36,309 | 23.3 | 18.8 – 30.5 | 11,703 Earth Rune, 1,300 Blood Rune | 0 | Glowing Depths |
| Sand Drake | 73 | Focused | Spectre Wand + Air Torrent | 3 | 2.968 – 3.138 | 2.48 – 3.493 | 42.4 | 32% / 39% | 59,116 | 38 | 30.5 – 49.7 | 11,482 Air Rune, 1,276 Blood Rune | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Focused | Spectre Wand + Earth Torrent | 1.789 | 1.764 – 1.865 | 1.461 – 2.077 | 18.4 | 21% / 32% | 38,307 | 24.6 | 19.9 – 32.3 | 11,775 Earth Rune, 1,308 Blood Rune | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Focused | Spectre Wand + Water Torrent | 0.592 | 0.656 – 3.607 | 0.526 – 4.748 | 3.8 | 51% / 53% | 52,326 | 33.6 | 27 – 43.7 | 11,953 Water Rune, 1,328 Blood Rune | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Focused | Spectre Wand + Air Torrent | 1.297 | 1.282 – 1.357 | 1.066 – 1.519 | 16.8 | 15% / 39% | 54,414 | 35 | 28.3 – 45.9 | 11,794 Air Rune, 1,310 Blood Rune | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Focused | Spectre Wand + Earth Torrent | 1.133 | 1.11 – 1.172 | 0.92 – 1.314 | 3.9 | 14% / 45% | 55,462 | 35.7 | 28.8 – 46.6 | 11,952 Earth Rune, 1,328 Blood Rune | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Focused | Spectre Wand + Water Torrent | 0.925 | 0.912 – 0.965 | 0.753 – 1.077 | 9.2 | 12% / 67% | 115,862 | 74.5 | 60.1 – 97.4 | 11,888 Water Rune, 1,321 Blood Rune | 0 | Dragon's Pass |
| Wind Drifter | 76 | Focused | Spectre Wand + Fire Torrent | 1.034 | 1.022 – 1.082 | 0.85 – 1.211 | 16.6 | 13% / 63% | 111,437 | 71.6 | 58 – 94.1 | 11,797 Fire Rune, 1,311 Blood Rune | 0 | Windy Plains |
| Sand Sentinel | 77 | Focused | Spectre Wand + Air Torrent | 0.518 | 0.538 – 0.597 | 0.447 – 1.306 | 7.2 | 14% / 41% | 64,227 | 41.3 | 33.3 – 53.9 | 11,912 Air Rune, 1,324 Blood Rune | 0 | Sea of Sand |
| Wind Elemental | 78 | Focused | Spectre Wand + Fire Torrent | 1.112 | 1.098 – 1.16 | 0.907 – 1.298 | 12.4 | 13% / 4% | 84,128 | 54.1 | 43.7 – 70.9 | 11,848 Fire Rune, 1,316 Blood Rune | 0 | Windy Plains |
| Baby Wurm | 79 | Focused | Spectre Wand + Air Torrent | 0.308 | 0.34 – 3.542 | 0.273 – 4.663 | 1.8 | 49% / 51% | 88,338 | 56.8 | 45.7 – 73.8 | 11,978 Air Rune, 1,331 Blood Rune | 0 | Sea of Sand |
| Dark Wizard | 79 | Focused | Spectre Wand + Water Torrent | 0.604 | 0.63 – 0.698 | 0.52 – 1.531 | 8.6 | 17% / 38% | 54,707 | 35.2 | 28.4 – 45.9 | 11,894 Water Rune, 1,322 Blood Rune | 0 | Dreary Barrens |
| Nightwing | 79 | Focused | Spectre Wand + Air Torrent | 0.992 | 1.105 – 1.609 | 0.887 – 2.118 | 14.3 | 28% / 62% | 97,895 | 62.9 | 50.8 – 82.1 | 11,825 Air Rune, 1,314 Blood Rune | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Spectre Wand + Air Torrent | 4.614 | 4.547 – 4.802 | 3.825 – 5.364 | 67.4 | 59% / 44% | 53,840 | 34.6 | 27.8 – 45 | 11,175 Air Rune, 1,242 Blood Rune | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Focused | Spectre Wand + Earth Torrent | 1.08 | 1.065 – 1.127 | 0.88 – 1.256 | 9.3 | 13% / 44% | 79,919 | 51.4 | 41.5 – 67.2 | 11,887 Earth Rune, 1,321 Blood Rune | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Focused | Spectre Wand + Water Torrent | 0.882 | 0.868 – 0.919 | 0.718 – 1.023 | 7.6 | 12% / 67% | 124,348 | 79.9 | 64.5 – 104.5 | 11,908 Water Rune, 1,323 Blood Rune | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Focused | Spectre Wand + Air Torrent | 2.47 | 2.436 – 2.573 | 2.017 – 2.867 | 21.2 | 27% / 77% | 137,242 | 88.2 | 71.3 – 115.6 | 11,741 Air Rune, 1,305 Blood Rune | 0 | Moonscarred Crater |
| Dreadspine | 81 | Focused | Spectre Wand + Air Torrent | 0.8 | 0.882 – 1.569 | 0.714 – 2.065 | 11.2 | 28% / 61% | 121,626 | 78.2 | 63.2 – 102.1 | 11,863 Air Rune, 1,318 Blood Rune | 0 | Dreary Barrens |
| Moongazer | 81 | Focused | Spectre Wand + Air Torrent | 0.601 | 0.622 – 0.688 | 0.517 – 1.171 | 5.2 | 13% / 45% | 38,514 | 24.8 | 19.9 – 32.4 | 11,937 Air Rune, 1,326 Blood Rune | 0 | Moonscarred Crater |
| Zephyr | 81 | Focused | Spectre Wand + Fire Torrent | 0.92 | 0.906 – 0.96 | 0.75 – 1.07 | 9.5 | 12% / 7% | 158,552 | 101.9 | 82.3 – 133.3 | 11,884 Fire Rune, 1,320 Blood Rune | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | Spectre Wand + Air Torrent | 4.44 | 4.383 – 4.626 | 3.644 – 5.153 | 47.6 | 57% / 46% | 88,206 | 56.7 | 45.5 – 74.2 | 11,418 Air Rune, 1,269 Blood Rune | 0 | Dreary Barrens |
| Scar Golem | 82 | Focused | Spectre Wand + Air Torrent | 0.75 | 0.828 – 3.482 | 0.668 – 4.538 | 7.7 | 46% / 53% | 77,753 | 50 | 39.4 – 64.5 | 11,906 Air Rune, 1,323 Blood Rune | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Focused | Spectre Wand + Air Torrent | 2.009 | 1.982 – 2.098 | 1.643 – 2.34 | 18.4 | 26% / 54% | 93,054 | 59.8 | 48.4 – 78.5 | 11,774 Air Rune, 1,308 Blood Rune | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Spectre Wand + Air Torrent | 1.881 | 2.156 – 3.525 | 1.728 – 4.759 | 6.7 | 63% / 56% | 99,151 | 63.7 | 51.4 – 83.2 | 11,918 Air Rune, 1,324 Blood Rune | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Focused | Spectre Wand + Air Torrent | 0.535 | 0.552 – 0.607 | 0.461 – 0.871 | 2.5 | 11% / 55% | 108,464 | 69.7 | 56.2 – 91.1 | 11,969 Air Rune, 1,330 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Focused | Spectre Wand + Air Torrent | 0.639 | 0.663 – 0.736 | 0.55 – 1.563 | 8.6 | 17% / 39% | 72,008 | 46.3 | 37.4 – 60.5 | 11,895 Air Rune, 1,322 Blood Rune | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Focused | Spectre Wand + Fire Torrent | 0.856 | 0.845 – 0.894 | 0.697 – 0.996 | 7.9 | 1% / 46% | 110,354 | 71 | 57.3 – 92.8 | 11,904 Fire Rune, 1,323 Blood Rune | 0 | Windy Plains |
| Black Dragon | 85 | Focused | Spectre Wand + Water Torrent | 0.712 | 0.702 – 0.743 | 0.579 – 0.826 | 6.2 | 1% / 72% | 154,620 | 99.4 | 80.2 – 130 | 11,924 Water Rune, 1,325 Blood Rune | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Focused | Spectre Wand + Fire Torrent | 0.891 | 0.877 – 0.929 | 0.725 – 1.034 | 7.5 | 12% / 69% | 178,821 | 115 | 92.8 – 150.3 | 11,908 Fire Rune, 1,323 Blood Rune | 0 | Windy Plains |
| Blood Imp | 86 | Focused | Spectre Wand + Fire Torrent | 3.732 | 3.688 – 3.888 | 3.071 – 4.343 | 32.4 | 43% / 55% | 92,669 | 59.6 | 47.9 – 78.2 | 11,603 Fire Rune, 1,289 Blood Rune | 0 | Bloodlands |
| Sapphire Dragon | 86 | Focused | Spectre Wand + Water Torrent | 1.032 | 1.018 – 1.077 | 0.841 – 1.201 | 8.6 | 13% / 47% | 94,410 | 60.7 | 49 – 79.3 | 11,895 Water Rune, 1,322 Blood Rune | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Focused | Spectre Wand + Water Torrent | 2.047 | 2.019 – 2.134 | 1.672 – 2.384 | 15.9 | 24% / 56% | 103,247 | 66.4 | 53.7 – 87.2 | 11,805 Water Rune, 1,312 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Spectre Wand + Air Torrent | 3.141 | 3.096 – 3.265 | 2.564 – 3.644 | 23.8 | 42% / 52% | 101,476 | 65.2 | 52.6 – 85.4 | 11,709 Air Rune, 1,301 Blood Rune | 0 | Bloodlands |
| Emerald Dragon | 88 | Focused | Spectre Wand + Water Torrent | 0.641 | 0.632 – 0.669 | 0.521 – 0.744 | 4.7 | 9% / 73% | 163,152 | 104.9 | 84.6 – 137.2 | 11,942 Water Rune, 1,327 Blood Rune | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Spectre Wand + Earth Torrent | 3.508 | 3.443 – 3.646 | 2.864 – 4.07 | 23.1 | 41% / 53% | 106,202 | 68.3 | 55.1 – 89.4 | 11,717 Earth Rune, 1,302 Blood Rune | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | Spectre Wand + Earth Torrent | 4.2 | 4.145 – 4.36 | 3.441 – 4.866 | 34.4 | 49% / 48% | 98,838 | 63.5 | 51 – 83.4 | 11,579 Earth Rune, 1,287 Blood Rune | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Focused | Spectre Wand + Air Torrent | 0.59 | 0.58 – 0.614 | 0.479 – 0.684 | 3.9 | 1% / 72% | 171,474 | 110.2 | 88.9 – 144.2 | 11,952 Air Rune, 1,328 Blood Rune | 0 | Bloodlands |
| Blood Summoner | 90 | Focused | Spectre Wand + Earth Torrent | 0.933 | 0.917 – 0.97 | 0.759 – 1.083 | 6.2 | 12% / 5% | 112,551 | 72.4 | 58.4 – 94.6 | 11,925 Earth Rune, 1,325 Blood Rune | 0 | Bloodlands |
| Drowned Rifleman | 90 | Focused | Spectre Wand + Earth Torrent | 0.829 | 0.817 – 0.865 | 0.675 – 0.965 | 6.6 | 12% / 66% | 153,445 | 98.7 | 79.6 – 129 | 11,920 Earth Rune, 1,324 Blood Rune | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Focused | Spectre Wand + Water Torrent | 0.533 | 0.521 – 0.551 | 0.432 – 0.618 | 1 | 8% / 78% | 168,461 | 108.3 | 87.3 – 141.5 | 11,987 Water Rune, 1,332 Blood Rune | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Focused | Spectre Wand + Earth Torrent | 1.022 | 1.006 – 1.065 | 0.832 – 1.186 | 7.8 | 13% / 47% | 105,276 | 67.7 | 54.6 – 88.5 | 11,904 Earth Rune, 1,323 Blood Rune | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Spectre Wand + Earth Torrent | 4.004 | 3.951 – 4.157 | 3.275 – 4.645 | 30.6 | 47% / 49% | 107,128 | 68.9 | 55.4 – 90.2 | 11,625 Earth Rune, 1,292 Blood Rune | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Focused | Spectre Wand + Earth Torrent | 0.767 | 0.751 – 0.794 | 0.623 – 0.89 | 2.7 | 1% / 59% | 115,246 | 74.1 | 59.7 – 96.8 | 11,967 Earth Rune, 1,330 Blood Rune | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Focused | Spectre Wand + Earth Torrent | 2.235 | 2.205 – 2.33 | 1.826 – 2.596 | 16.4 | 26% / 49% | 109,801 | 70.6 | 57.1 – 92.7 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Focused | Spectre Wand + Air Torrent | 0.655 | 0.643 – 0.681 | 0.533 – 0.76 | 5.7 | 9% / 73% | 226,748 | 145.8 | 117.6 – 190.7 | 11,930 Air Rune, 1,326 Blood Rune | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Focused | Spectre Wand + Air Torrent | 0 | 0 – 2.36 | 0 – 3.094 | — | 34% / 65% |  |  | 56 – 93.1 | 0 Air Rune, 0 Blood Rune | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Focused | Spectre Wand + Air Torrent | 0.272 | 0.3 – 1.35 | 0.241 – 1.778 | 2.1 | 21% / 6% | 114,064 | 73.3 | 59 – 95.7 | 11,974 Air Rune, 1,330 Blood Rune | 0 | Storm Valley |
| Storm Dragon | 92 | Focused | Spectre Wand + Fire Torrent | 0.575 | 0.563 – 0.596 | 0.467 – 0.667 | 1.8 | 8% / 75% | 157,672 | 101.4 | 81.7 – 132.4 | 11,978 Fire Rune, 1,331 Blood Rune | 0 | Storm Valley |
| Storm Elemental | 92 | Focused | Spectre Wand + Fire Torrent | 0.814 | 0.802 – 0.849 | 0.662 – 0.944 | 6.7 | 1% / 54% | 91,382 | 58.8 | 47.4 – 76.8 | 11,918 Fire Rune, 1,324 Blood Rune | 0 | Storm Valley |
| Storm Fang | 92 | Focused | Spectre Wand + Fire Torrent | 3.368 | 3.326 – 3.495 | 2.758 – 3.907 | 29.3 | 39% / 59% | 125,913 | 81 | 65.1 – 106 | 11,642 Fire Rune, 1,294 Blood Rune | 0 | Storm Valley |
| Storm Lynx | 92 | Focused | Spectre Wand + Fire Torrent | 0.607 | 0.598 – 0.634 | 0.494 – 0.707 | 5.6 | 8% / 75% | 176,874 | 113.7 | 91.8 – 148.8 | 11,932 Fire Rune, 1,326 Blood Rune | 0 | Storm Valley |
| Kelsarin Archer | 93 | Focused | Spectre Wand + Air Torrent | 0.643 | 0.631 – 0.669 | 0.522 – 0.746 | 5.3 | 9% / 72% | 199,653 | 128.4 | 103.6 – 167.9 | 11,935 Air Rune, 1,326 Blood Rune | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Focused | Spectre Wand + Air Torrent | 1.818 | 1.792 – 1.895 | 1.485 – 2.11 | 15.4 | 21% / 61% | 117,850 | 75.8 | 61.3 – 99.5 | 11,812 Air Rune, 1,312 Blood Rune | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Spectre Wand + Air Torrent | 2.911 | 2.863 – 3.023 | 2.375 – 3.372 | 25.8 | 38% / 56% | 107,164 | 68.9 | 55.5 – 90.1 | 11,684 Air Rune, 1,298 Blood Rune | 0 | Kelsarin Wastes |
| Dracolith | 94 | Focused | Spectre Wand + Water Torrent | 0.353 | 0.391 – 1.167 | 0.314 – 1.544 | 3.6 | 19% / 72% | 154,750 | 99.5 | 80.1 – 129.8 | 11,956 Water Rune, 1,328 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Focused | Spectre Wand + Water Torrent | 0.442 | 0.489 – 1.5 | 0.393 – 1.983 | 4.4 | 22% / 49% | 97,378 | 62.6 | 50.4 – 81.7 | 11,946 Water Rune, 1,327 Blood Rune | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Focused | Spectre Wand + Air Torrent | 0.782 | 0.769 – 0.813 | 0.636 – 0.907 | 6.3 | 1% / 55% | 143,193 | 92.1 | 74.3 – 120.4 | 11,923 Air Rune, 1,325 Blood Rune | 0 | Kelsarin Wastes |
| Krakeling | 94 | Focused | Spectre Wand + Earth Torrent | 1.755 | 1.721 – 1.822 | 1.429 – 2.034 | 8.8 | 2% / 6% | 107,215 | 68.9 | 55.7 – 90.1 | 11,892 Earth Rune, 1,321 Blood Rune | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Focused | Spectre Wand + Water Torrent | 0.797 | 0.88 – 3.23 | 0.71 – 4.216 | 7.7 | 44% / 57% | 104,763 | 67.3 | 53.5 – 87.2 | 11,906 Water Rune, 1,323 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Focused | Spectre Wand + Water Torrent | 0.154 | 0.17 – 1.228 | 0.137 – 1.624 | 1.5 | 2% / 7% | 152,242 | 97.9 | 78.7 – 127.8 | 11,982 Water Rune, 1,331 Blood Rune | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Focused | Spectre Wand + Water Torrent | 0.251 | 0.278 – 1.421 | 0.223 – 1.879 | 2.2 | 22% / 5% | 81,194 | 52.2 | 42 – 68.1 | 11,973 Water Rune, 1,330 Blood Rune | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Spectre Wand + Earth Torrent | 3.153 | 3.102 – 3.284 | 2.576 – 3.658 | 16.4 | 37% / 57% | 128,948 | 82.9 | 67.1 – 108.8 | 11,799 Earth Rune, 1,311 Blood Rune | 0 | Drowned Abyss |
| Drowned One | 95 | Focused | Spectre Wand + Earth Torrent | 0.835 | 0.82 – 0.869 | 0.679 – 0.969 | 5.1 | 11% / 54% | 135,016 | 86.8 | 70 – 113.6 | 11,938 Earth Rune, 1,326 Blood Rune | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Focused | Spectre Wand + Earth Torrent | 0.61 | 0.598 – 0.633 | 0.496 – 0.708 | 3.6 | 9% / 72% | 154,632 | 99.4 | 80.2 – 130 | 11,955 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Focused | Spectre Wand + Earth Torrent | 0.825 | 0.809 – 0.859 | 0.671 – 0.958 | 4.1 | 11% / 55% | 119,592 | 76.9 | 62 – 100.6 | 11,950 Earth Rune, 1,328 Blood Rune | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Focused | Spectre Wand + Earth Torrent | 0.619 | 0.605 – 0.64 | 0.502 – 0.716 | 0.4 | 8% / 63% | 83,357 | 53.6 | 43.2 – 70 | 11,995 Earth Rune, 1,333 Blood Rune | 0 | Kraken's Domain (dungeon) |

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
