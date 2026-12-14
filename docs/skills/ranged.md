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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Bảng không xếp hạng: bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, stance).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`.

### Mốc 1

320 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Normal Bow | 0.468 | 0.46 – 0.505 | 0.387 – 0.626 | 210.4 | 62% / 55% | 2,920 | 251.5 | 198.4 – 328.3 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Normal Bow | 0.454 | 0.448 – 0.492 | 0.376 – 0.633 | 204.2 | 54% / 63% | 3,810 | 328.2 | 259.2 – 429 | 950 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Normal Bow | 0.504 | 0.497 – 0.546 | 0.414 – 0.701 | 226.6 | 56% / 6% | 3,860 | 332.5 | 261.4 – 436.5 | 923 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Normal Bow | 0.407 | 0.402 – 0.43 | 0.336 – 0.494 | 91.6 | 41% / 68% | 7,900 | 680.5 | 539.1 – 879.2 | 1,088 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Normal Bow | 0.434 | 0.428 – 0.457 | 0.359 – 0.526 | 97.6 | 39% / 74% | 6,521 | 561.8 | 445.7 – 723.8 | 1,081 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Normal Bow | 0.392 | 0.388 – 0.413 | 0.325 – 0.469 | 70.5 | 39% / 72% | 7,886 | 679.4 | 544.6 – 884.4 | 1,114 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Normal Bow | 0.387 | 0.383 – 0.409 | 0.322 – 0.459 | 58 | 3% / 78% | 12,674 | 1,091.8 | 877.8 – 1,419.2 | 1,129 Stone Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Normal Bow | 0.123 | 0.122 – 0.13 | 0.102 – 0.145 | 22.2 | 15% / 81% | 19,374 | 1,669 | 1,347.5 – 2,186 | 1,173 Stone Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Normal Bow | 0.215 | 0.213 – 0.226 | 0.178 – 0.252 | 27.7 | 26% / 78% | 11,872 | 1,022.7 | 823.1 – 1,337.3 | 1,166 Stone Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Normal Bow | 0.137 | 0.136 – 0.144 | 0.113 – 0.161 | 20.6 | 15% / 86% | 24,213 | 2,085.9 | 1,686.5 – 2,718.1 | 1,175 Stone Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Normal Bow | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 3.6 | 18% / 84% | 18,917 | 1,629.7 | 1,314.3 – 2,127.6 | 1,196 Stone Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Normal Bow | 0.103 | 0.102 – 0.108 | 0.084 – 0.12 | 11.6 | 13% / 82% | 20,768 | 1,789.1 | 1,445.9 – 2,336.8 | 1,186 Stone Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Normal Bow | 0.157 | 0.155 – 0.164 | 0.129 – 0.183 | 20.1 | 16% / 86% | 26,778 | 2,306.9 | 1,865.9 – 3,006.9 | 1,175 Stone Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Normal Bow | 0.11 | 0.108 – 0.114 | 0.089 – 0.127 | 7.6 | 13% / 88% | 39,631 | 3,414.1 | 2,756 – 4,448.9 | 1,191 Stone Arrows | 236.26 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Normal Bow | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 5.7 | 8% / 9% | 64,343 | 5,543 | 4,472.6 – 7,136.4 | 1,193 Stone Arrows | 406.81 | Slime Forest |
| Bee | 23 | Accurate | Normal Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 2.9 | 6% / 9% | 99,126 | 8,539.5 | 6,886 – 11,022.2 | 1,196 Stone Arrows | 626.33 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Normal Bow | 0.106 | 0.105 – 0.111 | 0.086 – 0.123 | 6.4 | 14% / 87% | 35,828 | 3,086.5 | 2,490.9 – 4,023.7 | 1,192 Stone Arrows | 176.95 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Normal Bow | 0.051 | 0.051 – 0.054 | 0.042 – 0.06 | 4.6 | 9% / 88% | 62,975 | 5,425.2 | 4,376.4 – 7,073.1 | 1,194 Stone Arrows | 393.46 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Normal Bow | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 1.2 | 9% / 9% | 57,298 | 4,936.1 | 3,978.7 – 6,381.4 | 1,199 Stone Arrows | 359.11 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Normal Bow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 1.1 | 4% / 91% | 110,322 | 9,504.1 | 7,660.6 – 12,254.1 | 1,199 Stone Arrows | 708.55 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Normal Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 2.9 | 8% / 9% | 62,440 | 5,379.1 | 4,337.5 – 6,943 | 1,196 Stone Arrows | 401.02 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Normal Bow | 0.057 | 0.056 – 0.06 | 0.046 – 0.067 | 3.7 | 8% / 9% | 77,200 | 6,650.6 | 5,363.8 – 8,578 | 1,196 Stone Arrows | 491.76 | Slime Forest |
| Bug Swarm | 32 | Accurate | Normal Bow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 1.9 | 4% / 91% | 74,549 | 6,422.3 | 5,177.4 – 8,262.4 | 1,198 Stone Arrows | 466.39 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Normal Bow | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 1 | 5% / 92% | 128,097 | 11,035.3 | 8,894.6 – 14,199.3 | 1,199 Stone Arrows | 839.38 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Normal Bow | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.8 | 4% / 92% | 87,836 | 7,566.9 | 6,098.8 – 9,736.7 | 1,199 Stone Arrows | 573.71 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Normal Bow | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 2.7 | 7% / 91% | 77,367 | 6,665 | 5,374.1 – 8,575.7 | 1,197 Stone Arrows | 506.89 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Normal Bow | 0.025 | 0.024 – 0.025 | 0.02 – 0.029 | 0.9 | 6% / 9% | 69,632 | 5,998.6 | 4,834.9 – 7,757.1 | 1,199 Stone Arrows | 450.99 | Murkwoods |
| Treant | 36 | Accurate | Normal Bow | 0 | 0 – 0.032 | 0 – 0.042 | — | 8% / 92% |  |  | 3,374.1 – 5,377.2 | 0 Stone Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Normal Bow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.6 | 4% / 91% | 133,865 | 11,532.2 | 9,294.3 – 14,916.4 | 1,199 Stone Arrows | 865.92 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Normal Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.6 | 4% / 91% | 88,440 | 7,619 | 6,140.4 – 9,855.2 | 1,199 Stone Arrows | 569.19 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Normal Bow | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 1.5 | 14% / 9% | 99,601 | 8,580.5 | 6,916.7 – 11,089.9 | 1,198 Stone Arrows | 598.97 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Normal Bow | 0.023 | 0.023 – 0.025 | 0.019 – 0.028 | 0.7 | 6% / 92% | 85,006 | 7,323.1 | 5,901.7 – 9,423.3 | 1,199 Stone Arrows | 556.56 | Misty Thicket |
| Siltspinner | 42 | Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.4 | 4% / 92% | 126,342 | 10,884.1 | 8,771.5 – 14,006.2 | 1,200 Stone Arrows | 723.13 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 3% / 91% | 120,670 | 10,395.5 | 8,377.5 – 13,400 | 1,200 Stone Arrows | 744.81 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Normal Bow | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.8 | 5% / 92% | 82,486 | 7,106.1 | 5,727.4 – 9,143.7 | 1,199 Stone Arrows | 537.94 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Normal Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.5 | 4% / 92% | 88,749 | 7,645.6 | 6,161.8 – 9,838.5 | 1,199 Stone Arrows | 579.25 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.5 | 4% / 91% | 80,376 | 6,924.2 | 5,580.3 – 8,943.5 | 1,200 Stone Arrows | 527.08 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Normal Bow | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 3% / 92% | 96,538 | 8,316.6 | 6,702.3 – 10,702.2 | 1,200 Stone Arrows | 622.13 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Normal Bow | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.6 | 4% / 92% | 158,852 | 13,684.8 | 11,029 – 17,609.8 | 1,199 Stone Arrows | 970.94 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Normal Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 93% | 114,795 | 9,889.4 | 7,969.3 – 12,704.1 | 1,200 Stone Arrows | 687.47 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 3% / 93% | 128,276 | 11,050.8 | 8,905.4 – 14,221.1 | 1,200 Stone Arrows | 768.21 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.3 | 3% / 91% | 113,323 | 9,762.6 | 7,867.5 – 12,578 | 1,200 Stone Arrows | 695.39 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.4 | 4% / 93% | 139,410 | 12,009.9 | 9,678.7 – 15,455 | 1,200 Stone Arrows | 775.22 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.5 | 3% / 92% | 148,339 | 12,779.1 | 10,298.5 – 16,444.6 | 1,199 Stone Arrows | 864.04 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Normal Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.5 | 4% / 92% | 90,127 | 7,764.2 | 6,257.3 – 9,991.2 | 1,199 Stone Arrows | 580.04 | Toxic Bog |
| Oak Treant | 46 | Accurate | Normal Bow | 0 | 0 – 0.014 | 0 – 0.018 | — | 5% / 91% |  |  | 4,726.1 – 7,535.6 | 0 Stone Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Normal Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.3 | 3% / 93% | 89,144 | 7,679.6 | 6,188.9 – 9,882.5 | 1,200 Stone Arrows | 581.82 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Normal Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.2 | 3% / 91% | 114,935 | 9,901.4 | 7,979.2 – 12,742 | 1,200 Stone Arrows | 641.98 | Silted Oasis |
| Sailfish | 48 | Accurate | Normal Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 3% / 91% | 147,788 | 12,731.7 | 10,260 – 16,384.1 | 1,200 Stone Arrows | 857.09 | Crescent Lake |
| Plaguewing | 50 | Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 2% / 93% | 139,519 | 12,019.3 | 9,685.9 – 15,437.7 | 1,200 Stone Arrows | 821.49 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 4% / 92% | 105,502 | 9,088.8 | 7,324.4 – 11,696.2 | 1,200 Stone Arrows | 656.13 | Misty Thicket |
| Wolf | 50 | Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 91% | 109,652 | 9,446.3 | 7,612.4 – 12,156.3 | 1,200 Stone Arrows | 697.46 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 3% / 92% | 167,634 | 14,441.4 | 11,637.8 – 18,584.2 | 1,200 Stone Arrows | 895.37 | Crescent Lake |
| Wyvern | 51 | Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 4% / 92% | 120,082 | 10,344.8 | 8,336.5 – 13,312.7 | 1,200 Stone Arrows | 723.62 | Dragon's Pass |
| Harpy | 52 | Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 3% / 93% | 148,201 | 12,767.2 | 10,288.7 – 16,419.5 | 1,200 Stone Arrows | 881.95 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 1% / 93% | 193,011 | 16,627.5 | 13,399.5 – 21,388.4 | 1,200 Stone Arrows | 1,008.15 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 3% / 92% | 121,853 | 10,497.4 | 8,459.5 – 13,509 | 1,200 Stone Arrows | 752.11 | Murkwoods |
| Sea Pelican | 53 | Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 92% | 157,738 | 13,588.8 | 10,950.3 – 17,487.8 | 1,200 Stone Arrows | 783.07 | Sea Cliffside |
| Culfish | 54 | Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.4 | 4% / 93% | 160,660 | 13,840.6 | 11,153.8 – 17,810.7 | 1,200 Stone Arrows | 863.9 | Crescent Lake |
| Gas Ball | 54 | Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.7 | 3% / 93% | 188,820 | 16,266.4 | 13,109.9 – 20,931.5 | 1,199 Stone Arrows | 973.18 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Normal Bow | 0 | 0 – 0.021 | 0 – 0.028 | — | 6% / 93% |  |  | 6,666.9 – 10,629.9 | 0 Stone Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Normal Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 92% | 155,569 | 13,402 | 10,800 – 17,247 | 1,200 Stone Arrows | 865.08 | Towering Divide |
| Green Dragon | 55 | Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 178,225 | 15,353.7 | 12,372.7 – 19,667 | 1,200 Stone Arrows | 886.72 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 4% / 93% | 110,284 | 9,500.8 | 7,656.5 – 12,226.3 | 1,200 Stone Arrows | 670.04 | Murkwoods |
| SeaGullwing | 56 | Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 187,661 | 16,166.6 | 13,027.9 – 20,749.4 | 1,200 Stone Arrows | 925.54 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 153,244 | 13,201.7 | 10,638.5 – 16,989.3 | 1,200 Stone Arrows | 791.58 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 93% | 167,791 | 14,454.9 | 11,648.5 – 18,526.2 | 1,200 Stone Arrows | 827.54 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Normal Bow | 0 | 0 – 0.008 | 0 – 0.011 | — | 3% / 92% |  |  | 12,369.4 – 19,725.2 | 0 Stone Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Normal Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.2 | 3% / 93% | 170,412 | 14,680.7 | 11,830.5 – 18,892.5 | 1,200 Stone Arrows | 794.8 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.2 | 3% / 92% | 127,259 | 10,963.1 | 8,834.7 – 14,108.5 | 1,200 Stone Arrows | 713.99 | Desert Plains |
| Stone Elemental | 60 | Accurate | Normal Bow | 0 | 0 – 0.013 | 0 – 0.017 | — | 4% / 93% |  |  | 9,035.6 – 14,408.2 | 0 Stone Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 92% |  |  | 10,674.3 – 17,021.9 | 0 Stone Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Normal Bow | 0 | 0 – 0.015 | 0 – 0.02 | — | 4% / 93% |  |  | 12,506 – 19,942 | 0 Stone Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 190,904 | 16,446 | 13,252.8 – 21,164.7 | 1,200 Stone Arrows | 882.89 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 3% / 93% | 191,546 | 16,501.3 | 13,297.6 – 21,201.3 | 1,200 Stone Arrows | 887.72 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 167,403 | 14,421.4 | 11,621.4 – 18,467 | 1,200 Stone Arrows | 775.83 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Normal Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.2 | 3% / 93% | 175,780 | 15,143.1 | 12,203.3 – 19,451.4 | 1,200 Stone Arrows | 804.47 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 156,122 | 13,449.6 | 10,838.1 – 17,292.5 | 1,200 Stone Arrows | 819.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 218,250 | 18,801.8 | 15,151.3 – 24,196.3 | 1,200 Stone Arrows | 1,000.92 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Normal Bow | 0.013 | 0.012 – 0.013 | 0.011 – 0.015 | 0.2 | 3% / 93% | 196,714 | 16,946.6 | 13,656.4 – 21,750.6 | 1,200 Stone Arrows | 896.52 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 196,669 | 16,942.7 | 13,653.1 – 21,803.8 | 1,200 Stone Arrows | 961.56 | Towering Divide |
| Blue Dragon | 65 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 94% | 214,458 | 18,475.1 | 14,888 – 23,586.9 | 1,200 Stone Arrows | 949.56 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 221,512 | 19,082.8 | 15,377.7 – 24,370.7 | 1,200 Stone Arrows | 959.18 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 94% |  |  | 13,914 – 22,188.7 | 0 Stone Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 208,648 | 17,974.6 | 14,484.6 – 22,945.6 | 1,200 Stone Arrows | 941.09 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 221,672 | 19,096.6 | 15,388.9 – 24,416.1 | 1,200 Stone Arrows | 910.16 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 93% | 198,698 | 17,117.4 | 13,793.8 – 22,028.9 | 1,200 Stone Arrows | 835.12 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 3% / 93% | 169,013 | 14,560.2 | 11,733.3 – 18,650 | 1,200 Stone Arrows | 794.98 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 239,535 | 20,635.5 | 16,628.7 – 26,556.4 | 1,200 Stone Arrows | 1,033.07 | Desert Plains |
| Sea Drake | 70 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 220,613 | 19,005.4 | 15,315.1 – 24,458.7 | 1,200 Stone Arrows | 951.46 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Normal Bow | 0 | 0 – 0.011 | 0 – 0.014 | — | 4% / 93% |  |  | 12,800.1 – 20,412.3 | 0 Stone Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 203,382 | 17,521 | 14,119 – 22,548.2 | 1,200 Stone Arrows | 904.21 | Glowing Depths |
| Glowsquid | 72 | Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 182,999 | 15,765 | 12,704.1 – 20,180.9 | 1,200 Stone Arrows | 855.31 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.1 | 3% / 93% | 215,048 | 18,526 | 14,929 – 23,841.4 | 1,200 Stone Arrows | 944.45 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 93% | 184,276 | 15,875 | 12,792.8 – 20,313.5 | 1,200 Stone Arrows | 857.64 | Glowing Depths |
| Sand Drake | 73 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 272,809 | 23,501.9 | 18,938.6 – 30,185.3 | 1,200 Stone Arrows | 1,074.32 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 93% | 187,343 | 16,139.3 | 13,005.6 – 20,644.8 | 1,200 Stone Arrows | 862.79 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Normal Bow | 0 | 0 – 0.01 | 0 – 0.013 | — | 3% / 93% |  |  | 11,312.5 – 18,040.9 | 0 Stone Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 221,354 | 19,069.3 | 15,366.8 – 24,350.2 | 1,200 Stone Arrows | 910.61 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 189,872 | 16,357.1 | 13,181 – 20,844.4 | 1,200 Stone Arrows | 868.96 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 246,802 | 21,261.5 | 17,133.2 – 27,079.5 | 1,200 Stone Arrows | 992.23 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 3% / 94% | 254,019 | 21,883.3 | 17,634.6 – 27,870.6 | 1,200 Stone Arrows | 1,091.16 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 243,143 | 20,946.3 | 16,879.3 – 26,732.4 | 1,200 Stone Arrows | 934.78 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 94% | 325,856 | 28,071.8 | 22,621.4 – 35,819.2 | 1,200 Stone Arrows | 1,128.08 | Windy Plains |
| Baby Wurm | 79 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 93% |  |  | 19,190.5 – 30,604.7 | 0 Stone Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 94% | 220,091 | 18,960.4 | 15,279 – 24,217.7 | 1,200 Stone Arrows | 908.92 | Dreary Barrens |
| Nightwing | 79 | Accurate | Normal Bow | 0 | 0 – 0.008 | 0 – 0.01 | — | 2% / 94% |  |  | 14,746.1 – 23,516.3 | 0 Stone Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 217,122 | 18,704.6 | 15,072.9 – 24,019.8 | 1,200 Stone Arrows | 901.9 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 278,575 | 23,998.7 | 19,338.9 – 30,605.3 | 1,200 Stone Arrows | 994.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 259,880 | 22,388.1 | 18,041 – 28,495.2 | 1,200 Stone Arrows | 927.5 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 302,994 | 26,102.4 | 21,034 – 33,128.7 | 1,200 Stone Arrows | 1,079.53 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Normal Bow | 0 | 0 – 0.008 | 0 – 0.011 | — | 2% / 94% |  |  | 18,543.1 – 29,571.4 | 0 Stone Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Normal Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 272,309 | 23,458.9 | 18,903.9 – 29,909.4 | 1,200 Stone Arrows | 961.96 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 94% | 315,289 | 27,161.5 | 21,887.7 – 34,558.4 | 1,200 Stone Arrows | 1,158.98 | Windy Plains |
| Elder Vampire | 82 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 327,548 | 28,217.6 | 22,738.7 – 36,206.7 | 1,200 Stone Arrows | 1,124.55 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.011 | — | 3% / 93% |  |  | 16,012.3 – 25,535.8 | 0 Stone Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 287,078 | 24,731.2 | 19,929.2 – 31,689.3 | 1,200 Stone Arrows | 943.32 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Normal Bow | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 19,402.4 – 30,943.2 | 0 Stone Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 295,194 | 25,430.4 | 20,492.5 – 32,358.4 | 1,200 Stone Arrows | 980.91 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Normal Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 274,449 | 23,643.2 | 19,052.6 – 30,173.1 | 1,200 Stone Arrows | 962.97 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 355,071 | 30,588.7 | 24,649.5 – 38,985.1 | 1,200 Stone Arrows | 1,150.24 | Windy Plains |
| Black Dragon | 85 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 294,536 | 25,373.7 | 20,446.9 – 32,264.7 | 1,200 Stone Arrows | 954.14 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 354,381 | 30,529.3 | 24,601.4 – 38,828.5 | 1,200 Stone Arrows | 1,190.99 | Windy Plains |
| Blood Imp | 86 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 279,487 | 24,077.2 | 19,402.1 – 30,803.2 | 1,200 Stone Arrows | 1,084.41 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 2% / 94% | 296,912 | 25,578.4 | 20,611.9 – 32,583.7 | 1,200 Stone Arrows | 954.33 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Normal Bow | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 295,493 | 25,456.2 | 20,513.3 – 32,584 | 1,200 Stone Arrows | 949.77 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 314,825 | 27,121.6 | 21,855.3 – 34,705.2 | 1,200 Stone Arrows | 1,049.52 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 301,664 | 25,987.8 | 20,941.7 – 33,031.6 | 1,200 Stone Arrows | 959.12 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 320,086 | 27,574.8 | 22,220.5 – 35,272.7 | 1,200 Stone Arrows | 1,022.43 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 338,238 | 29,138.5 | 23,480.6 – 37,341.8 | 1,200 Stone Arrows | 1,063.89 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Normal Bow | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 322,770 | 27,806 | 22,406.8 – 35,341.2 | 1,200 Stone Arrows | 1,029.41 | Bloodlands |
| Blood Summoner | 90 | Accurate | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 324,745 | 27,976.1 | 22,544 – 35,615.3 | 1,200 Stone Arrows | 1,029.32 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Normal Bow | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 312,431 | 26,915.3 | 21,689.2 – 34,245.3 | 1,200 Stone Arrows | 964.99 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 291,451 | 25,108 | 20,232.6 – 31,869.2 | 1,200 Stone Arrows | 928.08 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 326,071 | 28,090.4 | 22,636.1 – 35,798.7 | 1,200 Stone Arrows | 999.6 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 93% | 350,669 | 30,209.5 | 24,343.6 – 38,695.9 | 1,200 Stone Arrows | 1,071.8 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Normal Bow | 0.006 | 0.005 – 0.006 | 0.005 – 0.006 | 0 | 1% / 94% | 284,625 | 24,519.9 | 19,758.8 – 31,167.5 | 1,200 Stone Arrows | 973.96 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 353,549 | 30,457.6 | 24,543.6 – 38,980.9 | 1,200 Stone Arrows | 1,074.2 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 416,847 | 35,910.6 | 28,937.8 – 45,626.1 | 1,200 Stone Arrows | 1,188.86 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Normal Bow | 0 | 0 – 0.006 | 0 – 0.009 | — | 2% / 94% |  |  | 17,915.1 – 28,571.3 | 0 Stone Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Normal Bow | 0 | 0 – 0.004 | 0 – 0.006 | — | 1% / 93% |  |  | 19,708.6 – 31,431.2 | 0 Stone Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 279,926 | 24,115.1 | 19,432.6 – 30,633.9 | 1,200 Stone Arrows | 919.81 | Storm Valley |
| Storm Elemental | 92 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 245,647 | 21,162 | 17,053 – 26,931.9 | 1,200 Stone Arrows | 939.25 | Storm Valley |
| Storm Fang | 92 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 342,290 | 29,487.7 | 23,762 – 37,674.2 | 1,200 Stone Arrows | 1,139.24 | Storm Valley |
| Storm Lynx | 92 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 317,097 | 27,317.3 | 22,013.1 – 34,704.9 | 1,200 Stone Arrows | 1,057.1 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 372,433 | 32,084.4 | 25,854.5 – 40,762.3 | 1,200 Stone Arrows | 1,057.76 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 303,433 | 26,140.2 | 21,064.5 – 33,406.9 | 1,200 Stone Arrows | 860.59 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 305,469 | 26,315.6 | 21,205.8 – 33,636.2 | 1,200 Stone Arrows | 1,043.56 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Normal Bow | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 18,925.9 – 30,182.6 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.013 | — | 2% / 94% |  |  | 18,889.2 – 30,123.6 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 371,894 | 32,037.9 | 25,817.1 – 40,761.8 | 1,200 Stone Arrows | 1,056.23 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 275,391 | 23,724.4 | 19,117.8 – 30,324.8 | 1,200 Stone Arrows | 912.17 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Normal Bow | 0 | 0 – 0.008 | 0 – 0.011 | — | 3% / 93% |  |  | 18,872.2 – 30,096.7 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Normal Bow | 0 | 0 – 0.006 | 0 – 0.007 | — | 2% / 94% |  |  | 19,066.2 – 30,406.5 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 94% |  |  | 15,269.9 – 24,351.9 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 352,859 | 30,398.2 | 24,495.6 – 38,838.7 | 1,200 Stone Arrows | 1,075.29 | Drowned Abyss |
| Drowned One | 95 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 354,394 | 30,530.4 | 24,602.3 – 38,838.1 | 1,200 Stone Arrows | 1,079.97 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 283,942 | 24,461 | 19,711.4 – 31,070.8 | 1,200 Stone Arrows | 1,031.04 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 308,314 | 26,560.7 | 21,403.3 – 33,783.3 | 1,200 Stone Arrows | 936.76 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 186,252 | 16,045.3 | 12,929.7 – 20,381.5 | 1,200 Stone Arrows | 646.95 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Normal Bow | 0.313 | 0.309 – 0.337 | 0.26 – 0.42 | 201.1 | 58% / 44% | 2,335 | 201.2 | 159.1 – 263.1 | 954 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Normal Bow | 0.303 | 0.3 – 0.327 | 0.252 – 0.423 | 194.8 | 51% / 54% | 3,280 | 282.6 | 222.3 – 369.2 | 962 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Normal Bow | 0.357 | 0.351 – 0.387 | 0.293 – 0.497 | 229.2 | 57% / 5% | 3,182 | 274.1 | 215.2 – 360 | 920 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Normal Bow | 0.248 | 0.245 – 0.263 | 0.205 – 0.302 | 79.8 | 35% / 6% | 7,052 | 607.5 | 484.4 – 792.3 | 1,102 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Normal Bow | 0.293 | 0.29 – 0.309 | 0.242 – 0.356 | 94.2 | 37% / 68% | 6,007 | 517.5 | 410.2 – 667.2 | 1,085 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Normal Bow | 0.244 | 0.242 – 0.258 | 0.203 – 0.292 | 62.7 | 34% / 65% | 7,205 | 620.7 | 499.2 – 805.5 | 1,123 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Normal Bow | 0.251 | 0.249 – 0.266 | 0.209 – 0.299 | 53.9 | 28% / 73% | 11,906 | 1,025.7 | 824.3 – 1,336.7 | 1,134 Stone Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Normal Bow | 0.082 | 0.082 – 0.086 | 0.068 – 0.097 | 21.2 | 14% / 77% | 18,395 | 1,584.7 | 1,280.5 – 2,076.4 | 1,174 Stone Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Normal Bow | 0.129 | 0.128 – 0.135 | 0.106 – 0.15 | 23.6 | 22% / 73% | 11,155 | 961 | 774.8 – 1,257.8 | 1,171 Stone Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Normal Bow | 0.09 | 0.089 – 0.094 | 0.074 – 0.105 | 19.2 | 14% / 84% | 23,551 | 2,028.9 | 1,642.2 – 2,644.7 | 1,176 Stone Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Normal Bow | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 2.9 | 14% / 81% | 18,200 | 1,567.9 | 1,264.3 – 2,048.9 | 1,196 Stone Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Normal Bow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 10.6 | 12% / 78% | 19,831 | 1,708.4 | 1,380.3 – 2,236.4 | 1,187 Stone Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Normal Bow | 0.098 | 0.097 – 0.103 | 0.081 – 0.115 | 18 | 14% / 83% | 25,994 | 2,239.3 | 1,812.1 – 2,919.9 | 1,178 Stone Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Normal Bow | 0.076 | 0.075 – 0.079 | 0.062 – 0.088 | 7.5 | 13% / 85% | 38,665 | 3,330.9 | 2,688.8 – 4,340.6 | 1,191 Stone Arrows | 230.5 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Normal Bow | 0.05 | 0.05 – 0.052 | 0.041 – 0.058 | 6.5 | 1% / 88% | 63,270 | 5,450.6 | 4,398.8 – 7,100.2 | 1,192 Stone Arrows | 400.03 | Slime Forest |
| Bee | 23 | Long-Range | Normal Bow | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 2.7 | 6% / 88% | 97,587 | 8,407 | 6,778.7 – 10,945.8 | 1,197 Stone Arrows | 616.6 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Normal Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 5 | 11% / 84% | 34,910 | 3,007.4 | 2,426.2 – 3,922.5 | 1,194 Stone Arrows | 172.42 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Normal Bow | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 3.6 | 7% / 86% | 61,590 | 5,305.8 | 4,279.1 – 6,912.4 | 1,196 Stone Arrows | 384.81 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Normal Bow | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 1.1 | 8% / 89% | 56,441 | 4,862.2 | 3,919.2 – 6,316 | 1,199 Stone Arrows | 353.73 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Normal Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 1 | 3% / 9% | 108,982 | 9,388.6 | 7,567.3 – 12,139.8 | 1,199 Stone Arrows | 699.94 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Normal Bow | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 2.5 | 7% / 89% | 61,544 | 5,301.9 | 4,274.9 – 6,881.7 | 1,197 Stone Arrows | 395.27 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Normal Bow | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 3.1 | 7% / 89% | 76,101 | 6,556 | 5,286.8 – 8,507.9 | 1,196 Stone Arrows | 484.76 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Normal Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 1.6 | 3% / 9% | 73,749 | 6,353.3 | 5,121.5 – 8,210.5 | 1,198 Stone Arrows | 461.39 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Normal Bow | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 1.2 | 6% / 91% | 126,865 | 10,929.1 | 8,809.4 – 14,096 | 1,199 Stone Arrows | 831.3 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Normal Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.8 | 4% / 91% | 87,090 | 7,502.7 | 6,046.9 – 9,654.2 | 1,199 Stone Arrows | 568.85 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Normal Bow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 2.3 | 6% / 9% | 76,494 | 6,589.8 | 5,313.1 – 8,510.5 | 1,197 Stone Arrows | 501.17 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Normal Bow | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.7 | 4% / 88% | 68,542 | 5,904.8 | 4,758.9 – 7,677.4 | 1,199 Stone Arrows | 443.93 | Murkwoods |
| Treant | 36 | Long-Range | Normal Bow | 0 | 0 – 0.025 | 0 – 0.033 | — | 8% / 91% |  |  | 3,342.9 – 5,327 | 0 Stone Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Normal Bow | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.5 | 3% / 89% | 132,052 | 11,376.1 | 9,168.1 – 14,716.6 | 1,199 Stone Arrows | 854.2 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Normal Bow | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.5 | 3% / 89% | 87,248 | 7,516.3 | 6,057.5 – 9,722.7 | 1,199 Stone Arrows | 561.52 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Normal Bow | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 1.5 | 14% / 89% | 98,202 | 8,459.9 | 6,819.5 – 10,949 | 1,198 Stone Arrows | 590.55 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Normal Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.016 | 0.6 | 5% / 91% | 84,196 | 7,253.3 | 5,845.4 – 9,361.5 | 1,199 Stone Arrows | 551.26 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.4 | 3% / 92% | 125,392 | 10,802.3 | 8,705.5 – 13,901 | 1,200 Stone Arrows | 717.69 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 9% | 119,195 | 10,268.5 | 8,275 – 13,286.2 | 1,200 Stone Arrows | 735.7 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Normal Bow | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.7 | 5% / 91% | 81,712 | 7,039.3 | 5,673.4 – 9,080.9 | 1,199 Stone Arrows | 532.89 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.5 | 3% / 92% | 88,074 | 7,587.4 | 6,114.8 – 9,763.8 | 1,199 Stone Arrows | 574.84 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Normal Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 3% / 9% | 79,350 | 6,835.8 | 5,508.9 – 8,844.2 | 1,200 Stone Arrows | 520.35 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.3 | 3% / 92% | 95,837 | 8,256.2 | 6,653.6 – 10,624.6 | 1,200 Stone Arrows | 617.61 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Normal Bow | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0.5 | 4% / 91% | 157,584 | 13,575.5 | 10,940.9 – 17,469.2 | 1,199 Stone Arrows | 963.18 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 114,195 | 9,837.7 | 7,927.6 – 12,660.3 | 1,200 Stone Arrows | 683.88 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Normal Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.2 | 3% / 92% | 127,514 | 10,985.1 | 8,852.5 – 14,136.5 | 1,200 Stone Arrows | 763.64 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.3 | 3% / 9% | 111,956 | 9,644.8 | 7,772.5 – 12,478.5 | 1,200 Stone Arrows | 687 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Normal Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.4 | 4% / 92% | 138,464 | 11,928.4 | 9,613.1 – 15,350 | 1,200 Stone Arrows | 769.96 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.4 | 3% / 92% | 147,321 | 12,691.4 | 10,227.7 – 16,332 | 1,200 Stone Arrows | 858.11 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.4 | 4% / 92% | 89,443 | 7,705.4 | 6,209.8 – 9,915.6 | 1,200 Stone Arrows | 575.64 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 4% / 9% |  |  | 4,671.7 – 7,482.1 | 0 Stone Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.3 | 3% / 92% | 88,576 | 7,630.7 | 6,149.4 – 9,819.7 | 1,200 Stone Arrows | 578.12 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.2 | 3% / 9% | 113,651 | 9,790.9 | 7,890.1 – 12,668.7 | 1,200 Stone Arrows | 634.81 | Silted Oasis |
| Sailfish | 48 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 2% / 9% | 146,146 | 12,590.2 | 10,145.9 – 16,290.5 | 1,200 Stone Arrows | 847.57 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Normal Bow | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 2% / 93% | 138,800 | 11,957.3 | 9,635.9 – 15,387.9 | 1,200 Stone Arrows | 817.25 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 3% / 91% | 104,425 | 8,996 | 7,249.5 – 11,640.3 | 1,200 Stone Arrows | 649.43 | Misty Thicket |
| Wolf | 50 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 2% / 9% | 108,486 | 9,345.9 | 7,531.5 – 12,093.2 | 1,200 Stone Arrows | 690.05 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 91% | 165,996 | 14,300.3 | 11,523.9 – 18,473.4 | 1,200 Stone Arrows | 886.62 | Crescent Lake |
| Wyvern | 51 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 3% / 91% | 118,969 | 10,248.9 | 8,259.1 – 13,209.7 | 1,200 Stone Arrows | 716.92 | Dragon's Pass |
| Harpy | 52 | Long-Range | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 3% / 92% | 147,377 | 12,696.3 | 10,231.5 – 16,338.7 | 1,200 Stone Arrows | 877.05 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 1% / 92% | 191,928 | 16,534.2 | 13,324.2 – 21,277.9 | 1,200 Stone Arrows | 1,002.49 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 91% | 120,734 | 10,401 | 8,381.7 – 13,401.5 | 1,200 Stone Arrows | 745.2 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Normal Bow | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 91% | 156,246 | 13,460.3 | 10,846.8 – 17,359.1 | 1,200 Stone Arrows | 775.67 | Sea Cliffside |
| Culfish | 54 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 3% / 92% | 159,623 | 13,751.2 | 11,081.6 – 17,695.9 | 1,200 Stone Arrows | 858.32 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Normal Bow | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.7 | 3% / 92% | 187,735 | 16,173 | 13,034.6 – 20,811.3 | 1,199 Stone Arrows | 967.59 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Normal Bow | 0 | 0 – 0.013 | 0 – 0.017 | — | 5% / 92% |  |  | 6,623.7 – 10,561.4 | 0 Stone Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 91% | 154,124 | 13,277.5 | 10,699.6 – 17,112.2 | 1,200 Stone Arrows | 857.04 | Towering Divide |
| Green Dragon | 55 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 177,444 | 15,286.5 | 12,318.6 – 19,666.7 | 1,200 Stone Arrows | 882.83 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 4% / 92% | 109,614 | 9,443 | 7,609.9 – 12,152 | 1,200 Stone Arrows | 665.96 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 93% | 186,731 | 16,086.5 | 12,963.3 – 20,701.9 | 1,200 Stone Arrows | 920.95 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 91% | 151,953 | 13,090.5 | 10,548.9 – 16,846.2 | 1,200 Stone Arrows | 784.91 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 3% / 93% | 167,026 | 14,389 | 11,595.5 – 18,517.1 | 1,200 Stone Arrows | 823.77 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 3% / 92% |  |  | 12,278.4 – 19,580.2 | 0 Stone Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 3% / 92% | 169,422 | 14,595.4 | 11,761.7 – 18,782.8 | 1,200 Stone Arrows | 790.18 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 2% / 92% | 126,326 | 10,882.7 | 8,769.8 – 14,005.1 | 1,200 Stone Arrows | 708.76 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Normal Bow | 0 | 0 – 0.01 | 0 – 0.014 | — | 4% / 93% |  |  | 8,996.5 – 14,345.6 | 0 Stone Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.007 | — | 3% / 91% |  |  | 10,588 – 16,884.4 | 0 Stone Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 93% |  |  | 12,447.9 – 19,849.9 | 0 Stone Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 2% / 92% | 189,505 | 16,325.5 | 13,155.7 – 21,009.5 | 1,200 Stone Arrows | 876.42 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 3% / 93% | 190,534 | 16,414.2 | 13,227.4 – 21,123.3 | 1,200 Stone Arrows | 883.04 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 93% | 166,691 | 14,360.1 | 11,571.9 – 18,467.3 | 1,200 Stone Arrows | 772.53 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 3% / 93% | 174,866 | 15,064.3 | 12,139.8 – 19,386.2 | 1,200 Stone Arrows | 800.28 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 92% | 155,265 | 13,375.8 | 10,778.6 – 17,213.6 | 1,200 Stone Arrows | 814.61 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 92% | 216,873 | 18,683.2 | 15,055.6 – 24,043.8 | 1,200 Stone Arrows | 994.61 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 195,743 | 16,862.9 | 13,588.9 – 21,700.9 | 1,200 Stone Arrows | 892.1 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 92% | 195,201 | 16,816.2 | 13,551.1 – 21,641.1 | 1,200 Stone Arrows | 954.38 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 2% / 93% | 213,735 | 18,412.9 | 14,837.8 – 23,586.7 | 1,200 Stone Arrows | 946.36 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 93% | 220,749 | 19,017.1 | 15,324.7 – 24,370.9 | 1,200 Stone Arrows | 955.87 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Normal Bow | 0 | 0 – 0.008 | 0 – 0.01 | — | 3% / 93% |  |  | 13,868.8 – 22,116.3 | 0 Stone Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 93% | 207,956 | 17,915 | 14,436.5 – 22,945.8 | 1,200 Stone Arrows | 937.97 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 220,826 | 19,023.8 | 15,330.2 – 24,415.7 | 1,200 Stone Arrows | 906.68 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Normal Bow | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 92% | 197,495 | 17,013.8 | 13,710.3 – 21,895.5 | 1,200 Stone Arrows | 830.06 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 93% | 168,281 | 14,497.1 | 11,682.4 – 18,650.4 | 1,200 Stone Arrows | 791.54 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Normal Bow | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 92% | 238,148 | 20,516 | 16,532.4 – 26,402.6 | 1,200 Stone Arrows | 1,027.08 | Desert Plains |
| Sea Drake | 70 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 92% | 219,182 | 18,882.1 | 15,215.7 – 24,300 | 1,200 Stone Arrows | 945.28 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.008 | — | 3% / 92% |  |  | 12,728.2 – 20,298 | 0 Stone Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 92% | 202,127 | 17,412.9 | 14,031.9 – 22,409.1 | 1,200 Stone Arrows | 898.64 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 2% / 93% | 182,240 | 15,699.6 | 12,651.4 – 20,181.3 | 1,200 Stone Arrows | 851.76 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 92% | 213,726 | 18,412.1 | 14,837.1 – 23,694.9 | 1,200 Stone Arrows | 938.64 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 183,533 | 15,811 | 12,741.2 – 20,313.8 | 1,200 Stone Arrows | 854.18 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Normal Bow | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 271,395 | 23,380.1 | 18,840.4 – 30,088.6 | 1,200 Stone Arrows | 1,068.75 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 186,606 | 16,075.8 | 12,954.5 – 20,645.1 | 1,200 Stone Arrows | 859.39 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 93% |  |  | 11,261.4 – 17,959.6 | 0 Stone Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 220,599 | 19,004.2 | 15,314.3 – 24,350.2 | 1,200 Stone Arrows | 907.5 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 94% | 189,340 | 16,311.3 | 13,144.1 – 20,844.5 | 1,200 Stone Arrows | 866.53 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 94% | 246,150 | 21,205.3 | 17,088 – 27,079.3 | 1,200 Stone Arrows | 989.61 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 94% | 253,356 | 21,826.1 | 17,588.5 – 27,870.8 | 1,200 Stone Arrows | 1,088.31 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 2% / 93% | 242,353 | 20,878.3 | 16,824.5 – 26,732.4 | 1,200 Stone Arrows | 931.74 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 93% | 324,821 | 27,982.7 | 22,549.5 – 35,819.6 | 1,200 Stone Arrows | 1,124.5 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 19,099 – 30,459 | 0 Stone Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 219,322 | 18,894.2 | 15,225.6 – 24,217.7 | 1,200 Stone Arrows | 905.75 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 14,704.6 – 23,450.3 | 0 Stone Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 93% | 216,011 | 18,608.9 | 14,995.7 – 23,948.3 | 1,200 Stone Arrows | 897.29 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 93% | 277,732 | 23,926.1 | 19,280.4 – 30,605.4 | 1,200 Stone Arrows | 991.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 259,249 | 22,333.8 | 17,997.2 – 28,495.3 | 1,200 Stone Arrows | 925.25 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 302,517 | 26,061.3 | 21,000.9 – 33,128.7 | 1,200 Stone Arrows | 1,077.82 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 94% |  |  | 18,492.1 – 29,490.3 | 0 Stone Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 2% / 93% | 271,506 | 23,389.7 | 18,848.2 – 29,909.4 | 1,200 Stone Arrows | 959.12 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 4% / 94% | 314,534 | 27,096.5 | 21,835.6 – 34,556.3 | 1,200 Stone Arrows | 1,156.21 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 325,951 | 28,080 | 22,627.8 – 36,137.1 | 1,200 Stone Arrows | 1,119.07 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 15,940 – 25,420.8 | 0 Stone Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 285,800 | 24,621.1 | 19,840.4 – 31,685.6 | 1,200 Stone Arrows | 939.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Normal Bow | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 19,330 – 30,827.8 | 0 Stone Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 94% | 294,501 | 25,370.7 | 20,444.4 – 32,358.4 | 1,200 Stone Arrows | 978.61 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 93% | 273,564 | 23,567 | 18,991.1 – 30,173.5 | 1,200 Stone Arrows | 959.86 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 354,065 | 30,502 | 24,579.6 – 38,985.1 | 1,200 Stone Arrows | 1,146.98 | Windy Plains |
| Black Dragon | 85 | Long-Range | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 293,903 | 25,319.2 | 20,402.9 – 32,264.6 | 1,200 Stone Arrows | 952.09 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 353,601 | 30,462 | 24,547.2 – 38,828.7 | 1,200 Stone Arrows | 1,188.37 | Windy Plains |
| Blood Imp | 86 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 278,373 | 23,981.3 | 19,324.8 – 30,803.4 | 1,200 Stone Arrows | 1,080.09 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 296,115 | 25,509.8 | 20,556.5 – 32,584 | 1,200 Stone Arrows | 951.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 294,270 | 25,350.8 | 20,428.4 – 32,584.3 | 1,200 Stone Arrows | 945.84 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 313,548 | 27,011.6 | 21,766.7 – 34,705.3 | 1,200 Stone Arrows | 1,045.27 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 301,054 | 25,935.2 | 20,899.3 – 33,031.4 | 1,200 Stone Arrows | 957.18 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 318,822 | 27,466 | 22,132.8 – 35,272.8 | 1,200 Stone Arrows | 1,018.39 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 336,713 | 29,007.2 | 23,374.8 – 37,330.3 | 1,200 Stone Arrows | 1,059.1 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 322,123 | 27,750.3 | 22,361.9 – 35,341.3 | 1,200 Stone Arrows | 1,027.34 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 323,936 | 27,906.4 | 22,487.8 – 35,615.5 | 1,200 Stone Arrows | 1,026.76 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 311,705 | 26,852.8 | 21,638.8 – 34,245.4 | 1,200 Stone Arrows | 962.75 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 290,984 | 25,067.7 | 20,200.2 – 31,869.2 | 1,200 Stone Arrows | 926.6 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 2% / 94% | 325,152 | 28,011.2 | 22,572.3 – 35,798.8 | 1,200 Stone Arrows | 996.78 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 349,139 | 30,077.6 | 24,237.4 – 38,695.9 | 1,200 Stone Arrows | 1,067.12 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 284,046 | 24,470 | 19,718.6 – 31,167.6 | 1,200 Stone Arrows | 971.98 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 352,097 | 30,332.5 | 24,442.7 – 38,981 | 1,200 Stone Arrows | 1,069.79 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 416,056 | 35,842.5 | 28,882.8 – 45,626.2 | 1,200 Stone Arrows | 1,186.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Normal Bow | 0 | 0 – 0.003 | 0 – 0.004 | — | 2% / 93% |  |  | 17,858.3 – 28,480.7 | 0 Stone Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Normal Bow | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 19,634.5 – 31,313.2 | 0 Stone Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 279,409 | 24,070.5 | 19,396.7 – 30,633.8 | 1,200 Stone Arrows | 918.11 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 245,057 | 21,111.2 | 17,012.1 – 26,931.9 | 1,200 Stone Arrows | 937 | Storm Valley |
| Storm Fang | 92 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 341,066 | 29,382.2 | 23,677 – 37,674.4 | 1,200 Stone Arrows | 1,135.17 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 94% | 316,502 | 27,266 | 21,971.7 – 34,704.8 | 1,200 Stone Arrows | 1,055.11 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 371,732 | 32,024 | 25,805.9 – 40,762.4 | 1,200 Stone Arrows | 1,055.77 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 302,322 | 26,044.5 | 20,987.4 – 33,407.1 | 1,200 Stone Arrows | 857.44 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Normal Bow | 0.002 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 304,335 | 26,217.8 | 21,127 – 33,636.3 | 1,200 Stone Arrows | 1,039.68 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 94% |  |  | 18,886.1 – 30,119 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.009 | — | 2% / 94% |  |  | 18,838.6 – 30,043 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 371,032 | 31,963.7 | 25,757.3 – 40,761.9 | 1,200 Stone Arrows | 1,053.78 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Normal Bow | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 274,368 | 23,636.3 | 19,046.7 – 30,324.9 | 1,200 Stone Arrows | 908.78 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Normal Bow | 0 | 0 – 0.004 | 0 – 0.006 | — | 2% / 93% |  |  | 18,795.4 – 29,974.5 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Normal Bow | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 19,026.1 – 30,342.6 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 15,230.1 – 24,288.5 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Normal Bow | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 351,592 | 30,289 | 24,407.6 – 38,838.7 | 1,200 Stone Arrows | 1,071.43 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 353,590 | 30,461.1 | 24,546.4 – 38,838.2 | 1,200 Stone Arrows | 1,077.52 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 283,425 | 24,416.5 | 19,675.5 – 31,070.8 | 1,200 Stone Arrows | 1,029.17 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 307,628 | 26,501.5 | 21,355.7 – 33,783.5 | 1,200 Stone Arrows | 934.68 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 185,911 | 16,015.9 | 12,906 – 20,381.5 | 1,200 Stone Arrows | 645.76 | Kraken's Domain (dungeon) |

### Mốc 10

320 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Oak Bow | 0.713 | 0.694 – 0.794 | 0.576 – 1.08 | 321 | 79% / 3% | 1,352 | 33 | 25.5 – 45.1 | 807 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Oak Bow | 0.737 | 0.715 – 0.825 | 0.593 – 1.143 | 331.4 | 76% / 37% | 1,889 | 46.1 | 35.3 – 63.5 | 795 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Oak Bow | 0.781 | 0.757 – 0.881 | 0.618 – 1.222 | 351.6 | 77% / 34% | 1,827 | 44.5 | 33.9 – 61.3 | 770 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Oak Bow | 0.874 | 0.861 – 0.94 | 0.727 – 1.137 | 196.7 | 69% / 44% | 4,508 | 109.9 | 86.6 – 143.7 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Oak Bow | 0.952 | 0.937 – 1.023 | 0.787 – 1.228 | 214.2 | 68% / 56% | 4,262 | 103.9 | 81.8 – 135.8 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Oak Bow | 0.938 | 0.924 – 0.996 | 0.783 – 1.161 | 168.9 | 68% / 52% | 5,048 | 123.1 | 96 – 160.3 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Oak Bow | 1.039 | 1.022 – 1.104 | 0.868 – 1.29 | 155.9 | 6% / 63% | 9,127 | 222.5 | 174.9 – 289.1 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Oak Bow | 0.48 | 0.474 – 0.509 | 0.397 – 0.585 | 86.5 | 32% / 68% | 15,279 | 372.5 | 295.9 – 483.2 | 1,094 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Oak Bow | 0.827 | 0.813 – 0.868 | 0.686 – 0.986 | 106.4 | 54% / 63% | 8,788 | 214.3 | 169.2 – 276.4 | 1,070 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Oak Bow | 0.542 | 0.536 – 0.574 | 0.448 – 0.659 | 81.3 | 32% / 79% | 20,726 | 505.3 | 402.5 – 658.2 | 1,100 Copper Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Oak Bow | 0.441 | 0.436 – 0.46 | 0.363 – 0.514 | 24.8 | 38% / 74% | 16,362 | 398.9 | 321.3 – 521.9 | 1,170 Copper Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Oak Bow | 0.452 | 0.448 – 0.476 | 0.375 – 0.534 | 50.8 | 28% / 71% | 17,174 | 418.7 | 336.4 – 546.2 | 1,138 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Oak Bow | 0.624 | 0.618 – 0.66 | 0.518 – 0.764 | 80.3 | 35% / 78% | 22,738 | 554.4 | 441.9 – 722.8 | 1,102 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Oak Bow | 0.559 | 0.553 – 0.585 | 0.46 – 0.65 | 38.7 | 28% / 81% | 35,550 | 866.8 | 695.7 – 1,133.6 | 1,153 Copper Arrows | 136.94 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Oak Bow | 0.323 | 0.321 – 0.34 | 0.268 – 0.381 | 29.1 | 18% / 86% | 59,805 | 1,458.1 | 1,173.1 – 1,903.7 | 1,164 Copper Arrows | 306.1 | Slime Forest |
| Bee | 23 | Accurate | Oak Bow | 0.239 | 0.236 – 0.251 | 0.197 – 0.281 | 15.4 | 13% / 86% | 93,232 | 2,273.2 | 1,838.3 – 2,966 | 1,181 Copper Arrows | 468.45 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Oak Bow | 0.52 | 0.515 – 0.545 | 0.428 – 0.606 | 31.2 | 31% / 8% | 32,083 | 782.2 | 629 – 1,025.2 | 1,162 Copper Arrows | 75.21 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Oak Bow | 0.294 | 0.291 – 0.309 | 0.243 – 0.344 | 26.4 | 19% / 82% | 57,306 | 1,397.2 | 1,124.8 – 1,826.1 | 1,168 Copper Arrows | 266.27 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Oak Bow | 0.214 | 0.21 – 0.223 | 0.174 – 0.248 | 6.4 | 18% / 86% | 54,429 | 1,327.1 | 1,071 – 1,730 | 1,192 Copper Arrows | 296.07 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Oak Bow | 0.153 | 0.151 – 0.16 | 0.125 – 0.179 | 7.2 | 9% / 88% | 105,581 | 2,574.2 | 2,077.9 – 3,354.8 | 1,191 Copper Arrows | 609.11 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Oak Bow | 0.34 | 0.335 – 0.354 | 0.278 – 0.396 | 17 | 17% / 86% | 58,815 | 1,434 | 1,160.1 – 1,868.1 | 1,179 Copper Arrows | 339.31 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Oak Bow | 0.329 | 0.327 – 0.345 | 0.272 – 0.385 | 21.2 | 17% / 86% | 72,459 | 1,766.7 | 1,427.6 – 2,301.8 | 1,174 Copper Arrows | 410.57 | Slime Forest |
| Bug Swarm | 32 | Accurate | Oak Bow | 0.149 | 0.148 – 0.156 | 0.122 – 0.175 | 11.2 | 9% / 88% | 71,397 | 1,740.8 | 1,406.9 – 2,265.5 | 1,186 Copper Arrows | 389.57 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Oak Bow | 0.176 | 0.173 – 0.183 | 0.143 – 0.204 | 6.9 | 1% / 89% | 123,714 | 3,016.3 | 2,434.5 – 3,909.2 | 1,192 Copper Arrows | 763.41 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Oak Bow | 0.158 | 0.156 – 0.165 | 0.128 – 0.184 | 5.9 | 9% / 9% | 85,139 | 2,075.8 | 1,675 – 2,673.5 | 1,193 Copper Arrows | 527.27 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Oak Bow | 0.259 | 0.257 – 0.272 | 0.213 – 0.304 | 16.7 | 14% / 88% | 73,594 | 1,794.3 | 1,451.5 – 2,337.3 | 1,180 Copper Arrows | 448.16 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Oak Bow | 0.181 | 0.179 – 0.189 | 0.147 – 0.21 | 6.5 | 12% / 86% | 65,934 | 1,607.6 | 1,297.4 – 2,095.6 | 1,192 Copper Arrows | 387.92 | Murkwoods |
| Treant | 36 | Accurate | Oak Bow | 0 | 0 – 0.228 | 0 – 0.302 | — | 16% / 89% |  |  | 922.7 – 1,476.4 | 0 Copper Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Oak Bow | 0.139 | 0.137 – 0.145 | 0.113 – 0.162 | 4.6 | 9% / 87% | 127,835 | 3,116.8 | 2,514.3 – 4,063.5 | 1,194 Copper Arrows | 791.16 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Oak Bow | 0.11 | 0.108 – 0.115 | 0.089 – 0.128 | 4.3 | 8% / 87% | 84,531 | 2,061 | 1,662.5 – 2,686.4 | 1,195 Copper Arrows | 522.05 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Oak Bow | 0.407 | 0.4 – 0.423 | 0.332 – 0.471 | 12.2 | 29% / 87% | 94,365 | 2,300.8 | 1,859.3 – 2,994.6 | 1,185 Copper Arrows | 554.26 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Oak Bow | 0.143 | 0.148 – 0.162 | 0.123 – 0.217 | 4.3 | 12% / 89% | 82,244 | 2,005.2 | 1,615.2 – 2,598.1 | 1,195 Copper Arrows | 508.32 | Misty Thicket |
| Siltspinner | 42 | Accurate | Oak Bow | 0.121 | 0.119 – 0.126 | 0.098 – 0.14 | 3.4 | 8% / 9% | 123,093 | 3,001.2 | 2,420.3 – 3,872 | 1,196 Copper Arrows | 692.03 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Oak Bow | 0.079 | 0.078 – 0.083 | 0.064 – 0.092 | 2.4 | 6% / 88% | 115,986 | 2,827.9 | 2,280.1 – 3,681.2 | 1,197 Copper Arrows | 696.1 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Oak Bow | 0.199 | 0.196 – 0.207 | 0.162 – 0.231 | 6.6 | 12% / 89% | 79,659 | 1,942.2 | 1,567.5 – 2,517.6 | 1,192 Copper Arrows | 493.57 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Oak Bow | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 4.2 | 8% / 9% | 86,376 | 2,106 | 1,698.7 – 2,714.9 | 1,195 Copper Arrows | 535.08 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Oak Bow | 0.133 | 0.131 – 0.139 | 0.108 – 0.154 | 3.7 | 1% / 87% | 77,010 | 1,877.6 | 1,514.3 – 2,446.4 | 1,195 Copper Arrows | 473.04 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Oak Bow | 0.108 | 0.106 – 0.112 | 0.087 – 0.125 | 3.2 | 7% / 9% | 94,146 | 2,295.4 | 1,851.1 – 2,961.9 | 1,196 Copper Arrows | 581.79 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Oak Bow | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 4.4 | 1% / 9% | 154,427 | 3,765.2 | 3,037.2 – 4,853 | 1,195 Copper Arrows | 919.5 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Oak Bow | 0.04 | 0.039 – 0.041 | 0.033 – 0.046 | 0.4 | 5% / 92% | 112,952 | 2,753.9 | 2,219.4 – 3,543.9 | 1,200 Copper Arrows | 661.07 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Oak Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.105 | 1.5 | 6% / 91% | 125,832 | 3,068 | 2,473.1 – 3,947.2 | 1,198 Copper Arrows | 736.45 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Oak Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 2.9 | 6% / 88% | 108,925 | 2,655.8 | 2,141.5 – 3,458.3 | 1,196 Copper Arrows | 650.67 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Oak Bow | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 3 | 8% / 91% | 136,233 | 3,321.6 | 2,678.4 – 4,287 | 1,196 Copper Arrows | 745.85 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Oak Bow | 0.083 | 0.086 – 0.092 | 0.071 – 0.118 | 3 | 7% / 91% | 144,880 | 3,532.4 | 2,846.2 – 4,559 | 1,196 Copper Arrows | 827.49 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Oak Bow | 0.157 | 0.154 – 0.163 | 0.127 – 0.182 | 4 | 9% / 9% | 87,736 | 2,139.2 | 1,725.4 – 2,758.2 | 1,195 Copper Arrows | 541.85 | Toxic Bog |
| Oak Treant | 46 | Accurate | Oak Bow | 0 | 0 – 0.114 | 0 – 0.15 | — | 1% / 88% |  |  | 1,288.3 – 2,075.6 | 0 Copper Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Oak Bow | 0.104 | 0.102 – 0.109 | 0.085 – 0.121 | 2.5 | 7% / 91% | 87,244 | 2,127.1 | 1,715.1 – 2,743.3 | 1,197 Copper Arrows | 540.46 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Oak Bow | 0.075 | 0.074 – 0.079 | 0.061 – 0.087 | 1.8 | 6% / 88% | 110,903 | 2,704 | 2,179.8 – 3,518.4 | 1,198 Copper Arrows | 609.69 | Silted Oasis |
| Sailfish | 48 | Accurate | Oak Bow | 0.059 | 0.06 – 0.065 | 0.05 – 0.081 | 1.9 | 5% / 88% | 142,615 | 3,477.2 | 2,802 – 4,523.9 | 1,198 Copper Arrows | 811.38 | Crescent Lake |
| Plaguewing | 50 | Accurate | Oak Bow | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.5 | 5% / 92% | 137,165 | 3,344.3 | 2,695.8 – 4,302.8 | 1,198 Copper Arrows | 790.99 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Oak Bow | 0.079 | 0.08 – 0.087 | 0.068 – 0.105 | 1.9 | 8% / 89% | 102,076 | 2,488.8 | 2,005.6 – 3,233.8 | 1,198 Copper Arrows | 616.26 | Misty Thicket |
| Wolf | 50 | Accurate | Oak Bow | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1.7 | 5% / 88% | 105,986 | 2,584.1 | 2,083.2 – 3,362.3 | 1,198 Copper Arrows | 650.22 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Oak Bow | 0.074 | 0.075 – 0.082 | 0.064 – 0.099 | 2 | 7% / 89% | 162,396 | 3,959.5 | 3,190.8 – 5,136.7 | 1,198 Copper Arrows | 856.16 | Crescent Lake |
| Wyvern | 51 | Accurate | Oak Bow | 0.091 | 0.089 – 0.094 | 0.074 – 0.105 | 1.3 | 8% / 89% | 116,598 | 2,842.8 | 2,291.5 – 3,676.3 | 1,198 Copper Arrows | 686.06 | Dragon's Pass |
| Harpy | 52 | Accurate | Oak Bow | 0.089 | 0.087 – 0.093 | 0.072 – 0.103 | 1.8 | 6% / 91% | 145,492 | 3,547.3 | 2,859.7 – 4,563.8 | 1,198 Copper Arrows | 846.88 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Oak Bow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 1.5 | 3% / 91% | 189,484 | 4,619.9 | 3,724.2 – 5,944 | 1,198 Copper Arrows | 978.03 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Oak Bow | 0.086 | 0.084 – 0.089 | 0.07 – 0.099 | 1.7 | 7% / 89% | 118,299 | 2,884.3 | 2,325.2 – 3,727.8 | 1,198 Copper Arrows | 709.99 | Murkwoods |
| Sea Pelican | 53 | Accurate | Oak Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 1% / 89% | 153,218 | 3,735.7 | 3,010.5 – 4,836.5 | 1,200 Copper Arrows | 753.26 | Sea Cliffside |
| Culfish | 54 | Accurate | Oak Bow | 0.096 | 0.098 – 0.106 | 0.082 – 0.136 | 2.5 | 8% / 91% | 157,186 | 3,832.4 | 3,088 – 4,946.7 | 1,197 Copper Arrows | 833.96 | Crescent Lake |
| Gas Ball | 54 | Accurate | Oak Bow | 0.114 | 0.112 – 0.119 | 0.093 – 0.133 | 5.1 | 7% / 91% | 184,714 | 4,503.6 | 3,633.4 – 5,790.7 | 1,194 Copper Arrows | 941.36 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Oak Bow | 0 | 0 – 0.142 | 0 – 0.187 | — | 12% / 91% |  |  | 1,846.1 – 2,939.2 | 0 Copper Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Oak Bow | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 1.1 | 4% / 89% | 151,087 | 3,683.7 | 2,969.2 – 4,763.6 | 1,199 Copper Arrows | 827.17 | Towering Divide |
| Green Dragon | 55 | Accurate | Oak Bow | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 0.7 | 5% / 92% | 175,792 | 4,286.1 | 3,454.3 – 5,515.3 | 1,199 Copper Arrows | 866.06 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Oak Bow | 0.11 | 0.108 – 0.114 | 0.089 – 0.128 | 1.9 | 8% / 91% | 108,088 | 2,635.4 | 2,124.6 – 3,392.1 | 1,198 Copper Arrows | 640.39 | Murkwoods |
| SeaGullwing | 56 | Accurate | Oak Bow | 0.052 | 0.051 – 0.053 | 0.042 – 0.06 | 1 | 4% / 92% | 184,709 | 4,503.5 | 3,629.8 – 5,794.7 | 1,199 Copper Arrows | 902.35 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Oak Bow | 0.041 | 0.042 – 0.046 | 0.035 – 0.056 | 0.9 | 4% / 9% | 149,245 | 3,638.8 | 2,932.3 – 4,705.2 | 1,199 Copper Arrows | 762.21 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Oak Bow | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 0.9 | 5% / 92% | 165,376 | 4,032.1 | 3,249.9 – 5,188.2 | 1,199 Copper Arrows | 807.9 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Oak Bow | 0 | 0 – 0.057 | 0 – 0.074 | — | 6% / 9% |  |  | 3,420.8 – 5,460.4 | 0 Copper Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Oak Bow | 0.087 | 0.086 – 0.09 | 0.071 – 0.101 | 1 | 7% / 91% | 167,288 | 4,078.8 | 3,287.5 – 5,248.2 | 1,199 Copper Arrows | 774.17 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Oak Bow | 0.069 | 0.068 – 0.072 | 0.056 – 0.081 | 1 | 6% / 9% | 124,334 | 3,031.4 | 2,443.4 – 3,919.6 | 1,199 Copper Arrows | 686.34 | Desert Plains |
| Stone Elemental | 60 | Accurate | Oak Bow | 0 | 0 – 0.086 | 0 – 0.113 | — | 8% / 92% |  |  | 2,521.5 – 4,017.7 | 0 Copper Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Oak Bow | 0 | 0 – 0.059 | 0 – 0.078 | — | 6% / 9% |  |  | 2,945.1 – 4,722.7 | 0 Copper Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Oak Bow | 0 | 0 – 0.095 | 0 – 0.125 | — | 9% / 92% |  |  | 3,486.2 – 5,555.1 | 0 Copper Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Oak Bow | 0.035 | 0.035 – 0.038 | 0.03 – 0.043 | 0.5 | 4% / 9% | 186,621 | 4,550.1 | 3,666.8 – 5,885.9 | 1,199 Copper Arrows | 856.57 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Oak Bow | 0.073 | 0.074 – 0.08 | 0.063 – 0.093 | 1.1 | 7% / 92% | 188,338 | 4,592 | 3,700.6 – 5,908.5 | 1,199 Copper Arrows | 866.23 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Oak Bow | 0.043 | 0.043 – 0.047 | 0.037 – 0.053 | 0.6 | 4% / 92% | 165,172 | 4,027.1 | 3,245.4 – 5,182.1 | 1,199 Copper Arrows | 759.68 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Oak Bow | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 1.3 | 7% / 92% | 172,845 | 4,214.2 | 3,396.9 – 5,422.2 | 1,198 Copper Arrows | 785.28 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Oak Bow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.2 | 4% / 91% | 153,520 | 3,743.1 | 3,016.4 – 4,816.9 | 1,200 Copper Arrows | 795.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Oak Bow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.6 | 4% / 91% | 213,997 | 5,217.6 | 4,205 – 6,725.9 | 1,199 Copper Arrows | 974.23 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Oak Bow | 0.068 | 0.069 – 0.074 | 0.059 – 0.086 | 1 | 6% / 92% | 193,628 | 4,721 | 3,804.6 – 6,074.6 | 1,199 Copper Arrows | 876.13 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Oak Bow | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 0.6 | 3% / 9% | 192,170 | 4,685.4 | 3,776.1 – 6,060.8 | 1,199 Copper Arrows | 930.94 | Towering Divide |
| Blue Dragon | 65 | Accurate | Oak Bow | 0.036 | 0.036 – 0.038 | 0.03 – 0.042 | 0.4 | 3% / 93% | 212,230 | 5,174.5 | 4,170.1 – 6,658.8 | 1,200 Copper Arrows | 933.57 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Oak Bow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.4 | 3% / 93% | 219,136 | 5,342.9 | 4,305.9 – 6,875.4 | 1,200 Copper Arrows | 943.13 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Oak Bow | 0 | 0 – 0.053 | 0 – 0.07 | — | 6% / 93% |  |  | 3,897.7 – 6,213.4 | 0 Copper Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Oak Bow | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.4 | 3% / 93% | 206,495 | 5,034.7 | 4,057.4 – 6,478.8 | 1,200 Copper Arrows | 924.92 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Oak Bow | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.5 | 4% / 92% | 219,049 | 5,340.8 | 4,304.2 – 6,872.6 | 1,199 Copper Arrows | 894.77 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Oak Bow | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.2 | 2% / 91% | 195,045 | 4,755.5 | 3,832.3 – 6,119.8 | 1,200 Copper Arrows | 815.24 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Oak Bow | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 0.7 | 6% / 92% | 166,711 | 4,064.7 | 3,275.9 – 5,230.4 | 1,199 Copper Arrows | 777.89 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Oak Bow | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.2 | 2% / 91% | 235,328 | 5,737.7 | 4,623.8 – 7,383.7 | 1,200 Copper Arrows | 1,008.84 | Desert Plains |
| Sea Drake | 70 | Accurate | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 91% | 216,302 | 5,273.8 | 4,249.8 – 6,804.9 | 1,200 Copper Arrows | 927.28 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Oak Bow | 0 | 0 – 0.059 | 0 – 0.077 | — | 8% / 91% |  |  | 3,559.5 – 5,674.4 | 0 Copper Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Oak Bow | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.3 | 3% / 91% | 199,568 | 4,865.8 | 3,921.2 – 6,266 | 1,200 Copper Arrows | 881.39 | Glowing Depths |
| Glowsquid | 72 | Accurate | Oak Bow | 0.055 | 0.053 – 0.057 | 0.044 – 0.063 | 0.6 | 5% / 92% | 180,628 | 4,404 | 3,549.3 – 5,667.1 | 1,199 Copper Arrows | 837.62 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Oak Bow | 0.046 | 0.045 – 0.048 | 0.037 – 0.054 | 0.5 | 6% / 91% | 210,988 | 5,144.2 | 4,145.8 – 6,624.6 | 1,200 Copper Arrows | 920.74 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Oak Bow | 0.051 | 0.049 – 0.052 | 0.041 – 0.059 | 0.5 | 5% / 92% | 181,971 | 4,436.7 | 3,575.6 – 5,709.3 | 1,199 Copper Arrows | 840.39 | Glowing Depths |
| Sand Drake | 73 | Accurate | Oak Bow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.2 | 2% / 92% | 268,524 | 6,547 | 5,276 – 8,425.3 | 1,200 Copper Arrows | 1,052.66 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Oak Bow | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.3 | 5% / 92% | 185,081 | 4,512.6 | 3,636.6 – 5,807.1 | 1,200 Copper Arrows | 846.03 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Oak Bow | 0 | 0 – 0.033 | 0 – 0.044 | — | 7% / 92% |  |  | 3,157.9 – 5,035.8 | 0 Copper Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Oak Bow | 0.041 | 0.04 – 0.042 | 0.033 – 0.048 | 0.4 | 4% / 93% | 219,021 | 5,340.1 | 4,303.5 – 6,871.9 | 1,200 Copper Arrows | 896.35 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Oak Bow | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.1 | 4% / 93% | 188,267 | 4,590.2 | 3,699 – 5,899.1 | 1,200 Copper Arrows | 855.35 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Oak Bow | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.1 | 3% / 93% | 244,823 | 5,969.2 | 4,810.3 – 7,663.2 | 1,200 Copper Arrows | 979.53 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Oak Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.6 | 5% / 93% | 251,897 | 6,141.6 | 4,949.8 – 7,884.5 | 1,199 Copper Arrows | 1,075.64 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Oak Bow | 0.035 | 0.035 – 0.037 | 0.03 – 0.042 | 0.3 | 4% / 93% | 240,708 | 5,868.8 | 4,729.5 – 7,552.4 | 1,200 Copper Arrows | 921.51 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Oak Bow | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.4 | 5% / 93% | 322,646 | 7,866.6 | 6,339.6 – 10,123.2 | 1,200 Copper Arrows | 1,113.47 | Windy Plains |
| Baby Wurm | 79 | Accurate | Oak Bow | 0 | 0 – 0.032 | 0 – 0.041 | — | 7% / 92% |  |  | 5,353 – 8,536.4 | 0 Copper Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Oak Bow | 0.04 | 0.04 – 0.042 | 0.034 – 0.048 | 0.4 | 4% / 93% | 217,715 | 5,308.2 | 4,277.7 – 6,830.9 | 1,200 Copper Arrows | 894.41 | Dreary Barrens |
| Nightwing | 79 | Accurate | Oak Bow | 0 | 0 – 0.036 | 0 – 0.047 | — | 5% / 93% |  |  | 4,137 – 6,596.2 | 0 Copper Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.3 | 4% / 92% | 213,727 | 5,211 | 4,199.4 – 6,705.9 | 1,200 Copper Arrows | 883.07 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Oak Bow | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.2 | 4% / 93% | 276,012 | 6,729.6 | 5,423.1 – 8,660.3 | 1,200 Copper Arrows | 981.72 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Oak Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 93% | 257,967 | 6,289.6 | 5,068.4 – 8,064.2 | 1,200 Copper Arrows | 917.54 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 94% | 301,546 | 7,352.1 | 5,924.6 – 9,375.6 | 1,200 Copper Arrows | 1,070.72 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Oak Bow | 0 | 0 – 0.039 | 0 – 0.051 | — | 5% / 93% |  |  | 5,203.2 – 8,296.3 | 0 Copper Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Oak Bow | 0.03 | 0.029 – 0.031 | 0.025 – 0.035 | 0.2 | 4% / 93% | 269,862 | 6,579.6 | 5,302.2 – 8,463.9 | 1,200 Copper Arrows | 950.16 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Oak Bow | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.2 | 4% / 93% | 313,045 | 7,632.5 | 6,150.7 – 9,779.4 | 1,200 Copper Arrows | 1,146.47 | Windy Plains |
| Elder Vampire | 82 | Accurate | Oak Bow | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.2 | 3% / 92% | 322,701 | 7,867.9 | 6,340.4 – 10,125.2 | 1,200 Copper Arrows | 1,104.52 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Oak Bow | 0 | 0 – 0.034 | 0 – 0.045 | — | 6% / 92% |  |  | 4,469.4 – 7,126.9 | 0 Copper Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Oak Bow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 4% / 92% | 283,202 | 6,904.9 | 5,564.3 – 8,885.9 | 1,200 Copper Arrows | 928.05 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Oak Bow | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 92% |  |  | 5,429.7 – 8,659.2 | 0 Copper Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Oak Bow | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.1 | 3% / 93% | 293,100 | 7,146.2 | 5,758.7 – 9,157.6 | 1,200 Copper Arrows | 971.23 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Oak Bow | 0.034 | 0.034 – 0.037 | 0.029 – 0.041 | 0.3 | 4% / 93% | 271,715 | 6,624.8 | 5,338.7 – 8,525.3 | 1,200 Copper Arrows | 950.28 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Oak Bow | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 0.2 | 5% / 93% | 351,988 | 8,582 | 6,916 – 11,031.8 | 1,200 Copper Arrows | 1,137.27 | Windy Plains |
| Black Dragon | 85 | Accurate | Oak Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 93% | 292,622 | 7,134.6 | 5,749.3 – 9,131 | 1,200 Copper Arrows | 945.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Oak Bow | 0.019 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 93% | 352,004 | 8,582.4 | 6,916.1 – 10,988.4 | 1,200 Copper Arrows | 1,179.59 | Windy Plains |
| Blood Imp | 86 | Accurate | Oak Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 92% | 276,122 | 6,732.3 | 5,425.1 – 8,663.9 | 1,200 Copper Arrows | 1,066.71 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Oak Bow | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.1 | 3% / 93% | 294,486 | 7,180 | 5,786 – 9,221 | 1,200 Copper Arrows | 944.11 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Oak Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 92% | 291,794 | 7,114.4 | 5,733.1 – 9,155.6 | 1,200 Copper Arrows | 935.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 92% | 310,983 | 7,582.2 | 6,110 – 9,757.8 | 1,200 Copper Arrows | 1,033.79 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Oak Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 93% | 299,822 | 7,310.1 | 5,890.8 – 9,348.1 | 1,200 Copper Arrows | 950.9 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 2% / 92% | 316,285 | 7,711.5 | 6,214.2 – 9,924.1 | 1,200 Copper Arrows | 1,007.75 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 92% | 333,647 | 8,134.8 | 6,555.3 – 10,468.9 | 1,200 Copper Arrows | 1,046.92 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 320,814 | 7,821.9 | 6,303.2 – 10,001.9 | 1,200 Copper Arrows | 1,020.61 | Bloodlands |
| Blood Summoner | 90 | Accurate | Oak Bow | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.1 | 3% / 93% | 322,288 | 7,857.9 | 6,332.2 – 10,079.1 | 1,200 Copper Arrows | 1,019.02 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Oak Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.1 | 2% / 93% | 310,232 | 7,563.9 | 6,095.3 – 9,691.5 | 1,200 Copper Arrows | 955.99 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0 | 2% / 94% | 290,047 | 7,071.8 | 5,698.6 – 9,019.5 | 1,200 Copper Arrows | 921.31 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Oak Bow | 0.025 | 0.025 – 0.026 | 0.021 – 0.03 | 0.1 | 4% / 93% | 323,282 | 7,882.1 | 6,351.8 – 10,130.8 | 1,200 Copper Arrows | 988.81 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Oak Bow | 0.01 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 92% | 346,062 | 8,437.5 | 6,799.2 – 10,858.5 | 1,200 Copper Arrows | 1,055.35 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Oak Bow | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.1 | 3% / 93% | 282,878 | 6,897 | 5,557.8 – 8,820.7 | 1,200 Copper Arrows | 965.04 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 92% | 349,176 | 8,513.5 | 6,860.4 – 10,956.2 | 1,200 Copper Arrows | 1,058.58 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 94% | 414,451 | 10,105 | 8,142.9 – 12,912.5 | 1,200 Copper Arrows | 1,179.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Oak Bow | 0 | 0 – 0.023 | 0 – 0.03 | — | 5% / 93% |  |  | 5,022 – 8,009.1 | 0 Copper Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Oak Bow | 0 | 0 – 0.015 | 0 – 0.02 | — | 3% / 92% |  |  | 5,514.6 – 8,794.4 | 0 Copper Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0 | 2% / 94% | 278,370 | 6,787.1 | 5,469.2 – 8,669.8 | 1,200 Copper Arrows | 912.22 | Storm Valley |
| Storm Elemental | 92 | Accurate | Oak Bow | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 0.1 | 3% / 93% | 243,857 | 5,945.6 | 4,791.2 – 7,621.6 | 1,200 Copper Arrows | 928.53 | Storm Valley |
| Storm Fang | 92 | Accurate | Oak Bow | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 93% | 338,592 | 8,255.4 | 6,652.5 – 10,624 | 1,200 Copper Arrows | 1,123.77 | Storm Valley |
| Storm Lynx | 92 | Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 2% / 94% | 315,296 | 7,687.4 | 6,194.8 – 9,821.6 | 1,200 Copper Arrows | 1,048.12 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 2% / 94% | 370,310 | 9,028.7 | 7,275.7 – 11,536 | 1,200 Copper Arrows | 1,049.78 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Oak Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 92% | 300,071 | 7,316.2 | 5,895.7 – 9,415.3 | 1,200 Copper Arrows | 849.48 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Oak Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 1% / 92% | 302,053 | 7,364.5 | 5,934.6 – 9,477.6 | 1,200 Copper Arrows | 1,028.77 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Oak Bow | 0 | 0 – 0.022 | 0 – 0.029 | — | 4% / 93% |  |  | 5,322.2 – 8,487.1 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Oak Bow | 0 | 0 – 0.032 | 0 – 0.043 | — | 5% / 93% |  |  | 5,302.3 – 8,455 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Oak Bow | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 93% | 369,279 | 9,003.6 | 7,255.5 – 11,535.5 | 1,200 Copper Arrows | 1,046.86 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Oak Bow | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 92% | 272,305 | 6,639.2 | 5,350.1 – 8,544.2 | 1,200 Copper Arrows | 899.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Oak Bow | 0 | 0 – 0.028 | 0 – 0.037 | — | 6% / 92% |  |  | 5,275.1 – 8,411.9 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Oak Bow | 0 | 0 – 0.019 | 0 – 0.025 | — | 3% / 93% |  |  | 5,361.5 – 8,550 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Oak Bow | 0 | 0 – 0.031 | 0 – 0.041 | — | 5% / 93% |  |  | 4,287.4 – 6,836.8 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Oak Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 1% / 93% | 349,049 | 8,510.4 | 6,857.9 – 10,952.2 | 1,200 Copper Arrows | 1,061.32 | Drowned Abyss |
| Drowned One | 95 | Accurate | Oak Bow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 93% | 351,956 | 8,581.2 | 6,915.1 – 10,991.3 | 1,200 Copper Arrows | 1,070.16 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 94% | 282,380 | 6,884.9 | 5,548 – 8,793.3 | 1,200 Copper Arrows | 1,021.7 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Oak Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 93% | 306,237 | 7,466.5 | 6,016.8 – 9,560.9 | 1,200 Copper Arrows | 928.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Oak Bow | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0 | 2% / 94% | 185,228 | 4,516.1 | 3,639.2 – 5,768.3 | 1,200 Copper Arrows | 641.36 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Oak Bow | 0.494 | 0.481 – 0.549 | 0.399 – 0.746 | 317.4 | 78% / 26% | 1,174 | 28.6 | 22.2 – 39.1 | 812 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Oak Bow | 0.511 | 0.496 – 0.572 | 0.411 – 0.79 | 328.3 | 74% / 32% | 1,639 | 40 | 30.7 – 55 | 798 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Oak Bow | 0.55 | 0.533 – 0.621 | 0.435 – 0.86 | 353.6 | 77% / 29% | 1,573 | 38.4 | 29.2 – 52.9 | 767 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Oak Bow | 0.586 | 0.576 – 0.63 | 0.487 – 0.763 | 188.3 | 66% / 38% | 3,935 | 95.9 | 75.4 – 125.2 | 970 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Oak Bow | 0.662 | 0.651 – 0.711 | 0.547 – 0.853 | 212.7 | 67% / 5% | 3,804 | 92.8 | 73.1 – 121.1 | 940 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Oak Bow | 0.631 | 0.621 – 0.671 | 0.527 – 0.78 | 162.4 | 65% / 45% | 4,433 | 108.1 | 84.6 – 140.6 | 1,001 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Oak Bow | 0.705 | 0.693 – 0.749 | 0.588 – 0.875 | 151 | 58% / 58% | 8,443 | 205.8 | 162.2 – 267.2 | 1,015 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Oak Bow | 0.327 | 0.323 – 0.346 | 0.27 – 0.398 | 84 | 31% / 64% | 14,386 | 350.8 | 279 – 455.9 | 1,097 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Oak Bow | 0.518 | 0.51 – 0.543 | 0.426 – 0.615 | 95.1 | 48% / 58% | 8,192 | 199.7 | 158.3 – 257.3 | 1,084 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Oak Bow | 0.361 | 0.358 – 0.382 | 0.299 – 0.439 | 77.5 | 3% / 76% | 20,161 | 491.6 | 392.4 – 641.7 | 1,105 Copper Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Oak Bow | 0.252 | 0.248 – 0.263 | 0.207 – 0.294 | 20.2 | 31% / 71% | 15,721 | 383.3 | 310 – 502.5 | 1,175 Copper Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Oak Bow | 0.295 | 0.293 – 0.311 | 0.245 – 0.35 | 47.5 | 26% / 67% | 16,314 | 397.8 | 319.5 – 520.2 | 1,142 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Oak Bow | 0.4 | 0.396 – 0.423 | 0.332 – 0.489 | 73.5 | 32% / 75% | 22,114 | 539.2 | 431.5 – 702.8 | 1,110 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Oak Bow | 0.392 | 0.388 – 0.411 | 0.323 – 0.457 | 38.8 | 29% / 79% | 34,606 | 843.8 | 677.2 – 1,105.7 | 1,152 Copper Arrows | 133.31 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Oak Bow | 0.261 | 0.26 – 0.275 | 0.216 – 0.308 | 33.6 | 21% / 84% | 58,530 | 1,427 | 1,146.7 – 1,864.6 | 1,159 Copper Arrows | 299.58 | Slime Forest |
| Bee | 23 | Long-Range | Oak Bow | 0.157 | 0.154 – 0.164 | 0.128 – 0.183 | 14.4 | 12% / 84% | 91,786 | 2,237.9 | 1,809.4 – 2,920.8 | 1,182 Copper Arrows | 461.18 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Oak Bow | 0.29 | 0.287 – 0.304 | 0.239 – 0.339 | 24.9 | 25% / 77% | 31,348 | 764.3 | 615.6 – 999.8 | 1,170 Copper Arrows | 73.49 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Oak Bow | 0.161 | 0.16 – 0.169 | 0.134 – 0.189 | 20.7 | 15% / 8% | 56,219 | 1,370.7 | 1,108.1 – 1,796.4 | 1,175 Copper Arrows | 261.23 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Oak Bow | 0.15 | 0.147 – 0.156 | 0.122 – 0.174 | 6.4 | 18% / 85% | 53,574 | 1,306.2 | 1,054.2 – 1,705.1 | 1,192 Copper Arrows | 291.42 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Oak Bow | 0.092 | 0.091 – 0.096 | 0.075 – 0.108 | 6.2 | 8% / 86% | 104,338 | 2,543.9 | 2,052.9 – 3,316.5 | 1,192 Copper Arrows | 601.94 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Oak Bow | 0.207 | 0.205 – 0.216 | 0.169 – 0.242 | 14.8 | 15% / 85% | 58,036 | 1,415 | 1,144.2 – 1,846.6 | 1,182 Copper Arrows | 334.82 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Oak Bow | 0.201 | 0.2 – 0.211 | 0.166 – 0.235 | 18.5 | 15% / 85% | 71,540 | 1,744.3 | 1,411.6 – 2,274.1 | 1,177 Copper Arrows | 405.37 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Oak Bow | 0.09 | 0.089 – 0.095 | 0.074 – 0.106 | 9.7 | 7% / 87% | 70,695 | 1,723.6 | 1,392.1 – 2,244.4 | 1,188 Copper Arrows | 385.74 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Oak Bow | 0.144 | 0.142 – 0.15 | 0.117 – 0.168 | 8.1 | 12% / 88% | 122,362 | 2,983.4 | 2,408.6 – 3,886.9 | 1,190 Copper Arrows | 755.06 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Oak Bow | 0.103 | 0.102 – 0.108 | 0.084 – 0.12 | 5.5 | 9% / 89% | 84,425 | 2,058.4 | 1,660.8 – 2,674 | 1,193 Copper Arrows | 522.85 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Oak Bow | 0.159 | 0.158 – 0.167 | 0.131 – 0.187 | 14.6 | 13% / 87% | 72,859 | 1,776.4 | 1,436.3 – 2,313.2 | 1,182 Copper Arrows | 443.69 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Oak Bow | 0.096 | 0.095 – 0.101 | 0.078 – 0.112 | 5 | 9% / 84% | 64,939 | 1,583.3 | 1,277.3 – 2,065.1 | 1,194 Copper Arrows | 382.06 | Murkwoods |
| Treant | 36 | Long-Range | Oak Bow | 0 | 0 – 0.181 | 0 – 0.24 | — | 19% / 88% |  |  | 913.1 – 1,459.4 | 0 Copper Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Oak Bow | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 3.5 | 7% / 86% | 126,159 | 3,075.9 | 2,480.7 – 4,007 | 1,196 Copper Arrows | 780.79 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Oak Bow | 0.074 | 0.072 – 0.077 | 0.06 – 0.085 | 4.1 | 7% / 86% | 83,357 | 2,032.4 | 1,639.3 – 2,648.8 | 1,195 Copper Arrows | 514.8 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Oak Bow | 0.296 | 0.291 – 0.308 | 0.241 – 0.343 | 12.7 | 3% / 85% | 92,939 | 2,266 | 1,831.4 – 2,958.8 | 1,184 Copper Arrows | 545.89 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Oak Bow | 0.087 | 0.09 – 0.098 | 0.075 – 0.132 | 3.7 | 1% / 88% | 81,476 | 1,986.5 | 1,600.2 – 2,586.9 | 1,195 Copper Arrows | 503.57 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Oak Bow | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 2.9 | 7% / 9% | 122,195 | 2,979.3 | 2,402.4 – 3,845.3 | 1,196 Copper Arrows | 686.98 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Oak Bow | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 2.2 | 5% / 86% | 114,536 | 2,792.6 | 2,251.4 – 3,634.6 | 1,197 Copper Arrows | 687.4 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Oak Bow | 0.12 | 0.118 – 0.125 | 0.098 – 0.14 | 5.7 | 1% / 88% | 78,952 | 1,925 | 1,553.2 – 2,510.1 | 1,193 Copper Arrows | 489.19 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Oak Bow | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 3.6 | 6% / 89% | 85,747 | 2,090.7 | 1,686.1 – 2,696.6 | 1,196 Copper Arrows | 531.19 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Oak Bow | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 2.8 | 7% / 86% | 76,048 | 1,854.2 | 1,495.1 – 2,414.4 | 1,196 Copper Arrows | 467.14 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Oak Bow | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 2.8 | 6% / 9% | 93,482 | 2,279.2 | 1,837.9 – 2,942.2 | 1,197 Copper Arrows | 577.69 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Oak Bow | 0.113 | 0.111 – 0.118 | 0.092 – 0.131 | 4.4 | 1% / 89% | 153,164 | 3,734.4 | 3,012.3 – 4,828.5 | 1,195 Copper Arrows | 911.98 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Oak Bow | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.4 | 4% / 91% | 112,357 | 2,739.4 | 2,207.7 – 3,525.8 | 1,200 Copper Arrows | 657.59 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Oak Bow | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 1.8 | 8% / 91% | 125,039 | 3,048.7 | 2,457.7 – 3,939 | 1,198 Copper Arrows | 731.81 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Oak Bow | 0.057 | 0.056 – 0.059 | 0.047 – 0.067 | 2.6 | 6% / 87% | 107,585 | 2,623.1 | 2,115 – 3,415.2 | 1,197 Copper Arrows | 642.66 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Oak Bow | 0.097 | 0.095 – 0.101 | 0.079 – 0.113 | 3.5 | 9% / 9% | 135,229 | 3,297.1 | 2,659 – 4,253.5 | 1,196 Copper Arrows | 740.35 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Oak Bow | 0.05 | 0.052 – 0.056 | 0.043 – 0.071 | 2.6 | 6% / 9% | 143,914 | 3,508.9 | 2,827.3 – 4,530.3 | 1,197 Copper Arrows | 821.98 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Oak Bow | 0.093 | 0.092 – 0.097 | 0.076 – 0.108 | 3.4 | 8% / 89% | 87,102 | 2,123.7 | 1,712.7 – 2,739.8 | 1,196 Copper Arrows | 537.93 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Oak Bow | 0 | 0 – 0.077 | 0 – 0.101 | — | 1% / 87% |  |  | 1,273.1 – 2,076.2 | 0 Copper Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Oak Bow | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 2.3 | 7% / 9% | 86,690 | 2,113.6 | 1,704.1 – 2,729.6 | 1,197 Copper Arrows | 537.03 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Oak Bow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1.7 | 6% / 87% | 109,630 | 2,672.9 | 2,154.8 – 3,477.8 | 1,198 Copper Arrows | 602.69 | Silted Oasis |
| Sailfish | 48 | Long-Range | Oak Bow | 0.037 | 0.038 – 0.041 | 0.032 – 0.051 | 1.7 | 5% / 87% | 140,996 | 3,437.7 | 2,770.2 – 4,472.1 | 1,198 Copper Arrows | 802.17 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Oak Bow | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 1.3 | 4% / 91% | 136,472 | 3,327.4 | 2,682.1 – 4,281.2 | 1,198 Copper Arrows | 786.99 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Oak Bow | 0.041 | 0.042 – 0.046 | 0.035 – 0.055 | 1.4 | 6% / 88% | 101,042 | 2,463.6 | 1,985.3 – 3,204.4 | 1,198 Copper Arrows | 610.02 | Misty Thicket |
| Wolf | 50 | Long-Range | Oak Bow | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 1.6 | 5% / 88% | 104,836 | 2,556.1 | 2,060.5 – 3,325.5 | 1,198 Copper Arrows | 643.17 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Oak Bow | 0.038 | 0.039 – 0.043 | 0.033 – 0.052 | 1.5 | 5% / 88% | 160,831 | 3,921.3 | 3,160 – 5,100.8 | 1,198 Copper Arrows | 847.91 | Crescent Lake |
| Wyvern | 51 | Long-Range | Oak Bow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.9 | 6% / 88% | 115,517 | 2,816.5 | 2,270.1 – 3,662.7 | 1,199 Copper Arrows | 679.7 | Dragon's Pass |
| Harpy | 52 | Long-Range | Oak Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 1.7 | 6% / 91% | 144,684 | 3,527.6 | 2,843.7 – 4,551.9 | 1,198 Copper Arrows | 842.18 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 1.3 | 3% / 91% | 188,441 | 4,594.5 | 3,703.4 – 5,931.2 | 1,198 Copper Arrows | 972.65 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Oak Bow | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 1.2 | 5% / 88% | 117,226 | 2,858.2 | 2,303.8 – 3,717.7 | 1,198 Copper Arrows | 703.54 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Oak Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 1% / 88% | 151,730 | 3,699.4 | 2,981.3 – 4,808.9 | 1,200 Copper Arrows | 745.94 | Sea Cliffside |
| Culfish | 54 | Long-Range | Oak Bow | 0.057 | 0.059 – 0.064 | 0.049 – 0.081 | 2.1 | 7% / 9% | 156,197 | 3,808.3 | 3,068.6 – 4,919.2 | 1,197 Copper Arrows | 828.72 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Oak Bow | 0.079 | 0.078 – 0.083 | 0.065 – 0.092 | 5.1 | 7% / 91% | 183,637 | 4,477.3 | 3,612.2 – 5,767.4 | 1,194 Copper Arrows | 935.87 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Oak Bow | 0 | 0 – 0.088 | 0 – 0.116 | — | 11% / 9% |  |  | 1,834.3 – 2,928.1 | 0 Copper Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Oak Bow | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 1 | 4% / 88% | 149,656 | 3,648.8 | 2,941 – 4,745.2 | 1,199 Copper Arrows | 819.33 | Towering Divide |
| Green Dragon | 55 | Long-Range | Oak Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0.8 | 5% / 92% | 174,992 | 4,266.6 | 3,438.8 – 5,490.1 | 1,199 Copper Arrows | 862.12 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Oak Bow | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 1.9 | 8% / 9% | 107,419 | 2,619 | 2,111.4 – 3,383.5 | 1,198 Copper Arrows | 636.42 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Oak Bow | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.9 | 4% / 91% | 183,791 | 4,481.1 | 3,611.7 – 5,766 | 1,199 Copper Arrows | 897.87 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Oak Bow | 0.027 | 0.028 – 0.03 | 0.024 – 0.037 | 0.9 | 4% / 89% | 147,961 | 3,607.5 | 2,907.1 – 4,680.2 | 1,199 Copper Arrows | 755.65 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Oak Bow | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 1.1 | 6% / 92% | 164,587 | 4,012.9 | 3,234.5 – 5,163.3 | 1,199 Copper Arrows | 804.05 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Oak Bow | 0 | 0 – 0.038 | 0 – 0.05 | — | 6% / 9% |  |  | 3,395.2 – 5,457.4 | 0 Copper Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Oak Bow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.8 | 6% / 91% | 166,319 | 4,055.1 | 3,268.3 – 5,242.3 | 1,199 Copper Arrows | 769.68 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Oak Bow | 0.036 | 0.035 – 0.038 | 0.029 – 0.042 | 0.8 | 5% / 9% | 123,428 | 3,009.4 | 2,425.4 – 3,892 | 1,199 Copper Arrows | 681.34 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Oak Bow | 0 | 0 – 0.07 | 0 – 0.092 | — | 9% / 92% |  |  | 2,510 – 3,998.8 | 0 Copper Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Oak Bow | 0 | 0 – 0.038 | 0 – 0.05 | — | 6% / 89% |  |  | 2,920.9 – 4,695 | 0 Copper Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Oak Bow | 0 | 0 – 0.058 | 0 – 0.076 | — | 8% / 91% |  |  | 3,470.2 – 5,530.3 | 0 Copper Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Oak Bow | 0.023 | 0.023 – 0.025 | 0.02 – 0.029 | 0.5 | 4% / 9% | 185,226 | 4,516.1 | 3,639.4 – 5,842.1 | 1,199 Copper Arrows | 850.17 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Oak Bow | 0.051 | 0.052 – 0.056 | 0.044 – 0.065 | 1.1 | 7% / 91% | 187,326 | 4,567.3 | 3,680.8 – 5,880.5 | 1,199 Copper Arrows | 861.57 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Oak Bow | 0.026 | 0.026 – 0.028 | 0.022 – 0.032 | 0.5 | 4% / 92% | 164,473 | 4,010.1 | 3,231.6 – 5,160.3 | 1,199 Copper Arrows | 756.46 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Oak Bow | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 1.3 | 7% / 91% | 171,932 | 4,192 | 3,379 – 5,394.3 | 1,198 Copper Arrows | 781.13 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Oak Bow | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 3% / 91% | 152,669 | 3,722.3 | 2,999.6 – 4,800.1 | 1,200 Copper Arrows | 791.36 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Oak Bow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 3% / 9% | 212,649 | 5,184.7 | 4,178.4 – 6,707.4 | 1,200 Copper Arrows | 968.09 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Oak Bow | 0.04 | 0.041 – 0.044 | 0.035 – 0.051 | 0.8 | 5% / 91% | 192,681 | 4,697.9 | 3,785.9 – 6,045 | 1,199 Copper Arrows | 871.84 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Oak Bow | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.5 | 3% / 9% | 190,712 | 4,649.8 | 3,747.4 – 6,015.1 | 1,199 Copper Arrows | 923.88 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Oak Bow | 0.03 | 0.03 – 0.031 | 0.025 – 0.035 | 0.5 | 4% / 92% | 211,494 | 5,156.6 | 4,155.7 – 6,635.6 | 1,199 Copper Arrows | 930.34 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Oak Bow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.4 | 3% / 92% | 218,385 | 5,324.6 | 4,291 – 6,851.9 | 1,200 Copper Arrows | 939.9 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Oak Bow | 0 | 0 – 0.044 | 0 – 0.057 | — | 7% / 92% |  |  | 3,884.5 – 6,192 | 0 Copper Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Oak Bow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.3 | 3% / 92% | 205,814 | 5,018.1 | 4,044 – 6,457.5 | 1,200 Copper Arrows | 921.87 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Oak Bow | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.6 | 5% / 92% | 218,186 | 5,319.7 | 4,287.4 – 6,845.4 | 1,199 Copper Arrows | 891.24 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Oak Bow | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 2% / 91% | 193,846 | 4,726.3 | 3,808.7 – 6,115.4 | 1,200 Copper Arrows | 810.23 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Oak Bow | 0.036 | 0.035 – 0.037 | 0.029 – 0.041 | 0.6 | 5% / 92% | 165,994 | 4,047.2 | 3,261.8 – 5,208 | 1,199 Copper Arrows | 774.54 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Oak Bow | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.2 | 2% / 91% | 233,945 | 5,703.9 | 4,596.6 – 7,371.3 | 1,200 Copper Arrows | 1,002.91 | Desert Plains |
| Sea Drake | 70 | Long-Range | Oak Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 9% | 214,872 | 5,238.9 | 4,221.7 – 6,779.6 | 1,200 Copper Arrows | 921.15 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Oak Bow | 0 | 0 – 0.032 | 0 – 0.042 | — | 6% / 91% |  |  | 3,539.6 – 5,643.1 | 0 Copper Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Oak Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 3% / 9% | 198,315 | 4,835.2 | 3,896.6 – 6,256.2 | 1,200 Copper Arrows | 875.86 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Oak Bow | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.5 | 4% / 92% | 179,882 | 4,385.8 | 3,534.6 – 5,643.8 | 1,199 Copper Arrows | 834.17 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Oak Bow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.3 | 4% / 9% | 209,685 | 5,112.4 | 4,120 – 6,614.4 | 1,200 Copper Arrows | 915.05 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Oak Bow | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 0.4 | 4% / 92% | 181,239 | 4,418.9 | 3,561.2 – 5,686.5 | 1,200 Copper Arrows | 837.01 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 2% / 91% | 267,112 | 6,512.6 | 5,248.2 – 8,381 | 1,200 Copper Arrows | 1,047.12 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Oak Bow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.3 | 4% / 92% | 184,351 | 4,494.8 | 3,622.2 – 5,784.2 | 1,200 Copper Arrows | 842.7 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.023 | — | 5% / 92% |  |  | 3,143.5 – 5,013 | 0 Copper Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.4 | 4% / 92% | 218,266 | 5,321.6 | 4,288.7 – 6,848.2 | 1,200 Copper Arrows | 893.26 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Oak Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 3% / 93% | 187,738 | 4,577.3 | 3,688.6 – 5,890.7 | 1,200 Copper Arrows | 852.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Oak Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.2 | 3% / 93% | 244,166 | 5,953.1 | 4,797.4 – 7,661.1 | 1,200 Copper Arrows | 976.9 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Oak Bow | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.6 | 5% / 93% | 251,241 | 6,125.6 | 4,936.8 – 7,882.6 | 1,199 Copper Arrows | 1,072.84 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Oak Bow | 0.024 | 0.024 – 0.026 | 0.021 – 0.029 | 0.3 | 4% / 92% | 239,919 | 5,849.6 | 4,714 – 7,527.6 | 1,200 Copper Arrows | 918.49 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.3 | 5% / 92% | 321,625 | 7,841.7 | 6,319.5 – 10,091.2 | 1,200 Copper Arrows | 1,109.95 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Oak Bow | 0 | 0 – 0.017 | 0 – 0.022 | — | 5% / 91% |  |  | 5,327.2 – 8,495.4 | 0 Copper Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.4 | 4% / 92% | 216,946 | 5,289.5 | 4,262.6 – 6,806.8 | 1,200 Copper Arrows | 891.25 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Oak Bow | 0 | 0 – 0.022 | 0 – 0.029 | — | 4% / 93% |  |  | 4,125.4 – 6,577.9 | 0 Copper Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Oak Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 3% / 91% | 212,630 | 5,184.2 | 4,177.8 – 6,671.5 | 1,200 Copper Arrows | 878.54 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Oak Bow | 0.019 | 0.018 – 0.02 | 0.015 – 0.022 | 0.2 | 4% / 93% | 275,169 | 6,709 | 5,406.5 – 8,633.9 | 1,200 Copper Arrows | 978.72 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 257,339 | 6,274.3 | 5,056.1 – 8,064.3 | 1,200 Copper Arrows | 915.3 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Oak Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 301,069 | 7,340.5 | 5,915.3 – 9,375.6 | 1,200 Copper Arrows | 1,069.03 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Oak Bow | 0 | 0 – 0.025 | 0 – 0.033 | — | 5% / 93% |  |  | 5,188.9 – 8,273.5 | 0 Copper Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Oak Bow | 0.02 | 0.02 – 0.022 | 0.017 – 0.024 | 0.2 | 4% / 93% | 269,059 | 6,560.1 | 5,286.4 – 8,442.1 | 1,200 Copper Arrows | 947.33 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Oak Bow | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.5 | 9% / 93% | 312,225 | 7,612.5 | 6,135 – 9,777 | 1,199 Copper Arrows | 1,143.47 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 91% | 321,116 | 7,829.3 | 6,309.2 – 10,075.6 | 1,200 Copper Arrows | 1,099.09 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 92% |  |  | 4,449.1 – 7,094.8 | 0 Copper Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Oak Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 92% | 281,931 | 6,873.9 | 5,539.3 – 8,846.1 | 1,200 Copper Arrows | 923.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Oak Bow | 0 | 0 – 0.008 | 0 – 0.011 | — | 2% / 92% |  |  | 5,409.2 – 8,626.6 | 0 Copper Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Oak Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 3% / 93% | 292,407 | 7,129.3 | 5,745.1 – 9,157.6 | 1,200 Copper Arrows | 968.93 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Oak Bow | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.3 | 3% / 92% | 270,841 | 6,603.5 | 5,321.5 – 8,497.9 | 1,200 Copper Arrows | 947.22 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Oak Bow | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.2 | 5% / 93% | 350,981 | 8,557.5 | 6,896.2 – 11,012.5 | 1,200 Copper Arrows | 1,134.02 | Windy Plains |
| Black Dragon | 85 | Long-Range | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 3% / 93% | 291,985 | 7,119 | 5,736.8 – 9,130.9 | 1,200 Copper Arrows | 943.4 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 93% | 351,228 | 8,563.5 | 6,900.8 – 10,988.5 | 1,200 Copper Arrows | 1,176.99 | Windy Plains |
| Blood Imp | 86 | Long-Range | Oak Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 275,013 | 6,705.2 | 5,403.3 – 8,629.1 | 1,200 Copper Arrows | 1,062.43 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Oak Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 3% / 93% | 293,695 | 7,160.7 | 5,770.4 – 9,215.2 | 1,200 Copper Arrows | 941.57 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Oak Bow | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 92% | 290,577 | 7,084.7 | 5,709.1 – 9,117.5 | 1,200 Copper Arrows | 931.58 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Oak Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 92% | 309,708 | 7,551.2 | 6,085 – 9,717.8 | 1,200 Copper Arrows | 1,029.55 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Oak Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 299,209 | 7,295.2 | 5,878.7 – 9,348 | 1,200 Copper Arrows | 948.95 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Oak Bow | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 92% | 315,022 | 7,680.7 | 6,189.4 – 9,884.5 | 1,200 Copper Arrows | 1,003.72 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Oak Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 92% | 332,124 | 8,097.7 | 6,525.4 – 10,421.1 | 1,200 Copper Arrows | 1,042.14 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Oak Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 320,170 | 7,806.2 | 6,290.5 – 10,002 | 1,200 Copper Arrows | 1,018.55 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Oak Bow | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 93% | 321,483 | 7,838.2 | 6,316.4 – 10,079.3 | 1,200 Copper Arrows | 1,016.47 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Oak Bow | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 93% | 309,508 | 7,546.3 | 6,081.1 – 9,691.6 | 1,200 Copper Arrows | 953.76 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Oak Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0 | 2% / 94% | 289,580 | 7,060.4 | 5,689.5 – 9,019.5 | 1,200 Copper Arrows | 919.82 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Oak Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.1 | 4% / 93% | 322,363 | 7,859.7 | 6,333.8 – 10,114.7 | 1,200 Copper Arrows | 986 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Oak Bow | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 92% | 344,534 | 8,400.3 | 6,769.2 – 10,810.5 | 1,200 Copper Arrows | 1,050.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0 | 2% / 93% | 282,301 | 6,882.9 | 5,546.5 – 8,820.8 | 1,200 Copper Arrows | 963.08 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Oak Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 347,725 | 8,478.1 | 6,831.9 – 10,910.6 | 1,200 Copper Arrows | 1,054.18 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Oak Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 93% | 413,663 | 10,085.7 | 8,127.4 – 12,912.6 | 1,200 Copper Arrows | 1,177.57 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Oak Bow | 0 | 0 – 0.012 | 0 – 0.016 | — | 4% / 92% |  |  | 5,005.9 – 7,983.4 | 0 Copper Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Oak Bow | 0 | 0 – 0.008 | 0 – 0.01 | — | 2% / 92% |  |  | 5,493.7 – 8,761.2 | 0 Copper Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Oak Bow | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0 | 2% / 93% | 277,852 | 6,774.5 | 5,459.1 – 8,669.8 | 1,200 Copper Arrows | 910.52 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Oak Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 3% / 93% | 243,267 | 5,931.2 | 4,779.7 – 7,621.7 | 1,200 Copper Arrows | 926.29 | Storm Valley |
| Storm Fang | 92 | Long-Range | Oak Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 337,373 | 8,225.7 | 6,628.5 – 10,585.8 | 1,200 Copper Arrows | 1,119.72 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Oak Bow | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 93% | 314,697 | 7,672.8 | 6,183.1 – 9,821.5 | 1,200 Copper Arrows | 1,046.13 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Oak Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 369,611 | 9,011.7 | 7,261.9 – 11,536 | 1,200 Copper Arrows | 1,047.8 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 298,966 | 7,289.2 | 5,874 – 9,380.7 | 1,200 Copper Arrows | 846.36 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Oak Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 92% | 300,919 | 7,336.9 | 5,912.3 – 9,442 | 1,200 Copper Arrows | 1,024.91 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 93% |  |  | 5,310.8 – 8,468.8 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Oak Bow | 0 | 0 – 0.023 | 0 – 0.03 | — | 5% / 93% |  |  | 5,288 – 8,432.2 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Oak Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.1 | 3% / 93% | 368,418 | 8,982.6 | 7,238.6 – 11,535.5 | 1,200 Copper Arrows | 1,044.42 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 2% / 92% | 271,285 | 6,614.3 | 5,330.1 – 8,512.2 | 1,200 Copper Arrows | 896.08 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Oak Bow | 0 | 0 – 0.015 | 0 – 0.02 | — | 5% / 92% |  |  | 5,253.5 – 8,377.7 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Oak Bow | 0 | 0 – 0.011 | 0 – 0.015 | — | 3% / 93% |  |  | 5,350.2 – 8,532.1 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Oak Bow | 0 | 0 – 0.022 | 0 – 0.029 | — | 5% / 93% |  |  | 4,276.1 – 6,818.8 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Oak Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 92% | 347,782 | 8,479.5 | 6,833 – 10,912.5 | 1,200 Copper Arrows | 1,057.47 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Oak Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 351,157 | 8,561.7 | 6,899.4 – 10,991.5 | 1,200 Copper Arrows | 1,067.73 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Oak Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 281,864 | 6,872.3 | 5,537.9 – 8,793.4 | 1,200 Copper Arrows | 1,019.83 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Oak Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 305,553 | 7,449.9 | 6,003.4 – 9,561 | 1,200 Copper Arrows | 926.33 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0 | 2% / 93% | 184,887 | 4,507.8 | 3,632.5 – 5,768.3 | 1,200 Copper Arrows | 640.18 | Kraken's Domain (dungeon) |

### Mốc 20

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Willow Bow | 0.865 | 0.844 – 0.979 | 0.672 – 1.47 | 389.4 | 85% / 13% | 167 | 2.2 | 1.7 – 3 | 724 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Willow Bow | 0.885 | 0.865 – 1.006 | 0.688 – 1.568 | 398.5 | 83% / 15% | 152 | 2 | 1.5 – 2.8 | 713 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Willow Bow | 0.908 | 0.884 – 1.032 | 0.7 – 1.683 | 408.5 | 84% / 13% | 73 | 0.9 | 0.7 – 1.3 | 700 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Willow Bow | 1.205 | 1.178 – 1.321 | 0.978 – 1.673 | 271.2 | 79% / 2% | 685 | 8.9 | 7 – 11.8 | 868 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Willow Bow | 1.287 | 1.26 – 1.422 | 1.038 – 1.792 | 289.6 | 78% / 23% | 446 | 5.8 | 4.5 – 7.8 | 846 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Willow Bow | 1.309 | 1.287 – 1.416 | 1.077 – 1.74 | 235.7 | 78% / 25% | 1,053 | 13.8 | 10.7 – 18.1 | 912 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Willow Bow | 1.526 | 1.501 – 1.645 | 1.255 – 1.998 | 228.9 | 73% / 26% | 1,203 | 15.7 | 12.3 – 20.6 | 920 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Willow Bow | 0.935 | 0.922 – 1.006 | 0.78 – 1.238 | 168.4 | 52% / 36% | 4,265 | 55.7 | 43.4 – 72.5 | 994 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Willow Bow | 1.353 | 1.33 – 1.44 | 1.13 – 1.672 | 173.9 | 7% / 34% | 2,465 | 32.2 | 25.2 – 42 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Willow Bow | 1.051 | 1.037 – 1.127 | 0.879 – 1.388 | 157.7 | 52% / 55% | 7,234 | 94.4 | 74.1 – 122.7 | 1,007 Iron Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Willow Bow | 1.138 | 1.123 – 1.186 | 0.946 – 1.327 | 64 | 59% / 52% | 6,830 | 89.2 | 71.7 – 115.8 | 1,122 Iron Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Willow Bow | 0.953 | 0.944 – 1.007 | 0.791 – 1.169 | 107.3 | 45% / 41% | 5,881 | 76.8 | 60.6 – 99 | 1,069 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Willow Bow | 1.258 | 1.239 – 1.344 | 1.05 – 1.589 | 161.7 | 55% / 48% | 6,646 | 86.8 | 67.9 – 112.8 | 1,002 Iron Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Willow Bow | 1.232 | 1.214 – 1.295 | 1.017 – 1.47 | 85.3 | 46% / 59% | 14,726 | 192.2 | 152.8 – 249.6 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Willow Bow | 0.734 | 0.727 – 0.776 | 0.609 – 0.879 | 66.1 | 3% / 73% | 32,765 | 427.7 | 343.7 – 555.8 | 1,119 Iron Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Willow Bow | 0.553 | 0.55 – 0.585 | 0.458 – 0.661 | 35.5 | 21% / 72% | 51,516 | 672.4 | 540 – 882.5 | 1,156 Iron Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Willow Bow | 1.185 | 1.17 – 1.242 | 0.983 – 1.388 | 71.1 | 5% / 62% | 17,004 | 221.9 | 177.9 – 289 | 1,113 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Willow Bow | 0.681 | 0.675 – 0.722 | 0.567 – 0.815 | 61.3 | 31% / 66% | 33,118 | 432.3 | 347.6 – 560.8 | 1,125 Iron Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Willow Bow | 0.634 | 0.625 – 0.661 | 0.518 – 0.738 | 19 | 3% / 72% | 29,260 | 381.9 | 309.1 – 500.9 | 1,177 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Willow Bow | 0.376 | 0.373 – 0.394 | 0.309 – 0.441 | 17.8 | 14% / 77% | 65,538 | 855.5 | 692.2 – 1,122.6 | 1,178 Iron Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Willow Bow | 0.782 | 0.779 – 0.826 | 0.648 – 0.933 | 39.1 | 28% / 72% | 32,240 | 420.8 | 337.8 – 551.4 | 1,152 Iron Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Willow Bow | 0.778 | 0.771 – 0.818 | 0.645 – 0.921 | 50 | 28% / 72% | 39,420 | 514.5 | 413.4 – 671.5 | 1,139 Iron Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Willow Bow | 0.352 | 0.351 – 0.373 | 0.292 – 0.423 | 26.4 | 14% / 79% | 46,486 | 606.8 | 488.5 – 793.2 | 1,168 Iron Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Willow Bow | 0.441 | 0.435 – 0.461 | 0.362 – 0.515 | 17.2 | 17% / 82% | 83,539 | 1,090.4 | 882.2 – 1,424.5 | 1,179 Iron Arrows | 31.82 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Willow Bow | 0.399 | 0.394 – 0.417 | 0.327 – 0.466 | 14.9 | 15% / 82% | 58,613 | 765.1 | 618.6 – 999.3 | 1,182 Iron Arrows | 37.51 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Willow Bow | 0.63 | 0.626 – 0.665 | 0.522 – 0.748 | 40.5 | 23% / 76% | 45,267 | 590.9 | 474.3 – 773.7 | 1,150 Iron Arrows | 4.61 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Willow Bow | 0.469 | 0.462 – 0.489 | 0.384 – 0.545 | 16.9 | 2% / 75% | 45,271 | 590.9 | 478 – 775.7 | 1,179 Iron Arrows | 4.31 | Murkwoods |
| Treant | 36 | Accurate | Willow Bow | 0 | 0 – 0.578 | 0 – 0.761 | — | 27% / 82% |  |  | 341.1 – 561.4 | 0 Iron Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Willow Bow | 0.361 | 0.356 – 0.376 | 0.294 – 0.421 | 12 | 15% / 77% | 90,635 | 1,183 | 956 – 1,550.2 | 1,185 Iron Arrows | 114.28 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Willow Bow | 0.284 | 0.281 – 0.298 | 0.233 – 0.333 | 11.1 | 12% / 76% | 60,032 | 783.6 | 633.3 – 1,026.1 | 1,186 Iron Arrows | 87.16 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Willow Bow | 1.067 | 1.053 – 1.107 | 0.875 – 1.237 | 32 | 48% / 76% | 65,738 | 858.1 | 689.8 – 1,125.2 | 1,161 Iron Arrows | 151.25 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Willow Bow | 0.318 | 0.329 – 0.363 | 0.273 – 0.57 | 9.5 | 2% / 79% | 54,888 | 716.4 | 578.5 – 936.2 | 1,188 Iron Arrows | 26.58 | Misty Thicket |
| Siltspinner | 42 | Accurate | Willow Bow | 0.315 | 0.31 – 0.329 | 0.258 – 0.367 | 8.8 | 13% / 84% | 89,855 | 1,172.9 | 947.1 – 1,531.5 | 1,189 Iron Arrows | 227.86 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Willow Bow | 0.212 | 0.21 – 0.222 | 0.173 – 0.247 | 6.4 | 9% / 79% | 84,877 | 1,107.9 | 894.1 – 1,448.9 | 1,192 Iron Arrows | 177.73 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Willow Bow | 0.513 | 0.506 – 0.537 | 0.422 – 0.599 | 17.1 | 19% / 8% | 53,198 | 694.4 | 561.8 – 911.5 | 1,179 Iron Arrows | 36.35 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Willow Bow | 0.315 | 0.31 – 0.329 | 0.257 – 0.367 | 10.9 | 12% / 84% | 62,629 | 817.5 | 660.6 – 1,067.6 | 1,187 Iron Arrows | 51.96 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Willow Bow | 0.357 | 0.351 – 0.372 | 0.291 – 0.414 | 10 | 16% / 78% | 56,143 | 732.8 | 591.9 – 959 | 1,188 Iron Arrows | 35.93 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Willow Bow | 0.286 | 0.282 – 0.299 | 0.233 – 0.333 | 8.6 | 11% / 84% | 69,133 | 902.4 | 728.6 – 1,178.3 | 1,190 Iron Arrows | 89.55 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Willow Bow | 0.423 | 0.418 – 0.441 | 0.346 – 0.494 | 11.5 | 16% / 82% | 107,072 | 1,397.6 | 1,129.5 – 1,825.4 | 1,186 Iron Arrows | 207.4 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Willow Bow | 0.135 | 0.132 – 0.14 | 0.11 – 0.157 | 1.5 | 8% / 87% | 85,581 | 1,117.1 | 900.5 – 1,453.2 | 1,198 Iron Arrows | 194.57 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Willow Bow | 0.249 | 0.245 – 0.259 | 0.202 – 0.289 | 4.2 | 1% / 86% | 95,082 | 1,241.1 | 1,001.1 – 1,617.6 | 1,195 Iron Arrows | 217.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Willow Bow | 0.236 | 0.233 – 0.246 | 0.192 – 0.274 | 7.6 | 1% / 79% | 80,854 | 1,055.4 | 851.9 – 1,379.8 | 1,191 Iron Arrows | 178.51 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Willow Bow | 0.318 | 0.314 – 0.332 | 0.259 – 0.369 | 8 | 13% / 85% | 102,017 | 1,331.6 | 1,075 – 1,735 | 1,190 Iron Arrows | 271.93 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Willow Bow | 0.187 | 0.194 – 0.214 | 0.161 – 0.309 | 6.7 | 11% / 85% | 107,921 | 1,408.7 | 1,136 – 1,836.9 | 1,192 Iron Arrows | 266.89 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Willow Bow | 0.41 | 0.404 – 0.427 | 0.334 – 0.476 | 10.5 | 15% / 82% | 61,079 | 797.2 | 644.1 – 1,041.6 | 1,187 Iron Arrows | 70.71 | Toxic Bog |
| Oak Treant | 46 | Accurate | Willow Bow | 0 | 0 – 0.307 | 0 – 0.408 | — | 16% / 79% |  |  | 511.6 – 847.5 | 0 Iron Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Willow Bow | 0.285 | 0.281 – 0.297 | 0.232 – 0.331 | 6.8 | 12% / 85% | 65,518 | 855.2 | 690.2 – 1,115.8 | 1,192 Iron Arrows | 62.22 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Willow Bow | 0.21 | 0.207 – 0.219 | 0.171 – 0.244 | 5 | 1% / 79% | 83,173 | 1,085.6 | 875.9 – 1,420.3 | 1,194 Iron Arrows | 225.37 | Silted Oasis |
| Sailfish | 48 | Accurate | Willow Bow | 0.136 | 0.141 – 0.155 | 0.118 – 0.217 | 4.4 | 9% / 8% | 108,227 | 1,412.7 | 1,137.9 – 1,848 | 1,195 Iron Arrows | 280.83 | Crescent Lake |
| Plaguewing | 50 | Accurate | Willow Bow | 0.194 | 0.191 – 0.202 | 0.158 – 0.225 | 4.2 | 8% / 87% | 106,067 | 1,384.5 | 1,116.7 – 1,804.4 | 1,195 Iron Arrows | 260.53 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Willow Bow | 0.189 | 0.196 – 0.215 | 0.163 – 0.292 | 4.6 | 12% / 81% | 78,612 | 1,026.1 | 826.6 – 1,339.6 | 1,194 Iron Arrows | 165.8 | Misty Thicket |
| Wolf | 50 | Accurate | Willow Bow | 0.191 | 0.188 – 0.199 | 0.155 – 0.222 | 4.8 | 9% / 81% | 81,014 | 1,057.5 | 853.1 – 1,383.6 | 1,194 Iron Arrows | 147.63 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Willow Bow | 0.177 | 0.183 – 0.201 | 0.152 – 0.273 | 4.8 | 12% / 82% | 126,268 | 1,648.1 | 1,327.9 – 2,151.8 | 1,194 Iron Arrows | 357.37 | Crescent Lake |
| Wyvern | 51 | Accurate | Willow Bow | 0.267 | 0.262 – 0.277 | 0.217 – 0.309 | 3.7 | 13% / 83% | 91,475 | 1,194 | 963 – 1,558.8 | 1,196 Iron Arrows | 219.03 | Dragon's Pass |
| Harpy | 52 | Accurate | Willow Bow | 0.246 | 0.243 – 0.257 | 0.2 – 0.286 | 4.9 | 1% / 86% | 112,376 | 1,466.8 | 1,183.3 – 1,912.7 | 1,194 Iron Arrows | 270.1 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Willow Bow | 0.126 | 0.124 – 0.132 | 0.103 – 0.148 | 4 | 5% / 87% | 146,926 | 1,917.8 | 1,546.9 – 2,499.3 | 1,195 Iron Arrows | 418.99 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Willow Bow | 0.243 | 0.239 – 0.253 | 0.198 – 0.282 | 4.8 | 11% / 83% | 92,675 | 1,209.7 | 975.9 – 1,579.3 | 1,194 Iron Arrows | 205.13 | Murkwoods |
| Sea Pelican | 53 | Accurate | Willow Bow | 0.041 | 0.04 – 0.043 | 0.033 – 0.047 | 0.9 | 2% / 82% | 119,414 | 1,558.7 | 1,256.3 – 2,034.6 | 1,199 Iron Arrows | 360.66 | Sea Cliffside |
| Culfish | 54 | Accurate | Willow Bow | 0.222 | 0.23 – 0.254 | 0.191 – 0.368 | 5.7 | 13% / 84% | 116,320 | 1,518.3 | 1,223.8 – 1,979.8 | 1,193 Iron Arrows | 319.04 | Crescent Lake |
| Gas Ball | 54 | Accurate | Willow Bow | 0.298 | 0.294 – 0.312 | 0.244 – 0.349 | 13.4 | 11% / 86% | 137,728 | 1,797.7 | 1,453.2 – 2,341.8 | 1,184 Iron Arrows | 392.11 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Willow Bow | 0 | 0 – 0.405 | 0 – 0.532 | — | 19% / 84% |  |  | 728.6 – 1,206.9 | 0 Iron Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Willow Bow | 0.157 | 0.154 – 0.163 | 0.127 – 0.182 | 3 | 7% / 82% | 118,916 | 1,552.2 | 1,251.7 – 2,026.3 | 1,196 Iron Arrows | 326.47 | Towering Divide |
| Green Dragon | 55 | Accurate | Willow Bow | 0.164 | 0.16 – 0.17 | 0.133 – 0.19 | 2 | 7% / 89% | 139,994 | 1,827.3 | 1,473.2 – 2,376.6 | 1,198 Iron Arrows | 418.46 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Willow Bow | 0.312 | 0.307 – 0.325 | 0.254 – 0.362 | 5.5 | 13% / 85% | 81,225 | 1,060.2 | 855.4 – 1,382.5 | 1,193 Iron Arrows | 178.59 | Murkwoods |
| SeaGullwing | 56 | Accurate | Willow Bow | 0.148 | 0.145 – 0.154 | 0.12 – 0.172 | 2.8 | 6% / 87% | 145,936 | 1,904.9 | 1,536 – 2,480.3 | 1,197 Iron Arrows | 439.37 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Willow Bow | 0.1 | 0.104 – 0.114 | 0.086 – 0.158 | 2.3 | 7% / 83% | 118,579 | 1,547.8 | 1,246.8 – 2,020.7 | 1,197 Iron Arrows | 351.04 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Willow Bow | 0.175 | 0.172 – 0.182 | 0.142 – 0.203 | 2.8 | 8% / 88% | 132,820 | 1,733.7 | 1,397.9 – 2,257.3 | 1,197 Iron Arrows | 401.32 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Willow Bow | 0 | 0 – 0.166 | 0 – 0.218 | — | 1% / 85% |  |  | 1,472.2 – 2,444.6 | 0 Iron Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Willow Bow | 0.269 | 0.263 – 0.279 | 0.218 – 0.311 | 3 | 12% / 85% | 126,814 | 1,655.3 | 1,334.8 – 2,155.7 | 1,196 Iron Arrows | 388.78 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Willow Bow | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 3 | 1% / 86% | 101,431 | 1,324 | 1,067.6 – 1,724.2 | 1,196 Iron Arrows | 277.59 | Desert Plains |
| Stone Elemental | 60 | Accurate | Willow Bow | 0 | 0 – 0.248 | 0 – 0.327 | — | 13% / 89% |  |  | 1,089.6 – 1,750.2 | 0 Iron Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Willow Bow | 0 | 0 – 0.174 | 0 – 0.23 | — | 1% / 84% |  |  | 1,269.7 – 2,108 | 0 Iron Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Willow Bow | 0 | 0 – 0.278 | 0 – 0.365 | — | 14% / 87% |  |  | 1,449.3 – 2,354.6 | 0 Iron Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Willow Bow | 0.095 | 0.096 – 0.105 | 0.082 – 0.129 | 1.4 | 6% / 85% | 151,398 | 1,976.2 | 1,592.4 – 2,579.6 | 1,198 Iron Arrows | 469.96 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Willow Bow | 0.19 | 0.195 – 0.211 | 0.163 – 0.27 | 2.8 | 11% / 86% | 145,914 | 1,904.6 | 1,534.6 – 2,479.1 | 1,197 Iron Arrows | 449.19 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Willow Bow | 0.113 | 0.116 – 0.125 | 0.097 – 0.158 | 1.7 | 7% / 89% | 133,892 | 1,747.7 | 1,408.3 – 2,273.5 | 1,198 Iron Arrows | 414.43 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Willow Bow | 0.248 | 0.244 – 0.258 | 0.201 – 0.287 | 3.7 | 11% / 87% | 134,230 | 1,752.1 | 1,413.1 – 2,282.8 | 1,196 Iron Arrows | 415.38 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Willow Bow | 0.089 | 0.088 – 0.093 | 0.073 – 0.104 | 0.7 | 7% / 87% | 127,336 | 1,662.1 | 1,339.6 – 2,161.2 | 1,199 Iron Arrows | 373.38 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Willow Bow | 0.131 | 0.128 – 0.136 | 0.106 – 0.152 | 1.7 | 7% / 86% | 176,754 | 2,307.1 | 1,859.9 – 3,001.9 | 1,198 Iron Arrows | 547.92 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Willow Bow | 0.176 | 0.181 – 0.196 | 0.151 – 0.253 | 2.5 | 1% / 87% | 151,110 | 1,972.4 | 1,589.2 – 2,566.9 | 1,197 Iron Arrows | 467.9 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Willow Bow | 0.109 | 0.107 – 0.114 | 0.089 – 0.127 | 1.6 | 6% / 85% | 157,030 | 2,049.7 | 1,652.3 – 2,675.6 | 1,198 Iron Arrows | 481.61 | Towering Divide |
| Blue Dragon | 65 | Accurate | Willow Bow | 0.114 | 0.112 – 0.118 | 0.093 – 0.133 | 1.2 | 6% / 9% | 175,148 | 2,286.2 | 1,842.8 – 2,955.4 | 1,198 Iron Arrows | 543.59 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Willow Bow | 0.104 | 0.102 – 0.107 | 0.084 – 0.12 | 1.3 | 5% / 9% | 180,350 | 2,354.1 | 1,897.5 – 3,042.9 | 1,198 Iron Arrows | 559.26 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Willow Bow | 0 | 0 – 0.164 | 0 – 0.216 | — | 1% / 9% |  |  | 1,728.5 – 2,761.7 | 0 Iron Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Willow Bow | 0.103 | 0.101 – 0.106 | 0.083 – 0.119 | 1.2 | 5% / 9% | 170,671 | 2,227.7 | 1,795.7 – 2,879.8 | 1,198 Iron Arrows | 530.13 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Willow Bow | 0.129 | 0.127 – 0.135 | 0.105 – 0.15 | 1.6 | 6% / 89% | 180,473 | 2,355.7 | 1,899 – 3,044.2 | 1,198 Iron Arrows | 556.03 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Willow Bow | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 0.8 | 4% / 87% | 162,717 | 2,123.9 | 1,711.8 – 2,761.8 | 1,199 Iron Arrows | 500.75 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Willow Bow | 0.189 | 0.186 – 0.196 | 0.154 – 0.22 | 2.1 | 9% / 88% | 132,899 | 1,734.7 | 1,398.5 – 2,257.7 | 1,197 Iron Arrows | 408.99 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Willow Bow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.7 | 4% / 87% | 197,494 | 2,577.8 | 2,077.6 – 3,351.8 | 1,199 Iron Arrows | 610.36 | Desert Plains |
| Sea Drake | 70 | Accurate | Willow Bow | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 0.3 | 3% / 86% | 180,553 | 2,356.7 | 1,899.2 – 3,063.5 | 1,200 Iron Arrows | 557.86 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Willow Bow | 0 | 0 – 0.187 | 0 – 0.246 | — | 13% / 88% |  |  | 1,612.6 – 2,610.4 | 0 Iron Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Willow Bow | 0.085 | 0.083 – 0.088 | 0.069 – 0.098 | 0.9 | 5% / 86% | 166,378 | 2,171.7 | 1,750.4 – 2,824.2 | 1,199 Iron Arrows | 515.74 | Glowing Depths |
| Glowsquid | 72 | Accurate | Willow Bow | 0.174 | 0.171 – 0.18 | 0.141 – 0.202 | 1.8 | 9% / 88% | 144,962 | 1,892.2 | 1,525.4 – 2,462.1 | 1,198 Iron Arrows | 447.36 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Willow Bow | 0.151 | 0.148 – 0.156 | 0.122 – 0.175 | 1.5 | 9% / 87% | 178,233 | 2,326.4 | 1,875.3 – 3,026.5 | 1,198 Iron Arrows | 552.21 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Willow Bow | 0.164 | 0.161 – 0.17 | 0.133 – 0.19 | 1.5 | 8% / 88% | 146,663 | 1,914.3 | 1,543.2 – 2,490.5 | 1,198 Iron Arrows | 453.53 | Glowing Depths |
| Sand Drake | 73 | Accurate | Willow Bow | 0.061 | 0.06 – 0.064 | 0.05 – 0.071 | 0.6 | 4% / 87% | 226,858 | 2,961.1 | 2,386.5 – 3,849.9 | 1,199 Iron Arrows | 684.7 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Willow Bow | 0.145 | 0.142 – 0.15 | 0.117 – 0.168 | 1 | 8% / 88% | 149,779 | 1,955 | 1,575.8 – 2,542.6 | 1,199 Iron Arrows | 463.51 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Willow Bow | 0 | 0 – 0.105 | 0 – 0.137 | — | 11% / 89% |  |  | 1,449.2 – 2,330.4 | 0 Iron Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Willow Bow | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 1.2 | 7% / 89% | 178,933 | 2,335.6 | 1,882.6 – 3,019.3 | 1,198 Iron Arrows | 550.98 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Willow Bow | 0.079 | 0.077 – 0.082 | 0.064 – 0.092 | 0.2 | 6% / 9% | 154,889 | 2,021.7 | 1,629.2 – 2,616 | 1,200 Iron Arrows | 480.25 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Willow Bow | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.5 | 4% / 91% | 207,670 | 2,710.7 | 2,184.6 – 3,492.4 | 1,199 Iron Arrows | 634.29 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Willow Bow | 0.17 | 0.166 – 0.176 | 0.138 – 0.197 | 1.9 | 9% / 91% | 213,314 | 2,784.3 | 2,244.7 – 3,597.1 | 1,198 Iron Arrows | 659.52 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Willow Bow | 0.101 | 0.103 – 0.111 | 0.087 – 0.133 | 1 | 6% / 9% | 198,056 | 2,585.2 | 2,083.3 – 3,342.7 | 1,199 Iron Arrows | 599.44 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Willow Bow | 0.159 | 0.155 – 0.164 | 0.129 – 0.184 | 1.2 | 9% / 89% | 265,471 | 3,465.1 | 2,793.1 – 4,479.4 | 1,198 Iron Arrows | 768.25 | Windy Plains |
| Baby Wurm | 79 | Accurate | Willow Bow | 0 | 0 – 0.105 | 0 – 0.138 | — | 11% / 89% |  |  | 2,473.7 – 3,987.1 | 0 Iron Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Willow Bow | 0.115 | 0.117 – 0.127 | 0.099 – 0.151 | 1.1 | 7% / 89% | 179,463 | 2,342.5 | 1,887.7 – 3,030.5 | 1,199 Iron Arrows | 553.23 | Dreary Barrens |
| Nightwing | 79 | Accurate | Willow Bow | 0 | 0 – 0.116 | 0 – 0.153 | — | 8% / 91% |  |  | 1,885.6 – 3,006.7 | 0 Iron Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Willow Bow | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 1 | 6% / 88% | 183,084 | 2,389.8 | 1,926.2 – 3,107.8 | 1,199 Iron Arrows | 560.59 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Willow Bow | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.6 | 6% / 9% | 229,099 | 2,990.4 | 2,410 – 3,868.1 | 1,199 Iron Arrows | 671.4 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Willow Bow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.3 | 3% / 91% | 220,851 | 2,882.7 | 2,323.1 – 3,709.7 | 1,200 Iron Arrows | 642.47 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Willow Bow | 0.042 | 0.041 – 0.043 | 0.034 – 0.049 | 0.2 | 3% / 92% | 265,905 | 3,470.8 | 2,797 – 4,466.5 | 1,200 Iron Arrows | 766.04 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Willow Bow | 0 | 0 – 0.127 | 0 – 0.166 | — | 8% / 91% |  |  | 2,374 – 3,786.8 | 0 Iron Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Willow Bow | 0.093 | 0.093 – 0.1 | 0.079 – 0.112 | 0.6 | 6% / 9% | 88,215 | 1,151.5 | 927.9 – 1,489.4 | 1,199 Iron Arrows | 200.36 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Willow Bow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.7 | 6% / 91% | 268,829 | 3,509 | 2,828 – 4,515.3 | 1,199 Iron Arrows | 792.21 | Windy Plains |
| Elder Vampire | 82 | Accurate | Willow Bow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.6 | 6% / 88% | 277,994 | 3,628.6 | 2,924.4 – 4,717.8 | 1,199 Iron Arrows | 785.68 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Willow Bow | 0 | 0 – 0.117 | 0 – 0.154 | — | 1% / 89% |  |  | 2,075.8 – 3,337 | 0 Iron Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Willow Bow | 0.081 | 0.079 – 0.083 | 0.065 – 0.093 | 0.5 | 6% / 89% | 245,975 | 3,210.7 | 2,587.5 – 4,158.7 | 1,199 Iron Arrows | 677.57 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Willow Bow | 0 | 0 – 0.038 | 0 – 0.05 | — | 4% / 9% |  |  | 2,530.8 – 4,070.6 | 0 Iron Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Willow Bow | 0.059 | 0.059 – 0.063 | 0.05 – 0.07 | 0.2 | 5% / 91% | 246,631 | 3,219.2 | 2,594.2 – 4,147.8 | 1,200 Iron Arrows | 695.24 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Willow Bow | 0.103 | 0.104 – 0.113 | 0.089 – 0.132 | 1 | 7% / 89% | 225,799 | 2,947.3 | 2,375.1 – 3,811 | 1,199 Iron Arrows | 654.43 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Willow Bow | 0.13 | 0.127 – 0.135 | 0.105 – 0.151 | 0.8 | 8% / 9% | 294,387 | 3,842.6 | 3,097 – 4,969.2 | 1,199 Iron Arrows | 818.63 | Windy Plains |
| Black Dragon | 85 | Accurate | Willow Bow | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 0.3 | 4% / 92% | 253,249 | 3,305.6 | 2,663.9 – 4,253.9 | 1,200 Iron Arrows | 696.99 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Willow Bow | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 0.4 | 5% / 91% | 304,055 | 3,968.8 | 3,198.4 – 5,107.2 | 1,200 Iron Arrows | 854.36 | Windy Plains |
| Blood Imp | 86 | Accurate | Willow Bow | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 0.3 | 4% / 89% | 240,674 | 3,141.5 | 2,531.6 – 4,064.5 | 1,200 Iron Arrows | 719.79 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Willow Bow | 0.08 | 0.078 – 0.082 | 0.065 – 0.092 | 0.5 | 5% / 9% | 247,386 | 3,229.1 | 2,602.3 – 4,177.2 | 1,199 Iron Arrows | 683.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Willow Bow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.4 | 6% / 89% | 255,194 | 3,331 | 2,684.4 – 4,309.5 | 1,200 Iron Arrows | 692.32 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Willow Bow | 0.03 | 0.03 – 0.031 | 0.025 – 0.035 | 0.2 | 3% / 89% | 271,410 | 3,542.6 | 2,854.8 – 4,584.2 | 1,200 Iron Arrows | 751.38 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Willow Bow | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0.2 | 3% / 92% | 260,884 | 3,405.2 | 2,744.2 – 4,382.2 | 1,200 Iron Arrows | 708.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Willow Bow | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.1 | 2% / 89% | 276,766 | 3,612.6 | 2,911.2 – 4,674.8 | 1,200 Iron Arrows | 747.35 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Willow Bow | 0.036 | 0.036 – 0.038 | 0.03 – 0.042 | 0.2 | 3% / 89% | 290,430 | 3,790.9 | 3,054.9 – 4,927 | 1,200 Iron Arrows | 777.11 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Willow Bow | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.2 | 3% / 92% | 279,478 | 3,648 | 2,939.7 – 4,694.6 | 1,200 Iron Arrows | 760.94 | Bloodlands |
| Blood Summoner | 90 | Accurate | Willow Bow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 5% / 91% | 272,872 | 3,561.7 | 2,870.3 – 4,608.2 | 1,200 Iron Arrows | 745.77 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Willow Bow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.3 | 4% / 91% | 269,185 | 3,513.6 | 2,831.5 – 4,521.6 | 1,200 Iron Arrows | 718.48 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Willow Bow | 0.032 | 0.032 – 0.033 | 0.026 – 0.037 | 0 | 3% / 92% | 253,937 | 3,314.6 | 2,671 – 4,265.6 | 1,200 Iron Arrows | 690.63 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Willow Bow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.4 | 6% / 9% | 273,768 | 3,573.4 | 2,879.8 – 4,622.8 | 1,200 Iron Arrows | 733.39 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Willow Bow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.2 | 3% / 89% | 302,279 | 3,945.6 | 3,179.6 – 5,124.3 | 1,200 Iron Arrows | 792.91 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Willow Bow | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 0.1 | 4% / 91% | 241,154 | 3,147.7 | 2,536.6 – 4,050.8 | 1,200 Iron Arrows | 688.12 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Willow Bow | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 0.2 | 3% / 89% | 305,133 | 3,982.8 | 3,209.6 – 5,168.3 | 1,200 Iron Arrows | 796.72 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Willow Bow | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 0.2 | 3% / 92% | 362,730 | 4,734.6 | 3,815.5 – 6,092.9 | 1,200 Iron Arrows | 916.31 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Willow Bow | 0 | 0 – 0.061 | 0 – 0.081 | — | 8% / 91% |  |  | 2,381.6 – 3,798.1 | 0 Iron Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Willow Bow | 0 | 0 – 0.048 | 0 – 0.063 | — | 5% / 9% |  |  | 2,603.8 – 4,176.5 | 0 Iron Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Willow Bow | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.1 | 3% / 92% | 243,936 | 3,184 | 2,565.8 – 4,097.6 | 1,200 Iron Arrows | 673.78 | Storm Valley |
| Storm Elemental | 92 | Accurate | Willow Bow | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 0.4 | 5% / 91% | 207,529 | 2,708.8 | 2,183 – 3,493.3 | 1,200 Iron Arrows | 622.29 | Storm Valley |
| Storm Fang | 92 | Accurate | Willow Bow | 0.043 | 0.043 – 0.045 | 0.035 – 0.051 | 0.3 | 4% / 9% | 298,150 | 3,891.7 | 3,136.2 – 5,035.4 | 1,200 Iron Arrows | 823.47 | Storm Valley |
| Storm Lynx | 92 | Accurate | Willow Bow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.3 | 3% / 92% | 275,952 | 3,601.9 | 2,902.7 – 4,635.2 | 1,200 Iron Arrows | 769 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Willow Bow | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.2 | 3% / 92% | 324,004 | 4,229.1 | 3,408.1 – 5,442.4 | 1,200 Iron Arrows | 817.03 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Willow Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.068 | 0.3 | 5% / 9% | 265,245 | 3,462.2 | 2,790.1 – 4,479.3 | 1,200 Iron Arrows | 661.58 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Willow Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 2% / 9% | 265,625 | 3,467.1 | 2,794 – 4,486.4 | 1,200 Iron Arrows | 743.96 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Willow Bow | 0 | 0 – 0.077 | 0 – 0.101 | — | 6% / 92% |  |  | 2,494.6 – 3,977.1 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Willow Bow | 0 | 0 – 0.114 | 0 – 0.15 | — | 9% / 9% |  |  | 2,415.8 – 3,855.1 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Willow Bow | 0.065 | 0.064 – 0.067 | 0.053 – 0.075 | 0.4 | 5% / 91% | 315,650 | 4,120.1 | 3,320.4 – 5,305.7 | 1,200 Iron Arrows | 803.42 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Willow Bow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.2 | 5% / 9% | 240,739 | 3,142.3 | 2,532.2 – 4,066.1 | 1,200 Iron Arrows | 663 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Willow Bow | 0 | 0 – 0.099 | 0 – 0.13 | — | 1% / 9% |  |  | 2,491.1 – 4,005 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Willow Bow | 0 | 0 – 0.065 | 0 – 0.086 | — | 6% / 92% |  |  | 2,513.4 – 4,007.4 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Willow Bow | 0 | 0 – 0.103 | 0 – 0.135 | — | 9% / 91% |  |  | 1,957.9 – 3,123 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Willow Bow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.1 | 2% / 9% | 307,929 | 4,019.3 | 3,238.9 – 5,201.4 | 1,200 Iron Arrows | 805.04 | Drowned Abyss |
| Drowned One | 95 | Accurate | Willow Bow | 0.059 | 0.057 – 0.061 | 0.048 – 0.068 | 0.2 | 4% / 91% | 300,890 | 3,927.4 | 3,165 – 5,061.3 | 1,200 Iron Arrows | 800.89 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Willow Bow | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.1 | 3% / 92% | 247,520 | 3,230.8 | 2,603.6 – 4,157.7 | 1,200 Iron Arrows | 720.97 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Willow Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.2 | 4% / 91% | 262,251 | 3,423.1 | 2,758.5 – 4,408 | 1,200 Iron Arrows | 695.88 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Willow Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0 | 4% / 92% | 159,598 | 2,083.2 | 1,678.7 – 2,680.9 | 1,200 Iron Arrows | 457.05 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Iron 2H Crossbow | 0.558 | 0.542 – 0.631 | 0.44 – 1.011 | 358.9 | 84% / 13% | 176 | 2.3 | 1.8 – 3.2 | 634 Topaz Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Iron 2H Crossbow | 0.569 | 0.553 – 0.644 | 0.446 – 1.121 | 365.6 | 84% / 15% | 161 | 2.1 | 1.6 – 2.9 | 627 Topaz Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Iron 2H Crossbow | 0.578 | 0.562 – 0.655 | 0.451 – 1.203 | 371.3 | 83% / 13% | 78 | 1 | 0.8 – 1.4 | 622 Topaz Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Iron 2H Crossbow | 0.776 | 0.761 – 0.844 | 0.634 – 1.097 | 249.5 | 76% / 2% | 706 | 9.2 | 7.2 – 12.1 | 746 Topaz Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Iron 2H Crossbow | 0.837 | 0.818 – 0.917 | 0.679 – 1.198 | 269 | 76% / 23% | 459 | 6 | 4.7 – 7.9 | 726 Topaz Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Iron 2H Crossbow | 0.81 | 0.799 – 0.88 | 0.671 – 1.12 | 208.3 | 73% / 25% | 1,092 | 14.3 | 11.2 – 18.6 | 788 Topaz Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Iron 2H Crossbow | 1.049 | 1.033 – 1.133 | 0.864 – 1.396 | 224.8 | 76% / 26% | 1,210 | 15.8 | 12.4 – 20.7 | 771 Topaz Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Iron 2H Crossbow | 0.734 | 0.723 – 0.791 | 0.61 – 1.007 | 188.6 | 65% / 36% | 4,158 | 54.3 | 42.7 – 70.9 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Iron 2H Crossbow | 0.789 | 0.777 – 0.841 | 0.657 – 0.99 | 144.9 | 6% / 34% | 2,554 | 33.3 | 26.4 – 43.2 | 852 Topaz Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Iron 2H Crossbow | 0.587 | 0.584 – 0.627 | 0.489 – 0.76 | 125.8 | 42% / 55% | 7,514 | 98.1 | 77.5 – 126.9 | 872 Topaz Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Iron 2H Crossbow | 0.534 | 0.529 – 0.562 | 0.442 – 0.626 | 42.9 | 41% / 52% | 6,987 | 91.2 | 73.2 – 119.4 | 956 Topaz Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Iron 2H Crossbow | 0.786 | 0.778 – 0.835 | 0.655 – 0.969 | 126.3 | 58% / 41% | 5,752 | 75.1 | 59.4 – 97.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Iron 2H Crossbow | 0.907 | 0.895 – 0.975 | 0.756 – 1.197 | 166.6 | 62% / 48% | 6,606 | 86.2 | 67.3 – 112.2 | 830 Topaz Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Iron 2H Crossbow | 0.715 | 0.707 – 0.756 | 0.594 – 0.874 | 70.7 | 41% / 59% | 14,966 | 195.3 | 156.6 – 254.3 | 928 Topaz Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Iron 2H Crossbow | 0.446 | 0.443 – 0.473 | 0.372 – 0.544 | 57.3 | 28% / 73% | 33,078 | 431.8 | 347.1 – 561.5 | 942 Topaz Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Iron 2H Crossbow | 0.286 | 0.285 – 0.303 | 0.237 – 0.341 | 26.3 | 16% / 72% | 52,019 | 679 | 546.6 – 887.7 | 973 Topaz Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Iron 2H Crossbow | 0.571 | 0.568 – 0.606 | 0.474 – 0.68 | 49 | 37% / 62% | 17,419 | 227.4 | 182.7 – 296.9 | 950 Topaz Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Iron 2H Crossbow | 0.328 | 0.327 – 0.348 | 0.272 – 0.392 | 42.2 | 22% / 66% | 33,807 | 441.3 | 354.3 – 577.5 | 957 Topaz Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Iron 2H Crossbow | 0.368 | 0.363 – 0.384 | 0.301 – 0.428 | 15.8 | 26% / 72% | 29,359 | 383.2 | 309.9 – 503.3 | 984 Topaz Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Iron 2H Crossbow | 0.319 | 0.317 – 0.335 | 0.264 – 0.377 | 21.6 | 19% / 77% | 65,282 | 852.1 | 688.3 – 1,116.3 | 978 Topaz Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Iron 2H Crossbow | 0.661 | 0.657 – 0.699 | 0.548 – 0.785 | 47.2 | 36% / 72% | 31,963 | 417.2 | 335.1 – 545.7 | 952 Topaz Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Iron 2H Crossbow | 0.64 | 0.635 – 0.678 | 0.533 – 0.766 | 58.8 | 36% / 72% | 39,048 | 509.7 | 409.8 – 662.2 | 940 Topaz Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Iron 2H Crossbow | 0.304 | 0.303 – 0.322 | 0.252 – 0.365 | 32.6 | 18% / 79% | 46,185 | 602.9 | 484.5 – 790.9 | 967 Topaz Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Iron 2H Crossbow | 0.271 | 0.268 – 0.283 | 0.222 – 0.317 | 15.1 | 16% / 82% | 83,722 | 1,092.8 | 883.7 – 1,427.5 | 985 Topaz Bolts | 31.89 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Iron 2H Crossbow | 0.202 | 0.2 – 0.212 | 0.166 – 0.237 | 10.8 | 12% / 82% | 58,863 | 768.3 | 620.8 – 1,003.7 | 989 Topaz Bolts | 37.67 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Iron 2H Crossbow | 0.53 | 0.527 – 0.562 | 0.44 – 0.631 | 48.7 | 3% / 76% | 44,872 | 585.7 | 470.5 – 765 | 950 Topaz Bolts | 4.57 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Iron 2H Crossbow | 0.212 | 0.209 – 0.222 | 0.173 – 0.248 | 10.9 | 14% / 75% | 45,553 | 594.6 | 480.5 – 778.5 | 989 Topaz Bolts | 4.34 | Murkwoods |
| Treant | 36 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.357 | 0 – 0.473 | — | 25% / 82% |  |  | 341.9 – 563.4 | 0 Topaz Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Iron 2H Crossbow | 0.163 | 0.16 – 0.17 | 0.132 – 0.189 | 7.7 | 1% / 77% | 91,036 | 1,188.3 | 959.2 – 1,553.5 | 992 Topaz Bolts | 114.79 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Iron 2H Crossbow | 0.302 | 0.298 – 0.316 | 0.248 – 0.353 | 16.9 | 2% / 76% | 59,676 | 778.9 | 630.1 – 1,022.6 | 983 Topaz Bolts | 86.64 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Iron 2H Crossbow | 0.537 | 0.53 – 0.56 | 0.44 – 0.626 | 23 | 36% / 76% | 66,360 | 866.2 | 698.8 – 1,134 | 976 Topaz Bolts | 152.68 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Iron 2H Crossbow | 0.255 | 0.266 – 0.294 | 0.22 – 0.484 | 10.9 | 25% / 79% | 54,808 | 715.4 | 578.1 – 934.3 | 989 Topaz Bolts | 26.54 | Misty Thicket |
| Siltspinner | 42 | Powerful | Iron 2H Crossbow | 0.271 | 0.267 – 0.283 | 0.221 – 0.316 | 10.9 | 16% / 84% | 89,666 | 1,170.4 | 945.8 – 1,528.5 | 989 Topaz Bolts | 227.38 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Iron 2H Crossbow | 0.207 | 0.204 – 0.216 | 0.169 – 0.242 | 8.9 | 14% / 79% | 84,660 | 1,105 | 892.3 – 1,444.9 | 991 Topaz Bolts | 177.27 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Iron 2H Crossbow | 0.445 | 0.439 – 0.465 | 0.366 – 0.52 | 21.2 | 24% / 8% | 52,971 | 691.4 | 558.7 – 906 | 978 Topaz Bolts | 36.2 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Iron 2H Crossbow | 0.264 | 0.26 – 0.276 | 0.216 – 0.309 | 13 | 16% / 84% | 62,491 | 815.7 | 659.3 – 1,065 | 987 Topaz Bolts | 51.85 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Iron 2H Crossbow | 0.161 | 0.159 – 0.168 | 0.131 – 0.188 | 6.5 | 11% / 78% | 56,349 | 735.5 | 593.6 – 961.9 | 993 Topaz Bolts | 36.06 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Iron 2H Crossbow | 0.244 | 0.241 – 0.255 | 0.2 – 0.285 | 10.4 | 15% / 84% | 69,000 | 900.6 | 727.6 – 1,176.2 | 989 Topaz Bolts | 89.37 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Iron 2H Crossbow | 0.236 | 0.234 – 0.247 | 0.194 – 0.278 | 9.2 | 13% / 82% | 107,330 | 1,401 | 1,131.3 – 1,830.9 | 991 Topaz Bolts | 207.9 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Iron 2H Crossbow | 0.119 | 0.116 – 0.123 | 0.096 – 0.138 | 1.9 | 11% / 87% | 85,548 | 1,116.6 | 900.2 – 1,453 | 998 Topaz Bolts | 194.5 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Iron 2H Crossbow | 0.154 | 0.151 – 0.16 | 0.125 – 0.178 | 3.7 | 1% / 86% | 95,130 | 1,241.7 | 1,001.5 – 1,617.9 | 996 Topaz Bolts | 217.38 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Iron 2H Crossbow | 0.229 | 0.226 – 0.239 | 0.187 – 0.267 | 10.5 | 15% / 79% | 80,610 | 1,052.2 | 850.1 – 1,377.3 | 989 Topaz Bolts | 177.97 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Iron 2H Crossbow | 0.194 | 0.191 – 0.202 | 0.158 – 0.226 | 6.9 | 12% / 85% | 102,125 | 1,333 | 1,075.9 – 1,737.4 | 993 Topaz Bolts | 272.22 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Iron 2H Crossbow | 0.151 | 0.158 – 0.174 | 0.13 – 0.26 | 7.8 | 15% / 85% | 107,806 | 1,407.2 | 1,135.4 – 1,835.6 | 992 Topaz Bolts | 266.61 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Iron 2H Crossbow | 0.358 | 0.354 – 0.375 | 0.294 – 0.419 | 13.2 | 2% / 82% | 60,913 | 795.1 | 642.7 – 1,038.5 | 987 Topaz Bolts | 70.51 | Toxic Bog |
| Oak Treant | 46 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.31 | 0 – 0.411 | — | 25% / 79% |  |  | 510 – 843.3 | 0 Topaz Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Iron 2H Crossbow | 0.144 | 0.142 – 0.151 | 0.117 – 0.168 | 4.9 | 9% / 85% | 65,644 | 856.8 | 691.2 – 1,117.3 | 995 Topaz Bolts | 62.34 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Iron 2H Crossbow | 0.225 | 0.222 – 0.235 | 0.183 – 0.262 | 7.6 | 16% / 79% | 82,948 | 1,082.7 | 874 – 1,415.5 | 992 Topaz Bolts | 224.75 | Silted Oasis |
| Sailfish | 48 | Powerful | Iron 2H Crossbow | 0.128 | 0.132 – 0.146 | 0.11 – 0.213 | 5.9 | 13% / 8% | 108,062 | 1,410.5 | 1,137 – 1,845 | 994 Topaz Bolts | 280.4 | Crescent Lake |
| Plaguewing | 50 | Powerful | Iron 2H Crossbow | 0.166 | 0.164 – 0.173 | 0.135 – 0.194 | 5.1 | 1% / 87% | 105,966 | 1,383.1 | 1,115.9 – 1,803.8 | 995 Topaz Bolts | 260.28 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Iron 2H Crossbow | 0.081 | 0.084 – 0.093 | 0.07 – 0.131 | 2.8 | 8% / 81% | 78,755 | 1,028 | 828 – 1,342.7 | 997 Topaz Bolts | 166.11 | Misty Thicket |
| Wolf | 50 | Powerful | Iron 2H Crossbow | 0.188 | 0.185 – 0.196 | 0.153 – 0.218 | 6.7 | 13% / 81% | 80,852 | 1,055.3 | 851.8 – 1,380.1 | 993 Topaz Bolts | 147.33 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Iron 2H Crossbow | 0.076 | 0.079 – 0.087 | 0.066 – 0.123 | 3 | 8% / 82% | 126,507 | 1,651.3 | 1,329.9 – 2,155.6 | 997 Topaz Bolts | 358.05 | Crescent Lake |
| Wyvern | 51 | Powerful | Iron 2H Crossbow | 0.103 | 0.102 – 0.107 | 0.084 – 0.12 | 2 | 8% / 83% | 91,629 | 1,196 | 964.2 – 1,561.6 | 998 Topaz Bolts | 219.4 | Dragon's Pass |
| Harpy | 52 | Powerful | Iron 2H Crossbow | 0.125 | 0.123 – 0.13 | 0.102 – 0.145 | 3.6 | 8% / 86% | 112,532 | 1,468.8 | 1,184.6 – 1,913.6 | 996 Topaz Bolts | 270.48 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Iron 2H Crossbow | 0.115 | 0.113 – 0.12 | 0.093 – 0.133 | 5.3 | 7% / 87% | 146,743 | 1,915.4 | 1,545.4 – 2,498 | 995 Topaz Bolts | 418.47 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Iron 2H Crossbow | 0.108 | 0.106 – 0.113 | 0.088 – 0.125 | 3 | 8% / 83% | 92,839 | 1,211.8 | 977.2 – 1,582 | 997 Topaz Bolts | 205.49 | Murkwoods |
| Sea Pelican | 53 | Powerful | Iron 2H Crossbow | 0.048 | 0.048 – 0.05 | 0.039 – 0.056 | 1.6 | 3% / 82% | 119,337 | 1,557.7 | 1,255.7 – 2,033.7 | 998 Topaz Bolts | 360.43 | Sea Cliffside |
| Culfish | 54 | Powerful | Iron 2H Crossbow | 0.187 | 0.194 – 0.214 | 0.161 – 0.327 | 6.9 | 18% / 84% | 116,180 | 1,516.5 | 1,223 – 1,977.1 | 993 Topaz Bolts | 318.66 | Crescent Lake |
| Gas Ball | 54 | Powerful | Iron 2H Crossbow | 0.164 | 0.163 – 0.172 | 0.135 – 0.193 | 10.5 | 9% / 86% | 138,135 | 1,803 | 1,456.8 – 2,347.1 | 989 Topaz Bolts | 393.27 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.33 | 0 – 0.437 | — | 24% / 84% |  |  | 727.7 – 1,204.8 | 0 Topaz Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Iron 2H Crossbow | 0.153 | 0.151 – 0.16 | 0.124 – 0.178 | 4.2 | 11% / 82% | 118,772 | 1,550.3 | 1,250.5 – 2,024 | 996 Topaz Bolts | 326.07 | Towering Divide |
| Green Dragon | 55 | Powerful | Iron 2H Crossbow | 0.099 | 0.097 – 0.103 | 0.08 – 0.115 | 1.7 | 7% / 89% | 140,033 | 1,827.8 | 1,473.5 – 2,376.9 | 998 Topaz Bolts | 418.58 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Iron 2H Crossbow | 0.177 | 0.174 – 0.184 | 0.144 – 0.205 | 4.5 | 11% / 85% | 81,312 | 1,061.3 | 856.1 – 1,383.5 | 996 Topaz Bolts | 178.79 | Murkwoods |
| SeaGullwing | 56 | Powerful | Iron 2H Crossbow | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 2 | 5% / 87% | 146,056 | 1,906.4 | 1,536.9 – 2,481 | 998 Topaz Bolts | 439.73 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Iron 2H Crossbow | 0.106 | 0.11 – 0.121 | 0.091 – 0.175 | 3.5 | 12% / 83% | 118,435 | 1,545.9 | 1,244.8 – 2,018.2 | 996 Topaz Bolts | 350.62 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Iron 2H Crossbow | 0.107 | 0.105 – 0.112 | 0.087 – 0.125 | 2.4 | 7% / 88% | 132,865 | 1,734.3 | 1,398.3 – 2,257.6 | 998 Topaz Bolts | 401.46 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.173 | 0 – 0.229 | — | 15% / 85% |  |  | 1,470.2 – 2,439.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Iron 2H Crossbow | 0.238 | 0.234 – 0.248 | 0.194 – 0.277 | 3.8 | 16% / 85% | 126,708 | 1,653.9 | 1,333.9 – 2,155.1 | 996 Topaz Bolts | 388.45 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Iron 2H Crossbow | 0.078 | 0.077 – 0.082 | 0.064 – 0.091 | 1.6 | 6% / 86% | 101,574 | 1,325.8 | 1,068.8 – 1,725 | 998 Topaz Bolts | 277.98 | Desert Plains |
| Stone Elemental | 60 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.155 | 0 – 0.204 | — | 12% / 89% |  |  | 1,090 – 1,751.7 | 0 Topaz Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.166 | 0 – 0.219 | — | 15% / 84% |  |  | 1,268.3 – 2,104.6 | 0 Topaz Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.237 | 0 – 0.313 | — | 18% / 87% |  |  | 1,448.2 – 2,349.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Iron 2H Crossbow | 0.101 | 0.104 – 0.112 | 0.087 – 0.142 | 2.1 | 1% / 85% | 151,284 | 1,974.7 | 1,591.2 – 2,577.7 | 998 Topaz Bolts | 469.61 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Iron 2H Crossbow | 0.102 | 0.106 – 0.115 | 0.088 – 0.152 | 2.2 | 9% / 86% | 146,010 | 1,905.8 | 1,535.5 – 2,479.8 | 998 Topaz Bolts | 449.48 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Iron 2H Crossbow | 0.096 | 0.098 – 0.107 | 0.083 – 0.139 | 2 | 9% / 89% | 133,844 | 1,747 | 1,407.6 – 2,273 | 998 Topaz Bolts | 414.28 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Iron 2H Crossbow | 0.14 | 0.138 – 0.146 | 0.114 – 0.162 | 3 | 9% / 87% | 134,329 | 1,753.4 | 1,413.9 – 2,283.4 | 997 Topaz Bolts | 415.68 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Iron 2H Crossbow | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 0.5 | 5% / 87% | 127,373 | 1,662.6 | 1,339.9 – 2,161.4 | 1,000 Topaz Bolts | 373.48 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Iron 2H Crossbow | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1.1 | 5% / 86% | 176,874 | 2,308.7 | 1,860.9 – 3,002.6 | 999 Topaz Bolts | 548.29 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Iron 2H Crossbow | 0.152 | 0.157 – 0.171 | 0.131 – 0.227 | 3 | 14% / 87% | 151,021 | 1,971.2 | 1,588 – 2,566.1 | 997 Topaz Bolts | 467.62 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Iron 2H Crossbow | 0.109 | 0.107 – 0.114 | 0.088 – 0.126 | 2.3 | 9% / 85% | 156,918 | 2,048.2 | 1,651.4 – 2,673.8 | 998 Topaz Bolts | 481.27 | Towering Divide |
| Blue Dragon | 65 | Powerful | Iron 2H Crossbow | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1 | 5% / 9% | 175,177 | 2,286.6 | 1,843 – 2,956.4 | 999 Topaz Bolts | 543.68 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Iron 2H Crossbow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 1.7 | 7% / 9% | 180,287 | 2,353.2 | 1,897 – 3,040.8 | 998 Topaz Bolts | 559.06 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.102 | 0 – 0.134 | — | 9% / 9% |  |  | 1,728.9 – 2,763 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Iron 2H Crossbow | 0.09 | 0.089 – 0.094 | 0.073 – 0.105 | 1.6 | 7% / 9% | 170,615 | 2,227 | 1,795.2 – 2,878 | 998 Topaz Bolts | 529.96 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Iron 2H Crossbow | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 1.4 | 6% / 89% | 180,509 | 2,356.1 | 1,899.2 – 3,045.4 | 999 Topaz Bolts | 556.14 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Iron 2H Crossbow | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 1.1 | 6% / 87% | 162,658 | 2,123.1 | 1,711.3 – 2,761.4 | 999 Topaz Bolts | 500.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Iron 2H Crossbow | 0.173 | 0.169 – 0.179 | 0.14 – 0.201 | 2.8 | 12% / 88% | 132,811 | 1,733.5 | 1,397.8 – 2,257.2 | 997 Topaz Bolts | 408.72 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Iron 2H Crossbow | 0.067 | 0.066 – 0.069 | 0.054 – 0.078 | 1 | 6% / 87% | 197,432 | 2,577 | 2,077.1 – 3,351.5 | 999 Topaz Bolts | 610.16 | Desert Plains |
| Sea Drake | 70 | Powerful | Iron 2H Crossbow | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.4 | 4% / 86% | 180,527 | 2,356.4 | 1,899 – 3,063.3 | 1,000 Topaz Bolts | 557.78 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.076 | 0 – 0.1 | — | 8% / 88% |  |  | 1,613.9 – 2,616.2 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Iron 2H Crossbow | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.5 | 8% / 86% | 166,284 | 2,170.5 | 1,749.6 – 2,823.6 | 998 Topaz Bolts | 515.45 | Glowing Depths |
| Glowsquid | 72 | Powerful | Iron 2H Crossbow | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 2.3 | 12% / 88% | 144,886 | 1,891.2 | 1,524.8 – 2,461.7 | 998 Topaz Bolts | 447.13 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Iron 2H Crossbow | 0.058 | 0.057 – 0.06 | 0.047 – 0.068 | 0.8 | 5% / 87% | 178,352 | 2,328 | 1,876.3 – 3,027.2 | 999 Topaz Bolts | 552.58 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Iron 2H Crossbow | 0.147 | 0.145 – 0.153 | 0.12 – 0.171 | 1.9 | 11% / 88% | 146,599 | 1,913.5 | 1,542.7 – 2,490.1 | 998 Topaz Bolts | 453.34 | Glowing Depths |
| Sand Drake | 73 | Powerful | Iron 2H Crossbow | 0.071 | 0.069 – 0.073 | 0.057 – 0.082 | 1 | 6% / 87% | 226,768 | 2,959.9 | 2,385.7 – 3,849.4 | 999 Topaz Bolts | 684.43 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Iron 2H Crossbow | 0.133 | 0.13 – 0.137 | 0.107 – 0.154 | 1.4 | 11% / 88% | 149,730 | 1,954.4 | 1,575.4 – 2,542.3 | 999 Topaz Bolts | 463.36 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.042 | 0 – 0.054 | — | 7% / 89% |  |  | 1,449.5 – 2,331.2 | 0 Topaz Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Iron 2H Crossbow | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 0.9 | 6% / 89% | 178,980 | 2,336.2 | 1,883 – 3,020.8 | 999 Topaz Bolts | 551.12 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Iron 2H Crossbow | 0.075 | 0.073 – 0.077 | 0.061 – 0.086 | 0.3 | 8% / 9% | 154,878 | 2,021.6 | 1,629.1 – 2,615.7 | 1,000 Topaz Bolts | 480.22 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Iron 2H Crossbow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.4 | 4% / 91% | 207,684 | 2,710.8 | 2,184.7 – 3,492.7 | 1,000 Topaz Bolts | 634.33 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Iron 2H Crossbow | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 1.4 | 7% / 91% | 213,425 | 2,785.8 | 2,245.6 – 3,599.2 | 999 Topaz Bolts | 659.86 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Iron 2H Crossbow | 0.054 | 0.055 – 0.06 | 0.046 – 0.073 | 0.8 | 5% / 9% | 198,103 | 2,585.8 | 2,083.7 – 3,344.2 | 999 Topaz Bolts | 599.58 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Iron 2H Crossbow | 0.142 | 0.139 – 0.147 | 0.115 – 0.165 | 1.6 | 12% / 89% | 265,378 | 3,463.9 | 2,792.3 – 4,476.4 | 998 Topaz Bolts | 767.98 | Windy Plains |
| Baby Wurm | 79 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.042 | 0 – 0.055 | — | 6% / 89% |  |  | 2,474.1 – 3,987.6 | 0 Topaz Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Iron 2H Crossbow | 0.062 | 0.063 – 0.069 | 0.053 – 0.084 | 0.9 | 6% / 89% | 179,511 | 2,343.1 | 1,888.2 – 3,031.6 | 999 Topaz Bolts | 553.38 | Dreary Barrens |
| Nightwing | 79 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.1 | 0 – 0.131 | — | 1% / 91% |  |  | 1,885.2 – 3,005.3 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Iron 2H Crossbow | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 0.6 | 4% / 88% | 183,152 | 2,390.6 | 1,926.7 – 3,108.2 | 999 Topaz Bolts | 560.8 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Iron 2H Crossbow | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 0.5 | 5% / 9% | 229,128 | 2,990.8 | 2,410.3 – 3,869 | 1,000 Topaz Bolts | 671.48 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Iron 2H Crossbow | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 0.4 | 5% / 91% | 220,832 | 2,882.5 | 2,323 – 3,709.3 | 1,000 Topaz Bolts | 642.42 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Iron 2H Crossbow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.4 | 5% / 92% | 265,862 | 3,470.2 | 2,796.7 – 4,465.6 | 1,000 Topaz Bolts | 765.91 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.065 | 0 – 0.085 | — | 7% / 91% |  |  | 2,374.7 – 3,789 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Iron 2H Crossbow | 0.05 | 0.05 – 0.054 | 0.043 – 0.061 | 0.4 | 5% / 9% | 88,227 | 1,151.6 | 928 – 1,489.8 | 1,000 Topaz Bolts | 200.39 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Iron 2H Crossbow | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.6 | 5% / 91% | 268,851 | 3,509.2 | 2,828.2 – 4,515.7 | 999 Topaz Bolts | 792.27 | Windy Plains |
| Elder Vampire | 82 | Powerful | Iron 2H Crossbow | 0.035 | 0.035 – 0.036 | 0.029 – 0.041 | 0.4 | 4% / 88% | 278,059 | 3,629.4 | 2,924.9 – 4,718.1 | 1,000 Topaz Bolts | 785.86 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.061 | — | 6% / 89% |  |  | 2,076.6 – 3,339 | 0 Topaz Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Iron 2H Crossbow | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.3 | 3% / 89% | 246,036 | 3,211.4 | 2,588 – 4,160 | 1,000 Topaz Bolts | 677.74 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.038 | 0 – 0.05 | — | 7% / 9% |  |  | 2,530.7 – 4,070.4 | 0 Topaz Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Iron 2H Crossbow | 0.032 | 0.032 – 0.034 | 0.027 – 0.038 | 0.1 | 4% / 91% | 246,642 | 3,219.3 | 2,594.3 – 4,147.9 | 1,000 Topaz Bolts | 695.27 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Iron 2H Crossbow | 0.092 | 0.093 – 0.102 | 0.08 – 0.122 | 1.2 | 9% / 89% | 225,736 | 2,946.5 | 2,374.4 – 3,809 | 999 Topaz Bolts | 654.25 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Iron 2H Crossbow | 0.073 | 0.071 – 0.076 | 0.059 – 0.085 | 0.7 | 7% / 9% | 294,437 | 3,843.2 | 3,097.4 – 4,970.8 | 999 Topaz Bolts | 818.77 | Windy Plains |
| Black Dragon | 85 | Powerful | Iron 2H Crossbow | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.3 | 3% / 92% | 253,259 | 3,305.7 | 2,664 – 4,254.1 | 1,000 Topaz Bolts | 697.02 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Iron 2H Crossbow | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 1 | 13% / 91% | 303,861 | 3,966.2 | 3,196.8 – 5,103.4 | 999 Topaz Bolts | 853.82 | Windy Plains |
| Blood Imp | 86 | Powerful | Iron 2H Crossbow | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.2 | 3% / 89% | 240,703 | 3,141.8 | 2,531.9 – 4,065.4 | 1,000 Topaz Bolts | 719.88 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Iron 2H Crossbow | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.6 | 7% / 9% | 247,346 | 3,228.6 | 2,602 – 4,176 | 999 Topaz Bolts | 683.56 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Iron 2H Crossbow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.2 | 3% / 89% | 255,238 | 3,331.6 | 2,684.8 – 4,310.9 | 1,000 Topaz Bolts | 692.44 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Iron 2H Crossbow | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 4% / 89% | 271,389 | 3,542.4 | 2,854.7 – 4,583.5 | 1,000 Topaz Bolts | 751.32 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Iron 2H Crossbow | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.2 | 3% / 92% | 260,891 | 3,405.3 | 2,744.2 – 4,382.3 | 1,000 Topaz Bolts | 708.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Iron 2H Crossbow | 0.029 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 4% / 89% | 276,749 | 3,612.3 | 2,911 – 4,674.2 | 1,000 Topaz Bolts | 747.3 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Iron 2H Crossbow | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.3 | 5% / 89% | 290,402 | 3,790.5 | 3,054.7 – 4,926.3 | 1,000 Topaz Bolts | 777.03 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Iron 2H Crossbow | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.2 | 4% / 92% | 279,465 | 3,647.8 | 2,939.6 – 4,694.3 | 1,000 Topaz Bolts | 760.9 | Bloodlands |
| Blood Summoner | 90 | Powerful | Iron 2H Crossbow | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 0.4 | 7% / 91% | 272,841 | 3,561.3 | 2,870.1 – 4,607.3 | 1,000 Topaz Bolts | 745.69 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Iron 2H Crossbow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.2 | 3% / 91% | 269,208 | 3,513.9 | 2,831.7 – 4,522 | 1,000 Topaz Bolts | 718.54 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Iron 2H Crossbow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0 | 3% / 92% | 253,938 | 3,314.6 | 2,671 – 4,265.6 | 1,000 Topaz Bolts | 690.63 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Iron 2H Crossbow | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 0.3 | 5% / 9% | 273,793 | 3,573.8 | 2,880 – 4,623.7 | 1,000 Topaz Bolts | 733.46 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Iron 2H Crossbow | 0.034 | 0.034 – 0.035 | 0.028 – 0.04 | 0.3 | 4% / 89% | 302,254 | 3,945.2 | 3,179.4 – 5,124 | 1,000 Topaz Bolts | 792.84 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Iron 2H Crossbow | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.2 | 6% / 91% | 241,143 | 3,147.6 | 2,536.5 – 4,050.6 | 1,000 Topaz Bolts | 688.09 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Iron 2H Crossbow | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 0.3 | 5% / 89% | 305,099 | 3,982.4 | 3,209.3 – 5,167.6 | 1,000 Topaz Bolts | 796.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Iron 2H Crossbow | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 0.3 | 4% / 92% | 362,708 | 4,734.3 | 3,815.3 – 6,092.5 | 1,000 Topaz Bolts | 916.26 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.024 | 0 – 0.031 | — | 4% / 91% |  |  | 2,381.6 – 3,798.2 | 0 Topaz Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.018 | 0 – 0.024 | — | 3% / 9% |  |  | 2,604.1 – 4,177.5 | 0 Topaz Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Iron 2H Crossbow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 3% / 92% | 243,938 | 3,184.1 | 2,565.8 – 4,097.6 | 1,000 Topaz Bolts | 673.79 | Storm Valley |
| Storm Elemental | 92 | Powerful | Iron 2H Crossbow | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.3 | 4% / 91% | 207,547 | 2,709.1 | 2,183.2 – 3,493.6 | 1,000 Topaz Bolts | 622.34 | Storm Valley |
| Storm Fang | 92 | Powerful | Iron 2H Crossbow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.2 | 2% / 9% | 298,182 | 3,892.1 | 3,136.5 – 5,036.4 | 1,000 Topaz Bolts | 823.55 | Storm Valley |
| Storm Lynx | 92 | Powerful | Iron 2H Crossbow | 0.026 | 0.026 – 0.028 | 0.021 – 0.031 | 0.2 | 3% / 92% | 275,962 | 3,602.1 | 2,902.8 – 4,635.4 | 1,000 Topaz Bolts | 769.03 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Iron 2H Crossbow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.2 | 2% / 92% | 324,026 | 4,229.4 | 3,408.3 – 5,442.9 | 1,000 Topaz Bolts | 817.09 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Iron 2H Crossbow | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 3% / 9% | 265,289 | 3,462.8 | 2,790.5 – 4,480.7 | 1,000 Topaz Bolts | 661.69 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Iron 2H Crossbow | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.3 | 4% / 9% | 265,602 | 3,466.8 | 2,793.8 – 4,485.7 | 1,000 Topaz Bolts | 743.9 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.048 | 0 – 0.063 | — | 6% / 92% |  |  | 2,494.8 – 3,977.4 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.065 | 0 – 0.086 | — | 7% / 9% |  |  | 2,416.1 – 3,856 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Iron 2H Crossbow | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.3 | 4% / 91% | 315,676 | 4,120.4 | 3,320.6 – 5,306.1 | 1,000 Topaz Bolts | 803.49 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Iron 2H Crossbow | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.1 | 3% / 9% | 240,760 | 3,142.6 | 2,532.4 – 4,066.7 | 1,000 Topaz Bolts | 663.06 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.04 | 0 – 0.052 | — | 6% / 9% |  |  | 2,491.8 – 4,006.9 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.057 | 0 – 0.074 | — | 7% / 92% |  |  | 2,513.2 – 4,006.8 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.059 | 0 – 0.077 | — | 7% / 91% |  |  | 1,958.1 – 3,123.6 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Iron 2H Crossbow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.1 | 3% / 9% | 307,916 | 4,019.2 | 3,238.8 – 5,200.9 | 1,000 Topaz Bolts | 805 | Drowned Abyss |
| Drowned One | 95 | Powerful | Iron 2H Crossbow | 0.056 | 0.054 – 0.058 | 0.045 – 0.065 | 0.3 | 6% / 91% | 300,863 | 3,927.1 | 3,164.8 – 5,060.9 | 1,000 Topaz Bolts | 800.82 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Iron 2H Crossbow | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 92% | 247,530 | 3,230.9 | 2,603.6 – 4,157.9 | 1,000 Topaz Bolts | 721.01 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Iron 2H Crossbow | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 0.3 | 6% / 91% | 262,232 | 3,422.8 | 2,758.4 – 4,407.7 | 1,000 Topaz Bolts | 695.83 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Iron 2H Crossbow | 0.025 | 0.024 – 0.025 | 0.02 – 0.029 | 0 | 3% / 92% | 159,599 | 2,083.2 | 1,678.7 – 2,680.9 | 1,000 Topaz Bolts | 457.05 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Willow Bow | 0.602 | 0.587 – 0.681 | 0.467 – 1.028 | 387.1 | 84% / 12% | 152 | 2 | 1.5 – 2.8 | 726 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Willow Bow | 0.617 | 0.602 – 0.702 | 0.479 – 1.091 | 396.5 | 82% / 14% | 138 | 1.8 | 1.4 – 2.5 | 715 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Willow Bow | 0.637 | 0.62 – 0.724 | 0.491 – 1.181 | 409.6 | 84% / 12% | 66 | 0.9 | 0.7 – 1.2 | 699 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Willow Bow | 0.826 | 0.808 – 0.904 | 0.671 – 1.147 | 265.5 | 77% / 18% | 626 | 8.2 | 6.3 – 10.8 | 875 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Willow Bow | 0.898 | 0.878 – 0.992 | 0.724 – 1.25 | 288.5 | 78% / 21% | 405 | 5.3 | 4.1 – 7 | 847 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Willow Bow | 0.899 | 0.884 – 0.972 | 0.739 – 1.195 | 231.2 | 76% / 22% | 960 | 12.5 | 9.8 – 16.5 | 917 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Willow Bow | 1.052 | 1.035 – 1.136 | 0.867 – 1.377 | 225.5 | 72% / 23% | 1,095 | 14.3 | 11.2 – 18.8 | 924 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Willow Bow | 0.639 | 0.63 – 0.686 | 0.532 – 0.844 | 164.3 | 5% / 33% | 3,884 | 50.7 | 39.6 – 66 | 999 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Willow Bow | 0.902 | 0.888 – 0.958 | 0.752 – 1.115 | 165.7 | 66% / 3% | 2,257 | 29.5 | 23 – 38.3 | 997 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Willow Bow | 0.706 | 0.697 – 0.759 | 0.589 – 0.928 | 151.3 | 49% / 51% | 6,748 | 88.1 | 69.4 – 114.4 | 1,015 Iron Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Willow Bow | 0.689 | 0.68 – 0.72 | 0.571 – 0.802 | 55.4 | 5% / 47% | 6,298 | 82.2 | 66.1 – 107 | 1,132 Iron Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Willow Bow | 0.624 | 0.618 – 0.66 | 0.518 – 0.766 | 100.3 | 42% / 38% | 5,372 | 70.1 | 55.6 – 90.4 | 1,077 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Willow Bow | 0.826 | 0.815 – 0.883 | 0.689 – 1.045 | 151.7 | 51% / 44% | 6,098 | 79.6 | 62.7 – 103.3 | 1,014 Iron Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Willow Bow | 0.863 | 0.851 – 0.907 | 0.712 – 1.03 | 85.4 | 46% / 55% | 13,803 | 180.2 | 143.2 – 233.9 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Willow Bow | 0.589 | 0.582 – 0.62 | 0.488 – 0.704 | 75.7 | 34% / 71% | 31,454 | 410.6 | 328.1 – 535.6 | 1,107 Iron Arrows | 0 | Slime Forest |
| Bee | 23 | Long-Range | Willow Bow | 0.361 | 0.359 – 0.382 | 0.299 – 0.431 | 33.1 | 2% / 7% | 49,972 | 652.3 | 524.2 – 856 | 1,159 Iron Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Willow Bow | 0.668 | 0.661 – 0.699 | 0.556 – 0.785 | 57.2 | 4% / 58% | 16,313 | 212.9 | 171.2 – 276.9 | 1,130 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Willow Bow | 0.376 | 0.374 – 0.399 | 0.312 – 0.449 | 48.3 | 24% / 63% | 32,095 | 418.9 | 336.5 – 547.4 | 1,141 Iron Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Willow Bow | 0.444 | 0.438 – 0.463 | 0.363 – 0.517 | 19 | 3% / 7% | 28,316 | 369.6 | 299.1 – 484.7 | 1,177 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Willow Bow | 0.226 | 0.224 – 0.237 | 0.186 – 0.266 | 15.3 | 12% / 76% | 64,194 | 837.9 | 677.6 – 1,100.4 | 1,181 Iron Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Willow Bow | 0.478 | 0.474 – 0.505 | 0.396 – 0.57 | 34.1 | 25% / 69% | 31,332 | 409 | 328.6 – 537.1 | 1,158 Iron Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Willow Bow | 0.476 | 0.473 – 0.501 | 0.394 – 0.563 | 43.7 | 25% / 69% | 38,366 | 500.8 | 402.1 – 655.5 | 1,147 Iron Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Willow Bow | 0.213 | 0.212 – 0.226 | 0.176 – 0.255 | 22.8 | 12% / 78% | 45,719 | 596.8 | 481.5 – 781.4 | 1,172 Iron Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Willow Bow | 0.36 | 0.355 – 0.376 | 0.296 – 0.42 | 20.1 | 2% / 8% | 81,932 | 1,069.4 | 865 – 1,401.9 | 1,175 Iron Arrows | 31.21 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Willow Bow | 0.261 | 0.257 – 0.273 | 0.214 – 0.304 | 13.9 | 14% / 81% | 57,747 | 753.8 | 609.4 – 989 | 1,183 Iron Arrows | 36.96 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Willow Bow | 0.387 | 0.385 – 0.408 | 0.321 – 0.46 | 35.6 | 2% / 74% | 44,371 | 579.2 | 465.1 – 760.1 | 1,156 Iron Arrows | 4.52 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Willow Bow | 0.25 | 0.246 – 0.26 | 0.204 – 0.29 | 12.8 | 15% / 73% | 44,202 | 577 | 466.3 – 756.4 | 1,184 Iron Arrows | 4.21 | Murkwoods |
| Treant | 36 | Long-Range | Willow Bow | 0 | 0 – 0.459 | 0 – 0.604 | — | 3% / 81% |  |  | 334.9 – 550.3 | 0 Iron Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Willow Bow | 0.189 | 0.186 – 0.197 | 0.154 – 0.22 | 9 | 11% / 75% | 88,804 | 1,159.1 | 936 – 1,515.7 | 1,189 Iron Arrows | 111.97 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Willow Bow | 0.19 | 0.187 – 0.199 | 0.155 – 0.222 | 10.6 | 12% / 75% | 58,588 | 764.7 | 617.9 – 1,001.1 | 1,187 Iron Arrows | 85.06 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Willow Bow | 0.772 | 0.762 – 0.8 | 0.633 – 0.895 | 33.1 | 49% / 74% | 63,977 | 835.1 | 671.1 – 1,095.9 | 1,160 Iron Arrows | 147.2 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Willow Bow | 0.192 | 0.199 – 0.22 | 0.165 – 0.345 | 8.2 | 17% / 78% | 53,866 | 703.1 | 567.4 – 919.1 | 1,190 Iron Arrows | 26.09 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Willow Bow | 0.19 | 0.188 – 0.199 | 0.156 – 0.222 | 7.7 | 11% / 83% | 88,772 | 1,158.7 | 935.4 – 1,513.8 | 1,191 Iron Arrows | 225.11 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Willow Bow | 0.135 | 0.133 – 0.141 | 0.11 – 0.157 | 5.8 | 8% / 77% | 83,151 | 1,085.3 | 875.8 – 1,419.7 | 1,193 Iron Arrows | 174.11 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Willow Bow | 0.31 | 0.306 – 0.324 | 0.254 – 0.362 | 14.8 | 16% / 78% | 52,280 | 682.4 | 551.8 – 895.9 | 1,182 Iron Arrows | 35.72 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Willow Bow | 0.19 | 0.187 – 0.198 | 0.155 – 0.221 | 9.4 | 11% / 83% | 61,880 | 807.7 | 652.3 – 1,055.5 | 1,188 Iron Arrows | 51.34 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Willow Bow | 0.189 | 0.186 – 0.197 | 0.154 – 0.22 | 7.6 | 12% / 77% | 55,066 | 718.8 | 580.2 – 939.7 | 1,191 Iron Arrows | 35.24 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Willow Bow | 0.173 | 0.171 – 0.18 | 0.141 – 0.201 | 7.4 | 1% / 83% | 68,332 | 891.9 | 720 – 1,165 | 1,191 Iron Arrows | 88.51 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Willow Bow | 0.294 | 0.29 – 0.307 | 0.241 – 0.343 | 11.5 | 16% / 81% | 105,428 | 1,376.1 | 1,112.2 – 1,802.5 | 1,186 Iron Arrows | 204.22 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Willow Bow | 0.081 | 0.079 – 0.084 | 0.065 – 0.094 | 1.3 | 7% / 86% | 84,837 | 1,107.4 | 892.6 – 1,440.4 | 1,198 Iron Arrows | 192.88 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Willow Bow | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 5 | 12% / 86% | 94,084 | 1,228 | 990.7 – 1,601.4 | 1,194 Iron Arrows | 214.99 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Willow Bow | 0.15 | 0.148 – 0.157 | 0.122 – 0.175 | 6.9 | 9% / 77% | 79,242 | 1,034.3 | 834.8 – 1,352.5 | 1,192 Iron Arrows | 174.95 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Willow Bow | 0.259 | 0.255 – 0.27 | 0.211 – 0.3 | 9.2 | 15% / 84% | 100,739 | 1,314.9 | 1,061.9 – 1,717.1 | 1,189 Iron Arrows | 268.52 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Willow Bow | 0.113 | 0.117 – 0.129 | 0.097 – 0.187 | 5.8 | 1% / 84% | 106,724 | 1,393 | 1,122.9 – 1,818.8 | 1,193 Iron Arrows | 263.93 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Willow Bow | 0.243 | 0.24 – 0.254 | 0.198 – 0.283 | 8.9 | 13% / 81% | 60,239 | 786.3 | 634.9 – 1,028.1 | 1,189 Iron Arrows | 69.73 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Willow Bow | 0 | 0 – 0.206 | 0 – 0.274 | — | 16% / 77% |  |  | 501.3 – 830.5 | 0 Iron Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Willow Bow | 0.186 | 0.183 – 0.194 | 0.151 – 0.216 | 6.3 | 11% / 84% | 64,799 | 845.8 | 682.6 – 1,104 | 1,192 Iron Arrows | 61.54 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Willow Bow | 0.14 | 0.138 – 0.145 | 0.114 – 0.162 | 4.7 | 9% / 78% | 81,555 | 1,064.5 | 858.8 – 1,392.8 | 1,194 Iron Arrows | 220.98 | Silted Oasis |
| Sailfish | 48 | Long-Range | Willow Bow | 0.086 | 0.089 – 0.099 | 0.075 – 0.138 | 4 | 8% / 79% | 106,241 | 1,386.7 | 1,116.8 – 1,813.6 | 1,195 Iron Arrows | 275.68 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Willow Bow | 0.116 | 0.114 – 0.121 | 0.094 – 0.135 | 3.5 | 7% / 86% | 105,198 | 1,373.1 | 1,107.4 – 1,788.9 | 1,196 Iron Arrows | 258.39 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Willow Bow | 0.099 | 0.102 – 0.112 | 0.085 – 0.153 | 3.4 | 9% / 8% | 77,387 | 1,010.1 | 813.6 – 1,320.5 | 1,196 Iron Arrows | 163.22 | Misty Thicket |
| Wolf | 50 | Long-Range | Willow Bow | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 4.3 | 8% / 79% | 79,607 | 1,039.1 | 838.2 – 1,359.2 | 1,195 Iron Arrows | 145.06 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Willow Bow | 0.092 | 0.096 – 0.105 | 0.079 – 0.142 | 3.6 | 9% / 81% | 124,410 | 1,623.9 | 1,308 – 2,123.2 | 1,196 Iron Arrows | 352.11 | Crescent Lake |
| Wyvern | 51 | Long-Range | Willow Bow | 0.14 | 0.137 – 0.145 | 0.114 – 0.163 | 2.8 | 1% / 82% | 90,267 | 1,178.2 | 950 – 1,538.1 | 1,197 Iron Arrows | 216.14 | Dragon's Pass |
| Harpy | 52 | Long-Range | Willow Bow | 0.16 | 0.158 – 0.167 | 0.13 – 0.186 | 4.6 | 1% / 86% | 111,304 | 1,452.8 | 1,172 – 1,894 | 1,194 Iron Arrows | 267.53 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Willow Bow | 0.075 | 0.074 – 0.078 | 0.061 – 0.088 | 3.4 | 4% / 86% | 145,603 | 1,900.5 | 1,532.7 – 2,475.7 | 1,196 Iron Arrows | 415.22 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Willow Bow | 0.126 | 0.124 – 0.132 | 0.103 – 0.147 | 3.5 | 8% / 82% | 91,412 | 1,193.2 | 962.3 – 1,559.5 | 1,196 Iron Arrows | 202.33 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Willow Bow | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.9 | 2% / 8% | 117,474 | 1,533.4 | 1,235.9 – 2,002.9 | 1,199 Iron Arrows | 354.8 | Sea Cliffside |
| Culfish | 54 | Long-Range | Willow Bow | 0.132 | 0.137 – 0.152 | 0.114 – 0.22 | 4.9 | 11% / 83% | 114,924 | 1,500.1 | 1,208.6 – 1,958.5 | 1,194 Iron Arrows | 315.22 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Willow Bow | 0.207 | 0.204 – 0.217 | 0.17 – 0.243 | 13.3 | 11% / 85% | 136,261 | 1,778.6 | 1,437.7 – 2,322 | 1,184 Iron Arrows | 387.94 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Willow Bow | 0 | 0 – 0.25 | 0 – 0.329 | — | 17% / 83% |  |  | 719.8 – 1,192.9 | 0 Iron Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Willow Bow | 0.099 | 0.098 – 0.104 | 0.081 – 0.115 | 2.7 | 7% / 81% | 117,129 | 1,528.9 | 1,232.8 – 1,997.7 | 1,197 Iron Arrows | 321.56 | Towering Divide |
| Green Dragon | 55 | Long-Range | Willow Bow | 0.135 | 0.132 – 0.14 | 0.11 – 0.157 | 2.4 | 9% / 88% | 138,955 | 1,813.7 | 1,462.3 – 2,361 | 1,197 Iron Arrows | 415.36 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Willow Bow | 0.217 | 0.213 – 0.226 | 0.176 – 0.252 | 5.5 | 13% / 84% | 80,300 | 1,048.1 | 845.7 – 1,367.3 | 1,193 Iron Arrows | 176.56 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Willow Bow | 0.095 | 0.094 – 0.099 | 0.077 – 0.111 | 2.5 | 6% / 87% | 144,694 | 1,888.7 | 1,522.8 – 2,458.8 | 1,197 Iron Arrows | 435.63 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Willow Bow | 0.067 | 0.069 – 0.075 | 0.057 – 0.105 | 2.2 | 7% / 82% | 116,892 | 1,525.8 | 1,229.1 – 1,992 | 1,197 Iron Arrows | 346.05 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Willow Bow | 0.144 | 0.141 – 0.15 | 0.117 – 0.167 | 3.2 | 9% / 88% | 131,778 | 1,720.1 | 1,387.1 – 2,240.4 | 1,196 Iron Arrows | 398.17 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Willow Bow | 0 | 0 – 0.111 | 0 – 0.145 | — | 9% / 83% |  |  | 1,454.1 – 2,414.8 | 0 Iron Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Willow Bow | 0.16 | 0.157 – 0.166 | 0.13 – 0.185 | 2.6 | 1% / 84% | 125,429 | 1,637.2 | 1,320.1 – 2,137.2 | 1,197 Iron Arrows | 384.53 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Willow Bow | 0.107 | 0.105 – 0.112 | 0.087 – 0.124 | 2.3 | 8% / 85% | 100,398 | 1,310.5 | 1,056.6 – 1,710.7 | 1,197 Iron Arrows | 274.77 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Willow Bow | 0 | 0 – 0.2 | 0 – 0.264 | — | 15% / 88% |  |  | 1,081.4 – 1,736 | 0 Iron Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Willow Bow | 0 | 0 – 0.112 | 0 – 0.147 | — | 1% / 83% |  |  | 1,253.3 – 2,081.1 | 0 Iron Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Willow Bow | 0 | 0 – 0.169 | 0 – 0.222 | — | 12% / 86% |  |  | 1,437.1 – 2,357.6 | 0 Iron Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Willow Bow | 0.063 | 0.064 – 0.069 | 0.054 – 0.085 | 1.3 | 6% / 84% | 149,545 | 1,952 | 1,573 – 2,548.1 | 1,198 Iron Arrows | 464.21 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Willow Bow | 0.132 | 0.136 – 0.147 | 0.114 – 0.188 | 2.8 | 11% / 86% | 144,485 | 1,885.9 | 1,519.5 – 2,454.9 | 1,197 Iron Arrows | 444.79 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Willow Bow | 0.068 | 0.069 – 0.075 | 0.058 – 0.095 | 1.4 | 6% / 88% | 132,966 | 1,735.6 | 1,398.5 – 2,257.4 | 1,198 Iron Arrows | 411.56 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Willow Bow | 0.172 | 0.169 – 0.179 | 0.139 – 0.199 | 3.7 | 11% / 86% | 132,940 | 1,735.2 | 1,399.5 – 2,260.8 | 1,196 Iron Arrows | 411.39 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Willow Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0.5 | 5% / 87% | 126,283 | 1,648.3 | 1,328.4 – 2,143 | 1,199 Iron Arrows | 370.29 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Willow Bow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 1.3 | 5% / 86% | 175,098 | 2,285.5 | 1,842.3 – 2,972.9 | 1,198 Iron Arrows | 542.79 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Willow Bow | 0.104 | 0.107 – 0.116 | 0.089 – 0.149 | 2.1 | 9% / 86% | 149,726 | 1,954.3 | 1,574.7 – 2,542.9 | 1,197 Iron Arrows | 463.61 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Willow Bow | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1.5 | 5% / 84% | 155,166 | 2,025.3 | 1,632.6 – 2,644.2 | 1,198 Iron Arrows | 475.89 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Willow Bow | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.4 | 7% / 89% | 174,169 | 2,273.4 | 1,832.5 – 2,938.3 | 1,198 Iron Arrows | 540.55 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Willow Bow | 0.062 | 0.06 – 0.064 | 0.05 – 0.071 | 1.1 | 4% / 89% | 179,351 | 2,341 | 1,887 – 3,030 | 1,199 Iron Arrows | 556.16 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Willow Bow | 0 | 0 – 0.134 | 0 – 0.176 | — | 11% / 9% |  |  | 1,719 – 2,759.8 | 0 Iron Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Willow Bow | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 1.1 | 4% / 89% | 169,762 | 2,215.9 | 1,786 – 2,864.9 | 1,199 Iron Arrows | 527.31 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Willow Bow | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 1.9 | 8% / 89% | 179,319 | 2,340.6 | 1,886.9 – 3,040.1 | 1,198 Iron Arrows | 552.47 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Willow Bow | 0.043 | 0.043 – 0.045 | 0.035 – 0.05 | 0.7 | 4% / 86% | 161,169 | 2,103.7 | 1,695.5 – 2,735.3 | 1,199 Iron Arrows | 495.98 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Willow Bow | 0.111 | 0.108 – 0.115 | 0.09 – 0.128 | 1.8 | 8% / 87% | 131,844 | 1,720.9 | 1,387.3 – 2,239.3 | 1,198 Iron Arrows | 405.74 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Willow Bow | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.6 | 3% / 86% | 195,701 | 2,554.4 | 2,058.7 – 3,321.2 | 1,199 Iron Arrows | 604.81 | Desert Plains |
| Sea Drake | 70 | Long-Range | Willow Bow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.3 | 2% / 85% | 178,694 | 2,332.4 | 1,879.7 – 3,031.8 | 1,200 Iron Arrows | 552.12 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Willow Bow | 0 | 0 – 0.101 | 0 – 0.133 | — | 1% / 87% |  |  | 1,600 – 2,613.5 | 0 Iron Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Willow Bow | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.9 | 5% / 85% | 164,688 | 2,149.6 | 1,732.6 – 2,795.4 | 1,199 Iron Arrows | 510.5 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Willow Bow | 0.102 | 0.1 – 0.105 | 0.083 – 0.118 | 1.5 | 7% / 87% | 143,857 | 1,877.7 | 1,513.6 – 2,442.8 | 1,198 Iron Arrows | 443.95 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Willow Bow | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 1.1 | 7% / 86% | 176,684 | 2,306.2 | 1,858.9 – 2,999.4 | 1,199 Iron Arrows | 547.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Willow Bow | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 1.3 | 7% / 87% | 145,574 | 1,900.1 | 1,531.6 – 2,471.6 | 1,198 Iron Arrows | 450.17 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Willow Bow | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 0.6 | 3% / 87% | 224,944 | 2,936.1 | 2,366.3 – 3,817.4 | 1,199 Iron Arrows | 678.92 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Willow Bow | 0.085 | 0.083 – 0.088 | 0.069 – 0.098 | 0.9 | 7% / 88% | 148,685 | 1,940.8 | 1,564.2 – 2,523.7 | 1,199 Iron Arrows | 460.13 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Willow Bow | 0 | 0 – 0.056 | 0 – 0.073 | — | 9% / 88% |  |  | 1,440 – 2,321.1 | 0 Iron Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Willow Bow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 1.2 | 7% / 89% | 177,832 | 2,321.2 | 1,871 – 3,015.2 | 1,199 Iron Arrows | 547.59 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Willow Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0.2 | 5% / 9% | 154,086 | 2,011.2 | 1,620.8 – 2,602.6 | 1,200 Iron Arrows | 477.76 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Willow Bow | 0.06 | 0.059 – 0.062 | 0.049 – 0.069 | 0.6 | 5% / 91% | 206,783 | 2,699.1 | 2,175.3 – 3,491.2 | 1,199 Iron Arrows | 631.58 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Willow Bow | 0.111 | 0.109 – 0.115 | 0.09 – 0.129 | 1.8 | 8% / 9% | 212,388 | 2,772.2 | 2,234.9 – 3,581.9 | 1,198 Iron Arrows | 656.66 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Willow Bow | 0.07 | 0.071 – 0.077 | 0.06 – 0.092 | 1 | 6% / 89% | 196,898 | 2,570.1 | 2,071.1 – 3,330.5 | 1,199 Iron Arrows | 595.94 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Willow Bow | 0.094 | 0.092 – 0.098 | 0.076 – 0.109 | 1.1 | 8% / 89% | 263,936 | 3,445.1 | 2,776.8 – 4,469.7 | 1,199 Iron Arrows | 763.81 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Willow Bow | 0 | 0 – 0.056 | 0 – 0.074 | — | 8% / 88% |  |  | 2,456.8 – 3,967.9 | 0 Iron Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Willow Bow | 0.08 | 0.081 – 0.088 | 0.069 – 0.105 | 1.1 | 7% / 89% | 178,331 | 2,327.7 | 1,875.8 – 3,025 | 1,199 Iron Arrows | 549.74 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Willow Bow | 0 | 0 – 0.07 | 0 – 0.092 | — | 7% / 9% |  |  | 1,877.1 – 3,002.6 | 0 Iron Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Willow Bow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.7 | 4% / 87% | 181,691 | 2,371.6 | 1,911.4 – 3,083.6 | 1,199 Iron Arrows | 556.33 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Willow Bow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.6 | 6% / 89% | 227,856 | 2,974.1 | 2,396.9 – 3,847.1 | 1,199 Iron Arrows | 667.75 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Willow Bow | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.3 | 3% / 91% | 219,981 | 2,871.4 | 2,313.9 – 3,707.8 | 1,200 Iron Arrows | 639.94 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Willow Bow | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.2 | 3% / 92% | 265,253 | 3,462.3 | 2,790.1 – 4,455.6 | 1,200 Iron Arrows | 764.16 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Willow Bow | 0 | 0 – 0.082 | 0 – 0.108 | — | 8% / 9% |  |  | 2,363 – 3,781.1 | 0 Iron Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Willow Bow | 0.064 | 0.064 – 0.069 | 0.054 – 0.077 | 0.6 | 6% / 9% | 87,749 | 1,145.4 | 923 – 1,481.6 | 1,199 Iron Arrows | 199.3 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Willow Bow | 0.154 | 0.15 – 0.159 | 0.125 – 0.178 | 1.6 | 14% / 91% | 267,591 | 3,492.8 | 2,815.6 – 4,495.7 | 1,198 Iron Arrows | 788.56 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Willow Bow | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.4 | 4% / 88% | 275,962 | 3,602.1 | 2,902.9 – 4,682.8 | 1,200 Iron Arrows | 779.94 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Willow Bow | 0 | 0 – 0.063 | 0 – 0.082 | — | 8% / 88% |  |  | 2,062.7 – 3,324 | 0 Iron Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Willow Bow | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.4 | 4% / 89% | 244,427 | 3,190.4 | 2,571.2 – 4,147.4 | 1,200 Iron Arrows | 673.31 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Willow Bow | 0 | 0 – 0.024 | 0 – 0.032 | — | 4% / 89% |  |  | 2,516.2 – 4,047.3 | 0 Iron Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Willow Bow | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.2 | 5% / 91% | 245,601 | 3,205.8 | 2,583.4 – 4,147.8 | 1,200 Iron Arrows | 692.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Willow Bow | 0.06 | 0.061 – 0.066 | 0.052 – 0.077 | 0.8 | 6% / 89% | 224,465 | 2,929.9 | 2,361.1 – 3,805.2 | 1,199 Iron Arrows | 650.56 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Willow Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.105 | 0.8 | 8% / 9% | 292,894 | 3,823.1 | 3,081.3 – 4,944 | 1,199 Iron Arrows | 814.48 | Windy Plains |
| Black Dragon | 85 | Long-Range | Willow Bow | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.4 | 4% / 91% | 252,378 | 3,294.2 | 2,654.8 – 4,239.2 | 1,200 Iron Arrows | 694.6 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Willow Bow | 0.04 | 0.039 – 0.042 | 0.033 – 0.047 | 0.3 | 4% / 91% | 302,975 | 3,954.7 | 3,187 – 5,089.1 | 1,200 Iron Arrows | 851.33 | Windy Plains |
| Blood Imp | 86 | Long-Range | Willow Bow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.2 | 3% / 89% | 239,240 | 3,122.7 | 2,516.5 – 4,055.2 | 1,200 Iron Arrows | 715.5 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Willow Bow | 0.045 | 0.045 – 0.047 | 0.037 – 0.053 | 0.4 | 4% / 9% | 246,170 | 3,213.2 | 2,589.5 – 4,157 | 1,200 Iron Arrows | 680.31 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Willow Bow | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 0.3 | 4% / 89% | 253,699 | 3,311.5 | 2,668.6 – 4,296.5 | 1,200 Iron Arrows | 688.27 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Willow Bow | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.1 | 2% / 89% | 269,711 | 3,520.5 | 2,837 – 4,575.6 | 1,200 Iron Arrows | 746.67 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Willow Bow | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.3 | 4% / 92% | 260,044 | 3,394.3 | 2,735.4 – 4,368 | 1,200 Iron Arrows | 706.64 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Willow Bow | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 89% | 275,081 | 3,590.6 | 2,893.4 – 4,663.2 | 1,200 Iron Arrows | 742.8 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Willow Bow | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.2 | 3% / 88% | 288,400 | 3,764.4 | 3,033.6 – 4,892.9 | 1,200 Iron Arrows | 771.67 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Willow Bow | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.1 | 2% / 91% | 278,571 | 3,636.1 | 2,930.2 – 4,679.3 | 1,200 Iron Arrows | 758.47 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Willow Bow | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.2 | 4% / 9% | 271,623 | 3,545.4 | 2,857.2 – 4,587.4 | 1,200 Iron Arrows | 742.36 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Willow Bow | 0.032 | 0.032 – 0.034 | 0.026 – 0.038 | 0.3 | 4% / 91% | 268,129 | 3,499.8 | 2,820.4 – 4,517.5 | 1,200 Iron Arrows | 715.66 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Willow Bow | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.1 | 3% / 92% | 253,298 | 3,306.2 | 2,664.3 – 4,254.9 | 1,200 Iron Arrows | 688.89 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Willow Bow | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.4 | 6% / 9% | 272,387 | 3,555.4 | 2,865.3 – 4,599.5 | 1,200 Iron Arrows | 729.69 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Willow Bow | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.2 | 3% / 88% | 300,236 | 3,918.9 | 3,158.1 – 5,093.7 | 1,200 Iron Arrows | 787.55 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Willow Bow | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.1 | 4% / 91% | 240,256 | 3,136 | 2,527.1 – 4,039.5 | 1,200 Iron Arrows | 685.56 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Willow Bow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 3% / 88% | 303,114 | 3,956.5 | 3,188.3 – 5,142.5 | 1,200 Iron Arrows | 791.45 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Willow Bow | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 2% / 92% | 361,620 | 4,720.1 | 3,803.8 – 6,074.3 | 1,200 Iron Arrows | 913.51 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Willow Bow | 0 | 0 – 0.032 | 0 – 0.043 | — | 6% / 9% |  |  | 2,370.8 – 3,790.3 | 0 Iron Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Willow Bow | 0 | 0 – 0.025 | 0 – 0.032 | — | 4% / 89% |  |  | 2,590 – 4,165.6 | 0 Iron Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Willow Bow | 0.031 | 0.03 – 0.032 | 0.025 – 0.035 | 0.1 | 4% / 92% | 243,225 | 3,174.8 | 2,558.3 – 4,085.6 | 1,200 Iron Arrows | 671.82 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Willow Bow | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.4 | 5% / 9% | 206,643 | 2,697.2 | 2,173.7 – 3,489.5 | 1,200 Iron Arrows | 619.63 | Storm Valley |
| Storm Fang | 92 | Long-Range | Willow Bow | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.2 | 3% / 89% | 296,563 | 3,871 | 3,119.4 – 5,008.9 | 1,200 Iron Arrows | 819.08 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Willow Bow | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 0.3 | 4% / 92% | 275,125 | 3,591.1 | 2,894 – 4,621.3 | 1,200 Iron Arrows | 766.69 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Willow Bow | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.2 | 3% / 92% | 322,980 | 4,215.8 | 3,397.3 – 5,425.2 | 1,200 Iron Arrows | 814.45 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Willow Bow | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.2 | 4% / 9% | 263,880 | 3,444.3 | 2,775.7 – 4,456.6 | 1,200 Iron Arrows | 658.17 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Willow Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.2 | 2% / 89% | 264,108 | 3,447.3 | 2,778.1 – 4,462.4 | 1,200 Iron Arrows | 739.71 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Willow Bow | 0 | 0 – 0.063 | 0 – 0.083 | — | 8% / 91% |  |  | 2,486.2 – 3,963.3 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Willow Bow | 0 | 0 – 0.08 | 0 – 0.104 | — | 9% / 9% |  |  | 2,404.3 – 3,851.6 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Willow Bow | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 0.4 | 5% / 91% | 314,351 | 4,103.1 | 3,306.7 – 5,305.7 | 1,200 Iron Arrows | 800.12 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Willow Bow | 0.027 | 0.026 – 0.028 | 0.021 – 0.031 | 0.1 | 4% / 9% | 239,470 | 3,125.7 | 2,518.9 – 4,044.8 | 1,200 Iron Arrows | 659.51 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Willow Bow | 0 | 0 – 0.053 | 0 – 0.07 | — | 7% / 89% |  |  | 2,476.9 – 3,982.6 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Willow Bow | 0 | 0 – 0.039 | 0 – 0.052 | — | 5% / 91% |  |  | 2,504.9 – 3,994 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Willow Bow | 0 | 0 – 0.072 | 0 – 0.094 | — | 9% / 9% |  |  | 1,948.8 – 3,118.2 | 0 Iron Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Willow Bow | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.1 | 2% / 89% | 306,230 | 3,997.1 | 3,221.1 – 5,172.7 | 1,200 Iron Arrows | 800.59 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Willow Bow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.2 | 4% / 91% | 299,640 | 3,911.1 | 3,151.8 – 5,060.8 | 1,200 Iron Arrows | 797.57 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Willow Bow | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.1 | 3% / 92% | 246,762 | 3,220.9 | 2,595.6 – 4,145 | 1,200 Iron Arrows | 718.77 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Willow Bow | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.2 | 4% / 91% | 261,181 | 3,409.1 | 2,747.3 – 4,408.1 | 1,200 Iron Arrows | 693.04 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Willow Bow | 0.031 | 0.031 – 0.032 | 0.025 – 0.036 | 0 | 4% / 91% | 159,082 | 2,076.5 | 1,673.3 – 2,672.3 | 1,200 Iron Arrows | 455.57 | Kraken's Domain (dungeon) |

### Mốc 30

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Maple Bow | 0.933 | 0.898 – 1.062 | 0.715 – 1.893 | 420.1 | 88% / 9% | 101 | 0.5 | 0.3 – 0.6 | 686 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Maple Bow | 0.957 | 0.924 – 1.089 | 0.729 – 2.051 | 430.5 | 87% / 1% | 89 | 0.4 | 0.3 – 0.6 | 673 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Maple Bow | 0.97 | 0.936 – 1.108 | 0.739 – 2.23 | 436.6 | 87% / 8% | 42 | 0.2 | 0.1 – 0.3 | 666 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Maple Bow | 1.46 | 1.418 – 1.618 | 1.176 – 2.152 | 328.5 | 84% / 13% | 369 | 1.7 | 1.3 – 2.3 | 798 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Maple Bow | 1.517 | 1.468 – 1.704 | 1.212 – 2.341 | 341.3 | 83% / 14% | 208 | 0.9 | 0.7 – 1.3 | 782 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Maple Bow | 1.64 | 1.608 – 1.808 | 1.324 – 2.254 | 295.2 | 83% / 16% | 490 | 2.2 | 1.7 – 3 | 839 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Maple Bow | 1.933 | 1.893 – 2.131 | 1.559 – 2.685 | 290 | 8% / 16% | 460 | 2.1 | 1.6 – 2.8 | 845 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Maple Bow | 1.351 | 1.327 – 1.469 | 1.106 – 1.891 | 243.3 | 66% / 23% | 2,086 | 9.4 | 7.3 – 12.4 | 902 Steel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Maple Bow | 1.789 | 1.76 – 1.927 | 1.471 – 2.295 | 230 | 78% / 21% | 1,244 | 5.6 | 4.4 – 7.4 | 919 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Maple Bow | 1.552 | 1.528 – 1.686 | 1.277 – 2.148 | 232.9 | 66% / 35% | 3,412 | 15.4 | 12.1 – 20.2 | 915 Steel Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Maple Bow | 1.854 | 1.816 – 1.93 | 1.536 – 2.152 | 104.3 | 7% / 33% | 3,642 | 16.4 | 13 – 21.2 | 1,072 Steel Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Maple Bow | 1.532 | 1.508 – 1.638 | 1.281 – 1.95 | 172.4 | 61% / 26% | 3,016 | 13.6 | 10.7 – 17.8 | 989 Steel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Maple Bow | 1.759 | 1.735 – 1.908 | 1.448 – 2.442 | 226.2 | 68% / 3% | 2,962 | 13.4 | 10.5 – 17.6 | 923 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Maple Bow | 2.019 | 1.989 – 2.147 | 1.678 – 2.477 | 139.8 | 62% / 38% | 7,376 | 33.3 | 26.4 – 43.2 | 1,029 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Maple Bow | 1.326 | 1.31 – 1.405 | 1.104 – 1.629 | 119.3 | 44% / 61% | 22,075 | 99.7 | 78.8 – 128.9 | 1,054 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Maple Bow | 1.05 | 1.04 – 1.112 | 0.873 – 1.262 | 67.5 | 32% / 58% | 34,762 | 157.1 | 126.1 – 204.2 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Maple Bow | 1.924 | 1.888 – 2.02 | 1.588 – 2.276 | 115.5 | 65% / 43% | 10,134 | 45.8 | 36.2 – 59.1 | 1,059 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Maple Bow | 1.254 | 1.239 – 1.326 | 1.043 – 1.532 | 112.9 | 46% / 5% | 21,265 | 96.1 | 75.9 – 124.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Maple Bow | 1.386 | 1.369 – 1.445 | 1.139 – 1.608 | 41.6 | 45% / 57% | 19,304 | 87.2 | 70 – 114.2 | 1,149 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Maple Bow | 0.743 | 0.737 – 0.782 | 0.615 – 0.878 | 35.2 | 21% / 67% | 48,915 | 221 | 177.5 – 290.1 | 1,157 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Maple Bow | 1.547 | 1.525 – 1.62 | 1.281 – 1.822 | 77.3 | 42% / 57% | 21,166 | 95.6 | 76.4 – 124.8 | 1,105 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Maple Bow | 1.453 | 1.433 – 1.535 | 1.201 – 1.761 | 93.4 | 42% / 57% | 25,712 | 116.2 | 92.1 – 149.9 | 1,086 Steel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Maple Bow | 0.691 | 0.687 – 0.733 | 0.578 – 0.832 | 51.8 | 21% / 7% | 35,650 | 161.1 | 129.4 – 210 | 1,137 Steel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Maple Bow | 0.867 | 0.86 – 0.913 | 0.718 – 1.017 | 33.9 | 25% / 74% | 66,417 | 300.1 | 241.1 – 394 | 1,158 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Maple Bow | 0.796 | 0.789 – 0.835 | 0.656 – 0.931 | 29.9 | 23% / 74% | 47,017 | 212.4 | 170.9 – 278.2 | 1,164 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Maple Bow | 1.176 | 1.164 – 1.242 | 0.975 – 1.438 | 75.6 | 35% / 65% | 32,548 | 147.1 | 117.5 – 191.8 | 1,108 Steel Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Maple Bow | 0.933 | 0.922 – 0.973 | 0.768 – 1.085 | 33.6 | 29% / 63% | 34,641 | 156.5 | 125.8 – 205.5 | 1,159 Steel Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Maple Bow | 0.005 | 0.005 – 1.144 | 0.004 – 1.503 | 0.2 | 39% / 75% | 28,183 | 127.3 | 99.5 – 163.4 | 1,200 Steel Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Maple Bow | 0.721 | 0.714 – 0.756 | 0.595 – 0.842 | 24 | 23% / 67% | 71,832 | 324.6 | 261.6 – 424.7 | 1,171 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Maple Bow | 0.569 | 0.564 – 0.596 | 0.469 – 0.665 | 22.2 | 18% / 66% | 47,081 | 212.7 | 171.7 – 278.6 | 1,173 Steel Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Maple Bow | 1.882 | 1.857 – 1.966 | 1.561 – 2.191 | 56.5 | 63% / 65% | 50,455 | 228 | 183.2 – 296.6 | 1,131 Steel Arrows | 5.52 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Maple Bow | 0.559 | 0.583 – 0.647 | 0.482 – 1.148 | 16.8 | 29% / 7% | 42,680 | 192.8 | 155.6 – 251.9 | 1,180 Steel Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Maple Bow | 0.647 | 0.64 – 0.677 | 0.532 – 0.757 | 18.2 | 19% / 77% | 74,635 | 337.2 | 272.9 – 442.4 | 1,178 Steel Arrows | 15.25 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Maple Bow | 0.437 | 0.431 – 0.456 | 0.357 – 0.51 | 13.1 | 14% / 7% | 69,125 | 312.3 | 252.4 – 409.6 | 1,184 Steel Arrows | 3.08 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Maple Bow | 1.044 | 1.035 – 1.095 | 0.862 – 1.223 | 34.8 | 28% / 70% | 41,055 | 185.5 | 149 – 243.5 | 1,157 Steel Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Maple Bow | 0.632 | 0.627 – 0.663 | 0.521 – 0.739 | 21.9 | 18% / 77% | 51,853 | 234.3 | 189.2 – 306.9 | 1,173 Steel Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Maple Bow | 0.714 | 0.707 – 0.748 | 0.588 – 0.835 | 20.1 | 23% / 69% | 45,379 | 205 | 165.8 – 268.8 | 1,175 Steel Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Maple Bow | 0.587 | 0.58 – 0.614 | 0.483 – 0.687 | 17.6 | 17% / 78% | 57,734 | 260.9 | 211.1 – 342.3 | 1,178 Steel Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Maple Bow | 0.874 | 0.866 – 0.916 | 0.722 – 1.021 | 23.8 | 23% / 74% | 85,487 | 386.2 | 311.4 – 505.5 | 1,171 Steel Arrows | 0.24 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Maple Bow | 0.317 | 0.311 – 0.328 | 0.258 – 0.368 | 3.5 | 12% / 82% | 73,935 | 334.1 | 269.4 – 436.1 | 1,196 Steel Arrows | 6.34 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Maple Bow | 0.525 | 0.517 – 0.548 | 0.428 – 0.61 | 8.9 | 15% / 82% | 81,699 | 369.1 | 298.1 – 482.5 | 1,189 Steel Arrows | 7.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Maple Bow | 0.475 | 0.469 – 0.497 | 0.39 – 0.556 | 15.3 | 15% / 7% | 66,097 | 298.6 | 241.5 – 392.2 | 1,181 Steel Arrows | 4.88 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Maple Bow | 0.648 | 0.64 – 0.678 | 0.532 – 0.757 | 16.2 | 19% / 8% | 86,554 | 391.1 | 316.3 – 513.5 | 1,180 Steel Arrows | 30.41 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Maple Bow | 0.335 | 0.35 – 0.388 | 0.288 – 0.62 | 12.1 | 17% / 79% | 91,146 | 411.8 | 332.8 – 537.9 | 1,185 Steel Arrows | 15.59 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Maple Bow | 0.835 | 0.828 – 0.875 | 0.688 – 0.976 | 21.5 | 22% / 75% | 49,140 | 222 | 179.4 – 290.9 | 1,174 Steel Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Maple Bow | 0 | 0 – 0.628 | 0 – 0.83 | — | 24% / 7% |  |  | 144.4 – 238.2 | 0 Steel Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Maple Bow | 0.593 | 0.586 – 0.619 | 0.485 – 0.692 | 14.1 | 17% / 79% | 55,590 | 251.2 | 203.1 – 329.6 | 1,183 Steel Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Maple Bow | 0.436 | 0.43 – 0.455 | 0.356 – 0.507 | 10.3 | 14% / 7% | 68,337 | 308.8 | 249.4 – 404.1 | 1,187 Steel Arrows | 32.08 | Silted Oasis |
| Sailfish | 48 | Accurate | Maple Bow | 0.248 | 0.258 – 0.286 | 0.214 – 0.448 | 8 | 13% / 72% | 90,298 | 408 | 329.2 – 533.4 | 1,190 Steel Arrows | 27.9 | Crescent Lake |
| Plaguewing | 50 | Accurate | Maple Bow | 0.404 | 0.398 – 0.421 | 0.329 – 0.47 | 8.7 | 12% / 83% | 92,129 | 416.3 | 336.1 – 544.1 | 1,189 Steel Arrows | 15.89 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Maple Bow | 0.346 | 0.359 – 0.399 | 0.298 – 0.603 | 8.4 | 18% / 74% | 66,416 | 300.1 | 242.2 – 392.3 | 1,190 Steel Arrows | 3.84 | Misty Thicket |
| Wolf | 50 | Accurate | Maple Bow | 0.396 | 0.39 – 0.413 | 0.323 – 0.46 | 9.9 | 13% / 73% | 67,957 | 307.1 | 248 – 401.8 | 1,188 Steel Arrows | 0.58 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Maple Bow | 0.325 | 0.337 – 0.374 | 0.28 – 0.568 | 8.9 | 17% / 75% | 107,348 | 485 | 391.6 – 633.9 | 1,189 Steel Arrows | 69.53 | Crescent Lake |
| Wyvern | 51 | Accurate | Maple Bow | 0.568 | 0.558 – 0.59 | 0.462 – 0.659 | 7.9 | 19% / 77% | 78,406 | 354.3 | 286 – 463.1 | 1,190 Steel Arrows | 12.72 | Dragon's Pass |
| Harpy | 52 | Accurate | Maple Bow | 0.516 | 0.508 – 0.538 | 0.42 – 0.601 | 10.3 | 15% / 81% | 97,047 | 438.5 | 354.2 – 573.9 | 1,187 Steel Arrows | 14.53 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Maple Bow | 0.262 | 0.259 – 0.275 | 0.215 – 0.308 | 8.4 | 8% / 82% | 127,260 | 575 | 464.2 – 751.6 | 1,190 Steel Arrows | 81.56 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Maple Bow | 0.503 | 0.495 – 0.524 | 0.41 – 0.586 | 9.8 | 17% / 76% | 79,383 | 358.7 | 289.7 – 469.3 | 1,188 Steel Arrows | 7.31 | Murkwoods |
| Sea Pelican | 53 | Accurate | Maple Bow | 0.087 | 0.085 – 0.09 | 0.07 – 0.101 | 1.9 | 3% / 74% | 101,358 | 458 | 369.2 – 598.1 | 1,198 Steel Arrows | 81.74 | Sea Cliffside |
| Culfish | 54 | Accurate | Maple Bow | 0.405 | 0.42 – 0.466 | 0.348 – 0.777 | 10.4 | 2% / 78% | 97,295 | 439.6 | 355.1 – 574.1 | 1,187 Steel Arrows | 47.84 | Crescent Lake |
| Gas Ball | 54 | Accurate | Maple Bow | 0.603 | 0.6 – 0.634 | 0.499 – 0.714 | 27.1 | 17% / 8% | 115,402 | 521.4 | 419.7 – 681.6 | 1,167 Steel Arrows | 71.63 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Maple Bow | 0 | 0 – 0.854 | 0 – 1.128 | — | 29% / 78% |  |  | 210.2 – 346.8 | 0 Steel Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Maple Bow | 0.331 | 0.325 – 0.344 | 0.269 – 0.384 | 6.3 | 11% / 75% | 101,948 | 460.6 | 371.7 – 602.4 | 1,192 Steel Arrows | 56.22 | Towering Divide |
| Green Dragon | 55 | Accurate | Maple Bow | 0.355 | 0.348 – 0.369 | 0.288 – 0.411 | 4.3 | 11% / 85% | 124,148 | 560.9 | 452.5 – 731.8 | 1,195 Steel Arrows | 94.85 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Maple Bow | 0.66 | 0.651 – 0.69 | 0.541 – 0.771 | 11.7 | 19% / 79% | 68,503 | 309.5 | 250.1 – 405.5 | 1,186 Steel Arrows | 4.13 | Murkwoods |
| SeaGullwing | 56 | Accurate | Maple Bow | 0.316 | 0.312 – 0.33 | 0.257 – 0.367 | 5.9 | 1% / 83% | 127,888 | 577.8 | 466.3 – 754.4 | 1,193 Steel Arrows | 100.37 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Maple Bow | 0.186 | 0.192 – 0.213 | 0.16 – 0.334 | 4.3 | 11% / 76% | 102,187 | 461.7 | 371.9 – 604 | 1,195 Steel Arrows | 76.52 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Maple Bow | 0.38 | 0.374 – 0.396 | 0.309 – 0.441 | 6 | 12% / 85% | 117,887 | 532.6 | 429.8 – 695.1 | 1,193 Steel Arrows | 93.76 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Maple Bow | 0 | 0 – 0.352 | 0 – 0.464 | — | 14% / 78% |  |  | 444.4 – 736.7 | 0 Steel Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Maple Bow | 0.596 | 0.586 – 0.619 | 0.484 – 0.691 | 6.7 | 18% / 79% | 107,778 | 487 | 393 – 636.8 | 1,192 Steel Arrows | 90.23 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Maple Bow | 0.447 | 0.439 – 0.465 | 0.364 – 0.519 | 6.6 | 16% / 8% | 89,431 | 404.1 | 326.1 – 528.4 | 1,192 Steel Arrows | 49.28 | Desert Plains |
| Stone Elemental | 60 | Accurate | Maple Bow | 0 | 0 – 0.535 | 0 – 0.707 | — | 2% / 85% |  |  | 335.8 – 554.3 | 0 Steel Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Maple Bow | 0 | 0 – 0.374 | 0 – 0.495 | — | 15% / 78% |  |  | 383.4 – 635.4 | 0 Steel Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Maple Bow | 0.004 | 0.005 – 0.609 | 0.004 – 0.804 | 0.1 | 21% / 82% | 125,310 | 566.2 | 455.1 – 737.5 | 1,200 Steel Arrows | 105.19 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Maple Bow | 0.185 | 0.191 – 0.209 | 0.159 – 0.279 | 2.7 | 9% / 79% | 132,632 | 599.3 | 482.8 – 783 | 1,197 Steel Arrows | 125.86 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Maple Bow | 0.367 | 0.381 – 0.419 | 0.317 – 0.591 | 5.4 | 16% / 81% | 125,714 | 568 | 457.8 – 743 | 1,193 Steel Arrows | 108.61 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Maple Bow | 0.221 | 0.229 – 0.251 | 0.19 – 0.346 | 3.3 | 1% / 85% | 119,382 | 539.4 | 434.5 – 704 | 1,196 Steel Arrows | 107.77 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Maple Bow | 0.553 | 0.542 – 0.574 | 0.45 – 0.641 | 8.3 | 16% / 81% | 115,629 | 522.4 | 421.8 – 682.9 | 1,190 Steel Arrows | 102.29 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Maple Bow | 0.212 | 0.208 – 0.22 | 0.172 – 0.246 | 1.7 | 1% / 83% | 114,512 | 517.4 | 417.1 – 675.6 | 1,198 Steel Arrows | 83.72 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Maple Bow | 0.285 | 0.28 – 0.297 | 0.231 – 0.33 | 3.8 | 1% / 82% | 157,676 | 712.4 | 574.6 – 930.1 | 1,195 Steel Arrows | 152.45 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Maple Bow | 0.344 | 0.356 – 0.391 | 0.296 – 0.556 | 4.8 | 15% / 82% | 131,057 | 592.1 | 477.1 – 773.1 | 1,194 Steel Arrows | 117.44 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Maple Bow | 0.236 | 0.233 – 0.246 | 0.192 – 0.274 | 3.5 | 8% / 79% | 138,497 | 625.8 | 504.7 – 818.1 | 1,196 Steel Arrows | 119.45 | Towering Divide |
| Blue Dragon | 65 | Accurate | Maple Bow | 0.254 | 0.249 – 0.264 | 0.206 – 0.295 | 2.7 | 8% / 87% | 158,500 | 716.1 | 577.4 – 932.4 | 1,197 Steel Arrows | 156.54 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Maple Bow | 0.229 | 0.225 – 0.239 | 0.186 – 0.266 | 2.9 | 7% / 87% | 162,633 | 734.8 | 592.5 – 956.9 | 1,196 Steel Arrows | 167.79 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Maple Bow | 0 | 0 – 0.362 | 0 – 0.478 | — | 14% / 87% |  |  | 542.4 – 876.6 | 0 Steel Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Maple Bow | 0.228 | 0.224 – 0.237 | 0.185 – 0.264 | 2.8 | 7% / 87% | 154,333 | 697.3 | 562.3 – 908 | 1,197 Steel Arrows | 148.33 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Maple Bow | 0.288 | 0.283 – 0.3 | 0.234 – 0.334 | 3.5 | 1% / 86% | 162,669 | 735 | 592.8 – 957.5 | 1,196 Steel Arrows | 187.96 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Maple Bow | 0.155 | 0.152 – 0.161 | 0.126 – 0.179 | 1.8 | 6% / 82% | 146,043 | 659.9 | 532 – 861.6 | 1,198 Steel Arrows | 171.09 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Maple Bow | 0.43 | 0.421 – 0.447 | 0.349 – 0.498 | 4.8 | 13% / 83% | 116,794 | 527.7 | 425.7 – 689 | 1,194 Steel Arrows | 101.5 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Maple Bow | 0.149 | 0.146 – 0.155 | 0.121 – 0.173 | 1.6 | 6% / 83% | 177,976 | 804.1 | 648.2 – 1,049.9 | 1,198 Steel Arrows | 199.37 | Desert Plains |
| Sea Drake | 70 | Accurate | Maple Bow | 0.093 | 0.091 – 0.096 | 0.075 – 0.108 | 0.7 | 4% / 81% | 161,705 | 730.6 | 588.9 – 954.4 | 1,199 Steel Arrows | 181.19 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Maple Bow | 0 | 0 – 0.415 | 0 – 0.546 | — | 19% / 84% |  |  | 504.6 – 837 | 0 Steel Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Maple Bow | 0.189 | 0.185 – 0.196 | 0.153 – 0.219 | 2 | 7% / 81% | 148,570 | 671.3 | 541.2 – 876.7 | 1,198 Steel Arrows | 156.08 | Glowing Depths |
| Glowsquid | 72 | Accurate | Maple Bow | 0.398 | 0.39 – 0.413 | 0.323 – 0.462 | 4.1 | 13% / 84% | 127,991 | 578.3 | 466.4 – 755 | 1,195 Steel Arrows | 113.48 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Maple Bow | 0.342 | 0.335 – 0.354 | 0.278 – 0.396 | 3.3 | 13% / 83% | 160,535 | 725.3 | 584.9 – 946.9 | 1,196 Steel Arrows | 174.37 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Maple Bow | 0.376 | 0.369 – 0.391 | 0.306 – 0.437 | 3.5 | 12% / 84% | 129,874 | 586.8 | 473.2 – 766.1 | 1,196 Steel Arrows | 116.62 | Glowing Depths |
| Sand Drake | 73 | Accurate | Maple Bow | 0.139 | 0.137 – 0.144 | 0.113 – 0.162 | 1.4 | 5% / 83% | 205,040 | 926.4 | 746.8 – 1,209.4 | 1,198 Steel Arrows | 297.77 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Maple Bow | 0.339 | 0.333 – 0.352 | 0.276 – 0.394 | 2.4 | 12% / 84% | 133,002 | 600.9 | 484.5 – 784.5 | 1,197 Steel Arrows | 121.8 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Maple Bow | 0 | 0 – 0.258 | 0 – 0.338 | — | 17% / 86% |  |  | 459.6 – 761.8 | 0 Steel Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Maple Bow | 0.306 | 0.3 – 0.317 | 0.249 – 0.355 | 2.8 | 1% / 86% | 160,027 | 723 | 583 – 941.5 | 1,197 Steel Arrows | 181.97 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Maple Bow | 0.198 | 0.194 – 0.205 | 0.161 – 0.229 | 0.5 | 9% / 87% | 139,834 | 631.8 | 509.2 – 821.4 | 1,199 Steel Arrows | 129.71 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Maple Bow | 0.168 | 0.165 – 0.174 | 0.137 – 0.195 | 1.2 | 7% / 89% | 190,890 | 862.5 | 695.2 – 1,120.4 | 1,199 Steel Arrows | 248.44 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Maple Bow | 0.381 | 0.374 – 0.397 | 0.31 – 0.442 | 4.3 | 13% / 88% | 195,388 | 882.8 | 712.1 – 1,150.7 | 1,195 Steel Arrows | 214.35 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Maple Bow | 0.21 | 0.216 – 0.234 | 0.181 – 0.304 | 2 | 9% / 86% | 177,929 | 803.9 | 647.8 – 1,046 | 1,198 Steel Arrows | 248.23 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Maple Bow | 0.376 | 0.368 – 0.389 | 0.305 – 0.436 | 2.9 | 13% / 86% | 238,518 | 1,077.7 | 869 – 1,403.4 | 1,196 Steel Arrows | 399.92 | Windy Plains |
| Baby Wurm | 79 | Accurate | Maple Bow | 0 | 0 – 0.257 | 0 – 0.337 | — | 16% / 85% |  |  | 784.9 – 1,304.5 | 0 Steel Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Maple Bow | 0.239 | 0.245 – 0.266 | 0.206 – 0.348 | 2.4 | 11% / 86% | 161,022 | 727.5 | 586.2 – 946.8 | 1,197 Steel Arrows | 185.28 | Dreary Barrens |
| Nightwing | 79 | Accurate | Maple Bow | 0.001 | 0.001 – 0.268 | 0.001 – 0.351 | 0 | 12% / 88% | 171,728 | 775.9 | 623.7 – 1,008.5 | 1,200 Steel Arrows | 210.88 | Dreary Barrens |
| Vampire | 79 | Accurate | Maple Bow | 0.214 | 0.21 – 0.222 | 0.174 – 0.248 | 2.2 | 9% / 84% | 166,904 | 754.1 | 608 – 984.6 | 1,197 Steel Arrows | 214.89 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Maple Bow | 0.231 | 0.226 – 0.239 | 0.187 – 0.268 | 1.4 | 9% / 87% | 206,941 | 935 | 753.7 – 1,216.3 | 1,198 Steel Arrows | 336.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Maple Bow | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.8 | 5% / 89% | 203,776 | 920.7 | 742.1 – 1,194.4 | 1,199 Steel Arrows | 340.64 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Maple Bow | 0.1 | 0.098 – 0.103 | 0.081 – 0.116 | 0.6 | 5% / 91% | 250,154 | 1,130.3 | 910.9 – 1,454.4 | 1,199 Steel Arrows | 430.32 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Maple Bow | 0 | 0 – 0.288 | 0 – 0.379 | — | 13% / 88% |  |  | 754.4 – 1,215.6 | 0 Steel Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Maple Bow | 0.205 | 0.207 – 0.225 | 0.177 – 0.264 | 1.2 | 9% / 87% | 58,925 | 266.2 | 214.6 – 346.3 | 1,198 Steel Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Maple Bow | 0.216 | 0.212 – 0.224 | 0.176 – 0.251 | 1.6 | 9% / 89% | 248,687 | 1,123.6 | 905.8 – 1,452.1 | 1,198 Steel Arrows | 401.35 | Windy Plains |
| Elder Vampire | 82 | Accurate | Maple Bow | 0.188 | 0.184 – 0.195 | 0.153 – 0.219 | 1.4 | 8% / 85% | 254,399 | 1,149.4 | 926.5 – 1,500.4 | 1,198 Steel Arrows | 452.06 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Maple Bow | 0 | 0 – 0.277 | 0 – 0.363 | — | 15% / 86% |  |  | 660.7 – 1,093.9 | 0 Steel Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Maple Bow | 0.191 | 0.187 – 0.198 | 0.155 – 0.221 | 1.2 | 9% / 86% | 226,407 | 1,023 | 824.6 – 1,330.6 | 1,198 Steel Arrows | 413.53 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Maple Bow | 0 | 0 – 0.094 | 0 – 0.122 | — | 7% / 87% |  |  | 811.2 – 1,329.7 | 0 Steel Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Maple Bow | 0.143 | 0.143 – 0.153 | 0.121 – 0.172 | 0.5 | 7% / 89% | 225,264 | 1,017.8 | 820.2 – 1,323.1 | 1,199 Steel Arrows | 397.44 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Maple Bow | 0.218 | 0.224 – 0.242 | 0.188 – 0.309 | 2 | 1% / 86% | 203,802 | 920.8 | 742 – 1,198.1 | 1,198 Steel Arrows | 341.4 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Maple Bow | 0.312 | 0.305 – 0.323 | 0.253 – 0.362 | 2 | 12% / 87% | 267,020 | 1,206.5 | 972.6 – 1,570.1 | 1,198 Steel Arrows | 479.56 | Windy Plains |
| Black Dragon | 85 | Accurate | Maple Bow | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 0.7 | 5% / 9% | 235,306 | 1,063.2 | 856.9 – 1,375 | 1,199 Steel Arrows | 428.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Maple Bow | 0.164 | 0.16 – 0.169 | 0.133 – 0.19 | 1 | 7% / 89% | 281,887 | 1,273.6 | 1,026.6 – 1,646.9 | 1,199 Steel Arrows | 502.38 | Windy Plains |
| Blood Imp | 86 | Accurate | Maple Bow | 0.12 | 0.117 – 0.124 | 0.098 – 0.139 | 0.7 | 6% / 86% | 222,563 | 1,005.6 | 810.5 – 1,307.5 | 1,199 Steel Arrows | 344.26 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Maple Bow | 0.196 | 0.191 – 0.203 | 0.159 – 0.227 | 1.1 | 8% / 88% | 225,248 | 1,017.7 | 820.3 – 1,323.7 | 1,199 Steel Arrows | 407 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Maple Bow | 0.161 | 0.158 – 0.167 | 0.131 – 0.187 | 0.9 | 8% / 86% | 236,012 | 1,066.4 | 859.5 – 1,386.7 | 1,199 Steel Arrows | 435.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Maple Bow | 0.074 | 0.072 – 0.076 | 0.06 – 0.086 | 0.4 | 4% / 86% | 250,978 | 1,134 | 913.9 – 1,474.2 | 1,200 Steel Arrows | 455.75 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Maple Bow | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 0.6 | 5% / 9% | 243,120 | 1,098.5 | 885.3 – 1,420.9 | 1,199 Steel Arrows | 447.18 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Maple Bow | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 0.3 | 4% / 86% | 256,347 | 1,158.2 | 933.4 – 1,505.6 | 1,200 Steel Arrows | 474.34 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Maple Bow | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.5 | 5% / 85% | 267,544 | 1,208.8 | 974.2 – 1,571.6 | 1,199 Steel Arrows | 497.23 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Maple Bow | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.4 | 4% / 9% | 260,365 | 1,176.4 | 948.1 – 1,521.9 | 1,200 Steel Arrows | 479.01 | Bloodlands |
| Blood Summoner | 90 | Accurate | Maple Bow | 0.167 | 0.163 – 0.172 | 0.135 – 0.193 | 0.8 | 7% / 88% | 249,651 | 1,128 | 909.1 – 1,466.7 | 1,199 Steel Arrows | 456.14 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Maple Bow | 0.124 | 0.121 – 0.129 | 0.101 – 0.144 | 0.7 | 6% / 89% | 249,713 | 1,128.3 | 909.3 – 1,462.9 | 1,199 Steel Arrows | 463.72 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Maple Bow | 0.082 | 0.08 – 0.084 | 0.066 – 0.095 | 0.1 | 4% / 91% | 237,863 | 1,074.7 | 866.1 – 1,383.3 | 1,200 Steel Arrows | 437.83 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Maple Bow | 0.202 | 0.198 – 0.209 | 0.164 – 0.234 | 1.1 | 9% / 87% | 249,718 | 1,128.3 | 909.4 – 1,467.4 | 1,199 Steel Arrows | 462.25 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Maple Bow | 0.083 | 0.082 – 0.086 | 0.068 – 0.097 | 0.5 | 4% / 86% | 279,076 | 1,260.9 | 1,016.2 – 1,639.2 | 1,200 Steel Arrows | 521.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Maple Bow | 0.131 | 0.128 – 0.135 | 0.106 – 0.151 | 0.3 | 6% / 89% | 222,071 | 1,003.4 | 808.6 – 1,298.2 | 1,200 Steel Arrows | 386.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Maple Bow | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.4 | 4% / 86% | 281,467 | 1,271.7 | 1,024.9 – 1,653.3 | 1,200 Steel Arrows | 526.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Maple Bow | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.5 | 4% / 9% | 338,751 | 1,530.6 | 1,233.5 – 1,979.9 | 1,199 Steel Arrows | 635.11 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Maple Bow | 0 | 0 – 0.155 | 0 – 0.203 | — | 11% / 88% |  |  | 770.8 – 1,242.7 | 0 Steel Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Maple Bow | 0 | 0 – 0.119 | 0 – 0.156 | — | 7% / 87% |  |  | 838.3 – 1,367 | 0 Steel Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Maple Bow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.2 | 4% / 91% | 228,256 | 1,031.3 | 831.1 – 1,334.5 | 1,200 Steel Arrows | 414.49 | Storm Valley |
| Storm Elemental | 92 | Accurate | Maple Bow | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 1 | 7% / 88% | 190,321 | 859.9 | 693.1 – 1,118.3 | 1,199 Steel Arrows | 284.33 | Storm Valley |
| Storm Fang | 92 | Accurate | Maple Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.6 | 5% / 87% | 277,404 | 1,253.4 | 1,010.2 – 1,629.6 | 1,199 Steel Arrows | 505.42 | Storm Valley |
| Storm Lynx | 92 | Accurate | Maple Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.7 | 5% / 9% | 257,986 | 1,165.7 | 939.5 – 1,507.6 | 1,199 Steel Arrows | 464.83 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Maple Bow | 0.098 | 0.096 – 0.101 | 0.079 – 0.114 | 0.6 | 4% / 9% | 302,474 | 1,366.7 | 1,101.4 – 1,767.8 | 1,199 Steel Arrows | 567.48 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Maple Bow | 0.142 | 0.139 – 0.147 | 0.116 – 0.165 | 0.8 | 7% / 87% | 246,958 | 1,115.8 | 899.3 – 1,451 | 1,199 Steel Arrows | 462.84 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Maple Bow | 0.069 | 0.067 – 0.071 | 0.056 – 0.079 | 0.4 | 3% / 87% | 246,854 | 1,115.3 | 898.9 – 1,450 | 1,200 Steel Arrows | 444.31 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Maple Bow | 0 | 0 – 0.185 | 0 – 0.243 | — | 1% / 9% |  |  | 806.1 – 1,291.5 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Maple Bow | 0 | 0 – 0.276 | 0 – 0.362 | — | 13% / 88% |  |  | 764.9 – 1,237.7 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Maple Bow | 0.161 | 0.157 – 0.166 | 0.13 – 0.186 | 0.9 | 7% / 89% | 290,122 | 1,310.8 | 1,056.5 – 1,703.1 | 1,199 Steel Arrows | 544.44 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Maple Bow | 0.129 | 0.126 – 0.134 | 0.105 – 0.15 | 0.5 | 7% / 87% | 224,162 | 1,012.8 | 816.2 – 1,316.7 | 1,199 Steel Arrows | 409.88 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Maple Bow | 0 | 0 – 0.239 | 0 – 0.314 | — | 14% / 87% |  |  | 800.1 – 1,312.1 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Maple Bow | 0 | 0 – 0.159 | 0 – 0.208 | — | 8% / 9% |  |  | 811.5 – 1,304.2 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Maple Bow | 0 | 0 – 0.256 | 0 – 0.336 | — | 13% / 88% |  |  | 621 – 1,003.4 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Maple Bow | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 0.2 | 3% / 87% | 286,714 | 1,295.5 | 1,044 – 1,683.8 | 1,200 Steel Arrows | 535.79 | Drowned Abyss |
| Drowned One | 95 | Accurate | Maple Bow | 0.147 | 0.144 – 0.153 | 0.12 – 0.171 | 0.6 | 7% / 89% | 276,845 | 1,250.9 | 1,008.1 – 1,625.4 | 1,199 Steel Arrows | 513.27 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Maple Bow | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 0.4 | 4% / 9% | 231,434 | 1,045.7 | 842.7 – 1,352.8 | 1,200 Steel Arrows | 389.34 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Maple Bow | 0.145 | 0.142 – 0.151 | 0.118 – 0.169 | 0.5 | 7% / 89% | 241,570 | 1,091.5 | 879.6 – 1,417.8 | 1,199 Steel Arrows | 448.9 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Maple Bow | 0.117 | 0.114 – 0.12 | 0.095 – 0.135 | 0.1 | 6% / 9% | 147,790 | 667.8 | 538.1 – 864.1 | 1,200 Steel Arrows | 254.89 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Steel 2H Crossbow | 0.611 | 0.591 – 0.691 | 0.474 – 1.375 | 392.6 | 88% / 9% | 106 | 0.5 | 0.4 – 0.7 | 600 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Steel 2H Crossbow | 0.621 | 0.6 – 0.703 | 0.482 – 1.52 | 399.3 | 88% / 1% | 94 | 0.4 | 0.3 – 0.6 | 593 Sapphire Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Steel 2H Crossbow | 0.618 | 0.597 – 0.701 | 0.48 – 1.66 | 397.1 | 87% / 8% | 45 | 0.2 | 0.1 – 0.3 | 595 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Steel 2H Crossbow | 0.967 | 0.944 – 1.082 | 0.782 – 1.488 | 311 | 82% / 13% | 379 | 1.7 | 1.3 – 2.3 | 683 Sapphire Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Steel 2H Crossbow | 1.004 | 0.977 – 1.124 | 0.81 – 1.626 | 322.8 | 82% / 14% | 214 | 1 | 0.8 – 1.3 | 671 Sapphire Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Steel 2H Crossbow | 1.079 | 1.053 – 1.187 | 0.874 – 1.555 | 277.4 | 8% / 16% | 503 | 2.3 | 1.8 – 3 | 717 Sapphire Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Steel 2H Crossbow | 1.325 | 1.294 – 1.459 | 1.07 – 1.921 | 283.9 | 82% / 16% | 464 | 2.1 | 1.6 – 2.8 | 711 Sapphire Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Steel 2H Crossbow | 1.004 | 0.983 – 1.096 | 0.818 – 1.458 | 258.1 | 75% / 23% | 2,044 | 9.2 | 7.2 – 12.2 | 737 Sapphire Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Steel 2H Crossbow | 1.144 | 1.126 – 1.233 | 0.948 – 1.51 | 210.1 | 72% / 21% | 1,277 | 5.8 | 4.5 – 7.5 | 786 Sapphire Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Steel 2H Crossbow | 0.981 | 0.967 – 1.065 | 0.813 – 1.376 | 210.3 | 59% / 35% | 3,515 | 15.9 | 12.5 – 20.7 | 786 Sapphire Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Steel 2H Crossbow | 1.051 | 1.036 – 1.104 | 0.867 – 1.253 | 84.4 | 59% / 33% | 3,724 | 16.8 | 13.4 – 21.9 | 914 Sapphire Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Steel 2H Crossbow | 1.146 | 1.127 – 1.231 | 0.954 – 1.526 | 184.2 | 71% / 26% | 2,972 | 13.4 | 10.6 – 17.5 | 812 Sapphire Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Steel 2H Crossbow | 1.275 | 1.254 – 1.385 | 1.048 – 1.792 | 234.1 | 73% / 3% | 2,931 | 13.2 | 10.4 – 17.4 | 761 Sapphire Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Steel 2H Crossbow | 1.329 | 1.312 – 1.411 | 1.104 – 1.632 | 131.5 | 59% / 38% | 7,449 | 33.7 | 26.6 – 43.6 | 866 Sapphire Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Steel 2H Crossbow | 0.847 | 0.84 – 0.903 | 0.703 – 1.079 | 108.8 | 42% / 61% | 22,344 | 101 | 79.7 – 130.3 | 889 Sapphire Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Steel 2H Crossbow | 0.549 | 0.547 – 0.585 | 0.459 – 0.676 | 50.4 | 25% / 58% | 35,412 | 160 | 128.6 – 208.8 | 949 Sapphire Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Steel 2H Crossbow | 1.091 | 1.079 – 1.153 | 0.902 – 1.327 | 93.5 | 54% / 43% | 10,391 | 47 | 37.2 – 60.6 | 905 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Steel 2H Crossbow | 0.63 | 0.624 – 0.67 | 0.523 – 0.782 | 81 | 33% / 5% | 22,045 | 99.6 | 79.3 – 129.8 | 917 Sapphire Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Steel 2H Crossbow | 0.826 | 0.82 – 0.869 | 0.683 – 0.968 | 35.4 | 39% / 57% | 19,431 | 87.8 | 70.5 – 115.2 | 964 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Steel 2H Crossbow | 0.655 | 0.652 – 0.695 | 0.542 – 0.782 | 44.3 | 28% / 67% | 48,443 | 218.9 | 175.8 – 286.5 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Steel 2H Crossbow | 1.288 | 1.27 – 1.362 | 1.064 – 1.558 | 92 | 54% / 57% | 20,823 | 94.1 | 74.5 – 121.5 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Steel 2H Crossbow | 1.195 | 1.184 – 1.27 | 0.992 – 1.491 | 109.7 | 54% / 57% | 25,240 | 114 | 90 – 147.2 | 888 Sapphire Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Steel 2H Crossbow | 0.597 | 0.592 – 0.634 | 0.498 – 0.736 | 64 | 28% / 7% | 35,183 | 159 | 127.9 – 206.4 | 935 Sapphire Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Steel 2H Crossbow | 0.563 | 0.559 – 0.593 | 0.466 – 0.666 | 31.5 | 24% / 74% | 66,588 | 300.9 | 241.9 – 394.4 | 968 Sapphire Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Steel 2H Crossbow | 0.426 | 0.423 – 0.448 | 0.353 – 0.502 | 22.8 | 18% / 74% | 47,364 | 214 | 172.7 – 280.2 | 977 Sapphire Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Steel 2H Crossbow | 1.047 | 1.035 – 1.104 | 0.868 – 1.274 | 96.1 | 45% / 65% | 31,810 | 143.7 | 114 – 185.1 | 902 Sapphire Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Steel 2H Crossbow | 0.455 | 0.451 – 0.477 | 0.376 – 0.532 | 23.4 | 21% / 63% | 35,014 | 158.2 | 127.6 – 207.1 | 976 Sapphire Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Steel 2H Crossbow | 0.042 | 0.046 – 0.76 | 0.037 – 0.994 | 2.1 | 38% / 75% | 28,127 | 127.1 | 99.4 – 163.4 | 998 Sapphire Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Steel 2H Crossbow | 0.344 | 0.341 – 0.361 | 0.282 – 0.403 | 16.4 | 16% / 67% | 72,406 | 327.1 | 264.6 – 429.6 | 983 Sapphire Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Steel 2H Crossbow | 0.627 | 0.623 – 0.661 | 0.519 – 0.743 | 35 | 3% / 66% | 46,452 | 209.9 | 168.6 – 275.5 | 964 Sapphire Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Steel 2H Crossbow | 1.119 | 1.107 – 1.17 | 0.926 – 1.301 | 48 | 54% / 65% | 50,919 | 230.1 | 184.8 – 300.7 | 951 Sapphire Bolts | 5.57 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Steel 2H Crossbow | 0.464 | 0.484 – 0.537 | 0.4 – 1.032 | 19.9 | 38% / 7% | 42,543 | 192.2 | 154.1 – 251.1 | 980 Sapphire Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Steel 2H Crossbow | 0.576 | 0.571 – 0.605 | 0.475 – 0.673 | 23.1 | 25% / 77% | 74,252 | 335.5 | 270.6 – 439.2 | 976 Sapphire Bolts | 15.17 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Steel 2H Crossbow | 0.449 | 0.445 – 0.471 | 0.37 – 0.526 | 19.2 | 21% / 7% | 68,686 | 310.3 | 251.2 – 407 | 980 Sapphire Bolts | 3.06 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Steel 2H Crossbow | 0.917 | 0.913 – 0.969 | 0.76 – 1.089 | 43.7 | 37% / 70% | 40,670 | 183.8 | 147.6 – 240.5 | 956 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Steel 2H Crossbow | 0.56 | 0.557 – 0.589 | 0.463 – 0.661 | 27.7 | 24% / 77% | 51,539 | 232.9 | 187.4 – 304.5 | 972 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Steel 2H Crossbow | 0.355 | 0.351 – 0.37 | 0.29 – 0.415 | 14.3 | 16% / 69% | 45,652 | 206.3 | 166.8 – 270.7 | 985 Sapphire Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Steel 2H Crossbow | 0.524 | 0.52 – 0.55 | 0.433 – 0.613 | 22.5 | 22% / 78% | 57,442 | 259.5 | 209.5 – 339.9 | 977 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Steel 2H Crossbow | 0.515 | 0.511 – 0.54 | 0.424 – 0.603 | 20.1 | 2% / 74% | 85,825 | 387.8 | 313.7 – 508.4 | 980 Sapphire Bolts | 0.24 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Steel 2H Crossbow | 0.292 | 0.286 – 0.304 | 0.237 – 0.339 | 4.6 | 16% / 82% | 73,852 | 333.7 | 269.2 – 435.6 | 995 Sapphire Bolts | 6.34 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Steel 2H Crossbow | 0.34 | 0.335 – 0.354 | 0.277 – 0.395 | 8.2 | 14% / 82% | 81,756 | 369.4 | 298.2 – 482.8 | 992 Sapphire Bolts | 7.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Steel 2H Crossbow | 0.487 | 0.483 – 0.511 | 0.402 – 0.57 | 22.4 | 23% / 7% | 65,610 | 296.4 | 239.3 – 388.2 | 977 Sapphire Bolts | 4.85 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Steel 2H Crossbow | 0.425 | 0.419 – 0.444 | 0.348 – 0.496 | 15.2 | 18% / 8% | 86,647 | 391.5 | 316.6 – 514.1 | 984 Sapphire Bolts | 30.44 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Steel 2H Crossbow | 0.282 | 0.294 – 0.327 | 0.243 – 0.559 | 14.5 | 22% / 79% | 90,915 | 410.8 | 331.7 – 536.5 | 985 Sapphire Bolts | 15.55 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Steel 2H Crossbow | 0.765 | 0.758 – 0.804 | 0.633 – 0.895 | 28.1 | 3% / 75% | 48,801 | 220.5 | 177.4 – 288.4 | 971 Sapphire Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.668 | 0 – 0.879 | — | 38% / 7% |  |  | 143.3 – 235.4 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Steel 2H Crossbow | 0.323 | 0.318 – 0.336 | 0.263 – 0.376 | 10.9 | 14% / 79% | 55,771 | 252 | 203.6 – 329.9 | 989 Sapphire Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Steel 2H Crossbow | 0.496 | 0.489 – 0.519 | 0.407 – 0.579 | 16.8 | 24% / 7% | 67,883 | 306.7 | 248.1 – 402.7 | 983 Sapphire Bolts | 31.86 | Silted Oasis |
| Sailfish | 48 | Powerful | Steel 2H Crossbow | 0.237 | 0.248 – 0.275 | 0.204 – 0.454 | 10.9 | 20% / 72% | 90,027 | 406.8 | 328.7 – 531.2 | 989 Sapphire Bolts | 27.82 | Crescent Lake |
| Plaguewing | 50 | Powerful | Steel 2H Crossbow | 0.37 | 0.365 – 0.387 | 0.303 – 0.432 | 11.3 | 16% / 83% | 91,874 | 415.1 | 335.5 – 542.2 | 988 Sapphire Bolts | 15.84 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Steel 2H Crossbow | 0.156 | 0.161 – 0.179 | 0.134 – 0.293 | 5.4 | 13% / 74% | 66,622 | 301 | 242.6 – 393.8 | 994 Sapphire Bolts | 3.85 | Misty Thicket |
| Wolf | 50 | Powerful | Steel 2H Crossbow | 0.412 | 0.407 – 0.43 | 0.337 – 0.481 | 14.7 | 19% / 73% | 67,619 | 305.5 | 247 – 401.1 | 985 Sapphire Bolts | 0.58 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Steel 2H Crossbow | 0.144 | 0.15 – 0.166 | 0.124 – 0.27 | 5.6 | 12% / 75% | 107,707 | 486.6 | 392.2 – 636.6 | 994 Sapphire Bolts | 69.76 | Crescent Lake |
| Wyvern | 51 | Powerful | Steel 2H Crossbow | 0.234 | 0.23 – 0.244 | 0.19 – 0.272 | 4.6 | 12% / 77% | 78,667 | 355.4 | 286.7 – 465.1 | 995 Sapphire Bolts | 12.77 | Dragon's Pass |
| Harpy | 52 | Powerful | Steel 2H Crossbow | 0.277 | 0.274 – 0.289 | 0.227 – 0.323 | 7.9 | 12% / 81% | 97,285 | 439.6 | 354.9 – 574.6 | 992 Sapphire Bolts | 14.56 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Steel 2H Crossbow | 0.241 | 0.239 – 0.253 | 0.199 – 0.283 | 11.1 | 1% / 82% | 126,916 | 573.4 | 463.4 – 749.1 | 989 Sapphire Bolts | 81.34 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Steel 2H Crossbow | 0.238 | 0.235 – 0.25 | 0.195 – 0.28 | 6.7 | 12% / 76% | 79,642 | 359.8 | 290.4 – 470.6 | 993 Sapphire Bolts | 7.33 | Murkwoods |
| Sea Pelican | 53 | Powerful | Steel 2H Crossbow | 0.109 | 0.107 – 0.113 | 0.088 – 0.127 | 3.5 | 5% / 74% | 101,198 | 457.2 | 368.8 – 597.8 | 996 Sapphire Bolts | 81.61 | Sea Cliffside |
| Culfish | 54 | Powerful | Steel 2H Crossbow | 0.347 | 0.361 – 0.4 | 0.299 – 0.714 | 12.8 | 27% / 78% | 97,058 | 438.5 | 354.3 – 572.6 | 987 Sapphire Bolts | 47.72 | Crescent Lake |
| Gas Ball | 54 | Powerful | Steel 2H Crossbow | 0.349 | 0.347 – 0.369 | 0.289 – 0.417 | 22.4 | 14% / 8% | 115,972 | 524 | 422.9 – 686.2 | 977 Sapphire Bolts | 71.98 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.736 | 0 – 0.969 | — | 36% / 78% |  |  | 209.5 – 344.9 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Steel 2H Crossbow | 0.347 | 0.341 – 0.361 | 0.282 – 0.402 | 9.5 | 17% / 75% | 101,620 | 459.1 | 370.8 – 600.6 | 990 Sapphire Bolts | 56.04 | Towering Divide |
| Green Dragon | 55 | Powerful | Steel 2H Crossbow | 0.229 | 0.225 – 0.239 | 0.186 – 0.266 | 4 | 1% / 85% | 124,190 | 561.1 | 452.6 – 732.1 | 996 Sapphire Bolts | 94.89 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Steel 2H Crossbow | 0.395 | 0.39 – 0.412 | 0.323 – 0.461 | 10 | 16% / 79% | 68,621 | 310.1 | 250.4 – 405.7 | 990 Sapphire Bolts | 4.14 | Murkwoods |
| SeaGullwing | 56 | Powerful | Steel 2H Crossbow | 0.166 | 0.164 – 0.173 | 0.135 – 0.193 | 4.5 | 7% / 83% | 128,083 | 578.7 | 466.8 – 755.5 | 996 Sapphire Bolts | 100.52 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Steel 2H Crossbow | 0.202 | 0.21 – 0.232 | 0.174 – 0.393 | 6.7 | 18% / 76% | 101,938 | 460.6 | 371.4 – 602.3 | 993 Sapphire Bolts | 76.33 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Steel 2H Crossbow | 0.246 | 0.242 – 0.256 | 0.2 – 0.285 | 5.5 | 11% / 85% | 117,942 | 532.9 | 430 – 695.2 | 994 Sapphire Bolts | 93.81 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.395 | 0 – 0.523 | — | 23% / 78% |  |  | 442.9 – 732.8 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Steel 2H Crossbow | 0.562 | 0.551 – 0.583 | 0.458 – 0.651 | 9 | 24% / 79% | 107,521 | 485.8 | 392.3 – 635.3 | 991 Sapphire Bolts | 90.02 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Steel 2H Crossbow | 0.18 | 0.178 – 0.188 | 0.147 – 0.21 | 3.8 | 9% / 8% | 89,687 | 405.2 | 326.8 – 529.9 | 996 Sapphire Bolts | 49.42 | Desert Plains |
| Stone Elemental | 60 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.349 | 0 – 0.462 | — | 19% / 85% |  |  | 336 – 555.1 | 0 Sapphire Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.382 | 0 – 0.502 | — | 23% / 78% |  |  | 382.3 – 632.6 | 0 Sapphire Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Steel 2H Crossbow | 0.033 | 0.036 – 0.549 | 0.029 – 0.723 | 0.7 | 27% / 82% | 125,234 | 565.8 | 455 – 735.7 | 999 Sapphire Bolts | 105.13 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Steel 2H Crossbow | 0.206 | 0.213 – 0.234 | 0.177 – 0.328 | 4.3 | 16% / 79% | 132,413 | 598.3 | 481.9 – 782.6 | 996 Sapphire Bolts | 125.65 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Steel 2H Crossbow | 0.205 | 0.212 – 0.235 | 0.176 – 0.349 | 4.3 | 14% / 81% | 125,857 | 568.6 | 458 – 743.9 | 996 Sapphire Bolts | 108.73 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Steel 2H Crossbow | 0.192 | 0.198 – 0.22 | 0.165 – 0.316 | 4 | 14% / 85% | 119,287 | 539 | 434.1 – 703.2 | 996 Sapphire Bolts | 107.69 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Steel 2H Crossbow | 0.324 | 0.319 – 0.338 | 0.264 – 0.376 | 7 | 14% / 81% | 115,788 | 523.2 | 422.3 – 684.1 | 993 Sapphire Bolts | 102.43 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Steel 2H Crossbow | 0.099 | 0.097 – 0.103 | 0.081 – 0.115 | 1.2 | 7% / 83% | 114,580 | 517.7 | 417.3 – 675.8 | 999 Sapphire Bolts | 83.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Steel 2H Crossbow | 0.131 | 0.129 – 0.137 | 0.106 – 0.153 | 2.5 | 7% / 82% | 157,884 | 713.4 | 575.2 – 931.2 | 998 Sapphire Bolts | 152.65 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Steel 2H Crossbow | 0.305 | 0.316 – 0.348 | 0.262 – 0.524 | 6.1 | 21% / 82% | 130,883 | 591.4 | 476.8 – 772.1 | 994 Sapphire Bolts | 117.28 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Steel 2H Crossbow | 0.252 | 0.248 – 0.263 | 0.205 – 0.292 | 5.4 | 13% / 79% | 138,234 | 624.6 | 503.9 – 817 | 994 Sapphire Bolts | 119.22 | Towering Divide |
| Blue Dragon | 65 | Powerful | Steel 2H Crossbow | 0.163 | 0.16 – 0.17 | 0.132 – 0.189 | 2.5 | 8% / 87% | 158,537 | 716.3 | 577.5 – 932.5 | 998 Sapphire Bolts | 156.58 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Steel 2H Crossbow | 0.211 | 0.208 – 0.22 | 0.171 – 0.245 | 3.9 | 1% / 87% | 162,478 | 734.1 | 592.1 – 956.6 | 996 Sapphire Bolts | 167.63 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.236 | 0 – 0.313 | — | 13% / 87% |  |  | 542.5 – 877.3 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Steel 2H Crossbow | 0.211 | 0.208 – 0.22 | 0.172 – 0.245 | 3.7 | 1% / 87% | 154,190 | 696.7 | 561.9 – 907.7 | 996 Sapphire Bolts | 148.19 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Steel 2H Crossbow | 0.186 | 0.183 – 0.194 | 0.151 – 0.216 | 3.3 | 9% / 86% | 162,714 | 735.2 | 592.9 – 957.6 | 997 Sapphire Bolts | 188.01 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Steel 2H Crossbow | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 2.8 | 9% / 82% | 145,896 | 659.2 | 531.5 – 860.5 | 997 Sapphire Bolts | 170.92 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Steel 2H Crossbow | 0.405 | 0.398 – 0.421 | 0.329 – 0.47 | 6.5 | 18% / 83% | 116,594 | 526.8 | 425.1 – 687.8 | 993 Sapphire Bolts | 101.33 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Steel 2H Crossbow | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 2.4 | 9% / 83% | 177,817 | 803.4 | 647.8 – 1,048.8 | 998 Sapphire Bolts | 199.19 | Desert Plains |
| Sea Drake | 70 | Powerful | Steel 2H Crossbow | 0.103 | 0.101 – 0.107 | 0.084 – 0.119 | 1.1 | 6% / 81% | 161,639 | 730.3 | 588.7 – 953.9 | 999 Sapphire Bolts | 181.12 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.179 | 0 – 0.237 | — | 12% / 84% |  |  | 505.4 – 839.2 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Steel 2H Crossbow | 0.226 | 0.222 – 0.235 | 0.184 – 0.262 | 3.5 | 12% / 81% | 148,348 | 670.3 | 540.6 – 876.3 | 996 Sapphire Bolts | 155.85 | Glowing Depths |
| Glowsquid | 72 | Powerful | Steel 2H Crossbow | 0.377 | 0.37 – 0.392 | 0.307 – 0.438 | 5.5 | 18% / 84% | 127,802 | 577.4 | 465.9 – 753.9 | 994 Sapphire Bolts | 113.32 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Steel 2H Crossbow | 0.141 | 0.138 – 0.146 | 0.114 – 0.163 | 1.9 | 8% / 83% | 160,759 | 726.4 | 585.6 – 948.4 | 998 Sapphire Bolts | 174.62 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Steel 2H Crossbow | 0.36 | 0.353 – 0.373 | 0.293 – 0.418 | 4.7 | 17% / 84% | 129,705 | 586 | 472.8 – 765.1 | 995 Sapphire Bolts | 116.47 | Glowing Depths |
| Sand Drake | 73 | Powerful | Steel 2H Crossbow | 0.17 | 0.167 – 0.176 | 0.138 – 0.197 | 2.4 | 1% / 83% | 204,825 | 925.5 | 746.2 – 1,208.2 | 998 Sapphire Bolts | 297.46 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Steel 2H Crossbow | 0.327 | 0.32 – 0.338 | 0.266 – 0.379 | 3.4 | 17% / 84% | 132,877 | 600.4 | 484.2 – 783.5 | 997 Sapphire Bolts | 121.68 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.109 | 0 – 0.143 | — | 1% / 86% |  |  | 459.8 – 762.6 | 0 Sapphire Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Steel 2H Crossbow | 0.176 | 0.172 – 0.182 | 0.143 – 0.204 | 2.3 | 8% / 86% | 160,109 | 723.4 | 583.2 – 941.6 | 998 Sapphire Bolts | 182.07 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Steel 2H Crossbow | 0.196 | 0.191 – 0.202 | 0.159 – 0.227 | 0.7 | 13% / 87% | 139,806 | 631.7 | 509.1 – 821.3 | 999 Sapphire Bolts | 129.68 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Steel 2H Crossbow | 0.108 | 0.106 – 0.112 | 0.088 – 0.126 | 1.1 | 6% / 89% | 190,908 | 862.6 | 695.2 – 1,120.5 | 999 Sapphire Bolts | 248.46 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Steel 2H Crossbow | 0.208 | 0.204 – 0.217 | 0.169 – 0.241 | 3.3 | 1% / 88% | 195,578 | 883.7 | 712.6 – 1,151.1 | 997 Sapphire Bolts | 214.55 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Steel 2H Crossbow | 0.115 | 0.119 – 0.131 | 0.099 – 0.176 | 1.6 | 8% / 86% | 178,009 | 804.3 | 648 – 1,046.2 | 998 Sapphire Bolts | 248.34 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Steel 2H Crossbow | 0.352 | 0.345 – 0.364 | 0.286 – 0.408 | 3.9 | 18% / 86% | 238,275 | 1,076.6 | 868.3 – 1,402.9 | 996 Sapphire Bolts | 399.51 | Windy Plains |
| Baby Wurm | 79 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.109 | 0 – 0.143 | — | 1% / 85% |  |  | 785.2 – 1,305.3 | 0 Sapphire Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Steel 2H Crossbow | 0.133 | 0.137 – 0.15 | 0.115 – 0.204 | 1.9 | 9% / 86% | 161,102 | 727.9 | 586.4 – 947 | 998 Sapphire Bolts | 185.37 | Dreary Barrens |
| Nightwing | 79 | Powerful | Steel 2H Crossbow | 0.013 | 0.014 – 0.241 | 0.011 – 0.317 | 0.2 | 15% / 88% | 171,697 | 775.8 | 623.6 – 1,008.3 | 1,000 Sapphire Bolts | 210.84 | Dreary Barrens |
| Vampire | 79 | Powerful | Steel 2H Crossbow | 0.099 | 0.097 – 0.103 | 0.081 – 0.115 | 1.4 | 6% / 84% | 167,030 | 754.7 | 608.4 – 985.2 | 998 Sapphire Bolts | 215.05 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Steel 2H Crossbow | 0.133 | 0.13 – 0.138 | 0.108 – 0.154 | 1.1 | 7% / 87% | 206,994 | 935.2 | 753.9 – 1,216.4 | 999 Sapphire Bolts | 336.3 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Steel 2H Crossbow | 0.117 | 0.114 – 0.121 | 0.095 – 0.135 | 1 | 7% / 89% | 203,724 | 920.5 | 741.9 – 1,194 | 999 Sapphire Bolts | 340.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Steel 2H Crossbow | 0.122 | 0.119 – 0.126 | 0.099 – 0.141 | 1 | 8% / 91% | 250,040 | 1,129.7 | 910.6 – 1,453.7 | 999 Sapphire Bolts | 430.12 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.157 | 0 – 0.206 | — | 1% / 88% |  |  | 754.8 – 1,217.5 | 0 Sapphire Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Steel 2H Crossbow | 0.113 | 0.115 – 0.126 | 0.098 – 0.15 | 1 | 7% / 87% | 58,940 | 266.3 | 214.6 – 346.3 | 999 Sapphire Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Steel 2H Crossbow | 0.14 | 0.137 – 0.145 | 0.114 – 0.162 | 1.4 | 8% / 89% | 248,717 | 1,123.8 | 905.9 – 1,452.4 | 998 Sapphire Bolts | 401.4 | Windy Plains |
| Elder Vampire | 82 | Powerful | Steel 2H Crossbow | 0.088 | 0.086 – 0.091 | 0.071 – 0.102 | 0.9 | 6% / 85% | 254,521 | 1,150 | 926.9 – 1,500.8 | 999 Sapphire Bolts | 452.27 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.118 | 0 – 0.154 | — | 9% / 86% |  |  | 661.2 – 1,096 | 0 Sapphire Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Steel 2H Crossbow | 0.076 | 0.075 – 0.079 | 0.062 – 0.089 | 0.7 | 5% / 86% | 226,528 | 1,023.5 | 824.9 – 1,330.8 | 999 Sapphire Bolts | 413.75 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.1 | 0 – 0.129 | — | 1% / 87% |  |  | 811.1 – 1,329.4 | 0 Sapphire Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Steel 2H Crossbow | 0.08 | 0.081 – 0.086 | 0.068 – 0.097 | 0.4 | 6% / 89% | 225,285 | 1,017.9 | 820.3 – 1,323.2 | 1,000 Sapphire Bolts | 397.48 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Steel 2H Crossbow | 0.202 | 0.208 – 0.225 | 0.173 – 0.299 | 2.7 | 14% / 86% | 203,666 | 920.2 | 741.4 – 1,197.7 | 997 Sapphire Bolts | 341.17 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Steel 2H Crossbow | 0.184 | 0.181 – 0.191 | 0.15 – 0.214 | 1.7 | 1% / 87% | 267,104 | 1,206.8 | 972.9 – 1,570.3 | 998 Sapphire Bolts | 479.71 | Windy Plains |
| Black Dragon | 85 | Powerful | Steel 2H Crossbow | 0.078 | 0.077 – 0.081 | 0.064 – 0.091 | 0.7 | 5% / 9% | 235,322 | 1,063.2 | 856.9 – 1,375.2 | 999 Sapphire Bolts | 428.49 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Steel 2H Crossbow | 0.312 | 0.305 – 0.323 | 0.253 – 0.361 | 2.6 | 2% / 89% | 281,411 | 1,271.5 | 1,025.2 – 1,641.6 | 997 Sapphire Bolts | 501.53 | Windy Plains |
| Blood Imp | 86 | Powerful | Steel 2H Crossbow | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 0.5 | 4% / 86% | 222,621 | 1,005.9 | 810.6 – 1,307.7 | 1,000 Sapphire Bolts | 344.35 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Steel 2H Crossbow | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 1.6 | 11% / 88% | 225,143 | 1,017.2 | 820 – 1,323.5 | 998 Sapphire Bolts | 406.81 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Steel 2H Crossbow | 0.064 | 0.063 – 0.066 | 0.052 – 0.074 | 0.5 | 5% / 86% | 236,103 | 1,066.8 | 859.7 – 1,386.9 | 1,000 Sapphire Bolts | 435.89 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Steel 2H Crossbow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.6 | 6% / 86% | 250,921 | 1,133.7 | 913.7 – 1,474 | 999 Sapphire Bolts | 455.64 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Steel 2H Crossbow | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 0.5 | 5% / 9% | 243,131 | 1,098.5 | 885.3 – 1,421 | 1,000 Sapphire Bolts | 447.2 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Steel 2H Crossbow | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.5 | 6% / 86% | 256,301 | 1,158 | 933.3 – 1,505.5 | 1,000 Sapphire Bolts | 474.25 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Steel 2H Crossbow | 0.096 | 0.094 – 0.1 | 0.078 – 0.112 | 0.8 | 7% / 85% | 267,467 | 1,208.5 | 974 – 1,571.4 | 999 Sapphire Bolts | 497.09 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Steel 2H Crossbow | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.6 | 6% / 9% | 260,328 | 1,176.2 | 948 – 1,521.5 | 999 Sapphire Bolts | 478.94 | Bloodlands |
| Blood Summoner | 90 | Powerful | Steel 2H Crossbow | 0.165 | 0.162 – 0.171 | 0.134 – 0.192 | 1.1 | 11% / 88% | 249,569 | 1,127.6 | 908.9 – 1,466.6 | 999 Sapphire Bolts | 455.99 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Steel 2H Crossbow | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 0.5 | 4% / 89% | 249,757 | 1,128.5 | 909.5 – 1,463.2 | 1,000 Sapphire Bolts | 463.8 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Steel 2H Crossbow | 0.052 | 0.051 – 0.054 | 0.043 – 0.061 | 0.1 | 4% / 91% | 237,866 | 1,074.7 | 866.1 – 1,383.3 | 1,000 Sapphire Bolts | 437.84 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Steel 2H Crossbow | 0.117 | 0.114 – 0.121 | 0.095 – 0.135 | 0.9 | 7% / 87% | 249,766 | 1,128.5 | 909.6 – 1,467.5 | 999 Sapphire Bolts | 462.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Steel 2H Crossbow | 0.09 | 0.088 – 0.094 | 0.073 – 0.105 | 0.7 | 7% / 86% | 279,006 | 1,260.6 | 1,016 – 1,639.1 | 999 Sapphire Bolts | 521.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Steel 2H Crossbow | 0.131 | 0.128 – 0.135 | 0.106 – 0.151 | 0.5 | 9% / 89% | 222,040 | 1,003.2 | 808.5 – 1,297.8 | 1,000 Sapphire Bolts | 386.38 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Steel 2H Crossbow | 0.102 | 0.1 – 0.105 | 0.083 – 0.118 | 0.8 | 8% / 86% | 281,375 | 1,271.3 | 1,024.6 – 1,653.1 | 999 Sapphire Bolts | 526.21 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Steel 2H Crossbow | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.7 | 5% / 9% | 338,687 | 1,530.3 | 1,233.3 – 1,979.1 | 999 Sapphire Bolts | 634.99 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.064 | 0 – 0.085 | — | 7% / 88% |  |  | 770.8 – 1,242.8 | 0 Sapphire Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.062 | — | 4% / 87% |  |  | 838.5 – 1,368 | 0 Sapphire Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Steel 2H Crossbow | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 0.2 | 4% / 91% | 228,260 | 1,031.3 | 831.1 – 1,334.5 | 1,000 Sapphire Bolts | 414.5 | Storm Valley |
| Storm Elemental | 92 | Powerful | Steel 2H Crossbow | 0.097 | 0.095 – 0.1 | 0.078 – 0.112 | 0.8 | 6% / 88% | 190,355 | 860.1 | 693.2 – 1,118.4 | 999 Sapphire Bolts | 284.38 | Storm Valley |
| Storm Fang | 92 | Powerful | Steel 2H Crossbow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.4 | 3% / 87% | 277,466 | 1,253.7 | 1,010.3 – 1,629.8 | 1,000 Sapphire Bolts | 505.53 | Storm Valley |
| Storm Lynx | 92 | Powerful | Steel 2H Crossbow | 0.068 | 0.066 – 0.07 | 0.055 – 0.078 | 0.6 | 4% / 9% | 258,001 | 1,165.7 | 939.5 – 1,507.8 | 999 Sapphire Bolts | 464.86 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Steel 2H Crossbow | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 0.4 | 3% / 9% | 302,518 | 1,366.8 | 1,101.5 – 1,768.3 | 1,000 Sapphire Bolts | 567.57 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Steel 2H Crossbow | 0.056 | 0.055 – 0.058 | 0.046 – 0.065 | 0.5 | 4% / 87% | 247,051 | 1,116.2 | 899.6 – 1,451.2 | 1,000 Sapphire Bolts | 463.01 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Steel 2H Crossbow | 0.075 | 0.073 – 0.078 | 0.061 – 0.087 | 0.7 | 5% / 87% | 246,794 | 1,115.1 | 898.7 – 1,449.8 | 999 Sapphire Bolts | 444.2 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.121 | 0 – 0.159 | — | 9% / 9% |  |  | 806.1 – 1,291.7 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.165 | 0 – 0.217 | — | 11% / 88% |  |  | 765.1 – 1,238.6 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Steel 2H Crossbow | 0.092 | 0.09 – 0.095 | 0.074 – 0.107 | 0.7 | 6% / 89% | 290,170 | 1,311.1 | 1,056.7 – 1,703.5 | 999 Sapphire Bolts | 544.53 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Steel 2H Crossbow | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 0.3 | 4% / 87% | 224,208 | 1,013 | 816.4 – 1,316.8 | 1,000 Sapphire Bolts | 409.96 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.103 | 0 – 0.136 | — | 9% / 87% |  |  | 800.5 – 1,314.1 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.145 | 0 – 0.19 | — | 11% / 9% |  |  | 811.2 – 1,303.5 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.152 | 0 – 0.199 | — | 11% / 88% |  |  | 621.2 – 1,004 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Steel 2H Crossbow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 5% / 87% | 286,678 | 1,295.3 | 1,043.8 – 1,683.8 | 1,000 Sapphire Bolts | 535.73 | Drowned Abyss |
| Drowned One | 95 | Powerful | Steel 2H Crossbow | 0.147 | 0.143 – 0.152 | 0.119 – 0.17 | 0.9 | 1% / 89% | 276,770 | 1,250.5 | 1,007.9 – 1,625.1 | 999 Sapphire Bolts | 513.13 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Steel 2H Crossbow | 0.046 | 0.045 – 0.048 | 0.037 – 0.054 | 0.3 | 3% / 9% | 231,456 | 1,045.8 | 842.8 – 1,353.1 | 1,000 Sapphire Bolts | 389.38 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Steel 2H Crossbow | 0.144 | 0.141 – 0.15 | 0.117 – 0.168 | 0.7 | 9% / 89% | 241,518 | 1,091.2 | 879.5 – 1,417.4 | 999 Sapphire Bolts | 448.8 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Steel 2H Crossbow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0 | 5% / 9% | 147,791 | 667.8 | 538.1 – 864.2 | 1,000 Sapphire Bolts | 254.9 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Maple Bow | 0.651 | 0.626 – 0.741 | 0.499 – 1.321 | 418.8 | 88% / 8% | 94 | 0.4 | 0.3 – 0.6 | 688 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Maple Bow | 0.668 | 0.645 – 0.761 | 0.509 – 1.433 | 429.5 | 86% / 9% | 83 | 0.4 | 0.3 – 0.5 | 675 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Maple Bow | 0.681 | 0.656 – 0.778 | 0.518 – 1.565 | 437.6 | 88% / 7% | 39 | 0.2 | 0.1 – 0.2 | 665 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Maple Bow | 1.011 | 0.983 – 1.119 | 0.815 – 1.495 | 324.9 | 83% / 12% | 345 | 1.6 | 1.2 – 2.1 | 803 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Maple Bow | 1.061 | 1.026 – 1.192 | 0.847 – 1.639 | 340.9 | 83% / 13% | 193 | 0.9 | 0.7 – 1.2 | 783 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Maple Bow | 1.137 | 1.114 – 1.252 | 0.916 – 1.563 | 292.4 | 82% / 15% | 457 | 2.1 | 1.6 – 2.8 | 842 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Maple Bow | 1.344 | 1.315 – 1.482 | 1.085 – 1.868 | 288.1 | 8% / 15% | 428 | 1.9 | 1.5 – 2.6 | 848 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Maple Bow | 0.939 | 0.923 – 1.021 | 0.77 – 1.314 | 241.5 | 65% / 21% | 1,941 | 8.8 | 6.8 – 11.5 | 905 Steel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Maple Bow | 1.222 | 1.202 – 1.315 | 1.007 – 1.568 | 224.4 | 75% / 2% | 1,164 | 5.3 | 4.1 – 6.9 | 925 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Maple Bow | 1.071 | 1.055 – 1.162 | 0.88 – 1.482 | 229.4 | 64% / 32% | 3,183 | 14.4 | 11.3 – 18.9 | 919 Steel Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Maple Bow | 1.209 | 1.187 – 1.26 | 0.998 – 1.407 | 97.2 | 65% / 3% | 3,409 | 15.4 | 12.2 – 19.8 | 1,081 Steel Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Maple Bow | 1.042 | 1.027 – 1.115 | 0.869 – 1.324 | 167.4 | 59% / 25% | 2,818 | 12.7 | 9.9 – 16.6 | 995 Steel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Maple Bow | 1.198 | 1.182 – 1.298 | 0.987 – 1.657 | 220.1 | 66% / 27% | 2,772 | 12.5 | 9.9 – 16.4 | 931 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Maple Bow | 1.422 | 1.401 – 1.512 | 1.182 – 1.744 | 140.7 | 62% / 35% | 6,842 | 30.9 | 24.5 – 40.1 | 1,028 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Maple Bow | 1.06 | 1.046 – 1.126 | 0.881 – 1.303 | 136.3 | 51% / 58% | 20,713 | 93.6 | 74.1 – 121.2 | 1,033 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Long-Range | Maple Bow | 0.695 | 0.689 – 0.738 | 0.579 – 0.836 | 63.9 | 3% / 55% | 33,208 | 150 | 120.7 – 194.8 | 1,122 Steel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Maple Bow | 1.208 | 1.184 – 1.265 | 1 – 1.43 | 103.5 | 57% / 4% | 9,540 | 43.1 | 34.1 – 55.6 | 1,073 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Maple Bow | 0.709 | 0.701 – 0.75 | 0.588 – 0.867 | 91.1 | 36% / 47% | 20,303 | 91.7 | 72.7 – 118.6 | 1,088 Steel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Maple Bow | 0.983 | 0.971 – 1.025 | 0.807 – 1.141 | 42.1 | 45% / 55% | 18,332 | 82.8 | 66.5 – 108.4 | 1,148 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Maple Bow | 0.454 | 0.45 – 0.478 | 0.375 – 0.536 | 30.7 | 18% / 65% | 47,567 | 214.9 | 172.8 – 281.6 | 1,162 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Maple Bow | 0.961 | 0.949 – 1.008 | 0.797 – 1.132 | 68.6 | 37% / 54% | 20,286 | 91.7 | 73.6 – 119.2 | 1,116 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Maple Bow | 0.904 | 0.893 – 0.958 | 0.747 – 1.096 | 83.1 | 37% / 54% | 24,693 | 111.6 | 88.8 – 145.1 | 1,098 Steel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Maple Bow | 0.424 | 0.422 – 0.45 | 0.354 – 0.51 | 45.4 | 18% / 68% | 34,900 | 157.7 | 126.6 – 206.3 | 1,144 Steel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Maple Bow | 0.714 | 0.707 – 0.751 | 0.591 – 0.838 | 39.9 | 29% / 72% | 64,583 | 291.8 | 234.2 – 382.2 | 1,151 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Maple Bow | 0.527 | 0.522 – 0.553 | 0.435 – 0.616 | 28.2 | 21% / 73% | 46,106 | 208.3 | 167.6 – 272.5 | 1,166 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Maple Bow | 0.735 | 0.728 – 0.778 | 0.612 – 0.898 | 67.5 | 31% / 62% | 31,670 | 143.1 | 114.9 – 186.1 | 1,118 Steel Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Maple Bow | 0.505 | 0.499 – 0.527 | 0.415 – 0.589 | 26 | 22% / 61% | 33,582 | 151.7 | 122.2 – 198.4 | 1,168 Steel Arrows | 0 | Murkwoods |
| Treant | 36 | Long-Range | Maple Bow | 0.004 | 0.004 – 0.917 | 0.003 – 1.204 | 0.2 | 45% / 73% | 27,605 | 124.7 | 96.8 – 159.9 | 1,200 Steel Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Maple Bow | 0.383 | 0.379 – 0.401 | 0.315 – 0.448 | 18.2 | 17% / 65% | 70,007 | 316.3 | 256 – 415 | 1,178 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Maple Bow | 0.384 | 0.381 – 0.403 | 0.317 – 0.449 | 21.5 | 18% / 63% | 45,513 | 205.6 | 166.1 – 269.4 | 1,174 Steel Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Maple Bow | 1.347 | 1.329 – 1.407 | 1.118 – 1.569 | 57.7 | 64% / 62% | 48,579 | 219.5 | 176.5 – 285.4 | 1,129 Steel Arrows | 5.32 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Maple Bow | 0.343 | 0.357 – 0.396 | 0.295 – 0.706 | 14.7 | 25% / 68% | 41,595 | 187.9 | 151.8 – 245.5 | 1,182 Steel Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Maple Bow | 0.397 | 0.392 – 0.415 | 0.326 – 0.465 | 15.9 | 16% / 76% | 73,511 | 332.1 | 268.6 – 436.2 | 1,180 Steel Arrows | 15.02 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Maple Bow | 0.281 | 0.278 – 0.293 | 0.229 – 0.328 | 12.1 | 13% / 68% | 67,291 | 304 | 245.7 – 398.4 | 1,185 Steel Arrows | 3 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Maple Bow | 0.64 | 0.634 – 0.671 | 0.527 – 0.749 | 30.5 | 24% / 68% | 40,127 | 181.3 | 145.8 – 237.5 | 1,163 Steel Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Maple Bow | 0.387 | 0.384 – 0.405 | 0.318 – 0.453 | 19.1 | 16% / 76% | 51,084 | 230.8 | 186.8 – 302.7 | 1,177 Steel Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Maple Bow | 0.384 | 0.379 – 0.401 | 0.315 – 0.449 | 15.4 | 18% / 67% | 44,286 | 200.1 | 161.8 – 262.8 | 1,181 Steel Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Maple Bow | 0.359 | 0.355 – 0.376 | 0.295 – 0.421 | 15.4 | 15% / 76% | 56,902 | 257.1 | 207.9 – 337.7 | 1,181 Steel Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Maple Bow | 0.615 | 0.61 – 0.645 | 0.508 – 0.719 | 24 | 23% / 73% | 83,678 | 378.1 | 304.8 – 494.8 | 1,171 Steel Arrows | 0.23 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Maple Bow | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 3 | 11% / 82% | 73,134 | 330.4 | 266.5 – 431.7 | 1,196 Steel Arrows | 6.27 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Maple Bow | 0.438 | 0.431 – 0.457 | 0.357 – 0.508 | 10.6 | 18% / 81% | 80,555 | 364 | 294.1 – 476.5 | 1,187 Steel Arrows | 7.17 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Maple Bow | 0.306 | 0.302 – 0.321 | 0.251 – 0.359 | 14.1 | 14% / 68% | 64,382 | 290.9 | 235.2 – 381.7 | 1,183 Steel Arrows | 4.76 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Maple Bow | 0.533 | 0.527 – 0.557 | 0.439 – 0.623 | 19.1 | 22% / 79% | 85,069 | 384.4 | 311.1 – 504.1 | 1,177 Steel Arrows | 29.89 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Maple Bow | 0.205 | 0.214 – 0.237 | 0.176 – 0.379 | 10.5 | 15% / 77% | 89,865 | 406 | 328.1 – 530.5 | 1,187 Steel Arrows | 15.37 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Maple Bow | 0.503 | 0.498 – 0.527 | 0.414 – 0.589 | 18.5 | 19% / 73% | 48,279 | 218.1 | 176.5 – 286.2 | 1,177 Steel Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Maple Bow | 0 | 0 – 0.426 | 0 – 0.564 | — | 24% / 68% |  |  | 140.5 – 231.8 | 0 Steel Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Maple Bow | 0.392 | 0.387 – 0.408 | 0.32 – 0.457 | 13.2 | 16% / 78% | 54,811 | 247.7 | 200.2 – 324.8 | 1,184 Steel Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Maple Bow | 0.293 | 0.289 – 0.306 | 0.239 – 0.341 | 9.9 | 14% / 69% | 66,556 | 300.7 | 242.9 – 393.5 | 1,188 Steel Arrows | 31.24 | Silted Oasis |
| Sailfish | 48 | Long-Range | Maple Bow | 0.16 | 0.166 – 0.184 | 0.138 – 0.289 | 7.3 | 12% / 7% | 88,153 | 398.3 | 321.3 – 520.8 | 1,191 Steel Arrows | 27.24 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Maple Bow | 0.244 | 0.241 – 0.255 | 0.2 – 0.285 | 7.5 | 1% / 82% | 91,207 | 412.1 | 332.6 – 538.3 | 1,191 Steel Arrows | 15.73 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Maple Bow | 0.183 | 0.19 – 0.211 | 0.158 – 0.321 | 6.4 | 14% / 72% | 65,118 | 294.2 | 237.2 – 384.8 | 1,192 Steel Arrows | 3.77 | Misty Thicket |
| Wolf | 50 | Long-Range | Maple Bow | 0.255 | 0.251 – 0.266 | 0.207 – 0.296 | 9.1 | 12% / 71% | 66,445 | 300.2 | 242.4 – 392.6 | 1,189 Steel Arrows | 0.57 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Maple Bow | 0.172 | 0.178 – 0.198 | 0.148 – 0.301 | 6.7 | 13% / 73% | 105,385 | 476.2 | 384 – 622.7 | 1,192 Steel Arrows | 68.25 | Crescent Lake |
| Wyvern | 51 | Long-Range | Maple Bow | 0.302 | 0.297 – 0.314 | 0.246 – 0.351 | 6 | 15% / 75% | 77,134 | 348.5 | 281.2 – 455.8 | 1,193 Steel Arrows | 12.52 | Dragon's Pass |
| Harpy | 52 | Long-Range | Maple Bow | 0.34 | 0.335 – 0.355 | 0.277 – 0.396 | 9.7 | 14% / 8% | 95,876 | 433.2 | 349.9 – 566.7 | 1,188 Steel Arrows | 14.35 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Maple Bow | 0.158 | 0.156 – 0.165 | 0.129 – 0.185 | 7.2 | 6% / 81% | 125,848 | 568.6 | 459 – 743.5 | 1,191 Steel Arrows | 80.65 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Maple Bow | 0.265 | 0.262 – 0.277 | 0.216 – 0.309 | 7.4 | 13% / 74% | 78,073 | 352.8 | 284.8 – 461.2 | 1,191 Steel Arrows | 7.19 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Maple Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 1.9 | 3% / 72% | 99,199 | 448.2 | 361.3 – 585.3 | 1,198 Steel Arrows | 80 | Sea Cliffside |
| Culfish | 54 | Long-Range | Maple Bow | 0.245 | 0.254 – 0.282 | 0.211 – 0.472 | 9 | 17% / 76% | 95,789 | 432.8 | 349.4 – 565.6 | 1,189 Steel Arrows | 47.1 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Maple Bow | 0.424 | 0.422 – 0.446 | 0.351 – 0.502 | 27.3 | 17% / 79% | 113,750 | 514 | 413.7 – 671.9 | 1,167 Steel Arrows | 70.6 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Maple Bow | 0 | 0 – 0.535 | 0 – 0.708 | — | 26% / 76% |  |  | 207 – 341.7 | 0 Steel Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Maple Bow | 0.213 | 0.209 – 0.221 | 0.173 – 0.247 | 5.8 | 1% / 74% | 100,013 | 451.9 | 364.6 – 591.1 | 1,193 Steel Arrows | 55.16 | Towering Divide |
| Green Dragon | 55 | Long-Range | Maple Bow | 0.296 | 0.291 – 0.309 | 0.241 – 0.344 | 5.2 | 13% / 84% | 122,956 | 555.5 | 448.2 – 724.5 | 1,194 Steel Arrows | 93.94 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Maple Bow | 0.465 | 0.459 – 0.486 | 0.381 – 0.543 | 11.7 | 19% / 78% | 67,462 | 304.8 | 246.3 – 399.3 | 1,186 Steel Arrows | 4.07 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Maple Bow | 0.206 | 0.203 – 0.215 | 0.168 – 0.24 | 5.5 | 9% / 82% | 126,520 | 571.6 | 461.2 – 746.4 | 1,193 Steel Arrows | 99.29 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Maple Bow | 0.125 | 0.129 – 0.143 | 0.107 – 0.224 | 4.1 | 1% / 75% | 100,305 | 453.2 | 365 – 592.8 | 1,195 Steel Arrows | 75.11 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Maple Bow | 0.317 | 0.312 – 0.33 | 0.258 – 0.367 | 7.1 | 14% / 84% | 116,674 | 527.2 | 425.5 – 688.3 | 1,191 Steel Arrows | 92.8 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Maple Bow | 0 | 0 – 0.238 | 0 – 0.313 | — | 14% / 77% |  |  | 437.4 – 725.2 | 0 Steel Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Maple Bow | 0.359 | 0.353 – 0.373 | 0.292 – 0.416 | 5.8 | 15% / 78% | 106,281 | 480.2 | 387.5 – 628.1 | 1,193 Steel Arrows | 88.98 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Maple Bow | 0.237 | 0.232 – 0.246 | 0.193 – 0.275 | 5 | 12% / 79% | 88,344 | 399.2 | 322 – 522.2 | 1,194 Steel Arrows | 48.68 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Maple Bow | 0 | 0 – 0.438 | 0 – 0.578 | — | 23% / 84% |  |  | 332.4 – 550 | 0 Steel Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Maple Bow | 0 | 0 – 0.242 | 0 – 0.321 | — | 14% / 77% |  |  | 377.2 – 625.3 | 0 Steel Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Maple Bow | 0.003 | 0.003 – 0.374 | 0.002 – 0.494 | 0.1 | 18% / 81% | 123,873 | 559.7 | 449.9 – 730.5 | 1,200 Steel Arrows | 103.99 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Maple Bow | 0.124 | 0.128 – 0.14 | 0.107 – 0.187 | 2.6 | 9% / 77% | 130,558 | 589.9 | 475.2 – 770.7 | 1,197 Steel Arrows | 123.89 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Maple Bow | 0.259 | 0.269 – 0.296 | 0.224 – 0.417 | 5.5 | 16% / 8% | 124,094 | 560.7 | 451.9 – 733.5 | 1,193 Steel Arrows | 107.21 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Maple Bow | 0.134 | 0.139 – 0.152 | 0.116 – 0.21 | 2.8 | 9% / 84% | 118,360 | 534.8 | 430.8 – 698.1 | 1,196 Steel Arrows | 106.85 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Maple Bow | 0.388 | 0.38 – 0.402 | 0.316 – 0.449 | 8.3 | 16% / 8% | 114,167 | 515.8 | 416.5 – 674.3 | 1,190 Steel Arrows | 100.99 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Maple Bow | 0.109 | 0.107 – 0.113 | 0.088 – 0.127 | 1.3 | 8% / 82% | 113,374 | 512.2 | 412.9 – 668.7 | 1,198 Steel Arrows | 82.89 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Maple Bow | 0.147 | 0.145 – 0.153 | 0.119 – 0.171 | 2.8 | 8% / 81% | 155,912 | 704.5 | 568 – 920.5 | 1,197 Steel Arrows | 150.75 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Maple Bow | 0.206 | 0.213 – 0.234 | 0.177 – 0.333 | 4.1 | 13% / 81% | 129,537 | 585.3 | 471.4 – 765.5 | 1,195 Steel Arrows | 116.08 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Maple Bow | 0.151 | 0.149 – 0.158 | 0.123 – 0.175 | 3.2 | 8% / 78% | 136,458 | 616.5 | 497.2 – 805.9 | 1,196 Steel Arrows | 117.69 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Maple Bow | 0.213 | 0.209 – 0.221 | 0.173 – 0.247 | 3.2 | 1% / 87% | 157,371 | 711 | 573.4 – 926.1 | 1,196 Steel Arrows | 155.43 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Maple Bow | 0.138 | 0.136 – 0.144 | 0.112 – 0.16 | 2.5 | 6% / 86% | 161,538 | 729.9 | 588.5 – 950.2 | 1,197 Steel Arrows | 166.66 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Maple Bow | 0 | 0 – 0.3 | 0 – 0.396 | — | 17% / 87% |  |  | 538.5 – 874.7 | 0 Steel Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Maple Bow | 0.137 | 0.135 – 0.143 | 0.111 – 0.159 | 2.4 | 6% / 86% | 153,334 | 692.8 | 558.6 – 901.9 | 1,197 Steel Arrows | 147.37 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Maple Bow | 0.241 | 0.236 – 0.251 | 0.196 – 0.279 | 4.2 | 11% / 86% | 161,332 | 728.9 | 588 – 950.1 | 1,195 Steel Arrows | 186.41 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Maple Bow | 0.098 | 0.097 – 0.102 | 0.08 – 0.114 | 1.6 | 5% / 81% | 144,341 | 652.2 | 525.7 – 851.6 | 1,198 Steel Arrows | 169.09 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Maple Bow | 0.255 | 0.25 – 0.265 | 0.207 – 0.295 | 4.1 | 11% / 82% | 115,644 | 522.5 | 421.4 – 682.1 | 1,195 Steel Arrows | 100.5 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Maple Bow | 0.095 | 0.093 – 0.099 | 0.077 – 0.11 | 1.4 | 5% / 82% | 176,000 | 795.2 | 641 – 1,038.1 | 1,198 Steel Arrows | 197.16 | Desert Plains |
| Sea Drake | 70 | Long-Range | Maple Bow | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 0.6 | 3% / 8% | 159,649 | 721.3 | 581.4 – 942.3 | 1,199 Steel Arrows | 178.89 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Maple Bow | 0 | 0 – 0.228 | 0 – 0.3 | — | 15% / 83% |  |  | 499.9 – 829.7 | 0 Steel Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Maple Bow | 0.126 | 0.124 – 0.131 | 0.102 – 0.146 | 1.9 | 7% / 80% | 146,666 | 662.7 | 534.2 – 865.4 | 1,198 Steel Arrows | 154.09 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Maple Bow | 0.235 | 0.231 – 0.244 | 0.191 – 0.273 | 3.4 | 11% / 83% | 126,780 | 572.8 | 462 – 747.8 | 1,196 Steel Arrows | 112.41 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Maple Bow | 0.182 | 0.178 – 0.188 | 0.147 – 0.211 | 2.5 | 1% / 82% | 158,857 | 717.8 | 578.7 – 937 | 1,197 Steel Arrows | 172.55 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Maple Bow | 0.223 | 0.219 – 0.231 | 0.181 – 0.259 | 2.9 | 11% / 83% | 128,675 | 581.4 | 468.8 – 759 | 1,196 Steel Arrows | 115.55 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Maple Bow | 0.093 | 0.091 – 0.096 | 0.075 – 0.108 | 1.3 | 5% / 82% | 202,882 | 916.7 | 738.9 – 1,196.6 | 1,198 Steel Arrows | 294.63 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Maple Bow | 0.202 | 0.198 – 0.209 | 0.164 – 0.234 | 2.1 | 1% / 83% | 131,788 | 595.5 | 480.1 – 777.4 | 1,198 Steel Arrows | 120.69 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Maple Bow | 0 | 0 – 0.139 | 0 – 0.182 | — | 13% / 85% |  |  | 456.1 – 758 | 0 Steel Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Maple Bow | 0.214 | 0.21 – 0.222 | 0.174 – 0.249 | 2.8 | 1% / 85% | 158,764 | 717.3 | 578.4 – 934 | 1,197 Steel Arrows | 180.54 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Maple Bow | 0.115 | 0.112 – 0.119 | 0.093 – 0.133 | 0.4 | 7% / 87% | 138,931 | 627.7 | 505.9 – 816 | 1,200 Steel Arrows | 128.87 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Maple Bow | 0.142 | 0.139 – 0.147 | 0.115 – 0.164 | 1.4 | 8% / 88% | 189,873 | 857.9 | 691.5 – 1,116 | 1,198 Steel Arrows | 247.11 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Maple Bow | 0.252 | 0.248 – 0.263 | 0.205 – 0.293 | 4 | 13% / 88% | 194,353 | 878.1 | 708.3 – 1,144.4 | 1,195 Steel Arrows | 213.21 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Maple Bow | 0.147 | 0.151 – 0.164 | 0.127 – 0.213 | 2 | 9% / 86% | 176,599 | 797.9 | 642.9 – 1,038.2 | 1,198 Steel Arrows | 246.38 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Maple Bow | 0.226 | 0.221 – 0.234 | 0.183 – 0.262 | 2.5 | 11% / 86% | 236,824 | 1,070 | 862.8 – 1,393 | 1,197 Steel Arrows | 397.08 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Maple Bow | 0 | 0 – 0.139 | 0 – 0.182 | — | 12% / 85% |  |  | 778.4 – 1,293.9 | 0 Steel Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Maple Bow | 0.168 | 0.172 – 0.187 | 0.144 – 0.244 | 2.4 | 11% / 85% | 159,718 | 721.6 | 581.4 – 941.6 | 1,197 Steel Arrows | 183.78 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Maple Bow | 0.001 | 0.001 – 0.164 | 0.001 – 0.215 | 0 | 1% / 88% | 170,738 | 771.4 | 620.3 – 1,002.7 | 1,200 Steel Arrows | 209.66 | Dreary Barrens |
| Vampire | 79 | Long-Range | Maple Bow | 0.111 | 0.108 – 0.115 | 0.09 – 0.128 | 1.6 | 6% / 83% | 165,393 | 747.3 | 602.4 – 975.7 | 1,198 Steel Arrows | 212.94 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Maple Bow | 0.161 | 0.158 – 0.167 | 0.131 – 0.187 | 1.4 | 9% / 86% | 205,510 | 928.5 | 748.5 – 1,207.9 | 1,198 Steel Arrows | 333.89 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Maple Bow | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.6 | 4% / 89% | 202,797 | 916.3 | 738.5 – 1,191.3 | 1,199 Steel Arrows | 339 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Maple Bow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.6 | 4% / 91% | 249,417 | 1,126.9 | 908.2 – 1,453.9 | 1,199 Steel Arrows | 429.05 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Maple Bow | 0 | 0 – 0.19 | 0 – 0.25 | — | 12% / 87% |  |  | 750.1 – 1,216.1 | 0 Steel Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Maple Bow | 0.143 | 0.145 – 0.157 | 0.123 – 0.184 | 1.2 | 9% / 86% | 58,528 | 264.4 | 213.1 – 343.9 | 1,198 Steel Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Maple Bow | 0.368 | 0.361 – 0.381 | 0.299 – 0.427 | 3.8 | 21% / 89% | 247,016 | 1,116.1 | 900.2 – 1,445.4 | 1,195 Steel Arrows | 398.66 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Maple Bow | 0.097 | 0.095 – 0.101 | 0.079 – 0.113 | 1 | 6% / 84% | 252,173 | 1,139.4 | 918.4 – 1,487.3 | 1,199 Steel Arrows | 448.1 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Maple Bow | 0 | 0 – 0.15 | 0 – 0.197 | — | 12% / 85% |  |  | 655.7 – 1,089.6 | 0 Steel Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Maple Bow | 0.099 | 0.097 – 0.102 | 0.08 – 0.115 | 0.9 | 7% / 85% | 224,697 | 1,015.2 | 818.3 – 1,320.2 | 1,199 Steel Arrows | 410.41 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Maple Bow | 0 | 0 – 0.06 | 0 – 0.078 | — | 6% / 86% |  |  | 805.6 – 1,329.8 | 0 Steel Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Maple Bow | 0.1 | 0.1 – 0.107 | 0.085 – 0.12 | 0.5 | 7% / 88% | 224,077 | 1,012.4 | 815.9 – 1,316.2 | 1,199 Steel Arrows | 395.35 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Maple Bow | 0.129 | 0.132 – 0.143 | 0.111 – 0.183 | 1.7 | 8% / 85% | 202,310 | 914.1 | 736.5 – 1,189.1 | 1,198 Steel Arrows | 338.89 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Maple Bow | 0.219 | 0.214 – 0.227 | 0.178 – 0.254 | 2 | 12% / 87% | 265,295 | 1,198.7 | 966.4 – 1,560 | 1,198 Steel Arrows | 476.46 | Windy Plains |
| Black Dragon | 85 | Long-Range | Maple Bow | 0.103 | 0.101 – 0.107 | 0.084 – 0.12 | 0.9 | 6% / 89% | 234,306 | 1,058.7 | 853.3 – 1,369 | 1,199 Steel Arrows | 426.64 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Maple Bow | 0.099 | 0.097 – 0.102 | 0.08 – 0.115 | 0.8 | 6% / 89% | 280,672 | 1,268.2 | 1,022.1 – 1,642.9 | 1,199 Steel Arrows | 500.22 | Windy Plains |
| Blood Imp | 86 | Long-Range | Maple Bow | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 0.5 | 4% / 86% | 220,980 | 998.4 | 804.7 – 1,298.1 | 1,199 Steel Arrows | 341.81 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Maple Bow | 0.113 | 0.111 – 0.117 | 0.092 – 0.132 | 0.9 | 7% / 87% | 223,882 | 1,011.6 | 815.3 – 1,315.5 | 1,199 Steel Arrows | 404.53 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Maple Bow | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.7 | 6% / 86% | 234,351 | 1,058.9 | 853.4 – 1,376.7 | 1,199 Steel Arrows | 432.65 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Maple Bow | 0.047 | 0.046 – 0.048 | 0.038 – 0.054 | 0.3 | 3% / 86% | 249,085 | 1,125.4 | 907 – 1,463 | 1,200 Steel Arrows | 452.31 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Maple Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 0.7 | 6% / 9% | 242,158 | 1,094.1 | 881.8 – 1,415.2 | 1,199 Steel Arrows | 445.41 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Maple Bow | 0.043 | 0.043 – 0.045 | 0.035 – 0.05 | 0.3 | 3% / 86% | 254,467 | 1,149.8 | 926.6 – 1,494.5 | 1,200 Steel Arrows | 470.86 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Maple Bow | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.5 | 4% / 84% | 265,279 | 1,198.6 | 966 – 1,563.7 | 1,199 Steel Arrows | 493.02 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Maple Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.3 | 4% / 9% | 259,335 | 1,171.7 | 944.3 – 1,516 | 1,200 Steel Arrows | 477.11 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Maple Bow | 0.097 | 0.095 – 0.1 | 0.079 – 0.112 | 0.6 | 6% / 88% | 248,241 | 1,121.6 | 904 – 1,458.3 | 1,199 Steel Arrows | 453.56 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Maple Bow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.6 | 5% / 89% | 248,508 | 1,122.8 | 904.9 – 1,459.8 | 1,199 Steel Arrows | 461.48 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Maple Bow | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 0.1 | 5% / 91% | 237,139 | 1,071.5 | 863.4 – 1,383.2 | 1,200 Steel Arrows | 436.5 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Maple Bow | 0.142 | 0.139 – 0.147 | 0.115 – 0.164 | 1.1 | 9% / 87% | 248,118 | 1,121.1 | 903.6 – 1,458 | 1,199 Steel Arrows | 459.29 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Maple Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.4 | 4% / 85% | 276,795 | 1,250.6 | 1,007.9 – 1,631.5 | 1,200 Steel Arrows | 517.42 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Maple Bow | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 0.3 | 5% / 89% | 221,050 | 998.8 | 804.9 – 1,297.2 | 1,200 Steel Arrows | 384.66 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Maple Bow | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.4 | 4% / 85% | 279,167 | 1,261.3 | 1,016.5 – 1,645.5 | 1,200 Steel Arrows | 522.08 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Maple Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.5 | 3% / 9% | 337,492 | 1,524.9 | 1,228.9 – 1,972.6 | 1,199 Steel Arrows | 632.75 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Maple Bow | 0 | 0 – 0.083 | 0 – 0.108 | — | 9% / 88% |  |  | 766.6 – 1,241.6 | 0 Steel Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Maple Bow | 0 | 0 – 0.061 | 0 – 0.081 | — | 5% / 87% |  |  | 832.9 – 1,367.6 | 0 Steel Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Maple Bow | 0.077 | 0.075 – 0.08 | 0.063 – 0.089 | 0.2 | 5% / 9% | 227,447 | 1,027.7 | 828.2 – 1,329.7 | 1,200 Steel Arrows | 413.02 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Maple Bow | 0.118 | 0.115 – 0.122 | 0.096 – 0.137 | 1 | 7% / 88% | 189,294 | 855.3 | 689.4 – 1,112.3 | 1,199 Steel Arrows | 282.79 | Storm Valley |
| Storm Fang | 92 | Long-Range | Maple Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.5 | 4% / 87% | 275,647 | 1,245.4 | 1,003.7 – 1,619.1 | 1,199 Steel Arrows | 502.22 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Maple Bow | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 0.8 | 6% / 9% | 257,032 | 1,161.3 | 936 – 1,501.9 | 1,199 Steel Arrows | 463.11 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Maple Bow | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 0.5 | 4% / 9% | 301,305 | 1,361.4 | 1,097.2 – 1,761 | 1,199 Steel Arrows | 565.29 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Maple Bow | 0.073 | 0.072 – 0.076 | 0.06 – 0.085 | 0.6 | 5% / 87% | 245,441 | 1,109 | 893.8 – 1,441.8 | 1,199 Steel Arrows | 459.99 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Maple Bow | 0.043 | 0.043 – 0.045 | 0.035 – 0.05 | 0.4 | 3% / 86% | 245,162 | 1,107.7 | 892.7 – 1,440 | 1,200 Steel Arrows | 441.27 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Maple Bow | 0 | 0 – 0.153 | 0 – 0.202 | — | 11% / 9% |  |  | 802.7 – 1,289.6 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Maple Bow | 0 | 0 – 0.195 | 0 – 0.256 | — | 13% / 87% |  |  | 760.3 – 1,237.7 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Maple Bow | 0.112 | 0.11 – 0.116 | 0.091 – 0.13 | 0.9 | 7% / 88% | 288,613 | 1,304 | 1,051 – 1,695.8 | 1,199 Steel Arrows | 541.61 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Maple Bow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 5% / 87% | 222,740 | 1,006.4 | 811 – 1,308.2 | 1,200 Steel Arrows | 407.28 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Maple Bow | 0 | 0 – 0.131 | 0 – 0.171 | — | 11% / 86% |  |  | 794.6 – 1,313.2 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Maple Bow | 0 | 0 – 0.097 | 0 – 0.127 | — | 7% / 89% |  |  | 808.1 – 1,299 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Maple Bow | 0 | 0 – 0.181 | 0 – 0.237 | — | 13% / 87% |  |  | 617.4 – 1,003.4 | 0 Steel Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Maple Bow | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.2 | 3% / 87% | 284,813 | 1,286.9 | 1,037 – 1,672.7 | 1,200 Steel Arrows | 532.24 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Maple Bow | 0.086 | 0.084 – 0.089 | 0.07 – 0.099 | 0.5 | 6% / 88% | 275,428 | 1,244.5 | 1,002.9 – 1,617.9 | 1,199 Steel Arrows | 510.64 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Maple Bow | 0.058 | 0.056 – 0.06 | 0.047 – 0.067 | 0.3 | 4% / 9% | 230,566 | 1,041.8 | 839.5 – 1,347.8 | 1,200 Steel Arrows | 387.89 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Maple Bow | 0.084 | 0.083 – 0.087 | 0.068 – 0.098 | 0.4 | 5% / 88% | 240,353 | 1,086 | 875.2 – 1,411.8 | 1,200 Steel Arrows | 446.64 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Maple Bow | 0.081 | 0.08 – 0.084 | 0.066 – 0.094 | 0.1 | 6% / 9% | 147,190 | 665 | 535.9 – 860.6 | 1,200 Steel Arrows | 253.86 | Kraken's Domain (dungeon) |

### Mốc 40

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Yew Bow | 0.989 | 0.947 – 1.131 | 0.749 – 2.334 | 445 | 9% / 6% | 68 | 0.3 | 0.2 – 0.4 | 656 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Yew Bow | 1.008 | 0.969 – 1.159 | 0.763 – 2.561 | 453.6 | 89% / 6% | 58 | 0.3 | 0.2 – 0.4 | 645 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Yew Bow | 1.018 | 0.982 – 1.174 | 0.769 – 2.8 | 458.3 | 89% / 5% | 27 | 0.1 | 0.1 – 0.2 | 639 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Yew Bow | 1.658 | 1.613 – 1.873 | 1.29 – 2.589 | 373.1 | 87% / 9% | 245 | 1.1 | 0.8 – 1.5 | 744 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Yew Bow | 1.688 | 1.644 – 1.91 | 1.309 – 2.83 | 379.9 | 87% / 1% | 133 | 0.6 | 0.5 – 0.8 | 735 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Yew Bow | 1.89 | 1.828 – 2.101 | 1.511 – 2.752 | 340.1 | 87% / 11% | 304 | 1.4 | 1.1 – 1.9 | 784 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Yew Bow | 2.245 | 2.174 – 2.494 | 1.8 – 3.326 | 336.8 | 84% / 1% | 207 | 0.9 | 0.7 – 1.3 | 788 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Yew Bow | 1.696 | 1.657 – 1.873 | 1.373 – 2.449 | 305.2 | 74% / 16% | 1,173 | 5.3 | 4.1 – 7.2 | 827 Mithril Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Yew Bow | 2.1 | 2.053 – 2.301 | 1.704 – 2.901 | 270.1 | 82% / 15% | 732 | 3.3 | 2.6 – 4.4 | 870 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Yew Bow | 1.946 | 1.907 – 2.154 | 1.568 – 2.806 | 291.9 | 74% / 24% | 1,816 | 8.2 | 6.3 – 11 | 843 Mithril Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Yew Bow | 2.416 | 2.377 – 2.557 | 2.005 – 2.924 | 135.9 | 77% / 23% | 2,203 | 9.9 | 7.9 – 12.9 | 1,034 Mithril Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Yew Bow | 2 | 1.969 – 2.16 | 1.647 – 2.639 | 225 | 71% / 18% | 1,742 | 7.9 | 6.2 – 10.3 | 925 Mithril Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Yew Bow | 2.25 | 2.203 – 2.488 | 1.815 – 3.157 | 289.3 | 75% / 2% | 1,457 | 6.6 | 5.1 – 8.8 | 846 Mithril Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Yew Bow | 2.708 | 2.657 – 2.903 | 2.251 – 3.413 | 187.5 | 71% / 25% | 3,919 | 17.7 | 13.9 – 23.1 | 971 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Yew Bow | 1.933 | 1.905 – 2.08 | 1.615 – 2.558 | 173.9 | 58% / 46% | 13,879 | 62.7 | 49.1 – 81.8 | 987 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Yew Bow | 1.693 | 1.677 – 1.797 | 1.406 – 2.092 | 108.8 | 44% / 42% | 20,997 | 94.9 | 74.9 – 122.4 | 1,067 Mithril Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Yew Bow | 2.511 | 2.465 – 2.664 | 2.094 – 3.054 | 150.7 | 73% / 31% | 6,276 | 28.4 | 22.4 – 36.8 | 1,016 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Yew Bow | 1.862 | 1.833 – 1.986 | 1.553 – 2.347 | 167.6 | 59% / 36% | 12,983 | 58.7 | 45.8 – 76.3 | 995 Mithril Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Yew Bow | 2.307 | 2.276 – 2.42 | 1.912 – 2.716 | 69.2 | 58% / 4% | 11,296 | 51 | 41 – 66.4 | 1,115 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Yew Bow | 1.268 | 1.256 – 1.34 | 1.056 – 1.503 | 60.1 | 29% / 53% | 34,028 | 153.8 | 123.6 – 199.6 | 1,126 Mithril Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Yew Bow | 2.448 | 2.414 – 2.594 | 2.033 – 2.957 | 122.4 | 56% / 4% | 12,152 | 54.9 | 43.4 – 71 | 1,050 Mithril Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Yew Bow | 2.236 | 2.203 – 2.38 | 1.861 – 2.805 | 143.8 | 56% / 4% | 14,658 | 66.2 | 52.4 – 85.9 | 1,024 Mithril Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Yew Bow | 1.14 | 1.128 – 1.21 | 0.946 – 1.4 | 85.5 | 29% / 58% | 25,636 | 115.8 | 92 – 150.4 | 1,095 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Yew Bow | 1.469 | 1.456 – 1.555 | 1.223 – 1.745 | 57.5 | 34% / 65% | 51,523 | 232.8 | 187.1 – 302.7 | 1,130 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Yew Bow | 1.369 | 1.355 – 1.438 | 1.136 – 1.611 | 51.3 | 31% / 65% | 36,356 | 164.3 | 132 – 214.2 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Yew Bow | 1.963 | 1.938 – 2.084 | 1.635 – 2.411 | 126.2 | 48% / 5% | 20,968 | 94.7 | 74.9 – 122.6 | 1,046 Mithril Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Yew Bow | 1.568 | 1.553 – 1.643 | 1.305 – 1.844 | 56.5 | 4% / 5% | 25,004 | 113 | 90.8 – 147 | 1,131 Mithril Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Yew Bow | 0.189 | 0.208 – 1.949 | 0.168 – 2.516 | 6.8 | 53% / 66% | 22,558 | 101.9 | 77.5 – 130.9 | 1,192 Mithril Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Yew Bow | 1.25 | 1.238 – 1.315 | 1.035 – 1.466 | 41.6 | 31% / 56% | 54,684 | 247.1 | 198.4 – 323.4 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Yew Bow | 0.964 | 0.96 – 1.021 | 0.798 – 1.151 | 37.7 | 25% / 53% | 35,020 | 158.2 | 127 – 207.5 | 1,154 Mithril Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Yew Bow | 2.681 | 2.64 – 2.795 | 2.217 – 3.135 | 80.4 | 72% / 52% | 36,690 | 165.8 | 132.1 – 216.1 | 1,102 Mithril Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Yew Bow | 0.867 | 0.904 – 1.004 | 0.75 – 2.023 | 26 | 4% / 57% | 31,147 | 140.7 | 112.3 – 183.9 | 1,168 Mithril Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Yew Bow | 1.116 | 1.108 – 1.174 | 0.924 – 1.317 | 31.4 | 26% / 69% | 60,232 | 272.1 | 218.8 – 356.7 | 1,162 Mithril Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Yew Bow | 0.75 | 0.744 – 0.787 | 0.62 – 0.877 | 22.5 | 19% / 58% | 53,389 | 241.2 | 194.7 – 315.9 | 1,172 Mithril Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Yew Bow | 1.817 | 1.798 – 1.902 | 1.513 – 2.13 | 60.6 | 39% / 58% | 29,583 | 133.7 | 107.5 – 173.5 | 1,126 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Yew Bow | 1.103 | 1.094 – 1.161 | 0.914 – 1.295 | 38.2 | 25% / 69% | 41,578 | 187.9 | 150.8 – 246.3 | 1,153 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Yew Bow | 1.275 | 1.26 – 1.332 | 1.051 – 1.481 | 35.9 | 32% / 58% | 35,319 | 159.6 | 128.2 – 209.4 | 1,156 Mithril Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Yew Bow | 1.026 | 1.017 – 1.078 | 0.849 – 1.2 | 30.8 | 24% / 7% | 46,914 | 212 | 170.4 – 277.7 | 1,162 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Yew Bow | 1.531 | 1.517 – 1.611 | 1.268 – 1.796 | 41.8 | 32% / 64% | 65,456 | 295.8 | 237.4 – 387.1 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Yew Bow | 0.607 | 0.596 – 0.631 | 0.494 – 0.704 | 6.7 | 17% / 77% | 63,027 | 284.8 | 229.8 – 372.4 | 1,192 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Yew Bow | 0.948 | 0.935 – 0.989 | 0.775 – 1.101 | 16.1 | 21% / 76% | 69,598 | 314.5 | 254.3 – 413 | 1,180 Mithril Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Yew Bow | 0.828 | 0.821 – 0.87 | 0.685 – 0.969 | 26.6 | 21% / 59% | 51,283 | 231.7 | 186.5 – 302.9 | 1,167 Mithril Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Yew Bow | 1.151 | 1.14 – 1.208 | 0.949 – 1.343 | 28.8 | 26% / 74% | 72,458 | 327.4 | 263.4 – 428.4 | 1,165 Mithril Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Yew Bow | 0.526 | 0.55 – 0.611 | 0.454 – 1.096 | 18.9 | 23% / 71% | 75,244 | 340 | 273.4 – 444.2 | 1,177 Mithril Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Yew Bow | 1.48 | 1.467 – 1.554 | 1.225 – 1.735 | 38.1 | 31% / 65% | 37,766 | 170.6 | 137 – 223.7 | 1,153 Mithril Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Yew Bow | 0 | 0 – 1.119 | 0 – 1.471 | — | 34% / 59% |  |  | 113.3 – 185.8 | 0 Mithril Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Yew Bow | 1.034 | 1.025 – 1.085 | 0.854 – 1.209 | 24.5 | 24% / 72% | 46,173 | 208.6 | 168.1 – 273 | 1,170 Mithril Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Yew Bow | 0.785 | 0.774 – 0.819 | 0.642 – 0.913 | 18.6 | 2% / 6% | 54,232 | 245 | 198.3 – 321.4 | 1,177 Mithril Arrows | 0.03 | Silted Oasis |
| Sailfish | 48 | Accurate | Yew Bow | 0.393 | 0.41 – 0.453 | 0.338 – 0.782 | 12.6 | 18% / 61% | 72,120 | 325.9 | 263.3 – 425.6 | 1,184 Mithril Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Yew Bow | 0.725 | 0.716 – 0.758 | 0.594 – 0.847 | 15.5 | 16% / 77% | 78,811 | 356.1 | 288 – 467.7 | 1,181 Mithril Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Yew Bow | 0.554 | 0.578 – 0.638 | 0.477 – 1.065 | 13.5 | 25% / 65% | 54,994 | 248.5 | 200.7 – 324.5 | 1,184 Mithril Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Yew Bow | 0.698 | 0.69 – 0.73 | 0.574 – 0.817 | 17.5 | 18% / 63% | 54,682 | 247.1 | 199.9 – 324.3 | 1,179 Mithril Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Yew Bow | 0.519 | 0.541 – 0.598 | 0.447 – 0.999 | 14.2 | 24% / 67% | 89,536 | 404.6 | 326.7 – 528.4 | 1,183 Mithril Arrows | 4.41 | Crescent Lake |
| Wyvern | 51 | Accurate | Yew Bow | 1.032 | 1.015 – 1.075 | 0.843 – 1.197 | 14.3 | 27% / 69% | 66,126 | 298.8 | 241.6 – 392.1 | 1,182 Mithril Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Yew Bow | 0.924 | 0.911 – 0.966 | 0.76 – 1.079 | 18.5 | 21% / 75% | 82,386 | 372.2 | 301.2 – 488.3 | 1,177 Mithril Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Yew Bow | 0.463 | 0.459 – 0.485 | 0.381 – 0.543 | 14.9 | 1% / 75% | 108,308 | 489.4 | 395.7 – 642.5 | 1,182 Mithril Arrows | 3.61 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Yew Bow | 0.902 | 0.89 – 0.942 | 0.74 – 1.054 | 17.7 | 23% / 68% | 66,719 | 301.5 | 243.9 – 395.6 | 1,178 Mithril Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Yew Bow | 0.153 | 0.151 – 0.16 | 0.125 – 0.18 | 3.4 | 4% / 65% | 84,078 | 379.9 | 306.4 – 496.6 | 1,196 Mithril Arrows | 17.4 | Sea Cliffside |
| Culfish | 54 | Accurate | Yew Bow | 0.638 | 0.666 – 0.735 | 0.55 – 1.369 | 16.4 | 27% / 69% | 78,816 | 356.1 | 287 – 465.2 | 1,180 Mithril Arrows | 0.02 | Crescent Lake |
| Gas Ball | 54 | Accurate | Yew Bow | 1.028 | 1.023 – 1.093 | 0.859 – 1.237 | 46.3 | 23% / 73% | 94,174 | 425.5 | 341.8 – 556.7 | 1,143 Mithril Arrows | 1.63 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Yew Bow | 0 | 0 – 1.533 | 0 – 2.013 | — | 4% / 69% |  |  | 169.2 – 277.4 | 0 Mithril Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Yew Bow | 0.584 | 0.576 – 0.611 | 0.478 – 0.683 | 11.2 | 15% / 67% | 84,648 | 382.5 | 309.1 – 500.9 | 1,186 Mithril Arrows | 0.88 | Towering Divide |
| Green Dragon | 55 | Accurate | Yew Bow | 0.646 | 0.637 – 0.674 | 0.526 – 0.751 | 7.8 | 15% / 81% | 109,556 | 495 | 399.6 – 647.1 | 1,190 Mithril Arrows | 14.75 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Yew Bow | 1.213 | 1.197 – 1.265 | 0.994 – 1.413 | 21.4 | 26% / 71% | 56,262 | 254.2 | 205.4 – 333.1 | 1,174 Mithril Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Yew Bow | 0.568 | 0.56 – 0.593 | 0.465 – 0.663 | 10.7 | 13% / 77% | 110,544 | 499.5 | 403.6 – 653.9 | 1,187 Mithril Arrows | 17.88 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Yew Bow | 0.296 | 0.307 – 0.342 | 0.256 – 0.604 | 6.8 | 15% / 68% | 86,404 | 390.4 | 314.9 – 510.5 | 1,192 Mithril Arrows | 11.98 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Yew Bow | 0.697 | 0.686 – 0.726 | 0.568 – 0.809 | 11 | 16% / 8% | 104,006 | 469.9 | 379.8 – 615.3 | 1,186 Mithril Arrows | 18.36 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Yew Bow | 0 | 0 – 0.635 | 0 – 0.84 | — | 2% / 72% |  |  | 381.7 – 631.2 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Yew Bow | 1.101 | 1.084 – 1.148 | 0.898 – 1.277 | 12.4 | 24% / 72% | 89,086 | 402.5 | 325.3 – 527.6 | 1,185 Mithril Arrows | 19.22 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Yew Bow | 0.812 | 0.8 – 0.846 | 0.663 – 0.943 | 12 | 21% / 74% | 77,950 | 352.2 | 284.6 – 461.5 | 1,185 Mithril Arrows | 0.83 | Desert Plains |
| Stone Elemental | 60 | Accurate | Yew Bow | 0 | 0 – 0.975 | 0 – 1.288 | — | 27% / 81% |  |  | 297 – 489.9 | 0 Mithril Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Yew Bow | 0 | 0 – 0.689 | 0 – 0.905 | — | 21% / 7% |  |  | 325.7 – 538.2 | 0 Mithril Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Yew Bow | 0.137 | 0.151 – 1.108 | 0.121 – 1.464 | 1.9 | 29% / 76% | 106,893 | 483 | 388.6 – 628.5 | 1,198 Mithril Arrows | 23.73 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Yew Bow | 0.311 | 0.322 – 0.354 | 0.268 – 0.515 | 4.6 | 13% / 72% | 114,541 | 517.5 | 416.9 – 677.1 | 1,194 Mithril Arrows | 46.03 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Yew Bow | 0.612 | 0.635 – 0.698 | 0.527 – 1.091 | 9 | 22% / 74% | 106,232 | 480 | 387.5 – 627.3 | 1,189 Mithril Arrows | 27.21 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Yew Bow | 0.368 | 0.381 – 0.42 | 0.317 – 0.637 | 5.4 | 14% / 8% | 105,297 | 475.8 | 383.4 – 622.4 | 1,193 Mithril Arrows | 34.65 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Yew Bow | 1.005 | 0.992 – 1.048 | 0.821 – 1.168 | 15.1 | 22% / 75% | 97,601 | 441 | 356.6 – 579.1 | 1,182 Mithril Arrows | 27.97 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Yew Bow | 0.416 | 0.407 – 0.431 | 0.338 – 0.482 | 3.4 | 14% / 79% | 102,429 | 462.8 | 373.2 – 605 | 1,196 Mithril Arrows | 12.96 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Yew Bow | 0.525 | 0.517 – 0.547 | 0.427 – 0.61 | 7 | 14% / 76% | 139,528 | 630.4 | 508.8 – 824.4 | 1,192 Mithril Arrows | 59.48 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Yew Bow | 0.571 | 0.591 – 0.651 | 0.49 – 1.028 | 8 | 21% / 75% | 111,274 | 502.8 | 405.7 – 657.3 | 1,190 Mithril Arrows | 33.84 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Yew Bow | 0.433 | 0.427 – 0.452 | 0.353 – 0.504 | 6.5 | 12% / 72% | 119,377 | 539.4 | 435.3 – 705.4 | 1,192 Mithril Arrows | 35.01 | Towering Divide |
| Blue Dragon | 65 | Accurate | Yew Bow | 0.467 | 0.461 – 0.487 | 0.38 – 0.543 | 5 | 12% / 84% | 142,924 | 645.8 | 521 – 842.7 | 1,194 Mithril Arrows | 62.63 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Yew Bow | 0.423 | 0.417 – 0.441 | 0.344 – 0.491 | 5.4 | 1% / 83% | 145,401 | 657 | 530.1 – 857.7 | 1,193 Mithril Arrows | 70.53 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Yew Bow | 0 | 0 – 0.671 | 0 – 0.889 | — | 2% / 84% |  |  | 489.9 – 811 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Yew Bow | 0.424 | 0.417 – 0.442 | 0.345 – 0.492 | 5.2 | 1% / 83% | 138,467 | 625.6 | 504.8 – 816.8 | 1,194 Mithril Arrows | 56.51 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Yew Bow | 0.532 | 0.524 – 0.555 | 0.433 – 0.619 | 6.6 | 13% / 83% | 145,968 | 659.5 | 532.3 – 861.1 | 1,192 Mithril Arrows | 88.35 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Yew Bow | 0.29 | 0.284 – 0.302 | 0.235 – 0.336 | 3.3 | 8% / 76% | 128,987 | 582.8 | 470 – 761.8 | 1,196 Mithril Arrows | 82.49 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Yew Bow | 0.803 | 0.791 – 0.838 | 0.654 – 0.932 | 9 | 18% / 77% | 100,774 | 455.3 | 367.7 – 595.4 | 1,189 Mithril Arrows | 27.55 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Yew Bow | 0.28 | 0.275 – 0.291 | 0.227 – 0.324 | 2.9 | 8% / 77% | 157,885 | 713.4 | 575.2 – 932.3 | 1,196 Mithril Arrows | 93.18 | Desert Plains |
| Sea Drake | 70 | Accurate | Yew Bow | 0.176 | 0.173 – 0.183 | 0.143 – 0.205 | 1.3 | 5% / 75% | 142,280 | 642.9 | 518.2 – 839.6 | 1,198 Mithril Arrows | 84.5 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Yew Bow | 0 | 0 – 0.778 | 0 – 1.025 | — | 26% / 79% |  |  | 452.8 – 749.6 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Yew Bow | 0.354 | 0.348 – 0.368 | 0.287 – 0.41 | 3.8 | 1% / 75% | 131,211 | 592.9 | 478.1 – 775.2 | 1,195 Mithril Arrows | 68.95 | Glowing Depths |
| Glowsquid | 72 | Accurate | Yew Bow | 0.752 | 0.739 – 0.781 | 0.612 – 0.872 | 7.7 | 18% / 78% | 111,072 | 501.9 | 405.1 – 656.1 | 1,191 Mithril Arrows | 32.93 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Yew Bow | 0.642 | 0.63 – 0.668 | 0.522 – 0.745 | 6.2 | 19% / 78% | 143,418 | 648 | 522.9 – 847.5 | 1,192 Mithril Arrows | 80.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Yew Bow | 0.719 | 0.705 – 0.747 | 0.585 – 0.834 | 6.6 | 17% / 79% | 113,130 | 511.1 | 412.5 – 668.5 | 1,192 Mithril Arrows | 35.08 | Glowing Depths |
| Sand Drake | 73 | Accurate | Yew Bow | 0.264 | 0.258 – 0.273 | 0.214 – 0.306 | 2.6 | 8% / 78% | 183,865 | 830.8 | 669.8 – 1,085.4 | 1,197 Mithril Arrows | 148.2 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Yew Bow | 0.658 | 0.645 – 0.684 | 0.535 – 0.763 | 4.7 | 17% / 79% | 116,287 | 525.4 | 423.9 – 687.5 | 1,194 Mithril Arrows | 39.17 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Yew Bow | 0 | 0 – 0.515 | 0 – 0.676 | — | 23% / 82% |  |  | 419.4 – 696.6 | 0 Mithril Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Yew Bow | 0.582 | 0.571 – 0.605 | 0.473 – 0.675 | 5.3 | 14% / 82% | 141,617 | 639.9 | 516.2 – 836.2 | 1,194 Mithril Arrows | 82.04 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Yew Bow | 0.399 | 0.39 – 0.412 | 0.324 – 0.463 | 1 | 12% / 84% | 125,116 | 565.3 | 455.6 – 737.9 | 1,199 Mithril Arrows | 44.77 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Yew Bow | 0.325 | 0.319 – 0.337 | 0.264 – 0.377 | 2.2 | 9% / 86% | 175,117 | 791.2 | 637.9 – 1,029.9 | 1,197 Mithril Arrows | 122.53 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Yew Bow | 0.717 | 0.705 – 0.745 | 0.584 – 0.832 | 8.1 | 18% / 85% | 177,851 | 803.6 | 648.8 – 1,048.2 | 1,190 Mithril Arrows | 99.79 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Yew Bow | 0.363 | 0.375 – 0.412 | 0.313 – 0.581 | 3.5 | 13% / 82% | 158,361 | 715.5 | 576.2 – 934.1 | 1,196 Mithril Arrows | 116.96 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Yew Bow | 0.72 | 0.706 – 0.749 | 0.585 – 0.835 | 5.6 | 18% / 82% | 211,911 | 957.5 | 772.6 – 1,250.1 | 1,193 Mithril Arrows | 204.16 | Windy Plains |
| Baby Wurm | 79 | Accurate | Yew Bow | 0 | 0 – 0.508 | 0 – 0.666 | — | 22% / 81% |  |  | 716 – 1,189.4 | 0 Mithril Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Yew Bow | 0.412 | 0.426 – 0.468 | 0.355 – 0.665 | 4.1 | 15% / 81% | 142,953 | 645.9 | 520.2 – 844.8 | 1,195 Mithril Arrows | 85.05 | Dreary Barrens |
| Nightwing | 79 | Accurate | Yew Bow | 0.063 | 0.07 – 0.506 | 0.056 – 0.666 | 0.6 | 16% / 85% | 156,782 | 708.4 | 569.6 – 922.1 | 1,199 Mithril Arrows | 104.26 | Dreary Barrens |
| Vampire | 79 | Accurate | Yew Bow | 0.403 | 0.397 – 0.42 | 0.328 – 0.468 | 4.1 | 12% / 8% | 151,212 | 683.2 | 551.1 – 893.6 | 1,195 Mithril Arrows | 107.56 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Yew Bow | 0.454 | 0.445 – 0.47 | 0.369 – 0.527 | 2.7 | 12% / 83% | 185,293 | 837.2 | 675.1 – 1,092.9 | 1,197 Mithril Arrows | 169.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Yew Bow | 0.243 | 0.238 – 0.252 | 0.197 – 0.282 | 1.5 | 7% / 86% | 187,090 | 845.3 | 681.4 – 1,099.7 | 1,198 Mithril Arrows | 183.14 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Yew Bow | 0.194 | 0.19 – 0.201 | 0.157 – 0.225 | 1.2 | 6% / 9% | 235,303 | 1,063.2 | 857 – 1,374.5 | 1,199 Mithril Arrows | 244.62 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Yew Bow | 0.014 | 0.015 – 0.547 | 0.012 – 0.72 | 0.1 | 17% / 85% | 197,731 | 893.4 | 718.1 – 1,162.9 | 1,200 Mithril Arrows | 142.7 | Dreary Barrens |
| Moongazer | 81 | Accurate | Yew Bow | 0.369 | 0.376 – 0.409 | 0.318 – 0.507 | 2.2 | 12% / 83% | 46,552 | 210.3 | 169.5 – 274.6 | 1,197 Mithril Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Yew Bow | 0.415 | 0.408 – 0.433 | 0.337 – 0.482 | 3 | 12% / 87% | 229,643 | 1,037.6 | 836.7 – 1,351.2 | 1,196 Mithril Arrows | 211.69 | Windy Plains |
| Elder Vampire | 82 | Accurate | Yew Bow | 0.364 | 0.356 – 0.377 | 0.295 – 0.422 | 2.7 | 11% / 81% | 231,537 | 1,046.1 | 843.5 – 1,367 | 1,197 Mithril Arrows | 256.13 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Yew Bow | 0 | 0 – 0.535 | 0 – 0.702 | — | 21% / 82% |  |  | 604.6 – 1,003.5 | 0 Mithril Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Yew Bow | 0.373 | 0.365 – 0.386 | 0.303 – 0.432 | 2.4 | 12% / 82% | 207,466 | 937.4 | 755.8 – 1,223.7 | 1,197 Mithril Arrows | 245.4 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Yew Bow | 0 | 0 – 0.187 | 0 – 0.243 | — | 9% / 83% |  |  | 745.1 – 1,238.9 | 0 Mithril Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Yew Bow | 0.276 | 0.278 – 0.299 | 0.238 – 0.342 | 0.9 | 1% / 86% | 204,556 | 924.2 | 744.8 – 1,201.8 | 1,199 Mithril Arrows | 217.87 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Yew Bow | 0.378 | 0.391 – 0.429 | 0.326 – 0.591 | 3.5 | 14% / 82% | 181,789 | 821.4 | 661.5 – 1,072.3 | 1,196 Mithril Arrows | 175.43 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Yew Bow | 0.612 | 0.6 – 0.634 | 0.498 – 0.71 | 3.9 | 16% / 84% | 240,186 | 1,085.2 | 875.3 – 1,416.8 | 1,195 Mithril Arrows | 265.57 | Windy Plains |
| Black Dragon | 85 | Accurate | Yew Bow | 0.241 | 0.236 – 0.249 | 0.195 – 0.279 | 1.5 | 7% / 88% | 218,322 | 986.4 | 795.2 – 1,283.3 | 1,198 Mithril Arrows | 252.38 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Yew Bow | 0.321 | 0.314 – 0.332 | 0.261 – 0.372 | 1.9 | 1% / 87% | 260,170 | 1,175.5 | 947.7 – 1,529.7 | 1,198 Mithril Arrows | 286.54 | Windy Plains |
| Blood Imp | 86 | Accurate | Yew Bow | 0.234 | 0.229 – 0.243 | 0.19 – 0.272 | 1.4 | 8% / 83% | 205,023 | 926.3 | 746.7 – 1,209.3 | 1,198 Mithril Arrows | 181.26 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Yew Bow | 0.386 | 0.378 – 0.4 | 0.314 – 0.448 | 2.2 | 11% / 84% | 203,207 | 918.1 | 740.2 – 1,198.7 | 1,197 Mithril Arrows | 228.9 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Yew Bow | 0.318 | 0.312 – 0.33 | 0.259 – 0.369 | 1.7 | 11% / 83% | 217,399 | 982.3 | 791.9 – 1,282.6 | 1,198 Mithril Arrows | 269.08 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Yew Bow | 0.146 | 0.142 – 0.151 | 0.118 – 0.169 | 0.8 | 5% / 82% | 229,963 | 1,039 | 837.4 – 1,356.3 | 1,199 Mithril Arrows | 268.85 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Yew Bow | 0.21 | 0.206 – 0.218 | 0.171 – 0.244 | 1.1 | 7% / 88% | 226,276 | 1,022.4 | 824.1 – 1,329.7 | 1,199 Mithril Arrows | 273.12 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Yew Bow | 0.136 | 0.133 – 0.141 | 0.11 – 0.158 | 0.6 | 5% / 83% | 235,364 | 1,063.4 | 857.1 – 1,388.1 | 1,199 Mithril Arrows | 295.26 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Yew Bow | 0.175 | 0.172 – 0.182 | 0.142 – 0.204 | 1 | 6% / 81% | 243,866 | 1,101.8 | 888.1 – 1,439.2 | 1,199 Mithril Arrows | 312.53 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Yew Bow | 0.177 | 0.174 – 0.184 | 0.144 – 0.206 | 0.8 | 6% / 88% | 241,628 | 1,091.7 | 879.9 – 1,419.6 | 1,199 Mithril Arrows | 291.65 | Bloodlands |
| Blood Summoner | 90 | Accurate | Yew Bow | 0.334 | 0.327 – 0.346 | 0.271 – 0.387 | 1.5 | 1% / 85% | 226,509 | 1,023.4 | 825 – 1,335.9 | 1,198 Mithril Arrows | 262.45 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Yew Bow | 0.245 | 0.24 – 0.254 | 0.199 – 0.285 | 1.4 | 8% / 86% | 230,553 | 1,041.7 | 839.7 – 1,355.1 | 1,198 Mithril Arrows | 291.63 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Yew Bow | 0.166 | 0.162 – 0.171 | 0.135 – 0.192 | 0.2 | 6% / 9% | 222,695 | 1,006.2 | 810.9 – 1,301.9 | 1,200 Mithril Arrows | 269.62 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Yew Bow | 0.4 | 0.391 – 0.414 | 0.325 – 0.464 | 2.1 | 12% / 84% | 225,911 | 1,020.7 | 822.9 – 1,332.7 | 1,197 Mithril Arrows | 278 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Yew Bow | 0.165 | 0.161 – 0.17 | 0.134 – 0.191 | 0.9 | 6% / 81% | 254,975 | 1,152 | 928.5 – 1,504.8 | 1,199 Mithril Arrows | 337.81 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Yew Bow | 0.268 | 0.262 – 0.277 | 0.217 – 0.31 | 0.7 | 9% / 87% | 203,245 | 918.3 | 740.1 – 1,194 | 1,199 Mithril Arrows | 211.51 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Yew Bow | 0.167 | 0.163 – 0.173 | 0.135 – 0.194 | 0.9 | 6% / 82% | 258,156 | 1,166.4 | 940.1 – 1,522.6 | 1,199 Mithril Arrows | 344.41 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Yew Bow | 0.175 | 0.171 – 0.181 | 0.142 – 0.203 | 1.1 | 5% / 88% | 315,186 | 1,424.1 | 1,147.8 – 1,852.1 | 1,199 Mithril Arrows | 433.66 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Yew Bow | 0 | 0 – 0.317 | 0 – 0.417 | — | 16% / 86% |  |  | 719 – 1,193 | 0 Mithril Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Yew Bow | 0 | 0 – 0.235 | 0 – 0.309 | — | 1% / 84% |  |  | 777 – 1,291.3 | 0 Mithril Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Yew Bow | 0.184 | 0.18 – 0.19 | 0.149 – 0.213 | 0.4 | 6% / 89% | 213,356 | 964 | 776.9 – 1,252 | 1,200 Mithril Arrows | 246.5 | Storm Valley |
| Storm Elemental | 92 | Accurate | Yew Bow | 0.335 | 0.328 – 0.347 | 0.272 – 0.389 | 1.9 | 1% / 85% | 173,414 | 783.5 | 631.7 – 1,019.6 | 1,198 Mithril Arrows | 142.2 | Storm Valley |
| Storm Fang | 92 | Accurate | Yew Bow | 0.206 | 0.202 – 0.214 | 0.167 – 0.239 | 1.2 | 7% / 84% | 257,297 | 1,162.5 | 937.1 – 1,517.5 | 1,198 Mithril Arrows | 304.48 | Storm Valley |
| Storm Lynx | 92 | Accurate | Yew Bow | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 1.3 | 6% / 89% | 240,886 | 1,088.4 | 877.3 – 1,413.8 | 1,198 Mithril Arrows | 272.55 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Yew Bow | 0.193 | 0.189 – 0.2 | 0.157 – 0.224 | 1.1 | 6% / 88% | 281,401 | 1,271.4 | 1,024.8 – 1,653.7 | 1,199 Mithril Arrows | 388.53 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Yew Bow | 0.282 | 0.276 – 0.292 | 0.229 – 0.327 | 1.7 | 1% / 84% | 229,175 | 1,035.5 | 834.7 – 1,351.7 | 1,198 Mithril Arrows | 322.61 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Yew Bow | 0.135 | 0.132 – 0.139 | 0.109 – 0.156 | 0.8 | 5% / 83% | 227,525 | 1,028 | 828.6 – 1,341.9 | 1,199 Mithril Arrows | 258.78 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Yew Bow | 0 | 0 – 0.361 | 0 – 0.475 | — | 13% / 88% |  |  | 751 – 1,210.6 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Yew Bow | 0 | 0 – 0.538 | 0 – 0.709 | — | 18% / 84% |  |  | 694.1 – 1,152.1 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Yew Bow | 0.319 | 0.313 – 0.331 | 0.259 – 0.37 | 1.8 | 9% / 86% | 264,995 | 1,197.3 | 965.2 – 1,558 | 1,198 Mithril Arrows | 357.68 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Yew Bow | 0.259 | 0.254 – 0.268 | 0.21 – 0.301 | 0.9 | 1% / 84% | 208,042 | 940 | 757.6 – 1,227 | 1,199 Mithril Arrows | 249.65 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Yew Bow | 0 | 0 – 0.468 | 0 – 0.614 | — | 2% / 83% |  |  | 739.2 – 1,227.3 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Yew Bow | 0 | 0 – 0.313 | 0 – 0.41 | — | 12% / 87% |  |  | 753.4 – 1,224.1 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Yew Bow | 0 | 0 – 0.504 | 0 – 0.661 | — | 18% / 85% |  |  | 564.8 – 937.8 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Yew Bow | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 0.4 | 5% / 84% | 264,885 | 1,196.8 | 964.5 – 1,562.2 | 1,200 Mithril Arrows | 353.63 | Drowned Abyss |
| Drowned One | 95 | Accurate | Yew Bow | 0.296 | 0.29 – 0.307 | 0.24 – 0.344 | 1.3 | 9% / 86% | 252,815 | 1,142.3 | 920.8 – 1,485.8 | 1,198 Mithril Arrows | 316.66 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Yew Bow | 0.177 | 0.173 – 0.183 | 0.143 – 0.205 | 0.7 | 6% / 88% | 215,672 | 974.5 | 785.4 – 1,267.1 | 1,199 Mithril Arrows | 214.43 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Yew Bow | 0.294 | 0.287 – 0.304 | 0.238 – 0.341 | 1 | 9% / 86% | 220,906 | 998.1 | 804.5 – 1,298.1 | 1,199 Mithril Arrows | 278.51 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Yew Bow | 0.236 | 0.231 – 0.244 | 0.192 – 0.273 | 0.1 | 8% / 88% | 136,287 | 615.8 | 496.2 – 800.4 | 1,200 Mithril Arrows | 140.62 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Mithril 2H Crossbow | 0.641 | 0.617 – 0.727 | 0.493 – 1.79 | 412.3 | 9% / 6% | 73 | 0.3 | 0.2 – 0.5 | 580 Ruby Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Mithril 2H Crossbow | 0.653 | 0.628 – 0.741 | 0.5 – 1.989 | 419.9 | 9% / 6% | 61 | 0.3 | 0.2 – 0.4 | 572 Ruby Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Mithril 2H Crossbow | 0.659 | 0.634 – 0.748 | 0.503 – 2.163 | 423.4 | 89% / 5% | 29 | 0.1 | 0.1 – 0.2 | 568 Ruby Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Mithril 2H Crossbow | 1.084 | 1.05 – 1.213 | 0.86 – 1.915 | 348.3 | 86% / 9% | 255 | 1.1 | 0.9 – 1.6 | 645 Ruby Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Mithril 2H Crossbow | 1.111 | 1.079 – 1.25 | 0.877 – 2.113 | 357.3 | 86% / 1% | 138 | 0.6 | 0.5 – 0.9 | 636 Ruby Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Mithril 2H Crossbow | 1.254 | 1.22 – 1.403 | 1.011 – 1.993 | 322.3 | 84% / 11% | 313 | 1.4 | 1.1 – 1.9 | 671 Ruby Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Mithril 2H Crossbow | 1.562 | 1.513 – 1.748 | 1.255 – 2.451 | 334.7 | 86% / 1% | 207 | 0.9 | 0.7 – 1.3 | 659 Ruby Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Mithril 2H Crossbow | 1.218 | 1.188 – 1.363 | 0.985 – 1.909 | 313.3 | 81% / 16% | 1,159 | 5.2 | 4.1 – 7.1 | 681 Ruby Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Mithril 2H Crossbow | 1.406 | 1.377 – 1.535 | 1.146 – 2.018 | 258.3 | 78% / 15% | 744 | 3.4 | 2.6 – 4.4 | 737 Ruby Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Mithril 2H Crossbow | 1.272 | 1.243 – 1.4 | 1.031 – 1.937 | 272.6 | 69% / 24% | 1,867 | 8.4 | 6.6 – 11.2 | 722 Ruby Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Mithril 2H Crossbow | 1.551 | 1.533 – 1.646 | 1.293 – 1.897 | 124.6 | 69% / 23% | 2,232 | 10.1 | 8 – 13 | 873 Ruby Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Mithril 2H Crossbow | 1.468 | 1.444 – 1.596 | 1.208 – 2.067 | 235.9 | 77% / 18% | 1,717 | 7.8 | 6.1 – 10.2 | 760 Ruby Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Mithril 2H Crossbow | 1.604 | 1.572 – 1.776 | 1.294 – 2.355 | 294.5 | 79% / 2% | 1,446 | 6.5 | 5.1 – 8.8 | 700 Ruby Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Mithril 2H Crossbow | 1.855 | 1.823 – 1.991 | 1.544 – 2.396 | 183.5 | 69% / 25% | 3,938 | 17.8 | 14 – 23.2 | 813 Ruby Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Mithril 2H Crossbow | 1.342 | 1.323 – 1.445 | 1.122 – 1.796 | 172.6 | 56% / 46% | 13,903 | 62.8 | 49.1 – 81.9 | 824 Ruby Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Mithril 2H Crossbow | 0.967 | 0.959 – 1.031 | 0.802 – 1.211 | 88.8 | 34% / 42% | 21,479 | 97 | 77 – 125.7 | 910 Ruby Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Mithril 2H Crossbow | 1.655 | 1.626 – 1.758 | 1.376 – 2.009 | 141.8 | 66% / 31% | 6,342 | 28.7 | 22.7 – 37.2 | 855 Ruby Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Mithril 2H Crossbow | 1.057 | 1.046 – 1.131 | 0.878 – 1.373 | 135.8 | 46% / 36% | 13,490 | 61 | 48.2 – 79 | 862 Ruby Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Mithril 2H Crossbow | 1.548 | 1.529 – 1.62 | 1.285 – 1.813 | 66.4 | 53% / 4% | 11,332 | 51.2 | 41.1 – 66.5 | 932 Ruby Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Mithril 2H Crossbow | 1.149 | 1.137 – 1.214 | 0.951 – 1.401 | 77.7 | 39% / 53% | 33,376 | 150.8 | 120.4 – 196.9 | 921 Ruby Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Mithril 2H Crossbow | 1.903 | 1.881 – 2.026 | 1.582 – 2.384 | 136 | 65% / 4% | 11,960 | 54 | 42.8 – 70 | 861 Ruby Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Mithril 2H Crossbow | 1.775 | 1.751 – 1.901 | 1.481 – 2.3 | 163 | 65% / 4% | 14,320 | 64.7 | 50.6 – 84.2 | 834 Ruby Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Mithril 2H Crossbow | 0.977 | 0.975 – 1.046 | 0.811 – 1.284 | 104.7 | 38% / 58% | 25,087 | 113.3 | 89.6 – 146.2 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Mithril 2H Crossbow | 0.993 | 0.986 – 1.053 | 0.83 – 1.192 | 55.5 | 33% / 65% | 51,632 | 233.3 | 187.5 – 303.7 | 943 Ruby Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Mithril 2H Crossbow | 0.76 | 0.757 – 0.806 | 0.63 – 0.908 | 40.7 | 24% / 65% | 36,771 | 166.1 | 133.4 – 217.5 | 958 Ruby Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Mithril 2H Crossbow | 1.636 | 1.614 – 1.749 | 1.364 – 2.087 | 150.3 | 59% / 5% | 20,377 | 92.1 | 72.6 – 119.5 | 847 Ruby Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Mithril 2H Crossbow | 0.817 | 0.81 – 0.86 | 0.676 – 0.964 | 42 | 29% / 5% | 25,395 | 114.7 | 92.1 – 150.2 | 957 Ruby Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Mithril 2H Crossbow | 0.305 | 0.339 – 1.36 | 0.273 – 1.756 | 15.7 | 52% / 66% | 22,352 | 101 | 77.5 – 130.1 | 984 Ruby Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Mithril 2H Crossbow | 0.617 | 0.614 – 0.652 | 0.511 – 0.738 | 29.4 | 22% / 56% | 55,400 | 250.3 | 201.4 – 327.7 | 970 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Mithril 2H Crossbow | 1.122 | 1.112 – 1.189 | 0.933 – 1.338 | 62.7 | 42% / 53% | 34,093 | 154 | 123.9 – 199.9 | 936 Ruby Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Mithril 2H Crossbow | 1.762 | 1.739 – 1.841 | 1.46 – 2.065 | 75.5 | 65% / 52% | 36,890 | 166.7 | 133.2 – 217.4 | 923 Ruby Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Mithril 2H Crossbow | 0.713 | 0.749 – 0.827 | 0.618 – 1.861 | 30.5 | 52% / 57% | 30,999 | 140.1 | 110.5 – 182.9 | 969 Ruby Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Mithril 2H Crossbow | 1.049 | 1.044 – 1.107 | 0.869 – 1.243 | 42.2 | 34% / 69% | 59,550 | 269.1 | 216 – 352.1 | 957 Ruby Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Mithril 2H Crossbow | 0.818 | 0.812 – 0.861 | 0.677 – 0.965 | 35.1 | 29% / 58% | 52,688 | 238.1 | 191.2 – 312.5 | 964 Ruby Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Mithril 2H Crossbow | 1.653 | 1.633 – 1.734 | 1.368 – 1.967 | 78.7 | 51% / 58% | 29,001 | 131 | 104.5 – 171 | 920 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Mithril 2H Crossbow | 1.019 | 1.012 – 1.078 | 0.846 – 1.206 | 50.4 | 33% / 69% | 41,041 | 185.4 | 149 – 241.9 | 949 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Mithril 2H Crossbow | 0.636 | 0.632 – 0.668 | 0.526 – 0.749 | 25.6 | 22% / 58% | 35,704 | 161.3 | 129.9 – 211 | 974 Ruby Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Mithril 2H Crossbow | 0.97 | 0.961 – 1.021 | 0.803 – 1.137 | 41.6 | 31% / 7% | 46,381 | 209.6 | 168.2 – 274.3 | 958 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Mithril 2H Crossbow | 0.955 | 0.947 – 1.005 | 0.791 – 1.123 | 37.2 | 28% / 64% | 65,773 | 297.2 | 238.6 – 389.7 | 962 Ruby Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Mithril 2H Crossbow | 0.587 | 0.578 – 0.611 | 0.478 – 0.681 | 9.2 | 23% / 77% | 62,862 | 284 | 229.4 – 371.5 | 991 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Mithril 2H Crossbow | 0.635 | 0.627 – 0.664 | 0.521 – 0.744 | 15.4 | 2% / 76% | 69,649 | 314.7 | 254.5 – 413.3 | 984 Ruby Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Mithril 2H Crossbow | 0.877 | 0.872 – 0.925 | 0.726 – 1.042 | 40.3 | 32% / 59% | 50,550 | 228.4 | 183.3 – 299.1 | 959 Ruby Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Mithril 2H Crossbow | 0.768 | 0.764 – 0.807 | 0.636 – 0.906 | 27.4 | 24% / 74% | 72,561 | 327.9 | 263.9 – 428.6 | 972 Ruby Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Mithril 2H Crossbow | 0.444 | 0.467 – 0.518 | 0.384 – 1.022 | 22.8 | 31% / 71% | 74,939 | 338.6 | 271.3 – 442.4 | 977 Ruby Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Mithril 2H Crossbow | 1.423 | 1.41 – 1.494 | 1.182 – 1.672 | 52.3 | 42% / 65% | 37,196 | 168.1 | 135.1 – 219.1 | 947 Ruby Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Mithril 2H Crossbow | 0.062 | 0.069 – 1.218 | 0.055 – 1.591 | 2.2 | 52% / 59% | 33,198 | 150 | 117 – 192.7 | 998 Ruby Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Mithril 2H Crossbow | 0.597 | 0.592 – 0.625 | 0.492 – 0.698 | 20.2 | 19% / 72% | 46,380 | 209.6 | 169.5 – 274.7 | 979 Ruby Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Mithril 2H Crossbow | 0.929 | 0.919 – 0.972 | 0.765 – 1.082 | 31.4 | 33% / 6% | 53,509 | 241.8 | 194.4 – 316.9 | 968 Ruby Bolts | 0.03 | Silted Oasis |
| Sailfish | 48 | Powerful | Mithril 2H Crossbow | 0.383 | 0.4 – 0.444 | 0.33 – 0.841 | 17.6 | 28% / 61% | 71,753 | 324.2 | 260.6 – 423.5 | 982 Ruby Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Mithril 2H Crossbow | 0.683 | 0.678 – 0.717 | 0.564 – 0.8 | 20.9 | 22% / 77% | 78,372 | 354.1 | 286.2 – 464 | 979 Ruby Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Mithril 2H Crossbow | 0.251 | 0.263 – 0.291 | 0.216 – 0.537 | 8.7 | 18% / 65% | 55,264 | 249.7 | 201.6 – 326.1 | 991 Ruby Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Mithril 2H Crossbow | 0.754 | 0.748 – 0.792 | 0.623 – 0.881 | 26.9 | 27% / 63% | 54,143 | 244.6 | 196.9 – 319.7 | 972 Ruby Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Mithril 2H Crossbow | 0.235 | 0.246 – 0.271 | 0.203 – 0.506 | 9.2 | 17% / 67% | 89,998 | 406.6 | 328.3 – 531 | 991 Ruby Bolts | 4.43 | Crescent Lake |
| Wyvern | 51 | Powerful | Mithril 2H Crossbow | 0.446 | 0.44 – 0.465 | 0.363 – 0.519 | 8.8 | 16% / 69% | 66,500 | 300.5 | 242.6 – 392.9 | 991 Ruby Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Mithril 2H Crossbow | 0.519 | 0.513 – 0.544 | 0.426 – 0.609 | 14.8 | 16% / 75% | 82,697 | 373.6 | 302.1 – 490.6 | 985 Ruby Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Mithril 2H Crossbow | 0.449 | 0.446 – 0.472 | 0.372 – 0.531 | 20.6 | 14% / 75% | 107,663 | 486.4 | 393.3 – 637.5 | 979 Ruby Bolts | 3.59 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Mithril 2H Crossbow | 0.453 | 0.447 – 0.474 | 0.371 – 0.531 | 12.7 | 16% / 68% | 67,065 | 303 | 244.9 – 397.2 | 987 Ruby Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Mithril 2H Crossbow | 0.205 | 0.202 – 0.214 | 0.168 – 0.241 | 6.6 | 7% / 65% | 83,808 | 378.7 | 305.6 – 495.2 | 993 Ruby Bolts | 17.34 | Sea Cliffside |
| Culfish | 54 | Powerful | Mithril 2H Crossbow | 0.554 | 0.578 – 0.643 | 0.478 – 1.323 | 20.4 | 37% / 69% | 78,494 | 354.7 | 284 – 463.2 | 979 Ruby Bolts | 0.02 | Crescent Lake |
| Gas Ball | 54 | Powerful | Mithril 2H Crossbow | 0.626 | 0.623 – 0.665 | 0.522 – 0.763 | 40.2 | 2% / 73% | 94,780 | 428.2 | 343.8 – 560.8 | 959 Ruby Bolts | 1.64 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Mithril 2H Crossbow | 0.075 | 0.083 – 1.374 | 0.067 – 1.807 | 2 | 5% / 69% | 49,616 | 224.2 | 175.3 – 288.4 | 998 Ruby Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Mithril 2H Crossbow | 0.652 | 0.643 – 0.68 | 0.532 – 0.759 | 17.8 | 23% / 67% | 84,067 | 379.8 | 307.4 – 498.4 | 982 Ruby Bolts | 0.88 | Towering Divide |
| Green Dragon | 55 | Powerful | Mithril 2H Crossbow | 0.442 | 0.436 – 0.461 | 0.36 – 0.514 | 7.7 | 14% / 81% | 109,575 | 495.1 | 399.7 – 647.3 | 992 Ruby Bolts | 14.75 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Mithril 2H Crossbow | 0.75 | 0.742 – 0.785 | 0.617 – 0.877 | 18.9 | 22% / 71% | 56,409 | 254.9 | 206.3 – 334.3 | 981 Ruby Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Mithril 2H Crossbow | 0.311 | 0.308 – 0.326 | 0.255 – 0.366 | 8.3 | 1% / 77% | 110,807 | 500.7 | 404.2 – 654.5 | 992 Ruby Bolts | 17.92 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Mithril 2H Crossbow | 0.327 | 0.34 – 0.377 | 0.282 – 0.735 | 10.8 | 25% / 68% | 86,054 | 388.8 | 314.2 – 507.8 | 989 Ruby Bolts | 11.93 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Mithril 2H Crossbow | 0.473 | 0.466 – 0.494 | 0.386 – 0.55 | 10.7 | 16% / 8% | 104,041 | 470.1 | 379.8 – 615.4 | 989 Ruby Bolts | 18.36 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.739 | 0 – 0.973 | — | 32% / 72% |  |  | 379.1 – 624.7 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Mithril 2H Crossbow | 1.088 | 1.071 – 1.135 | 0.889 – 1.264 | 17.5 | 33% / 72% | 88,617 | 400.4 | 324 – 525.5 | 982 Ruby Bolts | 19.12 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Mithril 2H Crossbow | 0.349 | 0.344 – 0.364 | 0.284 – 0.406 | 7.3 | 13% / 74% | 78,323 | 353.9 | 285.6 – 462.7 | 992 Ruby Bolts | 0.83 | Desert Plains |
| Stone Elemental | 60 | Powerful | Mithril 2H Crossbow | 0.025 | 0.027 – 0.66 | 0.022 – 0.873 | 0.6 | 26% / 81% | 86,163 | 389.3 | 313 – 506.1 | 999 Ruby Bolts | 0.05 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Mithril 2H Crossbow | 0.037 | 0.041 – 0.718 | 0.032 – 0.946 | 0.9 | 31% / 7% | 94,129 | 425.3 | 342 – 552.6 | 999 Ruby Bolts | 10.38 | Mausoleum |
| Spiky Slug | 61 | Powerful | Mithril 2H Crossbow | 0.259 | 0.286 – 1.041 | 0.23 – 1.371 | 5.3 | 38% / 76% | 106,529 | 481.3 | 387.9 – 625.8 | 995 Ruby Bolts | 23.65 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Mithril 2H Crossbow | 0.351 | 0.363 – 0.401 | 0.302 – 0.631 | 7.4 | 22% / 72% | 114,213 | 516 | 416.3 – 674.7 | 992 Ruby Bolts | 45.9 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Mithril 2H Crossbow | 0.346 | 0.359 – 0.396 | 0.299 – 0.681 | 7.3 | 19% / 74% | 106,421 | 480.8 | 387.9 – 628.7 | 993 Ruby Bolts | 27.26 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Mithril 2H Crossbow | 0.324 | 0.335 – 0.371 | 0.279 – 0.612 | 6.8 | 19% / 8% | 105,147 | 475.1 | 383.1 – 621.3 | 993 Ruby Bolts | 34.6 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Mithril 2H Crossbow | 0.621 | 0.613 – 0.648 | 0.509 – 0.725 | 13.3 | 19% / 75% | 97,779 | 441.8 | 357.1 – 579.4 | 986 Ruby Bolts | 28.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Mithril 2H Crossbow | 0.201 | 0.198 – 0.209 | 0.163 – 0.233 | 2.4 | 9% / 79% | 102,539 | 463.3 | 373.5 – 605.2 | 998 Ruby Bolts | 12.98 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Mithril 2H Crossbow | 0.254 | 0.25 – 0.265 | 0.207 – 0.295 | 4.8 | 1% / 76% | 139,838 | 631.8 | 509.7 – 826.7 | 995 Ruby Bolts | 59.61 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Mithril 2H Crossbow | 0.51 | 0.53 – 0.584 | 0.439 – 1.013 | 10.2 | 29% / 75% | 111,019 | 501.6 | 405.2 – 655.1 | 990 Ruby Bolts | 33.76 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Mithril 2H Crossbow | 0.483 | 0.476 – 0.504 | 0.394 – 0.562 | 10.3 | 18% / 72% | 118,906 | 537.2 | 434 – 703.2 | 989 Ruby Bolts | 34.87 | Towering Divide |
| Blue Dragon | 65 | Powerful | Mithril 2H Crossbow | 0.317 | 0.312 – 0.331 | 0.258 – 0.369 | 4.8 | 11% / 84% | 142,946 | 645.9 | 521 – 843 | 995 Ruby Bolts | 62.64 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Mithril 2H Crossbow | 0.411 | 0.406 – 0.429 | 0.335 – 0.479 | 7.6 | 14% / 83% | 145,085 | 655.5 | 529.2 – 856.4 | 992 Ruby Bolts | 70.38 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.465 | 0 – 0.613 | — | 19% / 84% |  |  | 489.9 – 811.1 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Mithril 2H Crossbow | 0.412 | 0.406 – 0.43 | 0.335 – 0.478 | 7.2 | 14% / 83% | 138,184 | 624.4 | 503.9 – 815.4 | 993 Ruby Bolts | 56.39 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Mithril 2H Crossbow | 0.361 | 0.357 – 0.377 | 0.294 – 0.42 | 6.4 | 12% / 83% | 145,997 | 659.6 | 532.4 – 861.3 | 994 Ruby Bolts | 88.37 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Mithril 2H Crossbow | 0.329 | 0.323 – 0.342 | 0.267 – 0.381 | 5.3 | 13% / 76% | 128,717 | 581.6 | 469.2 – 760.8 | 994 Ruby Bolts | 82.31 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Mithril 2H Crossbow | 0.796 | 0.783 – 0.83 | 0.649 – 0.923 | 12.8 | 25% / 77% | 100,385 | 453.6 | 366.6 – 594.6 | 987 Ruby Bolts | 27.44 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Mithril 2H Crossbow | 0.319 | 0.313 – 0.332 | 0.259 – 0.37 | 4.8 | 12% / 77% | 157,588 | 712 | 574.4 – 931.6 | 995 Ruby Bolts | 93 | Desert Plains |
| Sea Drake | 70 | Powerful | Mithril 2H Crossbow | 0.206 | 0.202 – 0.214 | 0.168 – 0.239 | 2.2 | 8% / 75% | 142,154 | 642.3 | 517.8 – 838.9 | 998 Ruby Bolts | 84.43 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.354 | 0 – 0.467 | — | 16% / 79% |  |  | 454.1 – 753 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Mithril 2H Crossbow | 0.444 | 0.436 – 0.461 | 0.361 – 0.515 | 6.9 | 17% / 75% | 130,803 | 591 | 477 – 772.8 | 993 Ruby Bolts | 68.74 | Glowing Depths |
| Glowsquid | 72 | Powerful | Mithril 2H Crossbow | 0.745 | 0.733 – 0.776 | 0.607 – 0.864 | 10.9 | 24% / 78% | 110,708 | 500.2 | 404.2 – 654.9 | 989 Ruby Bolts | 32.82 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Mithril 2H Crossbow | 0.279 | 0.274 – 0.29 | 0.227 – 0.324 | 3.9 | 11% / 78% | 143,764 | 649.6 | 523.9 – 849.4 | 996 Ruby Bolts | 80.6 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Mithril 2H Crossbow | 0.718 | 0.706 – 0.746 | 0.585 – 0.832 | 9.4 | 24% / 79% | 112,803 | 509.7 | 411.6 – 666.7 | 990 Ruby Bolts | 34.98 | Glowing Depths |
| Sand Drake | 73 | Powerful | Mithril 2H Crossbow | 0.335 | 0.329 – 0.349 | 0.273 – 0.389 | 4.7 | 13% / 78% | 183,465 | 828.9 | 668.7 – 1,084.6 | 995 Ruby Bolts | 147.87 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Mithril 2H Crossbow | 0.658 | 0.647 – 0.685 | 0.535 – 0.763 | 6.8 | 23% / 79% | 116,045 | 524.3 | 423.2 – 685.7 | 993 Ruby Bolts | 39.09 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.231 | 0 – 0.302 | — | 14% / 82% |  |  | 419.7 – 697.4 | 0 Ruby Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Mithril 2H Crossbow | 0.353 | 0.347 – 0.368 | 0.287 – 0.41 | 4.6 | 12% / 82% | 141,719 | 640.3 | 516.5 – 836.9 | 995 Ruby Bolts | 82.1 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Mithril 2H Crossbow | 0.415 | 0.406 – 0.43 | 0.337 – 0.481 | 1.4 | 17% / 84% | 125,057 | 565 | 455.5 – 737.6 | 998 Ruby Bolts | 44.75 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Mithril 2H Crossbow | 0.218 | 0.215 – 0.227 | 0.177 – 0.253 | 2.2 | 8% / 86% | 175,134 | 791.3 | 638 – 1,029.9 | 998 Ruby Bolts | 122.54 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Mithril 2H Crossbow | 0.406 | 0.401 – 0.424 | 0.33 – 0.472 | 6.5 | 14% / 85% | 178,133 | 804.9 | 649.5 – 1,049.2 | 993 Ruby Bolts | 99.95 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Mithril 2H Crossbow | 0.205 | 0.211 – 0.233 | 0.176 – 0.354 | 2.8 | 11% / 82% | 158,472 | 716 | 576.5 – 934.7 | 997 Ruby Bolts | 117.05 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Mithril 2H Crossbow | 0.707 | 0.696 – 0.736 | 0.576 – 0.821 | 7.9 | 25% / 82% | 211,417 | 955.2 | 771.2 – 1,248.2 | 992 Ruby Bolts | 203.68 | Windy Plains |
| Baby Wurm | 79 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.227 | 0 – 0.298 | — | 13% / 81% |  |  | 716.5 – 1,190.7 | 0 Ruby Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Mithril 2H Crossbow | 0.232 | 0.24 – 0.266 | 0.2 – 0.407 | 3.3 | 13% / 81% | 143,072 | 646.4 | 520.4 – 845 | 997 Ruby Bolts | 85.12 | Dreary Barrens |
| Nightwing | 79 | Powerful | Mithril 2H Crossbow | 0.12 | 0.133 – 0.483 | 0.107 – 0.634 | 1.7 | 21% / 85% | 156,606 | 707.6 | 569.2 – 921.4 | 998 Ruby Bolts | 104.14 | Dreary Barrens |
| Vampire | 79 | Powerful | Mithril 2H Crossbow | 0.196 | 0.194 – 0.205 | 0.16 – 0.228 | 2.9 | 8% / 8% | 151,407 | 684.1 | 551.6 – 894 | 997 Ruby Bolts | 107.7 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Mithril 2H Crossbow | 0.274 | 0.269 – 0.285 | 0.223 – 0.318 | 2.4 | 1% / 83% | 185,364 | 837.5 | 675.3 – 1,093.4 | 998 Ruby Bolts | 169.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Mithril 2H Crossbow | 0.24 | 0.235 – 0.249 | 0.195 – 0.279 | 2.1 | 1% / 86% | 186,976 | 844.8 | 681.1 – 1,099.5 | 998 Ruby Bolts | 183.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Mithril 2H Crossbow | 0.249 | 0.244 – 0.259 | 0.203 – 0.289 | 2.1 | 11% / 9% | 235,069 | 1,062.1 | 856.3 – 1,371.8 | 998 Ruby Bolts | 244.37 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Mithril 2H Crossbow | 0.038 | 0.042 – 0.312 | 0.033 – 0.413 | 0.5 | 14% / 85% | 197,652 | 893 | 718 – 1,163.3 | 1,000 Ruby Bolts | 142.64 | Dreary Barrens |
| Moongazer | 81 | Powerful | Mithril 2H Crossbow | 0.212 | 0.218 – 0.236 | 0.183 – 0.309 | 1.8 | 1% / 83% | 46,571 | 210.4 | 169.5 – 274.8 | 998 Ruby Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Mithril 2H Crossbow | 0.285 | 0.28 – 0.297 | 0.232 – 0.331 | 2.9 | 11% / 87% | 229,656 | 1,037.6 | 836.7 – 1,351.2 | 997 Ruby Bolts | 211.7 | Windy Plains |
| Elder Vampire | 82 | Powerful | Mithril 2H Crossbow | 0.177 | 0.174 – 0.184 | 0.144 – 0.205 | 1.9 | 8% / 81% | 231,734 | 1,047 | 844.1 – 1,367.3 | 998 Ruby Bolts | 256.35 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.24 | 0 – 0.315 | — | 13% / 82% |  |  | 605.4 – 1,005.5 | 0 Ruby Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Mithril 2H Crossbow | 0.156 | 0.153 – 0.162 | 0.126 – 0.181 | 1.4 | 7% / 82% | 207,671 | 938.3 | 756.4 – 1,225 | 998 Ruby Bolts | 245.64 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.209 | 0 – 0.268 | — | 14% / 83% |  |  | 744.9 – 1,238.4 | 0 Ruby Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Mithril 2H Crossbow | 0.161 | 0.163 – 0.176 | 0.139 – 0.206 | 0.8 | 9% / 86% | 204,587 | 924.4 | 744.9 – 1,201.9 | 999 Ruby Bolts | 217.9 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Mithril 2H Crossbow | 0.356 | 0.369 – 0.407 | 0.307 – 0.6 | 4.8 | 19% / 82% | 181,560 | 820.3 | 660.9 – 1,071 | 995 Ruby Bolts | 175.21 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Mithril 2H Crossbow | 0.379 | 0.373 – 0.395 | 0.308 – 0.44 | 3.5 | 14% / 84% | 240,297 | 1,085.7 | 875.6 – 1,417.4 | 996 Ruby Bolts | 265.7 | Windy Plains |
| Black Dragon | 85 | Powerful | Mithril 2H Crossbow | 0.163 | 0.159 – 0.169 | 0.132 – 0.189 | 1.4 | 7% / 88% | 218,333 | 986.5 | 795.2 – 1,283.3 | 999 Ruby Bolts | 252.39 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Mithril 2H Crossbow | 0.642 | 0.629 – 0.666 | 0.522 – 0.745 | 5.4 | 27% / 87% | 259,237 | 1,171.3 | 945 – 1,527.5 | 994 Ruby Bolts | 285.51 | Windy Plains |
| Blood Imp | 86 | Powerful | Mithril 2H Crossbow | 0.113 | 0.111 – 0.117 | 0.092 – 0.132 | 1 | 5% / 83% | 205,114 | 926.8 | 747 – 1,209.7 | 999 Ruby Bolts | 181.34 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Mithril 2H Crossbow | 0.397 | 0.39 – 0.414 | 0.323 – 0.461 | 3.3 | 16% / 84% | 202,989 | 917.2 | 739.6 – 1,197.3 | 997 Ruby Bolts | 228.66 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Mithril 2H Crossbow | 0.133 | 0.13 – 0.138 | 0.108 – 0.154 | 1 | 7% / 83% | 217,555 | 983 | 792.3 – 1,283.1 | 999 Ruby Bolts | 269.27 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Mithril 2H Crossbow | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 1.3 | 8% / 82% | 229,847 | 1,038.5 | 837.1 – 1,355.6 | 999 Ruby Bolts | 268.72 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Mithril 2H Crossbow | 0.141 | 0.139 – 0.147 | 0.115 – 0.164 | 1 | 6% / 88% | 226,286 | 1,022.4 | 824.1 – 1,329.7 | 999 Ruby Bolts | 273.13 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Mithril 2H Crossbow | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 1 | 8% / 83% | 235,266 | 1,063 | 856.8 – 1,387.5 | 999 Ruby Bolts | 295.14 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Mithril 2H Crossbow | 0.2 | 0.196 – 0.207 | 0.162 – 0.232 | 1.6 | 1% / 81% | 243,709 | 1,101.1 | 887.7 – 1,437.9 | 998 Ruby Bolts | 312.33 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Mithril 2H Crossbow | 0.176 | 0.172 – 0.182 | 0.142 – 0.204 | 1.2 | 8% / 88% | 241,545 | 1,091.4 | 879.7 – 1,419.5 | 999 Ruby Bolts | 291.55 | Bloodlands |
| Blood Summoner | 90 | Powerful | Mithril 2H Crossbow | 0.349 | 0.341 – 0.361 | 0.283 – 0.404 | 2.3 | 15% / 85% | 226,333 | 1,022.6 | 824.5 – 1,335 | 998 Ruby Bolts | 262.25 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Mithril 2H Crossbow | 0.136 | 0.133 – 0.141 | 0.11 – 0.158 | 1.1 | 6% / 86% | 230,620 | 1,042 | 839.9 – 1,355.2 | 999 Ruby Bolts | 291.72 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Mithril 2H Crossbow | 0.112 | 0.11 – 0.116 | 0.091 – 0.13 | 0.2 | 6% / 9% | 222,696 | 1,006.2 | 810.9 – 1,302 | 1,000 Ruby Bolts | 269.62 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Mithril 2H Crossbow | 0.244 | 0.239 – 0.253 | 0.198 – 0.283 | 1.9 | 10% / 84% | 225,974 | 1,021 | 823.1 – 1,333.2 | 998 Ruby Bolts | 278.08 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Mithril 2H Crossbow | 0.187 | 0.183 – 0.194 | 0.152 – 0.217 | 1.4 | 9% / 81% | 254,832 | 1,151.4 | 928.1 – 1,503.6 | 998 Ruby Bolts | 337.62 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Mithril 2H Crossbow | 0.281 | 0.276 – 0.291 | 0.228 – 0.327 | 1 | 13% / 87% | 203,177 | 918 | 739.9 – 1,193.9 | 999 Ruby Bolts | 211.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Mithril 2H Crossbow | 0.213 | 0.208 – 0.22 | 0.172 – 0.247 | 1.6 | 11% / 82% | 257,971 | 1,165.6 | 939.6 – 1,521.8 | 998 Ruby Bolts | 344.16 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Mithril 2H Crossbow | 0.173 | 0.169 – 0.179 | 0.14 – 0.2 | 1.5 | 7% / 88% | 315,046 | 1,423.5 | 1,147.5 – 1,851.8 | 998 Ruby Bolts | 433.46 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.138 | 0 – 0.181 | — | 9% / 86% |  |  | 719.1 – 1,193.3 | 0 Ruby Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.097 | 0 – 0.128 | — | 6% / 84% |  |  | 777.4 – 1,292.3 | 0 Ruby Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Mithril 2H Crossbow | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.4 | 6% / 89% | 213,359 | 964 | 776.9 – 1,252.1 | 1,000 Ruby Bolts | 246.51 | Storm Valley |
| Storm Elemental | 92 | Powerful | Mithril 2H Crossbow | 0.203 | 0.199 – 0.21 | 0.165 – 0.236 | 1.7 | 8% / 85% | 173,459 | 783.7 | 631.8 – 1,019.7 | 998 Ruby Bolts | 142.24 | Storm Valley |
| Storm Fang | 92 | Powerful | Mithril 2H Crossbow | 0.1 | 0.098 – 0.103 | 0.081 – 0.116 | 0.9 | 5% / 84% | 257,399 | 1,163 | 937.4 – 1,518.1 | 999 Ruby Bolts | 304.6 | Storm Valley |
| Storm Lynx | 92 | Powerful | Mithril 2H Crossbow | 0.14 | 0.137 – 0.145 | 0.113 – 0.162 | 1.3 | 6% / 89% | 240,896 | 1,088.4 | 877.3 – 1,413.9 | 999 Ruby Bolts | 272.56 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Mithril 2H Crossbow | 0.106 | 0.104 – 0.111 | 0.086 – 0.124 | 0.9 | 5% / 88% | 281,468 | 1,271.8 | 1,025 – 1,653.8 | 999 Ruby Bolts | 388.62 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Mithril 2H Crossbow | 0.117 | 0.114 – 0.121 | 0.095 – 0.136 | 1 | 6% / 84% | 229,334 | 1,036.2 | 835.2 – 1,352.3 | 999 Ruby Bolts | 322.83 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Mithril 2H Crossbow | 0.155 | 0.151 – 0.16 | 0.126 – 0.179 | 1.4 | 7% / 83% | 227,401 | 1,027.5 | 828.2 – 1,341.3 | 999 Ruby Bolts | 258.64 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.247 | 0 – 0.326 | — | 12% / 88% |  |  | 751.1 – 1,210.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.342 | 0 – 0.449 | — | 16% / 84% |  |  | 694.4 – 1,152.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Mithril 2H Crossbow | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 1.6 | 8% / 86% | 265,064 | 1,197.6 | 965.4 – 1,558.1 | 998 Ruby Bolts | 357.77 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Mithril 2H Crossbow | 0.108 | 0.105 – 0.112 | 0.087 – 0.125 | 0.5 | 6% / 84% | 208,121 | 940.3 | 757.9 – 1,227.4 | 999 Ruby Bolts | 249.75 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.212 | 0 – 0.279 | — | 12% / 83% |  |  | 740 – 1,229.3 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.299 | 0 – 0.392 | — | 15% / 87% |  |  | 752.9 – 1,221.9 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.318 | 0 – 0.418 | — | 15% / 85% |  |  | 565 – 938.2 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Mithril 2H Crossbow | 0.139 | 0.136 – 0.144 | 0.113 – 0.162 | 0.7 | 7% / 84% | 264,808 | 1,196.5 | 964.3 – 1,561.8 | 999 Ruby Bolts | 353.52 | Drowned Abyss |
| Drowned One | 95 | Powerful | Mithril 2H Crossbow | 0.311 | 0.305 – 0.322 | 0.253 – 0.361 | 1.9 | 13% / 86% | 252,651 | 1,141.5 | 920.3 – 1,485.5 | 998 Ruby Bolts | 316.46 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Mithril 2H Crossbow | 0.098 | 0.096 – 0.102 | 0.08 – 0.114 | 0.6 | 5% / 88% | 215,706 | 974.6 | 785.5 – 1,267.1 | 999 Ruby Bolts | 214.46 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Mithril 2H Crossbow | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 1.5 | 13% / 86% | 220,794 | 997.6 | 804.2 – 1,297.8 | 998 Ruby Bolts | 278.37 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Mithril 2H Crossbow | 0.142 | 0.139 – 0.147 | 0.116 – 0.165 | 0.1 | 7% / 88% | 136,289 | 615.8 | 496.2 – 800.4 | 1,000 Ruby Bolts | 140.62 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Yew Bow | 0.691 | 0.661 – 0.79 | 0.525 – 1.63 | 444.1 | 9% / 6% | 65 | 0.3 | 0.2 – 0.4 | 657 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Yew Bow | 0.705 | 0.677 – 0.81 | 0.534 – 1.79 | 452.9 | 89% / 6% | 54 | 0.2 | 0.2 – 0.3 | 646 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Yew Bow | 0.714 | 0.689 – 0.823 | 0.539 – 1.963 | 459.1 | 9% / 5% | 25 | 0.1 | 0.1 – 0.2 | 638 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Yew Bow | 1.153 | 1.121 – 1.301 | 0.9 – 1.81 | 370.5 | 86% / 8% | 232 | 1.1 | 0.8 – 1.4 | 747 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Yew Bow | 1.181 | 1.15 – 1.336 | 0.915 – 1.98 | 379.7 | 86% / 9% | 125 | 0.6 | 0.4 – 0.8 | 736 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Yew Bow | 1.315 | 1.272 – 1.461 | 1.053 – 1.915 | 338 | 86% / 1% | 288 | 1.3 | 1 – 1.8 | 786 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Yew Bow | 1.565 | 1.516 – 1.738 | 1.257 – 2.316 | 335.4 | 84% / 1% | 195 | 0.9 | 0.7 – 1.2 | 790 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Yew Bow | 1.182 | 1.156 – 1.307 | 0.958 – 1.708 | 304.1 | 73% / 15% | 1,107 | 5 | 3.9 – 6.8 | 828 Mithril Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Yew Bow | 1.448 | 1.416 – 1.585 | 1.175 – 2 | 266 | 81% / 14% | 693 | 3.1 | 2.4 – 4.1 | 875 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Yew Bow | 1.351 | 1.323 – 1.494 | 1.09 – 1.949 | 289.6 | 73% / 22% | 1,717 | 7.8 | 6 – 10.4 | 846 Mithril Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Yew Bow | 1.619 | 1.596 – 1.716 | 1.345 – 1.955 | 130.1 | 73% / 22% | 2,090 | 9.4 | 7.5 – 12.2 | 1,041 Mithril Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Yew Bow | 1.377 | 1.357 – 1.489 | 1.134 – 1.818 | 221.4 | 69% / 17% | 1,649 | 7.5 | 5.9 – 9.8 | 929 Mithril Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Yew Bow | 1.551 | 1.516 – 1.71 | 1.253 – 2.177 | 284.9 | 74% / 19% | 1,382 | 6.2 | 4.8 – 8.3 | 852 Mithril Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Yew Bow | 1.904 | 1.868 – 2.042 | 1.583 – 2.399 | 188.3 | 71% / 24% | 3,689 | 16.7 | 13.1 – 21.8 | 970 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Yew Bow | 1.458 | 1.432 – 1.567 | 1.212 – 1.921 | 187.4 | 63% / 44% | 12,860 | 58.1 | 45.7 – 75.8 | 971 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Long-Range | Yew Bow | 1.127 | 1.116 – 1.197 | 0.935 – 1.393 | 103.5 | 41% / 39% | 19,907 | 89.9 | 71.1 – 116 | 1,073 Mithril Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Yew Bow | 1.648 | 1.62 – 1.751 | 1.37 – 2.001 | 141.2 | 68% / 29% | 5,981 | 27 | 21.4 – 35 | 1,027 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Yew Bow | 1.127 | 1.11 – 1.201 | 0.938 – 1.415 | 144.9 | 5% / 34% | 12,575 | 56.8 | 44.9 – 73.7 | 1,023 Mithril Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Yew Bow | 1.63 | 1.609 – 1.709 | 1.351 – 1.919 | 69.9 | 59% / 38% | 10,637 | 48.1 | 38.5 – 62.5 | 1,114 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Yew Bow | 0.779 | 0.773 – 0.825 | 0.647 – 0.924 | 52.7 | 26% / 51% | 32,678 | 147.7 | 118.7 – 192.5 | 1,136 Mithril Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Yew Bow | 1.573 | 1.549 – 1.663 | 1.306 – 1.897 | 112.4 | 51% / 37% | 11,585 | 52.3 | 41.3 – 67.6 | 1,062 Mithril Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Yew Bow | 1.44 | 1.423 – 1.533 | 1.196 – 1.802 | 132.2 | 51% / 37% | 14,002 | 63.3 | 50 – 81.9 | 1,038 Mithril Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Yew Bow | 0.705 | 0.698 – 0.749 | 0.585 – 0.867 | 75.5 | 25% / 55% | 24,902 | 112.5 | 89.9 – 146.8 | 1,108 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Yew Bow | 1.208 | 1.194 – 1.274 | 1.001 – 1.432 | 67.5 | 41% / 63% | 49,557 | 223.9 | 179.8 – 291.1 | 1,117 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Yew Bow | 0.91 | 0.901 – 0.955 | 0.754 – 1.071 | 48.7 | 3% / 63% | 35,427 | 160.1 | 128.6 – 209.1 | 1,140 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Yew Bow | 1.237 | 1.225 – 1.309 | 1.029 – 1.519 | 113.6 | 43% / 47% | 20,099 | 90.8 | 71.7 – 117.3 | 1,061 Mithril Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Yew Bow | 0.856 | 0.848 – 0.9 | 0.709 – 1.008 | 44 | 31% / 48% | 23,978 | 108.3 | 87 – 141.8 | 1,146 Mithril Arrows | 0 | Murkwoods |
| Treant | 36 | Long-Range | Yew Bow | 0.145 | 0.161 – 1.492 | 0.13 – 1.925 | 7.5 | 59% / 65% | 21,950 | 99.2 | 74.8 – 127.4 | 1,191 Mithril Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Yew Bow | 0.669 | 0.664 – 0.703 | 0.553 – 0.783 | 31.9 | 24% / 54% | 52,939 | 239.2 | 192.3 – 313.6 | 1,161 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Yew Bow | 0.654 | 0.651 – 0.692 | 0.541 – 0.781 | 36.5 | 24% / 51% | 33,393 | 150.9 | 121.2 – 197.9 | 1,155 Mithril Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Yew Bow | 1.905 | 1.874 – 1.985 | 1.574 – 2.227 | 81.6 | 73% / 49% | 34,781 | 157.2 | 125.2 – 204.7 | 1,100 Mithril Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Yew Bow | 0.533 | 0.557 – 0.619 | 0.461 – 1.25 | 22.9 | 35% / 55% | 29,999 | 135.5 | 108.4 – 177.1 | 1,172 Mithril Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Yew Bow | 0.687 | 0.683 – 0.723 | 0.569 – 0.811 | 27.6 | 23% / 67% | 59,087 | 267 | 214.9 – 349.1 | 1,166 Mithril Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Yew Bow | 0.484 | 0.48 – 0.508 | 0.401 – 0.567 | 20.8 | 18% / 56% | 51,439 | 232.4 | 187.9 – 304.6 | 1,175 Mithril Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Yew Bow | 1.12 | 1.109 – 1.175 | 0.931 – 1.315 | 53.4 | 34% / 55% | 28,646 | 129.4 | 104 – 168.7 | 1,135 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Yew Bow | 0.678 | 0.673 – 0.714 | 0.561 – 0.795 | 33.5 | 22% / 67% | 40,809 | 184.4 | 148.2 – 242 | 1,159 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Yew Bow | 0.69 | 0.682 – 0.721 | 0.569 – 0.804 | 27.7 | 25% / 56% | 34,269 | 154.8 | 124.6 – 202.5 | 1,166 Mithril Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Yew Bow | 0.631 | 0.625 – 0.663 | 0.522 – 0.738 | 27 | 21% / 68% | 46,068 | 208.2 | 167.5 – 272.1 | 1,167 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Yew Bow | 1.081 | 1.071 – 1.137 | 0.895 – 1.268 | 42.1 | 32% / 63% | 63,548 | 287.1 | 230.5 – 375.8 | 1,148 Mithril Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Yew Bow | 0.368 | 0.361 – 0.383 | 0.299 – 0.427 | 5.8 | 15% / 76% | 62,181 | 280.9 | 226.7 – 367.5 | 1,193 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Yew Bow | 0.792 | 0.78 – 0.825 | 0.647 – 0.919 | 19.2 | 25% / 75% | 68,337 | 308.8 | 249.9 – 404.9 | 1,176 Mithril Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Yew Bow | 0.536 | 0.532 – 0.563 | 0.443 – 0.627 | 24.6 | 19% / 56% | 49,462 | 223.5 | 180 – 292.4 | 1,170 Mithril Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Yew Bow | 0.948 | 0.94 – 0.994 | 0.781 – 1.105 | 33.9 | 31% / 72% | 70,806 | 319.9 | 257.1 – 420 | 1,159 Mithril Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Yew Bow | 0.323 | 0.338 – 0.375 | 0.278 – 0.674 | 16.6 | 2% / 7% | 73,894 | 333.9 | 269.4 – 436.1 | 1,180 Mithril Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Yew Bow | 0.897 | 0.89 – 0.942 | 0.741 – 1.05 | 32.9 | 27% / 63% | 36,894 | 166.7 | 134 – 218.7 | 1,160 Mithril Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Yew Bow | 0 | 0 – 0.762 | 0 – 1.003 | — | 33% / 57% |  |  | 109.2 – 179.2 | 0 Mithril Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Yew Bow | 0.685 | 0.68 – 0.719 | 0.566 – 0.801 | 23.2 | 23% / 71% | 45,354 | 204.9 | 165.3 – 268.3 | 1,172 Mithril Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Yew Bow | 0.53 | 0.522 – 0.552 | 0.433 – 0.616 | 17.9 | 19% / 58% | 52,361 | 236.6 | 191.4 – 310.4 | 1,178 Mithril Arrows | 0.03 | Silted Oasis |
| Sailfish | 48 | Long-Range | Yew Bow | 0.254 | 0.265 – 0.292 | 0.218 – 0.506 | 11.7 | 17% / 59% | 69,804 | 315.4 | 254.9 – 411.9 | 1,186 Mithril Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Yew Bow | 0.441 | 0.435 – 0.461 | 0.361 – 0.515 | 13.5 | 14% / 76% | 77,860 | 351.8 | 284.4 – 461.4 | 1,184 Mithril Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Yew Bow | 0.295 | 0.308 – 0.34 | 0.254 – 0.571 | 10.2 | 19% / 64% | 53,671 | 242.5 | 195.9 – 316.7 | 1,188 Mithril Arrows | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Yew Bow | 0.451 | 0.445 – 0.472 | 0.37 – 0.528 | 16.1 | 16% / 61% | 53,063 | 239.8 | 193.9 – 314.9 | 1,180 Mithril Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Yew Bow | 0.276 | 0.287 – 0.317 | 0.237 – 0.533 | 10.7 | 18% / 65% | 87,543 | 395.5 | 319.6 – 516.6 | 1,187 Mithril Arrows | 4.31 | Crescent Lake |
| Wyvern | 51 | Long-Range | Yew Bow | 0.552 | 0.543 – 0.575 | 0.45 – 0.64 | 10.9 | 2% / 68% | 64,858 | 293 | 236.8 – 383.7 | 1,187 Mithril Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Yew Bow | 0.611 | 0.603 – 0.639 | 0.502 – 0.714 | 17.5 | 2% / 74% | 81,147 | 366.6 | 296.6 – 481.2 | 1,179 Mithril Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Yew Bow | 0.279 | 0.277 – 0.292 | 0.23 – 0.328 | 12.8 | 9% / 74% | 106,837 | 482.7 | 390.1 – 632.9 | 1,184 Mithril Arrows | 3.56 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Yew Bow | 0.478 | 0.472 – 0.5 | 0.392 – 0.558 | 13.4 | 17% / 67% | 65,436 | 295.7 | 239 – 387.8 | 1,184 Mithril Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Yew Bow | 0.102 | 0.101 – 0.106 | 0.083 – 0.12 | 3.3 | 4% / 63% | 81,776 | 369.5 | 298 – 483 | 1,196 Mithril Arrows | 16.92 | Sea Cliffside |
| Culfish | 54 | Long-Range | Yew Bow | 0.388 | 0.404 – 0.447 | 0.334 – 0.835 | 14.2 | 24% / 67% | 77,202 | 348.8 | 281.5 – 455.4 | 1,183 Mithril Arrows | 0.02 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Yew Bow | 0.725 | 0.722 – 0.771 | 0.606 – 0.873 | 46.6 | 23% / 71% | 92,398 | 417.5 | 335.3 – 546.2 | 1,143 Mithril Arrows | 1.6 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Yew Bow | 0 | 0 – 0.964 | 0 – 1.269 | — | 36% / 67% |  |  | 165.9 – 272.3 | 0 Mithril Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Yew Bow | 0.376 | 0.371 – 0.394 | 0.308 – 0.44 | 10.3 | 14% / 65% | 82,558 | 373 | 301.3 – 488.2 | 1,187 Mithril Arrows | 0.86 | Towering Divide |
| Green Dragon | 55 | Long-Range | Yew Bow | 0.541 | 0.533 – 0.565 | 0.441 – 0.629 | 9.4 | 18% / 8% | 108,241 | 489.1 | 395 – 639.7 | 1,188 Mithril Arrows | 14.57 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Yew Bow | 0.856 | 0.845 – 0.893 | 0.701 – 0.997 | 21.6 | 26% / 7% | 55,134 | 249.1 | 201.2 – 326.4 | 1,174 Mithril Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Yew Bow | 0.372 | 0.367 – 0.389 | 0.304 – 0.434 | 10 | 12% / 76% | 109,080 | 492.9 | 398.1 – 644.9 | 1,188 Mithril Arrows | 17.64 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Yew Bow | 0.2 | 0.207 – 0.23 | 0.172 – 0.407 | 6.6 | 14% / 67% | 84,394 | 381.3 | 307.5 – 498.7 | 1,192 Mithril Arrows | 11.7 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Yew Bow | 0.582 | 0.573 – 0.606 | 0.474 – 0.675 | 13.1 | 2% / 79% | 102,646 | 463.8 | 374.9 – 608.2 | 1,184 Mithril Arrows | 18.12 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Yew Bow | 0 | 0 – 0.43 | 0 – 0.569 | — | 19% / 7% |  |  | 374.3 – 619.1 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Yew Bow | 0.666 | 0.655 – 0.694 | 0.542 – 0.772 | 10.7 | 21% / 7% | 87,492 | 395.3 | 319.4 – 517.5 | 1,187 Mithril Arrows | 18.88 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Yew Bow | 0.432 | 0.425 – 0.45 | 0.352 – 0.501 | 9.1 | 16% / 73% | 76,873 | 347.3 | 280.5 – 454.2 | 1,189 Mithril Arrows | 0.82 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Yew Bow | 0 | 0 – 0.799 | 0 – 1.053 | — | 32% / 8% |  |  | 293.2 – 483 | 0 Mithril Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Yew Bow | 0 | 0 – 0.448 | 0 – 0.589 | — | 2% / 69% |  |  | 319 – 527.4 | 0 Mithril Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Yew Bow | 0.084 | 0.093 – 0.683 | 0.075 – 0.904 | 1.7 | 26% / 75% | 105,335 | 475.9 | 382.9 – 620.4 | 1,198 Mithril Arrows | 23.38 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Yew Bow | 0.209 | 0.216 – 0.238 | 0.18 – 0.346 | 4.4 | 12% / 7% | 112,318 | 507.5 | 408.8 – 663.9 | 1,195 Mithril Arrows | 45.14 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Yew Bow | 0.433 | 0.449 – 0.494 | 0.373 – 0.772 | 9.1 | 23% / 73% | 104,459 | 472 | 381.1 – 616.8 | 1,189 Mithril Arrows | 26.75 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Yew Bow | 0.224 | 0.232 – 0.256 | 0.193 – 0.388 | 4.7 | 12% / 79% | 104,191 | 470.8 | 379.3 – 615.9 | 1,194 Mithril Arrows | 34.28 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Yew Bow | 0.707 | 0.698 – 0.737 | 0.577 – 0.821 | 15.2 | 22% / 74% | 96,003 | 433.8 | 350.8 – 569.6 | 1,182 Mithril Arrows | 27.51 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Yew Bow | 0.214 | 0.21 – 0.222 | 0.174 – 0.249 | 2.5 | 1% / 78% | 101,258 | 457.5 | 368.9 – 597.7 | 1,197 Mithril Arrows | 12.82 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Yew Bow | 0.272 | 0.268 – 0.284 | 0.222 – 0.316 | 5.2 | 1% / 75% | 137,748 | 622.4 | 502.1 – 814.2 | 1,194 Mithril Arrows | 58.72 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Yew Bow | 0.342 | 0.354 – 0.392 | 0.294 – 0.618 | 6.9 | 18% / 74% | 109,626 | 495.3 | 399.5 – 647.7 | 1,192 Mithril Arrows | 33.34 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Yew Bow | 0.278 | 0.274 – 0.29 | 0.226 – 0.323 | 6 | 11% / 71% | 117,158 | 529.4 | 427.1 – 692.4 | 1,193 Mithril Arrows | 34.36 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Yew Bow | 0.393 | 0.387 – 0.409 | 0.319 – 0.456 | 5.9 | 14% / 83% | 141,672 | 640.1 | 516.5 – 835.8 | 1,193 Mithril Arrows | 62.08 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Yew Bow | 0.255 | 0.252 – 0.266 | 0.207 – 0.297 | 4.7 | 9% / 82% | 144,231 | 651.7 | 525.7 – 850.8 | 1,194 Mithril Arrows | 69.96 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Yew Bow | 0 | 0 – 0.558 | 0 – 0.738 | — | 23% / 84% |  |  | 485.5 – 803.1 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Yew Bow | 0.256 | 0.252 – 0.267 | 0.208 – 0.297 | 4.5 | 9% / 82% | 137,399 | 620.8 | 500.8 – 810.5 | 1,195 Mithril Arrows | 56.07 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Yew Bow | 0.446 | 0.439 – 0.465 | 0.363 – 0.518 | 7.8 | 16% / 82% | 144,476 | 652.8 | 527 – 852.9 | 1,190 Mithril Arrows | 87.45 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Yew Bow | 0.185 | 0.182 – 0.193 | 0.15 – 0.215 | 3 | 7% / 75% | 127,123 | 574.4 | 463.2 – 750.7 | 1,196 Mithril Arrows | 81.3 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Yew Bow | 0.477 | 0.47 – 0.498 | 0.389 – 0.554 | 7.7 | 16% / 76% | 99,543 | 449.8 | 363.1 – 588 | 1,191 Mithril Arrows | 27.21 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Yew Bow | 0.179 | 0.176 – 0.186 | 0.145 – 0.207 | 2.7 | 7% / 76% | 155,720 | 703.6 | 567.3 – 919.3 | 1,197 Mithril Arrows | 91.9 | Desert Plains |
| Sea Drake | 70 | Long-Range | Yew Bow | 0.112 | 0.11 – 0.116 | 0.091 – 0.13 | 1.2 | 5% / 74% | 140,016 | 632.6 | 509.9 – 826.2 | 1,199 Mithril Arrows | 83.16 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Yew Bow | 0 | 0 – 0.429 | 0 – 0.565 | — | 21% / 78% |  |  | 448.1 – 742.5 | 0 Mithril Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Yew Bow | 0.237 | 0.233 – 0.247 | 0.193 – 0.275 | 3.7 | 1% / 74% | 129,163 | 583.6 | 470.7 – 763.1 | 1,196 Mithril Arrows | 67.87 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Yew Bow | 0.446 | 0.438 – 0.464 | 0.363 – 0.517 | 6.5 | 15% / 77% | 109,770 | 496 | 400.3 – 648.6 | 1,192 Mithril Arrows | 32.54 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Yew Bow | 0.343 | 0.336 – 0.357 | 0.279 – 0.398 | 4.7 | 14% / 77% | 141,699 | 640.2 | 516.5 – 837.7 | 1,194 Mithril Arrows | 79.45 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Yew Bow | 0.427 | 0.42 – 0.445 | 0.348 – 0.496 | 5.6 | 15% / 78% | 111,834 | 505.3 | 407.7 – 661 | 1,193 Mithril Arrows | 34.67 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Yew Bow | 0.176 | 0.173 – 0.183 | 0.143 – 0.205 | 2.5 | 7% / 77% | 181,539 | 820.2 | 661.4 – 1,071.6 | 1,197 Mithril Arrows | 146.32 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Yew Bow | 0.392 | 0.384 – 0.407 | 0.319 – 0.455 | 4 | 14% / 78% | 114,964 | 519.4 | 419 – 679.3 | 1,195 Mithril Arrows | 38.73 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Yew Bow | 0 | 0 – 0.278 | 0 – 0.365 | — | 18% / 81% |  |  | 415.6 – 690.6 | 0 Mithril Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Yew Bow | 0.408 | 0.401 – 0.424 | 0.332 – 0.473 | 5.3 | 14% / 81% | 140,220 | 633.5 | 511.2 – 828.8 | 1,194 Mithril Arrows | 81.23 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Yew Bow | 0.232 | 0.227 – 0.24 | 0.188 – 0.269 | 0.8 | 1% / 83% | 124,117 | 560.8 | 452 – 732 | 1,199 Mithril Arrows | 44.41 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Yew Bow | 0.274 | 0.269 – 0.284 | 0.223 – 0.318 | 2.7 | 11% / 86% | 173,995 | 786.2 | 633.9 – 1,023.6 | 1,197 Mithril Arrows | 121.74 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Yew Bow | 0.476 | 0.468 – 0.495 | 0.388 – 0.552 | 7.7 | 17% / 85% | 176,734 | 798.5 | 644.6 – 1,042.7 | 1,191 Mithril Arrows | 99.16 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Yew Bow | 0.255 | 0.264 – 0.29 | 0.22 – 0.408 | 3.5 | 13% / 81% | 156,885 | 708.9 | 570.9 – 926.2 | 1,196 Mithril Arrows | 115.87 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Yew Bow | 0.434 | 0.426 – 0.452 | 0.353 – 0.504 | 4.9 | 16% / 81% | 210,077 | 949.2 | 765.7 – 1,241.9 | 1,194 Mithril Arrows | 202.39 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Yew Bow | 0 | 0 – 0.275 | 0 – 0.361 | — | 17% / 81% |  |  | 709.1 – 1,178.3 | 0 Mithril Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Yew Bow | 0.29 | 0.3 – 0.33 | 0.25 – 0.468 | 4.2 | 15% / 8% | 141,502 | 639.3 | 514.9 – 836.2 | 1,195 Mithril Arrows | 84.19 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Yew Bow | 0.039 | 0.043 – 0.311 | 0.034 – 0.41 | 0.6 | 14% / 84% | 155,691 | 703.5 | 565.6 – 916.3 | 1,199 Mithril Arrows | 103.54 | Dreary Barrens |
| Vampire | 79 | Long-Range | Yew Bow | 0.209 | 0.206 – 0.218 | 0.17 – 0.243 | 3.1 | 9% / 79% | 149,657 | 676.2 | 545.3 – 883.8 | 1,196 Mithril Arrows | 106.46 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Yew Bow | 0.318 | 0.311 – 0.329 | 0.258 – 0.369 | 2.7 | 12% / 82% | 183,701 | 830 | 669.3 – 1,083.5 | 1,197 Mithril Arrows | 168.13 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Yew Bow | 0.146 | 0.143 – 0.151 | 0.119 – 0.17 | 1.3 | 6% / 86% | 186,013 | 840.5 | 677.5 – 1,093.2 | 1,198 Mithril Arrows | 182.09 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Yew Bow | 0.13 | 0.127 – 0.135 | 0.105 – 0.151 | 1.1 | 6% / 89% | 234,507 | 1,059.6 | 854 – 1,369.9 | 1,199 Mithril Arrows | 243.79 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Yew Bow | 0.009 | 0.01 – 0.362 | 0.008 – 0.476 | 0.1 | 16% / 84% | 196,333 | 887.1 | 713.1 – 1,154.8 | 1,200 Mithril Arrows | 141.69 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Yew Bow | 0.258 | 0.264 – 0.286 | 0.222 – 0.355 | 2.2 | 12% / 83% | 46,164 | 208.6 | 168.1 – 272.3 | 1,197 Mithril Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Yew Bow | 0.707 | 0.695 – 0.734 | 0.575 – 0.82 | 7.3 | 29% / 87% | 227,452 | 1,027.7 | 829.5 – 1,339.3 | 1,191 Mithril Arrows | 209.67 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Yew Bow | 0.189 | 0.185 – 0.195 | 0.153 – 0.219 | 2 | 8% / 8% | 229,218 | 1,035.7 | 835 – 1,352.6 | 1,198 Mithril Arrows | 253.57 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Yew Bow | 0 | 0 – 0.291 | 0 – 0.381 | — | 16% / 81% |  |  | 599.4 – 995.3 | 0 Mithril Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Yew Bow | 0.194 | 0.19 – 0.201 | 0.157 – 0.225 | 1.8 | 9% / 81% | 205,677 | 929.3 | 749.2 – 1,213.5 | 1,198 Mithril Arrows | 243.28 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Yew Bow | 0 | 0 – 0.12 | 0 – 0.156 | — | 8% / 83% |  |  | 738.9 – 1,228.6 | 0 Mithril Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Yew Bow | 0.193 | 0.194 – 0.209 | 0.166 – 0.239 | 0.9 | 1% / 85% | 203,232 | 918.2 | 740 – 1,195.6 | 1,199 Mithril Arrows | 216.46 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Yew Bow | 0.224 | 0.232 – 0.255 | 0.193 – 0.351 | 3 | 12% / 81% | 180,142 | 813.9 | 655.6 – 1,063.7 | 1,196 Mithril Arrows | 173.84 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Yew Bow | 0.431 | 0.423 – 0.447 | 0.35 – 0.5 | 4 | 17% / 83% | 238,263 | 1,076.5 | 868.3 – 1,405.4 | 1,195 Mithril Arrows | 263.45 | Windy Plains |
| Black Dragon | 85 | Long-Range | Yew Bow | 0.203 | 0.199 – 0.21 | 0.165 – 0.236 | 1.8 | 9% / 87% | 217,216 | 981.4 | 791.2 – 1,277 | 1,198 Mithril Arrows | 251.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Yew Bow | 0.195 | 0.191 – 0.202 | 0.158 – 0.226 | 1.6 | 9% / 87% | 258,838 | 1,169.5 | 942.8 – 1,521.6 | 1,198 Mithril Arrows | 285.08 | Windy Plains |
| Blood Imp | 86 | Long-Range | Yew Bow | 0.12 | 0.117 – 0.124 | 0.097 – 0.139 | 1 | 6% / 82% | 203,355 | 918.8 | 740.6 – 1,199.3 | 1,199 Mithril Arrows | 179.79 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Yew Bow | 0.225 | 0.22 – 0.233 | 0.182 – 0.261 | 1.9 | 9% / 83% | 201,702 | 911.3 | 734.7 – 1,190 | 1,198 Mithril Arrows | 227.21 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Yew Bow | 0.166 | 0.162 – 0.172 | 0.135 – 0.192 | 1.3 | 8% / 82% | 215,648 | 974.4 | 785.4 – 1,271.9 | 1,198 Mithril Arrows | 266.91 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Yew Bow | 0.093 | 0.091 – 0.096 | 0.075 – 0.107 | 0.7 | 5% / 82% | 227,862 | 1,029.5 | 829.8 – 1,344.8 | 1,199 Mithril Arrows | 266.4 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Yew Bow | 0.178 | 0.174 – 0.184 | 0.144 – 0.206 | 1.3 | 8% / 88% | 225,215 | 1,017.6 | 820.2 – 1,323.7 | 1,198 Mithril Arrows | 271.84 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Yew Bow | 0.087 | 0.085 – 0.09 | 0.07 – 0.101 | 0.6 | 5% / 82% | 233,275 | 1,054 | 849.5 – 1,375.8 | 1,199 Mithril Arrows | 292.64 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Yew Bow | 0.112 | 0.11 – 0.116 | 0.091 – 0.13 | 0.9 | 6% / 8% | 241,352 | 1,090.5 | 878.9 – 1,424.4 | 1,199 Mithril Arrows | 309.31 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Yew Bow | 0.106 | 0.104 – 0.11 | 0.086 – 0.124 | 0.7 | 5% / 87% | 240,486 | 1,086.6 | 875.7 – 1,412.8 | 1,199 Mithril Arrows | 290.27 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Yew Bow | 0.195 | 0.191 – 0.202 | 0.158 – 0.226 | 1.3 | 8% / 84% | 224,943 | 1,016.4 | 819.2 – 1,326.7 | 1,198 Mithril Arrows | 260.64 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Yew Bow | 0.161 | 0.157 – 0.166 | 0.13 – 0.186 | 1.3 | 7% / 86% | 229,219 | 1,035.7 | 834.8 – 1,347.2 | 1,198 Mithril Arrows | 289.95 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Yew Bow | 0.141 | 0.137 – 0.145 | 0.114 – 0.163 | 0.3 | 7% / 89% | 221,907 | 1,002.6 | 808 – 1,297.3 | 1,200 Mithril Arrows | 268.67 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Yew Bow | 0.281 | 0.276 – 0.291 | 0.228 – 0.326 | 2.1 | 12% / 83% | 224,118 | 1,012.6 | 816.4 – 1,322.1 | 1,197 Mithril Arrows | 275.79 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Yew Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.8 | 5% / 81% | 252,442 | 1,140.6 | 919.3 – 1,489.9 | 1,199 Mithril Arrows | 334.45 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Yew Bow | 0.155 | 0.151 – 0.16 | 0.126 – 0.18 | 0.5 | 7% / 86% | 202,103 | 913.1 | 735.9 – 1,187.2 | 1,199 Mithril Arrows | 210.32 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Yew Bow | 0.112 | 0.109 – 0.116 | 0.091 – 0.13 | 0.8 | 6% / 81% | 255,652 | 1,155.1 | 931 – 1,508.8 | 1,199 Mithril Arrows | 341.07 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Yew Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.9 | 5% / 88% | 313,793 | 1,417.8 | 1,142.7 – 1,843.8 | 1,199 Mithril Arrows | 431.74 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Yew Bow | 0 | 0 – 0.17 | 0 – 0.223 | — | 12% / 85% |  |  | 714.5 – 1,188.1 | 0 Mithril Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Yew Bow | 0 | 0 – 0.122 | 0 – 0.16 | — | 8% / 84% |  |  | 771.3 – 1,282.1 | 0 Mithril Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Yew Bow | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 0.5 | 7% / 88% | 212,474 | 960 | 773.7 – 1,248.1 | 1,199 Mithril Arrows | 245.48 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Yew Bow | 0.235 | 0.23 – 0.243 | 0.191 – 0.272 | 1.9 | 1% / 85% | 172,263 | 778.3 | 627.5 – 1,016 | 1,198 Mithril Arrows | 141.26 | Storm Valley |
| Storm Fang | 92 | Long-Range | Yew Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.9 | 5% / 84% | 255,443 | 1,154.2 | 930.2 – 1,506.5 | 1,199 Mithril Arrows | 302.28 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Yew Bow | 0.174 | 0.171 – 0.181 | 0.141 – 0.202 | 1.6 | 8% / 88% | 239,826 | 1,083.6 | 873.5 – 1,409.8 | 1,198 Mithril Arrows | 271.35 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Yew Bow | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 1 | 6% / 88% | 280,105 | 1,265.6 | 1,020.1 – 1,646 | 1,199 Mithril Arrows | 386.74 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Yew Bow | 0.146 | 0.143 – 0.151 | 0.118 – 0.17 | 1.2 | 7% / 84% | 227,575 | 1,028.2 | 828.8 – 1,342.2 | 1,198 Mithril Arrows | 320.35 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Yew Bow | 0.086 | 0.084 – 0.089 | 0.069 – 0.099 | 0.8 | 4% / 83% | 225,645 | 1,019.5 | 821.7 – 1,330.8 | 1,199 Mithril Arrows | 256.64 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Yew Bow | 0 | 0 – 0.301 | 0 – 0.395 | — | 16% / 88% |  |  | 747.2 – 1,209.1 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Yew Bow | 0 | 0 – 0.381 | 0 – 0.502 | — | 18% / 84% |  |  | 688.9 – 1,143.4 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Yew Bow | 0.224 | 0.219 – 0.232 | 0.182 – 0.26 | 1.8 | 9% / 85% | 263,304 | 1,189.7 | 959.1 – 1,548 | 1,198 Mithril Arrows | 355.39 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Yew Bow | 0.134 | 0.132 – 0.139 | 0.109 – 0.156 | 0.7 | 7% / 84% | 206,524 | 933.1 | 752 – 1,218 | 1,199 Mithril Arrows | 247.83 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Yew Bow | 0 | 0 – 0.256 | 0 – 0.336 | — | 15% / 83% |  |  | 733.5 – 1,218.3 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Yew Bow | 0 | 0 – 0.191 | 0 – 0.251 | — | 1% / 87% |  |  | 749.7 – 1,224.9 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Yew Bow | 0 | 0 – 0.357 | 0 – 0.468 | — | 18% / 84% |  |  | 560.7 – 930.9 | 0 Mithril Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Yew Bow | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 0.4 | 4% / 83% | 262,768 | 1,187.2 | 956.8 – 1,549.7 | 1,200 Mithril Arrows | 350.8 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Yew Bow | 0.173 | 0.169 – 0.179 | 0.14 – 0.2 | 1.1 | 8% / 85% | 251,235 | 1,135.2 | 915 – 1,477.8 | 1,199 Mithril Arrows | 314.69 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Yew Bow | 0.116 | 0.113 – 0.12 | 0.094 – 0.134 | 0.7 | 6% / 88% | 214,708 | 970.1 | 781.9 – 1,261.4 | 1,199 Mithril Arrows | 213.47 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Yew Bow | 0.171 | 0.167 – 0.177 | 0.138 – 0.198 | 0.8 | 8% / 85% | 219,547 | 992 | 799.5 – 1,289.9 | 1,199 Mithril Arrows | 276.79 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Yew Bow | 0.166 | 0.162 – 0.171 | 0.134 – 0.191 | 0.1 | 8% / 87% | 135,613 | 612.7 | 493.8 – 796.4 | 1,200 Mithril Arrows | 139.93 | Kraken's Domain (dungeon) |

### Mốc 50

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Magic Bow | 1.029 | 0.987 – 1.187 | 0.775 – 2.841 | 463.1 | 91% / 4% | 48 | 0.2 | 0.1 – 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Magic Bow | 1.052 | 1.012 – 1.219 | 0.789 – 3.107 | 473.6 | 9% / 5% | 41 | 0.1 | 0.1 – 0.2 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Magic Bow | 1.044 | 1.002 – 1.208 | 0.783 – 3.451 | 469.8 | 91% / 4% | 19 | 0.1 | 0.1 – 0.1 | 625 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Magic Bow | 1.78 | 1.719 – 2.016 | 1.381 – 3.076 | 400.6 | 89% / 7% | 171 | 0.6 | 0.5 – 0.9 | 710 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Magic Bow | 1.833 | 1.764 – 2.083 | 1.411 – 3.378 | 412.5 | 89% / 7% | 91 | 0.3 | 0.2 – 0.5 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Magic Bow | 2.069 | 2.012 – 2.322 | 1.602 – 3.233 | 372.4 | 89% / 8% | 214 | 0.8 | 0.6 – 1.1 | 744 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Magic Bow | 2.429 | 2.361 – 2.732 | 1.904 – 3.965 | 364.3 | 87% / 8% | 126 | 0.5 | 0.3 – 0.6 | 754 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Magic Bow | 1.975 | 1.916 – 2.217 | 1.56 – 3.011 | 355.5 | 79% / 11% | 716 | 2.6 | 2 – 3.6 | 765 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Magic Bow | 2.477 | 2.412 – 2.736 | 2 – 3.457 | 318.4 | 86% / 11% | 456 | 1.7 | 1.3 – 2.3 | 810 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Magic Bow | 2.247 | 2.175 – 2.522 | 1.801 – 3.467 | 337.1 | 79% / 17% | 1,072 | 3.9 | 3 – 5.4 | 788 Sea Griffin Arrow | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Magic Bow | 3.013 | 2.967 – 3.198 | 2.515 – 3.704 | 169.5 | 82% / 17% | 1,426 | 5.2 | 4.1 – 6.8 | 993 Sea Griffin Arrow | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Magic Bow | 2.414 | 2.359 – 2.647 | 1.958 – 3.332 | 271.6 | 77% / 13% | 1,086 | 4 | 3.1 – 5.2 | 868 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Magic Bow | 2.582 | 2.504 – 2.869 | 2.078 – 3.896 | 332 | 8% / 14% | 808 | 3 | 2.3 – 4.1 | 794 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Magic Bow | 3.255 | 3.205 – 3.524 | 2.68 – 4.356 | 225.3 | 77% / 18% | 2,270 | 8.3 | 6.5 – 10.9 | 924 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Magic Bow | 2.531 | 2.491 – 2.746 | 2.082 – 3.442 | 227.8 | 67% / 33% | 8,326 | 30.5 | 23.9 – 40 | 921 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Accurate | Magic Bow | 2.53 | 2.486 – 2.697 | 2.111 – 3.184 | 162.6 | 57% / 3% | 12,792 | 46.8 | 36.6 – 60.9 | 1,001 Sea Griffin Arrow | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Magic Bow | 3.121 | 3.061 – 3.334 | 2.595 – 3.869 | 187.3 | 79% / 22% | 4,035 | 14.8 | 11.6 – 19.3 | 971 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Magic Bow | 2.394 | 2.356 – 2.587 | 1.978 – 3.147 | 215.5 | 69% / 26% | 8,256 | 30.2 | 23.8 – 39.5 | 936 Sea Griffin Arrow | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Magic Bow | 3.352 | 3.287 – 3.512 | 2.771 – 3.945 | 100.5 | 68% / 29% | 6,812 | 24.9 | 19.8 – 32.1 | 1,077 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Magic Bow | 2.03 | 2.003 – 2.142 | 1.68 – 2.436 | 96.2 | 4% / 4% | 22,301 | 81.6 | 64.7 – 105.2 | 1,082 Sea Griffin Arrow | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Magic Bow | 3.291 | 3.237 – 3.493 | 2.743 – 4.048 | 164.6 | 66% / 29% | 7,307 | 26.8 | 20.9 – 34.8 | 999 Sea Griffin Arrow | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Magic Bow | 3.091 | 3.028 – 3.312 | 2.57 – 3.851 | 198.7 | 66% / 29% | 8,657 | 31.7 | 25 – 41.4 | 957 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Magic Bow | 1.723 | 1.712 – 1.839 | 1.432 – 2.229 | 129.2 | 39% / 45% | 17,333 | 63.5 | 50.2 – 82.1 | 1,042 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Magic Bow | 2.354 | 2.322 – 2.489 | 1.946 – 2.835 | 92.1 | 47% / 54% | 37,283 | 136.5 | 108.1 – 176.2 | 1,087 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Magic Bow | 2.165 | 2.139 – 2.283 | 1.79 – 2.594 | 81.2 | 42% / 53% | 26,605 | 97.4 | 77.6 – 126.9 | 1,101 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Magic Bow | 2.772 | 2.725 – 2.974 | 2.31 – 3.549 | 178.2 | 6% / 36% | 12,751 | 46.7 | 36.7 – 60.9 | 982 Sea Griffin Arrow | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Magic Bow | 2.476 | 2.437 – 2.596 | 2.041 – 2.93 | 89.1 | 54% / 37% | 16,538 | 60.5 | 48 – 78.4 | 1,091 Sea Griffin Arrow | 0 | Murkwoods |
| Treant | 36 | Accurate | Magic Bow | 0.658 | 0.728 – 2.752 | 0.589 – 3.556 | 23.7 | 64% / 55% | 16,932 | 62 | 46.4 – 79.2 | 1,171 Sea Griffin Arrow | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Magic Bow | 2.01 | 1.988 – 2.12 | 1.667 – 2.377 | 67 | 43% / 43% | 37,718 | 138.1 | 110.9 – 179.5 | 1,118 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Magic Bow | 1.595 | 1.58 – 1.69 | 1.327 – 1.899 | 62.4 | 34% / 39% | 23,404 | 85.7 | 68.9 – 111.2 | 1,124 Sea Griffin Arrow | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Magic Bow | 3.518 | 3.446 – 3.686 | 2.917 – 4.126 | 105.5 | 78% / 38% | 24,306 | 89 | 70.3 – 114.8 | 1,071 Sea Griffin Arrow | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Magic Bow | 1.239 | 1.309 – 1.455 | 1.079 – 3.226 | 37.2 | 54% / 43% | 20,983 | 76.8 | 59.8 – 100.4 | 1,154 Sea Griffin Arrow | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Magic Bow | 1.846 | 1.833 – 1.947 | 1.533 – 2.185 | 51.9 | 35% / 6% | 47,424 | 173.6 | 139.5 – 226.3 | 1,136 Sea Griffin Arrow | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Magic Bow | 1.256 | 1.246 – 1.322 | 1.04 – 1.478 | 37.7 | 26% / 45% | 38,584 | 141.2 | 113.4 – 185.2 | 1,154 Sea Griffin Arrow | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Magic Bow | 2.886 | 2.842 – 3.02 | 2.379 – 3.422 | 96.2 | 52% / 44% | 19,500 | 71.4 | 56.6 – 92 | 1,082 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Magic Bow | 1.763 | 1.748 – 1.87 | 1.468 – 2.11 | 61 | 34% / 59% | 32,554 | 119.2 | 95.8 – 154.6 | 1,125 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Magic Bow | 2.044 | 2.026 – 2.154 | 1.702 – 2.405 | 57.5 | 44% / 45% | 25,068 | 91.8 | 73.8 – 119.3 | 1,130 Sea Griffin Arrow | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Magic Bow | 1.683 | 1.668 – 1.773 | 1.397 – 1.992 | 50.5 | 32% / 61% | 37,245 | 136.3 | 109.5 – 177.9 | 1,138 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Magic Bow | 2.489 | 2.459 – 2.617 | 2.063 – 2.935 | 67.9 | 44% / 52% | 47,094 | 172.4 | 138.4 – 224.2 | 1,117 Sea Griffin Arrow | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Magic Bow | 1.071 | 1.055 – 1.115 | 0.873 – 1.242 | 11.8 | 23% / 7% | 53,397 | 195.5 | 158 – 256.1 | 1,186 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Magic Bow | 1.603 | 1.586 – 1.669 | 1.315 – 1.865 | 27.2 | 29% / 69% | 57,725 | 211.3 | 170.1 – 276.2 | 1,167 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Magic Bow | 1.371 | 1.358 – 1.442 | 1.136 – 1.617 | 44.1 | 28% / 46% | 37,224 | 136.3 | 109.4 – 178.4 | 1,146 Sea Griffin Arrow | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Magic Bow | 1.889 | 1.871 – 1.985 | 1.565 – 2.217 | 47.2 | 35% / 65% | 58,533 | 214.3 | 172.1 – 280.3 | 1,142 Sea Griffin Arrow | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Magic Bow | 0.785 | 0.825 – 0.917 | 0.68 – 1.803 | 28.3 | 32% / 63% | 61,134 | 223.8 | 178.6 – 292.3 | 1,165 Sea Griffin Arrow | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Magic Bow | 2.447 | 2.422 – 2.562 | 2.034 – 2.862 | 62.9 | 42% / 53% | 27,460 | 100.5 | 80.8 – 130.5 | 1,123 Sea Griffin Arrow | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Magic Bow | 0.102 | 0.113 – 1.855 | 0.091 – 2.432 | 2.5 | 46% / 45% | 24,010 | 87.9 | 68.3 – 112.8 | 1,197 Sea Griffin Arrow | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Magic Bow | 1.764 | 1.746 – 1.845 | 1.458 – 2.057 | 41.8 | 33% / 64% | 37,162 | 136 | 109.2 – 178 | 1,149 Sea Griffin Arrow | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Magic Bow | 1.288 | 1.277 – 1.354 | 1.066 – 1.507 | 30.5 | 27% / 47% | 39,250 | 143.7 | 115.5 – 188.2 | 1,163 Sea Griffin Arrow | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Magic Bow | 0.59 | 0.616 – 0.684 | 0.509 – 1.299 | 18.9 | 25% / 5% | 54,804 | 200.6 | 160.8 – 262.1 | 1,177 Sea Griffin Arrow | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Magic Bow | 1.22 | 1.208 – 1.28 | 1.007 – 1.425 | 26.1 | 22% / 71% | 66,786 | 244.5 | 196.8 – 319.6 | 1,168 Sea Griffin Arrow | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Magic Bow | 0.839 | 0.876 – 0.974 | 0.725 – 1.775 | 20.4 | 34% / 55% | 43,118 | 157.8 | 126.5 – 206.2 | 1,175 Sea Griffin Arrow | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Magic Bow | 1.155 | 1.145 – 1.214 | 0.957 – 1.355 | 28.9 | 24% / 52% | 41,984 | 153.7 | 123.7 – 201.1 | 1,165 Sea Griffin Arrow | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Magic Bow | 0.785 | 0.82 – 0.911 | 0.678 – 1.665 | 21.4 | 33% / 56% | 71,121 | 260.4 | 208.7 – 340.2 | 1,174 Sea Griffin Arrow | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Magic Bow | 1.741 | 1.72 – 1.815 | 1.427 – 2.03 | 24.1 | 36% / 6% | 53,986 | 197.6 | 159.3 – 258.6 | 1,170 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Magic Bow | 1.541 | 1.528 – 1.618 | 1.273 – 1.803 | 30.8 | 29% / 68% | 68,363 | 250.2 | 201.2 – 327.9 | 1,162 Sea Griffin Arrow | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Magic Bow | 0.761 | 0.758 – 0.806 | 0.63 – 0.912 | 24.5 | 14% / 69% | 91,178 | 333.8 | 268.9 – 436.7 | 1,170 Sea Griffin Arrow | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Magic Bow | 1.521 | 1.506 – 1.596 | 1.254 – 1.774 | 29.8 | 31% / 59% | 53,542 | 196 | 157.7 – 256.6 | 1,164 Sea Griffin Arrow | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Magic Bow | 0.267 | 0.264 – 0.279 | 0.218 – 0.311 | 6 | 5% / 54% | 65,551 | 240 | 193.6 – 313.9 | 1,193 Sea Griffin Arrow | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Magic Bow | 0.949 | 0.994 – 1.101 | 0.821 – 2.288 | 24.4 | 37% / 59% | 61,646 | 225.7 | 180.1 – 294.9 | 1,170 Sea Griffin Arrow | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Magic Bow | 1.706 | 1.688 – 1.801 | 1.413 – 2.06 | 76.8 | 32% / 64% | 73,903 | 270.5 | 216.1 – 353.1 | 1,106 Sea Griffin Arrow | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Magic Bow | 0.166 | 0.184 – 2.597 | 0.148 – 3.361 | 3.1 | 53% / 59% | 39,061 | 143 | 111 – 183.4 | 1,196 Sea Griffin Arrow | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Magic Bow | 1.002 | 0.988 – 1.046 | 0.824 – 1.17 | 19.2 | 2% / 57% | 67,912 | 248.6 | 201.2 – 326 | 1,176 Sea Griffin Arrow | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Magic Bow | 1.129 | 1.11 – 1.175 | 0.921 – 1.309 | 13.7 | 21% / 76% | 95,164 | 348.4 | 281.6 – 457 | 1,183 Sea Griffin Arrow | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Magic Bow | 2.048 | 2.028 – 2.142 | 1.688 – 2.382 | 36.1 | 35% / 62% | 44,612 | 163.3 | 131.1 – 214.3 | 1,156 Sea Griffin Arrow | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Magic Bow | 0.964 | 0.953 – 1.009 | 0.793 – 1.127 | 18.1 | 18% / 7% | 93,896 | 343.7 | 278.1 – 451 | 1,178 Sea Griffin Arrow | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Magic Bow | 0.449 | 0.468 – 0.519 | 0.386 – 1.011 | 10.3 | 2% / 58% | 69,555 | 254.6 | 205.7 – 332.5 | 1,187 Sea Griffin Arrow | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Magic Bow | 1.176 | 1.163 – 1.23 | 0.968 – 1.375 | 18.6 | 22% / 75% | 90,151 | 330 | 267.1 – 432.9 | 1,177 Sea Griffin Arrow | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Magic Bow | 0 | 0 – 1.092 | 0 – 1.438 | — | 27% / 63% |  |  | 255.2 – 420.4 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Magic Bow | 1.888 | 1.862 – 1.968 | 1.546 – 2.198 | 21.2 | 33% / 63% | 71,517 | 261.8 | 211.5 – 343 | 1,174 Sea Griffin Arrow | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Magic Bow | 1.393 | 1.373 – 1.452 | 1.137 – 1.617 | 20.6 | 29% / 67% | 66,520 | 243.5 | 196.9 – 319.1 | 1,175 Sea Griffin Arrow | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Magic Bow | 0.077 | 0.085 – 1.634 | 0.068 – 2.151 | 1.3 | 37% / 76% | 75,664 | 277 | 220.2 – 357.9 | 1,198 Sea Griffin Arrow | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Magic Bow | 0.07 | 0.078 – 1.143 | 0.062 – 1.508 | 1.3 | 29% / 62% | 78,576 | 287.6 | 231.3 – 373.5 | 1,198 Sea Griffin Arrow | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Magic Bow | 0.515 | 0.569 – 1.902 | 0.459 – 2.503 | 7.4 | 39% / 69% | 89,398 | 327.3 | 261.6 – 424.5 | 1,191 Sea Griffin Arrow | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Magic Bow | 0.483 | 0.501 – 0.556 | 0.417 – 0.883 | 7.1 | 17% / 63% | 95,225 | 348.6 | 281.2 – 455.8 | 1,191 Sea Griffin Arrow | 4.17 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Magic Bow | 0.95 | 0.988 – 1.084 | 0.817 – 1.877 | 14 | 3% / 67% | 87,640 | 320.8 | 259.1 – 419.1 | 1,183 Sea Griffin Arrow | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Magic Bow | 0.572 | 0.593 – 0.655 | 0.492 – 1.093 | 8.4 | 19% / 75% | 92,480 | 338.5 | 273.2 – 442.5 | 1,190 Sea Griffin Arrow | 0.81 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Magic Bow | 1.711 | 1.692 – 1.785 | 1.408 – 1.996 | 25.7 | 3% / 67% | 80,284 | 293.9 | 236.7 – 384.3 | 1,169 Sea Griffin Arrow | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Magic Bow | 0.754 | 0.739 – 0.782 | 0.614 – 0.875 | 6.2 | 19% / 73% | 90,028 | 329.6 | 265.9 – 431 | 1,192 Sea Griffin Arrow | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Magic Bow | 0.912 | 0.898 – 0.95 | 0.744 – 1.058 | 12.1 | 19% / 7% | 120,619 | 441.6 | 356.8 – 578.6 | 1,185 Sea Griffin Arrow | 6.92 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Magic Bow | 0.883 | 0.918 – 1.009 | 0.76 – 1.772 | 12.4 | 29% / 67% | 92,637 | 339.1 | 274 – 442.8 | 1,185 Sea Griffin Arrow | 0.05 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Magic Bow | 0.745 | 0.735 – 0.777 | 0.61 – 0.869 | 11.2 | 16% / 64% | 100,730 | 368.7 | 298 – 482.9 | 1,186 Sea Griffin Arrow | 0.56 | Towering Divide |
| Blue Dragon | 65 | Accurate | Magic Bow | 0.817 | 0.805 – 0.851 | 0.665 – 0.948 | 8.7 | 16% / 8% | 127,694 | 467.4 | 377.4 – 611.1 | 1,189 Sea Griffin Arrow | 7.15 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Magic Bow | 0.734 | 0.723 – 0.765 | 0.598 – 0.853 | 9.4 | 14% / 79% | 129,781 | 475.1 | 383.7 – 621.4 | 1,188 Sea Griffin Arrow | 10.97 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Magic Bow | 0 | 0 – 1.157 | 0 – 1.53 | — | 27% / 8% |  |  | 354.7 – 585.4 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Magic Bow | 0.73 | 0.72 – 0.762 | 0.595 – 0.849 | 8.9 | 14% / 79% | 123,935 | 453.7 | 366.4 – 593.2 | 1,189 Sea Griffin Arrow | 5.14 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Magic Bow | 0.93 | 0.916 – 0.969 | 0.758 – 1.079 | 11.5 | 18% / 78% | 129,246 | 473.1 | 382.4 – 619.7 | 1,186 Sea Griffin Arrow | 21.48 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Magic Bow | 0.502 | 0.495 – 0.524 | 0.408 – 0.584 | 5.7 | 11% / 7% | 112,466 | 411.7 | 332.2 – 538.5 | 1,193 Sea Griffin Arrow | 22.77 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Magic Bow | 1.391 | 1.372 – 1.45 | 1.136 – 1.617 | 15.7 | 25% / 71% | 85,493 | 313 | 253.1 – 411.1 | 1,181 Sea Griffin Arrow | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Magic Bow | 0.485 | 0.478 – 0.506 | 0.394 – 0.564 | 5.1 | 11% / 71% | 138,607 | 507.4 | 409.4 – 663.8 | 1,194 Sea Griffin Arrow | 23.63 | Desert Plains |
| Sea Drake | 70 | Accurate | Magic Bow | 0.315 | 0.309 – 0.327 | 0.256 – 0.365 | 2.3 | 7% / 68% | 123,346 | 451.5 | 364.1 – 589.8 | 1,197 Sea Griffin Arrow | 21.08 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Magic Bow | 0 | 0 – 1.355 | 0 – 1.791 | — | 36% / 74% |  |  | 324.8 – 535.8 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Magic Bow | 0.616 | 0.607 – 0.642 | 0.501 – 0.715 | 6.7 | 14% / 68% | 112,559 | 412 | 332.6 – 538.8 | 1,192 Sea Griffin Arrow | 14.12 | Glowing Depths |
| Glowsquid | 72 | Accurate | Magic Bow | 1.307 | 1.289 – 1.362 | 1.067 – 1.518 | 13.4 | 24% / 72% | 94,909 | 347.4 | 280.8 – 455.7 | 1,184 Sea Griffin Arrow | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Magic Bow | 1.129 | 1.109 – 1.173 | 0.92 – 1.307 | 10.9 | 25% / 72% | 126,164 | 461.9 | 373.2 – 604.7 | 1,187 Sea Griffin Arrow | 18.96 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Magic Bow | 1.259 | 1.238 – 1.311 | 1.027 – 1.461 | 11.6 | 23% / 72% | 97,121 | 355.5 | 287.3 – 465.7 | 1,186 Sea Griffin Arrow | 0.41 | Glowing Depths |
| Sand Drake | 73 | Accurate | Magic Bow | 0.462 | 0.454 – 0.481 | 0.376 – 0.536 | 4.6 | 1% / 72% | 161,382 | 590.8 | 476.6 – 772.9 | 1,194 Sea Griffin Arrow | 51.6 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Magic Bow | 1.167 | 1.148 – 1.213 | 0.95 – 1.354 | 8.4 | 23% / 73% | 100,306 | 367.2 | 296.5 – 480 | 1,190 Sea Griffin Arrow | 0.94 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Magic Bow | 0 | 0 – 0.945 | 0 – 1.239 | — | 31% / 78% |  |  | 307.5 – 510.3 | 0 Sea Griffin Arrow | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Magic Bow | 1.02 | 1.005 – 1.064 | 0.831 – 1.184 | 9.3 | 19% / 76% | 123,892 | 453.5 | 366.2 – 593.2 | 1,189 Sea Griffin Arrow | 17.42 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Magic Bow | 0.733 | 0.718 – 0.759 | 0.595 – 0.85 | 1.8 | 17% / 79% | 111,254 | 407.3 | 328.3 – 531.8 | 1,198 Sea Griffin Arrow | 1.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Magic Bow | 0.577 | 0.567 – 0.601 | 0.469 – 0.669 | 4 | 12% / 83% | 159,542 | 584 | 471.1 – 762.5 | 1,195 Sea Griffin Arrow | 37.84 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Magic Bow | 1.25 | 1.229 – 1.302 | 1.02 – 1.45 | 14.1 | 25% / 82% | 160,807 | 588.7 | 475.9 – 768.9 | 1,183 Sea Griffin Arrow | 22.65 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Magic Bow | 0.583 | 0.602 – 0.664 | 0.501 – 1.027 | 5.6 | 18% / 77% | 139,558 | 510.9 | 411.8 – 668.3 | 1,193 Sea Griffin Arrow | 34.94 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Magic Bow | 1.273 | 1.253 – 1.327 | 1.037 – 1.477 | 10 | 25% / 77% | 186,439 | 682.5 | 551.3 – 893 | 1,188 Sea Griffin Arrow | 77.13 | Windy Plains |
| Baby Wurm | 79 | Accurate | Magic Bow | 0 | 0 – 0.928 | 0 – 1.217 | — | 3% / 77% |  |  | 524.4 – 870.3 | 0 Sea Griffin Arrow | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Magic Bow | 0.659 | 0.681 – 0.75 | 0.566 – 1.172 | 6.6 | 2% / 76% | 125,435 | 459.2 | 370.3 – 600.5 | 1,192 Sea Griffin Arrow | 19.6 | Dreary Barrens |
| Nightwing | 79 | Accurate | Magic Bow | 0.248 | 0.275 – 0.896 | 0.221 – 1.176 | 2.5 | 22% / 82% | 142,828 | 522.9 | 420.8 – 682.5 | 1,197 Sea Griffin Arrow | 30.66 | Dreary Barrens |
| Vampire | 79 | Accurate | Magic Bow | 0.711 | 0.699 – 0.74 | 0.578 – 0.824 | 7.3 | 16% / 74% | 134,771 | 493.4 | 398.2 – 645.1 | 1,191 Sea Griffin Arrow | 34.43 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Magic Bow | 0.817 | 0.801 – 0.848 | 0.664 – 0.948 | 4.9 | 17% / 78% | 164,407 | 601.8 | 485.5 – 787.4 | 1,194 Sea Griffin Arrow | 62.1 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Magic Bow | 0.433 | 0.426 – 0.451 | 0.352 – 0.503 | 2.6 | 1% / 83% | 171,691 | 628.5 | 506.8 – 820.5 | 1,197 Sea Griffin Arrow | 75.62 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Magic Bow | 0.351 | 0.344 – 0.364 | 0.285 – 0.408 | 2.1 | 9% / 88% | 220,732 | 808 | 651.5 – 1,051.7 | 1,197 Sea Griffin Arrow | 111.6 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Magic Bow | 0.142 | 0.157 – 0.962 | 0.126 – 1.272 | 1.4 | 24% / 81% | 179,716 | 657.9 | 529.2 – 858.8 | 1,198 Sea Griffin Arrow | 45.34 | Dreary Barrens |
| Moongazer | 81 | Accurate | Magic Bow | 0.613 | 0.631 – 0.682 | 0.527 – 0.902 | 3.7 | 16% / 79% | 43,992 | 161 | 129.7 – 210.6 | 1,196 Sea Griffin Arrow | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Magic Bow | 0.745 | 0.733 – 0.776 | 0.606 – 0.865 | 5.4 | 16% / 84% | 210,815 | 771.7 | 622.6 – 1,006.6 | 1,193 Sea Griffin Arrow | 83.5 | Windy Plains |
| Elder Vampire | 82 | Accurate | Magic Bow | 0.649 | 0.636 – 0.674 | 0.528 – 0.753 | 4.9 | 15% / 75% | 207,558 | 759.8 | 613 – 994.1 | 1,194 Sea Griffin Arrow | 119.15 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Magic Bow | 0 | 0 – 0.963 | 0 – 1.262 | — | 28% / 78% |  |  | 444.3 – 736.3 | 0 Sea Griffin Arrow | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Magic Bow | 0.67 | 0.657 – 0.697 | 0.545 – 0.778 | 4.3 | 17% / 78% | 188,517 | 690.1 | 556.7 – 902.7 | 1,195 Sea Griffin Arrow | 122.66 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Magic Bow | 0 | 0 – 0.344 | 0 – 0.439 | — | 13% / 79% |  |  | 552 – 917.7 | 0 Sea Griffin Arrow | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Magic Bow | 0.486 | 0.492 – 0.534 | 0.418 – 0.633 | 1.6 | 14% / 82% | 184,768 | 676.4 | 545.1 – 883.1 | 1,198 Sea Griffin Arrow | 93.75 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Magic Bow | 0.612 | 0.633 – 0.7 | 0.526 – 1.048 | 5.7 | 19% / 77% | 160,661 | 588.1 | 474.1 – 769.3 | 1,193 Sea Griffin Arrow | 67.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Magic Bow | 1.1 | 1.079 – 1.143 | 0.895 – 1.276 | 7.1 | 22% / 79% | 214,186 | 784.1 | 632.9 – 1,025.2 | 1,191 Sea Griffin Arrow | 117.44 | Windy Plains |
| Black Dragon | 85 | Accurate | Magic Bow | 0.435 | 0.427 – 0.452 | 0.354 – 0.505 | 2.6 | 1% / 85% | 201,515 | 737.7 | 594.8 – 960.4 | 1,197 Sea Griffin Arrow | 124.74 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Magic Bow | 0.581 | 0.569 – 0.602 | 0.472 – 0.674 | 3.4 | 13% / 84% | 240,003 | 878.6 | 708.5 – 1,146.5 | 1,196 Sea Griffin Arrow | 133.78 | Windy Plains |
| Blood Imp | 86 | Accurate | Magic Bow | 0.425 | 0.416 – 0.44 | 0.345 – 0.493 | 2.6 | 11% / 79% | 186,827 | 683.9 | 551.4 – 893.6 | 1,197 Sea Griffin Arrow | 71.15 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Magic Bow | 0.697 | 0.683 – 0.724 | 0.566 – 0.808 | 4 | 15% / 8% | 182,110 | 666.6 | 537.7 – 871.9 | 1,195 Sea Griffin Arrow | 104.43 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Magic Bow | 0.579 | 0.567 – 0.599 | 0.47 – 0.671 | 3.2 | 15% / 79% | 198,777 | 727.7 | 586.8 – 951.1 | 1,196 Sea Griffin Arrow | 138.98 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Magic Bow | 0.266 | 0.261 – 0.276 | 0.216 – 0.309 | 1.4 | 7% / 78% | 209,495 | 766.9 | 618.2 – 1,001.5 | 1,198 Sea Griffin Arrow | 134.43 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Magic Bow | 0.384 | 0.376 – 0.398 | 0.312 – 0.445 | 2 | 9% / 86% | 209,616 | 767.3 | 618.6 – 998.6 | 1,198 Sea Griffin Arrow | 138.74 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Magic Bow | 0.25 | 0.245 – 0.259 | 0.203 – 0.29 | 1.1 | 7% / 78% | 214,885 | 786.6 | 634 – 1,027.4 | 1,199 Sea Griffin Arrow | 154.04 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Magic Bow | 0.317 | 0.311 – 0.33 | 0.257 – 0.368 | 1.8 | 8% / 76% | 220,513 | 807.2 | 650.8 – 1,054.1 | 1,198 Sea Griffin Arrow | 163.26 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Magic Bow | 0.325 | 0.318 – 0.337 | 0.264 – 0.377 | 1.5 | 8% / 85% | 224,247 | 820.9 | 661.7 – 1,068 | 1,198 Sea Griffin Arrow | 148.51 | Bloodlands |
| Blood Summoner | 90 | Accurate | Magic Bow | 0.614 | 0.602 – 0.636 | 0.499 – 0.713 | 2.8 | 14% / 81% | 204,331 | 748 | 603.1 – 977.5 | 1,196 Sea Griffin Arrow | 125.09 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Magic Bow | 0.448 | 0.439 – 0.464 | 0.363 – 0.519 | 2.5 | 11% / 83% | 211,946 | 775.9 | 625.6 – 1,012.9 | 1,197 Sea Griffin Arrow | 151.65 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Magic Bow | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 0.4 | 8% / 88% | 207,930 | 761.2 | 613.4 – 989.5 | 1,200 Sea Griffin Arrow | 138.38 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Magic Bow | 0.731 | 0.717 – 0.757 | 0.594 – 0.848 | 3.9 | 16% / 8% | 202,665 | 741.9 | 598.4 – 970.2 | 1,195 Sea Griffin Arrow | 136.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Magic Bow | 0.299 | 0.293 – 0.31 | 0.243 – 0.347 | 1.6 | 8% / 77% | 231,336 | 846.9 | 682.7 – 1,105.8 | 1,198 Sea Griffin Arrow | 182.63 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Magic Bow | 0.496 | 0.486 – 0.514 | 0.403 – 0.576 | 1.2 | 12% / 83% | 185,345 | 678.5 | 546.9 – 885.7 | 1,198 Sea Griffin Arrow | 90.71 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Magic Bow | 0.308 | 0.301 – 0.319 | 0.25 – 0.357 | 1.6 | 8% / 77% | 233,200 | 853.7 | 688.2 – 1,114.8 | 1,198 Sea Griffin Arrow | 186.61 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Magic Bow | 0.318 | 0.311 – 0.33 | 0.258 – 0.368 | 1.9 | 7% / 86% | 293,252 | 1,073.5 | 865.4 – 1,397 | 1,198 Sea Griffin Arrow | 246.53 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Magic Bow | 0 | 0 – 0.589 | 0 – 0.773 | — | 21% / 83% |  |  | 541.1 – 899.7 | 0 Sea Griffin Arrow | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Magic Bow | 0 | 0 – 0.43 | 0 – 0.565 | — | 14% / 8% |  |  | 579.9 – 963.2 | 0 Sea Griffin Arrow | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Magic Bow | 0.338 | 0.331 – 0.35 | 0.274 – 0.392 | 0.7 | 8% / 86% | 198,642 | 727.2 | 586.1 – 945.5 | 1,199 Sea Griffin Arrow | 123.59 | Storm Valley |
| Storm Elemental | 92 | Accurate | Magic Bow | 0.61 | 0.597 – 0.631 | 0.495 – 0.707 | 3.5 | 13% / 82% | 157,028 | 574.8 | 463.6 – 750.4 | 1,196 Sea Griffin Arrow | 49.78 | Storm Valley |
| Storm Fang | 92 | Accurate | Magic Bow | 0.375 | 0.368 – 0.389 | 0.304 – 0.435 | 2.3 | 1% / 8% | 236,405 | 865.4 | 697.7 – 1,130.4 | 1,197 Sea Griffin Arrow | 155.04 | Storm Valley |
| Storm Lynx | 92 | Accurate | Magic Bow | 0.373 | 0.366 – 0.387 | 0.303 – 0.433 | 2.4 | 9% / 86% | 223,951 | 819.8 | 661 – 1,067.2 | 1,197 Sea Griffin Arrow | 133.39 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Magic Bow | 0.353 | 0.346 – 0.366 | 0.287 – 0.41 | 2 | 8% / 85% | 261,034 | 955.6 | 770.4 – 1,243.6 | 1,198 Sea Griffin Arrow | 221.37 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Magic Bow | 0.511 | 0.501 – 0.53 | 0.415 – 0.593 | 3 | 14% / 81% | 211,363 | 773.7 | 623.9 – 1,011.2 | 1,196 Sea Griffin Arrow | 188.85 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Magic Bow | 0.245 | 0.24 – 0.254 | 0.199 – 0.285 | 1.5 | 6% / 79% | 208,647 | 763.8 | 615.7 – 997.4 | 1,198 Sea Griffin Arrow | 128.11 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Magic Bow | 0 | 0 – 0.652 | 0 – 0.859 | — | 18% / 85% |  |  | 563.7 – 933.4 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Magic Bow | 0 | 0 – 0.976 | 0 – 1.283 | — | 24% / 8% |  |  | 506.1 – 838.8 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Magic Bow | 0.58 | 0.569 – 0.603 | 0.471 – 0.673 | 3.3 | 13% / 82% | 240,601 | 880.8 | 710.3 – 1,149.8 | 1,196 Sea Griffin Arrow | 192.39 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Magic Bow | 0.479 | 0.469 – 0.496 | 0.389 – 0.556 | 1.7 | 13% / 81% | 191,899 | 702.5 | 566.3 – 917.3 | 1,198 Sea Griffin Arrow | 128.51 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Magic Bow | 0 | 0 – 0.845 | 0 – 1.112 | — | 27% / 79% |  |  | 549 – 910.3 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Magic Bow | 0 | 0 – 0.564 | 0 – 0.741 | — | 16% / 85% |  |  | 566.3 – 939.9 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Magic Bow | 0 | 0 – 0.913 | 0 – 1.201 | — | 24% / 81% |  |  | 413 – 684.8 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Magic Bow | 0.223 | 0.218 – 0.231 | 0.181 – 0.259 | 0.8 | 6% / 8% | 243,572 | 891.6 | 718.6 – 1,164.7 | 1,199 Sea Griffin Arrow | 195.24 | Drowned Abyss |
| Drowned One | 95 | Accurate | Magic Bow | 0.544 | 0.534 – 0.565 | 0.442 – 0.631 | 2.3 | 13% / 82% | 229,769 | 841.1 | 678.1 – 1,098.1 | 1,197 Sea Griffin Arrow | 159.78 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Magic Bow | 0.328 | 0.321 – 0.339 | 0.266 – 0.38 | 1.4 | 8% / 86% | 200,449 | 733.8 | 591.5 – 954.5 | 1,198 Sea Griffin Arrow | 92.37 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Magic Bow | 0.542 | 0.53 – 0.561 | 0.44 – 0.629 | 1.9 | 12% / 82% | 201,063 | 736 | 593.4 – 961 | 1,198 Sea Griffin Arrow | 141.51 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Magic Bow | 0.445 | 0.434 – 0.459 | 0.361 – 0.514 | 0.2 | 11% / 85% | 125,239 | 458.5 | 369.5 – 598 | 1,200 Sea Griffin Arrow | 60.68 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Adamant 2H Crossbow | 0.667 | 0.639 – 0.757 | 0.508 – 2.102 | 428.6 | 91% / 4% | 52 | 0.2 | 0.1 – 0.3 | 563 Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Adamant 2H Crossbow | 0.675 | 0.647 – 0.769 | 0.514 – 2.337 | 434.1 | 91% / 5% | 44 | 0.2 | 0.1 – 0.2 | 558 Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Adamant 2H Crossbow | 0.671 | 0.643 – 0.763 | 0.511 – 2.576 | 431.2 | 91% / 4% | 20 | 0.1 | 0.1 – 0.1 | 560 Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Adamant 2H Crossbow | 1.158 | 1.126 – 1.3 | 0.898 – 2.245 | 372.1 | 88% / 7% | 179 | 0.7 | 0.5 – 0.9 | 621 Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Adamant 2H Crossbow | 1.208 | 1.171 – 1.363 | 0.937 – 2.45 | 388.3 | 88% / 7% | 95 | 0.3 | 0.3 – 0.5 | 604 Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Adamant 2H Crossbow | 1.369 | 1.327 – 1.532 | 1.083 – 2.296 | 352.1 | 87% / 8% | 222 | 0.8 | 0.6 – 1.1 | 641 Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Adamant 2H Crossbow | 1.657 | 1.607 – 1.856 | 1.303 – 2.85 | 355 | 88% / 8% | 128 | 0.5 | 0.4 – 0.7 | 638 Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Adamant 2H Crossbow | 1.335 | 1.291 – 1.499 | 1.064 – 2.267 | 343.2 | 84% / 11% | 730 | 2.7 | 2 – 3.7 | 650 Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Adamant 2H Crossbow | 1.613 | 1.581 – 1.786 | 1.303 – 2.388 | 296.2 | 83% / 11% | 471 | 1.7 | 1.3 – 2.3 | 698 Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Adamant 2H Crossbow | 1.439 | 1.406 – 1.61 | 1.165 – 2.383 | 308.4 | 76% / 17% | 1,120 | 4.1 | 3.2 – 5.6 | 686 Bone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Adamant 2H Crossbow | 1.954 | 1.921 – 2.076 | 1.633 – 2.427 | 157 | 76% / 17% | 1,448 | 5.3 | 4.2 – 6.9 | 840 Bone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Adamant 2H Crossbow | 1.772 | 1.732 – 1.948 | 1.431 – 2.432 | 284.8 | 82% / 13% | 1,065 | 3.9 | 3 – 5.2 | 710 Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Adamant 2H Crossbow | 1.787 | 1.736 – 2.001 | 1.44 – 2.816 | 328.3 | 83% / 14% | 812 | 3 | 2.3 – 4.1 | 665 Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Adamant 2H Crossbow | 2.153 | 2.12 – 2.335 | 1.78 – 3.013 | 213 | 75% / 18% | 2,307 | 8.4 | 6.7 – 11 | 783 Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Adamant 2H Crossbow | 1.681 | 1.658 – 1.821 | 1.388 – 2.386 | 216.1 | 66% / 33% | 8,455 | 30.9 | 24.4 – 40.5 | 780 Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Adamant 2H Crossbow | 1.437 | 1.425 – 1.534 | 1.194 – 1.863 | 131.9 | 46% / 3% | 13,272 | 48.6 | 38.4 – 62.9 | 866 Bone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Adamant 2H Crossbow | 1.996 | 1.966 – 2.138 | 1.667 – 2.549 | 171.1 | 73% / 22% | 4,117 | 15.1 | 11.8 – 19.6 | 826 Bone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Adamant 2H Crossbow | 1.417 | 1.398 – 1.531 | 1.179 – 1.96 | 182.2 | 59% / 26% | 8,615 | 31.5 | 24.9 – 41.1 | 814 Bone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Adamant 2H Crossbow | 2.184 | 2.152 – 2.293 | 1.798 – 2.587 | 93.6 | 64% / 29% | 6,866 | 25.1 | 19.9 – 32.4 | 905 Bone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Adamant 2H Crossbow | 1.704 | 1.689 – 1.815 | 1.418 – 2.122 | 115.3 | 52% / 4% | 21,817 | 79.9 | 63.1 – 103.2 | 882 Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Adamant 2H Crossbow | 2.396 | 2.36 – 2.566 | 2.002 – 3.065 | 171.2 | 73% / 29% | 7,248 | 26.5 | 20.7 – 34.6 | 826 Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Adamant 2H Crossbow | 2.146 | 2.116 – 2.313 | 1.785 – 2.929 | 197.1 | 73% / 29% | 8,675 | 31.8 | 25 – 41.5 | 799 Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Adamant 2H Crossbow | 1.428 | 1.412 – 1.543 | 1.192 – 1.975 | 153 | 51% / 45% | 16,848 | 61.7 | 48.5 – 80.1 | 844 Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Adamant 2H Crossbow | 1.543 | 1.523 – 1.634 | 1.273 – 1.873 | 86.2 | 44% / 54% | 37,529 | 137.4 | 109.1 – 178.2 | 912 Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Adamant 2H Crossbow | 1.179 | 1.169 – 1.25 | 0.982 – 1.428 | 63.2 | 33% / 53% | 27,137 | 99.3 | 79.9 – 128.9 | 936 Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Adamant 2H Crossbow | 2.072 | 2.038 – 2.23 | 1.724 – 2.758 | 190.3 | 68% / 36% | 12,558 | 46 | 36.1 – 60 | 806 Bone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Adamant 2H Crossbow | 1.24 | 1.229 – 1.315 | 1.032 – 1.496 | 63.8 | 39% / 37% | 17,009 | 62.3 | 50.1 – 80.8 | 935 Bone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Adamant 2H Crossbow | 0.652 | 0.726 – 1.87 | 0.589 – 2.425 | 33.6 | 63% / 55% | 16,758 | 61.3 | 46.3 – 78.7 | 966 Bone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Adamant 2H Crossbow | 0.97 | 0.966 – 1.029 | 0.804 – 1.159 | 46.2 | 29% / 43% | 38,578 | 141.2 | 113.4 – 184.8 | 953 Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Adamant 2H Crossbow | 1.7 | 1.678 – 1.795 | 1.407 – 2.046 | 95 | 55% / 39% | 22,573 | 82.6 | 65.5 – 106.5 | 903 Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Adamant 2H Crossbow | 2.27 | 2.236 – 2.378 | 1.873 – 2.693 | 97.3 | 73% / 38% | 24,535 | 89.8 | 71.2 – 115.7 | 901 Bone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Adamant 2H Crossbow | 0.909 | 0.96 – 1.073 | 0.792 – 2.617 | 39 | 63% / 43% | 20,943 | 76.7 | 58.9 – 100 | 960 Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Adamant 2H Crossbow | 1.627 | 1.612 – 1.721 | 1.352 – 1.95 | 65.4 | 46% / 6% | 46,737 | 171.1 | 137.6 – 222.3 | 933 Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Adamant 2H Crossbow | 1.299 | 1.288 – 1.369 | 1.081 – 1.53 | 55.7 | 39% / 45% | 37,849 | 138.6 | 111.4 – 180.4 | 943 Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Adamant 2H Crossbow | 2.262 | 2.237 – 2.389 | 1.878 – 2.762 | 107.7 | 62% / 44% | 19,246 | 70.5 | 55.6 – 90.9 | 890 Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Adamant 2H Crossbow | 1.555 | 1.538 – 1.642 | 1.288 – 1.885 | 76.9 | 45% / 59% | 31,993 | 117.1 | 93.5 – 152.8 | 922 Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Adamant 2H Crossbow | 1.019 | 1.013 – 1.073 | 0.844 – 1.205 | 40.9 | 3% / 45% | 25,518 | 93.4 | 75 – 122.3 | 958 Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Adamant 2H Crossbow | 1.493 | 1.48 – 1.581 | 1.241 – 1.784 | 64 | 42% / 61% | 36,704 | 134.4 | 108.1 – 174.5 | 935 Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Adamant 2H Crossbow | 1.494 | 1.481 – 1.58 | 1.244 – 1.774 | 58.2 | 38% / 52% | 47,593 | 174.2 | 140.1 – 226.4 | 941 Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Adamant 2H Crossbow | 0.988 | 0.975 – 1.03 | 0.807 – 1.148 | 15.5 | 31% / 7% | 53,191 | 194.7 | 157.5 – 255.8 | 984 Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Adamant 2H Crossbow | 1.037 | 1.028 – 1.088 | 0.857 – 1.211 | 25.2 | 27% / 69% | 57,850 | 211.8 | 170.5 – 277 | 974 Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Adamant 2H Crossbow | 1.389 | 1.375 – 1.466 | 1.154 – 1.644 | 63.8 | 43% / 46% | 36,442 | 133.4 | 107.3 – 173.2 | 935 Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Adamant 2H Crossbow | 1.232 | 1.222 – 1.297 | 1.02 – 1.454 | 44 | 33% / 65% | 58,736 | 215 | 172.7 – 281.5 | 955 Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Adamant 2H Crossbow | 0.645 | 0.68 – 0.755 | 0.559 – 1.62 | 33.2 | 41% / 63% | 60,820 | 222.6 | 175.4 – 290.9 | 966 Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Adamant 2H Crossbow | 2.146 | 2.118 – 2.25 | 1.776 – 2.547 | 78.8 | 55% / 53% | 26,985 | 98.8 | 78.8 – 128.9 | 920 Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Adamant 2H Crossbow | 0.266 | 0.294 – 1.749 | 0.237 – 2.257 | 9.5 | 63% / 45% | 23,839 | 87.3 | 67.3 – 112.1 | 990 Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Adamant 2H Crossbow | 0.944 | 0.937 – 0.995 | 0.782 – 1.118 | 31.9 | 26% / 64% | 37,552 | 137.5 | 110.5 – 180.3 | 967 Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Adamant 2H Crossbow | 1.474 | 1.46 – 1.548 | 1.223 – 1.72 | 49.9 | 44% / 47% | 38,450 | 140.8 | 113.1 – 183.7 | 949 Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Adamant 2H Crossbow | 0.555 | 0.583 – 0.644 | 0.481 – 1.338 | 25.5 | 37% / 5% | 54,430 | 199.2 | 159 – 260.4 | 974 Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Adamant 2H Crossbow | 1.104 | 1.096 – 1.163 | 0.914 – 1.296 | 33.8 | 3% / 71% | 66,250 | 242.5 | 194.9 – 318.4 | 966 Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Adamant 2H Crossbow | 0.369 | 0.386 – 0.428 | 0.318 – 0.867 | 12.8 | 24% / 55% | 43,459 | 159.1 | 128.3 – 207.7 | 987 Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Adamant 2H Crossbow | 1.205 | 1.194 – 1.268 | 0.998 – 1.414 | 43 | 36% / 52% | 41,359 | 151.4 | 121.6 – 198.2 | 956 Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Adamant 2H Crossbow | 0.34 | 0.357 – 0.395 | 0.293 – 0.8 | 13.2 | 22% / 56% | 71,725 | 262.6 | 211.7 – 342.8 | 986 Bone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Adamant 2H Crossbow | 0.737 | 0.728 – 0.769 | 0.602 – 0.857 | 14.6 | 22% / 6% | 54,523 | 199.6 | 161.4 – 262 | 985 Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Adamant 2H Crossbow | 0.841 | 0.835 – 0.883 | 0.695 – 0.984 | 24 | 22% / 68% | 68,850 | 252 | 203.1 – 329.8 | 976 Bone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Adamant 2H Crossbow | 0.71 | 0.708 – 0.751 | 0.588 – 0.852 | 32.6 | 19% / 69% | 90,404 | 330.9 | 266 – 434.1 | 967 Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Adamant 2H Crossbow | 0.734 | 0.727 – 0.769 | 0.605 – 0.859 | 20.5 | 22% / 59% | 54,063 | 197.9 | 160 – 259.4 | 979 Bone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Adamant 2H Crossbow | 0.328 | 0.326 – 0.344 | 0.27 – 0.386 | 10.5 | 1% / 54% | 65,246 | 238.8 | 193 – 312.6 | 989 Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Adamant 2H Crossbow | 0.793 | 0.834 – 0.921 | 0.688 – 2.092 | 29.1 | 5% / 59% | 61,342 | 224.6 | 177.6 – 293.2 | 970 Bone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Adamant 2H Crossbow | 0.981 | 0.973 – 1.042 | 0.818 – 1.21 | 63 | 27% / 64% | 75,025 | 274.6 | 220.9 – 356.5 | 936 Bone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Adamant 2H Crossbow | 0.327 | 0.361 – 2.059 | 0.291 – 2.678 | 8.8 | 62% / 59% | 38,836 | 142.2 | 109.9 – 182.7 | 991 Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Adamant 2H Crossbow | 1.035 | 1.026 – 1.087 | 0.854 – 1.209 | 28.3 | 31% / 57% | 67,268 | 246.2 | 198.1 – 322.1 | 971 Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Adamant 2H Crossbow | 0.731 | 0.72 – 0.761 | 0.596 – 0.849 | 12.7 | 19% / 76% | 95,266 | 348.7 | 281.9 – 457.2 | 987 Bone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Adamant 2H Crossbow | 1.225 | 1.214 – 1.284 | 1.009 – 1.433 | 30.9 | 3% / 62% | 44,860 | 164.2 | 132.1 – 215.2 | 968 Bone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Adamant 2H Crossbow | 0.51 | 0.506 – 0.535 | 0.419 – 0.599 | 13.7 | 14% / 7% | 94,324 | 345.3 | 279.1 – 453 | 986 Bone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Adamant 2H Crossbow | 0.478 | 0.498 – 0.554 | 0.411 – 1.175 | 15.7 | 34% / 58% | 69,168 | 253.2 | 203 – 330.4 | 984 Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Adamant 2H Crossbow | 0.781 | 0.771 – 0.815 | 0.638 – 0.911 | 17.6 | 21% / 75% | 90,240 | 330.3 | 267.3 – 433.5 | 982 Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Adamant 2H Crossbow | 0.03 | 0.034 – 1.203 | 0.027 – 1.579 | 0.8 | 44% / 63% | 91,623 | 335.4 | 265.2 – 432.6 | 999 Bone Bolts | 0.02 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Adamant 2H Crossbow | 1.777 | 1.756 – 1.853 | 1.457 – 2.071 | 28.6 | 45% / 63% | 70,971 | 259.8 | 209 – 339.9 | 971 Bone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Adamant 2H Crossbow | 0.576 | 0.568 – 0.601 | 0.47 – 0.67 | 12.1 | 17% / 67% | 67,102 | 245.6 | 198.5 – 321.9 | 988 Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Adamant 2H Crossbow | 0.146 | 0.161 – 1.077 | 0.129 – 1.418 | 3.4 | 35% / 76% | 75,498 | 276.4 | 220.9 – 358.1 | 996 Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Adamant 2H Crossbow | 0.183 | 0.202 – 1.162 | 0.163 – 1.522 | 4.7 | 42% / 62% | 78,301 | 286.6 | 227.4 – 370.6 | 995 Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Adamant 2H Crossbow | 0.65 | 0.717 – 1.712 | 0.581 – 2.229 | 13.3 | 51% / 69% | 88,857 | 325.3 | 257.9 – 421.3 | 986 Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Adamant 2H Crossbow | 0.532 | 0.552 – 0.607 | 0.457 – 1.042 | 11.2 | 29% / 63% | 94,826 | 347.1 | 280.6 – 453.3 | 989 Bone Bolts | 4.15 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Adamant 2H Crossbow | 0.516 | 0.536 – 0.594 | 0.444 – 1.115 | 10.9 | 26% / 67% | 87,924 | 321.9 | 260.1 – 420.3 | 989 Bone Bolts | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Adamant 2H Crossbow | 0.484 | 0.503 – 0.558 | 0.417 – 1.002 | 10.2 | 26% / 75% | 92,311 | 337.9 | 273 – 441.3 | 990 Bone Bolts | 0.81 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Adamant 2H Crossbow | 1.009 | 1.001 – 1.058 | 0.832 – 1.18 | 21.6 | 25% / 67% | 80,623 | 295.1 | 238.4 – 386.6 | 978 Bone Bolts | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Adamant 2H Crossbow | 0.351 | 0.344 – 0.365 | 0.285 – 0.407 | 4.1 | 13% / 73% | 90,219 | 330.3 | 266.4 – 431.9 | 996 Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Adamant 2H Crossbow | 0.421 | 0.416 – 0.44 | 0.345 – 0.491 | 8 | 13% / 7% | 121,130 | 443.4 | 358 – 579.7 | 992 Bone Bolts | 6.95 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Adamant 2H Crossbow | 0.759 | 0.791 – 0.874 | 0.654 – 1.643 | 15.2 | 39% / 67% | 92,367 | 338.1 | 272.6 – 441.6 | 984 Bone Bolts | 0.05 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Adamant 2H Crossbow | 0.785 | 0.776 – 0.821 | 0.645 – 0.919 | 16.8 | 24% / 64% | 100,144 | 366.6 | 296.6 – 481.3 | 983 Bone Bolts | 0.56 | Towering Divide |
| Blue Dragon | 65 | Powerful | Adamant 2H Crossbow | 0.531 | 0.523 – 0.553 | 0.432 – 0.617 | 8 | 15% / 8% | 127,776 | 467.8 | 377.6 – 611.5 | 992 Bone Bolts | 7.16 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Adamant 2H Crossbow | 0.685 | 0.675 – 0.714 | 0.559 – 0.797 | 12.6 | 19% / 79% | 129,361 | 473.6 | 382.7 – 620.8 | 987 Bone Bolts | 10.93 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Adamant 2H Crossbow | 0.008 | 0.009 – 0.755 | 0.007 – 0.999 | 0.1 | 25% / 8% | 126,956 | 464.7 | 373.6 – 604.7 | 1,000 Bone Bolts | 5.26 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Adamant 2H Crossbow | 0.675 | 0.666 – 0.705 | 0.552 – 0.788 | 11.7 | 19% / 79% | 123,573 | 452.4 | 365.6 – 592.6 | 988 Bone Bolts | 5.12 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Adamant 2H Crossbow | 0.605 | 0.596 – 0.631 | 0.493 – 0.703 | 10.7 | 17% / 78% | 129,354 | 473.5 | 382.6 – 619.9 | 989 Bone Bolts | 21.5 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Adamant 2H Crossbow | 0.542 | 0.534 – 0.565 | 0.441 – 0.63 | 8.8 | 17% / 7% | 112,109 | 410.4 | 331.4 – 536.6 | 991 Bone Bolts | 22.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Adamant 2H Crossbow | 1.321 | 1.303 – 1.377 | 1.079 – 1.538 | 21.2 | 34% / 71% | 84,999 | 311.1 | 251.4 – 407.7 | 978 Bone Bolts | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Adamant 2H Crossbow | 0.533 | 0.525 – 0.556 | 0.434 – 0.619 | 8 | 17% / 71% | 138,196 | 505.9 | 408.4 – 661.4 | 992 Bone Bolts | 23.56 | Desert Plains |
| Sea Drake | 70 | Powerful | Adamant 2H Crossbow | 0.35 | 0.343 – 0.363 | 0.284 – 0.406 | 3.7 | 11% / 68% | 123,174 | 450.9 | 363.7 – 589.6 | 996 Bone Bolts | 21.05 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.591 | 0 – 0.782 | — | 22% / 74% |  |  | 326.6 – 540.4 | 0 Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Adamant 2H Crossbow | 0.731 | 0.72 – 0.762 | 0.596 – 0.852 | 11.3 | 23% / 68% | 112,022 | 410.1 | 331.4 – 537.1 | 988 Bone Bolts | 14.05 | Glowing Depths |
| Glowsquid | 72 | Powerful | Adamant 2H Crossbow | 1.249 | 1.232 – 1.302 | 1.021 – 1.45 | 18.2 | 33% / 72% | 94,430 | 345.7 | 279.7 – 453.5 | 981 Bone Bolts | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Adamant 2H Crossbow | 0.467 | 0.46 – 0.486 | 0.38 – 0.542 | 6.5 | 15% / 72% | 126,745 | 464 | 374.4 – 606.8 | 993 Bone Bolts | 19.05 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Adamant 2H Crossbow | 1.208 | 1.188 – 1.259 | 0.987 – 1.402 | 15.8 | 32% / 72% | 96,692 | 354 | 286.3 – 464.9 | 984 Bone Bolts | 0.41 | Glowing Depths |
| Sand Drake | 73 | Powerful | Adamant 2H Crossbow | 0.563 | 0.555 – 0.587 | 0.458 – 0.653 | 8 | 18% / 72% | 160,822 | 588.7 | 475.3 – 769.6 | 992 Bone Bolts | 51.42 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Adamant 2H Crossbow | 1.119 | 1.102 – 1.166 | 0.912 – 1.298 | 11.5 | 31% / 73% | 99,985 | 366 | 295.8 – 479.4 | 988 Bone Bolts | 0.94 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.402 | 0 – 0.527 | — | 19% / 78% |  |  | 308 – 511.5 | 0 Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Adamant 2H Crossbow | 0.589 | 0.581 – 0.615 | 0.479 – 0.685 | 7.7 | 16% / 76% | 124,099 | 454.3 | 366.7 – 593.9 | 992 Bone Bolts | 17.45 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Adamant 2H Crossbow | 0.73 | 0.715 – 0.756 | 0.593 – 0.847 | 2.5 | 24% / 79% | 111,170 | 407 | 328.1 – 531.7 | 997 Bone Bolts | 1.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Adamant 2H Crossbow | 0.374 | 0.368 – 0.39 | 0.304 – 0.434 | 3.7 | 11% / 83% | 159,590 | 584.2 | 471.2 – 762.7 | 996 Bone Bolts | 37.85 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Adamant 2H Crossbow | 0.682 | 0.672 – 0.711 | 0.556 – 0.793 | 11 | 2% / 82% | 161,322 | 590.5 | 477.2 – 771.4 | 989 Bone Bolts | 22.72 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Adamant 2H Crossbow | 0.313 | 0.324 – 0.359 | 0.27 – 0.594 | 4.3 | 15% / 77% | 139,746 | 511.6 | 412.1 – 669.2 | 996 Bone Bolts | 34.98 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Adamant 2H Crossbow | 1.213 | 1.191 – 1.262 | 0.99 – 1.406 | 13.6 | 34% / 77% | 185,749 | 680 | 549.7 – 891.9 | 986 Bone Bolts | 76.84 | Windy Plains |
| Baby Wurm | 79 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.394 | 0 – 0.517 | — | 18% / 77% |  |  | 525.1 – 872.2 | 0 Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Adamant 2H Crossbow | 0.358 | 0.37 – 0.41 | 0.309 – 0.689 | 5.1 | 17% / 76% | 125,625 | 459.9 | 370.6 – 601.6 | 995 Bone Bolts | 19.63 | Dreary Barrens |
| Nightwing | 79 | Powerful | Adamant 2H Crossbow | 0.311 | 0.344 – 0.807 | 0.277 – 1.067 | 4.5 | 28% / 82% | 142,538 | 521.8 | 420.3 – 680.7 | 995 Bone Bolts | 30.59 | Dreary Barrens |
| Vampire | 79 | Powerful | Adamant 2H Crossbow | 0.332 | 0.327 – 0.346 | 0.27 – 0.386 | 4.8 | 11% / 74% | 135,106 | 494.6 | 399 – 647.1 | 995 Bone Bolts | 34.52 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Adamant 2H Crossbow | 0.475 | 0.466 – 0.494 | 0.386 – 0.551 | 4.1 | 14% / 78% | 164,547 | 602.4 | 485.9 – 787.8 | 996 Bone Bolts | 62.15 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Adamant 2H Crossbow | 0.409 | 0.402 – 0.426 | 0.332 – 0.474 | 3.5 | 13% / 83% | 171,532 | 627.9 | 506.4 – 819.8 | 996 Bone Bolts | 75.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Adamant 2H Crossbow | 0.431 | 0.423 – 0.448 | 0.351 – 0.501 | 3.7 | 15% / 88% | 220,374 | 806.7 | 650.6 – 1,051.1 | 996 Bone Bolts | 111.41 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Adamant 2H Crossbow | 0.134 | 0.148 – 0.525 | 0.118 – 0.697 | 1.9 | 18% / 81% | 179,628 | 657.6 | 529 – 858.6 | 998 Bone Bolts | 45.32 | Dreary Barrens |
| Moongazer | 81 | Powerful | Adamant 2H Crossbow | 0.335 | 0.346 – 0.379 | 0.288 – 0.522 | 2.9 | 13% / 79% | 44,028 | 161.2 | 129.8 – 210.6 | 997 Bone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Adamant 2H Crossbow | 0.484 | 0.477 – 0.505 | 0.394 – 0.562 | 5 | 15% / 84% | 210,899 | 772 | 622.8 – 1,007 | 995 Bone Bolts | 83.53 | Windy Plains |
| Elder Vampire | 82 | Powerful | Adamant 2H Crossbow | 0.302 | 0.297 – 0.315 | 0.246 – 0.351 | 3.2 | 1% / 75% | 207,904 | 761.1 | 613.8 – 994.8 | 997 Bone Bolts | 119.35 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.406 | 0 – 0.538 | — | 17% / 78% |  |  | 445.4 – 739.2 | 0 Bone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Adamant 2H Crossbow | 0.27 | 0.264 – 0.279 | 0.219 – 0.313 | 2.5 | 1% / 78% | 188,871 | 691.4 | 557.5 – 903.3 | 998 Bone Bolts | 122.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Adamant 2H Crossbow | 0.001 | 0.001 – 0.364 | 0.001 – 0.464 | 0 | 19% / 79% | 195,020 | 713.9 | 574.5 – 932.8 | 1,000 Bone Bolts | 111.9 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Adamant 2H Crossbow | 0.268 | 0.273 – 0.297 | 0.231 – 0.363 | 1.3 | 12% / 82% | 184,831 | 676.6 | 545.2 – 883.2 | 999 Bone Bolts | 93.78 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Adamant 2H Crossbow | 0.554 | 0.574 – 0.632 | 0.476 – 1.021 | 7.4 | 26% / 77% | 160,382 | 587.1 | 473.6 – 767.6 | 992 Bone Bolts | 67.34 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Adamant 2H Crossbow | 0.651 | 0.641 – 0.678 | 0.53 – 0.756 | 6 | 19% / 79% | 214,426 | 785 | 633.4 – 1,026.7 | 994 Bone Bolts | 117.57 | Windy Plains |
| Black Dragon | 85 | Powerful | Adamant 2H Crossbow | 0.281 | 0.276 – 0.293 | 0.228 – 0.326 | 2.4 | 9% / 85% | 201,558 | 737.8 | 594.9 – 960.5 | 998 Bone Bolts | 124.77 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Adamant 2H Crossbow | 1.109 | 1.088 – 1.152 | 0.903 – 1.285 | 9.3 | 37% / 84% | 238,553 | 873.3 | 705.2 – 1,140.4 | 990 Bone Bolts | 132.97 | Windy Plains |
| Blood Imp | 86 | Powerful | Adamant 2H Crossbow | 0.194 | 0.191 – 0.202 | 0.158 – 0.226 | 1.7 | 7% / 79% | 186,998 | 684.5 | 551.8 – 893.9 | 998 Bone Bolts | 71.22 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Adamant 2H Crossbow | 0.69 | 0.677 – 0.718 | 0.561 – 0.8 | 5.7 | 21% / 8% | 181,796 | 665.5 | 537 – 870.5 | 994 Bone Bolts | 104.25 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Adamant 2H Crossbow | 0.231 | 0.227 – 0.24 | 0.188 – 0.268 | 1.8 | 9% / 79% | 199,052 | 728.7 | 587.4 – 951.5 | 998 Bone Bolts | 139.17 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Adamant 2H Crossbow | 0.294 | 0.288 – 0.304 | 0.238 – 0.341 | 2.2 | 11% / 78% | 209,322 | 766.3 | 617.8 – 1,000.9 | 998 Bone Bolts | 134.31 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Adamant 2H Crossbow | 0.25 | 0.245 – 0.259 | 0.203 – 0.29 | 1.8 | 9% / 86% | 209,646 | 767.5 | 618.7 – 998.6 | 998 Bone Bolts | 138.76 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Adamant 2H Crossbow | 0.275 | 0.269 – 0.285 | 0.223 – 0.319 | 1.8 | 11% / 78% | 214,741 | 786.1 | 633.7 – 1,026.5 | 998 Bone Bolts | 153.94 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Adamant 2H Crossbow | 0.348 | 0.341 – 0.36 | 0.282 – 0.404 | 2.9 | 13% / 76% | 220,280 | 806.4 | 650.2 – 1,053.8 | 997 Bone Bolts | 163.09 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Adamant 2H Crossbow | 0.308 | 0.302 – 0.32 | 0.25 – 0.358 | 2 | 11% / 85% | 224,124 | 820.5 | 661.5 – 1,067.8 | 998 Bone Bolts | 148.43 | Bloodlands |
| Blood Summoner | 90 | Powerful | Adamant 2H Crossbow | 0.611 | 0.599 – 0.634 | 0.496 – 0.708 | 4 | 2% / 81% | 204,082 | 747.1 | 602.6 – 977.1 | 996 Bone Bolts | 124.94 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Adamant 2H Crossbow | 0.237 | 0.233 – 0.246 | 0.193 – 0.275 | 1.9 | 8% / 83% | 212,077 | 776.4 | 625.9 – 1,013.7 | 998 Bone Bolts | 151.74 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Adamant 2H Crossbow | 0.199 | 0.195 – 0.206 | 0.162 – 0.231 | 0.4 | 8% / 88% | 207,936 | 761.2 | 613.4 – 989.5 | 1,000 Bone Bolts | 138.38 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Adamant 2H Crossbow | 0.427 | 0.419 – 0.442 | 0.347 – 0.496 | 3.3 | 14% / 8% | 202,800 | 742.4 | 598.7 – 970.4 | 997 Bone Bolts | 136.43 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Adamant 2H Crossbow | 0.327 | 0.32 – 0.339 | 0.266 – 0.379 | 2.5 | 13% / 77% | 231,124 | 846.1 | 682.2 – 1,105.4 | 997 Bone Bolts | 182.46 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Adamant 2H Crossbow | 0.5 | 0.49 – 0.518 | 0.406 – 0.58 | 1.7 | 17% / 83% | 185,245 | 678.1 | 546.7 – 885.5 | 998 Bone Bolts | 90.66 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Adamant 2H Crossbow | 0.376 | 0.368 – 0.389 | 0.305 – 0.436 | 2.8 | 15% / 77% | 232,919 | 852.6 | 687.5 – 1,114.1 | 997 Bone Bolts | 186.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Adamant 2H Crossbow | 0.299 | 0.295 – 0.312 | 0.243 – 0.348 | 2.6 | 1% / 86% | 293,051 | 1,072.8 | 865 – 1,396.7 | 997 Bone Bolts | 246.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.245 | 0 – 0.322 | — | 13% / 83% |  |  | 541.2 – 899.9 | 0 Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.171 | 0 – 0.225 | — | 8% / 8% |  |  | 580.5 – 964.6 | 0 Bone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Adamant 2H Crossbow | 0.219 | 0.214 – 0.227 | 0.178 – 0.254 | 0.7 | 8% / 86% | 198,653 | 727.2 | 586.1 – 945.5 | 999 Bone Bolts | 123.6 | Storm Valley |
| Storm Elemental | 92 | Powerful | Adamant 2H Crossbow | 0.352 | 0.345 – 0.365 | 0.286 – 0.409 | 2.9 | 11% / 82% | 157,126 | 575.2 | 463.8 – 750.9 | 997 Bone Bolts | 49.81 | Storm Valley |
| Storm Fang | 92 | Powerful | Adamant 2H Crossbow | 0.173 | 0.169 – 0.179 | 0.14 – 0.2 | 1.5 | 6% / 8% | 236,594 | 866.1 | 698.2 – 1,131 | 998 Bone Bolts | 155.17 | Storm Valley |
| Storm Lynx | 92 | Powerful | Adamant 2H Crossbow | 0.242 | 0.238 – 0.251 | 0.197 – 0.281 | 2.2 | 8% / 86% | 223,990 | 820 | 661.1 – 1,067.3 | 998 Bone Bolts | 133.41 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Adamant 2H Crossbow | 0.185 | 0.181 – 0.192 | 0.15 – 0.215 | 1.5 | 6% / 85% | 261,170 | 956.1 | 770.7 – 1,243.8 | 998 Bone Bolts | 221.48 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Adamant 2H Crossbow | 0.204 | 0.2 – 0.211 | 0.166 – 0.237 | 1.7 | 8% / 81% | 211,644 | 774.8 | 624.6 – 1,011.7 | 998 Bone Bolts | 189.1 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Adamant 2H Crossbow | 0.269 | 0.264 – 0.279 | 0.218 – 0.312 | 2.4 | 1% / 79% | 208,464 | 763.1 | 615.3 – 996.9 | 998 Bone Bolts | 127.99 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Adamant 2H Crossbow | 0.003 | 0.003 – 0.425 | 0.003 – 0.563 | 0 | 17% / 85% | 199,851 | 731.6 | 588 – 950.9 | 1,000 Bone Bolts | 145.86 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Adamant 2H Crossbow | 0.002 | 0.002 – 0.59 | 0.001 – 0.777 | 0 | 21% / 8% | 179,800 | 658.2 | 529 – 860 | 1,000 Bone Bolts | 120.92 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Adamant 2H Crossbow | 0.334 | 0.328 – 0.348 | 0.271 – 0.388 | 2.7 | 1% / 82% | 240,744 | 881.3 | 710.6 – 1,150.5 | 997 Bone Bolts | 192.51 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Adamant 2H Crossbow | 0.191 | 0.187 – 0.197 | 0.155 – 0.221 | 1 | 8% / 81% | 192,042 | 703 | 566.6 – 918.2 | 999 Bone Bolts | 128.61 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.367 | 0 – 0.483 | — | 16% / 79% |  |  | 550.1 – 913.1 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.517 | 0 – 0.68 | — | 21% / 85% |  |  | 565.7 – 938.4 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.556 | 0 – 0.729 | — | 21% / 81% |  |  | 413.2 – 685.5 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Adamant 2H Crossbow | 0.246 | 0.241 – 0.255 | 0.2 – 0.286 | 1.3 | 1% / 8% | 243,455 | 891.2 | 718.4 – 1,163.9 | 999 Bone Bolts | 195.15 | Drowned Abyss |
| Drowned One | 95 | Powerful | Adamant 2H Crossbow | 0.548 | 0.537 – 0.567 | 0.445 – 0.635 | 3.4 | 18% / 82% | 229,530 | 840.2 | 677.6 – 1,096.9 | 997 Bone Bolts | 159.62 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Adamant 2H Crossbow | 0.173 | 0.169 – 0.179 | 0.14 – 0.201 | 1 | 6% / 86% | 200,518 | 734 | 591.6 – 954.6 | 999 Bone Bolts | 92.4 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Adamant 2H Crossbow | 0.538 | 0.527 – 0.558 | 0.437 – 0.624 | 2.7 | 18% / 82% | 200,902 | 735.4 | 593 – 960.1 | 997 Bone Bolts | 141.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Adamant 2H Crossbow | 0.256 | 0.25 – 0.264 | 0.207 – 0.296 | 0.2 | 9% / 85% | 125,244 | 458.5 | 369.5 – 598 | 1,000 Bone Bolts | 60.68 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Magic Bow | 0.72 | 0.691 – 0.829 | 0.542 – 1.986 | 462.5 | 91% / 4% | 46 | 0.2 | 0.1 – 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Magic Bow | 0.736 | 0.707 – 0.853 | 0.552 – 2.173 | 473.2 | 9% / 5% | 39 | 0.1 | 0.1 – 0.2 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Magic Bow | 0.732 | 0.703 – 0.847 | 0.549 – 2.419 | 470.4 | 91% / 4% | 18 | 0.1 | 0.1 – 0.1 | 624 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Magic Bow | 1.241 | 1.199 – 1.404 | 0.963 – 2.147 | 398.8 | 88% / 6% | 163 | 0.6 | 0.5 – 0.8 | 712 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Magic Bow | 1.283 | 1.235 – 1.458 | 0.987 – 2.364 | 412.5 | 89% / 7% | 87 | 0.3 | 0.2 – 0.4 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Magic Bow | 1.442 | 1.402 – 1.619 | 1.118 – 2.263 | 370.9 | 88% / 8% | 205 | 0.8 | 0.6 – 1 | 746 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Magic Bow | 1.696 | 1.648 – 1.907 | 1.333 – 2.769 | 363.4 | 87% / 7% | 120 | 0.4 | 0.3 – 0.6 | 755 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Magic Bow | 1.381 | 1.339 – 1.55 | 1.09 – 2.105 | 355 | 79% / 11% | 682 | 2.5 | 1.9 – 3.5 | 766 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Magic Bow | 1.717 | 1.674 – 1.895 | 1.387 – 2.398 | 315.4 | 85% / 11% | 436 | 1.6 | 1.2 – 2.2 | 814 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Magic Bow | 1.566 | 1.517 – 1.757 | 1.257 – 2.417 | 335.6 | 79% / 16% | 1,023 | 3.7 | 2.9 – 5.2 | 790 Sea Griffin Arrow | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Magic Bow | 2.052 | 2.018 – 2.178 | 1.71 – 2.522 | 164.9 | 79% / 16% | 1,365 | 5 | 3.9 – 6.5 | 998 Sea Griffin Arrow | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Magic Bow | 1.675 | 1.637 – 1.835 | 1.358 – 2.312 | 269.2 | 76% / 13% | 1,036 | 3.8 | 2.9 – 5 | 871 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Magic Bow | 1.791 | 1.739 – 1.99 | 1.442 – 2.704 | 328.9 | 79% / 13% | 772 | 2.8 | 2.2 – 3.9 | 798 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Magic Bow | 2.288 | 2.252 – 2.476 | 1.883 – 3.061 | 226.2 | 78% / 17% | 2,157 | 7.9 | 6.2 – 10.4 | 923 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Magic Bow | 1.855 | 1.824 – 2.009 | 1.526 – 2.521 | 238.6 | 72% / 32% | 7,810 | 28.6 | 22.3 – 37.6 | 908 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Long-Range | Magic Bow | 1.721 | 1.692 – 1.837 | 1.438 – 2.161 | 158.1 | 55% / 29% | 12,241 | 44.8 | 35.2 – 58.2 | 1,007 Sea Griffin Arrow | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Magic Bow | 2.099 | 2.061 – 2.241 | 1.747 – 2.597 | 179.9 | 75% / 21% | 3,875 | 14.2 | 11.2 – 18.5 | 980 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Magic Bow | 1.546 | 1.524 – 1.664 | 1.285 – 2.039 | 198.7 | 62% / 25% | 8,029 | 29.4 | 23.2 – 38.4 | 957 Sea Griffin Arrow | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Magic Bow | 2.365 | 2.319 – 2.479 | 1.956 – 2.785 | 101.4 | 68% / 28% | 6,477 | 23.7 | 18.8 – 30.6 | 1,076 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Magic Bow | 1.261 | 1.245 – 1.329 | 1.041 – 1.507 | 85.3 | 35% / 38% | 21,481 | 78.6 | 62.5 – 102.1 | 1,096 Sea Griffin Arrow | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Magic Bow | 2.199 | 2.162 – 2.336 | 1.837 – 2.703 | 157.1 | 63% / 27% | 7,017 | 25.7 | 20.2 – 33.4 | 1,008 Sea Griffin Arrow | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Magic Bow | 2.069 | 2.028 – 2.216 | 1.721 – 2.581 | 190 | 63% / 27% | 8,330 | 30.5 | 24 – 39.8 | 968 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Magic Bow | 1.078 | 1.076 – 1.15 | 0.897 – 1.381 | 115.5 | 35% / 43% | 16,760 | 61.4 | 48.5 – 79.2 | 1,059 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Magic Bow | 1.894 | 1.872 – 2 | 1.571 – 2.283 | 105.9 | 55% / 52% | 35,288 | 129.2 | 102 – 166.6 | 1,070 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Magic Bow | 1.45 | 1.435 – 1.531 | 1.201 – 1.74 | 77.7 | 4% / 51% | 25,660 | 93.9 | 75 – 122.6 | 1,105 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Magic Bow | 1.831 | 1.804 – 1.96 | 1.528 – 2.346 | 168.2 | 56% / 34% | 12,286 | 45 | 35.1 – 58.5 | 994 Sea Griffin Arrow | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Magic Bow | 1.396 | 1.379 – 1.469 | 1.157 – 1.65 | 71.8 | 43% / 35% | 16,044 | 58.7 | 47 – 76.5 | 1,112 Sea Griffin Arrow | 0 | Murkwoods |
| Treant | 36 | Long-Range | Magic Bow | 0.49 | 0.541 – 2.039 | 0.439 – 2.646 | 25.2 | 69% / 53% | 16,291 | 59.6 | 44.5 – 76.3 | 1,169 Sea Griffin Arrow | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Magic Bow | 1.09 | 1.082 – 1.153 | 0.905 – 1.29 | 51.9 | 33% / 4% | 36,486 | 133.6 | 107.3 – 174.1 | 1,136 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Magic Bow | 1.089 | 1.079 – 1.153 | 0.907 – 1.296 | 60.9 | 33% / 37% | 22,308 | 81.7 | 65.7 – 106 | 1,126 Sea Griffin Arrow | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Magic Bow | 2.49 | 2.439 – 2.607 | 2.063 – 2.922 | 106.7 | 79% / 36% | 23,099 | 84.6 | 66.7 – 109.1 | 1,070 Sea Griffin Arrow | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Magic Bow | 0.782 | 0.825 – 0.916 | 0.679 – 2.05 | 33.5 | 48% / 41% | 20,045 | 73.4 | 57.4 – 95.9 | 1,159 Sea Griffin Arrow | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Magic Bow | 1.148 | 1.141 – 1.211 | 0.951 – 1.364 | 46.1 | 31% / 58% | 46,316 | 169.6 | 136.2 – 221.8 | 1,144 Sea Griffin Arrow | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Magic Bow | 0.818 | 0.812 – 0.861 | 0.677 – 0.963 | 35.1 | 24% / 43% | 36,820 | 134.8 | 108.3 – 176.9 | 1,157 Sea Griffin Arrow | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Magic Bow | 1.815 | 1.787 – 1.899 | 1.497 – 2.145 | 86.4 | 46% / 42% | 18,761 | 68.7 | 54.5 – 89.1 | 1,094 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Magic Bow | 1.094 | 1.087 – 1.16 | 0.909 – 1.309 | 54.1 | 3% / 58% | 31,812 | 116.5 | 93.6 – 151.8 | 1,134 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Magic Bow | 1.119 | 1.113 – 1.181 | 0.927 – 1.327 | 45 | 34% / 43% | 24,179 | 88.5 | 71.1 – 115.8 | 1,145 Sea Griffin Arrow | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Magic Bow | 1.045 | 1.039 – 1.103 | 0.865 – 1.239 | 44.8 | 28% / 59% | 36,427 | 133.3 | 107.1 – 174.5 | 1,145 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Magic Bow | 1.768 | 1.746 – 1.859 | 1.465 – 2.085 | 68.9 | 44% / 5% | 45,120 | 165.2 | 132.5 – 214.9 | 1,116 Sea Griffin Arrow | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Magic Bow | 0.655 | 0.644 – 0.682 | 0.533 – 0.759 | 10.3 | 2% / 69% | 52,546 | 192.3 | 155.4 – 251.8 | 1,187 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Magic Bow | 1.345 | 1.327 – 1.396 | 1.103 – 1.562 | 32.6 | 35% / 68% | 56,305 | 206.1 | 165.7 – 270.4 | 1,160 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Magic Bow | 0.895 | 0.887 – 0.942 | 0.741 – 1.055 | 41.1 | 26% / 44% | 35,536 | 130.1 | 104.4 – 170.3 | 1,150 Sea Griffin Arrow | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Magic Bow | 1.56 | 1.545 – 1.634 | 1.298 – 1.832 | 55.7 | 42% / 64% | 56,678 | 207.5 | 166.8 – 270.1 | 1,132 Sea Griffin Arrow | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Magic Bow | 0.485 | 0.509 – 0.566 | 0.42 – 1.12 | 25 | 28% / 61% | 59,768 | 218.8 | 175 – 285.9 | 1,170 Sea Griffin Arrow | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Magic Bow | 1.498 | 1.483 – 1.57 | 1.246 – 1.759 | 55 | 36% / 51% | 26,594 | 97.3 | 78.2 – 126.8 | 1,133 Sea Griffin Arrow | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Magic Bow | 0.07 | 0.077 – 1.272 | 0.062 – 1.669 | 2.5 | 45% / 43% | 22,849 | 83.6 | 65 – 107.4 | 1,197 Sea Griffin Arrow | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Magic Bow | 1.177 | 1.166 – 1.232 | 0.972 – 1.374 | 39.8 | 31% / 62% | 36,317 | 132.9 | 106.7 – 174.1 | 1,151 Sea Griffin Arrow | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Magic Bow | 0.875 | 0.868 – 0.92 | 0.724 – 1.023 | 29.6 | 26% / 44% | 37,386 | 136.9 | 110.1 – 179.2 | 1,164 Sea Griffin Arrow | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Magic Bow | 0.383 | 0.401 – 0.445 | 0.331 – 0.846 | 17.6 | 23% / 47% | 52,360 | 191.7 | 154 – 250.4 | 1,178 Sea Griffin Arrow | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Magic Bow | 0.748 | 0.742 – 0.785 | 0.617 – 0.875 | 22.9 | 19% / 69% | 65,859 | 241.1 | 194.5 – 315.7 | 1,172 Sea Griffin Arrow | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Magic Bow | 0.451 | 0.47 – 0.523 | 0.388 – 0.958 | 15.7 | 26% / 53% | 41,720 | 152.7 | 123.2 – 199.5 | 1,181 Sea Griffin Arrow | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Magic Bow | 0.751 | 0.745 – 0.789 | 0.622 – 0.881 | 26.8 | 22% / 49% | 40,292 | 147.5 | 118.7 – 192.8 | 1,167 Sea Griffin Arrow | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Magic Bow | 0.42 | 0.438 – 0.487 | 0.362 – 0.896 | 16.4 | 25% / 54% | 69,019 | 252.7 | 203.7 – 330.1 | 1,180 Sea Griffin Arrow | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Magic Bow | 0.94 | 0.927 – 0.981 | 0.77 – 1.095 | 18.6 | 28% / 59% | 52,723 | 193 | 156.2 – 253.2 | 1,177 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Magic Bow | 1.027 | 1.018 – 1.078 | 0.847 – 1.201 | 29.3 | 27% / 66% | 67,069 | 245.5 | 197.5 – 321.4 | 1,164 Sea Griffin Arrow | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Magic Bow | 0.463 | 0.461 – 0.49 | 0.383 – 0.554 | 21.3 | 12% / 67% | 89,724 | 328.4 | 265.4 – 430.4 | 1,174 Sea Griffin Arrow | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Magic Bow | 0.815 | 0.808 – 0.854 | 0.672 – 0.952 | 22.8 | 24% / 57% | 52,249 | 191.3 | 154.3 – 250.4 | 1,172 Sea Griffin Arrow | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Magic Bow | 0.179 | 0.177 – 0.187 | 0.146 – 0.209 | 5.8 | 5% / 52% | 63,041 | 230.8 | 186.2 – 301.9 | 1,193 Sea Griffin Arrow | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Magic Bow | 0.581 | 0.608 – 0.674 | 0.502 – 1.406 | 21.4 | 32% / 57% | 59,957 | 219.5 | 175.6 – 286.7 | 1,174 Sea Griffin Arrow | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Magic Bow | 1.211 | 1.197 – 1.279 | 1.002 – 1.463 | 77.8 | 32% / 63% | 72,024 | 263.7 | 210.4 – 344.2 | 1,105 Sea Griffin Arrow | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Magic Bow | 0.107 | 0.118 – 1.668 | 0.095 – 2.163 | 2.9 | 49% / 57% | 37,879 | 138.7 | 107.9 – 178.1 | 1,196 Sea Griffin Arrow | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Magic Bow | 0.65 | 0.642 – 0.679 | 0.534 – 0.759 | 17.8 | 19% / 55% | 65,718 | 240.6 | 194.7 – 315.7 | 1,178 Sea Griffin Arrow | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Magic Bow | 0.951 | 0.936 – 0.992 | 0.777 – 1.104 | 16.5 | 25% / 75% | 93,665 | 342.9 | 277.4 – 450.2 | 1,180 Sea Griffin Arrow | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Magic Bow | 1.455 | 1.441 – 1.522 | 1.2 – 1.692 | 36.7 | 36% / 61% | 43,412 | 158.9 | 127.6 – 208.5 | 1,155 Sea Griffin Arrow | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Magic Bow | 0.636 | 0.628 – 0.665 | 0.522 – 0.744 | 17 | 17% / 69% | 92,354 | 338.1 | 273.5 – 443.8 | 1,179 Sea Griffin Arrow | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Magic Bow | 0.304 | 0.317 – 0.351 | 0.262 – 0.686 | 10 | 19% / 56% | 67,356 | 246.6 | 199.2 – 322 | 1,188 Sea Griffin Arrow | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Magic Bow | 0.987 | 0.977 – 1.034 | 0.814 – 1.153 | 22.3 | 27% / 74% | 88,590 | 324.3 | 261.8 – 424.7 | 1,173 Sea Griffin Arrow | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Magic Bow | 0 | 0 – 0.744 | 0 – 0.981 | — | 26% / 61% |  |  | 248.7 – 409.8 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Magic Bow | 1.15 | 1.135 – 1.201 | 0.941 – 1.34 | 18.5 | 29% / 61% | 69,872 | 255.8 | 207 – 335.5 | 1,177 Sea Griffin Arrow | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Magic Bow | 0.747 | 0.737 – 0.778 | 0.61 – 0.867 | 15.8 | 22% / 66% | 65,468 | 239.7 | 193.8 – 314.8 | 1,181 Sea Griffin Arrow | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Magic Bow | 0.064 | 0.07 – 1.347 | 0.056 – 1.758 | 1.5 | 44% / 75% | 74,688 | 273.4 | 215.6 – 352.6 | 1,198 Sea Griffin Arrow | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Magic Bow | 0.046 | 0.051 – 0.749 | 0.041 – 0.989 | 1.2 | 27% / 6% | 76,446 | 279.8 | 225.1 – 363.5 | 1,199 Sea Griffin Arrow | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Magic Bow | 0.32 | 0.353 – 1.183 | 0.285 – 1.557 | 6.5 | 35% / 68% | 87,790 | 321.4 | 258.1 – 417.9 | 1,192 Sea Griffin Arrow | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Magic Bow | 0.327 | 0.339 – 0.377 | 0.282 – 0.599 | 6.9 | 17% / 61% | 92,788 | 339.7 | 273.9 – 444.2 | 1,192 Sea Griffin Arrow | 4.06 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Magic Bow | 0.677 | 0.704 – 0.773 | 0.583 – 1.337 | 14.3 | 31% / 65% | 85,734 | 313.9 | 253.5 – 409.9 | 1,183 Sea Griffin Arrow | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Magic Bow | 0.35 | 0.363 – 0.402 | 0.302 – 0.671 | 7.4 | 17% / 74% | 91,339 | 334.4 | 269.7 – 437.2 | 1,191 Sea Griffin Arrow | 0.8 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Magic Bow | 1.211 | 1.198 – 1.264 | 0.997 – 1.414 | 26 | 3% / 66% | 78,568 | 287.6 | 231.6 – 376.1 | 1,168 Sea Griffin Arrow | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Magic Bow | 0.392 | 0.385 – 0.406 | 0.319 – 0.455 | 4.6 | 14% / 72% | 88,808 | 325.1 | 262.2 – 425.3 | 1,194 Sea Griffin Arrow | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Magic Bow | 0.477 | 0.47 – 0.497 | 0.388 – 0.553 | 9 | 14% / 68% | 118,799 | 434.9 | 351.2 – 568.7 | 1,189 Sea Griffin Arrow | 6.81 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Magic Bow | 0.534 | 0.555 – 0.61 | 0.459 – 1.074 | 10.7 | 25% / 66% | 90,898 | 332.8 | 268.9 – 434.6 | 1,187 Sea Griffin Arrow | 0.04 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Magic Bow | 0.481 | 0.475 – 0.502 | 0.394 – 0.561 | 10.3 | 15% / 63% | 98,384 | 360.1 | 290.9 – 471.4 | 1,187 Sea Griffin Arrow | 0.55 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Magic Bow | 0.69 | 0.679 – 0.72 | 0.562 – 0.801 | 10.4 | 19% / 79% | 126,260 | 462.2 | 373.4 – 605 | 1,187 Sea Griffin Arrow | 7.07 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Magic Bow | 0.446 | 0.44 – 0.466 | 0.363 – 0.519 | 8.2 | 12% / 78% | 128,598 | 470.8 | 380.1 – 615.4 | 1,190 Sea Griffin Arrow | 10.87 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Magic Bow | 0 | 0 – 0.968 | 0 – 1.275 | — | 32% / 8% |  |  | 350.6 – 577.6 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Magic Bow | 0.444 | 0.438 – 0.463 | 0.361 – 0.516 | 7.7 | 12% / 78% | 122,854 | 449.7 | 363.1 – 588 | 1,191 Sea Griffin Arrow | 5.09 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Magic Bow | 0.783 | 0.771 – 0.816 | 0.639 – 0.908 | 13.8 | 22% / 77% | 127,530 | 466.9 | 377.4 – 612.5 | 1,183 Sea Griffin Arrow | 21.2 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Magic Bow | 0.323 | 0.318 – 0.337 | 0.263 – 0.376 | 5.3 | 1% / 69% | 110,484 | 404.4 | 326.3 – 529.1 | 1,194 Sea Griffin Arrow | 22.36 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Magic Bow | 0.833 | 0.822 – 0.869 | 0.68 – 0.968 | 13.4 | 21% / 7% | 84,224 | 308.3 | 249.2 – 404.4 | 1,184 Sea Griffin Arrow | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Magic Bow | 0.312 | 0.307 – 0.326 | 0.254 – 0.363 | 4.7 | 1% / 7% | 136,299 | 498.9 | 402.5 – 652.8 | 1,194 Sea Griffin Arrow | 23.23 | Desert Plains |
| Sea Drake | 70 | Long-Range | Magic Bow | 0.201 | 0.198 – 0.209 | 0.164 – 0.234 | 2.1 | 7% / 67% | 120,923 | 442.7 | 356.9 – 578.2 | 1,197 Sea Griffin Arrow | 20.67 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Magic Bow | 0 | 0 – 0.754 | 0 – 0.997 | — | 28% / 72% |  |  | 321 – 530.5 | 0 Sea Griffin Arrow | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Magic Bow | 0.416 | 0.41 – 0.434 | 0.339 – 0.483 | 6.5 | 13% / 66% | 110,309 | 403.8 | 325.9 – 528.1 | 1,192 Sea Griffin Arrow | 13.84 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Magic Bow | 0.782 | 0.77 – 0.815 | 0.637 – 0.909 | 11.4 | 2% / 71% | 93,560 | 342.5 | 276.8 – 448.6 | 1,186 Sea Griffin Arrow | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Magic Bow | 0.607 | 0.597 – 0.63 | 0.494 – 0.704 | 8.4 | 19% / 7% | 124,426 | 455.5 | 367.8 – 595.4 | 1,190 Sea Griffin Arrow | 18.7 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Magic Bow | 0.754 | 0.743 – 0.786 | 0.615 – 0.875 | 9.9 | 2% / 71% | 95,772 | 350.6 | 283.2 – 458.7 | 1,188 Sea Griffin Arrow | 0.41 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Magic Bow | 0.311 | 0.306 – 0.324 | 0.253 – 0.361 | 4.4 | 1% / 71% | 158,822 | 581.4 | 469 – 760.6 | 1,195 Sea Griffin Arrow | 50.78 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Magic Bow | 0.701 | 0.689 – 0.728 | 0.57 – 0.813 | 7.2 | 19% / 72% | 98,914 | 362.1 | 292.3 – 473.5 | 1,191 Sea Griffin Arrow | 0.93 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Magic Bow | 0 | 0 – 0.514 | 0 – 0.674 | — | 24% / 77% |  |  | 304.4 – 505.3 | 0 Sea Griffin Arrow | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Magic Bow | 0.721 | 0.71 – 0.751 | 0.587 – 0.836 | 9.4 | 19% / 75% | 122,373 | 448 | 361.8 – 585.9 | 1,189 Sea Griffin Arrow | 17.21 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Magic Bow | 0.43 | 0.421 – 0.445 | 0.349 – 0.499 | 1.5 | 14% / 78% | 110,185 | 403.4 | 325.1 – 526.7 | 1,198 Sea Griffin Arrow | 1.92 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Magic Bow | 0.49 | 0.481 – 0.51 | 0.398 – 0.568 | 4.8 | 15% / 82% | 158,268 | 579.4 | 467.4 – 756.4 | 1,194 Sea Griffin Arrow | 37.53 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Magic Bow | 0.836 | 0.822 – 0.871 | 0.682 – 0.97 | 13.4 | 24% / 81% | 159,622 | 584.3 | 472.3 – 766.4 | 1,184 Sea Griffin Arrow | 22.48 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Magic Bow | 0.412 | 0.426 – 0.47 | 0.354 – 0.726 | 5.7 | 18% / 76% | 137,951 | 505 | 407 – 660.6 | 1,193 Sea Griffin Arrow | 34.53 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Magic Bow | 0.774 | 0.762 – 0.807 | 0.63 – 0.898 | 8.7 | 22% / 76% | 184,530 | 675.5 | 545.4 – 883.1 | 1,189 Sea Griffin Arrow | 76.34 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Magic Bow | 0 | 0 – 0.507 | 0 – 0.664 | — | 23% / 76% |  |  | 518.5 – 861 | 0 Sea Griffin Arrow | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Magic Bow | 0.467 | 0.483 – 0.532 | 0.401 – 0.831 | 6.7 | 21% / 75% | 123,853 | 453.4 | 365.6 – 592.9 | 1,192 Sea Griffin Arrow | 19.35 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Magic Bow | 0.154 | 0.17 – 0.555 | 0.137 – 0.729 | 2.2 | 19% / 81% | 141,699 | 518.7 | 417.4 – 677.2 | 1,197 Sea Griffin Arrow | 30.41 | Dreary Barrens |
| Vampire | 79 | Long-Range | Magic Bow | 0.371 | 0.366 – 0.387 | 0.302 – 0.431 | 5.4 | 12% / 73% | 133,152 | 487.4 | 393.3 – 637.6 | 1,193 Sea Griffin Arrow | 34.02 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Magic Bow | 0.576 | 0.565 – 0.598 | 0.469 – 0.669 | 4.9 | 17% / 78% | 162,672 | 595.5 | 480.4 – 779.1 | 1,194 Sea Griffin Arrow | 61.44 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Magic Bow | 0.263 | 0.258 – 0.274 | 0.213 – 0.305 | 2.2 | 8% / 83% | 170,566 | 624.4 | 503.4 – 815.2 | 1,197 Sea Griffin Arrow | 75.12 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Magic Bow | 0.237 | 0.232 – 0.245 | 0.192 – 0.275 | 2 | 8% / 87% | 219,856 | 804.8 | 648.9 – 1,047.4 | 1,198 Sea Griffin Arrow | 111.15 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Magic Bow | 0.094 | 0.104 – 0.641 | 0.084 – 0.848 | 1.3 | 22% / 8% | 178,205 | 652.4 | 524.7 – 851.5 | 1,198 Sea Griffin Arrow | 44.96 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Magic Bow | 0.432 | 0.445 – 0.481 | 0.372 – 0.637 | 3.7 | 16% / 78% | 43,542 | 159.4 | 128.4 – 208.4 | 1,196 Sea Griffin Arrow | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Magic Bow | 1.273 | 1.252 – 1.325 | 1.039 – 1.476 | 13.1 | 4% / 84% | 207,851 | 760.9 | 615 – 993.4 | 1,184 Sea Griffin Arrow | 82.32 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Magic Bow | 0.339 | 0.332 – 0.352 | 0.275 – 0.393 | 3.6 | 12% / 74% | 205,108 | 750.8 | 605.5 – 981.7 | 1,196 Sea Griffin Arrow | 117.74 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Magic Bow | 0 | 0 – 0.527 | 0 – 0.691 | — | 22% / 77% |  |  | 440 – 729.7 | 0 Sea Griffin Arrow | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Magic Bow | 0.351 | 0.344 – 0.365 | 0.285 – 0.407 | 3.2 | 13% / 77% | 186,665 | 683.3 | 551 – 893.2 | 1,196 Sea Griffin Arrow | 121.45 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Magic Bow | 0 | 0 – 0.223 | 0 – 0.284 | — | 12% / 78% |  |  | 546.6 – 908.7 | 0 Sea Griffin Arrow | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Magic Bow | 0.342 | 0.346 – 0.376 | 0.295 – 0.446 | 1.6 | 14% / 81% | 183,322 | 671.1 | 540.8 – 876.3 | 1,198 Sea Griffin Arrow | 93.02 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Magic Bow | 0.366 | 0.379 – 0.418 | 0.315 – 0.627 | 4.9 | 16% / 76% | 158,904 | 581.7 | 468.7 – 761 | 1,194 Sea Griffin Arrow | 66.72 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Magic Bow | 0.78 | 0.765 – 0.811 | 0.635 – 0.905 | 7.2 | 23% / 79% | 212,081 | 776.4 | 626.6 – 1,015.1 | 1,191 Sea Griffin Arrow | 116.29 | Windy Plains |
| Black Dragon | 85 | Long-Range | Magic Bow | 0.37 | 0.363 – 0.384 | 0.301 – 0.429 | 3.2 | 12% / 85% | 200,258 | 733.1 | 591.2 – 956.7 | 1,196 Sea Griffin Arrow | 123.96 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Magic Bow | 0.355 | 0.348 – 0.368 | 0.288 – 0.411 | 3 | 12% / 84% | 238,621 | 873.5 | 704.4 – 1,140.3 | 1,196 Sea Griffin Arrow | 133.01 | Windy Plains |
| Blood Imp | 86 | Long-Range | Magic Bow | 0.219 | 0.215 – 0.227 | 0.178 – 0.254 | 1.9 | 8% / 78% | 185,047 | 677.4 | 546.1 – 884.6 | 1,198 Sea Griffin Arrow | 70.47 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Magic Bow | 0.408 | 0.4 – 0.424 | 0.331 – 0.473 | 3.4 | 12% / 79% | 180,511 | 660.8 | 532.9 – 863.8 | 1,196 Sea Griffin Arrow | 103.52 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Magic Bow | 0.303 | 0.297 – 0.315 | 0.246 – 0.352 | 2.4 | 12% / 78% | 196,947 | 721 | 581.3 – 941.8 | 1,197 Sea Griffin Arrow | 137.7 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Magic Bow | 0.171 | 0.167 – 0.177 | 0.139 – 0.198 | 1.3 | 6% / 77% | 207,232 | 758.6 | 611.5 – 990.7 | 1,198 Sea Griffin Arrow | 132.97 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Magic Bow | 0.327 | 0.32 – 0.338 | 0.265 – 0.379 | 2.4 | 11% / 85% | 208,416 | 762.9 | 615.1 – 993.2 | 1,197 Sea Griffin Arrow | 137.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Magic Bow | 0.16 | 0.157 – 0.166 | 0.13 – 0.186 | 1.1 | 6% / 78% | 212,633 | 778.4 | 627.4 – 1,016.6 | 1,199 Sea Griffin Arrow | 152.43 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Magic Bow | 0.204 | 0.201 – 0.212 | 0.166 – 0.237 | 1.7 | 8% / 75% | 217,807 | 797.3 | 642.8 – 1,041.2 | 1,198 Sea Griffin Arrow | 161.26 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Magic Bow | 0.196 | 0.192 – 0.204 | 0.159 – 0.228 | 1.3 | 7% / 85% | 223,043 | 816.5 | 658.1 – 1,065.8 | 1,198 Sea Griffin Arrow | 147.72 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Magic Bow | 0.361 | 0.353 – 0.374 | 0.293 – 0.419 | 2.4 | 12% / 8% | 202,657 | 741.9 | 598.1 – 969.1 | 1,197 Sea Griffin Arrow | 124.07 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Magic Bow | 0.295 | 0.289 – 0.306 | 0.239 – 0.342 | 2.3 | 1% / 83% | 210,497 | 770.6 | 621.3 – 1,006 | 1,197 Sea Griffin Arrow | 150.61 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Magic Bow | 0.262 | 0.256 – 0.271 | 0.213 – 0.304 | 0.5 | 1% / 87% | 207,054 | 758 | 610.9 – 985.4 | 1,199 Sea Griffin Arrow | 137.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Magic Bow | 0.518 | 0.508 – 0.536 | 0.421 – 0.601 | 4 | 16% / 79% | 200,697 | 734.7 | 592.6 – 960.8 | 1,195 Sea Griffin Arrow | 135.01 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Magic Bow | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 1.5 | 7% / 76% | 228,606 | 836.9 | 674.6 – 1,092.9 | 1,198 Sea Griffin Arrow | 180.48 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Magic Bow | 0.289 | 0.283 – 0.3 | 0.235 – 0.336 | 1 | 1% / 83% | 184,114 | 674 | 543.2 – 879.8 | 1,199 Sea Griffin Arrow | 90.11 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Magic Bow | 0.207 | 0.203 – 0.215 | 0.168 – 0.241 | 1.5 | 8% / 76% | 230,420 | 843.5 | 680 – 1,101.5 | 1,198 Sea Griffin Arrow | 184.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Magic Bow | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 1.7 | 6% / 85% | 291,790 | 1,068.2 | 861.1 – 1,389.8 | 1,198 Sea Griffin Arrow | 245.3 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Magic Bow | 0 | 0 – 0.317 | 0 – 0.416 | — | 16% / 82% |  |  | 537.2 – 893.2 | 0 Sea Griffin Arrow | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Magic Bow | 0 | 0 – 0.224 | 0 – 0.295 | — | 1% / 8% |  |  | 575.1 – 955.5 | 0 Sea Griffin Arrow | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Magic Bow | 0.288 | 0.282 – 0.298 | 0.234 – 0.334 | 0.9 | 1% / 86% | 197,657 | 723.6 | 583.2 – 940.9 | 1,199 Sea Griffin Arrow | 122.98 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Magic Bow | 0.43 | 0.422 – 0.445 | 0.349 – 0.499 | 3.5 | 13% / 81% | 155,764 | 570.2 | 459.9 – 745.5 | 1,196 Sea Griffin Arrow | 49.38 | Storm Valley |
| Storm Fang | 92 | Long-Range | Magic Bow | 0.192 | 0.189 – 0.2 | 0.156 – 0.223 | 1.7 | 7% / 8% | 234,423 | 858.1 | 691.8 – 1,120.6 | 1,198 Sea Griffin Arrow | 153.75 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Magic Bow | 0.318 | 0.312 – 0.33 | 0.258 – 0.369 | 2.9 | 1% / 86% | 222,740 | 815.4 | 657.5 – 1,061.8 | 1,196 Sea Griffin Arrow | 132.67 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Magic Bow | 0.232 | 0.227 – 0.24 | 0.188 – 0.269 | 1.9 | 8% / 85% | 259,625 | 950.4 | 766.2 – 1,240.3 | 1,198 Sea Griffin Arrow | 220.17 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Magic Bow | 0.267 | 0.261 – 0.276 | 0.216 – 0.309 | 2.2 | 1% / 8% | 209,696 | 767.6 | 618.9 – 1,002.7 | 1,197 Sea Griffin Arrow | 187.36 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Magic Bow | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 1.4 | 6% / 79% | 206,621 | 756.4 | 609.7 – 987.8 | 1,198 Sea Griffin Arrow | 126.86 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Magic Bow | 0 | 0 – 0.547 | 0 – 0.719 | — | 21% / 85% |  |  | 560.1 – 928.8 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Magic Bow | 0 | 0 – 0.696 | 0 – 0.915 | — | 25% / 8% |  |  | 501.5 – 831 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Magic Bow | 0.41 | 0.402 – 0.426 | 0.333 – 0.475 | 3.3 | 13% / 82% | 238,742 | 874 | 704.8 – 1,141.7 | 1,196 Sea Griffin Arrow | 190.91 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Magic Bow | 0.25 | 0.245 – 0.259 | 0.203 – 0.29 | 1.3 | 1% / 8% | 190,291 | 696.6 | 561.5 – 909.8 | 1,198 Sea Griffin Arrow | 127.44 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Magic Bow | 0 | 0 – 0.466 | 0 – 0.614 | — | 21% / 79% |  |  | 544.2 – 902.9 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Magic Bow | 0 | 0 – 0.348 | 0 – 0.457 | — | 14% / 84% |  |  | 563.2 – 935 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Magic Bow | 0 | 0 – 0.651 | 0 – 0.857 | — | 24% / 8% |  |  | 409.3 – 678.7 | 0 Sea Griffin Arrow | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Magic Bow | 0.143 | 0.14 – 0.148 | 0.116 – 0.166 | 0.7 | 6% / 79% | 241,285 | 883.3 | 711.9 – 1,153.8 | 1,199 Sea Griffin Arrow | 193.41 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Magic Bow | 0.319 | 0.313 – 0.332 | 0.259 – 0.37 | 1.9 | 1% / 81% | 228,073 | 834.9 | 673.1 – 1,090.3 | 1,198 Sea Griffin Arrow | 158.6 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Magic Bow | 0.216 | 0.211 – 0.223 | 0.175 – 0.25 | 1.3 | 8% / 85% | 199,398 | 729.9 | 588.4 – 949.5 | 1,198 Sea Griffin Arrow | 91.89 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Magic Bow | 0.317 | 0.31 – 0.328 | 0.257 – 0.368 | 1.6 | 1% / 82% | 199,598 | 730.7 | 589 – 954 | 1,198 Sea Griffin Arrow | 140.48 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Magic Bow | 0.314 | 0.306 – 0.324 | 0.254 – 0.363 | 0.2 | 11% / 84% | 124,499 | 455.8 | 367.3 – 594.9 | 1,200 Sea Griffin Arrow | 60.32 | Kraken's Domain (dungeon) |

### Mốc 60

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Hard Oak Bow | 1.049 | 1.008 – 1.215 | 0.786 – 3.394 | 472.2 | 92% / 3% | 37 | 0.1 | 0.1 – 0.2 | 622 Rune Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Hard Oak Bow | 1.063 | 1.023 – 1.233 | 0.795 – 3.738 | 478.4 | 91% / 4% | 31 | 0.1 | 0.1 – 0.1 | 615 Rune Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Hard Oak Bow | 1.079 | 1.04 – 1.254 | 0.804 – 4.067 | 485.6 | 92% / 3% | 14 | 0 | 0 – 0.1 | 606 Rune Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Hard Oak Bow | 1.903 | 1.825 – 2.159 | 1.45 – 3.59 | 428.1 | 9% / 5% | 126 | 0.4 | 0.3 – 0.5 | 676 Rune Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Hard Oak Bow | 1.931 | 1.849 – 2.199 | 1.471 – 3.967 | 434.5 | 9% / 5% | 66 | 0.2 | 0.2 – 0.3 | 668 Rune Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Hard Oak Bow | 2.207 | 2.131 – 2.491 | 1.714 – 3.762 | 397.3 | 9% / 6% | 160 | 0.5 | 0.4 – 0.7 | 714 Rune Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Hard Oak Bow | 2.702 | 2.606 – 3.064 | 2.089 – 4.517 | 405.4 | 89% / 6% | 88 | 0.3 | 0.2 – 0.4 | 704 Rune Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Hard Oak Bow | 2.121 | 2.066 – 2.407 | 1.644 – 3.605 | 381.8 | 83% / 9% | 490 | 1.5 | 1.1 – 2.1 | 733 Rune Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Hard Oak Bow | 2.723 | 2.638 – 3.037 | 2.152 – 4.034 | 350.1 | 88% / 9% | 323 | 1 | 0.8 – 1.4 | 772 Rune Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Hard Oak Bow | 2.51 | 2.443 – 2.848 | 1.95 – 4.073 | 376.5 | 83% / 13% | 663 | 2 | 1.6 – 2.9 | 740 Rune Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Hard Oak Bow | 3.698 | 3.619 – 3.926 | 3.064 – 4.515 | 208 | 85% / 13% | 976 | 3 | 2.4 – 4 | 946 Rune Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Hard Oak Bow | 2.776 | 2.709 – 3.072 | 2.245 – 3.978 | 312.4 | 81% / 1% | 723 | 2.2 | 1.7 – 3 | 818 Rune Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Hard Oak Bow | 2.86 | 2.779 – 3.237 | 2.24 – 4.591 | 367.7 | 84% / 11% | 460 | 1.4 | 1.1 – 2 | 750 Rune Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Hard Oak Bow | 3.795 | 3.708 – 4.147 | 3.085 – 5.242 | 262.7 | 81% / 14% | 1,391 | 4.3 | 3.4 – 5.7 | 879 Rune Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Hard Oak Bow | 3.096 | 3.022 – 3.396 | 2.506 – 4.225 | 278.7 | 74% / 26% | 5,367 | 16.6 | 12.9 – 22 | 859 Rune Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Hard Oak Bow | 3.172 | 3.124 – 3.416 | 2.631 – 4.19 | 203.9 | 66% / 23% | 8,306 | 25.7 | 20.3 – 33.6 | 951 Rune Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Hard Oak Bow | 3.65 | 3.592 – 3.922 | 3.01 – 4.625 | 219 | 83% / 17% | 2,788 | 8.6 | 6.8 – 11.3 | 932 Rune Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Hard Oak Bow | 2.849 | 2.792 – 3.107 | 2.322 – 3.925 | 256.4 | 75% / 2% | 5,625 | 17.4 | 13.6 – 23 | 886 Rune Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Hard Oak Bow | 4.282 | 4.218 – 4.509 | 3.546 – 5.12 | 128.5 | 74% / 22% | 4,342 | 13.4 | 10.6 – 17.4 | 1,043 Rune Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Hard Oak Bow | 2.854 | 2.821 – 3.038 | 2.372 – 3.574 | 135.2 | 52% / 3% | 14,640 | 45.4 | 35.9 – 58.8 | 1,035 Rune Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Hard Oak Bow | 4.03 | 3.969 – 4.322 | 3.345 – 5.112 | 201.5 | 73% / 21% | 4,566 | 14.2 | 11.2 – 18.5 | 954 Rune Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Hard Oak Bow | 3.662 | 3.599 – 3.96 | 3.013 – 4.85 | 235.4 | 73% / 21% | 5,401 | 16.7 | 13.1 – 22 | 912 Rune Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Hard Oak Bow | 2.381 | 2.354 – 2.57 | 1.983 – 3.312 | 178.6 | 51% / 34% | 11,309 | 35 | 27.6 – 45.7 | 982 Rune Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Hard Oak Bow | 3.273 | 3.232 – 3.474 | 2.724 – 4.022 | 128.1 | 58% / 42% | 25,698 | 79.6 | 63 – 103 | 1,043 Rune Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Hard Oak Bow | 3.193 | 3.154 – 3.384 | 2.652 – 3.855 | 119.7 | 55% / 41% | 18,112 | 56.1 | 44.4 – 72.5 | 1,054 Rune Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Hard Oak Bow | 3.442 | 3.391 – 3.722 | 2.834 – 4.594 | 221.2 | 69% / 27% | 8,066 | 25 | 19.7 – 32.8 | 929 Rune Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Hard Oak Bow | 3.35 | 3.305 – 3.547 | 2.782 – 4.045 | 120.6 | 64% / 29% | 11,592 | 35.9 | 28.4 – 46.4 | 1,052 Rune Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Hard Oak Bow | 1.311 | 1.447 – 3.424 | 1.175 – 4.544 | 47.2 | 72% / 44% | 12,017 | 37.2 | 27.7 – 47.6 | 1,142 Rune Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Hard Oak Bow | 2.98 | 2.935 – 3.137 | 2.463 – 3.554 | 99.3 | 55% / 33% | 26,449 | 82 | 65 – 105.6 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Hard Oak Bow | 2.432 | 2.4 – 2.567 | 2.012 – 2.926 | 95.2 | 45% / 3% | 16,334 | 50.6 | 40.1 – 65.2 | 1,084 Rune Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Hard Oak Bow | 4.274 | 4.208 – 4.5 | 3.538 – 5.09 | 128.2 | 82% / 29% | 17,137 | 53.1 | 42 – 68.7 | 1,043 Rune Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Hard Oak Bow | 1.559 | 1.644 – 1.84 | 1.363 – 4.451 | 46.8 | 64% / 32% | 14,066 | 43.6 | 33.3 – 56.8 | 1,143 Rune Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Hard Oak Bow | 2.866 | 2.827 – 3.001 | 2.37 – 3.384 | 80.6 | 46% / 49% | 34,666 | 107.4 | 85.6 – 140 | 1,101 Rune Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Hard Oak Bow | 1.917 | 1.903 – 2.032 | 1.596 – 2.292 | 57.5 | 34% / 35% | 27,162 | 84.2 | 67.7 – 109.5 | 1,130 Rune Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Hard Oak Bow | 3.871 | 3.823 – 4.108 | 3.219 – 4.712 | 129.1 | 62% / 32% | 12,698 | 39.4 | 31.1 – 50.9 | 1,042 Rune Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Hard Oak Bow | 2.709 | 2.672 – 2.862 | 2.241 – 3.259 | 93.8 | 45% / 48% | 23,515 | 72.9 | 57.8 – 94 | 1,085 Rune Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Hard Oak Bow | 3.028 | 2.984 – 3.182 | 2.498 – 3.612 | 85.2 | 56% / 35% | 17,740 | 55 | 43.7 – 71.4 | 1,096 Rune Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Hard Oak Bow | 2.558 | 2.531 – 2.695 | 2.119 – 3.062 | 76.8 | 42% / 5% | 27,626 | 85.6 | 68.4 – 111.7 | 1,106 Rune Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Hard Oak Bow | 3.672 | 3.616 – 3.85 | 3.035 – 4.371 | 100.2 | 56% / 4% | 31,538 | 97.7 | 77.5 – 126 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Hard Oak Bow | 1.745 | 1.72 – 1.819 | 1.426 – 2.03 | 19.1 | 3% / 63% | 43,810 | 135.8 | 109.9 – 178.1 | 1,177 Rune Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Hard Oak Bow | 2.467 | 2.445 – 2.596 | 2.043 – 2.894 | 41.9 | 38% / 61% | 46,880 | 145.3 | 116.6 – 190.1 | 1,149 Rune Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Hard Oak Bow | 2.093 | 2.072 – 2.211 | 1.736 – 2.487 | 67.3 | 37% / 35% | 26,166 | 81.1 | 65.1 – 105.4 | 1,118 Rune Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Hard Oak Bow | 2.893 | 2.857 – 3.042 | 2.398 – 3.413 | 72.3 | 46% / 56% | 45,802 | 141.9 | 113.7 – 184.9 | 1,112 Rune Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Hard Oak Bow | 1.091 | 1.157 – 1.307 | 0.951 – 2.742 | 39.3 | 42% / 52% | 46,971 | 145.6 | 113.6 – 190.4 | 1,152 Rune Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Hard Oak Bow | 3.593 | 3.541 – 3.775 | 2.959 – 4.281 | 92.4 | 54% / 4% | 18,299 | 56.7 | 44.9 – 73.2 | 1,087 Rune Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Hard Oak Bow | 0.441 | 0.486 – 2.739 | 0.393 – 3.541 | 11 | 57% / 35% | 17,288 | 53.6 | 41 – 68.7 | 1,186 Rune Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Hard Oak Bow | 2.731 | 2.7 – 2.859 | 2.268 – 3.191 | 64.7 | 43% / 54% | 28,581 | 88.6 | 71.2 – 115 | 1,121 Rune Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Hard Oak Bow | 1.991 | 1.977 – 2.099 | 1.649 – 2.364 | 47.1 | 35% / 36% | 28,019 | 86.8 | 69.7 – 113.6 | 1,142 Rune Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Hard Oak Bow | 0.838 | 0.88 – 0.972 | 0.726 – 2.033 | 26.9 | 33% / 38% | 39,347 | 121.9 | 97.1 – 159.4 | 1,167 Rune Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Hard Oak Bow | 1.929 | 1.909 – 2.018 | 1.592 – 2.244 | 41.3 | 29% / 63% | 54,698 | 169.5 | 136.1 – 221.9 | 1,149 Rune Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Hard Oak Bow | 1.199 | 1.25 – 1.385 | 1.039 – 2.784 | 29.2 | 45% / 43% | 32,086 | 99.4 | 79.2 – 129.8 | 1,164 Rune Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Hard Oak Bow | 1.81 | 1.796 – 1.907 | 1.499 – 2.136 | 45.3 | 32% / 4% | 30,080 | 93.2 | 74.9 – 122 | 1,145 Rune Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Hard Oak Bow | 1.12 | 1.175 – 1.298 | 0.972 – 2.611 | 30.6 | 43% / 45% | 53,593 | 166.1 | 132.1 – 216.9 | 1,163 Rune Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Hard Oak Bow | 2.773 | 2.741 – 2.888 | 2.282 – 3.219 | 38.4 | 48% / 5% | 42,280 | 131 | 105.2 – 171.7 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Hard Oak Bow | 2.425 | 2.402 – 2.547 | 2.01 – 2.844 | 48.5 | 38% / 59% | 54,830 | 169.9 | 136.5 – 222 | 1,141 Rune Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Hard Oak Bow | 1.184 | 1.179 – 1.255 | 0.983 – 1.418 | 38 | 19% / 6% | 73,807 | 228.7 | 183.6 – 299.8 | 1,154 Rune Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Hard Oak Bow | 2.39 | 2.367 – 2.506 | 1.98 – 2.786 | 46.8 | 41% / 48% | 40,918 | 126.8 | 101.8 – 165.9 | 1,143 Rune Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Hard Oak Bow | 0.414 | 0.412 – 0.434 | 0.341 – 0.488 | 9.3 | 7% / 42% | 48,554 | 150.5 | 121.5 – 196.8 | 1,189 Rune Arrows | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Hard Oak Bow | 1.327 | 1.401 – 1.555 | 1.152 – 3.517 | 34.1 | 49% / 47% | 44,708 | 138.5 | 108 – 181 | 1,158 Rune Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Hard Oak Bow | 2.543 | 2.517 – 2.69 | 2.115 – 3.121 | 114.4 | 42% / 54% | 55,175 | 171 | 135.1 – 220.8 | 1,060 Rune Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Hard Oak Bow | 0.63 | 0.696 – 3.613 | 0.563 – 4.674 | 11.8 | 63% / 47% | 28,375 | 87.9 | 67.5 – 112.9 | 1,186 Rune Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Hard Oak Bow | 1.578 | 1.564 – 1.655 | 1.3 – 1.846 | 30.2 | 27% / 45% | 50,759 | 157.3 | 126.5 – 206 | 1,163 Rune Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Hard Oak Bow | 1.765 | 1.747 – 1.848 | 1.455 – 2.063 | 21.5 | 27% / 7% | 81,813 | 253.5 | 204.8 – 332.1 | 1,174 Rune Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Hard Oak Bow | 3.139 | 3.108 – 3.295 | 2.61 – 3.695 | 55.4 | 46% / 52% | 33,589 | 104.1 | 83.7 – 135.5 | 1,132 Rune Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Hard Oak Bow | 1.527 | 1.514 – 1.603 | 1.259 – 1.785 | 28.6 | 24% / 63% | 77,749 | 240.9 | 193.8 – 315.2 | 1,165 Rune Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Hard Oak Bow | 0.642 | 0.67 – 0.745 | 0.553 – 1.603 | 14.8 | 26% / 47% | 53,372 | 165.4 | 132.8 – 215.8 | 1,182 Rune Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Hard Oak Bow | 1.891 | 1.871 – 1.979 | 1.558 – 2.203 | 29.9 | 3% / 69% | 77,090 | 238.9 | 192.2 – 312.8 | 1,164 Rune Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Hard Oak Bow | 0.056 | 0.062 – 1.714 | 0.05 – 2.247 | 1 | 35% / 53% | 73,762 | 228.6 | 180.7 – 294.9 | 1,199 Rune Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Hard Oak Bow | 3.039 | 3.001 – 3.156 | 2.493 – 3.533 | 34.2 | 44% / 52% | 53,988 | 167.3 | 134.4 – 219.7 | 1,158 Rune Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Hard Oak Bow | 2.204 | 2.178 – 2.296 | 1.814 – 2.564 | 32.5 | 38% / 59% | 55,384 | 171.6 | 137.9 – 225.1 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Hard Oak Bow | 0.388 | 0.428 – 2.584 | 0.345 – 3.385 | 6.3 | 49% / 7% | 65,549 | 203.1 | 158.9 – 261.4 | 1,192 Rune Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Hard Oak Bow | 0.31 | 0.343 – 1.828 | 0.276 – 2.403 | 5.6 | 38% / 51% | 62,161 | 192.6 | 152.1 – 248.7 | 1,193 Rune Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Hard Oak Bow | 1.185 | 1.31 – 3.002 | 1.062 – 3.897 | 16.9 | 52% / 6% | 71,837 | 222.6 | 175.2 – 286.9 | 1,179 Rune Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Hard Oak Bow | 0.713 | 0.741 – 0.821 | 0.613 – 1.419 | 10.5 | 23% / 53% | 76,622 | 237.4 | 191.8 – 310.1 | 1,187 Rune Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Hard Oak Bow | 1.366 | 1.424 – 1.572 | 1.179 – 2.939 | 20.1 | 4% / 57% | 69,792 | 216.3 | 173.3 – 282.6 | 1,175 Rune Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Hard Oak Bow | 0.834 | 0.867 – 0.96 | 0.717 – 1.738 | 12.3 | 25% / 68% | 79,424 | 246.1 | 198.9 – 321.4 | 1,185 Rune Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Hard Oak Bow | 2.741 | 2.709 – 2.853 | 2.254 – 3.181 | 41.1 | 39% / 58% | 63,542 | 196.9 | 158.1 – 257.8 | 1,150 Rune Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Hard Oak Bow | 1.241 | 1.221 – 1.293 | 1.011 – 1.44 | 10.2 | 25% / 66% | 78,092 | 242 | 195.5 – 316.7 | 1,188 Rune Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Hard Oak Bow | 1.462 | 1.442 – 1.524 | 1.194 – 1.701 | 19.4 | 25% / 62% | 102,290 | 317 | 256.6 – 415.7 | 1,176 Rune Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Hard Oak Bow | 1.27 | 1.326 – 1.462 | 1.095 – 2.772 | 17.9 | 38% / 58% | 73,974 | 229.2 | 184.1 – 299.5 | 1,178 Rune Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Hard Oak Bow | 1.198 | 1.182 – 1.252 | 0.985 – 1.399 | 18 | 21% / 55% | 81,456 | 252.4 | 204.3 – 331.2 | 1,178 Rune Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Hard Oak Bow | 1.316 | 1.299 – 1.373 | 1.075 – 1.532 | 13.9 | 21% / 75% | 113,299 | 351.1 | 283.8 – 460.7 | 1,183 Rune Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Hard Oak Bow | 1.176 | 1.161 – 1.226 | 0.963 – 1.373 | 15.1 | 18% / 73% | 113,848 | 352.8 | 285.3 – 463.3 | 1,182 Rune Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Hard Oak Bow | 0.032 | 0.036 – 1.838 | 0.029 – 2.42 | 0.4 | 35% / 76% | 113,602 | 352 | 281.1 – 455.4 | 1,200 Rune Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Hard Oak Bow | 1.182 | 1.166 – 1.232 | 0.965 – 1.373 | 14.4 | 18% / 74% | 109,164 | 338.3 | 273.5 – 444 | 1,182 Rune Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Hard Oak Bow | 1.48 | 1.46 – 1.547 | 1.217 – 1.728 | 18.2 | 24% / 73% | 113,470 | 351.6 | 284.6 – 461.3 | 1,178 Rune Arrows | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Hard Oak Bow | 0.819 | 0.807 – 0.854 | 0.667 – 0.952 | 9.3 | 14% / 62% | 95,318 | 295.4 | 238.5 – 386.3 | 1,189 Rune Arrows | 0.98 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Hard Oak Bow | 2.237 | 2.211 – 2.332 | 1.835 – 2.61 | 25.2 | 33% / 63% | 70,051 | 217.1 | 174.8 – 283.9 | 1,169 Rune Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Hard Oak Bow | 0.795 | 0.784 – 0.829 | 0.647 – 0.925 | 8.3 | 14% / 63% | 118,480 | 367.1 | 296.4 – 479.9 | 1,190 Rune Arrows | 0.39 | Desert Plains |
| Sea Drake | 70 | Accurate | Hard Oak Bow | 0.513 | 0.505 – 0.535 | 0.417 – 0.596 | 3.8 | 1% / 6% | 103,625 | 321.1 | 259 – 419.9 | 1,195 Rune Arrows | 0.34 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Hard Oak Bow | 0 | 0 – 2.177 | 0 – 2.866 | — | 47% / 68% |  |  | 239.9 – 393.9 | 0 Rune Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Hard Oak Bow | 0.998 | 0.983 – 1.041 | 0.813 – 1.16 | 10.8 | 18% / 6% | 94,434 | 292.6 | 236.5 – 383.1 | 1,187 Rune Arrows | 0.01 | Glowing Depths |
| Glowsquid | 72 | Accurate | Hard Oak Bow | 2.122 | 2.093 – 2.21 | 1.733 – 2.466 | 21.7 | 32% / 64% | 78,537 | 243.4 | 196.6 – 318.8 | 1,173 Rune Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Hard Oak Bow | 1.834 | 1.805 – 1.911 | 1.499 – 2.128 | 17.8 | 33% / 65% | 109,142 | 338.2 | 273.7 – 443.8 | 1,178 Rune Arrows | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Hard Oak Bow | 2.046 | 2.016 – 2.133 | 1.672 – 2.376 | 18.8 | 31% / 65% | 80,910 | 250.7 | 202.9 – 328.9 | 1,177 Rune Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Accurate | Hard Oak Bow | 0.749 | 0.739 – 0.782 | 0.61 – 0.872 | 7.4 | 14% / 65% | 139,550 | 432.4 | 349.1 – 565.4 | 1,191 Rune Arrows | 10.26 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Hard Oak Bow | 1.926 | 1.893 – 2.004 | 1.572 – 2.233 | 13.9 | 3% / 66% | 84,094 | 260.6 | 210.7 – 341.9 | 1,183 Rune Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Hard Oak Bow | 0 | 0 – 1.591 | 0 – 2.085 | — | 41% / 73% |  |  | 233.6 – 387.1 | 0 Rune Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Hard Oak Bow | 1.659 | 1.636 – 1.729 | 1.354 – 1.927 | 15.1 | 25% / 7% | 106,593 | 330.3 | 267.1 – 433.7 | 1,182 Rune Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Hard Oak Bow | 1.234 | 1.21 – 1.278 | 1.003 – 1.432 | 3 | 22% / 74% | 97,441 | 301.9 | 243.5 – 394.6 | 1,196 Rune Arrows | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Hard Oak Bow | 0.953 | 0.936 – 0.991 | 0.775 – 1.105 | 6.6 | 16% / 79% | 144,780 | 448.6 | 362.1 – 586.7 | 1,192 Rune Arrows | 2.99 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Hard Oak Bow | 2.017 | 1.989 – 2.099 | 1.647 – 2.342 | 22.7 | 33% / 78% | 143,988 | 446.2 | 360.1 – 584.3 | 1,172 Rune Arrows | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Hard Oak Bow | 0.863 | 0.895 – 0.985 | 0.744 – 1.662 | 8.3 | 23% / 72% | 121,253 | 375.8 | 303.2 – 491.2 | 1,190 Rune Arrows | 2.71 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Hard Oak Bow | 2.103 | 2.066 – 2.189 | 1.718 – 2.439 | 16.5 | 33% / 71% | 160,640 | 497.8 | 402.7 – 653.6 | 1,180 Rune Arrows | 20.17 | Windy Plains |
| Baby Wurm | 79 | Accurate | Hard Oak Bow | 0 | 0 – 1.554 | 0 – 2.035 | — | 39% / 72% |  |  | 397.5 – 658.8 | 0 Rune Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Hard Oak Bow | 0.973 | 1.01 – 1.113 | 0.837 – 1.898 | 9.7 | 27% / 7% | 108,309 | 335.6 | 271.1 – 438.5 | 1,188 Rune Arrows | 0.06 | Dreary Barrens |
| Nightwing | 79 | Accurate | Hard Oak Bow | 0.6 | 0.663 – 1.441 | 0.534 – 1.906 | 6.1 | 29% / 77% | 128,408 | 397.9 | 320.8 – 519.3 | 1,193 Rune Arrows | 1.56 | Dreary Barrens |
| Vampire | 79 | Accurate | Hard Oak Bow | 1.166 | 1.146 – 1.214 | 0.951 – 1.353 | 11.9 | 21% / 68% | 118,582 | 367.5 | 296.9 – 481.5 | 1,185 Rune Arrows | 4.3 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Hard Oak Bow | 1.345 | 1.324 – 1.4 | 1.095 – 1.561 | 8.1 | 22% / 73% | 143,993 | 446.2 | 360.2 – 583.3 | 1,190 Rune Arrows | 14.7 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Hard Oak Bow | 0.721 | 0.709 – 0.751 | 0.586 – 0.837 | 4.3 | 13% / 8% | 156,040 | 483.6 | 390 – 632.5 | 1,195 Rune Arrows | 24.16 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Hard Oak Bow | 0.579 | 0.57 – 0.604 | 0.471 – 0.672 | 3.5 | 12% / 86% | 206,846 | 641 | 516.9 – 835 | 1,196 Rune Arrows | 43.19 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Hard Oak Bow | 0.439 | 0.486 – 1.563 | 0.39 – 2.066 | 4.3 | 31% / 77% | 161,603 | 500.8 | 403.4 – 652.9 | 1,195 Rune Arrows | 4.97 | Dreary Barrens |
| Moongazer | 81 | Accurate | Hard Oak Bow | 0.94 | 0.971 – 1.065 | 0.808 – 1.483 | 5.6 | 21% / 74% | 41,012 | 127.1 | 102.4 – 166.2 | 1,193 Rune Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Hard Oak Bow | 1.239 | 1.218 – 1.287 | 1.009 – 1.436 | 8.9 | 22% / 81% | 192,700 | 597.1 | 482.2 – 780.8 | 1,189 Rune Arrows | 24.11 | Windy Plains |
| Elder Vampire | 82 | Accurate | Hard Oak Bow | 1.066 | 1.049 – 1.109 | 0.868 – 1.237 | 8 | 2% / 7% | 183,972 | 570.1 | 460.2 – 745.3 | 1,190 Rune Arrows | 47.72 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Hard Oak Bow | 0 | 0 – 1.601 | 0 – 2.088 | — | 37% / 73% |  |  | 337.9 – 558.7 | 0 Rune Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Hard Oak Bow | 1.115 | 1.094 – 1.159 | 0.907 – 1.293 | 7.2 | 22% / 73% | 169,838 | 526.3 | 424.8 – 688.2 | 1,191 Rune Arrows | 53.98 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Hard Oak Bow | 0.009 | 0.01 – 0.576 | 0.008 – 0.732 | 0 | 17% / 74% | 176,326 | 546.4 | 439.7 – 713.9 | 1,200 Rune Arrows | 45.83 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Hard Oak Bow | 0.776 | 0.792 – 0.861 | 0.668 – 1.065 | 2.5 | 18% / 78% | 165,537 | 513 | 413.4 – 670.2 | 1,197 Rune Arrows | 32.17 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Hard Oak Bow | 0.916 | 0.949 – 1.045 | 0.789 – 1.714 | 8.6 | 25% / 71% | 139,201 | 431.4 | 348.2 – 563.8 | 1,190 Rune Arrows | 18.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Hard Oak Bow | 1.809 | 1.778 – 1.884 | 1.475 – 2.098 | 11.6 | 29% / 74% | 188,670 | 584.7 | 472.5 – 765.9 | 1,186 Rune Arrows | 42.02 | Windy Plains |
| Black Dragon | 85 | Accurate | Hard Oak Bow | 0.721 | 0.708 – 0.751 | 0.586 – 0.837 | 4.4 | 13% / 82% | 185,506 | 574.9 | 463.7 – 750.5 | 1,195 Rune Arrows | 53.05 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Hard Oak Bow | 0.966 | 0.949 – 1.005 | 0.786 – 1.121 | 5.7 | 18% / 81% | 219,460 | 680.1 | 548.7 – 889.6 | 1,193 Rune Arrows | 52.52 | Windy Plains |
| Blood Imp | 86 | Accurate | Hard Oak Bow | 0.711 | 0.698 – 0.737 | 0.578 – 0.825 | 4.3 | 14% / 74% | 169,013 | 523.8 | 422.5 – 685.1 | 1,195 Rune Arrows | 20.69 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Hard Oak Bow | 1.159 | 1.139 – 1.205 | 0.943 – 1.345 | 6.7 | 19% / 75% | 160,747 | 498.1 | 402 – 651.4 | 1,192 Rune Arrows | 38.84 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Hard Oak Bow | 0.973 | 0.954 – 1.008 | 0.791 – 1.129 | 5.3 | 2% / 75% | 180,402 | 559 | 451 – 731.3 | 1,194 Rune Arrows | 64.96 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Hard Oak Bow | 0.448 | 0.439 – 0.464 | 0.364 – 0.52 | 2.4 | 9% / 73% | 188,190 | 583.2 | 470.2 – 761.8 | 1,197 Rune Arrows | 58.95 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Hard Oak Bow | 0.647 | 0.634 – 0.67 | 0.526 – 0.751 | 3.3 | 12% / 83% | 193,728 | 600.3 | 484.1 – 783.7 | 1,196 Rune Arrows | 62.05 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Hard Oak Bow | 0.424 | 0.415 – 0.439 | 0.344 – 0.492 | 2 | 9% / 73% | 193,589 | 599.9 | 483.6 – 783.5 | 1,198 Rune Arrows | 72.04 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Hard Oak Bow | 0.532 | 0.523 – 0.554 | 0.432 – 0.617 | 3 | 11% / 7% | 196,146 | 607.8 | 490.1 – 794.4 | 1,196 Rune Arrows | 76.86 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Hard Oak Bow | 0.551 | 0.539 – 0.57 | 0.447 – 0.639 | 2.5 | 11% / 82% | 206,560 | 640.1 | 516.1 – 835.6 | 1,197 Rune Arrows | 66.13 | Bloodlands |
| Blood Summoner | 90 | Accurate | Hard Oak Bow | 1.037 | 1.016 – 1.074 | 0.843 – 1.203 | 4.8 | 18% / 76% | 181,858 | 563.5 | 454.6 – 737.3 | 1,194 Rune Arrows | 49.64 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Hard Oak Bow | 0.749 | 0.736 – 0.78 | 0.608 – 0.869 | 4.2 | 14% / 8% | 193,517 | 599.7 | 483.7 – 784.4 | 1,195 Rune Arrows | 70.11 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Hard Oak Bow | 0.523 | 0.512 – 0.541 | 0.424 – 0.607 | 0.7 | 11% / 85% | 193,899 | 600.9 | 484.3 – 781.3 | 1,199 Rune Arrows | 62.54 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Hard Oak Bow | 1.22 | 1.197 – 1.269 | 0.993 – 1.415 | 6.5 | 21% / 75% | 179,667 | 556.8 | 449.3 – 728.1 | 1,192 Rune Arrows | 57.38 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Hard Oak Bow | 0.504 | 0.493 – 0.522 | 0.409 – 0.584 | 2.7 | 11% / 71% | 206,541 | 640 | 516.1 – 836.3 | 1,197 Rune Arrows | 89.96 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Hard Oak Bow | 0.846 | 0.828 – 0.876 | 0.686 – 0.981 | 2.1 | 16% / 8% | 167,389 | 518.7 | 418.2 – 677.5 | 1,198 Rune Arrows | 30.99 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Hard Oak Bow | 0.519 | 0.509 – 0.537 | 0.422 – 0.603 | 2.7 | 11% / 71% | 208,692 | 646.7 | 521.5 – 845 | 1,197 Rune Arrows | 93.03 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Hard Oak Bow | 0.532 | 0.521 – 0.553 | 0.432 – 0.617 | 3.2 | 1% / 83% | 270,923 | 839.5 | 677 – 1,096 | 1,196 Rune Arrows | 129.29 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Hard Oak Bow | 0 | 0 – 1.007 | 0 – 1.321 | — | 28% / 79% |  |  | 423.7 – 704.3 | 0 Rune Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Hard Oak Bow | 0 | 0 – 0.726 | 0 – 0.952 | — | 18% / 76% |  |  | 449.3 – 745.7 | 0 Rune Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Hard Oak Bow | 0.571 | 0.559 – 0.592 | 0.464 – 0.663 | 1.2 | 11% / 84% | 184,611 | 572.1 | 461.1 – 746.8 | 1,198 Rune Arrows | 53.66 | Storm Valley |
| Storm Elemental | 92 | Accurate | Hard Oak Bow | 1.017 | 0.998 – 1.058 | 0.827 – 1.18 | 5.9 | 17% / 78% | 140,856 | 436.5 | 352.2 – 570.9 | 1,193 Rune Arrows | 8.97 | Storm Valley |
| Storm Fang | 92 | Accurate | Hard Oak Bow | 0.63 | 0.618 – 0.654 | 0.512 – 0.732 | 3.8 | 13% / 76% | 215,885 | 669 | 539.6 – 874.8 | 1,195 Rune Arrows | 69.89 | Storm Valley |
| Storm Lynx | 92 | Accurate | Hard Oak Bow | 0.621 | 0.61 – 0.647 | 0.504 – 0.72 | 4 | 11% / 84% | 207,741 | 643.8 | 519.2 – 840.4 | 1,195 Rune Arrows | 56.33 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Hard Oak Bow | 0.589 | 0.579 – 0.614 | 0.478 – 0.683 | 3.4 | 11% / 82% | 240,976 | 746.8 | 602.2 – 974.9 | 1,196 Rune Arrows | 116.7 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Hard Oak Bow | 0.858 | 0.842 – 0.893 | 0.697 – 0.995 | 5.1 | 18% / 77% | 193,720 | 600.3 | 484.3 – 785.4 | 1,194 Rune Arrows | 105.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Hard Oak Bow | 0.408 | 0.401 – 0.425 | 0.332 – 0.474 | 2.5 | 8% / 74% | 189,012 | 585.7 | 472.3 – 765.2 | 1,197 Rune Arrows | 55.29 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Hard Oak Bow | 0.02 | 0.022 – 1.081 | 0.018 – 1.429 | 0.1 | 24% / 83% | 185,071 | 573.5 | 461 – 748.4 | 1,200 Rune Arrows | 69.54 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Hard Oak Bow | 0.019 | 0.021 – 1.622 | 0.017 – 2.135 | 0.1 | 32% / 76% | 160,630 | 497.8 | 400.1 – 649.7 | 1,200 Rune Arrows | 51.5 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Hard Oak Bow | 0.974 | 0.956 – 1.014 | 0.792 – 1.13 | 5.5 | 17% / 78% | 216,543 | 671 | 541.4 – 877.8 | 1,193 Rune Arrows | 92.58 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Hard Oak Bow | 0.806 | 0.79 – 0.835 | 0.655 – 0.935 | 2.8 | 18% / 77% | 175,934 | 545.2 | 439.6 – 712.4 | 1,196 Rune Arrows | 59.03 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Hard Oak Bow | 0 | 0 – 1.423 | 0 – 1.865 | — | 35% / 75% |  |  | 422.6 – 699.3 | 0 Rune Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Hard Oak Bow | 0 | 0 – 0.943 | 0 – 1.239 | — | 21% / 82% |  |  | 440.9 – 730.9 | 0 Rune Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Hard Oak Bow | 0 | 0 – 1.533 | 0 – 2.01 | — | 31% / 76% |  |  | 312.1 – 516.5 | 0 Rune Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Hard Oak Bow | 0.377 | 0.369 – 0.391 | 0.306 – 0.438 | 1.4 | 8% / 75% | 221,435 | 686.2 | 553.1 – 896.1 | 1,198 Rune Arrows | 99.32 | Drowned Abyss |
| Drowned One | 95 | Accurate | Hard Oak Bow | 0.92 | 0.902 – 0.954 | 0.748 – 1.068 | 3.9 | 17% / 78% | 206,373 | 639.5 | 515.8 – 836.3 | 1,195 Rune Arrows | 69.93 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Hard Oak Bow | 0.548 | 0.538 – 0.569 | 0.445 – 0.636 | 2.3 | 11% / 83% | 185,469 | 574.7 | 463.4 – 750.3 | 1,197 Rune Arrows | 32.51 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Hard Oak Bow | 0.91 | 0.892 – 0.943 | 0.739 – 1.056 | 3.1 | 16% / 78% | 180,942 | 560.7 | 452.2 – 732.9 | 1,196 Rune Arrows | 62.49 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Hard Oak Bow | 0.759 | 0.742 – 0.784 | 0.616 – 0.878 | 0.4 | 14% / 82% | 114,452 | 354.7 | 285.8 – 463.4 | 1,200 Rune Arrows | 21.11 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Rune 2H Crossbow | 0.689 | 0.659 – 0.787 | 0.522 – 2.599 | 442.9 | 92% / 3% | 39 | 0.1 | 0.1 – 0.2 | 548 Emerald Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Rune 2H Crossbow | 0.683 | 0.654 – 0.779 | 0.518 – 2.912 | 439.3 | 92% / 4% | 33 | 0.1 | 0.1 – 0.1 | 552 Emerald Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Rune 2H Crossbow | 0.687 | 0.657 – 0.784 | 0.521 – 3.184 | 441.6 | 92% / 3% | 15 | 0.1 | 0 – 0.1 | 550 Emerald Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Rune 2H Crossbow | 1.22 | 1.179 – 1.375 | 0.947 – 2.769 | 392 | 9% / 5% | 134 | 0.4 | 0.3 – 0.6 | 600 Emerald Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Rune 2H Crossbow | 1.266 | 1.219 – 1.432 | 0.977 – 3.01 | 406.8 | 9% / 5% | 70 | 0.2 | 0.2 – 0.3 | 585 Emerald Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Rune 2H Crossbow | 1.459 | 1.42 – 1.639 | 1.13 – 2.836 | 375.2 | 9% / 6% | 166 | 0.5 | 0.4 – 0.7 | 618 Emerald Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Rune 2H Crossbow | 1.825 | 1.765 – 2.056 | 1.416 – 3.396 | 391 | 9% / 6% | 90 | 0.3 | 0.2 – 0.4 | 601 Emerald Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Rune 2H Crossbow | 1.476 | 1.436 – 1.662 | 1.144 – 2.748 | 379.6 | 88% / 9% | 491 | 1.5 | 1.2 – 2.1 | 613 Emerald Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Rune 2H Crossbow | 1.825 | 1.768 – 2.032 | 1.465 – 2.921 | 335.1 | 86% / 9% | 330 | 1 | 0.8 – 1.4 | 658 Emerald Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Rune 2H Crossbow | 1.677 | 1.629 – 1.896 | 1.322 – 2.983 | 359.3 | 82% / 13% | 682 | 2.1 | 1.6 – 2.9 | 634 Emerald Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Rune 2H Crossbow | 2.478 | 2.44 – 2.658 | 2.059 – 3.153 | 199.1 | 82% / 13% | 988 | 3.1 | 2.4 – 4 | 797 Emerald Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Rune 2H Crossbow | 1.933 | 1.887 – 2.155 | 1.564 – 3.011 | 310.7 | 86% / 1% | 725 | 2.2 | 1.7 – 3 | 683 Emerald Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Rune 2H Crossbow | 1.897 | 1.837 – 2.118 | 1.506 – 3.492 | 348.4 | 87% / 11% | 474 | 1.5 | 1.1 – 2 | 645 Emerald Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Rune 2H Crossbow | 2.679 | 2.62 – 2.931 | 2.176 – 3.791 | 264.9 | 82% / 14% | 1,386 | 4.3 | 3.3 – 5.7 | 730 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Rune 2H Crossbow | 2.184 | 2.132 – 2.402 | 1.766 – 3.101 | 280.8 | 75% / 26% | 5,351 | 16.6 | 12.9 – 22 | 714 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Rune 2H Crossbow | 2.083 | 2.052 – 2.247 | 1.733 – 2.873 | 191.3 | 62% / 23% | 8,441 | 26.2 | 20.6 – 34.2 | 805 Emerald Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Rune 2H Crossbow | 2.475 | 2.436 – 2.673 | 2.047 – 3.293 | 212.1 | 8% / 17% | 2,814 | 8.7 | 6.9 – 11.4 | 784 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Rune 2H Crossbow | 1.96 | 1.922 – 2.133 | 1.6 – 2.702 | 252.1 | 7% / 2% | 5,659 | 17.5 | 13.7 – 23.1 | 743 Emerald Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Rune 2H Crossbow | 2.984 | 2.947 – 3.167 | 2.483 – 3.633 | 127.9 | 74% / 22% | 4,345 | 13.5 | 10.7 – 17.4 | 870 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Rune 2H Crossbow | 2.446 | 2.412 – 2.62 | 2.038 – 3.143 | 165.5 | 66% / 3% | 14,115 | 43.7 | 34.2 – 56.9 | 831 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Rune 2H Crossbow | 3.011 | 2.963 – 3.253 | 2.488 – 3.937 | 215.1 | 8% / 21% | 4,487 | 13.9 | 10.9 – 18.2 | 781 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Rune 2H Crossbow | 2.698 | 2.648 – 2.932 | 2.205 – 3.767 | 247.8 | 8% / 21% | 5,311 | 16.5 | 12.8 – 21.7 | 747 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Rune 2H Crossbow | 2.069 | 2.041 – 2.242 | 1.704 – 2.879 | 221.6 | 65% / 34% | 10,702 | 33.2 | 26.1 – 43.5 | 774 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Rune 2H Crossbow | 2.369 | 2.341 – 2.521 | 1.968 – 2.977 | 132.4 | 6% / 42% | 25,568 | 79.2 | 62.7 – 102.6 | 865 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Rune 2H Crossbow | 2.039 | 2.019 – 2.154 | 1.694 – 2.494 | 109.2 | 49% / 41% | 18,333 | 56.8 | 44.9 – 73.3 | 889 Emerald Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Rune 2H Crossbow | 2.628 | 2.582 – 2.857 | 2.155 – 3.618 | 241.3 | 77% / 27% | 7,852 | 24.3 | 18.9 – 32 | 754 Emerald Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Rune 2H Crossbow | 2.093 | 2.07 – 2.21 | 1.738 – 2.559 | 107.6 | 55% / 29% | 11,767 | 36.5 | 28.8 – 47 | 890 Emerald Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Rune 2H Crossbow | 1.283 | 1.433 – 2.526 | 1.157 – 3.361 | 66 | 73% / 44% | 11,776 | 36.5 | 27.1 – 46.6 | 933 Emerald Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Rune 2H Crossbow | 1.712 | 1.691 – 1.812 | 1.415 – 2.077 | 81.5 | 43% / 33% | 26,983 | 83.6 | 66.6 – 108.9 | 917 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Rune 2H Crossbow | 2.415 | 2.385 – 2.567 | 2.007 – 2.978 | 135 | 68% / 3% | 15,599 | 48.3 | 38.2 – 62.6 | 862 Emerald Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Rune 2H Crossbow | 2.992 | 2.947 – 3.168 | 2.486 – 3.607 | 128.2 | 8% / 29% | 17,137 | 53.1 | 42 – 68.7 | 869 Emerald Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Rune 2H Crossbow | 1.119 | 1.183 – 1.335 | 0.978 – 3.579 | 48 | 73% / 32% | 14,048 | 43.5 | 32.7 – 56.7 | 951 Emerald Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Rune 2H Crossbow | 2.639 | 2.595 – 2.779 | 2.188 – 3.163 | 106 | 62% / 49% | 33,687 | 104.4 | 82.4 – 134.7 | 892 Emerald Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Rune 2H Crossbow | 2.179 | 2.148 – 2.302 | 1.802 – 2.624 | 93.4 | 56% / 35% | 26,108 | 80.9 | 64.1 – 104.4 | 905 Emerald Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Rune 2H Crossbow | 3.112 | 3.066 – 3.303 | 2.593 – 3.832 | 148.2 | 73% / 32% | 12,413 | 38.5 | 30.4 – 49.9 | 849 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Rune 2H Crossbow | 2.499 | 2.472 – 2.651 | 2.081 – 3.045 | 123.6 | 61% / 48% | 22,726 | 70.4 | 55.7 – 91.1 | 874 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Rune 2H Crossbow | 1.819 | 1.796 – 1.913 | 1.508 – 2.152 | 73.1 | 45% / 35% | 17,980 | 55.7 | 44.6 – 72.6 | 926 Emerald Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Rune 2H Crossbow | 2.43 | 2.403 – 2.564 | 2.016 – 2.96 | 104.1 | 59% / 5% | 26,789 | 83 | 65.6 – 107.1 | 894 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Rune 2H Crossbow | 2.505 | 2.475 – 2.641 | 2.074 – 3.046 | 97.6 | 54% / 4% | 31,630 | 98 | 77.8 – 126.3 | 900 Emerald Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Rune 2H Crossbow | 1.865 | 1.841 – 1.938 | 1.529 – 2.165 | 29.2 | 46% / 63% | 43,351 | 134.3 | 108.1 – 175.8 | 970 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Rune 2H Crossbow | 1.853 | 1.835 – 1.948 | 1.534 – 2.175 | 44.9 | 4% / 61% | 46,728 | 144.8 | 116.3 – 189.5 | 954 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Rune 2H Crossbow | 2.272 | 2.246 – 2.397 | 1.885 – 2.737 | 104.3 | 59% / 35% | 25,105 | 77.8 | 61.5 – 100.3 | 894 Emerald Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Rune 2H Crossbow | 2.14 | 2.117 – 2.257 | 1.773 – 2.564 | 76.4 | 49% / 56% | 45,595 | 141.3 | 112.9 – 184.4 | 922 Emerald Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Rune 2H Crossbow | 0.96 | 1.014 – 1.139 | 0.839 – 2.644 | 49.4 | 58% / 52% | 46,468 | 144 | 109.9 – 187.8 | 950 Emerald Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Rune 2H Crossbow | 3.147 | 3.095 – 3.322 | 2.613 – 3.793 | 115.6 | 68% / 4% | 17,820 | 55.2 | 43.6 – 71.3 | 882 Emerald Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Rune 2H Crossbow | 0.753 | 0.83 – 2.459 | 0.675 – 3.187 | 26.9 | 73% / 35% | 17,005 | 52.7 | 40 – 67.6 | 973 Emerald Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Rune 2H Crossbow | 1.689 | 1.675 – 1.786 | 1.406 – 2.005 | 57.1 | 38% / 54% | 28,816 | 89.3 | 71.8 – 116.1 | 942 Emerald Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Rune 2H Crossbow | 2.37 | 2.341 – 2.487 | 1.96 – 2.829 | 80.2 | 61% / 36% | 27,028 | 83.8 | 66.8 – 109.2 | 918 Emerald Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Rune 2H Crossbow | 0.862 | 0.912 – 1.019 | 0.751 – 2.31 | 39.6 | 54% / 38% | 38,826 | 120.3 | 93.2 – 157.3 | 960 Emerald Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Rune 2H Crossbow | 1.976 | 1.957 – 2.079 | 1.646 – 2.326 | 60.5 | 44% / 63% | 53,583 | 166.1 | 133.5 – 215.5 | 938 Emerald Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Rune 2H Crossbow | 0.591 | 0.621 – 0.69 | 0.51 – 1.567 | 20.5 | 35% / 43% | 32,377 | 100.3 | 80.1 – 130.9 | 979 Emerald Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Rune 2H Crossbow | 2.101 | 2.075 – 2.208 | 1.741 – 2.49 | 75 | 53% / 4% | 29,123 | 90.2 | 72.2 – 117.7 | 924 Emerald Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Rune 2H Crossbow | 0.555 | 0.582 – 0.645 | 0.48 – 1.483 | 21.6 | 33% / 45% | 54,096 | 167.6 | 133.6 – 218.7 | 978 Emerald Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Rune 2H Crossbow | 1.339 | 1.326 – 1.406 | 1.105 – 1.563 | 26.5 | 32% / 5% | 42,814 | 132.7 | 106.8 – 173.4 | 973 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Rune 2H Crossbow | 1.487 | 1.48 – 1.576 | 1.231 – 1.774 | 42.5 | 33% / 59% | 55,183 | 171 | 137.3 – 223.8 | 957 Emerald Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Rune 2H Crossbow | 1.216 | 1.209 – 1.293 | 1.016 – 1.497 | 55.9 | 28% / 6% | 72,413 | 224.4 | 180.4 – 292.1 | 943 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Rune 2H Crossbow | 1.35 | 1.338 – 1.418 | 1.116 – 1.582 | 37.7 | 32% / 48% | 41,314 | 128 | 102.8 – 167.9 | 962 Emerald Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Rune 2H Crossbow | 0.6 | 0.597 – 0.634 | 0.496 – 0.714 | 19.3 | 14% / 42% | 48,056 | 148.9 | 120.5 – 195.3 | 980 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Rune 2H Crossbow | 1.09 | 1.155 – 1.293 | 0.95 – 3.236 | 40 | 64% / 47% | 44,430 | 137.7 | 105.5 – 179.3 | 959 Emerald Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Rune 2H Crossbow | 1.676 | 1.664 – 1.787 | 1.391 – 2.134 | 107.7 | 4% / 54% | 55,602 | 172.3 | 136 – 222.3 | 890 Emerald Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Rune 2H Crossbow | 0.909 | 1.007 – 2.916 | 0.815 – 3.762 | 24.4 | 72% / 47% | 28,008 | 86.8 | 66.5 – 111.5 | 975 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Rune 2H Crossbow | 1.871 | 1.853 – 1.967 | 1.554 – 2.212 | 51.2 | 46% / 45% | 49,639 | 153.8 | 123.6 – 200.6 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Rune 2H Crossbow | 1.323 | 1.312 – 1.388 | 1.092 – 1.547 | 23 | 29% / 7% | 81,684 | 253.1 | 204.2 – 331.4 | 977 Emerald Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Rune 2H Crossbow | 2.171 | 2.152 – 2.288 | 1.805 – 2.559 | 54.7 | 44% / 52% | 33,613 | 104.2 | 83.7 – 135.7 | 944 Emerald Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Rune 2H Crossbow | 0.922 | 0.917 – 0.97 | 0.763 – 1.093 | 24.7 | 2% / 63% | 78,070 | 241.9 | 194.9 – 316.5 | 975 Emerald Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Rune 2H Crossbow | 0.762 | 0.799 – 0.884 | 0.659 – 2.135 | 25.1 | 49% / 47% | 52,804 | 163.6 | 129.6 – 213.5 | 974 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Rune 2H Crossbow | 1.409 | 1.397 – 1.477 | 1.162 – 1.649 | 31.8 | 31% / 69% | 76,935 | 238.4 | 191.7 – 312.6 | 968 Emerald Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Rune 2H Crossbow | 0.287 | 0.318 – 2.055 | 0.256 – 2.693 | 7.1 | 6% / 53% | 73,300 | 227.2 | 176.1 – 292.1 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Rune 2H Crossbow | 2.983 | 2.945 – 3.113 | 2.451 – 3.466 | 47.9 | 61% / 52% | 53,204 | 164.9 | 132.4 – 215.5 | 951 Emerald Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Rune 2H Crossbow | 1.054 | 1.045 – 1.105 | 0.869 – 1.232 | 22.2 | 25% / 59% | 55,986 | 173.5 | 140.1 – 227.2 | 977 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Rune 2H Crossbow | 0.552 | 0.609 – 1.946 | 0.493 – 2.542 | 12.9 | 51% / 7% | 65,108 | 201.8 | 157.9 – 260 | 987 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Rune 2H Crossbow | 0.619 | 0.683 – 2.006 | 0.554 – 2.628 | 15.9 | 59% / 51% | 61,503 | 190.6 | 148.6 – 245.5 | 984 Emerald Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Rune 2H Crossbow | 1.424 | 1.566 – 2.691 | 1.276 – 3.499 | 29.1 | 65% / 6% | 70,933 | 219.8 | 172.3 – 284.3 | 970 Emerald Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Rune 2H Crossbow | 0.873 | 0.911 – 1.008 | 0.753 – 1.889 | 18.4 | 44% / 53% | 76,000 | 235.5 | 189 – 307.7 | 981 Emerald Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Rune 2H Crossbow | 0.843 | 0.88 – 0.971 | 0.727 – 2.038 | 17.8 | 38% / 57% | 69,964 | 216.8 | 173.7 – 283 | 982 Emerald Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Rune 2H Crossbow | 0.794 | 0.828 – 0.918 | 0.684 – 1.814 | 16.7 | 38% / 68% | 79,060 | 245 | 196.7 – 319.9 | 983 Emerald Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Rune 2H Crossbow | 1.853 | 1.837 – 1.948 | 1.535 – 2.173 | 39.7 | 38% / 58% | 63,636 | 197.2 | 158.3 – 258.3 | 960 Emerald Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Rune 2H Crossbow | 0.675 | 0.665 – 0.704 | 0.55 – 0.783 | 7.9 | 19% / 66% | 78,274 | 242.6 | 195.8 – 317.1 | 992 Emerald Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Rune 2H Crossbow | 0.79 | 0.78 – 0.827 | 0.649 – 0.924 | 14.9 | 19% / 62% | 102,758 | 318.4 | 257.5 – 418.1 | 985 Emerald Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Rune 2H Crossbow | 1.193 | 1.24 – 1.379 | 1.032 – 2.904 | 24 | 56% / 58% | 73,504 | 227.8 | 181.7 – 297.6 | 976 Emerald Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Rune 2H Crossbow | 1.466 | 1.453 – 1.537 | 1.207 – 1.71 | 31.4 | 36% / 55% | 80,319 | 248.9 | 200.1 – 326.3 | 968 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Rune 2H Crossbow | 0.98 | 0.968 – 1.025 | 0.804 – 1.145 | 14.8 | 22% / 75% | 113,195 | 350.8 | 283.6 – 460.5 | 985 Emerald Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Rune 2H Crossbow | 1.264 | 1.249 – 1.322 | 1.042 – 1.476 | 23.2 | 28% / 73% | 112,893 | 349.8 | 282.2 – 458 | 976 Emerald Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Rune 2H Crossbow | 0.148 | 0.164 – 1.4 | 0.131 – 1.843 | 2.8 | 37% / 76% | 113,332 | 351.2 | 280 – 454.5 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Rune 2H Crossbow | 1.253 | 1.24 – 1.312 | 1.033 – 1.464 | 21.8 | 28% / 74% | 108,330 | 335.7 | 271.1 – 439.8 | 978 Emerald Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Rune 2H Crossbow | 1.109 | 1.098 – 1.16 | 0.914 – 1.298 | 19.5 | 25% / 73% | 113,317 | 351.1 | 284.2 – 460.4 | 980 Emerald Bolts | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Rune 2H Crossbow | 1.025 | 1.011 – 1.068 | 0.837 – 1.195 | 16.7 | 25% / 62% | 94,597 | 293.1 | 237.1 – 384.9 | 983 Emerald Bolts | 0.97 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Rune 2H Crossbow | 2.414 | 2.388 – 2.524 | 1.988 – 2.809 | 38.8 | 51% / 63% | 69,052 | 214 | 171.8 – 280.4 | 960 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Rune 2H Crossbow | 0.994 | 0.981 – 1.037 | 0.814 – 1.16 | 14.8 | 25% / 63% | 117,684 | 364.7 | 294.9 – 478.8 | 985 Emerald Bolts | 0.39 | Desert Plains |
| Sea Drake | 70 | Powerful | Rune 2H Crossbow | 0.653 | 0.645 – 0.682 | 0.533 – 0.761 | 6.9 | 17% / 6% | 103,297 | 320.1 | 258.4 – 418.6 | 993 Emerald Bolts | 0.34 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Rune 2H Crossbow | 0.013 | 0.014 – 1.1 | 0.011 – 1.45 | 0.2 | 33% / 68% | 102,374 | 317.2 | 255 – 412.3 | 1,000 Emerald Bolts | 1.44 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Rune 2H Crossbow | 1.378 | 1.36 – 1.437 | 1.13 – 1.605 | 21.4 | 34% / 6% | 93,409 | 289.5 | 233.9 – 379.2 | 978 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Powerful | Rune 2H Crossbow | 2.317 | 2.288 – 2.407 | 1.9 – 2.694 | 33.9 | 49% / 64% | 77,543 | 240.3 | 193.1 – 315.5 | 966 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Rune 2H Crossbow | 0.883 | 0.871 – 0.921 | 0.72 – 1.027 | 12.2 | 22% / 65% | 109,770 | 340.2 | 274.9 – 445.8 | 988 Emerald Bolts | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Rune 2H Crossbow | 2.219 | 2.195 – 2.317 | 1.829 – 2.587 | 29.1 | 48% / 65% | 80,042 | 248 | 199.5 – 324.6 | 970 Emerald Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Rune 2H Crossbow | 1.062 | 1.048 – 1.107 | 0.867 – 1.236 | 15 | 27% / 65% | 138,461 | 429.1 | 347 – 563.4 | 985 Emerald Bolts | 10.18 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Rune 2H Crossbow | 2.116 | 2.087 – 2.204 | 1.728 – 2.457 | 21.8 | 46% / 66% | 83,406 | 258.5 | 208.8 – 338.6 | 978 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.791 | 0 – 1.037 | — | 28% / 73% |  |  | 234.1 – 388.2 | 0 Emerald Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Rune 2H Crossbow | 1.123 | 1.104 – 1.17 | 0.917 – 1.303 | 14.6 | 23% / 7% | 106,648 | 330.5 | 267.2 – 433.8 | 985 Emerald Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Rune 2H Crossbow | 1.428 | 1.399 – 1.478 | 1.161 – 1.657 | 4.9 | 35% / 74% | 97,248 | 301.4 | 243.1 – 394.3 | 995 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Rune 2H Crossbow | 0.713 | 0.703 – 0.744 | 0.58 – 0.828 | 7 | 17% / 79% | 144,712 | 448.4 | 362 – 586.4 | 993 Emerald Bolts | 2.99 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Rune 2H Crossbow | 1.262 | 1.248 – 1.319 | 1.039 – 1.475 | 20.3 | 29% / 78% | 144,352 | 447.3 | 361.8 – 586.4 | 979 Emerald Bolts | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Rune 2H Crossbow | 0.524 | 0.544 – 0.604 | 0.452 – 1.124 | 7.2 | 22% / 72% | 121,391 | 376.2 | 303.4 – 491.9 | 993 Emerald Bolts | 2.71 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Rune 2H Crossbow | 2.245 | 2.219 – 2.34 | 1.84 – 2.615 | 25.1 | 5% / 71% | 159,201 | 493.3 | 397.3 – 645.3 | 974 Emerald Bolts | 19.99 | Windy Plains |
| Baby Wurm | 79 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.779 | 0 – 1.02 | — | 27% / 72% |  |  | 398.1 – 660.5 | 0 Emerald Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Rune 2H Crossbow | 0.597 | 0.62 – 0.688 | 0.514 – 1.291 | 8.5 | 25% / 7% | 108,443 | 336.1 | 271.2 – 438.8 | 991 Emerald Bolts | 0.06 | Dreary Barrens |
| Nightwing | 79 | Powerful | Rune 2H Crossbow | 0.812 | 0.896 – 1.504 | 0.725 – 1.98 | 11.7 | 42% / 77% | 127,663 | 395.6 | 319.7 – 516.7 | 988 Emerald Bolts | 1.55 | Dreary Barrens |
| Vampire | 79 | Powerful | Rune 2H Crossbow | 0.636 | 0.627 – 0.663 | 0.518 – 0.738 | 9.3 | 16% / 68% | 118,904 | 368.5 | 297.6 – 481.9 | 990 Emerald Bolts | 4.32 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Rune 2H Crossbow | 0.904 | 0.891 – 0.943 | 0.736 – 1.049 | 7.8 | 2% / 73% | 144,041 | 446.4 | 360.3 – 583.6 | 992 Emerald Bolts | 14.71 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Rune 2H Crossbow | 0.792 | 0.777 – 0.823 | 0.644 – 0.918 | 6.8 | 19% / 8% | 155,647 | 482.3 | 389.3 – 630.7 | 993 Emerald Bolts | 24.1 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Rune 2H Crossbow | 0.832 | 0.817 – 0.864 | 0.677 – 0.965 | 7.1 | 23% / 86% | 206,072 | 638.6 | 515.4 – 832.3 | 993 Emerald Bolts | 43.03 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Rune 2H Crossbow | 0.409 | 0.452 – 0.984 | 0.364 – 1.302 | 5.7 | 27% / 77% | 161,368 | 500.1 | 403.1 – 652.4 | 994 Emerald Bolts | 4.97 | Dreary Barrens |
| Moongazer | 81 | Powerful | Rune 2H Crossbow | 0.584 | 0.604 – 0.665 | 0.502 – 0.997 | 5 | 2% / 74% | 41,039 | 127.2 | 102.5 – 166.4 | 995 Emerald Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Rune 2H Crossbow | 0.934 | 0.919 – 0.973 | 0.761 – 1.084 | 9.6 | 23% / 81% | 192,564 | 596.7 | 481.9 – 780.6 | 990 Emerald Bolts | 24.1 | Windy Plains |
| Elder Vampire | 82 | Powerful | Rune 2H Crossbow | 0.584 | 0.574 – 0.607 | 0.475 – 0.678 | 6.3 | 15% / 7% | 184,300 | 571.1 | 460.9 – 747 | 994 Emerald Bolts | 47.81 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.791 | 0 – 1.042 | — | 25% / 73% |  |  | 339 – 561.4 | 0 Emerald Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Rune 2H Crossbow | 0.524 | 0.513 – 0.543 | 0.426 – 0.608 | 4.8 | 14% / 73% | 170,249 | 527.6 | 425.6 – 690.3 | 995 Emerald Bolts | 54.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Rune 2H Crossbow | 0.076 | 0.084 – 0.705 | 0.068 – 0.9 | 0.3 | 28% / 74% | 176,281 | 546.3 | 439.2 – 713.7 | 1,000 Emerald Bolts | 45.82 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Rune 2H Crossbow | 0.492 | 0.505 – 0.548 | 0.424 – 0.713 | 2.3 | 17% / 78% | 165,577 | 513.1 | 413.4 – 670.2 | 998 Emerald Bolts | 32.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Rune 2H Crossbow | 0.927 | 0.965 – 1.067 | 0.797 – 1.909 | 12.4 | 39% / 71% | 138,652 | 429.7 | 347.2 – 561.1 | 987 Emerald Bolts | 18.38 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Rune 2H Crossbow | 1.246 | 1.227 – 1.299 | 1.016 – 1.446 | 11.4 | 28% / 74% | 188,705 | 584.8 | 472.6 – 766 | 988 Emerald Bolts | 42.02 | Windy Plains |
| Black Dragon | 85 | Powerful | Rune 2H Crossbow | 0.538 | 0.53 – 0.561 | 0.438 – 0.625 | 4.7 | 14% / 82% | 185,450 | 574.7 | 463.6 – 750.3 | 995 Emerald Bolts | 53.04 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Rune 2H Crossbow | 2.097 | 2.058 – 2.179 | 1.714 – 2.433 | 17.6 | 54% / 81% | 216,774 | 671.8 | 543.5 – 881.6 | 982 Emerald Bolts | 51.87 | Windy Plains |
| Blood Imp | 86 | Powerful | Rune 2H Crossbow | 0.381 | 0.374 – 0.397 | 0.31 – 0.442 | 3.3 | 11% / 74% | 169,189 | 524.3 | 422.8 – 685.4 | 997 Emerald Bolts | 20.72 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Rune 2H Crossbow | 1.329 | 1.308 – 1.382 | 1.084 – 1.541 | 11 | 31% / 75% | 160,038 | 495.9 | 400.8 – 649.4 | 989 Emerald Bolts | 38.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Rune 2H Crossbow | 0.451 | 0.443 – 0.469 | 0.366 – 0.523 | 3.5 | 13% / 75% | 180,735 | 560.1 | 451.7 – 732.2 | 996 Emerald Bolts | 65.08 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Rune 2H Crossbow | 0.569 | 0.559 – 0.593 | 0.463 – 0.66 | 4.3 | 16% / 73% | 187,819 | 582 | 469.5 – 761.3 | 996 Emerald Bolts | 58.83 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Rune 2H Crossbow | 0.479 | 0.472 – 0.5 | 0.39 – 0.557 | 3.5 | 13% / 83% | 193,689 | 600.2 | 484.1 – 783.6 | 996 Emerald Bolts | 62.04 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Rune 2H Crossbow | 0.541 | 0.53 – 0.561 | 0.44 – 0.628 | 3.6 | 16% / 73% | 193,271 | 598.9 | 483 – 783 | 996 Emerald Bolts | 71.92 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Rune 2H Crossbow | 0.677 | 0.665 – 0.705 | 0.551 – 0.786 | 5.5 | 19% / 7% | 195,645 | 606.3 | 489.2 – 793.1 | 994 Emerald Bolts | 76.66 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Rune 2H Crossbow | 0.6 | 0.588 – 0.624 | 0.487 – 0.696 | 4 | 16% / 82% | 206,261 | 639.2 | 515.5 – 834.5 | 996 Emerald Bolts | 66.03 | Bloodlands |
| Blood Summoner | 90 | Powerful | Rune 2H Crossbow | 1.194 | 1.17 – 1.238 | 0.972 – 1.384 | 7.9 | 29% / 76% | 181,284 | 561.8 | 453.5 – 734.4 | 992 Emerald Bolts | 49.48 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Rune 2H Crossbow | 0.462 | 0.454 – 0.481 | 0.375 – 0.536 | 3.7 | 12% / 8% | 193,615 | 600 | 483.9 – 784.5 | 996 Emerald Bolts | 70.15 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Rune 2H Crossbow | 0.392 | 0.384 – 0.406 | 0.318 – 0.455 | 0.8 | 11% / 85% | 193,888 | 600.8 | 484.2 – 781.3 | 999 Emerald Bolts | 62.53 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Rune 2H Crossbow | 0.825 | 0.81 – 0.858 | 0.671 – 0.957 | 6.3 | 2% / 75% | 179,709 | 556.9 | 449.4 – 728.3 | 994 Emerald Bolts | 57.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Rune 2H Crossbow | 0.634 | 0.623 – 0.66 | 0.515 – 0.735 | 4.8 | 19% / 71% | 206,087 | 638.6 | 515.2 – 835.6 | 995 Emerald Bolts | 89.77 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Rune 2H Crossbow | 0.984 | 0.965 – 1.019 | 0.799 – 1.142 | 3.4 | 26% / 8% | 167,156 | 518 | 417.7 – 677.2 | 996 Emerald Bolts | 30.94 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Rune 2H Crossbow | 0.733 | 0.719 – 0.762 | 0.596 – 0.85 | 5.4 | 22% / 71% | 208,113 | 644.9 | 520.3 – 843.6 | 994 Emerald Bolts | 92.78 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Rune 2H Crossbow | 0.582 | 0.572 – 0.606 | 0.473 – 0.675 | 5 | 15% / 83% | 270,419 | 838 | 676.1 – 1,094.1 | 995 Emerald Bolts | 129.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.489 | 0 – 0.642 | — | 19% / 79% |  |  | 423.8 – 704.6 | 0 Emerald Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.337 | 0 – 0.442 | — | 12% / 76% |  |  | 449.9 – 747.1 | 0 Emerald Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Rune 2H Crossbow | 0.429 | 0.42 – 0.444 | 0.348 – 0.498 | 1.3 | 12% / 84% | 184,594 | 572 | 461.1 – 746.7 | 999 Emerald Bolts | 53.66 | Storm Valley |
| Storm Elemental | 92 | Powerful | Rune 2H Crossbow | 0.673 | 0.663 – 0.702 | 0.547 – 0.781 | 5.5 | 16% / 78% | 140,902 | 436.6 | 352.3 – 571.2 | 994 Emerald Bolts | 8.98 | Storm Valley |
| Storm Fang | 92 | Powerful | Rune 2H Crossbow | 0.337 | 0.331 – 0.351 | 0.274 – 0.391 | 2.9 | 1% / 76% | 216,085 | 669.6 | 540 – 875.1 | 997 Emerald Bolts | 69.96 | Storm Valley |
| Storm Lynx | 92 | Powerful | Rune 2H Crossbow | 0.463 | 0.457 – 0.483 | 0.377 – 0.538 | 4.3 | 12% / 84% | 207,684 | 643.6 | 519.1 – 840.2 | 996 Emerald Bolts | 56.31 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Rune 2H Crossbow | 0.358 | 0.352 – 0.373 | 0.291 – 0.415 | 3 | 9% / 82% | 241,086 | 747.1 | 602.4 – 975.3 | 997 Emerald Bolts | 116.76 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Rune 2H Crossbow | 0.396 | 0.39 – 0.413 | 0.322 – 0.46 | 3.4 | 11% / 77% | 194,062 | 601.4 | 485 – 786.1 | 997 Emerald Bolts | 105.51 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Rune 2H Crossbow | 0.524 | 0.515 – 0.546 | 0.426 – 0.608 | 4.7 | 15% / 74% | 188,603 | 584.5 | 471.5 – 764.7 | 995 Emerald Bolts | 55.17 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Rune 2H Crossbow | 0.087 | 0.096 – 0.819 | 0.077 – 1.086 | 0.9 | 25% / 83% | 184,930 | 573.1 | 460.8 – 747.5 | 999 Emerald Bolts | 69.49 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Rune 2H Crossbow | 0.103 | 0.114 – 1.131 | 0.091 – 1.496 | 1 | 31% / 76% | 160,482 | 497.3 | 399.9 – 649.1 | 999 Emerald Bolts | 51.45 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Rune 2H Crossbow | 0.647 | 0.637 – 0.675 | 0.526 – 0.751 | 5.2 | 16% / 78% | 216,606 | 671.2 | 541.5 – 878.1 | 995 Emerald Bolts | 92.6 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Rune 2H Crossbow | 0.375 | 0.367 – 0.388 | 0.304 – 0.435 | 1.9 | 11% / 77% | 176,105 | 545.7 | 439.9 – 712.7 | 998 Emerald Bolts | 59.09 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.72 | 0 – 0.945 | — | 24% / 75% |  |  | 423.6 – 702 | 0 Emerald Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Rune 2H Crossbow | 0.002 | 0.002 – 0.996 | 0.002 – 1.314 | 0 | 31% / 82% | 184,911 | 573 | 460.6 – 747.9 | 1,000 Emerald Bolts | 71.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Rune 2H Crossbow | 0.015 | 0.017 – 1.069 | 0.014 – 1.411 | 0.1 | 3% / 76% | 131,235 | 406.7 | 326.9 – 530.8 | 1,000 Emerald Bolts | 16.61 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Rune 2H Crossbow | 0.485 | 0.475 – 0.502 | 0.394 – 0.562 | 2.5 | 15% / 75% | 221,175 | 685.4 | 552.6 – 895.5 | 997 Emerald Bolts | 99.2 | Drowned Abyss |
| Drowned One | 95 | Powerful | Rune 2H Crossbow | 1.068 | 1.047 – 1.108 | 0.869 – 1.239 | 6.5 | 27% / 78% | 205,825 | 637.8 | 514.8 – 834.1 | 993 Emerald Bolts | 69.74 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Rune 2H Crossbow | 0.336 | 0.329 – 0.348 | 0.273 – 0.39 | 2 | 9% / 83% | 185,523 | 574.9 | 463.5 – 750.6 | 998 Emerald Bolts | 32.52 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Rune 2H Crossbow | 1.054 | 1.032 – 1.092 | 0.857 – 1.222 | 5.2 | 26% / 78% | 180,560 | 559.5 | 451.4 – 732 | 995 Emerald Bolts | 62.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Rune 2H Crossbow | 0.506 | 0.495 – 0.523 | 0.411 – 0.586 | 0.3 | 13% / 82% | 114,454 | 354.7 | 285.8 – 463.4 | 1,000 Emerald Bolts | 21.11 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Rune 2H Crossbow | 0.689 | 0.659 – 0.787 | 0.522 – 2.598 | 442.8 | 92% / 3% | 37 | 0.1 | 0.1 – 0.2 | 549 Emerald Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Rune 2H Crossbow | 0.68 | 0.651 – 0.775 | 0.516 – 2.9 | 437.4 | 91% / 3% | 32 | 0.1 | 0.1 – 0.1 | 554 Emerald Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Rune 2H Crossbow | 0.687 | 0.657 – 0.784 | 0.521 – 3.183 | 441.4 | 92% / 3% | 14 | 0 | 0 – 0.1 | 550 Emerald Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Rune 2H Crossbow | 1.219 | 1.179 – 1.375 | 0.946 – 2.768 | 391.9 | 9% / 5% | 128 | 0.4 | 0.3 – 0.6 | 600 Emerald Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Rune 2H Crossbow | 1.267 | 1.22 – 1.433 | 0.978 – 3.013 | 407.2 | 9% / 5% | 67 | 0.2 | 0.2 – 0.3 | 585 Emerald Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Rune 2H Crossbow | 1.463 | 1.423 – 1.643 | 1.133 – 2.836 | 376.1 | 9% / 6% | 159 | 0.5 | 0.4 – 0.7 | 617 Emerald Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Rune 2H Crossbow | 1.808 | 1.754 – 2.039 | 1.403 – 3.379 | 387.4 | 89% / 5% | 86 | 0.3 | 0.2 – 0.4 | 605 Emerald Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Rune 2H Crossbow | 1.429 | 1.389 – 1.619 | 1.119 – 2.687 | 367.4 | 83% / 8% | 480 | 1.5 | 1.1 – 2.1 | 625 Emerald Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Rune 2H Crossbow | 1.835 | 1.776 – 2.042 | 1.471 – 2.93 | 337.1 | 87% / 8% | 316 | 1 | 0.8 – 1.4 | 656 Emerald Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Rune 2H Crossbow | 1.69 | 1.642 – 1.912 | 1.33 – 3.003 | 362.2 | 83% / 13% | 650 | 2 | 1.5 – 2.8 | 631 Emerald Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Rune 2H Crossbow | 2.514 | 2.476 – 2.7 | 2.086 – 3.195 | 202 | 83% / 13% | 943 | 2.9 | 2.3 – 3.8 | 794 Emerald Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Rune 2H Crossbow | 1.855 | 1.817 – 2.067 | 1.5 – 2.903 | 298.1 | 81% / 1% | 708 | 2.2 | 1.7 – 3 | 696 Emerald Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Rune 2H Crossbow | 1.847 | 1.787 – 2.075 | 1.478 – 3.461 | 339.3 | 83% / 1% | 461 | 1.4 | 1.1 – 2 | 654 Emerald Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Rune 2H Crossbow | 2.691 | 2.632 – 2.946 | 2.185 – 3.808 | 266.2 | 82% / 13% | 1,326 | 4.1 | 3.2 – 5.4 | 729 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Rune 2H Crossbow | 2.234 | 2.185 – 2.468 | 1.803 – 3.169 | 287.2 | 78% / 25% | 5,081 | 15.8 | 12.2 – 21 | 707 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Long-Range | Rune 2H Crossbow | 2.18 | 2.152 – 2.359 | 1.811 – 2.995 | 200.2 | 66% / 22% | 7,997 | 24.8 | 19.6 – 32.4 | 796 Emerald Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Rune 2H Crossbow | 2.477 | 2.438 – 2.675 | 2.049 – 3.296 | 212.3 | 8% / 17% | 2,696 | 8.3 | 6.6 – 10.9 | 784 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Rune 2H Crossbow | 1.968 | 1.929 – 2.142 | 1.606 – 2.712 | 253 | 71% / 19% | 5,416 | 16.8 | 13.1 – 22.1 | 742 Emerald Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Rune 2H Crossbow | 3.038 | 3 – 3.224 | 2.524 – 3.697 | 130.2 | 75% / 21% | 4,152 | 12.9 | 10.2 – 16.7 | 867 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Rune 2H Crossbow | 1.854 | 1.842 – 1.978 | 1.545 – 2.389 | 125.5 | 48% / 29% | 14,192 | 44 | 34.8 – 56.9 | 872 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Rune 2H Crossbow | 2.748 | 2.707 – 2.957 | 2.286 – 3.607 | 196.3 | 71% / 2% | 4,405 | 13.7 | 10.8 – 17.8 | 800 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Rune 2H Crossbow | 2.472 | 2.437 – 2.682 | 2.034 – 3.444 | 227 | 71% / 2% | 5,234 | 16.2 | 12.8 – 21.3 | 769 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Rune 2H Crossbow | 1.591 | 1.569 – 1.714 | 1.329 – 2.204 | 170.5 | 47% / 32% | 10,947 | 33.9 | 26.5 – 44.2 | 826 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Rune 2H Crossbow | 2.534 | 2.5 – 2.699 | 2.107 – 3.182 | 141.7 | 65% / 4% | 24,235 | 75.1 | 59.5 – 97.4 | 856 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Rune 2H Crossbow | 2.227 | 2.201 – 2.36 | 1.855 – 2.728 | 119.3 | 54% / 4% | 17,366 | 53.8 | 42.5 – 69.5 | 878 Emerald Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Rune 2H Crossbow | 2.351 | 2.318 – 2.546 | 1.942 – 3.237 | 215.9 | 66% / 26% | 7,784 | 24.1 | 19 – 31.6 | 780 Emerald Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Rune 2H Crossbow | 2.113 | 2.089 – 2.231 | 1.755 – 2.582 | 108.7 | 56% / 27% | 11,264 | 34.9 | 27.6 – 45 | 889 Emerald Bolts | 0 | Murkwoods |
| Treant | 36 | Long-Range | Rune 2H Crossbow | 1.319 | 1.473 – 2.587 | 1.189 – 3.455 | 67.8 | 76% / 42% | 11,262 | 34.9 | 25.8 – 44.5 | 931 Emerald Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Rune 2H Crossbow | 1.746 | 1.724 – 1.849 | 1.442 – 2.119 | 83.1 | 44% / 31% | 25,813 | 80 | 63.6 – 104 | 915 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Rune 2H Crossbow | 1.697 | 1.68 – 1.8 | 1.408 – 2.091 | 94.9 | 45% / 29% | 15,658 | 48.5 | 38.5 – 62.5 | 903 Emerald Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Rune 2H Crossbow | 3.094 | 3.045 – 3.273 | 2.567 – 3.699 | 132.6 | 83% / 28% | 16,339 | 50.6 | 40.1 – 65.6 | 865 Emerald Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Rune 2H Crossbow | 0.93 | 0.986 – 1.112 | 0.81 – 3.034 | 39.8 | 61% / 31% | 13,580 | 42.1 | 32 – 54.7 | 959 Emerald Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Rune 2H Crossbow | 1.866 | 1.845 – 1.963 | 1.546 – 2.229 | 75 | 42% / 47% | 33,454 | 103.7 | 82.9 – 135.2 | 924 Emerald Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Rune 2H Crossbow | 1.322 | 1.312 – 1.401 | 1.104 – 1.585 | 56.7 | 33% / 33% | 26,054 | 80.7 | 64.9 – 105 | 942 Emerald Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Rune 2H Crossbow | 2.601 | 2.573 – 2.76 | 2.169 – 3.195 | 123.8 | 59% / 31% | 12,243 | 37.9 | 30 – 49.1 | 874 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Rune 2H Crossbow | 1.756 | 1.734 – 1.861 | 1.451 – 2.137 | 86.8 | 41% / 46% | 22,716 | 70.4 | 55.9 – 91.3 | 912 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Rune 2H Crossbow | 1.854 | 1.831 – 1.949 | 1.537 – 2.196 | 74.5 | 46% / 33% | 17,203 | 53.3 | 42.6 – 69.5 | 924 Emerald Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Rune 2H Crossbow | 1.653 | 1.635 – 1.747 | 1.372 – 2.008 | 70.8 | 38% / 48% | 26,734 | 82.8 | 66.4 – 107.9 | 928 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Rune 2H Crossbow | 2.644 | 2.613 – 2.791 | 2.192 – 3.218 | 103 | 58% / 38% | 30,127 | 93.4 | 73.9 – 120.4 | 895 Emerald Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Rune 2H Crossbow | 1.136 | 1.121 – 1.185 | 0.928 – 1.324 | 17.8 | 27% / 61% | 42,894 | 132.9 | 107.6 – 174.4 | 982 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Rune 2H Crossbow | 2.176 | 2.155 – 2.284 | 1.808 – 2.557 | 52.8 | 47% / 6% | 45,225 | 140.2 | 112.6 – 182.7 | 946 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Rune 2H Crossbow | 1.441 | 1.427 – 1.524 | 1.198 – 1.726 | 66.2 | 36% / 34% | 25,107 | 77.8 | 62.5 – 101.1 | 933 Emerald Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Rune 2H Crossbow | 2.405 | 2.373 – 2.535 | 1.985 – 2.875 | 85.9 | 55% / 55% | 43,790 | 135.7 | 107.8 – 176.1 | 912 Emerald Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Rune 2H Crossbow | 0.638 | 0.674 – 0.758 | 0.554 – 1.811 | 32.8 | 38% / 51% | 45,643 | 141.4 | 110 – 184.5 | 967 Emerald Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Rune 2H Crossbow | 2.372 | 2.341 – 2.497 | 1.958 – 2.831 | 87.2 | 5% / 38% | 17,640 | 54.7 | 43.4 – 70.9 | 911 Emerald Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Rune 2H Crossbow | 0.598 | 0.663 – 1.97 | 0.536 – 2.564 | 21.4 | 58% / 33% | 16,391 | 50.8 | 39.1 – 65.3 | 978 Emerald Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Rune 2H Crossbow | 1.888 | 1.868 – 1.994 | 1.569 – 2.24 | 63.9 | 42% / 52% | 27,661 | 85.7 | 68.9 – 111.3 | 935 Emerald Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Rune 2H Crossbow | 1.431 | 1.423 – 1.517 | 1.186 – 1.708 | 48.4 | 35% / 34% | 26,816 | 83.1 | 66.8 – 108.6 | 951 Emerald Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Rune 2H Crossbow | 0.507 | 0.537 – 0.601 | 0.439 – 1.385 | 23.3 | 31% / 36% | 37,851 | 117.3 | 93.2 – 153 | 976 Emerald Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Rune 2H Crossbow | 1.224 | 1.216 – 1.291 | 1.014 – 1.454 | 37.5 | 26% / 62% | 53,718 | 166.5 | 133.6 – 218.3 | 962 Emerald Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Rune 2H Crossbow | 0.603 | 0.634 – 0.705 | 0.521 – 1.598 | 21 | 36% / 41% | 31,014 | 96.1 | 76.7 – 125.4 | 979 Emerald Bolts | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Rune 2H Crossbow | 1.246 | 1.239 – 1.318 | 1.032 – 1.483 | 44.5 | 3% / 38% | 28,850 | 89.4 | 71.8 – 117 | 955 Emerald Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Rune 2H Crossbow | 0.567 | 0.595 – 0.659 | 0.49 – 1.512 | 22.1 | 34% / 43% | 51,817 | 160.6 | 127.9 – 209.4 | 978 Emerald Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Rune 2H Crossbow | 1.584 | 1.57 – 1.661 | 1.304 – 1.854 | 31.3 | 38% / 49% | 40,975 | 127 | 102.1 – 166.4 | 968 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Rune 2H Crossbow | 1.668 | 1.657 – 1.766 | 1.382 – 1.984 | 47.6 | 37% / 57% | 53,429 | 165.6 | 133 – 216.5 | 951 Emerald Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Rune 2H Crossbow | 0.734 | 0.732 – 0.783 | 0.611 – 0.901 | 33.7 | 17% / 59% | 72,299 | 224 | 180 – 294.1 | 966 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Rune 2H Crossbow | 1.376 | 1.364 – 1.445 | 1.139 – 1.613 | 38.5 | 32% / 46% | 39,569 | 122.6 | 98.4 – 160.7 | 961 Emerald Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Rune 2H Crossbow | 0.292 | 0.291 – 0.309 | 0.242 – 0.348 | 9.4 | 7% / 4% | 46,527 | 144.2 | 116.4 – 188.6 | 990 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Rune 2H Crossbow | 0.754 | 0.797 – 0.893 | 0.654 – 2.268 | 27.7 | 44% / 45% | 43,136 | 133.7 | 104.8 – 174.5 | 972 Emerald Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Rune 2H Crossbow | 1.83 | 1.823 – 1.952 | 1.524 – 2.347 | 117.7 | 44% / 52% | 53,173 | 164.8 | 130.2 – 212.9 | 880 Emerald Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Rune 2H Crossbow | 0.771 | 0.855 – 2.493 | 0.69 – 3.224 | 20.6 | 61% / 45% | 26,946 | 83.5 | 64.4 – 107.4 | 979 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Rune 2H Crossbow | 1.075 | 1.068 – 1.131 | 0.891 – 1.269 | 29.4 | 26% / 43% | 48,685 | 150.9 | 121.4 – 197.5 | 970 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Rune 2H Crossbow | 1.572 | 1.556 – 1.65 | 1.297 – 1.836 | 27.3 | 34% / 69% | 80,049 | 248.1 | 199.7 – 324.3 | 972 Emerald Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Rune 2H Crossbow | 2.357 | 2.334 – 2.48 | 1.964 – 2.773 | 59.4 | 49% / 5% | 32,238 | 99.9 | 80.3 – 129.7 | 939 Emerald Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Rune 2H Crossbow | 1.049 | 1.043 – 1.104 | 0.869 – 1.242 | 28.1 | 23% / 61% | 76,072 | 235.7 | 189.7 – 308.3 | 971 Emerald Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Rune 2H Crossbow | 0.406 | 0.426 – 0.472 | 0.35 – 1.165 | 13.4 | 26% / 45% | 51,224 | 158.7 | 127.2 – 207.2 | 986 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Rune 2H Crossbow | 1.661 | 1.646 – 1.742 | 1.371 – 1.946 | 37.5 | 37% / 68% | 75,219 | 233.1 | 187.1 – 305.6 | 962 Emerald Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Rune 2H Crossbow | 0.171 | 0.189 – 1.242 | 0.152 – 1.632 | 4.2 | 36% / 51% | 70,997 | 220 | 174.3 – 284.2 | 996 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Rune 2H Crossbow | 1.955 | 1.933 – 2.046 | 1.61 – 2.276 | 31.4 | 39% / 5% | 52,200 | 161.8 | 130.1 – 212.1 | 968 Emerald Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Rune 2H Crossbow | 1.255 | 1.243 – 1.318 | 1.036 – 1.466 | 26.4 | 3% / 58% | 54,303 | 168.3 | 135.5 – 220 | 973 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Rune 2H Crossbow | 0.611 | 0.674 – 2.145 | 0.547 – 2.804 | 14.3 | 57% / 69% | 64,022 | 198.4 | 154.6 – 255.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Rune 2H Crossbow | 0.39 | 0.431 – 1.279 | 0.348 – 1.678 | 10 | 37% / 49% | 59,609 | 184.7 | 146.6 – 238.9 | 990 Emerald Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Rune 2H Crossbow | 1.049 | 1.154 – 1.986 | 0.94 – 2.603 | 21.4 | 48% / 59% | 69,729 | 216.1 | 171.2 – 280.3 | 978 Emerald Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Rune 2H Crossbow | 0.462 | 0.481 – 0.533 | 0.397 – 1.014 | 9.7 | 23% / 51% | 74,072 | 229.5 | 185.4 – 299.8 | 990 Emerald Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Rune 2H Crossbow | 0.927 | 0.967 – 1.067 | 0.8 – 2.238 | 19.5 | 42% / 56% | 67,857 | 210.3 | 168.4 – 274.6 | 980 Emerald Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Rune 2H Crossbow | 0.484 | 0.505 – 0.56 | 0.417 – 1.121 | 10.2 | 23% / 67% | 78,271 | 242.6 | 195.9 – 316.8 | 990 Emerald Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Rune 2H Crossbow | 2.018 | 1.999 – 2.123 | 1.671 – 2.366 | 43.2 | 41% / 56% | 61,643 | 191 | 153.4 – 250 | 956 Emerald Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Rune 2H Crossbow | 0.694 | 0.683 – 0.724 | 0.565 – 0.805 | 8.1 | 19% / 65% | 76,816 | 238 | 192.2 – 311.2 | 992 Emerald Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Rune 2H Crossbow | 0.811 | 0.8 – 0.849 | 0.666 – 0.949 | 15.3 | 2% / 61% | 100,404 | 311.1 | 251.6 – 408.6 | 984 Emerald Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Rune 2H Crossbow | 0.728 | 0.759 – 0.842 | 0.627 – 1.781 | 14.6 | 34% / 57% | 72,193 | 223.7 | 179.9 – 292 | 985 Emerald Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Rune 2H Crossbow | 0.825 | 0.816 – 0.863 | 0.678 – 0.965 | 17.7 | 2% / 53% | 78,885 | 244.4 | 197.8 – 320.8 | 982 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Rune 2H Crossbow | 1.173 | 1.157 – 1.226 | 0.963 – 1.369 | 17.7 | 26% / 75% | 111,600 | 345.8 | 279.8 – 453.8 | 982 Emerald Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Rune 2H Crossbow | 0.76 | 0.75 – 0.795 | 0.623 – 0.888 | 14 | 17% / 72% | 112,548 | 348.8 | 282 – 457.6 | 986 Emerald Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Rune 2H Crossbow | 0.173 | 0.191 – 1.632 | 0.153 – 2.134 | 3.2 | 43% / 75% | 112,076 | 347.3 | 274.9 – 448.2 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Rune 2H Crossbow | 0.751 | 0.742 – 0.787 | 0.616 – 0.881 | 13.1 | 16% / 73% | 108,001 | 334.7 | 270.5 – 438.9 | 987 Emerald Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Rune 2H Crossbow | 1.316 | 1.305 – 1.38 | 1.086 – 1.538 | 23.2 | 29% / 72% | 111,421 | 345.3 | 278.5 – 452 | 976 Emerald Bolts | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Rune 2H Crossbow | 0.562 | 0.554 – 0.587 | 0.458 – 0.655 | 9.2 | 14% / 61% | 93,157 | 288.7 | 233.1 – 377.5 | 991 Emerald Bolts | 0.96 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Rune 2H Crossbow | 1.417 | 1.403 – 1.485 | 1.17 – 1.655 | 22.8 | 29% / 61% | 68,660 | 212.8 | 171.7 – 278.6 | 977 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Rune 2H Crossbow | 0.544 | 0.536 – 0.568 | 0.445 – 0.634 | 8.1 | 14% / 62% | 115,968 | 359.4 | 290.1 – 469.8 | 992 Emerald Bolts | 0.39 | Desert Plains |
| Sea Drake | 70 | Long-Range | Rune 2H Crossbow | 0.348 | 0.344 – 0.364 | 0.284 – 0.406 | 3.7 | 9% / 58% | 101,008 | 313 | 252.4 – 409.3 | 996 Emerald Bolts | 0.33 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Rune 2H Crossbow | 0.015 | 0.017 – 1.291 | 0.013 – 1.7 | 0.2 | 39% / 66% | 100,584 | 311.7 | 250.1 – 404 | 1,000 Emerald Bolts | 1.41 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Rune 2H Crossbow | 0.72 | 0.71 – 0.751 | 0.589 – 0.84 | 11.2 | 18% / 58% | 91,981 | 285 | 230.4 – 373.3 | 989 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Rune 2H Crossbow | 1.348 | 1.329 – 1.406 | 1.102 – 1.569 | 19.7 | 28% / 63% | 77,056 | 238.8 | 193.2 – 313.1 | 980 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Rune 2H Crossbow | 1.054 | 1.04 – 1.098 | 0.86 – 1.224 | 14.6 | 26% / 64% | 107,338 | 332.6 | 268.9 – 436.6 | 985 Emerald Bolts | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Rune 2H Crossbow | 1.285 | 1.268 – 1.344 | 1.056 – 1.5 | 16.9 | 27% / 63% | 79,448 | 246.2 | 199.2 – 323.2 | 983 Emerald Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Rune 2H Crossbow | 0.541 | 0.534 – 0.565 | 0.44 – 0.629 | 7.6 | 13% / 64% | 136,757 | 423.8 | 342.1 – 554.1 | 992 Emerald Bolts | 10.06 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Rune 2H Crossbow | 1.219 | 1.202 – 1.271 | 0.994 – 1.417 | 12.5 | 26% / 64% | 82,582 | 255.9 | 206.8 – 335.4 | 987 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.933 | 0 – 1.224 | — | 33% / 72% |  |  | 230.8 – 382.7 | 0 Emerald Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Rune 2H Crossbow | 1.255 | 1.235 – 1.309 | 1.026 – 1.458 | 16.3 | 26% / 69% | 104,860 | 324.9 | 262.8 – 426.7 | 983 Emerald Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Rune 2H Crossbow | 0.775 | 0.76 – 0.803 | 0.63 – 0.9 | 2.7 | 19% / 73% | 96,281 | 298.4 | 240.6 – 389.8 | 997 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Rune 2H Crossbow | 0.858 | 0.845 – 0.895 | 0.699 – 0.995 | 8.5 | 2% / 79% | 143,301 | 444.1 | 358.6 – 580.5 | 991 Emerald Bolts | 2.96 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Rune 2H Crossbow | 1.409 | 1.395 – 1.476 | 1.163 – 1.647 | 22.6 | 32% / 77% | 142,626 | 442 | 356.7 – 578.7 | 977 Emerald Bolts | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Rune 2H Crossbow | 0.586 | 0.608 – 0.675 | 0.505 – 1.253 | 8.1 | 24% / 71% | 119,581 | 370.6 | 299 – 484.2 | 992 Emerald Bolts | 2.67 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Rune 2H Crossbow | 1.34 | 1.323 – 1.397 | 1.094 – 1.564 | 15 | 29% / 7% | 158,564 | 491.4 | 397.3 – 645.2 | 985 Emerald Bolts | 19.91 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.917 | 0 – 1.199 | — | 31% / 71% |  |  | 392.3 – 650.6 | 0 Emerald Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Rune 2H Crossbow | 0.66 | 0.685 – 0.76 | 0.568 – 1.423 | 9.4 | 28% / 69% | 106,666 | 330.5 | 266.9 – 431.6 | 990 Emerald Bolts | 0.05 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Rune 2H Crossbow | 0.509 | 0.562 – 0.944 | 0.453 – 1.249 | 7.3 | 26% / 76% | 126,981 | 393.5 | 317.4 – 514 | 992 Emerald Bolts | 1.55 | Dreary Barrens |
| Vampire | 79 | Long-Range | Rune 2H Crossbow | 0.653 | 0.643 – 0.681 | 0.532 – 0.758 | 9.5 | 16% / 67% | 116,886 | 362.2 | 292.5 – 473.8 | 990 Emerald Bolts | 4.24 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Rune 2H Crossbow | 1.008 | 0.994 – 1.052 | 0.821 – 1.17 | 8.6 | 23% / 72% | 142,064 | 440.2 | 355.5 – 575.5 | 991 Emerald Bolts | 14.51 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Rune 2H Crossbow | 0.468 | 0.46 – 0.488 | 0.381 – 0.543 | 4 | 11% / 79% | 154,811 | 479.7 | 386.9 – 627.4 | 996 Emerald Bolts | 23.97 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Rune 2H Crossbow | 0.42 | 0.413 – 0.437 | 0.341 – 0.487 | 3.6 | 11% / 85% | 205,863 | 637.9 | 514.5 – 831.1 | 996 Emerald Bolts | 42.98 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Rune 2H Crossbow | 0.457 | 0.505 – 1.098 | 0.407 – 1.451 | 6.4 | 3% / 76% | 159,630 | 494.7 | 398.9 – 645.7 | 994 Emerald Bolts | 4.91 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Rune 2H Crossbow | 0.653 | 0.675 – 0.744 | 0.562 – 1.114 | 5.6 | 22% / 73% | 40,505 | 125.5 | 101.2 – 164.2 | 994 Emerald Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Rune 2H Crossbow | 2.196 | 2.159 – 2.285 | 1.793 – 2.548 | 22.6 | 54% / 81% | 188,630 | 584.5 | 471.8 – 765.4 | 977 Emerald Bolts | 23.61 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Rune 2H Crossbow | 0.6 | 0.589 – 0.624 | 0.488 – 0.696 | 6.4 | 16% / 69% | 181,386 | 562.1 | 453.6 – 735.1 | 993 Emerald Bolts | 47.05 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.933 | 0 – 1.228 | — | 3% / 72% |  |  | 334.1 – 553 | 0 Emerald Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Rune 2H Crossbow | 0.631 | 0.619 – 0.655 | 0.514 – 0.733 | 5.8 | 17% / 72% | 167,900 | 520.3 | 419.8 – 680.6 | 994 Emerald Bolts | 53.37 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Rune 2H Crossbow | 0.042 | 0.047 – 0.394 | 0.038 – 0.502 | 0.1 | 16% / 74% | 174,220 | 539.9 | 434.5 – 705.4 | 1,000 Emerald Bolts | 45.28 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Rune 2H Crossbow | 0.553 | 0.567 – 0.616 | 0.476 – 0.8 | 2.6 | 19% / 77% | 163,982 | 508.2 | 409.4 – 663.9 | 997 Emerald Bolts | 31.87 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Rune 2H Crossbow | 0.526 | 0.546 – 0.606 | 0.454 – 1.095 | 7 | 22% / 7% | 137,367 | 425.7 | 343.3 – 556.6 | 993 Emerald Bolts | 18.21 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Rune 2H Crossbow | 1.363 | 1.341 – 1.421 | 1.112 – 1.581 | 12.5 | 31% / 74% | 186,273 | 577.2 | 466.5 – 756.6 | 987 Emerald Bolts | 41.48 | Windy Plains |
| Black Dragon | 85 | Long-Range | Rune 2H Crossbow | 0.65 | 0.64 – 0.677 | 0.529 – 0.754 | 5.7 | 16% / 82% | 184,055 | 570.4 | 460.2 – 744.7 | 994 Emerald Bolts | 52.64 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Rune 2H Crossbow | 0.631 | 0.62 – 0.657 | 0.513 – 0.733 | 5.3 | 16% / 8% | 217,937 | 675.4 | 544.9 – 883.5 | 995 Emerald Bolts | 52.15 | Windy Plains |
| Blood Imp | 86 | Long-Range | Rune 2H Crossbow | 0.393 | 0.386 – 0.409 | 0.319 – 0.456 | 3.4 | 11% / 73% | 167,137 | 517.9 | 417.7 – 677.1 | 996 Emerald Bolts | 20.46 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Rune 2H Crossbow | 0.725 | 0.712 – 0.754 | 0.589 – 0.841 | 6 | 17% / 74% | 158,999 | 492.7 | 397.6 – 644.5 | 994 Emerald Bolts | 38.42 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Rune 2H Crossbow | 0.545 | 0.536 – 0.568 | 0.443 – 0.632 | 4.2 | 16% / 74% | 178,494 | 553.1 | 446.2 – 723.5 | 996 Emerald Bolts | 64.27 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Rune 2H Crossbow | 0.306 | 0.301 – 0.319 | 0.249 – 0.355 | 2.3 | 9% / 72% | 185,728 | 575.5 | 464 – 751.8 | 998 Emerald Bolts | 58.17 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Rune 2H Crossbow | 0.58 | 0.57 – 0.604 | 0.471 – 0.673 | 4.3 | 15% / 82% | 192,364 | 596.1 | 480.8 – 778.2 | 996 Emerald Bolts | 61.62 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Rune 2H Crossbow | 0.291 | 0.285 – 0.302 | 0.236 – 0.338 | 1.9 | 9% / 72% | 191,138 | 592.3 | 477.5 – 773.5 | 998 Emerald Bolts | 71.13 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Rune 2H Crossbow | 0.37 | 0.363 – 0.385 | 0.3 – 0.429 | 3 | 11% / 69% | 193,190 | 598.7 | 482.8 – 782.4 | 997 Emerald Bolts | 75.7 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Rune 2H Crossbow | 0.352 | 0.345 – 0.366 | 0.286 – 0.409 | 2.3 | 9% / 82% | 205,251 | 636 | 512.8 – 830.4 | 998 Emerald Bolts | 65.71 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Rune 2H Crossbow | 0.647 | 0.635 – 0.671 | 0.526 – 0.751 | 4.3 | 16% / 75% | 180,031 | 557.9 | 450 – 729.8 | 996 Emerald Bolts | 49.14 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Rune 2H Crossbow | 0.528 | 0.518 – 0.549 | 0.429 – 0.612 | 4.2 | 14% / 79% | 191,918 | 594.7 | 479.7 – 777.9 | 996 Emerald Bolts | 69.53 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Rune 2H Crossbow | 0.476 | 0.466 – 0.493 | 0.387 – 0.553 | 0.9 | 13% / 85% | 192,943 | 597.9 | 481.9 – 778.9 | 999 Emerald Bolts | 62.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Rune 2H Crossbow | 0.92 | 0.904 – 0.956 | 0.749 – 1.067 | 7 | 22% / 74% | 177,473 | 550 | 443.9 – 719.1 | 993 Emerald Bolts | 56.68 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Rune 2H Crossbow | 0.345 | 0.339 – 0.359 | 0.28 – 0.4 | 2.6 | 1% / 70% | 203,567 | 630.8 | 508.6 – 824.2 | 997 Emerald Bolts | 88.67 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Rune 2H Crossbow | 0.525 | 0.514 – 0.544 | 0.426 – 0.609 | 1.8 | 14% / 79% | 166,046 | 514.5 | 414.8 – 671.9 | 998 Emerald Bolts | 30.74 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Rune 2H Crossbow | 0.372 | 0.365 – 0.387 | 0.302 – 0.432 | 2.7 | 11% / 7% | 205,676 | 637.4 | 513.9 – 832.8 | 997 Emerald Bolts | 91.69 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Rune 2H Crossbow | 0.342 | 0.336 – 0.356 | 0.278 – 0.397 | 3 | 9% / 82% | 269,325 | 834.6 | 673 – 1,089.5 | 997 Emerald Bolts | 128.53 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.584 | 0 – 0.766 | — | 22% / 79% |  |  | 420.2 – 698.5 | 0 Emerald Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.408 | 0 – 0.535 | — | 14% / 76% |  |  | 445 – 738.8 | 0 Emerald Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Rune 2H Crossbow | 0.519 | 0.508 – 0.538 | 0.421 – 0.602 | 1.6 | 14% / 84% | 183,524 | 568.7 | 458.4 – 742.5 | 998 Emerald Bolts | 53.35 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Rune 2H Crossbow | 0.757 | 0.746 – 0.789 | 0.615 – 0.879 | 6.2 | 18% / 77% | 139,450 | 432.1 | 348.7 – 565.2 | 994 Emerald Bolts | 8.88 | Storm Valley |
| Storm Fang | 92 | Long-Range | Rune 2H Crossbow | 0.347 | 0.341 – 0.361 | 0.282 – 0.403 | 3 | 1% / 75% | 213,794 | 662.5 | 534.2 – 865.9 | 997 Emerald Bolts | 69.21 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Rune 2H Crossbow | 0.561 | 0.552 – 0.585 | 0.456 – 0.65 | 5.2 | 14% / 83% | 206,331 | 639.4 | 515.9 – 834.8 | 995 Emerald Bolts | 55.95 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Rune 2H Crossbow | 0.411 | 0.404 – 0.428 | 0.334 – 0.477 | 3.4 | 11% / 82% | 239,425 | 741.9 | 598.3 – 968.6 | 996 Emerald Bolts | 115.95 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Rune 2H Crossbow | 0.48 | 0.472 – 0.5 | 0.39 – 0.557 | 4.1 | 14% / 76% | 191,979 | 594.9 | 479.9 – 778.1 | 996 Emerald Bolts | 104.38 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Rune 2H Crossbow | 0.281 | 0.277 – 0.293 | 0.229 – 0.326 | 2.5 | 8% / 74% | 186,796 | 578.9 | 466.7 – 756.2 | 998 Emerald Bolts | 54.64 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Rune 2H Crossbow | 0.102 | 0.113 – 0.964 | 0.091 – 1.275 | 1.1 | 29% / 82% | 183,724 | 569.3 | 457.9 – 740.8 | 999 Emerald Bolts | 69.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Rune 2H Crossbow | 0.112 | 0.124 – 1.227 | 0.1 – 1.624 | 1.1 | 34% / 75% | 158,706 | 491.8 | 395.5 – 642 | 999 Emerald Bolts | 50.88 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Rune 2H Crossbow | 0.728 | 0.717 – 0.759 | 0.592 – 0.845 | 5.9 | 17% / 77% | 214,469 | 664.6 | 536.3 – 869.3 | 994 Emerald Bolts | 91.69 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Rune 2H Crossbow | 0.454 | 0.445 – 0.47 | 0.369 – 0.527 | 2.3 | 14% / 76% | 174,239 | 539.9 | 435.3 – 705.3 | 998 Emerald Bolts | 58.46 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Rune 2H Crossbow | 0 | 0 – 0.845 | 0 – 1.109 | — | 29% / 74% |  |  | 418.3 – 692.8 | 0 Emerald Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Rune 2H Crossbow | 0.001 | 0.001 – 0.615 | 0.001 – 0.814 | 0 | 19% / 81% | 183,629 | 569 | 457.4 – 743.5 | 1,000 Emerald Bolts | 71.11 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Rune 2H Crossbow | 0.017 | 0.019 – 1.161 | 0.015 – 1.531 | 0.1 | 33% / 75% | 129,841 | 402.4 | 323.4 – 525.2 | 1,000 Emerald Bolts | 16.43 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Rune 2H Crossbow | 0.26 | 0.255 – 0.269 | 0.211 – 0.302 | 1.4 | 8% / 74% | 218,943 | 678.5 | 546.9 – 886.1 | 999 Emerald Bolts | 98.2 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Rune 2H Crossbow | 0.577 | 0.566 – 0.598 | 0.469 – 0.67 | 3.5 | 14% / 77% | 204,514 | 633.8 | 511.1 – 828.6 | 996 Emerald Bolts | 69.3 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Rune 2H Crossbow | 0.386 | 0.378 – 0.4 | 0.314 – 0.448 | 2.3 | 11% / 82% | 184,315 | 571.2 | 460.5 – 745.7 | 998 Emerald Bolts | 32.31 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Rune 2H Crossbow | 0.568 | 0.557 – 0.589 | 0.462 – 0.659 | 2.8 | 14% / 77% | 179,337 | 555.7 | 448.1 – 726.2 | 997 Emerald Bolts | 61.94 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Rune 2H Crossbow | 0.572 | 0.559 – 0.591 | 0.464 – 0.662 | 0.4 | 15% / 81% | 113,650 | 352.2 | 283.8 – 460.1 | 1,000 Emerald Bolts | 20.96 | Kraken's Domain (dungeon) |

### Mốc 70

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Redwood Bow | 1.075 | 1.036 – 1.249 | 0.802 – 3.964 | 483.7 | 93% / 3% | 28 | 0 | 0 – 0.1 | 608 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Redwood Bow | 1.081 | 1.042 – 1.256 | 0.805 – 4.387 | 486.3 | 92% / 3% | 24 | 0 | 0 – 0 | 605 Dawnsteel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Redwood Bow | 1.093 | 1.054 – 1.273 | 0.812 – 4.779 | 491.7 | 92% / 2% | 11 | 0 | 0 – 0 | 598 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Redwood Bow | 1.964 | 1.878 – 2.244 | 1.489 – 4.188 | 441.9 | 91% / 4% | 96 | 0.1 | 0.1 – 0.1 | 659 Dawnsteel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Redwood Bow | 1.991 | 1.909 – 2.282 | 1.508 – 4.628 | 448 | 91% / 4% | 51 | 0.1 | 0 – 0.1 | 652 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Redwood Bow | 2.331 | 2.24 – 2.634 | 1.785 – 4.349 | 419.6 | 91% / 5% | 121 | 0.1 | 0.1 – 0.2 | 687 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Redwood Bow | 2.793 | 2.685 – 3.168 | 2.139 – 5.285 | 418.9 | 9% / 4% | 67 | 0.1 | 0.1 – 0.1 | 688 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Redwood Bow | 2.213 | 2.162 – 2.514 | 1.719 – 4.229 | 398.4 | 85% / 7% | 377 | 0.4 | 0.3 – 0.6 | 713 Dawnsteel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Redwood Bow | 2.938 | 2.859 – 3.303 | 2.276 – 4.559 | 377.7 | 89% / 7% | 243 | 0.3 | 0.2 – 0.4 | 738 Dawnsteel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Redwood Bow | 2.612 | 2.548 – 2.957 | 2.027 – 4.749 | 391.7 | 85% / 1% | 484 | 0.6 | 0.4 – 0.8 | 721 Dawnsteel Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Redwood Bow | 4.135 | 4.037 – 4.452 | 3.401 – 5.256 | 232.6 | 87% / 11% | 695 | 0.8 | 0.6 – 1 | 915 Dawnsteel Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Redwood Bow | 3.077 | 2.979 – 3.432 | 2.447 – 4.607 | 346.1 | 84% / 8% | 510 | 0.6 | 0.4 – 0.8 | 777 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Redwood Bow | 2.998 | 2.922 – 3.39 | 2.325 – 5.301 | 385.4 | 86% / 8% | 290 | 0.3 | 0.2 – 0.5 | 728 Dawnsteel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Redwood Bow | 4.314 | 4.224 – 4.773 | 3.49 – 6.047 | 298.6 | 84% / 11% | 892 | 1 | 0.8 – 1.4 | 835 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Redwood Bow | 3.434 | 3.353 – 3.796 | 2.779 – 5.02 | 309 | 78% / 2% | 3,708 | 4.2 | 3.2 – 5.7 | 822 Dawnsteel Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Redwood Bow | 3.685 | 3.624 – 4.007 | 3.033 – 5.113 | 236.9 | 71% / 18% | 5,698 | 6.4 | 5 – 8.5 | 910 Dawnsteel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Redwood Bow | 4.138 | 4.05 – 4.475 | 3.382 – 5.419 | 248.3 | 85% / 14% | 1,967 | 2.2 | 1.7 – 2.9 | 896 Dawnsteel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Redwood Bow | 3.269 | 3.205 – 3.62 | 2.636 – 4.617 | 294.2 | 78% / 16% | 3,933 | 4.5 | 3.4 – 6 | 840 Dawnsteel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Redwood Bow | 5.16 | 5.055 – 5.448 | 4.291 – 6.226 | 154.8 | 78% / 17% | 2,891 | 3.3 | 2.6 – 4.2 | 1,011 Dawnsteel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Redwood Bow | 3.701 | 3.638 – 3.951 | 3.09 – 4.639 | 175.3 | 6% / 24% | 10,060 | 11.4 | 8.9 – 14.8 | 986 Dawnsteel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Redwood Bow | 4.633 | 4.557 – 5.01 | 3.809 – 6.086 | 231.7 | 77% / 17% | 3,061 | 3.5 | 2.7 – 4.5 | 917 Dawnsteel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Redwood Bow | 4.123 | 4.033 – 4.511 | 3.349 – 5.799 | 265 | 77% / 17% | 3,616 | 4.1 | 3.2 – 5.4 | 876 Dawnsteel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Redwood Bow | 3.05 | 3.006 – 3.311 | 2.509 – 4.242 | 228.8 | 59% / 27% | 7,681 | 8.7 | 6.8 – 11.4 | 920 Dawnsteel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Redwood Bow | 4.096 | 4.025 – 4.352 | 3.422 – 5.104 | 160.3 | 65% / 33% | 18,105 | 20.5 | 16 – 26.6 | 1,004 Dawnsteel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Redwood Bow | 3.971 | 3.911 – 4.222 | 3.31 – 4.923 | 148.9 | 62% / 32% | 12,742 | 14.4 | 11.4 – 18.7 | 1,018 Dawnsteel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Redwood Bow | 3.865 | 3.792 – 4.2 | 3.158 – 5.54 | 248.4 | 73% / 21% | 5,504 | 6.2 | 4.8 – 8.2 | 896 Dawnsteel Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Redwood Bow | 4.136 | 4.063 – 4.39 | 3.444 – 5.015 | 148.9 | 69% / 22% | 8,310 | 9.4 | 7.4 – 12.2 | 1,018 Dawnsteel Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Redwood Bow | 2.073 | 2.304 – 4.163 | 1.861 – 5.524 | 74.6 | 76% / 34% | 8,506 | 9.6 | 7.1 – 12.2 | 1,109 Dawnsteel Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Redwood Bow | 3.812 | 3.761 – 4.047 | 3.167 – 4.608 | 127.1 | 62% / 26% | 19,013 | 21.5 | 17 – 27.8 | 1,045 Dawnsteel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Redwood Bow | 3.253 | 3.212 – 3.453 | 2.708 – 3.96 | 127.3 | 54% / 24% | 11,823 | 13.4 | 10.6 – 17.3 | 1,044 Dawnsteel Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Redwood Bow | 5.032 | 4.934 – 5.296 | 4.184 – 6.007 | 151 | 84% / 23% | 12,523 | 14.2 | 11.2 – 18.4 | 1,015 Dawnsteel Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Redwood Bow | 1.768 | 1.868 – 2.114 | 1.544 – 5.468 | 53 | 69% / 25% | 9,940 | 11.2 | 8.4 – 14.6 | 1,135 Dawnsteel Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Redwood Bow | 3.824 | 3.774 – 4.037 | 3.174 – 4.608 | 107.5 | 55% / 38% | 24,644 | 27.9 | 22 – 36 | 1,068 Dawnsteel Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Redwood Bow | 2.657 | 2.628 – 2.809 | 2.198 – 3.211 | 79.7 | 41% / 28% | 20,035 | 22.6 | 18.1 – 29.5 | 1,102 Dawnsteel Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Redwood Bow | 4.749 | 4.669 – 5.046 | 3.97 – 5.838 | 158.3 | 68% / 25% | 8,755 | 9.9 | 7.8 – 12.9 | 1,006 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Redwood Bow | 3.565 | 3.528 – 3.782 | 2.973 – 4.378 | 123.4 | 54% / 38% | 16,654 | 18.8 | 14.9 – 24.4 | 1,049 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Redwood Bow | 3.908 | 3.852 – 4.129 | 3.245 – 4.712 | 109.9 | 63% / 27% | 12,832 | 14.5 | 11.4 – 18.7 | 1,066 Dawnsteel Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Redwood Bow | 3.471 | 3.432 – 3.662 | 2.88 – 4.227 | 104.1 | 51% / 39% | 19,728 | 22.3 | 17.6 – 28.8 | 1,073 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Redwood Bow | 4.668 | 4.603 – 4.951 | 3.878 – 5.632 | 127.3 | 63% / 31% | 21,852 | 24.7 | 19.5 – 32 | 1,044 Dawnsteel Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Redwood Bow | 2.546 | 2.518 – 2.655 | 2.093 – 2.97 | 27.9 | 37% / 54% | 34,906 | 39.5 | 31.8 – 51.6 | 1,166 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Redwood Bow | 3.524 | 3.489 – 3.689 | 2.936 – 4.107 | 59.8 | 46% / 52% | 36,817 | 41.6 | 33.5 – 54 | 1,127 Dawnsteel Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Redwood Bow | 2.864 | 2.831 – 3.028 | 2.367 – 3.479 | 92 | 45% / 28% | 19,270 | 21.8 | 17.3 – 28.1 | 1,087 Dawnsteel Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Redwood Bow | 3.973 | 3.897 – 4.162 | 3.282 – 4.71 | 99.3 | 55% / 46% | 34,222 | 38.7 | 30.7 – 49.9 | 1,078 Dawnsteel Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Redwood Bow | 1.395 | 1.476 – 1.679 | 1.219 – 3.75 | 50.2 | 5% / 42% | 34,528 | 39 | 29.8 – 50.9 | 1,139 Dawnsteel Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Redwood Bow | 4.635 | 4.574 – 4.904 | 3.849 – 5.596 | 119.2 | 61% / 31% | 12,718 | 14.4 | 11.4 – 18.6 | 1,054 Dawnsteel Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Redwood Bow | 0.963 | 1.073 – 3.584 | 0.863 – 4.62 | 24.1 | 64% / 28% | 12,841 | 14.5 | 10.9 – 18.6 | 1,170 Dawnsteel Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Redwood Bow | 3.715 | 3.658 – 3.896 | 3.063 – 4.417 | 88 | 52% / 43% | 20,899 | 23.6 | 18.8 – 30.6 | 1,092 Dawnsteel Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Redwood Bow | 2.811 | 2.78 – 2.967 | 2.332 – 3.33 | 66.6 | 43% / 28% | 20,686 | 23.4 | 18.8 – 30.4 | 1,119 Dawnsteel Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Redwood Bow | 1.075 | 1.135 – 1.265 | 0.934 – 2.82 | 34.5 | 4% / 3% | 29,591 | 33.5 | 26.1 – 43.7 | 1,158 Dawnsteel Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Redwood Bow | 2.68 | 2.654 – 2.822 | 2.231 – 3.152 | 57.4 | 36% / 54% | 43,533 | 49.2 | 39.6 – 64 | 1,130 Dawnsteel Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Redwood Bow | 1.52 | 1.597 – 1.759 | 1.317 – 3.846 | 37 | 54% / 34% | 23,760 | 26.9 | 20.9 – 35.1 | 1,155 Dawnsteel Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Redwood Bow | 2.549 | 2.522 – 2.691 | 2.118 – 3.016 | 63.7 | 38% / 32% | 22,368 | 25.3 | 20.3 – 32.8 | 1,122 Dawnsteel Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Redwood Bow | 1.435 | 1.511 – 1.668 | 1.243 – 3.635 | 39.1 | 52% / 35% | 39,694 | 44.9 | 34.9 – 58.7 | 1,152 Dawnsteel Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Redwood Bow | 3.862 | 3.816 – 4.017 | 3.171 – 4.475 | 53.5 | 56% / 4% | 31,362 | 35.5 | 28.5 – 46.2 | 1,135 Dawnsteel Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Redwood Bow | 3.419 | 3.372 – 3.582 | 2.834 – 4.007 | 68.4 | 46% / 49% | 42,078 | 47.6 | 38.2 – 61.9 | 1,116 Dawnsteel Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Redwood Bow | 1.633 | 1.623 – 1.733 | 1.365 – 1.993 | 52.5 | 23% / 51% | 57,635 | 65.2 | 52.4 – 85 | 1,136 Dawnsteel Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Redwood Bow | 3.354 | 3.314 – 3.51 | 2.784 – 3.932 | 65.6 | 5% / 38% | 29,982 | 33.9 | 27.2 – 44 | 1,120 Dawnsteel Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Redwood Bow | 0.602 | 0.597 – 0.631 | 0.496 – 0.707 | 13.6 | 8% / 33% | 36,547 | 41.3 | 33.4 – 54.2 | 1,183 Dawnsteel Arrows | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Redwood Bow | 1.635 | 1.726 – 1.927 | 1.427 – 4.744 | 42 | 57% / 37% | 32,112 | 36.3 | 27.8 – 47.3 | 1,149 Dawnsteel Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Redwood Bow | 3.415 | 3.359 – 3.64 | 2.851 – 4.278 | 153.7 | 5% / 43% | 38,892 | 44 | 34.6 – 57.1 | 1,012 Dawnsteel Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Redwood Bow | 1.347 | 1.484 – 4.578 | 1.206 – 5.91 | 25.2 | 69% / 37% | 20,248 | 22.9 | 17.4 – 29.4 | 1,169 Dawnsteel Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Redwood Bow | 2.243 | 2.222 – 2.359 | 1.857 – 2.631 | 43 | 33% / 36% | 38,079 | 43 | 34.6 – 56.4 | 1,148 Dawnsteel Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Redwood Bow | 2.567 | 2.539 – 2.686 | 2.114 – 2.989 | 31.2 | 33% / 63% | 69,177 | 78.2 | 62.9 – 102.5 | 1,162 Dawnsteel Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Redwood Bow | 4.305 | 4.252 – 4.514 | 3.566 – 5.079 | 76 | 55% / 41% | 24,014 | 27.1 | 21.7 – 35.4 | 1,107 Dawnsteel Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Redwood Bow | 2.185 | 2.165 – 2.3 | 1.81 – 2.563 | 41 | 29% / 54% | 62,343 | 70.5 | 56.6 – 92.3 | 1,150 Dawnsteel Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Redwood Bow | 0.834 | 0.871 – 0.967 | 0.719 – 2.303 | 19.2 | 32% / 37% | 40,198 | 45.5 | 36.2 – 59.2 | 1,176 Dawnsteel Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Redwood Bow | 2.693 | 2.664 – 2.819 | 2.227 – 3.142 | 42.5 | 36% / 62% | 64,772 | 73.2 | 58.8 – 95.8 | 1,148 Dawnsteel Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Redwood Bow | 0.295 | 0.326 – 2.493 | 0.262 – 3.236 | 5.1 | 43% / 42% | 56,445 | 63.8 | 49.9 – 82.2 | 1,194 Dawnsteel Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Redwood Bow | 4.303 | 4.248 – 4.484 | 3.532 – 4.992 | 48.4 | 53% / 41% | 39,009 | 44.1 | 35.4 – 57.6 | 1,141 Dawnsteel Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Redwood Bow | 3.189 | 3.148 – 3.32 | 2.618 – 3.7 | 47.1 | 47% / 5% | 43,856 | 49.6 | 39.8 – 64.9 | 1,142 Dawnsteel Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Redwood Bow | 0.938 | 1.034 – 3.536 | 0.84 – 4.579 | 15.3 | 57% / 64% | 55,774 | 63.1 | 48.9 – 81.2 | 1,181 Dawnsteel Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Redwood Bow | 0.748 | 0.828 – 2.612 | 0.668 – 3.413 | 13.5 | 46% / 41% | 47,334 | 53.5 | 41.9 – 68.9 | 1,184 Dawnsteel Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Redwood Bow | 2.044 | 2.257 – 4.021 | 1.831 – 5.244 | 29.2 | 59% / 51% | 55,615 | 62.9 | 49.3 – 81.3 | 1,164 Dawnsteel Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Redwood Bow | 0.948 | 0.987 – 1.092 | 0.816 – 2.043 | 14 | 28% / 43% | 58,798 | 66.5 | 53.6 – 86.8 | 1,183 Dawnsteel Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Redwood Bow | 1.786 | 1.855 – 2.068 | 1.546 – 4.203 | 26.4 | 49% / 47% | 52,879 | 59.8 | 47.7 – 78.1 | 1,168 Dawnsteel Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Redwood Bow | 1.099 | 1.146 – 1.265 | 0.947 – 2.487 | 16.2 | 31% / 61% | 67,048 | 75.8 | 61 – 99 | 1,180 Dawnsteel Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Redwood Bow | 3.809 | 3.771 – 3.985 | 3.17 – 4.474 | 57.1 | 48% / 47% | 47,894 | 54.1 | 43.5 – 70.4 | 1,130 Dawnsteel Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Redwood Bow | 1.855 | 1.824 – 1.932 | 1.515 – 2.151 | 15.2 | 31% / 59% | 65,731 | 74.3 | 60.1 – 97.6 | 1,181 Dawnsteel Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Redwood Bow | 2.104 | 2.083 – 2.197 | 1.735 – 2.454 | 27.9 | 31% / 53% | 83,309 | 94.2 | 75.8 – 123.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Redwood Bow | 1.671 | 1.738 – 1.924 | 1.445 – 4.028 | 23.5 | 46% / 48% | 56,660 | 64.1 | 51.1 – 83.7 | 1,171 Dawnsteel Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Redwood Bow | 1.733 | 1.716 – 1.817 | 1.43 – 2.022 | 26 | 25% / 45% | 63,161 | 71.4 | 57.5 – 93.4 | 1,168 Dawnsteel Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Redwood Bow | 1.909 | 1.883 – 1.991 | 1.565 – 2.225 | 20.2 | 25% / 7% | 99,584 | 112.6 | 91.1 – 147.6 | 1,175 Dawnsteel Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Redwood Bow | 1.72 | 1.698 – 1.793 | 1.407 – 2.003 | 22.1 | 22% / 68% | 98,675 | 111.6 | 90.1 – 146.1 | 1,173 Dawnsteel Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Redwood Bow | 0.249 | 0.275 – 2.699 | 0.221 – 3.514 | 3.2 | 43% / 71% | 100,631 | 113.8 | 89.2 – 146.8 | 1,196 Dawnsteel Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Redwood Bow | 1.692 | 1.671 – 1.77 | 1.395 – 1.977 | 20.6 | 22% / 69% | 95,158 | 107.6 | 87 – 141 | 1,175 Dawnsteel Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Redwood Bow | 2.146 | 2.125 – 2.249 | 1.771 – 2.505 | 26.5 | 29% / 67% | 98,372 | 111.2 | 89.5 – 145.4 | 1,168 Dawnsteel Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Redwood Bow | 1.181 | 1.166 – 1.237 | 0.969 – 1.381 | 13.5 | 18% / 54% | 78,877 | 89.2 | 72.1 – 117 | 1,184 Dawnsteel Arrows | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Redwood Bow | 3.211 | 3.181 – 3.364 | 2.647 – 3.739 | 36.1 | 4% / 54% | 55,680 | 63 | 50.5 – 82.6 | 1,156 Dawnsteel Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Redwood Bow | 1.167 | 1.15 – 1.217 | 0.952 – 1.357 | 12.2 | 17% / 55% | 99,098 | 112 | 90.5 – 146.8 | 1,185 Dawnsteel Arrows | 0 | Desert Plains |
| Sea Drake | 70 | Accurate | Redwood Bow | 0.768 | 0.754 – 0.799 | 0.624 – 0.891 | 5.7 | 12% / 51% | 84,525 | 95.6 | 77.1 – 125 | 1,193 Dawnsteel Arrows | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Redwood Bow | 0.02 | 0.022 – 3.08 | 0.017 – 4.012 | 0.2 | 56% / 6% | 87,761 | 99.2 | 77.6 – 127.6 | 1,200 Dawnsteel Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Redwood Bow | 1.465 | 1.446 – 1.527 | 1.197 – 1.702 | 15.9 | 22% / 5% | 76,294 | 86.2 | 69.8 – 113.3 | 1,181 Dawnsteel Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Accurate | Redwood Bow | 3.072 | 3.033 – 3.194 | 2.522 – 3.577 | 31.4 | 38% / 55% | 63,250 | 71.5 | 57.5 – 93.7 | 1,162 Dawnsteel Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Redwood Bow | 2.673 | 2.635 – 2.776 | 2.181 – 3.101 | 25.9 | 4% / 57% | 91,307 | 103.2 | 83.1 – 135 | 1,168 Dawnsteel Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Redwood Bow | 2.963 | 2.931 – 3.085 | 2.429 – 3.446 | 27.2 | 37% / 56% | 65,731 | 74.3 | 59.8 – 97.1 | 1,167 Dawnsteel Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Accurate | Redwood Bow | 1.098 | 1.082 – 1.145 | 0.895 – 1.28 | 10.9 | 16% / 57% | 117,766 | 133.1 | 107.6 – 174.3 | 1,187 Dawnsteel Arrows | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Redwood Bow | 2.797 | 2.758 – 2.916 | 2.284 – 3.252 | 20.1 | 36% / 57% | 68,884 | 77.9 | 63 – 102.1 | 1,175 Dawnsteel Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Redwood Bow | 0 | 0 – 2.386 | 0 – 3.127 | — | 5% / 67% |  |  | 75.2 – 124.3 | 0 Dawnsteel Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Redwood Bow | 2.43 | 2.396 – 2.529 | 1.984 – 2.821 | 22.1 | 3% / 64% | 90,017 | 101.8 | 82.2 – 133.3 | 1,173 Dawnsteel Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Redwood Bow | 1.846 | 1.811 – 1.918 | 1.5 – 2.142 | 4.4 | 26% / 68% | 84,485 | 95.5 | 77 – 125 | 1,195 Dawnsteel Arrows | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Redwood Bow | 1.399 | 1.378 – 1.458 | 1.14 – 1.623 | 9.7 | 2% / 75% | 130,744 | 147.8 | 119.4 – 193.4 | 1,188 Dawnsteel Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Redwood Bow | 2.894 | 2.861 – 3.028 | 2.382 – 3.368 | 32.6 | 4% / 73% | 127,778 | 144.5 | 116.1 – 189.5 | 1,160 Dawnsteel Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Redwood Bow | 1.151 | 1.197 – 1.326 | 0.99 – 2.422 | 11.1 | 28% / 65% | 103,706 | 117.2 | 94.8 – 153.1 | 1,186 Dawnsteel Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Redwood Bow | 3.072 | 3.027 – 3.192 | 2.507 – 3.563 | 24 | 4% / 64% | 136,435 | 154.2 | 124.3 – 201.8 | 1,171 Dawnsteel Arrows | 0.02 | Windy Plains |
| Baby Wurm | 79 | Accurate | Redwood Bow | 0 | 0 – 2.341 | 0 – 3.052 | — | 47% / 65% |  |  | 127.3 – 210.6 | 0 Dawnsteel Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Redwood Bow | 1.3 | 1.353 – 1.494 | 1.118 – 2.766 | 13 | 33% / 63% | 91,769 | 103.8 | 83.8 – 135.5 | 1,184 Dawnsteel Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Accurate | Redwood Bow | 1.12 | 1.236 – 2.095 | 1 – 2.759 | 11.3 | 35% / 72% | 114,430 | 129.4 | 104.6 – 168.9 | 1,186 Dawnsteel Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Redwood Bow | 1.7 | 1.676 – 1.772 | 1.389 – 1.974 | 17.4 | 26% / 61% | 101,578 | 114.8 | 92.9 – 150.7 | 1,179 Dawnsteel Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Redwood Bow | 1.977 | 1.948 – 2.061 | 1.612 – 2.298 | 11.9 | 27% / 67% | 124,326 | 140.6 | 113.6 – 184.2 | 1,186 Dawnsteel Arrows | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Redwood Bow | 1.08 | 1.06 – 1.123 | 0.878 – 1.252 | 6.5 | 16% / 76% | 141,046 | 159.5 | 128.7 – 208.5 | 1,192 Dawnsteel Arrows | 0.83 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Redwood Bow | 0.873 | 0.855 – 0.905 | 0.71 – 1.013 | 5.2 | 14% / 83% | 193,505 | 218.8 | 176.5 – 285.6 | 1,194 Dawnsteel Arrows | 5.28 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Redwood Bow | 0.926 | 1.022 – 2.281 | 0.825 – 3.003 | 9.1 | 38% / 72% | 143,906 | 162.7 | 131.3 – 211.9 | 1,189 Dawnsteel Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Redwood Bow | 1.282 | 1.328 – 1.465 | 1.104 – 2.166 | 7.7 | 26% / 68% | 37,636 | 42.5 | 34.3 – 55.6 | 1,191 Dawnsteel Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Redwood Bow | 1.819 | 1.79 – 1.895 | 1.484 – 2.11 | 13.1 | 26% / 78% | 175,403 | 198.3 | 160.3 – 260 | 1,184 Dawnsteel Arrows | 0.1 | Windy Plains |
| Elder Vampire | 82 | Accurate | Redwood Bow | 1.588 | 1.56 – 1.651 | 1.295 – 1.839 | 11.9 | 25% / 63% | 159,156 | 179.9 | 145.4 – 235.8 | 1,185 Dawnsteel Arrows | 7.78 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Redwood Bow | 0 | 0 – 2.333 | 0 – 3.08 | — | 45% / 67% |  |  | 108.8 – 179.4 | 0 Dawnsteel Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Redwood Bow | 1.657 | 1.63 – 1.722 | 1.351 – 1.92 | 10.7 | 27% / 67% | 150,273 | 169.9 | 137.3 – 222.4 | 1,187 Dawnsteel Arrows | 12 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Redwood Bow | 0.093 | 0.102 – 0.855 | 0.083 – 1.092 | 0.2 | 2% / 69% | 158,258 | 178.9 | 143.9 – 233.8 | 1,200 Dawnsteel Arrows | 7.78 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Redwood Bow | 1.109 | 1.138 – 1.236 | 0.955 – 1.607 | 3.6 | 22% / 73% | 147,105 | 166.3 | 134 – 217.4 | 1,196 Dawnsteel Arrows | 2.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Redwood Bow | 1.225 | 1.274 – 1.411 | 1.053 – 2.506 | 11.5 | 3% / 64% | 118,926 | 134.4 | 108.7 – 175.6 | 1,186 Dawnsteel Arrows | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Redwood Bow | 2.683 | 2.64 – 2.794 | 2.193 – 3.113 | 17.2 | 36% / 69% | 164,040 | 185.5 | 150 – 243.4 | 1,179 Dawnsteel Arrows | 4.26 | Windy Plains |
| Black Dragon | 85 | Accurate | Redwood Bow | 1.07 | 1.054 – 1.115 | 0.871 – 1.242 | 6.5 | 16% / 79% | 170,144 | 192.4 | 155.2 – 251.6 | 1,192 Dawnsteel Arrows | 9.69 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Redwood Bow | 1.439 | 1.415 – 1.495 | 1.172 – 1.67 | 8.5 | 22% / 77% | 199,743 | 225.8 | 182.3 – 295.2 | 1,190 Dawnsteel Arrows | 7.35 | Windy Plains |
| Blood Imp | 86 | Accurate | Redwood Bow | 1.053 | 1.037 – 1.096 | 0.857 – 1.222 | 6.4 | 17% / 68% | 150,393 | 170 | 137.2 – 222.4 | 1,192 Dawnsteel Arrows | 0.32 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Redwood Bow | 1.726 | 1.699 – 1.797 | 1.407 – 2.003 | 10 | 24% / 69% | 140,507 | 158.8 | 128.3 – 207.9 | 1,188 Dawnsteel Arrows | 4.81 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Redwood Bow | 1.456 | 1.428 – 1.512 | 1.185 – 1.688 | 7.9 | 25% / 69% | 161,188 | 182.2 | 147.1 – 238.2 | 1,190 Dawnsteel Arrows | 18.09 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Redwood Bow | 0.673 | 0.659 – 0.697 | 0.546 – 0.78 | 3.6 | 11% / 67% | 167,517 | 189.4 | 152.7 – 247.6 | 1,196 Dawnsteel Arrows | 12.91 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Redwood Bow | 0.962 | 0.945 – 1.001 | 0.782 – 1.116 | 4.9 | 15% / 8% | 178,466 | 201.8 | 162.8 – 264 | 1,194 Dawnsteel Arrows | 13.48 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Redwood Bow | 0.64 | 0.627 – 0.662 | 0.52 – 0.742 | 3 | 11% / 68% | 172,916 | 195.5 | 157.6 – 255.5 | 1,196 Dawnsteel Arrows | 21.73 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Redwood Bow | 0.8 | 0.786 – 0.833 | 0.65 – 0.928 | 4.6 | 14% / 64% | 172,412 | 194.9 | 157.2 – 255 | 1,194 Dawnsteel Arrows | 24.91 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Redwood Bow | 0.822 | 0.806 – 0.855 | 0.668 – 0.954 | 3.8 | 13% / 79% | 189,570 | 214.3 | 172.8 – 280.2 | 1,195 Dawnsteel Arrows | 14.6 | Bloodlands |
| Blood Summoner | 90 | Accurate | Redwood Bow | 1.545 | 1.516 – 1.606 | 1.257 – 1.792 | 7.1 | 22% / 71% | 160,534 | 181.5 | 146.5 – 237.3 | 1,191 Dawnsteel Arrows | 7.78 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Redwood Bow | 1.126 | 1.106 – 1.171 | 0.916 – 1.306 | 6.3 | 17% / 75% | 175,532 | 198.4 | 160.2 – 259.6 | 1,192 Dawnsteel Arrows | 19.35 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Redwood Bow | 0.793 | 0.776 – 0.821 | 0.644 – 0.92 | 1.1 | 13% / 83% | 180,528 | 204.1 | 164.5 – 266.4 | 1,199 Dawnsteel Arrows | 14.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Redwood Bow | 1.82 | 1.791 – 1.892 | 1.483 – 2.111 | 9.8 | 26% / 69% | 157,270 | 177.8 | 143.6 – 232.6 | 1,188 Dawnsteel Arrows | 11.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Redwood Bow | 0.758 | 0.743 – 0.789 | 0.616 – 0.879 | 4.1 | 13% / 65% | 182,465 | 206.3 | 166.4 – 269.8 | 1,195 Dawnsteel Arrows | 34.38 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Redwood Bow | 1.284 | 1.258 – 1.328 | 1.043 – 1.489 | 3.1 | 19% / 75% | 150,402 | 170 | 137.1 – 222.2 | 1,196 Dawnsteel Arrows | 2.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Redwood Bow | 0.779 | 0.764 – 0.807 | 0.633 – 0.904 | 4 | 14% / 65% | 184,020 | 208 | 167.8 – 272.1 | 1,195 Dawnsteel Arrows | 36.61 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Redwood Bow | 0.797 | 0.782 – 0.829 | 0.648 – 0.924 | 4.8 | 12% / 8% | 249,445 | 282 | 227.5 – 369 | 1,194 Dawnsteel Arrows | 55.39 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Redwood Bow | 0 | 0 – 1.534 | 0 – 2.012 | — | 34% / 75% |  |  | 141.6 – 235.4 | 0 Dawnsteel Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Redwood Bow | 0 | 0 – 1.097 | 0 – 1.434 | — | 22% / 72% |  |  | 148.1 – 245.5 | 0 Dawnsteel Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Redwood Bow | 0.86 | 0.842 – 0.891 | 0.698 – 0.998 | 1.8 | 13% / 81% | 171,132 | 193.5 | 156 – 252.7 | 1,198 Dawnsteel Arrows | 10.46 | Storm Valley |
| Storm Elemental | 92 | Accurate | Redwood Bow | 1.514 | 1.49 – 1.573 | 1.233 – 1.757 | 8.7 | 21% / 73% | 125,055 | 141.4 | 114.2 – 184.8 | 1,189 Dawnsteel Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Redwood Bow | 0.938 | 0.922 – 0.976 | 0.763 – 1.089 | 5.7 | 16% / 71% | 194,457 | 219.8 | 177.4 – 287.6 | 1,193 Dawnsteel Arrows | 16.84 | Storm Valley |
| Storm Lynx | 92 | Accurate | Redwood Bow | 0.917 | 0.904 – 0.957 | 0.746 – 1.068 | 5.9 | 14% / 81% | 192,162 | 217.2 | 175.3 – 284.2 | 1,193 Dawnsteel Arrows | 9.88 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Redwood Bow | 0.884 | 0.868 – 0.92 | 0.719 – 1.026 | 5.1 | 13% / 79% | 221,498 | 250.4 | 202 – 327.6 | 1,194 Dawnsteel Arrows | 50.4 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Redwood Bow | 1.283 | 1.262 – 1.333 | 1.044 – 1.488 | 7.6 | 22% / 72% | 175,301 | 198.2 | 160 – 259.1 | 1,191 Dawnsteel Arrows | 46.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Redwood Bow | 0.61 | 0.6 – 0.635 | 0.496 – 0.708 | 3.8 | 1% / 69% | 169,930 | 192.1 | 154.9 – 251.2 | 1,195 Dawnsteel Arrows | 11.31 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Redwood Bow | 0.166 | 0.184 – 1.608 | 0.147 – 2.127 | 1.2 | 29% / 79% | 170,688 | 193 | 155.2 – 251.9 | 1,198 Dawnsteel Arrows | 21.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Redwood Bow | 0.211 | 0.233 – 2.408 | 0.187 – 3.171 | 1.5 | 39% / 7% | 141,770 | 160.3 | 128.9 – 208.5 | 1,198 Dawnsteel Arrows | 10.33 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Redwood Bow | 1.456 | 1.43 – 1.511 | 1.185 – 1.687 | 8.2 | 2% / 73% | 193,215 | 218.4 | 176.4 – 285.6 | 1,190 Dawnsteel Arrows | 31.42 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Redwood Bow | 1.216 | 1.192 – 1.261 | 0.988 – 1.411 | 4.3 | 22% / 72% | 159,225 | 180 | 145.2 – 235.5 | 1,195 Dawnsteel Arrows | 15.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Redwood Bow | 0 | 0 – 2.108 | 0 – 2.783 | — | 43% / 7% |  |  | 138 – 227.8 | 0 Dawnsteel Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Redwood Bow | 0.002 | 0.002 – 1.399 | 0.002 – 1.847 | 0 | 25% / 78% | 169,795 | 192 | 154.3 – 250.6 | 1,200 Dawnsteel Arrows | 22.63 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Redwood Bow | 0.031 | 0.034 – 2.25 | 0.027 – 2.978 | 0.2 | 38% / 71% | 116,340 | 131.5 | 105.7 – 171.3 | 1,200 Dawnsteel Arrows | 0.07 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Redwood Bow | 0.57 | 0.558 – 0.59 | 0.463 – 0.661 | 2.1 | 1% / 7% | 199,901 | 226 | 182.2 – 295.2 | 1,198 Dawnsteel Arrows | 40.44 | Drowned Abyss |
| Drowned One | 95 | Accurate | Redwood Bow | 1.373 | 1.35 – 1.428 | 1.117 – 1.593 | 5.9 | 2% / 73% | 184,105 | 208.1 | 167.9 – 272.2 | 1,193 Dawnsteel Arrows | 15.73 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Redwood Bow | 0.827 | 0.811 – 0.86 | 0.672 – 0.959 | 3.5 | 13% / 8% | 170,920 | 193.2 | 155.8 – 252.6 | 1,196 Dawnsteel Arrows | 2.22 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Redwood Bow | 1.369 | 1.342 – 1.42 | 1.113 – 1.588 | 4.7 | 2% / 73% | 161,781 | 182.9 | 147.6 – 239.3 | 1,194 Dawnsteel Arrows | 14.75 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Redwood Bow | 1.154 | 1.128 – 1.192 | 0.936 – 1.335 | 0.6 | 18% / 78% | 104,049 | 117.6 | 94.8 – 153.7 | 1,199 Dawnsteel Arrows | 1.39 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Dawnsteel 2H Crossbow | 0.691 | 0.661 – 0.788 | 0.523 – 3.117 | 444.1 | 93% / 3% | 30 | 0 | 0 – 0.1 | 547 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Dawnsteel 2H Crossbow | 0.696 | 0.665 – 0.795 | 0.527 – 3.453 | 447.5 | 93% / 3% | 26 | 0 | 0 – 0 | 544 Dragon Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Dawnsteel 2H Crossbow | 0.707 | 0.676 – 0.809 | 0.535 – 3.739 | 454.4 | 93% / 2% | 12 | 0 | 0 – 0 | 537 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Dawnsteel 2H Crossbow | 1.264 | 1.214 – 1.424 | 0.977 – 3.271 | 406.4 | 91% / 4% | 102 | 0.1 | 0.1 – 0.2 | 586 Dragon Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Dawnsteel 2H Crossbow | 1.302 | 1.251 – 1.471 | 0.998 – 3.57 | 418.5 | 91% / 4% | 54 | 0.1 | 0.1 – 0.1 | 573 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Dawnsteel 2H Crossbow | 1.529 | 1.478 – 1.724 | 1.187 – 3.321 | 393.2 | 91% / 5% | 127 | 0.1 | 0.1 – 0.2 | 599 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Dawnsteel 2H Crossbow | 1.81 | 1.747 – 2.035 | 1.404 – 4.104 | 387.8 | 91% / 4% | 70 | 0.1 | 0.1 – 0.1 | 605 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Dawnsteel 2H Crossbow | 1.543 | 1.492 – 1.746 | 1.199 – 3.231 | 396.9 | 89% / 7% | 378 | 0.4 | 0.3 – 0.6 | 595 Dragon Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Dawnsteel 2H Crossbow | 1.984 | 1.928 – 2.222 | 1.546 – 3.394 | 364.3 | 88% / 7% | 248 | 0.3 | 0.2 – 0.4 | 629 Dragon Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Dawnsteel 2H Crossbow | 1.767 | 1.72 – 1.999 | 1.371 – 3.528 | 378.7 | 85% / 1% | 494 | 0.6 | 0.4 – 0.8 | 614 Dragon Bone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Dawnsteel 2H Crossbow | 2.832 | 2.774 – 3.064 | 2.33 – 3.79 | 227.6 | 85% / 11% | 700 | 0.8 | 0.6 – 1 | 768 Dragon Bone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Dawnsteel 2H Crossbow | 2.136 | 2.067 – 2.38 | 1.698 – 3.485 | 343.2 | 88% / 8% | 512 | 0.6 | 0.4 – 0.8 | 650 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Dawnsteel 2H Crossbow | 2.075 | 2.017 – 2.336 | 1.609 – 4.017 | 381.2 | 89% / 8% | 292 | 0.3 | 0.2 – 0.5 | 611 Dragon Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Dawnsteel 2H Crossbow | 3.041 | 2.977 – 3.356 | 2.464 – 4.431 | 300.8 | 85% / 11% | 889 | 1 | 0.8 – 1.4 | 693 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Dawnsteel 2H Crossbow | 2.378 | 2.325 – 2.66 | 1.926 – 3.731 | 305.8 | 8% / 2% | 3,726 | 4.2 | 3.3 – 5.7 | 688 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Dawnsteel 2H Crossbow | 2.576 | 2.534 – 2.8 | 2.12 – 3.63 | 236.6 | 69% / 18% | 5,701 | 6.5 | 5 – 8.5 | 759 Dragon Bone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Dawnsteel 2H Crossbow | 2.815 | 2.765 – 3.061 | 2.309 – 3.947 | 241.3 | 83% / 14% | 1,986 | 2.2 | 1.8 – 3 | 754 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Dawnsteel 2H Crossbow | 2.238 | 2.19 – 2.474 | 1.806 – 3.26 | 287.8 | 76% / 16% | 3,969 | 4.5 | 3.5 – 6 | 707 Dragon Bone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Dawnsteel 2H Crossbow | 3.637 | 3.576 – 3.862 | 3.038 – 4.482 | 155.8 | 79% / 17% | 2,888 | 3.3 | 2.6 – 4.2 | 841 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Dawnsteel 2H Crossbow | 2.961 | 2.922 – 3.188 | 2.458 – 3.955 | 200.3 | 72% / 24% | 9,747 | 11 | 8.7 – 14.4 | 796 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Dawnsteel 2H Crossbow | 3.443 | 3.379 – 3.733 | 2.817 – 4.697 | 246 | 83% / 17% | 3,002 | 3.4 | 2.6 – 4.5 | 749 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Dawnsteel 2H Crossbow | 3.062 | 2.989 – 3.364 | 2.476 – 4.434 | 281.2 | 83% / 17% | 3,534 | 4 | 3.1 – 5.3 | 713 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Dawnsteel 2H Crossbow | 2.409 | 2.359 – 2.631 | 1.962 – 3.585 | 258.1 | 72% / 27% | 7,382 | 8.3 | 6.5 – 11 | 737 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Dawnsteel 2H Crossbow | 3.063 | 3.016 – 3.268 | 2.559 – 3.865 | 171.2 | 68% / 33% | 17,863 | 20.2 | 15.8 – 26.3 | 825 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Dawnsteel 2H Crossbow | 2.707 | 2.672 – 2.892 | 2.253 – 3.446 | 145 | 59% / 32% | 12,802 | 14.5 | 11.4 – 18.8 | 852 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Dawnsteel 2H Crossbow | 2.985 | 2.916 – 3.277 | 2.419 – 4.3 | 274.1 | 81% / 21% | 5,311 | 6 | 4.7 – 7.9 | 720 Dragon Bone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Dawnsteel 2H Crossbow | 2.762 | 2.72 – 2.934 | 2.297 – 3.399 | 142.1 | 64% / 22% | 8,379 | 9.5 | 7.5 – 12.3 | 855 Dragon Bone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Dawnsteel 2H Crossbow | 1.871 | 2.109 – 3.055 | 1.694 – 4.052 | 96.2 | 78% / 34% | 8,304 | 9.4 | 6.9 – 12 | 902 Dragon Bone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Dawnsteel 2H Crossbow | 2.392 | 2.367 – 2.543 | 1.989 – 2.97 | 113.9 | 55% / 26% | 19,307 | 21.8 | 17.2 – 28.2 | 884 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Dawnsteel 2H Crossbow | 2.978 | 2.932 – 3.179 | 2.483 – 3.753 | 166.5 | 74% / 24% | 11,280 | 12.8 | 10 – 16.6 | 830 Dragon Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Dawnsteel 2H Crossbow | 3.585 | 3.515 – 3.796 | 2.981 – 4.321 | 153.7 | 83% / 23% | 12,483 | 14.1 | 11.1 – 18.4 | 843 Dragon Bone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Dawnsteel 2H Crossbow | 1.241 | 1.315 – 1.497 | 1.083 – 4.362 | 53.2 | 78% / 25% | 9,939 | 11.2 | 8.3 – 14.5 | 946 Dragon Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Dawnsteel 2H Crossbow | 3.366 | 3.318 – 3.576 | 2.794 – 4.092 | 135.2 | 69% / 38% | 23,863 | 27 | 21.4 – 35 | 862 Dragon Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Dawnsteel 2H Crossbow | 2.819 | 2.787 – 2.988 | 2.349 – 3.462 | 120.8 | 65% / 28% | 19,122 | 21.6 | 17.1 – 27.9 | 877 Dragon Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Dawnsteel 2H Crossbow | 3.75 | 3.685 – 4.01 | 3.124 – 4.72 | 178.6 | 78% / 25% | 8,539 | 9.7 | 7.6 – 12.6 | 818 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Dawnsteel 2H Crossbow | 3.189 | 3.135 – 3.389 | 2.666 – 3.915 | 157.7 | 68% / 38% | 15,988 | 18.1 | 14.2 – 23.5 | 839 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Dawnsteel 2H Crossbow | 2.539 | 2.51 – 2.682 | 2.105 – 3.091 | 102 | 56% / 27% | 12,949 | 14.6 | 11.6 – 18.9 | 896 Dragon Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Dawnsteel 2H Crossbow | 3.146 | 3.106 – 3.342 | 2.614 – 3.868 | 134.8 | 67% / 39% | 19,037 | 21.5 | 17 – 27.9 | 863 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Dawnsteel 2H Crossbow | 3.284 | 3.248 – 3.489 | 2.733 – 4.054 | 128 | 63% / 31% | 21,836 | 24.7 | 19.5 – 31.9 | 870 Dragon Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Dawnsteel 2H Crossbow | 2.799 | 2.763 – 2.916 | 2.297 – 3.25 | 43.9 | 57% / 54% | 34,322 | 38.8 | 31.2 – 50.8 | 955 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Dawnsteel 2H Crossbow | 2.733 | 2.704 – 2.886 | 2.268 – 3.238 | 66.3 | 51% / 52% | 36,559 | 41.3 | 33.2 – 53.7 | 932 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Dawnsteel 2H Crossbow | 2.867 | 2.831 – 3.05 | 2.382 – 3.539 | 131.7 | 67% / 28% | 18,411 | 20.8 | 16.5 – 26.9 | 866 Dragon Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Dawnsteel 2H Crossbow | 2.972 | 2.937 – 3.137 | 2.465 – 3.601 | 106.1 | 59% / 46% | 33,958 | 38.4 | 30.3 – 49.5 | 892 Dragon Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Dawnsteel 2H Crossbow | 1.147 | 1.212 – 1.389 | 0.999 – 3.422 | 59 | 66% / 42% | 34,204 | 38.7 | 28.9 – 50 | 940 Dragon Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Dawnsteel 2H Crossbow | 3.913 | 3.843 – 4.149 | 3.253 – 4.744 | 143.8 | 74% / 31% | 12,355 | 14 | 11.1 – 18.1 | 853 Dragon Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Dawnsteel 2H Crossbow | 1.277 | 1.426 – 3.047 | 1.153 – 3.964 | 45.6 | 78% / 28% | 12,552 | 14.2 | 10.6 – 18.1 | 954 Dragon Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Dawnsteel 2H Crossbow | 2.492 | 2.46 – 2.639 | 2.058 – 3.002 | 84.3 | 49% / 43% | 20,985 | 23.7 | 18.9 – 30.8 | 914 Dragon Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Dawnsteel 2H Crossbow | 3.11 | 3.058 – 3.281 | 2.579 – 3.735 | 105.2 | 68% / 28% | 19,811 | 22.4 | 17.7 – 28.9 | 893 Dragon Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Dawnsteel 2H Crossbow | 1.069 | 1.129 – 1.265 | 0.934 – 3.113 | 49.1 | 63% / 3% | 29,137 | 32.9 | 25 – 42.9 | 950 Dragon Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Dawnsteel 2H Crossbow | 2.862 | 2.818 – 3.009 | 2.36 – 3.413 | 87.6 | 55% / 54% | 42,111 | 47.6 | 37.8 – 61.7 | 911 Dragon Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Dawnsteel 2H Crossbow | 0.813 | 0.855 – 0.95 | 0.705 – 2.383 | 28.2 | 45% / 34% | 23,980 | 27.1 | 21.3 – 35.4 | 971 Dragon Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Dawnsteel 2H Crossbow | 2.828 | 2.793 – 2.989 | 2.344 – 3.422 | 101 | 62% / 32% | 21,459 | 24.3 | 19.2 – 31.3 | 897 Dragon Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Dawnsteel 2H Crossbow | 0.753 | 0.795 – 0.89 | 0.653 – 2.184 | 29.3 | 43% / 35% | 40,107 | 45.3 | 35.5 – 59.2 | 970 Dragon Bone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Dawnsteel 2H Crossbow | 2.06 | 2.041 – 2.16 | 1.706 – 2.411 | 40.8 | 41% / 4% | 31,793 | 35.9 | 28.9 – 47.1 | 958 Dragon Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Dawnsteel 2H Crossbow | 2.262 | 2.238 – 2.391 | 1.878 – 2.688 | 64.6 | 42% / 49% | 42,252 | 47.8 | 38.4 – 62 | 934 Dragon Bone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Dawnsteel 2H Crossbow | 1.8 | 1.784 – 1.915 | 1.493 – 2.238 | 82.7 | 37% / 51% | 55,760 | 63 | 50.2 – 82 | 916 Dragon Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Dawnsteel 2H Crossbow | 2.01 | 1.993 – 2.12 | 1.672 – 2.37 | 56.2 | 41% / 38% | 30,291 | 34.2 | 27.5 – 44.6 | 943 Dragon Bone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Dawnsteel 2H Crossbow | 0.911 | 0.908 – 0.965 | 0.755 – 1.092 | 29.3 | 19% / 33% | 35,952 | 40.6 | 32.7 – 53.2 | 970 Dragon Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Dawnsteel 2H Crossbow | 1.269 | 1.342 – 1.51 | 1.11 – 4.094 | 46.6 | 71% / 37% | 31,956 | 36.1 | 27.2 – 47 | 952 Dragon Bone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Dawnsteel 2H Crossbow | 2.294 | 2.264 – 2.473 | 1.911 – 3.117 | 147.5 | 51% / 43% | 39,184 | 44.3 | 35 – 57.5 | 850 Dragon Bone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Dawnsteel 2H Crossbow | 1.607 | 1.765 – 3.649 | 1.44 – 4.709 | 43 | 77% / 37% | 19,871 | 22.5 | 17.1 – 28.9 | 956 Dragon Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Dawnsteel 2H Crossbow | 2.714 | 2.679 – 2.848 | 2.25 – 3.2 | 74.2 | 57% / 36% | 36,808 | 41.6 | 33.3 – 54.3 | 924 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Dawnsteel 2H Crossbow | 2.057 | 2.038 – 2.155 | 1.696 – 2.396 | 35.8 | 37% / 63% | 68,848 | 77.8 | 62.5 – 102.1 | 964 Dragon Bone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Dawnsteel 2H Crossbow | 3.155 | 3.113 – 3.307 | 2.61 – 3.741 | 79.5 | 56% / 41% | 23,919 | 27 | 21.6 – 35.3 | 919 Dragon Bone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Dawnsteel 2H Crossbow | 1.42 | 1.412 – 1.498 | 1.175 – 1.69 | 38 | 26% / 54% | 62,538 | 70.7 | 56.8 – 92.7 | 961 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Dawnsteel 2H Crossbow | 0.968 | 1.021 – 1.134 | 0.841 – 2.986 | 31.9 | 6% / 37% | 39,668 | 44.9 | 34.7 – 58.5 | 968 Dragon Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Dawnsteel 2H Crossbow | 2.121 | 2.105 – 2.234 | 1.758 – 2.511 | 47.9 | 4% / 62% | 64,403 | 72.8 | 58.5 – 95.2 | 951 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Dawnsteel 2H Crossbow | 0.705 | 0.785 – 2.768 | 0.631 – 3.582 | 17.4 | 68% / 42% | 55,732 | 63 | 48.5 – 81.2 | 982 Dragon Bone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Dawnsteel 2H Crossbow | 3.953 | 3.912 – 4.134 | 3.285 – 4.615 | 63.5 | 69% / 41% | 38,376 | 43.4 | 34.9 – 56.3 | 935 Dragon Bone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Dawnsteel 2H Crossbow | 1.609 | 1.597 – 1.694 | 1.332 – 1.884 | 33.9 | 33% / 5% | 44,473 | 50.3 | 40.4 – 66 | 965 Dragon Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Dawnsteel 2H Crossbow | 1.097 | 1.217 – 2.783 | 0.982 – 3.62 | 25.6 | 61% / 64% | 55,180 | 62.4 | 48.3 – 80.2 | 974 Dragon Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Dawnsteel 2H Crossbow | 1.175 | 1.294 – 2.713 | 1.053 – 3.504 | 30.2 | 67% / 41% | 46,514 | 52.6 | 40.6 – 67.7 | 969 Dragon Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Dawnsteel 2H Crossbow | 2.114 | 2.367 – 3.497 | 1.911 – 4.517 | 43.1 | 72% / 51% | 54,800 | 62 | 48.4 – 79.8 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dawnsteel 2H Crossbow | 1.192 | 1.238 – 1.377 | 1.032 – 2.851 | 25.1 | 55% / 43% | 58,121 | 65.7 | 52.4 – 85.9 | 974 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Dawnsteel 2H Crossbow | 1.149 | 1.205 – 1.333 | 0.994 – 3.067 | 24.2 | 49% / 47% | 52,998 | 59.9 | 47.6 – 78.2 | 975 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dawnsteel 2H Crossbow | 1.105 | 1.15 – 1.282 | 0.955 – 2.798 | 23.3 | 49% / 61% | 66,557 | 75.2 | 60 – 98.2 | 976 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Dawnsteel 2H Crossbow | 2.821 | 2.791 – 2.953 | 2.349 – 3.303 | 60.5 | 49% / 47% | 47,722 | 54 | 43.4 – 70 | 938 Dragon Bone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Dawnsteel 2H Crossbow | 1.06 | 1.046 – 1.105 | 0.868 – 1.236 | 12.4 | 24% / 59% | 65,921 | 74.5 | 60.2 – 97.7 | 987 Dragon Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Dawnsteel 2H Crossbow | 1.217 | 1.206 – 1.276 | 1.004 – 1.422 | 23 | 25% / 53% | 83,732 | 94.7 | 76.4 – 123.9 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Dawnsteel 2H Crossbow | 1.476 | 1.537 – 1.704 | 1.28 – 3.951 | 29.6 | 65% / 48% | 56,296 | 63.6 | 50.1 – 83.1 | 970 Dragon Bone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dawnsteel 2H Crossbow | 2.26 | 2.233 – 2.361 | 1.869 – 2.627 | 48.4 | 46% / 45% | 61,677 | 69.7 | 56 – 91.1 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Dawnsteel 2H Crossbow | 1.524 | 1.509 – 1.597 | 1.258 – 1.78 | 23.1 | 28% / 7% | 99,290 | 112.2 | 90.5 – 147 | 976 Dragon Bone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dawnsteel 2H Crossbow | 1.94 | 1.923 – 2.033 | 1.599 – 2.268 | 35.6 | 36% / 68% | 97,283 | 110 | 88.3 – 144.3 | 964 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Dawnsteel 2H Crossbow | 0.481 | 0.531 – 2.186 | 0.429 – 2.841 | 9 | 48% / 71% | 100,043 | 113.1 | 88.5 – 145.6 | 991 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dawnsteel 2H Crossbow | 1.915 | 1.9 – 2.014 | 1.584 – 2.242 | 33.3 | 36% / 69% | 93,901 | 106.2 | 85.3 – 139.3 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Dawnsteel 2H Crossbow | 1.724 | 1.709 – 1.809 | 1.421 – 2.017 | 30.4 | 32% / 67% | 97,968 | 110.8 | 89.1 – 145.1 | 969 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dawnsteel 2H Crossbow | 1.582 | 1.567 – 1.659 | 1.306 – 1.846 | 25.8 | 33% / 54% | 77,875 | 88 | 70.9 – 115.1 | 974 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dawnsteel 2H Crossbow | 3.485 | 3.437 – 3.627 | 2.862 – 4.037 | 56 | 6% / 54% | 54,509 | 61.6 | 49.5 – 80.2 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dawnsteel 2H Crossbow | 1.552 | 1.533 – 1.622 | 1.279 – 1.812 | 23.2 | 32% / 55% | 97,974 | 110.8 | 89.3 – 145 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dawnsteel 2H Crossbow | 1.04 | 1.024 – 1.085 | 0.848 – 1.21 | 11 | 22% / 51% | 84,066 | 95 | 76.8 – 124.5 | 989 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Dawnsteel 2H Crossbow | 0.15 | 0.166 – 1.704 | 0.133 – 2.239 | 2.5 | 42% / 6% | 87,560 | 99 | 78.6 – 127.9 | 998 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dawnsteel 2H Crossbow | 2.153 | 2.126 – 2.236 | 1.766 – 2.504 | 33.4 | 44% / 5% | 74,914 | 84.7 | 68.1 – 111.2 | 966 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dawnsteel 2H Crossbow | 3.296 | 3.265 – 3.462 | 2.732 – 3.846 | 48.1 | 59% / 55% | 62,136 | 70.2 | 56.4 – 91.8 | 951 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Dawnsteel 2H Crossbow | 1.384 | 1.364 – 1.443 | 1.131 – 1.61 | 19.1 | 28% / 57% | 91,951 | 104 | 84.1 – 136.3 | 980 Dragon Bone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dawnsteel 2H Crossbow | 3.278 | 3.242 – 3.417 | 2.692 – 3.805 | 43 | 58% / 56% | 64,643 | 73.1 | 58.7 – 95.7 | 956 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dawnsteel 2H Crossbow | 1.643 | 1.627 – 1.722 | 1.357 – 1.919 | 23.2 | 34% / 57% | 116,266 | 131.4 | 106 – 172.1 | 976 Dragon Bone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dawnsteel 2H Crossbow | 3.149 | 3.109 – 3.274 | 2.585 – 3.665 | 32.4 | 57% / 57% | 68,006 | 76.9 | 61.8 – 100.8 | 967 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 1.269 | 0 – 1.665 | 0 | 36% / 67% | 86,765 | 98.1 | 78.8 – 128 | 1,000 Dragon Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Dawnsteel 2H Crossbow | 1.741 | 1.719 – 1.815 | 1.424 – 2.028 | 22.6 | 3% / 64% | 89,968 | 101.7 | 82.1 – 133.2 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dawnsteel 2H Crossbow | 2.297 | 2.251 – 2.378 | 1.87 – 2.663 | 7.9 | 45% / 68% | 84,187 | 95.2 | 76.8 – 124.4 | 992 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Dawnsteel 2H Crossbow | 1.131 | 1.114 – 1.178 | 0.922 – 1.312 | 11.2 | 22% / 75% | 130,542 | 147.6 | 119.3 – 193.3 | 989 Dragon Bone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Dawnsteel 2H Crossbow | 1.939 | 1.923 – 2.038 | 1.605 – 2.27 | 31.2 | 37% / 73% | 127,966 | 144.7 | 116.3 – 189.6 | 968 Dragon Bone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Dawnsteel 2H Crossbow | 0.736 | 0.768 – 0.849 | 0.633 – 1.72 | 10.2 | 28% / 65% | 103,809 | 117.4 | 94.8 – 153.3 | 990 Dragon Bone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dawnsteel 2H Crossbow | 3.267 | 3.228 – 3.405 | 2.691 – 3.795 | 36.5 | 6% / 64% | 134,655 | 152.2 | 122.2 – 199.7 | 963 Dragon Bone Bolts | 0.02 | Windy Plains |
| Baby Wurm | 79 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 1.245 | 0 – 1.632 | — | 34% / 65% |  |  | 127.6 – 211.3 | 0 Dragon Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Dawnsteel 2H Crossbow | 0.841 | 0.877 – 0.969 | 0.724 – 1.994 | 12 | 33% / 63% | 91,862 | 103.8 | 83.8 – 135.6 | 988 Dragon Bone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dawnsteel 2H Crossbow | 1.48 | 1.641 – 2.327 | 1.325 – 3.026 | 21.4 | 53% / 72% | 113,244 | 128 | 102.6 – 166.7 | 978 Dragon Bone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Dawnsteel 2H Crossbow | 0.99 | 0.978 – 1.033 | 0.809 – 1.156 | 14.5 | 21% / 61% | 101,885 | 115.2 | 93.1 – 151.2 | 985 Dragon Bone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Dawnsteel 2H Crossbow | 1.44 | 1.417 – 1.499 | 1.174 – 1.67 | 12.3 | 26% / 67% | 124,265 | 140.5 | 113.5 – 184.1 | 987 Dragon Bone Bolts | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dawnsteel 2H Crossbow | 1.25 | 1.231 – 1.302 | 1.019 – 1.45 | 10.7 | 25% / 76% | 140,434 | 158.8 | 128.3 – 207.8 | 989 Dragon Bone Bolts | 0.83 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dawnsteel 2H Crossbow | 1.327 | 1.305 – 1.38 | 1.082 – 1.537 | 11.4 | 29% / 83% | 192,288 | 217.4 | 175.7 – 283.9 | 988 Dragon Bone Bolts | 5.25 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Dawnsteel 2H Crossbow | 0.824 | 0.909 – 1.543 | 0.736 – 2.031 | 11.5 | 35% / 72% | 143,541 | 162.3 | 131.2 – 211.9 | 988 Dragon Bone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Dawnsteel 2H Crossbow | 0.854 | 0.882 – 0.971 | 0.734 – 1.579 | 7.3 | 26% / 68% | 37,650 | 42.6 | 34.3 – 55.7 | 992 Dragon Bone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Dawnsteel 2H Crossbow | 1.464 | 1.444 – 1.526 | 1.195 – 1.706 | 15.1 | 29% / 78% | 175,048 | 197.9 | 160 – 259.9 | 985 Dragon Bone Bolts | 0.1 | Windy Plains |
| Elder Vampire | 82 | Powerful | Dawnsteel 2H Crossbow | 0.913 | 0.9 – 0.953 | 0.744 – 1.062 | 9.8 | 2% / 63% | 159,505 | 180.3 | 145.6 – 235.9 | 990 Dragon Bone Bolts | 7.8 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Dawnsteel 2H Crossbow | 0.017 | 0.019 – 1.245 | 0.015 – 1.648 | 0.2 | 33% / 67% | 126,268 | 142.8 | 114.8 – 186.1 | 1,000 Dragon Bone Bolts | 5 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Dawnsteel 2H Crossbow | 0.829 | 0.816 – 0.862 | 0.675 – 0.962 | 7.6 | 18% / 67% | 150,744 | 170.4 | 137.6 – 222.8 | 992 Dragon Bone Bolts | 12.04 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Dawnsteel 2H Crossbow | 0.272 | 0.301 – 1.097 | 0.243 – 1.424 | 1 | 37% / 69% | 158,139 | 178.8 | 143.8 – 233.5 | 999 Dragon Bone Bolts | 7.77 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Dawnsteel 2H Crossbow | 0.738 | 0.763 – 0.837 | 0.636 – 1.145 | 3.5 | 22% / 73% | 147,132 | 166.3 | 134 – 217.5 | 996 Dragon Bone Bolts | 2.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Dawnsteel 2H Crossbow | 1.304 | 1.361 – 1.501 | 1.124 – 2.928 | 17.5 | 5% / 64% | 118,192 | 133.6 | 107.2 – 174.6 | 982 Dragon Bone Bolts | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Dawnsteel 2H Crossbow | 1.991 | 1.955 – 2.071 | 1.627 – 2.31 | 18.3 | 36% / 69% | 163,863 | 185.3 | 149.9 – 243.1 | 981 Dragon Bone Bolts | 4.25 | Windy Plains |
| Black Dragon | 85 | Powerful | Dawnsteel 2H Crossbow | 0.864 | 0.851 – 0.899 | 0.704 – 1.003 | 7.5 | 17% / 79% | 169,969 | 192.2 | 155.1 – 251.2 | 992 Dragon Bone Bolts | 9.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Dawnsteel 2H Crossbow | 3.006 | 2.961 – 3.123 | 2.453 – 3.483 | 25.3 | 63% / 77% | 196,293 | 221.9 | 178.7 – 290.3 | 974 Dragon Bone Bolts | 7.22 | Windy Plains |
| Blood Imp | 86 | Powerful | Dawnsteel 2H Crossbow | 0.611 | 0.6 – 0.636 | 0.497 – 0.709 | 5.3 | 14% / 68% | 150,563 | 170.2 | 137.3 – 222.7 | 995 Dragon Bone Bolts | 0.32 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Dawnsteel 2H Crossbow | 2.103 | 2.071 – 2.193 | 1.719 – 2.443 | 17.4 | 4% / 69% | 139,433 | 157.6 | 127.5 – 206.9 | 982 Dragon Bone Bolts | 4.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Dawnsteel 2H Crossbow | 0.727 | 0.714 – 0.757 | 0.591 – 0.844 | 5.7 | 17% / 69% | 161,565 | 182.7 | 147.4 – 238.9 | 994 Dragon Bone Bolts | 18.14 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Dawnsteel 2H Crossbow | 0.915 | 0.898 – 0.951 | 0.744 – 1.06 | 6.9 | 21% / 67% | 166,942 | 188.7 | 152.3 – 246.8 | 993 Dragon Bone Bolts | 12.87 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Dawnsteel 2H Crossbow | 0.777 | 0.763 – 0.808 | 0.632 – 0.901 | 5.7 | 16% / 8% | 178,327 | 201.6 | 162.7 – 263.7 | 994 Dragon Bone Bolts | 13.47 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Dawnsteel 2H Crossbow | 0.87 | 0.854 – 0.905 | 0.708 – 1.009 | 5.7 | 21% / 68% | 172,424 | 194.9 | 157.3 – 255 | 994 Dragon Bone Bolts | 21.67 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Dawnsteel 2H Crossbow | 1.076 | 1.06 – 1.121 | 0.876 – 1.248 | 8.8 | 25% / 64% | 171,666 | 194.1 | 156.7 – 253.8 | 991 Dragon Bone Bolts | 24.8 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Dawnsteel 2H Crossbow | 0.971 | 0.952 – 1.009 | 0.79 – 1.126 | 6.4 | 21% / 79% | 189,064 | 213.8 | 172.5 – 279.5 | 994 Dragon Bone Bolts | 14.56 | Bloodlands |
| Blood Summoner | 90 | Powerful | Dawnsteel 2H Crossbow | 1.91 | 1.874 – 1.986 | 1.558 – 2.213 | 12.6 | 38% / 71% | 159,634 | 180.5 | 145.9 – 236.6 | 987 Dragon Bone Bolts | 7.74 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Dawnsteel 2H Crossbow | 0.737 | 0.727 – 0.769 | 0.6 – 0.855 | 5.8 | 16% / 75% | 175,606 | 198.5 | 160.2 – 259.7 | 994 Dragon Bone Bolts | 19.35 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Dawnsteel 2H Crossbow | 0.639 | 0.625 – 0.661 | 0.518 – 0.741 | 1.2 | 14% / 83% | 180,498 | 204.1 | 164.5 – 266.4 | 999 Dragon Bone Bolts | 14.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Dawnsteel 2H Crossbow | 1.314 | 1.294 – 1.369 | 1.071 – 1.525 | 10.1 | 26% / 69% | 157,220 | 177.8 | 143.6 – 232.6 | 990 Dragon Bone Bolts | 11.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Dawnsteel 2H Crossbow | 1.026 | 1.008 – 1.065 | 0.835 – 1.189 | 7.8 | 24% / 65% | 181,756 | 205.5 | 165.9 – 268.6 | 992 Dragon Bone Bolts | 34.25 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Dawnsteel 2H Crossbow | 1.583 | 1.553 – 1.645 | 1.287 – 1.837 | 5.5 | 33% / 75% | 150,036 | 169.6 | 136.9 – 221.9 | 994 Dragon Bone Bolts | 2.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Dawnsteel 2H Crossbow | 1.188 | 1.165 – 1.233 | 0.968 – 1.377 | 8.7 | 28% / 65% | 183,131 | 207 | 167.2 – 270.7 | 991 Dragon Bone Bolts | 36.43 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Dawnsteel 2H Crossbow | 0.929 | 0.914 – 0.969 | 0.756 – 1.078 | 8.1 | 19% / 8% | 248,621 | 281.1 | 226.9 – 367.4 | 992 Dragon Bone Bolts | 55.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 0.797 | 0 – 1.046 | — | 24% / 75% |  |  | 141.7 – 235.5 | 0 Dragon Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Dawnsteel 2H Crossbow | 0.027 | 0.029 – 0.54 | 0.024 – 0.71 | 0.2 | 15% / 72% | 170,167 | 192.4 | 154.7 – 251.3 | 1,000 Dragon Bone Bolts | 15.87 | Storm Valley |
| Storm Dragon | 92 | Powerful | Dawnsteel 2H Crossbow | 0.695 | 0.681 – 0.72 | 0.564 – 0.806 | 2.1 | 15% / 81% | 171,082 | 193.4 | 155.9 – 252.6 | 998 Dragon Bone Bolts | 10.46 | Storm Valley |
| Storm Elemental | 92 | Powerful | Dawnsteel 2H Crossbow | 1.075 | 1.059 – 1.121 | 0.875 – 1.249 | 8.9 | 21% / 73% | 125,039 | 141.4 | 114.2 – 184.8 | 991 Dragon Bone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Dawnsteel 2H Crossbow | 0.537 | 0.529 – 0.56 | 0.437 – 0.624 | 4.7 | 12% / 71% | 194,663 | 220.1 | 177.5 – 287.9 | 995 Dragon Bone Bolts | 16.86 | Storm Valley |
| Storm Lynx | 92 | Powerful | Dawnsteel 2H Crossbow | 0.745 | 0.733 – 0.776 | 0.606 – 0.864 | 6.8 | 15% / 81% | 191,976 | 217 | 175.2 – 283.8 | 993 Dragon Bone Bolts | 9.87 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Dawnsteel 2H Crossbow | 0.578 | 0.568 – 0.602 | 0.47 – 0.671 | 4.8 | 12% / 79% | 221,573 | 250.5 | 202.1 – 327.8 | 995 Dragon Bone Bolts | 50.41 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Dawnsteel 2H Crossbow | 0.638 | 0.627 – 0.664 | 0.519 – 0.741 | 5.4 | 15% / 72% | 175,697 | 198.6 | 160.3 – 259.9 | 994 Dragon Bone Bolts | 46.82 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Dawnsteel 2H Crossbow | 0.835 | 0.823 – 0.871 | 0.68 – 0.969 | 7.4 | 19% / 69% | 169,301 | 191.4 | 154.5 – 250.3 | 992 Dragon Bone Bolts | 11.26 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Dawnsteel 2H Crossbow | 0.301 | 0.333 – 1.299 | 0.267 – 1.719 | 3.1 | 32% / 79% | 170,357 | 192.6 | 155 – 251.4 | 997 Dragon Bone Bolts | 21 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Dawnsteel 2H Crossbow | 0.376 | 0.416 – 1.776 | 0.334 – 2.342 | 3.8 | 4% / 7% | 141,438 | 159.9 | 128.8 – 208.3 | 996 Dragon Bone Bolts | 10.31 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Dawnsteel 2H Crossbow | 1.041 | 1.024 – 1.082 | 0.847 – 1.207 | 8.4 | 2% / 73% | 193,180 | 218.4 | 176.3 – 285.5 | 991 Dragon Bone Bolts | 31.41 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Dawnsteel 2H Crossbow | 0.606 | 0.593 – 0.627 | 0.492 – 0.703 | 3 | 15% / 72% | 159,427 | 180.2 | 145.3 – 235.6 | 997 Dragon Bone Bolts | 15.23 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Dawnsteel 2H Crossbow | 0.029 | 0.032 – 1.135 | 0.025 – 1.501 | 0.3 | 31% / 7% | 159,803 | 180.7 | 145.2 – 235.8 | 1,000 Dragon Bone Bolts | 30.42 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Dawnsteel 2H Crossbow | 0.103 | 0.114 – 1.582 | 0.092 – 2.092 | 1 | 4% / 78% | 169,628 | 191.8 | 154.2 – 249.4 | 999 Dragon Bone Bolts | 22.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Dawnsteel 2H Crossbow | 0.169 | 0.187 – 1.691 | 0.15 – 2.237 | 1.5 | 39% / 71% | 116,188 | 131.4 | 105.7 – 170.9 | 998 Dragon Bone Bolts | 0.07 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Dawnsteel 2H Crossbow | 0.777 | 0.763 – 0.809 | 0.631 – 0.901 | 4 | 19% / 7% | 199,499 | 225.5 | 181.9 – 295 | 996 Dragon Bone Bolts | 40.36 | Drowned Abyss |
| Drowned One | 95 | Powerful | Dawnsteel 2H Crossbow | 1.704 | 1.676 – 1.771 | 1.389 – 1.974 | 10.4 | 34% / 73% | 183,247 | 207.2 | 167.4 – 271.2 | 989 Dragon Bone Bolts | 15.66 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Dawnsteel 2H Crossbow | 0.54 | 0.531 – 0.563 | 0.439 – 0.627 | 3.2 | 12% / 8% | 170,960 | 193.3 | 155.9 – 252.6 | 997 Dragon Bone Bolts | 2.22 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Dawnsteel 2H Crossbow | 1.682 | 1.653 – 1.746 | 1.369 – 1.949 | 8.3 | 34% / 73% | 161,188 | 182.2 | 147.1 – 238.2 | 992 Dragon Bone Bolts | 14.7 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Dawnsteel 2H Crossbow | 0.823 | 0.805 – 0.851 | 0.668 – 0.953 | 0.6 | 17% / 78% | 104,048 | 117.6 | 94.8 – 153.7 | 999 Dragon Bone Bolts | 1.39 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Dawnsteel 2H Crossbow | 0.691 | 0.661 – 0.788 | 0.523 – 3.116 | 443.9 | 93% / 3% | 29 | 0 | 0 – 0.1 | 547 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Dawnsteel 2H Crossbow | 0.694 | 0.665 – 0.794 | 0.526 – 3.44 | 446 | 92% / 3% | 25 | 0 | 0 – 0 | 545 Dragon Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Dawnsteel 2H Crossbow | 0.707 | 0.676 – 0.809 | 0.535 – 3.738 | 454.3 | 93% / 2% | 11 | 0 | 0 – 0 | 537 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Dawnsteel 2H Crossbow | 1.264 | 1.214 – 1.424 | 0.977 – 3.27 | 406.3 | 91% / 4% | 98 | 0.1 | 0.1 – 0.2 | 586 Dragon Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Dawnsteel 2H Crossbow | 1.303 | 1.252 – 1.472 | 0.998 – 3.572 | 418.8 | 91% / 4% | 52 | 0.1 | 0 – 0.1 | 573 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Dawnsteel 2H Crossbow | 1.532 | 1.478 – 1.726 | 1.189 – 3.328 | 393.9 | 91% / 5% | 122 | 0.1 | 0.1 – 0.2 | 598 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Dawnsteel 2H Crossbow | 1.797 | 1.742 – 2.025 | 1.393 – 4.073 | 385 | 9% / 4% | 68 | 0.1 | 0.1 – 0.1 | 608 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Dawnsteel 2H Crossbow | 1.507 | 1.469 – 1.704 | 1.169 – 3.17 | 387.5 | 86% / 7% | 370 | 0.4 | 0.3 – 0.6 | 605 Dragon Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Dawnsteel 2H Crossbow | 1.992 | 1.935 – 2.232 | 1.546 – 3.408 | 365.8 | 89% / 7% | 239 | 0.3 | 0.2 – 0.4 | 627 Dragon Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Dawnsteel 2H Crossbow | 1.778 | 1.731 – 2.011 | 1.378 – 3.549 | 380.9 | 86% / 1% | 474 | 0.5 | 0.4 – 0.7 | 612 Dragon Bone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Dawnsteel 2H Crossbow | 2.862 | 2.801 – 3.094 | 2.353 – 3.828 | 229.9 | 86% / 1% | 672 | 0.8 | 0.6 – 1 | 766 Dragon Bone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Dawnsteel 2H Crossbow | 2.073 | 2.01 – 2.324 | 1.668 – 3.441 | 333.2 | 84% / 8% | 501 | 0.6 | 0.4 – 0.8 | 660 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Dawnsteel 2H Crossbow | 2.036 | 1.982 – 2.302 | 1.586 – 3.945 | 374 | 86% / 8% | 285 | 0.3 | 0.2 – 0.5 | 619 Dragon Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Dawnsteel 2H Crossbow | 3.051 | 2.985 – 3.367 | 2.473 – 4.444 | 301.7 | 85% / 1% | 856 | 1 | 0.8 – 1.3 | 692 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Dawnsteel 2H Crossbow | 2.417 | 2.359 – 2.704 | 1.955 – 3.793 | 310.7 | 82% / 2% | 3,563 | 4 | 3.1 – 5.5 | 683 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Long-Range | Dawnsteel 2H Crossbow | 2.654 | 2.606 – 2.885 | 2.172 – 3.742 | 243.7 | 72% / 17% | 5,440 | 6.2 | 4.8 – 8.1 | 752 Dragon Bone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Dawnsteel 2H Crossbow | 2.817 | 2.766 – 3.062 | 2.31 – 3.949 | 241.4 | 83% / 13% | 1,913 | 2.2 | 1.7 – 2.8 | 754 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Dawnsteel 2H Crossbow | 2.244 | 2.196 – 2.48 | 1.81 – 3.268 | 288.5 | 76% / 15% | 3,820 | 4.3 | 3.3 – 5.8 | 706 Dragon Bone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Dawnsteel 2H Crossbow | 3.682 | 3.62 – 3.912 | 3.077 – 4.539 | 157.8 | 8% / 16% | 2,776 | 3.1 | 2.5 – 4.1 | 839 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Dawnsteel 2H Crossbow | 2.477 | 2.443 – 2.664 | 2.066 – 3.304 | 167.6 | 58% / 23% | 9,784 | 11.1 | 8.6 – 14.4 | 829 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Dawnsteel 2H Crossbow | 3.229 | 3.178 – 3.503 | 2.654 – 4.41 | 230.6 | 76% / 16% | 2,953 | 3.3 | 2.6 – 4.4 | 765 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Dawnsteel 2H Crossbow | 2.879 | 2.817 – 3.15 | 2.339 – 4.153 | 264.4 | 76% / 16% | 3,486 | 3.9 | 3.1 – 5.2 | 730 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Dawnsteel 2H Crossbow | 2.039 | 2.01 – 2.219 | 1.682 – 3.061 | 218.4 | 58% / 26% | 7,502 | 8.5 | 6.7 – 11.1 | 777 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Dawnsteel 2H Crossbow | 3.203 | 3.146 – 3.425 | 2.667 – 4.04 | 179 | 72% / 32% | 17,044 | 19.3 | 15.2 – 25.1 | 818 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Dawnsteel 2H Crossbow | 2.859 | 2.819 – 3.057 | 2.386 – 3.637 | 153.2 | 63% / 31% | 12,214 | 13.8 | 10.9 – 17.9 | 844 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Dawnsteel 2H Crossbow | 2.764 | 2.709 – 3.009 | 2.255 – 3.976 | 253.8 | 73% / 2% | 5,264 | 6 | 4.6 – 7.8 | 741 Dragon Bone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Dawnsteel 2H Crossbow | 2.777 | 2.734 – 2.95 | 2.31 – 3.417 | 142.8 | 65% / 22% | 8,065 | 9.1 | 7.2 – 11.8 | 854 Dragon Bone Bolts | 0 | Murkwoods |
| Treant | 36 | Long-Range | Dawnsteel 2H Crossbow | 1.907 | 2.151 – 3.109 | 1.728 – 4.122 | 98 | 8% / 33% | 7,984 | 9 | 6.6 – 11.5 | 900 Dragon Bone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Dawnsteel 2H Crossbow | 2.422 | 2.396 – 2.576 | 2.015 – 3.007 | 115.3 | 55% / 25% | 18,570 | 21 | 16.6 – 27.1 | 882 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Dawnsteel 2H Crossbow | 2.371 | 2.342 – 2.524 | 1.97 – 2.981 | 132.5 | 56% / 23% | 11,321 | 12.8 | 10.1 – 16.6 | 865 Dragon Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Dawnsteel 2H Crossbow | 3.673 | 3.601 – 3.888 | 3.057 – 4.397 | 157.4 | 86% / 22% | 11,972 | 13.5 | 10.6 – 17.7 | 840 Dragon Bone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Dawnsteel 2H Crossbow | 1.089 | 1.155 – 1.314 | 0.952 – 3.893 | 46.7 | 68% / 24% | 9,642 | 10.9 | 8.1 – 14.1 | 952 Dragon Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Dawnsteel 2H Crossbow | 2.683 | 2.652 – 2.834 | 2.228 – 3.255 | 107.8 | 53% / 37% | 23,735 | 26.8 | 21.2 – 34.6 | 890 Dragon Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Dawnsteel 2H Crossbow | 1.916 | 1.896 – 2.029 | 1.589 – 2.351 | 82.1 | 42% / 27% | 19,250 | 21.8 | 17.3 – 28.3 | 916 Dragon Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Dawnsteel 2H Crossbow | 3.319 | 3.263 – 3.544 | 2.775 – 4.168 | 158.1 | 67% / 24% | 8,437 | 9.5 | 7.5 – 12.4 | 839 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Dawnsteel 2H Crossbow | 2.53 | 2.5 – 2.686 | 2.11 – 3.106 | 125.1 | 52% / 36% | 16,012 | 18.1 | 14.3 – 23.4 | 872 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Dawnsteel 2H Crossbow | 2.569 | 2.54 – 2.712 | 2.13 – 3.128 | 103.2 | 57% / 26% | 12,458 | 14.1 | 11.1 – 18.2 | 895 Dragon Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Dawnsteel 2H Crossbow | 2.414 | 2.39 – 2.548 | 2.004 – 2.961 | 103.5 | 49% / 38% | 19,020 | 21.5 | 17 – 27.7 | 894 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Dawnsteel 2H Crossbow | 3.399 | 3.357 – 3.616 | 2.824 – 4.2 | 132.4 | 66% / 3% | 20,927 | 23.7 | 18.7 – 30.6 | 865 Dragon Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Dawnsteel 2H Crossbow | 1.779 | 1.759 – 1.855 | 1.462 – 2.075 | 27.9 | 35% / 52% | 33,900 | 38.3 | 30.8 – 50.1 | 972 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Dawnsteel 2H Crossbow | 3.063 | 3.026 – 3.221 | 2.54 – 3.634 | 74.3 | 58% / 51% | 35,116 | 39.7 | 31.8 – 51.8 | 924 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Dawnsteel 2H Crossbow | 2.062 | 2.041 – 2.19 | 1.711 – 2.546 | 94.7 | 46% / 27% | 18,510 | 20.9 | 16.6 – 27 | 904 Dragon Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Dawnsteel 2H Crossbow | 3.198 | 3.159 – 3.383 | 2.655 – 3.871 | 114.2 | 64% / 45% | 32,414 | 36.6 | 28.9 – 47.3 | 884 Dragon Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Dawnsteel 2H Crossbow | 0.857 | 0.91 – 1.035 | 0.748 – 2.625 | 44.1 | 49% / 4% | 33,485 | 37.9 | 28.8 – 49.2 | 955 Dragon Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Dawnsteel 2H Crossbow | 3.249 | 3.21 – 3.443 | 2.699 – 3.927 | 119.4 | 6% / 3% | 12,250 | 13.8 | 10.9 – 17.9 | 878 Dragon Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Dawnsteel 2H Crossbow | 1.089 | 1.215 – 2.632 | 0.987 – 3.398 | 38.9 | 66% / 27% | 12,180 | 13.8 | 10.5 – 17.7 | 960 Dragon Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Dawnsteel 2H Crossbow | 2.729 | 2.691 – 2.885 | 2.256 – 3.297 | 92.3 | 54% / 41% | 20,037 | 22.6 | 17.9 – 29.2 | 906 Dragon Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Dawnsteel 2H Crossbow | 2.15 | 2.124 – 2.265 | 1.782 – 2.573 | 72.7 | 45% / 27% | 19,795 | 22.4 | 17.9 – 29.2 | 926 Dragon Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Dawnsteel 2H Crossbow | 0.695 | 0.733 – 0.822 | 0.604 – 2.086 | 31.9 | 4% / 29% | 28,588 | 32.3 | 25 – 42.1 | 968 Dragon Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Dawnsteel 2H Crossbow | 1.837 | 1.823 – 1.946 | 1.528 – 2.191 | 56.2 | 34% / 53% | 42,354 | 47.9 | 38.5 – 62.3 | 943 Dragon Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Dawnsteel 2H Crossbow | 0.828 | 0.872 – 0.968 | 0.718 – 2.425 | 28.8 | 46% / 33% | 23,089 | 26.1 | 20.4 – 34.1 | 971 Dragon Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Dawnsteel 2H Crossbow | 1.842 | 1.825 – 1.952 | 1.532 – 2.216 | 65.8 | 39% / 3% | 21,500 | 24.3 | 19.5 – 31.6 | 933 Dragon Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Dawnsteel 2H Crossbow | 0.767 | 0.81 – 0.908 | 0.666 – 2.225 | 29.9 | 43% / 34% | 38,616 | 43.7 | 34.1 – 57 | 970 Dragon Bone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Dawnsteel 2H Crossbow | 2.424 | 2.402 – 2.545 | 2.01 – 2.827 | 48 | 49% / 38% | 30,395 | 34.4 | 27.6 – 44.9 | 951 Dragon Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Dawnsteel 2H Crossbow | 2.525 | 2.495 – 2.659 | 2.093 – 3 | 72.2 | 48% / 47% | 40,426 | 45.7 | 36.6 – 59.5 | 926 Dragon Bone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Dawnsteel 2H Crossbow | 1.097 | 1.094 – 1.171 | 0.918 – 1.357 | 50.4 | 22% / 49% | 55,863 | 63.2 | 50.7 – 82.4 | 949 Dragon Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Dawnsteel 2H Crossbow | 2.045 | 2.028 – 2.157 | 1.702 – 2.41 | 57.2 | 42% / 36% | 29,152 | 33 | 26.5 – 42.9 | 942 Dragon Bone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Dawnsteel 2H Crossbow | 0.446 | 0.444 – 0.471 | 0.369 – 0.533 | 14.3 | 9% / 32% | 35,182 | 39.8 | 32.2 – 52.2 | 985 Dragon Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Dawnsteel 2H Crossbow | 0.993 | 1.051 – 1.188 | 0.864 – 3.297 | 36.5 | 55% / 35% | 31,121 | 35.2 | 26.9 – 45.8 | 963 Dragon Bone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Dawnsteel 2H Crossbow | 2.449 | 2.416 – 2.638 | 2.047 – 3.342 | 157.4 | 55% / 41% | 37,299 | 42.2 | 33.1 – 54.8 | 840 Dragon Bone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Dawnsteel 2H Crossbow | 1.432 | 1.573 – 3.275 | 1.283 – 4.243 | 38.4 | 68% / 35% | 19,240 | 21.8 | 16.7 – 28 | 961 Dragon Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Dawnsteel 2H Crossbow | 1.635 | 1.626 – 1.726 | 1.354 – 1.941 | 44.7 | 33% / 35% | 36,616 | 41.4 | 33.2 – 54.2 | 954 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Dawnsteel 2H Crossbow | 2.434 | 2.407 – 2.546 | 2.005 – 2.829 | 42.3 | 44% / 62% | 67,074 | 75.8 | 60.9 – 99.2 | 957 Dragon Bone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Dawnsteel 2H Crossbow | 3.322 | 3.275 – 3.479 | 2.743 – 3.941 | 83.8 | 59% / 39% | 22,936 | 25.9 | 20.6 – 33.7 | 915 Dragon Bone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Dawnsteel 2H Crossbow | 1.609 | 1.601 – 1.699 | 1.332 – 1.911 | 43.1 | 3% / 52% | 60,423 | 68.3 | 54.9 – 89.4 | 956 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Dawnsteel 2H Crossbow | 0.553 | 0.583 – 0.646 | 0.478 – 1.752 | 18.2 | 34% / 36% | 38,768 | 43.8 | 34.8 – 57.1 | 981 Dragon Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Dawnsteel 2H Crossbow | 2.49 | 2.467 – 2.623 | 2.071 – 2.931 | 56.2 | 47% / 61% | 62,546 | 70.7 | 56.8 – 92 | 943 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Dawnsteel 2H Crossbow | 0.479 | 0.533 – 1.909 | 0.428 – 2.495 | 11.8 | 46% / 41% | 54,004 | 61 | 47.7 – 78.5 | 988 Dragon Bone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Dawnsteel 2H Crossbow | 2.956 | 2.928 – 3.098 | 2.45 – 3.442 | 47.5 | 5% / 39% | 37,618 | 42.5 | 34.2 – 55.6 | 952 Dragon Bone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Dawnsteel 2H Crossbow | 1.909 | 1.891 – 2.009 | 1.581 – 2.238 | 40.2 | 39% / 48% | 42,674 | 48.2 | 38.7 – 63.2 | 959 Dragon Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Dawnsteel 2H Crossbow | 1.171 | 1.3 – 2.963 | 1.049 – 3.848 | 27.4 | 65% / 62% | 54,056 | 61.1 | 47 – 78.4 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Dawnsteel 2H Crossbow | 0.843 | 0.93 – 1.959 | 0.755 – 2.561 | 21.7 | 48% / 4% | 45,216 | 51.1 | 40.1 – 66 | 978 Dragon Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Dawnsteel 2H Crossbow | 1.727 | 1.932 – 2.861 | 1.565 – 3.728 | 35.2 | 58% / 49% | 53,435 | 60.4 | 47.4 – 78 | 964 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.647 | 0.674 – 0.749 | 0.557 – 1.557 | 13.6 | 29% / 41% | 56,667 | 64.1 | 51.6 – 83.6 | 986 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Dawnsteel 2H Crossbow | 1.242 | 1.304 – 1.44 | 1.075 – 3.299 | 26.2 | 53% / 45% | 50,954 | 57.6 | 45.7 – 75.2 | 973 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Dawnsteel 2H Crossbow | 0.675 | 0.705 – 0.782 | 0.581 – 1.725 | 14.2 | 29% / 6% | 65,795 | 74.4 | 59.7 – 97.1 | 986 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Dawnsteel 2H Crossbow | 3.03 | 2.995 – 3.169 | 2.516 – 3.539 | 64.9 | 52% / 46% | 45,754 | 51.7 | 41.6 – 67.2 | 934 Dragon Bone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Dawnsteel 2H Crossbow | 1.087 | 1.073 – 1.133 | 0.89 – 1.268 | 12.7 | 25% / 57% | 64,368 | 72.8 | 58.8 – 95.4 | 987 Dragon Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Dawnsteel 2H Crossbow | 1.246 | 1.236 – 1.308 | 1.029 – 1.457 | 23.6 | 25% / 52% | 81,230 | 91.8 | 74 – 120.2 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Dawnsteel 2H Crossbow | 1.003 | 1.048 – 1.164 | 0.866 – 2.727 | 20.1 | 43% / 46% | 54,785 | 61.9 | 49.4 – 80.7 | 980 Dragon Bone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Dawnsteel 2H Crossbow | 1.28 | 1.267 – 1.343 | 1.056 – 1.495 | 27.4 | 26% / 43% | 60,759 | 68.7 | 55.3 – 89.8 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Dawnsteel 2H Crossbow | 1.817 | 1.799 – 1.905 | 1.499 – 2.12 | 27.5 | 33% / 69% | 97,531 | 110.3 | 88.7 – 144.2 | 972 Dragon Bone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Dawnsteel 2H Crossbow | 1.171 | 1.161 – 1.228 | 0.965 – 1.369 | 21.5 | 21% / 67% | 97,234 | 109.9 | 88.8 – 144 | 978 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Dawnsteel 2H Crossbow | 0.547 | 0.604 – 2.482 | 0.488 – 3.223 | 10.2 | 55% / 7% | 98,666 | 111.5 | 87.2 – 143.4 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Dawnsteel 2H Crossbow | 1.152 | 1.143 – 1.209 | 0.949 – 1.349 | 20 | 21% / 68% | 93,837 | 106.1 | 85.8 – 139.1 | 980 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Dawnsteel 2H Crossbow | 2.038 | 2.019 – 2.135 | 1.68 – 2.376 | 35.9 | 38% / 66% | 95,883 | 108.4 | 87 – 142.2 | 963 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Dawnsteel 2H Crossbow | 0.87 | 0.859 – 0.911 | 0.714 – 1.02 | 14.2 | 18% / 52% | 76,534 | 86.5 | 70 – 113.5 | 986 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Dawnsteel 2H Crossbow | 2.214 | 2.187 – 2.307 | 1.821 – 2.572 | 35.6 | 38% / 52% | 54,088 | 61.1 | 49.1 – 80.2 | 964 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Dawnsteel 2H Crossbow | 0.851 | 0.84 – 0.89 | 0.697 – 0.996 | 12.7 | 17% / 54% | 96,383 | 109 | 88.1 – 142.8 | 987 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Long-Range | Dawnsteel 2H Crossbow | 0.555 | 0.547 – 0.579 | 0.451 – 0.646 | 5.8 | 12% / 49% | 81,740 | 92.4 | 74.6 – 120.9 | 994 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Dawnsteel 2H Crossbow | 0.175 | 0.194 – 1.987 | 0.155 – 2.606 | 2.9 | 5% / 59% | 85,622 | 96.8 | 76.3 – 125 | 997 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Dawnsteel 2H Crossbow | 1.129 | 1.114 – 1.178 | 0.923 – 1.316 | 17.5 | 23% / 49% | 73,616 | 83.2 | 67.3 – 109.2 | 982 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Dawnsteel 2H Crossbow | 2.045 | 2.027 – 2.146 | 1.687 – 2.392 | 29.9 | 36% / 54% | 61,639 | 69.7 | 56 – 91.3 | 970 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Dawnsteel 2H Crossbow | 1.646 | 1.625 – 1.713 | 1.344 – 1.912 | 22.8 | 34% / 56% | 89,313 | 101 | 81.5 – 132.2 | 977 Dragon Bone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Dawnsteel 2H Crossbow | 2.009 | 1.987 – 2.097 | 1.654 – 2.345 | 26.4 | 35% / 55% | 64,097 | 72.5 | 58.3 – 94.7 | 973 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Dawnsteel 2H Crossbow | 0.84 | 0.829 – 0.879 | 0.688 – 0.983 | 11.9 | 17% / 56% | 114,729 | 129.7 | 104.8 – 169.9 | 988 Dragon Bone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Dawnsteel 2H Crossbow | 1.902 | 1.876 – 1.985 | 1.557 – 2.214 | 19.6 | 34% / 56% | 67,222 | 76 | 61.5 – 99.7 | 980 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Dawnsteel 2H Crossbow | 0 | 0 – 1.494 | 0 – 1.958 | 0 | 43% / 66% | 85,404 | 96.5 | 77.6 – 126 | 1,000 Dragon Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Dawnsteel 2H Crossbow | 1.941 | 1.919 – 2.022 | 1.591 – 2.26 | 25.2 | 34% / 62% | 88,054 | 99.5 | 80.2 – 130.2 | 974 Dragon Bone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Dawnsteel 2H Crossbow | 1.247 | 1.222 – 1.291 | 1.013 – 1.447 | 4.3 | 24% / 67% | 83,246 | 94.1 | 75.9 – 123.1 | 996 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Dawnsteel 2H Crossbow | 1.357 | 1.335 – 1.414 | 1.107 – 1.574 | 13.4 | 26% / 75% | 128,987 | 145.8 | 117.9 – 191.3 | 986 Dragon Bone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Dawnsteel 2H Crossbow | 2.16 | 2.144 – 2.272 | 1.788 – 2.53 | 34.7 | 42% / 72% | 126,053 | 142.5 | 114.5 – 187.1 | 965 Dragon Bone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Dawnsteel 2H Crossbow | 0.821 | 0.856 – 0.946 | 0.706 – 1.912 | 11.3 | 31% / 64% | 101,889 | 115.2 | 93 – 150.4 | 988 Dragon Bone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Dawnsteel 2H Crossbow | 2.093 | 2.067 – 2.185 | 1.72 – 2.444 | 23.4 | 38% / 63% | 134,094 | 151.6 | 122.3 – 198.4 | 976 Dragon Bone Bolts | 0.02 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Dawnsteel 2H Crossbow | 0 | 0 – 1.462 | 0 – 1.917 | — | 4% / 64% |  |  | 125.2 – 207.4 | 0 Dragon Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Dawnsteel 2H Crossbow | 0.928 | 0.967 – 1.069 | 0.798 – 2.191 | 13.3 | 36% / 62% | 89,977 | 101.7 | 82 – 132.8 | 986 Dragon Bone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Dawnsteel 2H Crossbow | 0.943 | 1.048 – 1.485 | 0.844 – 1.955 | 13.6 | 34% / 72% | 112,829 | 127.6 | 103 – 166.5 | 986 Dragon Bone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Dawnsteel 2H Crossbow | 1.015 | 1.002 – 1.059 | 0.83 – 1.185 | 14.8 | 21% / 6% | 99,723 | 112.7 | 91.2 – 148 | 985 Dragon Bone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Dawnsteel 2H Crossbow | 1.603 | 1.577 – 1.669 | 1.308 – 1.859 | 13.7 | 29% / 66% | 122,144 | 138.1 | 111.6 – 181.2 | 986 Dragon Bone Bolts | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Dawnsteel 2H Crossbow | 0.739 | 0.729 – 0.771 | 0.601 – 0.858 | 6.3 | 15% / 75% | 139,709 | 157.9 | 127.5 – 206.6 | 994 Dragon Bone Bolts | 0.82 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Dawnsteel 2H Crossbow | 0.67 | 0.658 – 0.697 | 0.545 – 0.777 | 5.7 | 15% / 83% | 192,390 | 217.5 | 175.5 – 284 | 994 Dragon Bone Bolts | 5.25 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Dawnsteel 2H Crossbow | 0.918 | 1.013 – 1.718 | 0.821 – 2.262 | 12.8 | 39% / 71% | 141,628 | 160.1 | 129.4 – 208.6 | 987 Dragon Bone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Dawnsteel 2H Crossbow | 0.954 | 0.984 – 1.085 | 0.819 – 1.762 | 8.2 | 29% / 67% | 37,050 | 41.9 | 33.8 – 54.8 | 992 Dragon Bone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Dawnsteel 2H Crossbow | 3.108 | 3.068 – 3.227 | 2.549 – 3.606 | 32 | 63% / 77% | 170,563 | 192.8 | 155 – 252.9 | 967 Dragon Bone Bolts | 0.09 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Dawnsteel 2H Crossbow | 0.937 | 0.923 – 0.977 | 0.763 – 1.089 | 10 | 2% / 61% | 156,375 | 176.8 | 142.8 – 231.3 | 990 Dragon Bone Bolts | 7.65 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Dawnsteel 2H Crossbow | 0.02 | 0.022 – 1.463 | 0.018 – 1.934 | 0.2 | 39% / 66% | 124,278 | 140.5 | 113 – 182.6 | 1,000 Dragon Bone Bolts | 4.92 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Dawnsteel 2H Crossbow | 0.998 | 0.981 – 1.037 | 0.812 – 1.157 | 9.2 | 22% / 66% | 148,183 | 167.5 | 135.3 – 219.1 | 991 Dragon Bone Bolts | 11.83 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Dawnsteel 2H Crossbow | 0.151 | 0.168 – 0.612 | 0.135 – 0.793 | 0.5 | 2% / 68% | 156,002 | 176.4 | 141.9 – 230.4 | 999 Dragon Bone Bolts | 7.66 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Dawnsteel 2H Crossbow | 0.827 | 0.855 – 0.937 | 0.712 – 1.283 | 3.9 | 25% / 72% | 145,430 | 164.4 | 132.4 – 215 | 996 Dragon Bone Bolts | 2.16 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Dawnsteel 2H Crossbow | 0.743 | 0.773 – 0.856 | 0.639 – 1.692 | 9.9 | 28% / 63% | 116,945 | 132.2 | 106.8 – 172.7 | 990 Dragon Bone Bolts | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Dawnsteel 2H Crossbow | 2.172 | 2.134 – 2.259 | 1.774 – 2.52 | 19.9 | 4% / 68% | 161,241 | 182.3 | 147.5 – 239 | 980 Dragon Bone Bolts | 4.18 | Windy Plains |
| Black Dragon | 85 | Long-Range | Dawnsteel 2H Crossbow | 1.041 | 1.024 – 1.083 | 0.848 – 1.208 | 9.1 | 21% / 78% | 168,427 | 190.4 | 153.8 – 249 | 991 Dragon Bone Bolts | 9.59 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Dawnsteel 2H Crossbow | 1 | 0.987 – 1.043 | 0.815 – 1.161 | 8.4 | 21% / 77% | 198,048 | 223.9 | 180.8 – 292.7 | 991 Dragon Bone Bolts | 7.29 | Windy Plains |
| Blood Imp | 86 | Long-Range | Dawnsteel 2H Crossbow | 0.628 | 0.617 – 0.654 | 0.511 – 0.729 | 5.5 | 14% / 67% | 148,353 | 167.7 | 135.3 – 219.4 | 994 Dragon Bone Bolts | 0.31 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Dawnsteel 2H Crossbow | 1.148 | 1.131 – 1.197 | 0.935 – 1.332 | 9.5 | 22% / 68% | 138,607 | 156.7 | 126.5 – 205 | 990 Dragon Bone Bolts | 4.74 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Dawnsteel 2H Crossbow | 0.878 | 0.862 – 0.913 | 0.714 – 1.018 | 6.8 | 2% / 68% | 159,120 | 179.9 | 145.2 – 235.2 | 993 Dragon Bone Bolts | 17.86 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Dawnsteel 2H Crossbow | 0.492 | 0.484 – 0.512 | 0.4 – 0.571 | 3.7 | 11% / 66% | 164,870 | 186.4 | 150.3 – 243.7 | 996 Dragon Bone Bolts | 12.71 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Dawnsteel 2H Crossbow | 0.937 | 0.92 – 0.974 | 0.762 – 1.086 | 6.9 | 2% / 79% | 176,868 | 200 | 161.4 – 261.5 | 993 Dragon Bone Bolts | 13.36 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Dawnsteel 2H Crossbow | 0.468 | 0.459 – 0.487 | 0.38 – 0.542 | 3.1 | 11% / 67% | 170,288 | 192.5 | 155.2 – 251.6 | 997 Dragon Bone Bolts | 21.4 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Dawnsteel 2H Crossbow | 0.587 | 0.579 – 0.612 | 0.477 – 0.682 | 4.8 | 14% / 63% | 169,237 | 191.3 | 154.3 – 250.3 | 995 Dragon Bone Bolts | 24.45 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Dawnsteel 2H Crossbow | 0.57 | 0.559 – 0.591 | 0.463 – 0.661 | 3.8 | 12% / 78% | 188,133 | 212.7 | 171.5 – 278.1 | 996 Dragon Bone Bolts | 14.49 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Dawnsteel 2H Crossbow | 1.036 | 1.017 – 1.077 | 0.843 – 1.202 | 6.8 | 2% / 7% | 158,544 | 179.2 | 144.7 – 234.4 | 993 Dragon Bone Bolts | 7.69 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Dawnsteel 2H Crossbow | 0.841 | 0.829 – 0.877 | 0.684 – 0.975 | 6.7 | 18% / 75% | 173,763 | 196.4 | 158.6 – 256.9 | 993 Dragon Bone Bolts | 19.15 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Dawnsteel 2H Crossbow | 0.774 | 0.758 – 0.801 | 0.628 – 0.898 | 1.5 | 17% / 83% | 179,485 | 202.9 | 163.6 – 264.9 | 998 Dragon Bone Bolts | 14.15 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Dawnsteel 2H Crossbow | 1.463 | 1.44 – 1.524 | 1.192 – 1.697 | 11.2 | 29% / 68% | 154,810 | 175 | 141.4 – 229.2 | 989 Dragon Bone Bolts | 11.05 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Dawnsteel 2H Crossbow | 0.558 | 0.549 – 0.581 | 0.454 – 0.648 | 4.3 | 13% / 64% | 179,259 | 202.7 | 163.5 – 265.1 | 996 Dragon Bone Bolts | 33.78 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Dawnsteel 2H Crossbow | 0.845 | 0.828 – 0.877 | 0.686 – 0.98 | 2.9 | 18% / 75% | 148,962 | 168.4 | 135.8 – 220.1 | 997 Dragon Bone Bolts | 2.01 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.604 | 0.592 – 0.625 | 0.491 – 0.7 | 4.4 | 14% / 64% | 180,741 | 204.3 | 164.8 – 267.3 | 996 Dragon Bone Bolts | 35.96 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.546 | 0.538 – 0.569 | 0.444 – 0.633 | 4.7 | 11% / 79% | 247,690 | 280 | 225.9 – 366.4 | 995 Dragon Bone Bolts | 55 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Dawnsteel 2H Crossbow | 0 | 0 – 0.95 | 0 – 1.246 | — | 29% / 74% |  |  | 140.2 – 233.1 | 0 Dragon Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.032 | 0.035 – 0.653 | 0.028 – 0.857 | 0.2 | 18% / 71% | 168,074 | 190 | 152.8 – 248.2 | 1,000 Dragon Bone Bolts | 15.68 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.84 | 0.823 – 0.87 | 0.682 – 0.974 | 2.6 | 18% / 81% | 169,928 | 192.1 | 154.9 – 251 | 997 Dragon Bone Bolts | 10.39 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Dawnsteel 2H Crossbow | 1.206 | 1.188 – 1.258 | 0.983 – 1.401 | 9.9 | 23% / 72% | 123,468 | 139.6 | 112.7 – 182.7 | 990 Dragon Bone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.552 | 0.544 – 0.576 | 0.449 – 0.641 | 4.8 | 13% / 7% | 192,192 | 217.3 | 175.3 – 284.3 | 995 Dragon Bone Bolts | 16.65 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Dawnsteel 2H Crossbow | 0.899 | 0.885 – 0.937 | 0.732 – 1.043 | 8.3 | 18% / 8% | 190,469 | 215.3 | 173.8 – 281.5 | 992 Dragon Bone Bolts | 9.79 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Dawnsteel 2H Crossbow | 0.663 | 0.651 – 0.69 | 0.539 – 0.769 | 5.5 | 14% / 78% | 219,760 | 248.4 | 200.5 – 325 | 994 Dragon Bone Bolts | 50 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Dawnsteel 2H Crossbow | 0.771 | 0.758 – 0.802 | 0.628 – 0.895 | 6.5 | 18% / 71% | 173,413 | 196.1 | 158.2 – 256.4 | 993 Dragon Bone Bolts | 46.22 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Dawnsteel 2H Crossbow | 0.448 | 0.442 – 0.467 | 0.364 – 0.52 | 4 | 1% / 68% | 167,541 | 189.4 | 152.8 – 247.7 | 996 Dragon Bone Bolts | 11.15 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Dawnsteel 2H Crossbow | 0.353 | 0.391 – 1.522 | 0.314 – 2.012 | 3.6 | 38% / 79% | 169,021 | 191.1 | 153.9 – 249 | 996 Dragon Bone Bolts | 20.83 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Dawnsteel 2H Crossbow | 0.408 | 0.452 – 1.926 | 0.363 – 2.536 | 4.1 | 44% / 69% | 139,521 | 157.7 | 127 – 205.5 | 996 Dragon Bone Bolts | 10.17 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Dawnsteel 2H Crossbow | 1.169 | 1.15 – 1.215 | 0.952 – 1.356 | 9.4 | 22% / 73% | 190,861 | 215.8 | 174.3 – 282.2 | 990 Dragon Bone Bolts | 31.03 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Dawnsteel 2H Crossbow | 0.732 | 0.718 – 0.758 | 0.595 – 0.849 | 3.7 | 18% / 71% | 157,399 | 177.9 | 143.5 – 232.7 | 996 Dragon Bone Bolts | 15.03 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.034 | 0.037 – 1.325 | 0.03 – 1.754 | 0.3 | 37% / 69% | 157,615 | 178.2 | 143.2 – 232.4 | 1,000 Dragon Bone Bolts | 30.01 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.064 | 0.07 – 0.982 | 0.056 – 1.3 | 0.6 | 24% / 77% | 168,321 | 190.3 | 153 – 248.4 | 999 Dragon Bone Bolts | 22.44 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.183 | 0.202 – 1.832 | 0.162 – 2.42 | 1.6 | 43% / 7% | 114,692 | 129.7 | 104.3 – 168.7 | 998 Dragon Bone Bolts | 0.06 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.416 | 0.409 – 0.434 | 0.338 – 0.483 | 2.2 | 1% / 69% | 197,232 | 223 | 179.8 – 291.2 | 998 Dragon Bone Bolts | 39.9 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.921 | 0.904 – 0.958 | 0.749 – 1.068 | 5.6 | 18% / 72% | 182,084 | 205.9 | 166.1 – 269.3 | 994 Dragon Bone Bolts | 15.56 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Dawnsteel 2H Crossbow | 0.62 | 0.609 – 0.646 | 0.503 – 0.719 | 3.7 | 14% / 79% | 169,649 | 191.8 | 154.7 – 250.8 | 996 Dragon Bone Bolts | 2.2 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Dawnsteel 2H Crossbow | 0.907 | 0.891 – 0.944 | 0.737 – 1.052 | 4.5 | 18% / 73% | 160,050 | 180.9 | 146 – 236.7 | 995 Dragon Bone Bolts | 14.59 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Dawnsteel 2H Crossbow | 0.929 | 0.908 – 0.96 | 0.753 – 1.075 | 0.6 | 19% / 77% | 103,189 | 116.7 | 94 – 152.4 | 999 Dragon Bone Bolts | 1.38 | Kraken's Domain (dungeon) |

### Mốc 80

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Raptor Bow | 1.087 | 1.046 – 1.265 | 0.809 – 4.621 | 489.3 | 93% / 2% | 23 | 0 | 0 – 0 | 602 Dragon Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Raptor Bow | 1.088 | 1.049 – 1.266 | 0.809 – 5.122 | 489.6 | 92% / 2% | 19 | 0 | 0 – 0 | 601 Dragon Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Raptor Bow | 1.089 | 1.05 – 1.268 | 0.81 – 5.616 | 490.3 | 93% / 2% | 9 | 0 | 0 – 0 | 600 Dragon Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Raptor Bow | 2.013 | 1.931 – 2.309 | 1.523 – 4.865 | 452.9 | 92% / 3% | 77 | 0.1 | 0.1 – 0.1 | 646 Dragon Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Raptor Bow | 2.034 | 1.951 – 2.339 | 1.537 – 5.363 | 457.7 | 92% / 3% | 40 | 0.1 | 0 – 0.1 | 640 Dragon Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Raptor Bow | 2.427 | 2.323 – 2.765 | 1.841 – 4.981 | 436.8 | 92% / 4% | 96 | 0.1 | 0.1 – 0.1 | 666 Dragon Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Raptor Bow | 2.924 | 2.798 – 3.333 | 2.22 – 6.006 | 438.5 | 91% / 4% | 52 | 0.1 | 0 – 0.1 | 664 Dragon Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Raptor Bow | 2.321 | 2.233 – 2.642 | 1.78 – 4.848 | 417.9 | 87% / 6% | 296 | 0.3 | 0.2 – 0.5 | 689 Dragon Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Raptor Bow | 3.113 | 3.005 – 3.516 | 2.415 – 5.176 | 400.3 | 9% / 6% | 192 | 0.2 | 0.2 – 0.3 | 710 Dragon Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Raptor Bow | 2.824 | 2.72 – 3.213 | 2.157 – 5.335 | 423.6 | 87% / 8% | 369 | 0.4 | 0.3 – 0.6 | 682 Dragon Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Raptor Bow | 4.67 | 4.556 – 5.043 | 3.797 – 6.001 | 262.7 | 88% / 9% | 544 | 0.6 | 0.5 – 0.8 | 879 Dragon Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Raptor Bow | 3.321 | 3.232 – 3.753 | 2.587 – 5.248 | 373.6 | 85% / 7% | 394 | 0.5 | 0.3 – 0.6 | 743 Dragon Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Raptor Bow | 3.231 | 3.107 – 3.673 | 2.481 – 5.961 | 415.4 | 87% / 7% | 207 | 0.2 | 0.2 – 0.3 | 692 Dragon Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Raptor Bow | 4.769 | 4.628 – 5.287 | 3.84 – 6.838 | 330.1 | 86% / 9% | 590 | 0.7 | 0.5 – 0.9 | 796 Dragon Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Raptor Bow | 3.864 | 3.742 – 4.312 | 3.068 – 5.713 | 347.7 | 8% / 16% | 2,601 | 2.9 | 2.2 – 4 | 775 Dragon Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Raptor Bow | 4.228 | 4.131 – 4.635 | 3.429 – 5.987 | 271.8 | 75% / 14% | 4,020 | 4.5 | 3.5 – 6 | 868 Dragon Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Raptor Bow | 4.569 | 4.463 – 4.982 | 3.702 – 6.219 | 274.1 | 86% / 11% | 1,474 | 1.7 | 1.3 – 2.2 | 865 Dragon Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Raptor Bow | 3.72 | 3.604 – 4.127 | 2.988 – 5.253 | 334.8 | 81% / 13% | 2,879 | 3.2 | 2.5 – 4.5 | 790 Dragon Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Raptor Bow | 5.894 | 5.792 – 6.26 | 4.915 – 7.227 | 176.8 | 81% / 14% | 1,999 | 2.3 | 1.8 – 3 | 984 Dragon Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Raptor Bow | 4.292 | 4.229 – 4.623 | 3.56 – 5.689 | 203.3 | 65% / 19% | 7,195 | 8.1 | 6.4 – 10.6 | 951 Dragon Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Raptor Bow | 5.202 | 5.091 – 5.674 | 4.235 – 7.072 | 260.1 | 8% / 13% | 2,109 | 2.4 | 1.9 – 3.1 | 882 Dragon Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Raptor Bow | 4.694 | 4.593 – 5.19 | 3.805 – 6.631 | 301.8 | 8% / 13% | 2,456 | 2.8 | 2.1 – 3.7 | 831 Dragon Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Raptor Bow | 3.657 | 3.572 – 4.016 | 2.963 – 5.117 | 274.3 | 65% / 21% | 5,398 | 6.1 | 4.8 – 8.1 | 864 Dragon Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Raptor Bow | 4.897 | 4.801 – 5.251 | 4.076 – 6.157 | 191.6 | 7% / 27% | 13,128 | 14.8 | 11.7 – 19.4 | 966 Dragon Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Raptor Bow | 4.799 | 4.713 – 5.134 | 3.995 – 6.018 | 180 | 67% / 26% | 9,218 | 10.4 | 8.2 – 13.6 | 980 Dragon Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Raptor Bow | 4.566 | 4.476 – 5.055 | 3.681 – 6.404 | 293.5 | 77% / 17% | 3,764 | 4.3 | 3.3 – 5.7 | 841 Dragon Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Raptor Bow | 4.866 | 4.784 – 5.164 | 4.063 – 5.979 | 175.2 | 73% / 18% | 6,308 | 7.1 | 5.6 – 9.3 | 986 Dragon Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Raptor Bow | 2.777 | 3.143 – 4.77 | 2.516 – 6.37 | 100 | 79% / 28% | 6,302 | 7.1 | 5.2 – 9.1 | 1,078 Dragon Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Raptor Bow | 4.574 | 4.497 – 4.853 | 3.816 – 5.612 | 152.5 | 67% / 21% | 14,467 | 16.4 | 12.9 – 21.2 | 1,014 Dragon Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Raptor Bow | 3.993 | 3.926 – 4.243 | 3.336 – 4.996 | 156.2 | 6% / 19% | 8,829 | 10 | 7.8 – 13 | 1,009 Dragon Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Raptor Bow | 5.757 | 5.651 – 6.097 | 4.813 – 6.922 | 172.7 | 86% / 19% | 9,426 | 10.7 | 8.3 – 14 | 989 Dragon Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Raptor Bow | 1.947 | 2.058 – 2.349 | 1.697 – 6.502 | 58.4 | 73% / 2% | 7,263 | 8.2 | 6.1 – 10.6 | 1,128 Dragon Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Raptor Bow | 4.773 | 4.71 – 5.07 | 3.966 – 5.803 | 134.2 | 61% / 31% | 18,086 | 20.4 | 16.2 – 26.5 | 1,036 Dragon Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Raptor Bow | 3.623 | 3.58 – 3.827 | 3.008 – 4.367 | 108.7 | 49% / 22% | 14,913 | 16.9 | 13.3 – 21.8 | 1,067 Dragon Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Raptor Bow | 5.657 | 5.545 – 6.039 | 4.704 – 7.013 | 188.6 | 72% / 2% | 6,203 | 7 | 5.5 – 9.2 | 969 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Raptor Bow | 4.516 | 4.44 – 4.797 | 3.773 – 5.547 | 156.3 | 6% / 3% | 12,183 | 13.8 | 10.8 – 17.9 | 1,009 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Raptor Bow | 4.738 | 4.678 – 5.032 | 3.937 – 5.762 | 133.3 | 68% / 22% | 9,818 | 11.1 | 8.8 – 14.4 | 1,037 Dragon Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Raptor Bow | 4.512 | 4.448 – 4.794 | 3.746 – 5.484 | 135.3 | 58% / 32% | 14,388 | 16.3 | 12.9 – 21.1 | 1,034 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Raptor Bow | 5.635 | 5.533 – 5.981 | 4.703 – 6.853 | 153.7 | 68% / 25% | 15,604 | 17.6 | 13.9 – 22.9 | 1,012 Dragon Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Raptor Bow | 3.534 | 3.494 – 3.685 | 2.91 – 4.101 | 38.8 | 44% / 44% | 26,607 | 30.1 | 24.1 – 39.4 | 1,152 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Raptor Bow | 4.623 | 4.556 – 4.844 | 3.826 – 5.444 | 78.5 | 54% / 43% | 27,796 | 31.4 | 25.1 – 41 | 1,104 Dragon Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Raptor Bow | 3.71 | 3.666 – 3.931 | 3.09 – 4.564 | 119.2 | 53% / 23% | 14,389 | 16.3 | 12.9 – 21 | 1,054 Dragon Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Raptor Bow | 4.928 | 4.857 – 5.212 | 4.093 – 5.951 | 123.2 | 61% / 38% | 25,394 | 28.7 | 22.7 – 37.1 | 1,049 Dragon Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Raptor Bow | 1.66 | 1.756 – 2.019 | 1.446 – 4.741 | 59.8 | 58% / 34% | 25,868 | 29.2 | 22 – 38 | 1,127 Dragon Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Raptor Bow | 5.621 | 5.532 – 5.97 | 4.678 – 6.825 | 144.6 | 67% / 25% | 9,109 | 10.3 | 8.2 – 13.4 | 1,023 Dragon Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Raptor Bow | 1.671 | 1.846 – 4.348 | 1.498 – 5.629 | 41.8 | 69% / 22% | 9,769 | 11 | 8.2 – 14.1 | 1,149 Dragon Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Raptor Bow | 4.759 | 4.675 – 5.016 | 3.942 – 5.716 | 112.7 | 59% / 35% | 15,406 | 17.4 | 13.8 – 22.5 | 1,062 Dragon Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Raptor Bow | 3.786 | 3.734 – 3.982 | 3.128 – 4.52 | 89.7 | 51% / 23% | 15,629 | 17.7 | 14 – 22.9 | 1,090 Dragon Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Raptor Bow | 1.342 | 1.42 – 1.6 | 1.172 – 3.809 | 43.1 | 48% / 24% | 22,629 | 25.6 | 19.6 – 33.4 | 1,147 Dragon Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Raptor Bow | 3.57 | 3.532 – 3.755 | 2.957 – 4.266 | 76.5 | 43% / 45% | 33,069 | 37.4 | 29.9 – 48.8 | 1,106 Dragon Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Raptor Bow | 1.788 | 1.888 – 2.106 | 1.561 – 4.897 | 43.5 | 61% / 28% | 18,609 | 21 | 16.1 – 27.5 | 1,147 Dragon Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Raptor Bow | 3.426 | 3.381 – 3.615 | 2.827 – 4.099 | 85.6 | 46% / 25% | 16,852 | 19.1 | 15.1 – 24.7 | 1,095 Dragon Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Raptor Bow | 1.7 | 1.798 – 2.02 | 1.487 – 4.642 | 46.4 | 59% / 29% | 31,084 | 35.1 | 26.9 – 45.9 | 1,143 Dragon Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Raptor Bow | 4.898 | 4.832 – 5.114 | 4.06 – 5.701 | 67.8 | 62% / 33% | 24,243 | 27.4 | 22 – 35.6 | 1,117 Dragon Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Raptor Bow | 4.463 | 4.393 – 4.687 | 3.679 – 5.319 | 89.3 | 54% / 4% | 31,330 | 35.4 | 28.1 – 45.9 | 1,091 Dragon Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Raptor Bow | 2.234 | 2.211 – 2.362 | 1.856 – 2.732 | 71.8 | 27% / 41% | 43,127 | 48.8 | 39.1 – 63.5 | 1,112 Dragon Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Raptor Bow | 4.432 | 4.359 – 4.622 | 3.656 – 5.194 | 86.7 | 57% / 31% | 23,126 | 26.1 | 20.8 – 33.9 | 1,094 Dragon Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Raptor Bow | 0.8 | 0.799 – 0.848 | 0.663 – 0.963 | 18 | 1% / 27% | 28,270 | 32 | 25.9 – 41.9 | 1,178 Dragon Arrows | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Raptor Bow | 1.889 | 1.996 – 2.239 | 1.651 – 5.861 | 48.6 | 63% / 29% | 23,774 | 26.9 | 20.3 – 35 | 1,141 Dragon Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Raptor Bow | 4.151 | 4.076 – 4.461 | 3.45 – 5.459 | 186.8 | 58% / 34% | 27,821 | 31.4 | 24.7 – 41 | 972 Dragon Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Raptor Bow | 2.163 | 2.391 – 5.527 | 1.944 – 7.133 | 40.6 | 73% / 29% | 14,845 | 16.8 | 12.6 – 21.4 | 1,150 Dragon Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Raptor Bow | 3.054 | 3.024 – 3.214 | 2.543 – 3.592 | 58.5 | 39% / 29% | 28,966 | 32.8 | 26.3 – 42.5 | 1,128 Dragon Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Raptor Bow | 3.542 | 3.503 – 3.701 | 2.909 – 4.117 | 43.1 | 4% / 56% | 57,108 | 64.6 | 51.8 – 84.5 | 1,147 Dragon Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Raptor Bow | 5.54 | 5.436 – 5.795 | 4.572 – 6.539 | 97.8 | 61% / 33% | 17,509 | 19.8 | 15.7 – 25.5 | 1,080 Dragon Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Raptor Bow | 2.974 | 2.945 – 3.125 | 2.474 – 3.502 | 55.8 | 34% / 44% | 47,741 | 54 | 43.4 – 70.3 | 1,132 Dragon Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Raptor Bow | 1.047 | 1.098 – 1.215 | 0.906 – 3.167 | 24.2 | 38% / 3% | 31,155 | 35.2 | 27.8 – 45.9 | 1,170 Dragon Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Raptor Bow | 3.671 | 3.635 – 3.84 | 3.057 – 4.303 | 58 | 43% / 54% | 52,946 | 59.9 | 48.1 – 77.8 | 1,129 Dragon Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Raptor Bow | 0.725 | 0.8 – 3.36 | 0.648 – 4.367 | 12.6 | 51% / 34% | 43,600 | 49.3 | 38.1 – 63.4 | 1,185 Dragon Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Raptor Bow | 5.544 | 5.477 – 5.791 | 4.611 – 6.468 | 62.4 | 59% / 33% | 28,767 | 32.5 | 26.2 – 42.2 | 1,124 Dragon Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Raptor Bow | 4.219 | 4.176 – 4.413 | 3.509 – 4.922 | 62.2 | 54% / 41% | 34,095 | 38.5 | 31 – 50 | 1,124 Dragon Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Raptor Bow | 1.663 | 1.831 – 4.474 | 1.49 – 5.766 | 27.2 | 63% / 56% | 46,310 | 52.4 | 40.3 – 67.2 | 1,167 Dragon Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Raptor Bow | 1.387 | 1.528 – 3.546 | 1.242 – 4.601 | 25 | 54% / 33% | 36,236 | 41 | 31.8 – 52.7 | 1,170 Dragon Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Raptor Bow | 3.027 | 3.332 – 5.036 | 2.713 – 6.494 | 43.2 | 65% / 41% | 41,327 | 46.7 | 36.4 – 60.2 | 1,147 Dragon Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Raptor Bow | 1.208 | 1.261 – 1.396 | 1.042 – 2.792 | 17.8 | 33% / 35% | 45,642 | 51.6 | 41.4 – 67.4 | 1,178 Dragon Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Raptor Bow | 2.187 | 2.27 – 2.52 | 1.897 – 5.54 | 32.3 | 56% / 38% | 39,435 | 44.6 | 35.1 – 58.2 | 1,160 Dragon Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Raptor Bow | 1.399 | 1.458 – 1.615 | 1.208 – 3.428 | 20.6 | 37% / 53% | 55,018 | 62.2 | 49.8 – 81.2 | 1,175 Dragon Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Raptor Bow | 5.079 | 5.01 – 5.303 | 4.207 – 5.94 | 76.2 | 55% / 38% | 35,225 | 39.8 | 31.8 – 52 | 1,107 Dragon Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Raptor Bow | 2.587 | 2.55 – 2.696 | 2.113 – 3.003 | 21.2 | 37% / 51% | 54,582 | 61.7 | 49.9 – 80.9 | 1,174 Dragon Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Raptor Bow | 2.943 | 2.909 – 3.061 | 2.417 – 3.414 | 39 | 37% / 45% | 66,359 | 75 | 60.2 – 98.3 | 1,152 Dragon Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Raptor Bow | 2.066 | 2.15 – 2.387 | 1.791 – 5.336 | 29.1 | 54% / 38% | 42,372 | 47.9 | 37.9 – 62.5 | 1,164 Dragon Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Raptor Bow | 2.384 | 2.363 – 2.502 | 1.967 – 2.793 | 35.8 | 3% / 36% | 48,495 | 54.8 | 44 – 72 | 1,156 Dragon Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Raptor Bow | 2.628 | 2.601 – 2.758 | 2.168 – 3.065 | 27.8 | 3% / 65% | 86,351 | 97.6 | 78.6 – 127.7 | 1,166 Dragon Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Raptor Bow | 2.338 | 2.317 – 2.453 | 1.927 – 2.735 | 30.1 | 27% / 61% | 84,000 | 95 | 76.4 – 124.4 | 1,163 Dragon Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Raptor Bow | 0.674 | 0.744 – 3.685 | 0.601 – 4.79 | 8.8 | 51% / 66% | 87,900 | 99.4 | 77.2 – 127.7 | 1,189 Dragon Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Raptor Bow | 2.342 | 2.318 – 2.458 | 1.931 – 2.731 | 28.5 | 27% / 62% | 81,519 | 92.2 | 74.2 – 120.6 | 1,165 Dragon Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Raptor Bow | 2.909 | 2.886 – 3.06 | 2.408 – 3.408 | 35.9 | 34% / 61% | 83,815 | 94.8 | 76.1 – 124.3 | 1,156 Dragon Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Raptor Bow | 1.677 | 1.653 – 1.748 | 1.37 – 1.95 | 19.1 | 21% / 44% | 62,035 | 70.1 | 56.8 – 92 | 1,177 Dragon Arrows | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Raptor Bow | 4.405 | 4.364 – 4.619 | 3.654 – 5.121 | 49.6 | 48% / 44% | 42,173 | 47.7 | 38.3 – 62.2 | 1,139 Dragon Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Raptor Bow | 1.638 | 1.615 – 1.708 | 1.338 – 1.903 | 17.1 | 21% / 46% | 78,958 | 89.3 | 72.2 – 117.2 | 1,179 Dragon Arrows | 0 | Desert Plains |
| Sea Drake | 70 | Accurate | Raptor Bow | 1.071 | 1.056 – 1.117 | 0.872 – 1.243 | 7.9 | 14% / 41% | 65,925 | 74.5 | 60.2 – 97.4 | 1,190 Dragon Arrows | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Raptor Bow | 0.229 | 0.254 – 3.977 | 0.203 – 5.155 | 2.6 | 62% / 53% | 73,807 | 83.4 | 64.8 – 107.1 | 1,197 Dragon Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Raptor Bow | 2.017 | 1.996 – 2.112 | 1.664 – 2.357 | 21.9 | 26% / 41% | 59,502 | 67.3 | 54.3 – 88.1 | 1,173 Dragon Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Accurate | Raptor Bow | 4.166 | 4.122 – 4.359 | 3.445 – 4.858 | 42.6 | 46% / 46% | 48,583 | 54.9 | 44.1 – 71.9 | 1,148 Dragon Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Raptor Bow | 3.703 | 3.655 – 3.848 | 3.037 – 4.295 | 35.8 | 48% / 49% | 74,557 | 84.3 | 67.7 – 110.6 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Raptor Bow | 4.066 | 4.019 – 4.247 | 3.352 – 4.722 | 37.3 | 45% / 47% | 51,084 | 57.8 | 46.4 – 75.7 | 1,154 Dragon Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Accurate | Raptor Bow | 1.529 | 1.51 – 1.596 | 1.253 – 1.785 | 15.1 | 2% / 49% | 95,884 | 108.4 | 87.7 – 142.3 | 1,182 Dragon Arrows | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Raptor Bow | 3.892 | 3.846 – 4.04 | 3.184 – 4.515 | 28 | 43% / 48% | 54,130 | 61.2 | 49.2 – 80 | 1,166 Dragon Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Raptor Bow | 0 | 0 – 3.228 | 0 – 4.223 | — | 57% / 61% |  |  | 65.7 – 108.4 | 0 Dragon Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Raptor Bow | 3.329 | 3.292 – 3.476 | 2.743 – 3.878 | 30.3 | 36% / 56% | 74,023 | 83.7 | 67.3 – 109.6 | 1,163 Dragon Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Raptor Bow | 2.602 | 2.55 – 2.696 | 2.116 – 3.017 | 6.2 | 32% / 62% | 71,958 | 81.3 | 65.7 – 106.4 | 1,192 Dragon Arrows | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Raptor Bow | 1.949 | 1.922 – 2.031 | 1.59 – 2.265 | 13.5 | 24% / 71% | 116,965 | 132.2 | 106.9 – 173.4 | 1,184 Dragon Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Raptor Bow | 3.969 | 3.929 – 4.151 | 3.282 – 4.61 | 44.6 | 48% / 68% | 111,925 | 126.5 | 101.6 – 165.6 | 1,145 Dragon Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Raptor Bow | 1.475 | 1.536 – 1.698 | 1.27 – 3.311 | 14.3 | 34% / 58% | 86,681 | 98 | 79 – 127.9 | 1,182 Dragon Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Raptor Bow | 4.226 | 4.173 – 4.383 | 3.466 – 4.904 | 33.1 | 47% / 57% | 112,994 | 127.8 | 102.7 – 167.6 | 1,160 Dragon Arrows | 0 | Windy Plains |
| Baby Wurm | 79 | Accurate | Raptor Bow | 0 | 0 – 3.177 | 0 – 4.177 | — | 55% / 59% |  |  | 110.6 – 182.7 | 0 Dragon Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Raptor Bow | 1.667 | 1.736 – 1.917 | 1.437 – 3.813 | 16.7 | 39% / 55% | 75,667 | 85.5 | 68.7 – 111.7 | 1,180 Dragon Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Accurate | Raptor Bow | 1.8 | 1.984 – 2.936 | 1.612 – 3.844 | 18.2 | 41% / 67% | 100,632 | 113.8 | 91.5 – 147.9 | 1,178 Dragon Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Raptor Bow | 2.358 | 2.329 – 2.458 | 1.933 – 2.749 | 24.1 | 31% / 54% | 86,030 | 97.3 | 78.4 – 127.3 | 1,170 Dragon Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Raptor Bow | 2.767 | 2.729 – 2.885 | 2.261 – 3.213 | 16.6 | 32% / 6% | 105,119 | 118.8 | 96.1 – 156 | 1,180 Dragon Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Raptor Bow | 1.504 | 1.479 – 1.565 | 1.225 – 1.745 | 9 | 19% / 71% | 126,355 | 142.8 | 115.3 – 186.8 | 1,189 Dragon Arrows | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Raptor Bow | 1.22 | 1.198 – 1.267 | 0.992 – 1.414 | 7.3 | 17% / 8% | 180,470 | 204 | 164.7 – 266.8 | 1,191 Dragon Arrows | 0 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Raptor Bow | 1.565 | 1.727 – 3.14 | 1.402 – 4.102 | 15.3 | 45% / 66% | 126,421 | 142.9 | 114.5 – 185.7 | 1,181 Dragon Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Raptor Bow | 1.689 | 1.752 – 1.927 | 1.452 – 3.025 | 10.1 | 31% / 61% | 33,857 | 38.3 | 30.9 – 50 | 1,188 Dragon Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Raptor Bow | 2.526 | 2.491 – 2.634 | 2.064 – 2.941 | 18.2 | 31% / 74% | 158,541 | 179.2 | 145.1 – 235.2 | 1,178 Dragon Arrows | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | Raptor Bow | 2.202 | 2.17 – 2.296 | 1.8 – 2.558 | 16.5 | 3% / 56% | 136,449 | 154.3 | 124.8 – 202.5 | 1,180 Dragon Arrows | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Raptor Bow | 0.009 | 0.009 – 3.251 | 0.007 – 4.263 | 0.1 | 53% / 61% | 110,977 | 125.5 | 100.2 – 162.4 | 1,200 Dragon Arrows | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Raptor Bow | 2.315 | 2.277 – 2.413 | 1.89 – 2.686 | 14.9 | 32% / 61% | 131,767 | 149 | 120.5 – 195.6 | 1,182 Dragon Arrows | 1.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Raptor Bow | 0.246 | 0.272 – 1.177 | 0.22 – 1.525 | 0.6 | 24% / 63% | 139,490 | 157.7 | 126.8 – 206 | 1,199 Dragon Arrows | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Raptor Bow | 1.481 | 1.531 – 1.671 | 1.274 – 2.246 | 4.8 | 27% / 68% | 129,195 | 146.1 | 117.7 – 191.1 | 1,194 Dragon Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Raptor Bow | 1.579 | 1.645 – 1.818 | 1.36 – 3.453 | 14.8 | 36% / 56% | 99,090 | 112 | 90.3 – 146.3 | 1,182 Dragon Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Raptor Bow | 3.713 | 3.66 – 3.859 | 3.031 – 4.308 | 23.9 | 43% / 62% | 140,071 | 158.4 | 127.7 – 207.2 | 1,171 Dragon Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Accurate | Raptor Bow | 1.508 | 1.484 – 1.566 | 1.229 – 1.748 | 9.2 | 19% / 75% | 155,137 | 175.4 | 141.6 – 229.4 | 1,189 Dragon Arrows | 0.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Raptor Bow | 2.008 | 1.977 – 2.091 | 1.637 – 2.33 | 11.8 | 26% / 73% | 180,385 | 203.9 | 164.8 – 267.2 | 1,186 Dragon Arrows | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | Raptor Bow | 1.492 | 1.465 – 1.549 | 1.215 – 1.729 | 9.1 | 21% / 63% | 133,248 | 150.6 | 121.7 – 197 | 1,189 Dragon Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Raptor Bow | 2.421 | 2.38 – 2.519 | 1.976 – 2.807 | 14.1 | 28% / 63% | 120,722 | 136.5 | 110.3 – 179.1 | 1,183 Dragon Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Raptor Bow | 2.053 | 2.013 – 2.132 | 1.673 – 2.377 | 11.2 | 3% / 64% | 142,930 | 161.6 | 130.6 – 211.6 | 1,186 Dragon Arrows | 2.71 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Raptor Bow | 0.943 | 0.926 – 0.982 | 0.767 – 1.094 | 5 | 14% / 6% | 145,926 | 165 | 133.1 – 215.8 | 1,194 Dragon Arrows | 1.17 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Raptor Bow | 1.349 | 1.328 – 1.404 | 1.097 – 1.565 | 6.9 | 18% / 77% | 163,557 | 184.9 | 149.2 – 241.8 | 1,192 Dragon Arrows | 0.89 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Raptor Bow | 0.898 | 0.881 – 0.934 | 0.73 – 1.042 | 4.2 | 13% / 61% | 151,317 | 171.1 | 138 – 223.8 | 1,195 Dragon Arrows | 3.57 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Raptor Bow | 1.13 | 1.109 – 1.175 | 0.919 – 1.31 | 6.5 | 16% / 57% | 147,484 | 166.7 | 134.6 – 218.1 | 1,192 Dragon Arrows | 4.38 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Raptor Bow | 1.146 | 1.129 – 1.194 | 0.932 – 1.33 | 5.3 | 15% / 75% | 172,883 | 195.4 | 157.7 – 255.7 | 1,194 Dragon Arrows | 1.03 | Bloodlands |
| Blood Summoner | 90 | Accurate | Raptor Bow | 2.155 | 2.121 – 2.239 | 1.756 – 2.498 | 9.9 | 26% / 65% | 139,643 | 157.9 | 127.5 – 206.6 | 1,188 Dragon Arrows | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Raptor Bow | 1.578 | 1.551 – 1.638 | 1.285 – 1.829 | 8.8 | 21% / 71% | 157,776 | 178.4 | 144 – 233.2 | 1,189 Dragon Arrows | 2.46 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Raptor Bow | 1.118 | 1.095 – 1.157 | 0.907 – 1.297 | 1.5 | 16% / 8% | 167,550 | 189.4 | 152.7 – 247.4 | 1,198 Dragon Arrows | 1.06 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Raptor Bow | 2.528 | 2.487 – 2.634 | 2.063 – 2.933 | 13.5 | 31% / 63% | 135,290 | 152.9 | 123.6 – 200.6 | 1,183 Dragon Arrows | 0.42 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Raptor Bow | 1.063 | 1.045 – 1.106 | 0.864 – 1.233 | 5.7 | 16% / 58% | 157,124 | 177.6 | 143.3 – 232.4 | 1,193 Dragon Arrows | 7.13 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Raptor Bow | 1.802 | 1.765 – 1.865 | 1.464 – 2.09 | 4.4 | 23% / 71% | 133,834 | 151.3 | 122 – 197.9 | 1,195 Dragon Arrows | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Raptor Bow | 1.091 | 1.071 – 1.135 | 0.887 – 1.266 | 5.6 | 16% / 58% | 158,991 | 179.8 | 145 – 235.1 | 1,193 Dragon Arrows | 7.77 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Raptor Bow | 1.108 | 1.092 – 1.156 | 0.902 – 1.286 | 6.7 | 14% / 76% | 228,315 | 258.1 | 208.3 – 337.6 | 1,192 Dragon Arrows | 12.35 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Raptor Bow | 0 | 0 – 2.172 | 0 – 2.849 | — | 41% / 71% |  |  | 129.3 – 214.8 | 0 Dragon Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Raptor Bow | 0.042 | 0.046 – 1.531 | 0.037 – 2.01 | 0.2 | 27% / 66% | 153,169 | 173.2 | 139.2 – 226 | 1,200 Dragon Arrows | 1.93 | Storm Valley |
| Storm Dragon | 92 | Accurate | Raptor Bow | 1.216 | 1.191 – 1.259 | 0.988 – 1.411 | 2.6 | 16% / 78% | 157,948 | 178.6 | 144 – 233.3 | 1,197 Dragon Arrows | 0.32 | Storm Valley |
| Storm Elemental | 92 | Accurate | Raptor Bow | 2.116 | 2.081 – 2.204 | 1.726 – 2.455 | 12.2 | 25% / 67% | 109,851 | 124.2 | 100.4 – 162.8 | 1,185 Dragon Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Raptor Bow | 1.308 | 1.29 – 1.364 | 1.065 – 1.521 | 8 | 19% / 66% | 174,669 | 197.5 | 159.4 – 258.2 | 1,190 Dragon Arrows | 1.9 | Storm Valley |
| Storm Lynx | 92 | Accurate | Raptor Bow | 1.283 | 1.265 – 1.338 | 1.044 – 1.492 | 8.2 | 16% / 78% | 176,911 | 200 | 161.5 – 261.4 | 1,190 Dragon Arrows | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Raptor Bow | 1.238 | 1.217 – 1.287 | 1.008 – 1.436 | 7.1 | 16% / 75% | 202,314 | 228.7 | 184.6 – 299.1 | 1,191 Dragon Arrows | 11.6 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Raptor Bow | 1.814 | 1.781 – 1.886 | 1.479 – 2.101 | 10.7 | 26% / 67% | 157,723 | 178.3 | 144.1 – 233.4 | 1,187 Dragon Arrows | 16.26 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Raptor Bow | 0.866 | 0.85 – 0.901 | 0.704 – 1.005 | 5.4 | 12% / 63% | 149,987 | 169.6 | 136.8 – 221.8 | 1,193 Dragon Arrows | 0.65 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Raptor Bow | 0.435 | 0.482 – 2.252 | 0.387 – 2.974 | 3.1 | 34% / 76% | 156,370 | 176.8 | 142.3 – 230.2 | 1,196 Dragon Arrows | 3.19 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Raptor Bow | 0.584 | 0.646 – 3.324 | 0.519 – 4.376 | 4.1 | 47% / 64% | 123,066 | 139.1 | 111.6 – 180.6 | 1,195 Dragon Arrows | 0.45 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Raptor Bow | 2.022 | 1.991 – 2.106 | 1.648 – 2.346 | 11.4 | 24% / 68% | 170,334 | 192.6 | 155.6 – 252.2 | 1,186 Dragon Arrows | 5.18 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Raptor Bow | 1.707 | 1.676 – 1.775 | 1.388 – 1.98 | 6 | 26% / 67% | 143,302 | 162 | 130.7 – 211.9 | 1,193 Dragon Arrows | 1.95 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Raptor Bow | 0.028 | 0.03 – 2.946 | 0.024 – 3.878 | 0.2 | 51% / 64% | 142,711 | 161.3 | 129.7 – 209.4 | 1,200 Dragon Arrows | 6.59 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Raptor Bow | 0.079 | 0.087 – 1.951 | 0.07 – 2.581 | 0.5 | 3% / 74% | 154,770 | 175 | 140.7 – 228.2 | 1,199 Dragon Arrows | 3.65 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Raptor Bow | 0.224 | 0.248 – 3.194 | 0.199 – 4.192 | 1.4 | 46% / 65% | 101,536 | 114.8 | 92.3 – 149.1 | 1,198 Dragon Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Raptor Bow | 0.807 | 0.791 – 0.836 | 0.656 – 0.937 | 2.9 | 12% / 64% | 177,376 | 200.5 | 161.7 – 262.1 | 1,196 Dragon Arrows | 8.91 | Drowned Abyss |
| Drowned One | 95 | Accurate | Raptor Bow | 1.919 | 1.892 – 2.001 | 1.562 – 2.227 | 8.2 | 24% / 68% | 162,232 | 183.4 | 148.1 – 239.8 | 1,190 Dragon Arrows | 1.1 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Raptor Bow | 1.168 | 1.145 – 1.212 | 0.95 – 1.355 | 4.9 | 16% / 76% | 156,590 | 177 | 142.8 – 231.6 | 1,194 Dragon Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Raptor Bow | 1.931 | 1.892 – 1.998 | 1.571 – 2.239 | 6.7 | 24% / 68% | 142,939 | 161.6 | 130.4 – 211.3 | 1,192 Dragon Arrows | 1.2 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Raptor Bow | 1.625 | 1.589 – 1.68 | 1.319 – 1.881 | 0.8 | 21% / 74% | 93,887 | 106.1 | 85.5 – 138.7 | 1,199 Dragon Arrows | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Dragon 2H Crossbow | 0.707 | 0.676 – 0.808 | 0.534 – 3.606 | 454.2 | 93% / 2% | 24 | 0 | 0 – 0 | 537 Diamond Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Dragon 2H Crossbow | 0.707 | 0.676 – 0.81 | 0.535 – 4.01 | 454.8 | 93% / 2% | 20 | 0 | 0 – 0 | 536 Diamond Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Dragon 2H Crossbow | 0.704 | 0.673 – 0.805 | 0.533 – 4.404 | 452.6 | 93% / 2% | 9 | 0 | 0 – 0 | 539 Diamond Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Dragon 2H Crossbow | 1.305 | 1.254 – 1.475 | 0.999 – 3.774 | 419.5 | 92% / 3% | 82 | 0.1 | 0.1 – 0.1 | 572 Diamond Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Dragon 2H Crossbow | 1.333 | 1.279 – 1.514 | 1.015 – 4.132 | 428.6 | 92% / 3% | 43 | 0.1 | 0 – 0.1 | 563 Diamond Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Dragon 2H Crossbow | 1.576 | 1.512 – 1.771 | 1.218 – 3.845 | 405.3 | 92% / 4% | 102 | 0.1 | 0.1 – 0.2 | 587 Diamond Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Dragon 2H Crossbow | 1.937 | 1.86 – 2.185 | 1.488 – 4.635 | 415.1 | 92% / 4% | 54 | 0.1 | 0.1 – 0.1 | 577 Diamond Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Dragon 2H Crossbow | 1.572 | 1.516 – 1.778 | 1.216 – 3.783 | 404.3 | 9% / 6% | 303 | 0.3 | 0.3 – 0.5 | 588 Diamond Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Dragon 2H Crossbow | 2.05 | 1.995 – 2.304 | 1.588 – 3.929 | 376.5 | 9% / 6% | 200 | 0.2 | 0.2 – 0.3 | 616 Diamond Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Dragon 2H Crossbow | 1.838 | 1.783 – 2.084 | 1.427 – 4.133 | 393.9 | 87% / 8% | 388 | 0.4 | 0.3 – 0.6 | 598 Diamond Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Dragon 2H Crossbow | 3.187 | 3.118 – 3.466 | 2.598 – 4.402 | 256.1 | 87% / 9% | 548 | 0.6 | 0.5 – 0.8 | 739 Diamond Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Dragon 2H Crossbow | 2.296 | 2.23 – 2.574 | 1.778 – 3.97 | 369 | 89% / 7% | 397 | 0.5 | 0.3 – 0.6 | 624 Diamond Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Dragon 2H Crossbow | 2.177 | 2.103 – 2.459 | 1.689 – 4.601 | 399.9 | 9% / 7% | 212 | 0.2 | 0.2 – 0.3 | 592 Diamond Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Dragon 2H Crossbow | 3.268 | 3.179 – 3.638 | 2.636 – 5.061 | 323.2 | 87% / 9% | 596 | 0.7 | 0.5 – 0.9 | 670 Diamond Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Dragon 2H Crossbow | 2.617 | 2.534 – 2.936 | 2.099 – 4.348 | 336.5 | 83% / 16% | 2,647 | 3 | 2.3 – 4.1 | 657 Diamond Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Dragon 2H Crossbow | 2.904 | 2.844 – 3.186 | 2.357 – 4.331 | 266.7 | 75% / 14% | 4,048 | 4.6 | 3.5 – 6 | 728 Diamond Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Dragon 2H Crossbow | 3.153 | 3.082 – 3.453 | 2.558 – 4.508 | 270.2 | 86% / 11% | 1,482 | 1.7 | 1.3 – 2.2 | 724 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Dragon 2H Crossbow | 2.436 | 2.377 – 2.726 | 1.97 – 3.868 | 313.2 | 8% / 13% | 2,975 | 3.4 | 2.6 – 4.6 | 681 Diamond Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Dragon 2H Crossbow | 4.278 | 4.198 – 4.581 | 3.561 – 5.354 | 183.3 | 82% / 14% | 1,982 | 2.2 | 1.8 – 2.9 | 813 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Dragon 2H Crossbow | 3.442 | 3.389 – 3.735 | 2.831 – 4.72 | 232.9 | 77% / 19% | 6,921 | 7.8 | 6.1 – 10.3 | 763 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Dragon 2H Crossbow | 3.802 | 3.715 – 4.167 | 3.084 – 5.404 | 271.6 | 86% / 13% | 2,075 | 2.4 | 1.8 – 3.1 | 723 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Dragon 2H Crossbow | 3.387 | 3.306 – 3.761 | 2.74 – 5.075 | 311.1 | 86% / 13% | 2,423 | 2.7 | 2.1 – 3.7 | 683 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Dragon 2H Crossbow | 2.767 | 2.712 – 3.08 | 2.235 – 4.22 | 296.5 | 77% / 21% | 5,229 | 5.9 | 4.6 – 7.9 | 698 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Dragon 2H Crossbow | 3.586 | 3.54 – 3.86 | 2.977 – 4.689 | 200.4 | 74% / 27% | 12,982 | 14.7 | 11.6 – 19.2 | 796 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Dragon 2H Crossbow | 3.307 | 3.259 – 3.555 | 2.757 – 4.38 | 177.2 | 67% / 26% | 9,250 | 10.5 | 8.2 – 13.7 | 819 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Dragon 2H Crossbow | 3.354 | 3.277 – 3.707 | 2.715 – 5.003 | 308.1 | 84% / 17% | 3,685 | 4.2 | 3.2 – 5.6 | 686 Diamond Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Dragon 2H Crossbow | 3.254 | 3.208 – 3.487 | 2.714 – 4.226 | 167.3 | 71% / 18% | 6,369 | 7.2 | 5.6 – 9.4 | 829 Diamond Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Dragon 2H Crossbow | 2.442 | 2.769 – 3.431 | 2.22 – 4.632 | 125.6 | 82% / 28% | 6,118 | 6.9 | 5.1 – 8.7 | 872 Diamond Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Dragon 2H Crossbow | 3.036 | 2.997 – 3.245 | 2.527 – 3.869 | 144.6 | 63% / 21% | 14,604 | 16.5 | 13.1 – 21.4 | 853 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Dragon 2H Crossbow | 3.502 | 3.445 – 3.76 | 2.912 – 4.482 | 195.8 | 78% / 19% | 8,406 | 9.5 | 7.5 – 12.4 | 800 Diamond Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Dragon 2H Crossbow | 4.02 | 3.955 – 4.284 | 3.36 – 5.035 | 172.3 | 86% / 19% | 9,432 | 10.7 | 8.3 – 14 | 824 Diamond Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Dragon 2H Crossbow | 1.338 | 1.416 – 1.622 | 1.166 – 5.089 | 57.3 | 82% / 2% | 7,272 | 8.2 | 6 – 10.6 | 942 Diamond Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Dragon 2H Crossbow | 3.957 | 3.89 – 4.207 | 3.309 – 4.951 | 159 | 74% / 31% | 17,557 | 19.9 | 15.6 – 25.8 | 838 Diamond Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Dragon 2H Crossbow | 3.47 | 3.417 – 3.689 | 2.892 – 4.316 | 148.7 | 71% / 22% | 14,229 | 16.1 | 12.7 – 20.9 | 848 Diamond Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Dragon 2H Crossbow | 4.323 | 4.252 – 4.651 | 3.584 – 5.558 | 205.8 | 81% / 2% | 6,068 | 6.9 | 5.4 – 9 | 790 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Dragon 2H Crossbow | 3.724 | 3.656 – 3.996 | 3.099 – 4.759 | 184.2 | 74% / 3% | 11,772 | 13.3 | 10.5 – 17.4 | 812 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Dragon 2H Crossbow | 3.259 | 3.217 – 3.459 | 2.708 – 3.992 | 130.9 | 64% / 22% | 9,845 | 11.1 | 8.8 – 14.4 | 866 Diamond Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Dragon 2H Crossbow | 3.853 | 3.791 – 4.091 | 3.21 – 4.767 | 165.1 | 72% / 32% | 13,882 | 15.7 | 12.3 – 20.4 | 832 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Dragon 2H Crossbow | 4.079 | 4.01 – 4.337 | 3.411 – 5.09 | 158.9 | 7% / 25% | 15,506 | 17.5 | 13.8 – 22.8 | 838 Diamond Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Dragon 2H Crossbow | 3.71 | 3.672 – 3.881 | 3.089 – 4.321 | 58.2 | 65% / 44% | 26,060 | 29.5 | 23.7 – 38.3 | 941 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Dragon 2H Crossbow | 3.698 | 3.641 – 3.878 | 3.047 – 4.386 | 89.7 | 6% / 43% | 27,451 | 31 | 24.6 – 40.2 | 909 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Dragon 2H Crossbow | 3.549 | 3.488 – 3.768 | 2.961 – 4.374 | 163 | 73% / 23% | 13,659 | 15.4 | 12.1 – 20.1 | 834 Diamond Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Dragon 2H Crossbow | 3.742 | 3.694 – 3.974 | 3.109 – 4.573 | 133.7 | 67% / 38% | 25,085 | 28.4 | 22.4 – 36.7 | 864 Diamond Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Dragon 2H Crossbow | 1.296 | 1.367 – 1.584 | 1.126 – 4.159 | 66.7 | 72% / 34% | 25,675 | 29 | 21.4 – 37.3 | 932 Diamond Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Dragon 2H Crossbow | 4.474 | 4.405 – 4.777 | 3.729 – 5.639 | 164.4 | 78% / 25% | 8,893 | 10.1 | 7.9 – 13.1 | 832 Diamond Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Dragon 2H Crossbow | 1.833 | 2.06 – 3.555 | 1.654 – 4.712 | 65.5 | 82% / 22% | 9,522 | 10.8 | 8 – 13.8 | 933 Diamond Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Dragon 2H Crossbow | 3.303 | 3.272 – 3.492 | 2.746 – 4.045 | 111.8 | 58% / 35% | 15,423 | 17.4 | 13.8 – 22.5 | 886 Diamond Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Dragon 2H Crossbow | 3.798 | 3.749 – 4.03 | 3.155 – 4.596 | 128.5 | 74% / 23% | 14,948 | 16.9 | 13.4 – 21.9 | 869 Diamond Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Dragon 2H Crossbow | 1.211 | 1.283 – 1.482 | 1.056 – 3.757 | 55.6 | 7% / 24% | 22,328 | 25.2 | 18.9 – 32.8 | 943 Diamond Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Dragon 2H Crossbow | 3.703 | 3.657 – 3.916 | 3.074 – 4.466 | 113.3 | 63% / 45% | 31,721 | 35.9 | 28.3 – 46.3 | 884 Diamond Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Dragon 2H Crossbow | 1.038 | 1.097 – 1.227 | 0.903 – 3.306 | 36.1 | 56% / 28% | 18,756 | 21.2 | 16.3 – 27.6 | 963 Diamond Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Dragon 2H Crossbow | 3.55 | 3.506 – 3.769 | 2.949 – 4.323 | 126.8 | 69% / 25% | 16,077 | 18.2 | 14.4 – 23.5 | 871 Diamond Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Dragon 2H Crossbow | 0.975 | 1.033 – 1.167 | 0.849 – 3.072 | 38 | 53% / 29% | 31,364 | 35.5 | 27.2 – 46.1 | 961 Diamond Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Dragon 2H Crossbow | 2.95 | 2.921 – 3.09 | 2.456 – 3.465 | 58.3 | 52% / 33% | 24,494 | 27.7 | 22.3 – 36 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Dragon 2H Crossbow | 3.194 | 3.151 – 3.363 | 2.64 – 3.824 | 91.3 | 53% / 4% | 31,260 | 35.3 | 28 – 45.7 | 907 Diamond Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Dragon 2H Crossbow | 2.57 | 2.547 – 2.737 | 2.139 – 3.215 | 118 | 46% / 41% | 40,937 | 46.3 | 36.6 – 59.8 | 880 Diamond Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Dragon 2H Crossbow | 2.851 | 2.817 – 2.992 | 2.359 – 3.404 | 79.7 | 52% / 31% | 23,307 | 26.4 | 21 – 34.4 | 919 Diamond Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Dragon 2H Crossbow | 1.346 | 1.339 – 1.427 | 1.114 – 1.607 | 43.2 | 23% / 27% | 27,529 | 31.1 | 25 – 40.7 | 956 Diamond Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Dragon 2H Crossbow | 1.412 | 1.495 – 1.7 | 1.233 – 4.952 | 51.9 | 76% / 29% | 23,690 | 26.8 | 19.8 – 34.6 | 947 Diamond Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Dragon 2H Crossbow | 3.003 | 2.958 – 3.239 | 2.499 – 4.108 | 193.1 | 6% / 34% | 27,601 | 31.2 | 24.5 – 40.8 | 803 Diamond Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Dragon 2H Crossbow | 2.304 | 2.573 – 4.291 | 2.076 – 5.628 | 61.7 | 81% / 29% | 14,512 | 16.4 | 12.4 – 21 | 937 Diamond Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Dragon 2H Crossbow | 3.429 | 3.381 – 3.622 | 2.836 – 4.152 | 93.8 | 65% / 29% | 27,857 | 31.5 | 25 – 40.6 | 904 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Dragon 2H Crossbow | 2.948 | 2.92 – 3.099 | 2.447 – 3.486 | 51.2 | 47% / 56% | 56,613 | 64 | 51.4 – 83.5 | 948 Diamond Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Dragon 2H Crossbow | 4.074 | 4.027 – 4.302 | 3.378 – 4.907 | 102.7 | 64% / 33% | 17,411 | 19.7 | 15.6 – 25.4 | 895 Diamond Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Dragon 2H Crossbow | 1.988 | 1.975 – 2.11 | 1.661 – 2.402 | 53.2 | 33% / 44% | 47,871 | 54.1 | 43.5 – 70.6 | 946 Diamond Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Dragon 2H Crossbow | 1.141 | 1.205 – 1.339 | 0.993 – 3.866 | 37.6 | 67% / 3% | 30,717 | 34.7 | 26.4 – 45.2 | 962 Diamond Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Dragon 2H Crossbow | 3.052 | 3.017 – 3.215 | 2.53 – 3.61 | 68.8 | 5% / 54% | 52,322 | 59.1 | 47.5 – 77 | 930 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Dragon 2H Crossbow | 1.269 | 1.396 – 3.451 | 1.137 – 4.44 | 31.4 | 73% / 34% | 42,752 | 48.3 | 37 – 62 | 968 Diamond Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Dragon 2H Crossbow | 4.86 | 4.79 – 5.085 | 4.023 – 5.717 | 78.1 | 74% / 33% | 28,274 | 32 | 25.5 – 41.7 | 920 Diamond Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Dragon 2H Crossbow | 2.365 | 2.344 – 2.484 | 1.962 – 2.778 | 49.9 | 41% / 41% | 34,555 | 39.1 | 31.4 – 51 | 949 Diamond Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Dragon 2H Crossbow | 1.749 | 1.944 – 3.524 | 1.58 – 4.566 | 40.9 | 68% / 56% | 45,647 | 51.6 | 39.6 – 66.5 | 958 Diamond Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Dragon 2H Crossbow | 1.786 | 1.974 – 3.396 | 1.601 – 4.366 | 45.9 | 73% / 33% | 35,441 | 40.1 | 30.8 – 51.6 | 953 Diamond Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Dragon 2H Crossbow | 3.032 | 3.343 – 4.251 | 2.719 – 5.51 | 61.9 | 77% / 41% | 40,506 | 45.8 | 35.6 – 59 | 937 Diamond Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dragon 2H Crossbow | 1.452 | 1.523 – 1.683 | 1.26 – 3.778 | 30.6 | 63% / 35% | 45,037 | 50.9 | 40.2 – 66.5 | 969 Diamond Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Dragon 2H Crossbow | 1.45 | 1.525 – 1.682 | 1.258 – 4.206 | 30.6 | 59% / 38% | 39,505 | 44.7 | 34.7 – 58.3 | 969 Diamond Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dragon 2H Crossbow | 1.39 | 1.462 – 1.613 | 1.206 – 3.83 | 29.3 | 58% / 53% | 54,521 | 61.6 | 48.5 – 80.5 | 970 Diamond Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Dragon 2H Crossbow | 3.794 | 3.746 – 3.981 | 3.136 – 4.521 | 81.3 | 58% / 38% | 35,025 | 39.6 | 31.5 – 51.6 | 917 Diamond Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Dragon 2H Crossbow | 1.599 | 1.578 – 1.671 | 1.315 – 1.868 | 18.7 | 31% / 51% | 54,723 | 61.9 | 50.1 – 81.2 | 981 Diamond Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Dragon 2H Crossbow | 1.771 | 1.758 – 1.865 | 1.466 – 2.088 | 33.5 | 31% / 45% | 66,744 | 75.5 | 60.6 – 99 | 966 Diamond Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Dragon 2H Crossbow | 1.7 | 1.79 – 1.985 | 1.474 – 5.001 | 34.1 | 71% / 38% | 42,146 | 47.6 | 36.9 – 62.1 | 965 Diamond Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dragon 2H Crossbow | 3.173 | 3.13 – 3.314 | 2.63 – 3.693 | 68 | 56% / 36% | 46,842 | 53 | 42.5 – 68.9 | 931 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Dragon 2H Crossbow | 2.23 | 2.213 – 2.345 | 1.843 – 2.611 | 33.7 | 35% / 65% | 85,816 | 97 | 78 – 127.4 | 966 Diamond Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dragon 2H Crossbow | 2.804 | 2.777 – 2.946 | 2.328 – 3.308 | 51.5 | 45% / 61% | 82,106 | 92.8 | 74.6 – 121 | 948 Diamond Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Dragon 2H Crossbow | 0.994 | 1.105 – 3.076 | 0.89 – 3.973 | 18.5 | 58% / 66% | 87,020 | 98.4 | 76.5 – 126.7 | 981 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dragon 2H Crossbow | 2.803 | 2.777 – 2.943 | 2.324 – 3.299 | 48.7 | 45% / 62% | 79,789 | 90.2 | 72.5 – 117.8 | 950 Diamond Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Dragon 2H Crossbow | 2.52 | 2.496 – 2.65 | 2.087 – 2.957 | 44.4 | 4% / 61% | 83,059 | 93.9 | 75.4 – 122.9 | 955 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dragon 2H Crossbow | 2.326 | 2.305 – 2.436 | 1.919 – 2.719 | 37.9 | 41% / 44% | 60,825 | 68.8 | 55.2 – 90.2 | 961 Diamond Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dragon 2H Crossbow | 4.418 | 4.361 – 4.628 | 3.663 – 5.174 | 71 | 68% / 44% | 41,202 | 46.6 | 37.3 – 60.6 | 928 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dragon 2H Crossbow | 2.294 | 2.273 – 2.404 | 1.889 – 2.672 | 34.3 | 41% / 46% | 77,553 | 87.7 | 70.4 – 115.1 | 965 Diamond Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dragon 2H Crossbow | 1.566 | 1.545 – 1.633 | 1.28 – 1.82 | 16.5 | 28% / 41% | 65,342 | 73.9 | 59.8 – 97 | 983 Diamond Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Dragon 2H Crossbow | 0.464 | 0.513 – 2.48 | 0.413 – 3.254 | 7.7 | 53% / 53% | 73,429 | 83 | 64.9 – 106.8 | 992 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dragon 2H Crossbow | 3.029 | 3.001 – 3.183 | 2.51 – 3.547 | 46.9 | 55% / 41% | 57,948 | 65.5 | 52.6 – 85.7 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dragon 2H Crossbow | 4.372 | 4.325 – 4.572 | 3.633 – 5.105 | 63.9 | 66% / 46% | 47,482 | 53.7 | 43.2 – 69.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Dragon 2H Crossbow | 2.029 | 2.008 – 2.129 | 1.673 – 2.366 | 28 | 36% / 49% | 75,172 | 85 | 68.4 – 111.2 | 971 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dragon 2H Crossbow | 4.315 | 4.267 – 4.515 | 3.591 – 5.023 | 56.6 | 66% / 47% | 50,042 | 56.6 | 45.5 – 73.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dragon 2H Crossbow | 2.459 | 2.429 – 2.567 | 2.026 – 2.858 | 34.7 | 44% / 49% | 93,937 | 106.2 | 85.3 – 139.4 | 965 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dragon 2H Crossbow | 4.283 | 4.221 – 4.45 | 3.508 – 4.955 | 44.1 | 65% / 48% | 53,219 | 60.2 | 48.3 – 78.8 | 955 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Dragon 2H Crossbow | 0.082 | 0.091 – 1.933 | 0.073 – 2.543 | 0.5 | 46% / 61% | 76,027 | 86 | 69.1 – 112.1 | 1,000 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Dragon 2H Crossbow | 2.547 | 2.524 – 2.67 | 2.097 – 2.981 | 33.1 | 38% / 56% | 73,804 | 83.4 | 67.1 – 109.5 | 966 Diamond Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dragon 2H Crossbow | 3.386 | 3.322 – 3.518 | 2.761 – 3.922 | 11.6 | 55% / 62% | 71,562 | 80.9 | 65.4 – 106 | 988 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Dragon 2H Crossbow | 1.682 | 1.66 – 1.754 | 1.375 – 1.962 | 16.6 | 28% / 71% | 116,584 | 131.8 | 106.6 – 173.1 | 983 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Dragon 2H Crossbow | 2.9 | 2.872 – 3.038 | 2.402 – 3.376 | 46.6 | 47% / 68% | 111,690 | 126.3 | 101.4 – 165.2 | 952 Diamond Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Dragon 2H Crossbow | 1.006 | 1.048 – 1.159 | 0.866 – 2.588 | 13.9 | 36% / 58% | 86,713 | 98 | 78.8 – 128 | 986 Diamond Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dragon 2H Crossbow | 4.29 | 4.243 – 4.485 | 3.551 – 4.985 | 48 | 67% / 57% | 111,219 | 125.7 | 101 – 164.3 | 951 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Dragon 2H Crossbow | 0.009 | 0.009 – 1.894 | 0.008 – 2.484 | 0.1 | 43% / 59% | 127,896 | 144.6 | 116.2 – 188.7 | 1,000 Diamond Bolts | 1.89 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Dragon 2H Crossbow | 1.136 | 1.185 – 1.316 | 0.979 – 2.939 | 16.2 | 42% / 55% | 75,701 | 85.6 | 68.6 – 111.7 | 984 Diamond Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dragon 2H Crossbow | 2.285 | 2.513 – 3.159 | 2.047 – 4.113 | 33 | 62% / 67% | 99,085 | 112 | 89.4 – 145.5 | 966 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Dragon 2H Crossbow | 1.462 | 1.449 – 1.532 | 1.205 – 1.708 | 21.4 | 26% / 54% | 86,278 | 97.5 | 78.8 – 127.8 | 978 Diamond Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Dragon 2H Crossbow | 2.156 | 2.126 – 2.248 | 1.762 – 2.51 | 18.5 | 33% / 6% | 104,914 | 118.6 | 96 – 155.6 | 981 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dragon 2H Crossbow | 1.883 | 1.857 – 1.963 | 1.538 – 2.187 | 16.1 | 32% / 71% | 125,430 | 141.8 | 114.7 – 186.2 | 984 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dragon 2H Crossbow | 1.997 | 1.966 – 2.082 | 1.632 – 2.319 | 17.1 | 37% / 8% | 178,654 | 202 | 163.4 – 265.1 | 983 Diamond Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Dragon 2H Crossbow | 1.451 | 1.598 – 2.315 | 1.3 – 3.014 | 20.3 | 44% / 66% | 125,771 | 142.2 | 114 – 185 | 979 Diamond Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Dragon 2H Crossbow | 1.169 | 1.214 – 1.346 | 1.006 – 2.339 | 10 | 32% / 61% | 33,861 | 38.3 | 30.9 – 50 | 990 Diamond Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Dragon 2H Crossbow | 2.21 | 2.182 – 2.299 | 1.804 – 2.568 | 22.7 | 37% / 74% | 157,794 | 178.4 | 143.9 – 233.6 | 977 Diamond Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Dragon 2H Crossbow | 1.366 | 1.349 – 1.427 | 1.119 – 1.596 | 14.6 | 25% / 56% | 136,714 | 154.6 | 125 – 202.9 | 985 Diamond Bolts | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Dragon 2H Crossbow | 0.154 | 0.17 – 1.871 | 0.137 – 2.463 | 1.6 | 41% / 61% | 110,805 | 125.3 | 100.8 – 162.8 | 998 Diamond Bolts | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Dragon 2H Crossbow | 1.266 | 1.242 – 1.315 | 1.032 – 1.466 | 11.6 | 23% / 61% | 132,212 | 149.5 | 120.8 – 195.8 | 988 Diamond Bolts | 1.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Dragon 2H Crossbow | 0.613 | 0.691 – 1.631 | 0.56 – 2.134 | 2.2 | 46% / 63% | 139,266 | 157.4 | 126.7 – 205.6 | 998 Diamond Bolts | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Dragon 2H Crossbow | 1.069 | 1.103 – 1.214 | 0.919 – 1.765 | 5 | 28% / 68% | 129,175 | 146 | 117.7 – 191.1 | 995 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Dragon 2H Crossbow | 1.672 | 1.74 – 1.925 | 1.445 – 4.146 | 22.4 | 59% / 56% | 98,311 | 111.2 | 88.7 – 145.1 | 977 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Dragon 2H Crossbow | 2.975 | 2.934 – 3.089 | 2.427 – 3.45 | 27.3 | 46% / 62% | 139,566 | 157.8 | 127 – 206.3 | 972 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Dragon 2H Crossbow | 1.293 | 1.274 – 1.348 | 1.054 – 1.506 | 11.2 | 22% / 75% | 154,808 | 175 | 141.4 – 229.2 | 988 Diamond Bolts | 0.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Dragon 2H Crossbow | 4.001 | 3.928 – 4.149 | 3.26 – 4.635 | 33.6 | 7% / 73% | 176,325 | 199.3 | 160.2 – 261.7 | 966 Diamond Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Dragon 2H Crossbow | 0.912 | 0.899 – 0.952 | 0.742 – 1.061 | 7.9 | 17% / 63% | 133,406 | 150.8 | 121.8 – 197.2 | 992 Diamond Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Dragon 2H Crossbow | 3.144 | 3.106 – 3.265 | 2.57 – 3.647 | 26.1 | 5% / 63% | 119,221 | 134.8 | 108.5 – 176.2 | 973 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Dragon 2H Crossbow | 1.098 | 1.083 – 1.145 | 0.894 – 1.274 | 8.6 | 21% / 64% | 143,319 | 162 | 130.8 – 211.8 | 991 Diamond Bolts | 2.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Dragon 2H Crossbow | 1.377 | 1.357 – 1.436 | 1.122 – 1.601 | 10.4 | 27% / 6% | 145,115 | 164.1 | 132.5 – 214.7 | 989 Diamond Bolts | 1.16 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Dragon 2H Crossbow | 1.171 | 1.154 – 1.221 | 0.953 – 1.361 | 8.6 | 21% / 77% | 163,278 | 184.6 | 149.1 – 241.3 | 991 Diamond Bolts | 0.89 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Dragon 2H Crossbow | 1.328 | 1.306 – 1.379 | 1.081 – 1.539 | 8.8 | 26% / 61% | 150,603 | 170.3 | 137.5 – 222.6 | 991 Diamond Bolts | 3.56 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Dragon 2H Crossbow | 1.646 | 1.619 – 1.714 | 1.344 – 1.91 | 13.5 | 32% / 57% | 146,423 | 165.5 | 133.8 – 217.1 | 986 Diamond Bolts | 4.35 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Dragon 2H Crossbow | 1.465 | 1.443 – 1.527 | 1.194 – 1.7 | 9.7 | 26% / 75% | 172,109 | 194.6 | 157.2 – 254.6 | 990 Diamond Bolts | 1.02 | Bloodlands |
| Blood Summoner | 90 | Powerful | Dragon 2H Crossbow | 2.881 | 2.839 – 3.004 | 2.354 – 3.342 | 19 | 48% / 65% | 138,342 | 156.4 | 126.6 – 205.1 | 981 Diamond Bolts | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Dragon 2H Crossbow | 1.127 | 1.111 – 1.175 | 0.918 – 1.307 | 8.9 | 2% / 71% | 157,747 | 178.3 | 144 – 233.2 | 991 Diamond Bolts | 2.45 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Dragon 2H Crossbow | 0.987 | 0.966 – 1.02 | 0.801 – 1.145 | 1.9 | 18% / 8% | 167,482 | 189.3 | 152.7 – 247.3 | 998 Diamond Bolts | 1.06 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Dragon 2H Crossbow | 1.992 | 1.965 – 2.076 | 1.627 – 2.314 | 15.2 | 33% / 63% | 135,052 | 152.7 | 123.5 – 200.5 | 984 Diamond Bolts | 0.42 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Dragon 2H Crossbow | 1.563 | 1.536 – 1.626 | 1.274 – 1.81 | 12 | 31% / 58% | 156,114 | 176.5 | 142.6 – 231.3 | 988 Diamond Bolts | 7.08 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Dragon 2H Crossbow | 2.439 | 2.391 – 2.531 | 1.986 – 2.826 | 8.5 | 42% / 71% | 133,273 | 150.7 | 121.7 – 196.9 | 991 Diamond Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Dragon 2H Crossbow | 1.791 | 1.762 – 1.864 | 1.461 – 2.078 | 13.2 | 36% / 58% | 157,761 | 178.4 | 144.2 – 233.9 | 987 Diamond Bolts | 7.71 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Dragon 2H Crossbow | 1.396 | 1.376 – 1.456 | 1.139 – 1.626 | 12.1 | 24% / 76% | 227,052 | 256.7 | 207.4 – 336.4 | 988 Diamond Bolts | 12.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Dragon 2H Crossbow | 0 | 0 – 1.233 | 0 – 1.617 | — | 31% / 71% |  |  | 129.3 – 214.9 | 0 Diamond Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Dragon 2H Crossbow | 0.117 | 0.13 – 0.818 | 0.104 – 1.083 | 0.9 | 19% / 66% | 153,062 | 173.1 | 139.2 – 226 | 999 Diamond Bolts | 1.93 | Storm Valley |
| Storm Dragon | 92 | Powerful | Dragon 2H Crossbow | 1.061 | 1.04 – 1.099 | 0.862 – 1.231 | 3.2 | 19% / 78% | 157,845 | 178.4 | 143.9 – 233.3 | 997 Diamond Bolts | 0.32 | Storm Valley |
| Storm Elemental | 92 | Powerful | Dragon 2H Crossbow | 1.633 | 1.611 – 1.703 | 1.333 – 1.898 | 13.5 | 26% / 67% | 109,710 | 124 | 100.3 – 162.7 | 986 Diamond Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Dragon 2H Crossbow | 0.818 | 0.806 – 0.853 | 0.665 – 0.949 | 7.1 | 16% / 66% | 174,821 | 197.6 | 159.5 – 258.4 | 993 Diamond Bolts | 1.9 | Storm Valley |
| Storm Lynx | 92 | Powerful | Dragon 2H Crossbow | 1.118 | 1.101 – 1.166 | 0.911 – 1.302 | 10.3 | 19% / 78% | 176,543 | 199.6 | 161.2 – 261.2 | 990 Diamond Bolts | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Dragon 2H Crossbow | 0.871 | 0.858 – 0.908 | 0.708 – 1.013 | 7.2 | 15% / 75% | 202,308 | 228.7 | 184.6 – 299.1 | 993 Diamond Bolts | 11.6 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Dragon 2H Crossbow | 0.968 | 0.954 – 1.009 | 0.788 – 1.123 | 8.2 | 19% / 67% | 158,138 | 178.8 | 144.3 – 233.7 | 992 Diamond Bolts | 16.3 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Dragon 2H Crossbow | 1.267 | 1.248 – 1.321 | 1.033 – 1.47 | 11.2 | 24% / 63% | 149,086 | 168.6 | 136.2 – 220.7 | 988 Diamond Bolts | 0.65 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Dragon 2H Crossbow | 0.681 | 0.753 – 1.957 | 0.607 – 2.577 | 7 | 4% / 76% | 155,750 | 176.1 | 142 – 229.5 | 993 Diamond Bolts | 3.18 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Dragon 2H Crossbow | 0.875 | 0.966 – 2.676 | 0.78 – 3.522 | 8.8 | 51% / 64% | 122,476 | 138.5 | 110.9 – 179.9 | 991 Diamond Bolts | 0.44 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Dragon 2H Crossbow | 1.561 | 1.539 – 1.628 | 1.274 – 1.819 | 12.6 | 25% / 68% | 170,127 | 192.3 | 155.4 – 252.1 | 987 Diamond Bolts | 5.17 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Dragon 2H Crossbow | 0.927 | 0.909 – 0.962 | 0.754 – 1.076 | 4.7 | 18% / 67% | 143,500 | 162.2 | 130.9 – 212.3 | 995 Diamond Bolts | 1.95 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Dragon 2H Crossbow | 0.182 | 0.201 – 1.72 | 0.161 – 2.271 | 1.8 | 4% / 64% | 142,482 | 161.1 | 129.6 – 209.6 | 998 Diamond Bolts | 6.58 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Dragon 2H Crossbow | 0.391 | 0.432 – 2.402 | 0.347 – 3.162 | 3.7 | 5% / 74% | 154,270 | 174.4 | 140.1 – 226.5 | 996 Diamond Bolts | 3.64 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Dragon 2H Crossbow | 0.532 | 0.588 – 2.564 | 0.473 – 3.375 | 4.6 | 5% / 65% | 101,199 | 114.4 | 92 – 148.7 | 995 Diamond Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Dragon 2H Crossbow | 1.186 | 1.166 – 1.233 | 0.965 – 1.376 | 6.2 | 24% / 64% | 176,790 | 199.9 | 161.3 – 261.4 | 994 Diamond Bolts | 8.88 | Drowned Abyss |
| Drowned One | 95 | Powerful | Dragon 2H Crossbow | 2.619 | 2.571 – 2.723 | 2.14 – 3.038 | 16 | 43% / 68% | 160,929 | 181.9 | 147.2 – 238.9 | 984 Diamond Bolts | 1.09 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Dragon 2H Crossbow | 0.833 | 0.817 – 0.867 | 0.677 – 0.966 | 5 | 15% / 76% | 156,575 | 177 | 142.8 – 231.6 | 995 Diamond Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Dragon 2H Crossbow | 2.589 | 2.541 – 2.692 | 2.112 – 3.001 | 12.8 | 43% / 68% | 142,041 | 160.6 | 129.8 – 210.5 | 987 Diamond Bolts | 1.2 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Dragon 2H Crossbow | 1.273 | 1.244 – 1.317 | 1.033 – 1.474 | 0.9 | 22% / 74% | 93,878 | 106.1 | 85.5 – 138.6 | 999 Diamond Bolts | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Dragon 2H Crossbow | 0.706 | 0.675 – 0.808 | 0.534 – 3.605 | 454.1 | 93% / 2% | 24 | 0 | 0 – 0 | 537 Diamond Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Dragon 2H Crossbow | 0.706 | 0.674 – 0.807 | 0.534 – 3.998 | 453.6 | 93% / 2% | 20 | 0 | 0 – 0 | 538 Diamond Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Dragon 2H Crossbow | 0.704 | 0.673 – 0.805 | 0.533 – 4.403 | 452.5 | 93% / 2% | 9 | 0 | 0 – 0 | 539 Diamond Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Dragon 2H Crossbow | 1.305 | 1.254 – 1.474 | 0.999 – 3.773 | 419.4 | 92% / 3% | 80 | 0.1 | 0.1 – 0.1 | 572 Diamond Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Dragon 2H Crossbow | 1.334 | 1.279 – 1.515 | 1.015 – 4.134 | 428.8 | 92% / 3% | 41 | 0.1 | 0 – 0.1 | 563 Diamond Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Dragon 2H Crossbow | 1.578 | 1.514 – 1.772 | 1.22 – 3.85 | 405.8 | 92% / 4% | 99 | 0.1 | 0.1 – 0.2 | 586 Diamond Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Dragon 2H Crossbow | 1.927 | 1.848 – 2.173 | 1.482 – 4.608 | 412.9 | 91% / 3% | 52 | 0.1 | 0 – 0.1 | 579 Diamond Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Dragon 2H Crossbow | 1.543 | 1.492 – 1.746 | 1.199 – 3.73 | 396.9 | 88% / 5% | 297 | 0.3 | 0.3 – 0.5 | 595 Diamond Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Dragon 2H Crossbow | 2.056 | 1.998 – 2.312 | 1.593 – 3.929 | 377.6 | 9% / 5% | 193 | 0.2 | 0.2 – 0.3 | 615 Diamond Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Dragon 2H Crossbow | 1.846 | 1.786 – 2.091 | 1.434 – 4.146 | 395.6 | 87% / 8% | 375 | 0.4 | 0.3 – 0.6 | 597 Diamond Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Dragon 2H Crossbow | 3.211 | 3.139 – 3.488 | 2.616 – 4.417 | 258 | 88% / 8% | 529 | 0.6 | 0.5 – 0.8 | 737 Diamond Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Dragon 2H Crossbow | 2.245 | 2.181 – 2.522 | 1.769 – 3.886 | 360.8 | 86% / 6% | 389 | 0.4 | 0.3 – 0.6 | 632 Diamond Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Dragon 2H Crossbow | 2.146 | 2.077 – 2.425 | 1.666 – 4.559 | 394.1 | 88% / 6% | 207 | 0.2 | 0.2 – 0.3 | 598 Diamond Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Dragon 2H Crossbow | 3.275 | 3.185 – 3.638 | 2.641 – 5.075 | 323.9 | 87% / 8% | 576 | 0.7 | 0.5 – 0.9 | 670 Diamond Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Dragon 2H Crossbow | 2.647 | 2.56 – 2.973 | 2.115 – 4.388 | 340.3 | 84% / 16% | 2,546 | 2.9 | 2.2 – 4 | 653 Diamond Bolts | 0 | Slime Forest |
| Bee | 23 | Long-Range | Dragon 2H Crossbow | 2.964 | 2.896 – 3.261 | 2.404 – 4.413 | 272.2 | 77% / 14% | 3,886 | 4.4 | 3.4 – 5.8 | 722 Diamond Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Dragon 2H Crossbow | 3.153 | 3.082 – 3.453 | 2.558 – 4.508 | 270.2 | 86% / 11% | 1,434 | 1.6 | 1.3 – 2.1 | 724 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Dragon 2H Crossbow | 2.439 | 2.379 – 2.729 | 1.972 – 3.874 | 313.6 | 8% / 13% | 2,877 | 3.2 | 2.5 – 4.4 | 680 Diamond Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Dragon 2H Crossbow | 4.314 | 4.234 – 4.622 | 3.589 – 5.399 | 184.9 | 83% / 13% | 1,914 | 2.2 | 1.7 – 2.8 | 812 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Dragon 2H Crossbow | 3.039 | 2.998 – 3.283 | 2.519 – 4.164 | 205.6 | 66% / 19% | 6,940 | 7.8 | 6.2 – 10.2 | 790 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Dragon 2H Crossbow | 3.624 | 3.549 – 3.957 | 2.952 – 5.177 | 258.9 | 8% / 13% | 2,043 | 2.3 | 1.8 – 3 | 736 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Dragon 2H Crossbow | 3.237 | 3.171 – 3.599 | 2.616 – 4.844 | 297.3 | 8% / 13% | 2,392 | 2.7 | 2.1 – 3.6 | 697 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Dragon 2H Crossbow | 2.467 | 2.413 – 2.702 | 2.004 – 3.751 | 264.3 | 65% / 21% | 5,296 | 6 | 4.7 – 7.9 | 731 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Dragon 2H Crossbow | 3.697 | 3.64 – 3.984 | 3.066 – 4.83 | 206.7 | 76% / 26% | 12,458 | 14.1 | 11.1 – 18.4 | 789 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Dragon 2H Crossbow | 3.427 | 3.372 – 3.681 | 2.853 – 4.524 | 183.6 | 7% / 25% | 8,877 | 10 | 7.9 – 13.1 | 813 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Dragon 2H Crossbow | 3.171 | 3.107 – 3.509 | 2.556 – 4.67 | 291.3 | 77% / 16% | 3,654 | 4.1 | 3.2 – 5.5 | 703 Diamond Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Dragon 2H Crossbow | 3.262 | 3.216 – 3.495 | 2.721 – 4.237 | 167.7 | 71% / 18% | 6,159 | 7 | 5.4 – 9.1 | 829 Diamond Bolts | 0 | Murkwoods |
| Treant | 36 | Long-Range | Dragon 2H Crossbow | 2.475 | 2.807 – 3.473 | 2.247 – 4.684 | 127.3 | 83% / 27% | 5,907 | 6.7 | 5 – 8.4 | 870 Diamond Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Dragon 2H Crossbow | 3.055 | 3.015 – 3.264 | 2.543 – 3.892 | 145.5 | 63% / 21% | 14,113 | 16 | 12.6 – 20.7 | 852 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Dragon 2H Crossbow | 2.984 | 2.941 – 3.193 | 2.488 – 3.824 | 166.8 | 64% / 19% | 8,432 | 9.5 | 7.4 – 12.4 | 830 Diamond Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Dragon 2H Crossbow | 4.092 | 4.023 – 4.367 | 3.416 – 5.122 | 175.4 | 87% / 18% | 9,089 | 10.3 | 8.1 – 13.5 | 821 Diamond Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Dragon 2H Crossbow | 1.213 | 1.284 – 1.482 | 1.059 – 4.664 | 52 | 74% / 19% | 7,076 | 8 | 5.9 – 10.3 | 947 Diamond Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Dragon 2H Crossbow | 3.379 | 3.339 – 3.596 | 2.808 – 4.223 | 135.8 | 62% / 3% | 17,464 | 19.7 | 15.6 – 25.6 | 862 Diamond Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Dragon 2H Crossbow | 2.665 | 2.638 – 2.835 | 2.217 – 3.304 | 114.2 | 52% / 22% | 14,335 | 16.2 | 12.8 – 20.9 | 884 Diamond Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Dragon 2H Crossbow | 3.956 | 3.882 – 4.251 | 3.29 – 5.094 | 188.4 | 73% / 2% | 6,002 | 6.8 | 5.3 – 8.9 | 808 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Dragon 2H Crossbow | 3.174 | 3.129 – 3.397 | 2.652 – 4.065 | 157 | 61% / 29% | 11,776 | 13.3 | 10.5 – 17.3 | 840 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Dragon 2H Crossbow | 3.278 | 3.236 – 3.48 | 2.723 – 4.015 | 131.7 | 64% / 22% | 9,515 | 10.8 | 8.5 – 13.9 | 866 Diamond Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Dragon 2H Crossbow | 3.218 | 3.173 – 3.421 | 2.674 – 3.99 | 137.9 | 59% / 31% | 13,877 | 15.7 | 12.4 – 20.3 | 859 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Dragon 2H Crossbow | 4.172 | 4.1 – 4.436 | 3.481 – 5.2 | 162.6 | 72% / 24% | 14,934 | 16.9 | 13.2 – 22 | 834 Diamond Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Dragon 2H Crossbow | 2.605 | 2.579 – 2.725 | 2.152 – 3.036 | 40.8 | 44% / 43% | 25,683 | 29 | 23.3 – 38 | 958 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Dragon 2H Crossbow | 3.983 | 3.925 – 4.178 | 3.285 – 4.724 | 96.6 | 65% / 41% | 26,350 | 29.8 | 23.6 – 38.4 | 902 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Dragon 2H Crossbow | 2.843 | 2.808 – 3.017 | 2.362 – 3.494 | 130.5 | 56% / 22% | 13,738 | 15.5 | 12.3 – 20.1 | 867 Diamond Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Dragon 2H Crossbow | 3.93 | 3.871 – 4.177 | 3.266 – 4.798 | 140.4 | 7% / 36% | 24,075 | 27.2 | 21.6 – 35.3 | 857 Diamond Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Dragon 2H Crossbow | 1.058 | 1.121 – 1.295 | 0.923 – 3.458 | 54.4 | 58% / 32% | 25,171 | 28.5 | 21.1 – 36.8 | 945 Diamond Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Dragon 2H Crossbow | 3.916 | 3.858 – 4.178 | 3.258 – 4.923 | 143.8 | 67% / 24% | 8,819 | 10 | 7.9 – 12.9 | 853 Diamond Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Dragon 2H Crossbow | 1.63 | 1.839 – 3.193 | 1.469 – 4.221 | 58.2 | 72% / 22% | 9,285 | 10.5 | 7.9 – 13.4 | 941 Diamond Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Dragon 2H Crossbow | 3.496 | 3.456 – 3.702 | 2.911 – 4.282 | 118.3 | 62% / 34% | 14,808 | 16.7 | 13.2 – 21.6 | 879 Diamond Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Dragon 2H Crossbow | 2.953 | 2.916 – 3.119 | 2.446 – 3.583 | 99.9 | 55% / 22% | 14,946 | 16.9 | 13.4 – 21.8 | 898 Diamond Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Dragon 2H Crossbow | 0.891 | 0.945 – 1.081 | 0.777 – 2.869 | 40.9 | 51% / 24% | 21,943 | 24.8 | 18.9 – 32.2 | 958 Diamond Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Dragon 2H Crossbow | 2.606 | 2.578 – 2.756 | 2.156 – 3.132 | 79.8 | 43% / 43% | 31,874 | 36 | 28.7 – 47 | 919 Diamond Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Dragon 2H Crossbow | 1.048 | 1.108 – 1.238 | 0.912 – 3.338 | 36.4 | 56% / 27% | 18,138 | 20.5 | 15.7 – 26.7 | 963 Diamond Bolts | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Dragon 2H Crossbow | 2.616 | 2.587 – 2.764 | 2.164 – 3.179 | 93.4 | 49% / 25% | 16,160 | 18.3 | 14.5 – 23.6 | 905 Diamond Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Dragon 2H Crossbow | 0.986 | 1.045 – 1.18 | 0.858 – 3.103 | 38.4 | 54% / 28% | 30,327 | 34.3 | 26.2 – 44.6 | 961 Diamond Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Dragon 2H Crossbow | 3.303 | 3.264 – 3.463 | 2.742 – 3.879 | 65.3 | 58% / 32% | 23,516 | 26.6 | 21.4 – 34.5 | 933 Diamond Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Dragon 2H Crossbow | 3.438 | 3.392 – 3.623 | 2.846 – 4.115 | 98.2 | 57% / 38% | 30,004 | 33.9 | 26.9 – 43.7 | 900 Diamond Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Dragon 2H Crossbow | 1.583 | 1.568 – 1.688 | 1.314 – 1.965 | 72.7 | 27% / 4% | 41,681 | 47.1 | 37.7 – 61.4 | 926 Diamond Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Dragon 2H Crossbow | 2.881 | 2.845 – 3.023 | 2.382 – 3.438 | 80.5 | 52% / 3% | 22,527 | 25.5 | 20.3 – 33.2 | 918 Diamond Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Dragon 2H Crossbow | 0.66 | 0.657 – 0.699 | 0.546 – 0.79 | 21.2 | 11% / 26% | 27,257 | 30.8 | 24.9 – 40.4 | 978 Diamond Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Dragon 2H Crossbow | 1.183 | 1.255 – 1.423 | 1.033 – 4.239 | 43.5 | 63% / 28% | 23,125 | 26.1 | 19.5 – 34 | 956 Diamond Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Dragon 2H Crossbow | 3.126 | 3.086 – 3.378 | 2.595 – 4.278 | 200.9 | 63% / 33% | 26,434 | 29.9 | 23.6 – 39.1 | 795 Diamond Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Dragon 2H Crossbow | 2.115 | 2.361 – 3.984 | 1.905 – 5.181 | 56.6 | 74% / 28% | 14,116 | 16 | 12.2 – 20.5 | 942 Diamond Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Dragon 2H Crossbow | 2.285 | 2.265 – 2.424 | 1.903 – 2.759 | 62.5 | 42% / 28% | 27,899 | 31.5 | 25.4 – 40.9 | 936 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Dragon 2H Crossbow | 3.389 | 3.356 – 3.562 | 2.824 – 3.987 | 58.9 | 54% / 54% | 54,827 | 62 | 49.8 – 80.5 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Dragon 2H Crossbow | 4.211 | 4.16 – 4.446 | 3.493 – 5.075 | 106.2 | 66% / 32% | 16,777 | 19 | 15 – 24.5 | 892 Diamond Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Dragon 2H Crossbow | 2.237 | 2.219 – 2.374 | 1.864 – 2.706 | 59.9 | 37% / 43% | 45,977 | 52 | 41.8 – 67.5 | 939 Diamond Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Dragon 2H Crossbow | 0.73 | 0.766 – 0.853 | 0.631 – 2.551 | 24.1 | 42% / 29% | 30,142 | 34.1 | 26.6 – 44.5 | 976 Diamond Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Dragon 2H Crossbow | 3.427 | 3.384 – 3.597 | 2.837 – 4.069 | 77.3 | 57% / 53% | 50,538 | 57.1 | 45.6 – 74.6 | 921 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Dragon 2H Crossbow | 0.972 | 1.074 – 2.671 | 0.871 – 3.453 | 24 | 56% / 33% | 41,678 | 47.1 | 36.4 – 60.5 | 976 Diamond Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Dragon 2H Crossbow | 3.965 | 3.923 – 4.163 | 3.295 – 4.669 | 63.7 | 59% / 32% | 27,788 | 31.4 | 25.3 – 40.8 | 935 Diamond Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Dragon 2H Crossbow | 2.781 | 2.754 – 2.91 | 2.316 – 3.265 | 58.6 | 49% / 4% | 33,114 | 37.4 | 30.1 – 48.6 | 940 Diamond Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Dragon 2H Crossbow | 1.829 | 2.031 – 3.686 | 1.651 – 4.774 | 42.7 | 71% / 55% | 44,512 | 50.3 | 38.6 – 64.8 | 956 Diamond Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Dragon 2H Crossbow | 1.419 | 1.572 – 2.709 | 1.274 – 3.5 | 36.5 | 57% / 32% | 34,632 | 39.1 | 30.4 – 50.5 | 963 Diamond Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Dragon 2H Crossbow | 2.622 | 2.9 – 3.672 | 2.355 – 4.781 | 53.5 | 66% / 39% | 39,542 | 44.7 | 35.1 – 57.8 | 946 Diamond Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Dragon 2H Crossbow | 0.862 | 0.901 – 1.001 | 0.743 – 2.285 | 18.2 | 37% / 33% | 44,139 | 49.9 | 39.9 – 65.1 | 982 Diamond Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Dragon 2H Crossbow | 1.524 | 1.603 – 1.767 | 1.322 – 4.409 | 32.1 | 62% / 36% | 38,155 | 43.1 | 33.5 – 56.2 | 967 Diamond Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Dragon 2H Crossbow | 0.893 | 0.936 – 1.039 | 0.771 – 2.523 | 18.8 | 37% / 52% | 53,674 | 60.7 | 48.4 – 79.1 | 981 Diamond Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Dragon 2H Crossbow | 3.965 | 3.907 – 4.158 | 3.272 – 4.72 | 85 | 61% / 37% | 33,745 | 38.1 | 30.3 – 49.5 | 913 Diamond Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Dragon 2H Crossbow | 1.632 | 1.61 – 1.705 | 1.342 – 1.906 | 19.1 | 31% / 5% | 53,129 | 60.1 | 48.6 – 78.8 | 981 Diamond Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Dragon 2H Crossbow | 1.805 | 1.792 – 1.9 | 1.494 – 2.128 | 34.1 | 32% / 43% | 64,524 | 73 | 58.6 – 95.8 | 965 Diamond Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Dragon 2H Crossbow | 1.298 | 1.363 – 1.511 | 1.124 – 3.869 | 26.1 | 54% / 37% | 41,118 | 46.5 | 36.6 – 60.7 | 973 Diamond Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Dragon 2H Crossbow | 1.867 | 1.85 – 1.959 | 1.546 – 2.188 | 40 | 32% / 35% | 46,703 | 52.8 | 42.4 – 69.2 | 959 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Dragon 2H Crossbow | 2.639 | 2.615 – 2.777 | 2.185 – 3.094 | 39.9 | 42% / 64% | 83,922 | 94.9 | 76.2 – 124.3 | 959 Diamond Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Dragon 2H Crossbow | 1.695 | 1.682 – 1.783 | 1.403 – 1.996 | 31.1 | 27% / 6% | 82,346 | 93.1 | 74.9 – 122 | 968 Diamond Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Dragon 2H Crossbow | 1.081 | 1.199 – 3.331 | 0.968 – 4.306 | 20.1 | 63% / 65% | 85,588 | 96.8 | 74.8 – 124.5 | 980 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Dragon 2H Crossbow | 1.689 | 1.675 – 1.776 | 1.399 – 1.983 | 29.3 | 27% / 61% | 80,016 | 90.5 | 72.8 – 118.4 | 970 Diamond Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Dragon 2H Crossbow | 2.955 | 2.927 – 3.103 | 2.454 – 3.462 | 52 | 48% / 6% | 80,829 | 91.4 | 73.4 – 119.1 | 947 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Dragon 2H Crossbow | 1.281 | 1.27 – 1.343 | 1.056 – 1.498 | 20.8 | 22% / 43% | 59,904 | 67.7 | 54.7 – 88.8 | 979 Diamond Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Dragon 2H Crossbow | 3.158 | 3.127 – 3.318 | 2.62 – 3.709 | 50.8 | 47% / 42% | 40,746 | 46.1 | 37 – 60.1 | 948 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Dragon 2H Crossbow | 1.258 | 1.245 – 1.316 | 1.035 – 1.472 | 18.8 | 22% / 45% | 76,251 | 86.2 | 69.8 – 113.1 | 981 Diamond Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Long-Range | Dragon 2H Crossbow | 0.834 | 0.822 – 0.87 | 0.679 – 0.97 | 8.8 | 15% / 4% | 63,717 | 72 | 58.2 – 94.2 | 991 Diamond Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Dragon 2H Crossbow | 0.517 | 0.571 – 2.75 | 0.461 – 3.608 | 8.5 | 59% / 51% | 71,396 | 80.7 | 63.1 – 103.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Dragon 2H Crossbow | 1.63 | 1.616 – 1.71 | 1.346 – 1.906 | 25.2 | 29% / 4% | 57,359 | 64.8 | 52.2 – 84.8 | 974 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Dragon 2H Crossbow | 3.034 | 3.004 – 3.176 | 2.513 – 3.535 | 44.3 | 45% / 44% | 46,913 | 53 | 42.6 – 69.4 | 955 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Dragon 2H Crossbow | 2.397 | 2.376 – 2.513 | 1.974 – 2.794 | 33.1 | 43% / 47% | 72,407 | 81.9 | 65.8 – 107.4 | 966 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Dragon 2H Crossbow | 2.944 | 2.914 – 3.082 | 2.427 – 3.433 | 38.6 | 44% / 45% | 49,352 | 55.8 | 44.8 – 73.1 | 961 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Dragon 2H Crossbow | 1.257 | 1.24 – 1.313 | 1.032 – 1.468 | 17.8 | 22% / 47% | 92,572 | 104.7 | 84.7 – 137.3 | 982 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Dragon 2H Crossbow | 2.868 | 2.831 – 2.977 | 2.345 – 3.328 | 29.5 | 43% / 47% | 52,300 | 59.1 | 47.6 – 77.4 | 970 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Dragon 2H Crossbow | 0.095 | 0.105 – 2.227 | 0.084 – 2.933 | 0.6 | 53% / 6% | 74,602 | 84.3 | 67.8 – 109.7 | 999 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Dragon 2H Crossbow | 2.822 | 2.795 – 2.956 | 2.327 – 3.297 | 36.6 | 42% / 55% | 71,803 | 81.2 | 65.2 – 106.5 | 963 Diamond Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Dragon 2H Crossbow | 1.884 | 1.849 – 1.958 | 1.532 – 2.185 | 6.5 | 31% / 6% | 70,636 | 79.9 | 64.5 – 104.4 | 993 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Dragon 2H Crossbow | 2.006 | 1.979 – 2.093 | 1.641 – 2.334 | 19.8 | 33% / 7% | 114,896 | 129.9 | 105.1 – 170.3 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Dragon 2H Crossbow | 3.18 | 3.15 – 3.338 | 2.64 – 3.698 | 51.1 | 52% / 67% | 109,669 | 124 | 99.6 – 161.7 | 948 Diamond Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Dragon 2H Crossbow | 1.116 | 1.163 – 1.285 | 0.961 – 2.868 | 15.4 | 4% / 56% | 84,709 | 95.8 | 76.7 – 125 | 984 Diamond Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Dragon 2H Crossbow | 3.082 | 3.055 – 3.23 | 2.539 – 3.595 | 34.5 | 47% / 56% | 110,315 | 124.7 | 100.2 – 163.8 | 965 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Dragon 2H Crossbow | 0.01 | 0.011 – 2.197 | 0.009 – 2.888 | 0.1 | 51% / 58% | 125,298 | 141.7 | 113.9 – 184.7 | 1,000 Diamond Bolts | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Dragon 2H Crossbow | 1.246 | 1.301 – 1.444 | 1.075 – 3.219 | 17.8 | 46% / 54% | 73,736 | 83.4 | 66.7 – 108.7 | 982 Diamond Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Dragon 2H Crossbow | 1.578 | 1.748 – 2.182 | 1.413 – 2.86 | 22.8 | 42% / 66% | 98,765 | 111.7 | 89.9 – 145.4 | 977 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Dragon 2H Crossbow | 1.49 | 1.478 – 1.563 | 1.229 – 1.742 | 21.8 | 27% / 53% | 84,050 | 95 | 76.7 – 124.5 | 978 Diamond Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Dragon 2H Crossbow | 2.386 | 2.353 – 2.488 | 1.949 – 2.776 | 20.4 | 37% / 59% | 102,681 | 116.1 | 93.9 – 152.2 | 979 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Dragon 2H Crossbow | 1.111 | 1.095 – 1.159 | 0.905 – 1.292 | 9.5 | 19% / 7% | 124,864 | 141.2 | 114 – 184.7 | 990 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Dragon 2H Crossbow | 1.006 | 0.992 – 1.049 | 0.819 – 1.167 | 8.6 | 19% / 80% | 179,158 | 202.6 | 163.5 – 264.8 | 991 Diamond Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Dragon 2H Crossbow | 1.604 | 1.765 – 2.549 | 1.437 – 3.32 | 22.4 | 49% / 66% | 123,697 | 139.8 | 111.8 – 182.1 | 977 Diamond Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Dragon 2H Crossbow | 1.298 | 1.349 – 1.495 | 1.116 – 2.591 | 11.1 | 36% / 6% | 33,196 | 37.5 | 30.3 – 49 | 989 Diamond Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Dragon 2H Crossbow | 4.086 | 4.03 – 4.249 | 3.349 – 4.735 | 42 | 69% / 73% | 153,145 | 173.1 | 139 – 226.6 | 957 Diamond Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Dragon 2H Crossbow | 1.394 | 1.376 – 1.456 | 1.142 – 1.628 | 14.9 | 25% / 55% | 133,478 | 150.9 | 122 – 198.1 | 985 Diamond Bolts | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Dragon 2H Crossbow | 0.18 | 0.199 – 2.187 | 0.16 – 2.88 | 1.9 | 49% / 6% | 108,702 | 122.9 | 98.5 – 159.3 | 998 Diamond Bolts | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Dragon 2H Crossbow | 1.514 | 1.485 – 1.576 | 1.236 – 1.756 | 13.9 | 28% / 6% | 129,486 | 146.4 | 118.3 – 192.1 | 986 Diamond Bolts | 1.08 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Dragon 2H Crossbow | 0.339 | 0.383 – 0.904 | 0.31 – 1.184 | 1.2 | 26% / 62% | 137,062 | 155 | 124.6 – 202.4 | 999 Diamond Bolts | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Dragon 2H Crossbow | 1.191 | 1.229 – 1.354 | 1.024 – 1.967 | 5.6 | 31% / 67% | 127,383 | 144 | 116.1 – 188.4 | 994 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Dragon 2H Crossbow | 1.011 | 1.053 – 1.164 | 0.87 – 2.517 | 13.5 | 35% / 55% | 96,954 | 109.6 | 88.2 – 143.1 | 986 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Dragon 2H Crossbow | 3.218 | 3.175 – 3.34 | 2.624 – 3.728 | 29.6 | 5% / 61% | 136,809 | 154.7 | 124.4 – 202.5 | 970 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | Dragon 2H Crossbow | 1.549 | 1.528 – 1.615 | 1.264 – 1.804 | 13.4 | 26% / 75% | 153,124 | 173.1 | 139.9 – 227.1 | 986 Diamond Bolts | 0.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Dragon 2H Crossbow | 1.521 | 1.496 – 1.583 | 1.241 – 1.763 | 12.8 | 26% / 72% | 178,409 | 201.7 | 163 – 264.4 | 987 Diamond Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Long-Range | Dragon 2H Crossbow | 0.933 | 0.92 – 0.974 | 0.76 – 1.086 | 8.1 | 18% / 62% | 131,112 | 148.2 | 119.7 – 193.8 | 992 Diamond Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Dragon 2H Crossbow | 1.722 | 1.699 – 1.796 | 1.406 – 2.002 | 14.3 | 27% / 62% | 118,633 | 134.1 | 108.4 – 176 | 985 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Dragon 2H Crossbow | 1.319 | 1.298 – 1.374 | 1.074 – 1.53 | 10.3 | 25% / 63% | 140,721 | 159.1 | 128.5 – 208.2 | 990 Diamond Bolts | 2.67 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Dragon 2H Crossbow | 0.738 | 0.728 – 0.77 | 0.6 – 0.859 | 5.6 | 14% / 59% | 143,056 | 161.7 | 130.5 – 211.6 | 994 Diamond Bolts | 1.15 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Dragon 2H Crossbow | 1.404 | 1.382 – 1.464 | 1.144 – 1.631 | 10.3 | 25% / 76% | 161,690 | 182.8 | 147.7 – 239.2 | 990 Diamond Bolts | 0.88 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Dragon 2H Crossbow | 0.711 | 0.699 – 0.74 | 0.578 – 0.825 | 4.7 | 14% / 6% | 148,466 | 167.8 | 135.4 – 219.6 | 995 Diamond Bolts | 3.51 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Dragon 2H Crossbow | 0.896 | 0.882 – 0.933 | 0.729 – 1.04 | 7.3 | 17% / 55% | 144,026 | 162.8 | 131.4 – 212.9 | 992 Diamond Bolts | 4.28 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Dragon 2H Crossbow | 0.857 | 0.844 – 0.894 | 0.697 – 0.994 | 5.7 | 15% / 74% | 171,296 | 193.7 | 156.3 – 253.3 | 994 Diamond Bolts | 1.02 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Dragon 2H Crossbow | 1.56 | 1.536 – 1.625 | 1.271 – 1.81 | 10.3 | 25% / 64% | 137,458 | 155.4 | 125.5 – 203.4 | 990 Diamond Bolts | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Dragon 2H Crossbow | 1.278 | 1.258 – 1.332 | 1.042 – 1.483 | 10.1 | 23% / 7% | 155,767 | 176.1 | 142.2 – 230.5 | 990 Diamond Bolts | 2.42 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Dragon 2H Crossbow | 1.19 | 1.165 – 1.23 | 0.966 – 1.38 | 2.3 | 22% / 8% | 166,402 | 188.1 | 151.7 – 245.8 | 998 Diamond Bolts | 1.05 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Dragon 2H Crossbow | 2.204 | 2.174 – 2.298 | 1.802 – 2.56 | 16.9 | 36% / 61% | 132,494 | 149.8 | 121.2 – 196.6 | 983 Diamond Bolts | 0.41 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Dragon 2H Crossbow | 0.848 | 0.833 – 0.881 | 0.69 – 0.983 | 6.5 | 16% / 57% | 153,634 | 173.7 | 140.2 – 227.2 | 993 Diamond Bolts | 6.97 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Dragon 2H Crossbow | 1.296 | 1.271 – 1.347 | 1.053 – 1.504 | 4.5 | 22% / 7% | 132,274 | 149.5 | 120.6 – 195.6 | 995 Diamond Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Dragon 2H Crossbow | 0.907 | 0.893 – 0.946 | 0.738 – 1.052 | 6.7 | 18% / 57% | 155,440 | 175.7 | 141.8 – 229.8 | 993 Diamond Bolts | 7.6 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Dragon 2H Crossbow | 0.818 | 0.807 – 0.853 | 0.665 – 0.952 | 7.1 | 14% / 75% | 226,348 | 255.9 | 206.6 – 334.6 | 993 Diamond Bolts | 12.24 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Dragon 2H Crossbow | 0 | 0 – 1.462 | 0 – 1.917 | — | 36% / 7% |  |  | 127.8 – 212.4 | 0 Diamond Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Dragon 2H Crossbow | 0.141 | 0.156 – 0.983 | 0.125 – 1.3 | 1.1 | 23% / 66% | 150,851 | 170.6 | 137.2 – 222.8 | 999 Diamond Bolts | 1.9 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Dragon 2H Crossbow | 1.275 | 1.25 – 1.32 | 1.036 – 1.479 | 3.9 | 23% / 78% | 156,610 | 177.1 | 142.8 – 231.5 | 996 Diamond Bolts | 0.31 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Dragon 2H Crossbow | 1.823 | 1.798 – 1.9 | 1.488 – 2.118 | 15 | 29% / 66% | 108,031 | 122.1 | 98.8 – 160.4 | 985 Diamond Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Long-Range | Dragon 2H Crossbow | 0.836 | 0.825 – 0.872 | 0.68 – 0.97 | 7.3 | 16% / 65% | 172,250 | 194.7 | 157.2 – 254.6 | 993 Diamond Bolts | 1.87 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Dragon 2H Crossbow | 1.342 | 1.323 – 1.399 | 1.095 – 1.563 | 12.3 | 23% / 77% | 174,885 | 197.7 | 159.8 – 259.1 | 987 Diamond Bolts | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Dragon 2H Crossbow | 0.992 | 0.979 – 1.035 | 0.808 – 1.154 | 8.2 | 17% / 75% | 200,353 | 226.5 | 182.9 – 296.1 | 992 Diamond Bolts | 11.49 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Dragon 2H Crossbow | 1.163 | 1.146 – 1.213 | 0.948 – 1.35 | 9.8 | 23% / 66% | 155,697 | 176 | 142.2 – 230.3 | 990 Diamond Bolts | 16.05 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Dragon 2H Crossbow | 0.678 | 0.668 – 0.707 | 0.551 – 0.788 | 6 | 13% / 62% | 147,385 | 166.6 | 134.5 – 217.9 | 994 Diamond Bolts | 0.64 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Dragon 2H Crossbow | 0.796 | 0.878 – 2.283 | 0.709 – 3.005 | 8.2 | 47% / 75% | 154,263 | 174.4 | 140.5 – 227.2 | 992 Diamond Bolts | 3.15 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Dragon 2H Crossbow | 0.931 | 1.028 – 2.845 | 0.83 – 3.733 | 9.3 | 54% / 63% | 120,444 | 136.2 | 108.8 – 176.7 | 990 Diamond Bolts | 0.44 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Dragon 2H Crossbow | 1.743 | 1.72 – 1.818 | 1.423 – 2.032 | 14.1 | 28% / 67% | 167,651 | 189.5 | 153.2 – 248.7 | 986 Diamond Bolts | 5.1 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Dragon 2H Crossbow | 1.115 | 1.092 – 1.157 | 0.906 – 1.293 | 5.6 | 22% / 66% | 141,349 | 159.8 | 128.9 – 209 | 994 Diamond Bolts | 1.92 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Dragon 2H Crossbow | 0.212 | 0.235 – 2.003 | 0.188 – 2.637 | 2 | 46% / 63% | 140,159 | 158.5 | 127.5 – 206 | 998 Diamond Bolts | 6.47 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Dragon 2H Crossbow | 0.24 | 0.266 – 1.483 | 0.213 – 1.964 | 2.3 | 31% / 73% | 153,043 | 173 | 139.2 – 225.6 | 998 Diamond Bolts | 3.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Dragon 2H Crossbow | 0.567 | 0.627 – 2.731 | 0.504 – 3.595 | 4.9 | 53% / 64% | 99,610 | 112.6 | 90.4 – 146.3 | 995 Diamond Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Dragon 2H Crossbow | 0.633 | 0.623 – 0.66 | 0.514 – 0.735 | 3.3 | 13% / 63% | 174,492 | 197.3 | 159.1 – 257.9 | 997 Diamond Bolts | 8.76 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Dragon 2H Crossbow | 1.412 | 1.385 – 1.465 | 1.15 – 1.636 | 8.6 | 23% / 67% | 159,990 | 180.9 | 146.1 – 236.5 | 991 Diamond Bolts | 1.08 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Dragon 2H Crossbow | 0.95 | 0.933 – 0.989 | 0.773 – 1.102 | 5.7 | 17% / 75% | 155,165 | 175.4 | 141.6 – 229.5 | 994 Diamond Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Dragon 2H Crossbow | 1.393 | 1.366 – 1.447 | 1.133 – 1.615 | 6.9 | 23% / 67% | 141,045 | 159.5 | 128.7 – 208.5 | 993 Diamond Bolts | 1.19 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Dragon 2H Crossbow | 1.428 | 1.396 – 1.478 | 1.159 – 1.655 | 1 | 24% / 73% | 92,971 | 105.1 | 84.7 – 137.3 | 999 Diamond Bolts | 0 | Kraken's Domain (dungeon) |

### Mốc 90

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Black Dragon Bow | 1.095 | 1.052 – 1.276 | 0.813 – 5.3 | 493 | 93% / 2% | 20 | 0 | 0 – 0 | 597 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Black Dragon Bow | 1.104 | 1.061 – 1.288 | 0.818 – 5.858 | 496.9 | 93% / 2% | 16 | 0 | 0 – 0 | 592 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Black Dragon Bow | 1.106 | 1.062 – 1.29 | 0.819 – 6.439 | 497.5 | 93% / 2% | 7 | 0 | 0 – 0 | 591 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Black Dragon Bow | 2.071 | 1.986 – 2.39 | 1.557 – 5.52 | 465.9 | 93% / 3% | 65 | 0.1 | 0.1 – 0.1 | 630 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Black Dragon Bow | 2.102 | 2.019 – 2.433 | 1.575 – 6.083 | 472.8 | 93% / 3% | 34 | 0 | 0 – 0.1 | 622 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Black Dragon Bow | 2.432 | 2.328 – 2.771 | 1.845 – 5.77 | 437.8 | 93% / 4% | 83 | 0.1 | 0.1 – 0.1 | 664 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Black Dragon Bow | 3.021 | 2.894 – 3.466 | 2.286 – 6.87 | 453.2 | 92% / 3% | 43 | 0.1 | 0 – 0.1 | 646 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Black Dragon Bow | 2.453 | 2.354 – 2.801 | 1.868 – 5.5 | 441.5 | 89% / 5% | 245 | 0.3 | 0.2 – 0.4 | 660 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Black Dragon Bow | 3.25 | 3.124 – 3.67 | 2.492 – 5.885 | 417.9 | 92% / 5% | 160 | 0.2 | 0.1 – 0.2 | 689 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Black Dragon Bow | 2.911 | 2.798 – 3.317 | 2.218 – 6.192 | 436.7 | 89% / 7% | 312 | 0.3 | 0.2 – 0.5 | 666 Spectre Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Black Dragon Bow | 4.924 | 4.808 – 5.361 | 3.987 – 6.865 | 277 | 9% / 7% | 459 | 0.5 | 0.4 – 0.7 | 861 Spectre Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Black Dragon Bow | 3.568 | 3.445 – 4.041 | 2.766 – 5.851 | 401.4 | 88% / 6% | 325 | 0.3 | 0.3 – 0.5 | 709 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Black Dragon Bow | 3.338 | 3.208 – 3.797 | 2.544 – 6.92 | 429.2 | 9% / 6% | 174 | 0.2 | 0.1 – 0.3 | 675 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Black Dragon Bow | 5.299 | 5.148 – 5.927 | 4.114 – 7.696 | 366.8 | 89% / 7% | 453 | 0.5 | 0.4 – 0.7 | 751 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Black Dragon Bow | 4.201 | 4.089 – 4.747 | 3.26 – 6.601 | 378.1 | 85% / 14% | 2,069 | 2.2 | 1.7 – 3.1 | 738 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Black Dragon Bow | 4.921 | 4.797 – 5.45 | 3.976 – 7.022 | 316.4 | 81% / 13% | 3,156 | 3.4 | 2.6 – 4.6 | 813 Spectre Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Black Dragon Bow | 5.042 | 4.93 – 5.521 | 4.087 – 7.028 | 302.5 | 89% / 1% | 1,196 | 1.3 | 1 – 1.7 | 830 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Black Dragon Bow | 3.969 | 3.852 – 4.45 | 3.132 – 6.138 | 357.2 | 86% / 11% | 2,346 | 2.5 | 1.9 – 3.5 | 763 Spectre Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Black Dragon Bow | 6.934 | 6.806 – 7.432 | 5.745 – 8.625 | 208 | 85% / 12% | 1,572 | 1.7 | 1.3 – 2.2 | 946 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Black Dragon Bow | 5.087 | 4.998 – 5.53 | 4.173 – 7.168 | 240.9 | 75% / 17% | 5,762 | 6.2 | 4.8 – 8.2 | 905 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Black Dragon Bow | 5.981 | 5.856 – 6.575 | 4.84 – 8.202 | 299.1 | 85% / 11% | 1,642 | 1.8 | 1.4 – 2.4 | 834 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Black Dragon Bow | 5.209 | 5.046 – 5.782 | 4.184 – 7.733 | 334.9 | 85% / 11% | 1,923 | 2.1 | 1.6 – 2.9 | 790 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Black Dragon Bow | 4.259 | 4.147 – 4.719 | 3.438 – 6.359 | 319.4 | 75% / 18% | 4,242 | 4.6 | 3.5 – 6.2 | 809 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Black Dragon Bow | 5.87 | 5.775 – 6.323 | 4.827 – 7.555 | 229.7 | 78% / 23% | 10,492 | 11.3 | 8.9 – 14.8 | 919 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Black Dragon Bow | 5.797 | 5.705 – 6.234 | 4.785 – 7.483 | 217.4 | 76% / 23% | 7,400 | 8 | 6.3 – 10.4 | 934 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Black Dragon Bow | 5.135 | 4.984 – 5.692 | 4.134 – 7.572 | 330.1 | 83% / 14% | 2,953 | 3.2 | 2.4 – 4.4 | 796 Spectre Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Black Dragon Bow | 5.72 | 5.626 – 6.13 | 4.742 – 7.219 | 205.9 | 8% / 16% | 5,138 | 5.5 | 4.4 – 7.2 | 948 Spectre Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Black Dragon Bow | 3.865 | 4.334 – 5.505 | 3.475 – 7.455 | 139.1 | 84% / 24% | 5,059 | 5.5 | 4 – 6.8 | 1,030 Spectre Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Black Dragon Bow | 5.661 | 5.549 – 6.057 | 4.708 – 7.021 | 188.7 | 76% / 18% | 11,722 | 12.6 | 9.9 – 16.5 | 969 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Black Dragon Bow | 5.022 | 4.943 – 5.399 | 4.177 – 6.464 | 196.5 | 72% / 17% | 7,118 | 7.7 | 6 – 10 | 960 Spectre Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Black Dragon Bow | 6.503 | 6.36 – 6.93 | 5.409 – 7.981 | 195.1 | 89% / 16% | 7,766 | 8.4 | 6.6 – 11 | 961 Spectre Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Black Dragon Bow | 2.196 | 2.317 – 2.668 | 1.908 – 7.836 | 65.9 | 8% / 17% | 5,991 | 6.5 | 4.7 – 8.3 | 1,119 Spectre Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Black Dragon Bow | 6.067 | 5.974 – 6.449 | 5.068 – 7.508 | 170.7 | 72% / 27% | 14,544 | 15.7 | 12.2 – 20.4 | 991 Spectre Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Black Dragon Bow | 5.069 | 4.982 – 5.378 | 4.229 – 6.178 | 152.1 | 64% / 19% | 12,047 | 13 | 10.2 – 16.9 | 1,014 Spectre Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Black Dragon Bow | 6.643 | 6.537 – 7.145 | 5.47 – 8.489 | 221.4 | 8% / 18% | 4,947 | 5.3 | 4.2 – 7 | 929 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Black Dragon Bow | 5.695 | 5.607 – 6.112 | 4.737 – 7.21 | 197.1 | 72% / 26% | 9,676 | 10.4 | 8.2 – 13.6 | 959 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Black Dragon Bow | 5.949 | 5.854 – 6.316 | 4.961 – 7.23 | 167.3 | 77% / 19% | 7,988 | 8.6 | 6.7 – 11.2 | 995 Spectre Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Black Dragon Bow | 5.876 | 5.775 – 6.239 | 4.902 – 7.247 | 176.3 | 7% / 27% | 11,517 | 12.4 | 9.7 – 16.2 | 984 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Black Dragon Bow | 6.907 | 6.771 – 7.391 | 5.744 – 8.566 | 188.4 | 77% / 22% | 12,428 | 13.4 | 10.5 – 17.5 | 970 Spectre Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Black Dragon Bow | 5.676 | 5.58 – 5.913 | 4.695 – 6.584 | 62.3 | 61% / 38% | 21,931 | 23.6 | 19 – 30.7 | 1,124 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Black Dragon Bow | 6.389 | 6.279 – 6.717 | 5.29 – 7.631 | 108.5 | 67% / 37% | 22,661 | 24.4 | 19.3 – 31.5 | 1,067 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Black Dragon Bow | 5.148 | 5.066 – 5.466 | 4.29 – 6.326 | 165.5 | 67% / 2% | 11,576 | 12.5 | 9.8 – 16.2 | 998 Spectre Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Black Dragon Bow | 6.246 | 6.141 – 6.635 | 5.218 – 7.649 | 156.2 | 72% / 33% | 20,586 | 22.2 | 17.4 – 28.8 | 1,009 Spectre Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Black Dragon Bow | 2.073 | 2.176 – 2.529 | 1.796 – 6.232 | 74.6 | 7% / 29% | 21,468 | 23.1 | 17 – 29.6 | 1,109 Spectre Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Black Dragon Bow | 6.93 | 6.809 – 7.405 | 5.774 – 8.577 | 178.2 | 76% / 22% | 7,281 | 7.8 | 6.2 – 10.2 | 982 Spectre Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Black Dragon Bow | 2.653 | 2.921 – 5.246 | 2.382 – 7.002 | 66.3 | 77% / 19% | 8,069 | 8.7 | 6.4 – 11.1 | 1,119 Spectre Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Black Dragon Bow | 6.21 | 6.106 – 6.592 | 5.172 – 7.55 | 147.1 | 71% / 3% | 12,509 | 13.5 | 10.7 – 17.5 | 1,020 Spectre Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Black Dragon Bow | 5.427 | 5.346 – 5.721 | 4.494 – 6.501 | 128.5 | 65% / 2% | 12,682 | 13.7 | 10.8 – 17.7 | 1,043 Spectre Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Black Dragon Bow | 1.833 | 1.938 – 2.211 | 1.597 – 5.455 | 58.9 | 63% / 21% | 18,922 | 20.4 | 15.2 – 26.4 | 1,128 Spectre Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Black Dragon Bow | 5.516 | 5.444 – 5.831 | 4.581 – 6.658 | 118.2 | 59% / 39% | 26,624 | 28.7 | 22.7 – 37.1 | 1,055 Spectre Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Black Dragon Bow | 2.194 | 2.314 – 2.599 | 1.915 – 6.375 | 53.4 | 72% / 24% | 15,614 | 16.8 | 12.7 – 21.9 | 1,135 Spectre Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Black Dragon Bow | 5.045 | 4.978 – 5.356 | 4.191 – 6.136 | 126.1 | 62% / 22% | 13,673 | 14.7 | 11.7 – 19.1 | 1,046 Spectre Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Black Dragon Bow | 2.146 | 2.258 – 2.521 | 1.87 – 6.227 | 58.5 | 7% / 25% | 26,050 | 28.1 | 21 – 36.3 | 1,128 Spectre Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Black Dragon Bow | 6.378 | 6.274 – 6.657 | 5.258 – 7.491 | 88.3 | 73% / 28% | 20,071 | 21.6 | 17.2 – 28 | 1,092 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Black Dragon Bow | 6.196 | 6.106 – 6.55 | 5.146 – 7.48 | 123.9 | 67% / 34% | 25,473 | 27.4 | 21.7 – 35.5 | 1,048 Spectre Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Black Dragon Bow | 3.634 | 3.594 – 3.848 | 3.025 – 4.465 | 116.8 | 4% / 35% | 34,617 | 37.3 | 29.5 – 48.2 | 1,057 Spectre Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Black Dragon Bow | 5.884 | 5.781 – 6.178 | 4.855 – 7.036 | 115.1 | 7% / 27% | 19,017 | 20.5 | 16.2 – 26.5 | 1,059 Spectre Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Black Dragon Bow | 1.398 | 1.393 – 1.48 | 1.157 – 1.677 | 31.5 | 15% / 23% | 23,671 | 25.5 | 20.5 – 33.4 | 1,162 Spectre Arrows | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Black Dragon Bow | 2.264 | 2.395 – 2.733 | 1.972 – 7.481 | 58.2 | 73% / 25% | 19,687 | 21.2 | 15.7 – 27.4 | 1,129 Spectre Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Black Dragon Bow | 5.175 | 5.095 – 5.621 | 4.256 – 7.237 | 232.9 | 7% / 3% | 21,887 | 23.6 | 18.5 – 31 | 915 Spectre Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Black Dragon Bow | 3.438 | 3.787 – 6.805 | 3.087 – 8.897 | 64.5 | 8% / 25% | 12,104 | 13 | 9.7 – 16.7 | 1,121 Spectre Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Black Dragon Bow | 4.819 | 4.75 – 5.064 | 3.979 – 5.745 | 92.3 | 56% / 25% | 23,757 | 25.6 | 20.3 – 33.1 | 1,087 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Black Dragon Bow | 5.753 | 5.678 – 6.005 | 4.769 – 6.683 | 70 | 57% / 5% | 48,290 | 52 | 41.7 – 67.7 | 1,114 Spectre Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Black Dragon Bow | 7.16 | 7.063 – 7.593 | 5.948 – 8.64 | 126.4 | 72% / 28% | 14,155 | 15.3 | 12.1 – 19.7 | 1,045 Spectre Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Black Dragon Bow | 4.897 | 4.823 – 5.122 | 4.032 – 5.795 | 91.8 | 51% / 38% | 38,855 | 41.9 | 33.2 – 54.1 | 1,088 Spectre Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Black Dragon Bow | 1.571 | 1.66 – 1.841 | 1.361 – 5.085 | 36.2 | 55% / 26% | 26,138 | 28.2 | 21.5 – 36.7 | 1,156 Spectre Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Black Dragon Bow | 5.707 | 5.611 – 5.96 | 4.702 – 6.726 | 90.1 | 6% / 48% | 44,151 | 47.6 | 37.7 – 61.5 | 1,090 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Black Dragon Bow | 1.556 | 1.715 – 4.855 | 1.394 – 6.264 | 26.9 | 65% / 3% | 36,495 | 39.3 | 30 – 50.5 | 1,167 Spectre Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Black Dragon Bow | 7.524 | 7.408 – 7.84 | 6.208 – 8.813 | 84.6 | 71% / 28% | 23,442 | 25.3 | 20.1 – 32.8 | 1,096 Spectre Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Black Dragon Bow | 5.883 | 5.786 – 6.139 | 4.853 – 6.907 | 86.8 | 68% / 35% | 28,132 | 30.3 | 24.1 – 39.3 | 1,094 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Black Dragon Bow | 2.752 | 3.054 – 5.904 | 2.474 – 7.611 | 45 | 73% / 5% | 39,722 | 42.8 | 32.7 – 55.1 | 1,145 Spectre Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Black Dragon Bow | 2.405 | 2.662 – 4.868 | 2.158 – 6.308 | 43.3 | 68% / 29% | 30,279 | 32.6 | 25.1 – 42 | 1,147 Spectre Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Black Dragon Bow | 4.503 | 4.96 – 6.635 | 4.044 – 8.55 | 64.3 | 75% / 35% | 33,881 | 36.5 | 28.1 – 47 | 1,121 Spectre Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Black Dragon Bow | 1.905 | 1.977 – 2.202 | 1.651 – 4.762 | 28.1 | 49% / 3% | 38,379 | 41.4 | 32.8 – 54 | 1,166 Spectre Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Black Dragon Bow | 2.815 | 2.948 – 3.257 | 2.436 – 7.729 | 41.5 | 69% / 32% | 32,697 | 35.2 | 27 – 46 | 1,149 Spectre Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Black Dragon Bow | 2.149 | 2.238 – 2.477 | 1.864 – 5.67 | 31.7 | 54% / 47% | 46,746 | 50.4 | 39.5 – 65.8 | 1,161 Spectre Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Black Dragon Bow | 7.189 | 7.045 – 7.523 | 5.954 – 8.357 | 107.8 | 68% / 33% | 28,472 | 30.7 | 24.2 – 39.6 | 1,068 Spectre Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Black Dragon Bow | 4.495 | 4.433 – 4.673 | 3.686 – 5.211 | 36.8 | 54% / 44% | 45,943 | 49.5 | 39.8 – 65 | 1,155 Spectre Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Black Dragon Bow | 4.783 | 4.733 – 5.002 | 3.975 – 5.591 | 63.3 | 54% / 39% | 54,974 | 59.2 | 47.6 – 76.9 | 1,123 Spectre Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Black Dragon Bow | 2.705 | 2.837 – 3.131 | 2.343 – 7.57 | 38 | 67% / 33% | 35,229 | 38 | 29.3 – 49.5 | 1,154 Spectre Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Black Dragon Bow | 4.037 | 3.995 – 4.226 | 3.362 – 4.729 | 60.6 | 45% / 31% | 40,254 | 43.4 | 34.9 – 56.3 | 1,126 Spectre Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Black Dragon Bow | 4.538 | 4.48 – 4.74 | 3.741 – 5.273 | 48 | 45% / 6% | 76,760 | 82.7 | 66.5 – 108.1 | 1,141 Spectre Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Black Dragon Bow | 3.966 | 3.928 – 4.167 | 3.292 – 4.658 | 51 | 4% / 56% | 73,522 | 79.2 | 63.7 – 103.3 | 1,138 Spectre Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Black Dragon Bow | 1.593 | 1.75 – 5.33 | 1.427 – 6.885 | 20.8 | 65% / 61% | 79,194 | 85.3 | 65.7 – 109.8 | 1,175 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Black Dragon Bow | 4.005 | 3.967 – 4.202 | 3.32 – 4.654 | 48.7 | 4% / 57% | 71,800 | 77.4 | 62.2 – 101.1 | 1,140 Spectre Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Black Dragon Bow | 4.968 | 4.917 – 5.198 | 4.135 – 5.819 | 61.2 | 51% / 55% | 72,903 | 78.6 | 63.2 – 101.9 | 1,125 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Black Dragon Bow | 2.877 | 2.845 – 3.006 | 2.369 – 3.348 | 32.8 | 31% / 38% | 52,148 | 56.2 | 45.2 – 73.7 | 1,160 Spectre Arrows | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Black Dragon Bow | 6.596 | 6.511 – 6.902 | 5.468 – 7.739 | 74.2 | 63% / 38% | 34,510 | 37.2 | 29.8 – 48.5 | 1,109 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Black Dragon Bow | 2.793 | 2.767 – 2.93 | 2.303 – 3.261 | 29.2 | 31% / 4% | 66,508 | 71.7 | 57.7 – 93.8 | 1,164 Spectre Arrows | 0 | Desert Plains |
| Sea Drake | 70 | Accurate | Black Dragon Bow | 1.878 | 1.853 – 1.958 | 1.533 – 2.183 | 13.9 | 21% / 36% | 55,893 | 60.2 | 48.7 – 79 | 1,183 Spectre Arrows | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Black Dragon Bow | 0.786 | 0.868 – 5.438 | 0.701 – 7.031 | 9.1 | 73% / 46% | 63,073 | 68 | 52.4 – 87.2 | 1,189 Spectre Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Black Dragon Bow | 3.481 | 3.446 – 3.645 | 2.868 – 4.052 | 37.8 | 38% / 35% | 49,807 | 53.7 | 43.1 – 70.4 | 1,154 Spectre Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Accurate | Black Dragon Bow | 6.513 | 6.431 – 6.81 | 5.402 – 7.59 | 66.6 | 62% / 39% | 39,841 | 42.9 | 34.5 – 55.8 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Black Dragon Bow | 5.602 | 5.533 – 5.844 | 4.614 – 6.511 | 54.2 | 64% / 42% | 62,149 | 67 | 53.8 – 87.3 | 1,134 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Black Dragon Bow | 6.482 | 6.377 – 6.767 | 5.372 – 7.55 | 59.5 | 61% / 4% | 41,952 | 45.2 | 36.4 – 58.7 | 1,127 Spectre Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Accurate | Black Dragon Bow | 2.659 | 2.633 – 2.786 | 2.195 – 3.104 | 26.3 | 29% / 42% | 80,736 | 87 | 70 – 113.8 | 1,168 Spectre Arrows | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Black Dragon Bow | 6.311 | 6.229 – 6.573 | 5.18 – 7.321 | 45.4 | 6% / 42% | 44,726 | 48.2 | 38.7 – 63.1 | 1,144 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Black Dragon Bow | 0.113 | 0.125 – 4.742 | 0.1 – 6.204 | 0.5 | 7% / 56% | 68,277 | 73.6 | 59 – 95.4 | 1,199 Spectre Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Black Dragon Bow | 5.717 | 5.648 – 5.963 | 4.694 – 6.635 | 52 | 53% / 5% | 62,663 | 67.5 | 54.3 – 88 | 1,136 Spectre Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Black Dragon Bow | 4.719 | 4.632 – 4.907 | 3.848 – 5.466 | 11.3 | 47% / 56% | 63,880 | 68.8 | 55.6 – 90.2 | 1,186 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Black Dragon Bow | 3.419 | 3.377 – 3.564 | 2.805 – 3.988 | 23.7 | 35% / 67% | 107,658 | 116 | 93.5 – 151.9 | 1,171 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Black Dragon Bow | 6.053 | 5.97 – 6.321 | 5.017 – 7.053 | 68.1 | 63% / 64% | 100,551 | 108.4 | 87 – 140.9 | 1,117 Spectre Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Black Dragon Bow | 2.349 | 2.444 – 2.704 | 2.031 – 5.787 | 22.7 | 5% / 52% | 75,229 | 81.1 | 64.7 – 105.9 | 1,172 Spectre Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Black Dragon Bow | 6.555 | 6.476 – 6.835 | 5.383 – 7.61 | 51.3 | 63% / 51% | 96,806 | 104.3 | 83.8 – 136.1 | 1,137 Spectre Arrows | 0 | Windy Plains |
| Baby Wurm | 79 | Accurate | Black Dragon Bow | 0 | 0 – 4.763 | 0 – 6.227 | — | 68% / 53% |  |  | 93.3 – 153.7 | 0 Spectre Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Black Dragon Bow | 2.544 | 2.643 – 2.947 | 2.202 – 6.313 | 25.4 | 56% / 48% | 64,697 | 69.7 | 55.5 – 91.1 | 1,169 Spectre Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Accurate | Black Dragon Bow | 3.32 | 3.656 – 4.807 | 2.974 – 6.238 | 33.6 | 58% / 63% | 90,982 | 98.1 | 78.1 – 127 | 1,159 Spectre Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Black Dragon Bow | 4.098 | 4.049 – 4.266 | 3.367 – 4.756 | 41.9 | 46% / 48% | 73,378 | 79.1 | 63.5 – 103.5 | 1,149 Spectre Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Black Dragon Bow | 4.895 | 4.833 – 5.101 | 4.014 – 5.7 | 29.4 | 47% / 55% | 92,056 | 99.2 | 79.8 – 129.9 | 1,164 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Black Dragon Bow | 2.696 | 2.65 – 2.808 | 2.203 – 3.128 | 16.2 | 28% / 67% | 116,719 | 125.8 | 101.8 – 165.2 | 1,180 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Black Dragon Bow | 2.182 | 2.144 – 2.272 | 1.781 – 2.53 | 13.1 | 25% / 78% | 171,998 | 185.4 | 149.8 – 243.1 | 1,184 Spectre Arrows | 0 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Black Dragon Bow | 2.952 | 3.259 – 5.051 | 2.645 – 6.595 | 28.9 | 61% / 62% | 114,395 | 123.3 | 97.5 – 159.5 | 1,165 Spectre Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Black Dragon Bow | 2.761 | 2.875 – 3.159 | 2.38 – 5.329 | 16.6 | 46% / 56% | 30,629 | 33 | 26.6 – 43.1 | 1,180 Spectre Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Black Dragon Bow | 4.5 | 4.432 – 4.672 | 3.676 – 5.213 | 32.4 | 47% / 71% | 146,622 | 158 | 127 – 207.3 | 1,160 Spectre Arrows | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | Black Dragon Bow | 3.876 | 3.824 – 4.023 | 3.165 – 4.497 | 29.1 | 44% / 5% | 118,326 | 127.5 | 102.6 – 166.9 | 1,164 Spectre Arrows | 0 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Black Dragon Bow | 0.261 | 0.289 – 4.784 | 0.232 – 6.223 | 1.9 | 67% / 55% | 99,545 | 107.3 | 84.2 – 138.2 | 1,198 Spectre Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Black Dragon Bow | 4.094 | 4.036 – 4.251 | 3.34 – 4.748 | 26.3 | 48% / 56% | 117,247 | 126.4 | 101.7 – 165.2 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Black Dragon Bow | 0.71 | 0.794 – 2.074 | 0.646 – 2.716 | 1.8 | 36% / 58% | 126,826 | 136.7 | 110 – 178.5 | 1,198 Spectre Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Black Dragon Bow | 2.533 | 2.612 – 2.873 | 2.175 – 4.112 | 8.3 | 4% / 64% | 117,899 | 127.1 | 102.5 – 166.1 | 1,190 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Black Dragon Bow | 2.493 | 2.593 – 2.87 | 2.156 – 5.971 | 23.4 | 53% / 5% | 85,640 | 92.3 | 73.7 – 120.6 | 1,171 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Black Dragon Bow | 6.147 | 6.06 – 6.387 | 5.043 – 7.127 | 39.5 | 59% / 57% | 123,469 | 133.1 | 106.8 – 174.3 | 1,152 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Accurate | Black Dragon Bow | 2.696 | 2.652 – 2.808 | 2.203 – 3.128 | 16.4 | 28% / 72% | 145,268 | 156.6 | 126.6 – 205.6 | 1,180 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Black Dragon Bow | 3.573 | 3.523 – 3.723 | 2.918 – 4.154 | 21 | 38% / 7% | 167,468 | 180.5 | 145.9 – 236.5 | 1,174 Spectre Arrows | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | Black Dragon Bow | 2.657 | 2.614 – 2.768 | 2.171 – 3.083 | 16.2 | 31% / 58% | 120,140 | 129.5 | 104.7 – 170 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Black Dragon Bow | 4.323 | 4.261 – 4.491 | 3.528 – 5.01 | 25.1 | 42% / 58% | 107,328 | 115.7 | 93.2 – 151.3 | 1,169 Spectre Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Black Dragon Bow | 3.654 | 3.597 – 3.809 | 2.985 – 4.239 | 19.9 | 44% / 59% | 128,863 | 138.9 | 112.3 – 182.1 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Black Dragon Bow | 1.689 | 1.665 – 1.761 | 1.375 – 1.959 | 8.9 | 2% / 55% | 130,858 | 141 | 113.9 – 184.4 | 1,189 Spectre Arrows | 0 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Black Dragon Bow | 2.446 | 2.404 – 2.546 | 1.995 – 2.835 | 12.6 | 26% / 74% | 153,931 | 165.9 | 134.1 – 217.5 | 1,185 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Black Dragon Bow | 1.617 | 1.591 – 1.683 | 1.316 – 1.876 | 7.5 | 2% / 56% | 136,328 | 146.9 | 118.6 – 192.1 | 1,191 Spectre Arrows | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Black Dragon Bow | 2.031 | 1.997 – 2.113 | 1.656 – 2.355 | 11.6 | 24% / 51% | 129,778 | 139.9 | 113 – 183.2 | 1,186 Spectre Arrows | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Black Dragon Bow | 2.102 | 2.063 – 2.183 | 1.712 – 2.435 | 9.7 | 23% / 72% | 162,280 | 174.9 | 141.2 – 228.8 | 1,188 Spectre Arrows | 0 | Bloodlands |
| Blood Summoner | 90 | Accurate | Black Dragon Bow | 3.943 | 3.87 – 4.097 | 3.222 – 4.575 | 18.2 | 39% / 6% | 125,742 | 135.5 | 109.7 – 177.8 | 1,178 Spectre Arrows | 0 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Black Dragon Bow | 2.818 | 2.78 – 2.937 | 2.302 – 3.271 | 15.7 | 31% / 67% | 145,980 | 157.3 | 127.2 – 206.7 | 1,181 Spectre Arrows | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Black Dragon Bow | 2.053 | 2.011 – 2.126 | 1.667 – 2.382 | 2.8 | 23% / 78% | 159,876 | 172.3 | 138.9 – 225.2 | 1,197 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Black Dragon Bow | 4.561 | 4.495 – 4.739 | 3.722 – 5.291 | 24.4 | 46% / 57% | 120,148 | 129.5 | 104.3 – 169.4 | 1,170 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Black Dragon Bow | 1.925 | 1.894 – 2.001 | 1.569 – 2.231 | 10.3 | 23% / 52% | 139,179 | 150 | 121.2 – 196.3 | 1,187 Spectre Arrows | 0.7 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Black Dragon Bow | 3.307 | 3.241 – 3.426 | 2.692 – 3.833 | 8 | 34% / 67% | 123,456 | 133.1 | 107.4 – 173.9 | 1,190 Spectre Arrows | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Black Dragon Bow | 1.981 | 1.946 – 2.058 | 1.614 – 2.295 | 10.2 | 24% / 52% | 140,679 | 151.6 | 122.5 – 198.4 | 1,188 Spectre Arrows | 0.99 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Black Dragon Bow | 1.972 | 1.946 – 2.056 | 1.608 – 2.3 | 12 | 21% / 73% | 214,834 | 231.5 | 187.1 – 303.4 | 1,185 Spectre Arrows | 1.92 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Black Dragon Bow | 0 | 0 – 3.802 | 0 – 4.986 | — | 58% / 67% |  |  | 115 – 191 | 0 Spectre Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Black Dragon Bow | 0.311 | 0.344 – 2.736 | 0.276 – 3.618 | 1.7 | 4% / 62% | 140,739 | 151.7 | 122 – 197.4 | 1,198 Spectre Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Black Dragon Bow | 2.229 | 2.182 – 2.305 | 1.812 – 2.583 | 4.8 | 24% / 75% | 149,861 | 161.5 | 130.3 – 211.3 | 1,194 Spectre Arrows | 0 | Storm Valley |
| Storm Elemental | 92 | Accurate | Black Dragon Bow | 3.745 | 3.695 – 3.904 | 3.071 – 4.365 | 21.6 | 38% / 63% | 99,558 | 107.3 | 86.7 – 140.6 | 1,174 Spectre Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Black Dragon Bow | 2.377 | 2.338 – 2.476 | 1.941 – 2.758 | 14.5 | 28% / 62% | 159,639 | 172.1 | 139.1 – 225.8 | 1,182 Spectre Arrows | 0 | Storm Valley |
| Storm Lynx | 92 | Accurate | Black Dragon Bow | 2.321 | 2.283 – 2.419 | 1.895 – 2.693 | 14.9 | 24% / 75% | 166,963 | 179.9 | 145.5 – 236.3 | 1,182 Spectre Arrows | 0 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Black Dragon Bow | 2.243 | 2.204 – 2.334 | 1.83 – 2.6 | 12.9 | 24% / 72% | 190,009 | 204.8 | 165.5 – 268.5 | 1,184 Spectre Arrows | 1.96 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Black Dragon Bow | 3.22 | 3.174 – 3.357 | 2.631 – 3.739 | 19.1 | 39% / 63% | 144,278 | 155.5 | 125.9 – 203.9 | 1,177 Spectre Arrows | 4.36 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Black Dragon Bow | 1.545 | 1.522 – 1.611 | 1.259 – 1.793 | 9.6 | 18% / 58% | 136,105 | 146.7 | 118.5 – 191.9 | 1,188 Spectre Arrows | 0 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Black Dragon Bow | 1.25 | 1.38 – 3.941 | 1.115 – 5.173 | 9 | 51% / 73% | 146,975 | 158.4 | 126.6 – 205.6 | 1,189 Spectre Arrows | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Black Dragon Bow | 1.595 | 1.758 – 5.272 | 1.419 – 6.88 | 11.2 | 62% / 59% | 110,514 | 119.1 | 93.9 – 154.1 | 1,186 Spectre Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Black Dragon Bow | 3.638 | 3.588 – 3.792 | 2.971 – 4.223 | 20.6 | 36% / 64% | 154,992 | 167 | 135.1 – 218.9 | 1,175 Spectre Arrows | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Black Dragon Bow | 3.118 | 3.059 – 3.238 | 2.542 – 3.611 | 11 | 38% / 62% | 131,369 | 141.6 | 114.4 – 185.4 | 1,186 Spectre Arrows | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Black Dragon Bow | 0.349 | 0.386 – 4.541 | 0.31 – 5.933 | 2.4 | 65% / 59% | 129,895 | 140 | 110.6 – 180.8 | 1,197 Spectre Arrows | 0.74 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Black Dragon Bow | 0.464 | 0.513 – 3.516 | 0.412 – 4.628 | 3.1 | 45% / 71% | 145,272 | 156.6 | 125.5 – 203.1 | 1,196 Spectre Arrows | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Black Dragon Bow | 0.922 | 1.019 – 5.141 | 0.82 – 6.709 | 5.6 | 62% / 6% | 91,768 | 98.9 | 78.3 – 127.8 | 1,193 Spectre Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Black Dragon Bow | 1.453 | 1.427 – 1.512 | 1.182 – 1.686 | 5.3 | 18% / 6% | 161,962 | 174.6 | 140.8 – 228.3 | 1,194 Spectre Arrows | 1.29 | Drowned Abyss |
| Drowned One | 95 | Accurate | Black Dragon Bow | 3.513 | 3.455 – 3.659 | 2.868 – 4.075 | 15.1 | 36% / 63% | 147,855 | 159.3 | 128.9 – 209.2 | 1,182 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Black Dragon Bow | 2.119 | 2.081 – 2.199 | 1.725 – 2.455 | 8.9 | 23% / 73% | 147,619 | 159.1 | 128.5 – 208 | 1,189 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Black Dragon Bow | 3.522 | 3.456 – 3.653 | 2.873 – 4.081 | 12.2 | 35% / 64% | 130,705 | 140.9 | 113.8 – 184.6 | 1,185 Spectre Arrows | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Black Dragon Bow | 3.011 | 2.943 – 3.115 | 2.444 – 3.488 | 1.4 | 31% / 7% | 87,763 | 94.6 | 76.2 – 123.5 | 1,198 Spectre Arrows | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Griffin 2H Crossbow | 0.718 | 0.688 – 0.827 | 0.541 – 4.464 | 461.6 | 93% / 2% | 21 | 0 | 0 – 0 | 529 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Griffin 2H Crossbow | 0.717 | 0.686 – 0.824 | 0.54 – 4.989 | 460.6 | 93% / 2% | 17 | 0 | 0 – 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Griffin 2H Crossbow | 0.721 | 0.691 – 0.832 | 0.543 – 5.454 | 463.7 | 93% / 2% | 8 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Griffin 2H Crossbow | 1.353 | 1.295 – 1.54 | 1.027 – 4.617 | 434.8 | 92% / 3% | 69 | 0.1 | 0.1 – 0.1 | 557 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Griffin 2H Crossbow | 1.351 | 1.294 – 1.538 | 1.025 – 5.157 | 434.1 | 92% / 3% | 36 | 0 | 0 – 0.1 | 558 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Griffin 2H Crossbow | 1.631 | 1.567 – 1.843 | 1.249 – 4.728 | 419.4 | 92% / 4% | 86 | 0.1 | 0.1 – 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Griffin 2H Crossbow | 1.97 | 1.892 – 2.229 | 1.503 – 5.794 | 422.2 | 92% / 3% | 46 | 0.1 | 0 – 0.1 | 570 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Griffin 2H Crossbow | 1.627 | 1.564 – 1.838 | 1.247 – 4.657 | 418.4 | 91% / 5% | 255 | 0.3 | 0.2 – 0.4 | 574 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Griffin 2H Crossbow | 2.166 | 2.091 – 2.445 | 1.683 – 4.778 | 397.8 | 9% / 5% | 166 | 0.2 | 0.1 – 0.2 | 594 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Griffin 2H Crossbow | 1.893 | 1.825 – 2.146 | 1.463 – 5.122 | 405.6 | 88% / 7% | 330 | 0.4 | 0.3 – 0.5 | 587 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Griffin 2H Crossbow | 3.693 | 3.618 – 4.053 | 2.984 – 5.194 | 296.8 | 88% / 7% | 446 | 0.5 | 0.4 – 0.7 | 698 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Griffin 2H Crossbow | 2.408 | 2.332 – 2.714 | 1.868 – 4.833 | 386.9 | 9% / 6% | 334 | 0.4 | 0.3 – 0.5 | 606 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Griffin 2H Crossbow | 2.202 | 2.122 – 2.489 | 1.703 – 5.793 | 404.4 | 91% / 6% | 182 | 0.2 | 0.1 – 0.3 | 588 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Griffin 2H Crossbow | 3.672 | 3.568 – 4.126 | 2.87 – 6 | 363.2 | 88% / 7% | 455 | 0.5 | 0.4 – 0.7 | 630 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Griffin 2H Crossbow | 2.869 | 2.788 – 3.247 | 2.244 – 5.201 | 368.8 | 85% / 14% | 2,100 | 2.3 | 1.7 – 3.1 | 624 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Griffin 2H Crossbow | 3.322 | 3.247 – 3.716 | 2.691 – 5.296 | 305.1 | 77% / 13% | 3,210 | 3.5 | 2.7 – 4.7 | 689 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Griffin 2H Crossbow | 3.741 | 3.642 – 4.132 | 3.019 – 5.334 | 320.7 | 87% / 1% | 1,164 | 1.2 | 1 – 1.7 | 673 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Griffin 2H Crossbow | 2.672 | 2.586 – 3.005 | 2.13 – 4.769 | 343.6 | 82% / 11% | 2,398 | 2.6 | 2 – 3.5 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Griffin 2H Crossbow | 4.915 | 4.838 – 5.306 | 4.07 – 6.607 | 210.6 | 84% / 12% | 1,567 | 1.7 | 1.3 – 2.2 | 785 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Griffin 2H Crossbow | 4.096 | 3.999 – 4.505 | 3.316 – 5.737 | 277.2 | 8% / 17% | 5,480 | 5.9 | 4.6 – 7.8 | 717 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Griffin 2H Crossbow | 4.395 | 4.287 – 4.849 | 3.553 – 6.462 | 313.9 | 87% / 11% | 1,606 | 1.7 | 1.3 – 2.4 | 680 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Griffin 2H Crossbow | 3.768 | 3.648 – 4.206 | 2.997 – 6.059 | 346 | 87% / 11% | 1,890 | 2 | 1.6 – 2.8 | 647 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Griffin 2H Crossbow | 3.186 | 3.082 – 3.58 | 2.544 – 5.157 | 341.3 | 79% / 18% | 4,102 | 4.4 | 3.4 – 6.1 | 652 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Griffin 2H Crossbow | 4.186 | 4.12 – 4.549 | 3.444 – 5.847 | 234 | 77% / 23% | 10,432 | 11.2 | 8.8 – 14.8 | 761 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Griffin 2H Crossbow | 4.008 | 3.948 – 4.343 | 3.312 – 5.515 | 214.7 | 71% / 23% | 7,426 | 8 | 6.3 – 10.5 | 781 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Griffin 2H Crossbow | 3.735 | 3.614 – 4.182 | 2.978 – 6.02 | 343 | 85% / 14% | 2,894 | 3.1 | 2.4 – 4.3 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Griffin 2H Crossbow | 3.923 | 3.869 – 4.224 | 3.256 – 5.293 | 201.7 | 74% / 16% | 5,165 | 5.6 | 4.4 – 7.3 | 794 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Griffin 2H Crossbow | 3.348 | 3.688 – 4.153 | 3.009 – 5.521 | 172.2 | 83% / 24% | 4,860 | 5.2 | 4 – 6.6 | 824 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Griffin 2H Crossbow | 3.756 | 3.702 – 4.036 | 3.128 – 4.981 | 178.9 | 68% / 18% | 11,868 | 12.8 | 10.1 – 16.7 | 818 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Griffin 2H Crossbow | 3.982 | 3.928 – 4.316 | 3.28 – 5.53 | 222.6 | 81% / 17% | 6,882 | 7.4 | 5.8 – 9.7 | 773 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Griffin 2H Crossbow | 4.806 | 4.703 – 5.151 | 3.985 – 6.098 | 206 | 87% / 16% | 7,658 | 8.2 | 6.5 – 10.9 | 790 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Griffin 2H Crossbow | 1.415 | 1.497 – 1.821 | 1.233 – 6.042 | 60.6 | 84% / 17% | 6,025 | 6.5 | 4.6 – 8.4 | 938 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Griffin 2H Crossbow | 4.772 | 4.679 – 5.125 | 3.972 – 6.153 | 191.7 | 77% / 27% | 14,165 | 15.3 | 12 – 19.9 | 804 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Griffin 2H Crossbow | 4.217 | 4.142 – 4.527 | 3.51 – 5.405 | 180.7 | 74% / 19% | 11,631 | 12.5 | 9.9 – 16.3 | 816 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Griffin 2H Crossbow | 4.915 | 4.834 – 5.34 | 4.043 – 6.889 | 234.1 | 83% / 18% | 4,865 | 5.2 | 4.1 – 6.9 | 761 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Griffin 2H Crossbow | 4.299 | 4.232 – 4.663 | 3.555 – 5.96 | 212.6 | 77% / 26% | 9,485 | 10.2 | 8.1 – 13.3 | 783 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Griffin 2H Crossbow | 4.027 | 3.966 – 4.304 | 3.362 – 5.086 | 161.8 | 68% / 19% | 8,042 | 8.7 | 6.8 – 11.3 | 835 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Griffin 2H Crossbow | 4.613 | 4.543 – 4.961 | 3.837 – 5.955 | 197.7 | 76% / 27% | 11,211 | 12.1 | 9.5 – 15.8 | 798 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Griffin 2H Crossbow | 4.951 | 4.862 – 5.324 | 4.121 – 6.409 | 192.9 | 73% / 22% | 12,357 | 13.3 | 10.5 – 17.4 | 803 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Griffin 2H Crossbow | 4.805 | 4.741 – 5.024 | 3.982 – 5.641 | 75.3 | 69% / 38% | 21,620 | 23.3 | 18.6 – 30.4 | 923 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Griffin 2H Crossbow | 4.703 | 4.647 – 4.975 | 3.908 – 5.735 | 114.1 | 65% / 37% | 22,516 | 24.3 | 19.2 – 31.3 | 884 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Griffin 2H Crossbow | 4.227 | 4.152 – 4.541 | 3.517 – 5.433 | 194.1 | 76% / 2% | 11,170 | 12 | 9.5 – 15.7 | 802 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Griffin 2H Crossbow | 4.655 | 4.582 – 4.956 | 3.881 – 5.829 | 166.3 | 71% / 33% | 20,334 | 21.9 | 17.1 – 28.5 | 830 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Griffin 2H Crossbow | 1.396 | 1.47 – 1.847 | 1.21 – 5.001 | 71.8 | 75% / 29% | 21,536 | 23.2 | 16.7 – 29.8 | 927 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Griffin 2H Crossbow | 5.374 | 5.292 – 5.783 | 4.47 – 6.98 | 197.4 | 81% / 22% | 7,107 | 7.7 | 6 – 10 | 799 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Griffin 2H Crossbow | 2.776 | 3.141 – 4.246 | 2.515 – 5.667 | 99.1 | 83% / 19% | 7,779 | 8.4 | 6.2 – 10.7 | 899 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Griffin 2H Crossbow | 4.192 | 4.138 – 4.473 | 3.486 – 5.316 | 141.8 | 63% / 3% | 12,588 | 13.6 | 10.7 – 17.6 | 855 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Griffin 2H Crossbow | 4.666 | 4.584 – 4.957 | 3.9 – 5.703 | 157.9 | 77% / 2% | 12,245 | 13.2 | 10.4 – 17.1 | 839 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Griffin 2H Crossbow | 1.335 | 1.413 – 1.657 | 1.163 – 4.623 | 61.3 | 73% / 21% | 18,873 | 20.3 | 15 – 26.2 | 938 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Griffin 2H Crossbow | 4.582 | 4.523 – 4.874 | 3.808 – 5.703 | 140.3 | 68% / 39% | 25,943 | 28 | 22.1 – 36.2 | 857 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Griffin 2H Crossbow | 1.2 | 1.273 – 1.451 | 1.047 – 4.247 | 41.7 | 61% / 24% | 15,811 | 17 | 12.8 – 22.1 | 958 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Griffin 2H Crossbow | 4.418 | 4.343 – 4.694 | 3.692 – 5.422 | 157.8 | 73% / 22% | 13,166 | 14.2 | 11.1 – 18.4 | 839 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Griffin 2H Crossbow | 1.137 | 1.208 – 1.397 | 0.996 – 3.955 | 44.3 | 59% / 25% | 26,452 | 28.5 | 21.4 – 37.1 | 955 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Griffin 2H Crossbow | 3.947 | 3.901 – 4.142 | 3.267 – 4.713 | 78.1 | 58% / 28% | 20,301 | 21.9 | 17.5 – 28.6 | 920 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Griffin 2H Crossbow | 4.134 | 4.087 – 4.378 | 3.443 – 5.075 | 118.1 | 59% / 34% | 25,645 | 27.6 | 21.8 – 35.7 | 880 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Griffin 2H Crossbow | 3.254 | 3.214 – 3.508 | 2.712 – 4.422 | 149.4 | 53% / 35% | 33,310 | 35.9 | 28.3 – 46.6 | 848 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Griffin 2H Crossbow | 3.77 | 3.73 – 3.979 | 3.126 – 4.591 | 105.4 | 58% / 27% | 19,231 | 20.7 | 16.4 – 26.7 | 893 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Griffin 2H Crossbow | 1.841 | 1.827 – 1.954 | 1.535 – 2.257 | 59.2 | 27% / 23% | 22,980 | 24.8 | 19.9 – 32.2 | 940 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Griffin 2H Crossbow | 1.526 | 1.617 – 1.87 | 1.335 – 6.008 | 56.1 | 79% / 25% | 19,733 | 21.3 | 15.5 – 27.4 | 943 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Griffin 2H Crossbow | 3.699 | 3.637 – 4.022 | 3.043 – 5.264 | 237.8 | 65% / 3% | 21,744 | 23.4 | 18.3 – 30.8 | 758 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Griffin 2H Crossbow | 3.465 | 3.883 – 5.239 | 3.131 – 7.014 | 92.8 | 83% / 25% | 11,730 | 12.6 | 9.5 – 16.1 | 905 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Griffin 2H Crossbow | 4.465 | 4.406 – 4.735 | 3.708 – 5.392 | 122.1 | 69% / 25% | 22,959 | 24.7 | 19.6 – 32 | 876 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Griffin 2H Crossbow | 4.152 | 4.1 – 4.351 | 3.442 – 4.891 | 72.1 | 54% / 5% | 48,175 | 51.9 | 41.6 – 67.6 | 926 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Griffin 2H Crossbow | 5.128 | 5.063 – 5.441 | 4.263 – 6.295 | 129.3 | 68% / 28% | 14,107 | 15.2 | 12 – 19.7 | 868 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Griffin 2H Crossbow | 2.807 | 2.777 – 2.965 | 2.327 – 3.433 | 75.2 | 39% / 38% | 39,583 | 42.7 | 34.1 – 55.6 | 923 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Griffin 2H Crossbow | 1.269 | 1.346 – 1.516 | 1.107 – 4.842 | 41.9 | 71% / 26% | 25,983 | 28 | 20.8 – 36.4 | 957 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Griffin 2H Crossbow | 4.13 | 4.073 – 4.364 | 3.415 – 4.971 | 93.2 | 57% / 48% | 43,999 | 47.4 | 37.6 – 61.2 | 905 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Griffin 2H Crossbow | 2.159 | 2.409 – 4.266 | 1.943 – 5.537 | 53.4 | 76% / 3% | 35,484 | 38.2 | 29.1 – 49 | 946 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Griffin 2H Crossbow | 6.134 | 6.041 – 6.433 | 5.065 – 7.302 | 98.6 | 77% / 28% | 23,078 | 24.9 | 19.7 – 32 | 900 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Griffin 2H Crossbow | 3.359 | 3.316 – 3.52 | 2.785 – 3.955 | 70.8 | 48% / 35% | 28,635 | 30.9 | 24.7 – 40.2 | 928 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Griffin 2H Crossbow | 2.847 | 3.163 – 4.485 | 2.56 – 5.822 | 66.6 | 72% / 5% | 38,809 | 41.8 | 32 – 53.9 | 932 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Griffin 2H Crossbow | 2.742 | 3.064 – 4.106 | 2.468 – 5.406 | 70.5 | 76% / 29% | 29,400 | 31.7 | 24.2 – 40.8 | 928 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Griffin 2H Crossbow | 4.176 | 4.616 – 5.373 | 3.777 – 6.948 | 85.2 | 79% / 35% | 33,108 | 35.7 | 27.3 – 45.9 | 913 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Griffin 2H Crossbow | 1.682 | 1.769 – 1.948 | 1.458 – 4.945 | 35.5 | 68% / 3% | 38,083 | 41 | 31.7 – 53.4 | 964 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Griffin 2H Crossbow | 1.69 | 1.785 – 1.98 | 1.464 – 5.592 | 35.6 | 64% / 32% | 32,904 | 35.5 | 27.1 – 46.2 | 964 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Griffin 2H Crossbow | 1.624 | 1.714 – 1.905 | 1.412 – 5.063 | 34.2 | 63% / 47% | 46,622 | 50.2 | 38.6 – 65.5 | 965 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Griffin 2H Crossbow | 4.968 | 4.91 – 5.245 | 4.122 – 5.987 | 106.5 | 63% / 33% | 28,516 | 30.7 | 24.3 – 39.6 | 892 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Griffin 2H Crossbow | 2.326 | 2.302 – 2.438 | 1.919 – 2.713 | 27.2 | 36% / 44% | 46,410 | 50 | 40.3 – 65.4 | 972 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Griffin 2H Crossbow | 2.534 | 2.517 – 2.671 | 2.101 – 3.007 | 47.9 | 36% / 39% | 55,895 | 60.2 | 48.4 – 78.7 | 951 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Griffin 2H Crossbow | 1.905 | 2.011 – 2.24 | 1.659 – 6.381 | 38.3 | 74% / 33% | 35,220 | 38 | 28.8 – 49.4 | 961 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Griffin 2H Crossbow | 4.086 | 4.03 – 4.295 | 3.374 – 4.872 | 87.6 | 62% / 31% | 39,073 | 42.1 | 33.4 – 54.6 | 911 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Griffin 2H Crossbow | 3.203 | 3.174 – 3.364 | 2.656 – 3.771 | 48.5 | 41% / 6% | 76,726 | 82.7 | 66.4 – 108 | 951 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Griffin 2H Crossbow | 3.917 | 3.87 – 4.122 | 3.248 – 4.633 | 72 | 52% / 56% | 71,864 | 77.5 | 62 – 100.9 | 927 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Griffin 2H Crossbow | 1.935 | 2.124 – 4.016 | 1.734 – 5.182 | 36.1 | 63% / 61% | 77,933 | 84 | 64.7 – 108.3 | 963 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Griffin 2H Crossbow | 3.909 | 3.865 – 4.12 | 3.24 – 4.625 | 67.9 | 52% / 57% | 70,320 | 75.8 | 60.9 – 98.6 | 931 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Griffin 2H Crossbow | 3.556 | 3.521 – 3.748 | 2.957 – 4.199 | 62.6 | 47% / 55% | 72,793 | 78.5 | 63.1 – 101.8 | 936 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Griffin 2H Crossbow | 3.284 | 3.252 – 3.45 | 2.729 – 3.875 | 53.4 | 48% / 38% | 51,012 | 55 | 44.2 – 71.7 | 946 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Griffin 2H Crossbow | 5.721 | 5.622 – 5.976 | 4.71 – 6.724 | 91.9 | 72% / 38% | 33,835 | 36.5 | 28.9 – 47.1 | 906 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Griffin 2H Crossbow | 3.29 | 3.26 – 3.454 | 2.728 – 3.836 | 49.2 | 48% / 4% | 65,113 | 70.2 | 56.4 – 91.6 | 950 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Griffin 2H Crossbow | 2.254 | 2.231 – 2.36 | 1.861 – 2.631 | 23.8 | 32% / 36% | 55,321 | 59.6 | 48.1 – 78 | 976 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Griffin 2H Crossbow | 1.144 | 1.257 – 3.401 | 1.025 – 4.41 | 18.9 | 59% / 46% | 62,437 | 67.3 | 52.4 – 86.7 | 981 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Griffin 2H Crossbow | 4.111 | 4.068 – 4.304 | 3.416 – 4.804 | 63.7 | 6% / 35% | 48,438 | 52.2 | 42 – 67.8 | 935 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Griffin 2H Crossbow | 5.514 | 5.446 – 5.787 | 4.559 – 6.58 | 80.6 | 71% / 39% | 39,233 | 42.3 | 33.7 – 55.1 | 918 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Griffin 2H Crossbow | 2.913 | 2.887 – 3.056 | 2.413 – 3.414 | 40.3 | 42% / 42% | 63,084 | 68 | 54.6 – 89 | 959 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Griffin 2H Crossbow | 5.604 | 5.533 – 5.859 | 4.646 – 6.561 | 73.5 | 7% / 4% | 41,315 | 44.5 | 35.6 – 58 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Griffin 2H Crossbow | 3.449 | 3.417 – 3.623 | 2.86 – 4.05 | 48.7 | 51% / 42% | 78,838 | 85 | 68.3 – 111 | 950 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Griffin 2H Crossbow | 5.634 | 5.549 – 5.865 | 4.631 – 6.523 | 58 | 69% / 42% | 44,128 | 47.6 | 38.2 – 61.8 | 941 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Griffin 2H Crossbow | 0.436 | 0.482 – 2.801 | 0.387 – 3.687 | 2.8 | 53% / 56% | 68,117 | 73.4 | 59.1 – 95.6 | 997 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Griffin 2H Crossbow | 3.664 | 3.63 – 3.849 | 3.037 – 4.302 | 47.6 | 44% / 5% | 62,958 | 67.8 | 54.5 – 88.7 | 952 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Griffin 2H Crossbow | 4.774 | 4.662 – 4.941 | 3.901 – 5.539 | 16.4 | 61% / 56% | 63,548 | 68.5 | 55.4 – 89.9 | 983 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Griffin 2H Crossbow | 2.426 | 2.404 – 2.546 | 2.004 – 2.836 | 24 | 32% / 67% | 107,622 | 116 | 93.5 – 151.8 | 976 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Griffin 2H Crossbow | 4.045 | 3.999 – 4.235 | 3.359 – 4.74 | 65 | 54% / 64% | 100,890 | 108.7 | 87.5 – 141.2 | 934 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Griffin 2H Crossbow | 1.276 | 1.331 – 1.474 | 1.1 – 3.741 | 17.6 | 42% / 52% | 75,629 | 81.5 | 64.9 – 106.3 | 982 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Griffin 2H Crossbow | 5.607 | 5.549 – 5.865 | 4.662 – 6.545 | 62.7 | 71% / 51% | 95,621 | 103.1 | 82.9 – 133.7 | 936 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Griffin 2H Crossbow | 0.223 | 0.246 – 2.737 | 0.198 – 3.615 | 1.3 | 51% / 53% | 113,789 | 122.6 | 98.6 – 159.5 | 999 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Griffin 2H Crossbow | 1.429 | 1.498 – 1.663 | 1.234 – 4.247 | 20.4 | 49% / 48% | 65,037 | 70.1 | 55.7 – 91.4 | 979 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Griffin 2H Crossbow | 3.368 | 3.693 – 4.238 | 3.025 – 5.469 | 48.6 | 67% / 63% | 89,534 | 96.5 | 76.1 – 124.8 | 950 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Griffin 2H Crossbow | 2.136 | 2.113 – 2.24 | 1.759 – 2.488 | 31.2 | 3% / 48% | 74,214 | 80 | 64.3 – 104.8 | 968 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Griffin 2H Crossbow | 3.155 | 3.121 – 3.288 | 2.587 – 3.678 | 27 | 39% / 55% | 92,281 | 99.5 | 80 – 130 | 972 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Griffin 2H Crossbow | 2.734 | 2.7 – 2.85 | 2.245 – 3.191 | 23.4 | 37% / 67% | 115,841 | 124.8 | 100.7 – 163.4 | 976 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Griffin 2H Crossbow | 2.884 | 2.85 – 3.006 | 2.364 – 3.364 | 24.7 | 44% / 78% | 169,932 | 183.1 | 147.5 – 239.6 | 975 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Griffin 2H Crossbow | 2.372 | 2.635 – 3.28 | 2.128 – 4.303 | 33.1 | 52% / 62% | 113,882 | 122.7 | 98 – 159.4 | 966 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Griffin 2H Crossbow | 1.544 | 1.606 – 1.763 | 1.328 – 3.442 | 13.2 | 38% / 56% | 30,735 | 33.1 | 26.7 – 43.2 | 986 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Griffin 2H Crossbow | 3.144 | 3.119 – 3.296 | 2.594 – 3.681 | 32.3 | 43% / 71% | 146,632 | 158 | 127 – 207.3 | 967 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Griffin 2H Crossbow | 2.003 | 1.976 – 2.088 | 1.643 – 2.335 | 21.5 | 29% / 5% | 119,273 | 128.6 | 103.8 – 168.4 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Griffin 2H Crossbow | 0.573 | 0.633 – 2.724 | 0.51 – 3.578 | 5.9 | 48% / 55% | 99,136 | 106.8 | 85.2 – 138.5 | 994 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Griffin 2H Crossbow | 1.813 | 1.789 – 1.891 | 1.482 – 2.114 | 16.6 | 27% / 56% | 118,435 | 127.6 | 103.3 – 167.6 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Griffin 2H Crossbow | 1.171 | 1.338 – 2.229 | 1.076 – 3.02 | 4.2 | 53% / 58% | 126,514 | 136.3 | 109.8 – 178.1 | 996 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Griffin 2H Crossbow | 1.444 | 1.492 – 1.642 | 1.241 – 2.613 | 6.8 | 33% / 64% | 118,085 | 127.3 | 102.6 – 166.4 | 993 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Griffin 2H Crossbow | 1.96 | 2.051 – 2.272 | 1.697 – 5.478 | 26.2 | 64% / 5% | 85,383 | 92 | 72.8 – 120.1 | 973 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Griffin 2H Crossbow | 4.226 | 4.178 – 4.412 | 3.48 – 4.904 | 38.8 | 53% / 57% | 123,562 | 133.2 | 106.9 – 174.5 | 960 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Griffin 2H Crossbow | 1.9 | 1.875 – 1.981 | 1.552 – 2.217 | 16.5 | 26% / 72% | 145,251 | 156.5 | 126.6 – 205.5 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Griffin 2H Crossbow | 5.182 | 5.116 – 5.395 | 4.248 – 6.007 | 43.5 | 73% / 7% | 163,538 | 176.2 | 141.5 – 230.7 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Griffin 2H Crossbow | 1.343 | 1.323 – 1.4 | 1.095 – 1.561 | 11.7 | 2% / 58% | 120,700 | 130.1 | 105.1 – 170.4 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Griffin 2H Crossbow | 4.461 | 4.402 – 4.638 | 3.66 – 5.172 | 37 | 57% / 58% | 105,992 | 114.2 | 91.7 – 149.8 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Griffin 2H Crossbow | 1.608 | 1.584 – 1.676 | 1.312 – 1.867 | 12.5 | 25% / 59% | 129,855 | 139.9 | 113.1 – 183.4 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Griffin 2H Crossbow | 2.04 | 2.007 – 2.125 | 1.666 – 2.367 | 15.4 | 31% / 55% | 129,984 | 140.1 | 113.3 – 184 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Griffin 2H Crossbow | 1.721 | 1.696 – 1.794 | 1.404 – 2 | 12.6 | 24% / 74% | 153,920 | 165.9 | 134.1 – 217.5 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Griffin 2H Crossbow | 1.93 | 1.903 – 2.011 | 1.575 – 2.243 | 12.7 | 31% / 56% | 135,590 | 146.1 | 118.1 – 191.6 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Griffin 2H Crossbow | 2.417 | 2.378 – 2.519 | 1.974 – 2.804 | 19.8 | 37% / 51% | 128,687 | 138.7 | 112.2 – 181.8 | 980 Jadestone Bolts | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Griffin 2H Crossbow | 2.174 | 2.138 – 2.263 | 1.775 – 2.522 | 14.3 | 31% / 72% | 161,505 | 174.1 | 140.7 – 228.4 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Griffin 2H Crossbow | 4.168 | 4.098 – 4.327 | 3.4 – 4.822 | 27.5 | 54% / 6% | 124,530 | 134.2 | 108 – 175.5 | 972 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Griffin 2H Crossbow | 1.624 | 1.603 – 1.699 | 1.331 – 1.9 | 12.9 | 23% / 67% | 146,399 | 157.8 | 127.5 – 206.9 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Griffin 2H Crossbow | 1.461 | 1.431 – 1.513 | 1.187 – 1.696 | 2.9 | 21% / 78% | 159,868 | 172.3 | 138.9 – 225.2 | 997 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Griffin 2H Crossbow | 2.938 | 2.897 – 3.057 | 2.398 – 3.412 | 22.5 | 38% / 57% | 120,393 | 129.8 | 104.7 – 169.9 | 977 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Griffin 2H Crossbow | 2.272 | 2.24 – 2.369 | 1.857 – 2.638 | 17.4 | 36% / 52% | 138,166 | 148.9 | 120.5 – 195.4 | 982 Jadestone Bolts | 0.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Griffin 2H Crossbow | 3.642 | 3.565 – 3.769 | 2.971 – 4.221 | 12.7 | 49% / 67% | 122,871 | 132.4 | 107 – 173.6 | 987 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Griffin 2H Crossbow | 2.62 | 2.583 – 2.732 | 2.141 – 3.042 | 19.2 | 42% / 52% | 139,366 | 150.2 | 121.6 – 197 | 980 Jadestone Bolts | 0.98 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Griffin 2H Crossbow | 2.06 | 2.032 – 2.148 | 1.684 – 2.397 | 17.9 | 29% / 73% | 213,524 | 230.1 | 186.2 – 302 | 982 Jadestone Bolts | 1.91 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Griffin 2H Crossbow | 0 | 0 – 1.822 | 0 – 2.39 | — | 36% / 67% |  |  | 115.1 – 191.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Griffin 2H Crossbow | 0.336 | 0.372 – 1.201 | 0.298 – 1.591 | 2.6 | 22% / 62% | 140,606 | 151.5 | 122 – 197.8 | 997 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Griffin 2H Crossbow | 1.567 | 1.537 – 1.628 | 1.274 – 1.819 | 4.8 | 22% / 75% | 149,858 | 161.5 | 130.3 – 211.3 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Powerful | Griffin 2H Crossbow | 2.409 | 2.376 – 2.512 | 1.968 – 2.802 | 19.9 | 31% / 63% | 99,739 | 107.5 | 87 – 140.9 | 980 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Griffin 2H Crossbow | 1.197 | 1.179 – 1.248 | 0.976 – 1.392 | 10.4 | 18% / 62% | 160,309 | 172.8 | 139.6 – 226.1 | 989 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Powerful | Griffin 2H Crossbow | 1.641 | 1.62 – 1.711 | 1.341 – 1.915 | 15.1 | 22% / 75% | 166,938 | 179.9 | 145.5 – 236.2 | 985 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Griffin 2H Crossbow | 1.278 | 1.261 – 1.333 | 1.042 – 1.491 | 10.5 | 18% / 72% | 190,481 | 205.3 | 165.9 – 268.7 | 989 Jadestone Bolts | 1.96 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Griffin 2H Crossbow | 1.411 | 1.391 – 1.472 | 1.151 – 1.641 | 11.9 | 22% / 63% | 145,348 | 156.7 | 126.6 – 205.2 | 988 Jadestone Bolts | 4.39 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Griffin 2H Crossbow | 1.862 | 1.833 – 1.942 | 1.522 – 2.163 | 16.5 | 29% / 58% | 135,136 | 145.6 | 117.8 – 191.2 | 983 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Griffin 2H Crossbow | 1.394 | 1.538 – 2.832 | 1.247 – 3.716 | 14.3 | 47% / 73% | 146,168 | 157.5 | 126.3 – 204.8 | 985 Jadestone Bolts | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Griffin 2H Crossbow | 1.761 | 1.941 – 3.705 | 1.577 – 4.864 | 17.7 | 57% / 59% | 109,777 | 118.3 | 93.9 – 153.6 | 982 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Griffin 2H Crossbow | 2.3 | 2.269 – 2.402 | 1.881 – 2.679 | 18.6 | 3% / 64% | 155,314 | 167.4 | 135.5 – 219.6 | 981 Jadestone Bolts | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Griffin 2H Crossbow | 1.368 | 1.341 – 1.42 | 1.113 – 1.587 | 6.9 | 22% / 62% | 131,925 | 142.2 | 114.8 – 185.9 | 993 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Griffin 2H Crossbow | 0.597 | 0.66 – 2.515 | 0.531 – 3.312 | 5.8 | 46% / 59% | 129,442 | 139.5 | 111.9 – 181.2 | 994 Jadestone Bolts | 0.73 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Griffin 2H Crossbow | 1.028 | 1.135 – 3.337 | 0.917 – 4.353 | 9.7 | 56% / 71% | 144,284 | 155.5 | 123.7 – 201.2 | 990 Jadestone Bolts | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Griffin 2H Crossbow | 1.288 | 1.421 – 3.636 | 1.151 – 4.742 | 11.2 | 56% / 6% | 91,242 | 98.3 | 78.3 – 127.5 | 989 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Griffin 2H Crossbow | 1.752 | 1.723 – 1.819 | 1.427 – 2.031 | 9.1 | 28% / 6% | 161,327 | 173.9 | 140.4 – 227.4 | 991 Jadestone Bolts | 1.29 | Drowned Abyss |
| Drowned One | 95 | Powerful | Griffin 2H Crossbow | 3.829 | 3.764 – 3.982 | 3.126 – 4.442 | 23.4 | 5% / 63% | 146,570 | 158 | 127.4 – 206.8 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Griffin 2H Crossbow | 1.223 | 1.203 – 1.273 | 0.995 – 1.419 | 7.3 | 17% / 73% | 147,855 | 159.3 | 128.6 – 208.3 | 992 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Griffin 2H Crossbow | 3.773 | 3.718 – 3.934 | 3.083 – 4.381 | 18.7 | 5% / 64% | 129,833 | 139.9 | 113.2 – 183.6 | 981 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Griffin 2H Crossbow | 1.895 | 1.854 – 1.961 | 1.538 – 2.197 | 1.3 | 25% / 7% | 87,776 | 94.6 | 76.2 – 123.5 | 999 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Griffin 2H Crossbow | 0.718 | 0.688 – 0.827 | 0.541 – 4.463 | 461.5 | 93% / 2% | 20 | 0 | 0 – 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Griffin 2H Crossbow | 0.715 | 0.684 – 0.822 | 0.54 – 4.976 | 459.6 | 93% / 2% | 17 | 0 | 0 – 0 | 532 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Griffin 2H Crossbow | 0.721 | 0.691 – 0.832 | 0.543 – 5.453 | 463.6 | 93% / 1% | 8 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Griffin 2H Crossbow | 1.352 | 1.295 – 1.54 | 1.026 – 4.616 | 434.6 | 92% / 3% | 67 | 0.1 | 0.1 – 0.1 | 557 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Griffin 2H Crossbow | 1.351 | 1.294 – 1.538 | 1.025 – 5.158 | 434.2 | 92% / 3% | 35 | 0 | 0 – 0.1 | 557 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Griffin 2H Crossbow | 1.633 | 1.569 – 1.845 | 1.249 – 4.734 | 419.9 | 92% / 3% | 83 | 0.1 | 0.1 – 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Griffin 2H Crossbow | 1.961 | 1.884 – 2.217 | 1.501 – 5.766 | 420.3 | 92% / 3% | 45 | 0.1 | 0 – 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Griffin 2H Crossbow | 1.602 | 1.542 – 1.821 | 1.233 – 4.581 | 412 | 89% / 5% | 250 | 0.3 | 0.2 – 0.4 | 580 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Griffin 2H Crossbow | 2.171 | 2.095 – 2.451 | 1.686 – 4.79 | 398.8 | 91% / 5% | 161 | 0.2 | 0.1 – 0.2 | 594 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Griffin 2H Crossbow | 1.899 | 1.83 – 2.155 | 1.467 – 5.134 | 407 | 88% / 7% | 319 | 0.3 | 0.3 – 0.5 | 585 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Griffin 2H Crossbow | 3.715 | 3.638 – 4.064 | 3.005 – 5.231 | 298.5 | 89% / 7% | 432 | 0.5 | 0.4 – 0.6 | 696 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Griffin 2H Crossbow | 2.364 | 2.298 – 2.662 | 1.832 – 4.779 | 379.9 | 87% / 6% | 328 | 0.3 | 0.3 – 0.5 | 613 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Griffin 2H Crossbow | 2.175 | 2.101 – 2.462 | 1.688 – 5.718 | 399.5 | 89% / 6% | 178 | 0.2 | 0.1 – 0.3 | 593 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Griffin 2H Crossbow | 3.678 | 3.575 – 4.126 | 2.87 – 6.01 | 363.8 | 88% / 7% | 442 | 0.5 | 0.4 – 0.7 | 629 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Griffin 2H Crossbow | 2.894 | 2.815 – 3.268 | 2.257 – 5.245 | 372.1 | 86% / 14% | 2,028 | 2.2 | 1.7 – 3 | 621 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Long-Range | Griffin 2H Crossbow | 3.375 | 3.295 – 3.776 | 2.73 – 5.37 | 309.9 | 79% / 12% | 3,093 | 3.3 | 2.6 – 4.5 | 684 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Griffin 2H Crossbow | 3.741 | 3.642 – 4.132 | 3.019 – 5.334 | 320.7 | 87% / 9% | 1,130 | 1.2 | 0.9 – 1.7 | 673 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Griffin 2H Crossbow | 2.674 | 2.588 – 3.007 | 2.131 – 4.773 | 343.9 | 82% / 11% | 2,326 | 2.5 | 1.9 – 3.4 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Griffin 2H Crossbow | 4.948 | 4.869 – 5.345 | 4.094 – 6.648 | 212.1 | 85% / 11% | 1,518 | 1.6 | 1.3 – 2.1 | 784 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Griffin 2H Crossbow | 3.723 | 3.65 – 4.049 | 3.039 – 5.225 | 251.9 | 7% / 16% | 5,510 | 5.9 | 4.6 – 7.8 | 743 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Griffin 2H Crossbow | 4.233 | 4.141 – 4.679 | 3.431 – 6.262 | 302.3 | 82% / 11% | 1,586 | 1.7 | 1.3 – 2.3 | 692 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Griffin 2H Crossbow | 3.635 | 3.523 – 4.075 | 2.922 – 5.945 | 333.8 | 82% / 11% | 1,869 | 2 | 1.5 – 2.8 | 660 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Griffin 2H Crossbow | 2.919 | 2.848 – 3.266 | 2.36 – 4.648 | 312.8 | 7% / 18% | 4,159 | 4.5 | 3.5 – 6.1 | 681 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Griffin 2H Crossbow | 4.289 | 4.216 – 4.663 | 3.523 – 5.992 | 239.7 | 79% / 23% | 10,047 | 10.8 | 8.4 – 14.2 | 756 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Griffin 2H Crossbow | 4.119 | 4.064 – 4.462 | 3.393 – 5.683 | 220.7 | 73% / 22% | 7,152 | 7.7 | 6.1 – 10.1 | 775 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Griffin 2H Crossbow | 3.574 | 3.471 – 4 | 2.878 – 5.764 | 328.2 | 8% / 14% | 2,874 | 3.1 | 2.4 – 4.3 | 666 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Griffin 2H Crossbow | 3.93 | 3.875 – 4.232 | 3.261 – 5.302 | 202.1 | 74% / 15% | 5,011 | 5.4 | 4.3 – 7.1 | 794 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Long-Range | Griffin 2H Crossbow | 3.384 | 3.724 – 4.19 | 3.041 – 5.578 | 174 | 85% / 23% | 4,707 | 5.1 | 3.8 – 6.4 | 823 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Griffin 2H Crossbow | 3.774 | 3.719 – 4.054 | 3.141 – 5.001 | 179.7 | 68% / 18% | 11,507 | 12.4 | 9.8 – 16.2 | 817 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Griffin 2H Crossbow | 3.511 | 3.474 – 3.79 | 2.92 – 4.872 | 196.3 | 69% / 16% | 6,911 | 7.5 | 5.9 – 9.7 | 800 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Griffin 2H Crossbow | 4.876 | 4.775 – 5.223 | 4.041 – 6.185 | 209 | 88% / 16% | 7,404 | 8 | 6.3 – 10.5 | 787 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Griffin 2H Crossbow | 1.304 | 1.382 – 1.676 | 1.141 – 5.711 | 55.9 | 77% / 17% | 5,878 | 6.3 | 4.5 – 8.2 | 943 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Griffin 2H Crossbow | 4.222 | 4.161 – 4.525 | 3.525 – 5.473 | 169.6 | 67% / 26% | 14,134 | 15.2 | 11.9 – 19.8 | 827 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Griffin 2H Crossbow | 3.451 | 3.406 – 3.689 | 2.875 – 4.431 | 147.9 | 59% / 19% | 11,752 | 12.7 | 10 – 16.4 | 849 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Griffin 2H Crossbow | 4.58 | 4.515 – 4.958 | 3.779 – 6.4 | 218.1 | 76% / 17% | 4,823 | 5.2 | 4.1 – 6.8 | 778 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Griffin 2H Crossbow | 3.797 | 3.757 – 4.095 | 3.157 – 5.279 | 187.8 | 66% / 25% | 9,504 | 10.2 | 8.1 – 13.4 | 809 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Griffin 2H Crossbow | 4.045 | 3.984 – 4.321 | 3.375 – 5.108 | 162.5 | 69% / 19% | 7,799 | 8.4 | 6.6 – 10.9 | 834 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Griffin 2H Crossbow | 4.016 | 3.959 – 4.306 | 3.357 – 5.215 | 172.1 | 64% / 27% | 11,237 | 12.1 | 9.5 – 15.8 | 824 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Griffin 2H Crossbow | 5.038 | 4.957 – 5.416 | 4.19 – 6.52 | 196.3 | 75% / 21% | 11,942 | 12.9 | 10.1 – 16.8 | 800 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Griffin 2H Crossbow | 3.669 | 3.633 – 3.847 | 3.055 – 4.314 | 57.5 | 52% / 37% | 21,397 | 23.1 | 18.5 – 30 | 941 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Griffin 2H Crossbow | 4.981 | 4.92 – 5.28 | 4.145 – 6.072 | 120.8 | 7% / 36% | 21,684 | 23.4 | 18.5 – 30.2 | 877 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Griffin 2H Crossbow | 3.565 | 3.516 – 3.818 | 2.973 – 4.594 | 163.7 | 62% / 19% | 11,260 | 12.1 | 9.5 – 15.8 | 833 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Griffin 2H Crossbow | 4.836 | 4.757 – 5.155 | 4.043 – 6.048 | 172.7 | 74% / 32% | 19,580 | 21.1 | 16.5 – 27.5 | 824 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Griffin 2H Crossbow | 1.187 | 1.259 – 1.565 | 1.035 – 4.35 | 61 | 63% / 28% | 21,149 | 22.8 | 16.8 – 29.4 | 938 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Griffin 2H Crossbow | 4.84 | 4.771 – 5.194 | 4.034 – 6.314 | 177.8 | 71% / 21% | 7,070 | 7.6 | 6 – 9.9 | 819 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Griffin 2H Crossbow | 2.528 | 2.861 – 3.888 | 2.288 – 5.186 | 90.3 | 75% / 19% | 7,626 | 8.2 | 6.2 – 10.5 | 908 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Griffin 2H Crossbow | 4.377 | 4.319 – 4.677 | 3.647 – 5.547 | 148.1 | 67% / 29% | 12,126 | 13.1 | 10.3 – 17 | 849 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Griffin 2H Crossbow | 3.843 | 3.795 – 4.078 | 3.193 – 4.711 | 130 | 61% / 19% | 12,287 | 13.2 | 10.5 – 17.1 | 868 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Griffin 2H Crossbow | 1.05 | 1.116 – 1.299 | 0.919 – 3.733 | 48.2 | 57% / 21% | 18,578 | 20 | 14.9 – 25.9 | 951 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Griffin 2H Crossbow | 3.51 | 3.476 – 3.729 | 2.914 – 4.362 | 107.4 | 5% / 37% | 26,163 | 28.2 | 22.3 – 36.4 | 890 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Griffin 2H Crossbow | 1.209 | 1.283 – 1.462 | 1.055 – 4.276 | 42 | 62% / 23% | 15,341 | 16.5 | 12.4 – 21.5 | 957 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Griffin 2H Crossbow | 3.509 | 3.466 – 3.725 | 2.925 – 4.307 | 125.3 | 56% / 21% | 13,283 | 14.3 | 11.3 – 18.5 | 872 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Griffin 2H Crossbow | 1.146 | 1.218 – 1.409 | 1.004 – 3.984 | 44.7 | 6% / 24% | 25,663 | 27.7 | 20.7 – 36 | 954 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Griffin 2H Crossbow | 4.298 | 4.236 – 4.516 | 3.546 – 5.127 | 85 | 63% / 27% | 19,552 | 21.1 | 16.8 – 27.4 | 913 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Griffin 2H Crossbow | 4.368 | 4.317 – 4.638 | 3.643 – 5.366 | 124.8 | 63% / 33% | 24,698 | 26.6 | 21.1 – 34.4 | 873 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Griffin 2H Crossbow | 2.063 | 2.054 – 2.216 | 1.712 – 2.778 | 94.7 | 32% / 34% | 34,457 | 37.1 | 29.4 – 47.9 | 903 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Griffin 2H Crossbow | 3.798 | 3.758 – 4.009 | 3.15 – 4.626 | 106.2 | 58% / 26% | 18,649 | 20.1 | 15.9 – 25.9 | 892 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Griffin 2H Crossbow | 0.91 | 0.907 – 0.973 | 0.756 – 1.113 | 29.3 | 13% / 23% | 23,028 | 24.8 | 20 – 32.5 | 970 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Griffin 2H Crossbow | 1.324 | 1.404 – 1.623 | 1.159 – 5.337 | 48.6 | 68% / 25% | 19,306 | 20.8 | 15.3 – 26.9 | 950 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Griffin 2H Crossbow | 3.811 | 3.74 – 4.142 | 3.118 – 5.412 | 245 | 68% / 29% | 20,900 | 22.5 | 17.6 – 29.6 | 750 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Griffin 2H Crossbow | 3.235 | 3.637 – 4.93 | 2.927 – 6.584 | 86.7 | 77% / 25% | 11,463 | 12.3 | 9.3 – 15.8 | 912 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Griffin 2H Crossbow | 3.269 | 3.226 – 3.461 | 2.7 – 3.946 | 89.4 | 49% / 24% | 23,132 | 24.9 | 19.8 – 32.3 | 909 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Griffin 2H Crossbow | 4.604 | 4.533 – 4.815 | 3.808 – 5.417 | 80 | 6% / 48% | 46,448 | 50.1 | 39.9 – 65.3 | 918 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Griffin 2H Crossbow | 5.261 | 5.194 – 5.586 | 4.371 – 6.46 | 132.6 | 7% / 27% | 13,638 | 14.7 | 11.6 – 19 | 865 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Griffin 2H Crossbow | 3.149 | 3.115 – 3.335 | 2.611 – 3.854 | 84.3 | 44% / 37% | 38,030 | 41 | 32.6 – 53.3 | 914 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Griffin 2H Crossbow | 0.893 | 0.946 – 1.068 | 0.775 – 3.548 | 29.4 | 49% / 25% | 25,552 | 27.5 | 20.9 – 36 | 970 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Griffin 2H Crossbow | 4.503 | 4.449 – 4.759 | 3.733 – 5.423 | 101.6 | 62% / 47% | 42,307 | 45.6 | 36.1 – 58.8 | 896 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Griffin 2H Crossbow | 1.752 | 1.954 – 3.504 | 1.584 – 4.549 | 43.3 | 61% / 29% | 34,813 | 37.5 | 28.8 – 48.3 | 956 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Griffin 2H Crossbow | 5.227 | 5.153 – 5.49 | 4.315 – 6.236 | 84 | 65% / 27% | 22,769 | 24.5 | 19.5 – 31.9 | 914 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Griffin 2H Crossbow | 3.829 | 3.769 – 4.001 | 3.166 – 4.505 | 80.7 | 56% / 34% | 27,491 | 29.6 | 23.6 – 38.6 | 918 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Griffin 2H Crossbow | 2.949 | 3.275 – 4.631 | 2.655 – 6.022 | 68.9 | 75% / 49% | 37,674 | 40.6 | 31 – 52.3 | 930 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Griffin 2H Crossbow | 2.291 | 2.557 – 3.458 | 2.064 – 4.552 | 58.9 | 63% / 28% | 28,899 | 31.1 | 24 – 40.2 | 940 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Griffin 2H Crossbow | 3.72 | 4.132 – 4.826 | 3.36 – 6.183 | 75.9 | 7% / 34% | 32,468 | 35 | 26.9 – 45 | 923 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Griffin 2H Crossbow | 1.089 | 1.142 – 1.264 | 0.941 – 3.276 | 22.9 | 43% / 29% | 37,451 | 40.4 | 31.9 – 52.6 | 977 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Griffin 2H Crossbow | 1.756 | 1.855 – 2.058 | 1.523 – 5.791 | 37 | 67% / 31% | 31,888 | 34.4 | 26.2 – 44.7 | 962 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Griffin 2H Crossbow | 1.119 | 1.176 – 1.308 | 0.969 – 3.577 | 23.6 | 43% / 45% | 45,759 | 49.3 | 38.9 – 64.3 | 976 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Griffin 2H Crossbow | 5.138 | 5.077 – 5.429 | 4.266 – 6.195 | 110.1 | 66% / 32% | 27,562 | 29.7 | 23.4 – 38.3 | 888 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Griffin 2H Crossbow | 2.372 | 2.347 – 2.488 | 1.956 – 2.767 | 27.7 | 37% / 43% | 45,019 | 48.5 | 39 – 63.5 | 972 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Griffin 2H Crossbow | 2.582 | 2.563 – 2.721 | 2.141 – 3.06 | 48.8 | 37% / 38% | 54,199 | 58.4 | 46.9 – 76.3 | 950 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Griffin 2H Crossbow | 1.54 | 1.623 – 1.806 | 1.337 – 5.213 | 30.9 | 6% / 32% | 34,450 | 37.1 | 28.5 – 48.4 | 968 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Griffin 2H Crossbow | 2.573 | 2.556 – 2.728 | 2.14 – 3.078 | 55.1 | 38% / 3% | 39,300 | 42.4 | 34 – 55.2 | 944 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Griffin 2H Crossbow | 3.775 | 3.738 – 3.955 | 3.142 – 4.439 | 57.1 | 49% / 59% | 74,680 | 80.5 | 64.7 – 104.7 | 942 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Griffin 2H Crossbow | 2.414 | 2.401 – 2.553 | 1.999 – 2.874 | 44.3 | 31% / 55% | 72,480 | 78.1 | 62.7 – 102.2 | 955 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Griffin 2H Crossbow | 2.064 | 2.265 – 4.274 | 1.849 – 5.525 | 38.5 | 67% / 6% | 76,448 | 82.4 | 63.3 – 106.1 | 961 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Griffin 2H Crossbow | 2.398 | 2.387 – 2.541 | 1.986 – 2.863 | 41.7 | 31% / 56% | 70,904 | 76.4 | 61.4 – 100 | 958 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Griffin 2H Crossbow | 4.069 | 4.019 – 4.282 | 3.373 – 4.803 | 71.7 | 54% / 54% | 70,530 | 76 | 60.9 – 99 | 927 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Griffin 2H Crossbow | 1.821 | 1.809 – 1.917 | 1.509 – 2.154 | 29.6 | 26% / 37% | 50,782 | 54.7 | 44 – 71.7 | 970 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Griffin 2H Crossbow | 4.431 | 4.374 – 4.641 | 3.673 – 5.215 | 71.2 | 54% / 37% | 33,606 | 36.2 | 29 – 47.2 | 927 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Griffin 2H Crossbow | 1.817 | 1.8 – 1.907 | 1.499 – 2.122 | 27.2 | 26% / 39% | 64,692 | 69.7 | 56.1 – 91.1 | 972 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Long-Range | Griffin 2H Crossbow | 1.204 | 1.188 – 1.261 | 0.987 – 1.409 | 12.7 | 17% / 35% | 54,315 | 58.5 | 47.3 – 76.7 | 987 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Griffin 2H Crossbow | 1.242 | 1.365 – 3.687 | 1.112 – 4.762 | 20.5 | 64% / 45% | 60,500 | 65.2 | 50.6 – 83.9 | 979 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Griffin 2H Crossbow | 2.354 | 2.335 – 2.477 | 1.949 – 2.759 | 36.5 | 34% / 34% | 48,408 | 52.2 | 41.9 – 68.4 | 963 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Griffin 2H Crossbow | 4.173 | 4.133 – 4.418 | 3.474 – 4.964 | 61 | 52% / 38% | 38,907 | 41.9 | 33.7 – 54.4 | 938 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Griffin 2H Crossbow | 3.425 | 3.393 – 3.598 | 2.838 – 3.998 | 47.4 | 5% / 41% | 60,768 | 65.5 | 52.6 – 85.7 | 952 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Griffin 2H Crossbow | 4.182 | 4.141 – 4.383 | 3.477 – 4.916 | 54.9 | 51% / 39% | 40,925 | 44.1 | 35.5 – 57.5 | 944 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Griffin 2H Crossbow | 1.785 | 1.77 – 1.873 | 1.475 – 2.087 | 25.2 | 26% / 41% | 78,450 | 84.5 | 68.1 – 110.6 | 974 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Griffin 2H Crossbow | 4.132 | 4.081 – 4.305 | 3.394 – 4.796 | 42.5 | 5% / 4% | 43,547 | 46.9 | 37.7 – 61.4 | 957 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Griffin 2H Crossbow | 0.486 | 0.538 – 3.122 | 0.432 – 4.103 | 3.1 | 59% / 54% | 66,641 | 71.8 | 57.8 – 93.4 | 997 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Griffin 2H Crossbow | 4.047 | 4.008 – 4.248 | 3.361 – 4.748 | 52.5 | 49% / 48% | 60,895 | 65.6 | 52.7 – 85.6 | 946 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Griffin 2H Crossbow | 2.819 | 2.762 – 2.92 | 2.297 – 3.266 | 9.7 | 36% / 55% | 62,664 | 67.5 | 54.5 – 88.3 | 990 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Griffin 2H Crossbow | 2.888 | 2.86 – 3.031 | 2.382 – 3.376 | 28.6 | 38% / 66% | 105,791 | 114 | 91.7 – 149.2 | 971 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Griffin 2H Crossbow | 4.33 | 4.273 – 4.534 | 3.589 – 5.073 | 69.6 | 58% / 63% | 98,904 | 106.6 | 85.5 – 138.7 | 929 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Griffin 2H Crossbow | 1.414 | 1.475 – 1.633 | 1.22 – 4.14 | 19.6 | 46% / 5% | 73,579 | 79.3 | 63 – 103.4 | 980 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Griffin 2H Crossbow | 4.353 | 4.312 – 4.571 | 3.609 – 5.095 | 48.7 | 54% / 5% | 94,556 | 101.9 | 81.9 – 133.1 | 950 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Griffin 2H Crossbow | 0.251 | 0.277 – 3.077 | 0.223 – 4.056 | 1.5 | 57% / 52% | 111,104 | 119.7 | 96.3 – 155.7 | 998 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Griffin 2H Crossbow | 1.548 | 1.624 – 1.798 | 1.338 – 4.581 | 22.1 | 53% / 47% | 63,050 | 68 | 53.9 – 88.6 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Griffin 2H Crossbow | 2.527 | 2.773 – 3.171 | 2.27 – 4.134 | 36.5 | 49% / 62% | 89,304 | 96.2 | 76.7 – 124.9 | 963 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Griffin 2H Crossbow | 2.177 | 2.155 – 2.283 | 1.793 – 2.536 | 31.8 | 31% / 46% | 71,987 | 77.6 | 62.4 – 101.7 | 968 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Griffin 2H Crossbow | 3.487 | 3.442 – 3.632 | 2.861 – 4.062 | 29.9 | 43% / 53% | 89,962 | 97 | 78 – 127 | 970 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Griffin 2H Crossbow | 1.617 | 1.596 – 1.687 | 1.325 – 1.888 | 13.9 | 22% / 66% | 115,548 | 124.5 | 100.7 – 163.4 | 986 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Griffin 2H Crossbow | 1.458 | 1.439 – 1.52 | 1.191 – 1.701 | 12.5 | 22% / 78% | 171,011 | 184.3 | 148.9 – 241.6 | 987 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Griffin 2H Crossbow | 2.56 | 2.839 – 3.538 | 2.299 – 4.639 | 35.8 | 56% / 61% | 111,763 | 120.5 | 96 – 156.2 | 964 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Griffin 2H Crossbow | 1.713 | 1.784 – 1.957 | 1.475 – 3.815 | 14.7 | 42% / 54% | 30,037 | 32.4 | 26.1 – 42.3 | 985 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Griffin 2H Crossbow | 5.218 | 5.168 – 5.473 | 4.336 – 6.071 | 53.7 | 73% / 7% | 141,850 | 152.9 | 122.9 – 199.3 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Griffin 2H Crossbow | 2.042 | 2.016 – 2.129 | 1.675 – 2.381 | 21.9 | 3% / 48% | 115,966 | 125 | 100.9 – 163.7 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Griffin 2H Crossbow | 0.653 | 0.721 – 3.097 | 0.581 – 4.037 | 6.7 | 55% / 54% | 96,932 | 104.5 | 82.8 – 135.1 | 993 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Griffin 2H Crossbow | 2.166 | 2.137 – 2.26 | 1.769 – 2.521 | 19.9 | 32% / 55% | 115,568 | 124.5 | 100.8 – 163.3 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Griffin 2H Crossbow | 0.659 | 0.754 – 1.258 | 0.606 – 1.707 | 2.4 | 3% / 57% | 124,355 | 134 | 107.8 – 175 | 998 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Griffin 2H Crossbow | 1.609 | 1.661 – 1.83 | 1.383 – 2.91 | 7.5 | 36% / 63% | 116,240 | 125.3 | 101.1 – 163.8 | 992 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Griffin 2H Crossbow | 1.276 | 1.334 – 1.481 | 1.1 – 3.622 | 17.1 | 42% / 49% | 83,897 | 90.4 | 72.2 – 117.9 | 983 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Griffin 2H Crossbow | 4.481 | 4.429 – 4.675 | 3.684 – 5.199 | 41.1 | 56% / 56% | 120,800 | 130.2 | 104.5 – 170.4 | 958 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | Griffin 2H Crossbow | 2.273 | 2.242 – 2.371 | 1.857 – 2.645 | 19.7 | 31% / 72% | 143,413 | 154.6 | 125.1 – 202.7 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Griffin 2H Crossbow | 2.2 | 2.171 – 2.298 | 1.798 – 2.563 | 18.5 | 3% / 69% | 166,085 | 179 | 144.9 – 234.8 | 981 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Long-Range | Griffin 2H Crossbow | 1.373 | 1.353 – 1.432 | 1.12 – 1.597 | 11.9 | 21% / 57% | 118,346 | 127.5 | 103.1 – 167.1 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Griffin 2H Crossbow | 2.546 | 2.511 – 2.653 | 2.079 – 2.958 | 21.1 | 32% / 57% | 105,685 | 113.9 | 92 – 149.2 | 978 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Griffin 2H Crossbow | 1.928 | 1.901 – 2.01 | 1.575 – 2.238 | 15 | 3% / 58% | 127,119 | 137 | 110.8 – 179.9 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Griffin 2H Crossbow | 1.096 | 1.079 – 1.143 | 0.892 – 1.271 | 8.3 | 17% / 54% | 128,105 | 138.1 | 111.5 – 180.5 | 992 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Griffin 2H Crossbow | 2.062 | 2.034 – 2.15 | 1.684 – 2.397 | 15.2 | 29% / 73% | 152,198 | 164 | 132.7 – 215.4 | 985 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Griffin 2H Crossbow | 1.035 | 1.02 – 1.08 | 0.842 – 1.204 | 6.8 | 16% / 55% | 133,587 | 144 | 116.2 – 188.3 | 993 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Griffin 2H Crossbow | 1.319 | 1.298 – 1.374 | 1.075 – 1.53 | 10.8 | 2% / 49% | 126,494 | 136.3 | 110.2 – 178.5 | 989 Jadestone Bolts | 0.05 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Griffin 2H Crossbow | 1.274 | 1.253 – 1.323 | 1.037 – 1.478 | 8.4 | 18% / 71% | 160,943 | 173.5 | 140.1 – 226.7 | 991 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Griffin 2H Crossbow | 2.316 | 2.278 – 2.412 | 1.891 – 2.687 | 15.3 | 3% / 59% | 123,952 | 133.6 | 108 – 175.4 | 984 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Griffin 2H Crossbow | 1.841 | 1.817 – 1.926 | 1.511 – 2.151 | 14.6 | 26% / 66% | 144,325 | 155.6 | 125.8 – 204.2 | 985 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Griffin 2H Crossbow | 1.761 | 1.725 – 1.823 | 1.431 – 2.043 | 3.4 | 26% / 77% | 158,739 | 171.1 | 138 – 223.7 | 996 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Griffin 2H Crossbow | 3.248 | 3.202 – 3.374 | 2.651 – 3.768 | 24.9 | 42% / 56% | 117,728 | 126.9 | 102.2 – 166 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Griffin 2H Crossbow | 1.235 | 1.216 – 1.288 | 1.006 – 1.436 | 9.4 | 19% / 51% | 135,869 | 146.4 | 118.3 – 191.5 | 990 Jadestone Bolts | 0.68 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Griffin 2H Crossbow | 1.941 | 1.903 – 2.01 | 1.579 – 2.251 | 6.8 | 26% / 66% | 122,048 | 131.5 | 106.2 – 172 | 993 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Griffin 2H Crossbow | 1.331 | 1.311 – 1.387 | 1.084 – 1.544 | 9.8 | 21% / 51% | 137,279 | 147.9 | 119.5 – 193.6 | 990 Jadestone Bolts | 0.96 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Griffin 2H Crossbow | 1.209 | 1.191 – 1.261 | 0.986 – 1.406 | 10.5 | 17% / 72% | 213,245 | 229.8 | 185.7 – 300.8 | 989 Jadestone Bolts | 1.91 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Griffin 2H Crossbow | 0 | 0 – 2.16 | 0 – 2.832 | — | 42% / 66% |  |  | 113.6 – 188.7 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Griffin 2H Crossbow | 0.404 | 0.447 – 1.441 | 0.358 – 1.906 | 3.1 | 27% / 61% | 138,288 | 149 | 120 – 194.5 | 997 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Griffin 2H Crossbow | 1.882 | 1.846 – 1.956 | 1.531 – 2.184 | 5.8 | 26% / 75% | 148,556 | 160.1 | 129.2 – 209.4 | 994 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Griffin 2H Crossbow | 2.686 | 2.649 – 2.796 | 2.193 – 3.12 | 22.1 | 34% / 62% | 97,976 | 105.6 | 85.2 – 138.3 | 977 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Long-Range | Griffin 2H Crossbow | 1.224 | 1.206 – 1.276 | 0.997 – 1.423 | 10.6 | 19% / 61% | 157,669 | 169.9 | 137.3 – 222.4 | 989 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Griffin 2H Crossbow | 1.967 | 1.941 – 2.053 | 1.608 – 2.292 | 18.1 | 27% / 75% | 165,113 | 177.9 | 144 – 233.5 | 982 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Griffin 2H Crossbow | 1.456 | 1.437 – 1.518 | 1.187 – 1.698 | 12 | 2% / 72% | 188,417 | 203.1 | 164.1 – 266.1 | 988 Jadestone Bolts | 1.94 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Griffin 2H Crossbow | 1.695 | 1.672 – 1.767 | 1.383 – 1.97 | 14.3 | 26% / 62% | 142,762 | 153.9 | 124.4 – 201.9 | 985 Jadestone Bolts | 4.32 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Griffin 2H Crossbow | 0.998 | 0.984 – 1.041 | 0.813 – 1.159 | 8.8 | 15% / 57% | 133,650 | 144 | 116.3 – 188.3 | 991 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Griffin 2H Crossbow | 1.592 | 1.755 – 3.233 | 1.425 – 4.229 | 16.4 | 54% / 72% | 144,541 | 155.8 | 124.3 – 202.4 | 983 Jadestone Bolts | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Griffin 2H Crossbow | 1.845 | 2.034 – 3.881 | 1.652 – 5.091 | 18.5 | 6% / 58% | 107,691 | 116.1 | 91.9 – 150.7 | 981 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Griffin 2H Crossbow | 2.566 | 2.531 – 2.675 | 2.1 – 2.987 | 20.8 | 33% / 63% | 152,712 | 164.6 | 133.1 – 215.7 | 979 Jadestone Bolts | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Griffin 2H Crossbow | 1.644 | 1.612 – 1.706 | 1.339 – 1.906 | 8.3 | 26% / 61% | 129,671 | 139.8 | 112.8 – 182.7 | 992 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Griffin 2H Crossbow | 0.685 | 0.756 – 2.88 | 0.61 – 3.784 | 6.6 | 53% / 58% | 126,992 | 136.9 | 109.2 – 177.3 | 993 Jadestone Bolts | 0.72 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Griffin 2H Crossbow | 0.656 | 0.724 – 2.136 | 0.584 – 2.812 | 6.2 | 36% / 7% | 143,328 | 154.5 | 124.5 – 201.4 | 994 Jadestone Bolts | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Griffin 2H Crossbow | 1.352 | 1.491 – 3.812 | 1.208 – 4.959 | 11.8 | 59% / 59% | 89,606 | 96.6 | 76.7 – 125 | 988 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Griffin 2H Crossbow | 0.936 | 0.92 – 0.975 | 0.761 – 1.087 | 4.9 | 15% / 59% | 159,147 | 171.5 | 138.4 – 224.4 | 995 Jadestone Bolts | 1.27 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Griffin 2H Crossbow | 2.08 | 2.045 – 2.165 | 1.697 – 2.411 | 12.7 | 27% / 62% | 145,998 | 157.3 | 127.2 – 206.3 | 987 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Griffin 2H Crossbow | 1.394 | 1.372 – 1.452 | 1.135 – 1.617 | 8.3 | 2% / 72% | 146,377 | 157.8 | 127.4 – 206.2 | 992 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Griffin 2H Crossbow | 2.04 | 2.008 – 2.125 | 1.662 – 2.366 | 10.1 | 27% / 63% | 129,088 | 139.1 | 112.4 – 182.1 | 990 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Griffin 2H Crossbow | 2.127 | 2.081 – 2.2 | 1.726 – 2.466 | 1.4 | 28% / 7% | 86,843 | 93.6 | 75.5 – 122.2 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |

### Mốc 99

480 dòng (quái × stance cho Ranged XP).

| Quái | Lv | Stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Accurate | Black Dragon Bow | 1.097 | 1.053 – 1.278 | 0.814 – 5.764 | 493.6 | 94% / 2% | 17 | 0 | 0 – 0 | 596 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Black Dragon Bow | 1.121 | 1.078 – 1.31 | 0.827 – 6.257 | 504.4 | 93% / 2% | 14 | 0 | 0 – 0 | 583 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Accurate | Black Dragon Bow | 1.114 | 1.071 – 1.301 | 0.823 – 6.915 | 501.2 | 93% / 1% | 6 | 0 | 0 – 0 | 587 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Black Dragon Bow | 2.079 | 1.994 – 2.401 | 1.562 – 5.998 | 467.6 | 93% / 2% | 57 | 0 | 0 – 0.1 | 628 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Black Dragon Bow | 2.105 | 2.023 – 2.438 | 1.577 – 6.595 | 473.6 | 93% / 3% | 30 | 0 | 0 – 0 | 621 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Black Dragon Bow | 2.507 | 2.395 – 2.866 | 1.897 – 6.154 | 451.2 | 93% / 3% | 72 | 0.1 | 0 – 0.1 | 648 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Black Dragon Bow | 3.061 | 2.93 – 3.517 | 2.311 – 7.365 | 459.1 | 92% / 3% | 38 | 0 | 0 – 0 | 638 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Accurate | Black Dragon Bow | 2.499 | 2.399 – 2.867 | 1.892 – 5.936 | 449.8 | 9% / 4% | 212 | 0.1 | 0.1 – 0.2 | 650 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Black Dragon Bow | 3.362 | 3.222 – 3.826 | 2.553 – 6.26 | 432.3 | 92% / 4% | 139 | 0.1 | 0.1 – 0.1 | 671 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Black Dragon Bow | 2.97 | 2.844 – 3.399 | 2.254 – 6.638 | 445.5 | 9% / 6% | 267 | 0.2 | 0.1 – 0.2 | 655 Spectre Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Black Dragon Bow | 5.342 | 5.196 – 5.831 | 4.327 – 7.292 | 300.5 | 9% / 7% | 395 | 0.2 | 0.2 – 0.3 | 832 Spectre Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Accurate | Black Dragon Bow | 3.572 | 3.448 – 4.046 | 2.768 – 6.369 | 401.8 | 89% / 5% | 285 | 0.2 | 0.1 – 0.3 | 708 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Accurate | Black Dragon Bow | 3.383 | 3.24 – 3.853 | 2.577 – 7.435 | 435 | 9% / 5% | 151 | 0.1 | 0.1 – 0.1 | 668 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Accurate | Black Dragon Bow | 5.367 | 5.218 – 6.017 | 4.155 – 8.167 | 371.6 | 89% / 6% | 363 | 0.2 | 0.2 – 0.3 | 746 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Accurate | Black Dragon Bow | 4.235 | 4.125 – 4.791 | 3.283 – 7.078 | 381.2 | 86% / 12% | 1,724 | 1.1 | 0.8 – 1.5 | 734 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Accurate | Black Dragon Bow | 5.149 | 4.996 – 5.71 | 4.145 – 7.53 | 331 | 82% / 11% | 2,546 | 1.6 | 1.2 – 2.2 | 795 Spectre Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Black Dragon Bow | 5.388 | 5.241 – 5.903 | 4.321 – 7.388 | 323.3 | 9% / 8% | 988 | 0.6 | 0.5 – 0.9 | 805 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Black Dragon Bow | 4.155 | 4.044 – 4.696 | 3.236 – 6.529 | 373.9 | 86% / 1% | 1,948 | 1.2 | 0.9 – 1.7 | 743 Spectre Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Accurate | Black Dragon Bow | 7.352 | 7.213 – 7.887 | 6.056 – 9.235 | 220.6 | 86% / 1% | 1,264 | 0.8 | 0.6 – 1.1 | 930 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Accurate | Black Dragon Bow | 5.62 | 5.503 – 6.129 | 4.562 – 7.656 | 266.2 | 77% / 15% | 4,686 | 3 | 2.3 – 4 | 874 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Accurate | Black Dragon Bow | 6.318 | 6.159 – 6.975 | 5.105 – 8.725 | 315.9 | 85% / 1% | 1,318 | 0.8 | 0.7 – 1.2 | 814 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Accurate | Black Dragon Bow | 5.458 | 5.288 – 6.101 | 4.322 – 8.244 | 350.9 | 85% / 1% | 1,544 | 1 | 0.8 – 1.4 | 771 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Accurate | Black Dragon Bow | 4.424 | 4.291 – 4.956 | 3.561 – 6.86 | 331.8 | 76% / 16% | 3,518 | 2.3 | 1.7 – 3.1 | 794 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Accurate | Black Dragon Bow | 6.106 | 5.998 – 6.608 | 5.019 – 8.202 | 238.9 | 79% / 21% | 8,747 | 5.6 | 4.4 – 7.4 | 908 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Black Dragon Bow | 6.158 | 6.058 – 6.658 | 5.062 – 8.115 | 230.9 | 78% / 2% | 6,097 | 3.9 | 3.1 – 5.2 | 918 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Accurate | Black Dragon Bow | 5.416 | 5.245 – 6.046 | 4.299 – 8.041 | 348.1 | 84% / 13% | 2,387 | 1.5 | 1.2 – 2.1 | 774 Spectre Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Black Dragon Bow | 6.229 | 6.108 – 6.694 | 5.131 – 7.784 | 224.2 | 82% / 14% | 4,288 | 2.8 | 2.2 – 3.6 | 926 Spectre Arrows | 0 | Murkwoods |
| Treant | 36 | Accurate | Black Dragon Bow | 4.102 | 4.679 – 5.884 | 3.684 – 7.992 | 147.7 | 85% / 21% | 4,235 | 2.7 | 2 – 3.4 | 1,019 Spectre Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Black Dragon Bow | 6.077 | 5.957 – 6.516 | 5.042 – 7.621 | 202.6 | 78% / 16% | 9,844 | 6.3 | 5 – 8.3 | 952 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Accurate | Black Dragon Bow | 5.522 | 5.432 – 5.934 | 4.561 – 7.031 | 216.1 | 74% / 15% | 5,938 | 3.8 | 3 – 5 | 936 Spectre Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Accurate | Black Dragon Bow | 7.05 | 6.878 – 7.496 | 5.835 – 8.555 | 211.5 | 89% / 14% | 6,507 | 4.2 | 3.3 – 5.5 | 941 Spectre Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Accurate | Black Dragon Bow | 2.251 | 2.374 – 2.781 | 1.955 – 8.315 | 67.5 | 81% / 15% | 4,992 | 3.2 | 2.3 – 4.1 | 1,117 Spectre Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Accurate | Black Dragon Bow | 6.598 | 6.473 – 7.058 | 5.486 – 8.177 | 185.6 | 74% / 23% | 12,114 | 7.8 | 6.1 – 10.2 | 973 Spectre Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Accurate | Black Dragon Bow | 5.428 | 5.335 – 5.792 | 4.528 – 6.835 | 162.8 | 67% / 17% | 10,146 | 6.5 | 5.1 – 8.5 | 1,001 Spectre Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Accurate | Black Dragon Bow | 7.129 | 7.003 – 7.691 | 5.865 – 9.117 | 237.6 | 81% / 15% | 4,044 | 2.6 | 2 – 3.4 | 909 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Accurate | Black Dragon Bow | 6.17 | 6.071 – 6.622 | 5.101 – 7.85 | 213.6 | 74% / 23% | 8,035 | 5.2 | 4.1 – 6.8 | 939 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Black Dragon Bow | 6.395 | 6.28 – 6.801 | 5.323 – 7.868 | 179.9 | 78% / 17% | 6,730 | 4.3 | 3.4 – 5.6 | 980 Spectre Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Accurate | Black Dragon Bow | 6.249 | 6.135 – 6.703 | 5.195 – 7.91 | 187.5 | 72% / 24% | 9,647 | 6.2 | 4.9 – 8.1 | 971 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Accurate | Black Dragon Bow | 7.407 | 7.259 – 7.942 | 6.146 – 9.242 | 202 | 78% / 19% | 10,212 | 6.6 | 5.2 – 8.6 | 953 Spectre Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Accurate | Black Dragon Bow | 6.298 | 6.213 – 6.575 | 5.221 – 7.322 | 69.1 | 64% / 34% | 18,426 | 11.8 | 9.5 – 15.4 | 1,115 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Accurate | Black Dragon Bow | 7.09 | 6.976 – 7.453 | 5.856 – 8.47 | 120.4 | 7% / 32% | 18,952 | 12.2 | 9.6 – 15.8 | 1,053 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Accurate | Black Dragon Bow | 5.601 | 5.5 – 5.99 | 4.662 – 6.957 | 180 | 69% / 17% | 9,713 | 6.2 | 4.9 – 8.1 | 980 Spectre Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Accurate | Black Dragon Bow | 6.78 | 6.677 – 7.197 | 5.66 – 8.361 | 169.5 | 74% / 29% | 17,180 | 11.1 | 8.6 – 14.4 | 993 Spectre Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Accurate | Black Dragon Bow | 2.16 | 2.265 – 2.682 | 1.871 – 6.756 | 77.8 | 72% / 26% | 18,154 | 11.7 | 8.5 – 14.9 | 1,105 Spectre Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Accurate | Black Dragon Bow | 7.429 | 7.28 – 7.955 | 6.182 – 9.283 | 191 | 78% / 19% | 5,995 | 3.9 | 3 – 5 | 966 Spectre Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Accurate | Black Dragon Bow | 3.201 | 3.513 – 5.734 | 2.882 – 7.639 | 80 | 79% / 17% | 6,808 | 4.4 | 3.2 – 5.6 | 1,102 Spectre Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Black Dragon Bow | 6.735 | 6.612 – 7.155 | 5.63 – 8.239 | 159.5 | 73% / 26% | 10,312 | 6.6 | 5.2 – 8.6 | 1,005 Spectre Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Accurate | Black Dragon Bow | 5.909 | 5.814 – 6.275 | 4.911 – 7.168 | 140 | 68% / 17% | 10,722 | 6.9 | 5.5 – 8.9 | 1,029 Spectre Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Accurate | Black Dragon Bow | 1.939 | 2.048 – 2.363 | 1.687 – 5.952 | 62.3 | 66% / 19% | 16,117 | 10.4 | 7.7 – 13.4 | 1,124 Spectre Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Accurate | Black Dragon Bow | 6.079 | 6.003 – 6.452 | 5.051 – 7.396 | 130.3 | 62% / 34% | 22,339 | 14.4 | 11.4 – 18.6 | 1,041 Spectre Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Black Dragon Bow | 2.316 | 2.442 – 2.748 | 2.02 – 7.001 | 56.3 | 74% / 21% | 13,351 | 8.6 | 6.4 – 11.1 | 1,131 Spectre Arrows | 0 | Misty Thicket |
| Wolf | 50 | Accurate | Black Dragon Bow | 5.533 | 5.455 – 5.882 | 4.599 – 6.776 | 138.3 | 65% / 19% | 11,538 | 7.4 | 5.9 – 9.6 | 1,031 Spectre Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Accurate | Black Dragon Bow | 2.229 | 2.354 – 2.687 | 1.941 – 6.691 | 60.8 | 73% / 22% | 22,280 | 14.3 | 10.6 – 18.5 | 1,126 Spectre Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Black Dragon Bow | 7.004 | 6.875 – 7.33 | 5.778 – 8.289 | 97 | 75% / 25% | 17,238 | 11.1 | 8.8 – 14.3 | 1,081 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Black Dragon Bow | 6.772 | 6.674 – 7.178 | 5.62 – 8.195 | 135.4 | 69% / 3% | 21,211 | 13.6 | 10.8 – 17.7 | 1,034 Spectre Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Accurate | Black Dragon Bow | 4.094 | 4.045 – 4.364 | 3.402 – 5.18 | 131.6 | 44% / 31% | 28,961 | 18.6 | 14.7 – 24.1 | 1,039 Spectre Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Black Dragon Bow | 6.35 | 6.265 – 6.74 | 5.274 – 7.669 | 124.2 | 72% / 24% | 16,131 | 10.4 | 8.2 – 13.4 | 1,048 Spectre Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Accurate | Black Dragon Bow | 1.598 | 1.593 – 1.699 | 1.33 – 1.93 | 36 | 16% / 21% | 20,209 | 13 | 10.4 – 17.1 | 1,156 Spectre Arrows | 0 | Sea Cliffside |
| Culfish | 54 | Accurate | Black Dragon Bow | 2.362 | 2.497 – 2.865 | 2.057 – 8.135 | 60.7 | 75% / 22% | 16,527 | 10.6 | 7.8 – 13.7 | 1,126 Spectre Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Accurate | Black Dragon Bow | 5.628 | 5.516 – 6.126 | 4.592 – 7.831 | 253.3 | 72% / 26% | 17,896 | 11.5 | 9 – 15.2 | 890 Spectre Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Accurate | Black Dragon Bow | 3.947 | 4.412 – 7.263 | 3.564 – 9.545 | 74 | 81% / 22% | 10,083 | 6.5 | 4.8 – 8.3 | 1,110 Spectre Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Accurate | Black Dragon Bow | 5.461 | 5.372 – 5.739 | 4.526 – 6.526 | 104.6 | 59% / 22% | 20,052 | 12.9 | 10.2 – 16.6 | 1,072 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Accurate | Black Dragon Bow | 6.364 | 6.274 – 6.658 | 5.269 – 7.479 | 77.4 | 6% / 44% | 40,888 | 26.3 | 21 – 34.3 | 1,105 Spectre Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Accurate | Black Dragon Bow | 7.905 | 7.748 – 8.354 | 6.555 – 9.46 | 139.5 | 74% / 25% | 11,723 | 7.5 | 6 – 9.8 | 1,029 Spectre Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Black Dragon Bow | 5.511 | 5.425 – 5.815 | 4.57 – 6.613 | 103.3 | 55% / 34% | 32,412 | 20.8 | 16.5 – 26.9 | 1,074 Spectre Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Accurate | Black Dragon Bow | 1.691 | 1.791 – 1.997 | 1.474 – 5.691 | 39 | 58% / 23% | 22,372 | 14.4 | 10.9 – 18.7 | 1,152 Spectre Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Accurate | Black Dragon Bow | 6.321 | 6.224 – 6.627 | 5.223 – 7.513 | 99.8 | 62% / 42% | 37,236 | 23.9 | 19 – 30.9 | 1,078 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Accurate | Black Dragon Bow | 2.052 | 2.251 – 5.42 | 1.838 – 6.991 | 35.5 | 68% / 26% | 31,056 | 20 | 15.2 – 25.6 | 1,157 Spectre Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Accurate | Black Dragon Bow | 8.215 | 8.072 – 8.583 | 6.762 – 9.639 | 92.4 | 73% / 25% | 19,660 | 12.6 | 10 – 16.3 | 1,087 Spectre Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Black Dragon Bow | 6.456 | 6.345 – 6.754 | 5.32 – 7.653 | 95.3 | 7% / 32% | 24,218 | 15.6 | 12.3 – 20.1 | 1,084 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Accurate | Black Dragon Bow | 3.367 | 3.722 – 6.635 | 3.018 – 8.55 | 55.1 | 75% / 44% | 33,650 | 21.6 | 16.4 – 27.7 | 1,133 Spectre Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Accurate | Black Dragon Bow | 2.914 | 3.235 – 5.544 | 2.619 – 7.154 | 52.5 | 7% / 25% | 25,691 | 16.5 | 12.6 – 21.2 | 1,136 Spectre Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Accurate | Black Dragon Bow | 5.191 | 5.712 – 7.18 | 4.66 – 9.264 | 74.2 | 76% / 31% | 28,307 | 18.2 | 13.9 – 23.4 | 1,109 Spectre Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Accurate | Black Dragon Bow | 2.091 | 2.2 – 2.426 | 1.815 – 5.434 | 30.9 | 53% / 26% | 32,890 | 21.1 | 16.7 – 27.6 | 1,162 Spectre Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Black Dragon Bow | 2.974 | 3.116 – 3.446 | 2.572 – 8.511 | 43.9 | 71% / 28% | 27,498 | 17.7 | 13.5 – 23 | 1,146 Spectre Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Accurate | Black Dragon Bow | 2.334 | 2.456 – 2.707 | 2.023 – 6.409 | 34.4 | 57% / 41% | 39,804 | 25.6 | 19.9 – 33.4 | 1,158 Spectre Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Accurate | Black Dragon Bow | 7.721 | 7.577 – 8.105 | 6.369 – 9.169 | 115.8 | 7% / 29% | 23,832 | 15.3 | 12.1 – 19.8 | 1,058 Spectre Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Black Dragon Bow | 5.136 | 5.065 – 5.342 | 4.21 – 5.952 | 42 | 57% / 39% | 39,235 | 25.2 | 20.2 – 33 | 1,149 Spectre Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Black Dragon Bow | 5.443 | 5.375 – 5.697 | 4.512 – 6.38 | 72 | 57% / 34% | 46,779 | 30.1 | 24.1 – 39.2 | 1,112 Spectre Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Accurate | Black Dragon Bow | 2.869 | 3.003 – 3.321 | 2.484 – 8.386 | 40.4 | 7% / 29% | 29,723 | 19.1 | 14.6 – 24.9 | 1,151 Spectre Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Accurate | Black Dragon Bow | 4.66 | 4.599 – 4.886 | 3.863 – 5.492 | 69.9 | 49% / 27% | 34,170 | 22 | 17.6 – 28.6 | 1,114 Spectre Arrows | 0 | Towering Divide |
| Blue Dragon | 65 | Accurate | Black Dragon Bow | 5.294 | 5.234 – 5.542 | 4.401 – 6.162 | 56 | 49% / 55% | 68,049 | 43.8 | 35.2 – 56.9 | 1,131 Spectre Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Accurate | Black Dragon Bow | 4.635 | 4.59 – 4.853 | 3.862 – 5.444 | 59.6 | 43% / 5% | 64,012 | 41.1 | 33.1 – 53.4 | 1,127 Spectre Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Accurate | Black Dragon Bow | 2.041 | 2.25 – 6.032 | 1.828 – 7.798 | 26.6 | 68% / 57% | 70,757 | 45.5 | 34.9 – 58.4 | 1,167 Spectre Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Accurate | Black Dragon Bow | 4.64 | 4.595 – 4.857 | 3.861 – 5.436 | 56.4 | 43% / 52% | 63,000 | 40.5 | 32.6 – 52.7 | 1,131 Spectre Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Accurate | Black Dragon Bow | 5.695 | 5.621 – 5.964 | 4.721 – 6.671 | 70.2 | 54% / 5% | 63,316 | 40.7 | 32.6 – 53 | 1,114 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Accurate | Black Dragon Bow | 3.378 | 3.343 – 3.532 | 2.782 – 3.93 | 38.5 | 34% / 33% | 44,473 | 28.6 | 22.9 – 37.5 | 1,153 Spectre Arrows | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Accurate | Black Dragon Bow | 7.408 | 7.29 – 7.718 | 6.117 – 8.675 | 83.3 | 66% / 33% | 28,953 | 18.6 | 14.8 – 24.2 | 1,098 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Accurate | Black Dragon Bow | 3.333 | 3.293 – 3.473 | 2.742 – 3.873 | 34.9 | 34% / 35% | 56,736 | 36.5 | 29.3 – 47.9 | 1,157 Spectre Arrows | 0 | Desert Plains |
| Sea Drake | 70 | Accurate | Black Dragon Bow | 2.237 | 2.202 – 2.332 | 1.828 – 2.598 | 16.5 | 22% / 31% | 47,836 | 30.8 | 24.9 – 40.4 | 1,180 Spectre Arrows | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Accurate | Black Dragon Bow | 1.157 | 1.277 – 5.942 | 1.035 – 7.71 | 13.3 | 75% / 41% | 54,683 | 35.2 | 27 – 45.2 | 1,184 Spectre Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Accurate | Black Dragon Bow | 4.084 | 4.043 – 4.271 | 3.378 – 4.747 | 44.3 | 42% / 31% | 42,556 | 27.4 | 22 – 35.8 | 1,146 Spectre Arrows | 0 | Glowing Depths |
| Glowsquid | 72 | Accurate | Black Dragon Bow | 7.398 | 7.29 – 7.699 | 6.13 – 8.575 | 75.7 | 65% / 34% | 33,452 | 21.5 | 17.2 – 28.1 | 1,107 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Black Dragon Bow | 6.255 | 6.181 – 6.53 | 5.206 – 7.291 | 60.5 | 66% / 37% | 53,762 | 34.6 | 27.8 – 44.9 | 1,126 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Accurate | Black Dragon Bow | 7.255 | 7.148 – 7.552 | 6.018 – 8.437 | 66.6 | 64% / 36% | 35,322 | 22.7 | 18.2 – 29.5 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Accurate | Black Dragon Bow | 3.127 | 3.097 – 3.279 | 2.576 – 3.647 | 30.9 | 32% / 37% | 69,152 | 44.5 | 35.8 – 58.3 | 1,162 Spectre Arrows | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Accurate | Black Dragon Bow | 7.061 | 6.975 – 7.36 | 5.805 – 8.209 | 50.8 | 63% / 36% | 37,744 | 24.3 | 19.5 – 31.6 | 1,138 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Accurate | Black Dragon Bow | 0.285 | 0.315 – 5.286 | 0.252 – 6.928 | 1.3 | 72% / 51% | 60,960 | 39.2 | 31.3 – 50.7 | 1,198 Spectre Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Accurate | Black Dragon Bow | 6.432 | 6.369 – 6.73 | 5.357 – 7.491 | 58.5 | 57% / 43% | 52,853 | 34 | 27.3 – 44.2 | 1,128 Spectre Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Accurate | Black Dragon Bow | 5.549 | 5.445 – 5.766 | 4.528 – 6.434 | 13.3 | 51% / 51% | 55,794 | 35.9 | 29 – 47 | 1,184 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Accurate | Black Dragon Bow | 4.041 | 3.995 – 4.207 | 3.313 – 4.7 | 28 | 38% / 64% | 98,553 | 63.4 | 51 – 82.9 | 1,166 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Accurate | Black Dragon Bow | 6.816 | 6.722 – 7.098 | 5.645 – 7.928 | 76.7 | 66% / 59% | 90,107 | 57.9 | 46.3 – 75.6 | 1,106 Spectre Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Accurate | Black Dragon Bow | 2.587 | 2.688 – 2.985 | 2.239 – 6.607 | 25 | 54% / 46% | 64,210 | 41.3 | 32.8 – 53.9 | 1,169 Spectre Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Accurate | Black Dragon Bow | 7.332 | 7.225 – 7.643 | 6.049 – 8.518 | 57.4 | 66% / 45% | 82,200 | 52.9 | 42.5 – 68.7 | 1,130 Spectre Arrows | 0 | Windy Plains |
| Baby Wurm | 79 | Accurate | Black Dragon Bow | 0.048 | 0.053 – 5.324 | 0.043 – 6.971 | 0.2 | 7% / 48% | 100,929 | 64.9 | 52 – 84.1 | 1,200 Spectre Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Accurate | Black Dragon Bow | 2.777 | 2.882 – 3.199 | 2.406 – 7.187 | 27.8 | 59% / 43% | 54,817 | 35.2 | 27.9 – 46 | 1,166 Spectre Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Accurate | Black Dragon Bow | 3.982 | 4.37 – 5.482 | 3.568 – 7.084 | 40.3 | 61% / 58% | 81,946 | 52.7 | 41.7 – 68.3 | 1,151 Spectre Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Black Dragon Bow | 4.782 | 4.722 – 4.984 | 3.926 – 5.554 | 48.9 | 5% / 42% | 62,722 | 40.3 | 32.4 – 52.7 | 1,140 Spectre Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Accurate | Black Dragon Bow | 5.714 | 5.643 – 5.932 | 4.687 – 6.64 | 34.3 | 51% / 49% | 79,547 | 51.1 | 41.1 – 67.2 | 1,158 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Accurate | Black Dragon Bow | 3.111 | 3.07 – 3.249 | 2.546 – 3.624 | 18.7 | 3% / 63% | 107,157 | 68.9 | 55.8 – 90.4 | 1,177 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Accurate | Black Dragon Bow | 2.54 | 2.506 – 2.647 | 2.074 – 2.953 | 15.2 | 27% / 76% | 163,410 | 105.1 | 85 – 138 | 1,181 Spectre Arrows | 0 | Moonscarred Crater |
| Dreadspine | 81 | Accurate | Black Dragon Bow | 3.569 | 3.918 – 5.68 | 3.197 – 7.34 | 34.9 | 64% / 57% | 102,322 | 65.8 | 51.8 – 85.1 | 1,157 Spectre Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Black Dragon Bow | 3.131 | 3.246 – 3.581 | 2.702 – 6.246 | 18.8 | 5% / 5% | 27,530 | 17.7 | 14.2 – 23.1 | 1,177 Spectre Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Accurate | Black Dragon Bow | 5.203 | 5.14 – 5.41 | 4.274 – 6.041 | 37.5 | 51% / 67% | 135,544 | 87.1 | 70 – 114.3 | 1,154 Spectre Arrows | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | Black Dragon Bow | 4.529 | 4.473 – 4.712 | 3.719 – 5.266 | 34 | 48% / 44% | 101,686 | 65.4 | 52.5 – 85.8 | 1,158 Spectre Arrows | 0 | Dreary Barrens |
| Scar Golem | 82 | Accurate | Black Dragon Bow | 0.5 | 0.554 – 5.329 | 0.444 – 6.965 | 3.6 | 69% / 51% | 88,885 | 57.1 | 44.7 – 73.6 | 1,196 Spectre Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Black Dragon Bow | 4.714 | 4.662 – 4.919 | 3.885 – 5.492 | 30.3 | 52% / 51% | 104,696 | 67.3 | 54.1 – 88.2 | 1,163 Spectre Arrows | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Accurate | Black Dragon Bow | 0.958 | 1.081 – 2.418 | 0.876 – 3.171 | 2.4 | 39% / 53% | 113,409 | 72.9 | 58.7 – 95.2 | 1,197 Spectre Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Black Dragon Bow | 2.898 | 2.992 – 3.298 | 2.489 – 4.833 | 9.5 | 43% / 59% | 106,300 | 68.3 | 55.2 – 89.3 | 1,188 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Accurate | Black Dragon Bow | 2.725 | 2.83 – 3.148 | 2.359 – 6.75 | 25.6 | 56% / 44% | 73,010 | 46.9 | 37.4 – 61.3 | 1,169 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Accurate | Black Dragon Bow | 6.882 | 6.792 – 7.166 | 5.648 – 7.983 | 44.2 | 62% / 52% | 108,081 | 69.5 | 55.8 – 91 | 1,146 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Accurate | Black Dragon Bow | 3.159 | 3.114 – 3.293 | 2.58 – 3.667 | 19.2 | 31% / 69% | 135,377 | 87 | 70.5 – 114.1 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Accurate | Black Dragon Bow | 4.198 | 4.149 – 4.366 | 3.432 – 4.877 | 24.7 | 42% / 66% | 154,834 | 99.5 | 80.2 – 130.2 | 1,170 Spectre Arrows | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | Black Dragon Bow | 3.135 | 3.089 – 3.269 | 2.561 – 3.637 | 19.1 | 34% / 53% | 107,204 | 68.9 | 55.8 – 90.4 | 1,177 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Accurate | Black Dragon Bow | 5.056 | 4.988 – 5.248 | 4.123 – 5.857 | 29.4 | 46% / 53% | 94,433 | 60.7 | 48.8 – 79.5 | 1,164 Spectre Arrows | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Black Dragon Bow | 4.303 | 4.24 – 4.474 | 3.513 – 4.992 | 23.5 | 48% / 54% | 116,401 | 74.8 | 60.4 – 98 | 1,171 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Accurate | Black Dragon Bow | 2.007 | 1.975 – 2.091 | 1.635 – 2.328 | 10.6 | 22% / 5% | 115,287 | 74.1 | 59.9 – 97 | 1,187 Spectre Arrows | 0 | Bloodlands |
| Emerald Dragon | 88 | Accurate | Black Dragon Bow | 2.876 | 2.829 – 2.996 | 2.349 – 3.337 | 14.8 | 29% / 71% | 144,101 | 92.6 | 74.9 – 121.6 | 1,182 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Accurate | Black Dragon Bow | 1.934 | 1.896 – 2.008 | 1.575 – 2.241 | 8.9 | 22% / 51% | 120,741 | 77.6 | 62.7 – 101.5 | 1,189 Spectre Arrows | 0 | Bloodlands |
| Drowned Crewman | 89 | Accurate | Black Dragon Bow | 2.402 | 2.361 – 2.501 | 1.96 – 2.785 | 13.8 | 26% / 45% | 112,018 | 72 | 58.2 – 94.5 | 1,183 Spectre Arrows | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Accurate | Black Dragon Bow | 2.455 | 2.418 – 2.558 | 2.002 – 2.849 | 11.3 | 25% / 69% | 151,442 | 97.4 | 78.7 – 127.5 | 1,186 Spectre Arrows | 0 | Bloodlands |
| Blood Summoner | 90 | Accurate | Black Dragon Bow | 4.595 | 4.515 – 4.787 | 3.752 – 5.33 | 21.2 | 43% / 56% | 112,100 | 72.1 | 58.2 – 94.4 | 1,174 Spectre Arrows | 0 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Black Dragon Bow | 3.343 | 3.292 – 3.485 | 2.732 – 3.878 | 18.6 | 34% / 63% | 133,671 | 85.9 | 69.5 – 112.7 | 1,177 Spectre Arrows | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Accurate | Black Dragon Bow | 2.432 | 2.382 – 2.516 | 1.976 – 2.822 | 3.3 | 25% / 76% | 151,558 | 97.4 | 78.6 – 127.4 | 1,196 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Accurate | Black Dragon Bow | 5.342 | 5.27 – 5.544 | 4.357 – 6.189 | 28.6 | 5% / 52% | 105,557 | 67.9 | 54.6 – 88.8 | 1,165 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Accurate | Black Dragon Bow | 2.266 | 2.231 – 2.36 | 1.848 – 2.629 | 12.1 | 25% / 46% | 120,846 | 77.7 | 62.8 – 101.8 | 1,185 Spectre Arrows | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Accurate | Black Dragon Bow | 3.883 | 3.807 – 4.027 | 3.163 – 4.499 | 9.4 | 38% / 63% | 112,768 | 72.5 | 58.5 – 94.8 | 1,188 Spectre Arrows | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Accurate | Black Dragon Bow | 2.318 | 2.283 – 2.417 | 1.89 – 2.689 | 11.9 | 26% / 46% | 122,505 | 78.8 | 63.6 – 103.2 | 1,185 Spectre Arrows | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Accurate | Black Dragon Bow | 2.35 | 2.312 – 2.448 | 1.918 – 2.726 | 14.3 | 23% / 7% | 201,034 | 129.2 | 104.5 – 169.6 | 1,182 Spectre Arrows | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Accurate | Black Dragon Bow | 0 | 0 – 4.352 | 0 – 5.706 | — | 61% / 64% |  |  | 63.9 – 106.1 | 0 Spectre Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Accurate | Black Dragon Bow | 0.516 | 0.571 – 3.254 | 0.458 – 4.287 | 2.8 | 44% / 58% | 128,998 | 82.9 | 66.8 – 108 | 1,197 Spectre Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Accurate | Black Dragon Bow | 2.594 | 2.546 – 2.699 | 2.109 – 3.009 | 5.6 | 26% / 73% | 141,223 | 90.8 | 73.3 – 118.8 | 1,193 Spectre Arrows | 0 | Storm Valley |
| Storm Elemental | 92 | Accurate | Black Dragon Bow | 4.433 | 4.378 – 4.604 | 3.62 – 5.142 | 25.6 | 41% / 58% | 89,467 | 57.5 | 46.3 – 75.2 | 1,169 Spectre Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Black Dragon Bow | 2.781 | 2.743 – 2.899 | 2.273 – 3.23 | 16.9 | 31% / 57% | 144,767 | 93.1 | 75.3 – 122.2 | 1,179 Spectre Arrows | 0 | Storm Valley |
| Storm Lynx | 92 | Accurate | Black Dragon Bow | 2.731 | 2.693 – 2.848 | 2.232 – 3.172 | 17.6 | 27% / 72% | 156,902 | 100.9 | 81.6 – 132.4 | 1,178 Spectre Arrows | 0 | Storm Valley |
| Kelsarin Archer | 93 | Accurate | Black Dragon Bow | 2.606 | 2.571 – 2.716 | 2.128 – 3.027 | 15 | 26% / 69% | 176,922 | 113.7 | 92 – 149.3 | 1,182 Spectre Arrows | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Black Dragon Bow | 3.844 | 3.778 – 3.999 | 3.138 – 4.46 | 22.8 | 43% / 59% | 132,255 | 85 | 68.6 – 111.3 | 1,172 Spectre Arrows | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Accurate | Black Dragon Bow | 1.81 | 1.783 – 1.888 | 1.476 – 2.108 | 11.2 | 2% / 53% | 121,800 | 78.3 | 63.3 – 102.5 | 1,186 Spectre Arrows | 0 | Kelsarin Wastes |
| Dracolith | 94 | Accurate | Black Dragon Bow | 1.657 | 1.828 – 4.581 | 1.48 – 5.96 | 11.9 | 54% / 7% | 137,348 | 88.3 | 70.2 – 114.3 | 1,185 Spectre Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Accurate | Black Dragon Bow | 2.076 | 2.286 – 5.903 | 1.856 – 7.667 | 14.6 | 65% / 54% | 98,021 | 63 | 49.5 – 81.3 | 1,182 Spectre Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Accurate | Black Dragon Bow | 4.296 | 4.232 – 4.463 | 3.506 – 4.981 | 24.3 | 4% / 6% | 139,930 | 90 | 72.5 – 117.7 | 1,170 Spectre Arrows | 0 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Black Dragon Bow | 3.682 | 3.613 – 3.829 | 3.004 – 4.268 | 13 | 42% / 58% | 120,474 | 77.5 | 62.6 – 101.6 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Accurate | Black Dragon Bow | 0.607 | 0.672 – 5.093 | 0.54 – 6.627 | 4.1 | 68% / 55% | 117,908 | 75.8 | 59.6 – 97.7 | 1,195 Spectre Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Accurate | Black Dragon Bow | 0.732 | 0.81 – 4.069 | 0.651 – 5.356 | 4.8 | 49% / 68% | 135,230 | 86.9 | 69.4 – 112.7 | 1,194 Spectre Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Accurate | Black Dragon Bow | 1.295 | 1.43 – 5.807 | 1.153 – 7.562 | 7.9 | 64% / 55% | 81,831 | 52.6 | 41.5 – 68 | 1,190 Spectre Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Accurate | Black Dragon Bow | 1.724 | 1.693 – 1.793 | 1.403 – 2 | 6.3 | 19% / 55% | 145,772 | 93.7 | 75.6 – 122.6 | 1,192 Spectre Arrows | 0 | Drowned Abyss |
| Drowned One | 95 | Accurate | Black Dragon Bow | 4.131 | 4.063 – 4.3 | 3.376 – 4.793 | 17.7 | 39% / 59% | 133,536 | 85.8 | 69.5 – 112.7 | 1,178 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Accurate | Black Dragon Bow | 2.494 | 2.452 – 2.591 | 2.032 – 2.888 | 10.4 | 26% / 7% | 137,831 | 88.6 | 71.6 – 116 | 1,187 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Accurate | Black Dragon Bow | 4.099 | 4.03 – 4.267 | 3.346 – 4.755 | 14.2 | 38% / 6% | 118,394 | 76.1 | 61.5 – 99.9 | 1,183 Spectre Arrows | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Accurate | Black Dragon Bow | 3.548 | 3.47 – 3.67 | 2.88 – 4.111 | 1.7 | 34% / 67% | 81,190 | 52.2 | 42.1 – 68.2 | 1,198 Spectre Arrows | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Storm Lynx 2H Crossbow | 0.716 | 0.686 – 0.824 | 0.54 – 4.862 | 460.5 | 93% / 2% | 18 | 0 | 0 – 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Storm Lynx 2H Crossbow | 0.714 | 0.684 – 0.821 | 0.539 – 5.433 | 459.1 | 94% / 2% | 15 | 0 | 0 – 0 | 532 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Storm Lynx 2H Crossbow | 0.722 | 0.692 – 0.832 | 0.543 – 5.921 | 463.8 | 93% / 1% | 7 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Storm Lynx 2H Crossbow | 1.38 | 1.32 – 1.575 | 1.046 – 4.948 | 443.6 | 93% / 2% | 60 | 0 | 0 – 0.1 | 548 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Storm Lynx 2H Crossbow | 1.372 | 1.312 – 1.566 | 1.04 – 5.537 | 441.1 | 93% / 3% | 31 | 0 | 0 – 0 | 550 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Storm Lynx 2H Crossbow | 1.659 | 1.591 – 1.88 | 1.264 – 5.09 | 426.5 | 92% / 3% | 75 | 0.1 | 0 – 0.1 | 565 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Storm Lynx 2H Crossbow | 2.009 | 1.926 – 2.284 | 1.527 – 6.206 | 430.5 | 93% / 3% | 40 | 0 | 0 – 0 | 561 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Storm Lynx 2H Crossbow | 1.637 | 1.572 – 1.851 | 1.252 – 5.064 | 420.9 | 91% / 4% | 223 | 0.1 | 0.1 – 0.2 | 571 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Storm Lynx 2H Crossbow | 2.253 | 2.162 – 2.543 | 1.732 – 5.092 | 413.8 | 91% / 4% | 144 | 0.1 | 0.1 – 0.1 | 578 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Storm Lynx 2H Crossbow | 1.923 | 1.85 – 2.184 | 1.48 – 5.548 | 412 | 89% / 6% | 284 | 0.2 | 0.1 – 0.2 | 580 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Storm Lynx 2H Crossbow | 3.877 | 3.783 – 4.254 | 3.135 – 5.601 | 311.5 | 89% / 7% | 388 | 0.2 | 0.2 – 0.3 | 682 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Storm Lynx 2H Crossbow | 2.422 | 2.342 – 2.728 | 1.879 – 5.265 | 389.2 | 91% / 5% | 291 | 0.2 | 0.1 – 0.3 | 603 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Storm Lynx 2H Crossbow | 2.246 | 2.154 – 2.531 | 1.728 – 6.24 | 412.5 | 91% / 5% | 157 | 0.1 | 0.1 – 0.1 | 580 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Storm Lynx 2H Crossbow | 3.7 | 3.594 – 4.146 | 2.873 – 6.547 | 365.9 | 89% / 6% | 366 | 0.2 | 0.2 – 0.3 | 627 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Storm Lynx 2H Crossbow | 2.98 | 2.903 – 3.37 | 2.31 – 5.597 | 383.1 | 86% / 12% | 1,718 | 1.1 | 0.8 – 1.5 | 610 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Storm Lynx 2H Crossbow | 3.455 | 3.367 – 3.866 | 2.79 – 5.788 | 317.3 | 8% / 11% | 2,600 | 1.7 | 1.3 – 2.3 | 676 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Storm Lynx 2H Crossbow | 3.757 | 3.657 – 4.167 | 3.031 – 5.755 | 322.1 | 88% / 8% | 989 | 0.6 | 0.5 – 0.9 | 672 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Storm Lynx 2H Crossbow | 2.786 | 2.705 – 3.147 | 2.198 – 5.137 | 358.1 | 83% / 1% | 1,999 | 1.3 | 1 – 1.8 | 635 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Storm Lynx 2H Crossbow | 5.337 | 5.226 – 5.778 | 4.389 – 7.196 | 228.7 | 85% / 1% | 1,251 | 0.8 | 0.6 – 1.1 | 767 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Storm Lynx 2H Crossbow | 4.375 | 4.288 – 4.844 | 3.534 – 6.201 | 296.1 | 81% / 15% | 4,490 | 2.9 | 2.2 – 3.9 | 698 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Storm Lynx 2H Crossbow | 4.577 | 4.448 – 5.081 | 3.688 – 6.953 | 326.9 | 88% / 1% | 1,296 | 0.8 | 0.6 – 1.1 | 667 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Storm Lynx 2H Crossbow | 3.849 | 3.731 – 4.311 | 3.034 – 6.577 | 353.5 | 88% / 1% | 1,537 | 1 | 0.8 – 1.4 | 640 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Storm Lynx 2H Crossbow | 3.197 | 3.094 – 3.594 | 2.551 – 5.714 | 342.6 | 81% / 16% | 3,460 | 2.2 | 1.7 – 3 | 651 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Storm Lynx 2H Crossbow | 4.513 | 4.424 – 4.91 | 3.684 – 6.386 | 252.3 | 79% / 21% | 8,589 | 5.5 | 4.3 – 7.3 | 743 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Storm Lynx 2H Crossbow | 4.433 | 4.359 – 4.817 | 3.647 – 6.083 | 237.5 | 74% / 2% | 6,044 | 3.9 | 3 – 5.1 | 758 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Storm Lynx 2H Crossbow | 3.776 | 3.656 – 4.222 | 3.001 – 6.498 | 346.8 | 86% / 13% | 2,392 | 1.5 | 1.2 – 2.1 | 646 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Storm Lynx 2H Crossbow | 4.209 | 4.151 – 4.559 | 3.477 – 5.821 | 216.5 | 77% / 14% | 4,332 | 2.8 | 2.2 – 3.6 | 779 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Storm Lynx 2H Crossbow | 3.566 | 4.008 – 4.544 | 3.205 – 5.988 | 183.4 | 85% / 21% | 4,053 | 2.6 | 1.9 – 3.3 | 813 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Storm Lynx 2H Crossbow | 4.046 | 3.986 – 4.364 | 3.368 – 5.55 | 192.7 | 71% / 16% | 9,969 | 6.4 | 5 – 8.4 | 804 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Storm Lynx 2H Crossbow | 4.292 | 4.218 – 4.666 | 3.525 – 6.043 | 239.9 | 82% / 15% | 5,753 | 3.7 | 2.9 – 4.9 | 755 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Storm Lynx 2H Crossbow | 5.096 | 5.002 – 5.472 | 4.204 – 6.607 | 218.4 | 88% / 14% | 6,448 | 4.2 | 3.3 – 5.5 | 777 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Storm Lynx 2H Crossbow | 1.456 | 1.544 – 1.914 | 1.268 – 6.387 | 62.4 | 85% / 15% | 5,020 | 3.2 | 2.2 – 4.1 | 936 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Storm Lynx 2H Crossbow | 5.176 | 5.092 – 5.578 | 4.289 – 6.737 | 208 | 8% / 23% | 11,773 | 7.6 | 6 – 9.9 | 788 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Storm Lynx 2H Crossbow | 4.579 | 4.51 – 4.927 | 3.808 – 5.967 | 196.2 | 77% / 17% | 9,731 | 6.3 | 4.9 – 8.2 | 800 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Storm Lynx 2H Crossbow | 5.279 | 5.173 – 5.74 | 4.31 – 7.45 | 251.4 | 85% / 15% | 3,970 | 2.5 | 2 – 3.4 | 744 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Storm Lynx 2H Crossbow | 4.664 | 4.594 – 5.063 | 3.834 – 6.527 | 230.6 | 79% / 23% | 7,856 | 5 | 4 – 6.6 | 765 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Storm Lynx 2H Crossbow | 4.481 | 4.402 – 4.804 | 3.73 – 5.691 | 180 | 72% / 17% | 6,728 | 4.3 | 3.4 – 5.6 | 816 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Storm Lynx 2H Crossbow | 4.898 | 4.822 – 5.287 | 4.059 – 6.573 | 209.9 | 78% / 24% | 9,374 | 6 | 4.8 – 7.9 | 786 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Storm Lynx 2H Crossbow | 5.247 | 5.167 – 5.658 | 4.351 – 7.122 | 204.4 | 76% / 19% | 10,180 | 6.5 | 5.2 – 8.6 | 792 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Storm Lynx 2H Crossbow | 5.573 | 5.481 – 5.813 | 4.596 – 6.5 | 87.4 | 72% / 34% | 18,057 | 11.6 | 9.2 – 15.1 | 911 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Storm Lynx 2H Crossbow | 5.297 | 5.231 – 5.62 | 4.406 – 6.461 | 128.5 | 69% / 32% | 18,774 | 12.1 | 9.6 – 15.6 | 869 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Storm Lynx 2H Crossbow | 4.499 | 4.43 – 4.852 | 3.731 – 6.002 | 206.6 | 78% / 17% | 9,391 | 6 | 4.8 – 7.9 | 789 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Storm Lynx 2H Crossbow | 5.103 | 5.011 – 5.472 | 4.248 – 6.457 | 182.3 | 74% / 29% | 16,910 | 10.9 | 8.6 – 14.2 | 814 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Storm Lynx 2H Crossbow | 1.478 | 1.552 – 1.907 | 1.28 – 5.553 | 76 | 78% / 26% | 18,189 | 11.7 | 8.2 – 14.9 | 922 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Storm Lynx 2H Crossbow | 5.756 | 5.666 – 6.209 | 4.764 – 7.604 | 211.4 | 82% / 19% | 5,840 | 3.8 | 3 – 4.9 | 784 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Storm Lynx 2H Crossbow | 3.226 | 3.636 – 4.669 | 2.925 – 6.136 | 115.2 | 85% / 17% | 6,542 | 4.2 | 3.1 – 5.3 | 883 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Storm Lynx 2H Crossbow | 4.771 | 4.699 – 5.098 | 3.983 – 6.007 | 161.4 | 67% / 26% | 10,288 | 6.6 | 5.2 – 8.6 | 836 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Storm Lynx 2H Crossbow | 5.017 | 4.941 – 5.34 | 4.189 – 6.3 | 169.8 | 79% / 17% | 10,342 | 6.7 | 5.2 – 8.7 | 827 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Storm Lynx 2H Crossbow | 1.409 | 1.491 – 1.765 | 1.225 – 5.119 | 64.7 | 76% / 19% | 16,075 | 10.3 | 7.5 – 13.3 | 934 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Storm Lynx 2H Crossbow | 5.085 | 5 – 5.429 | 4.247 – 6.384 | 155.7 | 71% / 34% | 21,673 | 13.9 | 10.9 – 18.1 | 841 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Storm Lynx 2H Crossbow | 1.308 | 1.388 – 1.589 | 1.143 – 4.825 | 45.5 | 65% / 21% | 13,508 | 8.7 | 6.5 – 11.3 | 954 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Storm Lynx 2H Crossbow | 4.814 | 4.737 – 5.129 | 4.023 – 6.018 | 171.9 | 75% / 19% | 11,078 | 7.1 | 5.6 – 9.3 | 825 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Storm Lynx 2H Crossbow | 1.262 | 1.339 – 1.519 | 1.103 – 4.661 | 49.2 | 64% / 22% | 22,562 | 14.5 | 10.7 – 18.8 | 950 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Storm Lynx 2H Crossbow | 4.579 | 4.515 – 4.817 | 3.784 – 5.472 | 90.6 | 62% / 25% | 17,363 | 11.2 | 8.8 – 14.4 | 908 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Storm Lynx 2H Crossbow | 4.795 | 4.724 – 5.096 | 3.984 – 5.864 | 137 | 63% / 3% | 21,172 | 13.6 | 10.8 – 17.6 | 860 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Storm Lynx 2H Crossbow | 3.787 | 3.733 – 4.078 | 3.165 – 5.151 | 173.9 | 59% / 31% | 27,519 | 17.7 | 13.9 – 23.1 | 823 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Storm Lynx 2H Crossbow | 4.365 | 4.312 – 4.629 | 3.631 – 5.321 | 122 | 62% / 24% | 16,173 | 10.4 | 8.2 – 13.4 | 876 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Storm Lynx 2H Crossbow | 2.257 | 2.233 – 2.397 | 1.874 – 2.779 | 72.5 | 31% / 21% | 19,426 | 12.5 | 10 – 16.3 | 926 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Storm Lynx 2H Crossbow | 1.579 | 1.671 – 1.972 | 1.379 – 6.517 | 58 | 81% / 22% | 16,576 | 10.7 | 7.6 – 13.7 | 941 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Storm Lynx 2H Crossbow | 4.04 | 3.955 – 4.413 | 3.29 – 5.851 | 259.7 | 69% / 26% | 17,736 | 11.4 | 8.9 – 15 | 735 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Storm Lynx 2H Crossbow | 3.98 | 4.495 – 5.694 | 3.596 – 7.535 | 106.6 | 84% / 22% | 9,721 | 6.2 | 4.7 – 7.9 | 891 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Storm Lynx 2H Crossbow | 4.839 | 4.779 – 5.142 | 4.021 – 5.96 | 132.4 | 72% / 22% | 19,416 | 12.5 | 9.9 – 16.2 | 865 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Storm Lynx 2H Crossbow | 4.913 | 4.837 – 5.131 | 4.054 – 5.774 | 85.4 | 59% / 44% | 40,528 | 26.1 | 20.7 – 33.8 | 913 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Storm Lynx 2H Crossbow | 5.615 | 5.539 – 5.985 | 4.669 – 7.057 | 141.6 | 72% / 25% | 11,694 | 7.5 | 6 – 9.8 | 856 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Storm Lynx 2H Crossbow | 3.424 | 3.386 – 3.621 | 2.841 – 4.199 | 91.7 | 44% / 34% | 32,841 | 21.1 | 16.7 – 27.3 | 906 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Storm Lynx 2H Crossbow | 1.336 | 1.419 – 1.625 | 1.167 – 5.277 | 44 | 74% / 23% | 22,253 | 14.3 | 10.6 – 18.6 | 955 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Storm Lynx 2H Crossbow | 4.822 | 4.756 – 5.093 | 4.003 – 5.812 | 108.8 | 62% / 42% | 36,857 | 23.7 | 18.7 – 30.6 | 889 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Storm Lynx 2H Crossbow | 2.627 | 2.946 – 4.615 | 2.369 – 6.101 | 64.9 | 79% / 26% | 30,089 | 19.3 | 14.7 – 24.8 | 934 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Storm Lynx 2H Crossbow | 6.843 | 6.723 – 7.189 | 5.662 – 8.17 | 110 | 79% / 25% | 19,271 | 12.4 | 9.8 – 16 | 888 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Storm Lynx 2H Crossbow | 3.921 | 3.872 – 4.152 | 3.24 – 4.709 | 82.7 | 54% / 32% | 24,563 | 15.8 | 12.6 – 20.6 | 916 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Storm Lynx 2H Crossbow | 3.346 | 3.74 – 4.913 | 3.023 – 6.472 | 78.2 | 75% / 44% | 32,809 | 21.1 | 16.1 – 27.1 | 920 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Storm Lynx 2H Crossbow | 3.183 | 3.562 – 4.598 | 2.874 – 6.047 | 81.8 | 78% / 25% | 24,877 | 16 | 12.2 – 20.5 | 917 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Storm Lynx 2H Crossbow | 4.816 | 5.275 – 5.91 | 4.348 – 7.539 | 98.3 | 81% / 31% | 27,554 | 17.7 | 13.6 – 22.8 | 900 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Storm Lynx 2H Crossbow | 1.808 | 1.909 – 2.119 | 1.57 – 5.557 | 38.1 | 71% / 26% | 32,639 | 21 | 16.1 – 27.3 | 961 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Storm Lynx 2H Crossbow | 1.82 | 1.926 – 2.16 | 1.585 – 6.284 | 38.4 | 68% / 28% | 27,660 | 17.8 | 13.5 – 23.1 | 961 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Storm Lynx 2H Crossbow | 1.77 | 1.869 – 2.081 | 1.54 – 5.844 | 37.3 | 67% / 41% | 39,683 | 25.5 | 19.4 – 33.2 | 962 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Storm Lynx 2H Crossbow | 5.572 | 5.506 – 5.904 | 4.641 – 6.808 | 119.4 | 67% / 29% | 23,733 | 15.3 | 12.1 – 19.7 | 878 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Storm Lynx 2H Crossbow | 2.933 | 2.907 – 3.074 | 2.417 – 3.418 | 34.3 | 41% / 39% | 39,558 | 25.4 | 20.4 – 33.4 | 965 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Storm Lynx 2H Crossbow | 3.1 | 3.076 – 3.287 | 2.582 – 3.698 | 58.6 | 42% / 34% | 47,469 | 30.5 | 24.5 – 39.6 | 940 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Storm Lynx 2H Crossbow | 2.006 | 2.126 – 2.398 | 1.749 – 7 | 40.3 | 77% / 29% | 29,724 | 19.1 | 14.4 – 24.8 | 959 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Storm Lynx 2H Crossbow | 4.7 | 4.635 – 4.954 | 3.895 – 5.623 | 100.7 | 66% / 27% | 33,014 | 21.2 | 16.8 – 27.4 | 897 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Storm Lynx 2H Crossbow | 3.93 | 3.892 – 4.136 | 3.275 – 4.624 | 59.5 | 47% / 55% | 67,798 | 43.6 | 35 – 56.6 | 939 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Storm Lynx 2H Crossbow | 4.672 | 4.602 – 4.888 | 3.855 – 5.531 | 85.8 | 58% / 5% | 62,190 | 40 | 31.8 – 51.9 | 912 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Storm Lynx 2H Crossbow | 2.42 | 2.685 – 4.558 | 2.176 – 5.914 | 45.1 | 67% / 57% | 69,387 | 44.6 | 34.2 – 57.5 | 954 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Storm Lynx 2H Crossbow | 4.681 | 4.617 – 4.904 | 3.87 – 5.544 | 81.3 | 57% / 52% | 61,303 | 39.4 | 31.4 – 51.3 | 917 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Storm Lynx 2H Crossbow | 4.338 | 4.282 – 4.549 | 3.593 – 5.118 | 76.4 | 53% / 5% | 62,886 | 40.4 | 32.3 – 52.8 | 922 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Storm Lynx 2H Crossbow | 4.02 | 3.973 – 4.215 | 3.337 – 4.722 | 65.4 | 54% / 33% | 43,202 | 27.8 | 22.3 – 36.1 | 933 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Storm Lynx 2H Crossbow | 6.338 | 6.238 – 6.646 | 5.244 – 7.542 | 101.9 | 74% / 33% | 28,355 | 18.2 | 14.4 – 23.5 | 896 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Storm Lynx 2H Crossbow | 3.964 | 3.925 – 4.157 | 3.303 – 4.663 | 59.3 | 54% / 35% | 55,274 | 35.5 | 28.6 – 46.1 | 940 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Storm Lynx 2H Crossbow | 2.817 | 2.788 – 2.956 | 2.322 – 3.285 | 29.7 | 37% / 31% | 47,182 | 30.3 | 24.4 – 39.7 | 970 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Storm Lynx 2H Crossbow | 1.556 | 1.717 – 4.007 | 1.393 – 5.18 | 25.6 | 63% / 41% | 53,988 | 34.7 | 26.8 – 44.6 | 974 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Storm Lynx 2H Crossbow | 4.742 | 4.682 – 4.966 | 3.931 – 5.573 | 73.5 | 65% / 31% | 41,230 | 26.5 | 21.2 – 34.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Storm Lynx 2H Crossbow | 6.384 | 6.271 – 6.671 | 5.255 – 7.492 | 93.3 | 74% / 34% | 32,801 | 21.1 | 16.7 – 27.2 | 905 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Storm Lynx 2H Crossbow | 3.642 | 3.607 – 3.823 | 3.022 – 4.236 | 50.4 | 48% / 37% | 54,356 | 35 | 28.1 – 45.6 | 949 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Storm Lynx 2H Crossbow | 6.343 | 6.242 – 6.624 | 5.238 – 7.457 | 83.2 | 73% / 36% | 34,681 | 22.3 | 17.7 – 29 | 915 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Storm Lynx 2H Crossbow | 4.203 | 4.162 – 4.4 | 3.502 – 4.897 | 59.4 | 56% / 37% | 67,080 | 43.1 | 34.7 – 56 | 940 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Storm Lynx 2H Crossbow | 6.279 | 6.209 – 6.568 | 5.215 – 7.334 | 64.6 | 73% / 36% | 37,186 | 23.9 | 19.2 – 31.1 | 934 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Storm Lynx 2H Crossbow | 0.749 | 0.829 – 3.405 | 0.666 – 4.482 | 4.8 | 58% / 51% | 60,740 | 39 | 31.4 – 50.8 | 995 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Storm Lynx 2H Crossbow | 4.477 | 4.433 – 4.712 | 3.728 – 5.266 | 58.1 | 51% / 43% | 52,872 | 34 | 27.3 – 44.2 | 941 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Storm Lynx 2H Crossbow | 5.585 | 5.486 – 5.811 | 4.563 – 6.48 | 19.1 | 65% / 51% | 55,458 | 35.6 | 28.9 – 46.8 | 980 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Storm Lynx 2H Crossbow | 3.053 | 3.025 – 3.202 | 2.515 – 3.563 | 30.2 | 37% / 64% | 98,323 | 63.2 | 50.8 – 82.8 | 969 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Storm Lynx 2H Crossbow | 4.763 | 4.698 – 4.987 | 3.945 – 5.599 | 76.5 | 59% / 59% | 90,119 | 57.9 | 46.3 – 75.6 | 922 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Storm Lynx 2H Crossbow | 1.496 | 1.564 – 1.735 | 1.291 – 4.616 | 20.7 | 48% / 46% | 64,503 | 41.5 | 32.8 – 54.1 | 979 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Storm Lynx 2H Crossbow | 6.409 | 6.328 – 6.694 | 5.313 – 7.464 | 71.7 | 74% / 45% | 80,930 | 52 | 41.7 – 67.8 | 927 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Storm Lynx 2H Crossbow | 0.46 | 0.509 – 3.358 | 0.408 – 4.421 | 2.7 | 56% / 48% | 100,672 | 64.7 | 52.1 – 84.2 | 997 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Storm Lynx 2H Crossbow | 1.65 | 1.732 – 1.915 | 1.427 – 5.148 | 23.6 | 54% / 43% | 55,059 | 35.4 | 27.9 – 46.2 | 976 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Storm Lynx 2H Crossbow | 3.964 | 4.306 – 4.854 | 3.57 – 6.101 | 57.3 | 7% / 58% | 80,466 | 51.7 | 40.6 – 67 | 942 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Storm Lynx 2H Crossbow | 2.63 | 2.606 – 2.768 | 2.178 – 3.083 | 38.4 | 35% / 42% | 63,428 | 40.8 | 32.7 – 53.5 | 961 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Storm Lynx 2H Crossbow | 3.893 | 3.858 – 4.08 | 3.205 – 4.559 | 33.4 | 45% / 49% | 79,624 | 51.2 | 41.1 – 67.2 | 966 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Storm Lynx 2H Crossbow | 3.449 | 3.404 – 3.593 | 2.834 – 4.019 | 29.6 | 42% / 63% | 105,944 | 68.1 | 54.8 – 89.2 | 970 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Storm Lynx 2H Crossbow | 3.64 | 3.592 – 3.779 | 2.985 – 4.223 | 31.2 | 5% / 76% | 160,710 | 103.3 | 83.1 – 135.4 | 968 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Storm Lynx 2H Crossbow | 2.998 | 3.294 – 3.935 | 2.692 – 5.107 | 41.9 | 57% / 57% | 101,566 | 65.3 | 51.8 – 84.6 | 957 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Storm Lynx 2H Crossbow | 1.839 | 1.916 – 2.113 | 1.585 – 4.301 | 15.8 | 43% / 5% | 27,616 | 17.8 | 14.3 – 23.2 | 984 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Storm Lynx 2H Crossbow | 3.98 | 3.937 – 4.164 | 3.273 – 4.628 | 40.9 | 49% / 67% | 135,044 | 86.8 | 69.7 – 113.7 | 958 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Storm Lynx 2H Crossbow | 2.499 | 2.474 – 2.619 | 2.062 – 2.916 | 26.8 | 33% / 44% | 102,459 | 65.9 | 53 – 86.1 | 973 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Storm Lynx 2H Crossbow | 0.905 | 0.999 – 3.351 | 0.807 – 4.36 | 9.3 | 54% / 51% | 88,366 | 56.8 | 44.9 – 73.5 | 990 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Storm Lynx 2H Crossbow | 2.275 | 2.244 – 2.374 | 1.869 – 2.657 | 20.9 | 31% / 51% | 105,733 | 68 | 54.9 – 89.1 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Storm Lynx 2H Crossbow | 1.569 | 1.812 – 2.656 | 1.45 – 3.607 | 5.6 | 58% / 53% | 113,037 | 72.7 | 58.6 – 95 | 994 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Storm Lynx 2H Crossbow | 1.746 | 1.81 – 1.994 | 1.5 – 3.3 | 8.2 | 37% / 59% | 106,444 | 68.4 | 55.2 – 89.5 | 992 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Storm Lynx 2H Crossbow | 2.143 | 2.249 – 2.485 | 1.858 – 6.304 | 28.7 | 68% / 44% | 72,768 | 46.8 | 36.5 – 61.1 | 971 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Storm Lynx 2H Crossbow | 5.107 | 5.042 – 5.321 | 4.192 – 5.929 | 46.9 | 58% / 52% | 107,774 | 69.3 | 55.6 – 90.7 | 952 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Storm Lynx 2H Crossbow | 2.37 | 2.345 – 2.479 | 1.953 – 2.77 | 20.6 | 3% / 69% | 135,182 | 86.9 | 70.3 – 113.9 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Storm Lynx 2H Crossbow | 5.845 | 5.772 – 6.101 | 4.813 – 6.794 | 49.1 | 76% / 66% | 150,880 | 97 | 77.9 – 126.7 | 950 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Storm Lynx 2H Crossbow | 1.686 | 1.665 – 1.76 | 1.381 – 1.968 | 14.7 | 23% / 53% | 107,696 | 69.2 | 56 – 90.9 | 985 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Storm Lynx 2H Crossbow | 5.286 | 5.218 – 5.504 | 4.338 – 6.132 | 43.9 | 62% / 53% | 92,995 | 59.8 | 48 – 78.3 | 955 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Storm Lynx 2H Crossbow | 2.049 | 2.016 – 2.136 | 1.674 – 2.379 | 16 | 28% / 54% | 117,313 | 75.4 | 61 – 99 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Storm Lynx 2H Crossbow | 2.56 | 2.524 – 2.669 | 2.092 – 2.978 | 19.4 | 36% / 5% | 114,248 | 73.5 | 59.5 – 96.3 | 980 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Storm Lynx 2H Crossbow | 2.193 | 2.164 – 2.286 | 1.792 – 2.547 | 16.1 | 28% / 71% | 143,904 | 92.5 | 74.8 – 121.5 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Storm Lynx 2H Crossbow | 2.472 | 2.433 – 2.577 | 2.02 – 2.87 | 16.3 | 35% / 51% | 119,826 | 77 | 62.3 – 101.2 | 983 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Storm Lynx 2H Crossbow | 3.038 | 2.994 – 3.156 | 2.479 – 3.524 | 24.9 | 43% / 45% | 110,732 | 71.2 | 57.3 – 93.1 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Storm Lynx 2H Crossbow | 2.75 | 2.708 – 2.867 | 2.247 – 3.19 | 18.1 | 35% / 69% | 150,381 | 96.7 | 78.2 – 126.8 | 982 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Storm Lynx 2H Crossbow | 4.978 | 4.915 – 5.165 | 4.082 – 5.775 | 32.8 | 59% / 56% | 110,744 | 71.2 | 57.2 – 93.4 | 966 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Storm Lynx 2H Crossbow | 2.075 | 2.047 – 2.163 | 1.699 – 2.421 | 16.5 | 27% / 63% | 133,964 | 86.1 | 69.7 – 113.1 | 983 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Storm Lynx 2H Crossbow | 1.851 | 1.816 – 1.923 | 1.504 – 2.148 | 3.6 | 24% / 76% | 151,513 | 97.4 | 78.6 – 127.4 | 996 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Storm Lynx 2H Crossbow | 3.693 | 3.65 – 3.849 | 3.028 – 4.302 | 28.3 | 44% / 52% | 105,596 | 67.9 | 54.6 – 88.8 | 971 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Storm Lynx 2H Crossbow | 2.822 | 2.793 – 2.954 | 2.327 – 3.298 | 21.6 | 41% / 46% | 119,666 | 76.9 | 62.1 – 100.8 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Storm Lynx 2H Crossbow | 4.491 | 4.41 – 4.671 | 3.668 – 5.21 | 15.6 | 55% / 63% | 112,053 | 72 | 58.3 – 94.6 | 984 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Storm Lynx 2H Crossbow | 3.312 | 3.264 – 3.441 | 2.703 – 3.842 | 24.3 | 48% / 46% | 120,936 | 77.8 | 62.6 – 101.7 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Storm Lynx 2H Crossbow | 2.561 | 2.535 – 2.682 | 2.113 – 2.992 | 22.2 | 33% / 7% | 199,378 | 128.2 | 103.5 – 167.9 | 977 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Storm Lynx 2H Crossbow | 0 | 0 – 2.336 | 0 – 3.064 | — | 41% / 64% |  |  | 63.9 – 106.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Storm Lynx 2H Crossbow | 0.527 | 0.583 – 1.508 | 0.468 – 1.994 | 4.1 | 26% / 58% | 128,828 | 82.8 | 66.7 – 108.1 | 996 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Storm Lynx 2H Crossbow | 1.993 | 1.956 – 2.073 | 1.621 – 2.312 | 6.1 | 25% / 73% | 141,145 | 90.7 | 73.2 – 118.7 | 994 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Powerful | Storm Lynx 2H Crossbow | 3.015 | 2.98 – 3.146 | 2.481 – 3.518 | 24.9 | 35% / 58% | 89,535 | 57.6 | 46.4 – 75.3 | 975 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Storm Lynx 2H Crossbow | 1.515 | 1.494 – 1.58 | 1.236 – 1.761 | 13.2 | 21% / 57% | 145,330 | 93.4 | 75.5 – 122.5 | 987 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Powerful | Storm Lynx 2H Crossbow | 2.065 | 2.037 – 2.157 | 1.697 – 2.412 | 19 | 26% / 72% | 156,673 | 100.7 | 81.5 – 132.1 | 981 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Storm Lynx 2H Crossbow | 1.618 | 1.597 – 1.687 | 1.323 – 1.888 | 13.3 | 2% / 69% | 177,232 | 113.9 | 92.1 – 149.4 | 986 Jadestone Bolts | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Storm Lynx 2H Crossbow | 1.784 | 1.761 – 1.86 | 1.457 – 2.082 | 15.1 | 25% / 59% | 133,314 | 85.7 | 69.3 – 112.5 | 985 Jadestone Bolts | 0.34 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Storm Lynx 2H Crossbow | 2.305 | 2.28 – 2.411 | 1.899 – 2.694 | 20.4 | 33% / 53% | 120,644 | 77.6 | 62.7 – 101.7 | 979 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Storm Lynx 2H Crossbow | 1.904 | 2.115 – 3.483 | 1.705 – 4.585 | 19.6 | 53% / 7% | 136,263 | 87.6 | 69.8 – 113.9 | 980 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Storm Lynx 2H Crossbow | 2.352 | 2.602 – 4.47 | 2.107 – 5.807 | 23.6 | 62% / 54% | 97,106 | 62.4 | 49.4 – 80.8 | 976 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Storm Lynx 2H Crossbow | 2.874 | 2.847 – 3.012 | 2.373 – 3.358 | 23.2 | 34% / 6% | 140,087 | 90.1 | 72.6 – 117.9 | 976 Jadestone Bolts | 0 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Storm Lynx 2H Crossbow | 1.74 | 1.706 – 1.806 | 1.417 – 2.017 | 8.8 | 25% / 58% | 120,999 | 77.8 | 62.8 – 101.7 | 991 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Storm Lynx 2H Crossbow | 0.954 | 1.053 – 3.096 | 0.851 – 4.051 | 9.2 | 53% / 55% | 117,292 | 75.4 | 60.1 – 97.7 | 991 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Storm Lynx 2H Crossbow | 1.483 | 1.636 – 4.002 | 1.327 – 5.227 | 14 | 61% / 68% | 133,959 | 86.1 | 68 – 111.6 | 986 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Storm Lynx 2H Crossbow | 1.827 | 2.015 – 4.347 | 1.637 – 5.677 | 15.9 | 61% / 55% | 81,158 | 52.2 | 41.3 – 67.7 | 984 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Storm Lynx 2H Crossbow | 2.233 | 2.195 – 2.322 | 1.821 – 2.587 | 11.6 | 32% / 55% | 144,973 | 93.2 | 75.3 – 122.1 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | Storm Lynx 2H Crossbow | 4.62 | 4.566 – 4.815 | 3.789 – 5.384 | 28.3 | 56% / 59% | 132,069 | 84.9 | 68.3 – 111.1 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Storm Lynx 2H Crossbow | 1.56 | 1.535 – 1.623 | 1.271 – 1.81 | 9.3 | 2% / 7% | 137,989 | 88.7 | 71.6 – 116 | 990 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Storm Lynx 2H Crossbow | 4.67 | 4.6 – 4.858 | 3.813 – 5.418 | 23.1 | 55% / 6% | 117,304 | 75.4 | 60.8 – 98.7 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Storm Lynx 2H Crossbow | 2.427 | 2.376 – 2.511 | 1.97 – 2.815 | 1.6 | 29% / 67% | 81,194 | 52.2 | 42.1 – 68.2 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Long-Range | Storm Lynx 2H Crossbow | 0.716 | 0.686 – 0.824 | 0.54 – 4.861 | 460.4 | 93% / 2% | 18 | 0 | 0 – 0 | 531 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Long-Range | Storm Lynx 2H Crossbow | 0.713 | 0.682 – 0.818 | 0.538 – 5.423 | 458.2 | 93% / 2% | 15 | 0 | 0 – 0 | 533 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Long-Range | Storm Lynx 2H Crossbow | 0.721 | 0.692 – 0.832 | 0.543 – 5.92 | 463.7 | 93% / 1% | 7 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Long-Range | Storm Lynx 2H Crossbow | 1.38 | 1.32 – 1.575 | 1.046 – 4.947 | 443.4 | 93% / 2% | 58 | 0 | 0 – 0.1 | 548 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Long-Range | Storm Lynx 2H Crossbow | 1.373 | 1.313 – 1.566 | 1.041 – 5.539 | 441.2 | 93% / 2% | 30 | 0 | 0 – 0 | 550 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Long-Range | Storm Lynx 2H Crossbow | 1.66 | 1.593 – 1.882 | 1.265 – 5.095 | 426.9 | 92% / 3% | 73 | 0.1 | 0 – 0.1 | 565 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Long-Range | Storm Lynx 2H Crossbow | 2.001 | 1.919 – 2.272 | 1.523 – 6.182 | 428.9 | 92% / 3% | 39 | 0 | 0 – 0 | 563 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Long-Range | Storm Lynx 2H Crossbow | 1.615 | 1.554 – 1.832 | 1.24 – 4.993 | 415.4 | 89% / 4% | 219 | 0.1 | 0.1 – 0.2 | 577 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Long-Range | Storm Lynx 2H Crossbow | 2.257 | 2.167 – 2.545 | 1.734 – 5.104 | 414.6 | 91% / 4% | 140 | 0.1 | 0.1 – 0.1 | 577 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Long-Range | Storm Lynx 2H Crossbow | 1.928 | 1.855 – 2.188 | 1.483 – 5.566 | 413.2 | 89% / 6% | 276 | 0.2 | 0.1 – 0.2 | 579 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Long-Range | Storm Lynx 2H Crossbow | 3.896 | 3.798 – 4.277 | 3.15 – 5.601 | 313.1 | 89% / 6% | 377 | 0.2 | 0.2 – 0.3 | 681 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Long-Range | Storm Lynx 2H Crossbow | 2.384 | 2.316 – 2.685 | 1.848 – 5.216 | 383.1 | 88% / 5% | 286 | 0.2 | 0.1 – 0.3 | 609 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Long-Range | Storm Lynx 2H Crossbow | 2.222 | 2.141 – 2.517 | 1.715 – 6.17 | 408.2 | 89% / 5% | 154 | 0.1 | 0.1 – 0.1 | 584 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Storm Lynx 2H Crossbow | 3.705 | 3.599 – 4.152 | 2.873 – 6.556 | 366.4 | 89% / 6% | 356 | 0.2 | 0.2 – 0.3 | 626 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Storm Lynx 2H Crossbow | 3.002 | 2.919 – 3.393 | 2.329 – 5.639 | 386 | 87% / 12% | 1,664 | 1.1 | 0.8 – 1.5 | 606 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Long-Range | Storm Lynx 2H Crossbow | 3.501 | 3.407 – 3.918 | 2.825 – 5.891 | 321.5 | 81% / 11% | 2,513 | 1.6 | 1.2 – 2.2 | 672 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Long-Range | Storm Lynx 2H Crossbow | 3.757 | 3.656 – 4.166 | 3.031 – 5.755 | 322.1 | 88% / 8% | 963 | 0.6 | 0.5 – 0.8 | 672 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Long-Range | Storm Lynx 2H Crossbow | 2.788 | 2.707 – 3.149 | 2.199 – 5.137 | 358.4 | 84% / 1% | 1,944 | 1.2 | 0.9 – 1.7 | 635 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Storm Lynx 2H Crossbow | 5.367 | 5.253 – 5.81 | 4.413 – 7.237 | 230 | 86% / 1% | 1,215 | 0.8 | 0.6 – 1 | 766 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Long-Range | Storm Lynx 2H Crossbow | 4.045 | 3.951 – 4.44 | 3.278 – 5.749 | 273.7 | 73% / 14% | 4,511 | 2.9 | 2.3 – 3.8 | 721 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Long-Range | Storm Lynx 2H Crossbow | 4.434 | 4.321 – 4.962 | 3.582 – 6.744 | 316.7 | 84% / 1% | 1,281 | 0.8 | 0.6 – 1.1 | 677 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Long-Range | Storm Lynx 2H Crossbow | 3.733 | 3.612 – 4.197 | 2.977 – 6.487 | 342.9 | 84% / 1% | 1,521 | 1 | 0.8 – 1.3 | 650 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Long-Range | Storm Lynx 2H Crossbow | 2.971 | 2.894 – 3.325 | 2.399 – 5.244 | 318.3 | 73% / 16% | 3,494 | 2.2 | 1.7 – 3.1 | 676 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Storm Lynx 2H Crossbow | 4.604 | 4.51 – 5.024 | 3.752 – 6.512 | 257.4 | 81% / 2% | 8,299 | 5.3 | 4.2 – 7 | 738 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Long-Range | Storm Lynx 2H Crossbow | 4.533 | 4.451 – 4.928 | 3.712 – 6.215 | 242.8 | 76% / 19% | 5,838 | 3.8 | 2.9 – 4.9 | 752 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Long-Range | Storm Lynx 2H Crossbow | 3.637 | 3.525 – 4.077 | 2.923 – 6.364 | 334 | 82% / 12% | 2,374 | 1.5 | 1.2 – 2.1 | 660 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Long-Range | Storm Lynx 2H Crossbow | 4.215 | 4.157 – 4.565 | 3.481 – 5.829 | 216.8 | 77% / 14% | 4,214 | 2.7 | 2.1 – 3.5 | 779 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Long-Range | Storm Lynx 2H Crossbow | 3.598 | 4.02 – 4.586 | 3.234 – 6.03 | 185 | 86% / 21% | 3,936 | 2.5 | 1.9 – 3.2 | 811 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Long-Range | Storm Lynx 2H Crossbow | 4.061 | 4.001 – 4.38 | 3.38 – 5.568 | 193.4 | 71% / 16% | 9,691 | 6.2 | 4.9 – 8.1 | 803 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Long-Range | Storm Lynx 2H Crossbow | 3.869 | 3.815 – 4.19 | 3.196 – 5.434 | 216.3 | 72% / 14% | 5,776 | 3.7 | 2.9 – 4.9 | 780 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Storm Lynx 2H Crossbow | 5.159 | 5.039 – 5.535 | 4.248 – 6.661 | 221.1 | 89% / 14% | 6,252 | 4 | 3.2 – 5.3 | 775 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Long-Range | Storm Lynx 2H Crossbow | 1.359 | 1.442 – 1.783 | 1.187 – 6.198 | 58.2 | 79% / 15% | 4,906 | 3.1 | 2.2 – 4.1 | 941 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Long-Range | Storm Lynx 2H Crossbow | 4.68 | 4.599 – 5.03 | 3.892 – 6.109 | 188.1 | 7% / 23% | 11,750 | 7.5 | 5.9 – 9.9 | 808 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Long-Range | Storm Lynx 2H Crossbow | 3.892 | 3.838 – 4.182 | 3.245 – 5.091 | 166.8 | 63% / 16% | 9,824 | 6.3 | 4.9 – 8.2 | 830 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Long-Range | Storm Lynx 2H Crossbow | 4.978 | 4.895 – 5.412 | 4.096 – 7.016 | 237 | 78% / 15% | 3,938 | 2.5 | 2 – 3.3 | 758 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Long-Range | Storm Lynx 2H Crossbow | 4.213 | 4.155 – 4.577 | 3.491 – 5.89 | 208.4 | 69% / 22% | 7,871 | 5.1 | 4 – 6.6 | 788 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Long-Range | Storm Lynx 2H Crossbow | 4.497 | 4.416 – 4.821 | 3.743 – 5.71 | 180.7 | 72% / 17% | 6,541 | 4.2 | 3.3 – 5.5 | 816 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Long-Range | Storm Lynx 2H Crossbow | 4.371 | 4.294 – 4.699 | 3.634 – 5.888 | 187.3 | 68% / 24% | 9,388 | 6 | 4.8 – 7.9 | 809 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Storm Lynx 2H Crossbow | 5.324 | 5.242 – 5.745 | 4.413 – 7.218 | 207.4 | 78% / 18% | 9,866 | 6.3 | 5 – 8.3 | 788 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Long-Range | Storm Lynx 2H Crossbow | 4.489 | 4.432 – 4.687 | 3.721 – 5.232 | 70.4 | 57% / 33% | 17,903 | 11.5 | 9.2 – 15 | 928 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Storm Lynx 2H Crossbow | 5.551 | 5.475 – 5.897 | 4.612 – 6.759 | 134.7 | 73% / 32% | 18,135 | 11.7 | 9.2 – 15.1 | 863 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Long-Range | Storm Lynx 2H Crossbow | 3.914 | 3.857 – 4.205 | 3.258 – 5.243 | 179.7 | 66% / 17% | 9,454 | 6.1 | 4.8 – 7.9 | 817 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Storm Lynx 2H Crossbow | 5.266 | 5.168 – 5.649 | 4.378 – 6.666 | 188.1 | 77% / 28% | 16,333 | 10.5 | 8.3 – 13.7 | 808 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Long-Range | Storm Lynx 2H Crossbow | 1.292 | 1.364 – 1.662 | 1.123 – 4.954 | 66.5 | 67% / 25% | 17,885 | 11.5 | 8.2 – 14.8 | 932 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Long-Range | Storm Lynx 2H Crossbow | 5.277 | 5.196 – 5.681 | 4.391 – 6.999 | 193.8 | 74% / 18% | 5,812 | 3.7 | 2.9 – 4.9 | 802 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Long-Range | Storm Lynx 2H Crossbow | 2.983 | 3.369 – 4.346 | 2.695 – 5.764 | 106.5 | 78% / 16% | 6,429 | 4.1 | 3.1 – 5.2 | 891 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Long-Range | Storm Lynx 2H Crossbow | 4.939 | 4.864 – 5.277 | 4.119 – 6.234 | 167.1 | 7% / 25% | 9,941 | 6.4 | 5 – 8.3 | 830 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Long-Range | Storm Lynx 2H Crossbow | 4.279 | 4.213 – 4.556 | 3.561 – 5.369 | 144.8 | 65% / 17% | 10,373 | 6.7 | 5.3 – 8.7 | 852 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Long-Range | Storm Lynx 2H Crossbow | 1.157 | 1.227 – 1.444 | 1.014 – 4.282 | 53.1 | 62% / 18% | 15,838 | 10.2 | 7.5 – 13.2 | 946 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Long-Range | Storm Lynx 2H Crossbow | 4.115 | 4.076 – 4.378 | 3.429 – 5.175 | 126 | 56% / 33% | 21,845 | 14 | 11.1 – 18.2 | 872 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Long-Range | Storm Lynx 2H Crossbow | 1.315 | 1.396 – 1.599 | 1.15 – 4.849 | 45.7 | 66% / 21% | 13,140 | 8.4 | 6.3 – 10.9 | 953 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Long-Range | Storm Lynx 2H Crossbow | 3.998 | 3.941 – 4.254 | 3.325 – 5.003 | 142.8 | 6% / 19% | 11,167 | 7.2 | 5.7 – 9.3 | 854 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Long-Range | Storm Lynx 2H Crossbow | 1.27 | 1.348 – 1.53 | 1.11 – 4.689 | 49.5 | 64% / 22% | 21,944 | 14.1 | 10.4 – 18.3 | 950 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Long-Range | Storm Lynx 2H Crossbow | 4.904 | 4.837 – 5.168 | 4.06 – 5.864 | 97 | 67% / 24% | 16,772 | 10.8 | 8.6 – 13.9 | 901 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Long-Range | Storm Lynx 2H Crossbow | 5.009 | 4.932 – 5.321 | 4.167 – 6.12 | 143.1 | 67% / 29% | 20,450 | 13.2 | 10.4 – 17.1 | 854 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Long-Range | Storm Lynx 2H Crossbow | 2.518 | 2.514 – 2.707 | 2.095 – 3.37 | 115.6 | 36% / 3% | 28,708 | 18.5 | 14.6 – 23.8 | 882 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Long-Range | Storm Lynx 2H Crossbow | 4.39 | 4.337 – 4.657 | 3.653 – 5.351 | 122.7 | 63% / 23% | 15,723 | 10.1 | 8 – 13.1 | 875 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Long-Range | Storm Lynx 2H Crossbow | 1.124 | 1.121 – 1.2 | 0.936 – 1.38 | 36.1 | 15% / 2% | 19,659 | 12.6 | 10.2 – 16.6 | 963 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Long-Range | Storm Lynx 2H Crossbow | 1.401 | 1.486 – 1.746 | 1.228 – 5.878 | 51.5 | 71% / 22% | 16,242 | 10.4 | 7.6 – 13.5 | 948 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Storm Lynx 2H Crossbow | 4.138 | 4.051 – 4.529 | 3.359 – 5.982 | 266 | 71% / 25% | 17,106 | 11 | 8.5 – 14.5 | 729 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Long-Range | Storm Lynx 2H Crossbow | 3.757 | 4.251 – 5.388 | 3.403 – 7.163 | 100.6 | 79% / 22% | 9,523 | 6.1 | 4.6 – 7.8 | 897 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Long-Range | Storm Lynx 2H Crossbow | 3.774 | 3.736 – 3.995 | 3.132 – 4.648 | 103.2 | 54% / 21% | 19,540 | 12.6 | 9.9 – 16.2 | 895 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Storm Lynx 2H Crossbow | 5.333 | 5.24 – 5.572 | 4.39 – 6.276 | 92.7 | 65% / 43% | 39,112 | 25.1 | 19.9 – 32.5 | 906 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Storm Lynx 2H Crossbow | 5.734 | 5.647 – 6.114 | 4.772 – 7.205 | 144.6 | 73% / 24% | 11,337 | 7.3 | 5.8 – 9.4 | 853 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Long-Range | Storm Lynx 2H Crossbow | 3.822 | 3.784 – 4.037 | 3.172 – 4.69 | 102.4 | 5% / 33% | 31,570 | 20.3 | 16.1 – 26.2 | 896 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Long-Range | Storm Lynx 2H Crossbow | 1.006 | 1.066 – 1.22 | 0.874 – 4.128 | 33.1 | 55% / 22% | 21,904 | 14.1 | 10.6 – 18.4 | 966 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Storm Lynx 2H Crossbow | 5.167 | 5.094 – 5.465 | 4.29 – 6.235 | 116.5 | 67% / 41% | 35,542 | 22.9 | 18.1 – 29.5 | 881 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Long-Range | Storm Lynx 2H Crossbow | 2.212 | 2.471 – 3.949 | 1.992 – 5.197 | 54.7 | 66% / 25% | 29,603 | 19 | 14.6 – 24.6 | 944 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Long-Range | Storm Lynx 2H Crossbow | 5.996 | 5.909 – 6.293 | 4.944 – 7.114 | 96.4 | 68% / 24% | 19,044 | 12.2 | 9.7 – 15.8 | 902 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Long-Range | Storm Lynx 2H Crossbow | 4.342 | 4.283 – 4.592 | 3.589 – 5.227 | 91.5 | 61% / 31% | 23,663 | 15.2 | 12.1 – 19.7 | 907 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Storm Lynx 2H Crossbow | 3.445 | 3.852 – 5.041 | 3.114 – 6.658 | 80.5 | 77% / 43% | 31,840 | 20.5 | 15.6 – 26.3 | 918 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Long-Range | Storm Lynx 2H Crossbow | 2.745 | 3.073 – 4.028 | 2.474 – 5.229 | 70.6 | 67% / 25% | 24,508 | 15.8 | 12.1 – 20.3 | 928 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Long-Range | Storm Lynx 2H Crossbow | 4.374 | 4.794 – 5.367 | 3.958 – 6.878 | 89.3 | 73% / 3% | 27,083 | 17.4 | 13.4 – 22.4 | 909 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Long-Range | Storm Lynx 2H Crossbow | 1.271 | 1.336 – 1.485 | 1.101 – 4.013 | 26.8 | 49% / 26% | 32,138 | 20.7 | 16.1 – 27 | 973 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Long-Range | Storm Lynx 2H Crossbow | 1.879 | 1.99 – 2.231 | 1.637 – 6.469 | 39.6 | 7% / 28% | 26,877 | 17.3 | 13.1 – 22.5 | 960 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Long-Range | Storm Lynx 2H Crossbow | 1.31 | 1.377 – 1.535 | 1.136 – 4.38 | 27.6 | 49% / 4% | 39,007 | 25.1 | 19.4 – 32.7 | 972 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Storm Lynx 2H Crossbow | 5.726 | 5.669 – 6.074 | 4.774 – 6.986 | 122.7 | 7% / 28% | 23,003 | 14.8 | 11.7 – 19.1 | 875 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Long-Range | Storm Lynx 2H Crossbow | 2.991 | 2.964 – 3.134 | 2.464 – 3.484 | 35 | 42% / 38% | 38,462 | 24.7 | 19.9 – 32.5 | 964 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Long-Range | Storm Lynx 2H Crossbow | 3.157 | 3.131 – 3.347 | 2.63 – 3.764 | 59.7 | 42% / 33% | 46,133 | 29.7 | 23.9 – 38.5 | 939 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Long-Range | Storm Lynx 2H Crossbow | 1.683 | 1.779 – 2.003 | 1.462 – 6.005 | 33.8 | 64% / 28% | 29,120 | 18.7 | 14.3 – 24.4 | 966 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Long-Range | Storm Lynx 2H Crossbow | 3.177 | 3.145 – 3.355 | 2.634 – 3.802 | 68.1 | 43% / 27% | 33,313 | 21.4 | 17.2 – 27.9 | 931 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Storm Lynx 2H Crossbow | 4.519 | 4.464 – 4.744 | 3.745 – 5.324 | 68.3 | 55% / 54% | 65,807 | 42.3 | 34 – 55 | 930 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Long-Range | Storm Lynx 2H Crossbow | 3.002 | 2.978 – 3.171 | 2.496 – 3.559 | 55.1 | 36% / 49% | 62,752 | 40.3 | 32.4 – 52.5 | 944 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Storm Lynx 2H Crossbow | 2.551 | 2.828 – 4.799 | 2.295 – 6.22 | 47.5 | 71% / 56% | 67,914 | 43.7 | 33.5 – 56.3 | 952 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Long-Range | Storm Lynx 2H Crossbow | 2.991 | 2.969 – 3.162 | 2.484 – 3.54 | 52 | 36% / 51% | 61,863 | 39.8 | 32 – 51.9 | 947 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Storm Lynx 2H Crossbow | 4.814 | 4.743 – 5.032 | 3.973 – 5.689 | 84.8 | 6% / 49% | 60,756 | 39.1 | 31.1 – 50.7 | 914 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Long-Range | Storm Lynx 2H Crossbow | 2.285 | 2.266 – 2.405 | 1.892 – 2.689 | 37.2 | 3% / 33% | 43,330 | 27.9 | 22.4 – 36.5 | 962 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Long-Range | Storm Lynx 2H Crossbow | 5.154 | 5.085 – 5.412 | 4.257 – 6.15 | 82.8 | 59% / 32% | 28,186 | 18.1 | 14.4 – 23.6 | 916 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Long-Range | Storm Lynx 2H Crossbow | 2.236 | 2.22 – 2.354 | 1.851 – 2.636 | 33.4 | 29% / 34% | 55,287 | 35.5 | 28.6 – 46.6 | 966 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Long-Range | Storm Lynx 2H Crossbow | 1.509 | 1.49 – 1.579 | 1.239 – 1.767 | 15.9 | 2% / 3% | 46,573 | 29.9 | 24.2 – 39.3 | 984 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Long-Range | Storm Lynx 2H Crossbow | 1.662 | 1.831 – 4.268 | 1.489 – 5.51 | 27.4 | 68% / 4% | 52,432 | 33.7 | 25.9 – 43.2 | 972 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Long-Range | Storm Lynx 2H Crossbow | 2.906 | 2.881 – 3.06 | 2.406 – 3.427 | 45 | 39% / 3% | 41,373 | 26.6 | 21.4 – 34.8 | 954 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Long-Range | Storm Lynx 2H Crossbow | 5.103 | 5.037 – 5.337 | 4.23 – 5.988 | 74.5 | 58% / 34% | 32,588 | 20.9 | 16.8 – 27.3 | 924 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Long-Range | Storm Lynx 2H Crossbow | 4.165 | 4.124 – 4.357 | 3.467 – 4.85 | 57.6 | 55% / 36% | 52,476 | 33.7 | 27.1 – 43.9 | 941 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Long-Range | Storm Lynx 2H Crossbow | 5.013 | 4.952 – 5.257 | 4.16 – 5.888 | 65.8 | 57% / 35% | 34,400 | 22.1 | 17.8 – 28.7 | 933 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Long-Range | Storm Lynx 2H Crossbow | 2.253 | 2.235 – 2.365 | 1.861 – 2.638 | 31.8 | 29% / 36% | 67,218 | 43.2 | 34.7 – 56.7 | 968 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Long-Range | Storm Lynx 2H Crossbow | 4.893 | 4.846 – 5.139 | 4.06 – 5.74 | 50.3 | 56% / 35% | 36,745 | 23.6 | 19 – 30.8 | 949 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Storm Lynx 2H Crossbow | 0.818 | 0.904 – 3.713 | 0.727 – 4.888 | 5.3 | 63% / 49% | 59,248 | 38.1 | 30.6 – 49.5 | 995 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Storm Lynx 2H Crossbow | 4.845 | 4.795 – 5.088 | 4.028 – 5.703 | 62.9 | 55% / 42% | 51,177 | 32.9 | 26.5 – 42.7 | 936 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Long-Range | Storm Lynx 2H Crossbow | 3.53 | 3.469 – 3.672 | 2.879 – 4.09 | 12.1 | 41% / 5% | 54,528 | 35.1 | 28.3 – 45.9 | 988 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Storm Lynx 2H Crossbow | 3.629 | 3.595 – 3.802 | 2.992 – 4.227 | 35.9 | 44% / 63% | 96,406 | 62 | 49.8 – 81.3 | 963 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Storm Lynx 2H Crossbow | 5.027 | 4.949 – 5.253 | 4.156 – 5.914 | 80.8 | 63% / 58% | 88,198 | 56.7 | 45.2 – 73.9 | 918 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Storm Lynx 2H Crossbow | 1.638 | 1.714 – 1.9 | 1.416 – 5.035 | 22.6 | 52% / 44% | 62,632 | 40.3 | 31.8 – 52.5 | 977 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Long-Range | Storm Lynx 2H Crossbow | 5.22 | 5.168 – 5.461 | 4.347 – 6.079 | 58.4 | 59% / 44% | 79,894 | 51.4 | 41.3 – 66.8 | 940 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Storm Lynx 2H Crossbow | 0.505 | 0.559 – 3.685 | 0.449 – 4.851 | 3 | 62% / 47% | 97,960 | 63 | 50.6 – 81.8 | 997 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Storm Lynx 2H Crossbow | 1.757 | 1.843 – 2.038 | 1.52 – 5.459 | 25.1 | 58% / 41% | 53,485 | 34.4 | 27.1 – 44.9 | 974 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Long-Range | Storm Lynx 2H Crossbow | 3.151 | 3.432 – 3.846 | 2.844 – 4.896 | 45.5 | 55% / 57% | 80,082 | 51.5 | 40.8 – 66.8 | 954 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Long-Range | Storm Lynx 2H Crossbow | 2.68 | 2.655 – 2.82 | 2.219 – 3.141 | 39.1 | 36% / 41% | 61,666 | 39.6 | 31.8 – 52 | 960 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Storm Lynx 2H Crossbow | 4.292 | 4.253 – 4.495 | 3.539 – 5.017 | 36.8 | 49% / 48% | 77,280 | 49.7 | 39.9 – 65.2 | 962 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Long-Range | Storm Lynx 2H Crossbow | 2.045 | 2.018 – 2.134 | 1.676 – 2.384 | 17.5 | 25% / 63% | 105,815 | 68 | 55 – 89.3 | 982 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Long-Range | Storm Lynx 2H Crossbow | 1.851 | 1.826 – 1.929 | 1.512 – 2.157 | 15.9 | 25% / 75% | 162,190 | 104.3 | 84.3 – 136.9 | 984 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Long-Range | Storm Lynx 2H Crossbow | 3.184 | 3.497 – 4.182 | 2.861 – 5.412 | 44.5 | 61% / 56% | 99,452 | 63.9 | 50.6 – 82.8 | 955 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Long-Range | Storm Lynx 2H Crossbow | 2.039 | 2.123 – 2.343 | 1.758 – 4.764 | 17.5 | 48% / 49% | 26,887 | 17.3 | 13.8 – 22.6 | 982 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Storm Lynx 2H Crossbow | 5.996 | 5.917 – 6.255 | 4.987 – 6.989 | 61.7 | 76% / 66% | 130,567 | 83.9 | 67.5 – 108.9 | 937 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Long-Range | Storm Lynx 2H Crossbow | 2.547 | 2.522 – 2.67 | 2.102 – 2.972 | 27.3 | 34% / 43% | 99,635 | 64 | 51.6 – 83.7 | 972 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Storm Lynx 2H Crossbow | 1.002 | 1.106 – 3.689 | 0.894 – 4.818 | 10.3 | 6% / 49% | 86,138 | 55.4 | 43.5 – 71.6 | 990 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Long-Range | Storm Lynx 2H Crossbow | 2.715 | 2.683 – 2.833 | 2.232 – 3.168 | 24.9 | 37% / 5% | 102,805 | 66.1 | 53.2 – 86.5 | 975 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Long-Range | Storm Lynx 2H Crossbow | 0.921 | 1.062 – 1.56 | 0.851 – 2.117 | 3.3 | 34% / 52% | 110,849 | 71.3 | 57.4 – 93.1 | 997 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Long-Range | Storm Lynx 2H Crossbow | 1.945 | 2.016 – 2.218 | 1.671 – 3.672 | 9.1 | 42% / 58% | 104,568 | 67.2 | 54.3 – 87.9 | 991 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Long-Range | Storm Lynx 2H Crossbow | 1.506 | 1.575 – 1.749 | 1.301 – 4.518 | 20.2 | 48% / 43% | 71,436 | 45.9 | 36.5 – 59.9 | 979 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Storm Lynx 2H Crossbow | 5.349 | 5.283 – 5.576 | 4.391 – 6.206 | 49.1 | 61% / 51% | 105,049 | 67.5 | 54.2 – 88.2 | 950 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | Storm Lynx 2H Crossbow | 2.833 | 2.805 – 2.971 | 2.34 – 3.306 | 24.6 | 35% / 69% | 133,249 | 85.7 | 69 – 112.1 | 975 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Long-Range | Storm Lynx 2H Crossbow | 2.743 | 2.715 – 2.874 | 2.264 – 3.203 | 23.1 | 35% / 65% | 153,253 | 98.5 | 79.5 – 129 | 976 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Long-Range | Storm Lynx 2H Crossbow | 1.724 | 1.702 – 1.799 | 1.413 – 2.013 | 15 | 24% / 52% | 105,291 | 67.7 | 54.7 – 88.9 | 985 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Long-Range | Storm Lynx 2H Crossbow | 3.191 | 3.156 – 3.326 | 2.616 – 3.721 | 26.5 | 37% / 51% | 92,613 | 59.5 | 47.9 – 77.8 | 973 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Long-Range | Storm Lynx 2H Crossbow | 2.455 | 2.42 – 2.56 | 2.006 – 2.851 | 19.1 | 34% / 53% | 114,509 | 73.6 | 59.6 – 96.5 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Long-Range | Storm Lynx 2H Crossbow | 1.378 | 1.357 – 1.437 | 1.123 – 1.602 | 10.4 | 19% / 48% | 112,401 | 72.3 | 58.4 – 94.6 | 989 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Storm Lynx 2H Crossbow | 2.626 | 2.588 – 2.737 | 2.145 – 3.049 | 19.3 | 33% / 7% | 142,087 | 91.3 | 73.9 – 119.8 | 980 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Long-Range | Storm Lynx 2H Crossbow | 1.327 | 1.308 – 1.384 | 1.081 – 1.54 | 8.8 | 19% / 5% | 117,863 | 75.8 | 61.2 – 99.1 | 991 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Long-Range | Storm Lynx 2H Crossbow | 1.662 | 1.639 – 1.732 | 1.356 – 1.93 | 13.6 | 23% / 44% | 109,009 | 70.1 | 56.6 – 91.9 | 986 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Long-Range | Storm Lynx 2H Crossbow | 1.613 | 1.588 – 1.681 | 1.315 – 1.871 | 10.6 | 2% / 68% | 149,971 | 96.4 | 77.9 – 126.2 | 989 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Long-Range | Storm Lynx 2H Crossbow | 2.899 | 2.859 – 3.023 | 2.369 – 3.374 | 19.1 | 34% / 54% | 110,149 | 70.8 | 57.3 – 92.9 | 980 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Long-Range | Storm Lynx 2H Crossbow | 2.35 | 2.318 – 2.454 | 1.925 – 2.737 | 18.6 | 3% / 62% | 131,803 | 84.7 | 68.6 – 111.2 | 981 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Storm Lynx 2H Crossbow | 2.23 | 2.187 – 2.317 | 1.813 – 2.588 | 4.3 | 29% / 75% | 150,345 | 96.7 | 78 – 126.4 | 996 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Long-Range | Storm Lynx 2H Crossbow | 4.078 | 4.025 – 4.24 | 3.344 – 4.747 | 31.2 | 48% / 51% | 102,880 | 66.1 | 53.2 – 86.7 | 968 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Long-Range | Storm Lynx 2H Crossbow | 1.537 | 1.517 – 1.61 | 1.259 – 1.803 | 11.8 | 22% / 45% | 117,625 | 75.6 | 61.1 – 99.1 | 988 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Long-Range | Storm Lynx 2H Crossbow | 2.453 | 2.41 – 2.547 | 1.998 – 2.844 | 8.5 | 3% / 62% | 111,281 | 71.5 | 57.8 – 93.5 | 991 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.687 | 1.663 – 1.758 | 1.376 – 1.96 | 12.4 | 24% / 45% | 119,136 | 76.6 | 61.9 – 100.4 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.506 | 1.486 – 1.577 | 1.235 – 1.765 | 13.1 | 19% / 69% | 199,336 | 128.2 | 103.6 – 168.1 | 987 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Long-Range | Storm Lynx 2H Crossbow | 0 | 0 – 2.767 | 0 – 3.628 | — | 48% / 63% |  |  | 63 – 104.7 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Storm Lynx 2H Crossbow | 0.633 | 0.7 – 1.803 | 0.563 – 2.387 | 4.9 | 31% / 57% | 126,453 | 81.3 | 65.5 – 106 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Storm Lynx 2H Crossbow | 2.392 | 2.347 – 2.486 | 1.947 – 2.774 | 7.3 | 3% / 72% | 139,793 | 89.9 | 72.5 – 117.5 | 992 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Storm Lynx 2H Crossbow | 3.358 | 3.321 – 3.504 | 2.765 – 3.918 | 27.7 | 39% / 57% | 87,727 | 56.4 | 45.4 – 73.8 | 972 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Long-Range | Storm Lynx 2H Crossbow | 1.548 | 1.527 – 1.615 | 1.264 – 1.799 | 13.4 | 21% / 56% | 142,628 | 91.7 | 74.1 – 120.3 | 986 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Storm Lynx 2H Crossbow | 2.473 | 2.442 – 2.583 | 2.035 – 2.889 | 22.7 | 31% / 72% | 154,737 | 99.5 | 80.3 – 130.3 | 977 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Storm Lynx 2H Crossbow | 1.842 | 1.818 – 1.92 | 1.507 – 2.15 | 15.2 | 23% / 68% | 175,073 | 112.5 | 91 – 147.8 | 984 Jadestone Bolts | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Long-Range | Storm Lynx 2H Crossbow | 2.14 | 2.111 – 2.234 | 1.749 – 2.494 | 18.1 | 3% / 58% | 130,653 | 84 | 68 – 110.2 | 982 Jadestone Bolts | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Long-Range | Storm Lynx 2H Crossbow | 1.238 | 1.222 – 1.296 | 1.014 – 1.452 | 11 | 17% / 52% | 119,210 | 76.6 | 61.9 – 100.3 | 989 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Storm Lynx 2H Crossbow | 2.112 | 2.343 – 3.862 | 1.892 – 5.084 | 21.7 | 59% / 69% | 134,621 | 86.5 | 68.7 – 112.4 | 978 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Storm Lynx 2H Crossbow | 2.442 | 2.699 – 4.64 | 2.188 – 6.027 | 24.5 | 64% / 53% | 95,003 | 61.1 | 48.3 – 79 | 975 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Storm Lynx 2H Crossbow | 3.204 | 3.174 – 3.36 | 2.645 – 3.74 | 25.9 | 38% / 59% | 137,415 | 88.3 | 71.1 – 115.5 | 974 Jadestone Bolts | 0 | Kelsarin Wastes |
| Krakeling | 94 | Long-Range | Storm Lynx 2H Crossbow | 2.09 | 2.05 – 2.172 | 1.703 – 2.421 | 10.5 | 3% / 57% | 118,692 | 76.3 | 61.6 – 99.9 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.062 | 1.171 – 3.439 | 0.947 – 4.487 | 10.3 | 59% / 54% | 114,808 | 73.8 | 58.5 – 95.5 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Long-Range | Storm Lynx 2H Crossbow | 0.998 | 1.101 – 2.721 | 0.89 – 3.582 | 9.4 | 41% / 67% | 133,092 | 85.6 | 68.7 – 111.3 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.899 | 2.094 – 4.508 | 1.701 – 5.896 | 16.5 | 63% / 54% | 79,502 | 51.1 | 40.3 – 66.3 | 983 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.195 | 1.173 – 1.242 | 0.972 – 1.386 | 6.2 | 17% / 54% | 142,821 | 91.8 | 74.1 – 120.1 | 994 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Long-Range | Storm Lynx 2H Crossbow | 2.59 | 2.557 – 2.701 | 2.119 – 3.024 | 15.9 | 31% / 58% | 131,552 | 84.6 | 68.4 – 111.1 | 984 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Storm Lynx 2H Crossbow | 1.778 | 1.75 – 1.85 | 1.449 – 2.063 | 10.6 | 23% / 69% | 136,447 | 87.7 | 70.9 – 114.8 | 989 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Long-Range | Storm Lynx 2H Crossbow | 2.598 | 2.557 – 2.705 | 2.119 – 3.014 | 12.8 | 3% / 59% | 116,633 | 75 | 60.6 – 98.3 | 987 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Storm Lynx 2H Crossbow | 2.723 | 2.666 – 2.816 | 2.21 – 3.158 | 1.8 | 33% / 66% | 80,242 | 51.6 | 41.6 – 67.4 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |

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
