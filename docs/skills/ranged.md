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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất). Level: mọi skill combat = mốc (style level = combat level), đồ đổi theo mốc mỗi 10 level. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, style).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Normal Bow | 0.468 | 0.46 – 0.505 | 0.387 – 0.626 | 210.4 | 62% / 55% | 2,920 | 251.5 | 198.4 – 328.3 | 943 Stone Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Normal Bow | 0.454 | 0.448 – 0.492 | 0.376 – 0.633 | 204.2 | 54% / 63% | 3,810 | 328.2 | 259.2 – 429 | 950 Stone Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Normal Bow | 0.504 | 0.497 – 0.546 | 0.414 – 0.701 | 226.6 | 56% / 6% | 3,860 | 332.5 | 261.4 – 436.5 | 923 Stone Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Normal Bow | 0.407 | 0.402 – 0.43 | 0.336 – 0.494 | 91.6 | 41% / 68% | 7,900 | 680.5 | 539.1 – 879.2 | 1,088 Stone Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Normal Bow | 0.434 | 0.428 – 0.457 | 0.359 – 0.526 | 97.6 | 39% / 74% | 6,521 | 561.8 | 445.7 – 723.8 | 1,081 Stone Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Normal Bow | 0.392 | 0.388 – 0.413 | 0.325 – 0.469 | 70.5 | 39% / 72% | 7,886 | 679.4 | 544.6 – 884.4 | 1,114 Stone Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Normal Bow | 0.387 | 0.383 – 0.409 | 0.322 – 0.459 | 58 | 3% / 78% | 12,674 | 1,091.8 | 877.8 – 1,419.2 | 1,129 Stone Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Normal Bow | 0.123 | 0.122 – 0.13 | 0.102 – 0.145 | 22.2 | 15% / 81% | 19,374 | 1,669 | 1,347.5 – 2,186 | 1,173 Stone Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Normal Bow | 0.215 | 0.213 – 0.226 | 0.178 – 0.252 | 27.7 | 26% / 78% | 11,872 | 1,022.7 | 823.1 – 1,337.3 | 1,166 Stone Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Normal Bow | 0.137 | 0.136 – 0.144 | 0.113 – 0.161 | 20.6 | 15% / 86% | 24,213 | 2,085.9 | 1,686.5 – 2,718.1 | 1,175 Stone Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Normal Bow | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 3.6 | 18% / 84% | 18,917 | 1,629.7 | 1,314.3 – 2,127.6 | 1,196 Stone Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Normal Bow | 0.103 | 0.102 – 0.108 | 0.084 – 0.12 | 11.6 | 13% / 82% | 20,768 | 1,789.1 | 1,445.9 – 2,336.8 | 1,186 Stone Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Normal Bow | 0.157 | 0.155 – 0.164 | 0.129 – 0.183 | 20.1 | 16% / 86% | 26,778 | 2,306.9 | 1,865.9 – 3,006.9 | 1,175 Stone Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Normal Bow | 0.11 | 0.108 – 0.114 | 0.089 – 0.127 | 7.6 | 13% / 88% | 39,631 | 3,414.1 | 2,756 – 4,448.9 | 1,191 Stone Arrows | 236.26 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Normal Bow | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 5.7 | 8% / 9% | 64,343 | 5,543 | 4,472.6 – 7,136.4 | 1,193 Stone Arrows | 406.81 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Normal Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 2.9 | 6% / 9% | 99,126 | 8,539.5 | 6,886 – 11,022.2 | 1,196 Stone Arrows | 626.33 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Normal Bow | 0.106 | 0.105 – 0.111 | 0.086 – 0.123 | 6.4 | 14% / 87% | 35,828 | 3,086.5 | 2,490.9 – 4,023.7 | 1,192 Stone Arrows | 176.95 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Normal Bow | 0.051 | 0.051 – 0.054 | 0.042 – 0.06 | 4.6 | 9% / 88% | 62,975 | 5,425.2 | 4,376.4 – 7,073.1 | 1,194 Stone Arrows | 393.46 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Normal Bow | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 1.2 | 9% / 9% | 57,298 | 4,936.1 | 3,978.7 – 6,381.4 | 1,199 Stone Arrows | 359.11 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Normal Bow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 1.1 | 4% / 91% | 110,322 | 9,504.1 | 7,660.6 – 12,254.1 | 1,199 Stone Arrows | 708.55 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Normal Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 2.9 | 8% / 9% | 62,440 | 5,379.1 | 4,337.5 – 6,943 | 1,196 Stone Arrows | 401.02 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Normal Bow | 0.057 | 0.056 – 0.06 | 0.046 – 0.067 | 3.7 | 8% / 9% | 77,200 | 6,650.6 | 5,363.8 – 8,578 | 1,196 Stone Arrows | 491.76 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Normal Bow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 1.9 | 4% / 91% | 74,549 | 6,422.3 | 5,177.4 – 8,262.4 | 1,198 Stone Arrows | 466.39 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Normal Bow | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 1 | 5% / 92% | 128,097 | 11,035.3 | 8,894.6 – 14,199.3 | 1,199 Stone Arrows | 839.38 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Normal Bow | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.8 | 4% / 92% | 87,836 | 7,566.9 | 6,098.8 – 9,736.7 | 1,199 Stone Arrows | 573.71 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Normal Bow | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 2.7 | 7% / 91% | 77,367 | 6,665 | 5,374.1 – 8,575.7 | 1,197 Stone Arrows | 506.89 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Normal Bow | 0.025 | 0.024 – 0.025 | 0.02 – 0.029 | 0.9 | 6% / 9% | 69,632 | 5,998.6 | 4,834.9 – 7,757.1 | 1,199 Stone Arrows | 450.99 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.025 | 0 – 0.033 | — | 8% / 91% |  |  | 3,342.9 – 5,327 | 0 Stone Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Normal Bow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.6 | 4% / 91% | 133,865 | 11,532.2 | 9,294.3 – 14,916.4 | 1,199 Stone Arrows | 865.92 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Normal Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.6 | 4% / 91% | 88,440 | 7,619 | 6,140.4 – 9,855.2 | 1,199 Stone Arrows | 569.19 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Normal Bow | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 1.5 | 14% / 9% | 99,601 | 8,580.5 | 6,916.7 – 11,089.9 | 1,198 Stone Arrows | 598.97 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Normal Bow | 0.023 | 0.023 – 0.025 | 0.019 – 0.028 | 0.7 | 6% / 92% | 85,006 | 7,323.1 | 5,901.7 – 9,423.3 | 1,199 Stone Arrows | 556.56 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.4 | 4% / 92% | 126,342 | 10,884.1 | 8,771.5 – 14,006.2 | 1,200 Stone Arrows | 723.13 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 3% / 91% | 120,670 | 10,395.5 | 8,377.5 – 13,400 | 1,200 Stone Arrows | 744.81 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Normal Bow | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.8 | 5% / 92% | 82,486 | 7,106.1 | 5,727.4 – 9,143.7 | 1,199 Stone Arrows | 537.94 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Normal Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.5 | 4% / 92% | 88,749 | 7,645.6 | 6,161.8 – 9,838.5 | 1,199 Stone Arrows | 579.25 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.5 | 4% / 91% | 80,376 | 6,924.2 | 5,580.3 – 8,943.5 | 1,200 Stone Arrows | 527.08 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Normal Bow | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 3% / 92% | 96,538 | 8,316.6 | 6,702.3 – 10,702.2 | 1,200 Stone Arrows | 622.13 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Normal Bow | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.6 | 4% / 92% | 158,852 | 13,684.8 | 11,029 – 17,609.8 | 1,199 Stone Arrows | 970.94 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Normal Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 93% | 114,795 | 9,889.4 | 7,969.3 – 12,704.1 | 1,200 Stone Arrows | 687.47 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 3% / 93% | 128,276 | 11,050.8 | 8,905.4 – 14,221.1 | 1,200 Stone Arrows | 768.21 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.3 | 3% / 91% | 113,323 | 9,762.6 | 7,867.5 – 12,578 | 1,200 Stone Arrows | 695.39 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.4 | 4% / 93% | 139,410 | 12,009.9 | 9,678.7 – 15,455 | 1,200 Stone Arrows | 775.22 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.5 | 3% / 92% | 148,339 | 12,779.1 | 10,298.5 – 16,444.6 | 1,199 Stone Arrows | 864.04 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Normal Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.5 | 4% / 92% | 90,127 | 7,764.2 | 6,257.3 – 9,991.2 | 1,199 Stone Arrows | 580.04 | Toxic Bog |
| Oak Treant | 46 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 4% / 9% |  |  | 4,671.7 – 7,482.1 | 0 Stone Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Normal Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.3 | 3% / 93% | 89,144 | 7,679.6 | 6,188.9 – 9,882.5 | 1,200 Stone Arrows | 581.82 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | Normal Bow | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.2 | 3% / 91% | 114,935 | 9,901.4 | 7,979.2 – 12,742 | 1,200 Stone Arrows | 641.98 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 3% / 91% | 147,788 | 12,731.7 | 10,260 – 16,384.1 | 1,200 Stone Arrows | 857.09 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 2% / 93% | 139,519 | 12,019.3 | 9,685.9 – 15,437.7 | 1,200 Stone Arrows | 821.49 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 4% / 92% | 105,502 | 9,088.8 | 7,324.4 – 11,696.2 | 1,200 Stone Arrows | 656.13 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 91% | 109,652 | 9,446.3 | 7,612.4 – 12,156.3 | 1,200 Stone Arrows | 697.46 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 3% / 92% | 167,634 | 14,441.4 | 11,637.8 – 18,584.2 | 1,200 Stone Arrows | 895.37 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 4% / 92% | 120,082 | 10,344.8 | 8,336.5 – 13,312.7 | 1,200 Stone Arrows | 723.62 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Normal Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 3% / 93% | 148,201 | 12,767.2 | 10,288.7 – 16,419.5 | 1,200 Stone Arrows | 881.95 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 1% / 93% | 193,011 | 16,627.5 | 13,399.5 – 21,388.4 | 1,200 Stone Arrows | 1,008.15 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 3% / 92% | 121,853 | 10,497.4 | 8,459.5 – 13,509 | 1,200 Stone Arrows | 752.11 | Murkwoods |
| Sea Pelican | 53 | Ranged · Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 92% | 157,738 | 13,588.8 | 10,950.3 – 17,487.8 | 1,200 Stone Arrows | 783.07 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.4 | 4% / 93% | 160,660 | 13,840.6 | 11,153.8 – 17,810.7 | 1,200 Stone Arrows | 863.9 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Normal Bow | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.7 | 3% / 93% | 188,820 | 16,266.4 | 13,109.9 – 20,931.5 | 1,199 Stone Arrows | 973.18 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.013 | 0 – 0.017 | — | 5% / 92% |  |  | 6,623.7 – 10,561.4 | 0 Stone Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 92% | 155,569 | 13,402 | 10,800 – 17,247 | 1,200 Stone Arrows | 865.08 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 178,225 | 15,353.7 | 12,372.7 – 19,667 | 1,200 Stone Arrows | 886.72 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Normal Bow | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 4% / 93% | 110,284 | 9,500.8 | 7,656.5 – 12,226.3 | 1,200 Stone Arrows | 670.04 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 187,661 | 16,166.6 | 13,027.9 – 20,749.4 | 1,200 Stone Arrows | 925.54 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 92% | 153,244 | 13,201.7 | 10,638.5 – 16,989.3 | 1,200 Stone Arrows | 791.58 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 93% | 167,791 | 14,454.9 | 11,648.5 – 18,526.2 | 1,200 Stone Arrows | 827.54 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 3% / 92% |  |  | 12,278.4 – 19,580.2 | 0 Stone Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Normal Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.2 | 3% / 93% | 170,412 | 14,680.7 | 11,830.5 – 18,892.5 | 1,200 Stone Arrows | 794.8 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.2 | 3% / 92% | 127,259 | 10,963.1 | 8,834.7 – 14,108.5 | 1,200 Stone Arrows | 713.99 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.01 | 0 – 0.014 | — | 4% / 93% |  |  | 8,996.5 – 14,345.6 | 0 Stone Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.007 | — | 3% / 91% |  |  | 10,588 – 16,884.4 | 0 Stone Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 93% |  |  | 12,447.9 – 19,849.9 | 0 Stone Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 190,904 | 16,446 | 13,252.8 – 21,164.7 | 1,200 Stone Arrows | 882.89 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Normal Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 3% / 93% | 191,546 | 16,501.3 | 13,297.6 – 21,201.3 | 1,200 Stone Arrows | 887.72 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 167,403 | 14,421.4 | 11,621.4 – 18,467 | 1,200 Stone Arrows | 775.83 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Normal Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.2 | 3% / 93% | 175,780 | 15,143.1 | 12,203.3 – 19,451.4 | 1,200 Stone Arrows | 804.47 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 156,122 | 13,449.6 | 10,838.1 – 17,292.5 | 1,200 Stone Arrows | 819.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 93% | 218,250 | 18,801.8 | 15,151.3 – 24,196.3 | 1,200 Stone Arrows | 1,000.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Normal Bow | 0.013 | 0.012 – 0.013 | 0.011 – 0.015 | 0.2 | 3% / 93% | 196,714 | 16,946.6 | 13,656.4 – 21,750.6 | 1,200 Stone Arrows | 896.52 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 92% | 196,669 | 16,942.7 | 13,653.1 – 21,803.8 | 1,200 Stone Arrows | 961.56 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 94% | 214,458 | 18,475.1 | 14,888 – 23,586.9 | 1,200 Stone Arrows | 949.56 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 221,512 | 19,082.8 | 15,377.7 – 24,370.7 | 1,200 Stone Arrows | 959.18 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.008 | 0 – 0.01 | — | 3% / 93% |  |  | 13,868.8 – 22,116.3 | 0 Stone Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 208,648 | 17,974.6 | 14,484.6 – 22,945.6 | 1,200 Stone Arrows | 941.09 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 93% | 221,672 | 19,096.6 | 15,388.9 – 24,416.1 | 1,200 Stone Arrows | 910.16 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 93% | 198,698 | 17,117.4 | 13,793.8 – 22,028.9 | 1,200 Stone Arrows | 835.12 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 3% / 93% | 169,013 | 14,560.2 | 11,733.3 – 18,650 | 1,200 Stone Arrows | 794.98 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 239,535 | 20,635.5 | 16,628.7 – 26,556.4 | 1,200 Stone Arrows | 1,033.07 | Desert Plains |
| Sea Drake | 70 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 220,613 | 19,005.4 | 15,315.1 – 24,458.7 | 1,200 Stone Arrows | 951.46 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.008 | — | 3% / 92% |  |  | 12,728.2 – 20,298 | 0 Stone Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 203,382 | 17,521 | 14,119 – 22,548.2 | 1,200 Stone Arrows | 904.21 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 182,999 | 15,765 | 12,704.1 – 20,180.9 | 1,200 Stone Arrows | 855.31 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.1 | 3% / 93% | 215,048 | 18,526 | 14,929 – 23,841.4 | 1,200 Stone Arrows | 944.45 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Normal Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 93% | 184,276 | 15,875 | 12,792.8 – 20,313.5 | 1,200 Stone Arrows | 857.64 | Glowing Depths |
| Sand Drake | 73 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 272,809 | 23,501.9 | 18,938.6 – 30,185.3 | 1,200 Stone Arrows | 1,074.32 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 93% | 187,343 | 16,139.3 | 13,005.6 – 20,644.8 | 1,200 Stone Arrows | 862.79 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 93% |  |  | 11,261.4 – 17,959.6 | 0 Stone Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 221,354 | 19,069.3 | 15,366.8 – 24,350.2 | 1,200 Stone Arrows | 910.61 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 189,872 | 16,357.1 | 13,181 – 20,844.4 | 1,200 Stone Arrows | 868.96 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 246,802 | 21,261.5 | 17,133.2 – 27,079.5 | 1,200 Stone Arrows | 992.23 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 3% / 94% | 254,019 | 21,883.3 | 17,634.6 – 27,870.6 | 1,200 Stone Arrows | 1,091.16 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 243,143 | 20,946.3 | 16,879.3 – 26,732.4 | 1,200 Stone Arrows | 934.78 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 3% / 94% | 325,856 | 28,071.8 | 22,621.4 – 35,819.2 | 1,200 Stone Arrows | 1,128.08 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 19,099 – 30,459 | 0 Stone Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Normal Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 94% | 220,091 | 18,960.4 | 15,279 – 24,217.7 | 1,200 Stone Arrows | 908.92 | Dreary Barrens |
| Nightwing | 79 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 14,704.6 – 23,450.3 | 0 Stone Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 217,122 | 18,704.6 | 15,072.9 – 24,019.8 | 1,200 Stone Arrows | 901.9 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 278,575 | 23,998.7 | 19,338.9 – 30,605.3 | 1,200 Stone Arrows | 994.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 259,880 | 22,388.1 | 18,041 – 28,495.2 | 1,200 Stone Arrows | 927.5 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 302,994 | 26,102.4 | 21,034 – 33,128.7 | 1,200 Stone Arrows | 1,079.53 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 94% |  |  | 18,492.1 – 29,490.3 | 0 Stone Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 272,309 | 23,458.9 | 18,903.9 – 29,909.4 | 1,200 Stone Arrows | 961.96 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Normal Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 4% / 94% | 314,534 | 27,096.5 | 21,835.6 – 34,556.3 | 1,200 Stone Arrows | 1,156.21 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 327,548 | 28,217.6 | 22,738.7 – 36,206.7 | 1,200 Stone Arrows | 1,124.55 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.006 | — | 2% / 93% |  |  | 15,940 – 25,420.8 | 0 Stone Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 287,078 | 24,731.2 | 19,929.2 – 31,689.3 | 1,200 Stone Arrows | 943.32 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 19,330 – 30,827.8 | 0 Stone Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 295,194 | 25,430.4 | 20,492.5 – 32,358.4 | 1,200 Stone Arrows | 980.91 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Normal Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 274,449 | 23,643.2 | 19,052.6 – 30,173.1 | 1,200 Stone Arrows | 962.97 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Normal Bow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 355,071 | 30,588.7 | 24,649.5 – 38,985.1 | 1,200 Stone Arrows | 1,150.24 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 294,536 | 25,373.7 | 20,446.9 – 32,264.7 | 1,200 Stone Arrows | 954.14 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 354,381 | 30,529.3 | 24,601.4 – 38,828.5 | 1,200 Stone Arrows | 1,190.99 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 279,487 | 24,077.2 | 19,402.1 – 30,803.2 | 1,200 Stone Arrows | 1,084.41 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | Normal Bow | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 2% / 94% | 296,912 | 25,578.4 | 20,611.9 – 32,583.7 | 1,200 Stone Arrows | 954.33 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Normal Bow | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0 | 2% / 93% | 295,493 | 25,456.2 | 20,513.3 – 32,584 | 1,200 Stone Arrows | 949.77 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 314,825 | 27,121.6 | 21,855.3 – 34,705.2 | 1,200 Stone Arrows | 1,049.52 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 301,664 | 25,987.8 | 20,941.7 – 33,031.6 | 1,200 Stone Arrows | 959.12 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 320,086 | 27,574.8 | 22,220.5 – 35,272.7 | 1,200 Stone Arrows | 1,022.43 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 338,238 | 29,138.5 | 23,480.6 – 37,341.8 | 1,200 Stone Arrows | 1,063.89 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 322,770 | 27,806 | 22,406.8 – 35,341.2 | 1,200 Stone Arrows | 1,029.41 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 324,745 | 27,976.1 | 22,544 – 35,615.3 | 1,200 Stone Arrows | 1,029.32 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Normal Bow | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 312,431 | 26,915.3 | 21,689.2 – 34,245.3 | 1,200 Stone Arrows | 964.99 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 291,451 | 25,108 | 20,232.6 – 31,869.2 | 1,200 Stone Arrows | 928.08 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Normal Bow | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 2% / 94% | 326,071 | 28,090.4 | 22,636.1 – 35,798.7 | 1,200 Stone Arrows | 999.6 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 93% | 350,669 | 30,209.5 | 24,343.6 – 38,695.9 | 1,200 Stone Arrows | 1,071.8 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | Normal Bow | 0.006 | 0.005 – 0.006 | 0.005 – 0.006 | 0 | 1% / 94% | 284,625 | 24,519.9 | 19,758.8 – 31,167.5 | 1,200 Stone Arrows | 973.96 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 353,549 | 30,457.6 | 24,543.6 – 38,980.9 | 1,200 Stone Arrows | 1,074.2 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Normal Bow | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 416,847 | 35,910.6 | 28,937.8 – 45,626.1 | 1,200 Stone Arrows | 1,188.86 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.003 | 0 – 0.004 | — | 2% / 93% |  |  | 17,858.3 – 28,480.7 | 0 Stone Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.002 | 0 – 0.003 | — | 1% / 93% |  |  | 19,634.5 – 31,313.2 | 0 Stone Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 279,926 | 24,115.1 | 19,432.6 – 30,633.9 | 1,200 Stone Arrows | 919.81 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 245,647 | 21,162 | 17,053 – 26,931.9 | 1,200 Stone Arrows | 939.25 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 342,290 | 29,487.7 | 23,762 – 37,674.2 | 1,200 Stone Arrows | 1,139.24 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 317,097 | 27,317.3 | 22,013.1 – 34,704.9 | 1,200 Stone Arrows | 1,057.1 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Normal Bow | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 372,433 | 32,084.4 | 25,854.5 – 40,762.3 | 1,200 Stone Arrows | 1,057.76 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 303,433 | 26,140.2 | 21,064.5 – 33,406.9 | 1,200 Stone Arrows | 860.59 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 305,469 | 26,315.6 | 21,205.8 – 33,636.2 | 1,200 Stone Arrows | 1,043.56 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.005 | 0 – 0.007 | — | 2% / 94% |  |  | 18,886.1 – 30,119 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.009 | — | 2% / 94% |  |  | 18,838.6 – 30,043 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 371,894 | 32,037.9 | 25,817.1 – 40,761.8 | 1,200 Stone Arrows | 1,056.23 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 275,391 | 23,724.4 | 19,117.8 – 30,324.8 | 1,200 Stone Arrows | 912.17 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.004 | 0 – 0.006 | — | 2% / 93% |  |  | 18,795.4 – 29,974.5 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 19,026.1 – 30,342.6 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Normal Bow | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 15,230.1 – 24,288.5 | 0 Stone Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Accurate | Normal Bow | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 352,859 | 30,398.2 | 24,495.6 – 38,838.7 | 1,200 Stone Arrows | 1,075.29 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 354,394 | 30,530.4 | 24,602.3 – 38,838.1 | 1,200 Stone Arrows | 1,079.97 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Normal Bow | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 283,942 | 24,461 | 19,711.4 – 31,070.8 | 1,200 Stone Arrows | 1,031.04 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | Normal Bow | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 308,314 | 26,560.7 | 21,403.3 – 33,783.3 | 1,200 Stone Arrows | 936.76 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Normal Bow | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 186,252 | 16,045.3 | 12,929.7 – 20,381.5 | 1,200 Stone Arrows | 646.95 | Kraken's Domain (dungeon) |

### Mốc 10

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Oak Bow | 0.713 | 0.694 – 0.794 | 0.576 – 1.08 | 321 | 79% / 3% | 1,352 | 33 | 25.5 – 45.1 | 807 Copper Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Oak Bow | 0.737 | 0.715 – 0.825 | 0.593 – 1.143 | 331.4 | 76% / 37% | 1,889 | 46.1 | 35.3 – 63.5 | 795 Copper Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Oak Bow | 0.781 | 0.757 – 0.881 | 0.618 – 1.222 | 351.6 | 77% / 34% | 1,827 | 44.5 | 33.9 – 61.3 | 770 Copper Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Oak Bow | 0.874 | 0.861 – 0.94 | 0.727 – 1.137 | 196.7 | 69% / 44% | 4,508 | 109.9 | 86.6 – 143.7 | 959 Copper Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Oak Bow | 0.952 | 0.937 – 1.023 | 0.787 – 1.228 | 214.2 | 68% / 56% | 4,262 | 103.9 | 81.8 – 135.8 | 938 Copper Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Oak Bow | 0.938 | 0.924 – 0.996 | 0.783 – 1.161 | 168.9 | 68% / 52% | 5,048 | 123.1 | 96 – 160.3 | 993 Copper Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Oak Bow | 1.039 | 1.022 – 1.104 | 0.868 – 1.29 | 155.9 | 6% / 63% | 9,127 | 222.5 | 174.9 – 289.1 | 1,009 Copper Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Oak Bow | 0.48 | 0.474 – 0.509 | 0.397 – 0.585 | 86.5 | 32% / 68% | 15,279 | 372.5 | 295.9 – 483.2 | 1,094 Copper Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Oak Bow | 0.827 | 0.813 – 0.868 | 0.686 – 0.986 | 106.4 | 54% / 63% | 8,788 | 214.3 | 169.2 – 276.4 | 1,070 Copper Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Oak Bow | 0.542 | 0.536 – 0.574 | 0.448 – 0.659 | 81.3 | 32% / 79% | 20,726 | 505.3 | 402.5 – 658.2 | 1,100 Copper Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Oak Bow | 0.441 | 0.436 – 0.46 | 0.363 – 0.514 | 24.8 | 38% / 74% | 16,362 | 398.9 | 321.3 – 521.9 | 1,170 Copper Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Oak Bow | 0.452 | 0.448 – 0.476 | 0.375 – 0.534 | 50.8 | 28% / 71% | 17,174 | 418.7 | 336.4 – 546.2 | 1,138 Copper Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Oak Bow | 0.624 | 0.618 – 0.66 | 0.518 – 0.764 | 80.3 | 35% / 78% | 22,738 | 554.4 | 441.9 – 722.8 | 1,102 Copper Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Oak Bow | 0.559 | 0.553 – 0.585 | 0.46 – 0.65 | 38.7 | 28% / 81% | 35,550 | 866.8 | 695.7 – 1,133.6 | 1,153 Copper Arrows | 136.94 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Oak Bow | 0.323 | 0.321 – 0.34 | 0.268 – 0.381 | 29.1 | 18% / 86% | 59,805 | 1,458.1 | 1,173.1 – 1,903.7 | 1,164 Copper Arrows | 306.1 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Oak Bow | 0.239 | 0.236 – 0.251 | 0.197 – 0.281 | 15.4 | 13% / 86% | 93,232 | 2,273.2 | 1,838.3 – 2,966 | 1,181 Copper Arrows | 468.45 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Oak Bow | 0.52 | 0.515 – 0.545 | 0.428 – 0.606 | 31.2 | 31% / 8% | 32,083 | 782.2 | 629 – 1,025.2 | 1,162 Copper Arrows | 75.21 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Oak Bow | 0.294 | 0.291 – 0.309 | 0.243 – 0.344 | 26.4 | 19% / 82% | 57,306 | 1,397.2 | 1,124.8 – 1,826.1 | 1,168 Copper Arrows | 266.27 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Oak Bow | 0.214 | 0.21 – 0.223 | 0.174 – 0.248 | 6.4 | 18% / 86% | 54,429 | 1,327.1 | 1,071 – 1,730 | 1,192 Copper Arrows | 296.07 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Oak Bow | 0.153 | 0.151 – 0.16 | 0.125 – 0.179 | 7.2 | 9% / 88% | 105,581 | 2,574.2 | 2,077.9 – 3,354.8 | 1,191 Copper Arrows | 609.11 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Oak Bow | 0.34 | 0.335 – 0.354 | 0.278 – 0.396 | 17 | 17% / 86% | 58,815 | 1,434 | 1,160.1 – 1,868.1 | 1,179 Copper Arrows | 339.31 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Oak Bow | 0.329 | 0.327 – 0.345 | 0.272 – 0.385 | 21.2 | 17% / 86% | 72,459 | 1,766.7 | 1,427.6 – 2,301.8 | 1,174 Copper Arrows | 410.57 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Oak Bow | 0.149 | 0.148 – 0.156 | 0.122 – 0.175 | 11.2 | 9% / 88% | 71,397 | 1,740.8 | 1,406.9 – 2,265.5 | 1,186 Copper Arrows | 389.57 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Oak Bow | 0.176 | 0.173 – 0.183 | 0.143 – 0.204 | 6.9 | 1% / 89% | 123,714 | 3,016.3 | 2,434.5 – 3,909.2 | 1,192 Copper Arrows | 763.41 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Oak Bow | 0.158 | 0.156 – 0.165 | 0.128 – 0.184 | 5.9 | 9% / 9% | 85,139 | 2,075.8 | 1,675 – 2,673.5 | 1,193 Copper Arrows | 527.27 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Oak Bow | 0.259 | 0.257 – 0.272 | 0.213 – 0.304 | 16.7 | 14% / 88% | 73,594 | 1,794.3 | 1,451.5 – 2,337.3 | 1,180 Copper Arrows | 448.16 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Oak Bow | 0.181 | 0.179 – 0.189 | 0.147 – 0.21 | 6.5 | 12% / 86% | 65,934 | 1,607.6 | 1,297.4 – 2,095.6 | 1,192 Copper Arrows | 387.92 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.181 | 0 – 0.24 | — | 19% / 88% |  |  | 913.1 – 1,459.4 | 0 Copper Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Oak Bow | 0.139 | 0.137 – 0.145 | 0.113 – 0.162 | 4.6 | 9% / 87% | 127,835 | 3,116.8 | 2,514.3 – 4,063.5 | 1,194 Copper Arrows | 791.16 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Oak Bow | 0.11 | 0.108 – 0.115 | 0.089 – 0.128 | 4.3 | 8% / 87% | 84,531 | 2,061 | 1,662.5 – 2,686.4 | 1,195 Copper Arrows | 522.05 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Oak Bow | 0.407 | 0.4 – 0.423 | 0.332 – 0.471 | 12.2 | 29% / 87% | 94,365 | 2,300.8 | 1,859.3 – 2,994.6 | 1,185 Copper Arrows | 554.26 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Oak Bow | 0.143 | 0.148 – 0.162 | 0.123 – 0.217 | 4.3 | 12% / 89% | 82,244 | 2,005.2 | 1,615.2 – 2,598.1 | 1,195 Copper Arrows | 508.32 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Oak Bow | 0.121 | 0.119 – 0.126 | 0.098 – 0.14 | 3.4 | 8% / 9% | 123,093 | 3,001.2 | 2,420.3 – 3,872 | 1,196 Copper Arrows | 692.03 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Oak Bow | 0.079 | 0.078 – 0.083 | 0.064 – 0.092 | 2.4 | 6% / 88% | 115,986 | 2,827.9 | 2,280.1 – 3,681.2 | 1,197 Copper Arrows | 696.1 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Oak Bow | 0.199 | 0.196 – 0.207 | 0.162 – 0.231 | 6.6 | 12% / 89% | 79,659 | 1,942.2 | 1,567.5 – 2,517.6 | 1,192 Copper Arrows | 493.57 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Oak Bow | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 4.2 | 8% / 9% | 86,376 | 2,106 | 1,698.7 – 2,714.9 | 1,195 Copper Arrows | 535.08 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Oak Bow | 0.133 | 0.131 – 0.139 | 0.108 – 0.154 | 3.7 | 1% / 87% | 77,010 | 1,877.6 | 1,514.3 – 2,446.4 | 1,195 Copper Arrows | 473.04 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Oak Bow | 0.108 | 0.106 – 0.112 | 0.087 – 0.125 | 3.2 | 7% / 9% | 94,146 | 2,295.4 | 1,851.1 – 2,961.9 | 1,196 Copper Arrows | 581.79 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Oak Bow | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 4.4 | 1% / 9% | 154,427 | 3,765.2 | 3,037.2 – 4,853 | 1,195 Copper Arrows | 919.5 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Oak Bow | 0.04 | 0.039 – 0.041 | 0.033 – 0.046 | 0.4 | 5% / 92% | 112,952 | 2,753.9 | 2,219.4 – 3,543.9 | 1,200 Copper Arrows | 661.07 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Oak Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.105 | 1.5 | 6% / 91% | 125,832 | 3,068 | 2,473.1 – 3,947.2 | 1,198 Copper Arrows | 736.45 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Oak Bow | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 2.9 | 6% / 88% | 108,925 | 2,655.8 | 2,141.5 – 3,458.3 | 1,196 Copper Arrows | 650.67 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Oak Bow | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 3 | 8% / 91% | 136,233 | 3,321.6 | 2,678.4 – 4,287 | 1,196 Copper Arrows | 745.85 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Oak Bow | 0.083 | 0.086 – 0.092 | 0.071 – 0.118 | 3 | 7% / 91% | 144,880 | 3,532.4 | 2,846.2 – 4,559 | 1,196 Copper Arrows | 827.49 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Oak Bow | 0.157 | 0.154 – 0.163 | 0.127 – 0.182 | 4 | 9% / 9% | 87,736 | 2,139.2 | 1,725.4 – 2,758.2 | 1,195 Copper Arrows | 541.85 | Toxic Bog |
| Oak Treant | 46 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.077 | 0 – 0.101 | — | 1% / 87% |  |  | 1,273.1 – 2,076.2 | 0 Copper Arrows | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Oak Bow | 0.104 | 0.102 – 0.109 | 0.085 – 0.121 | 2.5 | 7% / 91% | 87,244 | 2,127.1 | 1,715.1 – 2,743.3 | 1,197 Copper Arrows | 540.46 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | Oak Bow | 0.075 | 0.074 – 0.079 | 0.061 – 0.087 | 1.8 | 6% / 88% | 110,903 | 2,704 | 2,179.8 – 3,518.4 | 1,198 Copper Arrows | 609.69 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Oak Bow | 0.059 | 0.06 – 0.065 | 0.05 – 0.081 | 1.9 | 5% / 88% | 142,615 | 3,477.2 | 2,802 – 4,523.9 | 1,198 Copper Arrows | 811.38 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Oak Bow | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.5 | 5% / 92% | 137,165 | 3,344.3 | 2,695.8 – 4,302.8 | 1,198 Copper Arrows | 790.99 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Oak Bow | 0.079 | 0.08 – 0.087 | 0.068 – 0.105 | 1.9 | 8% / 89% | 102,076 | 2,488.8 | 2,005.6 – 3,233.8 | 1,198 Copper Arrows | 616.26 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | Oak Bow | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1.7 | 5% / 88% | 105,986 | 2,584.1 | 2,083.2 – 3,362.3 | 1,198 Copper Arrows | 650.22 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Oak Bow | 0.074 | 0.075 – 0.082 | 0.064 – 0.099 | 2 | 7% / 89% | 162,396 | 3,959.5 | 3,190.8 – 5,136.7 | 1,198 Copper Arrows | 856.16 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Oak Bow | 0.091 | 0.089 – 0.094 | 0.074 – 0.105 | 1.3 | 8% / 89% | 116,598 | 2,842.8 | 2,291.5 – 3,676.3 | 1,198 Copper Arrows | 686.06 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Oak Bow | 0.089 | 0.087 – 0.093 | 0.072 – 0.103 | 1.8 | 6% / 91% | 145,492 | 3,547.3 | 2,859.7 – 4,563.8 | 1,198 Copper Arrows | 846.88 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Oak Bow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 1.5 | 3% / 91% | 189,484 | 4,619.9 | 3,724.2 – 5,944 | 1,198 Copper Arrows | 978.03 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Oak Bow | 0.086 | 0.084 – 0.089 | 0.07 – 0.099 | 1.7 | 7% / 89% | 118,299 | 2,884.3 | 2,325.2 – 3,727.8 | 1,198 Copper Arrows | 709.99 | Murkwoods |
| Sea Pelican | 53 | Ranged · Accurate | Oak Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 1% / 89% | 153,218 | 3,735.7 | 3,010.5 – 4,836.5 | 1,200 Copper Arrows | 753.26 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Oak Bow | 0.096 | 0.098 – 0.106 | 0.082 – 0.136 | 2.5 | 8% / 91% | 157,186 | 3,832.4 | 3,088 – 4,946.7 | 1,197 Copper Arrows | 833.96 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Oak Bow | 0.114 | 0.112 – 0.119 | 0.093 – 0.133 | 5.1 | 7% / 91% | 184,714 | 4,503.6 | 3,633.4 – 5,790.7 | 1,194 Copper Arrows | 941.36 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.088 | 0 – 0.116 | — | 11% / 9% |  |  | 1,834.3 – 2,928.1 | 0 Copper Arrows | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | Oak Bow | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 1.1 | 4% / 89% | 151,087 | 3,683.7 | 2,969.2 – 4,763.6 | 1,199 Copper Arrows | 827.17 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Oak Bow | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 0.7 | 5% / 92% | 175,792 | 4,286.1 | 3,454.3 – 5,515.3 | 1,199 Copper Arrows | 866.06 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Oak Bow | 0.11 | 0.108 – 0.114 | 0.089 – 0.128 | 1.9 | 8% / 91% | 108,088 | 2,635.4 | 2,124.6 – 3,392.1 | 1,198 Copper Arrows | 640.39 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Oak Bow | 0.052 | 0.051 – 0.053 | 0.042 – 0.06 | 1 | 4% / 92% | 184,709 | 4,503.5 | 3,629.8 – 5,794.7 | 1,199 Copper Arrows | 902.35 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | Oak Bow | 0.041 | 0.042 – 0.046 | 0.035 – 0.056 | 0.9 | 4% / 9% | 149,245 | 3,638.8 | 2,932.3 – 4,705.2 | 1,199 Copper Arrows | 762.21 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Oak Bow | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 0.9 | 5% / 92% | 165,376 | 4,032.1 | 3,249.9 – 5,188.2 | 1,199 Copper Arrows | 807.9 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.038 | 0 – 0.05 | — | 6% / 9% |  |  | 3,395.2 – 5,457.4 | 0 Copper Arrows | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Oak Bow | 0.087 | 0.086 – 0.09 | 0.071 – 0.101 | 1 | 7% / 91% | 167,288 | 4,078.8 | 3,287.5 – 5,248.2 | 1,199 Copper Arrows | 774.17 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Oak Bow | 0.069 | 0.068 – 0.072 | 0.056 – 0.081 | 1 | 6% / 9% | 124,334 | 3,031.4 | 2,443.4 – 3,919.6 | 1,199 Copper Arrows | 686.34 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.07 | 0 – 0.092 | — | 9% / 92% |  |  | 2,510 – 3,998.8 | 0 Copper Arrows | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.038 | 0 – 0.05 | — | 6% / 89% |  |  | 2,920.9 – 4,695 | 0 Copper Arrows | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.058 | 0 – 0.076 | — | 8% / 91% |  |  | 3,470.2 – 5,530.3 | 0 Copper Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | Oak Bow | 0.035 | 0.035 – 0.038 | 0.03 – 0.043 | 0.5 | 4% / 9% | 186,621 | 4,550.1 | 3,666.8 – 5,885.9 | 1,199 Copper Arrows | 856.57 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Oak Bow | 0.073 | 0.074 – 0.08 | 0.063 – 0.093 | 1.1 | 7% / 92% | 188,338 | 4,592 | 3,700.6 – 5,908.5 | 1,199 Copper Arrows | 866.23 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Oak Bow | 0.043 | 0.043 – 0.047 | 0.037 – 0.053 | 0.6 | 4% / 92% | 165,172 | 4,027.1 | 3,245.4 – 5,182.1 | 1,199 Copper Arrows | 759.68 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Oak Bow | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 1.3 | 7% / 92% | 172,845 | 4,214.2 | 3,396.9 – 5,422.2 | 1,198 Copper Arrows | 785.28 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Oak Bow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.2 | 4% / 91% | 153,520 | 3,743.1 | 3,016.4 – 4,816.9 | 1,200 Copper Arrows | 795.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Oak Bow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.6 | 4% / 91% | 213,997 | 5,217.6 | 4,205 – 6,725.9 | 1,199 Copper Arrows | 974.23 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Oak Bow | 0.068 | 0.069 – 0.074 | 0.059 – 0.086 | 1 | 6% / 92% | 193,628 | 4,721 | 3,804.6 – 6,074.6 | 1,199 Copper Arrows | 876.13 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Accurate | Oak Bow | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 0.6 | 3% / 9% | 192,170 | 4,685.4 | 3,776.1 – 6,060.8 | 1,199 Copper Arrows | 930.94 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Oak Bow | 0.036 | 0.036 – 0.038 | 0.03 – 0.042 | 0.4 | 3% / 93% | 212,230 | 5,174.5 | 4,170.1 – 6,658.8 | 1,200 Copper Arrows | 933.57 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Oak Bow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.4 | 3% / 93% | 219,136 | 5,342.9 | 4,305.9 – 6,875.4 | 1,200 Copper Arrows | 943.13 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.044 | 0 – 0.057 | — | 7% / 92% |  |  | 3,884.5 – 6,192 | 0 Copper Arrows | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Oak Bow | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.4 | 3% / 93% | 206,495 | 5,034.7 | 4,057.4 – 6,478.8 | 1,200 Copper Arrows | 924.92 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Oak Bow | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.5 | 4% / 92% | 219,049 | 5,340.8 | 4,304.2 – 6,872.6 | 1,199 Copper Arrows | 894.77 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Accurate | Oak Bow | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.2 | 2% / 91% | 195,045 | 4,755.5 | 3,832.3 – 6,119.8 | 1,200 Copper Arrows | 815.24 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Oak Bow | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 0.7 | 6% / 92% | 166,711 | 4,064.7 | 3,275.9 – 5,230.4 | 1,199 Copper Arrows | 777.89 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Accurate | Oak Bow | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.2 | 2% / 91% | 235,328 | 5,737.7 | 4,623.8 – 7,383.7 | 1,200 Copper Arrows | 1,008.84 | Desert Plains |
| Sea Drake | 70 | Ranged · Accurate | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 91% | 216,302 | 5,273.8 | 4,249.8 – 6,804.9 | 1,200 Copper Arrows | 927.28 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.032 | 0 – 0.042 | — | 6% / 91% |  |  | 3,539.6 – 5,643.1 | 0 Copper Arrows | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Accurate | Oak Bow | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.3 | 3% / 91% | 199,568 | 4,865.8 | 3,921.2 – 6,266 | 1,200 Copper Arrows | 881.39 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Oak Bow | 0.055 | 0.053 – 0.057 | 0.044 – 0.063 | 0.6 | 5% / 92% | 180,628 | 4,404 | 3,549.3 – 5,667.1 | 1,199 Copper Arrows | 837.62 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Oak Bow | 0.046 | 0.045 – 0.048 | 0.037 – 0.054 | 0.5 | 6% / 91% | 210,988 | 5,144.2 | 4,145.8 – 6,624.6 | 1,200 Copper Arrows | 920.74 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Oak Bow | 0.051 | 0.049 – 0.052 | 0.041 – 0.059 | 0.5 | 5% / 92% | 181,971 | 4,436.7 | 3,575.6 – 5,709.3 | 1,199 Copper Arrows | 840.39 | Glowing Depths |
| Sand Drake | 73 | Ranged · Accurate | Oak Bow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.2 | 2% / 92% | 268,524 | 6,547 | 5,276 – 8,425.3 | 1,200 Copper Arrows | 1,052.66 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Oak Bow | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.3 | 5% / 92% | 185,081 | 4,512.6 | 3,636.6 – 5,807.1 | 1,200 Copper Arrows | 846.03 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.023 | — | 5% / 92% |  |  | 3,143.5 – 5,013 | 0 Copper Arrows | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Oak Bow | 0.041 | 0.04 – 0.042 | 0.033 – 0.048 | 0.4 | 4% / 93% | 219,021 | 5,340.1 | 4,303.5 – 6,871.9 | 1,200 Copper Arrows | 896.35 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | Oak Bow | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.1 | 4% / 93% | 188,267 | 4,590.2 | 3,699 – 5,899.1 | 1,200 Copper Arrows | 855.35 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Oak Bow | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.1 | 3% / 93% | 244,823 | 5,969.2 | 4,810.3 – 7,663.2 | 1,200 Copper Arrows | 979.53 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Oak Bow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.6 | 5% / 93% | 251,897 | 6,141.6 | 4,949.8 – 7,884.5 | 1,199 Copper Arrows | 1,075.64 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Oak Bow | 0.035 | 0.035 – 0.037 | 0.03 – 0.042 | 0.3 | 4% / 93% | 240,708 | 5,868.8 | 4,729.5 – 7,552.4 | 1,200 Copper Arrows | 921.51 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Oak Bow | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.4 | 5% / 93% | 322,646 | 7,866.6 | 6,339.6 – 10,123.2 | 1,200 Copper Arrows | 1,113.47 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.017 | 0 – 0.022 | — | 5% / 91% |  |  | 5,327.2 – 8,495.4 | 0 Copper Arrows | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Oak Bow | 0.04 | 0.04 – 0.042 | 0.034 – 0.048 | 0.4 | 4% / 93% | 217,715 | 5,308.2 | 4,277.7 – 6,830.9 | 1,200 Copper Arrows | 894.41 | Dreary Barrens |
| Nightwing | 79 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.022 | 0 – 0.029 | — | 4% / 93% |  |  | 4,125.4 – 6,577.9 | 0 Copper Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Oak Bow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.3 | 4% / 92% | 213,727 | 5,211 | 4,199.4 – 6,705.9 | 1,200 Copper Arrows | 883.07 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Oak Bow | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.2 | 4% / 93% | 276,012 | 6,729.6 | 5,423.1 – 8,660.3 | 1,200 Copper Arrows | 981.72 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Oak Bow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 93% | 257,967 | 6,289.6 | 5,068.4 – 8,064.2 | 1,200 Copper Arrows | 917.54 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 94% | 301,546 | 7,352.1 | 5,924.6 – 9,375.6 | 1,200 Copper Arrows | 1,070.72 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.025 | 0 – 0.033 | — | 5% / 93% |  |  | 5,188.9 – 8,273.5 | 0 Copper Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Oak Bow | 0.03 | 0.029 – 0.031 | 0.025 – 0.035 | 0.2 | 4% / 93% | 269,862 | 6,579.6 | 5,302.2 – 8,463.9 | 1,200 Copper Arrows | 950.16 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Oak Bow | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.5 | 9% / 93% | 312,225 | 7,612.5 | 6,135 – 9,777 | 1,199 Copper Arrows | 1,143.47 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Oak Bow | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.2 | 3% / 92% | 322,701 | 7,867.9 | 6,340.4 – 10,125.2 | 1,200 Copper Arrows | 1,104.52 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 92% |  |  | 4,449.1 – 7,094.8 | 0 Copper Arrows | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Oak Bow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 4% / 92% | 283,202 | 6,904.9 | 5,564.3 – 8,885.9 | 1,200 Copper Arrows | 928.05 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.008 | 0 – 0.011 | — | 2% / 92% |  |  | 5,409.2 – 8,626.6 | 0 Copper Arrows | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Oak Bow | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.1 | 3% / 93% | 293,100 | 7,146.2 | 5,758.7 – 9,157.6 | 1,200 Copper Arrows | 971.23 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Oak Bow | 0.034 | 0.034 – 0.037 | 0.029 – 0.041 | 0.3 | 4% / 93% | 271,715 | 6,624.8 | 5,338.7 – 8,525.3 | 1,200 Copper Arrows | 950.28 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Oak Bow | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 0.2 | 5% / 93% | 351,988 | 8,582 | 6,916 – 11,031.8 | 1,200 Copper Arrows | 1,137.27 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Oak Bow | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 93% | 292,622 | 7,134.6 | 5,749.3 – 9,131 | 1,200 Copper Arrows | 945.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Accurate | Oak Bow | 0.019 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 93% | 352,004 | 8,582.4 | 6,916.1 – 10,988.4 | 1,200 Copper Arrows | 1,179.59 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Oak Bow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 92% | 276,122 | 6,732.3 | 5,425.1 – 8,663.9 | 1,200 Copper Arrows | 1,066.71 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | Oak Bow | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.1 | 3% / 93% | 294,486 | 7,180 | 5,786 – 9,221 | 1,200 Copper Arrows | 944.11 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Oak Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 92% | 291,794 | 7,114.4 | 5,733.1 – 9,155.6 | 1,200 Copper Arrows | 935.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Accurate | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 92% | 310,983 | 7,582.2 | 6,110 – 9,757.8 | 1,200 Copper Arrows | 1,033.79 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Oak Bow | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 93% | 299,822 | 7,310.1 | 5,890.8 – 9,348.1 | 1,200 Copper Arrows | 950.9 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Accurate | Oak Bow | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 2% / 92% | 316,285 | 7,711.5 | 6,214.2 – 9,924.1 | 1,200 Copper Arrows | 1,007.75 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 92% | 333,647 | 8,134.8 | 6,555.3 – 10,468.9 | 1,200 Copper Arrows | 1,046.92 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 320,814 | 7,821.9 | 6,303.2 – 10,001.9 | 1,200 Copper Arrows | 1,020.61 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | Oak Bow | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.1 | 3% / 93% | 322,288 | 7,857.9 | 6,332.2 – 10,079.1 | 1,200 Copper Arrows | 1,019.02 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Oak Bow | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.1 | 2% / 93% | 310,232 | 7,563.9 | 6,095.3 – 9,691.5 | 1,200 Copper Arrows | 955.99 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Oak Bow | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0 | 2% / 94% | 290,047 | 7,071.8 | 5,698.6 – 9,019.5 | 1,200 Copper Arrows | 921.31 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Oak Bow | 0.025 | 0.025 – 0.026 | 0.021 – 0.03 | 0.1 | 4% / 93% | 323,282 | 7,882.1 | 6,351.8 – 10,130.8 | 1,200 Copper Arrows | 988.81 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Accurate | Oak Bow | 0.01 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 92% | 346,062 | 8,437.5 | 6,799.2 – 10,858.5 | 1,200 Copper Arrows | 1,055.35 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | Oak Bow | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.1 | 3% / 93% | 282,878 | 6,897 | 5,557.8 – 8,820.7 | 1,200 Copper Arrows | 965.04 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 92% | 349,176 | 8,513.5 | 6,860.4 – 10,956.2 | 1,200 Copper Arrows | 1,058.58 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Oak Bow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 94% | 414,451 | 10,105 | 8,142.9 – 12,912.5 | 1,200 Copper Arrows | 1,179.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.012 | 0 – 0.016 | — | 4% / 92% |  |  | 5,005.9 – 7,983.4 | 0 Copper Arrows | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.008 | 0 – 0.01 | — | 2% / 92% |  |  | 5,493.7 – 8,761.2 | 0 Copper Arrows | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0 | 2% / 94% | 278,370 | 6,787.1 | 5,469.2 – 8,669.8 | 1,200 Copper Arrows | 912.22 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Oak Bow | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 0.1 | 3% / 93% | 243,857 | 5,945.6 | 4,791.2 – 7,621.6 | 1,200 Copper Arrows | 928.53 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Oak Bow | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 93% | 338,592 | 8,255.4 | 6,652.5 – 10,624 | 1,200 Copper Arrows | 1,123.77 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 2% / 94% | 315,296 | 7,687.4 | 6,194.8 – 9,821.6 | 1,200 Copper Arrows | 1,048.12 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Oak Bow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 2% / 94% | 370,310 | 9,028.7 | 7,275.7 – 11,536 | 1,200 Copper Arrows | 1,049.78 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Oak Bow | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 92% | 300,071 | 7,316.2 | 5,895.7 – 9,415.3 | 1,200 Copper Arrows | 849.48 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Accurate | Oak Bow | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 1% / 92% | 302,053 | 7,364.5 | 5,934.6 – 9,477.6 | 1,200 Copper Arrows | 1,028.77 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.018 | 0 – 0.024 | — | 5% / 93% |  |  | 5,310.8 – 8,468.8 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.023 | 0 – 0.03 | — | 5% / 93% |  |  | 5,288 – 8,432.2 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Oak Bow | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 93% | 369,279 | 9,003.6 | 7,255.5 – 11,535.5 | 1,200 Copper Arrows | 1,046.86 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Oak Bow | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 92% | 272,305 | 6,639.2 | 5,350.1 – 8,544.2 | 1,200 Copper Arrows | 899.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.015 | 0 – 0.02 | — | 5% / 92% |  |  | 5,253.5 – 8,377.7 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.011 | 0 – 0.015 | — | 3% / 93% |  |  | 5,350.2 – 8,532.1 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Oak Bow | 0 | 0 – 0.022 | 0 – 0.029 | — | 5% / 93% |  |  | 4,276.1 – 6,818.8 | 0 Copper Arrows | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Accurate | Oak Bow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 1% / 93% | 349,049 | 8,510.4 | 6,857.9 – 10,952.2 | 1,200 Copper Arrows | 1,061.32 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | Oak Bow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 93% | 351,956 | 8,581.2 | 6,915.1 – 10,991.3 | 1,200 Copper Arrows | 1,070.16 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Oak Bow | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 94% | 282,380 | 6,884.9 | 5,548 – 8,793.3 | 1,200 Copper Arrows | 1,021.7 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | Oak Bow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 3% / 93% | 306,237 | 7,466.5 | 6,016.8 – 9,560.9 | 1,200 Copper Arrows | 928.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Oak Bow | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0 | 2% / 94% | 185,228 | 4,516.1 | 3,639.2 – 5,768.3 | 1,200 Copper Arrows | 641.36 | Kraken's Domain (dungeon) |

### Mốc 20

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Willow Bow | 0.865 | 0.844 – 0.979 | 0.672 – 1.47 | 389.4 | 85% / 13% | 167 | 2.2 | 1.7 – 3 | 724 Iron Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Willow Bow | 0.885 | 0.865 – 1.006 | 0.688 – 1.568 | 398.5 | 83% / 15% | 152 | 2 | 1.5 – 2.8 | 713 Iron Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Willow Bow | 0.908 | 0.884 – 1.032 | 0.7 – 1.683 | 408.5 | 84% / 13% | 73 | 0.9 | 0.7 – 1.3 | 700 Iron Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Willow Bow | 1.205 | 1.178 – 1.321 | 0.978 – 1.673 | 271.2 | 79% / 2% | 685 | 8.9 | 7 – 11.8 | 868 Iron Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Willow Bow | 1.287 | 1.26 – 1.422 | 1.038 – 1.792 | 289.6 | 78% / 23% | 446 | 5.8 | 4.5 – 7.8 | 846 Iron Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Willow Bow | 1.309 | 1.287 – 1.416 | 1.077 – 1.74 | 235.7 | 78% / 25% | 1,053 | 13.8 | 10.7 – 18.1 | 912 Iron Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Willow Bow | 1.526 | 1.501 – 1.645 | 1.255 – 1.998 | 228.9 | 73% / 26% | 1,203 | 15.7 | 12.3 – 20.6 | 920 Iron Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Willow Bow | 0.935 | 0.922 – 1.006 | 0.78 – 1.238 | 168.4 | 52% / 36% | 4,265 | 55.7 | 43.4 – 72.5 | 994 Iron Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Willow Bow | 1.353 | 1.33 – 1.44 | 1.13 – 1.672 | 173.9 | 7% / 34% | 2,465 | 32.2 | 25.2 – 42 | 987 Iron Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Willow Bow | 1.051 | 1.037 – 1.127 | 0.879 – 1.388 | 157.7 | 52% / 55% | 7,234 | 94.4 | 74.1 – 122.7 | 1,007 Iron Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Willow Bow | 1.138 | 1.123 – 1.186 | 0.946 – 1.327 | 64 | 59% / 52% | 6,830 | 89.2 | 71.7 – 115.8 | 1,122 Iron Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Willow Bow | 0.953 | 0.944 – 1.007 | 0.791 – 1.169 | 107.3 | 45% / 41% | 5,881 | 76.8 | 60.6 – 99 | 1,069 Iron Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Willow Bow | 1.258 | 1.239 – 1.344 | 1.05 – 1.589 | 161.7 | 55% / 48% | 6,646 | 86.8 | 67.9 – 112.8 | 1,002 Iron Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Willow Bow | 1.232 | 1.214 – 1.295 | 1.017 – 1.47 | 85.3 | 46% / 59% | 14,726 | 192.2 | 152.8 – 249.6 | 1,096 Iron Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Willow Bow | 0.734 | 0.727 – 0.776 | 0.609 – 0.879 | 66.1 | 3% / 73% | 32,765 | 427.7 | 343.7 – 555.8 | 1,119 Iron Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Willow Bow | 0.553 | 0.55 – 0.585 | 0.458 – 0.661 | 35.5 | 21% / 72% | 51,516 | 672.4 | 540 – 882.5 | 1,156 Iron Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Willow Bow | 1.185 | 1.17 – 1.242 | 0.983 – 1.388 | 71.1 | 5% / 62% | 17,004 | 221.9 | 177.9 – 289 | 1,113 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Willow Bow | 0.681 | 0.675 – 0.722 | 0.567 – 0.815 | 61.3 | 31% / 66% | 33,118 | 432.3 | 347.6 – 560.8 | 1,125 Iron Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Willow Bow | 0.634 | 0.625 – 0.661 | 0.518 – 0.738 | 19 | 3% / 72% | 29,260 | 381.9 | 309.1 – 500.9 | 1,177 Iron Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Willow Bow | 0.376 | 0.373 – 0.394 | 0.309 – 0.441 | 17.8 | 14% / 77% | 65,538 | 855.5 | 692.2 – 1,122.6 | 1,178 Iron Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Willow Bow | 0.782 | 0.779 – 0.826 | 0.648 – 0.933 | 39.1 | 28% / 72% | 32,240 | 420.8 | 337.8 – 551.4 | 1,152 Iron Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Willow Bow | 0.778 | 0.771 – 0.818 | 0.645 – 0.921 | 50 | 28% / 72% | 39,420 | 514.5 | 413.4 – 671.5 | 1,139 Iron Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Willow Bow | 0.352 | 0.351 – 0.373 | 0.292 – 0.423 | 26.4 | 14% / 79% | 46,486 | 606.8 | 488.5 – 793.2 | 1,168 Iron Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Willow Bow | 0.441 | 0.435 – 0.461 | 0.362 – 0.515 | 17.2 | 17% / 82% | 83,539 | 1,090.4 | 882.2 – 1,424.5 | 1,179 Iron Arrows | 31.82 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Willow Bow | 0.399 | 0.394 – 0.417 | 0.327 – 0.466 | 14.9 | 15% / 82% | 58,613 | 765.1 | 618.6 – 999.3 | 1,182 Iron Arrows | 37.51 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Willow Bow | 0.63 | 0.626 – 0.665 | 0.522 – 0.748 | 40.5 | 23% / 76% | 45,267 | 590.9 | 474.3 – 773.7 | 1,150 Iron Arrows | 4.61 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Willow Bow | 0.469 | 0.462 – 0.489 | 0.384 – 0.545 | 16.9 | 2% / 75% | 45,271 | 590.9 | 478 – 775.7 | 1,179 Iron Arrows | 4.31 | Murkwoods |
| Treant | 36 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.357 | 0 – 0.473 | — | 25% / 82% |  |  | 341.9 – 563.4 | 0 Topaz Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Willow Bow | 0.361 | 0.356 – 0.376 | 0.294 – 0.421 | 12 | 15% / 77% | 90,635 | 1,183 | 956 – 1,550.2 | 1,185 Iron Arrows | 114.28 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | Iron 2H Crossbow | 0.302 | 0.298 – 0.316 | 0.248 – 0.353 | 16.9 | 2% / 76% | 59,676 | 778.9 | 630.1 – 1,022.6 | 983 Topaz Bolts | 86.64 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Willow Bow | 1.067 | 1.053 – 1.107 | 0.875 – 1.237 | 32 | 48% / 76% | 65,738 | 858.1 | 689.8 – 1,125.2 | 1,161 Iron Arrows | 151.25 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Willow Bow | 0.318 | 0.329 – 0.363 | 0.273 – 0.57 | 9.5 | 2% / 79% | 54,888 | 716.4 | 578.5 – 936.2 | 1,188 Iron Arrows | 26.58 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Willow Bow | 0.315 | 0.31 – 0.329 | 0.258 – 0.367 | 8.8 | 13% / 84% | 89,855 | 1,172.9 | 947.1 – 1,531.5 | 1,189 Iron Arrows | 227.86 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Willow Bow | 0.212 | 0.21 – 0.222 | 0.173 – 0.247 | 6.4 | 9% / 79% | 84,877 | 1,107.9 | 894.1 – 1,448.9 | 1,192 Iron Arrows | 177.73 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Willow Bow | 0.513 | 0.506 – 0.537 | 0.422 – 0.599 | 17.1 | 19% / 8% | 53,198 | 694.4 | 561.8 – 911.5 | 1,179 Iron Arrows | 36.35 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Willow Bow | 0.315 | 0.31 – 0.329 | 0.257 – 0.367 | 10.9 | 12% / 84% | 62,629 | 817.5 | 660.6 – 1,067.6 | 1,187 Iron Arrows | 51.96 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Willow Bow | 0.357 | 0.351 – 0.372 | 0.291 – 0.414 | 10 | 16% / 78% | 56,143 | 732.8 | 591.9 – 959 | 1,188 Iron Arrows | 35.93 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Willow Bow | 0.286 | 0.282 – 0.299 | 0.233 – 0.333 | 8.6 | 11% / 84% | 69,133 | 902.4 | 728.6 – 1,178.3 | 1,190 Iron Arrows | 89.55 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Willow Bow | 0.423 | 0.418 – 0.441 | 0.346 – 0.494 | 11.5 | 16% / 82% | 107,072 | 1,397.6 | 1,129.5 – 1,825.4 | 1,186 Iron Arrows | 207.4 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Willow Bow | 0.135 | 0.132 – 0.14 | 0.11 – 0.157 | 1.5 | 8% / 87% | 85,581 | 1,117.1 | 900.5 – 1,453.2 | 1,198 Iron Arrows | 194.57 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Willow Bow | 0.249 | 0.245 – 0.259 | 0.202 – 0.289 | 4.2 | 1% / 86% | 95,082 | 1,241.1 | 1,001.1 – 1,617.6 | 1,195 Iron Arrows | 217.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Willow Bow | 0.236 | 0.233 – 0.246 | 0.192 – 0.274 | 7.6 | 1% / 79% | 80,854 | 1,055.4 | 851.9 – 1,379.8 | 1,191 Iron Arrows | 178.51 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Willow Bow | 0.318 | 0.314 – 0.332 | 0.259 – 0.369 | 8 | 13% / 85% | 102,017 | 1,331.6 | 1,075 – 1,735 | 1,190 Iron Arrows | 271.93 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Willow Bow | 0.187 | 0.194 – 0.214 | 0.161 – 0.309 | 6.7 | 11% / 85% | 107,921 | 1,408.7 | 1,136 – 1,836.9 | 1,192 Iron Arrows | 266.89 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Willow Bow | 0.41 | 0.404 – 0.427 | 0.334 – 0.476 | 10.5 | 15% / 82% | 61,079 | 797.2 | 644.1 – 1,041.6 | 1,187 Iron Arrows | 70.71 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.31 | 0 – 0.411 | — | 25% / 79% |  |  | 510 – 843.3 | 0 Topaz Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Willow Bow | 0.285 | 0.281 – 0.297 | 0.232 – 0.331 | 6.8 | 12% / 85% | 65,518 | 855.2 | 690.2 – 1,115.8 | 1,192 Iron Arrows | 62.22 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Iron 2H Crossbow | 0.225 | 0.222 – 0.235 | 0.183 – 0.262 | 7.6 | 16% / 79% | 82,948 | 1,082.7 | 874 – 1,415.5 | 992 Topaz Bolts | 224.75 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Willow Bow | 0.136 | 0.141 – 0.155 | 0.118 – 0.217 | 4.4 | 9% / 8% | 108,227 | 1,412.7 | 1,137.9 – 1,848 | 1,195 Iron Arrows | 280.83 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Willow Bow | 0.194 | 0.191 – 0.202 | 0.158 – 0.225 | 4.2 | 8% / 87% | 106,067 | 1,384.5 | 1,116.7 – 1,804.4 | 1,195 Iron Arrows | 260.53 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Willow Bow | 0.189 | 0.196 – 0.215 | 0.163 – 0.292 | 4.6 | 12% / 81% | 78,612 | 1,026.1 | 826.6 – 1,339.6 | 1,194 Iron Arrows | 165.8 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | Willow Bow | 0.191 | 0.188 – 0.199 | 0.155 – 0.222 | 4.8 | 9% / 81% | 81,014 | 1,057.5 | 853.1 – 1,383.6 | 1,194 Iron Arrows | 147.63 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Willow Bow | 0.177 | 0.183 – 0.201 | 0.152 – 0.273 | 4.8 | 12% / 82% | 126,268 | 1,648.1 | 1,327.9 – 2,151.8 | 1,194 Iron Arrows | 357.37 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Willow Bow | 0.267 | 0.262 – 0.277 | 0.217 – 0.309 | 3.7 | 13% / 83% | 91,475 | 1,194 | 963 – 1,558.8 | 1,196 Iron Arrows | 219.03 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Willow Bow | 0.246 | 0.243 – 0.257 | 0.2 – 0.286 | 4.9 | 1% / 86% | 112,376 | 1,466.8 | 1,183.3 – 1,912.7 | 1,194 Iron Arrows | 270.1 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Willow Bow | 0.126 | 0.124 – 0.132 | 0.103 – 0.148 | 4 | 5% / 87% | 146,926 | 1,917.8 | 1,546.9 – 2,499.3 | 1,195 Iron Arrows | 418.99 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Willow Bow | 0.243 | 0.239 – 0.253 | 0.198 – 0.282 | 4.8 | 11% / 83% | 92,675 | 1,209.7 | 975.9 – 1,579.3 | 1,194 Iron Arrows | 205.13 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Iron 2H Crossbow | 0.048 | 0.048 – 0.05 | 0.039 – 0.056 | 1.6 | 3% / 82% | 119,337 | 1,557.7 | 1,255.7 – 2,033.7 | 998 Topaz Bolts | 360.43 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Willow Bow | 0.222 | 0.23 – 0.254 | 0.191 – 0.368 | 5.7 | 13% / 84% | 116,320 | 1,518.3 | 1,223.8 – 1,979.8 | 1,193 Iron Arrows | 319.04 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Willow Bow | 0.298 | 0.294 – 0.312 | 0.244 – 0.349 | 13.4 | 11% / 86% | 137,728 | 1,797.7 | 1,453.2 – 2,341.8 | 1,184 Iron Arrows | 392.11 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.33 | 0 – 0.437 | — | 24% / 84% |  |  | 727.7 – 1,204.8 | 0 Topaz Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | Willow Bow | 0.157 | 0.154 – 0.163 | 0.127 – 0.182 | 3 | 7% / 82% | 118,916 | 1,552.2 | 1,251.7 – 2,026.3 | 1,196 Iron Arrows | 326.47 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Willow Bow | 0.164 | 0.16 – 0.17 | 0.133 – 0.19 | 2 | 7% / 89% | 139,994 | 1,827.3 | 1,473.2 – 2,376.6 | 1,198 Iron Arrows | 418.46 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Willow Bow | 0.312 | 0.307 – 0.325 | 0.254 – 0.362 | 5.5 | 13% / 85% | 81,225 | 1,060.2 | 855.4 – 1,382.5 | 1,193 Iron Arrows | 178.59 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Willow Bow | 0.148 | 0.145 – 0.154 | 0.12 – 0.172 | 2.8 | 6% / 87% | 145,936 | 1,904.9 | 1,536 – 2,480.3 | 1,197 Iron Arrows | 439.37 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Iron 2H Crossbow | 0.106 | 0.11 – 0.121 | 0.091 – 0.175 | 3.5 | 12% / 83% | 118,435 | 1,545.9 | 1,244.8 – 2,018.2 | 996 Topaz Bolts | 350.62 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Willow Bow | 0.175 | 0.172 – 0.182 | 0.142 – 0.203 | 2.8 | 8% / 88% | 132,820 | 1,733.7 | 1,397.9 – 2,257.3 | 1,197 Iron Arrows | 401.32 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.173 | 0 – 0.229 | — | 15% / 85% |  |  | 1,470.2 – 2,439.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Willow Bow | 0.269 | 0.263 – 0.279 | 0.218 – 0.311 | 3 | 12% / 85% | 126,814 | 1,655.3 | 1,334.8 – 2,155.7 | 1,196 Iron Arrows | 388.78 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Willow Bow | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 3 | 1% / 86% | 101,431 | 1,324 | 1,067.6 – 1,724.2 | 1,196 Iron Arrows | 277.59 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.155 | 0 – 0.204 | — | 12% / 89% |  |  | 1,090 – 1,751.7 | 0 Topaz Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.166 | 0 – 0.219 | — | 15% / 84% |  |  | 1,268.3 – 2,104.6 | 0 Topaz Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.237 | 0 – 0.313 | — | 18% / 87% |  |  | 1,448.2 – 2,349.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Iron 2H Crossbow | 0.101 | 0.104 – 0.112 | 0.087 – 0.142 | 2.1 | 1% / 85% | 151,284 | 1,974.7 | 1,591.2 – 2,577.7 | 998 Topaz Bolts | 469.61 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Willow Bow | 0.19 | 0.195 – 0.211 | 0.163 – 0.27 | 2.8 | 11% / 86% | 145,914 | 1,904.6 | 1,534.6 – 2,479.1 | 1,197 Iron Arrows | 449.19 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Willow Bow | 0.113 | 0.116 – 0.125 | 0.097 – 0.158 | 1.7 | 7% / 89% | 133,892 | 1,747.7 | 1,408.3 – 2,273.5 | 1,198 Iron Arrows | 414.43 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Willow Bow | 0.248 | 0.244 – 0.258 | 0.201 – 0.287 | 3.7 | 11% / 87% | 134,230 | 1,752.1 | 1,413.1 – 2,282.8 | 1,196 Iron Arrows | 415.38 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Willow Bow | 0.089 | 0.088 – 0.093 | 0.073 – 0.104 | 0.7 | 7% / 87% | 127,336 | 1,662.1 | 1,339.6 – 2,161.2 | 1,199 Iron Arrows | 373.38 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Willow Bow | 0.131 | 0.128 – 0.136 | 0.106 – 0.152 | 1.7 | 7% / 86% | 176,754 | 2,307.1 | 1,859.9 – 3,001.9 | 1,198 Iron Arrows | 547.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Willow Bow | 0.176 | 0.181 – 0.196 | 0.151 – 0.253 | 2.5 | 1% / 87% | 151,110 | 1,972.4 | 1,589.2 – 2,566.9 | 1,197 Iron Arrows | 467.9 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Accurate | Willow Bow | 0.109 | 0.107 – 0.114 | 0.089 – 0.127 | 1.6 | 6% / 85% | 157,030 | 2,049.7 | 1,652.3 – 2,675.6 | 1,198 Iron Arrows | 481.61 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Willow Bow | 0.114 | 0.112 – 0.118 | 0.093 – 0.133 | 1.2 | 6% / 9% | 175,148 | 2,286.2 | 1,842.8 – 2,955.4 | 1,198 Iron Arrows | 543.59 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Willow Bow | 0.104 | 0.102 – 0.107 | 0.084 – 0.12 | 1.3 | 5% / 9% | 180,350 | 2,354.1 | 1,897.5 – 3,042.9 | 1,198 Iron Arrows | 559.26 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.102 | 0 – 0.134 | — | 9% / 9% |  |  | 1,728.9 – 2,763 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Willow Bow | 0.103 | 0.101 – 0.106 | 0.083 – 0.119 | 1.2 | 5% / 9% | 170,671 | 2,227.7 | 1,795.7 – 2,879.8 | 1,198 Iron Arrows | 530.13 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Willow Bow | 0.129 | 0.127 – 0.135 | 0.105 – 0.15 | 1.6 | 6% / 89% | 180,473 | 2,355.7 | 1,899 – 3,044.2 | 1,198 Iron Arrows | 556.03 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Iron 2H Crossbow | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 1.1 | 6% / 87% | 162,658 | 2,123.1 | 1,711.3 – 2,761.4 | 999 Topaz Bolts | 500.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Willow Bow | 0.189 | 0.186 – 0.196 | 0.154 – 0.22 | 2.1 | 9% / 88% | 132,899 | 1,734.7 | 1,398.5 – 2,257.7 | 1,197 Iron Arrows | 408.99 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Iron 2H Crossbow | 0.067 | 0.066 – 0.069 | 0.054 – 0.078 | 1 | 6% / 87% | 197,432 | 2,577 | 2,077.1 – 3,351.5 | 999 Topaz Bolts | 610.16 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Iron 2H Crossbow | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.4 | 4% / 86% | 180,527 | 2,356.4 | 1,899 – 3,063.3 | 1,000 Topaz Bolts | 557.78 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.076 | 0 – 0.1 | — | 8% / 88% |  |  | 1,613.9 – 2,616.2 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Iron 2H Crossbow | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.5 | 8% / 86% | 166,284 | 2,170.5 | 1,749.6 – 2,823.6 | 998 Topaz Bolts | 515.45 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Willow Bow | 0.174 | 0.171 – 0.18 | 0.141 – 0.202 | 1.8 | 9% / 88% | 144,962 | 1,892.2 | 1,525.4 – 2,462.1 | 1,198 Iron Arrows | 447.36 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Willow Bow | 0.151 | 0.148 – 0.156 | 0.122 – 0.175 | 1.5 | 9% / 87% | 178,233 | 2,326.4 | 1,875.3 – 3,026.5 | 1,198 Iron Arrows | 552.21 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Willow Bow | 0.164 | 0.161 – 0.17 | 0.133 – 0.19 | 1.5 | 8% / 88% | 146,663 | 1,914.3 | 1,543.2 – 2,490.5 | 1,198 Iron Arrows | 453.53 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Iron 2H Crossbow | 0.071 | 0.069 – 0.073 | 0.057 – 0.082 | 1 | 6% / 87% | 226,768 | 2,959.9 | 2,385.7 – 3,849.4 | 999 Topaz Bolts | 684.43 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Willow Bow | 0.145 | 0.142 – 0.15 | 0.117 – 0.168 | 1 | 8% / 88% | 149,779 | 1,955 | 1,575.8 – 2,542.6 | 1,199 Iron Arrows | 463.51 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.042 | 0 – 0.054 | — | 7% / 89% |  |  | 1,449.5 – 2,331.2 | 0 Topaz Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Willow Bow | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 1.2 | 7% / 89% | 178,933 | 2,335.6 | 1,882.6 – 3,019.3 | 1,198 Iron Arrows | 550.98 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | Willow Bow | 0.079 | 0.077 – 0.082 | 0.064 – 0.092 | 0.2 | 6% / 9% | 154,889 | 2,021.7 | 1,629.2 – 2,616 | 1,200 Iron Arrows | 480.25 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Willow Bow | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.5 | 4% / 91% | 207,670 | 2,710.7 | 2,184.6 – 3,492.4 | 1,199 Iron Arrows | 634.29 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Willow Bow | 0.17 | 0.166 – 0.176 | 0.138 – 0.197 | 1.9 | 9% / 91% | 213,314 | 2,784.3 | 2,244.7 – 3,597.1 | 1,198 Iron Arrows | 659.52 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Willow Bow | 0.101 | 0.103 – 0.111 | 0.087 – 0.133 | 1 | 6% / 9% | 198,056 | 2,585.2 | 2,083.3 – 3,342.7 | 1,199 Iron Arrows | 599.44 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Willow Bow | 0.159 | 0.155 – 0.164 | 0.129 – 0.184 | 1.2 | 9% / 89% | 265,471 | 3,465.1 | 2,793.1 – 4,479.4 | 1,198 Iron Arrows | 768.25 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.042 | 0 – 0.055 | — | 6% / 89% |  |  | 2,474.1 – 3,987.6 | 0 Topaz Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Willow Bow | 0.115 | 0.117 – 0.127 | 0.099 – 0.151 | 1.1 | 7% / 89% | 179,463 | 2,342.5 | 1,887.7 – 3,030.5 | 1,199 Iron Arrows | 553.23 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.1 | 0 – 0.131 | — | 1% / 91% |  |  | 1,885.2 – 3,005.3 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Willow Bow | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 1 | 6% / 88% | 183,084 | 2,389.8 | 1,926.2 – 3,107.8 | 1,199 Iron Arrows | 560.59 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Willow Bow | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.6 | 6% / 9% | 229,099 | 2,990.4 | 2,410 – 3,868.1 | 1,199 Iron Arrows | 671.4 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Willow Bow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.3 | 3% / 91% | 220,851 | 2,882.7 | 2,323.1 – 3,709.7 | 1,200 Iron Arrows | 642.47 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Iron 2H Crossbow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.4 | 5% / 92% | 265,862 | 3,470.2 | 2,796.7 – 4,465.6 | 1,000 Topaz Bolts | 765.91 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.065 | 0 – 0.085 | — | 7% / 91% |  |  | 2,374.7 – 3,789 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Willow Bow | 0.093 | 0.093 – 0.1 | 0.079 – 0.112 | 0.6 | 6% / 9% | 88,215 | 1,151.5 | 927.9 – 1,489.4 | 1,199 Iron Arrows | 200.36 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Willow Bow | 0.154 | 0.15 – 0.159 | 0.125 – 0.178 | 1.6 | 14% / 91% | 267,591 | 3,492.8 | 2,815.6 – 4,495.7 | 1,198 Iron Arrows | 788.56 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Willow Bow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.6 | 6% / 88% | 277,994 | 3,628.6 | 2,924.4 – 4,717.8 | 1,199 Iron Arrows | 785.68 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.061 | — | 6% / 89% |  |  | 2,076.6 – 3,339 | 0 Topaz Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Willow Bow | 0.081 | 0.079 – 0.083 | 0.065 – 0.093 | 0.5 | 6% / 89% | 245,975 | 3,210.7 | 2,587.5 – 4,158.7 | 1,199 Iron Arrows | 677.57 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.038 | 0 – 0.05 | — | 7% / 9% |  |  | 2,530.7 – 4,070.4 | 0 Topaz Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Willow Bow | 0.059 | 0.059 – 0.063 | 0.05 – 0.07 | 0.2 | 5% / 91% | 246,631 | 3,219.2 | 2,594.2 – 4,147.8 | 1,200 Iron Arrows | 695.24 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Willow Bow | 0.103 | 0.104 – 0.113 | 0.089 – 0.132 | 1 | 7% / 89% | 225,799 | 2,947.3 | 2,375.1 – 3,811 | 1,199 Iron Arrows | 654.43 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Willow Bow | 0.13 | 0.127 – 0.135 | 0.105 – 0.151 | 0.8 | 8% / 9% | 294,387 | 3,842.6 | 3,097 – 4,969.2 | 1,199 Iron Arrows | 818.63 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Willow Bow | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 0.3 | 4% / 92% | 253,249 | 3,305.6 | 2,663.9 – 4,253.9 | 1,200 Iron Arrows | 696.99 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Iron 2H Crossbow | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 1 | 13% / 91% | 303,861 | 3,966.2 | 3,196.8 – 5,103.4 | 999 Topaz Bolts | 853.82 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Willow Bow | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 0.3 | 4% / 89% | 240,674 | 3,141.5 | 2,531.6 – 4,064.5 | 1,200 Iron Arrows | 719.79 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | Willow Bow | 0.08 | 0.078 – 0.082 | 0.065 – 0.092 | 0.5 | 5% / 9% | 247,386 | 3,229.1 | 2,602.3 – 4,177.2 | 1,199 Iron Arrows | 683.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Willow Bow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.4 | 6% / 89% | 255,194 | 3,331 | 2,684.4 – 4,309.5 | 1,200 Iron Arrows | 692.32 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Iron 2H Crossbow | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 4% / 89% | 271,389 | 3,542.4 | 2,854.7 – 4,583.5 | 1,000 Topaz Bolts | 751.32 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Willow Bow | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0.2 | 3% / 92% | 260,884 | 3,405.2 | 2,744.2 – 4,382.2 | 1,200 Iron Arrows | 708.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Iron 2H Crossbow | 0.029 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 4% / 89% | 276,749 | 3,612.3 | 2,911 – 4,674.2 | 1,000 Topaz Bolts | 747.3 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Iron 2H Crossbow | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.3 | 5% / 89% | 290,402 | 3,790.5 | 3,054.7 – 4,926.3 | 1,000 Topaz Bolts | 777.03 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Willow Bow | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.2 | 3% / 92% | 279,478 | 3,648 | 2,939.7 – 4,694.6 | 1,200 Iron Arrows | 760.94 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | Willow Bow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 5% / 91% | 272,872 | 3,561.7 | 2,870.3 – 4,608.2 | 1,200 Iron Arrows | 745.77 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Willow Bow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.3 | 4% / 91% | 269,185 | 3,513.6 | 2,831.5 – 4,521.6 | 1,200 Iron Arrows | 718.48 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Willow Bow | 0.032 | 0.032 – 0.033 | 0.026 – 0.037 | 0 | 3% / 92% | 253,937 | 3,314.6 | 2,671 – 4,265.6 | 1,200 Iron Arrows | 690.63 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Willow Bow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.4 | 6% / 9% | 273,768 | 3,573.4 | 2,879.8 – 4,622.8 | 1,200 Iron Arrows | 733.39 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Iron 2H Crossbow | 0.034 | 0.034 – 0.035 | 0.028 – 0.04 | 0.3 | 4% / 89% | 302,254 | 3,945.2 | 3,179.4 – 5,124 | 1,000 Topaz Bolts | 792.84 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | Willow Bow | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 0.1 | 4% / 91% | 241,154 | 3,147.7 | 2,536.6 – 4,050.8 | 1,200 Iron Arrows | 688.12 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Iron 2H Crossbow | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 0.3 | 5% / 89% | 305,099 | 3,982.4 | 3,209.3 – 5,167.6 | 1,000 Topaz Bolts | 796.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Willow Bow | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 0.2 | 3% / 92% | 362,730 | 4,734.6 | 3,815.5 – 6,092.9 | 1,200 Iron Arrows | 916.31 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.024 | 0 – 0.031 | — | 4% / 91% |  |  | 2,381.6 – 3,798.2 | 0 Topaz Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.018 | 0 – 0.024 | — | 3% / 9% |  |  | 2,604.1 – 4,177.5 | 0 Topaz Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Willow Bow | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.1 | 3% / 92% | 243,936 | 3,184 | 2,565.8 – 4,097.6 | 1,200 Iron Arrows | 673.78 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Willow Bow | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 0.4 | 5% / 91% | 207,529 | 2,708.8 | 2,183 – 3,493.3 | 1,200 Iron Arrows | 622.29 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Willow Bow | 0.043 | 0.043 – 0.045 | 0.035 – 0.051 | 0.3 | 4% / 9% | 298,150 | 3,891.7 | 3,136.2 – 5,035.4 | 1,200 Iron Arrows | 823.47 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Willow Bow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.3 | 3% / 92% | 275,952 | 3,601.9 | 2,902.7 – 4,635.2 | 1,200 Iron Arrows | 769 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Willow Bow | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.2 | 3% / 92% | 324,004 | 4,229.1 | 3,408.1 – 5,442.4 | 1,200 Iron Arrows | 817.03 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Willow Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.068 | 0.3 | 5% / 9% | 265,245 | 3,462.2 | 2,790.1 – 4,479.3 | 1,200 Iron Arrows | 661.58 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Iron 2H Crossbow | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.3 | 4% / 9% | 265,602 | 3,466.8 | 2,793.8 – 4,485.7 | 1,000 Topaz Bolts | 743.9 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.048 | 0 – 0.063 | — | 6% / 92% |  |  | 2,494.8 – 3,977.4 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.065 | 0 – 0.086 | — | 7% / 9% |  |  | 2,416.1 – 3,856 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Willow Bow | 0.065 | 0.064 – 0.067 | 0.053 – 0.075 | 0.4 | 5% / 91% | 315,650 | 4,120.1 | 3,320.4 – 5,305.7 | 1,200 Iron Arrows | 803.42 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Willow Bow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.2 | 5% / 9% | 240,739 | 3,142.3 | 2,532.2 – 4,066.1 | 1,200 Iron Arrows | 663 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.04 | 0 – 0.052 | — | 6% / 9% |  |  | 2,491.8 – 4,006.9 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.057 | 0 – 0.074 | — | 7% / 92% |  |  | 2,513.2 – 4,006.8 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | Iron 2H Crossbow | 0 | 0 – 0.059 | 0 – 0.077 | — | 7% / 91% |  |  | 1,958.1 – 3,123.6 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Iron 2H Crossbow | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.1 | 3% / 9% | 307,916 | 4,019.2 | 3,238.8 – 5,200.9 | 1,000 Topaz Bolts | 805 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | Willow Bow | 0.059 | 0.057 – 0.061 | 0.048 – 0.068 | 0.2 | 4% / 91% | 300,890 | 3,927.4 | 3,165 – 5,061.3 | 1,200 Iron Arrows | 800.89 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Willow Bow | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.1 | 3% / 92% | 247,520 | 3,230.8 | 2,603.6 – 4,157.7 | 1,200 Iron Arrows | 720.97 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | Willow Bow | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.2 | 4% / 91% | 262,251 | 3,423.1 | 2,758.5 – 4,408 | 1,200 Iron Arrows | 695.88 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Willow Bow | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0 | 4% / 92% | 159,598 | 2,083.2 | 1,678.7 – 2,680.9 | 1,200 Iron Arrows | 457.05 | Kraken's Domain (dungeon) |

### Mốc 30

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Maple Bow | 0.933 | 0.898 – 1.062 | 0.715 – 1.893 | 420.1 | 88% / 9% | 101 | 0.5 | 0.3 – 0.6 | 686 Steel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Maple Bow | 0.957 | 0.924 – 1.089 | 0.729 – 2.051 | 430.5 | 87% / 1% | 89 | 0.4 | 0.3 – 0.6 | 673 Steel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Maple Bow | 0.97 | 0.936 – 1.108 | 0.739 – 2.23 | 436.6 | 87% / 8% | 42 | 0.2 | 0.1 – 0.3 | 666 Steel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Maple Bow | 1.46 | 1.418 – 1.618 | 1.176 – 2.152 | 328.5 | 84% / 13% | 369 | 1.7 | 1.3 – 2.3 | 798 Steel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Maple Bow | 1.517 | 1.468 – 1.704 | 1.212 – 2.341 | 341.3 | 83% / 14% | 208 | 0.9 | 0.7 – 1.3 | 782 Steel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Maple Bow | 1.64 | 1.608 – 1.808 | 1.324 – 2.254 | 295.2 | 83% / 16% | 490 | 2.2 | 1.7 – 3 | 839 Steel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Maple Bow | 1.933 | 1.893 – 2.131 | 1.559 – 2.685 | 290 | 8% / 16% | 460 | 2.1 | 1.6 – 2.8 | 845 Steel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Maple Bow | 1.351 | 1.327 – 1.469 | 1.106 – 1.891 | 243.3 | 66% / 23% | 2,086 | 9.4 | 7.3 – 12.4 | 902 Steel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Maple Bow | 1.789 | 1.76 – 1.927 | 1.471 – 2.295 | 230 | 78% / 21% | 1,244 | 5.6 | 4.4 – 7.4 | 919 Steel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Maple Bow | 1.552 | 1.528 – 1.686 | 1.277 – 2.148 | 232.9 | 66% / 35% | 3,412 | 15.4 | 12.1 – 20.2 | 915 Steel Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Maple Bow | 1.854 | 1.816 – 1.93 | 1.536 – 2.152 | 104.3 | 7% / 33% | 3,642 | 16.4 | 13 – 21.2 | 1,072 Steel Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Maple Bow | 1.532 | 1.508 – 1.638 | 1.281 – 1.95 | 172.4 | 61% / 26% | 3,016 | 13.6 | 10.7 – 17.8 | 989 Steel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Maple Bow | 1.759 | 1.735 – 1.908 | 1.448 – 2.442 | 226.2 | 68% / 3% | 2,962 | 13.4 | 10.5 – 17.6 | 923 Steel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Maple Bow | 2.019 | 1.989 – 2.147 | 1.678 – 2.477 | 139.8 | 62% / 38% | 7,376 | 33.3 | 26.4 – 43.2 | 1,029 Steel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Maple Bow | 1.326 | 1.31 – 1.405 | 1.104 – 1.629 | 119.3 | 44% / 61% | 22,075 | 99.7 | 78.8 – 128.9 | 1,054 Steel Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Maple Bow | 1.05 | 1.04 – 1.112 | 0.873 – 1.262 | 67.5 | 32% / 58% | 34,762 | 157.1 | 126.1 – 204.2 | 1,117 Steel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Maple Bow | 1.924 | 1.888 – 2.02 | 1.588 – 2.276 | 115.5 | 65% / 43% | 10,134 | 45.8 | 36.2 – 59.1 | 1,059 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Maple Bow | 1.254 | 1.239 – 1.326 | 1.043 – 1.532 | 112.9 | 46% / 5% | 21,265 | 96.1 | 75.9 – 124.1 | 1,062 Steel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Maple Bow | 1.386 | 1.369 – 1.445 | 1.139 – 1.608 | 41.6 | 45% / 57% | 19,304 | 87.2 | 70 – 114.2 | 1,149 Steel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Maple Bow | 0.743 | 0.737 – 0.782 | 0.615 – 0.878 | 35.2 | 21% / 67% | 48,915 | 221 | 177.5 – 290.1 | 1,157 Steel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Maple Bow | 1.547 | 1.525 – 1.62 | 1.281 – 1.822 | 77.3 | 42% / 57% | 21,166 | 95.6 | 76.4 – 124.8 | 1,105 Steel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Maple Bow | 1.453 | 1.433 – 1.535 | 1.201 – 1.761 | 93.4 | 42% / 57% | 25,712 | 116.2 | 92.1 – 149.9 | 1,086 Steel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Maple Bow | 0.691 | 0.687 – 0.733 | 0.578 – 0.832 | 51.8 | 21% / 7% | 35,650 | 161.1 | 129.4 – 210 | 1,137 Steel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Maple Bow | 0.867 | 0.86 – 0.913 | 0.718 – 1.017 | 33.9 | 25% / 74% | 66,417 | 300.1 | 241.1 – 394 | 1,158 Steel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Maple Bow | 0.796 | 0.789 – 0.835 | 0.656 – 0.931 | 29.9 | 23% / 74% | 47,017 | 212.4 | 170.9 – 278.2 | 1,164 Steel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Maple Bow | 1.176 | 1.164 – 1.242 | 0.975 – 1.438 | 75.6 | 35% / 65% | 32,548 | 147.1 | 117.5 – 191.8 | 1,108 Steel Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Maple Bow | 0.933 | 0.922 – 0.973 | 0.768 – 1.085 | 33.6 | 29% / 63% | 34,641 | 156.5 | 125.8 – 205.5 | 1,159 Steel Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Powerful | Steel 2H Crossbow | 0.042 | 0.046 – 0.76 | 0.037 – 0.994 | 2.1 | 38% / 75% | 28,127 | 127.1 | 99.4 – 163.4 | 998 Sapphire Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Maple Bow | 0.721 | 0.714 – 0.756 | 0.595 – 0.842 | 24 | 23% / 67% | 71,832 | 324.6 | 261.6 – 424.7 | 1,171 Steel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | Steel 2H Crossbow | 0.627 | 0.623 – 0.661 | 0.519 – 0.743 | 35 | 3% / 66% | 46,452 | 209.9 | 168.6 – 275.5 | 964 Sapphire Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Maple Bow | 1.882 | 1.857 – 1.966 | 1.561 – 2.191 | 56.5 | 63% / 65% | 50,455 | 228 | 183.2 – 296.6 | 1,131 Steel Arrows | 5.52 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Maple Bow | 0.559 | 0.583 – 0.647 | 0.482 – 1.148 | 16.8 | 29% / 7% | 42,680 | 192.8 | 155.6 – 251.9 | 1,180 Steel Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Maple Bow | 0.647 | 0.64 – 0.677 | 0.532 – 0.757 | 18.2 | 19% / 77% | 74,635 | 337.2 | 272.9 – 442.4 | 1,178 Steel Arrows | 15.25 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | Steel 2H Crossbow | 0.449 | 0.445 – 0.471 | 0.37 – 0.526 | 19.2 | 21% / 7% | 68,686 | 310.3 | 251.2 – 407 | 980 Sapphire Bolts | 3.06 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Maple Bow | 1.044 | 1.035 – 1.095 | 0.862 – 1.223 | 34.8 | 28% / 70% | 41,055 | 185.5 | 149 – 243.5 | 1,157 Steel Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Maple Bow | 0.632 | 0.627 – 0.663 | 0.521 – 0.739 | 21.9 | 18% / 77% | 51,853 | 234.3 | 189.2 – 306.9 | 1,173 Steel Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Maple Bow | 0.714 | 0.707 – 0.748 | 0.588 – 0.835 | 20.1 | 23% / 69% | 45,379 | 205 | 165.8 – 268.8 | 1,175 Steel Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Maple Bow | 0.587 | 0.58 – 0.614 | 0.483 – 0.687 | 17.6 | 17% / 78% | 57,734 | 260.9 | 211.1 – 342.3 | 1,178 Steel Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Maple Bow | 0.874 | 0.866 – 0.916 | 0.722 – 1.021 | 23.8 | 23% / 74% | 85,487 | 386.2 | 311.4 – 505.5 | 1,171 Steel Arrows | 0.24 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Maple Bow | 0.317 | 0.311 – 0.328 | 0.258 – 0.368 | 3.5 | 12% / 82% | 73,935 | 334.1 | 269.4 – 436.1 | 1,196 Steel Arrows | 6.34 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Maple Bow | 0.525 | 0.517 – 0.548 | 0.428 – 0.61 | 8.9 | 15% / 82% | 81,699 | 369.1 | 298.1 – 482.5 | 1,189 Steel Arrows | 7.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | Steel 2H Crossbow | 0.487 | 0.483 – 0.511 | 0.402 – 0.57 | 22.4 | 23% / 7% | 65,610 | 296.4 | 239.3 – 388.2 | 977 Sapphire Bolts | 4.85 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Maple Bow | 0.648 | 0.64 – 0.678 | 0.532 – 0.757 | 16.2 | 19% / 8% | 86,554 | 391.1 | 316.3 – 513.5 | 1,180 Steel Arrows | 30.41 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Maple Bow | 0.335 | 0.35 – 0.388 | 0.288 – 0.62 | 12.1 | 17% / 79% | 91,146 | 411.8 | 332.8 – 537.9 | 1,185 Steel Arrows | 15.59 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Maple Bow | 0.835 | 0.828 – 0.875 | 0.688 – 0.976 | 21.5 | 22% / 75% | 49,140 | 222 | 179.4 – 290.9 | 1,174 Steel Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.668 | 0 – 0.879 | — | 38% / 7% |  |  | 143.3 – 235.4 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Maple Bow | 0.593 | 0.586 – 0.619 | 0.485 – 0.692 | 14.1 | 17% / 79% | 55,590 | 251.2 | 203.1 – 329.6 | 1,183 Steel Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Steel 2H Crossbow | 0.496 | 0.489 – 0.519 | 0.407 – 0.579 | 16.8 | 24% / 7% | 67,883 | 306.7 | 248.1 – 402.7 | 983 Sapphire Bolts | 31.86 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Maple Bow | 0.248 | 0.258 – 0.286 | 0.214 – 0.448 | 8 | 13% / 72% | 90,298 | 408 | 329.2 – 533.4 | 1,190 Steel Arrows | 27.9 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Maple Bow | 0.404 | 0.398 – 0.421 | 0.329 – 0.47 | 8.7 | 12% / 83% | 92,129 | 416.3 | 336.1 – 544.1 | 1,189 Steel Arrows | 15.89 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Maple Bow | 0.346 | 0.359 – 0.399 | 0.298 – 0.603 | 8.4 | 18% / 74% | 66,416 | 300.1 | 242.2 – 392.3 | 1,190 Steel Arrows | 3.84 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Steel 2H Crossbow | 0.412 | 0.407 – 0.43 | 0.337 – 0.481 | 14.7 | 19% / 73% | 67,619 | 305.5 | 247 – 401.1 | 985 Sapphire Bolts | 0.58 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Maple Bow | 0.325 | 0.337 – 0.374 | 0.28 – 0.568 | 8.9 | 17% / 75% | 107,348 | 485 | 391.6 – 633.9 | 1,189 Steel Arrows | 69.53 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Maple Bow | 0.568 | 0.558 – 0.59 | 0.462 – 0.659 | 7.9 | 19% / 77% | 78,406 | 354.3 | 286 – 463.1 | 1,190 Steel Arrows | 12.72 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Maple Bow | 0.516 | 0.508 – 0.538 | 0.42 – 0.601 | 10.3 | 15% / 81% | 97,047 | 438.5 | 354.2 – 573.9 | 1,187 Steel Arrows | 14.53 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Maple Bow | 0.262 | 0.259 – 0.275 | 0.215 – 0.308 | 8.4 | 8% / 82% | 127,260 | 575 | 464.2 – 751.6 | 1,190 Steel Arrows | 81.56 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Maple Bow | 0.503 | 0.495 – 0.524 | 0.41 – 0.586 | 9.8 | 17% / 76% | 79,383 | 358.7 | 289.7 – 469.3 | 1,188 Steel Arrows | 7.31 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Steel 2H Crossbow | 0.109 | 0.107 – 0.113 | 0.088 – 0.127 | 3.5 | 5% / 74% | 101,198 | 457.2 | 368.8 – 597.8 | 996 Sapphire Bolts | 81.61 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Maple Bow | 0.405 | 0.42 – 0.466 | 0.348 – 0.777 | 10.4 | 2% / 78% | 97,295 | 439.6 | 355.1 – 574.1 | 1,187 Steel Arrows | 47.84 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Maple Bow | 0.603 | 0.6 – 0.634 | 0.499 – 0.714 | 27.1 | 17% / 8% | 115,402 | 521.4 | 419.7 – 681.6 | 1,167 Steel Arrows | 71.63 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.736 | 0 – 0.969 | — | 36% / 78% |  |  | 209.5 – 344.9 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Steel 2H Crossbow | 0.347 | 0.341 – 0.361 | 0.282 – 0.402 | 9.5 | 17% / 75% | 101,620 | 459.1 | 370.8 – 600.6 | 990 Sapphire Bolts | 56.04 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Maple Bow | 0.355 | 0.348 – 0.369 | 0.288 – 0.411 | 4.3 | 11% / 85% | 124,148 | 560.9 | 452.5 – 731.8 | 1,195 Steel Arrows | 94.85 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Maple Bow | 0.66 | 0.651 – 0.69 | 0.541 – 0.771 | 11.7 | 19% / 79% | 68,503 | 309.5 | 250.1 – 405.5 | 1,186 Steel Arrows | 4.13 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Maple Bow | 0.316 | 0.312 – 0.33 | 0.257 – 0.367 | 5.9 | 1% / 83% | 127,888 | 577.8 | 466.3 – 754.4 | 1,193 Steel Arrows | 100.37 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Steel 2H Crossbow | 0.202 | 0.21 – 0.232 | 0.174 – 0.393 | 6.7 | 18% / 76% | 101,938 | 460.6 | 371.4 – 602.3 | 993 Sapphire Bolts | 76.33 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Maple Bow | 0.38 | 0.374 – 0.396 | 0.309 – 0.441 | 6 | 12% / 85% | 117,887 | 532.6 | 429.8 – 695.1 | 1,193 Steel Arrows | 93.76 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.395 | 0 – 0.523 | — | 23% / 78% |  |  | 442.9 – 732.8 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Maple Bow | 0.596 | 0.586 – 0.619 | 0.484 – 0.691 | 6.7 | 18% / 79% | 107,778 | 487 | 393 – 636.8 | 1,192 Steel Arrows | 90.23 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Maple Bow | 0.447 | 0.439 – 0.465 | 0.364 – 0.519 | 6.6 | 16% / 8% | 89,431 | 404.1 | 326.1 – 528.4 | 1,192 Steel Arrows | 49.28 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.349 | 0 – 0.462 | — | 19% / 85% |  |  | 336 – 555.1 | 0 Sapphire Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.382 | 0 – 0.502 | — | 23% / 78% |  |  | 382.3 – 632.6 | 0 Sapphire Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Steel 2H Crossbow | 0.033 | 0.036 – 0.549 | 0.029 – 0.723 | 0.7 | 27% / 82% | 125,234 | 565.8 | 455 – 735.7 | 999 Sapphire Bolts | 105.13 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Steel 2H Crossbow | 0.206 | 0.213 – 0.234 | 0.177 – 0.328 | 4.3 | 16% / 79% | 132,413 | 598.3 | 481.9 – 782.6 | 996 Sapphire Bolts | 125.65 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Maple Bow | 0.367 | 0.381 – 0.419 | 0.317 – 0.591 | 5.4 | 16% / 81% | 125,714 | 568 | 457.8 – 743 | 1,193 Steel Arrows | 108.61 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Maple Bow | 0.221 | 0.229 – 0.251 | 0.19 – 0.346 | 3.3 | 1% / 85% | 119,382 | 539.4 | 434.5 – 704 | 1,196 Steel Arrows | 107.77 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Maple Bow | 0.553 | 0.542 – 0.574 | 0.45 – 0.641 | 8.3 | 16% / 81% | 115,629 | 522.4 | 421.8 – 682.9 | 1,190 Steel Arrows | 102.29 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Maple Bow | 0.212 | 0.208 – 0.22 | 0.172 – 0.246 | 1.7 | 1% / 83% | 114,512 | 517.4 | 417.1 – 675.6 | 1,198 Steel Arrows | 83.72 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Maple Bow | 0.285 | 0.28 – 0.297 | 0.231 – 0.33 | 3.8 | 1% / 82% | 157,676 | 712.4 | 574.6 – 930.1 | 1,195 Steel Arrows | 152.45 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Maple Bow | 0.344 | 0.356 – 0.391 | 0.296 – 0.556 | 4.8 | 15% / 82% | 131,057 | 592.1 | 477.1 – 773.1 | 1,194 Steel Arrows | 117.44 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Steel 2H Crossbow | 0.252 | 0.248 – 0.263 | 0.205 – 0.292 | 5.4 | 13% / 79% | 138,234 | 624.6 | 503.9 – 817 | 994 Sapphire Bolts | 119.22 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Maple Bow | 0.254 | 0.249 – 0.264 | 0.206 – 0.295 | 2.7 | 8% / 87% | 158,500 | 716.1 | 577.4 – 932.4 | 1,197 Steel Arrows | 156.54 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Maple Bow | 0.229 | 0.225 – 0.239 | 0.186 – 0.266 | 2.9 | 7% / 87% | 162,633 | 734.8 | 592.5 – 956.9 | 1,196 Steel Arrows | 167.79 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.236 | 0 – 0.313 | — | 13% / 87% |  |  | 542.5 – 877.3 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Maple Bow | 0.228 | 0.224 – 0.237 | 0.185 – 0.264 | 2.8 | 7% / 87% | 154,333 | 697.3 | 562.3 – 908 | 1,197 Steel Arrows | 148.33 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Maple Bow | 0.288 | 0.283 – 0.3 | 0.234 – 0.334 | 3.5 | 1% / 86% | 162,669 | 735 | 592.8 – 957.5 | 1,196 Steel Arrows | 187.96 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Steel 2H Crossbow | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 2.8 | 9% / 82% | 145,896 | 659.2 | 531.5 – 860.5 | 997 Sapphire Bolts | 170.92 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Maple Bow | 0.43 | 0.421 – 0.447 | 0.349 – 0.498 | 4.8 | 13% / 83% | 116,794 | 527.7 | 425.7 – 689 | 1,194 Steel Arrows | 101.5 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Steel 2H Crossbow | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 2.4 | 9% / 83% | 177,817 | 803.4 | 647.8 – 1,048.8 | 998 Sapphire Bolts | 199.19 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Steel 2H Crossbow | 0.103 | 0.101 – 0.107 | 0.084 – 0.119 | 1.1 | 6% / 81% | 161,639 | 730.3 | 588.7 – 953.9 | 999 Sapphire Bolts | 181.12 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.179 | 0 – 0.237 | — | 12% / 84% |  |  | 505.4 – 839.2 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Steel 2H Crossbow | 0.226 | 0.222 – 0.235 | 0.184 – 0.262 | 3.5 | 12% / 81% | 148,348 | 670.3 | 540.6 – 876.3 | 996 Sapphire Bolts | 155.85 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Maple Bow | 0.398 | 0.39 – 0.413 | 0.323 – 0.462 | 4.1 | 13% / 84% | 127,991 | 578.3 | 466.4 – 755 | 1,195 Steel Arrows | 113.48 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Maple Bow | 0.342 | 0.335 – 0.354 | 0.278 – 0.396 | 3.3 | 13% / 83% | 160,535 | 725.3 | 584.9 – 946.9 | 1,196 Steel Arrows | 174.37 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Maple Bow | 0.376 | 0.369 – 0.391 | 0.306 – 0.437 | 3.5 | 12% / 84% | 129,874 | 586.8 | 473.2 – 766.1 | 1,196 Steel Arrows | 116.62 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Steel 2H Crossbow | 0.17 | 0.167 – 0.176 | 0.138 – 0.197 | 2.4 | 1% / 83% | 204,825 | 925.5 | 746.2 – 1,208.2 | 998 Sapphire Bolts | 297.46 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Maple Bow | 0.339 | 0.333 – 0.352 | 0.276 – 0.394 | 2.4 | 12% / 84% | 133,002 | 600.9 | 484.5 – 784.5 | 1,197 Steel Arrows | 121.8 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.109 | 0 – 0.143 | — | 1% / 86% |  |  | 459.8 – 762.6 | 0 Sapphire Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Maple Bow | 0.306 | 0.3 – 0.317 | 0.249 – 0.355 | 2.8 | 1% / 86% | 160,027 | 723 | 583 – 941.5 | 1,197 Steel Arrows | 181.97 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | Maple Bow | 0.198 | 0.194 – 0.205 | 0.161 – 0.229 | 0.5 | 9% / 87% | 139,834 | 631.8 | 509.2 – 821.4 | 1,199 Steel Arrows | 129.71 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Maple Bow | 0.168 | 0.165 – 0.174 | 0.137 – 0.195 | 1.2 | 7% / 89% | 190,890 | 862.5 | 695.2 – 1,120.4 | 1,199 Steel Arrows | 248.44 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Maple Bow | 0.381 | 0.374 – 0.397 | 0.31 – 0.442 | 4.3 | 13% / 88% | 195,388 | 882.8 | 712.1 – 1,150.7 | 1,195 Steel Arrows | 214.35 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Maple Bow | 0.21 | 0.216 – 0.234 | 0.181 – 0.304 | 2 | 9% / 86% | 177,929 | 803.9 | 647.8 – 1,046 | 1,198 Steel Arrows | 248.23 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Maple Bow | 0.376 | 0.368 – 0.389 | 0.305 – 0.436 | 2.9 | 13% / 86% | 238,518 | 1,077.7 | 869 – 1,403.4 | 1,196 Steel Arrows | 399.92 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.109 | 0 – 0.143 | — | 1% / 85% |  |  | 785.2 – 1,305.3 | 0 Sapphire Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Maple Bow | 0.239 | 0.245 – 0.266 | 0.206 – 0.348 | 2.4 | 11% / 86% | 161,022 | 727.5 | 586.2 – 946.8 | 1,197 Steel Arrows | 185.28 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Steel 2H Crossbow | 0.013 | 0.014 – 0.241 | 0.011 – 0.317 | 0.2 | 15% / 88% | 171,697 | 775.8 | 623.6 – 1,008.3 | 1,000 Sapphire Bolts | 210.84 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Maple Bow | 0.214 | 0.21 – 0.222 | 0.174 – 0.248 | 2.2 | 9% / 84% | 166,904 | 754.1 | 608 – 984.6 | 1,197 Steel Arrows | 214.89 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Maple Bow | 0.231 | 0.226 – 0.239 | 0.187 – 0.268 | 1.4 | 9% / 87% | 206,941 | 935 | 753.7 – 1,216.3 | 1,198 Steel Arrows | 336.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Maple Bow | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.8 | 5% / 89% | 203,776 | 920.7 | 742.1 – 1,194.4 | 1,199 Steel Arrows | 340.64 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Steel 2H Crossbow | 0.122 | 0.119 – 0.126 | 0.099 – 0.141 | 1 | 8% / 91% | 250,040 | 1,129.7 | 910.6 – 1,453.7 | 999 Sapphire Bolts | 430.12 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.157 | 0 – 0.206 | — | 1% / 88% |  |  | 754.8 – 1,217.5 | 0 Sapphire Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Maple Bow | 0.205 | 0.207 – 0.225 | 0.177 – 0.264 | 1.2 | 9% / 87% | 58,925 | 266.2 | 214.6 – 346.3 | 1,198 Steel Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Maple Bow | 0.368 | 0.361 – 0.381 | 0.299 – 0.427 | 3.8 | 21% / 89% | 247,016 | 1,116.1 | 900.2 – 1,445.4 | 1,195 Steel Arrows | 398.66 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Maple Bow | 0.188 | 0.184 – 0.195 | 0.153 – 0.219 | 1.4 | 8% / 85% | 254,399 | 1,149.4 | 926.5 – 1,500.4 | 1,198 Steel Arrows | 452.06 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.118 | 0 – 0.154 | — | 9% / 86% |  |  | 661.2 – 1,096 | 0 Sapphire Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Maple Bow | 0.191 | 0.187 – 0.198 | 0.155 – 0.221 | 1.2 | 9% / 86% | 226,407 | 1,023 | 824.6 – 1,330.6 | 1,198 Steel Arrows | 413.53 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.1 | 0 – 0.129 | — | 1% / 87% |  |  | 811.1 – 1,329.4 | 0 Sapphire Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Maple Bow | 0.143 | 0.143 – 0.153 | 0.121 – 0.172 | 0.5 | 7% / 89% | 225,264 | 1,017.8 | 820.2 – 1,323.1 | 1,199 Steel Arrows | 397.44 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Maple Bow | 0.218 | 0.224 – 0.242 | 0.188 – 0.309 | 2 | 1% / 86% | 203,802 | 920.8 | 742 – 1,198.1 | 1,198 Steel Arrows | 341.4 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Maple Bow | 0.312 | 0.305 – 0.323 | 0.253 – 0.362 | 2 | 12% / 87% | 267,020 | 1,206.5 | 972.6 – 1,570.1 | 1,198 Steel Arrows | 479.56 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Maple Bow | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 0.7 | 5% / 9% | 235,306 | 1,063.2 | 856.9 – 1,375 | 1,199 Steel Arrows | 428.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Steel 2H Crossbow | 0.312 | 0.305 – 0.323 | 0.253 – 0.361 | 2.6 | 2% / 89% | 281,411 | 1,271.5 | 1,025.2 – 1,641.6 | 997 Sapphire Bolts | 501.53 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Maple Bow | 0.12 | 0.117 – 0.124 | 0.098 – 0.139 | 0.7 | 6% / 86% | 222,563 | 1,005.6 | 810.5 – 1,307.5 | 1,199 Steel Arrows | 344.26 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | Maple Bow | 0.196 | 0.191 – 0.203 | 0.159 – 0.227 | 1.1 | 8% / 88% | 225,248 | 1,017.7 | 820.3 – 1,323.7 | 1,199 Steel Arrows | 407 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Maple Bow | 0.161 | 0.158 – 0.167 | 0.131 – 0.187 | 0.9 | 8% / 86% | 236,012 | 1,066.4 | 859.5 – 1,386.7 | 1,199 Steel Arrows | 435.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Steel 2H Crossbow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.6 | 6% / 86% | 250,921 | 1,133.7 | 913.7 – 1,474 | 999 Sapphire Bolts | 455.64 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Maple Bow | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 0.6 | 5% / 9% | 243,120 | 1,098.5 | 885.3 – 1,420.9 | 1,199 Steel Arrows | 447.18 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Steel 2H Crossbow | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.5 | 6% / 86% | 256,301 | 1,158 | 933.3 – 1,505.5 | 1,000 Sapphire Bolts | 474.25 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Steel 2H Crossbow | 0.096 | 0.094 – 0.1 | 0.078 – 0.112 | 0.8 | 7% / 85% | 267,467 | 1,208.5 | 974 – 1,571.4 | 999 Sapphire Bolts | 497.09 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Maple Bow | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.4 | 4% / 9% | 260,365 | 1,176.4 | 948.1 – 1,521.9 | 1,200 Steel Arrows | 479.01 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | Maple Bow | 0.167 | 0.163 – 0.172 | 0.135 – 0.193 | 0.8 | 7% / 88% | 249,651 | 1,128 | 909.1 – 1,466.7 | 1,199 Steel Arrows | 456.14 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Maple Bow | 0.124 | 0.121 – 0.129 | 0.101 – 0.144 | 0.7 | 6% / 89% | 249,713 | 1,128.3 | 909.3 – 1,462.9 | 1,199 Steel Arrows | 463.72 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Maple Bow | 0.082 | 0.08 – 0.084 | 0.066 – 0.095 | 0.1 | 4% / 91% | 237,863 | 1,074.7 | 866.1 – 1,383.3 | 1,200 Steel Arrows | 437.83 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Maple Bow | 0.202 | 0.198 – 0.209 | 0.164 – 0.234 | 1.1 | 9% / 87% | 249,718 | 1,128.3 | 909.4 – 1,467.4 | 1,199 Steel Arrows | 462.25 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Steel 2H Crossbow | 0.09 | 0.088 – 0.094 | 0.073 – 0.105 | 0.7 | 7% / 86% | 279,006 | 1,260.6 | 1,016 – 1,639.1 | 999 Sapphire Bolts | 521.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | Maple Bow | 0.131 | 0.128 – 0.135 | 0.106 – 0.151 | 0.3 | 6% / 89% | 222,071 | 1,003.4 | 808.6 – 1,298.2 | 1,200 Steel Arrows | 386.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Steel 2H Crossbow | 0.102 | 0.1 – 0.105 | 0.083 – 0.118 | 0.8 | 8% / 86% | 281,375 | 1,271.3 | 1,024.6 – 1,653.1 | 999 Sapphire Bolts | 526.21 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Maple Bow | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.5 | 4% / 9% | 338,751 | 1,530.6 | 1,233.5 – 1,979.9 | 1,199 Steel Arrows | 635.11 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.064 | 0 – 0.085 | — | 7% / 88% |  |  | 770.8 – 1,242.8 | 0 Sapphire Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.062 | — | 4% / 87% |  |  | 838.5 – 1,368 | 0 Sapphire Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Maple Bow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.2 | 4% / 91% | 228,256 | 1,031.3 | 831.1 – 1,334.5 | 1,200 Steel Arrows | 414.49 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Maple Bow | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 1 | 7% / 88% | 190,321 | 859.9 | 693.1 – 1,118.3 | 1,199 Steel Arrows | 284.33 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Maple Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.6 | 5% / 87% | 277,404 | 1,253.4 | 1,010.2 – 1,629.6 | 1,199 Steel Arrows | 505.42 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Maple Bow | 0.105 | 0.103 – 0.109 | 0.085 – 0.122 | 0.7 | 5% / 9% | 257,986 | 1,165.7 | 939.5 – 1,507.6 | 1,199 Steel Arrows | 464.83 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Maple Bow | 0.098 | 0.096 – 0.101 | 0.079 – 0.114 | 0.6 | 4% / 9% | 302,474 | 1,366.7 | 1,101.4 – 1,767.8 | 1,199 Steel Arrows | 567.48 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Maple Bow | 0.142 | 0.139 – 0.147 | 0.116 – 0.165 | 0.8 | 7% / 87% | 246,958 | 1,115.8 | 899.3 – 1,451 | 1,199 Steel Arrows | 462.84 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Steel 2H Crossbow | 0.075 | 0.073 – 0.078 | 0.061 – 0.087 | 0.7 | 5% / 87% | 246,794 | 1,115.1 | 898.7 – 1,449.8 | 999 Sapphire Bolts | 444.2 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.121 | 0 – 0.159 | — | 9% / 9% |  |  | 806.1 – 1,291.7 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.165 | 0 – 0.217 | — | 11% / 88% |  |  | 765.1 – 1,238.6 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Maple Bow | 0.161 | 0.157 – 0.166 | 0.13 – 0.186 | 0.9 | 7% / 89% | 290,122 | 1,310.8 | 1,056.5 – 1,703.1 | 1,199 Steel Arrows | 544.44 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Maple Bow | 0.129 | 0.126 – 0.134 | 0.105 – 0.15 | 0.5 | 7% / 87% | 224,162 | 1,012.8 | 816.2 – 1,316.7 | 1,199 Steel Arrows | 409.88 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.103 | 0 – 0.136 | — | 9% / 87% |  |  | 800.5 – 1,314.1 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.145 | 0 – 0.19 | — | 11% / 9% |  |  | 811.2 – 1,303.5 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | Steel 2H Crossbow | 0 | 0 – 0.152 | 0 – 0.199 | — | 11% / 88% |  |  | 621.2 – 1,004 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Steel 2H Crossbow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 5% / 87% | 286,678 | 1,295.3 | 1,043.8 – 1,683.8 | 1,000 Sapphire Bolts | 535.73 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | Maple Bow | 0.147 | 0.144 – 0.153 | 0.12 – 0.171 | 0.6 | 7% / 89% | 276,845 | 1,250.9 | 1,008.1 – 1,625.4 | 1,199 Steel Arrows | 513.27 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Maple Bow | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 0.4 | 4% / 9% | 231,434 | 1,045.7 | 842.7 – 1,352.8 | 1,200 Steel Arrows | 389.34 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | Maple Bow | 0.145 | 0.142 – 0.151 | 0.118 – 0.169 | 0.5 | 7% / 89% | 241,570 | 1,091.5 | 879.6 – 1,417.8 | 1,199 Steel Arrows | 448.9 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Maple Bow | 0.117 | 0.114 – 0.12 | 0.095 – 0.135 | 0.1 | 6% / 9% | 147,790 | 667.8 | 538.1 – 864.1 | 1,200 Steel Arrows | 254.89 | Kraken's Domain (dungeon) |

### Mốc 40

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Yew Bow | 0.989 | 0.947 – 1.131 | 0.749 – 2.334 | 445 | 9% / 6% | 68 | 0.3 | 0.2 – 0.4 | 656 Mithril Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Yew Bow | 1.008 | 0.969 – 1.159 | 0.763 – 2.561 | 453.6 | 89% / 6% | 58 | 0.3 | 0.2 – 0.4 | 645 Mithril Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Yew Bow | 1.018 | 0.982 – 1.174 | 0.769 – 2.8 | 458.3 | 89% / 5% | 27 | 0.1 | 0.1 – 0.2 | 639 Mithril Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Yew Bow | 1.658 | 1.613 – 1.873 | 1.29 – 2.589 | 373.1 | 87% / 9% | 245 | 1.1 | 0.8 – 1.5 | 744 Mithril Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Yew Bow | 1.688 | 1.644 – 1.91 | 1.309 – 2.83 | 379.9 | 87% / 1% | 133 | 0.6 | 0.5 – 0.8 | 735 Mithril Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Yew Bow | 1.89 | 1.828 – 2.101 | 1.511 – 2.752 | 340.1 | 87% / 11% | 304 | 1.4 | 1.1 – 1.9 | 784 Mithril Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Yew Bow | 2.245 | 2.174 – 2.494 | 1.8 – 3.326 | 336.8 | 84% / 1% | 207 | 0.9 | 0.7 – 1.3 | 788 Mithril Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Yew Bow | 1.696 | 1.657 – 1.873 | 1.373 – 2.449 | 305.2 | 74% / 16% | 1,173 | 5.3 | 4.1 – 7.2 | 827 Mithril Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Yew Bow | 2.1 | 2.053 – 2.301 | 1.704 – 2.901 | 270.1 | 82% / 15% | 732 | 3.3 | 2.6 – 4.4 | 870 Mithril Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Yew Bow | 1.946 | 1.907 – 2.154 | 1.568 – 2.806 | 291.9 | 74% / 24% | 1,816 | 8.2 | 6.3 – 11 | 843 Mithril Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Yew Bow | 2.416 | 2.377 – 2.557 | 2.005 – 2.924 | 135.9 | 77% / 23% | 2,203 | 9.9 | 7.9 – 12.9 | 1,034 Mithril Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Yew Bow | 2 | 1.969 – 2.16 | 1.647 – 2.639 | 225 | 71% / 18% | 1,742 | 7.9 | 6.2 – 10.3 | 925 Mithril Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Yew Bow | 2.25 | 2.203 – 2.488 | 1.815 – 3.157 | 289.3 | 75% / 2% | 1,457 | 6.6 | 5.1 – 8.8 | 846 Mithril Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Yew Bow | 2.708 | 2.657 – 2.903 | 2.251 – 3.413 | 187.5 | 71% / 25% | 3,919 | 17.7 | 13.9 – 23.1 | 971 Mithril Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Yew Bow | 1.933 | 1.905 – 2.08 | 1.615 – 2.558 | 173.9 | 58% / 46% | 13,879 | 62.7 | 49.1 – 81.8 | 987 Mithril Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Yew Bow | 1.693 | 1.677 – 1.797 | 1.406 – 2.092 | 108.8 | 44% / 42% | 20,997 | 94.9 | 74.9 – 122.4 | 1,067 Mithril Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Yew Bow | 2.511 | 2.465 – 2.664 | 2.094 – 3.054 | 150.7 | 73% / 31% | 6,276 | 28.4 | 22.4 – 36.8 | 1,016 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Yew Bow | 1.862 | 1.833 – 1.986 | 1.553 – 2.347 | 167.6 | 59% / 36% | 12,983 | 58.7 | 45.8 – 76.3 | 995 Mithril Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Yew Bow | 2.307 | 2.276 – 2.42 | 1.912 – 2.716 | 69.2 | 58% / 4% | 11,296 | 51 | 41 – 66.4 | 1,115 Mithril Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Yew Bow | 1.268 | 1.256 – 1.34 | 1.056 – 1.503 | 60.1 | 29% / 53% | 34,028 | 153.8 | 123.6 – 199.6 | 1,126 Mithril Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Yew Bow | 2.448 | 2.414 – 2.594 | 2.033 – 2.957 | 122.4 | 56% / 4% | 12,152 | 54.9 | 43.4 – 71 | 1,050 Mithril Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Yew Bow | 2.236 | 2.203 – 2.38 | 1.861 – 2.805 | 143.8 | 56% / 4% | 14,658 | 66.2 | 52.4 – 85.9 | 1,024 Mithril Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Yew Bow | 1.14 | 1.128 – 1.21 | 0.946 – 1.4 | 85.5 | 29% / 58% | 25,636 | 115.8 | 92 – 150.4 | 1,095 Mithril Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Yew Bow | 1.469 | 1.456 – 1.555 | 1.223 – 1.745 | 57.5 | 34% / 65% | 51,523 | 232.8 | 187.1 – 302.7 | 1,130 Mithril Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Yew Bow | 1.369 | 1.355 – 1.438 | 1.136 – 1.611 | 51.3 | 31% / 65% | 36,356 | 164.3 | 132 – 214.2 | 1,137 Mithril Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Yew Bow | 1.963 | 1.938 – 2.084 | 1.635 – 2.411 | 126.2 | 48% / 5% | 20,968 | 94.7 | 74.9 – 122.6 | 1,046 Mithril Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Yew Bow | 1.568 | 1.553 – 1.643 | 1.305 – 1.844 | 56.5 | 4% / 5% | 25,004 | 113 | 90.8 – 147 | 1,131 Mithril Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Powerful | Mithril 2H Crossbow | 0.305 | 0.339 – 1.36 | 0.273 – 1.756 | 15.7 | 52% / 66% | 22,352 | 101 | 77.5 – 130.1 | 984 Ruby Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Yew Bow | 1.25 | 1.238 – 1.315 | 1.035 – 1.466 | 41.6 | 31% / 56% | 54,684 | 247.1 | 198.4 – 323.4 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | Mithril 2H Crossbow | 1.122 | 1.112 – 1.189 | 0.933 – 1.338 | 62.7 | 42% / 53% | 34,093 | 154 | 123.9 – 199.9 | 936 Ruby Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Yew Bow | 2.681 | 2.64 – 2.795 | 2.217 – 3.135 | 80.4 | 72% / 52% | 36,690 | 165.8 | 132.1 – 216.1 | 1,102 Mithril Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Yew Bow | 0.867 | 0.904 – 1.004 | 0.75 – 2.023 | 26 | 4% / 57% | 31,147 | 140.7 | 112.3 – 183.9 | 1,168 Mithril Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Yew Bow | 1.116 | 1.108 – 1.174 | 0.924 – 1.317 | 31.4 | 26% / 69% | 60,232 | 272.1 | 218.8 – 356.7 | 1,162 Mithril Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | Mithril 2H Crossbow | 0.818 | 0.812 – 0.861 | 0.677 – 0.965 | 35.1 | 29% / 58% | 52,688 | 238.1 | 191.2 – 312.5 | 964 Ruby Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Yew Bow | 1.817 | 1.798 – 1.902 | 1.513 – 2.13 | 60.6 | 39% / 58% | 29,583 | 133.7 | 107.5 – 173.5 | 1,126 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Yew Bow | 1.103 | 1.094 – 1.161 | 0.914 – 1.295 | 38.2 | 25% / 69% | 41,578 | 187.9 | 150.8 – 246.3 | 1,153 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Yew Bow | 1.275 | 1.26 – 1.332 | 1.051 – 1.481 | 35.9 | 32% / 58% | 35,319 | 159.6 | 128.2 – 209.4 | 1,156 Mithril Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Yew Bow | 1.026 | 1.017 – 1.078 | 0.849 – 1.2 | 30.8 | 24% / 7% | 46,914 | 212 | 170.4 – 277.7 | 1,162 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Yew Bow | 1.531 | 1.517 – 1.611 | 1.268 – 1.796 | 41.8 | 32% / 64% | 65,456 | 295.8 | 237.4 – 387.1 | 1,149 Mithril Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Yew Bow | 0.607 | 0.596 – 0.631 | 0.494 – 0.704 | 6.7 | 17% / 77% | 63,027 | 284.8 | 229.8 – 372.4 | 1,192 Mithril Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Yew Bow | 0.948 | 0.935 – 0.989 | 0.775 – 1.101 | 16.1 | 21% / 76% | 69,598 | 314.5 | 254.3 – 413 | 1,180 Mithril Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | Mithril 2H Crossbow | 0.877 | 0.872 – 0.925 | 0.726 – 1.042 | 40.3 | 32% / 59% | 50,550 | 228.4 | 183.3 – 299.1 | 959 Ruby Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Yew Bow | 1.151 | 1.14 – 1.208 | 0.949 – 1.343 | 28.8 | 26% / 74% | 72,458 | 327.4 | 263.4 – 428.4 | 1,165 Mithril Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Yew Bow | 0.526 | 0.55 – 0.611 | 0.454 – 1.096 | 18.9 | 23% / 71% | 75,244 | 340 | 273.4 – 444.2 | 1,177 Mithril Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Yew Bow | 1.48 | 1.467 – 1.554 | 1.225 – 1.735 | 38.1 | 31% / 65% | 37,766 | 170.6 | 137 – 223.7 | 1,153 Mithril Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Mithril 2H Crossbow | 0.062 | 0.069 – 1.218 | 0.055 – 1.591 | 2.2 | 52% / 59% | 33,198 | 150 | 117 – 192.7 | 998 Ruby Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Yew Bow | 1.034 | 1.025 – 1.085 | 0.854 – 1.209 | 24.5 | 24% / 72% | 46,173 | 208.6 | 168.1 – 273 | 1,170 Mithril Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Mithril 2H Crossbow | 0.929 | 0.919 – 0.972 | 0.765 – 1.082 | 31.4 | 33% / 6% | 53,509 | 241.8 | 194.4 – 316.9 | 968 Ruby Bolts | 0.03 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Yew Bow | 0.393 | 0.41 – 0.453 | 0.338 – 0.782 | 12.6 | 18% / 61% | 72,120 | 325.9 | 263.3 – 425.6 | 1,184 Mithril Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Yew Bow | 0.725 | 0.716 – 0.758 | 0.594 – 0.847 | 15.5 | 16% / 77% | 78,811 | 356.1 | 288 – 467.7 | 1,181 Mithril Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Yew Bow | 0.554 | 0.578 – 0.638 | 0.477 – 1.065 | 13.5 | 25% / 65% | 54,994 | 248.5 | 200.7 – 324.5 | 1,184 Mithril Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Mithril 2H Crossbow | 0.754 | 0.748 – 0.792 | 0.623 – 0.881 | 26.9 | 27% / 63% | 54,143 | 244.6 | 196.9 – 319.7 | 972 Ruby Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Yew Bow | 0.519 | 0.541 – 0.598 | 0.447 – 0.999 | 14.2 | 24% / 67% | 89,536 | 404.6 | 326.7 – 528.4 | 1,183 Mithril Arrows | 4.41 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Yew Bow | 1.032 | 1.015 – 1.075 | 0.843 – 1.197 | 14.3 | 27% / 69% | 66,126 | 298.8 | 241.6 – 392.1 | 1,182 Mithril Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Yew Bow | 0.924 | 0.911 – 0.966 | 0.76 – 1.079 | 18.5 | 21% / 75% | 82,386 | 372.2 | 301.2 – 488.3 | 1,177 Mithril Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Yew Bow | 0.463 | 0.459 – 0.485 | 0.381 – 0.543 | 14.9 | 1% / 75% | 108,308 | 489.4 | 395.7 – 642.5 | 1,182 Mithril Arrows | 3.61 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Yew Bow | 0.902 | 0.89 – 0.942 | 0.74 – 1.054 | 17.7 | 23% / 68% | 66,719 | 301.5 | 243.9 – 395.6 | 1,178 Mithril Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Mithril 2H Crossbow | 0.205 | 0.202 – 0.214 | 0.168 – 0.241 | 6.6 | 7% / 65% | 83,808 | 378.7 | 305.6 – 495.2 | 993 Ruby Bolts | 17.34 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Yew Bow | 0.638 | 0.666 – 0.735 | 0.55 – 1.369 | 16.4 | 27% / 69% | 78,816 | 356.1 | 287 – 465.2 | 1,180 Mithril Arrows | 0.02 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Yew Bow | 1.028 | 1.023 – 1.093 | 0.859 – 1.237 | 46.3 | 23% / 73% | 94,174 | 425.5 | 341.8 – 556.7 | 1,143 Mithril Arrows | 1.63 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Mithril 2H Crossbow | 0.075 | 0.083 – 1.374 | 0.067 – 1.807 | 2 | 5% / 69% | 49,616 | 224.2 | 175.3 – 288.4 | 998 Ruby Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Mithril 2H Crossbow | 0.652 | 0.643 – 0.68 | 0.532 – 0.759 | 17.8 | 23% / 67% | 84,067 | 379.8 | 307.4 – 498.4 | 982 Ruby Bolts | 0.88 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Yew Bow | 0.646 | 0.637 – 0.674 | 0.526 – 0.751 | 7.8 | 15% / 81% | 109,556 | 495 | 399.6 – 647.1 | 1,190 Mithril Arrows | 14.75 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Yew Bow | 1.213 | 1.197 – 1.265 | 0.994 – 1.413 | 21.4 | 26% / 71% | 56,262 | 254.2 | 205.4 – 333.1 | 1,174 Mithril Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Yew Bow | 0.568 | 0.56 – 0.593 | 0.465 – 0.663 | 10.7 | 13% / 77% | 110,544 | 499.5 | 403.6 – 653.9 | 1,187 Mithril Arrows | 17.88 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Mithril 2H Crossbow | 0.327 | 0.34 – 0.377 | 0.282 – 0.735 | 10.8 | 25% / 68% | 86,054 | 388.8 | 314.2 – 507.8 | 989 Ruby Bolts | 11.93 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Yew Bow | 0.697 | 0.686 – 0.726 | 0.568 – 0.809 | 11 | 16% / 8% | 104,006 | 469.9 | 379.8 – 615.3 | 1,186 Mithril Arrows | 18.36 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.739 | 0 – 0.973 | — | 32% / 72% |  |  | 379.1 – 624.7 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Yew Bow | 1.101 | 1.084 – 1.148 | 0.898 – 1.277 | 12.4 | 24% / 72% | 89,086 | 402.5 | 325.3 – 527.6 | 1,185 Mithril Arrows | 19.22 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Yew Bow | 0.812 | 0.8 – 0.846 | 0.663 – 0.943 | 12 | 21% / 74% | 77,950 | 352.2 | 284.6 – 461.5 | 1,185 Mithril Arrows | 0.83 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | Mithril 2H Crossbow | 0.025 | 0.027 – 0.66 | 0.022 – 0.873 | 0.6 | 26% / 81% | 86,163 | 389.3 | 313 – 506.1 | 999 Ruby Bolts | 0.05 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Mithril 2H Crossbow | 0.037 | 0.041 – 0.718 | 0.032 – 0.946 | 0.9 | 31% / 7% | 94,129 | 425.3 | 342 – 552.6 | 999 Ruby Bolts | 10.38 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Mithril 2H Crossbow | 0.259 | 0.286 – 1.041 | 0.23 – 1.371 | 5.3 | 38% / 76% | 106,529 | 481.3 | 387.9 – 625.8 | 995 Ruby Bolts | 23.65 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Mithril 2H Crossbow | 0.351 | 0.363 – 0.401 | 0.302 – 0.631 | 7.4 | 22% / 72% | 114,213 | 516 | 416.3 – 674.7 | 992 Ruby Bolts | 45.9 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Yew Bow | 0.612 | 0.635 – 0.698 | 0.527 – 1.091 | 9 | 22% / 74% | 106,232 | 480 | 387.5 – 627.3 | 1,189 Mithril Arrows | 27.21 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Yew Bow | 0.368 | 0.381 – 0.42 | 0.317 – 0.637 | 5.4 | 14% / 8% | 105,297 | 475.8 | 383.4 – 622.4 | 1,193 Mithril Arrows | 34.65 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Yew Bow | 1.005 | 0.992 – 1.048 | 0.821 – 1.168 | 15.1 | 22% / 75% | 97,601 | 441 | 356.6 – 579.1 | 1,182 Mithril Arrows | 27.97 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Yew Bow | 0.416 | 0.407 – 0.431 | 0.338 – 0.482 | 3.4 | 14% / 79% | 102,429 | 462.8 | 373.2 – 605 | 1,196 Mithril Arrows | 12.96 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Yew Bow | 0.525 | 0.517 – 0.547 | 0.427 – 0.61 | 7 | 14% / 76% | 139,528 | 630.4 | 508.8 – 824.4 | 1,192 Mithril Arrows | 59.48 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Yew Bow | 0.571 | 0.591 – 0.651 | 0.49 – 1.028 | 8 | 21% / 75% | 111,274 | 502.8 | 405.7 – 657.3 | 1,190 Mithril Arrows | 33.84 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Mithril 2H Crossbow | 0.483 | 0.476 – 0.504 | 0.394 – 0.562 | 10.3 | 18% / 72% | 118,906 | 537.2 | 434 – 703.2 | 989 Ruby Bolts | 34.87 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Yew Bow | 0.467 | 0.461 – 0.487 | 0.38 – 0.543 | 5 | 12% / 84% | 142,924 | 645.8 | 521 – 842.7 | 1,194 Mithril Arrows | 62.63 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Yew Bow | 0.423 | 0.417 – 0.441 | 0.344 – 0.491 | 5.4 | 1% / 83% | 145,401 | 657 | 530.1 – 857.7 | 1,193 Mithril Arrows | 70.53 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.465 | 0 – 0.613 | — | 19% / 84% |  |  | 489.9 – 811.1 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Yew Bow | 0.424 | 0.417 – 0.442 | 0.345 – 0.492 | 5.2 | 1% / 83% | 138,467 | 625.6 | 504.8 – 816.8 | 1,194 Mithril Arrows | 56.51 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Yew Bow | 0.532 | 0.524 – 0.555 | 0.433 – 0.619 | 6.6 | 13% / 83% | 145,968 | 659.5 | 532.3 – 861.1 | 1,192 Mithril Arrows | 88.35 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Mithril 2H Crossbow | 0.329 | 0.323 – 0.342 | 0.267 – 0.381 | 5.3 | 13% / 76% | 128,717 | 581.6 | 469.2 – 760.8 | 994 Ruby Bolts | 82.31 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Yew Bow | 0.803 | 0.791 – 0.838 | 0.654 – 0.932 | 9 | 18% / 77% | 100,774 | 455.3 | 367.7 – 595.4 | 1,189 Mithril Arrows | 27.55 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Mithril 2H Crossbow | 0.319 | 0.313 – 0.332 | 0.259 – 0.37 | 4.8 | 12% / 77% | 157,588 | 712 | 574.4 – 931.6 | 995 Ruby Bolts | 93 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Mithril 2H Crossbow | 0.206 | 0.202 – 0.214 | 0.168 – 0.239 | 2.2 | 8% / 75% | 142,154 | 642.3 | 517.8 – 838.9 | 998 Ruby Bolts | 84.43 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.354 | 0 – 0.467 | — | 16% / 79% |  |  | 454.1 – 753 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Mithril 2H Crossbow | 0.444 | 0.436 – 0.461 | 0.361 – 0.515 | 6.9 | 17% / 75% | 130,803 | 591 | 477 – 772.8 | 993 Ruby Bolts | 68.74 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Yew Bow | 0.752 | 0.739 – 0.781 | 0.612 – 0.872 | 7.7 | 18% / 78% | 111,072 | 501.9 | 405.1 – 656.1 | 1,191 Mithril Arrows | 32.93 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Yew Bow | 0.642 | 0.63 – 0.668 | 0.522 – 0.745 | 6.2 | 19% / 78% | 143,418 | 648 | 522.9 – 847.5 | 1,192 Mithril Arrows | 80.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Yew Bow | 0.719 | 0.705 – 0.747 | 0.585 – 0.834 | 6.6 | 17% / 79% | 113,130 | 511.1 | 412.5 – 668.5 | 1,192 Mithril Arrows | 35.08 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Mithril 2H Crossbow | 0.335 | 0.329 – 0.349 | 0.273 – 0.389 | 4.7 | 13% / 78% | 183,465 | 828.9 | 668.7 – 1,084.6 | 995 Ruby Bolts | 147.87 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Yew Bow | 0.658 | 0.645 – 0.684 | 0.535 – 0.763 | 4.7 | 17% / 79% | 116,287 | 525.4 | 423.9 – 687.5 | 1,194 Mithril Arrows | 39.17 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.231 | 0 – 0.302 | — | 14% / 82% |  |  | 419.7 – 697.4 | 0 Ruby Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Yew Bow | 0.582 | 0.571 – 0.605 | 0.473 – 0.675 | 5.3 | 14% / 82% | 141,617 | 639.9 | 516.2 – 836.2 | 1,194 Mithril Arrows | 82.04 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Mithril 2H Crossbow | 0.415 | 0.406 – 0.43 | 0.337 – 0.481 | 1.4 | 17% / 84% | 125,057 | 565 | 455.5 – 737.6 | 998 Ruby Bolts | 44.75 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Yew Bow | 0.325 | 0.319 – 0.337 | 0.264 – 0.377 | 2.2 | 9% / 86% | 175,117 | 791.2 | 637.9 – 1,029.9 | 1,197 Mithril Arrows | 122.53 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Yew Bow | 0.717 | 0.705 – 0.745 | 0.584 – 0.832 | 8.1 | 18% / 85% | 177,851 | 803.6 | 648.8 – 1,048.2 | 1,190 Mithril Arrows | 99.79 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Yew Bow | 0.363 | 0.375 – 0.412 | 0.313 – 0.581 | 3.5 | 13% / 82% | 158,361 | 715.5 | 576.2 – 934.1 | 1,196 Mithril Arrows | 116.96 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Yew Bow | 0.72 | 0.706 – 0.749 | 0.585 – 0.835 | 5.6 | 18% / 82% | 211,911 | 957.5 | 772.6 – 1,250.1 | 1,193 Mithril Arrows | 204.16 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.227 | 0 – 0.298 | — | 13% / 81% |  |  | 716.5 – 1,190.7 | 0 Ruby Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Yew Bow | 0.412 | 0.426 – 0.468 | 0.355 – 0.665 | 4.1 | 15% / 81% | 142,953 | 645.9 | 520.2 – 844.8 | 1,195 Mithril Arrows | 85.05 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Mithril 2H Crossbow | 0.12 | 0.133 – 0.483 | 0.107 – 0.634 | 1.7 | 21% / 85% | 156,606 | 707.6 | 569.2 – 921.4 | 998 Ruby Bolts | 104.14 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Yew Bow | 0.403 | 0.397 – 0.42 | 0.328 – 0.468 | 4.1 | 12% / 8% | 151,212 | 683.2 | 551.1 – 893.6 | 1,195 Mithril Arrows | 107.56 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Yew Bow | 0.454 | 0.445 – 0.47 | 0.369 – 0.527 | 2.7 | 12% / 83% | 185,293 | 837.2 | 675.1 – 1,092.9 | 1,197 Mithril Arrows | 169.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Yew Bow | 0.243 | 0.238 – 0.252 | 0.197 – 0.282 | 1.5 | 7% / 86% | 187,090 | 845.3 | 681.4 – 1,099.7 | 1,198 Mithril Arrows | 183.14 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Mithril 2H Crossbow | 0.249 | 0.244 – 0.259 | 0.203 – 0.289 | 2.1 | 11% / 9% | 235,069 | 1,062.1 | 856.3 – 1,371.8 | 998 Ruby Bolts | 244.37 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | Mithril 2H Crossbow | 0.038 | 0.042 – 0.312 | 0.033 – 0.413 | 0.5 | 14% / 85% | 197,652 | 893 | 718 – 1,163.3 | 1,000 Ruby Bolts | 142.64 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Yew Bow | 0.369 | 0.376 – 0.409 | 0.318 – 0.507 | 2.2 | 12% / 83% | 46,552 | 210.3 | 169.5 – 274.6 | 1,197 Mithril Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Yew Bow | 0.707 | 0.695 – 0.734 | 0.575 – 0.82 | 7.3 | 29% / 87% | 227,452 | 1,027.7 | 829.5 – 1,339.3 | 1,191 Mithril Arrows | 209.67 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Yew Bow | 0.364 | 0.356 – 0.377 | 0.295 – 0.422 | 2.7 | 11% / 81% | 231,537 | 1,046.1 | 843.5 – 1,367 | 1,197 Mithril Arrows | 256.13 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.24 | 0 – 0.315 | — | 13% / 82% |  |  | 605.4 – 1,005.5 | 0 Ruby Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Yew Bow | 0.373 | 0.365 – 0.386 | 0.303 – 0.432 | 2.4 | 12% / 82% | 207,466 | 937.4 | 755.8 – 1,223.7 | 1,197 Mithril Arrows | 245.4 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.209 | 0 – 0.268 | — | 14% / 83% |  |  | 744.9 – 1,238.4 | 0 Ruby Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Yew Bow | 0.276 | 0.278 – 0.299 | 0.238 – 0.342 | 0.9 | 1% / 86% | 204,556 | 924.2 | 744.8 – 1,201.8 | 1,199 Mithril Arrows | 217.87 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Yew Bow | 0.378 | 0.391 – 0.429 | 0.326 – 0.591 | 3.5 | 14% / 82% | 181,789 | 821.4 | 661.5 – 1,072.3 | 1,196 Mithril Arrows | 175.43 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Yew Bow | 0.612 | 0.6 – 0.634 | 0.498 – 0.71 | 3.9 | 16% / 84% | 240,186 | 1,085.2 | 875.3 – 1,416.8 | 1,195 Mithril Arrows | 265.57 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Yew Bow | 0.241 | 0.236 – 0.249 | 0.195 – 0.279 | 1.5 | 7% / 88% | 218,322 | 986.4 | 795.2 – 1,283.3 | 1,198 Mithril Arrows | 252.38 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Mithril 2H Crossbow | 0.642 | 0.629 – 0.666 | 0.522 – 0.745 | 5.4 | 27% / 87% | 259,237 | 1,171.3 | 945 – 1,527.5 | 994 Ruby Bolts | 285.51 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Yew Bow | 0.234 | 0.229 – 0.243 | 0.19 – 0.272 | 1.4 | 8% / 83% | 205,023 | 926.3 | 746.7 – 1,209.3 | 1,198 Mithril Arrows | 181.26 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Mithril 2H Crossbow | 0.397 | 0.39 – 0.414 | 0.323 – 0.461 | 3.3 | 16% / 84% | 202,989 | 917.2 | 739.6 – 1,197.3 | 997 Ruby Bolts | 228.66 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Yew Bow | 0.318 | 0.312 – 0.33 | 0.259 – 0.369 | 1.7 | 11% / 83% | 217,399 | 982.3 | 791.9 – 1,282.6 | 1,198 Mithril Arrows | 269.08 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Mithril 2H Crossbow | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 1.3 | 8% / 82% | 229,847 | 1,038.5 | 837.1 – 1,355.6 | 999 Ruby Bolts | 268.72 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Yew Bow | 0.21 | 0.206 – 0.218 | 0.171 – 0.244 | 1.1 | 7% / 88% | 226,276 | 1,022.4 | 824.1 – 1,329.7 | 1,199 Mithril Arrows | 273.12 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Mithril 2H Crossbow | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 1 | 8% / 83% | 235,266 | 1,063 | 856.8 – 1,387.5 | 999 Ruby Bolts | 295.14 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Mithril 2H Crossbow | 0.2 | 0.196 – 0.207 | 0.162 – 0.232 | 1.6 | 1% / 81% | 243,709 | 1,101.1 | 887.7 – 1,437.9 | 998 Ruby Bolts | 312.33 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Yew Bow | 0.177 | 0.174 – 0.184 | 0.144 – 0.206 | 0.8 | 6% / 88% | 241,628 | 1,091.7 | 879.9 – 1,419.6 | 1,199 Mithril Arrows | 291.65 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Mithril 2H Crossbow | 0.349 | 0.341 – 0.361 | 0.283 – 0.404 | 2.3 | 15% / 85% | 226,333 | 1,022.6 | 824.5 – 1,335 | 998 Ruby Bolts | 262.25 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Yew Bow | 0.245 | 0.24 – 0.254 | 0.199 – 0.285 | 1.4 | 8% / 86% | 230,553 | 1,041.7 | 839.7 – 1,355.1 | 1,198 Mithril Arrows | 291.63 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Yew Bow | 0.166 | 0.162 – 0.171 | 0.135 – 0.192 | 0.2 | 6% / 9% | 222,695 | 1,006.2 | 810.9 – 1,301.9 | 1,200 Mithril Arrows | 269.62 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Yew Bow | 0.4 | 0.391 – 0.414 | 0.325 – 0.464 | 2.1 | 12% / 84% | 225,911 | 1,020.7 | 822.9 – 1,332.7 | 1,197 Mithril Arrows | 278 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Mithril 2H Crossbow | 0.187 | 0.183 – 0.194 | 0.152 – 0.217 | 1.4 | 9% / 81% | 254,832 | 1,151.4 | 928.1 – 1,503.6 | 998 Ruby Bolts | 337.62 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Mithril 2H Crossbow | 0.281 | 0.276 – 0.291 | 0.228 – 0.327 | 1 | 13% / 87% | 203,177 | 918 | 739.9 – 1,193.9 | 999 Ruby Bolts | 211.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Mithril 2H Crossbow | 0.213 | 0.208 – 0.22 | 0.172 – 0.247 | 1.6 | 11% / 82% | 257,971 | 1,165.6 | 939.6 – 1,521.8 | 998 Ruby Bolts | 344.16 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Yew Bow | 0.175 | 0.171 – 0.181 | 0.142 – 0.203 | 1.1 | 5% / 88% | 315,186 | 1,424.1 | 1,147.8 – 1,852.1 | 1,199 Mithril Arrows | 433.66 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.138 | 0 – 0.181 | — | 9% / 86% |  |  | 719.1 – 1,193.3 | 0 Ruby Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.097 | 0 – 0.128 | — | 6% / 84% |  |  | 777.4 – 1,292.3 | 0 Ruby Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Yew Bow | 0.184 | 0.18 – 0.19 | 0.149 – 0.213 | 0.4 | 6% / 89% | 213,356 | 964 | 776.9 – 1,252 | 1,200 Mithril Arrows | 246.5 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Yew Bow | 0.335 | 0.328 – 0.347 | 0.272 – 0.389 | 1.9 | 1% / 85% | 173,414 | 783.5 | 631.7 – 1,019.6 | 1,198 Mithril Arrows | 142.2 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Yew Bow | 0.206 | 0.202 – 0.214 | 0.167 – 0.239 | 1.2 | 7% / 84% | 257,297 | 1,162.5 | 937.1 – 1,517.5 | 1,198 Mithril Arrows | 304.48 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Yew Bow | 0.205 | 0.202 – 0.214 | 0.167 – 0.238 | 1.3 | 6% / 89% | 240,886 | 1,088.4 | 877.3 – 1,413.8 | 1,198 Mithril Arrows | 272.55 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Yew Bow | 0.193 | 0.189 – 0.2 | 0.157 – 0.224 | 1.1 | 6% / 88% | 281,401 | 1,271.4 | 1,024.8 – 1,653.7 | 1,199 Mithril Arrows | 388.53 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Yew Bow | 0.282 | 0.276 – 0.292 | 0.229 – 0.327 | 1.7 | 1% / 84% | 229,175 | 1,035.5 | 834.7 – 1,351.7 | 1,198 Mithril Arrows | 322.61 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Mithril 2H Crossbow | 0.155 | 0.151 – 0.16 | 0.126 – 0.179 | 1.4 | 7% / 83% | 227,401 | 1,027.5 | 828.2 – 1,341.3 | 999 Ruby Bolts | 258.64 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.247 | 0 – 0.326 | — | 12% / 88% |  |  | 751.1 – 1,210.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.342 | 0 – 0.449 | — | 16% / 84% |  |  | 694.4 – 1,152.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Yew Bow | 0.319 | 0.313 – 0.331 | 0.259 – 0.37 | 1.8 | 9% / 86% | 264,995 | 1,197.3 | 965.2 – 1,558 | 1,198 Mithril Arrows | 357.68 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Yew Bow | 0.259 | 0.254 – 0.268 | 0.21 – 0.301 | 0.9 | 1% / 84% | 208,042 | 940 | 757.6 – 1,227 | 1,199 Mithril Arrows | 249.65 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.212 | 0 – 0.279 | — | 12% / 83% |  |  | 740 – 1,229.3 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.299 | 0 – 0.392 | — | 15% / 87% |  |  | 752.9 – 1,221.9 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | Mithril 2H Crossbow | 0 | 0 – 0.318 | 0 – 0.418 | — | 15% / 85% |  |  | 565 – 938.2 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Mithril 2H Crossbow | 0.139 | 0.136 – 0.144 | 0.113 – 0.162 | 0.7 | 7% / 84% | 264,808 | 1,196.5 | 964.3 – 1,561.8 | 999 Ruby Bolts | 353.52 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Mithril 2H Crossbow | 0.311 | 0.305 – 0.322 | 0.253 – 0.361 | 1.9 | 13% / 86% | 252,651 | 1,141.5 | 920.3 – 1,485.5 | 998 Ruby Bolts | 316.46 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Yew Bow | 0.177 | 0.173 – 0.183 | 0.143 – 0.205 | 0.7 | 6% / 88% | 215,672 | 974.5 | 785.4 – 1,267.1 | 1,199 Mithril Arrows | 214.43 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Mithril 2H Crossbow | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 1.5 | 13% / 86% | 220,794 | 997.6 | 804.2 – 1,297.8 | 998 Ruby Bolts | 278.37 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Yew Bow | 0.236 | 0.231 – 0.244 | 0.192 – 0.273 | 0.1 | 8% / 88% | 136,287 | 615.8 | 496.2 – 800.4 | 1,200 Mithril Arrows | 140.62 | Kraken's Domain (dungeon) |

### Mốc 50

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Magic Bow | 1.029 | 0.987 – 1.187 | 0.775 – 2.841 | 463.1 | 91% / 4% | 48 | 0.2 | 0.1 – 0.2 | 634 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Magic Bow | 1.052 | 1.012 – 1.219 | 0.789 – 3.107 | 473.6 | 9% / 5% | 41 | 0.1 | 0.1 – 0.2 | 621 Sea Griffin Arrow | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Magic Bow | 1.044 | 1.002 – 1.208 | 0.783 – 3.451 | 469.8 | 91% / 4% | 19 | 0.1 | 0.1 – 0.1 | 625 Sea Griffin Arrow | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Magic Bow | 1.78 | 1.719 – 2.016 | 1.381 – 3.076 | 400.6 | 89% / 7% | 171 | 0.6 | 0.5 – 0.9 | 710 Sea Griffin Arrow | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Magic Bow | 1.833 | 1.764 – 2.083 | 1.411 – 3.378 | 412.5 | 89% / 7% | 91 | 0.3 | 0.2 – 0.5 | 695 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Magic Bow | 2.069 | 2.012 – 2.322 | 1.602 – 3.233 | 372.4 | 89% / 8% | 214 | 0.8 | 0.6 – 1.1 | 744 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Magic Bow | 2.429 | 2.361 – 2.732 | 1.904 – 3.965 | 364.3 | 87% / 8% | 126 | 0.5 | 0.3 – 0.6 | 754 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Magic Bow | 1.975 | 1.916 – 2.217 | 1.56 – 3.011 | 355.5 | 79% / 11% | 716 | 2.6 | 2 – 3.6 | 765 Sea Griffin Arrow | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Magic Bow | 2.477 | 2.412 – 2.736 | 2 – 3.457 | 318.4 | 86% / 11% | 456 | 1.7 | 1.3 – 2.3 | 810 Sea Griffin Arrow | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Magic Bow | 2.247 | 2.175 – 2.522 | 1.801 – 3.467 | 337.1 | 79% / 17% | 1,072 | 3.9 | 3 – 5.4 | 788 Sea Griffin Arrow | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Magic Bow | 3.013 | 2.967 – 3.198 | 2.515 – 3.704 | 169.5 | 82% / 17% | 1,426 | 5.2 | 4.1 – 6.8 | 993 Sea Griffin Arrow | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Magic Bow | 2.414 | 2.359 – 2.647 | 1.958 – 3.332 | 271.6 | 77% / 13% | 1,086 | 4 | 3.1 – 5.2 | 868 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Magic Bow | 2.582 | 2.504 – 2.869 | 2.078 – 3.896 | 332 | 8% / 14% | 808 | 3 | 2.3 – 4.1 | 794 Sea Griffin Arrow | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Magic Bow | 3.255 | 3.205 – 3.524 | 2.68 – 4.356 | 225.3 | 77% / 18% | 2,270 | 8.3 | 6.5 – 10.9 | 924 Sea Griffin Arrow | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Magic Bow | 2.531 | 2.491 – 2.746 | 2.082 – 3.442 | 227.8 | 67% / 33% | 8,326 | 30.5 | 23.9 – 40 | 921 Sea Griffin Arrow | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Magic Bow | 2.53 | 2.486 – 2.697 | 2.111 – 3.184 | 162.6 | 57% / 3% | 12,792 | 46.8 | 36.6 – 60.9 | 1,001 Sea Griffin Arrow | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Magic Bow | 3.121 | 3.061 – 3.334 | 2.595 – 3.869 | 187.3 | 79% / 22% | 4,035 | 14.8 | 11.6 – 19.3 | 971 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Magic Bow | 2.394 | 2.356 – 2.587 | 1.978 – 3.147 | 215.5 | 69% / 26% | 8,256 | 30.2 | 23.8 – 39.5 | 936 Sea Griffin Arrow | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Magic Bow | 3.352 | 3.287 – 3.512 | 2.771 – 3.945 | 100.5 | 68% / 29% | 6,812 | 24.9 | 19.8 – 32.1 | 1,077 Sea Griffin Arrow | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Magic Bow | 2.03 | 2.003 – 2.142 | 1.68 – 2.436 | 96.2 | 4% / 4% | 22,301 | 81.6 | 64.7 – 105.2 | 1,082 Sea Griffin Arrow | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Magic Bow | 3.291 | 3.237 – 3.493 | 2.743 – 4.048 | 164.6 | 66% / 29% | 7,307 | 26.8 | 20.9 – 34.8 | 999 Sea Griffin Arrow | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Magic Bow | 3.091 | 3.028 – 3.312 | 2.57 – 3.851 | 198.7 | 66% / 29% | 8,657 | 31.7 | 25 – 41.4 | 957 Sea Griffin Arrow | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Magic Bow | 1.723 | 1.712 – 1.839 | 1.432 – 2.229 | 129.2 | 39% / 45% | 17,333 | 63.5 | 50.2 – 82.1 | 1,042 Sea Griffin Arrow | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Magic Bow | 2.354 | 2.322 – 2.489 | 1.946 – 2.835 | 92.1 | 47% / 54% | 37,283 | 136.5 | 108.1 – 176.2 | 1,087 Sea Griffin Arrow | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Magic Bow | 2.165 | 2.139 – 2.283 | 1.79 – 2.594 | 81.2 | 42% / 53% | 26,605 | 97.4 | 77.6 – 126.9 | 1,101 Sea Griffin Arrow | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Magic Bow | 2.772 | 2.725 – 2.974 | 2.31 – 3.549 | 178.2 | 6% / 36% | 12,751 | 46.7 | 36.7 – 60.9 | 982 Sea Griffin Arrow | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Magic Bow | 2.476 | 2.437 – 2.596 | 2.041 – 2.93 | 89.1 | 54% / 37% | 16,538 | 60.5 | 48 – 78.4 | 1,091 Sea Griffin Arrow | 0 | Murkwoods |
| Treant | 36 | Ranged · Accurate | Magic Bow | 0.658 | 0.728 – 2.752 | 0.589 – 3.556 | 23.7 | 64% / 55% | 16,932 | 62 | 46.4 – 79.2 | 1,171 Sea Griffin Arrow | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Magic Bow | 2.01 | 1.988 – 2.12 | 1.667 – 2.377 | 67 | 43% / 43% | 37,718 | 138.1 | 110.9 – 179.5 | 1,118 Sea Griffin Arrow | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | Adamant 2H Crossbow | 1.7 | 1.678 – 1.795 | 1.407 – 2.046 | 95 | 55% / 39% | 22,573 | 82.6 | 65.5 – 106.5 | 903 Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Magic Bow | 3.518 | 3.446 – 3.686 | 2.917 – 4.126 | 105.5 | 78% / 38% | 24,306 | 89 | 70.3 – 114.8 | 1,071 Sea Griffin Arrow | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Magic Bow | 1.239 | 1.309 – 1.455 | 1.079 – 3.226 | 37.2 | 54% / 43% | 20,983 | 76.8 | 59.8 – 100.4 | 1,154 Sea Griffin Arrow | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Magic Bow | 1.846 | 1.833 – 1.947 | 1.533 – 2.185 | 51.9 | 35% / 6% | 47,424 | 173.6 | 139.5 – 226.3 | 1,136 Sea Griffin Arrow | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | Adamant 2H Crossbow | 1.299 | 1.288 – 1.369 | 1.081 – 1.53 | 55.7 | 39% / 45% | 37,849 | 138.6 | 111.4 – 180.4 | 943 Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Magic Bow | 2.886 | 2.842 – 3.02 | 2.379 – 3.422 | 96.2 | 52% / 44% | 19,500 | 71.4 | 56.6 – 92 | 1,082 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Magic Bow | 1.763 | 1.748 – 1.87 | 1.468 – 2.11 | 61 | 34% / 59% | 32,554 | 119.2 | 95.8 – 154.6 | 1,125 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Magic Bow | 2.044 | 2.026 – 2.154 | 1.702 – 2.405 | 57.5 | 44% / 45% | 25,068 | 91.8 | 73.8 – 119.3 | 1,130 Sea Griffin Arrow | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Magic Bow | 1.683 | 1.668 – 1.773 | 1.397 – 1.992 | 50.5 | 32% / 61% | 37,245 | 136.3 | 109.5 – 177.9 | 1,138 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Magic Bow | 2.489 | 2.459 – 2.617 | 2.063 – 2.935 | 67.9 | 44% / 52% | 47,094 | 172.4 | 138.4 – 224.2 | 1,117 Sea Griffin Arrow | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Magic Bow | 1.071 | 1.055 – 1.115 | 0.873 – 1.242 | 11.8 | 23% / 7% | 53,397 | 195.5 | 158 – 256.1 | 1,186 Sea Griffin Arrow | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Magic Bow | 1.603 | 1.586 – 1.669 | 1.315 – 1.865 | 27.2 | 29% / 69% | 57,725 | 211.3 | 170.1 – 276.2 | 1,167 Sea Griffin Arrow | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | Adamant 2H Crossbow | 1.389 | 1.375 – 1.466 | 1.154 – 1.644 | 63.8 | 43% / 46% | 36,442 | 133.4 | 107.3 – 173.2 | 935 Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Magic Bow | 1.889 | 1.871 – 1.985 | 1.565 – 2.217 | 47.2 | 35% / 65% | 58,533 | 214.3 | 172.1 – 280.3 | 1,142 Sea Griffin Arrow | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Magic Bow | 0.785 | 0.825 – 0.917 | 0.68 – 1.803 | 28.3 | 32% / 63% | 61,134 | 223.8 | 178.6 – 292.3 | 1,165 Sea Griffin Arrow | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Magic Bow | 2.447 | 2.422 – 2.562 | 2.034 – 2.862 | 62.9 | 42% / 53% | 27,460 | 100.5 | 80.8 – 130.5 | 1,123 Sea Griffin Arrow | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Adamant 2H Crossbow | 0.266 | 0.294 – 1.749 | 0.237 – 2.257 | 9.5 | 63% / 45% | 23,839 | 87.3 | 67.3 – 112.1 | 990 Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Magic Bow | 1.764 | 1.746 – 1.845 | 1.458 – 2.057 | 41.8 | 33% / 64% | 37,162 | 136 | 109.2 – 178 | 1,149 Sea Griffin Arrow | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Adamant 2H Crossbow | 1.474 | 1.46 – 1.548 | 1.223 – 1.72 | 49.9 | 44% / 47% | 38,450 | 140.8 | 113.1 – 183.7 | 949 Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Magic Bow | 0.59 | 0.616 – 0.684 | 0.509 – 1.299 | 18.9 | 25% / 5% | 54,804 | 200.6 | 160.8 – 262.1 | 1,177 Sea Griffin Arrow | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Magic Bow | 1.22 | 1.208 – 1.28 | 1.007 – 1.425 | 26.1 | 22% / 71% | 66,786 | 244.5 | 196.8 – 319.6 | 1,168 Sea Griffin Arrow | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Magic Bow | 0.839 | 0.876 – 0.974 | 0.725 – 1.775 | 20.4 | 34% / 55% | 43,118 | 157.8 | 126.5 – 206.2 | 1,175 Sea Griffin Arrow | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Adamant 2H Crossbow | 1.205 | 1.194 – 1.268 | 0.998 – 1.414 | 43 | 36% / 52% | 41,359 | 151.4 | 121.6 – 198.2 | 956 Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Magic Bow | 0.785 | 0.82 – 0.911 | 0.678 – 1.665 | 21.4 | 33% / 56% | 71,121 | 260.4 | 208.7 – 340.2 | 1,174 Sea Griffin Arrow | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Magic Bow | 1.741 | 1.72 – 1.815 | 1.427 – 2.03 | 24.1 | 36% / 6% | 53,986 | 197.6 | 159.3 – 258.6 | 1,170 Sea Griffin Arrow | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Magic Bow | 1.541 | 1.528 – 1.618 | 1.273 – 1.803 | 30.8 | 29% / 68% | 68,363 | 250.2 | 201.2 – 327.9 | 1,162 Sea Griffin Arrow | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Magic Bow | 0.761 | 0.758 – 0.806 | 0.63 – 0.912 | 24.5 | 14% / 69% | 91,178 | 333.8 | 268.9 – 436.7 | 1,170 Sea Griffin Arrow | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Magic Bow | 1.521 | 1.506 – 1.596 | 1.254 – 1.774 | 29.8 | 31% / 59% | 53,542 | 196 | 157.7 – 256.6 | 1,164 Sea Griffin Arrow | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Adamant 2H Crossbow | 0.328 | 0.326 – 0.344 | 0.27 – 0.386 | 10.5 | 1% / 54% | 65,246 | 238.8 | 193 – 312.6 | 989 Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Magic Bow | 0.949 | 0.994 – 1.101 | 0.821 – 2.288 | 24.4 | 37% / 59% | 61,646 | 225.7 | 180.1 – 294.9 | 1,170 Sea Griffin Arrow | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Magic Bow | 1.706 | 1.688 – 1.801 | 1.413 – 2.06 | 76.8 | 32% / 64% | 73,903 | 270.5 | 216.1 – 353.1 | 1,106 Sea Griffin Arrow | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Adamant 2H Crossbow | 0.327 | 0.361 – 2.059 | 0.291 – 2.678 | 8.8 | 62% / 59% | 38,836 | 142.2 | 109.9 – 182.7 | 991 Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Adamant 2H Crossbow | 1.035 | 1.026 – 1.087 | 0.854 – 1.209 | 28.3 | 31% / 57% | 67,268 | 246.2 | 198.1 – 322.1 | 971 Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Magic Bow | 1.129 | 1.11 – 1.175 | 0.921 – 1.309 | 13.7 | 21% / 76% | 95,164 | 348.4 | 281.6 – 457 | 1,183 Sea Griffin Arrow | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Magic Bow | 2.048 | 2.028 – 2.142 | 1.688 – 2.382 | 36.1 | 35% / 62% | 44,612 | 163.3 | 131.1 – 214.3 | 1,156 Sea Griffin Arrow | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Magic Bow | 0.964 | 0.953 – 1.009 | 0.793 – 1.127 | 18.1 | 18% / 7% | 93,896 | 343.7 | 278.1 – 451 | 1,178 Sea Griffin Arrow | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Adamant 2H Crossbow | 0.478 | 0.498 – 0.554 | 0.411 – 1.175 | 15.7 | 34% / 58% | 69,168 | 253.2 | 203 – 330.4 | 984 Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Magic Bow | 1.176 | 1.163 – 1.23 | 0.968 – 1.375 | 18.6 | 22% / 75% | 90,151 | 330 | 267.1 – 432.9 | 1,177 Sea Griffin Arrow | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Adamant 2H Crossbow | 0.03 | 0.034 – 1.203 | 0.027 – 1.579 | 0.8 | 44% / 63% | 91,623 | 335.4 | 265.2 – 432.6 | 999 Bone Bolts | 0.02 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Magic Bow | 1.888 | 1.862 – 1.968 | 1.546 – 2.198 | 21.2 | 33% / 63% | 71,517 | 261.8 | 211.5 – 343 | 1,174 Sea Griffin Arrow | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Magic Bow | 1.393 | 1.373 – 1.452 | 1.137 – 1.617 | 20.6 | 29% / 67% | 66,520 | 243.5 | 196.9 – 319.1 | 1,175 Sea Griffin Arrow | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | Adamant 2H Crossbow | 0.146 | 0.161 – 1.077 | 0.129 – 1.418 | 3.4 | 35% / 76% | 75,498 | 276.4 | 220.9 – 358.1 | 996 Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Adamant 2H Crossbow | 0.183 | 0.202 – 1.162 | 0.163 – 1.522 | 4.7 | 42% / 62% | 78,301 | 286.6 | 227.4 – 370.6 | 995 Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Adamant 2H Crossbow | 0.65 | 0.717 – 1.712 | 0.581 – 2.229 | 13.3 | 51% / 69% | 88,857 | 325.3 | 257.9 – 421.3 | 986 Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Adamant 2H Crossbow | 0.532 | 0.552 – 0.607 | 0.457 – 1.042 | 11.2 | 29% / 63% | 94,826 | 347.1 | 280.6 – 453.3 | 989 Bone Bolts | 4.15 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Magic Bow | 0.95 | 0.988 – 1.084 | 0.817 – 1.877 | 14 | 3% / 67% | 87,640 | 320.8 | 259.1 – 419.1 | 1,183 Sea Griffin Arrow | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Magic Bow | 0.572 | 0.593 – 0.655 | 0.492 – 1.093 | 8.4 | 19% / 75% | 92,480 | 338.5 | 273.2 – 442.5 | 1,190 Sea Griffin Arrow | 0.81 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Magic Bow | 1.711 | 1.692 – 1.785 | 1.408 – 1.996 | 25.7 | 3% / 67% | 80,284 | 293.9 | 236.7 – 384.3 | 1,169 Sea Griffin Arrow | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Magic Bow | 0.754 | 0.739 – 0.782 | 0.614 – 0.875 | 6.2 | 19% / 73% | 90,028 | 329.6 | 265.9 – 431 | 1,192 Sea Griffin Arrow | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Magic Bow | 0.912 | 0.898 – 0.95 | 0.744 – 1.058 | 12.1 | 19% / 7% | 120,619 | 441.6 | 356.8 – 578.6 | 1,185 Sea Griffin Arrow | 6.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Magic Bow | 0.883 | 0.918 – 1.009 | 0.76 – 1.772 | 12.4 | 29% / 67% | 92,637 | 339.1 | 274 – 442.8 | 1,185 Sea Griffin Arrow | 0.05 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Adamant 2H Crossbow | 0.785 | 0.776 – 0.821 | 0.645 – 0.919 | 16.8 | 24% / 64% | 100,144 | 366.6 | 296.6 – 481.3 | 983 Bone Bolts | 0.56 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Magic Bow | 0.817 | 0.805 – 0.851 | 0.665 – 0.948 | 8.7 | 16% / 8% | 127,694 | 467.4 | 377.4 – 611.1 | 1,189 Sea Griffin Arrow | 7.15 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Magic Bow | 0.734 | 0.723 – 0.765 | 0.598 – 0.853 | 9.4 | 14% / 79% | 129,781 | 475.1 | 383.7 – 621.4 | 1,188 Sea Griffin Arrow | 10.97 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | Adamant 2H Crossbow | 0.008 | 0.009 – 0.755 | 0.007 – 0.999 | 0.1 | 25% / 8% | 126,956 | 464.7 | 373.6 – 604.7 | 1,000 Bone Bolts | 5.26 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Magic Bow | 0.73 | 0.72 – 0.762 | 0.595 – 0.849 | 8.9 | 14% / 79% | 123,935 | 453.7 | 366.4 – 593.2 | 1,189 Sea Griffin Arrow | 5.14 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Magic Bow | 0.93 | 0.916 – 0.969 | 0.758 – 1.079 | 11.5 | 18% / 78% | 129,246 | 473.1 | 382.4 – 619.7 | 1,186 Sea Griffin Arrow | 21.48 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Adamant 2H Crossbow | 0.542 | 0.534 – 0.565 | 0.441 – 0.63 | 8.8 | 17% / 7% | 112,109 | 410.4 | 331.4 – 536.6 | 991 Bone Bolts | 22.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Magic Bow | 1.391 | 1.372 – 1.45 | 1.136 – 1.617 | 15.7 | 25% / 71% | 85,493 | 313 | 253.1 – 411.1 | 1,181 Sea Griffin Arrow | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Adamant 2H Crossbow | 0.533 | 0.525 – 0.556 | 0.434 – 0.619 | 8 | 17% / 71% | 138,196 | 505.9 | 408.4 – 661.4 | 992 Bone Bolts | 23.56 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Adamant 2H Crossbow | 0.35 | 0.343 – 0.363 | 0.284 – 0.406 | 3.7 | 11% / 68% | 123,174 | 450.9 | 363.7 – 589.6 | 996 Bone Bolts | 21.05 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.591 | 0 – 0.782 | — | 22% / 74% |  |  | 326.6 – 540.4 | 0 Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Adamant 2H Crossbow | 0.731 | 0.72 – 0.762 | 0.596 – 0.852 | 11.3 | 23% / 68% | 112,022 | 410.1 | 331.4 – 537.1 | 988 Bone Bolts | 14.05 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Magic Bow | 1.307 | 1.289 – 1.362 | 1.067 – 1.518 | 13.4 | 24% / 72% | 94,909 | 347.4 | 280.8 – 455.7 | 1,184 Sea Griffin Arrow | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Magic Bow | 1.129 | 1.109 – 1.173 | 0.92 – 1.307 | 10.9 | 25% / 72% | 126,164 | 461.9 | 373.2 – 604.7 | 1,187 Sea Griffin Arrow | 18.96 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Magic Bow | 1.259 | 1.238 – 1.311 | 1.027 – 1.461 | 11.6 | 23% / 72% | 97,121 | 355.5 | 287.3 – 465.7 | 1,186 Sea Griffin Arrow | 0.41 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Adamant 2H Crossbow | 0.563 | 0.555 – 0.587 | 0.458 – 0.653 | 8 | 18% / 72% | 160,822 | 588.7 | 475.3 – 769.6 | 992 Bone Bolts | 51.42 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Magic Bow | 1.167 | 1.148 – 1.213 | 0.95 – 1.354 | 8.4 | 23% / 73% | 100,306 | 367.2 | 296.5 – 480 | 1,190 Sea Griffin Arrow | 0.94 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.402 | 0 – 0.527 | — | 19% / 78% |  |  | 308 – 511.5 | 0 Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Magic Bow | 1.02 | 1.005 – 1.064 | 0.831 – 1.184 | 9.3 | 19% / 76% | 123,892 | 453.5 | 366.2 – 593.2 | 1,189 Sea Griffin Arrow | 17.42 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | Magic Bow | 0.733 | 0.718 – 0.759 | 0.595 – 0.85 | 1.8 | 17% / 79% | 111,254 | 407.3 | 328.3 – 531.8 | 1,198 Sea Griffin Arrow | 1.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Magic Bow | 0.577 | 0.567 – 0.601 | 0.469 – 0.669 | 4 | 12% / 83% | 159,542 | 584 | 471.1 – 762.5 | 1,195 Sea Griffin Arrow | 37.84 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Magic Bow | 1.25 | 1.229 – 1.302 | 1.02 – 1.45 | 14.1 | 25% / 82% | 160,807 | 588.7 | 475.9 – 768.9 | 1,183 Sea Griffin Arrow | 22.65 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Magic Bow | 0.583 | 0.602 – 0.664 | 0.501 – 1.027 | 5.6 | 18% / 77% | 139,558 | 510.9 | 411.8 – 668.3 | 1,193 Sea Griffin Arrow | 34.94 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Magic Bow | 1.273 | 1.253 – 1.327 | 1.037 – 1.477 | 10 | 25% / 77% | 186,439 | 682.5 | 551.3 – 893 | 1,188 Sea Griffin Arrow | 77.13 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.394 | 0 – 0.517 | — | 18% / 77% |  |  | 525.1 – 872.2 | 0 Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Magic Bow | 0.659 | 0.681 – 0.75 | 0.566 – 1.172 | 6.6 | 2% / 76% | 125,435 | 459.2 | 370.3 – 600.5 | 1,192 Sea Griffin Arrow | 19.6 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Adamant 2H Crossbow | 0.311 | 0.344 – 0.807 | 0.277 – 1.067 | 4.5 | 28% / 82% | 142,538 | 521.8 | 420.3 – 680.7 | 995 Bone Bolts | 30.59 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Magic Bow | 0.711 | 0.699 – 0.74 | 0.578 – 0.824 | 7.3 | 16% / 74% | 134,771 | 493.4 | 398.2 – 645.1 | 1,191 Sea Griffin Arrow | 34.43 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Magic Bow | 0.817 | 0.801 – 0.848 | 0.664 – 0.948 | 4.9 | 17% / 78% | 164,407 | 601.8 | 485.5 – 787.4 | 1,194 Sea Griffin Arrow | 62.1 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | Magic Bow | 0.433 | 0.426 – 0.451 | 0.352 – 0.503 | 2.6 | 1% / 83% | 171,691 | 628.5 | 506.8 – 820.5 | 1,197 Sea Griffin Arrow | 75.62 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Adamant 2H Crossbow | 0.431 | 0.423 – 0.448 | 0.351 – 0.501 | 3.7 | 15% / 88% | 220,374 | 806.7 | 650.6 – 1,051.1 | 996 Bone Bolts | 111.41 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Accurate | Magic Bow | 0.142 | 0.157 – 0.962 | 0.126 – 1.272 | 1.4 | 24% / 81% | 179,716 | 657.9 | 529.2 – 858.8 | 1,198 Sea Griffin Arrow | 45.34 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Magic Bow | 0.613 | 0.631 – 0.682 | 0.527 – 0.902 | 3.7 | 16% / 79% | 43,992 | 161 | 129.7 – 210.6 | 1,196 Sea Griffin Arrow | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Magic Bow | 1.273 | 1.252 – 1.325 | 1.039 – 1.476 | 13.1 | 4% / 84% | 207,851 | 760.9 | 615 – 993.4 | 1,184 Sea Griffin Arrow | 82.32 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Magic Bow | 0.649 | 0.636 – 0.674 | 0.528 – 0.753 | 4.9 | 15% / 75% | 207,558 | 759.8 | 613 – 994.1 | 1,194 Sea Griffin Arrow | 119.15 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.406 | 0 – 0.538 | — | 17% / 78% |  |  | 445.4 – 739.2 | 0 Bone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Magic Bow | 0.67 | 0.657 – 0.697 | 0.545 – 0.778 | 4.3 | 17% / 78% | 188,517 | 690.1 | 556.7 – 902.7 | 1,195 Sea Griffin Arrow | 122.66 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Adamant 2H Crossbow | 0.001 | 0.001 – 0.364 | 0.001 – 0.464 | 0 | 19% / 79% | 195,020 | 713.9 | 574.5 – 932.8 | 1,000 Bone Bolts | 111.9 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Magic Bow | 0.486 | 0.492 – 0.534 | 0.418 – 0.633 | 1.6 | 14% / 82% | 184,768 | 676.4 | 545.1 – 883.1 | 1,198 Sea Griffin Arrow | 93.75 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Magic Bow | 0.612 | 0.633 – 0.7 | 0.526 – 1.048 | 5.7 | 19% / 77% | 160,661 | 588.1 | 474.1 – 769.3 | 1,193 Sea Griffin Arrow | 67.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Magic Bow | 1.1 | 1.079 – 1.143 | 0.895 – 1.276 | 7.1 | 22% / 79% | 214,186 | 784.1 | 632.9 – 1,025.2 | 1,191 Sea Griffin Arrow | 117.44 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Magic Bow | 0.435 | 0.427 – 0.452 | 0.354 – 0.505 | 2.6 | 1% / 85% | 201,515 | 737.7 | 594.8 – 960.4 | 1,197 Sea Griffin Arrow | 124.74 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Adamant 2H Crossbow | 1.109 | 1.088 – 1.152 | 0.903 – 1.285 | 9.3 | 37% / 84% | 238,553 | 873.3 | 705.2 – 1,140.4 | 990 Bone Bolts | 132.97 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Magic Bow | 0.425 | 0.416 – 0.44 | 0.345 – 0.493 | 2.6 | 11% / 79% | 186,827 | 683.9 | 551.4 – 893.6 | 1,197 Sea Griffin Arrow | 71.15 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | Magic Bow | 0.697 | 0.683 – 0.724 | 0.566 – 0.808 | 4 | 15% / 8% | 182,110 | 666.6 | 537.7 – 871.9 | 1,195 Sea Griffin Arrow | 104.43 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Magic Bow | 0.579 | 0.567 – 0.599 | 0.47 – 0.671 | 3.2 | 15% / 79% | 198,777 | 727.7 | 586.8 – 951.1 | 1,196 Sea Griffin Arrow | 138.98 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Adamant 2H Crossbow | 0.294 | 0.288 – 0.304 | 0.238 – 0.341 | 2.2 | 11% / 78% | 209,322 | 766.3 | 617.8 – 1,000.9 | 998 Bone Bolts | 134.31 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Magic Bow | 0.384 | 0.376 – 0.398 | 0.312 – 0.445 | 2 | 9% / 86% | 209,616 | 767.3 | 618.6 – 998.6 | 1,198 Sea Griffin Arrow | 138.74 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Adamant 2H Crossbow | 0.275 | 0.269 – 0.285 | 0.223 – 0.319 | 1.8 | 11% / 78% | 214,741 | 786.1 | 633.7 – 1,026.5 | 998 Bone Bolts | 153.94 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Adamant 2H Crossbow | 0.348 | 0.341 – 0.36 | 0.282 – 0.404 | 2.9 | 13% / 76% | 220,280 | 806.4 | 650.2 – 1,053.8 | 997 Bone Bolts | 163.09 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | Magic Bow | 0.325 | 0.318 – 0.337 | 0.264 – 0.377 | 1.5 | 8% / 85% | 224,247 | 820.9 | 661.7 – 1,068 | 1,198 Sea Griffin Arrow | 148.51 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | Magic Bow | 0.614 | 0.602 – 0.636 | 0.499 – 0.713 | 2.8 | 14% / 81% | 204,331 | 748 | 603.1 – 977.5 | 1,196 Sea Griffin Arrow | 125.09 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Magic Bow | 0.448 | 0.439 – 0.464 | 0.363 – 0.519 | 2.5 | 11% / 83% | 211,946 | 775.9 | 625.6 – 1,012.9 | 1,197 Sea Griffin Arrow | 151.65 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Magic Bow | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 0.4 | 8% / 88% | 207,930 | 761.2 | 613.4 – 989.5 | 1,200 Sea Griffin Arrow | 138.38 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Magic Bow | 0.731 | 0.717 – 0.757 | 0.594 – 0.848 | 3.9 | 16% / 8% | 202,665 | 741.9 | 598.4 – 970.2 | 1,195 Sea Griffin Arrow | 136.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Adamant 2H Crossbow | 0.327 | 0.32 – 0.339 | 0.266 – 0.379 | 2.5 | 13% / 77% | 231,124 | 846.1 | 682.2 – 1,105.4 | 997 Bone Bolts | 182.46 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Adamant 2H Crossbow | 0.5 | 0.49 – 0.518 | 0.406 – 0.58 | 1.7 | 17% / 83% | 185,245 | 678.1 | 546.7 – 885.5 | 998 Bone Bolts | 90.66 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Adamant 2H Crossbow | 0.376 | 0.368 – 0.389 | 0.305 – 0.436 | 2.8 | 15% / 77% | 232,919 | 852.6 | 687.5 – 1,114.1 | 997 Bone Bolts | 186.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | Magic Bow | 0.318 | 0.311 – 0.33 | 0.258 – 0.368 | 1.9 | 7% / 86% | 293,252 | 1,073.5 | 865.4 – 1,397 | 1,198 Sea Griffin Arrow | 246.53 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.245 | 0 – 0.322 | — | 13% / 83% |  |  | 541.2 – 899.9 | 0 Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.171 | 0 – 0.225 | — | 8% / 8% |  |  | 580.5 – 964.6 | 0 Bone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Magic Bow | 0.338 | 0.331 – 0.35 | 0.274 – 0.392 | 0.7 | 8% / 86% | 198,642 | 727.2 | 586.1 – 945.5 | 1,199 Sea Griffin Arrow | 123.59 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Magic Bow | 0.61 | 0.597 – 0.631 | 0.495 – 0.707 | 3.5 | 13% / 82% | 157,028 | 574.8 | 463.6 – 750.4 | 1,196 Sea Griffin Arrow | 49.78 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Magic Bow | 0.375 | 0.368 – 0.389 | 0.304 – 0.435 | 2.3 | 1% / 8% | 236,405 | 865.4 | 697.7 – 1,130.4 | 1,197 Sea Griffin Arrow | 155.04 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Magic Bow | 0.373 | 0.366 – 0.387 | 0.303 – 0.433 | 2.4 | 9% / 86% | 223,951 | 819.8 | 661 – 1,067.2 | 1,197 Sea Griffin Arrow | 133.39 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Magic Bow | 0.353 | 0.346 – 0.366 | 0.287 – 0.41 | 2 | 8% / 85% | 261,034 | 955.6 | 770.4 – 1,243.6 | 1,198 Sea Griffin Arrow | 221.37 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Magic Bow | 0.511 | 0.501 – 0.53 | 0.415 – 0.593 | 3 | 14% / 81% | 211,363 | 773.7 | 623.9 – 1,011.2 | 1,196 Sea Griffin Arrow | 188.85 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Adamant 2H Crossbow | 0.269 | 0.264 – 0.279 | 0.218 – 0.312 | 2.4 | 1% / 79% | 208,464 | 763.1 | 615.3 – 996.9 | 998 Bone Bolts | 127.99 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | Adamant 2H Crossbow | 0.003 | 0.003 – 0.425 | 0.003 – 0.563 | 0 | 17% / 85% | 199,851 | 731.6 | 588 – 950.9 | 1,000 Bone Bolts | 145.86 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | Adamant 2H Crossbow | 0.002 | 0.002 – 0.59 | 0.001 – 0.777 | 0 | 21% / 8% | 179,800 | 658.2 | 529 – 860 | 1,000 Bone Bolts | 120.92 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Magic Bow | 0.58 | 0.569 – 0.603 | 0.471 – 0.673 | 3.3 | 13% / 82% | 240,601 | 880.8 | 710.3 – 1,149.8 | 1,196 Sea Griffin Arrow | 192.39 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Magic Bow | 0.479 | 0.469 – 0.496 | 0.389 – 0.556 | 1.7 | 13% / 81% | 191,899 | 702.5 | 566.3 – 917.3 | 1,198 Sea Griffin Arrow | 128.51 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.367 | 0 – 0.483 | — | 16% / 79% |  |  | 550.1 – 913.1 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.517 | 0 – 0.68 | — | 21% / 85% |  |  | 565.7 – 938.4 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | Adamant 2H Crossbow | 0 | 0 – 0.556 | 0 – 0.729 | — | 21% / 81% |  |  | 413.2 – 685.5 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Adamant 2H Crossbow | 0.246 | 0.241 – 0.255 | 0.2 – 0.286 | 1.3 | 1% / 8% | 243,455 | 891.2 | 718.4 – 1,163.9 | 999 Bone Bolts | 195.15 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Adamant 2H Crossbow | 0.548 | 0.537 – 0.567 | 0.445 – 0.635 | 3.4 | 18% / 82% | 229,530 | 840.2 | 677.6 – 1,096.9 | 997 Bone Bolts | 159.62 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Magic Bow | 0.328 | 0.321 – 0.339 | 0.266 – 0.38 | 1.4 | 8% / 86% | 200,449 | 733.8 | 591.5 – 954.5 | 1,198 Sea Griffin Arrow | 92.37 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | Magic Bow | 0.542 | 0.53 – 0.561 | 0.44 – 0.629 | 1.9 | 12% / 82% | 201,063 | 736 | 593.4 – 961 | 1,198 Sea Griffin Arrow | 141.51 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Magic Bow | 0.445 | 0.434 – 0.459 | 0.361 – 0.514 | 0.2 | 11% / 85% | 125,239 | 458.5 | 369.5 – 598 | 1,200 Sea Griffin Arrow | 60.68 | Kraken's Domain (dungeon) |

### Mốc 60

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Hard Oak Bow | 1.049 | 1.008 – 1.215 | 0.786 – 3.394 | 472.2 | 92% / 3% | 37 | 0.1 | 0.1 – 0.2 | 622 Rune Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Hard Oak Bow | 1.063 | 1.023 – 1.233 | 0.795 – 3.738 | 478.4 | 91% / 4% | 31 | 0.1 | 0.1 – 0.1 | 615 Rune Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Hard Oak Bow | 1.079 | 1.04 – 1.254 | 0.804 – 4.067 | 485.6 | 92% / 3% | 14 | 0 | 0 – 0.1 | 606 Rune Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Hard Oak Bow | 1.903 | 1.825 – 2.159 | 1.45 – 3.59 | 428.1 | 9% / 5% | 126 | 0.4 | 0.3 – 0.5 | 676 Rune Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Hard Oak Bow | 1.931 | 1.849 – 2.199 | 1.471 – 3.967 | 434.5 | 9% / 5% | 66 | 0.2 | 0.2 – 0.3 | 668 Rune Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Hard Oak Bow | 2.207 | 2.131 – 2.491 | 1.714 – 3.762 | 397.3 | 9% / 6% | 160 | 0.5 | 0.4 – 0.7 | 714 Rune Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Hard Oak Bow | 2.702 | 2.606 – 3.064 | 2.089 – 4.517 | 405.4 | 89% / 6% | 88 | 0.3 | 0.2 – 0.4 | 704 Rune Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Hard Oak Bow | 2.121 | 2.066 – 2.407 | 1.644 – 3.605 | 381.8 | 83% / 9% | 490 | 1.5 | 1.1 – 2.1 | 733 Rune Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Hard Oak Bow | 2.723 | 2.638 – 3.037 | 2.152 – 4.034 | 350.1 | 88% / 9% | 323 | 1 | 0.8 – 1.4 | 772 Rune Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Hard Oak Bow | 2.51 | 2.443 – 2.848 | 1.95 – 4.073 | 376.5 | 83% / 13% | 663 | 2 | 1.6 – 2.9 | 740 Rune Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Hard Oak Bow | 3.698 | 3.619 – 3.926 | 3.064 – 4.515 | 208 | 85% / 13% | 976 | 3 | 2.4 – 4 | 946 Rune Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Hard Oak Bow | 2.776 | 2.709 – 3.072 | 2.245 – 3.978 | 312.4 | 81% / 1% | 723 | 2.2 | 1.7 – 3 | 818 Rune Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Hard Oak Bow | 2.86 | 2.779 – 3.237 | 2.24 – 4.591 | 367.7 | 84% / 11% | 460 | 1.4 | 1.1 – 2 | 750 Rune Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Hard Oak Bow | 3.795 | 3.708 – 4.147 | 3.085 – 5.242 | 262.7 | 81% / 14% | 1,391 | 4.3 | 3.4 – 5.7 | 879 Rune Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Hard Oak Bow | 3.096 | 3.022 – 3.396 | 2.506 – 4.225 | 278.7 | 74% / 26% | 5,367 | 16.6 | 12.9 – 22 | 859 Rune Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Hard Oak Bow | 3.172 | 3.124 – 3.416 | 2.631 – 4.19 | 203.9 | 66% / 23% | 8,306 | 25.7 | 20.3 – 33.6 | 951 Rune Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Hard Oak Bow | 3.65 | 3.592 – 3.922 | 3.01 – 4.625 | 219 | 83% / 17% | 2,788 | 8.6 | 6.8 – 11.3 | 932 Rune Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Hard Oak Bow | 2.849 | 2.792 – 3.107 | 2.322 – 3.925 | 256.4 | 75% / 2% | 5,625 | 17.4 | 13.6 – 23 | 886 Rune Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Hard Oak Bow | 4.282 | 4.218 – 4.509 | 3.546 – 5.12 | 128.5 | 74% / 22% | 4,342 | 13.4 | 10.6 – 17.4 | 1,043 Rune Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Hard Oak Bow | 2.854 | 2.821 – 3.038 | 2.372 – 3.574 | 135.2 | 52% / 3% | 14,640 | 45.4 | 35.9 – 58.8 | 1,035 Rune Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Hard Oak Bow | 4.03 | 3.969 – 4.322 | 3.345 – 5.112 | 201.5 | 73% / 21% | 4,566 | 14.2 | 11.2 – 18.5 | 954 Rune Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Hard Oak Bow | 3.662 | 3.599 – 3.96 | 3.013 – 4.85 | 235.4 | 73% / 21% | 5,401 | 16.7 | 13.1 – 22 | 912 Rune Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Hard Oak Bow | 2.381 | 2.354 – 2.57 | 1.983 – 3.312 | 178.6 | 51% / 34% | 11,309 | 35 | 27.6 – 45.7 | 982 Rune Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Hard Oak Bow | 3.273 | 3.232 – 3.474 | 2.724 – 4.022 | 128.1 | 58% / 42% | 25,698 | 79.6 | 63 – 103 | 1,043 Rune Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Hard Oak Bow | 3.193 | 3.154 – 3.384 | 2.652 – 3.855 | 119.7 | 55% / 41% | 18,112 | 56.1 | 44.4 – 72.5 | 1,054 Rune Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Hard Oak Bow | 3.442 | 3.391 – 3.722 | 2.834 – 4.594 | 221.2 | 69% / 27% | 8,066 | 25 | 19.7 – 32.8 | 929 Rune Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Hard Oak Bow | 3.35 | 3.305 – 3.547 | 2.782 – 4.045 | 120.6 | 64% / 29% | 11,592 | 35.9 | 28.4 – 46.4 | 1,052 Rune Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | Rune 2H Crossbow | 1.319 | 1.473 – 2.587 | 1.189 – 3.455 | 67.8 | 76% / 42% | 11,262 | 34.9 | 25.8 – 44.5 | 931 Emerald Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Hard Oak Bow | 2.98 | 2.935 – 3.137 | 2.463 – 3.554 | 99.3 | 55% / 33% | 26,449 | 82 | 65 – 105.6 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Hard Oak Bow | 2.432 | 2.4 – 2.567 | 2.012 – 2.926 | 95.2 | 45% / 3% | 16,334 | 50.6 | 40.1 – 65.2 | 1,084 Rune Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Hard Oak Bow | 4.274 | 4.208 – 4.5 | 3.538 – 5.09 | 128.2 | 82% / 29% | 17,137 | 53.1 | 42 – 68.7 | 1,043 Rune Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Hard Oak Bow | 1.559 | 1.644 – 1.84 | 1.363 – 4.451 | 46.8 | 64% / 32% | 14,066 | 43.6 | 33.3 – 56.8 | 1,143 Rune Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Hard Oak Bow | 2.866 | 2.827 – 3.001 | 2.37 – 3.384 | 80.6 | 46% / 49% | 34,666 | 107.4 | 85.6 – 140 | 1,101 Rune Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | Rune 2H Crossbow | 2.179 | 2.148 – 2.302 | 1.802 – 2.624 | 93.4 | 56% / 35% | 26,108 | 80.9 | 64.1 – 104.4 | 905 Emerald Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Hard Oak Bow | 3.871 | 3.823 – 4.108 | 3.219 – 4.712 | 129.1 | 62% / 32% | 12,698 | 39.4 | 31.1 – 50.9 | 1,042 Rune Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Hard Oak Bow | 2.709 | 2.672 – 2.862 | 2.241 – 3.259 | 93.8 | 45% / 48% | 23,515 | 72.9 | 57.8 – 94 | 1,085 Rune Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Hard Oak Bow | 3.028 | 2.984 – 3.182 | 2.498 – 3.612 | 85.2 | 56% / 35% | 17,740 | 55 | 43.7 – 71.4 | 1,096 Rune Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Hard Oak Bow | 2.558 | 2.531 – 2.695 | 2.119 – 3.062 | 76.8 | 42% / 5% | 27,626 | 85.6 | 68.4 – 111.7 | 1,106 Rune Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Hard Oak Bow | 3.672 | 3.616 – 3.85 | 3.035 – 4.371 | 100.2 | 56% / 4% | 31,538 | 97.7 | 77.5 – 126 | 1,078 Rune Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | Rune 2H Crossbow | 1.865 | 1.841 – 1.938 | 1.529 – 2.165 | 29.2 | 46% / 63% | 43,351 | 134.3 | 108.1 – 175.8 | 970 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Hard Oak Bow | 2.467 | 2.445 – 2.596 | 2.043 – 2.894 | 41.9 | 38% / 61% | 46,880 | 145.3 | 116.6 – 190.1 | 1,149 Rune Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | Rune 2H Crossbow | 2.272 | 2.246 – 2.397 | 1.885 – 2.737 | 104.3 | 59% / 35% | 25,105 | 77.8 | 61.5 – 100.3 | 894 Emerald Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Hard Oak Bow | 2.893 | 2.857 – 3.042 | 2.398 – 3.413 | 72.3 | 46% / 56% | 45,802 | 141.9 | 113.7 – 184.9 | 1,112 Rune Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Hard Oak Bow | 1.091 | 1.157 – 1.307 | 0.951 – 2.742 | 39.3 | 42% / 52% | 46,971 | 145.6 | 113.6 – 190.4 | 1,152 Rune Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Hard Oak Bow | 3.593 | 3.541 – 3.775 | 2.959 – 4.281 | 92.4 | 54% / 4% | 18,299 | 56.7 | 44.9 – 73.2 | 1,087 Rune Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Rune 2H Crossbow | 0.753 | 0.83 – 2.459 | 0.675 – 3.187 | 26.9 | 73% / 35% | 17,005 | 52.7 | 40 – 67.6 | 973 Emerald Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Hard Oak Bow | 2.731 | 2.7 – 2.859 | 2.268 – 3.191 | 64.7 | 43% / 54% | 28,581 | 88.6 | 71.2 – 115 | 1,121 Rune Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Rune 2H Crossbow | 2.37 | 2.341 – 2.487 | 1.96 – 2.829 | 80.2 | 61% / 36% | 27,028 | 83.8 | 66.8 – 109.2 | 918 Emerald Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | Rune 2H Crossbow | 0.862 | 0.912 – 1.019 | 0.751 – 2.31 | 39.6 | 54% / 38% | 38,826 | 120.3 | 93.2 – 157.3 | 960 Emerald Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | Rune 2H Crossbow | 1.976 | 1.957 – 2.079 | 1.646 – 2.326 | 60.5 | 44% / 63% | 53,583 | 166.1 | 133.5 – 215.5 | 938 Emerald Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Hard Oak Bow | 1.199 | 1.25 – 1.385 | 1.039 – 2.784 | 29.2 | 45% / 43% | 32,086 | 99.4 | 79.2 – 129.8 | 1,164 Rune Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Rune 2H Crossbow | 2.101 | 2.075 – 2.208 | 1.741 – 2.49 | 75 | 53% / 4% | 29,123 | 90.2 | 72.2 – 117.7 | 924 Emerald Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Hard Oak Bow | 1.12 | 1.175 – 1.298 | 0.972 – 2.611 | 30.6 | 43% / 45% | 53,593 | 166.1 | 132.1 – 216.9 | 1,163 Rune Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Hard Oak Bow | 2.773 | 2.741 – 2.888 | 2.282 – 3.219 | 38.4 | 48% / 5% | 42,280 | 131 | 105.2 – 171.7 | 1,153 Rune Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Hard Oak Bow | 2.425 | 2.402 – 2.547 | 2.01 – 2.844 | 48.5 | 38% / 59% | 54,830 | 169.9 | 136.5 – 222 | 1,141 Rune Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | Rune 2H Crossbow | 1.216 | 1.209 – 1.293 | 1.016 – 1.497 | 55.9 | 28% / 6% | 72,413 | 224.4 | 180.4 – 292.1 | 943 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Hard Oak Bow | 2.39 | 2.367 – 2.506 | 1.98 – 2.786 | 46.8 | 41% / 48% | 40,918 | 126.8 | 101.8 – 165.9 | 1,143 Rune Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Rune 2H Crossbow | 0.6 | 0.597 – 0.634 | 0.496 – 0.714 | 19.3 | 14% / 42% | 48,056 | 148.9 | 120.5 – 195.3 | 980 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Hard Oak Bow | 1.327 | 1.401 – 1.555 | 1.152 – 3.517 | 34.1 | 49% / 47% | 44,708 | 138.5 | 108 – 181 | 1,158 Rune Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Hard Oak Bow | 2.543 | 2.517 – 2.69 | 2.115 – 3.121 | 114.4 | 42% / 54% | 55,175 | 171 | 135.1 – 220.8 | 1,060 Rune Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Rune 2H Crossbow | 0.909 | 1.007 – 2.916 | 0.815 – 3.762 | 24.4 | 72% / 47% | 28,008 | 86.8 | 66.5 – 111.5 | 975 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Rune 2H Crossbow | 1.871 | 1.853 – 1.967 | 1.554 – 2.212 | 51.2 | 46% / 45% | 49,639 | 153.8 | 123.6 – 200.6 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Hard Oak Bow | 1.765 | 1.747 – 1.848 | 1.455 – 2.063 | 21.5 | 27% / 7% | 81,813 | 253.5 | 204.8 – 332.1 | 1,174 Rune Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Hard Oak Bow | 3.139 | 3.108 – 3.295 | 2.61 – 3.695 | 55.4 | 46% / 52% | 33,589 | 104.1 | 83.7 – 135.5 | 1,132 Rune Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Hard Oak Bow | 1.527 | 1.514 – 1.603 | 1.259 – 1.785 | 28.6 | 24% / 63% | 77,749 | 240.9 | 193.8 – 315.2 | 1,165 Rune Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Rune 2H Crossbow | 0.762 | 0.799 – 0.884 | 0.659 – 2.135 | 25.1 | 49% / 47% | 52,804 | 163.6 | 129.6 – 213.5 | 974 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Hard Oak Bow | 1.891 | 1.871 – 1.979 | 1.558 – 2.203 | 29.9 | 3% / 69% | 77,090 | 238.9 | 192.2 – 312.8 | 1,164 Rune Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Rune 2H Crossbow | 0.287 | 0.318 – 2.055 | 0.256 – 2.693 | 7.1 | 6% / 53% | 73,300 | 227.2 | 176.1 – 292.1 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Hard Oak Bow | 3.039 | 3.001 – 3.156 | 2.493 – 3.533 | 34.2 | 44% / 52% | 53,988 | 167.3 | 134.4 – 219.7 | 1,158 Rune Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Hard Oak Bow | 2.204 | 2.178 – 2.296 | 1.814 – 2.564 | 32.5 | 38% / 59% | 55,384 | 171.6 | 137.9 – 225.1 | 1,160 Rune Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Rune 2H Crossbow | 0.611 | 0.674 – 2.145 | 0.547 – 2.804 | 14.3 | 57% / 69% | 64,022 | 198.4 | 154.6 – 255.4 | 985 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Rune 2H Crossbow | 0.619 | 0.683 – 2.006 | 0.554 – 2.628 | 15.9 | 59% / 51% | 61,503 | 190.6 | 148.6 – 245.5 | 984 Emerald Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Rune 2H Crossbow | 1.424 | 1.566 – 2.691 | 1.276 – 3.499 | 29.1 | 65% / 6% | 70,933 | 219.8 | 172.3 – 284.3 | 970 Emerald Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Rune 2H Crossbow | 0.873 | 0.911 – 1.008 | 0.753 – 1.889 | 18.4 | 44% / 53% | 76,000 | 235.5 | 189 – 307.7 | 981 Emerald Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Hard Oak Bow | 1.366 | 1.424 – 1.572 | 1.179 – 2.939 | 20.1 | 4% / 57% | 69,792 | 216.3 | 173.3 – 282.6 | 1,175 Rune Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Hard Oak Bow | 0.834 | 0.867 – 0.96 | 0.717 – 1.738 | 12.3 | 25% / 68% | 79,424 | 246.1 | 198.9 – 321.4 | 1,185 Rune Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Hard Oak Bow | 2.741 | 2.709 – 2.853 | 2.254 – 3.181 | 41.1 | 39% / 58% | 63,542 | 196.9 | 158.1 – 257.8 | 1,150 Rune Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Hard Oak Bow | 1.241 | 1.221 – 1.293 | 1.011 – 1.44 | 10.2 | 25% / 66% | 78,092 | 242 | 195.5 – 316.7 | 1,188 Rune Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Hard Oak Bow | 1.462 | 1.442 – 1.524 | 1.194 – 1.701 | 19.4 | 25% / 62% | 102,290 | 317 | 256.6 – 415.7 | 1,176 Rune Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Hard Oak Bow | 1.27 | 1.326 – 1.462 | 1.095 – 2.772 | 17.9 | 38% / 58% | 73,974 | 229.2 | 184.1 – 299.5 | 1,178 Rune Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Rune 2H Crossbow | 1.466 | 1.453 – 1.537 | 1.207 – 1.71 | 31.4 | 36% / 55% | 80,319 | 248.9 | 200.1 – 326.3 | 968 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Hard Oak Bow | 1.316 | 1.299 – 1.373 | 1.075 – 1.532 | 13.9 | 21% / 75% | 113,299 | 351.1 | 283.8 – 460.7 | 1,183 Rune Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | Rune 2H Crossbow | 1.264 | 1.249 – 1.322 | 1.042 – 1.476 | 23.2 | 28% / 73% | 112,893 | 349.8 | 282.2 – 458 | 976 Emerald Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Rune 2H Crossbow | 0.173 | 0.191 – 1.632 | 0.153 – 2.134 | 3.2 | 43% / 75% | 112,076 | 347.3 | 274.9 – 448.2 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | Rune 2H Crossbow | 1.253 | 1.24 – 1.312 | 1.033 – 1.464 | 21.8 | 28% / 74% | 108,330 | 335.7 | 271.1 – 439.8 | 978 Emerald Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Hard Oak Bow | 1.48 | 1.46 – 1.547 | 1.217 – 1.728 | 18.2 | 24% / 73% | 113,470 | 351.6 | 284.6 – 461.3 | 1,178 Rune Arrows | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Rune 2H Crossbow | 1.025 | 1.011 – 1.068 | 0.837 – 1.195 | 16.7 | 25% / 62% | 94,597 | 293.1 | 237.1 – 384.9 | 983 Emerald Bolts | 0.97 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | Rune 2H Crossbow | 2.414 | 2.388 – 2.524 | 1.988 – 2.809 | 38.8 | 51% / 63% | 69,052 | 214 | 171.8 – 280.4 | 960 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Rune 2H Crossbow | 0.994 | 0.981 – 1.037 | 0.814 – 1.16 | 14.8 | 25% / 63% | 117,684 | 364.7 | 294.9 – 478.8 | 985 Emerald Bolts | 0.39 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Rune 2H Crossbow | 0.653 | 0.645 – 0.682 | 0.533 – 0.761 | 6.9 | 17% / 6% | 103,297 | 320.1 | 258.4 – 418.6 | 993 Emerald Bolts | 0.34 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Rune 2H Crossbow | 0.015 | 0.017 – 1.291 | 0.013 – 1.7 | 0.2 | 39% / 66% | 100,584 | 311.7 | 250.1 – 404 | 1,000 Emerald Bolts | 1.41 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Rune 2H Crossbow | 1.378 | 1.36 – 1.437 | 1.13 – 1.605 | 21.4 | 34% / 6% | 93,409 | 289.5 | 233.9 – 379.2 | 978 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | Rune 2H Crossbow | 2.317 | 2.288 – 2.407 | 1.9 – 2.694 | 33.9 | 49% / 64% | 77,543 | 240.3 | 193.1 – 315.5 | 966 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Hard Oak Bow | 1.834 | 1.805 – 1.911 | 1.499 – 2.128 | 17.8 | 33% / 65% | 109,142 | 338.2 | 273.7 – 443.8 | 1,178 Rune Arrows | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | Rune 2H Crossbow | 2.219 | 2.195 – 2.317 | 1.829 – 2.587 | 29.1 | 48% / 65% | 80,042 | 248 | 199.5 – 324.6 | 970 Emerald Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Rune 2H Crossbow | 1.062 | 1.048 – 1.107 | 0.867 – 1.236 | 15 | 27% / 65% | 138,461 | 429.1 | 347 – 563.4 | 985 Emerald Bolts | 10.18 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | Rune 2H Crossbow | 2.116 | 2.087 – 2.204 | 1.728 – 2.457 | 21.8 | 46% / 66% | 83,406 | 258.5 | 208.8 – 338.6 | 978 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.791 | 0 – 1.037 | — | 28% / 73% |  |  | 234.1 – 388.2 | 0 Emerald Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Hard Oak Bow | 1.659 | 1.636 – 1.729 | 1.354 – 1.927 | 15.1 | 25% / 7% | 106,593 | 330.3 | 267.1 – 433.7 | 1,182 Rune Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Rune 2H Crossbow | 1.428 | 1.399 – 1.478 | 1.161 – 1.657 | 4.9 | 35% / 74% | 97,248 | 301.4 | 243.1 – 394.3 | 995 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Hard Oak Bow | 0.953 | 0.936 – 0.991 | 0.775 – 1.105 | 6.6 | 16% / 79% | 144,780 | 448.6 | 362.1 – 586.7 | 1,192 Rune Arrows | 2.99 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Hard Oak Bow | 2.017 | 1.989 – 2.099 | 1.647 – 2.342 | 22.7 | 33% / 78% | 143,988 | 446.2 | 360.1 – 584.3 | 1,172 Rune Arrows | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Hard Oak Bow | 0.863 | 0.895 – 0.985 | 0.744 – 1.662 | 8.3 | 23% / 72% | 121,253 | 375.8 | 303.2 – 491.2 | 1,190 Rune Arrows | 2.71 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | Rune 2H Crossbow | 2.245 | 2.219 – 2.34 | 1.84 – 2.615 | 25.1 | 5% / 71% | 159,201 | 493.3 | 397.3 – 645.3 | 974 Emerald Bolts | 19.99 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.779 | 0 – 1.02 | — | 27% / 72% |  |  | 398.1 – 660.5 | 0 Emerald Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Hard Oak Bow | 0.973 | 1.01 – 1.113 | 0.837 – 1.898 | 9.7 | 27% / 7% | 108,309 | 335.6 | 271.1 – 438.5 | 1,188 Rune Arrows | 0.06 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Rune 2H Crossbow | 0.812 | 0.896 – 1.504 | 0.725 – 1.98 | 11.7 | 42% / 77% | 127,663 | 395.6 | 319.7 – 516.7 | 988 Emerald Bolts | 1.55 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Hard Oak Bow | 1.166 | 1.146 – 1.214 | 0.951 – 1.353 | 11.9 | 21% / 68% | 118,582 | 367.5 | 296.9 – 481.5 | 1,185 Rune Arrows | 4.3 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Hard Oak Bow | 1.345 | 1.324 – 1.4 | 1.095 – 1.561 | 8.1 | 22% / 73% | 143,993 | 446.2 | 360.2 – 583.3 | 1,190 Rune Arrows | 14.7 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | Rune 2H Crossbow | 0.792 | 0.777 – 0.823 | 0.644 – 0.918 | 6.8 | 19% / 8% | 155,647 | 482.3 | 389.3 – 630.7 | 993 Emerald Bolts | 24.1 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Rune 2H Crossbow | 0.832 | 0.817 – 0.864 | 0.677 – 0.965 | 7.1 | 23% / 86% | 206,072 | 638.6 | 515.4 – 832.3 | 993 Emerald Bolts | 43.03 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | Rune 2H Crossbow | 0.457 | 0.505 – 1.098 | 0.407 – 1.451 | 6.4 | 3% / 76% | 159,630 | 494.7 | 398.9 – 645.7 | 994 Emerald Bolts | 4.91 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Hard Oak Bow | 0.94 | 0.971 – 1.065 | 0.808 – 1.483 | 5.6 | 21% / 74% | 41,012 | 127.1 | 102.4 – 166.2 | 1,193 Rune Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Rune 2H Crossbow | 2.196 | 2.159 – 2.285 | 1.793 – 2.548 | 22.6 | 54% / 81% | 188,630 | 584.5 | 471.8 – 765.4 | 977 Emerald Bolts | 23.61 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Hard Oak Bow | 1.066 | 1.049 – 1.109 | 0.868 – 1.237 | 8 | 2% / 7% | 183,972 | 570.1 | 460.2 – 745.3 | 1,190 Rune Arrows | 47.72 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.791 | 0 – 1.042 | — | 25% / 73% |  |  | 339 – 561.4 | 0 Emerald Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Hard Oak Bow | 1.115 | 1.094 – 1.159 | 0.907 – 1.293 | 7.2 | 22% / 73% | 169,838 | 526.3 | 424.8 – 688.2 | 1,191 Rune Arrows | 53.98 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Rune 2H Crossbow | 0.076 | 0.084 – 0.705 | 0.068 – 0.9 | 0.3 | 28% / 74% | 176,281 | 546.3 | 439.2 – 713.7 | 1,000 Emerald Bolts | 45.82 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Hard Oak Bow | 0.776 | 0.792 – 0.861 | 0.668 – 1.065 | 2.5 | 18% / 78% | 165,537 | 513 | 413.4 – 670.2 | 1,197 Rune Arrows | 32.17 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | Rune 2H Crossbow | 0.927 | 0.965 – 1.067 | 0.797 – 1.909 | 12.4 | 39% / 71% | 138,652 | 429.7 | 347.2 – 561.1 | 987 Emerald Bolts | 18.38 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Hard Oak Bow | 1.809 | 1.778 – 1.884 | 1.475 – 2.098 | 11.6 | 29% / 74% | 188,670 | 584.7 | 472.5 – 765.9 | 1,186 Rune Arrows | 42.02 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Hard Oak Bow | 0.721 | 0.708 – 0.751 | 0.586 – 0.837 | 4.4 | 13% / 82% | 185,506 | 574.9 | 463.7 – 750.5 | 1,195 Rune Arrows | 53.05 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Rune 2H Crossbow | 2.097 | 2.058 – 2.179 | 1.714 – 2.433 | 17.6 | 54% / 81% | 216,774 | 671.8 | 543.5 – 881.6 | 982 Emerald Bolts | 51.87 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Hard Oak Bow | 0.711 | 0.698 – 0.737 | 0.578 – 0.825 | 4.3 | 14% / 74% | 169,013 | 523.8 | 422.5 – 685.1 | 1,195 Rune Arrows | 20.69 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Rune 2H Crossbow | 1.329 | 1.308 – 1.382 | 1.084 – 1.541 | 11 | 31% / 75% | 160,038 | 495.9 | 400.8 – 649.4 | 989 Emerald Bolts | 38.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Hard Oak Bow | 0.973 | 0.954 – 1.008 | 0.791 – 1.129 | 5.3 | 2% / 75% | 180,402 | 559 | 451 – 731.3 | 1,194 Rune Arrows | 64.96 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Rune 2H Crossbow | 0.569 | 0.559 – 0.593 | 0.463 – 0.66 | 4.3 | 16% / 73% | 187,819 | 582 | 469.5 – 761.3 | 996 Emerald Bolts | 58.83 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Hard Oak Bow | 0.647 | 0.634 – 0.67 | 0.526 – 0.751 | 3.3 | 12% / 83% | 193,728 | 600.3 | 484.1 – 783.7 | 1,196 Rune Arrows | 62.05 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Rune 2H Crossbow | 0.541 | 0.53 – 0.561 | 0.44 – 0.628 | 3.6 | 16% / 73% | 193,271 | 598.9 | 483 – 783 | 996 Emerald Bolts | 71.92 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Rune 2H Crossbow | 0.677 | 0.665 – 0.705 | 0.551 – 0.786 | 5.5 | 19% / 7% | 195,645 | 606.3 | 489.2 – 793.1 | 994 Emerald Bolts | 76.66 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | Rune 2H Crossbow | 0.6 | 0.588 – 0.624 | 0.487 – 0.696 | 4 | 16% / 82% | 206,261 | 639.2 | 515.5 – 834.5 | 996 Emerald Bolts | 66.03 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Rune 2H Crossbow | 1.194 | 1.17 – 1.238 | 0.972 – 1.384 | 7.9 | 29% / 76% | 181,284 | 561.8 | 453.5 – 734.4 | 992 Emerald Bolts | 49.48 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Hard Oak Bow | 0.749 | 0.736 – 0.78 | 0.608 – 0.869 | 4.2 | 14% / 8% | 193,517 | 599.7 | 483.7 – 784.4 | 1,195 Rune Arrows | 70.11 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Hard Oak Bow | 0.523 | 0.512 – 0.541 | 0.424 – 0.607 | 0.7 | 11% / 85% | 193,899 | 600.9 | 484.3 – 781.3 | 1,199 Rune Arrows | 62.54 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Hard Oak Bow | 1.22 | 1.197 – 1.269 | 0.993 – 1.415 | 6.5 | 21% / 75% | 179,667 | 556.8 | 449.3 – 728.1 | 1,192 Rune Arrows | 57.38 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Rune 2H Crossbow | 0.634 | 0.623 – 0.66 | 0.515 – 0.735 | 4.8 | 19% / 71% | 206,087 | 638.6 | 515.2 – 835.6 | 995 Emerald Bolts | 89.77 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Rune 2H Crossbow | 0.984 | 0.965 – 1.019 | 0.799 – 1.142 | 3.4 | 26% / 8% | 167,156 | 518 | 417.7 – 677.2 | 996 Emerald Bolts | 30.94 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Rune 2H Crossbow | 0.733 | 0.719 – 0.762 | 0.596 – 0.85 | 5.4 | 22% / 71% | 208,113 | 644.9 | 520.3 – 843.6 | 994 Emerald Bolts | 92.78 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | Rune 2H Crossbow | 0.582 | 0.572 – 0.606 | 0.473 – 0.675 | 5 | 15% / 83% | 270,419 | 838 | 676.1 – 1,094.1 | 995 Emerald Bolts | 129.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.489 | 0 – 0.642 | — | 19% / 79% |  |  | 423.8 – 704.6 | 0 Emerald Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.337 | 0 – 0.442 | — | 12% / 76% |  |  | 449.9 – 747.1 | 0 Emerald Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Hard Oak Bow | 0.571 | 0.559 – 0.592 | 0.464 – 0.663 | 1.2 | 11% / 84% | 184,611 | 572.1 | 461.1 – 746.8 | 1,198 Rune Arrows | 53.66 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Hard Oak Bow | 1.017 | 0.998 – 1.058 | 0.827 – 1.18 | 5.9 | 17% / 78% | 140,856 | 436.5 | 352.2 – 570.9 | 1,193 Rune Arrows | 8.97 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Hard Oak Bow | 0.63 | 0.618 – 0.654 | 0.512 – 0.732 | 3.8 | 13% / 76% | 215,885 | 669 | 539.6 – 874.8 | 1,195 Rune Arrows | 69.89 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Hard Oak Bow | 0.621 | 0.61 – 0.647 | 0.504 – 0.72 | 4 | 11% / 84% | 207,741 | 643.8 | 519.2 – 840.4 | 1,195 Rune Arrows | 56.33 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Hard Oak Bow | 0.589 | 0.579 – 0.614 | 0.478 – 0.683 | 3.4 | 11% / 82% | 240,976 | 746.8 | 602.2 – 974.9 | 1,196 Rune Arrows | 116.7 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Hard Oak Bow | 0.858 | 0.842 – 0.893 | 0.697 – 0.995 | 5.1 | 18% / 77% | 193,720 | 600.3 | 484.3 – 785.4 | 1,194 Rune Arrows | 105.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Rune 2H Crossbow | 0.524 | 0.515 – 0.546 | 0.426 – 0.608 | 4.7 | 15% / 74% | 188,603 | 584.5 | 471.5 – 764.7 | 995 Emerald Bolts | 55.17 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Rune 2H Crossbow | 0.102 | 0.113 – 0.964 | 0.091 – 1.275 | 1.1 | 29% / 82% | 183,724 | 569.3 | 457.9 – 740.8 | 999 Emerald Bolts | 69.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Rune 2H Crossbow | 0.112 | 0.124 – 1.227 | 0.1 – 1.624 | 1.1 | 34% / 75% | 158,706 | 491.8 | 395.5 – 642 | 999 Emerald Bolts | 50.88 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Hard Oak Bow | 0.974 | 0.956 – 1.014 | 0.792 – 1.13 | 5.5 | 17% / 78% | 216,543 | 671 | 541.4 – 877.8 | 1,193 Rune Arrows | 92.58 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Hard Oak Bow | 0.806 | 0.79 – 0.835 | 0.655 – 0.935 | 2.8 | 18% / 77% | 175,934 | 545.2 | 439.6 – 712.4 | 1,196 Rune Arrows | 59.03 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | Rune 2H Crossbow | 0 | 0 – 0.72 | 0 – 0.945 | — | 24% / 75% |  |  | 423.6 – 702 | 0 Emerald Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Rune 2H Crossbow | 0.002 | 0.002 – 0.996 | 0.002 – 1.314 | 0 | 31% / 82% | 184,911 | 573 | 460.6 – 747.9 | 1,000 Emerald Bolts | 71.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Rune 2H Crossbow | 0.017 | 0.019 – 1.161 | 0.015 – 1.531 | 0.1 | 33% / 75% | 129,841 | 402.4 | 323.4 – 525.2 | 1,000 Emerald Bolts | 16.43 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Rune 2H Crossbow | 0.485 | 0.475 – 0.502 | 0.394 – 0.562 | 2.5 | 15% / 75% | 221,175 | 685.4 | 552.6 – 895.5 | 997 Emerald Bolts | 99.2 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Rune 2H Crossbow | 1.068 | 1.047 – 1.108 | 0.869 – 1.239 | 6.5 | 27% / 78% | 205,825 | 637.8 | 514.8 – 834.1 | 993 Emerald Bolts | 69.74 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Hard Oak Bow | 0.548 | 0.538 – 0.569 | 0.445 – 0.636 | 2.3 | 11% / 83% | 185,469 | 574.7 | 463.4 – 750.3 | 1,197 Rune Arrows | 32.51 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Rune 2H Crossbow | 1.054 | 1.032 – 1.092 | 0.857 – 1.222 | 5.2 | 26% / 78% | 180,560 | 559.5 | 451.4 – 732 | 995 Emerald Bolts | 62.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Hard Oak Bow | 0.759 | 0.742 – 0.784 | 0.616 – 0.878 | 0.4 | 14% / 82% | 114,452 | 354.7 | 285.8 – 463.4 | 1,200 Rune Arrows | 21.11 | Kraken's Domain (dungeon) |

### Mốc 70

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Redwood Bow | 1.075 | 1.036 – 1.249 | 0.802 – 3.964 | 483.7 | 93% / 3% | 28 | 0 | 0 – 0.1 | 608 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Redwood Bow | 1.081 | 1.042 – 1.256 | 0.805 – 4.387 | 486.3 | 92% / 3% | 24 | 0 | 0 – 0 | 605 Dawnsteel Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Redwood Bow | 1.093 | 1.054 – 1.273 | 0.812 – 4.779 | 491.7 | 92% / 2% | 11 | 0 | 0 – 0 | 598 Dawnsteel Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Redwood Bow | 1.964 | 1.878 – 2.244 | 1.489 – 4.188 | 441.9 | 91% / 4% | 96 | 0.1 | 0.1 – 0.1 | 659 Dawnsteel Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Redwood Bow | 1.991 | 1.909 – 2.282 | 1.508 – 4.628 | 448 | 91% / 4% | 51 | 0.1 | 0 – 0.1 | 652 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Redwood Bow | 2.331 | 2.24 – 2.634 | 1.785 – 4.349 | 419.6 | 91% / 5% | 121 | 0.1 | 0.1 – 0.2 | 687 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Redwood Bow | 2.793 | 2.685 – 3.168 | 2.139 – 5.285 | 418.9 | 9% / 4% | 67 | 0.1 | 0.1 – 0.1 | 688 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Redwood Bow | 2.213 | 2.162 – 2.514 | 1.719 – 4.229 | 398.4 | 85% / 7% | 377 | 0.4 | 0.3 – 0.6 | 713 Dawnsteel Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Redwood Bow | 2.938 | 2.859 – 3.303 | 2.276 – 4.559 | 377.7 | 89% / 7% | 243 | 0.3 | 0.2 – 0.4 | 738 Dawnsteel Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Redwood Bow | 2.612 | 2.548 – 2.957 | 2.027 – 4.749 | 391.7 | 85% / 1% | 484 | 0.6 | 0.4 – 0.8 | 721 Dawnsteel Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Redwood Bow | 4.135 | 4.037 – 4.452 | 3.401 – 5.256 | 232.6 | 87% / 11% | 695 | 0.8 | 0.6 – 1 | 915 Dawnsteel Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Redwood Bow | 3.077 | 2.979 – 3.432 | 2.447 – 4.607 | 346.1 | 84% / 8% | 510 | 0.6 | 0.4 – 0.8 | 777 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Redwood Bow | 2.998 | 2.922 – 3.39 | 2.325 – 5.301 | 385.4 | 86% / 8% | 290 | 0.3 | 0.2 – 0.5 | 728 Dawnsteel Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Redwood Bow | 4.314 | 4.224 – 4.773 | 3.49 – 6.047 | 298.6 | 84% / 11% | 892 | 1 | 0.8 – 1.4 | 835 Dawnsteel Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Redwood Bow | 3.434 | 3.353 – 3.796 | 2.779 – 5.02 | 309 | 78% / 2% | 3,708 | 4.2 | 3.2 – 5.7 | 822 Dawnsteel Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Redwood Bow | 3.685 | 3.624 – 4.007 | 3.033 – 5.113 | 236.9 | 71% / 18% | 5,698 | 6.4 | 5 – 8.5 | 910 Dawnsteel Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Redwood Bow | 4.138 | 4.05 – 4.475 | 3.382 – 5.419 | 248.3 | 85% / 14% | 1,967 | 2.2 | 1.7 – 2.9 | 896 Dawnsteel Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Redwood Bow | 3.269 | 3.205 – 3.62 | 2.636 – 4.617 | 294.2 | 78% / 16% | 3,933 | 4.5 | 3.4 – 6 | 840 Dawnsteel Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Redwood Bow | 5.16 | 5.055 – 5.448 | 4.291 – 6.226 | 154.8 | 78% / 17% | 2,891 | 3.3 | 2.6 – 4.2 | 1,011 Dawnsteel Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Redwood Bow | 3.701 | 3.638 – 3.951 | 3.09 – 4.639 | 175.3 | 6% / 24% | 10,060 | 11.4 | 8.9 – 14.8 | 986 Dawnsteel Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Redwood Bow | 4.633 | 4.557 – 5.01 | 3.809 – 6.086 | 231.7 | 77% / 17% | 3,061 | 3.5 | 2.7 – 4.5 | 917 Dawnsteel Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Redwood Bow | 4.123 | 4.033 – 4.511 | 3.349 – 5.799 | 265 | 77% / 17% | 3,616 | 4.1 | 3.2 – 5.4 | 876 Dawnsteel Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Redwood Bow | 3.05 | 3.006 – 3.311 | 2.509 – 4.242 | 228.8 | 59% / 27% | 7,681 | 8.7 | 6.8 – 11.4 | 920 Dawnsteel Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Redwood Bow | 4.096 | 4.025 – 4.352 | 3.422 – 5.104 | 160.3 | 65% / 33% | 18,105 | 20.5 | 16 – 26.6 | 1,004 Dawnsteel Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Redwood Bow | 3.971 | 3.911 – 4.222 | 3.31 – 4.923 | 148.9 | 62% / 32% | 12,742 | 14.4 | 11.4 – 18.7 | 1,018 Dawnsteel Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Redwood Bow | 3.865 | 3.792 – 4.2 | 3.158 – 5.54 | 248.4 | 73% / 21% | 5,504 | 6.2 | 4.8 – 8.2 | 896 Dawnsteel Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Redwood Bow | 4.136 | 4.063 – 4.39 | 3.444 – 5.015 | 148.9 | 69% / 22% | 8,310 | 9.4 | 7.4 – 12.2 | 1,018 Dawnsteel Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Accurate | Redwood Bow | 2.073 | 2.304 – 4.163 | 1.861 – 5.524 | 74.6 | 76% / 34% | 8,506 | 9.6 | 7.1 – 12.2 | 1,109 Dawnsteel Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Redwood Bow | 3.812 | 3.761 – 4.047 | 3.167 – 4.608 | 127.1 | 62% / 26% | 19,013 | 21.5 | 17 – 27.8 | 1,045 Dawnsteel Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Redwood Bow | 3.253 | 3.212 – 3.453 | 2.708 – 3.96 | 127.3 | 54% / 24% | 11,823 | 13.4 | 10.6 – 17.3 | 1,044 Dawnsteel Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Redwood Bow | 5.032 | 4.934 – 5.296 | 4.184 – 6.007 | 151 | 84% / 23% | 12,523 | 14.2 | 11.2 – 18.4 | 1,015 Dawnsteel Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Redwood Bow | 1.768 | 1.868 – 2.114 | 1.544 – 5.468 | 53 | 69% / 25% | 9,940 | 11.2 | 8.4 – 14.6 | 1,135 Dawnsteel Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Redwood Bow | 3.824 | 3.774 – 4.037 | 3.174 – 4.608 | 107.5 | 55% / 38% | 24,644 | 27.9 | 22 – 36 | 1,068 Dawnsteel Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.819 | 2.787 – 2.988 | 2.349 – 3.462 | 120.8 | 65% / 28% | 19,122 | 21.6 | 17.1 – 27.9 | 877 Dragon Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Redwood Bow | 4.749 | 4.669 – 5.046 | 3.97 – 5.838 | 158.3 | 68% / 25% | 8,755 | 9.9 | 7.8 – 12.9 | 1,006 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Redwood Bow | 3.565 | 3.528 – 3.782 | 2.973 – 4.378 | 123.4 | 54% / 38% | 16,654 | 18.8 | 14.9 – 24.4 | 1,049 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Redwood Bow | 3.908 | 3.852 – 4.129 | 3.245 – 4.712 | 109.9 | 63% / 27% | 12,832 | 14.5 | 11.4 – 18.7 | 1,066 Dawnsteel Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Redwood Bow | 3.471 | 3.432 – 3.662 | 2.88 – 4.227 | 104.1 | 51% / 39% | 19,728 | 22.3 | 17.6 – 28.8 | 1,073 Dawnsteel Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Redwood Bow | 4.668 | 4.603 – 4.951 | 3.878 – 5.632 | 127.3 | 63% / 31% | 21,852 | 24.7 | 19.5 – 32 | 1,044 Dawnsteel Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.799 | 2.763 – 2.916 | 2.297 – 3.25 | 43.9 | 57% / 54% | 34,322 | 38.8 | 31.2 – 50.8 | 955 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Redwood Bow | 3.524 | 3.489 – 3.689 | 2.936 – 4.107 | 59.8 | 46% / 52% | 36,817 | 41.6 | 33.5 – 54 | 1,127 Dawnsteel Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.867 | 2.831 – 3.05 | 2.382 – 3.539 | 131.7 | 67% / 28% | 18,411 | 20.8 | 16.5 – 26.9 | 866 Dragon Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Redwood Bow | 3.973 | 3.897 – 4.162 | 3.282 – 4.71 | 99.3 | 55% / 46% | 34,222 | 38.7 | 30.7 – 49.9 | 1,078 Dawnsteel Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Redwood Bow | 1.395 | 1.476 – 1.679 | 1.219 – 3.75 | 50.2 | 5% / 42% | 34,528 | 39 | 29.8 – 50.9 | 1,139 Dawnsteel Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Redwood Bow | 4.635 | 4.574 – 4.904 | 3.849 – 5.596 | 119.2 | 61% / 31% | 12,718 | 14.4 | 11.4 – 18.6 | 1,054 Dawnsteel Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.277 | 1.426 – 3.047 | 1.153 – 3.964 | 45.6 | 78% / 28% | 12,552 | 14.2 | 10.6 – 18.1 | 954 Dragon Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Redwood Bow | 3.715 | 3.658 – 3.896 | 3.063 – 4.417 | 88 | 52% / 43% | 20,899 | 23.6 | 18.8 – 30.6 | 1,092 Dawnsteel Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.11 | 3.058 – 3.281 | 2.579 – 3.735 | 105.2 | 68% / 28% | 19,811 | 22.4 | 17.7 – 28.9 | 893 Dragon Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Redwood Bow | 1.075 | 1.135 – 1.265 | 0.934 – 2.82 | 34.5 | 4% / 3% | 29,591 | 33.5 | 26.1 – 43.7 | 1,158 Dawnsteel Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.862 | 2.818 – 3.009 | 2.36 – 3.413 | 87.6 | 55% / 54% | 42,111 | 47.6 | 37.8 – 61.7 | 911 Dragon Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Redwood Bow | 1.52 | 1.597 – 1.759 | 1.317 – 3.846 | 37 | 54% / 34% | 23,760 | 26.9 | 20.9 – 35.1 | 1,155 Dawnsteel Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.828 | 2.793 – 2.989 | 2.344 – 3.422 | 101 | 62% / 32% | 21,459 | 24.3 | 19.2 – 31.3 | 897 Dragon Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Redwood Bow | 1.435 | 1.511 – 1.668 | 1.243 – 3.635 | 39.1 | 52% / 35% | 39,694 | 44.9 | 34.9 – 58.7 | 1,152 Dawnsteel Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Redwood Bow | 3.862 | 3.816 – 4.017 | 3.171 – 4.475 | 53.5 | 56% / 4% | 31,362 | 35.5 | 28.5 – 46.2 | 1,135 Dawnsteel Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Redwood Bow | 3.419 | 3.372 – 3.582 | 2.834 – 4.007 | 68.4 | 46% / 49% | 42,078 | 47.6 | 38.2 – 61.9 | 1,116 Dawnsteel Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.8 | 1.784 – 1.915 | 1.493 – 2.238 | 82.7 | 37% / 51% | 55,760 | 63 | 50.2 – 82 | 916 Dragon Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Redwood Bow | 3.354 | 3.314 – 3.51 | 2.784 – 3.932 | 65.6 | 5% / 38% | 29,982 | 33.9 | 27.2 – 44 | 1,120 Dawnsteel Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.911 | 0.908 – 0.965 | 0.755 – 1.092 | 29.3 | 19% / 33% | 35,952 | 40.6 | 32.7 – 53.2 | 970 Dragon Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Redwood Bow | 1.635 | 1.726 – 1.927 | 1.427 – 4.744 | 42 | 57% / 37% | 32,112 | 36.3 | 27.8 – 47.3 | 1,149 Dawnsteel Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Redwood Bow | 3.415 | 3.359 – 3.64 | 2.851 – 4.278 | 153.7 | 5% / 43% | 38,892 | 44 | 34.6 – 57.1 | 1,012 Dawnsteel Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.607 | 1.765 – 3.649 | 1.44 – 4.709 | 43 | 77% / 37% | 19,871 | 22.5 | 17.1 – 28.9 | 956 Dragon Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.714 | 2.679 – 2.848 | 2.25 – 3.2 | 74.2 | 57% / 36% | 36,808 | 41.6 | 33.3 – 54.3 | 924 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Redwood Bow | 2.567 | 2.539 – 2.686 | 2.114 – 2.989 | 31.2 | 33% / 63% | 69,177 | 78.2 | 62.9 – 102.5 | 1,162 Dawnsteel Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Redwood Bow | 4.305 | 4.252 – 4.514 | 3.566 – 5.079 | 76 | 55% / 41% | 24,014 | 27.1 | 21.7 – 35.4 | 1,107 Dawnsteel Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Redwood Bow | 2.185 | 2.165 – 2.3 | 1.81 – 2.563 | 41 | 29% / 54% | 62,343 | 70.5 | 56.6 – 92.3 | 1,150 Dawnsteel Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.968 | 1.021 – 1.134 | 0.841 – 2.986 | 31.9 | 6% / 37% | 39,668 | 44.9 | 34.7 – 58.5 | 968 Dragon Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Redwood Bow | 2.693 | 2.664 – 2.819 | 2.227 – 3.142 | 42.5 | 36% / 62% | 64,772 | 73.2 | 58.8 – 95.8 | 1,148 Dawnsteel Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.705 | 0.785 – 2.768 | 0.631 – 3.582 | 17.4 | 68% / 42% | 55,732 | 63 | 48.5 – 81.2 | 982 Dragon Bone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Redwood Bow | 4.303 | 4.248 – 4.484 | 3.532 – 4.992 | 48.4 | 53% / 41% | 39,009 | 44.1 | 35.4 – 57.6 | 1,141 Dawnsteel Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Redwood Bow | 3.189 | 3.148 – 3.32 | 2.618 – 3.7 | 47.1 | 47% / 5% | 43,856 | 49.6 | 39.8 – 64.9 | 1,142 Dawnsteel Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 1.171 | 1.3 – 2.963 | 1.049 – 3.848 | 27.4 | 65% / 62% | 54,056 | 61.1 | 47 – 78.4 | 972 Dragon Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.175 | 1.294 – 2.713 | 1.053 – 3.504 | 30.2 | 67% / 41% | 46,514 | 52.6 | 40.6 – 67.7 | 969 Dragon Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.114 | 2.367 – 3.497 | 1.911 – 4.517 | 43.1 | 72% / 51% | 54,800 | 62 | 48.4 – 79.8 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.192 | 1.238 – 1.377 | 1.032 – 2.851 | 25.1 | 55% / 43% | 58,121 | 65.7 | 52.4 – 85.9 | 974 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Redwood Bow | 1.786 | 1.855 – 2.068 | 1.546 – 4.203 | 26.4 | 49% / 47% | 52,879 | 59.8 | 47.7 – 78.1 | 1,168 Dawnsteel Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.105 | 1.15 – 1.282 | 0.955 – 2.798 | 23.3 | 49% / 61% | 66,557 | 75.2 | 60 – 98.2 | 976 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Redwood Bow | 3.809 | 3.771 – 3.985 | 3.17 – 4.474 | 57.1 | 48% / 47% | 47,894 | 54.1 | 43.5 – 70.4 | 1,130 Dawnsteel Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Redwood Bow | 1.855 | 1.824 – 1.932 | 1.515 – 2.151 | 15.2 | 31% / 59% | 65,731 | 74.3 | 60.1 – 97.6 | 1,181 Dawnsteel Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Redwood Bow | 2.104 | 2.083 – 2.197 | 1.735 – 2.454 | 27.9 | 31% / 53% | 83,309 | 94.2 | 75.8 – 123.2 | 1,166 Dawnsteel Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Redwood Bow | 1.671 | 1.738 – 1.924 | 1.445 – 4.028 | 23.5 | 46% / 48% | 56,660 | 64.1 | 51.1 – 83.7 | 1,171 Dawnsteel Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.26 | 2.233 – 2.361 | 1.869 – 2.627 | 48.4 | 46% / 45% | 61,677 | 69.7 | 56 – 91.1 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Redwood Bow | 1.909 | 1.883 – 1.991 | 1.565 – 2.225 | 20.2 | 25% / 7% | 99,584 | 112.6 | 91.1 – 147.6 | 1,175 Dawnsteel Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.94 | 1.923 – 2.033 | 1.599 – 2.268 | 35.6 | 36% / 68% | 97,283 | 110 | 88.3 – 144.3 | 964 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.547 | 0.604 – 2.482 | 0.488 – 3.223 | 10.2 | 55% / 7% | 98,666 | 111.5 | 87.2 – 143.4 | 990 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.915 | 1.9 – 2.014 | 1.584 – 2.242 | 33.3 | 36% / 69% | 93,901 | 106.2 | 85.3 – 139.3 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Redwood Bow | 2.146 | 2.125 – 2.249 | 1.771 – 2.505 | 26.5 | 29% / 67% | 98,372 | 111.2 | 89.5 – 145.4 | 1,168 Dawnsteel Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.582 | 1.567 – 1.659 | 1.306 – 1.846 | 25.8 | 33% / 54% | 77,875 | 88 | 70.9 – 115.1 | 974 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.485 | 3.437 – 3.627 | 2.862 – 4.037 | 56 | 6% / 54% | 54,509 | 61.6 | 49.5 – 80.2 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.552 | 1.533 – 1.622 | 1.279 – 1.812 | 23.2 | 32% / 55% | 97,974 | 110.8 | 89.3 – 145 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.04 | 1.024 – 1.085 | 0.848 – 1.21 | 11 | 22% / 51% | 84,066 | 95 | 76.8 – 124.5 | 989 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.175 | 0.194 – 1.987 | 0.155 – 2.606 | 2.9 | 5% / 59% | 85,622 | 96.8 | 76.3 – 125 | 997 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.153 | 2.126 – 2.236 | 1.766 – 2.504 | 33.4 | 44% / 5% | 74,914 | 84.7 | 68.1 – 111.2 | 966 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.296 | 3.265 – 3.462 | 2.732 – 3.846 | 48.1 | 59% / 55% | 62,136 | 70.2 | 56.4 – 91.8 | 951 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Redwood Bow | 2.673 | 2.635 – 2.776 | 2.181 – 3.101 | 25.9 | 4% / 57% | 91,307 | 103.2 | 83.1 – 135 | 1,168 Dawnsteel Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.278 | 3.242 – 3.417 | 2.692 – 3.805 | 43 | 58% / 56% | 64,643 | 73.1 | 58.7 – 95.7 | 956 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.643 | 1.627 – 1.722 | 1.357 – 1.919 | 23.2 | 34% / 57% | 116,266 | 131.4 | 106 – 172.1 | 976 Dragon Bone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.149 | 3.109 – 3.274 | 2.585 – 3.665 | 32.4 | 57% / 57% | 68,006 | 76.9 | 61.8 – 100.8 | 967 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 1.269 | 0 – 1.665 | 0 | 36% / 67% | 86,765 | 98.1 | 78.8 – 128 | 1,000 Dragon Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Redwood Bow | 2.43 | 2.396 – 2.529 | 1.984 – 2.821 | 22.1 | 3% / 64% | 90,017 | 101.8 | 82.2 – 133.3 | 1,173 Dawnsteel Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.297 | 2.251 – 2.378 | 1.87 – 2.663 | 7.9 | 45% / 68% | 84,187 | 95.2 | 76.8 – 124.4 | 992 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Redwood Bow | 1.399 | 1.378 – 1.458 | 1.14 – 1.623 | 9.7 | 2% / 75% | 130,744 | 147.8 | 119.4 – 193.4 | 1,188 Dawnsteel Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Redwood Bow | 2.894 | 2.861 – 3.028 | 2.382 – 3.368 | 32.6 | 4% / 73% | 127,778 | 144.5 | 116.1 – 189.5 | 1,160 Dawnsteel Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Redwood Bow | 1.151 | 1.197 – 1.326 | 0.99 – 2.422 | 11.1 | 28% / 65% | 103,706 | 117.2 | 94.8 – 153.1 | 1,186 Dawnsteel Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.267 | 3.228 – 3.405 | 2.691 – 3.795 | 36.5 | 6% / 64% | 134,655 | 152.2 | 122.2 – 199.7 | 963 Dragon Bone Bolts | 0.02 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 1.245 | 0 – 1.632 | — | 34% / 65% |  |  | 127.6 – 211.3 | 0 Dragon Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Redwood Bow | 1.3 | 1.353 – 1.494 | 1.118 – 2.766 | 13 | 33% / 63% | 91,769 | 103.8 | 83.8 – 135.5 | 1,184 Dawnsteel Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.48 | 1.641 – 2.327 | 1.325 – 3.026 | 21.4 | 53% / 72% | 113,244 | 128 | 102.6 – 166.7 | 978 Dragon Bone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Redwood Bow | 1.7 | 1.676 – 1.772 | 1.389 – 1.974 | 17.4 | 26% / 61% | 101,578 | 114.8 | 92.9 – 150.7 | 1,179 Dawnsteel Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Redwood Bow | 1.977 | 1.948 – 2.061 | 1.612 – 2.298 | 11.9 | 27% / 67% | 124,326 | 140.6 | 113.6 – 184.2 | 1,186 Dawnsteel Arrows | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.25 | 1.231 – 1.302 | 1.019 – 1.45 | 10.7 | 25% / 76% | 140,434 | 158.8 | 128.3 – 207.8 | 989 Dragon Bone Bolts | 0.83 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.327 | 1.305 – 1.38 | 1.082 – 1.537 | 11.4 | 29% / 83% | 192,288 | 217.4 | 175.7 – 283.9 | 988 Dragon Bone Bolts | 5.25 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Accurate | Redwood Bow | 0.926 | 1.022 – 2.281 | 0.825 – 3.003 | 9.1 | 38% / 72% | 143,906 | 162.7 | 131.3 – 211.9 | 1,189 Dawnsteel Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Redwood Bow | 1.282 | 1.328 – 1.465 | 1.104 – 2.166 | 7.7 | 26% / 68% | 37,636 | 42.5 | 34.3 – 55.6 | 1,191 Dawnsteel Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 3.108 | 3.068 – 3.227 | 2.549 – 3.606 | 32 | 63% / 77% | 170,563 | 192.8 | 155 – 252.9 | 967 Dragon Bone Bolts | 0.09 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Redwood Bow | 1.588 | 1.56 – 1.651 | 1.295 – 1.839 | 11.9 | 25% / 63% | 159,156 | 179.9 | 145.4 – 235.8 | 1,185 Dawnsteel Arrows | 7.78 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.02 | 0.022 – 1.463 | 0.018 – 1.934 | 0.2 | 39% / 66% | 124,278 | 140.5 | 113 – 182.6 | 1,000 Dragon Bone Bolts | 4.92 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Redwood Bow | 1.657 | 1.63 – 1.722 | 1.351 – 1.92 | 10.7 | 27% / 67% | 150,273 | 169.9 | 137.3 – 222.4 | 1,187 Dawnsteel Arrows | 12 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.272 | 0.301 – 1.097 | 0.243 – 1.424 | 1 | 37% / 69% | 158,139 | 178.8 | 143.8 – 233.5 | 999 Dragon Bone Bolts | 7.77 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Redwood Bow | 1.109 | 1.138 – 1.236 | 0.955 – 1.607 | 3.6 | 22% / 73% | 147,105 | 166.3 | 134 – 217.4 | 1,196 Dawnsteel Arrows | 2.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.304 | 1.361 – 1.501 | 1.124 – 2.928 | 17.5 | 5% / 64% | 118,192 | 133.6 | 107.2 – 174.6 | 982 Dragon Bone Bolts | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Redwood Bow | 2.683 | 2.64 – 2.794 | 2.193 – 3.113 | 17.2 | 36% / 69% | 164,040 | 185.5 | 150 – 243.4 | 1,179 Dawnsteel Arrows | 4.26 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Redwood Bow | 1.07 | 1.054 – 1.115 | 0.871 – 1.242 | 6.5 | 16% / 79% | 170,144 | 192.4 | 155.2 – 251.6 | 1,192 Dawnsteel Arrows | 9.69 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Dawnsteel 2H Crossbow | 3.006 | 2.961 – 3.123 | 2.453 – 3.483 | 25.3 | 63% / 77% | 196,293 | 221.9 | 178.7 – 290.3 | 974 Dragon Bone Bolts | 7.22 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Redwood Bow | 1.053 | 1.037 – 1.096 | 0.857 – 1.222 | 6.4 | 17% / 68% | 150,393 | 170 | 137.2 – 222.4 | 1,192 Dawnsteel Arrows | 0.32 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Dawnsteel 2H Crossbow | 2.103 | 2.071 – 2.193 | 1.719 – 2.443 | 17.4 | 4% / 69% | 139,433 | 157.6 | 127.5 – 206.9 | 982 Dragon Bone Bolts | 4.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Redwood Bow | 1.456 | 1.428 – 1.512 | 1.185 – 1.688 | 7.9 | 25% / 69% | 161,188 | 182.2 | 147.1 – 238.2 | 1,190 Dawnsteel Arrows | 18.09 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.915 | 0.898 – 0.951 | 0.744 – 1.06 | 6.9 | 21% / 67% | 166,942 | 188.7 | 152.3 – 246.8 | 993 Dragon Bone Bolts | 12.87 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Redwood Bow | 0.962 | 0.945 – 1.001 | 0.782 – 1.116 | 4.9 | 15% / 8% | 178,466 | 201.8 | 162.8 – 264 | 1,194 Dawnsteel Arrows | 13.48 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.87 | 0.854 – 0.905 | 0.708 – 1.009 | 5.7 | 21% / 68% | 172,424 | 194.9 | 157.3 – 255 | 994 Dragon Bone Bolts | 21.67 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.076 | 1.06 – 1.121 | 0.876 – 1.248 | 8.8 | 25% / 64% | 171,666 | 194.1 | 156.7 – 253.8 | 991 Dragon Bone Bolts | 24.8 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.971 | 0.952 – 1.009 | 0.79 – 1.126 | 6.4 | 21% / 79% | 189,064 | 213.8 | 172.5 – 279.5 | 994 Dragon Bone Bolts | 14.56 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.91 | 1.874 – 1.986 | 1.558 – 2.213 | 12.6 | 38% / 71% | 159,634 | 180.5 | 145.9 – 236.6 | 987 Dragon Bone Bolts | 7.74 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Redwood Bow | 1.126 | 1.106 – 1.171 | 0.916 – 1.306 | 6.3 | 17% / 75% | 175,532 | 198.4 | 160.2 – 259.6 | 1,192 Dawnsteel Arrows | 19.35 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Redwood Bow | 0.793 | 0.776 – 0.821 | 0.644 – 0.92 | 1.1 | 13% / 83% | 180,528 | 204.1 | 164.5 – 266.4 | 1,199 Dawnsteel Arrows | 14.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Redwood Bow | 1.82 | 1.791 – 1.892 | 1.483 – 2.111 | 9.8 | 26% / 69% | 157,270 | 177.8 | 143.6 – 232.6 | 1,188 Dawnsteel Arrows | 11.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.026 | 1.008 – 1.065 | 0.835 – 1.189 | 7.8 | 24% / 65% | 181,756 | 205.5 | 165.9 – 268.6 | 992 Dragon Bone Bolts | 34.25 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.583 | 1.553 – 1.645 | 1.287 – 1.837 | 5.5 | 33% / 75% | 150,036 | 169.6 | 136.9 – 221.9 | 994 Dragon Bone Bolts | 2.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.188 | 1.165 – 1.233 | 0.968 – 1.377 | 8.7 | 28% / 65% | 183,131 | 207 | 167.2 – 270.7 | 991 Dragon Bone Bolts | 36.43 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.929 | 0.914 – 0.969 | 0.756 – 1.078 | 8.1 | 19% / 8% | 248,621 | 281.1 | 226.9 – 367.4 | 992 Dragon Bone Bolts | 55.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 0.797 | 0 – 1.046 | — | 24% / 75% |  |  | 141.7 – 235.5 | 0 Dragon Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.032 | 0.035 – 0.653 | 0.028 – 0.857 | 0.2 | 18% / 71% | 168,074 | 190 | 152.8 – 248.2 | 1,000 Dragon Bone Bolts | 15.68 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Redwood Bow | 0.86 | 0.842 – 0.891 | 0.698 – 0.998 | 1.8 | 13% / 81% | 171,132 | 193.5 | 156 – 252.7 | 1,198 Dawnsteel Arrows | 10.46 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Redwood Bow | 1.514 | 1.49 – 1.573 | 1.233 – 1.757 | 8.7 | 21% / 73% | 125,055 | 141.4 | 114.2 – 184.8 | 1,189 Dawnsteel Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Redwood Bow | 0.938 | 0.922 – 0.976 | 0.763 – 1.089 | 5.7 | 16% / 71% | 194,457 | 219.8 | 177.4 – 287.6 | 1,193 Dawnsteel Arrows | 16.84 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Redwood Bow | 0.917 | 0.904 – 0.957 | 0.746 – 1.068 | 5.9 | 14% / 81% | 192,162 | 217.2 | 175.3 – 284.2 | 1,193 Dawnsteel Arrows | 9.88 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Redwood Bow | 0.884 | 0.868 – 0.92 | 0.719 – 1.026 | 5.1 | 13% / 79% | 221,498 | 250.4 | 202 – 327.6 | 1,194 Dawnsteel Arrows | 50.4 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Redwood Bow | 1.283 | 1.262 – 1.333 | 1.044 – 1.488 | 7.6 | 22% / 72% | 175,301 | 198.2 | 160 – 259.1 | 1,191 Dawnsteel Arrows | 46.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.835 | 0.823 – 0.871 | 0.68 – 0.969 | 7.4 | 19% / 69% | 169,301 | 191.4 | 154.5 – 250.3 | 992 Dragon Bone Bolts | 11.26 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.353 | 0.391 – 1.522 | 0.314 – 2.012 | 3.6 | 38% / 79% | 169,021 | 191.1 | 153.9 – 249 | 996 Dragon Bone Bolts | 20.83 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.408 | 0.452 – 1.926 | 0.363 – 2.536 | 4.1 | 44% / 69% | 139,521 | 157.7 | 127 – 205.5 | 996 Dragon Bone Bolts | 10.17 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Redwood Bow | 1.456 | 1.43 – 1.511 | 1.185 – 1.687 | 8.2 | 2% / 73% | 193,215 | 218.4 | 176.4 – 285.6 | 1,190 Dawnsteel Arrows | 31.42 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Redwood Bow | 1.216 | 1.192 – 1.261 | 0.988 – 1.411 | 4.3 | 22% / 72% | 159,225 | 180 | 145.2 – 235.5 | 1,195 Dawnsteel Arrows | 15.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.034 | 0.037 – 1.325 | 0.03 – 1.754 | 0.3 | 37% / 69% | 157,615 | 178.2 | 143.2 – 232.4 | 1,000 Dragon Bone Bolts | 30.01 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.103 | 0.114 – 1.582 | 0.092 – 2.092 | 1 | 4% / 78% | 169,628 | 191.8 | 154.2 – 249.4 | 999 Dragon Bone Bolts | 22.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Dawnsteel 2H Crossbow | 0.183 | 0.202 – 1.832 | 0.162 – 2.42 | 1.6 | 43% / 7% | 114,692 | 129.7 | 104.3 – 168.7 | 998 Dragon Bone Bolts | 0.06 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Dawnsteel 2H Crossbow | 0.777 | 0.763 – 0.809 | 0.631 – 0.901 | 4 | 19% / 7% | 199,499 | 225.5 | 181.9 – 295 | 996 Dragon Bone Bolts | 40.36 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.704 | 1.676 – 1.771 | 1.389 – 1.974 | 10.4 | 34% / 73% | 183,247 | 207.2 | 167.4 – 271.2 | 989 Dragon Bone Bolts | 15.66 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Redwood Bow | 0.827 | 0.811 – 0.86 | 0.672 – 0.959 | 3.5 | 13% / 8% | 170,920 | 193.2 | 155.8 – 252.6 | 1,196 Dawnsteel Arrows | 2.22 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Dawnsteel 2H Crossbow | 1.682 | 1.653 – 1.746 | 1.369 – 1.949 | 8.3 | 34% / 73% | 161,188 | 182.2 | 147.1 – 238.2 | 992 Dragon Bone Bolts | 14.7 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Redwood Bow | 1.154 | 1.128 – 1.192 | 0.936 – 1.335 | 0.6 | 18% / 78% | 104,049 | 117.6 | 94.8 – 153.7 | 1,199 Dawnsteel Arrows | 1.39 | Kraken's Domain (dungeon) |

### Mốc 80

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Raptor Bow | 1.087 | 1.046 – 1.265 | 0.809 – 4.621 | 489.3 | 93% / 2% | 23 | 0 | 0 – 0 | 602 Dragon Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Raptor Bow | 1.088 | 1.049 – 1.266 | 0.809 – 5.122 | 489.6 | 92% / 2% | 19 | 0 | 0 – 0 | 601 Dragon Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Raptor Bow | 1.089 | 1.05 – 1.268 | 0.81 – 5.616 | 490.3 | 93% / 2% | 9 | 0 | 0 – 0 | 600 Dragon Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Raptor Bow | 2.013 | 1.931 – 2.309 | 1.523 – 4.865 | 452.9 | 92% / 3% | 77 | 0.1 | 0.1 – 0.1 | 646 Dragon Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Raptor Bow | 2.034 | 1.951 – 2.339 | 1.537 – 5.363 | 457.7 | 92% / 3% | 40 | 0.1 | 0 – 0.1 | 640 Dragon Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Raptor Bow | 2.427 | 2.323 – 2.765 | 1.841 – 4.981 | 436.8 | 92% / 4% | 96 | 0.1 | 0.1 – 0.1 | 666 Dragon Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Raptor Bow | 2.924 | 2.798 – 3.333 | 2.22 – 6.006 | 438.5 | 91% / 4% | 52 | 0.1 | 0 – 0.1 | 664 Dragon Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Raptor Bow | 2.321 | 2.233 – 2.642 | 1.78 – 4.848 | 417.9 | 87% / 6% | 296 | 0.3 | 0.2 – 0.5 | 689 Dragon Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Raptor Bow | 3.113 | 3.005 – 3.516 | 2.415 – 5.176 | 400.3 | 9% / 6% | 192 | 0.2 | 0.2 – 0.3 | 710 Dragon Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Raptor Bow | 2.824 | 2.72 – 3.213 | 2.157 – 5.335 | 423.6 | 87% / 8% | 369 | 0.4 | 0.3 – 0.6 | 682 Dragon Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Raptor Bow | 4.67 | 4.556 – 5.043 | 3.797 – 6.001 | 262.7 | 88% / 9% | 544 | 0.6 | 0.5 – 0.8 | 879 Dragon Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Raptor Bow | 3.321 | 3.232 – 3.753 | 2.587 – 5.248 | 373.6 | 85% / 7% | 394 | 0.5 | 0.3 – 0.6 | 743 Dragon Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Raptor Bow | 3.231 | 3.107 – 3.673 | 2.481 – 5.961 | 415.4 | 87% / 7% | 207 | 0.2 | 0.2 – 0.3 | 692 Dragon Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Raptor Bow | 4.769 | 4.628 – 5.287 | 3.84 – 6.838 | 330.1 | 86% / 9% | 590 | 0.7 | 0.5 – 0.9 | 796 Dragon Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Raptor Bow | 3.864 | 3.742 – 4.312 | 3.068 – 5.713 | 347.7 | 8% / 16% | 2,601 | 2.9 | 2.2 – 4 | 775 Dragon Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Raptor Bow | 4.228 | 4.131 – 4.635 | 3.429 – 5.987 | 271.8 | 75% / 14% | 4,020 | 4.5 | 3.5 – 6 | 868 Dragon Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Raptor Bow | 4.569 | 4.463 – 4.982 | 3.702 – 6.219 | 274.1 | 86% / 11% | 1,474 | 1.7 | 1.3 – 2.2 | 865 Dragon Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Raptor Bow | 3.72 | 3.604 – 4.127 | 2.988 – 5.253 | 334.8 | 81% / 13% | 2,879 | 3.2 | 2.5 – 4.5 | 790 Dragon Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Raptor Bow | 5.894 | 5.792 – 6.26 | 4.915 – 7.227 | 176.8 | 81% / 14% | 1,999 | 2.3 | 1.8 – 3 | 984 Dragon Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Raptor Bow | 4.292 | 4.229 – 4.623 | 3.56 – 5.689 | 203.3 | 65% / 19% | 7,195 | 8.1 | 6.4 – 10.6 | 951 Dragon Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Raptor Bow | 5.202 | 5.091 – 5.674 | 4.235 – 7.072 | 260.1 | 8% / 13% | 2,109 | 2.4 | 1.9 – 3.1 | 882 Dragon Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Raptor Bow | 4.694 | 4.593 – 5.19 | 3.805 – 6.631 | 301.8 | 8% / 13% | 2,456 | 2.8 | 2.1 – 3.7 | 831 Dragon Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Raptor Bow | 3.657 | 3.572 – 4.016 | 2.963 – 5.117 | 274.3 | 65% / 21% | 5,398 | 6.1 | 4.8 – 8.1 | 864 Dragon Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Raptor Bow | 4.897 | 4.801 – 5.251 | 4.076 – 6.157 | 191.6 | 7% / 27% | 13,128 | 14.8 | 11.7 – 19.4 | 966 Dragon Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Raptor Bow | 4.799 | 4.713 – 5.134 | 3.995 – 6.018 | 180 | 67% / 26% | 9,218 | 10.4 | 8.2 – 13.6 | 980 Dragon Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Raptor Bow | 4.566 | 4.476 – 5.055 | 3.681 – 6.404 | 293.5 | 77% / 17% | 3,764 | 4.3 | 3.3 – 5.7 | 841 Dragon Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Raptor Bow | 4.866 | 4.784 – 5.164 | 4.063 – 5.979 | 175.2 | 73% / 18% | 6,308 | 7.1 | 5.6 – 9.3 | 986 Dragon Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Accurate | Raptor Bow | 2.777 | 3.143 – 4.77 | 2.516 – 6.37 | 100 | 79% / 28% | 6,302 | 7.1 | 5.2 – 9.1 | 1,078 Dragon Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Raptor Bow | 4.574 | 4.497 – 4.853 | 3.816 – 5.612 | 152.5 | 67% / 21% | 14,467 | 16.4 | 12.9 – 21.2 | 1,014 Dragon Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Raptor Bow | 3.993 | 3.926 – 4.243 | 3.336 – 4.996 | 156.2 | 6% / 19% | 8,829 | 10 | 7.8 – 13 | 1,009 Dragon Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Raptor Bow | 5.757 | 5.651 – 6.097 | 4.813 – 6.922 | 172.7 | 86% / 19% | 9,426 | 10.7 | 8.3 – 14 | 989 Dragon Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Raptor Bow | 1.947 | 2.058 – 2.349 | 1.697 – 6.502 | 58.4 | 73% / 2% | 7,263 | 8.2 | 6.1 – 10.6 | 1,128 Dragon Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Raptor Bow | 4.773 | 4.71 – 5.07 | 3.966 – 5.803 | 134.2 | 61% / 31% | 18,086 | 20.4 | 16.2 – 26.5 | 1,036 Dragon Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Raptor Bow | 3.623 | 3.58 – 3.827 | 3.008 – 4.367 | 108.7 | 49% / 22% | 14,913 | 16.9 | 13.3 – 21.8 | 1,067 Dragon Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Raptor Bow | 5.657 | 5.545 – 6.039 | 4.704 – 7.013 | 188.6 | 72% / 2% | 6,203 | 7 | 5.5 – 9.2 | 969 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Raptor Bow | 4.516 | 4.44 – 4.797 | 3.773 – 5.547 | 156.3 | 6% / 3% | 12,183 | 13.8 | 10.8 – 17.9 | 1,009 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Raptor Bow | 4.738 | 4.678 – 5.032 | 3.937 – 5.762 | 133.3 | 68% / 22% | 9,818 | 11.1 | 8.8 – 14.4 | 1,037 Dragon Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Raptor Bow | 4.512 | 4.448 – 4.794 | 3.746 – 5.484 | 135.3 | 58% / 32% | 14,388 | 16.3 | 12.9 – 21.1 | 1,034 Dragon Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Raptor Bow | 5.635 | 5.533 – 5.981 | 4.703 – 6.853 | 153.7 | 68% / 25% | 15,604 | 17.6 | 13.9 – 22.9 | 1,012 Dragon Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | Dragon 2H Crossbow | 3.71 | 3.672 – 3.881 | 3.089 – 4.321 | 58.2 | 65% / 44% | 26,060 | 29.5 | 23.7 – 38.3 | 941 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Raptor Bow | 4.623 | 4.556 – 4.844 | 3.826 – 5.444 | 78.5 | 54% / 43% | 27,796 | 31.4 | 25.1 – 41 | 1,104 Dragon Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Raptor Bow | 3.71 | 3.666 – 3.931 | 3.09 – 4.564 | 119.2 | 53% / 23% | 14,389 | 16.3 | 12.9 – 21 | 1,054 Dragon Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Raptor Bow | 4.928 | 4.857 – 5.212 | 4.093 – 5.951 | 123.2 | 61% / 38% | 25,394 | 28.7 | 22.7 – 37.1 | 1,049 Dragon Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Raptor Bow | 1.66 | 1.756 – 2.019 | 1.446 – 4.741 | 59.8 | 58% / 34% | 25,868 | 29.2 | 22 – 38 | 1,127 Dragon Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Raptor Bow | 5.621 | 5.532 – 5.97 | 4.678 – 6.825 | 144.6 | 67% / 25% | 9,109 | 10.3 | 8.2 – 13.4 | 1,023 Dragon Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Dragon 2H Crossbow | 1.833 | 2.06 – 3.555 | 1.654 – 4.712 | 65.5 | 82% / 22% | 9,522 | 10.8 | 8 – 13.8 | 933 Diamond Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Raptor Bow | 4.759 | 4.675 – 5.016 | 3.942 – 5.716 | 112.7 | 59% / 35% | 15,406 | 17.4 | 13.8 – 22.5 | 1,062 Dragon Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | Dragon 2H Crossbow | 3.798 | 3.749 – 4.03 | 3.155 – 4.596 | 128.5 | 74% / 23% | 14,948 | 16.9 | 13.4 – 21.9 | 869 Diamond Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Raptor Bow | 1.342 | 1.42 – 1.6 | 1.172 – 3.809 | 43.1 | 48% / 24% | 22,629 | 25.6 | 19.6 – 33.4 | 1,147 Dragon Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | Dragon 2H Crossbow | 3.703 | 3.657 – 3.916 | 3.074 – 4.466 | 113.3 | 63% / 45% | 31,721 | 35.9 | 28.3 – 46.3 | 884 Diamond Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Raptor Bow | 1.788 | 1.888 – 2.106 | 1.561 – 4.897 | 43.5 | 61% / 28% | 18,609 | 21 | 16.1 – 27.5 | 1,147 Dragon Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | Dragon 2H Crossbow | 3.55 | 3.506 – 3.769 | 2.949 – 4.323 | 126.8 | 69% / 25% | 16,077 | 18.2 | 14.4 – 23.5 | 871 Diamond Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Raptor Bow | 1.7 | 1.798 – 2.02 | 1.487 – 4.642 | 46.4 | 59% / 29% | 31,084 | 35.1 | 26.9 – 45.9 | 1,143 Dragon Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Raptor Bow | 4.898 | 4.832 – 5.114 | 4.06 – 5.701 | 67.8 | 62% / 33% | 24,243 | 27.4 | 22 – 35.6 | 1,117 Dragon Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Raptor Bow | 4.463 | 4.393 – 4.687 | 3.679 – 5.319 | 89.3 | 54% / 4% | 31,330 | 35.4 | 28.1 – 45.9 | 1,091 Dragon Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | Dragon 2H Crossbow | 2.57 | 2.547 – 2.737 | 2.139 – 3.215 | 118 | 46% / 41% | 40,937 | 46.3 | 36.6 – 59.8 | 880 Diamond Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Raptor Bow | 4.432 | 4.359 – 4.622 | 3.656 – 5.194 | 86.7 | 57% / 31% | 23,126 | 26.1 | 20.8 – 33.9 | 1,094 Dragon Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Dragon 2H Crossbow | 1.346 | 1.339 – 1.427 | 1.114 – 1.607 | 43.2 | 23% / 27% | 27,529 | 31.1 | 25 – 40.7 | 956 Diamond Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Raptor Bow | 1.889 | 1.996 – 2.239 | 1.651 – 5.861 | 48.6 | 63% / 29% | 23,774 | 26.9 | 20.3 – 35 | 1,141 Dragon Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Raptor Bow | 4.151 | 4.076 – 4.461 | 3.45 – 5.459 | 186.8 | 58% / 34% | 27,821 | 31.4 | 24.7 – 41 | 972 Dragon Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Dragon 2H Crossbow | 2.304 | 2.573 – 4.291 | 2.076 – 5.628 | 61.7 | 81% / 29% | 14,512 | 16.4 | 12.4 – 21 | 937 Diamond Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | Dragon 2H Crossbow | 3.429 | 3.381 – 3.622 | 2.836 – 4.152 | 93.8 | 65% / 29% | 27,857 | 31.5 | 25 – 40.6 | 904 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Raptor Bow | 3.542 | 3.503 – 3.701 | 2.909 – 4.117 | 43.1 | 4% / 56% | 57,108 | 64.6 | 51.8 – 84.5 | 1,147 Dragon Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Raptor Bow | 5.54 | 5.436 – 5.795 | 4.572 – 6.539 | 97.8 | 61% / 33% | 17,509 | 19.8 | 15.7 – 25.5 | 1,080 Dragon Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Raptor Bow | 2.974 | 2.945 – 3.125 | 2.474 – 3.502 | 55.8 | 34% / 44% | 47,741 | 54 | 43.4 – 70.3 | 1,132 Dragon Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | Dragon 2H Crossbow | 1.141 | 1.205 – 1.339 | 0.993 – 3.866 | 37.6 | 67% / 3% | 30,717 | 34.7 | 26.4 – 45.2 | 962 Diamond Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Raptor Bow | 3.671 | 3.635 – 3.84 | 3.057 – 4.303 | 58 | 43% / 54% | 52,946 | 59.9 | 48.1 – 77.8 | 1,129 Dragon Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Dragon 2H Crossbow | 1.269 | 1.396 – 3.451 | 1.137 – 4.44 | 31.4 | 73% / 34% | 42,752 | 48.3 | 37 – 62 | 968 Diamond Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Raptor Bow | 5.544 | 5.477 – 5.791 | 4.611 – 6.468 | 62.4 | 59% / 33% | 28,767 | 32.5 | 26.2 – 42.2 | 1,124 Dragon Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Raptor Bow | 4.219 | 4.176 – 4.413 | 3.509 – 4.922 | 62.2 | 54% / 41% | 34,095 | 38.5 | 31 – 50 | 1,124 Dragon Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Dragon 2H Crossbow | 1.829 | 2.031 – 3.686 | 1.651 – 4.774 | 42.7 | 71% / 55% | 44,512 | 50.3 | 38.6 – 64.8 | 956 Diamond Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Dragon 2H Crossbow | 1.786 | 1.974 – 3.396 | 1.601 – 4.366 | 45.9 | 73% / 33% | 35,441 | 40.1 | 30.8 – 51.6 | 953 Diamond Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | Dragon 2H Crossbow | 3.032 | 3.343 – 4.251 | 2.719 – 5.51 | 61.9 | 77% / 41% | 40,506 | 45.8 | 35.6 – 59 | 937 Diamond Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | Dragon 2H Crossbow | 1.452 | 1.523 – 1.683 | 1.26 – 3.778 | 30.6 | 63% / 35% | 45,037 | 50.9 | 40.2 – 66.5 | 969 Diamond Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Raptor Bow | 2.187 | 2.27 – 2.52 | 1.897 – 5.54 | 32.3 | 56% / 38% | 39,435 | 44.6 | 35.1 – 58.2 | 1,160 Dragon Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Raptor Bow | 1.399 | 1.458 – 1.615 | 1.208 – 3.428 | 20.6 | 37% / 53% | 55,018 | 62.2 | 49.8 – 81.2 | 1,175 Dragon Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Raptor Bow | 5.079 | 5.01 – 5.303 | 4.207 – 5.94 | 76.2 | 55% / 38% | 35,225 | 39.8 | 31.8 – 52 | 1,107 Dragon Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Raptor Bow | 2.587 | 2.55 – 2.696 | 2.113 – 3.003 | 21.2 | 37% / 51% | 54,582 | 61.7 | 49.9 – 80.9 | 1,174 Dragon Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Raptor Bow | 2.943 | 2.909 – 3.061 | 2.417 – 3.414 | 39 | 37% / 45% | 66,359 | 75 | 60.2 – 98.3 | 1,152 Dragon Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Raptor Bow | 2.066 | 2.15 – 2.387 | 1.791 – 5.336 | 29.1 | 54% / 38% | 42,372 | 47.9 | 37.9 – 62.5 | 1,164 Dragon Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Dragon 2H Crossbow | 3.173 | 3.13 – 3.314 | 2.63 – 3.693 | 68 | 56% / 36% | 46,842 | 53 | 42.5 – 68.9 | 931 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | Dragon 2H Crossbow | 2.639 | 2.615 – 2.777 | 2.185 – 3.094 | 39.9 | 42% / 64% | 83,922 | 94.9 | 76.2 – 124.3 | 959 Diamond Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | Dragon 2H Crossbow | 2.804 | 2.777 – 2.946 | 2.328 – 3.308 | 51.5 | 45% / 61% | 82,106 | 92.8 | 74.6 – 121 | 948 Diamond Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Dragon 2H Crossbow | 1.081 | 1.199 – 3.331 | 0.968 – 4.306 | 20.1 | 63% / 65% | 85,588 | 96.8 | 74.8 – 124.5 | 980 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | Dragon 2H Crossbow | 2.803 | 2.777 – 2.943 | 2.324 – 3.299 | 48.7 | 45% / 62% | 79,789 | 90.2 | 72.5 – 117.8 | 950 Diamond Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | Dragon 2H Crossbow | 2.955 | 2.927 – 3.103 | 2.454 – 3.462 | 52 | 48% / 6% | 80,829 | 91.4 | 73.4 – 119.1 | 947 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Dragon 2H Crossbow | 2.326 | 2.305 – 2.436 | 1.919 – 2.719 | 37.9 | 41% / 44% | 60,825 | 68.8 | 55.2 – 90.2 | 961 Diamond Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | Dragon 2H Crossbow | 4.418 | 4.361 – 4.628 | 3.663 – 5.174 | 71 | 68% / 44% | 41,202 | 46.6 | 37.3 – 60.6 | 928 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Dragon 2H Crossbow | 2.294 | 2.273 – 2.404 | 1.889 – 2.672 | 34.3 | 41% / 46% | 77,553 | 87.7 | 70.4 – 115.1 | 965 Diamond Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Dragon 2H Crossbow | 1.566 | 1.545 – 1.633 | 1.28 – 1.82 | 16.5 | 28% / 41% | 65,342 | 73.9 | 59.8 – 97 | 983 Diamond Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Dragon 2H Crossbow | 0.517 | 0.571 – 2.75 | 0.461 – 3.608 | 8.5 | 59% / 51% | 71,396 | 80.7 | 63.1 – 103.7 | 991 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Dragon 2H Crossbow | 3.029 | 3.001 – 3.183 | 2.51 – 3.547 | 46.9 | 55% / 41% | 57,948 | 65.5 | 52.6 – 85.7 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | Dragon 2H Crossbow | 4.372 | 4.325 – 4.572 | 3.633 – 5.105 | 63.9 | 66% / 46% | 47,482 | 53.7 | 43.2 – 69.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Raptor Bow | 3.703 | 3.655 – 3.848 | 3.037 – 4.295 | 35.8 | 48% / 49% | 74,557 | 84.3 | 67.7 – 110.6 | 1,156 Dragon Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | Dragon 2H Crossbow | 4.315 | 4.267 – 4.515 | 3.591 – 5.023 | 56.6 | 66% / 47% | 50,042 | 56.6 | 45.5 – 73.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Dragon 2H Crossbow | 2.459 | 2.429 – 2.567 | 2.026 – 2.858 | 34.7 | 44% / 49% | 93,937 | 106.2 | 85.3 – 139.4 | 965 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | Dragon 2H Crossbow | 4.283 | 4.221 – 4.45 | 3.508 – 4.955 | 44.1 | 65% / 48% | 53,219 | 60.2 | 48.3 – 78.8 | 955 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | Dragon 2H Crossbow | 0.095 | 0.105 – 2.227 | 0.084 – 2.933 | 0.6 | 53% / 6% | 74,602 | 84.3 | 67.8 – 109.7 | 999 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Raptor Bow | 3.329 | 3.292 – 3.476 | 2.743 – 3.878 | 30.3 | 36% / 56% | 74,023 | 83.7 | 67.3 – 109.6 | 1,163 Dragon Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Dragon 2H Crossbow | 3.386 | 3.322 – 3.518 | 2.761 – 3.922 | 11.6 | 55% / 62% | 71,562 | 80.9 | 65.4 – 106 | 988 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | Dragon 2H Crossbow | 2.006 | 1.979 – 2.093 | 1.641 – 2.334 | 19.8 | 33% / 7% | 114,896 | 129.9 | 105.1 – 170.3 | 980 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Raptor Bow | 3.969 | 3.929 – 4.151 | 3.282 – 4.61 | 44.6 | 48% / 68% | 111,925 | 126.5 | 101.6 – 165.6 | 1,145 Dragon Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Raptor Bow | 1.475 | 1.536 – 1.698 | 1.27 – 3.311 | 14.3 | 34% / 58% | 86,681 | 98 | 79 – 127.9 | 1,182 Dragon Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | Dragon 2H Crossbow | 4.29 | 4.243 – 4.485 | 3.551 – 4.985 | 48 | 67% / 57% | 111,219 | 125.7 | 101 – 164.3 | 951 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | Dragon 2H Crossbow | 0.01 | 0.011 – 2.197 | 0.009 – 2.888 | 0.1 | 51% / 58% | 125,298 | 141.7 | 113.9 – 184.7 | 1,000 Diamond Bolts | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Raptor Bow | 1.667 | 1.736 – 1.917 | 1.437 – 3.813 | 16.7 | 39% / 55% | 75,667 | 85.5 | 68.7 – 111.7 | 1,180 Dragon Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Dragon 2H Crossbow | 2.285 | 2.513 – 3.159 | 2.047 – 4.113 | 33 | 62% / 67% | 99,085 | 112 | 89.4 – 145.5 | 966 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Raptor Bow | 2.358 | 2.329 – 2.458 | 1.933 – 2.749 | 24.1 | 31% / 54% | 86,030 | 97.3 | 78.4 – 127.3 | 1,170 Dragon Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Raptor Bow | 2.767 | 2.729 – 2.885 | 2.261 – 3.213 | 16.6 | 32% / 6% | 105,119 | 118.8 | 96.1 – 156 | 1,180 Dragon Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | Dragon 2H Crossbow | 1.883 | 1.857 – 1.963 | 1.538 – 2.187 | 16.1 | 32% / 71% | 125,430 | 141.8 | 114.7 – 186.2 | 984 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Dragon 2H Crossbow | 1.997 | 1.966 – 2.082 | 1.632 – 2.319 | 17.1 | 37% / 8% | 178,654 | 202 | 163.4 – 265.1 | 983 Diamond Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | Dragon 2H Crossbow | 1.604 | 1.765 – 2.549 | 1.437 – 3.32 | 22.4 | 49% / 66% | 123,697 | 139.8 | 111.8 – 182.1 | 977 Diamond Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Raptor Bow | 1.689 | 1.752 – 1.927 | 1.452 – 3.025 | 10.1 | 31% / 61% | 33,857 | 38.3 | 30.9 – 50 | 1,188 Dragon Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Dragon 2H Crossbow | 4.086 | 4.03 – 4.249 | 3.349 – 4.735 | 42 | 69% / 73% | 153,145 | 173.1 | 139 – 226.6 | 957 Diamond Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Raptor Bow | 2.202 | 2.17 – 2.296 | 1.8 – 2.558 | 16.5 | 3% / 56% | 136,449 | 154.3 | 124.8 – 202.5 | 1,180 Dragon Arrows | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Dragon 2H Crossbow | 0.18 | 0.199 – 2.187 | 0.16 – 2.88 | 1.9 | 49% / 6% | 108,702 | 122.9 | 98.5 – 159.3 | 998 Diamond Bolts | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Raptor Bow | 2.315 | 2.277 – 2.413 | 1.89 – 2.686 | 14.9 | 32% / 61% | 131,767 | 149 | 120.5 – 195.6 | 1,182 Dragon Arrows | 1.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Dragon 2H Crossbow | 0.613 | 0.691 – 1.631 | 0.56 – 2.134 | 2.2 | 46% / 63% | 139,266 | 157.4 | 126.7 – 205.6 | 998 Diamond Bolts | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Raptor Bow | 1.481 | 1.531 – 1.671 | 1.274 – 2.246 | 4.8 | 27% / 68% | 129,195 | 146.1 | 117.7 – 191.1 | 1,194 Dragon Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | Dragon 2H Crossbow | 1.672 | 1.74 – 1.925 | 1.445 – 4.146 | 22.4 | 59% / 56% | 98,311 | 111.2 | 88.7 – 145.1 | 977 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Raptor Bow | 3.713 | 3.66 – 3.859 | 3.031 – 4.308 | 23.9 | 43% / 62% | 140,071 | 158.4 | 127.7 – 207.2 | 1,171 Dragon Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | Dragon 2H Crossbow | 1.549 | 1.528 – 1.615 | 1.264 – 1.804 | 13.4 | 26% / 75% | 153,124 | 173.1 | 139.9 – 227.1 | 986 Diamond Bolts | 0.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Dragon 2H Crossbow | 4.001 | 3.928 – 4.149 | 3.26 – 4.635 | 33.6 | 7% / 73% | 176,325 | 199.3 | 160.2 – 261.7 | 966 Diamond Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Raptor Bow | 1.492 | 1.465 – 1.549 | 1.215 – 1.729 | 9.1 | 21% / 63% | 133,248 | 150.6 | 121.7 – 197 | 1,189 Dragon Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Dragon 2H Crossbow | 3.144 | 3.106 – 3.265 | 2.57 – 3.647 | 26.1 | 5% / 63% | 119,221 | 134.8 | 108.5 – 176.2 | 973 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Raptor Bow | 2.053 | 2.013 – 2.132 | 1.673 – 2.377 | 11.2 | 3% / 64% | 142,930 | 161.6 | 130.6 – 211.6 | 1,186 Dragon Arrows | 2.71 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Dragon 2H Crossbow | 1.377 | 1.357 – 1.436 | 1.122 – 1.601 | 10.4 | 27% / 6% | 145,115 | 164.1 | 132.5 – 214.7 | 989 Diamond Bolts | 1.16 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | Dragon 2H Crossbow | 1.404 | 1.382 – 1.464 | 1.144 – 1.631 | 10.3 | 25% / 76% | 161,690 | 182.8 | 147.7 – 239.2 | 990 Diamond Bolts | 0.88 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Dragon 2H Crossbow | 1.328 | 1.306 – 1.379 | 1.081 – 1.539 | 8.8 | 26% / 61% | 150,603 | 170.3 | 137.5 – 222.6 | 991 Diamond Bolts | 3.56 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Dragon 2H Crossbow | 1.646 | 1.619 – 1.714 | 1.344 – 1.91 | 13.5 | 32% / 57% | 146,423 | 165.5 | 133.8 – 217.1 | 986 Diamond Bolts | 4.35 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | Dragon 2H Crossbow | 1.465 | 1.443 – 1.527 | 1.194 – 1.7 | 9.7 | 26% / 75% | 172,109 | 194.6 | 157.2 – 254.6 | 990 Diamond Bolts | 1.02 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Dragon 2H Crossbow | 2.881 | 2.839 – 3.004 | 2.354 – 3.342 | 19 | 48% / 65% | 138,342 | 156.4 | 126.6 – 205.1 | 981 Diamond Bolts | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Raptor Bow | 1.578 | 1.551 – 1.638 | 1.285 – 1.829 | 8.8 | 21% / 71% | 157,776 | 178.4 | 144 – 233.2 | 1,189 Dragon Arrows | 2.46 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | Dragon 2H Crossbow | 1.19 | 1.165 – 1.23 | 0.966 – 1.38 | 2.3 | 22% / 8% | 166,402 | 188.1 | 151.7 – 245.8 | 998 Diamond Bolts | 1.05 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Raptor Bow | 2.528 | 2.487 – 2.634 | 2.063 – 2.933 | 13.5 | 31% / 63% | 135,290 | 152.9 | 123.6 – 200.6 | 1,183 Dragon Arrows | 0.42 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Dragon 2H Crossbow | 1.563 | 1.536 – 1.626 | 1.274 – 1.81 | 12 | 31% / 58% | 156,114 | 176.5 | 142.6 – 231.3 | 988 Diamond Bolts | 7.08 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Dragon 2H Crossbow | 2.439 | 2.391 – 2.531 | 1.986 – 2.826 | 8.5 | 42% / 71% | 133,273 | 150.7 | 121.7 – 196.9 | 991 Diamond Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Dragon 2H Crossbow | 1.791 | 1.762 – 1.864 | 1.461 – 2.078 | 13.2 | 36% / 58% | 157,761 | 178.4 | 144.2 – 233.9 | 987 Diamond Bolts | 7.71 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | Dragon 2H Crossbow | 1.396 | 1.376 – 1.456 | 1.139 – 1.626 | 12.1 | 24% / 76% | 227,052 | 256.7 | 207.4 – 336.4 | 988 Diamond Bolts | 12.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Dragon 2H Crossbow | 0 | 0 – 1.233 | 0 – 1.617 | — | 31% / 71% |  |  | 129.3 – 214.9 | 0 Diamond Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Dragon 2H Crossbow | 0.141 | 0.156 – 0.983 | 0.125 – 1.3 | 1.1 | 23% / 66% | 150,851 | 170.6 | 137.2 – 222.8 | 999 Diamond Bolts | 1.9 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | Dragon 2H Crossbow | 1.275 | 1.25 – 1.32 | 1.036 – 1.479 | 3.9 | 23% / 78% | 156,610 | 177.1 | 142.8 – 231.5 | 996 Diamond Bolts | 0.31 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Raptor Bow | 2.116 | 2.081 – 2.204 | 1.726 – 2.455 | 12.2 | 25% / 67% | 109,851 | 124.2 | 100.4 – 162.8 | 1,185 Dragon Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Raptor Bow | 1.308 | 1.29 – 1.364 | 1.065 – 1.521 | 8 | 19% / 66% | 174,669 | 197.5 | 159.4 – 258.2 | 1,190 Dragon Arrows | 1.9 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | Dragon 2H Crossbow | 1.342 | 1.323 – 1.399 | 1.095 – 1.563 | 12.3 | 23% / 77% | 174,885 | 197.7 | 159.8 – 259.1 | 987 Diamond Bolts | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Raptor Bow | 1.238 | 1.217 – 1.287 | 1.008 – 1.436 | 7.1 | 16% / 75% | 202,314 | 228.7 | 184.6 – 299.1 | 1,191 Dragon Arrows | 11.6 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Raptor Bow | 1.814 | 1.781 – 1.886 | 1.479 – 2.101 | 10.7 | 26% / 67% | 157,723 | 178.3 | 144.1 – 233.4 | 1,187 Dragon Arrows | 16.26 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Dragon 2H Crossbow | 1.267 | 1.248 – 1.321 | 1.033 – 1.47 | 11.2 | 24% / 63% | 149,086 | 168.6 | 136.2 – 220.7 | 988 Diamond Bolts | 0.65 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Dragon 2H Crossbow | 0.796 | 0.878 – 2.283 | 0.709 – 3.005 | 8.2 | 47% / 75% | 154,263 | 174.4 | 140.5 – 227.2 | 992 Diamond Bolts | 3.15 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Dragon 2H Crossbow | 0.931 | 1.028 – 2.845 | 0.83 – 3.733 | 9.3 | 54% / 63% | 120,444 | 136.2 | 108.8 – 176.7 | 990 Diamond Bolts | 0.44 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Raptor Bow | 2.022 | 1.991 – 2.106 | 1.648 – 2.346 | 11.4 | 24% / 68% | 170,334 | 192.6 | 155.6 – 252.2 | 1,186 Dragon Arrows | 5.18 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Raptor Bow | 1.707 | 1.676 – 1.775 | 1.388 – 1.98 | 6 | 26% / 67% | 143,302 | 162 | 130.7 – 211.9 | 1,193 Dragon Arrows | 1.95 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Dragon 2H Crossbow | 0.212 | 0.235 – 2.003 | 0.188 – 2.637 | 2 | 46% / 63% | 140,159 | 158.5 | 127.5 – 206 | 998 Diamond Bolts | 6.47 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Dragon 2H Crossbow | 0.391 | 0.432 – 2.402 | 0.347 – 3.162 | 3.7 | 5% / 74% | 154,270 | 174.4 | 140.1 – 226.5 | 996 Diamond Bolts | 3.64 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Dragon 2H Crossbow | 0.567 | 0.627 – 2.731 | 0.504 – 3.595 | 4.9 | 53% / 64% | 99,610 | 112.6 | 90.4 – 146.3 | 995 Diamond Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Dragon 2H Crossbow | 1.186 | 1.166 – 1.233 | 0.965 – 1.376 | 6.2 | 24% / 64% | 176,790 | 199.9 | 161.3 – 261.4 | 994 Diamond Bolts | 8.88 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Dragon 2H Crossbow | 2.619 | 2.571 – 2.723 | 2.14 – 3.038 | 16 | 43% / 68% | 160,929 | 181.9 | 147.2 – 238.9 | 984 Diamond Bolts | 1.09 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Raptor Bow | 1.168 | 1.145 – 1.212 | 0.95 – 1.355 | 4.9 | 16% / 76% | 156,590 | 177 | 142.8 – 231.6 | 1,194 Dragon Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Dragon 2H Crossbow | 2.589 | 2.541 – 2.692 | 2.112 – 3.001 | 12.8 | 43% / 68% | 142,041 | 160.6 | 129.8 – 210.5 | 987 Diamond Bolts | 1.2 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Raptor Bow | 1.625 | 1.589 – 1.68 | 1.319 – 1.881 | 0.8 | 21% / 74% | 93,887 | 106.1 | 85.5 – 138.7 | 1,199 Dragon Arrows | 0 | Kraken's Domain (dungeon) |

### Mốc 90

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Black Dragon Bow | 1.095 | 1.052 – 1.276 | 0.813 – 5.3 | 493 | 93% / 2% | 20 | 0 | 0 – 0 | 597 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Black Dragon Bow | 1.104 | 1.061 – 1.288 | 0.818 – 5.858 | 496.9 | 93% / 2% | 16 | 0 | 0 – 0 | 592 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Black Dragon Bow | 1.106 | 1.062 – 1.29 | 0.819 – 6.439 | 497.5 | 93% / 2% | 7 | 0 | 0 – 0 | 591 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Black Dragon Bow | 2.071 | 1.986 – 2.39 | 1.557 – 5.52 | 465.9 | 93% / 3% | 65 | 0.1 | 0.1 – 0.1 | 630 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Black Dragon Bow | 2.102 | 2.019 – 2.433 | 1.575 – 6.083 | 472.8 | 93% / 3% | 34 | 0 | 0 – 0.1 | 622 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Black Dragon Bow | 2.432 | 2.328 – 2.771 | 1.845 – 5.77 | 437.8 | 93% / 4% | 83 | 0.1 | 0.1 – 0.1 | 664 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Black Dragon Bow | 3.021 | 2.894 – 3.466 | 2.286 – 6.87 | 453.2 | 92% / 3% | 43 | 0.1 | 0 – 0.1 | 646 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Black Dragon Bow | 2.453 | 2.354 – 2.801 | 1.868 – 5.5 | 441.5 | 89% / 5% | 245 | 0.3 | 0.2 – 0.4 | 660 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Black Dragon Bow | 3.25 | 3.124 – 3.67 | 2.492 – 5.885 | 417.9 | 92% / 5% | 160 | 0.2 | 0.1 – 0.2 | 689 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Black Dragon Bow | 2.911 | 2.798 – 3.317 | 2.218 – 6.192 | 436.7 | 89% / 7% | 312 | 0.3 | 0.2 – 0.5 | 666 Spectre Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Black Dragon Bow | 4.924 | 4.808 – 5.361 | 3.987 – 6.865 | 277 | 9% / 7% | 459 | 0.5 | 0.4 – 0.7 | 861 Spectre Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Black Dragon Bow | 3.568 | 3.445 – 4.041 | 2.766 – 5.851 | 401.4 | 88% / 6% | 325 | 0.3 | 0.3 – 0.5 | 709 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Black Dragon Bow | 3.338 | 3.208 – 3.797 | 2.544 – 6.92 | 429.2 | 9% / 6% | 174 | 0.2 | 0.1 – 0.3 | 675 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Black Dragon Bow | 5.299 | 5.148 – 5.927 | 4.114 – 7.696 | 366.8 | 89% / 7% | 453 | 0.5 | 0.4 – 0.7 | 751 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Black Dragon Bow | 4.201 | 4.089 – 4.747 | 3.26 – 6.601 | 378.1 | 85% / 14% | 2,069 | 2.2 | 1.7 – 3.1 | 738 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Black Dragon Bow | 4.921 | 4.797 – 5.45 | 3.976 – 7.022 | 316.4 | 81% / 13% | 3,156 | 3.4 | 2.6 – 4.6 | 813 Spectre Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Black Dragon Bow | 5.042 | 4.93 – 5.521 | 4.087 – 7.028 | 302.5 | 89% / 1% | 1,196 | 1.3 | 1 – 1.7 | 830 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Black Dragon Bow | 3.969 | 3.852 – 4.45 | 3.132 – 6.138 | 357.2 | 86% / 11% | 2,346 | 2.5 | 1.9 – 3.5 | 763 Spectre Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Black Dragon Bow | 6.934 | 6.806 – 7.432 | 5.745 – 8.625 | 208 | 85% / 12% | 1,572 | 1.7 | 1.3 – 2.2 | 946 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Black Dragon Bow | 5.087 | 4.998 – 5.53 | 4.173 – 7.168 | 240.9 | 75% / 17% | 5,762 | 6.2 | 4.8 – 8.2 | 905 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Black Dragon Bow | 5.981 | 5.856 – 6.575 | 4.84 – 8.202 | 299.1 | 85% / 11% | 1,642 | 1.8 | 1.4 – 2.4 | 834 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Black Dragon Bow | 5.209 | 5.046 – 5.782 | 4.184 – 7.733 | 334.9 | 85% / 11% | 1,923 | 2.1 | 1.6 – 2.9 | 790 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Black Dragon Bow | 4.259 | 4.147 – 4.719 | 3.438 – 6.359 | 319.4 | 75% / 18% | 4,242 | 4.6 | 3.5 – 6.2 | 809 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Black Dragon Bow | 5.87 | 5.775 – 6.323 | 4.827 – 7.555 | 229.7 | 78% / 23% | 10,492 | 11.3 | 8.9 – 14.8 | 919 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Black Dragon Bow | 5.797 | 5.705 – 6.234 | 4.785 – 7.483 | 217.4 | 76% / 23% | 7,400 | 8 | 6.3 – 10.4 | 934 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Black Dragon Bow | 5.135 | 4.984 – 5.692 | 4.134 – 7.572 | 330.1 | 83% / 14% | 2,953 | 3.2 | 2.4 – 4.4 | 796 Spectre Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Black Dragon Bow | 5.72 | 5.626 – 6.13 | 4.742 – 7.219 | 205.9 | 8% / 16% | 5,138 | 5.5 | 4.4 – 7.2 | 948 Spectre Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Accurate | Black Dragon Bow | 3.865 | 4.334 – 5.505 | 3.475 – 7.455 | 139.1 | 84% / 24% | 5,059 | 5.5 | 4 – 6.8 | 1,030 Spectre Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Black Dragon Bow | 5.661 | 5.549 – 6.057 | 4.708 – 7.021 | 188.7 | 76% / 18% | 11,722 | 12.6 | 9.9 – 16.5 | 969 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Black Dragon Bow | 5.022 | 4.943 – 5.399 | 4.177 – 6.464 | 196.5 | 72% / 17% | 7,118 | 7.7 | 6 – 10 | 960 Spectre Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Black Dragon Bow | 6.503 | 6.36 – 6.93 | 5.409 – 7.981 | 195.1 | 89% / 16% | 7,766 | 8.4 | 6.6 – 11 | 961 Spectre Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Black Dragon Bow | 2.196 | 2.317 – 2.668 | 1.908 – 7.836 | 65.9 | 8% / 17% | 5,991 | 6.5 | 4.7 – 8.3 | 1,119 Spectre Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Black Dragon Bow | 6.067 | 5.974 – 6.449 | 5.068 – 7.508 | 170.7 | 72% / 27% | 14,544 | 15.7 | 12.2 – 20.4 | 991 Spectre Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Black Dragon Bow | 5.069 | 4.982 – 5.378 | 4.229 – 6.178 | 152.1 | 64% / 19% | 12,047 | 13 | 10.2 – 16.9 | 1,014 Spectre Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Black Dragon Bow | 6.643 | 6.537 – 7.145 | 5.47 – 8.489 | 221.4 | 8% / 18% | 4,947 | 5.3 | 4.2 – 7 | 929 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Black Dragon Bow | 5.695 | 5.607 – 6.112 | 4.737 – 7.21 | 197.1 | 72% / 26% | 9,676 | 10.4 | 8.2 – 13.6 | 959 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Black Dragon Bow | 5.949 | 5.854 – 6.316 | 4.961 – 7.23 | 167.3 | 77% / 19% | 7,988 | 8.6 | 6.7 – 11.2 | 995 Spectre Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Black Dragon Bow | 5.876 | 5.775 – 6.239 | 4.902 – 7.247 | 176.3 | 7% / 27% | 11,517 | 12.4 | 9.7 – 16.2 | 984 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Black Dragon Bow | 6.907 | 6.771 – 7.391 | 5.744 – 8.566 | 188.4 | 77% / 22% | 12,428 | 13.4 | 10.5 – 17.5 | 970 Spectre Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Black Dragon Bow | 5.676 | 5.58 – 5.913 | 4.695 – 6.584 | 62.3 | 61% / 38% | 21,931 | 23.6 | 19 – 30.7 | 1,124 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Black Dragon Bow | 6.389 | 6.279 – 6.717 | 5.29 – 7.631 | 108.5 | 67% / 37% | 22,661 | 24.4 | 19.3 – 31.5 | 1,067 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Black Dragon Bow | 5.148 | 5.066 – 5.466 | 4.29 – 6.326 | 165.5 | 67% / 2% | 11,576 | 12.5 | 9.8 – 16.2 | 998 Spectre Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Black Dragon Bow | 6.246 | 6.141 – 6.635 | 5.218 – 7.649 | 156.2 | 72% / 33% | 20,586 | 22.2 | 17.4 – 28.8 | 1,009 Spectre Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Black Dragon Bow | 2.073 | 2.176 – 2.529 | 1.796 – 6.232 | 74.6 | 7% / 29% | 21,468 | 23.1 | 17 – 29.6 | 1,109 Spectre Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Black Dragon Bow | 6.93 | 6.809 – 7.405 | 5.774 – 8.577 | 178.2 | 76% / 22% | 7,281 | 7.8 | 6.2 – 10.2 | 982 Spectre Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Griffin 2H Crossbow | 2.776 | 3.141 – 4.246 | 2.515 – 5.667 | 99.1 | 83% / 19% | 7,779 | 8.4 | 6.2 – 10.7 | 899 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Black Dragon Bow | 6.21 | 6.106 – 6.592 | 5.172 – 7.55 | 147.1 | 71% / 3% | 12,509 | 13.5 | 10.7 – 17.5 | 1,020 Spectre Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | Black Dragon Bow | 5.427 | 5.346 – 5.721 | 4.494 – 6.501 | 128.5 | 65% / 2% | 12,682 | 13.7 | 10.8 – 17.7 | 1,043 Spectre Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Black Dragon Bow | 1.833 | 1.938 – 2.211 | 1.597 – 5.455 | 58.9 | 63% / 21% | 18,922 | 20.4 | 15.2 – 26.4 | 1,128 Spectre Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Black Dragon Bow | 5.516 | 5.444 – 5.831 | 4.581 – 6.658 | 118.2 | 59% / 39% | 26,624 | 28.7 | 22.7 – 37.1 | 1,055 Spectre Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Black Dragon Bow | 2.194 | 2.314 – 2.599 | 1.915 – 6.375 | 53.4 | 72% / 24% | 15,614 | 16.8 | 12.7 – 21.9 | 1,135 Spectre Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | Black Dragon Bow | 5.045 | 4.978 – 5.356 | 4.191 – 6.136 | 126.1 | 62% / 22% | 13,673 | 14.7 | 11.7 – 19.1 | 1,046 Spectre Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Black Dragon Bow | 2.146 | 2.258 – 2.521 | 1.87 – 6.227 | 58.5 | 7% / 25% | 26,050 | 28.1 | 21 – 36.3 | 1,128 Spectre Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Black Dragon Bow | 6.378 | 6.274 – 6.657 | 5.258 – 7.491 | 88.3 | 73% / 28% | 20,071 | 21.6 | 17.2 – 28 | 1,092 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Black Dragon Bow | 6.196 | 6.106 – 6.55 | 5.146 – 7.48 | 123.9 | 67% / 34% | 25,473 | 27.4 | 21.7 – 35.5 | 1,048 Spectre Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Black Dragon Bow | 3.634 | 3.594 – 3.848 | 3.025 – 4.465 | 116.8 | 4% / 35% | 34,617 | 37.3 | 29.5 – 48.2 | 1,057 Spectre Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Black Dragon Bow | 5.884 | 5.781 – 6.178 | 4.855 – 7.036 | 115.1 | 7% / 27% | 19,017 | 20.5 | 16.2 – 26.5 | 1,059 Spectre Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Griffin 2H Crossbow | 1.841 | 1.827 – 1.954 | 1.535 – 2.257 | 59.2 | 27% / 23% | 22,980 | 24.8 | 19.9 – 32.2 | 940 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Black Dragon Bow | 2.264 | 2.395 – 2.733 | 1.972 – 7.481 | 58.2 | 73% / 25% | 19,687 | 21.2 | 15.7 – 27.4 | 1,129 Spectre Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Black Dragon Bow | 5.175 | 5.095 – 5.621 | 4.256 – 7.237 | 232.9 | 7% / 3% | 21,887 | 23.6 | 18.5 – 31 | 915 Spectre Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Griffin 2H Crossbow | 3.465 | 3.883 – 5.239 | 3.131 – 7.014 | 92.8 | 83% / 25% | 11,730 | 12.6 | 9.5 – 16.1 | 905 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | Black Dragon Bow | 4.819 | 4.75 – 5.064 | 3.979 – 5.745 | 92.3 | 56% / 25% | 23,757 | 25.6 | 20.3 – 33.1 | 1,087 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Black Dragon Bow | 5.753 | 5.678 – 6.005 | 4.769 – 6.683 | 70 | 57% / 5% | 48,290 | 52 | 41.7 – 67.7 | 1,114 Spectre Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Black Dragon Bow | 7.16 | 7.063 – 7.593 | 5.948 – 8.64 | 126.4 | 72% / 28% | 14,155 | 15.3 | 12.1 – 19.7 | 1,045 Spectre Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Black Dragon Bow | 4.897 | 4.823 – 5.122 | 4.032 – 5.795 | 91.8 | 51% / 38% | 38,855 | 41.9 | 33.2 – 54.1 | 1,088 Spectre Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | Black Dragon Bow | 1.571 | 1.66 – 1.841 | 1.361 – 5.085 | 36.2 | 55% / 26% | 26,138 | 28.2 | 21.5 – 36.7 | 1,156 Spectre Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Black Dragon Bow | 5.707 | 5.611 – 5.96 | 4.702 – 6.726 | 90.1 | 6% / 48% | 44,151 | 47.6 | 37.7 – 61.5 | 1,090 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Griffin 2H Crossbow | 2.159 | 2.409 – 4.266 | 1.943 – 5.537 | 53.4 | 76% / 3% | 35,484 | 38.2 | 29.1 – 49 | 946 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Black Dragon Bow | 7.524 | 7.408 – 7.84 | 6.208 – 8.813 | 84.6 | 71% / 28% | 23,442 | 25.3 | 20.1 – 32.8 | 1,096 Spectre Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Black Dragon Bow | 5.883 | 5.786 – 6.139 | 4.853 – 6.907 | 86.8 | 68% / 35% | 28,132 | 30.3 | 24.1 – 39.3 | 1,094 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Griffin 2H Crossbow | 2.949 | 3.275 – 4.631 | 2.655 – 6.022 | 68.9 | 75% / 49% | 37,674 | 40.6 | 31 – 52.3 | 930 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Griffin 2H Crossbow | 2.742 | 3.064 – 4.106 | 2.468 – 5.406 | 70.5 | 76% / 29% | 29,400 | 31.7 | 24.2 – 40.8 | 928 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Accurate | Black Dragon Bow | 4.503 | 4.96 – 6.635 | 4.044 – 8.55 | 64.3 | 75% / 35% | 33,881 | 36.5 | 28.1 – 47 | 1,121 Spectre Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | Black Dragon Bow | 1.905 | 1.977 – 2.202 | 1.651 – 4.762 | 28.1 | 49% / 3% | 38,379 | 41.4 | 32.8 – 54 | 1,166 Spectre Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Black Dragon Bow | 2.815 | 2.948 – 3.257 | 2.436 – 7.729 | 41.5 | 69% / 32% | 32,697 | 35.2 | 27 – 46 | 1,149 Spectre Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Black Dragon Bow | 2.149 | 2.238 – 2.477 | 1.864 – 5.67 | 31.7 | 54% / 47% | 46,746 | 50.4 | 39.5 – 65.8 | 1,161 Spectre Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Black Dragon Bow | 7.189 | 7.045 – 7.523 | 5.954 – 8.357 | 107.8 | 68% / 33% | 28,472 | 30.7 | 24.2 – 39.6 | 1,068 Spectre Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Black Dragon Bow | 4.495 | 4.433 – 4.673 | 3.686 – 5.211 | 36.8 | 54% / 44% | 45,943 | 49.5 | 39.8 – 65 | 1,155 Spectre Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Black Dragon Bow | 4.783 | 4.733 – 5.002 | 3.975 – 5.591 | 63.3 | 54% / 39% | 54,974 | 59.2 | 47.6 – 76.9 | 1,123 Spectre Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Black Dragon Bow | 2.705 | 2.837 – 3.131 | 2.343 – 7.57 | 38 | 67% / 33% | 35,229 | 38 | 29.3 – 49.5 | 1,154 Spectre Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Griffin 2H Crossbow | 4.086 | 4.03 – 4.295 | 3.374 – 4.872 | 87.6 | 62% / 31% | 39,073 | 42.1 | 33.4 – 54.6 | 911 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Black Dragon Bow | 4.538 | 4.48 – 4.74 | 3.741 – 5.273 | 48 | 45% / 6% | 76,760 | 82.7 | 66.5 – 108.1 | 1,141 Spectre Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | Black Dragon Bow | 3.966 | 3.928 – 4.167 | 3.292 – 4.658 | 51 | 4% / 56% | 73,522 | 79.2 | 63.7 – 103.3 | 1,138 Spectre Arrows | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Griffin 2H Crossbow | 2.064 | 2.265 – 4.274 | 1.849 – 5.525 | 38.5 | 67% / 6% | 76,448 | 82.4 | 63.3 – 106.1 | 961 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | Black Dragon Bow | 4.005 | 3.967 – 4.202 | 3.32 – 4.654 | 48.7 | 4% / 57% | 71,800 | 77.4 | 62.2 – 101.1 | 1,140 Spectre Arrows | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Black Dragon Bow | 4.968 | 4.917 – 5.198 | 4.135 – 5.819 | 61.2 | 51% / 55% | 72,903 | 78.6 | 63.2 – 101.9 | 1,125 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Griffin 2H Crossbow | 3.284 | 3.252 – 3.45 | 2.729 – 3.875 | 53.4 | 48% / 38% | 51,012 | 55 | 44.2 – 71.7 | 946 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Black Dragon Bow | 6.596 | 6.511 – 6.902 | 5.468 – 7.739 | 74.2 | 63% / 38% | 34,510 | 37.2 | 29.8 – 48.5 | 1,109 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Griffin 2H Crossbow | 3.29 | 3.26 – 3.454 | 2.728 – 3.836 | 49.2 | 48% / 4% | 65,113 | 70.2 | 56.4 – 91.6 | 950 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Griffin 2H Crossbow | 2.254 | 2.231 – 2.36 | 1.861 – 2.631 | 23.8 | 32% / 36% | 55,321 | 59.6 | 48.1 – 78 | 976 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Griffin 2H Crossbow | 1.242 | 1.365 – 3.687 | 1.112 – 4.762 | 20.5 | 64% / 45% | 60,500 | 65.2 | 50.6 – 83.9 | 979 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Griffin 2H Crossbow | 4.111 | 4.068 – 4.304 | 3.416 – 4.804 | 63.7 | 6% / 35% | 48,438 | 52.2 | 42 – 67.8 | 935 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Black Dragon Bow | 6.513 | 6.431 – 6.81 | 5.402 – 7.59 | 66.6 | 62% / 39% | 39,841 | 42.9 | 34.5 – 55.8 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Black Dragon Bow | 5.602 | 5.533 – 5.844 | 4.614 – 6.511 | 54.2 | 64% / 42% | 62,149 | 67 | 53.8 – 87.3 | 1,134 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Black Dragon Bow | 6.482 | 6.377 – 6.767 | 5.372 – 7.55 | 59.5 | 61% / 4% | 41,952 | 45.2 | 36.4 – 58.7 | 1,127 Spectre Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Griffin 2H Crossbow | 3.449 | 3.417 – 3.623 | 2.86 – 4.05 | 48.7 | 51% / 42% | 78,838 | 85 | 68.3 – 111 | 950 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Black Dragon Bow | 6.311 | 6.229 – 6.573 | 5.18 – 7.321 | 45.4 | 6% / 42% | 44,726 | 48.2 | 38.7 – 63.1 | 1,144 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | Griffin 2H Crossbow | 0.486 | 0.538 – 3.122 | 0.432 – 4.103 | 3.1 | 59% / 54% | 66,641 | 71.8 | 57.8 – 93.4 | 997 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Black Dragon Bow | 5.717 | 5.648 – 5.963 | 4.694 – 6.635 | 52 | 53% / 5% | 62,663 | 67.5 | 54.3 – 88 | 1,136 Spectre Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Griffin 2H Crossbow | 4.774 | 4.662 – 4.941 | 3.901 – 5.539 | 16.4 | 61% / 56% | 63,548 | 68.5 | 55.4 – 89.9 | 983 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Black Dragon Bow | 3.419 | 3.377 – 3.564 | 2.805 – 3.988 | 23.7 | 35% / 67% | 107,658 | 116 | 93.5 – 151.9 | 1,171 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Black Dragon Bow | 6.053 | 5.97 – 6.321 | 5.017 – 7.053 | 68.1 | 63% / 64% | 100,551 | 108.4 | 87 – 140.9 | 1,117 Spectre Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Black Dragon Bow | 2.349 | 2.444 – 2.704 | 2.031 – 5.787 | 22.7 | 5% / 52% | 75,229 | 81.1 | 64.7 – 105.9 | 1,172 Spectre Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Black Dragon Bow | 6.555 | 6.476 – 6.835 | 5.383 – 7.61 | 51.3 | 63% / 51% | 96,806 | 104.3 | 83.8 – 136.1 | 1,137 Spectre Arrows | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | Griffin 2H Crossbow | 0.251 | 0.277 – 3.077 | 0.223 – 4.056 | 1.5 | 57% / 52% | 111,104 | 119.7 | 96.3 – 155.7 | 998 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Black Dragon Bow | 2.544 | 2.643 – 2.947 | 2.202 – 6.313 | 25.4 | 56% / 48% | 64,697 | 69.7 | 55.5 – 91.1 | 1,169 Spectre Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | Griffin 2H Crossbow | 3.368 | 3.693 – 4.238 | 3.025 – 5.469 | 48.6 | 67% / 63% | 89,534 | 96.5 | 76.1 – 124.8 | 950 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Black Dragon Bow | 4.098 | 4.049 – 4.266 | 3.367 – 4.756 | 41.9 | 46% / 48% | 73,378 | 79.1 | 63.5 – 103.5 | 1,149 Spectre Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Black Dragon Bow | 4.895 | 4.833 – 5.101 | 4.014 – 5.7 | 29.4 | 47% / 55% | 92,056 | 99.2 | 79.8 – 129.9 | 1,164 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | Griffin 2H Crossbow | 2.734 | 2.7 – 2.85 | 2.245 – 3.191 | 23.4 | 37% / 67% | 115,841 | 124.8 | 100.7 – 163.4 | 976 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Griffin 2H Crossbow | 2.884 | 2.85 – 3.006 | 2.364 – 3.364 | 24.7 | 44% / 78% | 169,932 | 183.1 | 147.5 – 239.6 | 975 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Accurate | Black Dragon Bow | 2.952 | 3.259 – 5.051 | 2.645 – 6.595 | 28.9 | 61% / 62% | 114,395 | 123.3 | 97.5 – 159.5 | 1,165 Spectre Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Black Dragon Bow | 2.761 | 2.875 – 3.159 | 2.38 – 5.329 | 16.6 | 46% / 56% | 30,629 | 33 | 26.6 – 43.1 | 1,180 Spectre Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Griffin 2H Crossbow | 5.218 | 5.168 – 5.473 | 4.336 – 6.071 | 53.7 | 73% / 7% | 141,850 | 152.9 | 122.9 – 199.3 | 945 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Black Dragon Bow | 3.876 | 3.824 – 4.023 | 3.165 – 4.497 | 29.1 | 44% / 5% | 118,326 | 127.5 | 102.6 – 166.9 | 1,164 Spectre Arrows | 0 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Griffin 2H Crossbow | 0.653 | 0.721 – 3.097 | 0.581 – 4.037 | 6.7 | 55% / 54% | 96,932 | 104.5 | 82.8 – 135.1 | 993 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Black Dragon Bow | 4.094 | 4.036 – 4.251 | 3.34 – 4.748 | 26.3 | 48% / 56% | 117,247 | 126.4 | 101.7 – 165.2 | 1,168 Spectre Arrows | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Griffin 2H Crossbow | 1.171 | 1.338 – 2.229 | 1.076 – 3.02 | 4.2 | 53% / 58% | 126,514 | 136.3 | 109.8 – 178.1 | 996 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Black Dragon Bow | 2.533 | 2.612 – 2.873 | 2.175 – 4.112 | 8.3 | 4% / 64% | 117,899 | 127.1 | 102.5 – 166.1 | 1,190 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Black Dragon Bow | 2.493 | 2.593 – 2.87 | 2.156 – 5.971 | 23.4 | 53% / 5% | 85,640 | 92.3 | 73.7 – 120.6 | 1,171 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Black Dragon Bow | 6.147 | 6.06 – 6.387 | 5.043 – 7.127 | 39.5 | 59% / 57% | 123,469 | 133.1 | 106.8 – 174.3 | 1,152 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Black Dragon Bow | 2.696 | 2.652 – 2.808 | 2.203 – 3.128 | 16.4 | 28% / 72% | 145,268 | 156.6 | 126.6 – 205.6 | 1,180 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Griffin 2H Crossbow | 5.182 | 5.116 – 5.395 | 4.248 – 6.007 | 43.5 | 73% / 7% | 163,538 | 176.2 | 141.5 – 230.7 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Black Dragon Bow | 2.657 | 2.614 – 2.768 | 2.171 – 3.083 | 16.2 | 31% / 58% | 120,140 | 129.5 | 104.7 – 170 | 1,180 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Griffin 2H Crossbow | 4.461 | 4.402 – 4.638 | 3.66 – 5.172 | 37 | 57% / 58% | 105,992 | 114.2 | 91.7 – 149.8 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Black Dragon Bow | 3.654 | 3.597 – 3.809 | 2.985 – 4.239 | 19.9 | 44% / 59% | 128,863 | 138.9 | 112.3 – 182.1 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Griffin 2H Crossbow | 2.04 | 2.007 – 2.125 | 1.666 – 2.367 | 15.4 | 31% / 55% | 129,984 | 140.1 | 113.3 – 184 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Black Dragon Bow | 2.446 | 2.404 – 2.546 | 1.995 – 2.835 | 12.6 | 26% / 74% | 153,931 | 165.9 | 134.1 – 217.5 | 1,185 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Griffin 2H Crossbow | 1.93 | 1.903 – 2.011 | 1.575 – 2.243 | 12.7 | 31% / 56% | 135,590 | 146.1 | 118.1 – 191.6 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Griffin 2H Crossbow | 2.417 | 2.378 – 2.519 | 1.974 – 2.804 | 19.8 | 37% / 51% | 128,687 | 138.7 | 112.2 – 181.8 | 980 Jadestone Bolts | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | Griffin 2H Crossbow | 2.174 | 2.138 – 2.263 | 1.775 – 2.522 | 14.3 | 31% / 72% | 161,505 | 174.1 | 140.7 – 228.4 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Griffin 2H Crossbow | 4.168 | 4.098 – 4.327 | 3.4 – 4.822 | 27.5 | 54% / 6% | 124,530 | 134.2 | 108 – 175.5 | 972 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Black Dragon Bow | 2.818 | 2.78 – 2.937 | 2.302 – 3.271 | 15.7 | 31% / 67% | 145,980 | 157.3 | 127.2 – 206.7 | 1,181 Spectre Arrows | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Black Dragon Bow | 2.053 | 2.011 – 2.126 | 1.667 – 2.382 | 2.8 | 23% / 78% | 159,876 | 172.3 | 138.9 – 225.2 | 1,197 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Black Dragon Bow | 4.561 | 4.495 – 4.739 | 3.722 – 5.291 | 24.4 | 46% / 57% | 120,148 | 129.5 | 104.3 – 169.4 | 1,170 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Griffin 2H Crossbow | 2.272 | 2.24 – 2.369 | 1.857 – 2.638 | 17.4 | 36% / 52% | 138,166 | 148.9 | 120.5 – 195.4 | 982 Jadestone Bolts | 0.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Griffin 2H Crossbow | 3.642 | 3.565 – 3.769 | 2.971 – 4.221 | 12.7 | 49% / 67% | 122,871 | 132.4 | 107 – 173.6 | 987 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Griffin 2H Crossbow | 2.62 | 2.583 – 2.732 | 2.141 – 3.042 | 19.2 | 42% / 52% | 139,366 | 150.2 | 121.6 – 197 | 980 Jadestone Bolts | 0.98 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | Griffin 2H Crossbow | 2.06 | 2.032 – 2.148 | 1.684 – 2.397 | 17.9 | 29% / 73% | 213,524 | 230.1 | 186.2 – 302 | 982 Jadestone Bolts | 1.91 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Griffin 2H Crossbow | 0 | 0 – 1.822 | 0 – 2.39 | — | 36% / 67% |  |  | 115.1 – 191.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Griffin 2H Crossbow | 0.404 | 0.447 – 1.441 | 0.358 – 1.906 | 3.1 | 27% / 61% | 138,288 | 149 | 120 – 194.5 | 997 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Black Dragon Bow | 2.229 | 2.182 – 2.305 | 1.812 – 2.583 | 4.8 | 24% / 75% | 149,861 | 161.5 | 130.3 – 211.3 | 1,194 Spectre Arrows | 0 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Black Dragon Bow | 3.745 | 3.695 – 3.904 | 3.071 – 4.365 | 21.6 | 38% / 63% | 99,558 | 107.3 | 86.7 – 140.6 | 1,174 Spectre Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Black Dragon Bow | 2.377 | 2.338 – 2.476 | 1.941 – 2.758 | 14.5 | 28% / 62% | 159,639 | 172.1 | 139.1 – 225.8 | 1,182 Spectre Arrows | 0 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Black Dragon Bow | 2.321 | 2.283 – 2.419 | 1.895 – 2.693 | 14.9 | 24% / 75% | 166,963 | 179.9 | 145.5 – 236.3 | 1,182 Spectre Arrows | 0 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Black Dragon Bow | 2.243 | 2.204 – 2.334 | 1.83 – 2.6 | 12.9 | 24% / 72% | 190,009 | 204.8 | 165.5 – 268.5 | 1,184 Spectre Arrows | 1.96 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Black Dragon Bow | 3.22 | 3.174 – 3.357 | 2.631 – 3.739 | 19.1 | 39% / 63% | 144,278 | 155.5 | 125.9 – 203.9 | 1,177 Spectre Arrows | 4.36 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Griffin 2H Crossbow | 1.862 | 1.833 – 1.942 | 1.522 – 2.163 | 16.5 | 29% / 58% | 135,136 | 145.6 | 117.8 – 191.2 | 983 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Griffin 2H Crossbow | 1.592 | 1.755 – 3.233 | 1.425 – 4.229 | 16.4 | 54% / 72% | 144,541 | 155.8 | 124.3 – 202.4 | 983 Jadestone Bolts | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Griffin 2H Crossbow | 1.845 | 2.034 – 3.881 | 1.652 – 5.091 | 18.5 | 6% / 58% | 107,691 | 116.1 | 91.9 – 150.7 | 981 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Black Dragon Bow | 3.638 | 3.588 – 3.792 | 2.971 – 4.223 | 20.6 | 36% / 64% | 154,992 | 167 | 135.1 – 218.9 | 1,175 Spectre Arrows | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Black Dragon Bow | 3.118 | 3.059 – 3.238 | 2.542 – 3.611 | 11 | 38% / 62% | 131,369 | 141.6 | 114.4 – 185.4 | 1,186 Spectre Arrows | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Griffin 2H Crossbow | 0.685 | 0.756 – 2.88 | 0.61 – 3.784 | 6.6 | 53% / 58% | 126,992 | 136.9 | 109.2 – 177.3 | 993 Jadestone Bolts | 0.72 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Griffin 2H Crossbow | 1.028 | 1.135 – 3.337 | 0.917 – 4.353 | 9.7 | 56% / 71% | 144,284 | 155.5 | 123.7 – 201.2 | 990 Jadestone Bolts | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Griffin 2H Crossbow | 1.352 | 1.491 – 3.812 | 1.208 – 4.959 | 11.8 | 59% / 59% | 89,606 | 96.6 | 76.7 – 125 | 988 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Griffin 2H Crossbow | 1.752 | 1.723 – 1.819 | 1.427 – 2.031 | 9.1 | 28% / 6% | 161,327 | 173.9 | 140.4 – 227.4 | 991 Jadestone Bolts | 1.29 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Griffin 2H Crossbow | 3.829 | 3.764 – 3.982 | 3.126 – 4.442 | 23.4 | 5% / 63% | 146,570 | 158 | 127.4 – 206.8 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Black Dragon Bow | 2.119 | 2.081 – 2.199 | 1.725 – 2.455 | 8.9 | 23% / 73% | 147,619 | 159.1 | 128.5 – 208 | 1,189 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Griffin 2H Crossbow | 3.773 | 3.718 – 3.934 | 3.083 – 4.381 | 18.7 | 5% / 64% | 129,833 | 139.9 | 113.2 – 183.6 | 981 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Black Dragon Bow | 3.011 | 2.943 – 3.115 | 2.444 – 3.488 | 1.4 | 31% / 7% | 87,763 | 94.6 | 76.2 – 123.5 | 1,198 Spectre Arrows | 0 | Kraken's Domain (dungeon) |

### Mốc 99

160 dòng (quái × style; stance = stance cho Ranged XP/s P50 cao nhất).

| Quái | Lv | Style · stance | Đồ | Ranged XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Ranged · Accurate | Black Dragon Bow | 1.097 | 1.053 – 1.278 | 0.814 – 5.764 | 493.6 | 94% / 2% | 17 | 0 | 0 – 0 | 596 Spectre Arrows | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | Black Dragon Bow | 1.121 | 1.078 – 1.31 | 0.827 – 6.257 | 504.4 | 93% / 2% | 14 | 0 | 0 – 0 | 583 Spectre Arrows | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | Black Dragon Bow | 1.114 | 1.071 – 1.301 | 0.823 – 6.915 | 501.2 | 93% / 1% | 6 | 0 | 0 – 0 | 587 Spectre Arrows | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | Black Dragon Bow | 2.079 | 1.994 – 2.401 | 1.562 – 5.998 | 467.6 | 93% / 2% | 57 | 0 | 0 – 0.1 | 628 Spectre Arrows | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | Black Dragon Bow | 2.105 | 2.023 – 2.438 | 1.577 – 6.595 | 473.6 | 93% / 3% | 30 | 0 | 0 – 0 | 621 Spectre Arrows | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | Black Dragon Bow | 2.507 | 2.395 – 2.866 | 1.897 – 6.154 | 451.2 | 93% / 3% | 72 | 0.1 | 0 – 0.1 | 648 Spectre Arrows | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | Black Dragon Bow | 3.061 | 2.93 – 3.517 | 2.311 – 7.365 | 459.1 | 92% / 3% | 38 | 0 | 0 – 0 | 638 Spectre Arrows | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | Black Dragon Bow | 2.499 | 2.399 – 2.867 | 1.892 – 5.936 | 449.8 | 9% / 4% | 212 | 0.1 | 0.1 – 0.2 | 650 Spectre Arrows | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | Black Dragon Bow | 3.362 | 3.222 – 3.826 | 2.553 – 6.26 | 432.3 | 92% / 4% | 139 | 0.1 | 0.1 – 0.1 | 671 Spectre Arrows | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | Black Dragon Bow | 2.97 | 2.844 – 3.399 | 2.254 – 6.638 | 445.5 | 9% / 6% | 267 | 0.2 | 0.1 – 0.2 | 655 Spectre Arrows | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | Black Dragon Bow | 5.342 | 5.196 – 5.831 | 4.327 – 7.292 | 300.5 | 9% / 7% | 395 | 0.2 | 0.2 – 0.3 | 832 Spectre Arrows | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | Black Dragon Bow | 3.572 | 3.448 – 4.046 | 2.768 – 6.369 | 401.8 | 89% / 5% | 285 | 0.2 | 0.1 – 0.3 | 708 Spectre Arrows | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | Black Dragon Bow | 3.383 | 3.24 – 3.853 | 2.577 – 7.435 | 435 | 9% / 5% | 151 | 0.1 | 0.1 – 0.1 | 668 Spectre Arrows | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | Black Dragon Bow | 5.367 | 5.218 – 6.017 | 4.155 – 8.167 | 371.6 | 89% / 6% | 363 | 0.2 | 0.2 – 0.3 | 746 Spectre Arrows | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | Black Dragon Bow | 4.235 | 4.125 – 4.791 | 3.283 – 7.078 | 381.2 | 86% / 12% | 1,724 | 1.1 | 0.8 – 1.5 | 734 Spectre Arrows | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | Black Dragon Bow | 5.149 | 4.996 – 5.71 | 4.145 – 7.53 | 331 | 82% / 11% | 2,546 | 1.6 | 1.2 – 2.2 | 795 Spectre Arrows | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | Black Dragon Bow | 5.388 | 5.241 – 5.903 | 4.321 – 7.388 | 323.3 | 9% / 8% | 988 | 0.6 | 0.5 – 0.9 | 805 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | Black Dragon Bow | 4.155 | 4.044 – 4.696 | 3.236 – 6.529 | 373.9 | 86% / 1% | 1,948 | 1.2 | 0.9 – 1.7 | 743 Spectre Arrows | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | Black Dragon Bow | 7.352 | 7.213 – 7.887 | 6.056 – 9.235 | 220.6 | 86% / 1% | 1,264 | 0.8 | 0.6 – 1.1 | 930 Spectre Arrows | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | Black Dragon Bow | 5.62 | 5.503 – 6.129 | 4.562 – 7.656 | 266.2 | 77% / 15% | 4,686 | 3 | 2.3 – 4 | 874 Spectre Arrows | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | Black Dragon Bow | 6.318 | 6.159 – 6.975 | 5.105 – 8.725 | 315.9 | 85% / 1% | 1,318 | 0.8 | 0.7 – 1.2 | 814 Spectre Arrows | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | Black Dragon Bow | 5.458 | 5.288 – 6.101 | 4.322 – 8.244 | 350.9 | 85% / 1% | 1,544 | 1 | 0.8 – 1.4 | 771 Spectre Arrows | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | Black Dragon Bow | 4.424 | 4.291 – 4.956 | 3.561 – 6.86 | 331.8 | 76% / 16% | 3,518 | 2.3 | 1.7 – 3.1 | 794 Spectre Arrows | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Accurate | Black Dragon Bow | 6.106 | 5.998 – 6.608 | 5.019 – 8.202 | 238.9 | 79% / 21% | 8,747 | 5.6 | 4.4 – 7.4 | 908 Spectre Arrows | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | Black Dragon Bow | 6.158 | 6.058 – 6.658 | 5.062 – 8.115 | 230.9 | 78% / 2% | 6,097 | 3.9 | 3.1 – 5.2 | 918 Spectre Arrows | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | Black Dragon Bow | 5.416 | 5.245 – 6.046 | 4.299 – 8.041 | 348.1 | 84% / 13% | 2,387 | 1.5 | 1.2 – 2.1 | 774 Spectre Arrows | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | Black Dragon Bow | 6.229 | 6.108 – 6.694 | 5.131 – 7.784 | 224.2 | 82% / 14% | 4,288 | 2.8 | 2.2 – 3.6 | 926 Spectre Arrows | 0 | Murkwoods |
| Treant | 36 | Ranged · Accurate | Black Dragon Bow | 4.102 | 4.679 – 5.884 | 3.684 – 7.992 | 147.7 | 85% / 21% | 4,235 | 2.7 | 2 – 3.4 | 1,019 Spectre Arrows | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | Black Dragon Bow | 6.077 | 5.957 – 6.516 | 5.042 – 7.621 | 202.6 | 78% / 16% | 9,844 | 6.3 | 5 – 8.3 | 952 Spectre Arrows | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | Black Dragon Bow | 5.522 | 5.432 – 5.934 | 4.561 – 7.031 | 216.1 | 74% / 15% | 5,938 | 3.8 | 3 – 5 | 936 Spectre Arrows | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Accurate | Black Dragon Bow | 7.05 | 6.878 – 7.496 | 5.835 – 8.555 | 211.5 | 89% / 14% | 6,507 | 4.2 | 3.3 – 5.5 | 941 Spectre Arrows | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | Black Dragon Bow | 2.251 | 2.374 – 2.781 | 1.955 – 8.315 | 67.5 | 81% / 15% | 4,992 | 3.2 | 2.3 – 4.1 | 1,117 Spectre Arrows | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | Black Dragon Bow | 6.598 | 6.473 – 7.058 | 5.486 – 8.177 | 185.6 | 74% / 23% | 12,114 | 7.8 | 6.1 – 10.2 | 973 Spectre Arrows | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | Black Dragon Bow | 5.428 | 5.335 – 5.792 | 4.528 – 6.835 | 162.8 | 67% / 17% | 10,146 | 6.5 | 5.1 – 8.5 | 1,001 Spectre Arrows | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | Black Dragon Bow | 7.129 | 7.003 – 7.691 | 5.865 – 9.117 | 237.6 | 81% / 15% | 4,044 | 2.6 | 2 – 3.4 | 909 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | Black Dragon Bow | 6.17 | 6.071 – 6.622 | 5.101 – 7.85 | 213.6 | 74% / 23% | 8,035 | 5.2 | 4.1 – 6.8 | 939 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | Black Dragon Bow | 6.395 | 6.28 – 6.801 | 5.323 – 7.868 | 179.9 | 78% / 17% | 6,730 | 4.3 | 3.4 – 5.6 | 980 Spectre Arrows | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | Black Dragon Bow | 6.249 | 6.135 – 6.703 | 5.195 – 7.91 | 187.5 | 72% / 24% | 9,647 | 6.2 | 4.9 – 8.1 | 971 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | Black Dragon Bow | 7.407 | 7.259 – 7.942 | 6.146 – 9.242 | 202 | 78% / 19% | 10,212 | 6.6 | 5.2 – 8.6 | 953 Spectre Arrows | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | Black Dragon Bow | 6.298 | 6.213 – 6.575 | 5.221 – 7.322 | 69.1 | 64% / 34% | 18,426 | 11.8 | 9.5 – 15.4 | 1,115 Spectre Arrows | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Accurate | Black Dragon Bow | 7.09 | 6.976 – 7.453 | 5.856 – 8.47 | 120.4 | 7% / 32% | 18,952 | 12.2 | 9.6 – 15.8 | 1,053 Spectre Arrows | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | Black Dragon Bow | 5.601 | 5.5 – 5.99 | 4.662 – 6.957 | 180 | 69% / 17% | 9,713 | 6.2 | 4.9 – 8.1 | 980 Spectre Arrows | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Accurate | Black Dragon Bow | 6.78 | 6.677 – 7.197 | 5.66 – 8.361 | 169.5 | 74% / 29% | 17,180 | 11.1 | 8.6 – 14.4 | 993 Spectre Arrows | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | Black Dragon Bow | 2.16 | 2.265 – 2.682 | 1.871 – 6.756 | 77.8 | 72% / 26% | 18,154 | 11.7 | 8.5 – 14.9 | 1,105 Spectre Arrows | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | Black Dragon Bow | 7.429 | 7.28 – 7.955 | 6.182 – 9.283 | 191 | 78% / 19% | 5,995 | 3.9 | 3 – 5 | 966 Spectre Arrows | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.226 | 3.636 – 4.669 | 2.925 – 6.136 | 115.2 | 85% / 17% | 6,542 | 4.2 | 3.1 – 5.3 | 883 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | Black Dragon Bow | 6.735 | 6.612 – 7.155 | 5.63 – 8.239 | 159.5 | 73% / 26% | 10,312 | 6.6 | 5.2 – 8.6 | 1,005 Spectre Arrows | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | Black Dragon Bow | 5.909 | 5.814 – 6.275 | 4.911 – 7.168 | 140 | 68% / 17% | 10,722 | 6.9 | 5.5 – 8.9 | 1,029 Spectre Arrows | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | Black Dragon Bow | 1.939 | 2.048 – 2.363 | 1.687 – 5.952 | 62.3 | 66% / 19% | 16,117 | 10.4 | 7.7 – 13.4 | 1,124 Spectre Arrows | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | Black Dragon Bow | 6.079 | 6.003 – 6.452 | 5.051 – 7.396 | 130.3 | 62% / 34% | 22,339 | 14.4 | 11.4 – 18.6 | 1,041 Spectre Arrows | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | Black Dragon Bow | 2.316 | 2.442 – 2.748 | 2.02 – 7.001 | 56.3 | 74% / 21% | 13,351 | 8.6 | 6.4 – 11.1 | 1,131 Spectre Arrows | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | Black Dragon Bow | 5.533 | 5.455 – 5.882 | 4.599 – 6.776 | 138.3 | 65% / 19% | 11,538 | 7.4 | 5.9 – 9.6 | 1,031 Spectre Arrows | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | Black Dragon Bow | 2.229 | 2.354 – 2.687 | 1.941 – 6.691 | 60.8 | 73% / 22% | 22,280 | 14.3 | 10.6 – 18.5 | 1,126 Spectre Arrows | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | Black Dragon Bow | 7.004 | 6.875 – 7.33 | 5.778 – 8.289 | 97 | 75% / 25% | 17,238 | 11.1 | 8.8 – 14.3 | 1,081 Spectre Arrows | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | Black Dragon Bow | 6.772 | 6.674 – 7.178 | 5.62 – 8.195 | 135.4 | 69% / 3% | 21,211 | 13.6 | 10.8 – 17.7 | 1,034 Spectre Arrows | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | Black Dragon Bow | 4.094 | 4.045 – 4.364 | 3.402 – 5.18 | 131.6 | 44% / 31% | 28,961 | 18.6 | 14.7 – 24.1 | 1,039 Spectre Arrows | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | Black Dragon Bow | 6.35 | 6.265 – 6.74 | 5.274 – 7.669 | 124.2 | 72% / 24% | 16,131 | 10.4 | 8.2 – 13.4 | 1,048 Spectre Arrows | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.257 | 2.233 – 2.397 | 1.874 – 2.779 | 72.5 | 31% / 21% | 19,426 | 12.5 | 10 – 16.3 | 926 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | Black Dragon Bow | 2.362 | 2.497 – 2.865 | 2.057 – 8.135 | 60.7 | 75% / 22% | 16,527 | 10.6 | 7.8 – 13.7 | 1,126 Spectre Arrows | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | Black Dragon Bow | 5.628 | 5.516 – 6.126 | 4.592 – 7.831 | 253.3 | 72% / 26% | 17,896 | 11.5 | 9 – 15.2 | 890 Spectre Arrows | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.98 | 4.495 – 5.694 | 3.596 – 7.535 | 106.6 | 84% / 22% | 9,721 | 6.2 | 4.7 – 7.9 | 891 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | Black Dragon Bow | 5.461 | 5.372 – 5.739 | 4.526 – 6.526 | 104.6 | 59% / 22% | 20,052 | 12.9 | 10.2 – 16.6 | 1,072 Spectre Arrows | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Accurate | Black Dragon Bow | 6.364 | 6.274 – 6.658 | 5.269 – 7.479 | 77.4 | 6% / 44% | 40,888 | 26.3 | 21 – 34.3 | 1,105 Spectre Arrows | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | Black Dragon Bow | 7.905 | 7.748 – 8.354 | 6.555 – 9.46 | 139.5 | 74% / 25% | 11,723 | 7.5 | 6 – 9.8 | 1,029 Spectre Arrows | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | Black Dragon Bow | 5.511 | 5.425 – 5.815 | 4.57 – 6.613 | 103.3 | 55% / 34% | 32,412 | 20.8 | 16.5 – 26.9 | 1,074 Spectre Arrows | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | Black Dragon Bow | 1.691 | 1.791 – 1.997 | 1.474 – 5.691 | 39 | 58% / 23% | 22,372 | 14.4 | 10.9 – 18.7 | 1,152 Spectre Arrows | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Accurate | Black Dragon Bow | 6.321 | 6.224 – 6.627 | 5.223 – 7.513 | 99.8 | 62% / 42% | 37,236 | 23.9 | 19 – 30.9 | 1,078 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.627 | 2.946 – 4.615 | 2.369 – 6.101 | 64.9 | 79% / 26% | 30,089 | 19.3 | 14.7 – 24.8 | 934 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | Black Dragon Bow | 8.215 | 8.072 – 8.583 | 6.762 – 9.639 | 92.4 | 73% / 25% | 19,660 | 12.6 | 10 – 16.3 | 1,087 Spectre Arrows | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | Black Dragon Bow | 6.456 | 6.345 – 6.754 | 5.32 – 7.653 | 95.3 | 7% / 32% | 24,218 | 15.6 | 12.3 – 20.1 | 1,084 Spectre Arrows | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 3.445 | 3.852 – 5.041 | 3.114 – 6.658 | 80.5 | 77% / 43% | 31,840 | 20.5 | 15.6 – 26.3 | 918 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.183 | 3.562 – 4.598 | 2.874 – 6.047 | 81.8 | 78% / 25% | 24,877 | 16 | 12.2 – 20.5 | 917 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Accurate | Black Dragon Bow | 5.191 | 5.712 – 7.18 | 4.66 – 9.264 | 74.2 | 76% / 31% | 28,307 | 18.2 | 13.9 – 23.4 | 1,109 Spectre Arrows | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | Black Dragon Bow | 2.091 | 2.2 – 2.426 | 1.815 – 5.434 | 30.9 | 53% / 26% | 32,890 | 21.1 | 16.7 – 27.6 | 1,162 Spectre Arrows | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | Black Dragon Bow | 2.974 | 3.116 – 3.446 | 2.572 – 8.511 | 43.9 | 71% / 28% | 27,498 | 17.7 | 13.5 – 23 | 1,146 Spectre Arrows | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | Black Dragon Bow | 2.334 | 2.456 – 2.707 | 2.023 – 6.409 | 34.4 | 57% / 41% | 39,804 | 25.6 | 19.9 – 33.4 | 1,158 Spectre Arrows | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | Black Dragon Bow | 7.721 | 7.577 – 8.105 | 6.369 – 9.169 | 115.8 | 7% / 29% | 23,832 | 15.3 | 12.1 – 19.8 | 1,058 Spectre Arrows | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | Black Dragon Bow | 5.136 | 5.065 – 5.342 | 4.21 – 5.952 | 42 | 57% / 39% | 39,235 | 25.2 | 20.2 – 33 | 1,149 Spectre Arrows | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | Black Dragon Bow | 5.443 | 5.375 – 5.697 | 4.512 – 6.38 | 72 | 57% / 34% | 46,779 | 30.1 | 24.1 – 39.2 | 1,112 Spectre Arrows | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | Black Dragon Bow | 2.869 | 3.003 – 3.321 | 2.484 – 8.386 | 40.4 | 7% / 29% | 29,723 | 19.1 | 14.6 – 24.9 | 1,151 Spectre Arrows | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.7 | 4.635 – 4.954 | 3.895 – 5.623 | 100.7 | 66% / 27% | 33,014 | 21.2 | 16.8 – 27.4 | 897 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Accurate | Black Dragon Bow | 5.294 | 5.234 – 5.542 | 4.401 – 6.162 | 56 | 49% / 55% | 68,049 | 43.8 | 35.2 – 56.9 | 1,131 Spectre Arrows | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.672 | 4.602 – 4.888 | 3.855 – 5.531 | 85.8 | 58% / 5% | 62,190 | 40 | 31.8 – 51.9 | 912 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 2.551 | 2.828 – 4.799 | 2.295 – 6.22 | 47.5 | 71% / 56% | 67,914 | 43.7 | 33.5 – 56.3 | 952 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.681 | 4.617 – 4.904 | 3.87 – 5.544 | 81.3 | 57% / 52% | 61,303 | 39.4 | 31.4 – 51.3 | 917 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Accurate | Black Dragon Bow | 5.695 | 5.621 – 5.964 | 4.721 – 6.671 | 70.2 | 54% / 5% | 63,316 | 40.7 | 32.6 – 53 | 1,114 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.02 | 3.973 – 4.215 | 3.337 – 4.722 | 65.4 | 54% / 33% | 43,202 | 27.8 | 22.3 – 36.1 | 933 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | Black Dragon Bow | 7.408 | 7.29 – 7.718 | 6.117 – 8.675 | 83.3 | 66% / 33% | 28,953 | 18.6 | 14.8 – 24.2 | 1,098 Spectre Arrows | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.964 | 3.925 – 4.157 | 3.303 – 4.663 | 59.3 | 54% / 35% | 55,274 | 35.5 | 28.6 – 46.1 | 940 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.817 | 2.788 – 2.956 | 2.322 – 3.285 | 29.7 | 37% / 31% | 47,182 | 30.3 | 24.4 – 39.7 | 970 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 1.662 | 1.831 – 4.268 | 1.489 – 5.51 | 27.4 | 68% / 4% | 52,432 | 33.7 | 25.9 – 43.2 | 972 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.742 | 4.682 – 4.966 | 3.931 – 5.573 | 73.5 | 65% / 31% | 41,230 | 26.5 | 21.2 – 34.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | Black Dragon Bow | 7.398 | 7.29 – 7.699 | 6.13 – 8.575 | 75.7 | 65% / 34% | 33,452 | 21.5 | 17.2 – 28.1 | 1,107 Spectre Arrows | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | Black Dragon Bow | 6.255 | 6.181 – 6.53 | 5.206 – 7.291 | 60.5 | 66% / 37% | 53,762 | 34.6 | 27.8 – 44.9 | 1,126 Spectre Arrows | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | Black Dragon Bow | 7.255 | 7.148 – 7.552 | 6.018 – 8.437 | 66.6 | 64% / 36% | 35,322 | 22.7 | 18.2 – 29.5 | 1,118 Spectre Arrows | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.203 | 4.162 – 4.4 | 3.502 – 4.897 | 59.4 | 56% / 37% | 67,080 | 43.1 | 34.7 – 56 | 940 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | Black Dragon Bow | 7.061 | 6.975 – 7.36 | 5.805 – 8.209 | 50.8 | 63% / 36% | 37,744 | 24.3 | 19.5 – 31.6 | 1,138 Spectre Arrows | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 0.818 | 0.904 – 3.713 | 0.727 – 4.888 | 5.3 | 63% / 49% | 59,248 | 38.1 | 30.6 – 49.5 | 995 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | Black Dragon Bow | 6.432 | 6.369 – 6.73 | 5.357 – 7.491 | 58.5 | 57% / 43% | 52,853 | 34 | 27.3 – 44.2 | 1,128 Spectre Arrows | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | Storm Lynx 2H Crossbow | 5.585 | 5.486 – 5.811 | 4.563 – 6.48 | 19.1 | 65% / 51% | 55,458 | 35.6 | 28.9 – 46.8 | 980 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Accurate | Black Dragon Bow | 4.041 | 3.995 – 4.207 | 3.313 – 4.7 | 28 | 38% / 64% | 98,553 | 63.4 | 51 – 82.9 | 1,166 Spectre Arrows | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | Black Dragon Bow | 6.816 | 6.722 – 7.098 | 5.645 – 7.928 | 76.7 | 66% / 59% | 90,107 | 57.9 | 46.3 – 75.6 | 1,106 Spectre Arrows | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | Black Dragon Bow | 2.587 | 2.688 – 2.985 | 2.239 – 6.607 | 25 | 54% / 46% | 64,210 | 41.3 | 32.8 – 53.9 | 1,169 Spectre Arrows | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | Black Dragon Bow | 7.332 | 7.225 – 7.643 | 6.049 – 8.518 | 57.4 | 66% / 45% | 82,200 | 52.9 | 42.5 – 68.7 | 1,130 Spectre Arrows | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 0.505 | 0.559 – 3.685 | 0.449 – 4.851 | 3 | 62% / 47% | 97,960 | 63 | 50.6 – 81.8 | 997 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | Black Dragon Bow | 2.777 | 2.882 – 3.199 | 2.406 – 7.187 | 27.8 | 59% / 43% | 54,817 | 35.2 | 27.9 – 46 | 1,166 Spectre Arrows | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Accurate | Black Dragon Bow | 3.982 | 4.37 – 5.482 | 3.568 – 7.084 | 40.3 | 61% / 58% | 81,946 | 52.7 | 41.7 – 68.3 | 1,151 Spectre Arrows | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | Black Dragon Bow | 4.782 | 4.722 – 4.984 | 3.926 – 5.554 | 48.9 | 5% / 42% | 62,722 | 40.3 | 32.4 – 52.7 | 1,140 Spectre Arrows | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | Black Dragon Bow | 5.714 | 5.643 – 5.932 | 4.687 – 6.64 | 34.3 | 51% / 49% | 79,547 | 51.1 | 41.1 – 67.2 | 1,158 Spectre Arrows | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.449 | 3.404 – 3.593 | 2.834 – 4.019 | 29.6 | 42% / 63% | 105,944 | 68.1 | 54.8 – 89.2 | 970 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.64 | 3.592 – 3.779 | 2.985 – 4.223 | 31.2 | 5% / 76% | 160,710 | 103.3 | 83.1 – 135.4 | 968 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Accurate | Black Dragon Bow | 3.569 | 3.918 – 5.68 | 3.197 – 7.34 | 34.9 | 64% / 57% | 102,322 | 65.8 | 51.8 – 85.1 | 1,157 Spectre Arrows | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | Black Dragon Bow | 3.131 | 3.246 – 3.581 | 2.702 – 6.246 | 18.8 | 5% / 5% | 27,530 | 17.7 | 14.2 – 23.1 | 1,177 Spectre Arrows | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 5.996 | 5.917 – 6.255 | 4.987 – 6.989 | 61.7 | 76% / 66% | 130,567 | 83.9 | 67.5 – 108.9 | 937 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | Black Dragon Bow | 4.529 | 4.473 – 4.712 | 3.719 – 5.266 | 34 | 48% / 44% | 101,686 | 65.4 | 52.5 – 85.8 | 1,158 Spectre Arrows | 0 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 1.002 | 1.106 – 3.689 | 0.894 – 4.818 | 10.3 | 6% / 49% | 86,138 | 55.4 | 43.5 – 71.6 | 990 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | Black Dragon Bow | 4.714 | 4.662 – 4.919 | 3.885 – 5.492 | 30.3 | 52% / 51% | 104,696 | 67.3 | 54.1 – 88.2 | 1,163 Spectre Arrows | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | Storm Lynx 2H Crossbow | 1.569 | 1.812 – 2.656 | 1.45 – 3.607 | 5.6 | 58% / 53% | 113,037 | 72.7 | 58.6 – 95 | 994 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | Black Dragon Bow | 2.898 | 2.992 – 3.298 | 2.489 – 4.833 | 9.5 | 43% / 59% | 106,300 | 68.3 | 55.2 – 89.3 | 1,188 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | Black Dragon Bow | 2.725 | 2.83 – 3.148 | 2.359 – 6.75 | 25.6 | 56% / 44% | 73,010 | 46.9 | 37.4 – 61.3 | 1,169 Spectre Arrows | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | Black Dragon Bow | 6.882 | 6.792 – 7.166 | 5.648 – 7.983 | 44.2 | 62% / 52% | 108,081 | 69.5 | 55.8 – 91 | 1,146 Spectre Arrows | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Accurate | Black Dragon Bow | 3.159 | 3.114 – 3.293 | 2.58 – 3.667 | 19.2 | 31% / 69% | 135,377 | 87 | 70.5 – 114.1 | 1,176 Spectre Arrows | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | Storm Lynx 2H Crossbow | 5.845 | 5.772 – 6.101 | 4.813 – 6.794 | 49.1 | 76% / 66% | 150,880 | 97 | 77.9 – 126.7 | 950 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | Black Dragon Bow | 3.135 | 3.089 – 3.269 | 2.561 – 3.637 | 19.1 | 34% / 53% | 107,204 | 68.9 | 55.8 – 90.4 | 1,177 Spectre Arrows | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | Storm Lynx 2H Crossbow | 5.286 | 5.218 – 5.504 | 4.338 – 6.132 | 43.9 | 62% / 53% | 92,995 | 59.8 | 48 – 78.3 | 955 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | Black Dragon Bow | 4.303 | 4.24 – 4.474 | 3.513 – 4.992 | 23.5 | 48% / 54% | 116,401 | 74.8 | 60.4 – 98 | 1,171 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.56 | 2.524 – 2.669 | 2.092 – 2.978 | 19.4 | 36% / 5% | 114,248 | 73.5 | 59.5 – 96.3 | 980 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Accurate | Black Dragon Bow | 2.876 | 2.829 – 2.996 | 2.349 – 3.337 | 14.8 | 29% / 71% | 144,101 | 92.6 | 74.9 – 121.6 | 1,182 Spectre Arrows | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.472 | 2.433 – 2.577 | 2.02 – 2.87 | 16.3 | 35% / 51% | 119,826 | 77 | 62.3 – 101.2 | 983 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.038 | 2.994 – 3.156 | 2.479 – 3.524 | 24.9 | 43% / 45% | 110,732 | 71.2 | 57.3 – 93.1 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.75 | 2.708 – 2.867 | 2.247 – 3.19 | 18.1 | 35% / 69% | 150,381 | 96.7 | 78.2 – 126.8 | 982 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.978 | 4.915 – 5.165 | 4.082 – 5.775 | 32.8 | 59% / 56% | 110,744 | 71.2 | 57.2 – 93.4 | 966 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | Black Dragon Bow | 3.343 | 3.292 – 3.485 | 2.732 – 3.878 | 18.6 | 34% / 63% | 133,671 | 85.9 | 69.5 – 112.7 | 1,177 Spectre Arrows | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Accurate | Black Dragon Bow | 2.432 | 2.382 – 2.516 | 1.976 – 2.822 | 3.3 | 25% / 76% | 151,558 | 97.4 | 78.6 – 127.4 | 1,196 Spectre Arrows | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | Black Dragon Bow | 5.342 | 5.27 – 5.544 | 4.357 – 6.189 | 28.6 | 5% / 52% | 105,557 | 67.9 | 54.6 – 88.8 | 1,165 Spectre Arrows | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.822 | 2.793 – 2.954 | 2.327 – 3.298 | 21.6 | 41% / 46% | 119,666 | 76.9 | 62.1 – 100.8 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.491 | 4.41 – 4.671 | 3.668 – 5.21 | 15.6 | 55% / 63% | 112,053 | 72 | 58.3 – 94.6 | 984 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | Storm Lynx 2H Crossbow | 3.312 | 3.264 – 3.441 | 2.703 – 3.842 | 24.3 | 48% / 46% | 120,936 | 77.8 | 62.6 – 101.7 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.561 | 2.535 – 2.682 | 2.113 – 2.992 | 22.2 | 33% / 7% | 199,378 | 128.2 | 103.5 – 167.9 | 977 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | Storm Lynx 2H Crossbow | 0 | 0 – 2.336 | 0 – 3.064 | — | 41% / 64% |  |  | 63.9 – 106.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 0.633 | 0.7 – 1.803 | 0.563 – 2.387 | 4.9 | 31% / 57% | 126,453 | 81.3 | 65.5 – 106 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Accurate | Black Dragon Bow | 2.594 | 2.546 – 2.699 | 2.109 – 3.009 | 5.6 | 26% / 73% | 141,223 | 90.8 | 73.3 – 118.8 | 1,193 Spectre Arrows | 0 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | Black Dragon Bow | 4.433 | 4.378 – 4.604 | 3.62 – 5.142 | 25.6 | 41% / 58% | 89,467 | 57.5 | 46.3 – 75.2 | 1,169 Spectre Arrows | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | Black Dragon Bow | 2.781 | 2.743 – 2.899 | 2.273 – 3.23 | 16.9 | 31% / 57% | 144,767 | 93.1 | 75.3 – 122.2 | 1,179 Spectre Arrows | 0 | Storm Valley |
| Storm Lynx | 92 | Ranged · Accurate | Black Dragon Bow | 2.731 | 2.693 – 2.848 | 2.232 – 3.172 | 17.6 | 27% / 72% | 156,902 | 100.9 | 81.6 – 132.4 | 1,178 Spectre Arrows | 0 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | Black Dragon Bow | 2.606 | 2.571 – 2.716 | 2.128 – 3.027 | 15 | 26% / 69% | 176,922 | 113.7 | 92 – 149.3 | 1,182 Spectre Arrows | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | Black Dragon Bow | 3.844 | 3.778 – 3.999 | 3.138 – 4.46 | 22.8 | 43% / 59% | 132,255 | 85 | 68.6 – 111.3 | 1,172 Spectre Arrows | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.305 | 2.28 – 2.411 | 1.899 – 2.694 | 20.4 | 33% / 53% | 120,644 | 77.6 | 62.7 – 101.7 | 979 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 2.112 | 2.343 – 3.862 | 1.892 – 5.084 | 21.7 | 59% / 69% | 134,621 | 86.5 | 68.7 – 112.4 | 978 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 2.442 | 2.699 – 4.64 | 2.188 – 6.027 | 24.5 | 64% / 53% | 95,003 | 61.1 | 48.3 – 79 | 975 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | Black Dragon Bow | 4.296 | 4.232 – 4.463 | 3.506 – 4.981 | 24.3 | 4% / 6% | 139,930 | 90 | 72.5 – 117.7 | 1,170 Spectre Arrows | 0 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | Black Dragon Bow | 3.682 | 3.613 – 3.829 | 3.004 – 4.268 | 13 | 42% / 58% | 120,474 | 77.5 | 62.6 – 101.6 | 1,184 Spectre Arrows | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 1.062 | 1.171 – 3.439 | 0.947 – 4.487 | 10.3 | 59% / 54% | 114,808 | 73.8 | 58.5 – 95.5 | 990 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | Storm Lynx 2H Crossbow | 1.483 | 1.636 – 4.002 | 1.327 – 5.227 | 14 | 61% / 68% | 133,959 | 86.1 | 68 – 111.6 | 986 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | Storm Lynx 2H Crossbow | 1.899 | 2.094 – 4.508 | 1.701 – 5.896 | 16.5 | 63% / 54% | 79,502 | 51.1 | 40.3 – 66.3 | 983 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | Storm Lynx 2H Crossbow | 2.233 | 2.195 – 2.322 | 1.821 – 2.587 | 11.6 | 32% / 55% | 144,973 | 93.2 | 75.3 – 122.1 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.62 | 4.566 – 4.815 | 3.789 – 5.384 | 28.3 | 56% / 59% | 132,069 | 84.9 | 68.3 – 111.1 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | Black Dragon Bow | 2.494 | 2.452 – 2.591 | 2.032 – 2.888 | 10.4 | 26% / 7% | 137,831 | 88.6 | 71.6 – 116 | 1,187 Spectre Arrows | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | Storm Lynx 2H Crossbow | 4.67 | 4.6 – 4.858 | 3.813 – 5.418 | 23.1 | 55% / 6% | 117,304 | 75.4 | 60.8 – 98.7 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | Black Dragon Bow | 3.548 | 3.47 – 3.67 | 2.88 – 4.111 | 1.7 | 34% / 67% | 81,190 | 52.2 | 42.1 – 68.2 | 1,198 Spectre Arrows | 0 | Kraken's Domain (dungeon) |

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
