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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Bảng không xếp hạng: bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, stance).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`.

### Mốc 1

320 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Stone Sword | 0.384 | 0.377 – 0.418 | 0.314 – 0.546 | 247 | 55% / 51% | 2,578 | 222.1 | 173.1 – 292.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Stone Sword | 0.425 | 0.415 – 0.466 | 0.344 – 0.612 | 273.3 | 6% / 61% | 3,350 | 288.6 | 224.5 – 381.8 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Stone Sword | 0.278 | 0.274 – 0.299 | 0.232 – 0.376 | 178.7 | 4% / 82% | 5,598 | 482.3 | 379.3 – 629.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Stone Sword | 0.31 | 0.306 – 0.329 | 0.257 – 0.385 | 99.5 | 33% / 65% | 7,514 | 647.3 | 513.4 – 834.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Stone Sword | 0.444 | 0.438 – 0.473 | 0.369 – 0.56 | 142.6 | 47% / 73% | 6,069 | 522.8 | 414 – 677.9 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Stone Sword | 0.36 | 0.355 – 0.381 | 0.298 – 0.433 | 92.7 | 36% / 71% | 7,624 | 656.8 | 520.4 – 847.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Stone Sword | 0.157 | 0.156 – 0.166 | 0.13 – 0.186 | 33.7 | 16% / 88% | 14,782 | 1,273.4 | 1,023.2 – 1,650 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Stone Sword | 0.144 | 0.144 – 0.153 | 0.12 – 0.173 | 37.2 | 18% / 79% | 18,739 | 1,614.3 | 1,296 – 2,117.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Stone Sword | 0.199 | 0.197 – 0.209 | 0.164 – 0.235 | 36.5 | 24% / 77% | 11,689 | 1,007 | 808.5 – 1,321 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Stone Sword | 0.182 | 0.181 – 0.192 | 0.15 – 0.217 | 38.9 | 22% / 86% | 23,591 | 2,032.3 | 1,631.3 – 2,642.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Stone Sword | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 4.8 | 17% / 84% | 18,822 | 1,621.5 | 1,308.1 – 2,117 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Stone Sword | 0.107 | 0.106 – 0.112 | 0.088 – 0.125 | 17.2 | 13% / 81% | 20,326 | 1,751 | 1,416.7 – 2,298.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Stone Sword | 0.051 | 0.051 – 0.053 | 0.042 – 0.06 | 9.4 | 7% / 91% | 28,866 | 2,486.8 | 2,008.3 – 3,192.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Stone Sword | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 3.8 | 6% / 92% | 41,835 | 3,604 | 2,906.7 – 4,635.1 |  | 249.4 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Stone Sword | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 10.2 | 11% / 89% | 63,697 | 5,487.4 | 4,432.8 – 7,103.6 |  | 402.73 | Slime Forest |
| Bee | 23 | Slash | Stone Sword | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 6.7 | 1% / 9% | 98,382 | 8,475.4 | 6,840.2 – 10,928.6 |  | 621.62 | Stinging Nest |
| Undead Farmer | 23 | Slash | Stone Sword | 0.078 | 0.077 – 0.082 | 0.064 – 0.091 | 6.7 | 1% / 86% | 35,488 | 3,057.2 | 2,467.4 – 3,985 |  | 175.28 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Stone Sword | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 4.8 | 6% / 87% | 62,476 | 5,382.2 | 4,341.9 – 7,017.6 |  | 390.35 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Stone Sword | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.5 | 4% / 93% | 59,146 | 5,095.3 | 4,106.4 – 6,548.2 |  | 370.68 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Stone Sword | 0.045 | 0.045 – 0.047 | 0.037 – 0.053 | 3.1 | 8% / 91% | 109,786 | 9,457.9 | 7,626.8 – 12,205.7 |  | 705.1 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Stone Sword | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 1.2 | 3% / 93% | 64,494 | 5,556.1 | 4,478.4 – 7,139.1 |  | 414.22 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Stone Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 1.5 | 3% / 93% | 79,778 | 6,872.7 | 5,540.1 – 8,831.2 |  | 508.18 | Slime Forest |
| Bug Swarm | 32 | Slash | Stone Sword | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 4.8 | 8% / 91% | 74,130 | 6,386.2 | 5,151.9 – 8,222.4 |  | 463.77 | Green Mangroves |
| Giant Hornet | 33 | Slash | Stone Sword | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 1.9 | 7% / 91% | 127,566 | 10,989.6 | 8,859.6 – 14,138.2 |  | 835.9 | Stinging Nest |
| Carrion Crow | 36 | Slash | Stone Sword | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 2 | 7% / 92% | 87,559 | 7,543.1 | 6,081.1 – 9,704.1 |  | 571.91 | Toxic Bog |
| Creeper Vines | 36 | Slash | Stone Sword | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 1.1 | 3% / 93% | 79,392 | 6,839.4 | 5,512.8 – 8,756.8 |  | 520.15 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Stone Sword | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.9 | 4% / 89% | 69,257 | 5,966.3 | 4,808.8 – 7,715.1 |  | 448.56 | Murkwoods |
| Treant | 36 | Slash | Stone Sword | 0 | 0 – 0.039 | 0 – 0.052 | — | 1% / 92% |  |  | 3,360.9 – 5,353.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Stone Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.6 | 3% / 9% | 133,244 | 11,478.7 | 9,251.2 – 14,847.1 |  | 861.91 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Stone Sword | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 1.1 | 5% / 9% | 87,991 | 7,580.3 | 6,109.9 – 9,800.7 |  | 566.3 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Stone Sword | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 1 | 6% / 9% | 99,177 | 8,543.9 | 6,886.4 – 11,047.4 |  | 596.41 | Silted Oasis |
| Will O Wisp | 41 | Slash | Stone Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.3 | 2% / 94% | 86,767 | 7,474.8 | 6,023.6 – 9,547.1 |  | 568.09 | Misty Thicket |
| Siltspinner | 42 | Slash | Stone Sword | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 1.1 | 7% / 92% | 126,032 | 10,857.4 | 8,751.4 – 13,970.2 |  | 721.36 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.5 | 3% / 91% | 120,150 | 10,350.7 | 8,341.7 – 13,390.3 |  | 741.6 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.3 | 2% / 94% | 84,183 | 7,252.2 | 5,844.5 – 9,261.5 |  | 549.01 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Stone Sword | 0.029 | 0.028 – 0.029 | 0.023 – 0.033 | 1.4 | 7% / 92% | 88,511 | 7,625 | 6,146.4 – 9,810.6 |  | 577.69 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Stone Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.5 | 3% / 9% | 80,025 | 6,894 | 5,556 – 8,918.4 |  | 524.78 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Stone Sword | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 1.1 | 6% / 92% | 96,308 | 8,296.8 | 6,687.4 – 10,675.4 |  | 620.65 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 94% | 161,582 | 13,920 | 11,217.7 – 17,744.9 |  | 987.62 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Stone Sword | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.3 | 5% / 93% | 114,631 | 9,875.2 | 7,958.3 – 12,701.9 |  | 686.49 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Stone Sword | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.4 | 4% / 93% | 127,993 | 11,026.3 | 8,886.1 – 14,189.2 |  | 766.51 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Stone Sword | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.6 | 3% / 91% | 112,836 | 9,720.6 | 7,834.1 – 12,574 |  | 692.41 | Green Mangroves |
| Sea Griffin | 45 | Slash | Stone Sword | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.7 | 5% / 92% | 139,043 | 11,978.3 | 9,654 – 15,413.4 |  | 773.18 | Sea Cliffside |
| Spitterfish | 45 | Slash | Stone Sword | 0.023 | 0.023 – 0.025 | 0.019 – 0.028 | 1.2 | 6% / 92% | 147,990 | 12,749 | 10,275.2 – 16,403.9 |  | 862 | Crescent Lake |
| Toxic Moth | 45 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 2% / 94% | 91,611 | 7,892.1 | 6,359.9 – 10,056.7 |  | 589.6 | Toxic Bog |
| Oak Treant | 46 | Slash | Stone Sword | 0 | 0 – 0.018 | 0 – 0.023 | — | 6% / 91% |  |  | 4,706.4 – 7,503 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Stone Sword | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.8 | 6% / 93% | 88,969 | 7,664.5 | 6,177.4 – 9,862.4 |  | 580.68 | Murkwoods |
| Silt Scuttler | 47 | Slash | Stone Sword | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.4 | 4% / 91% | 114,476 | 9,861.9 | 7,947.8 – 12,716.7 |  | 639.42 | Silted Oasis |
| Sailfish | 48 | Slash | Stone Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.4 | 3% / 91% | 147,210 | 12,681.9 | 10,220 – 16,350.4 |  | 853.73 | Crescent Lake |
| Plaguewing | 50 | Slash | Stone Sword | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.6 | 5% / 93% | 139,298 | 12,000.2 | 9,671.3 – 15,432.7 |  | 820.18 | Toxic Bog |
| Spirit Stag | 50 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 2% / 91% | 105,136 | 9,057.2 | 7,298.9 – 11,655.5 |  | 653.85 | Misty Thicket |
| Wolf | 50 | Slash | Stone Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 3% / 91% | 109,243 | 9,411 | 7,584.3 – 12,112.3 |  | 694.86 | Towering Divide |
| Nightfang Fish | 51 | Slash | Stone Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.3 | 2% / 91% | 167,076 | 14,393.3 | 11,599 – 18,522.3 |  | 892.39 | Crescent Lake |
| Wyvern | 51 | Slash | Stone Sword | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.2 | 3% / 92% | 119,965 | 10,334.8 | 8,328.5 – 13,299.6 |  | 722.92 | Dragon's Pass |
| Harpy | 52 | Slash | Stone Sword | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.6 | 5% / 93% | 147,956 | 12,746.1 | 10,272.5 – 16,401.8 |  | 880.49 | Towering Divide |
| Silt Mosquito | 52 | Slash | Stone Sword | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.6 | 3% / 93% | 192,680 | 16,599 | 13,377.7 – 21,359.8 |  | 1,006.42 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Stone Sword | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.2 | 2% / 92% | 121,472 | 10,464.6 | 8,433.1 – 13,466.8 |  | 749.76 | Murkwoods |
| Sea Pelican | 53 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 91% | 157,226 | 13,544.7 | 10,914.9 – 17,430.9 |  | 780.53 | Sea Cliffside |
| Culfish | 54 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 1% / 94% | 162,908 | 14,034.2 | 11,309.4 – 17,859.2 |  | 875.99 | Crescent Lake |
| Gas Ball | 54 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.3 | 1% / 94% | 191,187 | 16,470.4 | 13,273.1 – 20,940.5 |  | 985.38 | Blackstone Basin |
| Willow Treant | 54 | Slash | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 6,759.9 – 10,779.6 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 92% | 155,066 | 13,358.7 | 10,765.3 – 17,191.1 |  | 862.28 | Towering Divide |
| Green Dragon | 55 | Slash | Stone Sword | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.2 | 3% / 93% | 177,942 | 15,329.3 | 12,353.4 – 19,665 |  | 885.31 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 94% | 111,717 | 9,624.2 | 7,755.6 – 12,240.9 |  | 678.74 | Murkwoods |
| SeaGullwing | 56 | Slash | Stone Sword | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 3% / 93% | 187,399 | 16,144.1 | 13,010.4 – 20,745.2 |  | 924.25 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Stone Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.3 | 3% / 92% | 152,786 | 13,162.2 | 10,606.9 – 16,938.1 |  | 789.21 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Stone Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.3 | 3% / 93% | 167,508 | 14,430.5 | 11,629.2 – 18,523.6 |  | 826.14 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Stone Sword | 0 | 0 – 0.011 | 0 – 0.014 | — | 4% / 92% |  |  | 12,337.2 – 19,672.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 94% | 172,527 | 14,862.9 | 11,977 – 18,898.2 |  | 804.66 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Stone Sword | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 3% / 92% | 127,161 | 10,954.7 | 8,828 – 14,097.4 |  | 713.44 | Desert Plains |
| Stone Elemental | 60 | Slash | Stone Sword | 0 | 0 – 0.017 | 0 – 0.022 | — | 5% / 93% |  |  | 9,020.9 – 14,383.1 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Stone Sword | 0 | 0 – 0.01 | 0 – 0.013 | — | 3% / 92% |  |  | 10,644.2 – 16,972.9 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.006 | — | 2% / 94% |  |  | 12,630.5 – 20,142.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.2 | 2% / 92% | 190,415 | 16,403.9 | 13,219 – 21,110.2 |  | 880.63 | Mausoleum |
| Phantasm Orb | 62 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 94% | 193,701 | 16,687 | 13,447 – 21,203.5 |  | 897.71 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Stone Sword | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.3 | 4% / 93% | 167,202 | 14,404.1 | 11,607.8 – 18,463.8 |  | 774.9 | Mausoleum |
| Sea Pegasus | 62 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1% / 94% | 177,732 | 15,311.2 | 12,338.4 – 19,453.7 |  | 813.4 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 155,831 | 13,424.6 | 10,818 – 17,276.4 |  | 817.58 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 92% | 217,783 | 18,761.6 | 15,118.9 – 24,144.6 |  | 998.78 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1% / 94% | 198,795 | 17,125.8 | 13,800.5 – 21,752.8 |  | 906.01 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Stone Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 2% / 92% | 196,162 | 16,899 | 13,618 – 21,747.4 |  | 959.08 | Towering Divide |
| Blue Dragon | 65 | Slash | Stone Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 93% | 214,198 | 18,452.8 | 14,870.2 – 23,585.3 |  | 948.41 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Stone Sword | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 3% / 93% | 221,299 | 19,064.5 | 15,363.4 – 24,367.5 |  | 958.26 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Stone Sword | 0 | 0 – 0.013 | 0 – 0.017 | — | 4% / 94% |  |  | 13,897.3 – 22,160.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Stone Sword | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.2 | 3% / 94% | 208,456 | 17,958 | 14,471.7 – 22,942.7 |  | 940.22 | Desert Plains |
| Young Black Dragon | 66 | Slash | Stone Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 3% / 93% | 221,366 | 19,070.2 | 15,367.9 – 24,414 |  | 908.9 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 93% | 198,285 | 17,081.9 | 13,765.2 – 21,983 |  | 833.38 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 170,577 | 14,694.9 | 11,841.6 – 18,651.4 |  | 802.34 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 93% | 239,060 | 20,594.5 | 16,595.8 – 26,503.5 |  | 1,031.01 | Desert Plains |
| Sea Drake | 70 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 92% | 220,126 | 18,963.4 | 15,281.3 – 24,404.6 |  | 949.36 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Stone Sword | 0 | 0 – 0.011 | 0 – 0.014 | — | 3% / 93% |  |  | 12,792.6 – 20,399.6 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 93% | 202,947 | 17,483.5 | 14,089 – 22,499.7 |  | 902.28 | Glowing Depths |
| Glowsquid | 72 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 184,619 | 15,904.6 | 12,816.4 – 20,182.3 |  | 862.88 | Glowing Depths |
| Glowing Eel | 73 | Slash | Stone Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 93% | 214,913 | 18,514.3 | 14,919.7 – 23,826.2 |  | 943.86 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 185,858 | 16,011.3 | 12,902.4 – 20,314.7 |  | 865 | Glowing Depths |
| Sand Drake | 73 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 93% | 272,320 | 23,459.9 | 18,904.8 – 30,184.3 |  | 1,072.39 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 188,910 | 16,274.2 | 13,114.2 – 20,645.7 |  | 870 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Stone Sword | 0 | 0 – 0.009 | 0 – 0.012 | — | 3% / 93% |  |  | 11,307.4 – 18,032.5 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 222,958 | 19,207.4 | 15,477.9 – 24,351.3 |  | 917.2 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 190,994 | 16,453.7 | 13,258.8 – 20,844.7 |  | 874.09 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Stone Sword | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 246,572 | 21,241.7 | 17,117.4 – 27,078.5 |  | 991.3 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Stone Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 253,854 | 21,869.1 | 17,623.2 – 27,869.7 |  | 1,090.45 | Windy Plains |
| Sand Sentinel | 77 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 244,819 | 21,090.7 | 16,995.5 – 26,733.5 |  | 941.22 | Sea of Sand |
| Wind Elemental | 78 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 328,069 | 28,262.5 | 22,774.7 – 35,821.6 |  | 1,135.75 | Windy Plains |
| Baby Wurm | 79 | Slash | Stone Sword | 0 | 0 – 0.009 | 0 – 0.011 | — | 3% / 93% |  |  | 19,181.4 – 30,589.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Stone Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 221,724 | 19,101.1 | 15,392.2 – 24,218.9 |  | 915.67 | Dreary Barrens |
| Nightwing | 79 | Slash | Stone Sword | 0 | 0 – 0.014 | 0 – 0.018 | — | 4% / 94% |  |  | 14,734.7 – 23,496.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 93% | 216,745 | 18,672.2 | 15,046.7 – 24,019.8 |  | 900.34 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 280,359 | 24,152.4 | 19,462.6 – 30,606.2 |  | 1,000.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Stone Sword | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 259,718 | 22,374.2 | 18,030 – 28,493.9 |  | 926.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 302,827 | 26,088 | 21,022.5 – 33,128.1 |  | 1,078.93 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Stone Sword | 0 | 0 – 0.013 | 0 – 0.018 | — | 4% / 94% |  |  | 18,529.3 – 29,547.4 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 274,008 | 23,605.3 | 19,021.8 – 29,910.1 |  | 967.96 | Moonscarred Crater |
| Zephyr | 81 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1% / 94% | 315,041 | 27,140.2 | 21,870.5 – 34,558.5 |  | 1,158.07 | Windy Plains |
| Elder Vampire | 82 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 327,007 | 28,171 | 22,701.1 – 36,206.8 |  | 1,122.69 | Dreary Barrens |
| Scar Golem | 82 | Slash | Stone Sword | 0 | 0 – 0.008 | 0 – 0.011 | — | 3% / 93% |  |  | 16,005 – 25,523.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 93% | 286,950 | 24,720.2 | 19,920.4 – 31,688.9 |  | 942.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 19,377.8 – 30,903.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 94% | 296,657 | 25,556.5 | 20,594 – 32,359.6 |  | 985.77 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 276,334 | 23,805.7 | 19,183.3 – 30,174.5 |  | 969.58 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 357,212 | 30,773.1 | 24,797.8 – 38,987 |  | 1,157.17 | Windy Plains |
| Black Dragon | 85 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 94% | 294,314 | 25,354.6 | 20,431.6 – 32,263.9 |  | 953.42 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Stone Sword | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 354,193 | 30,513 | 24,588.4 – 38,828 |  | 1,190.36 | Windy Plains |
| Blood Imp | 86 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 279,110 | 24,044.8 | 19,376 – 30,803.3 |  | 1,082.95 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 298,602 | 25,724 | 20,729.1 – 32,584.5 |  | 959.76 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Stone Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 295,371 | 25,445.7 | 20,504.9 – 32,583.7 |  | 949.38 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 314,390 | 27,084.1 | 21,825.2 – 34,704.9 |  | 1,048.07 | Bloodlands |
| Emerald Dragon | 88 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 301,451 | 25,969.4 | 20,927 – 33,030.9 |  | 958.44 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 319,656 | 27,537.8 | 22,190.7 – 35,272.5 |  | 1,021.06 | Bloodlands |
| Drowned Crewman | 89 | Slash | Stone Sword | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 337,718 | 29,093.8 | 23,444.6 – 37,341.4 |  | 1,062.26 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 94% | 322,608 | 27,792 | 22,395.7 – 35,340.2 |  | 1,028.89 | Bloodlands |
| Blood Summoner | 90 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 326,459 | 28,123.8 | 22,662.9 – 35,615.9 |  | 1,034.76 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 312,248 | 26,899.5 | 21,676.6 – 34,244.1 |  | 964.42 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 291,292 | 25,094.2 | 20,221.6 – 31,869 |  | 927.58 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 328,014 | 28,257.8 | 22,770.9 – 35,799.6 |  | 1,005.55 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 350,148 | 30,164.6 | 24,307.5 – 38,695.5 |  | 1,070.21 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 285,845 | 24,625 | 19,843.5 – 31,180.3 |  | 978.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 93% | 353,052 | 30,414.8 | 24,509.2 – 38,980.4 |  | 1,072.69 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 94% | 416,645 | 35,893.2 | 28,924 – 45,624.5 |  | 1,188.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 17,909.6 – 28,562.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 19,701.3 – 31,419.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 279,749 | 24,099.8 | 19,420.3 – 30,633.6 |  | 919.23 | Storm Valley |
| Storm Elemental | 92 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 246,894 | 21,269.4 | 17,139.5 – 26,932.4 |  | 944.02 | Storm Valley |
| Storm Fang | 92 | Slash | Stone Sword | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 341,876 | 29,452 | 23,733.2 – 37,674.2 |  | 1,137.86 | Storm Valley |
| Storm Lynx | 92 | Slash | Stone Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1% / 94% | 316,888 | 27,299.3 | 21,998.7 – 34,704.1 |  | 1,056.4 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 2% / 94% | 372,255 | 32,069.1 | 25,842.4 – 40,761.1 |  | 1,057.25 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 303,322 | 26,130.6 | 21,056.9 – 33,406.5 |  | 860.28 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 305,083 | 26,282.3 | 21,179 – 33,636 |  | 1,042.24 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Stone Sword | 0 | 0 – 0.009 | 0 – 0.011 | — | 3% / 94% |  |  | 18,911.7 – 30,159.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 18,996.3 – 30,295.2 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 373,716 | 32,194.9 | 25,943.5 – 40,765.3 |  | 1,061.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 275,291 | 23,715.8 | 19,110.8 – 30,324.6 |  | 911.84 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Stone Sword | 0 | 0 – 0.008 | 0 – 0.01 | — | 3% / 93% |  |  | 18,864.3 – 30,083.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Stone Sword | 0 | 0 – 0.01 | 0 – 0.014 | — | 3% / 94% |  |  | 19,055.7 – 30,388.5 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 15,354.1 – 24,486.7 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 93% | 352,429 | 30,361.1 | 24,465.8 – 38,838.5 |  | 1,073.98 | Drowned Abyss |
| Drowned One | 95 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 356,096 | 30,677 | 24,720.3 – 38,843.3 |  | 1,085.16 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Stone Sword | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0 | 2% / 94% | 283,813 | 24,450 | 19,702.5 – 31,070.1 |  | 1,030.58 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 309,766 | 26,685.7 | 21,504 – 33,789.5 |  | 941.17 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | % / 94% | 186,970 | 16,107.1 | 12,979.5 – 20,394.8 |  | 649.44 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Stone Mallet | 0.584 | 0.571 – 0.639 | 0.475 – 0.917 | 262.8 | 66% / 51% | 2,523 | 217.3 | 168.8 – 286.8 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Stone Mallet | 0.581 | 0.568 – 0.636 | 0.473 – 0.941 | 261.6 | 62% / 61% | 3,405 | 293.3 | 228 – 387 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Stone Mallet | 0.431 | 0.427 – 0.467 | 0.359 – 0.625 | 194.1 | 46% / 82% | 5,490 | 473 | 371.9 – 617.9 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Stone Mallet | 0.616 | 0.609 – 0.66 | 0.512 – 0.803 | 138.6 | 5% / 65% | 7,181 | 618.7 | 489.7 – 801.8 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Stone Mallet | 0.684 | 0.675 – 0.736 | 0.571 – 0.903 | 154 | 52% / 73% | 5,986 | 515.7 | 405.7 – 669.9 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Stone Mallet | 0.449 | 0.444 – 0.478 | 0.372 – 0.559 | 80.8 | 33% / 71% | 7,726 | 665.6 | 530.4 – 867.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Stone Mallet | 0.359 | 0.357 – 0.381 | 0.3 – 0.439 | 53.8 | 28% / 88% | 14,468 | 1,246.4 | 1,001.7 – 1,611.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Stone Mallet | 0.299 | 0.298 – 0.318 | 0.25 – 0.361 | 53.9 | 27% / 79% | 18,406 | 1,585.7 | 1,274.4 – 2,066.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Stone Mallet | 0.246 | 0.245 – 0.26 | 0.204 – 0.292 | 31.7 | 21% / 77% | 11,748 | 1,012.1 | 813.6 – 1,326.9 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Stone Mallet | 0.274 | 0.273 – 0.29 | 0.228 – 0.328 | 41.1 | 23% / 86% | 23,537 | 2,027.6 | 1,627.8 – 2,633.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Stone Mallet | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 3.9 | 13% / 84% | 18,840 | 1,623 | 1,309.1 – 2,118.9 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Stone Mallet | 0.167 | 0.167 – 0.177 | 0.138 – 0.2 | 18.8 | 15% / 81% | 20,292 | 1,748.1 | 1,414.8 – 2,292.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Stone Mallet | 0.141 | 0.14 – 0.148 | 0.116 – 0.165 | 18.1 | 14% / 91% | 28,608 | 2,464.5 | 1,994.3 – 3,161.8 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Stone Mallet | 0.062 | 0.061 – 0.065 | 0.05 – 0.072 | 4.3 | 7% / 92% | 41,814 | 3,602.2 | 2,905.6 – 4,632.3 |  | 249.27 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Stone Mallet | 0.139 | 0.137 – 0.145 | 0.114 – 0.163 | 12.5 | 14% / 89% | 63,551 | 5,474.8 | 4,424.5 – 7,095.6 |  | 401.81 | Slime Forest |
| Bee | 23 | Crush | Stone Mallet | 0.104 | 0.103 – 0.108 | 0.085 – 0.121 | 6.7 | 1% / 9% | 98,378 | 8,475.1 | 6,840 – 10,928.5 |  | 621.6 | Stinging Nest |
| Undead Farmer | 23 | Crush | Stone Mallet | 0.197 | 0.194 – 0.205 | 0.161 – 0.229 | 11.8 | 18% / 86% | 35,302 | 3,041.2 | 2,457.7 – 3,958.1 |  | 174.36 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Stone Mallet | 0.095 | 0.094 – 0.099 | 0.078 – 0.111 | 8.6 | 11% / 87% | 62,233 | 5,361.2 | 4,328.8 – 6,983.7 |  | 388.82 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Stone Mallet | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.6 | 4% / 93% | 59,141 | 5,094.9 | 4,106.1 – 6,547.7 |  | 370.65 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Stone Mallet | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 2.7 | 7% / 91% | 109,833 | 9,461.9 | 7,629.4 – 12,215.6 |  | 705.41 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Stone Mallet | 0.049 | 0.049 – 0.051 | 0.04 – 0.057 | 2.5 | 7% / 93% | 64,410 | 5,548.8 | 4,473.9 – 7,130.8 |  | 413.67 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Stone Mallet | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 3.2 | 7% / 93% | 79,643 | 6,861.1 | 5,532.9 – 8,818 |  | 507.32 | Slime Forest |
| Bug Swarm | 32 | Crush | Stone Mallet | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 4.2 | 7% / 91% | 74,179 | 6,390.4 | 5,154.5 – 8,227.5 |  | 464.07 | Green Mangroves |
| Giant Hornet | 33 | Crush | Stone Mallet | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 2.4 | 8% / 91% | 127,501 | 10,984 | 8,856.2 – 14,129.8 |  | 835.47 | Stinging Nest |
| Carrion Crow | 36 | Crush | Stone Mallet | 0.054 | 0.053 – 0.057 | 0.044 – 0.063 | 2 | 7% / 92% | 87,552 | 7,542.5 | 6,080.8 – 9,703.2 |  | 571.86 | Toxic Bog |
| Creeper Vines | 36 | Crush | Stone Mallet | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 2.3 | 5% / 93% | 79,296 | 6,831.2 | 5,507.6 – 8,747.4 |  | 519.52 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Stone Mallet | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 1.7 | 7% / 89% | 69,200 | 5,961.4 | 4,805.8 – 7,703.1 |  | 448.19 | Murkwoods |
| Treant | 36 | Crush | Stone Mallet | 0 | 0 – 0.07 | 0 – 0.092 | — | 12% / 92% |  |  | 3,359.4 – 5,349.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Stone Mallet | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 1.2 | 6% / 9% | 133,164 | 11,471.8 | 9,246.9 – 14,830.1 |  | 861.39 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Stone Mallet | 0.045 | 0.044 – 0.047 | 0.036 – 0.052 | 1.8 | 7% / 9% | 87,930 | 7,575 | 6,106.6 – 9,787.7 |  | 565.9 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Stone Mallet | 0.2 | 0.196 – 0.207 | 0.163 – 0.232 | 6 | 36% / 9% | 98,670 | 8,500.2 | 6,859.2 – 10,940.4 |  | 593.37 | Silted Oasis |
| Will O Wisp | 41 | Crush | Stone Mallet | 0.019 | 0.019 – 0.021 | 0.016 – 0.023 | 0.6 | 5% / 94% | 86,741 | 7,472.6 | 6,022 – 9,544.5 |  | 567.92 | Misty Thicket |
| Siltspinner | 42 | Crush | Stone Mallet | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 1 | 6% / 92% | 126,046 | 10,858.6 | 8,752.1 – 13,972.1 |  | 721.44 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Stone Mallet | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.5 | 3% / 91% | 120,143 | 10,350.1 | 8,341.3 – 13,388.6 |  | 741.55 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Stone Mallet | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.7 | 4% / 94% | 84,150 | 7,249.4 | 5,842.7 – 9,258.3 |  | 548.79 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Stone Mallet | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 1.2 | 6% / 92% | 88,526 | 7,626.4 | 6,147.3 – 9,812.5 |  | 577.79 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Stone Mallet | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.9 | 6% / 9% | 79,990 | 6,891 | 5,554.1 – 8,910.9 |  | 524.55 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Stone Mallet | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 0.9 | 5% / 92% | 96,320 | 8,297.8 | 6,688 – 10,677 |  | 620.72 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Stone Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 2% / 94% | 161,577 | 13,919.5 | 11,217.4 – 17,744.3 |  | 987.59 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Stone Mallet | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.3 | 4% / 93% | 114,636 | 9,875.7 | 7,958.5 – 12,702.4 |  | 686.52 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Stone Mallet | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.5 | 5% / 93% | 127,978 | 11,025.1 | 8,885.4 – 14,187.3 |  | 766.42 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Stone Mallet | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.6 | 3% / 91% | 112,828 | 9,719.9 | 7,833.6 – 12,572.1 |  | 692.35 | Green Mangroves |
| Sea Griffin | 45 | Crush | Stone Mallet | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 0.9 | 6% / 92% | 139,016 | 11,976 | 9,652.6 – 15,409.9 |  | 773.03 | Sea Cliffside |
| Spitterfish | 45 | Crush | Stone Mallet | 0.028 | 0.028 – 0.03 | 0.024 – 0.035 | 1 | 5% / 92% | 148,015 | 12,751.2 | 10,276.4 – 16,407.1 |  | 862.15 | Crescent Lake |
| Toxic Moth | 45 | Crush | Stone Mallet | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.4 | 3% / 94% | 91,590 | 7,890.3 | 6,358.8 – 10,054.6 |  | 589.46 | Toxic Bog |
| Oak Treant | 46 | Crush | Stone Mallet | 0 | 0 – 0.04 | 0 – 0.053 | — | 9% / 91% |  |  | 4,704.8 – 7,498.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Stone Mallet | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 0.8 | 6% / 93% | 88,966 | 7,664.2 | 6,177.2 – 9,862 |  | 580.66 | Murkwoods |
| Silt Scuttler | 47 | Crush | Stone Mallet | 0.032 | 0.031 – 0.033 | 0.025 – 0.036 | 0.8 | 6% / 91% | 114,440 | 9,858.8 | 7,945.9 – 12,712.9 |  | 639.22 | Silted Oasis |
| Sailfish | 48 | Crush | Stone Mallet | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.5 | 3% / 91% | 147,203 | 12,681.3 | 10,219.5 – 16,349.7 |  | 853.7 | Crescent Lake |
| Plaguewing | 50 | Crush | Stone Mallet | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.5 | 4% / 93% | 139,309 | 12,001.2 | 9,672 – 15,433.8 |  | 820.25 | Toxic Bog |
| Spirit Stag | 50 | Crush | Stone Mallet | 0.022 | 0.022 – 0.024 | 0.019 – 0.027 | 0.5 | 5% / 91% | 105,108 | 9,054.9 | 7,297.1 – 11,652 |  | 653.68 | Misty Thicket |
| Wolf | 50 | Crush | Stone Mallet | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.4 | 3% / 91% | 109,237 | 9,410.6 | 7,584 – 12,111.7 |  | 694.83 | Towering Divide |
| Nightfang Fish | 51 | Crush | Stone Mallet | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.6 | 4% / 91% | 167,031 | 14,389.4 | 11,596.1 – 18,516.4 |  | 892.15 | Crescent Lake |
| Wyvern | 51 | Crush | Stone Mallet | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.2 | 2% / 92% | 119,974 | 10,335.5 | 8,329 – 13,300.8 |  | 722.97 | Dragon's Pass |
| Harpy | 52 | Crush | Stone Mallet | 0.03 | 0.03 – 0.032 | 0.025 – 0.035 | 0.6 | 5% / 93% | 147,952 | 12,745.8 | 10,272.3 – 16,401.3 |  | 880.47 | Towering Divide |
| Silt Mosquito | 52 | Crush | Stone Mallet | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.5 | 2% / 93% | 192,700 | 16,600.7 | 13,378.8 – 21,362.4 |  | 1,006.52 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Stone Mallet | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.5 | 4% / 92% | 121,445 | 10,462.2 | 8,431.6 – 13,463.2 |  | 749.59 | Murkwoods |
| Sea Pelican | 53 | Crush | Stone Mallet | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 1% / 91% | 157,214 | 13,543.7 | 10,914.2 – 17,429.4 |  | 780.47 | Sea Cliffside |
| Culfish | 54 | Crush | Stone Mallet | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.3 | 3% / 94% | 162,879 | 14,031.7 | 11,307.6 – 17,856.3 |  | 875.83 | Crescent Lake |
| Gas Ball | 54 | Crush | Stone Mallet | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.3 | 1% / 94% | 191,180 | 16,469.8 | 13,272.7 – 20,939.8 |  | 985.34 | Blackstone Basin |
| Willow Treant | 54 | Crush | Stone Mallet | 0 | 0 – 0.019 | 0 – 0.024 | — | 5% / 94% |  |  | 6,758.8 – 10,776.6 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Stone Mallet | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.3 | 2% / 92% | 155,062 | 13,358.2 | 10,765 – 17,190.5 |  | 862.26 | Towering Divide |
| Green Dragon | 55 | Crush | Stone Mallet | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.3 | 4% / 93% | 177,931 | 15,328.5 | 12,352.8 – 19,664 |  | 885.26 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Stone Mallet | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 111,715 | 9,624 | 7,755.5 – 12,240.7 |  | 678.73 | Murkwoods |
| SeaGullwing | 56 | Crush | Stone Mallet | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.4 | 3% / 93% | 187,398 | 16,144 | 13,010.3 – 20,745.1 |  | 924.24 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Stone Mallet | 0.021 | 0.021 – 0.022 | 0.018 – 0.026 | 0.5 | 4% / 92% | 152,756 | 13,159.7 | 10,605 – 16,934.3 |  | 789.06 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Stone Mallet | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 0.4 | 4% / 93% | 167,494 | 14,429.3 | 11,628.5 – 18,522.3 |  | 826.08 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Stone Mallet | 0 | 0 – 0.025 | 0 – 0.034 | — | 6% / 92% |  |  | 12,335.2 – 19,666.9 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Stone Mallet | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.1 | 3% / 94% | 172,513 | 14,861.7 | 11,976.3 – 18,896.8 |  | 804.59 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Stone Mallet | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 92% | 127,169 | 10,955.4 | 8,828.4 – 14,098.5 |  | 713.49 | Desert Plains |
| Stone Elemental | 60 | Crush | Stone Mallet | 0 | 0 – 0.031 | 0 – 0.041 | — | 6% / 93% |  |  | 9,020 – 14,380.8 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Stone Mallet | 0 | 0 – 0.016 | 0 – 0.021 | — | 3% / 92% |  |  | 10,643.8 – 16,972 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Stone Mallet | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 94% |  |  | 12,629.3 – 20,139.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Stone Mallet | 0.019 | 0.019 – 0.021 | 0.016 – 0.023 | 0.3 | 4% / 92% | 190,393 | 16,402 | 13,217.7 – 21,107.2 |  | 880.52 | Mausoleum |
| Phantasm Orb | 62 | Crush | Stone Mallet | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 193,699 | 16,686.8 | 13,446.8 – 21,203.3 |  | 897.7 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Stone Mallet | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.3 | 3% / 93% | 167,210 | 14,404.8 | 11,608.2 – 18,464.6 |  | 774.94 | Mausoleum |
| Sea Pegasus | 62 | Crush | Stone Mallet | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 94% | 177,729 | 15,311 | 12,338.3 – 19,453.4 |  | 813.39 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Stone Mallet | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 3% / 93% | 155,822 | 13,423.7 | 10,817.5 – 17,275.2 |  | 817.53 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Stone Mallet | 0.014 | 0.014 – 0.015 | 0.011 – 0.017 | 0.2 | 3% / 92% | 217,761 | 18,759.7 | 15,117.7 – 24,141.8 |  | 998.68 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Stone Mallet | 0.01 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 198,779 | 17,124.4 | 13,799.6 – 21,751.2 |  | 905.93 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Stone Mallet | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 2% / 92% | 196,158 | 16,898.7 | 13,617.8 – 21,746.9 |  | 959.06 | Towering Divide |
| Blue Dragon | 65 | Crush | Stone Mallet | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.2 | 3% / 93% | 214,190 | 18,452 | 14,869.7 – 23,584.5 |  | 948.38 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Stone Mallet | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 2% / 93% | 221,307 | 19,065.2 | 15,363.9 – 24,368.2 |  | 958.29 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Stone Mallet | 0 | 0 – 0.023 | 0 – 0.03 | — | 5% / 94% |  |  | 13,896.5 – 22,158.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Stone Mallet | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 2% / 94% | 208,463 | 17,958.7 | 14,472.1 – 22,943.4 |  | 940.26 | Desert Plains |
| Young Black Dragon | 66 | Crush | Stone Mallet | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.2 | 3% / 93% | 221,354 | 19,069.3 | 15,367.3 – 24,412.9 |  | 908.85 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Stone Mallet | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 93% | 198,283 | 17,081.7 | 13,765.1 – 21,982.8 |  | 833.37 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Stone Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 170,567 | 14,694 | 11,841.1 – 18,650.4 |  | 802.29 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Stone Mallet | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 93% | 239,058 | 20,594.3 | 16,595.7 – 26,503.3 |  | 1,031.01 | Desert Plains |
| Sea Drake | 70 | Crush | Stone Mallet | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 92% | 220,125 | 18,963.4 | 15,281.3 – 24,404.5 |  | 949.36 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Stone Mallet | 0 | 0 – 0.011 | 0 – 0.015 | — | 2% / 93% |  |  | 12,793.1 – 20,401 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Stone Mallet | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.2 | 3% / 93% | 202,931 | 17,482.1 | 14,088.1 – 22,497.7 |  | 902.21 | Glowing Depths |
| Glowsquid | 72 | Crush | Stone Mallet | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 94% | 184,609 | 15,903.7 | 12,815.9 – 20,181.3 |  | 862.83 | Glowing Depths |
| Glowing Eel | 73 | Crush | Stone Mallet | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 2% / 93% | 214,921 | 18,515 | 14,920.1 – 23,827.3 |  | 943.89 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Stone Mallet | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 185,850 | 16,010.6 | 12,902 – 20,313.9 |  | 864.96 | Glowing Depths |
| Sand Drake | 73 | Crush | Stone Mallet | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 2% / 93% | 272,304 | 23,458.5 | 18,904 – 30,182.8 |  | 1,072.33 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Stone Mallet | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 188,903 | 16,273.6 | 13,113.9 – 20,645.1 |  | 869.97 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Stone Mallet | 0 | 0 – 0.01 | 0 – 0.013 | — | 2% / 93% |  |  | 11,307.5 – 18,033 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Stone Mallet | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 222,957 | 19,207.3 | 15,477.9 – 24,351.2 |  | 917.2 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Stone Mallet | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 190,992 | 16,453.6 | 13,258.8 – 20,844.5 |  | 874.09 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Stone Mallet | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 94% | 246,567 | 21,241.3 | 17,117.1 – 27,078 |  | 991.28 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Stone Mallet | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 94% | 253,854 | 21,869.1 | 17,623.2 – 27,869.7 |  | 1,090.45 | Windy Plains |
| Sand Sentinel | 77 | Crush | Stone Mallet | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 244,818 | 21,090.6 | 16,995.4 – 26,733.5 |  | 941.22 | Sea of Sand |
| Wind Elemental | 78 | Crush | Stone Mallet | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 328,062 | 28,261.9 | 22,774.3 – 35,820.9 |  | 1,135.72 | Windy Plains |
| Baby Wurm | 79 | Crush | Stone Mallet | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 93% |  |  | 19,181.6 – 30,590.5 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Stone Mallet | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 221,723 | 19,101 | 15,392.1 – 24,218.8 |  | 915.66 | Dreary Barrens |
| Nightwing | 79 | Crush | Stone Mallet | 0 | 0 – 0.018 | 0 – 0.023 | — | 4% / 94% |  |  | 14,735 – 23,497 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Stone Mallet | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 93% | 216,731 | 18,671 | 15,046 – 24,018.5 |  | 900.28 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Stone Mallet | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 280,358 | 24,152.3 | 19,462.6 – 30,606.1 |  | 1,000.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Stone Mallet | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 94% | 259,722 | 22,374.5 | 18,030.2 – 28,494.2 |  | 926.94 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Stone Mallet | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 94% | 302,818 | 26,087.2 | 21,022 – 33,127.2 |  | 1,078.9 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Stone Mallet | 0 | 0 – 0.02 | 0 – 0.026 | — | 4% / 94% |  |  | 18,529.1 – 29,547 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Stone Mallet | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 274,008 | 23,605.2 | 19,021.8 – 29,910.1 |  | 967.96 | Moonscarred Crater |
| Zephyr | 81 | Crush | Stone Mallet | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 1% / 94% | 315,037 | 27,139.8 | 21,870.3 – 34,558.1 |  | 1,158.06 | Windy Plains |
| Elder Vampire | 82 | Crush | Stone Mallet | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 93% | 326,992 | 28,169.8 | 22,700.3 – 36,205.3 |  | 1,122.64 | Dreary Barrens |
| Scar Golem | 82 | Crush | Stone Mallet | 0 | 0 – 0.009 | 0 – 0.011 | — | 2% / 93% |  |  | 16,005.3 – 25,524.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Stone Mallet | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 93% | 286,955 | 24,720.6 | 19,920.7 – 31,689.4 |  | 942.91 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Stone Mallet | 0 | 0 – 0.007 | 0 – 0.009 | — | 2% / 93% |  |  | 19,377.8 – 30,903.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Stone Mallet | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 296,657 | 25,556.4 | 20,594 – 32,359.6 |  | 985.77 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Stone Mallet | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 94% | 276,324 | 23,804.8 | 19,182.7 – 30,173.6 |  | 969.55 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Stone Mallet | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 357,211 | 30,773 | 24,797.7 – 38,986.9 |  | 1,157.17 | Windy Plains |
| Black Dragon | 85 | Crush | Stone Mallet | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 94% | 294,310 | 25,354.2 | 20,431.4 – 32,263.5 |  | 953.4 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Stone Mallet | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 354,196 | 30,513.3 | 24,588.6 – 38,828.3 |  | 1,190.37 | Windy Plains |
| Blood Imp | 86 | Crush | Stone Mallet | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.1 | 1% / 93% | 279,102 | 24,044.1 | 19,375.6 – 30,802.5 |  | 1,082.92 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Stone Mallet | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 94% | 298,597 | 25,723.5 | 20,728.8 – 32,584 |  | 959.75 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Stone Mallet | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 93% | 295,375 | 25,446 | 20,505.2 – 32,584.1 |  | 949.39 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Stone Mallet | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 314,390 | 27,084.1 | 21,825.1 – 34,704.9 |  | 1,048.07 | Bloodlands |
| Emerald Dragon | 88 | Crush | Stone Mallet | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 301,448 | 25,969.1 | 20,926.8 – 33,030.6 |  | 958.43 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Stone Mallet | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 319,656 | 27,537.7 | 22,190.7 – 35,272.4 |  | 1,021.06 | Bloodlands |
| Drowned Crewman | 89 | Crush | Stone Mallet | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 337,717 | 29,093.7 | 23,444.6 – 37,341.3 |  | 1,062.25 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Stone Mallet | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0 | 1% / 94% | 322,610 | 27,792.2 | 22,395.9 – 35,340.5 |  | 1,028.9 | Bloodlands |
| Blood Summoner | 90 | Crush | Stone Mallet | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 326,454 | 28,123.4 | 22,662.6 – 35,615.5 |  | 1,034.74 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Stone Mallet | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 2% / 94% | 312,247 | 26,899.5 | 21,676.6 – 34,244 |  | 964.42 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Stone Mallet | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0 | 2% / 94% | 291,291 | 25,094.2 | 20,221.5 – 31,869 |  | 927.57 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Stone Mallet | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 328,013 | 28,257.7 | 22,770.8 – 35,799.5 |  | 1,005.55 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Stone Mallet | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 350,147 | 30,164.5 | 24,307.4 – 38,695.4 |  | 1,070.21 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Stone Mallet | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 2% / 94% | 285,842 | 24,624.7 | 19,843.3 – 31,180.1 |  | 978.12 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Stone Mallet | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 93% | 353,044 | 30,414 | 24,508.7 – 38,979.5 |  | 1,072.67 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Stone Mallet | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 94% | 416,649 | 35,893.5 | 28,924.2 – 45,624.9 |  | 1,188.29 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Stone Mallet | 0 | 0 – 0.006 | 0 – 0.008 | — | 1% / 94% |  |  | 17,909.6 – 28,562.6 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Stone Mallet | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 93% |  |  | 19,701.5 – 31,419.9 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Stone Mallet | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0 | 2% / 94% | 279,748 | 24,099.7 | 19,420.2 – 30,633.5 |  | 919.23 | Storm Valley |
| Storm Elemental | 92 | Crush | Stone Mallet | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 246,894 | 21,269.4 | 17,139.5 – 26,932.4 |  | 944.02 | Storm Valley |
| Storm Fang | 92 | Crush | Stone Mallet | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 93% | 341,868 | 29,451.2 | 23,732.8 – 37,673.4 |  | 1,137.84 | Storm Valley |
| Storm Lynx | 92 | Crush | Stone Mallet | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 316,884 | 27,298.9 | 21,998.4 – 34,703.7 |  | 1,056.38 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Stone Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 372,255 | 32,069.1 | 25,842.4 – 40,761.1 |  | 1,057.25 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Stone Mallet | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 303,326 | 26,131 | 21,057.1 – 33,406.9 |  | 860.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Stone Mallet | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 305,082 | 26,282.2 | 21,179 – 33,635.9 |  | 1,042.24 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Stone Mallet | 0 | 0 – 0.016 | 0 – 0.021 | — | 3% / 94% |  |  | 18,911.3 – 30,158.1 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Stone Mallet | 0 | 0 – 0.005 | 0 – 0.006 | — | 1% / 94% |  |  | 18,996.2 – 30,295 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Stone Mallet | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 373,715 | 32,194.8 | 25,943.5 – 40,765.3 |  | 1,061.4 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Stone Mallet | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 93% | 275,293 | 23,715.9 | 19,111 – 30,324.8 |  | 911.85 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Stone Mallet | 0 | 0 – 0.008 | 0 – 0.011 | — | 2% / 93% |  |  | 18,864.7 – 30,084.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Stone Mallet | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 94% |  |  | 19,055.9 – 30,389.1 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Stone Mallet | 0 | 0 – 0.004 | 0 – 0.006 | — | 1% / 94% |  |  | 15,354 – 24,486.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Stone Mallet | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 93% | 352,428 | 30,361 | 24,465.7 – 38,838.4 |  | 1,073.98 | Drowned Abyss |
| Drowned One | 95 | Crush | Stone Mallet | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 356,092 | 30,676.6 | 24,720.1 – 38,843 |  | 1,085.14 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Stone Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0 | 2% / 94% | 283,813 | 24,450 | 19,702.5 – 31,070.1 |  | 1,030.58 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Stone Mallet | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 309,763 | 26,685.5 | 21,503.9 – 33,789.3 |  | 941.16 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Stone Mallet | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 186,970 | 16,107.1 | 12,979.5 – 20,394.8 |  | 649.44 | Kraken's Domain (dungeon) |

### Mốc 10

320 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Copper 2H Sword | 0.558 | 0.542 – 0.63 | 0.44 – 1.022 | 358.6 | 79% / 2% | 871 | 21.2 | 16.1 – 29.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Copper 2H Sword | 0.576 | 0.56 – 0.654 | 0.45 – 1.107 | 370.4 | 81% / 25% | 1,201 | 29.3 | 22.2 – 40.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Copper 2H Sword | 0.507 | 0.493 – 0.568 | 0.409 – 0.88 | 326.2 | 72% / 7% | 3,929 | 95.8 | 73.7 – 131.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Copper 2H Sword | 0.755 | 0.742 – 0.821 | 0.618 – 1.054 | 242.7 | 67% / 3% | 2,899 | 70.7 | 55 – 93 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Copper 2H Sword | 0.86 | 0.84 – 0.946 | 0.697 – 1.219 | 276.5 | 75% / 38% | 2,687 | 65.5 | 50.9 – 86.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Copper 2H Sword | 0.818 | 0.806 – 0.888 | 0.678 – 1.14 | 210.4 | 7% / 36% | 3,334 | 81.3 | 64.1 – 106.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Copper 2H Sword | 0.536 | 0.532 – 0.572 | 0.446 – 0.682 | 114.8 | 41% / 83% | 12,664 | 308.8 | 243.9 – 398.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Copper 2H Sword | 0.563 | 0.556 – 0.605 | 0.468 – 0.744 | 144.7 | 44% / 56% | 11,725 | 285.9 | 226.1 – 370.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Copper 2H Sword | 0.795 | 0.783 – 0.844 | 0.662 – 0.979 | 146.1 | 57% / 49% | 6,485 | 158.1 | 125 – 205.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Copper 2H Sword | 0.723 | 0.714 – 0.775 | 0.604 – 0.953 | 155 | 53% / 71% | 17,107 | 417.1 | 327.9 – 541.9 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Copper 2H Sword | 0.475 | 0.47 – 0.497 | 0.391 – 0.553 | 38.2 | 42% / 65% | 14,127 | 344.4 | 276.4 – 451.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Copper 2H Sword | 0.496 | 0.491 – 0.525 | 0.412 – 0.607 | 79.8 | 34% / 59% | 13,945 | 340 | 271.1 – 443.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Copper 2H Sword | 0.251 | 0.25 – 0.267 | 0.21 – 0.308 | 46.1 | 18% / 88% | 26,871 | 655.1 | 526.2 – 848.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Copper 2H Sword | 0.233 | 0.231 – 0.245 | 0.193 – 0.273 | 23.1 | 16% / 9% | 39,956 | 974.2 | 785.9 – 1,262.5 |  | 153.92 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Copper 2H Sword | 0.454 | 0.451 – 0.482 | 0.379 – 0.547 | 58.4 | 29% / 81% | 55,040 | 1,342 | 1,078.9 – 1,744 |  | 281.71 | Slime Forest |
| Bee | 23 | Slash | Copper 2H Sword | 0.43 | 0.428 – 0.454 | 0.356 – 0.513 | 39.5 | 26% / 81% | 86,077 | 2,098.7 | 1,684.6 – 2,745.1 |  | 432.5 | Stinging Nest |
| Undead Farmer | 23 | Slash | Copper 2H Sword | 0.431 | 0.427 – 0.453 | 0.357 – 0.505 | 36.9 | 26% / 73% | 29,134 | 710.3 | 570.3 – 931.7 |  | 68.3 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Copper 2H Sword | 0.233 | 0.232 – 0.246 | 0.193 – 0.28 | 29.9 | 16% / 76% | 52,941 | 1,290.8 | 1,038.2 – 1,690.3 |  | 246 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Copper 2H Sword | 0.079 | 0.078 – 0.082 | 0.064 – 0.091 | 3.4 | 9% / 91% | 58,026 | 1,414.8 | 1,140.9 – 1,819.6 |  | 315.64 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Copper 2H Sword | 0.329 | 0.326 – 0.345 | 0.272 – 0.385 | 22.3 | 2% / 84% | 99,918 | 2,436.1 | 1,966.7 – 3,176.6 |  | 576.44 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Copper 2H Sword | 0.115 | 0.114 – 0.12 | 0.094 – 0.135 | 8.2 | 8% / 92% | 63,018 | 1,536.5 | 1,240.5 – 1,973.5 |  | 363.56 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Copper 2H Sword | 0.111 | 0.111 – 0.117 | 0.092 – 0.132 | 10.2 | 8% / 92% | 77,818 | 1,897.3 | 1,532.7 – 2,432.6 |  | 440.93 | Slime Forest |
| Bug Swarm | 32 | Slash | Copper 2H Sword | 0.307 | 0.305 – 0.324 | 0.254 – 0.366 | 32.9 | 19% / 85% | 67,385 | 1,643 | 1,320.4 – 2,141.7 |  | 367.68 | Green Mangroves |
| Giant Hornet | 33 | Slash | Copper 2H Sword | 0.273 | 0.27 – 0.286 | 0.224 – 0.32 | 15.3 | 17% / 87% | 119,029 | 2,902.1 | 2,346.9 – 3,779.4 |  | 734.49 | Stinging Nest |
| Carrion Crow | 36 | Slash | Copper 2H Sword | 0.295 | 0.292 – 0.309 | 0.243 – 0.345 | 15.8 | 19% / 87% | 81,898 | 1,996.8 | 1,615 – 2,600.7 |  | 507.2 | Toxic Bog |
| Creeper Vines | 36 | Slash | Copper 2H Sword | 0.091 | 0.09 – 0.095 | 0.074 – 0.107 | 8.3 | 7% / 92% | 77,814 | 1,897.2 | 1,531.8 – 2,436.6 |  | 473.86 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Copper 2H Sword | 0.146 | 0.144 – 0.152 | 0.119 – 0.17 | 7.5 | 1% / 81% | 62,642 | 1,527.3 | 1,232.9 – 1,996.9 |  | 368.55 | Murkwoods |
| Treant | 36 | Slash | Copper 2H Sword | 0 | 0 – 0.322 | 0 – 0.425 | — | 24% / 87% |  |  | 889.5 – 1,423.4 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Copper 2H Sword | 0.11 | 0.108 – 0.115 | 0.09 – 0.128 | 5.2 | 8% / 83% | 122,394 | 2,984.2 | 2,407.6 – 3,896.1 |  | 757.49 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Copper 2H Sword | 0.162 | 0.159 – 0.169 | 0.132 – 0.19 | 9 | 11% / 83% | 80,643 | 1,966.2 | 1,587.7 – 2,569.7 |  | 498.04 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Copper 2H Sword | 0.215 | 0.212 – 0.225 | 0.175 – 0.251 | 9.2 | 16% / 83% | 90,587 | 2,208.7 | 1,783.6 – 2,886.4 |  | 532.07 | Silted Oasis |
| Will O Wisp | 41 | Slash | Copper 2H Sword | 0.046 | 0.047 – 0.052 | 0.039 – 0.073 | 2 | 5% / 93% | 85,714 | 2,089.8 | 1,683.5 – 2,688.6 |  | 529.76 | Misty Thicket |
| Siltspinner | 42 | Slash | Copper 2H Sword | 0.25 | 0.246 – 0.261 | 0.204 – 0.291 | 10 | 17% / 88% | 119,379 | 2,910.7 | 2,351 – 3,789.5 |  | 671.15 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Copper 2H Sword | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 4.3 | 7% / 84% | 111,301 | 2,713.7 | 2,188.9 – 3,540.3 |  | 667.99 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Copper 2H Sword | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 3.1 | 5% / 93% | 83,076 | 2,025.5 | 1,633.4 – 2,605.3 |  | 514.74 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Copper 2H Sword | 0.25 | 0.246 – 0.262 | 0.205 – 0.293 | 12.3 | 17% / 88% | 83,614 | 2,038.6 | 1,647.5 – 2,653.5 |  | 517.97 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Copper 2H Sword | 0.107 | 0.106 – 0.112 | 0.087 – 0.125 | 4.3 | 8% / 84% | 73,935 | 1,802.6 | 1,454.1 – 2,353.4 |  | 454.15 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Copper 2H Sword | 0.225 | 0.222 – 0.234 | 0.183 – 0.262 | 9.6 | 16% / 88% | 91,405 | 2,228.6 | 1,799.9 – 2,902 |  | 564.85 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Copper 2H Sword | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 2.2 | 4% / 93% | 159,860 | 3,897.6 | 3,142.4 – 5,013.3 |  | 951.85 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Copper 2H Sword | 0.093 | 0.091 – 0.096 | 0.075 – 0.107 | 1.4 | 12% / 9% | 111,012 | 2,706.7 | 2,181.8 – 3,498.2 |  | 649.72 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Copper 2H Sword | 0.147 | 0.144 – 0.153 | 0.119 – 0.17 | 3.6 | 11% / 9% | 123,282 | 3,005.8 | 2,424.2 – 3,877.3 |  | 721.53 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Copper 2H Sword | 0.112 | 0.11 – 0.116 | 0.091 – 0.13 | 5.1 | 8% / 84% | 104,541 | 2,548.9 | 2,056.4 – 3,324.3 |  | 624.48 | Green Mangroves |
| Sea Griffin | 45 | Slash | Copper 2H Sword | 0.186 | 0.183 – 0.194 | 0.151 – 0.216 | 6.6 | 13% / 89% | 132,898 | 3,240.3 | 2,615.1 – 4,213.2 |  | 727.59 | Sea Cliffside |
| Spitterfish | 45 | Slash | Copper 2H Sword | 0.155 | 0.161 – 0.177 | 0.134 – 0.25 | 8 | 15% / 89% | 141,045 | 3,438.9 | 2,774.9 – 4,472.6 |  | 805.59 | Crescent Lake |
| Toxic Moth | 45 | Slash | Copper 2H Sword | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 1.8 | 4% / 93% | 90,699 | 2,211.4 | 1,782.7 – 2,842.1 |  | 560.15 | Toxic Bog |
| Oak Treant | 46 | Slash | Copper 2H Sword | 0 | 0 – 0.164 | 0 – 0.217 | — | 14% / 85% |  |  | 1,239.7 – 2,055.5 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Copper 2H Sword | 0.201 | 0.198 – 0.209 | 0.164 – 0.233 | 6.8 | 14% / 89% | 85,039 | 2,073.4 | 1,673.4 – 2,691.7 |  | 526.8 | Murkwoods |
| Silt Scuttler | 47 | Slash | Copper 2H Sword | 0.114 | 0.112 – 0.119 | 0.093 – 0.132 | 3.9 | 9% / 85% | 106,907 | 2,606.6 | 2,102.3 – 3,396.5 |  | 587.72 | Silted Oasis |
| Sailfish | 48 | Slash | Copper 2H Sword | 0.064 | 0.066 – 0.073 | 0.055 – 0.101 | 2.9 | 7% / 85% | 137,488 | 3,352.2 | 2,700.2 – 4,366.1 |  | 782.21 | Crescent Lake |
| Plaguewing | 50 | Slash | Copper 2H Sword | 0.157 | 0.155 – 0.164 | 0.128 – 0.183 | 4.8 | 12% / 9% | 134,517 | 3,279.7 | 2,645.8 – 4,225.8 |  | 775.72 | Toxic Bog |
| Spirit Stag | 50 | Slash | Copper 2H Sword | 0.056 | 0.058 – 0.064 | 0.049 – 0.085 | 2 | 6% / 86% | 98,888 | 2,411.1 | 1,942.5 – 3,136.8 |  | 597.02 | Misty Thicket |
| Wolf | 50 | Slash | Copper 2H Sword | 0.086 | 0.085 – 0.09 | 0.07 – 0.1 | 3.1 | 7% / 86% | 102,312 | 2,494.5 | 2,011.6 – 3,248.8 |  | 627.68 | Towering Divide |
| Nightfang Fish | 51 | Slash | Copper 2H Sword | 0.053 | 0.054 – 0.059 | 0.045 – 0.079 | 2 | 6% / 86% | 157,548 | 3,841.2 | 3,094.7 – 4,997.7 |  | 830.6 | Crescent Lake |
| Wyvern | 51 | Slash | Copper 2H Sword | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 2 | 9% / 87% | 113,334 | 2,763.3 | 2,227.7 – 3,596.1 |  | 666.86 | Dragon's Pass |
| Harpy | 52 | Slash | Copper 2H Sword | 0.175 | 0.172 – 0.181 | 0.142 – 0.203 | 5 | 13% / 9% | 142,369 | 3,471.2 | 2,800.4 – 4,471.7 |  | 828.71 | Towering Divide |
| Silt Mosquito | 52 | Slash | Copper 2H Sword | 0.115 | 0.113 – 0.12 | 0.093 – 0.134 | 5.3 | 8% / 9% | 185,476 | 4,522.2 | 3,648.5 – 5,824.3 |  | 957.35 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Copper 2H Sword | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 1.9 | 6% / 87% | 114,969 | 2,803.1 | 2,259.8 – 3,647.8 |  | 690 | Murkwoods |
| Sea Pelican | 53 | Slash | Copper 2H Sword | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.8 | 2% / 87% | 148,773 | 3,627.3 | 2,923.5 – 4,716.6 |  | 731.4 | Sea Cliffside |
| Culfish | 54 | Slash | Copper 2H Sword | 0.029 | 0.03 – 0.033 | 0.025 – 0.043 | 1.1 | 4% / 93% | 161,598 | 3,940 | 3,174.7 – 5,050.3 |  | 857.37 | Crescent Lake |
| Gas Ball | 54 | Slash | Copper 2H Sword | 0.037 | 0.037 – 0.039 | 0.031 – 0.044 | 2.4 | 3% / 93% | 189,570 | 4,622 | 3,726.6 – 5,915.1 |  | 966.11 | Blackstone Basin |
| Willow Treant | 54 | Slash | Copper 2H Sword | 0 | 0 – 0.052 | 0 – 0.069 | — | 6% / 93% |  |  | 1,897.4 – 3,023.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Copper 2H Sword | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1.9 | 6% / 87% | 146,581 | 3,573.9 | 2,881.2 – 4,650.7 |  | 802.5 | Towering Divide |
| Green Dragon | 55 | Slash | Copper 2H Sword | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 1.6 | 8% / 91% | 173,274 | 4,224.7 | 3,405.6 – 5,451.8 |  | 853.65 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Copper 2H Sword | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 1 | 4% / 93% | 110,880 | 2,703.4 | 2,179 – 3,461.8 |  | 656.93 | Murkwoods |
| SeaGullwing | 56 | Slash | Copper 2H Sword | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 2.9 | 9% / 9% | 181,367 | 4,422 | 3,565.7 – 5,707.9 |  | 886.02 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Copper 2H Sword | 0.056 | 0.058 – 0.063 | 0.048 – 0.085 | 1.9 | 7% / 87% | 145,319 | 3,543.1 | 2,854.5 – 4,609.2 |  | 742.16 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Copper 2H Sword | 0.098 | 0.096 – 0.101 | 0.079 – 0.113 | 2.2 | 8% / 91% | 162,861 | 3,970.8 | 3,201.4 – 5,128.6 |  | 795.62 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Copper 2H Sword | 0 | 0 – 0.084 | 0 – 0.111 | — | 9% / 88% |  |  | 3,341.7 – 5,377.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Copper 2H Sword | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.4 | 3% / 93% | 171,361 | 4,178.1 | 3,367.1 – 5,346.7 |  | 793.02 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Copper 2H Sword | 0.076 | 0.074 – 0.079 | 0.062 – 0.088 | 1.6 | 7% / 88% | 121,594 | 2,964.6 | 2,389.9 – 3,857.1 |  | 671.22 | Desert Plains |
| Stone Elemental | 60 | Slash | Copper 2H Sword | 0 | 0 – 0.131 | 0 – 0.173 | — | 13% / 91% |  |  | 2,484.4 – 3,954.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Copper 2H Sword | 0 | 0 – 0.073 | 0 – 0.097 | — | 8% / 88% |  |  | 2,868.9 – 4,646.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Copper 2H Sword | 0 | 0 – 0.032 | 0 – 0.042 | — | 4% / 94% |  |  | 3,554.5 – 5,666.5 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Copper 2H Sword | 0.05 | 0.051 – 0.055 | 0.043 – 0.066 | 1.1 | 6% / 88% | 182,408 | 4,447.4 | 3,583.9 – 5,783.6 |  | 837.23 | Mausoleum |
| Phantasm Orb | 62 | Slash | Copper 2H Sword | 0.024 | 0.025 – 0.026 | 0.021 – 0.031 | 0.5 | 3% / 93% | 192,497 | 4,693.4 | 3,782.2 – 5,998.7 |  | 885.36 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Copper 2H Sword | 0.09 | 0.091 – 0.1 | 0.077 – 0.121 | 1.9 | 1% / 91% | 162,796 | 3,969.2 | 3,198.6 – 5,117.7 |  | 748.75 | Mausoleum |
| Sea Pegasus | 62 | Slash | Copper 2H Sword | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 0.6 | 3% / 94% | 176,623 | 4,306.4 | 3,470.7 – 5,503.1 |  | 802.44 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Copper 2H Sword | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.2 | 3% / 9% | 150,991 | 3,681.4 | 2,966.7 – 4,763.4 |  | 782.66 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Copper 2H Sword | 0.034 | 0.033 – 0.035 | 0.028 – 0.04 | 0.6 | 3% / 89% | 209,924 | 5,118.3 | 4,125 – 6,622 |  | 955.68 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Copper 2H Sword | 0.02 | 0.021 – 0.022 | 0.018 – 0.026 | 0.4 | 3% / 94% | 197,645 | 4,818.9 | 3,883.3 – 6,154.5 |  | 894.3 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Copper 2H Sword | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 1 | 4% / 88% | 187,638 | 4,574.9 | 3,687.4 – 5,949.6 |  | 908.98 | Towering Divide |
| Blue Dragon | 65 | Slash | Copper 2H Sword | 0.061 | 0.06 – 0.064 | 0.05 – 0.071 | 0.9 | 6% / 92% | 209,933 | 5,118.5 | 4,125.5 – 6,586.1 |  | 923.47 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Copper 2H Sword | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 1.5 | 8% / 92% | 216,584 | 5,280.7 | 4,256.7 – 6,794.1 |  | 932.15 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Copper 2H Sword | 0 | 0 – 0.086 | 0 – 0.113 | — | 1% / 92% |  |  | 3,856 – 6,143.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Copper 2H Sword | 0.08 | 0.078 – 0.083 | 0.065 – 0.093 | 1.4 | 7% / 92% | 204,186 | 4,978.4 | 4,013 – 6,405.3 |  | 914.58 | Desert Plains |
| Young Black Dragon | 66 | Slash | Copper 2H Sword | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 1.2 | 7% / 91% | 216,342 | 5,274.7 | 4,251.7 – 6,786.8 |  | 883.71 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Copper 2H Sword | 0.028 | 0.027 – 0.029 | 0.023 – 0.032 | 0.5 | 3% / 89% | 191,358 | 4,665.6 | 3,760.1 – 6,035.7 |  | 799.83 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Copper 2H Sword | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.3 | 2% / 94% | 169,721 | 4,138.1 | 3,334.8 – 5,277.5 |  | 791.93 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Copper 2H Sword | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.4 | 3% / 9% | 231,081 | 5,634.1 | 4,540.5 – 7,289 |  | 990.63 | Desert Plains |
| Sea Drake | 70 | Slash | Copper 2H Sword | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.2 | 2% / 89% | 211,948 | 5,167.6 | 4,164.4 – 6,700.7 |  | 908.61 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Copper 2H Sword | 0 | 0 – 0.065 | 0 – 0.085 | — | 9% / 9% |  |  | 3,500.1 – 5,617.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Copper 2H Sword | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.6 | 5% / 89% | 195,809 | 4,774.1 | 3,847.7 – 6,175 |  | 864.79 | Glowing Depths |
| Glowsquid | 72 | Slash | Copper 2H Sword | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 2% / 94% | 183,738 | 4,479.8 | 3,610.2 – 5,710.9 |  | 852.05 | Glowing Depths |
| Glowing Eel | 73 | Slash | Copper 2H Sword | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 0.7 | 6% / 89% | 207,156 | 5,050.8 | 4,070.7 – 6,532.4 |  | 904.01 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Copper 2H Sword | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.2 | 2% / 94% | 185,003 | 4,510.7 | 3,635 – 5,748.6 |  | 854.39 | Glowing Depths |
| Sand Drake | 73 | Slash | Copper 2H Sword | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.4 | 4% / 9% | 264,305 | 6,444.1 | 5,193.4 – 8,336.7 |  | 1,036.12 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.1 | 2% / 94% | 188,072 | 4,585.5 | 3,695.2 – 5,842.6 |  | 859.71 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Copper 2H Sword | 0 | 0 – 0.037 | 0 – 0.049 | — | 8% / 91% |  |  | 3,116.4 – 4,969.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.2 | 2% / 94% | 222,091 | 5,414.9 | 4,363.6 – 6,891 |  | 908.92 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Copper 2H Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 190,402 | 4,642.3 | 3,740.9 – 5,899.3 |  | 865.04 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Copper 2H Sword | 0.036 | 0.036 – 0.038 | 0.029 – 0.042 | 0.4 | 5% / 92% | 242,801 | 5,919.9 | 4,770.8 – 7,618 |  | 971.44 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Copper 2H Sword | 0.056 | 0.055 – 0.058 | 0.046 – 0.066 | 0.9 | 6% / 92% | 249,680 | 6,087.6 | 4,906.6 – 7,833.1 |  | 1,066.18 | Windy Plains |
| Sand Sentinel | 77 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 94% | 243,915 | 5,947 | 4,792.3 – 7,565.3 |  | 933.79 | Sea of Sand |
| Wind Elemental | 78 | Slash | Copper 2H Sword | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 94% | 326,901 | 7,970.3 | 6,422.8 – 10,137.7 |  | 1,128.16 | Windy Plains |
| Baby Wurm | 79 | Slash | Copper 2H Sword | 0 | 0 – 0.035 | 0 – 0.046 | — | 7% / 91% |  |  | 5,278.8 – 8,424.1 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 2% / 94% | 220,840 | 5,384.4 | 4,339 – 6,853.5 |  | 907.25 | Dreary Barrens |
| Nightwing | 79 | Slash | Copper 2H Sword | 0 | 0 – 0.076 | 0 – 0.1 | — | 1% / 92% |  |  | 4,098.4 – 6,531.7 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Copper 2H Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.3 | 3% / 9% | 210,445 | 5,131 | 4,135 – 6,638.4 |  | 869.51 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 279,410 | 6,812.4 | 5,489.7 – 8,661.7 |  | 993.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Copper 2H Sword | 0.036 | 0.035 – 0.038 | 0.029 – 0.042 | 0.3 | 5% / 92% | 255,993 | 6,241.5 | 5,029.9 – 8,032 |  | 910.52 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Copper 2H Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.2 | 3% / 93% | 300,115 | 7,317.3 | 5,896.6 – 9,374.9 |  | 1,065.64 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Copper 2H Sword | 0 | 0 – 0.074 | 0 – 0.097 | — | 1% / 92% |  |  | 5,153.7 – 8,214 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 273,103 | 6,658.7 | 5,365.8 – 8,464.7 |  | 961.57 | Moonscarred Crater |
| Zephyr | 81 | Slash | Copper 2H Sword | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.2 | 3% / 93% | 310,817 | 7,578.2 | 6,107 – 9,752.3 |  | 1,138.31 | Windy Plains |
| Elder Vampire | 82 | Slash | Copper 2H Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.2 | 3% / 9% | 317,991 | 7,753.1 | 6,247.9 – 10,032.2 |  | 1,088.4 | Dreary Barrens |
| Scar Golem | 82 | Slash | Copper 2H Sword | 0 | 0 – 0.038 | 0 – 0.05 | — | 7% / 91% |  |  | 4,410.4 – 7,032.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Copper 2H Sword | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.2 | 4% / 91% | 279,529 | 6,815.3 | 5,492.3 – 8,795.5 |  | 916.01 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Copper 2H Sword | 0 | 0 – 0.017 | 0 – 0.022 | — | 3% / 91% |  |  | 5,367.5 – 8,559.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0 | 1% / 94% | 295,884 | 7,214.1 | 5,813.3 – 9,158 |  | 980.45 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Copper 2H Sword | 0.01 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 275,322 | 6,712.8 | 5,409.4 – 8,539.1 |  | 962.89 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 356,084 | 8,681.9 | 6,996.1 – 11,033.7 |  | 1,150.5 | Windy Plains |
| Black Dragon | 85 | Slash | Copper 2H Sword | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.2 | 4% / 93% | 290,669 | 7,087 | 5,711.1 – 9,120.1 |  | 939.15 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Copper 2H Sword | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.2 | 4% / 93% | 349,604 | 8,523.9 | 6,869.1 – 10,969.3 |  | 1,171.55 | Windy Plains |
| Blood Imp | 86 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 91% | 272,842 | 6,652.3 | 5,360.7 – 8,561 |  | 1,054.04 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Copper 2H Sword | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 94% | 297,707 | 7,258.5 | 5,849.2 – 9,221.7 |  | 954.44 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Copper 2H Sword | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.2 | 4% / 91% | 288,288 | 7,028.9 | 5,664.3 – 9,045.5 |  | 924.24 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Copper 2H Sword | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 2% / 91% | 307,103 | 7,487.6 | 6,033.9 – 9,636 |  | 1,020.89 | Bloodlands |
| Emerald Dragon | 88 | Slash | Copper 2H Sword | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.2 | 4% / 93% | 297,946 | 7,264.4 | 5,854.1 – 9,347.3 |  | 944.95 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 2% / 91% | 312,445 | 7,617.9 | 6,138.8 – 9,803.6 |  | 995.51 | Bloodlands |
| Drowned Crewman | 89 | Slash | Copper 2H Sword | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0.1 | 2% / 91% | 329,009 | 8,021.8 | 6,464.3 – 10,365.4 |  | 1,032.36 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Copper 2H Sword | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.2 | 4% / 93% | 318,806 | 7,773 | 6,263.9 – 10,000.6 |  | 1,014.21 | Bloodlands |
| Blood Summoner | 90 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 325,552 | 7,937.5 | 6,396.3 – 10,079.7 |  | 1,029.34 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Copper 2H Sword | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.3 | 5% / 93% | 307,843 | 7,505.7 | 6,048.6 – 9,658.9 |  | 948.63 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Copper 2H Sword | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0 | 3% / 93% | 288,626 | 7,037.1 | 5,670.8 – 9,019.3 |  | 916.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 2% / 94% | 326,982 | 7,972.3 | 6,424.4 – 10,131.5 |  | 1,000.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 91% | 341,409 | 8,324.1 | 6,707.9 – 10,741.4 |  | 1,041.16 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Copper 2H Sword | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0 | 2% / 94% | 285,196 | 6,953.5 | 5,603.4 – 8,820.8 |  | 972.95 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Copper 2H Sword | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 3% / 91% | 344,884 | 8,408.8 | 6,776.2 – 10,821.4 |  | 1,045.56 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Copper 2H Sword | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.2 | 4% / 93% | 411,977 | 10,044.6 | 8,094.6 – 12,910.5 |  | 1,172.77 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Copper 2H Sword | 0 | 0 – 0.025 | 0 – 0.033 | — | 5% / 92% |  |  | 4,976.1 – 7,935.9 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Copper 2H Sword | 0 | 0 – 0.017 | 0 – 0.022 | — | 3% / 91% |  |  | 5,454.6 – 8,698.5 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Copper 2H Sword | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.1 | 3% / 93% | 276,794 | 6,748.6 | 5,438.3 – 8,669.5 |  | 907.05 | Storm Valley |
| Storm Elemental | 92 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1% / 94% | 246,232 | 6,003.5 | 4,837.8 – 7,622.1 |  | 937.58 | Storm Valley |
| Storm Fang | 92 | Slash | Copper 2H Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 92% | 334,987 | 8,167.5 | 6,581.7 – 10,510.9 |  | 1,111.8 | Storm Valley |
| Storm Lynx | 92 | Slash | Copper 2H Sword | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 3% / 93% | 313,458 | 7,642.6 | 6,158.9 – 9,820.6 |  | 1,042.01 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Copper 2H Sword | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.2 | 4% / 93% | 368,002 | 8,972.4 | 7,230.6 – 11,534.4 |  | 1,043.24 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Copper 2H Sword | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.2 | 3% / 91% | 296,884 | 7,238.5 | 5,833.2 – 9,315.2 |  | 840.46 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Copper 2H Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 91% | 298,601 | 7,280.4 | 5,866.8 – 9,369.2 |  | 1,017.02 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Copper 2H Sword | 0 | 0 – 0.035 | 0 – 0.046 | — | 6% / 93% |  |  | 5,287.2 – 8,430.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Copper 2H Sword | 0 | 0 – 0.012 | 0 – 0.015 | — | 3% / 94% |  |  | 5,360.1 – 8,547.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 372,749 | 9,088.2 | 7,323.6 – 11,536.2 |  | 1,056.69 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Copper 2H Sword | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.1 | 3% / 91% | 269,379 | 6,567.9 | 5,292.7 – 8,452.3 |  | 889.78 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.032 | 0 – 0.042 | — | 6% / 91% |  |  | 5,212.5 – 8,311.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.042 | 0 – 0.055 | — | 8% / 93% |  |  | 5,325.7 – 8,491.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.011 | 0 – 0.015 | — | 3% / 94% |  |  | 4,332.8 – 6,909.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Copper 2H Sword | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 2% / 92% | 345,200 | 8,416.5 | 6,782.3 – 10,831.4 |  | 1,049.62 | Drowned Abyss |
| Drowned One | 95 | Slash | Copper 2H Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 94% | 355,196 | 8,660.2 | 6,978.7 – 10,991.8 |  | 1,080.01 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Copper 2H Sword | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.2 | 4% / 93% | 280,688 | 6,843.6 | 5,514.9 – 8,792.5 |  | 1,015.58 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 94% | 308,999 | 7,533.9 | 6,071 – 9,561.3 |  | 936.77 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 186,593 | 4,549.4 | 3,666 – 5,768.3 |  | 646.08 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Copper Mallet | 0.781 | 0.757 – 0.88 | 0.618 – 1.568 | 351.4 | 82% / 2% | 881 | 21.5 | 16.4 – 29.6 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Copper Mallet | 0.806 | 0.783 – 0.912 | 0.634 – 1.643 | 362.6 | 81% / 25% | 1,216 | 29.6 | 22.5 – 41 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Copper Mallet | 0.725 | 0.705 – 0.811 | 0.584 – 1.29 | 326.2 | 74% / 7% | 3,929 | 95.8 | 73.7 – 131.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Copper Mallet | 1.156 | 1.131 – 1.263 | 0.941 – 1.654 | 260.1 | 75% / 3% | 2,831 | 69 | 53.7 – 91 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Copper Mallet | 1.253 | 1.224 – 1.378 | 1.013 – 1.789 | 282 | 77% / 38% | 2,666 | 65 | 50.4 – 86.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Copper Mallet | 1.11 | 1.096 – 1.2 | 0.922 – 1.556 | 199.8 | 65% / 36% | 3,380 | 82.4 | 65.1 – 107.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Copper Mallet | 1.053 | 1.038 – 1.129 | 0.88 – 1.37 | 157.9 | 61% / 83% | 12,034 | 293.4 | 230.3 – 381.3 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Copper Mallet | 0.981 | 0.969 – 1.058 | 0.818 – 1.362 | 176.5 | 59% / 56% | 11,278 | 275 | 215.9 – 359.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Copper Mallet | 0.944 | 0.937 – 1.006 | 0.787 – 1.204 | 121.4 | 48% / 49% | 6,677 | 162.8 | 128.7 – 210.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Copper Mallet | 1.022 | 1.008 – 1.1 | 0.853 – 1.371 | 153.3 | 53% / 71% | 17,142 | 418 | 328.9 – 542.8 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Copper Mallet | 0.507 | 0.501 – 0.529 | 0.418 – 0.591 | 28.5 | 3% / 65% | 14,272 | 348 | 280 – 455.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Copper Mallet | 0.728 | 0.721 – 0.774 | 0.604 – 0.899 | 81.9 | 35% / 59% | 13,913 | 339.2 | 270.1 – 441.6 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Copper Mallet | 0.622 | 0.615 – 0.658 | 0.516 – 0.761 | 80 | 33% / 88% | 25,898 | 631.4 | 503.4 – 811 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Copper Mallet | 0.34 | 0.338 – 0.36 | 0.281 – 0.405 | 23.5 | 17% / 9% | 39,935 | 973.7 | 785.1 – 1,261.7 |  | 153.84 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Copper Mallet | 0.731 | 0.724 – 0.774 | 0.608 – 0.887 | 65.8 | 32% / 81% | 54,600 | 1,331.2 | 1,070.2 – 1,729.7 |  | 279.46 | Slime Forest |
| Bee | 23 | Crush | Copper Mallet | 0.576 | 0.574 – 0.611 | 0.477 – 0.691 | 37 | 24% / 81% | 86,297 | 2,104.1 | 1,689.2 – 2,753.8 |  | 433.6 | Stinging Nest |
| Undead Farmer | 23 | Crush | Copper Mallet | 0.958 | 0.949 – 1.011 | 0.797 – 1.137 | 57.5 | 42% / 73% | 28,500 | 694.9 | 558.6 – 903.6 |  | 66.81 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Copper Mallet | 0.536 | 0.533 – 0.57 | 0.448 – 0.647 | 48.3 | 26% / 76% | 51,918 | 1,265.8 | 1,016.8 – 1,654.1 |  | 241.24 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Copper Mallet | 0.117 | 0.115 – 0.121 | 0.095 – 0.135 | 3.5 | 1% / 91% | 58,019 | 1,414.6 | 1,140.8 – 1,819.4 |  | 315.6 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Copper Mallet | 0.373 | 0.37 – 0.392 | 0.307 – 0.438 | 17.7 | 16% / 84% | 100,396 | 2,447.8 | 1,980.6 – 3,192.1 |  | 579.2 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Copper Mallet | 0.313 | 0.309 – 0.327 | 0.257 – 0.366 | 15.6 | 15% / 92% | 62,537 | 1,524.7 | 1,233.1 – 1,953.9 |  | 360.78 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Copper Mallet | 0.309 | 0.306 – 0.324 | 0.254 – 0.361 | 19.8 | 15% / 92% | 77,045 | 1,878.5 | 1,519.8 – 2,407.7 |  | 436.55 | Slime Forest |
| Bug Swarm | 32 | Crush | Copper Mallet | 0.348 | 0.347 – 0.368 | 0.289 – 0.418 | 26.1 | 15% / 85% | 67,870 | 1,654.8 | 1,332.3 – 2,159.2 |  | 370.33 | Green Mangroves |
| Giant Hornet | 33 | Crush | Copper Mallet | 0.447 | 0.441 – 0.467 | 0.367 – 0.523 | 17.5 | 19% / 87% | 118,758 | 2,895.5 | 2,342.8 – 3,772.3 |  | 732.82 | Stinging Nest |
| Carrion Crow | 36 | Crush | Copper Mallet | 0.4 | 0.395 – 0.418 | 0.328 – 0.469 | 15 | 17% / 87% | 81,968 | 1,998.5 | 1,616.1 – 2,602.5 |  | 507.64 | Toxic Bog |
| Creeper Vines | 36 | Crush | Copper Mallet | 0.241 | 0.239 – 0.252 | 0.199 – 0.282 | 15.5 | 13% / 92% | 77,244 | 1,883.3 | 1,523.1 – 2,403.1 |  | 470.39 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Copper Mallet | 0.356 | 0.352 – 0.373 | 0.292 – 0.417 | 12.8 | 17% / 81% | 62,300 | 1,519 | 1,227.7 – 1,986 |  | 366.54 | Murkwoods |
| Treant | 36 | Crush | Copper Mallet | 0 | 0 – 0.522 | 0 – 0.691 | — | 27% / 87% |  |  | 887.7 – 1,415.7 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Copper Mallet | 0.278 | 0.274 – 0.291 | 0.227 – 0.325 | 9.3 | 13% / 83% | 121,889 | 2,971.8 | 2,399.9 – 3,883.8 |  | 754.36 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Copper Mallet | 0.348 | 0.344 – 0.364 | 0.285 – 0.408 | 13.6 | 17% / 83% | 80,262 | 1,956.9 | 1,581.9 – 2,554.6 |  | 495.69 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Copper Mallet | 1.318 | 1.303 – 1.372 | 1.084 – 1.529 | 39.5 | 68% / 83% | 87,762 | 2,139.8 | 1,717.6 – 2,798.4 |  | 515.48 | Silted Oasis |
| Will O Wisp | 41 | Crush | Copper Mallet | 0.122 | 0.126 – 0.139 | 0.105 – 0.199 | 3.7 | 11% / 93% | 85,564 | 2,086.2 | 1,679.9 – 2,683.1 |  | 528.84 | Misty Thicket |
| Siltspinner | 42 | Crush | Copper Mallet | 0.291 | 0.287 – 0.303 | 0.237 – 0.339 | 8.2 | 14% / 88% | 119,608 | 2,916.2 | 2,354.4 – 3,799.3 |  | 672.44 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Copper Mallet | 0.145 | 0.143 – 0.151 | 0.118 – 0.169 | 4.3 | 7% / 84% | 111,292 | 2,713.5 | 2,188.8 – 3,539.9 |  | 667.93 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Copper Mallet | 0.182 | 0.18 – 0.19 | 0.148 – 0.212 | 6.1 | 1% / 93% | 82,827 | 2,019.4 | 1,629.6 – 2,596.2 |  | 513.2 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Copper Mallet | 0.292 | 0.288 – 0.305 | 0.239 – 0.341 | 10.1 | 13% / 88% | 83,808 | 2,043.4 | 1,650.5 – 2,660.3 |  | 519.18 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Copper Mallet | 0.267 | 0.263 – 0.279 | 0.217 – 0.311 | 7.5 | 14% / 84% | 73,693 | 1,796.8 | 1,450.4 – 2,346.1 |  | 452.67 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Copper Mallet | 0.262 | 0.258 – 0.273 | 0.213 – 0.305 | 7.8 | 12% / 88% | 91,572 | 2,232.7 | 1,802.4 – 2,909.1 |  | 565.88 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Copper Mallet | 0.082 | 0.081 – 0.085 | 0.067 – 0.095 | 2.2 | 5% / 93% | 159,849 | 3,897.4 | 3,142.2 – 5,013 |  | 951.79 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Copper Mallet | 0.104 | 0.102 – 0.107 | 0.084 – 0.12 | 1.1 | 9% / 9% | 111,048 | 2,707.5 | 2,182.3 – 3,500.4 |  | 649.93 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Copper Mallet | 0.24 | 0.236 – 0.25 | 0.195 – 0.279 | 4.1 | 12% / 9% | 123,217 | 3,004.2 | 2,423.2 – 3,873.5 |  | 721.15 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Copper Mallet | 0.162 | 0.16 – 0.169 | 0.132 – 0.189 | 5.2 | 8% / 84% | 104,533 | 2,548.7 | 2,056.3 – 3,324.1 |  | 624.43 | Green Mangroves |
| Sea Griffin | 45 | Crush | Copper Mallet | 0.305 | 0.301 – 0.318 | 0.248 – 0.355 | 7.6 | 14% / 89% | 132,764 | 3,237 | 2,613.1 – 4,209.7 |  | 726.85 | Sea Cliffside |
| Spitterfish | 45 | Crush | Copper Mallet | 0.172 | 0.179 – 0.198 | 0.149 – 0.289 | 6.2 | 12% / 89% | 141,303 | 3,445.2 | 2,777.6 – 4,479.3 |  | 807.07 | Crescent Lake |
| Toxic Moth | 45 | Crush | Copper Mallet | 0.139 | 0.136 – 0.145 | 0.113 – 0.161 | 3.6 | 8% / 93% | 90,534 | 2,207.4 | 1,780.2 – 2,837.5 |  | 559.13 | Toxic Bog |
| Oak Treant | 46 | Crush | Copper Mallet | 0 | 0 – 0.34 | 0 – 0.45 | — | 21% / 85% |  |  | 1,236.7 – 2,047.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Copper Mallet | 0.27 | 0.266 – 0.282 | 0.22 – 0.314 | 6.4 | 13% / 89% | 85,074 | 2,074.2 | 1,674 – 2,692.2 |  | 527.02 | Murkwoods |
| Silt Scuttler | 47 | Crush | Copper Mallet | 0.248 | 0.244 – 0.258 | 0.202 – 0.288 | 5.9 | 13% / 85% | 106,687 | 2,601.2 | 2,099 – 3,392.6 |  | 586.51 | Silted Oasis |
| Sailfish | 48 | Crush | Copper Mallet | 0.092 | 0.095 – 0.105 | 0.079 – 0.149 | 3 | 7% / 85% | 137,485 | 3,352.1 | 2,699.8 – 4,366.1 |  | 782.2 | Crescent Lake |
| Plaguewing | 50 | Crush | Copper Mallet | 0.177 | 0.175 – 0.185 | 0.144 – 0.206 | 3.8 | 9% / 9% | 134,656 | 3,283.1 | 2,647.9 – 4,234.1 |  | 776.52 | Toxic Bog |
| Spirit Stag | 50 | Crush | Copper Mallet | 0.138 | 0.143 – 0.157 | 0.119 – 0.215 | 3.4 | 11% / 86% | 98,746 | 2,407.6 | 1,939.2 – 3,134.5 |  | 596.16 | Misty Thicket |
| Wolf | 50 | Crush | Copper Mallet | 0.126 | 0.124 – 0.132 | 0.103 – 0.147 | 3.2 | 7% / 86% | 102,304 | 2,494.3 | 2,011.5 – 3,248.7 |  | 627.63 | Towering Divide |
| Nightfang Fish | 51 | Crush | Copper Mallet | 0.13 | 0.135 – 0.148 | 0.112 – 0.203 | 3.5 | 1% / 86% | 157,305 | 3,835.3 | 3,089.1 – 4,993.8 |  | 829.32 | Crescent Lake |
| Wyvern | 51 | Crush | Copper Mallet | 0.093 | 0.091 – 0.096 | 0.075 – 0.108 | 1.3 | 6% / 87% | 113,415 | 2,765.2 | 2,228.9 – 3,596.9 |  | 667.33 | Dragon's Pass |
| Harpy | 52 | Crush | Copper Mallet | 0.234 | 0.23 – 0.244 | 0.19 – 0.272 | 4.7 | 12% / 9% | 142,417 | 3,472.3 | 2,801.1 – 4,474.5 |  | 828.98 | Towering Divide |
| Silt Mosquito | 52 | Crush | Copper Mallet | 0.123 | 0.122 – 0.129 | 0.101 – 0.144 | 4 | 6% / 9% | 185,721 | 4,528.2 | 3,652.3 – 5,838.9 |  | 958.61 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Copper Mallet | 0.176 | 0.173 – 0.184 | 0.143 – 0.204 | 3.5 | 1% / 87% | 114,789 | 2,798.7 | 2,257.1 – 3,645.8 |  | 688.92 | Murkwoods |
| Sea Pelican | 53 | Crush | Copper Mallet | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 1.2 | 3% / 87% | 148,699 | 3,625.5 | 2,922.4 – 4,715.8 |  | 731.04 | Sea Cliffside |
| Culfish | 54 | Crush | Copper Mallet | 0.08 | 0.083 – 0.091 | 0.069 – 0.121 | 2.1 | 7% / 93% | 161,435 | 3,936 | 3,171.1 – 5,045.8 |  | 856.5 | Crescent Lake |
| Gas Ball | 54 | Crush | Copper Mallet | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 2.5 | 3% / 93% | 189,551 | 4,621.6 | 3,726.3 – 5,914.6 |  | 966.01 | Blackstone Basin |
| Willow Treant | 54 | Crush | Copper Mallet | 0 | 0 – 0.137 | 0 – 0.18 | — | 11% / 93% |  |  | 1,895.3 – 3,017.9 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Copper Mallet | 0.101 | 0.1 – 0.106 | 0.082 – 0.118 | 1.9 | 6% / 87% | 146,574 | 3,573.7 | 2,881.1 – 4,650.6 |  | 802.46 | Towering Divide |
| Green Dragon | 55 | Crush | Copper Mallet | 0.151 | 0.148 – 0.156 | 0.122 – 0.175 | 1.8 | 9% / 91% | 173,231 | 4,223.6 | 3,404.9 – 5,450.5 |  | 853.44 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Copper Mallet | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 1 | 4% / 93% | 110,877 | 2,703.3 | 2,178.9 – 3,461.7 |  | 656.91 | Murkwoods |
| SeaGullwing | 56 | Crush | Copper Mallet | 0.141 | 0.138 – 0.146 | 0.114 – 0.163 | 2.6 | 8% / 9% | 181,408 | 4,423 | 3,566.3 – 5,710.3 |  | 886.22 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Copper Mallet | 0.12 | 0.124 – 0.136 | 0.103 – 0.189 | 2.8 | 1% / 87% | 145,182 | 3,539.8 | 2,851.2 – 4,606.9 |  | 741.46 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Copper Mallet | 0.159 | 0.156 – 0.166 | 0.129 – 0.185 | 2.5 | 9% / 91% | 162,810 | 3,969.6 | 3,200.6 – 5,125.5 |  | 795.37 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Copper Mallet | 0 | 0 – 0.182 | 0 – 0.239 | — | 13% / 88% |  |  | 3,338.4 – 5,367.1 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Copper Mallet | 0.079 | 0.077 – 0.082 | 0.064 – 0.091 | 0.9 | 6% / 93% | 171,283 | 4,176.1 | 3,365.9 – 5,344.6 |  | 792.66 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Copper Mallet | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 1 | 4% / 88% | 121,666 | 2,966.4 | 2,391 – 3,857.9 |  | 671.61 | Desert Plains |
| Stone Elemental | 60 | Crush | Copper Mallet | 0 | 0 – 0.215 | 0 – 0.283 | — | 14% / 91% |  |  | 2,483.3 – 3,951.8 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Copper Mallet | 0 | 0 – 0.11 | 0 – 0.144 | — | 8% / 88% |  |  | 2,868.7 – 4,645.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Copper Mallet | 0 | 0 – 0.088 | 0 – 0.116 | — | 8% / 94% |  |  | 3,552.5 – 5,661.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Copper Mallet | 0.109 | 0.111 – 0.121 | 0.094 – 0.147 | 1.6 | 9% / 88% | 182,303 | 4,444.8 | 3,581.8 – 5,782.1 |  | 836.75 | Mausoleum |
| Phantasm Orb | 62 | Crush | Copper Mallet | 0.035 | 0.035 – 0.038 | 0.03 – 0.046 | 0.5 | 3% / 93% | 192,496 | 4,693.4 | 3,782.1 – 5,998.6 |  | 885.35 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Copper Mallet | 0.099 | 0.101 – 0.11 | 0.085 – 0.136 | 1.5 | 8% / 91% | 162,868 | 3,971 | 3,199.9 – 5,119.9 |  | 749.08 | Mausoleum |
| Sea Pegasus | 62 | Crush | Copper Mallet | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.6 | 3% / 94% | 176,620 | 4,306.3 | 3,470.6 – 5,503 |  | 802.43 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Copper Mallet | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 0.4 | 6% / 9% | 150,960 | 3,680.6 | 2,966.2 – 4,761.5 |  | 782.5 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Copper Mallet | 0.089 | 0.088 – 0.093 | 0.073 – 0.104 | 1.2 | 6% / 89% | 209,808 | 5,115.4 | 4,123.3 – 6,617.4 |  | 955.15 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Copper Mallet | 0.058 | 0.059 – 0.064 | 0.05 – 0.076 | 0.8 | 5% / 94% | 197,564 | 4,816.9 | 3,881.7 – 6,152.3 |  | 893.93 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Copper Mallet | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 1 | 4% / 88% | 187,633 | 4,574.8 | 3,687.3 – 5,949.6 |  | 908.96 | Towering Divide |
| Blue Dragon | 65 | Crush | Copper Mallet | 0.101 | 0.099 – 0.104 | 0.082 – 0.117 | 1.1 | 7% / 92% | 209,904 | 5,117.8 | 4,125.1 – 6,585.1 |  | 923.34 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Copper Mallet | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 1.1 | 6% / 92% | 216,659 | 5,282.5 | 4,257.9 – 6,796.9 |  | 932.47 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Copper Mallet | 0 | 0 – 0.14 | 0 – 0.184 | — | 11% / 92% |  |  | 3,855.1 – 6,141.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Copper Mallet | 0.087 | 0.086 – 0.091 | 0.071 – 0.101 | 1.1 | 6% / 92% | 204,253 | 4,980 | 4,014 – 6,407.8 |  | 914.88 | Desert Plains |
| Young Black Dragon | 66 | Crush | Copper Mallet | 0.115 | 0.113 – 0.119 | 0.093 – 0.134 | 1.4 | 8% / 91% | 216,300 | 5,273.7 | 4,251.1 – 6,785.3 |  | 883.54 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Copper Mallet | 0.041 | 0.04 – 0.042 | 0.033 – 0.048 | 0.5 | 3% / 89% | 191,356 | 4,665.6 | 3,760 – 6,035.5 |  | 799.82 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Copper Mallet | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.6 | 5% / 94% | 169,669 | 4,136.8 | 3,334 – 5,276.1 |  | 791.69 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Copper Mallet | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.4 | 3% / 9% | 231,079 | 5,634.1 | 4,540.5 – 7,288.9 |  | 990.63 | Desert Plains |
| Sea Drake | 70 | Crush | Copper Mallet | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 2% / 89% | 211,947 | 5,167.6 | 4,164.3 – 6,700.7 |  | 908.61 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Copper Mallet | 0 | 0 – 0.062 | 0 – 0.082 | — | 6% / 9% |  |  | 3,501.2 – 5,621.6 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Copper Mallet | 0.093 | 0.091 – 0.096 | 0.075 – 0.107 | 1 | 7% / 89% | 195,736 | 4,772.4 | 3,846.6 – 6,170.6 |  | 864.47 | Glowing Depths |
| Glowsquid | 72 | Crush | Copper Mallet | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.5 | 4% / 94% | 183,692 | 4,478.7 | 3,609.4 – 5,709.6 |  | 851.83 | Glowing Depths |
| Glowing Eel | 73 | Crush | Copper Mallet | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.5 | 4% / 89% | 207,209 | 5,052.1 | 4,071.5 – 6,535.6 |  | 904.25 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Copper Mallet | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.4 | 4% / 94% | 184,964 | 4,509.7 | 3,634.4 – 5,747.5 |  | 854.21 | Glowing Depths |
| Sand Drake | 73 | Crush | Copper Mallet | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 0.7 | 6% / 9% | 264,237 | 6,442.5 | 5,192.3 – 8,332.6 |  | 1,035.85 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Copper Mallet | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.3 | 4% / 94% | 188,045 | 4,584.8 | 3,694.8 – 5,841.8 |  | 859.58 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Copper Mallet | 0 | 0 – 0.035 | 0 – 0.046 | — | 5% / 91% |  |  | 3,116.7 – 4,970.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Copper Mallet | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.2 | 2% / 94% | 222,090 | 5,414.9 | 4,363.6 – 6,891 |  | 908.91 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Copper Mallet | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 3% / 94% | 190,397 | 4,642.2 | 3,740.8 – 5,899.2 |  | 865.02 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Copper Mallet | 0.06 | 0.059 – 0.062 | 0.049 – 0.069 | 0.4 | 5% / 92% | 242,788 | 5,919.5 | 4,770.6 – 7,617.5 |  | 971.39 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Copper Mallet | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 0.8 | 5% / 92% | 249,702 | 6,088.1 | 4,906.9 – 7,833.9 |  | 1,066.27 | Windy Plains |
| Sand Sentinel | 77 | Crush | Copper Mallet | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 94% | 243,915 | 5,947 | 4,792.3 – 7,565.3 |  | 933.79 | Sea of Sand |
| Wind Elemental | 78 | Crush | Copper Mallet | 0.02 | 0.02 – 0.021 | 0.016 – 0.024 | 0.2 | 2% / 94% | 326,872 | 7,969.6 | 6,422.4 – 10,136.9 |  | 1,128.06 | Windy Plains |
| Baby Wurm | 79 | Crush | Copper Mallet | 0 | 0 – 0.034 | 0 – 0.044 | — | 5% / 91% |  |  | 5,279.2 – 8,425 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Copper Mallet | 0.018 | 0.018 – 0.02 | 0.016 – 0.023 | 0.2 | 2% / 94% | 220,840 | 5,384.4 | 4,339 – 6,853.5 |  | 907.24 | Dreary Barrens |
| Nightwing | 79 | Crush | Copper Mallet | 0 | 0 – 0.089 | 0 – 0.117 | — | 8% / 92% |  |  | 4,099.1 – 6,533.7 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Copper Mallet | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 0.6 | 5% / 9% | 210,384 | 5,129.5 | 4,134.1 – 6,634.8 |  | 869.26 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Copper Mallet | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 94% | 279,410 | 6,812.4 | 5,489.7 – 8,661.7 |  | 993.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Copper Mallet | 0.039 | 0.039 – 0.041 | 0.032 – 0.046 | 0.2 | 4% / 92% | 256,012 | 6,242 | 5,030.2 – 8,032.7 |  | 910.59 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Copper Mallet | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0.3 | 5% / 93% | 300,084 | 7,316.5 | 5,896.2 – 9,374 |  | 1,065.53 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Copper Mallet | 0 | 0 – 0.101 | 0 – 0.132 | — | 9% / 92% |  |  | 5,153.9 – 8,214.6 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Copper Mallet | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 94% | 273,102 | 6,658.7 | 5,365.8 – 8,464.6 |  | 961.57 | Moonscarred Crater |
| Zephyr | 81 | Crush | Copper Mallet | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.3 | 3% / 93% | 310,806 | 7,577.9 | 6,106.8 – 9,751.9 |  | 1,138.27 | Windy Plains |
| Elder Vampire | 82 | Crush | Copper Mallet | 0.05 | 0.048 – 0.051 | 0.04 – 0.057 | 0.4 | 5% / 9% | 317,935 | 7,751.8 | 6,247.1 – 10,028.8 |  | 1,088.21 | Dreary Barrens |
| Scar Golem | 82 | Crush | Copper Mallet | 0 | 0 – 0.036 | 0 – 0.047 | — | 4% / 91% |  |  | 4,411 – 7,033.6 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Copper Mallet | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 2% / 91% | 279,554 | 6,815.9 | 5,492.6 – 8,796.3 |  | 916.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Copper Mallet | 0 | 0 – 0.025 | 0 – 0.033 | — | 4% / 91% |  |  | 5,367.5 – 8,559.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Copper Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0 | 1% / 94% | 295,884 | 7,214.1 | 5,813.3 – 9,158 |  | 980.45 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Copper Mallet | 0.029 | 0.029 – 0.031 | 0.025 – 0.035 | 0.3 | 3% / 94% | 275,283 | 6,711.8 | 5,408.7 – 8,538.1 |  | 962.76 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Copper Mallet | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 1% / 94% | 356,083 | 8,681.9 | 6,996.1 – 11,033.6 |  | 1,150.5 | Windy Plains |
| Black Dragon | 85 | Crush | Copper Mallet | 0.041 | 0.04 – 0.043 | 0.033 – 0.048 | 0.2 | 4% / 93% | 290,660 | 7,086.7 | 5,711 – 9,119.8 |  | 939.12 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Copper Mallet | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 0.1 | 3% / 93% | 349,622 | 8,524.3 | 6,869.3 – 10,970 |  | 1,171.61 | Windy Plains |
| Blood Imp | 86 | Crush | Copper Mallet | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.2 | 3% / 91% | 272,818 | 6,651.7 | 5,360.3 – 8,560.1 |  | 1,053.95 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Copper Mallet | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.1 | 3% / 94% | 297,688 | 7,258.1 | 5,848.9 – 9,221.2 |  | 954.38 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Copper Mallet | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.1 | 2% / 91% | 288,307 | 7,029.4 | 5,664.6 – 9,046.2 |  | 924.3 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Copper Mallet | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 91% | 307,102 | 7,487.6 | 6,033.8 – 9,635.9 |  | 1,020.89 | Bloodlands |
| Emerald Dragon | 88 | Crush | Copper Mallet | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 0.2 | 4% / 93% | 297,938 | 7,264.2 | 5,853.9 – 9,347 |  | 944.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Copper Mallet | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.1 | 2% / 91% | 312,445 | 7,617.9 | 6,138.8 – 9,803.6 |  | 995.51 | Bloodlands |
| Drowned Crewman | 89 | Crush | Copper Mallet | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.1 | 2% / 91% | 329,008 | 8,021.7 | 6,464.3 – 10,365.4 |  | 1,032.36 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Copper Mallet | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.1 | 3% / 93% | 318,821 | 7,773.3 | 6,264.2 – 10,001.1 |  | 1,014.26 | Bloodlands |
| Blood Summoner | 90 | Crush | Copper Mallet | 0.019 | 0.018 – 0.019 | 0.015 – 0.021 | 0.1 | 2% / 94% | 325,537 | 7,937.1 | 6,396 – 10,079.3 |  | 1,029.29 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Copper Mallet | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.2 | 5% / 93% | 307,850 | 7,505.8 | 6,048.7 – 9,659.1 |  | 948.65 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Copper Mallet | 0.034 | 0.033 – 0.035 | 0.028 – 0.04 | 0.1 | 4% / 93% | 288,624 | 7,037.1 | 5,670.7 – 9,019.2 |  | 916.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Copper Mallet | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 2% / 94% | 326,982 | 7,972.3 | 6,424.4 – 10,131.5 |  | 1,000.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Copper Mallet | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.1 | 2% / 91% | 341,408 | 8,324.1 | 6,707.9 – 10,741.4 |  | 1,041.16 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Copper Mallet | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.1 | 4% / 94% | 285,185 | 6,953.2 | 5,603.2 – 8,820.5 |  | 972.91 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Copper Mallet | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.2 | 5% / 91% | 344,857 | 8,408.1 | 6,775.8 – 10,820.4 |  | 1,045.48 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Copper Mallet | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.2 | 3% / 93% | 412,002 | 10,045.2 | 8,095 – 12,911.2 |  | 1,172.84 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Copper Mallet | 0 | 0 – 0.024 | 0 – 0.031 | — | 3% / 92% |  |  | 4,976.2 – 7,936 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Copper Mallet | 0 | 0 – 0.015 | 0 – 0.019 | — | 2% / 91% |  |  | 5,454.9 – 8,699.1 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Copper Mallet | 0.035 | 0.035 – 0.036 | 0.029 – 0.041 | 0.1 | 4% / 93% | 276,791 | 6,748.6 | 5,438.3 – 8,669.4 |  | 907.04 | Storm Valley |
| Storm Elemental | 92 | Crush | Copper Mallet | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 1% / 94% | 246,232 | 6,003.5 | 4,837.8 – 7,622.1 |  | 937.58 | Storm Valley |
| Storm Fang | 92 | Crush | Copper Mallet | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.2 | 3% / 92% | 334,960 | 8,166.9 | 6,581.3 – 10,509.9 |  | 1,111.71 | Storm Valley |
| Storm Lynx | 92 | Crush | Copper Mallet | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.2 | 4% / 93% | 313,448 | 7,642.4 | 6,158.7 – 9,820.3 |  | 1,041.98 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Copper Mallet | 0.035 | 0.034 – 0.036 | 0.029 – 0.041 | 0.2 | 4% / 93% | 368,009 | 8,972.6 | 7,230.7 – 11,534.6 |  | 1,043.26 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Copper Mallet | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 91% | 296,904 | 7,239 | 5,833.5 – 9,315.9 |  | 840.52 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Copper Mallet | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.1 | 2% / 91% | 298,600 | 7,280.3 | 5,866.8 – 9,369.2 |  | 1,017.02 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Copper Mallet | 0 | 0 – 0.058 | 0 – 0.076 | — | 7% / 93% |  |  | 5,286.9 – 8,429.5 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Copper Mallet | 0 | 0 – 0.017 | 0 – 0.023 | — | 3% / 94% |  |  | 5,360 – 8,547.6 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Copper Mallet | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 1% / 94% | 372,748 | 9,088.2 | 7,323.6 – 11,536.2 |  | 1,056.69 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Copper Mallet | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.1 | 2% / 91% | 269,389 | 6,568.1 | 5,292.8 – 8,452.7 |  | 889.82 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Copper Mallet | 0 | 0 – 0.03 | 0 – 0.04 | — | 4% / 91% |  |  | 5,213 – 8,312.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Copper Mallet | 0 | 0 – 0.048 | 0 – 0.063 | — | 6% / 93% |  |  | 5,326.1 – 8,492.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Copper Mallet | 0 | 0 – 0.017 | 0 – 0.022 | — | 3% / 94% |  |  | 4,332.8 – 6,909.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Copper Mallet | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.1 | 2% / 92% | 345,200 | 8,416.5 | 6,782.3 – 10,831.4 |  | 1,049.61 | Drowned Abyss |
| Drowned One | 95 | Crush | Copper Mallet | 0.017 | 0.017 – 0.017 | 0.014 – 0.019 | 0.1 | 2% / 94% | 355,182 | 8,659.9 | 6,978.5 – 10,991.4 |  | 1,079.97 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Copper Mallet | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 0.1 | 4% / 93% | 280,692 | 6,843.7 | 5,515 – 8,792.6 |  | 1,015.59 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Copper Mallet | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 94% | 308,990 | 7,533.6 | 6,070.9 – 9,561 |  | 936.75 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Copper Mallet | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 186,593 | 4,549.4 | 3,666 – 5,768.3 |  | 646.08 | Kraken's Domain (dungeon) |

### Mốc 20

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Iron 2H Sword | 0.641 | 0.623 – 0.728 | 0.493 – 1.394 | 411.9 | 85% / 1% | 78 | 1 | 0.8 – 1.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Iron 2H Sword | 0.643 | 0.621 – 0.731 | 0.494 – 1.531 | 413.3 | 86% / 13% | 51 | 0.7 | 0.5 – 0.9 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Iron 2H Sword | 0.598 | 0.583 – 0.681 | 0.464 – 1.24 | 384.6 | 81% / 58% | 977 | 12.8 | 9.7 – 17.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Iron 2H Sword | 0.994 | 0.968 – 1.109 | 0.802 – 1.503 | 319.4 | 78% / 15% | 375 | 4.9 | 3.8 – 6.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Iron 2H Sword | 1.064 | 1.029 – 1.196 | 0.849 – 1.689 | 342 | 83% / 19% | 230 | 3 | 2.3 – 4.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Iron 2H Sword | 1.127 | 1.103 – 1.246 | 0.909 – 1.62 | 289.8 | 8% / 19% | 573 | 7.5 | 5.8 – 10 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Iron 2H Sword | 0.951 | 0.937 – 1.025 | 0.789 – 1.268 | 203.8 | 61% / 77% | 5,397 | 70.4 | 55.6 – 92.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Iron 2H Sword | 0.972 | 0.954 – 1.057 | 0.794 – 1.346 | 250 | 64% / 29% | 2,734 | 35.7 | 27.8 – 47 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Iron 2H Sword | 1.181 | 1.163 – 1.278 | 0.976 – 1.587 | 217 | 72% / 25% | 1,540 | 20.1 | 15.8 – 26.3 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Iron 2H Sword | 1.129 | 1.109 – 1.228 | 0.926 – 1.599 | 242 | 69% / 46% | 4,855 | 63.4 | 49.4 – 83.4 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Iron 2H Sword | 1.108 | 1.089 – 1.157 | 0.913 – 1.304 | 89 | 62% / 39% | 4,560 | 59.5 | 47.2 – 77 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Iron 2H Sword | 0.975 | 0.962 – 1.045 | 0.815 – 1.278 | 156.7 | 54% / 31% | 3,749 | 48.9 | 38.4 – 63.6 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Iron 2H Sword | 0.521 | 0.519 – 0.556 | 0.432 – 0.674 | 95.7 | 3% / 85% | 15,503 | 202.4 | 160.5 – 258.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Iron 2H Sword | 0.51 | 0.507 – 0.542 | 0.427 – 0.623 | 50.5 | 26% / 87% | 26,304 | 343.3 | 275.9 – 447.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Iron 2H Sword | 0.966 | 0.957 – 1.029 | 0.806 – 1.224 | 124.2 | 47% / 67% | 26,117 | 340.9 | 269.5 – 440.9 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Iron 2H Sword | 0.959 | 0.947 – 1.016 | 0.792 – 1.167 | 88.1 | 43% / 67% | 42,033 | 548.6 | 435.3 – 710.8 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Iron 2H Sword | 0.936 | 0.926 – 0.99 | 0.774 – 1.125 | 80.3 | 43% / 52% | 13,110 | 171.1 | 136.4 – 223.1 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Iron 2H Sword | 0.523 | 0.518 – 0.555 | 0.435 – 0.646 | 67.2 | 26% / 57% | 26,860 | 350.6 | 281.6 – 455.8 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Iron 2H Sword | 0.237 | 0.233 – 0.247 | 0.193 – 0.276 | 10.2 | 15% / 9% | 41,720 | 544.6 | 439.9 – 701.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Iron 2H Sword | 0.774 | 0.769 – 0.82 | 0.643 – 0.921 | 52.4 | 33% / 74% | 56,629 | 739.2 | 594 – 963.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Iron 2H Sword | 0.271 | 0.27 – 0.287 | 0.225 – 0.324 | 19.4 | 13% / 9% | 46,357 | 605.1 | 489.8 – 782.8 |  | 0.09 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Iron 2H Sword | 0.265 | 0.264 – 0.28 | 0.219 – 0.318 | 24.3 | 13% / 9% | 57,039 | 744.5 | 599.9 – 964.5 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Iron 2H Sword | 0.701 | 0.694 – 0.74 | 0.581 – 0.857 | 75.1 | 32% / 76% | 40,235 | 525.2 | 419.9 – 685 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Iron 2H Sword | 0.669 | 0.663 – 0.704 | 0.554 – 0.784 | 37.4 | 28% / 78% | 74,084 | 967 | 776.3 – 1,268.1 |  | 15.6 | Stinging Nest |
| Carrion Crow | 36 | Slash | Iron 2H Sword | 0.724 | 0.718 – 0.762 | 0.6 – 0.851 | 38.8 | 3% / 79% | 52,678 | 687.6 | 551.9 – 901.1 |  | 23.49 | Toxic Bog |
| Creeper Vines | 36 | Slash | Iron 2H Sword | 0.218 | 0.217 – 0.231 | 0.18 – 0.261 | 20 | 11% / 91% | 60,347 | 787.7 | 637.2 – 1,010.2 |  | 22.55 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Iron 2H Sword | 0.354 | 0.352 – 0.373 | 0.293 – 0.419 | 18.2 | 16% / 68% | 39,662 | 517.7 | 418.9 – 679.2 |  | 1.11 | Murkwoods |
| Treant | 36 | Slash | Iron 2H Sword | 0.018 | 0.02 – 0.808 | 0.016 – 1.055 | 0.9 | 4% / 79% | 31,409 | 410 | 320.4 – 526.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Iron 2H Sword | 0.275 | 0.273 – 0.288 | 0.226 – 0.323 | 13.1 | 12% / 72% | 80,672 | 1,053 | 851.1 – 1,380.8 |  | 83.01 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Iron 2H Sword | 0.408 | 0.405 – 0.428 | 0.336 – 0.477 | 22.8 | 19% / 72% | 53,789 | 702.1 | 566.5 – 919.3 |  | 67.4 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Iron 2H Sword | 0.55 | 0.545 – 0.577 | 0.454 – 0.643 | 23.6 | 25% / 71% | 60,008 | 783.3 | 631.6 – 1,025.2 |  | 130.51 | Silted Oasis |
| Will O Wisp | 41 | Slash | Iron 2H Sword | 0.099 | 0.102 – 0.114 | 0.085 – 0.189 | 4.2 | 9% / 91% | 68,892 | 899.2 | 724.3 – 1,156.4 |  | 56.91 | Misty Thicket |
| Siltspinner | 42 | Slash | Iron 2H Sword | 0.648 | 0.642 – 0.679 | 0.535 – 0.756 | 26 | 28% / 82% | 82,493 | 1,076.8 | 866.9 – 1,407.3 |  | 200.74 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Iron 2H Sword | 0.254 | 0.251 – 0.266 | 0.208 – 0.297 | 10.9 | 12% / 73% | 75,783 | 989.2 | 799.3 – 1,295.1 |  | 148.39 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Iron 2H Sword | 0.171 | 0.168 – 0.178 | 0.14 – 0.2 | 8.1 | 8% / 92% | 66,826 | 872.3 | 704.2 – 1,120.5 |  | 71.05 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Iron 2H Sword | 0.64 | 0.634 – 0.671 | 0.527 – 0.749 | 31.6 | 27% / 81% | 57,254 | 747.3 | 600.8 – 977 |  | 36.44 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Iron 2H Sword | 0.281 | 0.277 – 0.293 | 0.23 – 0.328 | 11.3 | 13% / 73% | 50,484 | 659 | 532.6 – 863 |  | 24.24 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Iron 2H Sword | 0.588 | 0.582 – 0.617 | 0.485 – 0.687 | 25.2 | 25% / 82% | 63,646 | 830.8 | 669 – 1,085.7 |  | 68.55 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Iron 2H Sword | 0.143 | 0.142 – 0.15 | 0.117 – 0.169 | 5.6 | 7% / 92% | 129,888 | 1,695.4 | 1,368 – 2,179.8 |  | 286.97 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Iron 2H Sword | 0.308 | 0.302 – 0.32 | 0.25 – 0.357 | 4.8 | 2% / 86% | 80,606 | 1,052.1 | 848.8 – 1,371.9 |  | 174.01 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Iron 2H Sword | 0.399 | 0.393 – 0.416 | 0.325 – 0.464 | 9.7 | 18% / 84% | 88,637 | 1,157 | 934.4 – 1,510.8 |  | 191.82 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Iron 2H Sword | 0.284 | 0.28 – 0.297 | 0.233 – 0.332 | 13 | 13% / 74% | 72,330 | 944.1 | 763.1 – 1,238 |  | 149.84 | Green Mangroves |
| Sea Griffin | 45 | Slash | Iron 2H Sword | 0.489 | 0.482 – 0.511 | 0.402 – 0.571 | 17.4 | 21% / 83% | 94,314 | 1,231.1 | 996 – 1,608.2 |  | 245.65 | Sea Cliffside |
| Spitterfish | 45 | Slash | Iron 2H Sword | 0.333 | 0.347 – 0.385 | 0.287 – 0.628 | 17.1 | 25% / 83% | 100,299 | 1,309.2 | 1,056.5 – 1,710.3 |  | 237.6 | Crescent Lake |
| Toxic Moth | 45 | Slash | Iron 2H Sword | 0.127 | 0.125 – 0.132 | 0.103 – 0.148 | 4.7 | 6% / 92% | 73,968 | 965.5 | 778.9 – 1,241.5 |  | 113.28 | Toxic Bog |
| Oak Treant | 46 | Slash | Iron 2H Sword | 0 | 0 – 0.432 | 0 – 0.571 | — | 24% / 75% |  |  | 467.5 – 771.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Iron 2H Sword | 0.546 | 0.538 – 0.569 | 0.446 – 0.634 | 18.5 | 24% / 83% | 60,928 | 795.3 | 643.6 – 1,036.9 |  | 47.45 | Murkwoods |
| Silt Scuttler | 47 | Slash | Iron 2H Sword | 0.304 | 0.3 – 0.318 | 0.249 – 0.355 | 10.3 | 15% / 76% | 76,307 | 996 | 804.6 – 1,303.6 |  | 203.38 | Silted Oasis |
| Sailfish | 48 | Slash | Iron 2H Sword | 0.141 | 0.146 – 0.163 | 0.122 – 0.266 | 6.5 | 11% / 75% | 98,092 | 1,280.4 | 1,032.4 – 1,674.5 |  | 247.81 | Crescent Lake |
| Plaguewing | 50 | Slash | Iron 2H Sword | 0.43 | 0.424 – 0.449 | 0.351 – 0.501 | 13.2 | 19% / 86% | 99,742 | 1,301.9 | 1,052.3 – 1,697.6 |  | 235.36 | Toxic Bog |
| Spirit Stag | 50 | Slash | Iron 2H Sword | 0.127 | 0.131 – 0.146 | 0.11 – 0.23 | 4.4 | 1% / 77% | 72,250 | 943.1 | 759.7 – 1,233.7 |  | 144.35 | Misty Thicket |
| Wolf | 50 | Slash | Iron 2H Sword | 0.23 | 0.227 – 0.241 | 0.189 – 0.269 | 8.2 | 11% / 76% | 73,615 | 960.9 | 775.8 – 1,256.1 |  | 124.19 | Towering Divide |
| Nightfang Fish | 51 | Slash | Iron 2H Sword | 0.118 | 0.122 – 0.136 | 0.102 – 0.215 | 4.6 | 9% / 78% | 116,492 | 1,520.5 | 1,224.9 – 1,989.4 |  | 322.34 | Crescent Lake |
| Wyvern | 51 | Slash | Iron 2H Sword | 0.286 | 0.281 – 0.297 | 0.233 – 0.332 | 5.7 | 14% / 8% | 84,434 | 1,102.1 | 889.3 – 1,441.6 |  | 194.42 | Dragon's Pass |
| Harpy | 52 | Slash | Iron 2H Sword | 0.47 | 0.464 – 0.49 | 0.384 – 0.549 | 13.4 | 21% / 85% | 105,512 | 1,377.2 | 1,113.3 – 1,797.9 |  | 243.59 | Towering Divide |
| Silt Mosquito | 52 | Slash | Iron 2H Sword | 0.302 | 0.298 – 0.316 | 0.248 – 0.354 | 13.9 | 13% / 85% | 137,984 | 1,801.1 | 1,456 – 2,351 |  | 384.07 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Iron 2H Sword | 0.188 | 0.185 – 0.196 | 0.152 – 0.218 | 5.2 | 9% / 79% | 85,789 | 1,119.8 | 903.4 – 1,464.9 |  | 181.37 | Murkwoods |
| Sea Pelican | 53 | Slash | Iron 2H Sword | 0.063 | 0.062 – 0.066 | 0.052 – 0.074 | 2 | 3% / 79% | 111,361 | 1,453.6 | 1,171.9 – 1,898.4 |  | 332.99 | Sea Cliffside |
| Culfish | 54 | Slash | Iron 2H Sword | 0.067 | 0.069 – 0.077 | 0.058 – 0.117 | 2.5 | 6% / 92% | 136,350 | 1,779.7 | 1,433.2 – 2,289.4 |  | 384.88 | Crescent Lake |
| Gas Ball | 54 | Slash | Iron 2H Sword | 0.098 | 0.097 – 0.103 | 0.08 – 0.115 | 6.3 | 5% / 93% | 159,643 | 2,083.8 | 1,681.6 – 2,678.8 |  | 471.47 | Blackstone Basin |
| Willow Treant | 54 | Slash | Iron 2H Sword | 0 | 0 – 0.146 | 0 – 0.194 | — | 1% / 92% |  |  | 854.5 – 1,359.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Iron 2H Sword | 0.191 | 0.188 – 0.199 | 0.155 – 0.222 | 5.2 | 9% / 78% | 109,425 | 1,428.3 | 1,152.3 – 1,868.5 |  | 296.74 | Towering Divide |
| Green Dragon | 55 | Slash | Iron 2H Sword | 0.268 | 0.263 – 0.279 | 0.217 – 0.31 | 4.7 | 13% / 87% | 132,773 | 1,733 | 1,398 – 2,259.5 |  | 392.26 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Iron 2H Sword | 0.107 | 0.106 – 0.112 | 0.087 – 0.125 | 2.7 | 6% / 93% | 93,949 | 1,226.3 | 988.8 – 1,577.4 |  | 223.1 | Murkwoods |
| SeaGullwing | 56 | Slash | Iron 2H Sword | 0.302 | 0.298 – 0.316 | 0.246 – 0.352 | 8.1 | 14% / 86% | 138,183 | 1,803.7 | 1,456.2 – 2,349.9 |  | 411.82 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Iron 2H Sword | 0.127 | 0.131 – 0.146 | 0.109 – 0.236 | 4.2 | 11% / 8% | 111,254 | 1,452.2 | 1,169.6 – 1,899.4 |  | 324.05 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Iron 2H Sword | 0.283 | 0.279 – 0.295 | 0.23 – 0.328 | 6.4 | 14% / 87% | 125,976 | 1,644.3 | 1,327 – 2,143.6 |  | 376.8 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Iron 2H Sword | 0 | 0 – 0.241 | 0 – 0.317 | — | 14% / 82% |  |  | 1,386.9 – 2,299.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Iron 2H Sword | 0.083 | 0.082 – 0.087 | 0.068 – 0.097 | 1.3 | 5% / 93% | 146,295 | 1,909.5 | 1,539.2 – 2,456.9 |  | 453.16 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Iron 2H Sword | 0.218 | 0.215 – 0.228 | 0.177 – 0.254 | 4.6 | 11% / 83% | 95,115 | 1,241.5 | 1,001.5 – 1,620.9 |  | 257.33 | Desert Plains |
| Stone Elemental | 60 | Slash | Iron 2H Sword | 0 | 0 – 0.377 | 0 – 0.498 | — | 21% / 87% |  |  | 1,034.8 – 1,671.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Iron 2H Sword | 0 | 0 – 0.209 | 0 – 0.278 | — | 13% / 8% |  |  | 1,180.6 – 1,958 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Iron 2H Sword | 0 | 0 – 0.093 | 0 – 0.123 | — | 7% / 93% |  |  | 1,638.3 – 2,609.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Iron 2H Sword | 0.127 | 0.131 – 0.143 | 0.109 – 0.194 | 2.7 | 1% / 82% | 143,080 | 1,867.6 | 1,504.5 – 2,438 |  | 443.04 | Mausoleum |
| Phantasm Orb | 62 | Slash | Iron 2H Sword | 0.062 | 0.064 – 0.069 | 0.053 – 0.091 | 1.3 | 5% / 93% | 165,760 | 2,163.6 | 1,743.3 – 2,783.6 |  | 514.44 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Iron 2H Sword | 0.224 | 0.232 – 0.255 | 0.193 – 0.353 | 4.7 | 16% / 87% | 127,954 | 1,670.1 | 1,345.5 – 2,175.9 |  | 393.9 | Mausoleum |
| Sea Pegasus | 62 | Slash | Iron 2H Sword | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 1.8 | 5% / 93% | 152,282 | 1,987.7 | 1,602.4 – 2,556.7 |  | 472.26 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Iron 2H Sword | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 0.8 | 5% / 85% | 120,834 | 1,577.2 | 1,271.2 – 2,050.9 |  | 349.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Iron 2H Sword | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 1.9 | 5% / 84% | 167,104 | 2,181.2 | 1,758.4 – 2,848 |  | 517.26 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Iron 2H Sword | 0.052 | 0.054 – 0.058 | 0.045 – 0.078 | 1 | 4% / 93% | 171,079 | 2,233.1 | 1,799.3 – 2,869.6 |  | 531.6 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Iron 2H Sword | 0.135 | 0.133 – 0.14 | 0.11 – 0.157 | 2.9 | 7% / 81% | 146,950 | 1,918.1 | 1,546.7 – 2,506.6 |  | 447.54 | Towering Divide |
| Blue Dragon | 65 | Slash | Iron 2H Sword | 0.189 | 0.185 – 0.197 | 0.153 – 0.219 | 2.9 | 1% / 89% | 167,836 | 2,190.7 | 1,766.5 – 2,848.7 |  | 520.69 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Iron 2H Sword | 0.243 | 0.239 – 0.253 | 0.197 – 0.282 | 4.5 | 12% / 89% | 173,064 | 2,259 | 1,822.2 – 2,939.1 |  | 537.15 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Iron 2H Sword | 0 | 0 – 0.259 | 0 – 0.34 | — | 16% / 89% |  |  | 1,657 – 2,659.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Iron 2H Sword | 0.24 | 0.236 – 0.25 | 0.195 – 0.278 | 4.2 | 12% / 89% | 163,996 | 2,140.6 | 1,726.6 – 2,779.9 |  | 508.31 | Desert Plains |
| Young Black Dragon | 66 | Slash | Iron 2H Sword | 0.213 | 0.209 – 0.222 | 0.173 – 0.247 | 3.8 | 11% / 88% | 172,572 | 2,252.5 | 1,816.7 – 2,934.9 |  | 534.14 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Iron 2H Sword | 0.086 | 0.084 – 0.089 | 0.07 – 0.1 | 1.4 | 5% / 84% | 153,802 | 2,007.5 | 1,618.2 – 2,620.8 |  | 475.54 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Iron 2H Sword | 0.058 | 0.056 – 0.06 | 0.047 – 0.067 | 0.9 | 4% / 93% | 148,475 | 1,938 | 1,562 – 2,485.1 |  | 459.87 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Iron 2H Sword | 0.083 | 0.081 – 0.086 | 0.067 – 0.096 | 1.2 | 5% / 84% | 187,110 | 2,442.3 | 1,968.6 – 3,188 |  | 580.48 | Desert Plains |
| Sea Drake | 70 | Slash | Iron 2H Sword | 0.051 | 0.05 – 0.052 | 0.041 – 0.059 | 0.5 | 3% / 83% | 170,463 | 2,225 | 1,793.2 – 2,904.3 |  | 528.68 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Iron 2H Sword | 0 | 0 – 0.199 | 0 – 0.263 | — | 14% / 85% |  |  | 1,533.2 – 2,543.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Iron 2H Sword | 0.129 | 0.126 – 0.133 | 0.105 – 0.149 | 2 | 8% / 84% | 158,596 | 2,070.1 | 1,668.9 – 2,702.9 |  | 492.55 | Glowing Depths |
| Glowsquid | 72 | Slash | Iron 2H Sword | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.8 | 4% / 93% | 161,281 | 2,105.2 | 1,696.7 – 2,697.6 |  | 500.46 | Glowing Depths |
| Glowing Eel | 73 | Slash | Iron 2H Sword | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 2.2 | 1% / 85% | 169,119 | 2,207.5 | 1,779.8 – 2,881.6 |  | 525.22 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Iron 2H Sword | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 0.6 | 3% / 93% | 162,733 | 2,124.1 | 1,711.9 – 2,720.7 |  | 504.63 | Glowing Depths |
| Sand Drake | 73 | Slash | Iron 2H Sword | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.3 | 6% / 86% | 217,318 | 2,836.6 | 2,286.5 – 3,689.9 |  | 660.09 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Iron 2H Sword | 0.043 | 0.043 – 0.045 | 0.035 – 0.05 | 0.5 | 3% / 93% | 165,781 | 2,163.9 | 1,743.9 – 2,770.6 |  | 515.57 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Iron 2H Sword | 0 | 0 – 0.114 | 0 – 0.15 | — | 12% / 87% |  |  | 1,388.1 – 2,263.8 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Iron 2H Sword | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.5 | 3% / 94% | 196,063 | 2,559.2 | 2,062.5 – 3,270.6 |  | 600.42 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Iron 2H Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 2% / 94% | 168,419 | 2,198.3 | 1,771.5 – 2,803.2 |  | 523.07 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Iron 2H Sword | 0.122 | 0.119 – 0.126 | 0.099 – 0.141 | 1.2 | 8% / 9% | 200,569 | 2,618 | 2,110.2 – 3,384.4 |  | 615.72 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Iron 2H Sword | 0.177 | 0.173 – 0.183 | 0.143 – 0.205 | 2.8 | 1% / 9% | 206,444 | 2,694.7 | 2,172.8 – 3,478.3 |  | 639.64 | Windy Plains |
| Sand Sentinel | 77 | Slash | Iron 2H Sword | 0.031 | 0.031 – 0.034 | 0.027 – 0.042 | 0.4 | 3% / 94% | 216,188 | 2,821.8 | 2,273.9 – 3,604.2 |  | 645.17 | Sea of Sand |
| Wind Elemental | 78 | Slash | Iron 2H Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 2% / 94% | 290,175 | 3,787.6 | 3,052.3 – 4,836.5 |  | 825.87 | Windy Plains |
| Baby Wurm | 79 | Slash | Iron 2H Sword | 0 | 0 – 0.114 | 0 – 0.15 | — | 12% / 87% |  |  | 2,369.3 – 3,882.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Iron 2H Sword | 0.036 | 0.037 – 0.04 | 0.031 – 0.049 | 0.5 | 3% / 93% | 196,296 | 2,562.2 | 2,064.7 – 3,275.4 |  | 600.11 | Dreary Barrens |
| Nightwing | 79 | Slash | Iron 2H Sword | 0 | 0 – 0.242 | 0 – 0.319 | 0 | 17% / 9% | 181,191 | 2,365 | 1,901 – 3,060.8 |  | 558.33 | Dreary Barrens |
| Vampire | 79 | Slash | Iron 2H Sword | 0.072 | 0.071 – 0.075 | 0.058 – 0.083 | 1.1 | 5% / 86% | 175,065 | 2,285.1 | 1,841.8 – 2,971.9 |  | 538.79 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Iron 2H Sword | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.3 | 3% / 94% | 248,829 | 3,247.9 | 2,617.4 – 4,145 |  | 717.46 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Iron 2H Sword | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 1.1 | 9% / 9% | 214,300 | 2,797.2 | 2,254.6 – 3,616.5 |  | 628.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Iron 2H Sword | 0.065 | 0.063 – 0.067 | 0.052 – 0.075 | 0.6 | 5% / 92% | 258,918 | 3,379.6 | 2,723.7 – 4,348.9 |  | 752.6 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Iron 2H Sword | 0 | 0 – 0.238 | 0 – 0.312 | — | 17% / 9% |  |  | 2,296.8 – 3,685.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Iron 2H Sword | 0.029 | 0.029 – 0.031 | 0.024 – 0.035 | 0.2 | 2% / 94% | 138,667 | 1,810 | 1,458.6 – 2,309.3 |  | 416.25 | Moonscarred Crater |
| Zephyr | 81 | Slash | Iron 2H Sword | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 0.8 | 5% / 9% | 260,591 | 3,401.4 | 2,741.4 – 4,399 |  | 772.53 | Windy Plains |
| Elder Vampire | 82 | Slash | Iron 2H Sword | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 0.7 | 4% / 86% | 266,297 | 3,475.9 | 2,801.4 – 4,519.4 |  | 758.26 | Dreary Barrens |
| Scar Golem | 82 | Slash | Iron 2H Sword | 0 | 0 – 0.127 | 0 – 0.167 | — | 11% / 87% |  |  | 1,991.8 – 3,246.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Iron 2H Sword | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 0.8 | 7% / 87% | 236,137 | 3,082.2 | 2,484.2 – 4,007.9 |  | 656.91 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Iron 2H Sword | 0 | 0 – 0.047 | 0 – 0.061 | — | 6% / 88% |  |  | 2,435.2 – 3,938.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Iron 2H Sword | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.1 | 2% / 94% | 264,852 | 3,457 | 2,785.8 – 4,401.2 |  | 733.71 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Iron 2H Sword | 0.029 | 0.03 – 0.033 | 0.025 – 0.039 | 0.4 | 3% / 94% | 246,079 | 3,212 | 2,588.3 – 4,102.3 |  | 702.34 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Iron 2H Sword | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.2 | 2% / 94% | 318,504 | 4,157.4 | 3,350.2 – 5,302 |  | 869.42 | Windy Plains |
| Black Dragon | 85 | Slash | Iron 2H Sword | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 0.8 | 6% / 91% | 245,834 | 3,208.8 | 2,586.2 – 4,142.1 |  | 683.53 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Iron 2H Sword | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 0.7 | 6% / 91% | 295,753 | 3,860.4 | 3,111.3 – 4,984.7 |  | 839.07 | Windy Plains |
| Blood Imp | 86 | Slash | Iron 2H Sword | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.3 | 3% / 88% | 231,777 | 3,025.3 | 2,438.1 – 3,932.7 |  | 697.27 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Iron 2H Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 2% / 94% | 267,172 | 3,487.3 | 2,810.3 – 4,445.2 |  | 725.49 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Iron 2H Sword | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.6 | 6% / 88% | 245,618 | 3,206 | 2,583.8 – 4,168.2 |  | 672.76 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Iron 2H Sword | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.3 | 3% / 87% | 260,920 | 3,405.7 | 2,744.6 – 4,427 |  | 728.76 | Bloodlands |
| Emerald Dragon | 88 | Slash | Iron 2H Sword | 0.074 | 0.072 – 0.077 | 0.06 – 0.086 | 0.5 | 6% / 91% | 253,604 | 3,310.2 | 2,667.8 – 4,262.4 |  | 696 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Iron 2H Sword | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.2 | 3% / 88% | 266,319 | 3,476.2 | 2,801.3 – 4,518.5 |  | 725.93 | Bloodlands |
| Drowned Crewman | 89 | Slash | Iron 2H Sword | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.4 | 4% / 87% | 278,574 | 3,636.2 | 2,930.3 – 4,726.8 |  | 751.25 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Iron 2H Sword | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.6 | 7% / 91% | 272,287 | 3,554.1 | 2,864.4 – 4,573.4 |  | 746.88 | Bloodlands |
| Blood Summoner | 90 | Slash | Iron 2H Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.1 | 2% / 94% | 293,394 | 3,829.6 | 3,086.1 – 4,878.1 |  | 788.38 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Iron 2H Sword | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 0.8 | 9% / 9% | 261,771 | 3,416.8 | 2,753.9 – 4,418.6 |  | 704.21 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Iron 2H Sword | 0.056 | 0.055 – 0.058 | 0.046 – 0.065 | 0.1 | 5% / 92% | 247,473 | 3,230.2 | 2,603 – 4,157 |  | 678.02 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Iron 2H Sword | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.2 | 3% / 94% | 295,006 | 3,850.6 | 3,103.1 – 4,910.6 |  | 775.32 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Iron 2H Sword | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.3 | 4% / 87% | 290,298 | 3,789.2 | 3,053.7 – 4,925.6 |  | 768.65 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Iron 2H Sword | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.1 | 4% / 94% | 257,428 | 3,360.2 | 2,707.8 – 4,273.1 |  | 722.97 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Iron 2H Sword | 0.053 | 0.051 – 0.054 | 0.043 – 0.061 | 0.4 | 5% / 88% | 295,066 | 3,851.4 | 3,103.8 – 5,006.7 |  | 777.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Iron 2H Sword | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 0.8 | 7% / 91% | 353,706 | 4,616.8 | 3,721 – 5,940.8 |  | 902.87 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Iron 2H Sword | 0 | 0 – 0.067 | 0 – 0.088 | — | 8% / 89% |  |  | 2,305.6 – 3,708.4 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Iron 2H Sword | 0 | 0 – 0.052 | 0 – 0.069 | — | 6% / 88% |  |  | 2,513.6 – 4,051.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Iron 2H Sword | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 0.2 | 5% / 91% | 237,596 | 3,101.3 | 2,499.2 – 3,991 |  | 661.92 | Storm Valley |
| Storm Elemental | 92 | Slash | Iron 2H Sword | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.2 | 2% / 94% | 222,279 | 2,901.3 | 2,338.1 – 3,694.5 |  | 658.83 | Storm Valley |
| Storm Fang | 92 | Slash | Iron 2H Sword | 0.033 | 0.033 – 0.034 | 0.027 – 0.039 | 0.3 | 3% / 88% | 288,063 | 3,760 | 3,030.1 – 4,887.6 |  | 802.02 | Storm Valley |
| Storm Lynx | 92 | Slash | Iron 2H Sword | 0.075 | 0.073 – 0.078 | 0.061 – 0.087 | 0.7 | 6% / 91% | 268,624 | 3,506.3 | 2,825.9 – 4,511.8 |  | 755.14 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Iron 2H Sword | 0.087 | 0.086 – 0.091 | 0.071 – 0.102 | 0.7 | 7% / 91% | 315,848 | 4,122.7 | 3,322.7 – 5,305 |  | 803.28 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Iron 2H Sword | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 0.5 | 5% / 89% | 256,201 | 3,344.1 | 2,695.1 – 4,346.6 |  | 645.25 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Iron 2H Sword | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.3 | 3% / 88% | 256,056 | 3,342.2 | 2,693.4 – 4,344.6 |  | 722.64 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Iron 2H Sword | 0 | 0 – 0.123 | 0 – 0.162 | — | 11% / 91% |  |  | 2,426.3 – 3,866.4 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Iron 2H Sword | 0 | 0 – 0.041 | 0 – 0.053 | — | 4% / 94% |  |  | 2,595.7 – 4,138.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Iron 2H Sword | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.2 | 2% / 94% | 337,451 | 4,404.7 | 3,549.5 – 5,607.1 |  | 842.17 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Iron 2H Sword | 0.057 | 0.055 – 0.059 | 0.046 – 0.066 | 0.3 | 5% / 88% | 232,537 | 3,035.2 | 2,446 – 3,945.4 |  | 645.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.107 | 0 – 0.141 | — | 1% / 88% |  |  | 2,402 – 3,883.7 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.142 | 0 – 0.186 | — | 13% / 91% |  |  | 2,449.6 – 3,903.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.036 | 0 – 0.048 | — | 4% / 94% |  |  | 2,100.4 – 3,349.1 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Iron 2H Sword | 0.031 | 0.03 – 0.032 | 0.025 – 0.035 | 0.2 | 3% / 88% | 297,150 | 3,878.6 | 3,125.6 – 5,041.3 |  | 783.97 | Drowned Abyss |
| Drowned One | 95 | Slash | Iron 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 94% | 321,828 | 4,200.7 | 3,385.1 – 5,346.6 |  | 841.23 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Iron 2H Sword | 0.078 | 0.076 – 0.081 | 0.063 – 0.091 | 0.5 | 7% / 91% | 241,475 | 3,151.9 | 2,540.2 – 4,056 |  | 707.71 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Iron 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.1 | 2% / 94% | 280,234 | 3,657.8 | 2,947.6 – 4,654.9 |  | 730.52 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Iron 2H Sword | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0 | 2% / 94% | 169,325 | 2,210.2 | 1,781 – 2,808.6 |  | 478.31 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Iron Mallet | 0.88 | 0.851 – 0.996 | 0.683 – 2.093 | 395.8 | 87% / 1% | 80 | 1.1 | 0.8 – 1.5 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Iron Mallet | 0.885 | 0.859 – 1.005 | 0.688 – 2.269 | 398.3 | 86% / 13% | 52 | 0.7 | 0.5 – 0.9 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Iron Mallet | 0.817 | 0.794 – 0.927 | 0.64 – 1.854 | 367.7 | 82% / 58% | 1,005 | 13.1 | 10 – 18.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Iron Mallet | 1.437 | 1.398 – 1.609 | 1.159 – 2.271 | 323.4 | 83% / 15% | 373 | 4.9 | 3.8 – 6.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Iron Mallet | 1.497 | 1.449 – 1.68 | 1.2 – 2.46 | 336.9 | 84% / 19% | 232 | 3 | 2.3 – 4.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Iron Mallet | 1.599 | 1.564 – 1.767 | 1.29 – 2.249 | 287.8 | 77% / 19% | 574 | 7.5 | 5.8 – 10 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Iron Mallet | 1.501 | 1.48 – 1.627 | 1.236 – 2.105 | 225.1 | 74% / 77% | 5,249 | 68.5 | 53.9 – 89.9 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Iron Mallet | 1.508 | 1.474 – 1.653 | 1.223 – 2.131 | 271.5 | 73% / 29% | 2,654 | 34.6 | 26.9 – 45.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Iron Mallet | 1.579 | 1.556 – 1.7 | 1.31 – 2.141 | 203 | 67% / 25% | 1,568 | 20.5 | 16.2 – 26.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Iron Mallet | 1.606 | 1.578 – 1.746 | 1.317 – 2.287 | 240.9 | 7% / 46% | 4,863 | 63.5 | 49.4 – 83.5 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Iron Mallet | 1.285 | 1.27 – 1.354 | 1.066 – 1.53 | 72.3 | 5% / 39% | 4,645 | 60.6 | 48.5 – 79 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Iron Mallet | 1.424 | 1.404 – 1.528 | 1.19 – 1.89 | 160.2 | 56% / 31% | 3,733 | 48.7 | 38.2 – 63.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Iron Mallet | 1.218 | 1.202 – 1.308 | 1.018 – 1.613 | 156.7 | 54% / 85% | 14,436 | 188.4 | 148 – 244.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Iron Mallet | 0.77 | 0.765 – 0.817 | 0.644 – 0.939 | 53.3 | 28% / 87% | 26,223 | 342.3 | 275.1 – 445.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Iron Mallet | 1.549 | 1.529 – 1.651 | 1.287 – 1.949 | 139.4 | 53% / 67% | 25,654 | 334.9 | 265.1 – 434 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Iron Mallet | 1.281 | 1.267 – 1.361 | 1.062 – 1.574 | 82.4 | 41% / 67% | 42,303 | 552.2 | 439.6 – 718.6 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Iron Mallet | 1.887 | 1.864 – 1.996 | 1.567 – 2.277 | 113.2 | 63% / 52% | 12,630 | 164.9 | 130.2 – 212.9 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Iron Mallet | 1.19 | 1.181 – 1.265 | 0.988 – 1.49 | 107.1 | 44% / 57% | 25,687 | 335.3 | 264.7 – 432.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Iron Mallet | 0.351 | 0.346 – 0.367 | 0.287 – 0.409 | 10.5 | 16% / 9% | 41,704 | 544.4 | 439.8 – 701.4 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Iron Mallet | 0.91 | 0.905 – 0.959 | 0.753 – 1.076 | 43.1 | 26% / 74% | 57,196 | 746.6 | 599.5 – 977.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Iron Mallet | 0.744 | 0.739 – 0.785 | 0.616 – 0.884 | 37.2 | 26% / 9% | 45,498 | 593.9 | 476.8 – 770.4 |  | 0.09 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Iron Mallet | 0.703 | 0.7 – 0.747 | 0.587 – 0.847 | 45.2 | 26% / 9% | 55,794 | 728.3 | 584.9 – 943 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Iron Mallet | 0.806 | 0.8 – 0.856 | 0.672 – 0.994 | 60.4 | 26% / 76% | 40,886 | 533.7 | 429.1 – 692.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Iron Mallet | 1.074 | 1.069 – 1.136 | 0.889 – 1.282 | 42 | 32% / 78% | 73,721 | 962.3 | 772.6 – 1,259.2 |  | 15.53 | Stinging Nest |
| Carrion Crow | 36 | Crush | Iron Mallet | 0.996 | 0.987 – 1.048 | 0.824 – 1.168 | 37.3 | 29% / 79% | 52,759 | 688.6 | 552.8 – 903.1 |  | 23.53 | Toxic Bog |
| Creeper Vines | 36 | Crush | Iron Mallet | 0.574 | 0.572 – 0.609 | 0.477 – 0.689 | 36.9 | 21% / 91% | 59,289 | 773.9 | 621.3 – 998.1 |  | 22.15 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Iron Mallet | 0.898 | 0.89 – 0.941 | 0.739 – 1.051 | 32.3 | 28% / 68% | 39,081 | 510.1 | 410 – 669.1 |  | 1.1 | Murkwoods |
| Treant | 36 | Crush | Iron Mallet | 0.073 | 0.081 – 1.301 | 0.065 – 1.7 | 2.6 | 46% / 79% | 31,354 | 409.3 | 317.9 – 525.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Iron Mallet | 0.696 | 0.691 – 0.731 | 0.576 – 0.816 | 23.2 | 22% / 72% | 79,829 | 1,042 | 840.5 – 1,364.1 |  | 82.14 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Iron Mallet | 0.864 | 0.857 – 0.91 | 0.715 – 1.023 | 33.8 | 28% / 72% | 53,171 | 694 | 557.6 – 911.2 |  | 66.63 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Iron Mallet | 2.33 | 2.298 – 2.428 | 1.931 – 2.706 | 69.9 | 79% / 71% | 57,104 | 745.4 | 597.7 – 970.1 |  | 124.19 | Silted Oasis |
| Will O Wisp | 41 | Crush | Iron Mallet | 0.265 | 0.277 – 0.306 | 0.228 – 0.521 | 8 | 18% / 91% | 68,630 | 895.8 | 722.8 – 1,150.9 |  | 56.69 | Misty Thicket |
| Siltspinner | 42 | Crush | Iron Mallet | 0.76 | 0.753 – 0.797 | 0.626 – 0.888 | 21.4 | 23% / 82% | 82,896 | 1,082 | 874.2 – 1,413.8 |  | 201.72 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Iron Mallet | 0.377 | 0.373 – 0.395 | 0.309 – 0.442 | 11.3 | 12% / 73% | 75,748 | 988.7 | 799.1 – 1,294.9 |  | 148.33 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Iron Mallet | 0.475 | 0.469 – 0.497 | 0.39 – 0.556 | 15.8 | 17% / 92% | 66,296 | 865.4 | 699.9 – 1,108.9 |  | 70.49 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Iron Mallet | 0.748 | 0.741 – 0.785 | 0.617 – 0.873 | 25.9 | 22% / 81% | 57,601 | 751.9 | 605.4 – 982.6 |  | 36.66 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Iron Mallet | 0.7 | 0.692 – 0.732 | 0.576 – 0.818 | 19.7 | 23% / 73% | 50,048 | 653.3 | 528.6 – 856.5 |  | 24.03 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Iron Mallet | 0.689 | 0.683 – 0.723 | 0.568 – 0.806 | 20.7 | 21% / 82% | 63,946 | 834.7 | 674.8 – 1,090.6 |  | 68.88 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Iron Mallet | 0.216 | 0.214 – 0.226 | 0.177 – 0.254 | 5.9 | 8% / 92% | 129,846 | 1,694.8 | 1,367.6 – 2,178.9 |  | 286.88 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Iron Mallet | 0.345 | 0.339 – 0.359 | 0.28 – 0.4 | 3.8 | 15% / 86% | 80,692 | 1,053.2 | 849.5 – 1,372.4 |  | 174.2 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Iron Mallet | 0.659 | 0.649 – 0.687 | 0.537 – 0.766 | 11.2 | 2% / 84% | 88,499 | 1,155.2 | 933.6 – 1,508.6 |  | 191.52 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Iron Mallet | 0.415 | 0.412 – 0.435 | 0.341 – 0.488 | 13.4 | 13% / 74% | 72,306 | 943.8 | 762.9 – 1,237.8 |  | 149.79 | Green Mangroves |
| Sea Griffin | 45 | Crush | Iron Mallet | 0.79 | 0.784 – 0.829 | 0.65 – 0.925 | 19.7 | 24% / 83% | 94,090 | 1,228.1 | 993.7 – 1,602.7 |  | 245.07 | Sea Cliffside |
| Spitterfish | 45 | Crush | Iron Mallet | 0.373 | 0.389 – 0.431 | 0.321 – 0.737 | 13.4 | 2% / 83% | 100,683 | 1,314.2 | 1,061.6 – 1,716.5 |  | 238.51 | Crescent Lake |
| Toxic Moth | 45 | Crush | Iron Mallet | 0.366 | 0.361 – 0.382 | 0.299 – 0.426 | 9.4 | 13% / 92% | 73,607 | 960.8 | 775.9 – 1,232.7 |  | 112.73 | Toxic Bog |
| Oak Treant | 46 | Crush | Iron Mallet | 0 | 0 – 0.888 | 0 – 1.169 | — | 35% / 75% |  |  | 464.6 – 763.9 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Iron Mallet | 0.736 | 0.726 – 0.768 | 0.602 – 0.858 | 17.4 | 23% / 83% | 60,994 | 796.1 | 644.1 – 1,038.3 |  | 47.5 | Murkwoods |
| Silt Scuttler | 47 | Crush | Iron Mallet | 0.681 | 0.671 – 0.71 | 0.556 – 0.791 | 16.1 | 23% / 76% | 75,849 | 990 | 800.8 – 1,300.1 |  | 202.16 | Silted Oasis |
| Sailfish | 48 | Crush | Iron Mallet | 0.202 | 0.209 – 0.232 | 0.174 – 0.392 | 6.5 | 12% / 75% | 98,092 | 1,280.4 | 1,032.4 – 1,674.5 |  | 247.81 | Crescent Lake |
| Plaguewing | 50 | Crush | Iron Mallet | 0.478 | 0.472 – 0.501 | 0.392 – 0.561 | 10.2 | 15% / 86% | 100,042 | 1,305.8 | 1,054.9 – 1,700 |  | 236.07 | Toxic Bog |
| Spirit Stag | 50 | Crush | Iron Mallet | 0.313 | 0.324 – 0.36 | 0.27 – 0.586 | 7.6 | 18% / 77% | 72,014 | 940 | 758.4 – 1,229 |  | 143.88 | Misty Thicket |
| Wolf | 50 | Crush | Iron Mallet | 0.343 | 0.339 – 0.358 | 0.281 – 0.4 | 8.6 | 11% / 76% | 73,588 | 960.5 | 775.5 – 1,255.7 |  | 124.15 | Towering Divide |
| Nightfang Fish | 51 | Crush | Iron Mallet | 0.294 | 0.305 – 0.338 | 0.253 – 0.551 | 8 | 17% / 78% | 116,085 | 1,515.2 | 1,222.7 – 1,980.8 |  | 321.21 | Crescent Lake |
| Wyvern | 51 | Crush | Iron Mallet | 0.264 | 0.26 – 0.275 | 0.214 – 0.306 | 3.6 | 9% / 8% | 84,608 | 1,104.4 | 890.7 – 1,444 |  | 194.82 | Dragon's Pass |
| Harpy | 52 | Crush | Iron Mallet | 0.639 | 0.631 – 0.667 | 0.522 – 0.746 | 12.8 | 2% / 85% | 105,583 | 1,378.2 | 1,113.8 – 1,799.4 |  | 243.75 | Towering Divide |
| Silt Mosquito | 52 | Crush | Iron Mallet | 0.325 | 0.321 – 0.34 | 0.266 – 0.381 | 10.4 | 1% / 85% | 138,472 | 1,807.4 | 1,460.2 – 2,360.4 |  | 385.43 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Iron Mallet | 0.486 | 0.479 – 0.507 | 0.396 – 0.565 | 9.5 | 16% / 79% | 85,414 | 1,114.9 | 900.4 – 1,458.4 |  | 180.57 | Murkwoods |
| Sea Pelican | 53 | Crush | Iron Mallet | 0.151 | 0.15 – 0.158 | 0.124 – 0.177 | 3.4 | 5% / 79% | 111,205 | 1,451.5 | 1,170.6 – 1,897.5 |  | 332.52 | Sea Cliffside |
| Culfish | 54 | Crush | Iron Mallet | 0.184 | 0.191 – 0.212 | 0.159 – 0.336 | 4.7 | 12% / 92% | 136,031 | 1,775.6 | 1,430.5 – 2,283.2 |  | 383.98 | Crescent Lake |
| Gas Ball | 54 | Crush | Iron Mallet | 0.145 | 0.144 – 0.153 | 0.119 – 0.172 | 6.5 | 5% / 93% | 159,600 | 2,083.2 | 1,681.2 – 2,677.9 |  | 471.34 | Blackstone Basin |
| Willow Treant | 54 | Crush | Iron Mallet | 0 | 0 – 0.387 | 0 – 0.513 | — | 18% / 92% |  |  | 851.9 – 1,352.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Iron Mallet | 0.281 | 0.278 – 0.294 | 0.229 – 0.328 | 5.4 | 1% / 78% | 109,406 | 1,428 | 1,152.2 – 1,868.1 |  | 296.69 | Towering Divide |
| Green Dragon | 55 | Crush | Iron Mallet | 0.439 | 0.432 – 0.457 | 0.357 – 0.509 | 5.3 | 15% / 87% | 132,680 | 1,731.8 | 1,397.3 – 2,258.5 |  | 391.98 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Iron Mallet | 0.158 | 0.155 – 0.165 | 0.128 – 0.184 | 2.8 | 6% / 93% | 93,942 | 1,226.2 | 988.7 – 1,577.3 |  | 223.08 | Murkwoods |
| SeaGullwing | 56 | Crush | Iron Mallet | 0.401 | 0.395 – 0.418 | 0.326 – 0.466 | 7.5 | 13% / 86% | 138,267 | 1,804.8 | 1,456.8 – 2,351.8 |  | 412.07 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Iron Mallet | 0.273 | 0.283 – 0.315 | 0.235 – 0.527 | 6.3 | 17% / 8% | 111,012 | 1,449 | 1,168.3 – 1,895.1 |  | 323.34 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Iron Mallet | 0.465 | 0.458 – 0.484 | 0.378 – 0.54 | 7.3 | 16% / 87% | 125,853 | 1,642.7 | 1,326 – 2,140.8 |  | 376.43 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Iron Mallet | 0 | 0 – 0.513 | 0 – 0.679 | — | 22% / 82% |  |  | 1,383.2 – 2,289.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Iron Mallet | 0.243 | 0.238 – 0.253 | 0.197 – 0.282 | 2.7 | 1% / 93% | 146,087 | 1,906.8 | 1,537.5 – 2,452.8 |  | 452.52 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Iron Mallet | 0.204 | 0.2 – 0.212 | 0.166 – 0.237 | 3 | 7% / 83% | 95,270 | 1,243.5 | 1,002.8 – 1,623.4 |  | 257.75 | Desert Plains |
| Stone Elemental | 60 | Crush | Iron Mallet | 0 | 0 – 0.615 | 0 – 0.813 | — | 24% / 87% |  |  | 1,033.6 – 1,666.1 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Iron Mallet | 0 | 0 – 0.314 | 0 – 0.417 | — | 14% / 8% |  |  | 1,180.3 – 1,957.2 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Iron Mallet | 0 | 0 – 0.259 | 0 – 0.342 | — | 13% / 93% |  |  | 1,635.6 – 2,602.5 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Iron Mallet | 0.276 | 0.285 – 0.313 | 0.237 – 0.434 | 4.1 | 15% / 82% | 142,875 | 1,864.9 | 1,502 – 2,434.7 |  | 442.41 | Mausoleum |
| Phantasm Orb | 62 | Crush | Iron Mallet | 0.09 | 0.093 – 0.101 | 0.077 – 0.136 | 1.3 | 5% / 93% | 165,756 | 2,163.6 | 1,743.2 – 2,783.5 |  | 514.42 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Iron Mallet | 0.246 | 0.255 – 0.28 | 0.212 – 0.398 | 3.6 | 13% / 87% | 128,098 | 1,672 | 1,346.5 – 2,177 |  | 394.34 | Mausoleum |
| Sea Pegasus | 62 | Crush | Iron Mallet | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 1.9 | 5% / 93% | 152,268 | 1,987.5 | 1,602.3 – 2,556.5 |  | 472.22 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Iron Mallet | 0.184 | 0.18 – 0.191 | 0.149 – 0.214 | 1.5 | 1% / 85% | 120,747 | 1,576.1 | 1,270.5 – 2,050.4 |  | 348.86 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Iron Mallet | 0.265 | 0.261 – 0.277 | 0.216 – 0.308 | 3.5 | 1% / 84% | 166,826 | 2,177.5 | 1,756.1 – 2,842.7 |  | 516.4 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Iron Mallet | 0.149 | 0.154 – 0.169 | 0.129 – 0.228 | 2.1 | 9% / 93% | 170,895 | 2,230.7 | 1,797.1 – 2,866.9 |  | 531.03 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Iron Mallet | 0.2 | 0.197 – 0.208 | 0.163 – 0.232 | 3 | 7% / 81% | 146,934 | 1,917.9 | 1,546.6 – 2,506.5 |  | 447.49 | Towering Divide |
| Blue Dragon | 65 | Crush | Iron Mallet | 0.312 | 0.306 – 0.325 | 0.253 – 0.362 | 3.3 | 11% / 89% | 167,760 | 2,189.7 | 1,765.9 – 2,848.1 |  | 520.45 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Iron Mallet | 0.266 | 0.262 – 0.278 | 0.216 – 0.309 | 3.4 | 9% / 89% | 173,247 | 2,261.3 | 1,823.7 – 2,942.9 |  | 537.72 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Iron Mallet | 0 | 0 – 0.421 | 0 – 0.56 | — | 18% / 89% |  |  | 1,656 – 2,656.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Iron Mallet | 0.265 | 0.261 – 0.277 | 0.216 – 0.308 | 3.2 | 9% / 89% | 164,154 | 2,142.7 | 1,727.9 – 2,781.7 |  | 508.8 | Desert Plains |
| Young Black Dragon | 66 | Crush | Iron Mallet | 0.352 | 0.345 – 0.366 | 0.286 – 0.408 | 4.3 | 13% / 88% | 172,467 | 2,251.2 | 1,815.9 – 2,934.3 |  | 533.81 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Iron Mallet | 0.127 | 0.124 – 0.132 | 0.103 – 0.147 | 1.4 | 5% / 84% | 153,795 | 2,007.5 | 1,618.2 – 2,620.7 |  | 475.52 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Iron Mallet | 0.167 | 0.164 – 0.174 | 0.136 – 0.194 | 1.9 | 8% / 93% | 148,331 | 1,936.1 | 1,560.9 – 2,482.9 |  | 459.42 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Iron Mallet | 0.122 | 0.119 – 0.126 | 0.099 – 0.141 | 1.3 | 5% / 84% | 187,102 | 2,442.2 | 1,968.6 – 3,187.9 |  | 580.46 | Desert Plains |
| Sea Drake | 70 | Crush | Iron Mallet | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 0.6 | 3% / 83% | 170,461 | 2,225 | 1,793.2 – 2,904.3 |  | 528.68 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Iron Mallet | 0 | 0 – 0.194 | 0 – 0.257 | — | 1% / 85% |  |  | 1,534.7 – 2,549.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Iron Mallet | 0.289 | 0.284 – 0.301 | 0.235 – 0.335 | 3.1 | 12% / 84% | 158,411 | 2,067.7 | 1,667.4 – 2,699.2 |  | 491.98 | Glowing Depths |
| Glowsquid | 72 | Crush | Iron Mallet | 0.154 | 0.15 – 0.159 | 0.125 – 0.178 | 1.6 | 7% / 93% | 161,148 | 2,103.4 | 1,695.6 – 2,695.6 |  | 500.04 | Glowing Depths |
| Glowing Eel | 73 | Crush | Iron Mallet | 0.15 | 0.147 – 0.156 | 0.122 – 0.174 | 1.4 | 6% / 85% | 169,257 | 2,209.3 | 1,780.9 – 2,883.9 |  | 525.65 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Iron Mallet | 0.145 | 0.142 – 0.15 | 0.117 – 0.168 | 1.3 | 7% / 93% | 162,618 | 2,122.6 | 1,711 – 2,719 |  | 504.27 | Glowing Depths |
| Sand Drake | 73 | Crush | Iron Mallet | 0.218 | 0.213 – 0.226 | 0.177 – 0.253 | 2.1 | 9% / 86% | 217,138 | 2,834.2 | 2,285 – 3,688.9 |  | 659.54 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Iron Mallet | 0.128 | 0.125 – 0.132 | 0.104 – 0.148 | 0.9 | 7% / 93% | 165,701 | 2,162.8 | 1,743.2 – 2,769.4 |  | 515.32 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Iron Mallet | 0 | 0 – 0.109 | 0 – 0.143 | — | 8% / 87% |  |  | 1,388.4 – 2,265.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Iron Mallet | 0.062 | 0.061 – 0.064 | 0.05 – 0.072 | 0.6 | 3% / 94% | 196,058 | 2,559.1 | 2,062.4 – 3,270.5 |  | 600.4 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Iron Mallet | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 0.2 | 5% / 94% | 168,404 | 2,198.1 | 1,771.4 – 2,803 |  | 523.02 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Iron Mallet | 0.202 | 0.198 – 0.209 | 0.164 – 0.235 | 1.4 | 9% / 9% | 200,529 | 2,617.4 | 2,109.9 – 3,383.1 |  | 615.59 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Iron Mallet | 0.23 | 0.227 – 0.24 | 0.187 – 0.267 | 2.6 | 9% / 9% | 206,496 | 2,695.3 | 2,173.3 – 3,480 |  | 639.81 | Windy Plains |
| Sand Sentinel | 77 | Crush | Iron Mallet | 0.045 | 0.046 – 0.05 | 0.039 – 0.062 | 0.4 | 3% / 94% | 216,186 | 2,821.8 | 2,273.9 – 3,604.1 |  | 645.17 | Sea of Sand |
| Wind Elemental | 78 | Crush | Iron Mallet | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 0.5 | 4% / 94% | 290,091 | 3,786.5 | 3,051.6 – 4,835.2 |  | 825.63 | Windy Plains |
| Baby Wurm | 79 | Crush | Iron Mallet | 0 | 0 – 0.11 | 0 – 0.144 | — | 8% / 87% |  |  | 2,369.8 – 3,884.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Iron Mallet | 0.053 | 0.054 – 0.058 | 0.045 – 0.072 | 0.5 | 3% / 93% | 196,294 | 2,562.2 | 2,064.7 – 3,275.4 |  | 600.1 | Dreary Barrens |
| Nightwing | 79 | Crush | Iron Mallet | 0.005 | 0.006 – 0.287 | 0.005 – 0.378 | 0.1 | 14% / 9% | 181,182 | 2,364.9 | 1,901 – 3,060.5 |  | 558.3 | Dreary Barrens |
| Vampire | 79 | Crush | Iron Mallet | 0.193 | 0.189 – 0.2 | 0.157 – 0.224 | 2 | 9% / 86% | 174,900 | 2,282.9 | 1,840.5 – 2,970.9 |  | 538.28 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Iron Mallet | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 0.3 | 3% / 94% | 248,826 | 3,247.9 | 2,617.4 – 4,144.9 |  | 717.45 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Iron Mallet | 0.138 | 0.135 – 0.142 | 0.112 – 0.159 | 0.8 | 7% / 9% | 214,356 | 2,797.9 | 2,255.1 – 3,618.3 |  | 628.19 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Iron Mallet | 0.151 | 0.148 – 0.156 | 0.122 – 0.175 | 0.9 | 8% / 92% | 258,825 | 3,378.4 | 2,722.9 – 4,347.1 |  | 752.33 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Iron Mallet | 0 | 0 – 0.325 | 0 – 0.426 | — | 16% / 9% |  |  | 2,297.1 – 3,686.2 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Iron Mallet | 0.041 | 0.042 – 0.045 | 0.036 – 0.051 | 0.2 | 3% / 94% | 138,666 | 1,810 | 1,458.6 – 2,309.3 |  | 416.24 | Moonscarred Crater |
| Zephyr | 81 | Crush | Iron Mallet | 0.122 | 0.119 – 0.126 | 0.099 – 0.141 | 0.9 | 6% / 9% | 260,558 | 3,401 | 2,741.2 – 4,398 |  | 772.43 | Windy Plains |
| Elder Vampire | 82 | Crush | Iron Mallet | 0.168 | 0.164 – 0.173 | 0.136 – 0.194 | 1.3 | 8% / 86% | 266,138 | 3,473.8 | 2,800.1 – 4,518.5 |  | 757.81 | Dreary Barrens |
| Scar Golem | 82 | Crush | Iron Mallet | 0 | 0 – 0.122 | 0 – 0.159 | — | 7% / 87% |  |  | 1,992.6 – 3,249.5 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Iron Mallet | 0.078 | 0.077 – 0.081 | 0.064 – 0.091 | 0.5 | 4% / 87% | 236,209 | 3,083.2 | 2,484.8 – 4,008.3 |  | 657.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Iron Mallet | 0 | 0 – 0.07 | 0 – 0.091 | — | 6% / 88% |  |  | 2,435.1 – 3,938.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Iron Mallet | 0.026 | 0.026 – 0.028 | 0.022 – 0.031 | 0.1 | 2% / 94% | 264,851 | 3,457 | 2,785.8 – 4,401.2 |  | 733.7 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Iron Mallet | 0.086 | 0.088 – 0.096 | 0.074 – 0.116 | 0.8 | 6% / 94% | 245,974 | 3,210.6 | 2,587.2 – 4,100.7 |  | 702.05 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Iron Mallet | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.2 | 2% / 94% | 318,502 | 4,157.3 | 3,350.2 – 5,302 |  | 869.42 | Windy Plains |
| Black Dragon | 85 | Crush | Iron Mallet | 0.144 | 0.141 – 0.149 | 0.117 – 0.167 | 0.9 | 7% / 91% | 245,804 | 3,208.4 | 2,585.9 – 4,141.6 |  | 683.45 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Iron Mallet | 0.082 | 0.08 – 0.085 | 0.066 – 0.095 | 0.5 | 4% / 91% | 295,805 | 3,861.1 | 3,111.7 – 4,985.6 |  | 839.21 | Windy Plains |
| Blood Imp | 86 | Crush | Iron Mallet | 0.104 | 0.102 – 0.107 | 0.084 – 0.12 | 0.6 | 6% / 88% | 231,706 | 3,024.4 | 2,437.5 – 3,932.3 |  | 697.06 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Iron Mallet | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 0.4 | 4% / 94% | 267,115 | 3,486.6 | 2,809.8 – 4,444.4 |  | 725.33 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Iron Mallet | 0.064 | 0.063 – 0.067 | 0.052 – 0.075 | 0.3 | 4% / 88% | 245,671 | 3,206.7 | 2,584.2 – 4,168.5 |  | 672.9 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Iron Mallet | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.3 | 3% / 87% | 260,918 | 3,405.7 | 2,744.6 – 4,427 |  | 728.76 | Bloodlands |
| Emerald Dragon | 88 | Crush | Iron Mallet | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 0.6 | 7% / 91% | 253,582 | 3,309.9 | 2,667.6 – 4,262 |  | 695.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Iron Mallet | 0.051 | 0.05 – 0.053 | 0.042 – 0.06 | 0.2 | 3% / 88% | 266,317 | 3,476.2 | 2,801.3 – 4,518.4 |  | 725.92 | Bloodlands |
| Drowned Crewman | 89 | Crush | Iron Mallet | 0.068 | 0.066 – 0.07 | 0.055 – 0.078 | 0.4 | 4% / 87% | 278,570 | 3,636.1 | 2,930.3 – 4,726.8 |  | 751.24 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Iron Mallet | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.4 | 6% / 91% | 272,327 | 3,554.6 | 2,864.7 – 4,574.2 |  | 746.99 | Bloodlands |
| Blood Summoner | 90 | Crush | Iron Mallet | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 0.3 | 4% / 94% | 293,352 | 3,829.1 | 3,085.7 – 4,877.5 |  | 788.27 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Iron Mallet | 0.141 | 0.138 – 0.146 | 0.115 – 0.164 | 0.8 | 8% / 9% | 261,788 | 3,417.1 | 2,754 – 4,419.1 |  | 704.25 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Iron Mallet | 0.093 | 0.091 – 0.096 | 0.076 – 0.108 | 0.1 | 6% / 92% | 247,468 | 3,230.1 | 2,603 – 4,156.9 |  | 678.01 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Iron Mallet | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.2 | 3% / 94% | 295,004 | 3,850.6 | 3,103.1 – 4,910.5 |  | 775.31 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Iron Mallet | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 0.3 | 4% / 87% | 290,295 | 3,789.1 | 3,053.6 – 4,925.6 |  | 768.64 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Iron Mallet | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.2 | 7% / 94% | 257,400 | 3,359.8 | 2,707.5 – 4,272.7 |  | 722.89 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Iron Mallet | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 0.6 | 8% / 88% | 294,995 | 3,850.5 | 3,103.3 – 5,006.3 |  | 777.44 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Iron Mallet | 0.097 | 0.095 – 0.1 | 0.079 – 0.112 | 0.6 | 5% / 91% | 353,775 | 4,617.7 | 3,721.6 – 5,942.1 |  | 903.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Iron Mallet | 0 | 0 – 0.062 | 0 – 0.082 | — | 5% / 89% |  |  | 2,305.6 – 3,708.6 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Iron Mallet | 0 | 0 – 0.047 | 0 – 0.061 | — | 3% / 88% |  |  | 2,514 – 4,052.8 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Iron Mallet | 0.106 | 0.103 – 0.109 | 0.086 – 0.122 | 0.2 | 6% / 91% | 237,588 | 3,101.2 | 2,499.1 – 3,990.9 |  | 661.9 | Storm Valley |
| Storm Elemental | 92 | Crush | Iron Mallet | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 2% / 94% | 222,278 | 2,901.3 | 2,338.1 – 3,694.5 |  | 658.83 | Storm Valley |
| Storm Fang | 92 | Crush | Iron Mallet | 0.091 | 0.089 – 0.094 | 0.074 – 0.105 | 0.6 | 5% / 88% | 287,986 | 3,759 | 3,029.5 – 4,887.1 |  | 801.8 | Storm Valley |
| Storm Lynx | 92 | Crush | Iron Mallet | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 0.8 | 6% / 91% | 268,594 | 3,505.9 | 2,825.7 – 4,511.2 |  | 755.05 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Iron Mallet | 0.114 | 0.112 – 0.118 | 0.092 – 0.132 | 0.7 | 6% / 91% | 315,869 | 4,123 | 3,322.9 – 5,305.4 |  | 803.34 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Iron Mallet | 0.056 | 0.055 – 0.058 | 0.046 – 0.065 | 0.3 | 3% / 89% | 256,254 | 3,344.8 | 2,695.5 – 4,347 |  | 645.38 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Iron Mallet | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.3 | 3% / 88% | 256,054 | 3,342.2 | 2,693.4 – 4,344.6 |  | 722.63 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Iron Mallet | 0 | 0 – 0.204 | 0 – 0.268 | — | 12% / 91% |  |  | 2,425.9 – 3,865.3 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Iron Mallet | 0 | 0 – 0.061 | 0 – 0.08 | — | 4% / 94% |  |  | 2,595.7 – 4,138.5 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Iron Mallet | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 0.2 | 2% / 94% | 337,449 | 4,404.6 | 3,549.5 – 5,607.1 |  | 842.17 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Iron Mallet | 0.05 | 0.049 – 0.052 | 0.041 – 0.059 | 0.2 | 3% / 88% | 232,563 | 3,035.6 | 2,446.2 – 3,945.6 |  | 645.52 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Iron Mallet | 0 | 0 – 0.104 | 0 – 0.137 | — | 7% / 88% |  |  | 2,402.7 – 3,886.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Iron Mallet | 0 | 0 – 0.164 | 0 – 0.216 | — | 1% / 91% |  |  | 2,450.2 – 3,904.9 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Iron Mallet | 0 | 0 – 0.054 | 0 – 0.071 | — | 4% / 94% |  |  | 2,100.4 – 3,349 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Iron Mallet | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 0.2 | 3% / 88% | 297,148 | 3,878.6 | 3,125.6 – 5,041.3 |  | 783.96 | Drowned Abyss |
| Drowned One | 95 | Crush | Iron Mallet | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.2 | 4% / 94% | 321,790 | 4,200.2 | 3,384.8 – 5,346.1 |  | 841.13 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Iron Mallet | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 0.4 | 6% / 91% | 241,485 | 3,152 | 2,540.2 – 4,056.2 |  | 707.74 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Iron Mallet | 0.05 | 0.048 – 0.051 | 0.04 – 0.057 | 0.2 | 4% / 94% | 280,208 | 3,657.5 | 2,947.4 – 4,654.5 |  | 730.45 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Iron Mallet | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0 | 2% / 94% | 169,325 | 2,210.2 | 1,781 – 2,808.6 |  | 478.31 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Iron 2H Crossbow | 0.239 | 0.232 – 0.27 | 0.189 – 0.433 | 358.9 | 84% / 13% | 176 | 2.3 | 1.8 – 3.2 | 634 Topaz Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Iron 2H Crossbow | 0.244 | 0.237 – 0.276 | 0.191 – 0.481 | 365.6 | 84% / 15% | 161 | 2.1 | 1.6 – 2.9 | 627 Topaz Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Iron 2H Crossbow | 0.248 | 0.241 – 0.281 | 0.193 – 0.515 | 371.3 | 83% / 13% | 78 | 1 | 0.8 – 1.4 | 622 Topaz Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Iron 2H Crossbow | 0.333 | 0.326 – 0.361 | 0.272 – 0.47 | 249.5 | 76% / 2% | 706 | 9.2 | 7.2 – 12.1 | 746 Topaz Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Iron 2H Crossbow | 0.359 | 0.351 – 0.393 | 0.291 – 0.513 | 269 | 76% / 23% | 459 | 6 | 4.7 – 7.9 | 726 Topaz Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Iron 2H Crossbow | 0.347 | 0.342 – 0.377 | 0.288 – 0.48 | 208.3 | 73% / 25% | 1,092 | 14.3 | 11.2 – 18.6 | 788 Topaz Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Iron 2H Crossbow | 0.45 | 0.443 – 0.486 | 0.37 – 0.598 | 224.8 | 76% / 26% | 1,210 | 15.8 | 12.4 – 20.7 | 771 Topaz Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Iron 2H Crossbow | 0.314 | 0.31 – 0.339 | 0.261 – 0.431 | 188.6 | 65% / 36% | 4,158 | 54.3 | 42.7 – 70.9 | 808 Topaz Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Iron 2H Crossbow | 0.338 | 0.333 – 0.36 | 0.281 – 0.424 | 144.9 | 6% / 34% | 2,554 | 33.3 | 26.4 – 43.2 | 852 Topaz Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Iron 2H Crossbow | 0.252 | 0.25 – 0.269 | 0.21 – 0.326 | 125.8 | 42% / 55% | 7,514 | 98.1 | 77.5 – 126.9 | 872 Topaz Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Iron 2H Crossbow | 0.229 | 0.227 – 0.241 | 0.19 – 0.269 | 42.9 | 41% / 52% | 6,987 | 91.2 | 73.2 – 119.4 | 956 Topaz Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Iron 2H Crossbow | 0.337 | 0.334 – 0.358 | 0.281 – 0.415 | 126.3 | 58% / 41% | 5,752 | 75.1 | 59.4 – 97.1 | 871 Topaz Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Iron 2H Crossbow | 0.389 | 0.383 – 0.418 | 0.324 – 0.513 | 166.6 | 62% / 48% | 6,606 | 86.2 | 67.3 – 112.2 | 830 Topaz Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Iron 2H Crossbow | 0.306 | 0.303 – 0.324 | 0.255 – 0.374 | 70.7 | 41% / 59% | 14,966 | 195.3 | 156.6 – 254.3 | 928 Topaz Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Iron 2H Crossbow | 0.191 | 0.19 – 0.203 | 0.16 – 0.233 | 57.3 | 28% / 73% | 33,078 | 431.8 | 347.1 – 561.5 | 942 Topaz Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Iron 2H Crossbow | 0.123 | 0.122 – 0.13 | 0.102 – 0.146 | 26.3 | 16% / 72% | 52,019 | 679 | 546.6 – 887.7 | 973 Topaz Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Iron 2H Crossbow | 0.245 | 0.243 – 0.26 | 0.203 – 0.292 | 49 | 37% / 62% | 17,419 | 227.4 | 182.7 – 296.9 | 950 Topaz Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Iron 2H Crossbow | 0.141 | 0.14 – 0.149 | 0.116 – 0.168 | 42.2 | 22% / 66% | 33,807 | 441.3 | 354.3 – 577.5 | 957 Topaz Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Iron 2H Crossbow | 0.158 | 0.156 – 0.165 | 0.129 – 0.184 | 15.8 | 26% / 72% | 29,359 | 383.2 | 309.9 – 503.3 | 984 Topaz Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Iron 2H Crossbow | 0.137 | 0.136 – 0.143 | 0.113 – 0.162 | 21.6 | 19% / 77% | 65,282 | 852.1 | 688.3 – 1,116.3 | 978 Topaz Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Iron 2H Crossbow | 0.283 | 0.282 – 0.3 | 0.235 – 0.336 | 47.2 | 36% / 72% | 31,963 | 417.2 | 335.1 – 545.7 | 952 Topaz Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Iron 2H Crossbow | 0.274 | 0.272 – 0.291 | 0.229 – 0.328 | 58.8 | 36% / 72% | 39,048 | 509.7 | 409.8 – 662.2 | 940 Topaz Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Iron 2H Crossbow | 0.131 | 0.13 – 0.138 | 0.108 – 0.157 | 32.6 | 18% / 79% | 46,185 | 602.9 | 484.5 – 790.9 | 967 Topaz Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Iron 2H Crossbow | 0.116 | 0.115 – 0.121 | 0.095 – 0.136 | 15.1 | 16% / 82% | 83,722 | 1,092.8 | 883.7 – 1,427.5 | 985 Topaz Bolts | 31.89 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Iron 2H Crossbow | 0.087 | 0.086 – 0.091 | 0.071 – 0.102 | 10.8 | 12% / 82% | 58,863 | 768.3 | 620.8 – 1,003.7 | 989 Topaz Bolts | 37.67 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Iron 2H Crossbow | 0.227 | 0.226 – 0.241 | 0.188 – 0.27 | 48.7 | 3% / 76% | 44,872 | 585.7 | 470.5 – 765 | 950 Topaz Bolts | 4.57 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Iron 2H Crossbow | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 10.9 | 14% / 75% | 45,553 | 594.6 | 480.5 – 778.5 | 989 Topaz Bolts | 4.34 | Murkwoods |
| Treant | 36 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.153 | 0 – 0.203 | — | 25% / 82% |  |  | 341.9 – 563.4 | 0 Topaz Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Iron 2H Crossbow | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 7.7 | 1% / 77% | 91,036 | 1,188.3 | 959.2 – 1,553.5 | 992 Topaz Bolts | 114.79 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Iron 2H Crossbow | 0.129 | 0.128 – 0.135 | 0.106 – 0.151 | 16.9 | 2% / 76% | 59,676 | 778.9 | 630.1 – 1,022.6 | 983 Topaz Bolts | 86.64 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Iron 2H Crossbow | 0.23 | 0.227 – 0.24 | 0.189 – 0.268 | 23 | 36% / 76% | 66,360 | 866.2 | 698.8 – 1,134 | 976 Topaz Bolts | 152.68 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Iron 2H Crossbow | 0.11 | 0.114 – 0.126 | 0.094 – 0.207 | 10.9 | 25% / 79% | 54,808 | 715.4 | 578.1 – 934.3 | 989 Topaz Bolts | 26.54 | Misty Thicket |
| Siltspinner | 42 | Powerful | Iron 2H Crossbow | 0.116 | 0.115 – 0.121 | 0.095 – 0.136 | 10.9 | 16% / 84% | 89,666 | 1,170.4 | 945.8 – 1,528.5 | 989 Topaz Bolts | 227.38 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Iron 2H Crossbow | 0.089 | 0.087 – 0.093 | 0.073 – 0.104 | 8.9 | 14% / 79% | 84,660 | 1,105 | 892.3 – 1,444.9 | 991 Topaz Bolts | 177.27 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Iron 2H Crossbow | 0.191 | 0.188 – 0.199 | 0.157 – 0.223 | 21.2 | 24% / 8% | 52,971 | 691.4 | 558.7 – 906 | 978 Topaz Bolts | 36.2 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Iron 2H Crossbow | 0.113 | 0.112 – 0.118 | 0.093 – 0.133 | 13 | 16% / 84% | 62,491 | 815.7 | 659.3 – 1,065 | 987 Topaz Bolts | 51.85 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Iron 2H Crossbow | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 6.5 | 11% / 78% | 56,349 | 735.5 | 593.6 – 961.9 | 993 Topaz Bolts | 36.06 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Iron 2H Crossbow | 0.104 | 0.103 – 0.109 | 0.086 – 0.122 | 10.4 | 15% / 84% | 69,000 | 900.6 | 727.6 – 1,176.2 | 989 Topaz Bolts | 89.37 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Iron 2H Crossbow | 0.101 | 0.1 – 0.106 | 0.083 – 0.119 | 9.2 | 13% / 82% | 107,330 | 1,401 | 1,131.3 – 1,830.9 | 991 Topaz Bolts | 207.9 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Iron 2H Crossbow | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 1.9 | 11% / 87% | 85,548 | 1,116.6 | 900.2 – 1,453 | 998 Topaz Bolts | 194.5 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Iron 2H Crossbow | 0.066 | 0.065 – 0.069 | 0.053 – 0.076 | 3.7 | 1% / 86% | 95,130 | 1,241.7 | 1,001.5 – 1,617.9 | 996 Topaz Bolts | 217.38 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Iron 2H Crossbow | 0.098 | 0.097 – 0.102 | 0.08 – 0.114 | 10.5 | 15% / 79% | 80,610 | 1,052.2 | 850.1 – 1,377.3 | 989 Topaz Bolts | 177.97 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Iron 2H Crossbow | 0.083 | 0.082 – 0.087 | 0.068 – 0.097 | 6.9 | 12% / 85% | 102,125 | 1,333 | 1,075.9 – 1,737.4 | 993 Topaz Bolts | 272.22 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Iron 2H Crossbow | 0.065 | 0.068 – 0.075 | 0.056 – 0.111 | 7.8 | 15% / 85% | 107,806 | 1,407.2 | 1,135.4 – 1,835.6 | 992 Topaz Bolts | 266.61 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Iron 2H Crossbow | 0.154 | 0.152 – 0.161 | 0.126 – 0.179 | 13.2 | 2% / 82% | 60,913 | 795.1 | 642.7 – 1,038.5 | 987 Topaz Bolts | 70.51 | Toxic Bog |
| Oak Treant | 46 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.133 | 0 – 0.176 | — | 25% / 79% |  |  | 510 – 843.3 | 0 Topaz Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Iron 2H Crossbow | 0.062 | 0.061 – 0.065 | 0.05 – 0.072 | 4.9 | 9% / 85% | 65,644 | 856.8 | 691.2 – 1,117.3 | 995 Topaz Bolts | 62.34 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Iron 2H Crossbow | 0.097 | 0.095 – 0.101 | 0.079 – 0.112 | 7.6 | 16% / 79% | 82,948 | 1,082.7 | 874 – 1,415.5 | 992 Topaz Bolts | 224.75 | Silted Oasis |
| Sailfish | 48 | Powerful | Iron 2H Crossbow | 0.055 | 0.057 – 0.063 | 0.047 – 0.091 | 5.9 | 13% / 8% | 108,062 | 1,410.5 | 1,137 – 1,845 | 994 Topaz Bolts | 280.4 | Crescent Lake |
| Plaguewing | 50 | Powerful | Iron 2H Crossbow | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 5.1 | 1% / 87% | 105,966 | 1,383.1 | 1,115.9 – 1,803.8 | 995 Topaz Bolts | 260.28 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Iron 2H Crossbow | 0.035 | 0.036 – 0.04 | 0.03 – 0.056 | 2.8 | 8% / 81% | 78,755 | 1,028 | 828 – 1,342.7 | 997 Topaz Bolts | 166.11 | Misty Thicket |
| Wolf | 50 | Powerful | Iron 2H Crossbow | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 6.7 | 13% / 81% | 80,852 | 1,055.3 | 851.8 – 1,380.1 | 993 Topaz Bolts | 147.33 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Iron 2H Crossbow | 0.033 | 0.034 – 0.037 | 0.028 – 0.053 | 3 | 8% / 82% | 126,507 | 1,651.3 | 1,329.9 – 2,155.6 | 997 Topaz Bolts | 358.05 | Crescent Lake |
| Wyvern | 51 | Powerful | Iron 2H Crossbow | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 2 | 8% / 83% | 91,629 | 1,196 | 964.2 – 1,561.6 | 998 Topaz Bolts | 219.4 | Dragon's Pass |
| Harpy | 52 | Powerful | Iron 2H Crossbow | 0.054 | 0.053 – 0.056 | 0.044 – 0.062 | 3.6 | 8% / 86% | 112,532 | 1,468.8 | 1,184.6 – 1,913.6 | 996 Topaz Bolts | 270.48 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Iron 2H Crossbow | 0.049 | 0.049 – 0.051 | 0.04 – 0.057 | 5.3 | 7% / 87% | 146,743 | 1,915.4 | 1,545.4 – 2,498 | 995 Topaz Bolts | 418.47 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Iron 2H Crossbow | 0.046 | 0.046 – 0.048 | 0.038 – 0.054 | 3 | 8% / 83% | 92,839 | 1,211.8 | 977.2 – 1,582 | 997 Topaz Bolts | 205.49 | Murkwoods |
| Sea Pelican | 53 | Powerful | Iron 2H Crossbow | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 1.6 | 3% / 82% | 119,337 | 1,557.7 | 1,255.7 – 2,033.7 | 998 Topaz Bolts | 360.43 | Sea Cliffside |
| Culfish | 54 | Powerful | Iron 2H Crossbow | 0.08 | 0.083 – 0.092 | 0.069 – 0.14 | 6.9 | 18% / 84% | 116,180 | 1,516.5 | 1,223 – 1,977.1 | 993 Topaz Bolts | 318.66 | Crescent Lake |
| Gas Ball | 54 | Powerful | Iron 2H Crossbow | 0.07 | 0.07 – 0.074 | 0.058 – 0.083 | 10.5 | 9% / 86% | 138,135 | 1,803 | 1,456.8 – 2,347.1 | 989 Topaz Bolts | 393.27 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.141 | 0 – 0.187 | — | 24% / 84% |  |  | 727.7 – 1,204.8 | 0 Topaz Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Iron 2H Crossbow | 0.066 | 0.065 – 0.069 | 0.053 – 0.076 | 4.2 | 11% / 82% | 118,772 | 1,550.3 | 1,250.5 – 2,024 | 996 Topaz Bolts | 326.07 | Towering Divide |
| Green Dragon | 55 | Powerful | Iron 2H Crossbow | 0.042 | 0.042 – 0.044 | 0.034 – 0.049 | 1.7 | 7% / 89% | 140,033 | 1,827.8 | 1,473.5 – 2,376.9 | 998 Topaz Bolts | 418.58 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Iron 2H Crossbow | 0.076 | 0.074 – 0.079 | 0.062 – 0.088 | 4.5 | 11% / 85% | 81,312 | 1,061.3 | 856.1 – 1,383.5 | 996 Topaz Bolts | 178.79 | Murkwoods |
| SeaGullwing | 56 | Powerful | Iron 2H Crossbow | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 2 | 5% / 87% | 146,056 | 1,906.4 | 1,536.9 – 2,481 | 998 Topaz Bolts | 439.73 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Iron 2H Crossbow | 0.045 | 0.047 – 0.052 | 0.039 – 0.075 | 3.5 | 12% / 83% | 118,435 | 1,545.9 | 1,244.8 – 2,018.2 | 996 Topaz Bolts | 350.62 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Iron 2H Crossbow | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 2.4 | 7% / 88% | 132,865 | 1,734.3 | 1,398.3 – 2,257.6 | 998 Topaz Bolts | 401.46 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.074 | 0 – 0.098 | — | 15% / 85% |  |  | 1,470.2 – 2,439.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Iron 2H Crossbow | 0.102 | 0.101 – 0.106 | 0.083 – 0.119 | 3.8 | 16% / 85% | 126,708 | 1,653.9 | 1,333.9 – 2,155.1 | 996 Topaz Bolts | 388.45 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Iron 2H Crossbow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 1.6 | 6% / 86% | 101,574 | 1,325.8 | 1,068.8 – 1,725 | 998 Topaz Bolts | 277.98 | Desert Plains |
| Stone Elemental | 60 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.066 | 0 – 0.087 | — | 12% / 89% |  |  | 1,090 – 1,751.7 | 0 Topaz Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.071 | 0 – 0.094 | — | 15% / 84% |  |  | 1,268.3 – 2,104.6 | 0 Topaz Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.102 | 0 – 0.134 | — | 18% / 87% |  |  | 1,448.2 – 2,349.6 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Iron 2H Crossbow | 0.043 | 0.044 – 0.048 | 0.037 – 0.061 | 2.1 | 1% / 85% | 151,284 | 1,974.7 | 1,591.2 – 2,577.7 | 998 Topaz Bolts | 469.61 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Iron 2H Crossbow | 0.044 | 0.045 – 0.049 | 0.038 – 0.065 | 2.2 | 9% / 86% | 146,010 | 1,905.8 | 1,535.5 – 2,479.8 | 998 Topaz Bolts | 449.48 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Iron 2H Crossbow | 0.041 | 0.042 – 0.046 | 0.035 – 0.059 | 2 | 9% / 89% | 133,844 | 1,747 | 1,407.6 – 2,273 | 998 Topaz Bolts | 414.28 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Iron 2H Crossbow | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 3 | 9% / 87% | 134,329 | 1,753.4 | 1,413.9 – 2,283.4 | 997 Topaz Bolts | 415.68 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Iron 2H Crossbow | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.5 | 5% / 87% | 127,373 | 1,662.6 | 1,339.9 – 2,161.4 | 1,000 Topaz Bolts | 373.48 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Iron 2H Crossbow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 1.1 | 5% / 86% | 176,874 | 2,308.7 | 1,860.9 – 3,002.6 | 999 Topaz Bolts | 548.29 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Iron 2H Crossbow | 0.065 | 0.067 – 0.073 | 0.056 – 0.097 | 3 | 14% / 87% | 151,021 | 1,971.2 | 1,588 – 2,566.1 | 997 Topaz Bolts | 467.62 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Iron 2H Crossbow | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 2.3 | 9% / 85% | 156,918 | 2,048.2 | 1,651.4 – 2,673.8 | 998 Topaz Bolts | 481.27 | Towering Divide |
| Blue Dragon | 65 | Powerful | Iron 2H Crossbow | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 1 | 5% / 9% | 175,177 | 2,286.6 | 1,843 – 2,956.4 | 999 Topaz Bolts | 543.68 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Iron 2H Crossbow | 0.039 | 0.038 – 0.041 | 0.032 – 0.045 | 1.7 | 7% / 9% | 180,287 | 2,353.2 | 1,897 – 3,040.8 | 998 Topaz Bolts | 559.06 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.044 | 0 – 0.057 | — | 9% / 9% |  |  | 1,728.9 – 2,763 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Iron 2H Crossbow | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 1.6 | 7% / 9% | 170,615 | 2,227 | 1,795.2 – 2,878 | 998 Topaz Bolts | 529.96 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Iron 2H Crossbow | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 1.4 | 6% / 89% | 180,509 | 2,356.1 | 1,899.2 – 3,045.4 | 999 Topaz Bolts | 556.14 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Iron 2H Crossbow | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 1.1 | 6% / 87% | 162,658 | 2,123.1 | 1,711.3 – 2,761.4 | 999 Topaz Bolts | 500.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Iron 2H Crossbow | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 2.8 | 12% / 88% | 132,811 | 1,733.5 | 1,397.8 – 2,257.2 | 997 Topaz Bolts | 408.72 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Iron 2H Crossbow | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 1 | 6% / 87% | 197,432 | 2,577 | 2,077.1 – 3,351.5 | 999 Topaz Bolts | 610.16 | Desert Plains |
| Sea Drake | 70 | Powerful | Iron 2H Crossbow | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.4 | 4% / 86% | 180,527 | 2,356.4 | 1,899 – 3,063.3 | 1,000 Topaz Bolts | 557.78 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.032 | 0 – 0.043 | — | 8% / 88% |  |  | 1,613.9 – 2,616.2 | 0 Topaz Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Iron 2H Crossbow | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 1.5 | 8% / 86% | 166,284 | 2,170.5 | 1,749.6 – 2,823.6 | 998 Topaz Bolts | 515.45 | Glowing Depths |
| Glowsquid | 72 | Powerful | Iron 2H Crossbow | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 2.3 | 12% / 88% | 144,886 | 1,891.2 | 1,524.8 – 2,461.7 | 998 Topaz Bolts | 447.13 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Iron 2H Crossbow | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.8 | 5% / 87% | 178,352 | 2,328 | 1,876.3 – 3,027.2 | 999 Topaz Bolts | 552.58 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Iron 2H Crossbow | 0.063 | 0.062 – 0.066 | 0.051 – 0.073 | 1.9 | 11% / 88% | 146,599 | 1,913.5 | 1,542.7 – 2,490.1 | 998 Topaz Bolts | 453.34 | Glowing Depths |
| Sand Drake | 73 | Powerful | Iron 2H Crossbow | 0.03 | 0.03 – 0.031 | 0.025 – 0.035 | 1 | 6% / 87% | 226,768 | 2,959.9 | 2,385.7 – 3,849.4 | 999 Topaz Bolts | 684.43 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Iron 2H Crossbow | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1.4 | 11% / 88% | 149,730 | 1,954.4 | 1,575.4 – 2,542.3 | 999 Topaz Bolts | 463.36 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.018 | 0 – 0.023 | — | 7% / 89% |  |  | 1,449.5 – 2,331.2 | 0 Topaz Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Iron 2H Crossbow | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.9 | 6% / 89% | 178,980 | 2,336.2 | 1,883 – 3,020.8 | 999 Topaz Bolts | 551.12 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Iron 2H Crossbow | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.3 | 8% / 9% | 154,878 | 2,021.6 | 1,629.1 – 2,615.7 | 1,000 Topaz Bolts | 480.22 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Iron 2H Crossbow | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.4 | 4% / 91% | 207,684 | 2,710.8 | 2,184.7 – 3,492.7 | 1,000 Topaz Bolts | 634.33 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Iron 2H Crossbow | 0.037 | 0.037 – 0.039 | 0.03 – 0.043 | 1.4 | 7% / 91% | 213,425 | 2,785.8 | 2,245.6 – 3,599.2 | 999 Topaz Bolts | 659.86 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Iron 2H Crossbow | 0.023 | 0.024 – 0.026 | 0.02 – 0.031 | 0.8 | 5% / 9% | 198,103 | 2,585.8 | 2,083.7 – 3,344.2 | 999 Topaz Bolts | 599.58 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Iron 2H Crossbow | 0.061 | 0.059 – 0.063 | 0.049 – 0.07 | 1.6 | 12% / 89% | 265,378 | 3,463.9 | 2,792.3 – 4,476.4 | 998 Topaz Bolts | 767.98 | Windy Plains |
| Baby Wurm | 79 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.018 | 0 – 0.024 | — | 6% / 89% |  |  | 2,474.1 – 3,987.6 | 0 Topaz Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Iron 2H Crossbow | 0.027 | 0.027 – 0.029 | 0.023 – 0.036 | 0.9 | 6% / 89% | 179,511 | 2,343.1 | 1,888.2 – 3,031.6 | 999 Topaz Bolts | 553.38 | Dreary Barrens |
| Nightwing | 79 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.043 | 0 – 0.056 | — | 1% / 91% |  |  | 1,885.2 – 3,005.3 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Iron 2H Crossbow | 0.018 | 0.017 – 0.018 | 0.014 – 0.02 | 0.6 | 4% / 88% | 183,152 | 2,390.6 | 1,926.7 – 3,108.2 | 999 Topaz Bolts | 560.8 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Iron 2H Crossbow | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.5 | 5% / 9% | 229,128 | 2,990.8 | 2,410.3 – 3,869 | 1,000 Topaz Bolts | 671.48 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Iron 2H Crossbow | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.4 | 5% / 91% | 220,832 | 2,882.5 | 2,323 – 3,709.3 | 1,000 Topaz Bolts | 642.42 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Iron 2H Crossbow | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.4 | 5% / 92% | 265,862 | 3,470.2 | 2,796.7 – 4,465.6 | 1,000 Topaz Bolts | 765.91 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.028 | 0 – 0.036 | — | 7% / 91% |  |  | 2,374.7 – 3,789 | 0 Topaz Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Iron 2H Crossbow | 0.021 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 5% / 9% | 88,227 | 1,151.6 | 928 – 1,489.8 | 1,000 Topaz Bolts | 200.39 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Iron 2H Crossbow | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 0.6 | 5% / 91% | 268,851 | 3,509.2 | 2,828.2 – 4,515.7 | 999 Topaz Bolts | 792.27 | Windy Plains |
| Elder Vampire | 82 | Powerful | Iron 2H Crossbow | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.4 | 4% / 88% | 278,059 | 3,629.4 | 2,924.9 – 4,718.1 | 1,000 Topaz Bolts | 785.86 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.02 | 0 – 0.026 | — | 6% / 89% |  |  | 2,076.6 – 3,339 | 0 Topaz Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Iron 2H Crossbow | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.3 | 3% / 89% | 246,036 | 3,211.4 | 2,588 – 4,160 | 1,000 Topaz Bolts | 677.74 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.016 | 0 – 0.021 | — | 7% / 9% |  |  | 2,530.7 – 4,070.4 | 0 Topaz Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Iron 2H Crossbow | 0.014 | 0.014 – 0.015 | 0.012 – 0.016 | 0.1 | 4% / 91% | 246,642 | 3,219.3 | 2,594.3 – 4,147.9 | 1,000 Topaz Bolts | 695.27 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Iron 2H Crossbow | 0.04 | 0.04 – 0.044 | 0.034 – 0.052 | 1.2 | 9% / 89% | 225,736 | 2,946.5 | 2,374.4 – 3,809 | 999 Topaz Bolts | 654.25 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Iron 2H Crossbow | 0.031 | 0.031 – 0.032 | 0.025 – 0.036 | 0.7 | 7% / 9% | 294,437 | 3,843.2 | 3,097.4 – 4,970.8 | 999 Topaz Bolts | 818.77 | Windy Plains |
| Black Dragon | 85 | Powerful | Iron 2H Crossbow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.3 | 3% / 92% | 253,259 | 3,305.7 | 2,664 – 4,254.1 | 1,000 Topaz Bolts | 697.02 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Iron 2H Crossbow | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 1 | 13% / 91% | 303,861 | 3,966.2 | 3,196.8 – 5,103.4 | 999 Topaz Bolts | 853.82 | Windy Plains |
| Blood Imp | 86 | Powerful | Iron 2H Crossbow | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.2 | 3% / 89% | 240,703 | 3,141.8 | 2,531.9 – 4,065.4 | 1,000 Topaz Bolts | 719.88 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Iron 2H Crossbow | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.6 | 7% / 9% | 247,346 | 3,228.6 | 2,602 – 4,176 | 999 Topaz Bolts | 683.56 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Iron 2H Crossbow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.2 | 3% / 89% | 255,238 | 3,331.6 | 2,684.8 – 4,310.9 | 1,000 Topaz Bolts | 692.44 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Iron 2H Crossbow | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 4% / 89% | 271,389 | 3,542.4 | 2,854.7 – 4,583.5 | 1,000 Topaz Bolts | 751.32 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Iron 2H Crossbow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 3% / 92% | 260,891 | 3,405.3 | 2,744.2 – 4,382.3 | 1,000 Topaz Bolts | 708.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Iron 2H Crossbow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 4% / 89% | 276,749 | 3,612.3 | 2,911 – 4,674.2 | 1,000 Topaz Bolts | 747.3 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Iron 2H Crossbow | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.3 | 5% / 89% | 290,402 | 3,790.5 | 3,054.7 – 4,926.3 | 1,000 Topaz Bolts | 777.03 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Iron 2H Crossbow | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 4% / 92% | 279,465 | 3,647.8 | 2,939.6 – 4,694.3 | 1,000 Topaz Bolts | 760.9 | Bloodlands |
| Blood Summoner | 90 | Powerful | Iron 2H Crossbow | 0.027 | 0.026 – 0.028 | 0.022 – 0.032 | 0.4 | 7% / 91% | 272,841 | 3,561.3 | 2,870.1 – 4,607.3 | 1,000 Topaz Bolts | 745.69 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Iron 2H Crossbow | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 3% / 91% | 269,208 | 3,513.9 | 2,831.7 – 4,522 | 1,000 Topaz Bolts | 718.54 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Iron 2H Crossbow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0 | 3% / 92% | 253,938 | 3,314.6 | 2,671 – 4,265.6 | 1,000 Topaz Bolts | 690.63 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Iron 2H Crossbow | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.3 | 5% / 9% | 273,793 | 3,573.8 | 2,880 – 4,623.7 | 1,000 Topaz Bolts | 733.46 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Iron 2H Crossbow | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 4% / 89% | 302,254 | 3,945.2 | 3,179.4 – 5,124 | 1,000 Topaz Bolts | 792.84 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Iron 2H Crossbow | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.2 | 6% / 91% | 241,143 | 3,147.6 | 2,536.5 – 4,050.6 | 1,000 Topaz Bolts | 688.09 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Iron 2H Crossbow | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 5% / 89% | 305,099 | 3,982.4 | 3,209.3 – 5,167.6 | 1,000 Topaz Bolts | 796.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Iron 2H Crossbow | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 0.3 | 4% / 92% | 362,708 | 4,734.3 | 3,815.3 – 6,092.5 | 1,000 Topaz Bolts | 916.26 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.01 | 0 – 0.013 | — | 4% / 91% |  |  | 2,381.6 – 3,798.2 | 0 Topaz Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.008 | 0 – 0.01 | — | 3% / 9% |  |  | 2,604.1 – 4,177.5 | 0 Topaz Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Iron 2H Crossbow | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 3% / 92% | 243,938 | 3,184.1 | 2,565.8 – 4,097.6 | 1,000 Topaz Bolts | 673.79 | Storm Valley |
| Storm Elemental | 92 | Powerful | Iron 2H Crossbow | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.3 | 4% / 91% | 207,547 | 2,709.1 | 2,183.2 – 3,493.6 | 1,000 Topaz Bolts | 622.34 | Storm Valley |
| Storm Fang | 92 | Powerful | Iron 2H Crossbow | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 9% | 298,182 | 3,892.1 | 3,136.5 – 5,036.4 | 1,000 Topaz Bolts | 823.55 | Storm Valley |
| Storm Lynx | 92 | Powerful | Iron 2H Crossbow | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 3% / 92% | 275,962 | 3,602.1 | 2,902.8 – 4,635.4 | 1,000 Topaz Bolts | 769.03 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Iron 2H Crossbow | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 92% | 324,026 | 4,229.4 | 3,408.3 – 5,442.9 | 1,000 Topaz Bolts | 817.09 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Iron 2H Crossbow | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.2 | 3% / 9% | 265,289 | 3,462.8 | 2,790.5 – 4,480.7 | 1,000 Topaz Bolts | 661.69 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Iron 2H Crossbow | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 4% / 9% | 265,602 | 3,466.8 | 2,793.8 – 4,485.7 | 1,000 Topaz Bolts | 743.9 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.02 | 0 – 0.027 | — | 6% / 92% |  |  | 2,494.8 – 3,977.4 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.028 | 0 – 0.037 | — | 7% / 9% |  |  | 2,416.1 – 3,856 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Iron 2H Crossbow | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.3 | 4% / 91% | 315,676 | 4,120.4 | 3,320.6 – 5,306.1 | 1,000 Topaz Bolts | 803.49 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Iron 2H Crossbow | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 3% / 9% | 240,760 | 3,142.6 | 2,532.4 – 4,066.7 | 1,000 Topaz Bolts | 663.06 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.017 | 0 – 0.022 | — | 6% / 9% |  |  | 2,491.8 – 4,006.9 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.024 | 0 – 0.032 | — | 7% / 92% |  |  | 2,513.2 – 4,006.8 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Iron 2H Crossbow | 0 | 0 – 0.025 | 0 – 0.033 | — | 7% / 91% |  |  | 1,958.1 – 3,123.6 | 0 Topaz Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Iron 2H Crossbow | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.1 | 3% / 9% | 307,916 | 4,019.2 | 3,238.8 – 5,200.9 | 1,000 Topaz Bolts | 805 | Drowned Abyss |
| Drowned One | 95 | Powerful | Iron 2H Crossbow | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.3 | 6% / 91% | 300,863 | 3,927.1 | 3,164.8 – 5,060.9 | 1,000 Topaz Bolts | 800.82 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Iron 2H Crossbow | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 92% | 247,530 | 3,230.9 | 2,603.6 – 4,157.9 | 1,000 Topaz Bolts | 721.01 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Iron 2H Crossbow | 0.024 | 0.023 – 0.024 | 0.019 – 0.027 | 0.3 | 6% / 91% | 262,232 | 3,422.8 | 2,758.4 – 4,407.7 | 1,000 Topaz Bolts | 695.83 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Iron 2H Crossbow | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0 | 3% / 92% | 159,599 | 2,083.2 | 1,678.7 – 2,680.9 | 1,000 Topaz Bolts | 457.05 | Kraken's Domain (dungeon) |

### Mốc 30

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Steel Spear | 0.68 | 0.656 – 0.777 | 0.518 – 1.765 | 437.4 | 88% / 6% | 45 | 0.2 | 0.1 – 0.3 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Steel Spear | 0.699 | 0.671 – 0.802 | 0.53 – 1.918 | 449.5 | 89% / 8% | 28 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Steel Spear | 0.652 | 0.631 – 0.743 | 0.5 – 1.575 | 419.3 | 85% / 45% | 719 | 3.2 | 2.5 – 4.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Steel Spear | 1.136 | 1.105 – 1.286 | 0.892 – 1.91 | 365.3 | 83% / 9% | 176 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Steel Spear | 1.189 | 1.158 – 1.345 | 0.922 – 2.103 | 382.2 | 87% / 11% | 77 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Steel Spear | 1.369 | 1.327 – 1.532 | 1.083 – 2.005 | 352.1 | 84% / 11% | 225 | 1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Steel Spear | 1.242 | 1.216 – 1.36 | 1.008 – 1.743 | 266.2 | 72% / 7% | 3,822 | 17.3 | 13.4 – 22.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Steel Spear | 1.242 | 1.21 – 1.377 | 1.003 – 1.822 | 319.4 | 74% / 18% | 1,214 | 5.5 | 4.2 – 7.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Steel Spear | 1.464 | 1.431 – 1.603 | 1.187 – 2.1 | 268.9 | 79% / 15% | 704 | 3.2 | 2.5 – 4.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Steel Spear | 1.441 | 1.407 – 1.593 | 1.166 – 2.128 | 308.8 | 78% / 28% | 1,979 | 8.9 | 6.9 – 12.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Steel Spear | 1.657 | 1.632 – 1.755 | 1.374 – 2.003 | 133.1 | 72% / 24% | 2,138 | 9.7 | 7.6 – 12.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Steel Spear | 1.393 | 1.372 – 1.51 | 1.148 – 1.896 | 223.9 | 67% / 19% | 1,731 | 7.8 | 6.2 – 10.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Steel Spear | 0.871 | 0.86 – 0.94 | 0.728 – 1.204 | 159.9 | 45% / 82% | 12,141 | 54.9 | 43 – 71.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Steel Spear | 0.932 | 0.922 – 0.986 | 0.774 – 1.143 | 92.2 | 39% / 84% | 21,752 | 98.3 | 77.9 – 126.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Steel Spear | 1.52 | 1.494 – 1.635 | 1.264 – 1.97 | 195.4 | 62% / 5% | 14,873 | 67.2 | 52.9 – 87.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Steel Spear | 1.574 | 1.55 – 1.679 | 1.31 – 1.984 | 144.6 | 59% / 48% | 23,674 | 107 | 84.6 – 138.8 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Steel Spear | 1.542 | 1.523 – 1.637 | 1.281 – 1.894 | 132.2 | 59% / 31% | 6,539 | 29.6 | 23.4 – 38.3 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Steel Spear | 0.929 | 0.925 – 0.991 | 0.774 – 1.194 | 119.5 | 38% / 36% | 14,064 | 63.5 | 50.2 – 82.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Steel Spear | 0.494 | 0.489 – 0.517 | 0.407 – 0.578 | 21.2 | 22% / 88% | 36,568 | 165.2 | 133.5 – 215.1 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Steel Spear | 1.439 | 1.421 – 1.517 | 1.191 – 1.734 | 97.3 | 49% / 59% | 37,101 | 167.6 | 133 – 216 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Steel Spear | 0.514 | 0.512 – 0.544 | 0.425 – 0.616 | 36.7 | 2% / 88% | 40,540 | 183.2 | 147.1 – 237.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Steel Spear | 0.493 | 0.491 – 0.524 | 0.412 – 0.596 | 45.3 | 2% / 88% | 49,687 | 224.5 | 180.3 – 290.7 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Steel Spear | 1.232 | 1.219 – 1.315 | 1.024 – 1.575 | 132 | 47% / 63% | 27,254 | 123.1 | 97.4 – 159.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Steel Spear | 1.272 | 1.256 – 1.336 | 1.054 – 1.5 | 71.1 | 41% / 68% | 53,979 | 243.9 | 195.4 – 317.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Steel Spear | 1.373 | 1.356 – 1.444 | 1.139 – 1.623 | 73.6 | 45% / 69% | 38,725 | 175 | 140 – 228.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Steel Spear | 0.408 | 0.406 – 0.433 | 0.34 – 0.49 | 37.5 | 16% / 9% | 53,700 | 242.6 | 194.8 – 314.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Steel Spear | 0.699 | 0.694 – 0.736 | 0.579 – 0.822 | 36 | 24% / 51% | 26,326 | 119 | 95.5 – 156.1 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Steel Spear | 0.201 | 0.222 – 1.475 | 0.179 – 1.903 | 10.3 | 57% / 69% | 23,874 | 107.9 | 81.6 – 138.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Steel Spear | 0.532 | 0.529 – 0.56 | 0.44 – 0.63 | 25.3 | 18% / 57% | 57,108 | 258 | 207.8 – 337.5 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Steel Spear | 0.78 | 0.776 – 0.824 | 0.646 – 0.926 | 43.6 | 27% / 58% | 38,089 | 172.1 | 138.2 – 225.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Steel Spear | 1.072 | 1.062 – 1.127 | 0.888 – 1.258 | 45.9 | 38% / 56% | 41,852 | 189.1 | 151.9 – 247.4 |  | 1.83 | Silted Oasis |
| Will O Wisp | 41 | Slash | Steel Spear | 0.177 | 0.183 – 0.204 | 0.152 – 0.377 | 7.6 | 13% / 9% | 62,845 | 283.9 | 229.1 – 364.9 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Steel Spear | 1.262 | 1.25 – 1.326 | 1.047 – 1.48 | 50.7 | 41% / 73% | 63,918 | 288.8 | 232 – 376.7 |  | 7.72 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Steel Spear | 0.502 | 0.497 – 0.527 | 0.415 – 0.587 | 21.5 | 17% / 60% | 55,765 | 252 | 203.5 – 330.1 |  | 0.59 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Steel Spear | 0.331 | 0.328 – 0.347 | 0.272 – 0.389 | 15.8 | 13% / 9% | 60,750 | 274.5 | 222 – 352.5 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Steel Spear | 1.228 | 1.216 – 1.291 | 1.023 – 1.445 | 60.7 | 4% / 72% | 44,015 | 198.9 | 159.9 – 258.1 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Steel Spear | 0.545 | 0.54 – 0.572 | 0.451 – 0.638 | 21.9 | 19% / 59% | 36,799 | 166.3 | 134.3 – 217.8 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Steel Spear | 1.156 | 1.145 – 1.214 | 0.959 – 1.354 | 49.5 | 38% / 73% | 49,676 | 224.4 | 180.3 – 293 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Steel Spear | 0.29 | 0.286 – 0.303 | 0.238 – 0.34 | 11.3 | 11% / 91% | 118,749 | 536.5 | 433.6 – 689.1 |  | 9.55 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Steel Spear | 0.696 | 0.684 – 0.723 | 0.567 – 0.806 | 10.9 | 29% / 79% | 66,651 | 301.1 | 243.3 – 394.3 |  | 2.29 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Steel Spear | 0.808 | 0.799 – 0.844 | 0.665 – 0.944 | 19.6 | 26% / 78% | 72,649 | 328.2 | 265.6 – 430.4 |  | 2.76 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Steel Spear | 0.548 | 0.544 – 0.576 | 0.454 – 0.644 | 25.2 | 19% / 6% | 53,598 | 242.2 | 195 – 316.8 |  | 1.75 | Green Mangroves |
| Sea Griffin | 45 | Slash | Steel Spear | 0.953 | 0.946 – 1.004 | 0.789 – 1.123 | 34 | 31% / 75% | 75,746 | 342.2 | 275 – 449.4 |  | 18.21 | Sea Cliffside |
| Spitterfish | 45 | Slash | Steel Spear | 0.582 | 0.612 – 0.675 | 0.505 – 1.234 | 29.9 | 37% / 74% | 80,072 | 361.8 | 289.5 – 472.4 |  | 8.08 | Crescent Lake |
| Toxic Moth | 45 | Slash | Steel Spear | 0.253 | 0.249 – 0.265 | 0.207 – 0.296 | 9.3 | 9% / 91% | 67,842 | 306.5 | 247.5 – 393.9 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Steel Spear | 0.006 | 0.007 – 0.846 | 0.005 – 1.11 | 0.2 | 35% / 63% | 35,828 | 161.9 | 127.8 – 208.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Steel Spear | 1.09 | 1.077 – 1.138 | 0.899 – 1.266 | 36.9 | 35% / 75% | 48,806 | 220.5 | 177.1 – 289.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Steel Spear | 0.611 | 0.606 – 0.641 | 0.504 – 0.715 | 20.7 | 21% / 64% | 58,135 | 262.7 | 212.3 – 344.2 |  | 20.82 | Silted Oasis |
| Sailfish | 48 | Slash | Steel Spear | 0.249 | 0.261 – 0.289 | 0.214 – 0.515 | 11.4 | 16% / 63% | 75,090 | 339.3 | 274.2 – 443.1 |  | 16.02 | Crescent Lake |
| Plaguewing | 50 | Slash | Steel Spear | 0.869 | 0.86 – 0.909 | 0.717 – 1.014 | 26.6 | 28% / 79% | 82,687 | 373.6 | 300.8 – 488.4 |  | 9.09 | Toxic Bog |
| Spirit Stag | 50 | Slash | Steel Spear | 0.228 | 0.237 – 0.263 | 0.197 – 0.459 | 7.9 | 15% / 66% | 56,646 | 255.9 | 206.5 – 334.6 |  | 1.17 | Misty Thicket |
| Wolf | 50 | Slash | Steel Spear | 0.46 | 0.455 – 0.481 | 0.378 – 0.539 | 16.4 | 16% / 64% | 56,886 | 257 | 207.9 – 337.5 |  | 0.03 | Towering Divide |
| Nightfang Fish | 51 | Slash | Steel Spear | 0.213 | 0.222 – 0.245 | 0.183 – 0.427 | 8.3 | 14% / 67% | 92,268 | 416.9 | 336.4 – 545 |  | 53.58 | Crescent Lake |
| Wyvern | 51 | Slash | Steel Spear | 0.587 | 0.578 – 0.612 | 0.479 – 0.681 | 11.6 | 21% / 7% | 67,779 | 306.2 | 247.5 – 401.2 |  | 7.16 | Dragon's Pass |
| Harpy | 52 | Slash | Steel Spear | 0.957 | 0.947 – 1 | 0.79 – 1.117 | 27.3 | 31% / 78% | 86,826 | 392.3 | 315.8 – 512.9 |  | 7.94 | Towering Divide |
| Silt Mosquito | 52 | Slash | Steel Spear | 0.597 | 0.592 – 0.627 | 0.494 – 0.699 | 27.4 | 19% / 78% | 113,831 | 514.3 | 413.9 – 672.4 |  | 64.85 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Steel Spear | 0.387 | 0.381 – 0.404 | 0.315 – 0.45 | 10.8 | 13% / 69% | 68,733 | 310.6 | 250.9 – 406.6 |  | 3.23 | Murkwoods |
| Sea Pelican | 53 | Slash | Steel Spear | 0.129 | 0.127 – 0.135 | 0.105 – 0.151 | 4.1 | 5% / 68% | 89,210 | 403.1 | 325.1 – 527.2 |  | 67.92 | Sea Cliffside |
| Culfish | 54 | Slash | Steel Spear | 0.121 | 0.125 – 0.14 | 0.105 – 0.238 | 4.5 | 8% / 92% | 126,733 | 572.6 | 461.3 – 736.4 |  | 81.76 | Crescent Lake |
| Gas Ball | 54 | Slash | Steel Spear | 0.19 | 0.19 – 0.201 | 0.157 – 0.227 | 12.2 | 8% / 92% | 147,890 | 668.2 | 540 – 855.1 |  | 109.69 | Blackstone Basin |
| Willow Treant | 54 | Slash | Steel Spear | 0 | 0 – 0.3 | 0 – 0.398 | — | 14% / 92% |  |  | 274.3 – 435.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Steel Spear | 0.387 | 0.382 – 0.404 | 0.317 – 0.451 | 10.6 | 14% / 68% | 87,661 | 396.1 | 320 – 518.5 |  | 40.29 | Towering Divide |
| Green Dragon | 55 | Slash | Steel Spear | 0.564 | 0.555 – 0.588 | 0.459 – 0.655 | 9.8 | 19% / 82% | 113,793 | 514.1 | 415.2 – 671.8 |  | 80.69 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Steel Spear | 0.219 | 0.216 – 0.229 | 0.178 – 0.255 | 5.5 | 9% / 92% | 87,452 | 395.1 | 318.8 – 508 |  | 14.05 | Murkwoods |
| SeaGullwing | 56 | Slash | Steel Spear | 0.632 | 0.623 – 0.659 | 0.516 – 0.735 | 16.9 | 21% / 79% | 116,216 | 525.1 | 424.8 – 689.3 |  | 85.51 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Steel Spear | 0.232 | 0.24 – 0.265 | 0.2 – 0.486 | 7.7 | 16% / 71% | 91,088 | 411.6 | 332.1 – 538.1 |  | 63.75 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Steel Spear | 0.594 | 0.586 – 0.62 | 0.485 – 0.691 | 13.4 | 2% / 82% | 107,872 | 487.4 | 394 – 636.6 |  | 80.6 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Steel Spear | 0 | 0 – 0.495 | 0 – 0.655 | — | 21% / 74% |  |  | 399.7 – 660.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Steel Spear | 0.179 | 0.176 – 0.186 | 0.146 – 0.208 | 2.9 | 8% / 92% | 136,585 | 617.1 | 497.6 – 793.8 |  | 125.94 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Steel Spear | 0.459 | 0.452 – 0.478 | 0.374 – 0.533 | 9.7 | 17% / 75% | 79,730 | 360.2 | 290.9 – 471.3 |  | 36.59 | Desert Plains |
| Stone Elemental | 60 | Slash | Steel Spear | 0 | 0 – 0.778 | 0 – 1.025 | — | 31% / 82% |  |  | 308.2 – 507.9 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Steel Spear | 0.002 | 0.002 – 0.438 | 0.002 – 0.579 | 0.1 | 19% / 71% | 97,192 | 439.1 | 353 – 573.2 |  | 65.02 | Mausoleum |
| Spiky Slug | 61 | Slash | Steel Spear | 0.002 | 0.003 – 0.195 | 0.002 – 0.259 | 0.1 | 1% / 93% | 152,546 | 689.2 | 554 – 882 |  | 140.45 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Steel Spear | 0.24 | 0.248 – 0.275 | 0.206 – 0.405 | 5 | 14% / 74% | 120,017 | 542.3 | 436.9 – 709.4 |  | 108.72 | Mausoleum |
| Phantasm Orb | 62 | Slash | Steel Spear | 0.118 | 0.122 – 0.135 | 0.102 – 0.192 | 2.5 | 7% / 92% | 155,360 | 702 | 565.4 – 903 |  | 146.92 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Steel Spear | 0.426 | 0.442 – 0.486 | 0.367 – 0.742 | 9 | 24% / 82% | 110,433 | 499 | 402.8 – 651.6 |  | 95.41 | Mausoleum |
| Sea Pegasus | 62 | Slash | Steel Spear | 0.175 | 0.173 – 0.183 | 0.142 – 0.204 | 3.8 | 7% / 92% | 142,708 | 644.8 | 520 – 829.3 |  | 138.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Steel Spear | 0.159 | 0.156 – 0.165 | 0.129 – 0.185 | 1.9 | 8% / 79% | 104,539 | 472.3 | 380.8 – 616.8 |  | 71.5 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Steel Spear | 0.211 | 0.207 – 0.22 | 0.171 – 0.245 | 4 | 8% / 77% | 142,713 | 644.8 | 520.1 – 843.3 |  | 131.96 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Steel Spear | 0.1 | 0.103 – 0.114 | 0.086 – 0.163 | 2 | 6% / 92% | 160,742 | 726.3 | 585 – 934.3 |  | 157.19 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Steel Spear | 0.282 | 0.278 – 0.294 | 0.229 – 0.328 | 6 | 11% / 73% | 122,994 | 555.7 | 448.4 – 726.9 |  | 101.53 | Towering Divide |
| Blue Dragon | 65 | Slash | Steel Spear | 0.41 | 0.403 – 0.426 | 0.334 – 0.476 | 6.2 | 15% / 85% | 147,913 | 668.3 | 539.3 – 872.2 |  | 139.59 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Steel Spear | 0.518 | 0.51 – 0.54 | 0.422 – 0.601 | 9.5 | 18% / 84% | 151,588 | 684.9 | 553.1 – 894.4 |  | 148.6 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Steel Spear | 0 | 0 – 0.556 | 0 – 0.734 | — | 23% / 85% |  |  | 506.3 – 832.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Steel Spear | 0.514 | 0.507 – 0.536 | 0.419 – 0.598 | 8.9 | 18% / 85% | 144,168 | 651.4 | 526 – 850.6 |  | 132.94 | Desert Plains |
| Young Black Dragon | 66 | Slash | Steel Spear | 0.453 | 0.447 – 0.473 | 0.369 – 0.527 | 8 | 16% / 84% | 151,151 | 682.9 | 551.4 – 892.4 |  | 165.45 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Steel Spear | 0.186 | 0.183 – 0.194 | 0.151 – 0.216 | 3 | 7% / 77% | 132,400 | 598.2 | 482.4 – 781.8 |  | 147.36 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Steel Spear | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 2 | 5% / 93% | 140,066 | 632.9 | 510.2 – 814.2 |  | 131.56 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Steel Spear | 0.178 | 0.176 – 0.186 | 0.145 – 0.207 | 2.7 | 7% / 78% | 162,065 | 732.2 | 590.4 – 956.8 |  | 172.73 | Desert Plains |
| Sea Drake | 70 | Slash | Steel Spear | 0.113 | 0.111 – 0.117 | 0.092 – 0.131 | 1.2 | 5% / 76% | 146,135 | 660.3 | 532.2 – 862.4 |  | 155.5 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Steel Spear | 0 | 0 – 0.436 | 0 – 0.573 | — | 21% / 79% |  |  | 461.9 – 765.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Steel Spear | 0.278 | 0.273 – 0.289 | 0.226 – 0.322 | 4.3 | 11% / 77% | 136,559 | 617 | 497.7 – 807.1 |  | 136.63 | Glowing Depths |
| Glowsquid | 72 | Slash | Steel Spear | 0.113 | 0.111 – 0.118 | 0.092 – 0.131 | 1.6 | 5% / 93% | 152,396 | 688.6 | 555.1 – 885.9 |  | 145.51 | Glowing Depths |
| Glowing Eel | 73 | Slash | Steel Spear | 0.355 | 0.348 – 0.369 | 0.288 – 0.411 | 4.9 | 15% / 78% | 146,322 | 661.1 | 533.4 – 865 |  | 151.34 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Steel Spear | 0.108 | 0.106 – 0.112 | 0.087 – 0.125 | 1.4 | 5% / 93% | 153,908 | 695.4 | 560.5 – 894.7 |  | 148.66 | Glowing Depths |
| Sand Drake | 73 | Slash | Steel Spear | 0.208 | 0.204 – 0.216 | 0.169 – 0.241 | 2.9 | 9% / 8% | 190,452 | 860.5 | 693.9 – 1,124.6 |  | 260.25 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Steel Spear | 0.097 | 0.095 – 0.1 | 0.078 – 0.112 | 1 | 5% / 93% | 156,953 | 709.1 | 571.6 – 912.5 |  | 154.74 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Steel Spear | 0 | 0 – 0.271 | 0 – 0.356 | — | 18% / 82% |  |  | 426.9 – 709.3 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Steel Spear | 0.092 | 0.09 – 0.095 | 0.074 – 0.106 | 1.2 | 4% / 93% | 185,746 | 839.2 | 676.5 – 1,077.2 |  | 240.91 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Steel Spear | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 0.2 | 3% / 93% | 159,847 | 722.2 | 582 – 924.1 |  | 160.26 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Steel Spear | 0.277 | 0.271 – 0.287 | 0.225 – 0.321 | 2.7 | 12% / 87% | 180,573 | 815.9 | 657.9 – 1,062.3 |  | 216.52 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Steel Spear | 0.384 | 0.379 – 0.401 | 0.312 – 0.446 | 6.2 | 14% / 87% | 185,066 | 836.2 | 674.8 – 1,090.2 |  | 193.96 | Windy Plains |
| Sand Sentinel | 77 | Slash | Steel Spear | 0.062 | 0.064 – 0.07 | 0.054 – 0.091 | 0.9 | 4% / 93% | 205,163 | 927 | 746.9 – 1,188.8 |  | 316.4 | Sea of Sand |
| Wind Elemental | 78 | Slash | Steel Spear | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 0.6 | 3% / 93% | 275,537 | 1,245 | 1,003.3 – 1,596 |  | 484.25 | Windy Plains |
| Baby Wurm | 79 | Slash | Steel Spear | 0 | 0 – 0.269 | 0 – 0.353 | — | 17% / 82% |  |  | 728.8 – 1,210.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Steel Spear | 0.073 | 0.075 – 0.082 | 0.063 – 0.108 | 1.1 | 5% / 93% | 186,445 | 842.4 | 678.8 – 1,081.6 |  | 244.57 | Dreary Barrens |
| Nightwing | 79 | Slash | Steel Spear | 0.069 | 0.077 – 0.54 | 0.061 – 0.71 | 1 | 25% / 86% | 162,945 | 736.2 | 592.1 – 957.5 |  | 188.2 | Dreary Barrens |
| Vampire | 79 | Slash | Steel Spear | 0.16 | 0.157 – 0.166 | 0.13 – 0.185 | 2.3 | 7% / 8% | 154,256 | 697 | 561.9 – 910.5 |  | 183.94 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Steel Spear | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 0.6 | 4% / 93% | 236,598 | 1,069 | 861.5 – 1,369.4 |  | 406.31 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Steel Spear | 0.292 | 0.286 – 0.302 | 0.237 – 0.339 | 2.5 | 13% / 87% | 193,830 | 875.8 | 706.1 – 1,140.1 |  | 314.91 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Steel Spear | 0.15 | 0.147 – 0.155 | 0.122 – 0.174 | 1.3 | 7% / 9% | 239,928 | 1,084.1 | 873.8 – 1,401.3 |  | 401.87 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Steel Spear | 0.015 | 0.017 – 0.53 | 0.013 – 0.695 | 0.2 | 25% / 86% | 205,375 | 927.9 | 745.9 – 1,206.1 |  | 253.91 | Dreary Barrens |
| Moongazer | 81 | Slash | Steel Spear | 0.06 | 0.061 – 0.066 | 0.052 – 0.078 | 0.5 | 4% / 93% | 117,278 | 529.9 | 427 – 678.5 |  | 78.35 | Moonscarred Crater |
| Zephyr | 81 | Slash | Steel Spear | 0.169 | 0.166 – 0.175 | 0.137 – 0.196 | 1.7 | 7% / 88% | 236,754 | 1,069.7 | 862.4 – 1,391.9 |  | 367.64 | Windy Plains |
| Elder Vampire | 82 | Slash | Steel Spear | 0.141 | 0.138 – 0.147 | 0.115 – 0.164 | 1.5 | 6% / 81% | 235,869 | 1,065.7 | 859.1 – 1,391.7 |  | 410.86 | Dreary Barrens |
| Scar Golem | 82 | Slash | Steel Spear | 0 | 0 – 0.289 | 0 – 0.38 | — | 16% / 82% |  |  | 615.4 – 1,021.9 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Steel Spear | 0.201 | 0.196 – 0.208 | 0.163 – 0.233 | 1.8 | 1% / 82% | 211,098 | 953.8 | 768.9 – 1,245.4 |  | 380.55 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Steel Spear | 0 | 0 – 0.112 | 0 – 0.146 | — | 8% / 84% |  |  | 760.4 – 1,264.3 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Steel Spear | 0.041 | 0.042 – 0.044 | 0.035 – 0.05 | 0.2 | 3% / 94% | 252,553 | 1,141.1 | 919.5 – 1,457 |  | 458.68 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Steel Spear | 0.06 | 0.062 – 0.067 | 0.052 – 0.086 | 0.8 | 4% / 93% | 234,324 | 1,058.7 | 853.1 – 1,357.7 |  | 410.42 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Steel Spear | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 0.4 | 2% / 93% | 303,409 | 1,370.9 | 1,104.8 – 1,754.5 |  | 557.49 | Windy Plains |
| Black Dragon | 85 | Slash | Steel Spear | 0.204 | 0.199 – 0.211 | 0.165 – 0.236 | 1.8 | 9% / 88% | 224,473 | 1,014.2 | 817.6 – 1,319.7 |  | 403.39 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Steel Spear | 0.184 | 0.18 – 0.19 | 0.149 – 0.213 | 1.5 | 9% / 88% | 269,356 | 1,217 | 981.1 – 1,583.3 |  | 471.58 | Windy Plains |
| Blood Imp | 86 | Slash | Steel Spear | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 0.8 | 4% / 83% | 208,575 | 942.4 | 759.5 – 1,230.1 |  | 310.04 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Steel Spear | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 0.4 | 3% / 93% | 254,838 | 1,151.4 | 927.9 – 1,472.6 |  | 469.71 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Steel Spear | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 1.3 | 9% / 83% | 221,068 | 998.8 | 805.1 – 1,303.9 |  | 404.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Steel Spear | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 0.7 | 5% / 83% | 234,772 | 1,060.8 | 854.9 – 1,384.6 |  | 421.84 | Bloodlands |
| Emerald Dragon | 88 | Slash | Steel Spear | 0.177 | 0.173 – 0.183 | 0.143 – 0.205 | 1.3 | 9% / 89% | 232,474 | 1,050.4 | 846.7 – 1,364.5 |  | 422.67 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Steel Spear | 0.083 | 0.081 – 0.086 | 0.067 – 0.096 | 0.5 | 5% / 83% | 240,194 | 1,085.3 | 874.6 – 1,416.6 |  | 441.65 | Bloodlands |
| Drowned Crewman | 89 | Slash | Steel Spear | 0.107 | 0.105 – 0.111 | 0.087 – 0.125 | 0.9 | 6% / 82% | 249,110 | 1,125.5 | 907.2 – 1,470.2 |  | 459.75 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Steel Spear | 0.213 | 0.208 – 0.22 | 0.173 – 0.247 | 1.4 | 11% / 89% | 249,459 | 1,127.1 | 908.5 – 1,464.2 |  | 454.47 | Bloodlands |
| Blood Summoner | 90 | Slash | Steel Spear | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.3 | 3% / 94% | 280,356 | 1,266.7 | 1,020.8 – 1,618.5 |  | 519.85 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Steel Spear | 0.255 | 0.249 – 0.264 | 0.207 – 0.295 | 2 | 13% / 87% | 238,404 | 1,077.2 | 868.4 – 1,401.8 |  | 440 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Steel Spear | 0.138 | 0.135 – 0.143 | 0.112 – 0.16 | 0.3 | 8% / 9% | 228,490 | 1,032.4 | 832 – 1,335.8 |  | 416.55 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Steel Spear | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 0.5 | 4% / 93% | 281,926 | 1,273.8 | 1,026.6 – 1,630.1 |  | 526.78 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Steel Spear | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 0.8 | 5% / 82% | 260,422 | 1,176.7 | 948.3 – 1,535.9 |  | 485.37 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Steel Spear | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 0.3 | 5% / 94% | 246,248 | 1,112.6 | 896.6 – 1,418.5 |  | 442.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Steel Spear | 0.125 | 0.122 – 0.13 | 0.102 – 0.145 | 0.9 | 7% / 83% | 265,859 | 1,201.2 | 968.2 – 1,568 |  | 495.87 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Steel Spear | 0.213 | 0.208 – 0.22 | 0.173 – 0.247 | 1.9 | 1% / 89% | 324,992 | 1,468.4 | 1,183.8 – 1,903.2 |  | 609.21 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Steel Spear | 0 | 0 – 0.163 | 0 – 0.214 | — | 12% / 86% |  |  | 730.1 – 1,209 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Steel Spear | 0 | 0 – 0.124 | 0 – 0.163 | — | 8% / 84% |  |  | 789.5 – 1,312.3 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Steel Spear | 0.154 | 0.15 – 0.159 | 0.125 – 0.178 | 0.5 | 8% / 89% | 218,985 | 989.4 | 797.4 – 1,280 |  | 393.08 | Storm Valley |
| Storm Elemental | 92 | Slash | Steel Spear | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.4 | 3% / 94% | 212,592 | 960.5 | 774.1 – 1,226.8 |  | 340.53 | Storm Valley |
| Storm Fang | 92 | Slash | Steel Spear | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 0.7 | 4% / 84% | 261,547 | 1,181.7 | 952.4 – 1,541.9 |  | 471.69 | Storm Valley |
| Storm Lynx | 92 | Slash | Steel Spear | 0.176 | 0.172 – 0.182 | 0.143 – 0.204 | 1.6 | 8% / 89% | 247,226 | 1,117 | 900.5 – 1,445.4 |  | 439.16 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Steel Spear | 0.207 | 0.203 – 0.215 | 0.168 – 0.24 | 1.7 | 1% / 89% | 290,096 | 1,310.7 | 1,056.6 – 1,702.2 |  | 543.65 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Steel Spear | 0.149 | 0.146 – 0.154 | 0.121 – 0.173 | 1.3 | 8% / 85% | 232,861 | 1,052.1 | 848.1 – 1,373.4 |  | 436.75 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Steel Spear | 0.083 | 0.081 – 0.086 | 0.067 – 0.096 | 0.7 | 4% / 84% | 232,055 | 1,048.5 | 845 – 1,368.6 |  | 411.02 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Steel Spear | 0 | 0 – 0.288 | 0 – 0.378 | — | 16% / 89% |  |  | 771.1 – 1,239.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Steel Spear | 0 | 0 – 0.093 | 0 – 0.123 | — | 6% / 93% |  |  | 859.5 – 1,369.9 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Steel Spear | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 0.4 | 3% / 94% | 323,027 | 1,459.5 | 1,176.2 – 1,863.3 |  | 605.28 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Steel Spear | 0.136 | 0.133 – 0.14 | 0.11 – 0.157 | 0.7 | 8% / 84% | 211,339 | 954.9 | 769.6 – 1,246 |  | 382.49 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Steel Spear | 0 | 0 – 0.25 | 0 – 0.328 | — | 16% / 84% |  |  | 751.5 – 1,248.2 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Steel Spear | 0 | 0 – 0.332 | 0 – 0.435 | — | 19% / 88% |  |  | 777.4 – 1,249.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Steel Spear | 0 | 0 – 0.086 | 0 – 0.112 | — | 6% / 93% |  |  | 696 – 1,109.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Steel Spear | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 0.4 | 4% / 84% | 270,054 | 1,220.2 | 983.3 – 1,592.7 |  | 503.16 | Drowned Abyss |
| Drowned One | 95 | Slash | Steel Spear | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 0.2 | 3% / 94% | 308,206 | 1,392.5 | 1,122.2 – 1,777.4 |  | 575.95 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Steel Spear | 0.188 | 0.184 – 0.195 | 0.153 – 0.219 | 1.1 | 1% / 89% | 222,260 | 1,004.2 | 809.4 – 1,301.6 |  | 363.53 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Steel Spear | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.2 | 2% / 94% | 268,497 | 1,213.1 | 977.6 – 1,548.1 |  | 502.57 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Steel Spear | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0 | 2% / 94% | 162,359 | 733.6 | 591.1 – 934.3 |  | 289.35 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Steel Mallet | 0.924 | 0.888 – 1.047 | 0.709 – 2.638 | 415.7 | 9% / 6% | 47 | 0.2 | 0.2 – 0.3 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Steel Mallet | 0.912 | 0.878 – 1.035 | 0.703 – 2.896 | 410.4 | 89% / 8% | 30 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Steel Mallet | 0.878 | 0.853 – 0.995 | 0.682 – 2.361 | 394.9 | 86% / 45% | 750 | 3.4 | 2.6 – 4.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Steel Mallet | 1.587 | 1.54 – 1.779 | 1.252 – 2.826 | 357 | 87% / 9% | 178 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Steel Mallet | 1.641 | 1.595 – 1.849 | 1.278 – 3.054 | 369.2 | 87% / 11% | 78 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Steel Mallet | 1.799 | 1.75 – 2.013 | 1.45 – 2.885 | 323.8 | 83% / 11% | 235 | 1.1 | 0.8 – 1.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Steel Mallet | 1.875 | 1.831 – 2.063 | 1.516 – 2.716 | 281.3 | 81% / 7% | 3,742 | 16.9 | 13.1 – 22.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Steel Mallet | 1.745 | 1.702 – 1.952 | 1.41 – 2.773 | 314.1 | 8% / 18% | 1,224 | 5.5 | 4.3 – 7.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Steel Mallet | 2.073 | 2.03 – 2.269 | 1.682 – 2.868 | 266.5 | 76% / 15% | 706 | 3.2 | 2.5 – 4.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Steel Mallet | 1.96 | 1.922 – 2.179 | 1.581 – 3.036 | 294.1 | 78% / 28% | 2,022 | 9.1 | 7.1 – 12.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Steel Mallet | 2.111 | 2.085 – 2.236 | 1.753 – 2.56 | 118.7 | 65% / 24% | 2,175 | 9.8 | 7.8 – 12.7 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Steel Mallet | 1.98 | 1.954 – 2.147 | 1.631 – 2.747 | 222.8 | 69% / 19% | 1,734 | 7.8 | 6.2 – 10.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Steel Mallet | 1.712 | 1.688 – 1.854 | 1.411 – 2.403 | 220.1 | 68% / 82% | 11,251 | 50.8 | 40.1 – 66.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Steel Mallet | 1.419 | 1.403 – 1.497 | 1.177 – 1.738 | 98.2 | 42% / 84% | 21,605 | 97.6 | 77.5 – 125.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Steel Mallet | 2.194 | 2.16 – 2.364 | 1.825 – 2.97 | 197.4 | 67% / 5% | 14,835 | 67 | 52.9 – 87.6 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Steel Mallet | 2.218 | 2.187 – 2.36 | 1.845 – 2.76 | 142.6 | 58% / 48% | 23,729 | 107.2 | 84.9 – 139 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Steel Mallet | 2.571 | 2.529 – 2.733 | 2.147 – 3.217 | 154.3 | 74% / 31% | 6,369 | 28.8 | 22.6 – 37.4 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Steel Mallet | 1.836 | 1.81 – 1.975 | 1.53 – 2.514 | 165.2 | 6% / 36% | 13,318 | 60.2 | 47 – 78.3 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Steel Mallet | 0.735 | 0.729 – 0.772 | 0.606 – 0.86 | 22.1 | 24% / 88% | 36,535 | 165.1 | 133.3 – 214.9 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Steel Mallet | 1.65 | 1.632 – 1.744 | 1.366 – 2.008 | 78.2 | 4% / 59% | 37,906 | 171.3 | 136.7 – 223.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Steel Mallet | 1.364 | 1.35 – 1.444 | 1.133 – 1.646 | 68.2 | 39% / 88% | 39,187 | 177.1 | 142.1 – 228.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Steel Mallet | 1.272 | 1.26 – 1.353 | 1.055 – 1.58 | 81.8 | 39% / 88% | 47,750 | 215.8 | 171.8 – 276.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Steel Mallet | 1.418 | 1.415 – 1.517 | 1.177 – 1.843 | 106.4 | 39% / 63% | 28,077 | 126.9 | 100.2 – 163.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Steel Mallet | 2.01 | 1.988 – 2.124 | 1.664 – 2.414 | 78.7 | 48% / 68% | 53,531 | 241.9 | 193 – 315.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Steel Mallet | 1.848 | 1.829 – 1.95 | 1.534 – 2.216 | 69.3 | 44% / 69% | 38,907 | 175.8 | 141 – 228.7 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Steel Mallet | 1.086 | 1.075 – 1.149 | 0.902 – 1.322 | 69.8 | 32% / 9% | 51,856 | 234.3 | 187.9 – 302.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Steel Mallet | 1.664 | 1.651 – 1.765 | 1.387 – 1.984 | 59.9 | 42% / 51% | 25,658 | 115.9 | 93.2 – 150.5 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Steel Mallet | 0.489 | 0.544 – 2.259 | 0.438 – 2.911 | 17.6 | 62% / 69% | 23,695 | 107.1 | 81.2 – 137.5 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Steel Mallet | 1.341 | 1.334 – 1.417 | 1.111 – 1.596 | 44.7 | 33% / 57% | 55,950 | 252.8 | 203 – 330.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Steel Mallet | 1.664 | 1.646 – 1.757 | 1.381 – 1.968 | 65.1 | 43% / 58% | 37,216 | 168.2 | 135.2 – 218.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Steel Mallet | 3.171 | 3.114 – 3.315 | 2.613 – 3.716 | 95.1 | 84% / 56% | 39,650 | 179.2 | 142 – 230.8 |  | 1.74 | Silted Oasis |
| Will O Wisp | 41 | Crush | Steel Mallet | 0.46 | 0.48 – 0.533 | 0.396 – 1.032 | 13.8 | 26% / 9% | 62,443 | 282.1 | 227.5 – 362.3 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Steel Mallet | 1.477 | 1.463 – 1.554 | 1.223 – 1.74 | 41.5 | 34% / 73% | 64,549 | 291.6 | 234.2 – 381.7 |  | 7.79 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Steel Mallet | 0.757 | 0.751 – 0.794 | 0.625 – 0.885 | 22.7 | 18% / 60% | 55,694 | 251.6 | 203.1 – 329.5 |  | 0.59 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Steel Mallet | 0.91 | 0.905 – 0.959 | 0.753 – 1.08 | 30.3 | 25% / 9% | 59,834 | 270.3 | 217.4 – 349.5 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Steel Mallet | 1.405 | 1.398 – 1.491 | 1.165 – 1.68 | 48.6 | 33% / 72% | 44,593 | 201.5 | 161.8 – 263.2 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Steel Mallet | 1.346 | 1.337 – 1.418 | 1.114 – 1.592 | 37.9 | 34% / 59% | 36,187 | 163.5 | 131.2 – 214.4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Steel Mallet | 1.329 | 1.322 – 1.403 | 1.101 – 1.58 | 39.9 | 31% / 73% | 50,191 | 226.8 | 182 – 297 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Steel Mallet | 0.43 | 0.426 – 0.451 | 0.352 – 0.505 | 11.7 | 12% / 91% | 118,698 | 536.3 | 433.4 – 688.8 |  | 9.54 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Steel Mallet | 0.778 | 0.765 – 0.81 | 0.633 – 0.903 | 8.5 | 23% / 79% | 66,814 | 301.9 | 243.8 – 394.6 |  | 2.29 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Steel Mallet | 1.339 | 1.321 – 1.395 | 1.097 – 1.56 | 22.7 | 3% / 78% | 72,412 | 327.2 | 264 – 428.4 |  | 2.76 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Steel Mallet | 0.807 | 0.803 – 0.851 | 0.668 – 0.958 | 25.9 | 2% / 6% | 53,555 | 242 | 194.8 – 316.4 |  | 1.75 | Green Mangroves |
| Sea Griffin | 45 | Crush | Steel Mallet | 1.558 | 1.544 – 1.639 | 1.29 – 1.835 | 39 | 36% / 75% | 75,354 | 340.5 | 273.3 – 446.1 |  | 18.12 | Sea Cliffside |
| Spitterfish | 45 | Crush | Steel Mallet | 0.626 | 0.659 – 0.736 | 0.542 – 1.418 | 22.6 | 31% / 74% | 80,695 | 364.6 | 292.3 – 476.4 |  | 8.15 | Crescent Lake |
| Toxic Moth | 45 | Crush | Steel Mallet | 0.716 | 0.711 – 0.752 | 0.591 – 0.84 | 18.4 | 2% / 91% | 67,204 | 303.6 | 245.7 – 389.5 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Steel Mallet | 0.085 | 0.094 – 1.732 | 0.075 – 2.273 | 2.1 | 52% / 63% | 35,758 | 161.6 | 126 – 207.5 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Steel Mallet | 1.447 | 1.436 – 1.522 | 1.198 – 1.695 | 34.3 | 34% / 75% | 48,942 | 221.1 | 177.7 – 290.4 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Steel Mallet | 1.351 | 1.336 – 1.414 | 1.112 – 1.573 | 32 | 34% / 64% | 57,450 | 259.6 | 208.7 – 340.4 |  | 20.57 | Silted Oasis |
| Sailfish | 48 | Crush | Steel Mallet | 0.347 | 0.363 – 0.402 | 0.299 – 0.769 | 11.2 | 18% / 63% | 75,112 | 339.4 | 274.3 – 443.2 |  | 16.02 | Crescent Lake |
| Plaguewing | 50 | Crush | Steel Mallet | 0.96 | 0.952 – 1.008 | 0.793 – 1.124 | 20.6 | 22% / 79% | 83,209 | 376 | 304 – 492.8 |  | 9.15 | Toxic Bog |
| Spirit Stag | 50 | Crush | Steel Mallet | 0.551 | 0.574 – 0.634 | 0.474 – 1.173 | 13.4 | 27% / 66% | 56,327 | 254.5 | 205.5 – 332.2 |  | 1.16 | Misty Thicket |
| Wolf | 50 | Crush | Steel Mallet | 0.673 | 0.668 – 0.706 | 0.556 – 0.789 | 16.8 | 17% / 64% | 56,862 | 256.9 | 207.8 – 337.3 |  | 0.03 | Towering Divide |
| Nightfang Fish | 51 | Crush | Steel Mallet | 0.511 | 0.533 – 0.592 | 0.44 – 1.08 | 13.9 | 25% / 67% | 91,731 | 414.5 | 334.7 – 541.2 |  | 53.27 | Crescent Lake |
| Wyvern | 51 | Crush | Steel Mallet | 0.545 | 0.538 – 0.569 | 0.445 – 0.635 | 7.5 | 14% / 7% | 68,063 | 307.5 | 248.2 – 402.1 |  | 7.19 | Dragon's Pass |
| Harpy | 52 | Crush | Steel Mallet | 1.284 | 1.272 – 1.348 | 1.06 – 1.5 | 25.7 | 3% / 78% | 86,976 | 393 | 316.4 – 513.9 |  | 7.95 | Towering Divide |
| Silt Mosquito | 52 | Crush | Steel Mallet | 0.644 | 0.639 – 0.676 | 0.532 – 0.758 | 20.7 | 15% / 78% | 114,635 | 518 | 418.7 – 678.8 |  | 65.31 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Steel Mallet | 0.981 | 0.968 – 1.025 | 0.807 – 1.146 | 19.2 | 25% / 69% | 68,140 | 307.9 | 249.2 – 403.8 |  | 3.2 | Murkwoods |
| Sea Pelican | 53 | Crush | Steel Mallet | 0.311 | 0.307 – 0.326 | 0.255 – 0.365 | 7 | 8% / 68% | 88,949 | 401.9 | 324.4 – 525.5 |  | 67.72 | Sea Cliffside |
| Culfish | 54 | Crush | Steel Mallet | 0.328 | 0.34 – 0.378 | 0.282 – 0.681 | 8.4 | 18% / 92% | 126,216 | 570.3 | 460.3 – 732.4 |  | 81.43 | Crescent Lake |
| Gas Ball | 54 | Crush | Steel Mallet | 0.285 | 0.284 – 0.301 | 0.236 – 0.34 | 12.8 | 8% / 92% | 147,800 | 667.8 | 539.7 – 854.1 |  | 109.62 | Blackstone Basin |
| Willow Treant | 54 | Crush | Steel Mallet | 0 | 0 – 0.795 | 0 – 1.052 | — | 27% / 92% |  |  | 272.6 – 431 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Steel Mallet | 0.57 | 0.563 – 0.596 | 0.467 – 0.668 | 10.9 | 14% / 68% | 87,631 | 395.9 | 319.9 – 518.4 |  | 40.27 | Towering Divide |
| Green Dragon | 55 | Crush | Steel Mallet | 0.932 | 0.917 – 0.97 | 0.759 – 1.081 | 11.3 | 22% / 82% | 113,613 | 513.3 | 414.9 – 670.5 |  | 80.56 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Steel Mallet | 0.33 | 0.325 – 0.344 | 0.269 – 0.384 | 5.8 | 9% / 92% | 87,425 | 395 | 318.7 – 507.8 |  | 14.04 | Murkwoods |
| SeaGullwing | 56 | Crush | Steel Mallet | 0.821 | 0.811 – 0.859 | 0.674 – 0.962 | 15.4 | 19% / 79% | 116,401 | 525.9 | 425.3 – 690.8 |  | 85.64 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Steel Mallet | 0.48 | 0.501 – 0.553 | 0.413 – 1.065 | 11.1 | 26% / 71% | 90,768 | 410.1 | 331.4 – 535.6 |  | 63.53 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Steel Mallet | 0.969 | 0.957 – 1.01 | 0.793 – 1.131 | 15.3 | 24% / 82% | 107,660 | 486.4 | 393.4 – 635.4 |  | 80.44 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Steel Mallet | 0 | 0 – 1.07 | 0 – 1.41 | — | 33% / 74% |  |  | 397.4 – 654.7 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Steel Mallet | 0.523 | 0.513 – 0.544 | 0.425 – 0.606 | 5.9 | 16% / 92% | 136,166 | 615.2 | 496.4 – 791 |  | 125.56 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Steel Mallet | 0.423 | 0.418 – 0.442 | 0.344 – 0.492 | 6.2 | 11% / 75% | 80,012 | 361.5 | 291.7 – 472.8 |  | 36.72 | Desert Plains |
| Stone Elemental | 60 | Crush | Steel Mallet | 0.029 | 0.032 – 1.282 | 0.025 – 1.688 | 0.5 | 36% / 82% | 89,608 | 404.9 | 325.1 – 524.8 |  | 36.65 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Steel Mallet | 0.027 | 0.03 – 0.657 | 0.024 – 0.869 | 0.5 | 2% / 71% | 97,149 | 438.9 | 352.9 – 572.9 |  | 64.99 | Mausoleum |
| Spiky Slug | 61 | Crush | Steel Mallet | 0.033 | 0.036 – 0.551 | 0.029 – 0.727 | 0.5 | 19% / 93% | 152,482 | 689 | 553.9 – 877.1 |  | 140.39 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Steel Mallet | 0.512 | 0.53 – 0.585 | 0.441 – 0.909 | 7.5 | 23% / 74% | 119,710 | 540.9 | 436.4 – 707.2 |  | 108.44 | Mausoleum |
| Phantasm Orb | 62 | Crush | Steel Mallet | 0.169 | 0.174 – 0.194 | 0.145 – 0.288 | 2.5 | 8% / 92% | 155,361 | 702 | 565.3 – 903 |  | 146.92 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Steel Mallet | 0.45 | 0.468 – 0.518 | 0.388 – 0.832 | 6.6 | 19% / 82% | 110,699 | 500.2 | 403.3 – 653.1 |  | 95.64 | Mausoleum |
| Sea Pegasus | 62 | Crush | Steel Mallet | 0.266 | 0.262 – 0.277 | 0.216 – 0.308 | 4 | 8% / 92% | 142,674 | 644.6 | 520 – 829 |  | 137.99 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Steel Mallet | 0.426 | 0.418 – 0.443 | 0.346 – 0.494 | 3.5 | 15% / 79% | 104,365 | 471.6 | 380.3 – 616.5 |  | 71.38 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Steel Mallet | 0.562 | 0.554 – 0.587 | 0.458 – 0.654 | 7.4 | 15% / 77% | 142,207 | 642.5 | 518.7 – 840.1 |  | 131.5 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Steel Mallet | 0.28 | 0.289 – 0.319 | 0.241 – 0.482 | 3.9 | 13% / 92% | 160,424 | 724.8 | 583.7 – 932.2 |  | 156.88 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Steel Mallet | 0.413 | 0.408 – 0.432 | 0.338 – 0.483 | 6.2 | 11% / 73% | 122,974 | 555.6 | 448.4 – 726.7 |  | 101.51 | Towering Divide |
| Blue Dragon | 65 | Crush | Steel Mallet | 0.667 | 0.657 – 0.696 | 0.542 – 0.776 | 7.1 | 17% / 85% | 147,783 | 667.7 | 539 – 871.9 |  | 139.47 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Steel Mallet | 0.567 | 0.559 – 0.592 | 0.461 – 0.659 | 7.3 | 14% / 84% | 151,934 | 686.5 | 554.1 – 896.4 |  | 148.94 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Steel Mallet | 0 | 0 – 0.899 | 0 – 1.189 | — | 27% / 85% |  |  | 505.6 – 829.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Steel Mallet | 0.569 | 0.56 – 0.593 | 0.463 – 0.66 | 6.9 | 14% / 85% | 144,467 | 652.7 | 526.8 – 852.3 |  | 133.22 | Desert Plains |
| Young Black Dragon | 66 | Crush | Steel Mallet | 0.753 | 0.742 – 0.785 | 0.614 – 0.874 | 9.3 | 19% / 84% | 150,948 | 682 | 550.8 – 890.6 |  | 165.23 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Steel Mallet | 0.275 | 0.27 – 0.286 | 0.223 – 0.319 | 3.1 | 8% / 77% | 132,386 | 598.1 | 482.4 – 781.8 |  | 147.35 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Steel Mallet | 0.364 | 0.358 – 0.379 | 0.296 – 0.423 | 4.1 | 12% / 93% | 139,762 | 631.5 | 509.3 – 812.1 |  | 131.27 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Steel Mallet | 0.265 | 0.26 – 0.276 | 0.215 – 0.307 | 2.8 | 8% / 78% | 162,048 | 732.2 | 590.4 – 956.7 |  | 172.72 | Desert Plains |
| Sea Drake | 70 | Crush | Steel Mallet | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 1.2 | 5% / 76% | 146,129 | 660.2 | 532.2 – 862.3 |  | 155.49 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Steel Mallet | 0 | 0 – 0.426 | 0 – 0.561 | — | 14% / 79% |  |  | 462.9 – 767.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Steel Mallet | 0.629 | 0.618 – 0.654 | 0.512 – 0.73 | 6.8 | 18% / 77% | 136,206 | 615.4 | 496.7 – 804.8 |  | 136.28 | Glowing Depths |
| Glowsquid | 72 | Crush | Steel Mallet | 0.338 | 0.331 – 0.352 | 0.274 – 0.392 | 3.5 | 11% / 93% | 152,116 | 687.3 | 554.3 – 884 |  | 145.24 | Glowing Depths |
| Glowing Eel | 73 | Crush | Steel Mallet | 0.326 | 0.321 – 0.34 | 0.265 – 0.38 | 3.2 | 1% / 78% | 146,584 | 662.3 | 534.1 – 865.7 |  | 151.61 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Steel Mallet | 0.321 | 0.314 – 0.332 | 0.261 – 0.372 | 3 | 11% / 93% | 153,668 | 694.3 | 559.9 – 893.1 |  | 148.42 | Glowing Depths |
| Sand Drake | 73 | Crush | Steel Mallet | 0.481 | 0.472 – 0.5 | 0.391 – 0.559 | 4.8 | 14% / 8% | 190,096 | 858.9 | 692.9 – 1,123.8 |  | 259.76 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Steel Mallet | 0.291 | 0.285 – 0.301 | 0.236 – 0.338 | 2.1 | 1% / 93% | 156,776 | 708.4 | 571.1 – 911.3 |  | 154.57 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Steel Mallet | 0 | 0 – 0.259 | 0 – 0.341 | — | 12% / 82% |  |  | 427.1 – 709.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Steel Mallet | 0.138 | 0.135 – 0.143 | 0.112 – 0.16 | 1.2 | 5% / 93% | 185,735 | 839.2 | 676.4 – 1,077.1 |  | 240.9 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Steel Mallet | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 0.4 | 7% / 93% | 159,812 | 722.1 | 581.9 – 924 |  | 160.22 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Steel Mallet | 0.459 | 0.45 – 0.476 | 0.373 – 0.533 | 3.2 | 13% / 87% | 180,491 | 815.5 | 657.6 – 1,062.2 |  | 216.42 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Steel Mallet | 0.502 | 0.495 – 0.524 | 0.408 – 0.583 | 5.7 | 13% / 87% | 185,166 | 836.6 | 675.1 – 1,090.9 |  | 194.06 | Windy Plains |
| Sand Sentinel | 77 | Crush | Steel Mallet | 0.09 | 0.093 – 0.102 | 0.077 – 0.137 | 0.9 | 4% / 93% | 205,162 | 927 | 746.9 – 1,188.8 |  | 316.4 | Sea of Sand |
| Wind Elemental | 78 | Crush | Steel Mallet | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 1.2 | 6% / 93% | 275,352 | 1,244.1 | 1,002.8 – 1,595.1 |  | 483.93 | Windy Plains |
| Baby Wurm | 79 | Crush | Steel Mallet | 0 | 0 – 0.259 | 0 – 0.34 | — | 12% / 82% |  |  | 729.1 – 1,211.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Steel Mallet | 0.106 | 0.109 – 0.12 | 0.091 – 0.162 | 1.1 | 5% / 93% | 186,444 | 842.4 | 678.7 – 1,081.6 |  | 244.56 | Dreary Barrens |
| Nightwing | 79 | Crush | Steel Mallet | 0.13 | 0.144 – 0.633 | 0.115 – 0.837 | 1.3 | 21% / 86% | 162,894 | 736 | 592 – 957.4 |  | 188.14 | Dreary Barrens |
| Vampire | 79 | Crush | Steel Mallet | 0.424 | 0.417 – 0.442 | 0.344 – 0.492 | 4.3 | 13% / 8% | 153,940 | 695.5 | 561 – 909.9 |  | 183.56 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Steel Mallet | 0.103 | 0.101 – 0.107 | 0.083 – 0.119 | 0.6 | 4% / 93% | 236,592 | 1,069 | 861.5 – 1,369.4 |  | 406.3 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Steel Mallet | 0.317 | 0.311 – 0.329 | 0.258 – 0.368 | 1.9 | 1% / 87% | 193,948 | 876.3 | 706.5 – 1,140.3 |  | 315.11 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Steel Mallet | 0.346 | 0.34 – 0.359 | 0.281 – 0.402 | 2.1 | 12% / 9% | 239,734 | 1,083.2 | 873.3 – 1,399.2 |  | 401.55 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Steel Mallet | 0.059 | 0.065 – 0.719 | 0.052 – 0.946 | 0.6 | 24% / 86% | 205,299 | 927.6 | 745.8 – 1,206 |  | 253.81 | Dreary Barrens |
| Moongazer | 81 | Crush | Steel Mallet | 0.088 | 0.089 – 0.097 | 0.076 – 0.116 | 0.5 | 4% / 93% | 117,276 | 529.9 | 427 – 678.5 |  | 78.35 | Moonscarred Crater |
| Zephyr | 81 | Crush | Steel Mallet | 0.277 | 0.272 – 0.288 | 0.225 – 0.322 | 2 | 8% / 88% | 236,691 | 1,069.4 | 862.2 – 1,391.8 |  | 367.55 | Windy Plains |
| Elder Vampire | 82 | Crush | Steel Mallet | 0.379 | 0.371 – 0.393 | 0.308 – 0.44 | 2.8 | 12% / 81% | 235,549 | 1,064.3 | 858.2 – 1,390.8 |  | 410.3 | Dreary Barrens |
| Scar Golem | 82 | Crush | Steel Mallet | 0 | 0 – 0.278 | 0 – 0.365 | — | 11% / 82% |  |  | 616 – 1,023.3 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Steel Mallet | 0.18 | 0.176 – 0.187 | 0.146 – 0.209 | 1.2 | 6% / 82% | 211,246 | 954.5 | 769.3 – 1,245.9 |  | 380.82 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Steel Mallet | 0 | 0 – 0.166 | 0 – 0.215 | — | 9% / 84% |  |  | 760.4 – 1,264.2 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Steel Mallet | 0.061 | 0.062 – 0.066 | 0.052 – 0.074 | 0.2 | 3% / 94% | 252,551 | 1,141.1 | 919.5 – 1,457 |  | 458.67 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Steel Mallet | 0.176 | 0.182 – 0.197 | 0.152 – 0.262 | 1.6 | 9% / 93% | 234,122 | 1,057.8 | 852.3 – 1,356.6 |  | 410.07 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Steel Mallet | 0.067 | 0.066 – 0.07 | 0.054 – 0.078 | 0.4 | 3% / 93% | 303,402 | 1,370.8 | 1,104.8 – 1,754.5 |  | 557.48 | Windy Plains |
| Black Dragon | 85 | Crush | Steel Mallet | 0.334 | 0.327 – 0.346 | 0.271 – 0.388 | 2 | 11% / 88% | 224,413 | 1,014 | 817.5 – 1,319.6 |  | 403.28 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Steel Mallet | 0.192 | 0.188 – 0.199 | 0.156 – 0.223 | 1.1 | 6% / 88% | 269,469 | 1,217.5 | 981.4 – 1,583.6 |  | 471.77 | Windy Plains |
| Blood Imp | 86 | Crush | Steel Mallet | 0.241 | 0.236 – 0.25 | 0.196 – 0.28 | 1.5 | 9% / 83% | 208,427 | 941.7 | 759.1 – 1,229.5 |  | 309.82 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Steel Mallet | 0.16 | 0.157 – 0.166 | 0.13 – 0.186 | 0.9 | 7% / 93% | 254,708 | 1,150.8 | 927.6 – 1,471.9 |  | 469.47 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Steel Mallet | 0.151 | 0.148 – 0.157 | 0.123 – 0.176 | 0.8 | 6% / 83% | 221,178 | 999.3 | 805.5 – 1,304.5 |  | 404.69 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Steel Mallet | 0.133 | 0.13 – 0.137 | 0.108 – 0.154 | 0.7 | 5% / 83% | 234,766 | 1,060.7 | 854.9 – 1,384.6 |  | 421.83 | Bloodlands |
| Emerald Dragon | 88 | Crush | Steel Mallet | 0.292 | 0.286 – 0.302 | 0.237 – 0.338 | 1.5 | 1% / 89% | 232,426 | 1,050.2 | 846.5 – 1,364.2 |  | 422.58 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Steel Mallet | 0.123 | 0.12 – 0.127 | 0.1 – 0.143 | 0.6 | 5% / 83% | 240,189 | 1,085.2 | 874.6 – 1,416.5 |  | 441.64 | Bloodlands |
| Drowned Crewman | 89 | Crush | Steel Mallet | 0.16 | 0.157 – 0.166 | 0.13 – 0.186 | 0.9 | 6% / 82% | 249,100 | 1,125.5 | 907.1 – 1,470.1 |  | 459.73 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Steel Mallet | 0.228 | 0.223 – 0.236 | 0.185 – 0.264 | 1.1 | 8% / 89% | 249,548 | 1,127.5 | 908.8 – 1,464.7 |  | 454.63 | Bloodlands |
| Blood Summoner | 90 | Crush | Steel Mallet | 0.137 | 0.134 – 0.142 | 0.111 – 0.159 | 0.6 | 6% / 94% | 280,259 | 1,266.3 | 1,020.5 – 1,618 |  | 519.67 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Steel Mallet | 0.334 | 0.327 – 0.346 | 0.271 – 0.388 | 1.9 | 12% / 87% | 238,444 | 1,077.3 | 868.5 – 1,401.9 |  | 440.07 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Steel Mallet | 0.227 | 0.222 – 0.235 | 0.184 – 0.263 | 0.3 | 9% / 9% | 228,481 | 1,032.3 | 831.9 – 1,335.7 |  | 416.53 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Steel Mallet | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 0.5 | 4% / 93% | 281,919 | 1,273.8 | 1,026.6 – 1,630.1 |  | 526.77 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Steel Mallet | 0.149 | 0.145 – 0.154 | 0.121 – 0.172 | 0.8 | 6% / 82% | 260,414 | 1,176.6 | 948.3 – 1,535.8 |  | 485.35 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Steel Mallet | 0.218 | 0.214 – 0.226 | 0.177 – 0.253 | 0.5 | 11% / 94% | 246,180 | 1,112.3 | 896.4 – 1,418.2 |  | 442.22 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Steel Mallet | 0.29 | 0.284 – 0.3 | 0.235 – 0.336 | 1.5 | 12% / 83% | 265,704 | 1,200.5 | 967.7 – 1,567.3 |  | 495.58 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Steel Mallet | 0.228 | 0.223 – 0.236 | 0.185 – 0.264 | 1.4 | 8% / 89% | 325,146 | 1,469.1 | 1,184.2 – 1,904.3 |  | 609.49 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Steel Mallet | 0 | 0 – 0.153 | 0 – 0.201 | — | 8% / 86% |  |  | 730.2 – 1,209.1 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Steel Mallet | 0 | 0 – 0.111 | 0 – 0.146 | — | 5% / 84% |  |  | 789.8 – 1,313 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Steel Mallet | 0.253 | 0.248 – 0.262 | 0.205 – 0.294 | 0.5 | 9% / 89% | 218,969 | 989.4 | 797.4 – 1,279.8 |  | 393.05 | Storm Valley |
| Storm Elemental | 92 | Crush | Steel Mallet | 0.074 | 0.072 – 0.076 | 0.06 – 0.086 | 0.4 | 3% / 94% | 212,587 | 960.5 | 774.1 – 1,226.8 |  | 340.53 | Storm Valley |
| Storm Fang | 92 | Crush | Steel Mallet | 0.213 | 0.208 – 0.221 | 0.172 – 0.247 | 1.3 | 8% / 84% | 261,383 | 1,181 | 952 – 1,541.6 |  | 471.39 | Storm Valley |
| Storm Lynx | 92 | Crush | Steel Mallet | 0.289 | 0.283 – 0.3 | 0.235 – 0.335 | 1.9 | 1% / 89% | 247,165 | 1,116.8 | 900.3 – 1,445 |  | 439.05 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Steel Mallet | 0.269 | 0.264 – 0.279 | 0.218 – 0.312 | 1.6 | 9% / 89% | 290,142 | 1,310.9 | 1,056.8 – 1,702.6 |  | 543.74 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Steel Mallet | 0.132 | 0.13 – 0.137 | 0.107 – 0.153 | 0.8 | 5% / 85% | 232,974 | 1,052.6 | 848.4 – 1,373.6 |  | 436.97 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Steel Mallet | 0.123 | 0.12 – 0.127 | 0.1 – 0.143 | 0.8 | 5% / 84% | 232,048 | 1,048.5 | 845 – 1,368.5 |  | 411.01 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Steel Mallet | 0 | 0 – 0.472 | 0 – 0.619 | — | 18% / 89% |  |  | 770.8 – 1,238.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Steel Mallet | 0 | 0 – 0.141 | 0 – 0.185 | — | 7% / 93% |  |  | 859.5 – 1,369.8 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Steel Mallet | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 0.4 | 3% / 94% | 323,022 | 1,459.5 | 1,176.2 – 1,863.3 |  | 605.27 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Steel Mallet | 0.121 | 0.119 – 0.126 | 0.098 – 0.141 | 0.4 | 5% / 84% | 211,394 | 955.1 | 769.7 – 1,246 |  | 382.59 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Steel Mallet | 0 | 0 – 0.243 | 0 – 0.319 | — | 11% / 84% |  |  | 752 – 1,249.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Steel Mallet | 0 | 0 – 0.383 | 0 – 0.504 | — | 15% / 88% |  |  | 777.8 – 1,251.2 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Steel Mallet | 0 | 0 – 0.128 | 0 – 0.169 | — | 7% / 93% |  |  | 696 – 1,109.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Steel Mallet | 0.108 | 0.106 – 0.112 | 0.088 – 0.126 | 0.4 | 4% / 84% | 270,050 | 1,220.2 | 983.3 – 1,592.7 |  | 503.15 | Drowned Abyss |
| Drowned One | 95 | Crush | Steel Mallet | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 0.5 | 6% / 94% | 308,118 | 1,392.2 | 1,122 – 1,777 |  | 575.79 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Steel Mallet | 0.245 | 0.24 – 0.254 | 0.199 – 0.284 | 1 | 9% / 89% | 222,283 | 1,004.3 | 809.5 – 1,301.8 |  | 363.56 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Steel Mallet | 0.119 | 0.117 – 0.123 | 0.097 – 0.138 | 0.4 | 5% / 94% | 268,436 | 1,212.9 | 977.5 – 1,547.8 |  | 502.45 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Steel Mallet | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0 | 3% / 94% | 162,359 | 733.6 | 591.1 – 934.3 |  | 289.35 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Steel 2H Crossbow | 0.262 | 0.254 – 0.296 | 0.203 – 0.589 | 392.6 | 88% / 9% | 106 | 0.5 | 0.4 – 0.7 | 600 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Steel 2H Crossbow | 0.266 | 0.257 – 0.301 | 0.207 – 0.651 | 399.3 | 88% / 1% | 94 | 0.4 | 0.3 – 0.6 | 593 Sapphire Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Steel 2H Crossbow | 0.265 | 0.256 – 0.3 | 0.206 – 0.711 | 397.1 | 87% / 8% | 45 | 0.2 | 0.1 – 0.3 | 595 Sapphire Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Steel 2H Crossbow | 0.415 | 0.405 – 0.464 | 0.335 – 0.638 | 311 | 82% / 13% | 379 | 1.7 | 1.3 – 2.3 | 683 Sapphire Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Steel 2H Crossbow | 0.43 | 0.419 – 0.482 | 0.347 – 0.697 | 322.8 | 82% / 14% | 214 | 1 | 0.8 – 1.3 | 671 Sapphire Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Steel 2H Crossbow | 0.462 | 0.451 – 0.509 | 0.374 – 0.666 | 277.4 | 8% / 16% | 503 | 2.3 | 1.8 – 3 | 717 Sapphire Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Steel 2H Crossbow | 0.568 | 0.555 – 0.625 | 0.459 – 0.823 | 283.9 | 82% / 16% | 464 | 2.1 | 1.6 – 2.8 | 711 Sapphire Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Steel 2H Crossbow | 0.43 | 0.421 – 0.47 | 0.35 – 0.625 | 258.1 | 75% / 23% | 2,044 | 9.2 | 7.2 – 12.2 | 737 Sapphire Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Steel 2H Crossbow | 0.49 | 0.482 – 0.528 | 0.406 – 0.647 | 210.1 | 72% / 21% | 1,277 | 5.8 | 4.5 – 7.5 | 786 Sapphire Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Steel 2H Crossbow | 0.421 | 0.414 – 0.457 | 0.348 – 0.59 | 210.3 | 59% / 35% | 3,515 | 15.9 | 12.5 – 20.7 | 786 Sapphire Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Steel 2H Crossbow | 0.45 | 0.444 – 0.473 | 0.372 – 0.537 | 84.4 | 59% / 33% | 3,724 | 16.8 | 13.4 – 21.9 | 914 Sapphire Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Steel 2H Crossbow | 0.491 | 0.483 – 0.528 | 0.409 – 0.654 | 184.2 | 71% / 26% | 2,972 | 13.4 | 10.6 – 17.5 | 812 Sapphire Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Steel 2H Crossbow | 0.546 | 0.538 – 0.594 | 0.449 – 0.768 | 234.1 | 73% / 3% | 2,931 | 13.2 | 10.4 – 17.4 | 761 Sapphire Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Steel 2H Crossbow | 0.57 | 0.562 – 0.605 | 0.473 – 0.699 | 131.5 | 59% / 38% | 7,449 | 33.7 | 26.6 – 43.6 | 866 Sapphire Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Steel 2H Crossbow | 0.363 | 0.36 – 0.387 | 0.301 – 0.462 | 108.8 | 42% / 61% | 22,344 | 101 | 79.7 – 130.3 | 889 Sapphire Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Steel 2H Crossbow | 0.235 | 0.234 – 0.251 | 0.197 – 0.29 | 50.4 | 25% / 58% | 35,412 | 160 | 128.6 – 208.8 | 949 Sapphire Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Steel 2H Crossbow | 0.468 | 0.463 – 0.494 | 0.387 – 0.569 | 93.5 | 54% / 43% | 10,391 | 47 | 37.2 – 60.6 | 905 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Steel 2H Crossbow | 0.27 | 0.268 – 0.287 | 0.224 – 0.335 | 81 | 33% / 5% | 22,045 | 99.6 | 79.3 – 129.8 | 917 Sapphire Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Steel 2H Crossbow | 0.354 | 0.351 – 0.372 | 0.293 – 0.415 | 35.4 | 39% / 57% | 19,431 | 87.8 | 70.5 – 115.2 | 964 Sapphire Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Steel 2H Crossbow | 0.281 | 0.279 – 0.298 | 0.232 – 0.335 | 44.3 | 28% / 67% | 48,443 | 218.9 | 175.8 – 286.5 | 955 Sapphire Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Steel 2H Crossbow | 0.552 | 0.544 – 0.584 | 0.456 – 0.668 | 92 | 54% / 57% | 20,823 | 94.1 | 74.5 – 121.5 | 906 Sapphire Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Steel 2H Crossbow | 0.512 | 0.507 – 0.544 | 0.425 – 0.639 | 109.7 | 54% / 57% | 25,240 | 114 | 90 – 147.2 | 888 Sapphire Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Steel 2H Crossbow | 0.256 | 0.254 – 0.272 | 0.213 – 0.316 | 64 | 28% / 7% | 35,183 | 159 | 127.9 – 206.4 | 935 Sapphire Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Steel 2H Crossbow | 0.241 | 0.239 – 0.254 | 0.2 – 0.285 | 31.5 | 24% / 74% | 66,588 | 300.9 | 241.9 – 394.4 | 968 Sapphire Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Steel 2H Crossbow | 0.183 | 0.181 – 0.192 | 0.151 – 0.215 | 22.8 | 18% / 74% | 47,364 | 214 | 172.7 – 280.2 | 977 Sapphire Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Steel 2H Crossbow | 0.449 | 0.444 – 0.473 | 0.372 – 0.546 | 96.1 | 45% / 65% | 31,810 | 143.7 | 114 – 185.1 | 902 Sapphire Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Steel 2H Crossbow | 0.195 | 0.193 – 0.204 | 0.161 – 0.228 | 23.4 | 21% / 63% | 35,014 | 158.2 | 127.6 – 207.1 | 976 Sapphire Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Steel 2H Crossbow | 0.018 | 0.02 – 0.326 | 0.016 – 0.426 | 2.1 | 38% / 75% | 28,127 | 127.1 | 99.4 – 163.4 | 998 Sapphire Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Steel 2H Crossbow | 0.147 | 0.146 – 0.154 | 0.121 – 0.173 | 16.4 | 16% / 67% | 72,406 | 327.1 | 264.6 – 429.6 | 983 Sapphire Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Steel 2H Crossbow | 0.269 | 0.267 – 0.283 | 0.223 – 0.318 | 35 | 3% / 66% | 46,452 | 209.9 | 168.6 – 275.5 | 964 Sapphire Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Steel 2H Crossbow | 0.48 | 0.474 – 0.501 | 0.397 – 0.557 | 48 | 54% / 65% | 50,919 | 230.1 | 184.8 – 300.7 | 951 Sapphire Bolts | 5.57 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Steel 2H Crossbow | 0.199 | 0.207 – 0.23 | 0.172 – 0.442 | 19.9 | 38% / 7% | 42,543 | 192.2 | 154.1 – 251.1 | 980 Sapphire Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Steel 2H Crossbow | 0.247 | 0.245 – 0.259 | 0.204 – 0.289 | 23.1 | 25% / 77% | 74,252 | 335.5 | 270.6 – 439.2 | 976 Sapphire Bolts | 15.17 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Steel 2H Crossbow | 0.193 | 0.191 – 0.202 | 0.159 – 0.225 | 19.2 | 21% / 7% | 68,686 | 310.3 | 251.2 – 407 | 980 Sapphire Bolts | 3.06 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Steel 2H Crossbow | 0.393 | 0.391 – 0.415 | 0.326 – 0.467 | 43.7 | 37% / 70% | 40,670 | 183.8 | 147.6 – 240.5 | 956 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Steel 2H Crossbow | 0.24 | 0.238 – 0.252 | 0.199 – 0.283 | 27.7 | 24% / 77% | 51,539 | 232.9 | 187.4 – 304.5 | 972 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Steel 2H Crossbow | 0.152 | 0.15 – 0.159 | 0.124 – 0.178 | 14.3 | 16% / 69% | 45,652 | 206.3 | 166.8 – 270.7 | 985 Sapphire Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Steel 2H Crossbow | 0.225 | 0.223 – 0.236 | 0.185 – 0.263 | 22.5 | 22% / 78% | 57,442 | 259.5 | 209.5 – 339.9 | 977 Sapphire Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Steel 2H Crossbow | 0.221 | 0.219 – 0.232 | 0.182 – 0.258 | 20.1 | 2% / 74% | 85,825 | 387.8 | 313.7 – 508.4 | 980 Sapphire Bolts | 0.24 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Steel 2H Crossbow | 0.125 | 0.123 – 0.13 | 0.102 – 0.145 | 4.6 | 16% / 82% | 73,852 | 333.7 | 269.2 – 435.6 | 995 Sapphire Bolts | 6.34 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Steel 2H Crossbow | 0.146 | 0.144 – 0.152 | 0.118 – 0.169 | 8.2 | 14% / 82% | 81,756 | 369.4 | 298.2 – 482.8 | 992 Sapphire Bolts | 7.27 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Steel 2H Crossbow | 0.209 | 0.207 – 0.219 | 0.172 – 0.244 | 22.4 | 23% / 7% | 65,610 | 296.4 | 239.3 – 388.2 | 977 Sapphire Bolts | 4.85 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Steel 2H Crossbow | 0.182 | 0.18 – 0.19 | 0.149 – 0.212 | 15.2 | 18% / 8% | 86,647 | 391.5 | 316.6 – 514.1 | 984 Sapphire Bolts | 30.44 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Steel 2H Crossbow | 0.121 | 0.126 – 0.14 | 0.104 – 0.24 | 14.5 | 22% / 79% | 90,915 | 410.8 | 331.7 – 536.5 | 985 Sapphire Bolts | 15.55 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Steel 2H Crossbow | 0.328 | 0.325 – 0.344 | 0.271 – 0.383 | 28.1 | 3% / 75% | 48,801 | 220.5 | 177.4 – 288.4 | 971 Sapphire Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.286 | 0 – 0.377 | — | 38% / 7% |  |  | 143.3 – 235.4 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Steel 2H Crossbow | 0.138 | 0.136 – 0.144 | 0.113 – 0.161 | 10.9 | 14% / 79% | 55,771 | 252 | 203.6 – 329.9 | 989 Sapphire Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Steel 2H Crossbow | 0.212 | 0.21 – 0.222 | 0.175 – 0.248 | 16.8 | 24% / 7% | 67,883 | 306.7 | 248.1 – 402.7 | 983 Sapphire Bolts | 31.86 | Silted Oasis |
| Sailfish | 48 | Powerful | Steel 2H Crossbow | 0.102 | 0.106 – 0.118 | 0.087 – 0.194 | 10.9 | 20% / 72% | 90,027 | 406.8 | 328.7 – 531.2 | 989 Sapphire Bolts | 27.82 | Crescent Lake |
| Plaguewing | 50 | Powerful | Steel 2H Crossbow | 0.159 | 0.157 – 0.166 | 0.13 – 0.185 | 11.3 | 16% / 83% | 91,874 | 415.1 | 335.5 – 542.2 | 988 Sapphire Bolts | 15.84 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Steel 2H Crossbow | 0.067 | 0.069 – 0.077 | 0.058 – 0.126 | 5.4 | 13% / 74% | 66,622 | 301 | 242.6 – 393.8 | 994 Sapphire Bolts | 3.85 | Misty Thicket |
| Wolf | 50 | Powerful | Steel 2H Crossbow | 0.177 | 0.174 – 0.184 | 0.144 – 0.206 | 14.7 | 19% / 73% | 67,619 | 305.5 | 247 – 401.1 | 985 Sapphire Bolts | 0.58 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Steel 2H Crossbow | 0.062 | 0.064 – 0.071 | 0.053 – 0.116 | 5.6 | 12% / 75% | 107,707 | 486.6 | 392.2 – 636.6 | 994 Sapphire Bolts | 69.76 | Crescent Lake |
| Wyvern | 51 | Powerful | Steel 2H Crossbow | 0.1 | 0.099 – 0.104 | 0.081 – 0.117 | 4.6 | 12% / 77% | 78,667 | 355.4 | 286.7 – 465.1 | 995 Sapphire Bolts | 12.77 | Dragon's Pass |
| Harpy | 52 | Powerful | Steel 2H Crossbow | 0.119 | 0.117 – 0.124 | 0.097 – 0.139 | 7.9 | 12% / 81% | 97,285 | 439.6 | 354.9 – 574.6 | 992 Sapphire Bolts | 14.56 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Steel 2H Crossbow | 0.103 | 0.103 – 0.108 | 0.085 – 0.121 | 11.1 | 1% / 82% | 126,916 | 573.4 | 463.4 – 749.1 | 989 Sapphire Bolts | 81.34 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Steel 2H Crossbow | 0.102 | 0.101 – 0.107 | 0.084 – 0.12 | 6.7 | 12% / 76% | 79,642 | 359.8 | 290.4 – 470.6 | 993 Sapphire Bolts | 7.33 | Murkwoods |
| Sea Pelican | 53 | Powerful | Steel 2H Crossbow | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 3.5 | 5% / 74% | 101,198 | 457.2 | 368.8 – 597.8 | 996 Sapphire Bolts | 81.61 | Sea Cliffside |
| Culfish | 54 | Powerful | Steel 2H Crossbow | 0.149 | 0.155 – 0.171 | 0.128 – 0.306 | 12.8 | 27% / 78% | 97,058 | 438.5 | 354.3 – 572.6 | 987 Sapphire Bolts | 47.72 | Crescent Lake |
| Gas Ball | 54 | Powerful | Steel 2H Crossbow | 0.149 | 0.149 – 0.158 | 0.124 – 0.179 | 22.4 | 14% / 8% | 115,972 | 524 | 422.9 – 686.2 | 977 Sapphire Bolts | 71.98 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.316 | 0 – 0.415 | — | 36% / 78% |  |  | 209.5 – 344.9 | 0 Sapphire Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Steel 2H Crossbow | 0.148 | 0.146 – 0.155 | 0.121 – 0.172 | 9.5 | 17% / 75% | 101,620 | 459.1 | 370.8 – 600.6 | 990 Sapphire Bolts | 56.04 | Towering Divide |
| Green Dragon | 55 | Powerful | Steel 2H Crossbow | 0.098 | 0.097 – 0.102 | 0.08 – 0.114 | 4 | 1% / 85% | 124,190 | 561.1 | 452.6 – 732.1 | 996 Sapphire Bolts | 94.89 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Steel 2H Crossbow | 0.17 | 0.167 – 0.177 | 0.138 – 0.198 | 10 | 16% / 79% | 68,621 | 310.1 | 250.4 – 405.7 | 990 Sapphire Bolts | 4.14 | Murkwoods |
| SeaGullwing | 56 | Powerful | Steel 2H Crossbow | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 4.5 | 7% / 83% | 128,083 | 578.7 | 466.8 – 755.5 | 996 Sapphire Bolts | 100.52 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Steel 2H Crossbow | 0.087 | 0.09 – 0.099 | 0.075 – 0.168 | 6.7 | 18% / 76% | 101,938 | 460.6 | 371.4 – 602.3 | 993 Sapphire Bolts | 76.33 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Steel 2H Crossbow | 0.105 | 0.104 – 0.11 | 0.086 – 0.122 | 5.5 | 11% / 85% | 117,942 | 532.9 | 430 – 695.2 | 994 Sapphire Bolts | 93.81 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.169 | 0 – 0.224 | — | 23% / 78% |  |  | 442.9 – 732.8 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Steel 2H Crossbow | 0.241 | 0.236 – 0.25 | 0.196 – 0.279 | 9 | 24% / 79% | 107,521 | 485.8 | 392.3 – 635.3 | 991 Sapphire Bolts | 90.02 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Steel 2H Crossbow | 0.077 | 0.076 – 0.081 | 0.063 – 0.09 | 3.8 | 9% / 8% | 89,687 | 405.2 | 326.8 – 529.9 | 996 Sapphire Bolts | 49.42 | Desert Plains |
| Stone Elemental | 60 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.149 | 0 – 0.198 | — | 19% / 85% |  |  | 336 – 555.1 | 0 Sapphire Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.164 | 0 – 0.215 | — | 23% / 78% |  |  | 382.3 – 632.6 | 0 Sapphire Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Steel 2H Crossbow | 0.014 | 0.015 – 0.235 | 0.012 – 0.31 | 0.7 | 27% / 82% | 125,234 | 565.8 | 455 – 735.7 | 999 Sapphire Bolts | 105.13 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Steel 2H Crossbow | 0.088 | 0.091 – 0.1 | 0.076 – 0.141 | 4.3 | 16% / 79% | 132,413 | 598.3 | 481.9 – 782.6 | 996 Sapphire Bolts | 125.65 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Steel 2H Crossbow | 0.088 | 0.091 – 0.101 | 0.076 – 0.15 | 4.3 | 14% / 81% | 125,857 | 568.6 | 458 – 743.9 | 996 Sapphire Bolts | 108.73 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Steel 2H Crossbow | 0.082 | 0.085 – 0.094 | 0.071 – 0.136 | 4 | 14% / 85% | 119,287 | 539 | 434.1 – 703.2 | 996 Sapphire Bolts | 107.69 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Steel 2H Crossbow | 0.139 | 0.137 – 0.145 | 0.113 – 0.161 | 7 | 14% / 81% | 115,788 | 523.2 | 422.3 – 684.1 | 993 Sapphire Bolts | 102.43 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Steel 2H Crossbow | 0.043 | 0.042 – 0.044 | 0.035 – 0.049 | 1.2 | 7% / 83% | 114,580 | 517.7 | 417.3 – 675.8 | 999 Sapphire Bolts | 83.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Steel 2H Crossbow | 0.056 | 0.055 – 0.059 | 0.046 – 0.065 | 2.5 | 7% / 82% | 157,884 | 713.4 | 575.2 – 931.2 | 998 Sapphire Bolts | 152.65 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Steel 2H Crossbow | 0.131 | 0.135 – 0.149 | 0.112 – 0.225 | 6.1 | 21% / 82% | 130,883 | 591.4 | 476.8 – 772.1 | 994 Sapphire Bolts | 117.28 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Steel 2H Crossbow | 0.108 | 0.106 – 0.113 | 0.088 – 0.125 | 5.4 | 13% / 79% | 138,234 | 624.6 | 503.9 – 817 | 994 Sapphire Bolts | 119.22 | Towering Divide |
| Blue Dragon | 65 | Powerful | Steel 2H Crossbow | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 2.5 | 8% / 87% | 158,537 | 716.3 | 577.5 – 932.5 | 998 Sapphire Bolts | 156.58 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Steel 2H Crossbow | 0.09 | 0.089 – 0.094 | 0.073 – 0.105 | 3.9 | 1% / 87% | 162,478 | 734.1 | 592.1 – 956.6 | 996 Sapphire Bolts | 167.63 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.101 | 0 – 0.134 | — | 13% / 87% |  |  | 542.5 – 877.3 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Steel 2H Crossbow | 0.09 | 0.089 – 0.094 | 0.074 – 0.105 | 3.7 | 1% / 87% | 154,190 | 696.7 | 561.9 – 907.7 | 996 Sapphire Bolts | 148.19 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Steel 2H Crossbow | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 3.3 | 9% / 86% | 162,714 | 735.2 | 592.9 – 957.6 | 997 Sapphire Bolts | 188.01 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Steel 2H Crossbow | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 2.8 | 9% / 82% | 145,896 | 659.2 | 531.5 – 860.5 | 997 Sapphire Bolts | 170.92 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Steel 2H Crossbow | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 6.5 | 18% / 83% | 116,594 | 526.8 | 425.1 – 687.8 | 993 Sapphire Bolts | 101.33 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Steel 2H Crossbow | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 2.4 | 9% / 83% | 177,817 | 803.4 | 647.8 – 1,048.8 | 998 Sapphire Bolts | 199.19 | Desert Plains |
| Sea Drake | 70 | Powerful | Steel 2H Crossbow | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 1.1 | 6% / 81% | 161,639 | 730.3 | 588.7 – 953.9 | 999 Sapphire Bolts | 181.12 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.077 | 0 – 0.102 | — | 12% / 84% |  |  | 505.4 – 839.2 | 0 Sapphire Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Steel 2H Crossbow | 0.097 | 0.095 – 0.101 | 0.079 – 0.113 | 3.5 | 12% / 81% | 148,348 | 670.3 | 540.6 – 876.3 | 996 Sapphire Bolts | 155.85 | Glowing Depths |
| Glowsquid | 72 | Powerful | Steel 2H Crossbow | 0.162 | 0.159 – 0.168 | 0.131 – 0.188 | 5.5 | 18% / 84% | 127,802 | 577.4 | 465.9 – 753.9 | 994 Sapphire Bolts | 113.32 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Steel 2H Crossbow | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 1.9 | 8% / 83% | 160,759 | 726.4 | 585.6 – 948.4 | 998 Sapphire Bolts | 174.62 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Steel 2H Crossbow | 0.154 | 0.151 – 0.16 | 0.126 – 0.179 | 4.7 | 17% / 84% | 129,705 | 586 | 472.8 – 765.1 | 995 Sapphire Bolts | 116.47 | Glowing Depths |
| Sand Drake | 73 | Powerful | Steel 2H Crossbow | 0.073 | 0.071 – 0.076 | 0.059 – 0.085 | 2.4 | 1% / 83% | 204,825 | 925.5 | 746.2 – 1,208.2 | 998 Sapphire Bolts | 297.46 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Steel 2H Crossbow | 0.14 | 0.137 – 0.145 | 0.114 – 0.163 | 3.4 | 17% / 84% | 132,877 | 600.4 | 484.2 – 783.5 | 997 Sapphire Bolts | 121.68 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.061 | — | 1% / 86% |  |  | 459.8 – 762.6 | 0 Sapphire Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Steel 2H Crossbow | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 2.3 | 8% / 86% | 160,109 | 723.4 | 583.2 – 941.6 | 998 Sapphire Bolts | 182.07 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Steel 2H Crossbow | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.7 | 13% / 87% | 139,806 | 631.7 | 509.1 – 821.3 | 999 Sapphire Bolts | 129.68 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Steel 2H Crossbow | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 1.1 | 6% / 89% | 190,908 | 862.6 | 695.2 – 1,120.5 | 999 Sapphire Bolts | 248.46 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Steel 2H Crossbow | 0.089 | 0.088 – 0.093 | 0.072 – 0.103 | 3.3 | 1% / 88% | 195,578 | 883.7 | 712.6 – 1,151.1 | 997 Sapphire Bolts | 214.55 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Steel 2H Crossbow | 0.05 | 0.051 – 0.056 | 0.043 – 0.075 | 1.6 | 8% / 86% | 178,009 | 804.3 | 648 – 1,046.2 | 998 Sapphire Bolts | 248.34 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Steel 2H Crossbow | 0.151 | 0.148 – 0.156 | 0.122 – 0.175 | 3.9 | 18% / 86% | 238,275 | 1,076.6 | 868.3 – 1,402.9 | 996 Sapphire Bolts | 399.51 | Windy Plains |
| Baby Wurm | 79 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.047 | 0 – 0.061 | — | 1% / 85% |  |  | 785.2 – 1,305.3 | 0 Sapphire Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Steel 2H Crossbow | 0.057 | 0.059 – 0.065 | 0.049 – 0.087 | 1.9 | 9% / 86% | 161,102 | 727.9 | 586.4 – 947 | 998 Sapphire Bolts | 185.37 | Dreary Barrens |
| Nightwing | 79 | Powerful | Steel 2H Crossbow | 0.005 | 0.006 – 0.103 | 0.005 – 0.136 | 0.2 | 15% / 88% | 171,697 | 775.8 | 623.6 – 1,008.3 | 1,000 Sapphire Bolts | 210.84 | Dreary Barrens |
| Vampire | 79 | Powerful | Steel 2H Crossbow | 0.043 | 0.042 – 0.044 | 0.035 – 0.049 | 1.4 | 6% / 84% | 167,030 | 754.7 | 608.4 – 985.2 | 998 Sapphire Bolts | 215.05 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Steel 2H Crossbow | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1.1 | 7% / 87% | 206,994 | 935.2 | 753.9 – 1,216.4 | 999 Sapphire Bolts | 336.3 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Steel 2H Crossbow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1 | 7% / 89% | 203,724 | 920.5 | 741.9 – 1,194 | 999 Sapphire Bolts | 340.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Steel 2H Crossbow | 0.052 | 0.051 – 0.054 | 0.042 – 0.061 | 1 | 8% / 91% | 250,040 | 1,129.7 | 910.6 – 1,453.7 | 999 Sapphire Bolts | 430.12 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.067 | 0 – 0.088 | — | 1% / 88% |  |  | 754.8 – 1,217.5 | 0 Sapphire Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Steel 2H Crossbow | 0.049 | 0.049 – 0.054 | 0.042 – 0.064 | 1 | 7% / 87% | 58,940 | 266.3 | 214.6 – 346.3 | 999 Sapphire Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Steel 2H Crossbow | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 1.4 | 8% / 89% | 248,717 | 1,123.8 | 905.9 – 1,452.4 | 998 Sapphire Bolts | 401.4 | Windy Plains |
| Elder Vampire | 82 | Powerful | Steel 2H Crossbow | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.9 | 6% / 85% | 254,521 | 1,150 | 926.9 – 1,500.8 | 999 Sapphire Bolts | 452.27 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.05 | 0 – 0.066 | — | 9% / 86% |  |  | 661.2 – 1,096 | 0 Sapphire Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Steel 2H Crossbow | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.7 | 5% / 86% | 226,528 | 1,023.5 | 824.9 – 1,330.8 | 999 Sapphire Bolts | 413.75 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.043 | 0 – 0.055 | — | 1% / 87% |  |  | 811.1 – 1,329.4 | 0 Sapphire Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Steel 2H Crossbow | 0.034 | 0.035 – 0.037 | 0.029 – 0.042 | 0.4 | 6% / 89% | 225,285 | 1,017.9 | 820.3 – 1,323.2 | 1,000 Sapphire Bolts | 397.48 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Steel 2H Crossbow | 0.086 | 0.089 – 0.097 | 0.074 – 0.128 | 2.7 | 14% / 86% | 203,666 | 920.2 | 741.4 – 1,197.7 | 997 Sapphire Bolts | 341.17 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Steel 2H Crossbow | 0.079 | 0.077 – 0.082 | 0.064 – 0.092 | 1.7 | 1% / 87% | 267,104 | 1,206.8 | 972.9 – 1,570.3 | 998 Sapphire Bolts | 479.71 | Windy Plains |
| Black Dragon | 85 | Powerful | Steel 2H Crossbow | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.7 | 5% / 9% | 235,322 | 1,063.2 | 856.9 – 1,375.2 | 999 Sapphire Bolts | 428.49 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Steel 2H Crossbow | 0.134 | 0.131 – 0.138 | 0.108 – 0.155 | 2.6 | 2% / 89% | 281,411 | 1,271.5 | 1,025.2 – 1,641.6 | 997 Sapphire Bolts | 501.53 | Windy Plains |
| Blood Imp | 86 | Powerful | Steel 2H Crossbow | 0.024 | 0.023 – 0.024 | 0.019 – 0.027 | 0.5 | 4% / 86% | 222,621 | 1,005.9 | 810.6 – 1,307.7 | 1,000 Sapphire Bolts | 344.35 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Steel 2H Crossbow | 0.082 | 0.081 – 0.085 | 0.067 – 0.095 | 1.6 | 11% / 88% | 225,143 | 1,017.2 | 820 – 1,323.5 | 998 Sapphire Bolts | 406.81 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Steel 2H Crossbow | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.5 | 5% / 86% | 236,103 | 1,066.8 | 859.7 – 1,386.9 | 1,000 Sapphire Bolts | 435.89 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Steel 2H Crossbow | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 0.6 | 6% / 86% | 250,921 | 1,133.7 | 913.7 – 1,474 | 999 Sapphire Bolts | 455.64 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Steel 2H Crossbow | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.5 | 5% / 9% | 243,131 | 1,098.5 | 885.3 – 1,421 | 1,000 Sapphire Bolts | 447.2 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Steel 2H Crossbow | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.5 | 6% / 86% | 256,301 | 1,158 | 933.3 – 1,505.5 | 1,000 Sapphire Bolts | 474.25 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Steel 2H Crossbow | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.8 | 7% / 85% | 267,467 | 1,208.5 | 974 – 1,571.4 | 999 Sapphire Bolts | 497.09 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Steel 2H Crossbow | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.6 | 6% / 9% | 260,328 | 1,176.2 | 948 – 1,521.5 | 999 Sapphire Bolts | 478.94 | Bloodlands |
| Blood Summoner | 90 | Powerful | Steel 2H Crossbow | 0.071 | 0.069 – 0.073 | 0.058 – 0.082 | 1.1 | 11% / 88% | 249,569 | 1,127.6 | 908.9 – 1,466.6 | 999 Sapphire Bolts | 455.99 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Steel 2H Crossbow | 0.028 | 0.027 – 0.029 | 0.023 – 0.032 | 0.5 | 4% / 89% | 249,757 | 1,128.5 | 909.5 – 1,463.2 | 1,000 Sapphire Bolts | 463.8 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Steel 2H Crossbow | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 4% / 91% | 237,866 | 1,074.7 | 866.1 – 1,383.3 | 1,000 Sapphire Bolts | 437.84 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Steel 2H Crossbow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.9 | 7% / 87% | 249,766 | 1,128.5 | 909.6 – 1,467.5 | 999 Sapphire Bolts | 462.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Steel 2H Crossbow | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 0.7 | 7% / 86% | 279,006 | 1,260.6 | 1,016 – 1,639.1 | 999 Sapphire Bolts | 521.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Steel 2H Crossbow | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.5 | 9% / 89% | 222,040 | 1,003.2 | 808.5 – 1,297.8 | 1,000 Sapphire Bolts | 386.38 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Steel 2H Crossbow | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.8 | 8% / 86% | 281,375 | 1,271.3 | 1,024.6 – 1,653.1 | 999 Sapphire Bolts | 526.21 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Steel 2H Crossbow | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.7 | 5% / 9% | 338,687 | 1,530.3 | 1,233.3 – 1,979.1 | 999 Sapphire Bolts | 634.99 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.028 | 0 – 0.036 | — | 7% / 88% |  |  | 770.8 – 1,242.8 | 0 Sapphire Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.02 | 0 – 0.026 | — | 4% / 87% |  |  | 838.5 – 1,368 | 0 Sapphire Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Steel 2H Crossbow | 0.025 | 0.025 – 0.026 | 0.021 – 0.029 | 0.2 | 4% / 91% | 228,260 | 1,031.3 | 831.1 – 1,334.5 | 1,000 Sapphire Bolts | 414.5 | Storm Valley |
| Storm Elemental | 92 | Powerful | Steel 2H Crossbow | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.8 | 6% / 88% | 190,355 | 860.1 | 693.2 – 1,118.4 | 999 Sapphire Bolts | 284.38 | Storm Valley |
| Storm Fang | 92 | Powerful | Steel 2H Crossbow | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.4 | 3% / 87% | 277,466 | 1,253.7 | 1,010.3 – 1,629.8 | 1,000 Sapphire Bolts | 505.53 | Storm Valley |
| Storm Lynx | 92 | Powerful | Steel 2H Crossbow | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 0.6 | 4% / 9% | 258,001 | 1,165.7 | 939.5 – 1,507.8 | 999 Sapphire Bolts | 464.86 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Steel 2H Crossbow | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.4 | 3% / 9% | 302,518 | 1,366.8 | 1,101.5 – 1,768.3 | 1,000 Sapphire Bolts | 567.57 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Steel 2H Crossbow | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.5 | 4% / 87% | 247,051 | 1,116.2 | 899.6 – 1,451.2 | 1,000 Sapphire Bolts | 463.01 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Steel 2H Crossbow | 0.032 | 0.032 – 0.033 | 0.026 – 0.037 | 0.7 | 5% / 87% | 246,794 | 1,115.1 | 898.7 – 1,449.8 | 999 Sapphire Bolts | 444.2 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.052 | 0 – 0.068 | — | 9% / 9% |  |  | 806.1 – 1,291.7 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.071 | 0 – 0.093 | — | 11% / 88% |  |  | 765.1 – 1,238.6 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Steel 2H Crossbow | 0.039 | 0.038 – 0.041 | 0.032 – 0.046 | 0.7 | 6% / 89% | 290,170 | 1,311.1 | 1,056.7 – 1,703.5 | 999 Sapphire Bolts | 544.53 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Steel 2H Crossbow | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.3 | 4% / 87% | 224,208 | 1,013 | 816.4 – 1,316.8 | 1,000 Sapphire Bolts | 409.96 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.044 | 0 – 0.058 | — | 9% / 87% |  |  | 800.5 – 1,314.1 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.062 | 0 – 0.081 | — | 11% / 9% |  |  | 811.2 – 1,303.5 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Steel 2H Crossbow | 0 | 0 – 0.065 | 0 – 0.086 | — | 11% / 88% |  |  | 621.2 – 1,004 | 0 Sapphire Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Steel 2H Crossbow | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.3 | 5% / 87% | 286,678 | 1,295.3 | 1,043.8 – 1,683.8 | 1,000 Sapphire Bolts | 535.73 | Drowned Abyss |
| Drowned One | 95 | Powerful | Steel 2H Crossbow | 0.063 | 0.061 – 0.065 | 0.051 – 0.073 | 0.9 | 1% / 89% | 276,770 | 1,250.5 | 1,007.9 – 1,625.1 | 999 Sapphire Bolts | 513.13 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Steel 2H Crossbow | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.3 | 3% / 9% | 231,456 | 1,045.8 | 842.8 – 1,353.1 | 1,000 Sapphire Bolts | 389.38 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Steel 2H Crossbow | 0.062 | 0.061 – 0.064 | 0.05 – 0.072 | 0.7 | 9% / 89% | 241,518 | 1,091.2 | 879.5 – 1,417.4 | 999 Sapphire Bolts | 448.8 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Steel 2H Crossbow | 0.029 | 0.028 – 0.029 | 0.023 – 0.033 | 0 | 5% / 9% | 147,791 | 667.8 | 538.1 – 864.2 | 1,000 Sapphire Bolts | 254.9 | Kraken's Domain (dungeon) |

### Mốc 40

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Mithril Spear | 0.708 | 0.681 – 0.815 | 0.535 – 2.164 | 455.1 | 9% / 4% | 29 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Mithril Spear | 0.731 | 0.702 – 0.845 | 0.548 – 2.335 | 469.9 | 91% / 5% | 18 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Mithril Spear | 0.695 | 0.668 – 0.797 | 0.528 – 1.906 | 447 | 88% / 36% | 544 | 2.5 | 1.8 – 3.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Mithril Spear | 1.249 | 1.209 – 1.419 | 0.968 – 2.294 | 401.5 | 87% / 6% | 111 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Mithril Spear | 1.27 | 1.224 – 1.442 | 0.98 – 2.544 | 408.3 | 89% / 7% | 49 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Mithril Spear | 1.434 | 1.393 – 1.616 | 1.118 – 2.435 | 368.6 | 87% / 8% | 140 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Mithril Spear | 1.469 | 1.432 – 1.626 | 1.187 – 2.182 | 314.7 | 79% / 64% | 2,872 | 13 | 10.1 – 17.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Mithril Spear | 1.386 | 1.345 – 1.565 | 1.094 – 2.29 | 356.5 | 8% / 12% | 641 | 2.9 | 2.2 – 4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Mithril Spear | 1.753 | 1.706 – 1.942 | 1.415 – 2.553 | 322.1 | 84% / 1% | 360 | 1.6 | 1.2 – 2.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Mithril Spear | 1.63 | 1.579 – 1.837 | 1.293 – 2.619 | 349.4 | 83% / 18% | 978 | 4.4 | 3.4 – 6.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Mithril Spear | 2.147 | 2.112 – 2.278 | 1.794 – 2.633 | 172.5 | 79% / 16% | 1,183 | 5.3 | 4.2 – 7 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Mithril Spear | 1.751 | 1.71 – 1.926 | 1.416 – 2.424 | 281.4 | 75% / 13% | 917 | 4.1 | 3.2 – 5.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Mithril Spear | 1.286 | 1.265 – 1.398 | 1.058 – 1.811 | 236.2 | 59% / 78% | 9,465 | 42.8 | 33.4 – 56.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Mithril Spear | 1.469 | 1.446 – 1.566 | 1.223 – 1.846 | 145.3 | 54% / 82% | 17,923 | 81 | 64 – 105 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Mithril Spear | 1.951 | 1.912 – 2.115 | 1.593 – 2.619 | 250.8 | 72% / 34% | 7,786 | 35.2 | 27.4 – 46.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Mithril Spear | 2.143 | 2.109 – 2.3 | 1.782 – 2.733 | 196.8 | 69% / 32% | 12,473 | 56.4 | 44.4 – 73.7 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Mithril Spear | 2.089 | 2.052 – 2.234 | 1.74 – 2.599 | 179.1 | 7% / 21% | 3,659 | 16.5 | 13 – 21.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Mithril Spear | 1.403 | 1.383 – 1.51 | 1.168 – 1.908 | 180.4 | 53% / 24% | 7,810 | 35.3 | 27.8 – 46 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Mithril Spear | 0.876 | 0.871 – 0.923 | 0.726 – 1.035 | 37.5 | 32% / 87% | 32,190 | 145.4 | 116.8 – 189.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Mithril Spear | 2.073 | 2.046 – 2.205 | 1.723 – 2.583 | 140.3 | 62% / 43% | 22,072 | 99.7 | 79 – 129.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Mithril Spear | 0.873 | 0.865 – 0.925 | 0.727 – 1.045 | 62.4 | 28% / 87% | 35,500 | 160.4 | 129 – 208 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Mithril Spear | 0.807 | 0.799 – 0.861 | 0.67 – 1.003 | 74.1 | 28% / 87% | 43,344 | 195.8 | 156.7 – 252.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Mithril Spear | 1.777 | 1.748 – 1.913 | 1.479 – 2.374 | 190.4 | 61% / 48% | 16,883 | 76.3 | 59.9 – 99.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Mithril Spear | 2.024 | 1.993 – 2.14 | 1.68 – 2.441 | 113.1 | 56% / 54% | 36,239 | 163.7 | 129.3 – 211.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Mithril Spear | 2.124 | 2.098 – 2.247 | 1.764 – 2.562 | 113.8 | 59% / 56% | 26,499 | 119.7 | 94.6 – 154.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Mithril Spear | 0.681 | 0.676 – 0.723 | 0.568 – 0.839 | 62.5 | 23% / 88% | 47,769 | 215.8 | 173.6 – 279.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Mithril Spear | 1.179 | 1.169 – 1.249 | 0.982 – 1.405 | 60.6 | 34% / 35% | 15,751 | 71.2 | 57.2 – 92.3 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Mithril Spear | 0.605 | 0.671 – 2.066 | 0.542 – 2.694 | 31.1 | 68% / 56% | 16,796 | 75.9 | 56.7 – 97.1 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Mithril Spear | 0.918 | 0.913 – 0.973 | 0.76 – 1.094 | 43.7 | 26% / 4% | 35,731 | 161.4 | 129.6 – 211.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Mithril Spear | 1.312 | 1.297 – 1.383 | 1.088 – 1.573 | 73.3 | 39% / 4% | 23,736 | 107.2 | 85.8 – 139.8 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Mithril Spear | 1.797 | 1.775 – 1.885 | 1.488 – 2.121 | 77 | 52% / 39% | 25,750 | 116.3 | 92.9 – 151.8 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Mithril Spear | 0.275 | 0.287 – 0.319 | 0.236 – 0.654 | 11.8 | 19% / 89% | 57,651 | 260.5 | 210.1 – 337.8 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Mithril Spear | 2.07 | 2.041 – 2.167 | 1.71 – 2.446 | 83.2 | 56% / 62% | 47,334 | 213.9 | 170.2 – 278.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Mithril Spear | 0.873 | 0.868 – 0.92 | 0.723 – 1.034 | 37.4 | 24% / 43% | 36,090 | 163.1 | 130.9 – 213.8 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Mithril Spear | 0.583 | 0.578 – 0.613 | 0.482 – 0.682 | 27.8 | 18% / 89% | 55,355 | 250.1 | 201.3 – 323.6 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Mithril Spear | 1.985 | 1.961 – 2.094 | 1.644 – 2.385 | 98.2 | 55% / 62% | 32,275 | 145.8 | 115.7 – 187.9 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Mithril Spear | 0.959 | 0.95 – 1.009 | 0.794 – 1.125 | 38.5 | 27% / 42% | 23,667 | 106.9 | 85.8 – 140.2 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Mithril Spear | 1.933 | 1.906 – 2.024 | 1.597 – 2.286 | 82.9 | 52% / 63% | 37,097 | 167.6 | 133.4 – 218.1 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Mithril Spear | 0.506 | 0.502 – 0.531 | 0.417 – 0.593 | 19.7 | 15% / 9% | 108,942 | 492.2 | 398.3 – 634.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Mithril Spear | 1.32 | 1.3 – 1.376 | 1.078 – 1.531 | 20.7 | 41% / 72% | 53,988 | 243.9 | 197.2 – 319.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Mithril Spear | 1.45 | 1.433 – 1.516 | 1.195 – 1.686 | 35.2 | 37% / 69% | 57,490 | 259.8 | 208.6 – 341 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Mithril Spear | 0.942 | 0.937 – 0.997 | 0.78 – 1.123 | 43.3 | 27% / 44% | 34,948 | 157.9 | 126.8 – 206.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Mithril Spear | 1.682 | 1.665 – 1.761 | 1.401 – 1.972 | 60.1 | 44% / 66% | 58,012 | 262.1 | 210.8 – 340.3 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Mithril Spear | 0.892 | 0.942 – 1.038 | 0.773 – 2.088 | 45.9 | 52% / 65% | 61,834 | 279.4 | 217.2 – 365 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Mithril Spear | 0.444 | 0.44 – 0.465 | 0.364 – 0.52 | 16.3 | 13% / 9% | 62,421 | 282 | 228.1 – 362.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Mithril Spear | 0.148 | 0.163 – 1.481 | 0.131 – 1.937 | 5.3 | 49% / 47% | 24,676 | 111.5 | 86.2 – 143.1 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Mithril Spear | 1.878 | 1.858 – 1.964 | 1.56 – 2.192 | 63.5 | 49% / 65% | 37,353 | 168.8 | 135.7 – 219.1 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Mithril Spear | 1.084 | 1.074 – 1.135 | 0.894 – 1.267 | 36.7 | 3% / 49% | 40,202 | 181.6 | 145.8 – 238.3 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Mithril Spear | 0.39 | 0.408 – 0.453 | 0.336 – 0.908 | 17.9 | 23% / 47% | 51,703 | 233.6 | 187.2 – 305.1 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Mithril Spear | 1.51 | 1.496 – 1.587 | 1.251 – 1.773 | 46.2 | 39% / 72% | 66,915 | 302.3 | 242.8 – 395.5 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Mithril Spear | 0.361 | 0.376 – 0.416 | 0.311 – 0.808 | 12.6 | 21% / 52% | 41,126 | 185.8 | 150 – 242.6 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Mithril Spear | 0.808 | 0.801 – 0.849 | 0.669 – 0.945 | 28.9 | 22% / 49% | 39,763 | 179.7 | 144.6 – 235.1 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Mithril Spear | 0.335 | 0.35 – 0.388 | 0.288 – 0.752 | 13.1 | 2% / 54% | 68,148 | 307.9 | 248.5 – 402 |  | 0.77 | Crescent Lake |
| Wyvern | 51 | Slash | Mithril Spear | 1.056 | 1.042 – 1.101 | 0.862 – 1.229 | 20.9 | 3% / 57% | 51,245 | 231.5 | 187.2 – 303.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Mithril Spear | 1.675 | 1.659 – 1.758 | 1.389 – 1.952 | 47.9 | 44% / 69% | 68,921 | 311.4 | 250.1 – 407.1 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Mithril Spear | 1.041 | 1.032 – 1.096 | 0.863 – 1.23 | 47.8 | 27% / 7% | 91,292 | 412.5 | 331.3 – 539.2 |  | 0.21 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Mithril Spear | 0.671 | 0.666 – 0.704 | 0.552 – 0.787 | 18.8 | 19% / 56% | 51,718 | 233.7 | 189.1 – 306.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Mithril Spear | 0.234 | 0.231 – 0.245 | 0.192 – 0.275 | 7.5 | 6% / 55% | 67,002 | 302.7 | 244.4 – 395.8 |  | 8.64 | Sea Cliffside |
| Culfish | 54 | Slash | Mithril Spear | 0.192 | 0.2 – 0.222 | 0.166 – 0.421 | 7.1 | 12% / 91% | 118,232 | 534.2 | 430.9 – 686.9 |  | 5.73 | Crescent Lake |
| Gas Ball | 54 | Slash | Mithril Spear | 0.33 | 0.329 – 0.35 | 0.273 – 0.397 | 21.2 | 11% / 91% | 137,167 | 619.8 | 500.8 – 794.7 |  | 17.44 | Blackstone Basin |
| Willow Treant | 54 | Slash | Mithril Spear | 0 | 0 – 0.531 | 0 – 0.706 | — | 2% / 91% |  |  | 255.1 – 403.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Mithril Spear | 0.692 | 0.684 – 0.723 | 0.569 – 0.809 | 18.9 | 19% / 55% | 65,128 | 294.3 | 238.2 – 386 |  | 0.02 | Towering Divide |
| Green Dragon | 55 | Slash | Mithril Spear | 1.031 | 1.017 – 1.075 | 0.843 – 1.198 | 17.9 | 27% / 76% | 95,451 | 431.3 | 349 – 565.9 |  | 6.44 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Mithril Spear | 0.397 | 0.392 – 0.414 | 0.325 – 0.463 | 10 | 12% / 91% | 81,590 | 368.6 | 297.8 – 473.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Mithril Spear | 1.118 | 1.107 – 1.173 | 0.921 – 1.306 | 29.9 | 29% / 72% | 95,031 | 429.4 | 345.4 – 562.3 |  | 8.55 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Mithril Spear | 0.363 | 0.378 – 0.42 | 0.312 – 0.85 | 11.9 | 23% / 6% | 70,870 | 320.2 | 258.3 – 418.2 |  | 5.4 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Mithril Spear | 1.076 | 1.063 – 1.122 | 0.884 – 1.256 | 24.3 | 29% / 75% | 90,374 | 408.3 | 329.1 – 534.3 |  | 9.7 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Mithril Spear | 0.003 | 0.003 – 0.879 | 0.002 – 1.157 | 0.1 | 3% / 64% | 93,164 | 420.9 | 337.4 – 545.2 |  | 15.87 | Blackstone Basin |
| Silt Mass | 58 | Slash | Mithril Spear | 0.326 | 0.322 – 0.34 | 0.265 – 0.379 | 5.2 | 11% / 91% | 127,942 | 578.1 | 466.4 – 743.3 |  | 47.24 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Mithril Spear | 0.825 | 0.814 – 0.862 | 0.678 – 0.963 | 17.4 | 24% / 65% | 64,272 | 290.4 | 235 – 381.1 |  | 0.02 | Desert Plains |
| Stone Elemental | 60 | Slash | Mithril Spear | 0.102 | 0.113 – 1.391 | 0.09 – 1.82 | 2.4 | 44% / 76% | 76,225 | 344.4 | 271.3 – 444.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Mithril Spear | 0.078 | 0.086 – 0.786 | 0.069 – 1.035 | 2 | 27% / 6% | 75,974 | 343.3 | 276.2 – 445.9 |  | 4.49 | Mausoleum |
| Spiky Slug | 61 | Slash | Mithril Spear | 0.043 | 0.048 – 0.355 | 0.038 – 0.472 | 0.9 | 14% / 92% | 143,631 | 649 | 521.9 – 827.3 |  | 52.29 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Mithril Spear | 0.396 | 0.41 – 0.452 | 0.341 – 0.742 | 8.3 | 2% / 64% | 96,753 | 437.2 | 352.8 – 571.4 |  | 32.27 | Mausoleum |
| Phantasm Orb | 62 | Slash | Mithril Spear | 0.196 | 0.203 – 0.225 | 0.169 – 0.352 | 4.1 | 11% / 92% | 146,070 | 660 | 531.6 – 848.8 |  | 57.96 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Mithril Spear | 0.697 | 0.726 – 0.796 | 0.6 – 1.353 | 14.7 | 34% / 76% | 93,938 | 424.4 | 342.7 – 554.4 |  | 24.06 | Mausoleum |
| Sea Pegasus | 62 | Slash | Mithril Spear | 0.322 | 0.317 – 0.336 | 0.262 – 0.374 | 6.9 | 1% / 92% | 134,044 | 605.6 | 488.8 – 778.5 |  | 57.39 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Mithril Spear | 0.309 | 0.303 – 0.322 | 0.251 – 0.358 | 3.6 | 11% / 72% | 88,337 | 399.1 | 321.9 – 521.9 |  | 6.12 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Mithril Spear | 0.389 | 0.383 – 0.406 | 0.316 – 0.452 | 7.3 | 11% / 68% | 118,173 | 533.9 | 431 – 698.1 |  | 42.1 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Mithril Spear | 0.165 | 0.171 – 0.19 | 0.142 – 0.3 | 3.3 | 9% / 92% | 151,465 | 684.4 | 551 – 880.2 |  | 67.32 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Mithril Spear | 0.514 | 0.507 – 0.536 | 0.419 – 0.599 | 11 | 15% / 62% | 97,974 | 442.7 | 357.7 – 579.6 |  | 22.25 | Towering Divide |
| Blue Dragon | 65 | Slash | Mithril Spear | 0.755 | 0.744 – 0.788 | 0.616 – 0.876 | 11.4 | 21% / 8% | 128,470 | 580.5 | 469.1 – 760.3 |  | 47.15 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Mithril Spear | 0.944 | 0.931 – 0.985 | 0.773 – 1.101 | 17.3 | 26% / 8% | 131,210 | 592.8 | 479.6 – 778.1 |  | 54.27 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Mithril Spear | 0 | 0 – 1.01 | 0 – 1.331 | — | 33% / 81% |  |  | 440.2 – 725.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Mithril Spear | 0.955 | 0.94 – 0.995 | 0.78 – 1.109 | 16.6 | 26% / 8% | 125,294 | 566.1 | 457.9 – 743.3 |  | 42.51 | Desert Plains |
| Young Black Dragon | 66 | Slash | Mithril Spear | 0.835 | 0.824 – 0.87 | 0.684 – 0.974 | 14.7 | 23% / 78% | 130,017 | 587.5 | 475 – 771.2 |  | 68.64 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Mithril Spear | 0.344 | 0.339 – 0.359 | 0.28 – 0.4 | 5.6 | 1% / 68% | 110,161 | 497.7 | 401.6 – 651.1 |  | 62.45 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Mithril Spear | 0.229 | 0.225 – 0.238 | 0.186 – 0.266 | 3.7 | 8% / 92% | 132,419 | 598.3 | 482.5 – 769.5 |  | 52.84 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Mithril Spear | 0.334 | 0.329 – 0.348 | 0.271 – 0.388 | 5 | 1% / 7% | 135,957 | 614.3 | 495.6 – 803.7 |  | 71.04 | Desert Plains |
| Sea Drake | 70 | Slash | Mithril Spear | 0.214 | 0.21 – 0.222 | 0.174 – 0.248 | 2.3 | 7% / 67% | 120,632 | 545 | 439.4 – 712 |  | 63.22 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Mithril Spear | 0 | 0 – 0.806 | 0 – 1.066 | — | 29% / 72% |  |  | 392 – 647.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Mithril Spear | 0.517 | 0.509 – 0.539 | 0.421 – 0.599 | 8 | 16% / 69% | 114,093 | 515.5 | 416.2 – 673.9 |  | 52.37 | Glowing Depths |
| Glowsquid | 72 | Slash | Mithril Spear | 0.213 | 0.209 – 0.222 | 0.173 – 0.247 | 3.1 | 7% / 92% | 144,306 | 652 | 525.8 – 838.6 |  | 60.86 | Glowing Depths |
| Glowing Eel | 73 | Slash | Mithril Spear | 0.667 | 0.655 – 0.693 | 0.543 – 0.773 | 9.2 | 21% / 7% | 122,983 | 555.7 | 448.7 – 726.7 |  | 61 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Mithril Spear | 0.203 | 0.199 – 0.211 | 0.165 – 0.236 | 2.7 | 7% / 92% | 145,884 | 659.1 | 531.5 – 847.9 |  | 63.33 | Glowing Depths |
| Sand Drake | 73 | Slash | Mithril Spear | 0.389 | 0.383 – 0.405 | 0.317 – 0.452 | 5.5 | 12% / 73% | 163,192 | 737.3 | 594.9 – 964.5 |  | 119.96 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Mithril Spear | 0.186 | 0.182 – 0.193 | 0.151 – 0.216 | 1.9 | 7% / 92% | 148,918 | 672.9 | 542.4 – 865.6 |  | 68.77 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Mithril Spear | 0 | 0 – 0.541 | 0 – 0.709 | — | 26% / 76% |  |  | 372.9 – 619.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Mithril Spear | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 2.2 | 6% / 93% | 176,360 | 796.8 | 642.5 – 1,025.1 |  | 126.1 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Mithril Spear | 0.105 | 0.103 – 0.109 | 0.086 – 0.122 | 0.4 | 5% / 93% | 152,093 | 687.2 | 553.8 – 882.4 |  | 72.64 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Mithril Spear | 0.533 | 0.523 – 0.553 | 0.434 – 0.619 | 5.3 | 16% / 83% | 160,868 | 726.8 | 586.4 – 949 |  | 101.18 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Mithril Spear | 0.722 | 0.711 – 0.752 | 0.589 – 0.838 | 11.6 | 2% / 82% | 164,009 | 741 | 598.9 – 967.9 |  | 81.1 | Windy Plains |
| Sand Sentinel | 77 | Slash | Mithril Spear | 0.108 | 0.111 – 0.122 | 0.093 – 0.173 | 1.5 | 6% / 93% | 195,142 | 881.7 | 710.3 – 1,134.4 |  | 170.81 | Sea of Sand |
| Wind Elemental | 78 | Slash | Mithril Spear | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.1 | 4% / 93% | 262,218 | 1,184.8 | 955 – 1,524.4 |  | 283.62 | Windy Plains |
| Baby Wurm | 79 | Slash | Mithril Spear | 0 | 0 – 0.53 | 0 – 0.695 | — | 24% / 75% |  |  | 635.6 – 1,055.4 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Mithril Spear | 0.127 | 0.131 – 0.144 | 0.109 – 0.204 | 1.8 | 7% / 93% | 177,422 | 801.6 | 645.8 – 1,031.3 |  | 128.55 | Dreary Barrens |
| Nightwing | 79 | Slash | Mithril Spear | 0.308 | 0.341 – 1.011 | 0.274 – 1.337 | 4.5 | 35% / 82% | 145,153 | 655.8 | 528.3 – 854.2 |  | 86.99 | Dreary Barrens |
| Vampire | 79 | Slash | Mithril Spear | 0.299 | 0.294 – 0.311 | 0.243 – 0.347 | 4.4 | 9% / 73% | 132,916 | 600.5 | 484.4 – 785.6 |  | 86.13 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Mithril Spear | 0.134 | 0.131 – 0.139 | 0.109 – 0.155 | 1.1 | 5% / 93% | 225,434 | 1,018.6 | 821 – 1,309.8 |  | 233.67 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Mithril Spear | 0.568 | 0.557 – 0.588 | 0.462 – 0.659 | 4.9 | 18% / 84% | 174,174 | 787 | 634.9 – 1,027.4 |  | 159.41 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Mithril Spear | 0.29 | 0.284 – 0.301 | 0.236 – 0.337 | 2.5 | 1% / 88% | 221,546 | 1,001 | 807.1 – 1,303.1 |  | 217.61 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Mithril Spear | 0.166 | 0.184 – 0.989 | 0.148 – 1.308 | 2.3 | 35% / 82% | 182,699 | 825.5 | 664.3 – 1,074.6 |  | 119.87 | Dreary Barrens |
| Moongazer | 81 | Slash | Mithril Spear | 0.108 | 0.111 – 0.12 | 0.093 – 0.149 | 0.9 | 5% / 93% | 108,720 | 491.2 | 395.8 – 631.4 |  | 5.57 | Moonscarred Crater |
| Zephyr | 81 | Slash | Mithril Spear | 0.324 | 0.319 – 0.338 | 0.263 – 0.376 | 3.3 | 1% / 84% | 213,262 | 963.6 | 777.1 – 1,257.5 |  | 182.71 | Windy Plains |
| Elder Vampire | 82 | Slash | Mithril Spear | 0.272 | 0.266 – 0.281 | 0.221 – 0.315 | 2.9 | 9% / 74% | 204,744 | 925.1 | 746 – 1,208.9 |  | 216.15 | Dreary Barrens |
| Scar Golem | 82 | Slash | Mithril Spear | 0 | 0 – 0.556 | 0 – 0.731 | — | 23% / 76% |  |  | 539.6 – 894.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Mithril Spear | 0.39 | 0.382 – 0.403 | 0.317 – 0.452 | 3.6 | 14% / 76% | 185,503 | 838.1 | 676 – 1,095.8 |  | 209.62 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Mithril Spear | 0 | 0 – 0.223 | 0 – 0.284 | — | 12% / 78% |  |  | 674.9 – 1,122 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Mithril Spear | 0.08 | 0.08 – 0.086 | 0.069 – 0.099 | 0.4 | 4% / 93% | 241,263 | 1,090.1 | 878.5 – 1,395.9 |  | 280.57 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Mithril Spear | 0.105 | 0.108 – 0.119 | 0.09 – 0.164 | 1.4 | 6% / 93% | 223,506 | 1,009.9 | 813.6 – 1,299.3 |  | 240.56 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Mithril Spear | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 0.8 | 3% / 93% | 289,583 | 1,308.4 | 1,054.5 – 1,680.5 |  | 351 | Windy Plains |
| Black Dragon | 85 | Slash | Mithril Spear | 0.397 | 0.39 – 0.412 | 0.323 – 0.461 | 3.5 | 13% / 85% | 203,344 | 918.8 | 741 – 1,196.9 |  | 225.72 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Mithril Spear | 0.358 | 0.351 – 0.371 | 0.291 – 0.415 | 3 | 12% / 85% | 243,972 | 1,102.3 | 888.9 – 1,438.7 |  | 256.13 | Windy Plains |
| Blood Imp | 86 | Slash | Mithril Spear | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 1.5 | 6% / 78% | 184,894 | 835.4 | 673.4 – 1,090.9 |  | 152.3 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Mithril Spear | 0.102 | 0.1 – 0.106 | 0.083 – 0.119 | 0.8 | 4% / 93% | 243,519 | 1,100.3 | 886.8 – 1,412 |  | 300.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Mithril Spear | 0.331 | 0.324 – 0.343 | 0.269 – 0.384 | 2.6 | 13% / 78% | 195,871 | 885 | 713.6 – 1,156.3 |  | 231.11 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Mithril Spear | 0.176 | 0.173 – 0.183 | 0.143 – 0.204 | 1.3 | 7% / 77% | 207,367 | 936.9 | 755.2 – 1,223.6 |  | 232.82 | Bloodlands |
| Emerald Dragon | 88 | Slash | Mithril Spear | 0.348 | 0.341 – 0.361 | 0.283 – 0.404 | 2.6 | 12% / 86% | 211,566 | 955.9 | 770.8 – 1,244.5 |  | 242.65 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Mithril Spear | 0.165 | 0.161 – 0.171 | 0.134 – 0.191 | 1.1 | 7% / 77% | 212,811 | 961.5 | 775 – 1,255.8 |  | 255.77 | Bloodlands |
| Drowned Crewman | 89 | Slash | Mithril Spear | 0.212 | 0.208 – 0.22 | 0.172 – 0.246 | 1.7 | 8% / 75% | 217,944 | 984.7 | 793.8 – 1,285.8 |  | 268.06 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Mithril Spear | 0.422 | 0.414 – 0.437 | 0.343 – 0.49 | 2.8 | 15% / 86% | 227,425 | 1,027.6 | 828.6 – 1,338 |  | 260.8 | Bloodlands |
| Blood Summoner | 90 | Slash | Mithril Spear | 0.088 | 0.086 – 0.091 | 0.071 – 0.102 | 0.6 | 4% / 93% | 268,364 | 1,212.5 | 977.2 – 1,554.2 |  | 340.23 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Mithril Spear | 0.502 | 0.492 – 0.52 | 0.408 – 0.582 | 4 | 18% / 84% | 215,156 | 972.1 | 784.1 – 1,269.1 |  | 260.73 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Mithril Spear | 0.279 | 0.272 – 0.288 | 0.226 – 0.323 | 0.5 | 11% / 88% | 209,918 | 948.5 | 764.4 – 1,233.1 |  | 241.33 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Mithril Spear | 0.12 | 0.117 – 0.124 | 0.097 – 0.139 | 0.9 | 5% / 93% | 269,845 | 1,219.2 | 982.7 – 1,565.8 |  | 356.43 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Mithril Spear | 0.197 | 0.193 – 0.204 | 0.16 – 0.228 | 1.5 | 8% / 76% | 228,798 | 1,033.8 | 833.3 – 1,350 |  | 293.82 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Mithril Spear | 0.152 | 0.149 – 0.157 | 0.123 – 0.176 | 0.5 | 7% / 93% | 235,953 | 1,066.1 | 859.2 – 1,362.7 |  | 267.07 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Mithril Spear | 0.249 | 0.244 – 0.258 | 0.202 – 0.289 | 1.8 | 1% / 77% | 235,745 | 1,065.2 | 858.7 – 1,390.9 |  | 305.22 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Mithril Spear | 0.416 | 0.408 – 0.432 | 0.338 – 0.483 | 3.6 | 14% / 86% | 297,193 | 1,342.8 | 1,083 – 1,749.4 |  | 399.18 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Mithril Spear | 0 | 0 – 0.331 | 0 – 0.435 | — | 17% / 82% |  |  | 661.2 – 1,099.4 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Mithril Spear | 0 | 0 – 0.246 | 0 – 0.323 | — | 11% / 79% |  |  | 706.9 – 1,174.5 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Mithril Spear | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 0.9 | 11% / 87% | 200,572 | 906.2 | 730.4 – 1,178.5 |  | 223.39 | Storm Valley |
| Storm Elemental | 92 | Slash | Mithril Spear | 0.097 | 0.095 – 0.101 | 0.079 – 0.113 | 0.8 | 4% / 93% | 203,654 | 920.2 | 741.6 – 1,178.7 |  | 190.03 | Storm Valley |
| Storm Fang | 92 | Slash | Mithril Spear | 0.152 | 0.149 – 0.158 | 0.123 – 0.176 | 1.3 | 6% / 79% | 234,415 | 1,059.2 | 853.8 – 1,383.2 |  | 265.74 | Storm Valley |
| Storm Lynx | 92 | Slash | Mithril Spear | 0.344 | 0.337 – 0.356 | 0.279 – 0.399 | 3.2 | 11% / 86% | 225,998 | 1,021.1 | 823.4 – 1,329.9 |  | 245.97 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Mithril Spear | 0.41 | 0.401 – 0.424 | 0.333 – 0.475 | 3.4 | 14% / 86% | 264,628 | 1,195.7 | 964.2 – 1,557.5 |  | 356.64 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Mithril Spear | 0.293 | 0.287 – 0.304 | 0.238 – 0.34 | 2.5 | 11% / 8% | 208,909 | 943.9 | 761.1 – 1,233.2 |  | 289.02 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Mithril Spear | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 1.4 | 6% / 78% | 206,851 | 934.6 | 753.4 – 1,220.5 |  | 226.96 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Mithril Spear | 0 | 0 – 0.559 | 0 – 0.735 | — | 22% / 85% |  |  | 702.1 – 1,159.6 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Mithril Spear | 0 | 0 – 0.18 | 0 – 0.238 | — | 9% / 93% |  |  | 823.3 – 1,311.5 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Mithril Spear | 0.092 | 0.09 – 0.096 | 0.075 – 0.107 | 0.8 | 4% / 93% | 309,695 | 1,399.3 | 1,127.8 – 1,791.6 |  | 435.32 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Mithril Spear | 0.272 | 0.266 – 0.281 | 0.221 – 0.315 | 1.4 | 11% / 79% | 189,598 | 856.6 | 690.5 – 1,118.8 |  | 217.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Mithril Spear | 0 | 0 – 0.492 | 0 – 0.644 | — | 22% / 78% |  |  | 668.7 – 1,109.4 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Mithril Spear | 0 | 0 – 0.648 | 0 – 0.851 | — | 26% / 85% |  |  | 708.5 – 1,170.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Mithril Spear | 0 | 0 – 0.168 | 0 – 0.221 | — | 9% / 93% |  |  | 667.1 – 1,062.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Mithril Spear | 0.146 | 0.143 – 0.151 | 0.119 – 0.17 | 0.8 | 6% / 79% | 241,610 | 1,091.7 | 879.8 – 1,426 |  | 313.62 | Drowned Abyss |
| Drowned One | 95 | Slash | Mithril Spear | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 0.5 | 4% / 93% | 295,638 | 1,335.8 | 1,076.5 – 1,709.8 |  | 394.68 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Mithril Spear | 0.377 | 0.369 – 0.391 | 0.306 – 0.438 | 2.3 | 14% / 86% | 203,244 | 918.3 | 740.4 – 1,195.3 |  | 191.31 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Mithril Spear | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 0.4 | 4% / 93% | 257,647 | 1,164.1 | 938.1 – 1,489.7 |  | 345.3 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Mithril Spear | 0.067 | 0.066 – 0.069 | 0.054 – 0.078 | 0.1 | 3% / 94% | 155,922 | 704.5 | 567.7 – 899.3 |  | 174.56 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Mithril Mallet | 0.948 | 0.909 – 1.075 | 0.723 – 3.281 | 426.6 | 91% / 4% | 31 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Mithril Mallet | 0.961 | 0.921 – 1.094 | 0.732 – 3.536 | 432.5 | 91% / 5% | 20 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Mithril Mallet | 0.933 | 0.897 – 1.061 | 0.714 – 2.897 | 419.8 | 89% / 36% | 572 | 2.6 | 1.9 – 3.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Mithril Mallet | 1.729 | 1.677 – 1.951 | 1.342 – 3.412 | 389.1 | 89% / 6% | 114 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Mithril Mallet | 1.739 | 1.685 – 1.964 | 1.35 – 3.729 | 391.4 | 9% / 7% | 50 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Mithril Mallet | 1.973 | 1.913 – 2.21 | 1.558 – 3.511 | 355.1 | 86% / 8% | 144 | 0.7 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Mithril Mallet | 2.09 | 2.039 – 2.339 | 1.69 – 3.322 | 313.6 | 85% / 64% | 2,877 | 13 | 10.1 – 17.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Mithril Mallet | 1.964 | 1.904 – 2.21 | 1.552 – 3.426 | 353.6 | 84% / 12% | 644 | 2.9 | 2.2 – 4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Mithril Mallet | 2.368 | 2.315 – 2.648 | 1.918 – 3.586 | 304.4 | 81% / 1% | 369 | 1.7 | 1.3 – 2.3 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Mithril Mallet | 2.219 | 2.152 – 2.487 | 1.786 – 3.825 | 332.9 | 83% / 18% | 1,003 | 4.5 | 3.5 – 6.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Mithril Mallet | 2.844 | 2.795 – 3.023 | 2.377 – 3.548 | 160 | 74% / 16% | 1,202 | 5.4 | 4.3 – 7.1 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Mithril Mallet | 2.409 | 2.354 – 2.648 | 1.954 – 3.527 | 271 | 77% / 13% | 930 | 4.2 | 3.3 – 5.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Mithril Mallet | 2.167 | 2.115 – 2.385 | 1.754 – 3.126 | 278.6 | 75% / 78% | 8,926 | 40.3 | 31.3 – 53.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Mithril Mallet | 2.159 | 2.132 – 2.309 | 1.799 – 2.787 | 149.4 | 57% / 82% | 17,834 | 80.6 | 63.6 – 104.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Mithril Mallet | 2.741 | 2.691 – 2.979 | 2.241 – 3.895 | 246.7 | 75% / 34% | 7,831 | 35.4 | 27.6 – 46.6 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Mithril Mallet | 2.944 | 2.894 – 3.166 | 2.449 – 3.857 | 189.2 | 69% / 32% | 12,593 | 56.9 | 44.7 – 74.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Mithril Mallet | 3.183 | 3.131 – 3.425 | 2.649 – 4.145 | 191 | 8% / 21% | 3,605 | 16.3 | 12.8 – 21.3 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Mithril Mallet | 2.437 | 2.402 – 2.639 | 2.009 – 3.436 | 219.3 | 7% / 24% | 7,431 | 33.6 | 26.5 – 44 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Mithril Mallet | 1.341 | 1.333 – 1.413 | 1.111 – 1.587 | 40.2 | 34% / 87% | 32,098 | 145 | 116.4 – 188.4 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Mithril Mallet | 2.586 | 2.562 – 2.755 | 2.156 – 3.279 | 122.5 | 55% / 43% | 22,539 | 101.8 | 80.5 – 131.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Mithril Mallet | 2.203 | 2.183 – 2.335 | 1.831 – 2.718 | 110.2 | 54% / 87% | 33,652 | 152.1 | 120.1 – 193.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Mithril Mallet | 2.09 | 2.065 – 2.228 | 1.737 – 2.637 | 134.3 | 54% / 87% | 40,465 | 182.8 | 144.7 – 234.8 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Mithril Mallet | 2.177 | 2.15 – 2.35 | 1.816 – 3.023 | 163.3 | 54% / 48% | 17,462 | 78.9 | 61.7 – 102.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Mithril Mallet | 3.045 | 3.01 – 3.226 | 2.537 – 3.721 | 119.2 | 62% / 54% | 35,987 | 162.6 | 128.5 – 210.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Mithril Mallet | 2.923 | 2.89 – 3.088 | 2.428 – 3.566 | 109.6 | 58% / 56% | 26,627 | 120.3 | 95 – 155.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Mithril Mallet | 1.736 | 1.734 – 1.853 | 1.443 – 2.218 | 111.6 | 45% / 88% | 45,216 | 204.3 | 161.3 – 260.1 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Mithril Mallet | 2.715 | 2.682 – 2.863 | 2.248 – 3.269 | 97.7 | 57% / 35% | 15,116 | 68.3 | 54.2 – 88 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Mithril Mallet | 1.204 | 1.327 – 3.033 | 1.079 – 3.999 | 43.3 | 72% / 56% | 16,579 | 74.9 | 56 – 95.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Mithril Mallet | 2.238 | 2.214 – 2.365 | 1.856 – 2.725 | 74.6 | 47% / 4% | 34,553 | 156.1 | 124.8 – 203.6 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Mithril Mallet | 2.712 | 2.666 – 2.849 | 2.248 – 3.235 | 106.1 | 57% / 4% | 22,879 | 103.4 | 81.6 – 133.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Mithril Mallet | 4.031 | 3.958 – 4.206 | 3.329 – 4.719 | 120.9 | 87% / 39% | 24,499 | 110.7 | 87.5 – 143.4 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Mithril Mallet | 0.716 | 0.749 – 0.831 | 0.618 – 1.837 | 21.5 | 37% / 89% | 57,076 | 257.9 | 205.8 – 334.4 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Mithril Mallet | 2.508 | 2.482 – 2.644 | 2.08 – 3.007 | 70.5 | 48% / 62% | 48,000 | 216.9 | 173.8 – 282.3 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Mithril Mallet | 1.331 | 1.319 – 1.401 | 1.102 – 1.562 | 39.9 | 26% / 43% | 35,995 | 162.6 | 130.6 – 213 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Mithril Mallet | 1.626 | 1.611 – 1.708 | 1.352 – 1.918 | 54.2 | 36% / 89% | 53,819 | 243.2 | 195.4 – 314.2 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Mithril Mallet | 2.353 | 2.328 – 2.49 | 1.951 – 2.879 | 81.5 | 47% / 62% | 32,886 | 148.6 | 118.3 – 193.5 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Mithril Mallet | 2.335 | 2.31 – 2.466 | 1.938 – 2.77 | 65.7 | 48% / 42% | 22,985 | 103.8 | 83.5 – 134.9 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Mithril Mallet | 2.304 | 2.28 – 2.43 | 1.909 – 2.746 | 69.1 | 44% / 63% | 37,665 | 170.2 | 136.5 – 221.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Mithril Mallet | 0.771 | 0.765 – 0.809 | 0.638 – 0.902 | 21 | 16% / 9% | 108,794 | 491.6 | 397.3 – 634.3 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Mithril Mallet | 1.49 | 1.468 – 1.554 | 1.218 – 1.73 | 16.4 | 33% / 72% | 54,232 | 245 | 198.2 – 321.8 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Mithril Mallet | 2.369 | 2.344 – 2.479 | 1.954 – 2.758 | 40.2 | 43% / 69% | 57,184 | 258.4 | 207.4 – 338.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Mithril Mallet | 1.4 | 1.394 – 1.486 | 1.16 – 1.673 | 45 | 28% / 44% | 34,883 | 157.6 | 126.6 – 206.2 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Mithril Mallet | 2.731 | 2.693 – 2.867 | 2.264 – 3.21 | 68.3 | 51% / 66% | 57,495 | 259.8 | 208.5 – 337.9 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Mithril Mallet | 0.977 | 1.032 – 1.147 | 0.85 – 2.484 | 35.2 | 43% / 65% | 62,542 | 282.6 | 220.9 – 369.3 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Mithril Mallet | 1.274 | 1.264 – 1.341 | 1.054 – 1.506 | 32.8 | 28% / 9% | 61,356 | 277.2 | 222.8 – 358.3 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Mithril Mallet | 0.488 | 0.543 – 2.687 | 0.436 – 3.476 | 12.2 | 64% / 47% | 24,501 | 110.7 | 85.1 – 142.2 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Mithril Mallet | 2.517 | 2.494 – 2.651 | 2.097 – 2.969 | 59.6 | 48% / 65% | 37,512 | 169.5 | 136.3 – 220.1 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Mithril Mallet | 2.34 | 2.317 – 2.454 | 1.946 – 2.755 | 55.4 | 48% / 49% | 39,404 | 178 | 143.1 – 231.8 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Mithril Mallet | 0.541 | 0.566 – 0.629 | 0.466 – 1.356 | 17.4 | 25% / 47% | 51,730 | 233.7 | 187.3 – 305 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Mithril Mallet | 1.731 | 1.717 – 1.821 | 1.433 – 2.029 | 37.1 | 32% / 72% | 67,570 | 305.3 | 245.1 – 400.4 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Mithril Mallet | 0.862 | 0.898 – 0.998 | 0.745 – 2.062 | 21 | 38% / 52% | 40,768 | 184.2 | 147.4 – 240.6 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Mithril Mallet | 1.196 | 1.19 – 1.262 | 0.991 – 1.422 | 29.9 | 24% / 49% | 39,720 | 179.5 | 144.3 – 235 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Mithril Mallet | 0.795 | 0.834 – 0.925 | 0.687 – 1.915 | 21.7 | 36% / 54% | 67,539 | 305.2 | 244.3 – 398.7 |  | 0.76 | Crescent Lake |
| Wyvern | 51 | Crush | Mithril Mallet | 0.997 | 0.984 – 1.043 | 0.818 – 1.165 | 13.8 | 2% / 57% | 51,623 | 233.2 | 188.6 – 306 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Mithril Mallet | 2.286 | 2.264 – 2.403 | 1.893 – 2.676 | 45.7 | 42% / 69% | 69,080 | 312.1 | 250.7 – 408.3 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Mithril Mallet | 1.111 | 1.107 – 1.177 | 0.921 – 1.333 | 35.7 | 21% / 7% | 92,477 | 417.8 | 335.6 – 548.3 |  | 0.21 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Mithril Mallet | 1.768 | 1.752 – 1.853 | 1.457 – 2.059 | 34.6 | 35% / 56% | 50,867 | 229.8 | 184.6 – 301.8 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Mithril Mallet | 0.556 | 0.553 – 0.584 | 0.459 – 0.654 | 12.5 | 11% / 55% | 66,658 | 301.2 | 243.4 – 394.8 |  | 8.6 | Sea Cliffside |
| Culfish | 54 | Crush | Mithril Mallet | 0.518 | 0.541 – 0.6 | 0.446 – 1.209 | 13.3 | 25% / 91% | 117,473 | 530.8 | 427.9 – 681.5 |  | 5.69 | Crescent Lake |
| Gas Ball | 54 | Crush | Mithril Mallet | 0.509 | 0.507 – 0.54 | 0.422 – 0.612 | 22.9 | 11% / 91% | 136,923 | 618.6 | 499.1 – 793 |  | 17.41 | Blackstone Basin |
| Willow Treant | 54 | Crush | Mithril Mallet | 0.043 | 0.047 – 1.445 | 0.038 – 1.902 | 0.8 | 38% / 91% | 73,861 | 333.7 | 265.1 – 424 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Mithril Mallet | 1.028 | 1.02 – 1.079 | 0.846 – 1.204 | 19.7 | 2% / 55% | 65,077 | 294 | 237.9 – 385.5 |  | 0.02 | Towering Divide |
| Green Dragon | 55 | Crush | Mithril Mallet | 1.691 | 1.667 – 1.763 | 1.385 – 1.969 | 20.6 | 31% / 76% | 95,189 | 430.1 | 347.7 – 563.7 |  | 6.42 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Mithril Mallet | 0.603 | 0.595 – 0.631 | 0.494 – 0.707 | 10.6 | 13% / 91% | 81,537 | 368.4 | 297.7 – 473.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Mithril Mallet | 1.46 | 1.448 – 1.535 | 1.209 – 1.715 | 27.4 | 28% / 72% | 95,286 | 430.5 | 346.5 – 562.9 |  | 8.57 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Mithril Mallet | 0.754 | 0.787 – 0.875 | 0.65 – 1.904 | 17.4 | 36% / 6% | 70,471 | 318.4 | 255.1 – 415.3 |  | 5.37 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Mithril Mallet | 1.779 | 1.758 – 1.855 | 1.462 – 2.075 | 28.1 | 33% / 75% | 90,013 | 406.7 | 327.3 – 532 |  | 9.66 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Mithril Mallet | 0.079 | 0.087 – 1.922 | 0.07 – 2.503 | 1.4 | 46% / 64% | 93,042 | 420.4 | 330.4 – 541.7 |  | 15.85 | Blackstone Basin |
| Silt Mass | 58 | Crush | Mithril Mallet | 0.966 | 0.952 – 1.007 | 0.787 – 1.123 | 10.9 | 22% / 91% | 127,204 | 574.7 | 464.4 – 737.6 |  | 46.97 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Mithril Mallet | 0.779 | 0.769 – 0.814 | 0.638 – 0.909 | 11.5 | 16% / 65% | 64,666 | 292.2 | 236.1 – 382.7 |  | 0.02 | Desert Plains |
| Stone Elemental | 60 | Crush | Mithril Mallet | 0.34 | 0.376 – 2.26 | 0.302 – 2.961 | 5.6 | 51% / 76% | 75,977 | 343.3 | 269.2 – 442.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Mithril Mallet | 0.215 | 0.238 – 1.189 | 0.191 – 1.565 | 3.9 | 29% / 6% | 75,828 | 342.6 | 275.8 – 445.3 |  | 4.48 | Mausoleum |
| Spiky Slug | 61 | Crush | Mithril Mallet | 0.212 | 0.235 – 1.007 | 0.189 – 1.332 | 3 | 27% / 92% | 143,316 | 647.5 | 521.2 – 824.9 |  | 52.17 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Mithril Mallet | 0.836 | 0.87 – 0.963 | 0.719 – 1.666 | 12.3 | 32% / 64% | 96,356 | 435.4 | 351.8 – 568.5 |  | 32.14 | Mausoleum |
| Phantasm Orb | 62 | Crush | Mithril Mallet | 0.28 | 0.29 – 0.322 | 0.242 – 0.539 | 4.1 | 11% / 92% | 146,070 | 660 | 531.6 – 848.8 |  | 57.96 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Mithril Mallet | 0.741 | 0.77 – 0.853 | 0.637 – 1.546 | 10.9 | 27% / 76% | 94,303 | 426.1 | 344.3 – 556.5 |  | 24.15 | Mausoleum |
| Sea Pegasus | 62 | Crush | Mithril Mallet | 0.489 | 0.483 – 0.51 | 0.4 – 0.57 | 7.3 | 11% / 92% | 133,983 | 605.4 | 488.6 – 778.1 |  | 57.36 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Mithril Mallet | 0.836 | 0.822 – 0.869 | 0.68 – 0.97 | 6.8 | 22% / 72% | 88,045 | 397.8 | 321.1 – 520.2 |  | 6.1 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Mithril Mallet | 1.033 | 1.02 – 1.081 | 0.847 – 1.208 | 13.7 | 22% / 68% | 117,406 | 530.5 | 428.8 – 695.9 |  | 41.83 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Mithril Mallet | 0.463 | 0.479 – 0.53 | 0.399 – 0.894 | 6.5 | 19% / 92% | 150,971 | 682.1 | 550 – 876.9 |  | 67.1 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Mithril Mallet | 0.773 | 0.763 – 0.806 | 0.631 – 0.902 | 11.6 | 16% / 62% | 97,914 | 442.4 | 357.5 – 579.5 |  | 22.24 | Towering Divide |
| Blue Dragon | 65 | Crush | Mithril Mallet | 1.247 | 1.229 – 1.299 | 1.017 – 1.449 | 13.2 | 24% / 8% | 128,235 | 579.4 | 468.3 – 759.8 |  | 47.07 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Mithril Mallet | 1.053 | 1.04 – 1.098 | 0.861 – 1.229 | 13.5 | 2% / 8% | 131,726 | 595.2 | 481.1 – 780.7 |  | 54.49 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Mithril Mallet | 0.022 | 0.024 – 1.66 | 0.019 – 2.186 | 0.3 | 38% / 81% | 128,096 | 578.8 | 464 – 749.9 |  | 43.46 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Mithril Mallet | 1.042 | 1.029 – 1.088 | 0.854 – 1.216 | 12.7 | 2% / 8% | 125,802 | 568.4 | 459.4 – 745.1 |  | 42.68 | Desert Plains |
| Young Black Dragon | 66 | Crush | Mithril Mallet | 1.391 | 1.373 – 1.451 | 1.137 – 1.622 | 17.1 | 27% / 78% | 129,688 | 586 | 474.1 – 769.1 |  | 68.47 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Mithril Mallet | 0.516 | 0.509 – 0.539 | 0.42 – 0.601 | 5.9 | 11% / 68% | 110,129 | 497.6 | 401.5 – 650.9 |  | 62.43 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Mithril Mallet | 0.691 | 0.68 – 0.719 | 0.562 – 0.802 | 7.8 | 16% / 92% | 131,864 | 595.8 | 481 – 765.6 |  | 52.62 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Mithril Mallet | 0.503 | 0.495 – 0.523 | 0.409 – 0.583 | 5.3 | 11% / 7% | 135,919 | 614.1 | 495.5 – 803.4 |  | 71.02 | Desert Plains |
| Sea Drake | 70 | Crush | Mithril Mallet | 0.317 | 0.312 – 0.33 | 0.257 – 0.368 | 2.3 | 7% / 67% | 120,622 | 545 | 439.4 – 711.9 |  | 63.21 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Mithril Mallet | 0 | 0 – 0.787 | 0 – 1.042 | — | 2% / 72% |  |  | 393.6 – 651.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Mithril Mallet | 1.185 | 1.166 – 1.234 | 0.967 – 1.375 | 12.8 | 25% / 69% | 113,525 | 512.9 | 414.6 – 672.5 |  | 52.11 | Glowing Depths |
| Glowsquid | 72 | Crush | Mithril Mallet | 0.642 | 0.632 – 0.668 | 0.522 – 0.745 | 6.6 | 16% / 92% | 143,797 | 649.7 | 524.4 – 835.2 |  | 60.65 | Glowing Depths |
| Glowing Eel | 73 | Crush | Mithril Mallet | 0.626 | 0.617 – 0.652 | 0.509 – 0.726 | 6 | 14% / 7% | 123,384 | 557.5 | 449.9 – 729.2 |  | 61.19 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Mithril Mallet | 0.609 | 0.6 – 0.635 | 0.495 – 0.707 | 5.6 | 15% / 92% | 145,447 | 657.2 | 530.2 – 844.9 |  | 63.15 | Glowing Depths |
| Sand Drake | 73 | Crush | Mithril Mallet | 0.901 | 0.888 – 0.94 | 0.734 – 1.048 | 8.9 | 2% / 73% | 162,621 | 734.8 | 593.3 – 960.8 |  | 119.54 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Mithril Mallet | 0.566 | 0.555 – 0.588 | 0.46 – 0.657 | 4.1 | 15% / 92% | 148,588 | 671.4 | 541.5 – 863.4 |  | 68.62 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Mithril Mallet | 0 | 0 – 0.522 | 0 – 0.685 | — | 17% / 76% |  |  | 373.3 – 620.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Mithril Mallet | 0.263 | 0.259 – 0.274 | 0.213 – 0.305 | 2.4 | 6% / 93% | 176,335 | 796.7 | 642.4 – 1,024.9 |  | 126.08 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Mithril Mallet | 0.331 | 0.324 – 0.343 | 0.269 – 0.384 | 0.8 | 1% / 93% | 152,026 | 686.9 | 553.6 – 882 |  | 72.61 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Mithril Mallet | 0.875 | 0.861 – 0.911 | 0.711 – 1.015 | 6 | 19% / 83% | 160,739 | 726.3 | 586.1 – 948.2 |  | 101.1 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Mithril Mallet | 0.941 | 0.927 – 0.981 | 0.767 – 1.096 | 10.6 | 19% / 82% | 164,180 | 741.8 | 599.4 – 969.1 |  | 81.18 | Windy Plains |
| Sand Sentinel | 77 | Crush | Mithril Mallet | 0.155 | 0.161 – 0.177 | 0.134 – 0.263 | 1.5 | 6% / 93% | 195,139 | 881.7 | 710.2 – 1,134.4 |  | 170.8 | Sea of Sand |
| Wind Elemental | 78 | Crush | Mithril Mallet | 0.301 | 0.296 – 0.313 | 0.244 – 0.349 | 2.4 | 8% / 93% | 261,872 | 1,183.2 | 954 – 1,522.1 |  | 283.24 | Windy Plains |
| Baby Wurm | 79 | Crush | Mithril Mallet | 0 | 0 – 0.513 | 0 – 0.674 | — | 17% / 75% |  |  | 636.2 – 1,056.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Mithril Mallet | 0.181 | 0.188 – 0.208 | 0.156 – 0.31 | 1.8 | 7% / 93% | 177,421 | 801.6 | 645.7 – 1,031.3 |  | 128.55 | Dreary Barrens |
| Nightwing | 79 | Crush | Mithril Mallet | 0.465 | 0.514 – 1.195 | 0.413 – 1.581 | 4.7 | 3% / 82% | 145,115 | 655.7 | 528.2 – 855.1 |  | 86.96 | Dreary Barrens |
| Vampire | 79 | Crush | Mithril Mallet | 0.814 | 0.8 – 0.845 | 0.662 – 0.944 | 8.3 | 18% / 73% | 132,378 | 598.1 | 482.9 – 781.9 |  | 85.78 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Mithril Mallet | 0.205 | 0.2 – 0.212 | 0.166 – 0.237 | 1.2 | 6% / 93% | 225,416 | 1,018.5 | 821 – 1,309.7 |  | 233.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Mithril Mallet | 0.614 | 0.604 – 0.64 | 0.499 – 0.713 | 3.7 | 14% / 84% | 174,386 | 787.9 | 635.5 – 1,028.6 |  | 159.61 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Mithril Mallet | 0.681 | 0.668 – 0.708 | 0.553 – 0.79 | 4.1 | 17% / 88% | 221,184 | 999.4 | 806.1 – 1,302.4 |  | 217.25 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Mithril Mallet | 0.342 | 0.378 – 1.35 | 0.304 – 1.787 | 3.3 | 34% / 82% | 182,509 | 824.6 | 663.9 – 1,074.2 |  | 119.75 | Dreary Barrens |
| Moongazer | 81 | Crush | Mithril Mallet | 0.159 | 0.163 – 0.176 | 0.137 – 0.227 | 0.9 | 6% / 93% | 108,717 | 491.2 | 395.8 – 631.4 |  | 5.57 | Moonscarred Crater |
| Zephyr | 81 | Crush | Mithril Mallet | 0.538 | 0.529 – 0.561 | 0.437 – 0.625 | 3.9 | 12% / 84% | 213,144 | 963 | 776.7 – 1,256.6 |  | 182.61 | Windy Plains |
| Elder Vampire | 82 | Crush | Mithril Mallet | 0.731 | 0.718 – 0.761 | 0.594 – 0.848 | 5.5 | 17% / 74% | 204,206 | 922.7 | 744.4 – 1,207 |  | 215.58 | Dreary Barrens |
| Scar Golem | 82 | Crush | Mithril Mallet | 0 | 0 – 0.539 | 0 – 0.711 | — | 16% / 76% |  |  | 540.5 – 897.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Mithril Mallet | 0.353 | 0.346 – 0.367 | 0.287 – 0.41 | 2.3 | 9% / 76% | 185,751 | 839.3 | 676.7 – 1,096.3 |  | 209.9 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Mithril Mallet | 0 | 0 – 0.333 | 0 – 0.425 | 0 | 12% / 78% | 193,175 | 872.8 | 702.8 – 1,140.4 |  | 204.09 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Mithril Mallet | 0.118 | 0.119 – 0.129 | 0.102 – 0.15 | 0.4 | 5% / 93% | 241,259 | 1,090.1 | 878.4 – 1,395.9 |  | 280.57 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Mithril Mallet | 0.305 | 0.316 – 0.349 | 0.263 – 0.503 | 2.9 | 12% / 93% | 223,173 | 1,008.4 | 812.1 – 1,297 |  | 240.2 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Mithril Mallet | 0.132 | 0.13 – 0.137 | 0.107 – 0.154 | 0.8 | 4% / 93% | 289,568 | 1,308.3 | 1,054.5 – 1,680.4 |  | 350.99 | Windy Plains |
| Black Dragon | 85 | Crush | Mithril Mallet | 0.657 | 0.644 – 0.684 | 0.534 – 0.762 | 4 | 15% / 85% | 203,231 | 918.2 | 740.6 – 1,196.6 |  | 225.6 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Mithril Mallet | 0.38 | 0.372 – 0.394 | 0.308 – 0.441 | 2.2 | 9% / 85% | 244,165 | 1,103.2 | 889.5 – 1,439.1 |  | 256.33 | Windy Plains |
| Blood Imp | 86 | Crush | Mithril Mallet | 0.478 | 0.469 – 0.495 | 0.388 – 0.554 | 2.9 | 12% / 78% | 184,630 | 834.2 | 672.7 – 1,090.2 |  | 152.08 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Mithril Mallet | 0.316 | 0.311 – 0.329 | 0.257 – 0.367 | 1.8 | 9% / 93% | 243,273 | 1,099.2 | 886.1 – 1,410.7 |  | 300.37 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Mithril Mallet | 0.3 | 0.294 – 0.312 | 0.244 – 0.348 | 1.6 | 8% / 78% | 196,059 | 885.8 | 714.1 – 1,156.8 |  | 231.33 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Mithril Mallet | 0.262 | 0.258 – 0.273 | 0.212 – 0.304 | 1.4 | 7% / 77% | 207,356 | 936.9 | 755.2 – 1,223.5 |  | 232.81 | Bloodlands |
| Emerald Dragon | 88 | Crush | Mithril Mallet | 0.576 | 0.566 – 0.599 | 0.468 – 0.669 | 3 | 14% / 86% | 211,478 | 955.5 | 770.5 – 1,244.3 |  | 242.55 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Mithril Mallet | 0.247 | 0.242 – 0.256 | 0.201 – 0.287 | 1.1 | 7% / 77% | 212,799 | 961.5 | 775 – 1,255.8 |  | 255.75 | Bloodlands |
| Drowned Crewman | 89 | Crush | Mithril Mallet | 0.316 | 0.31 – 0.328 | 0.257 – 0.367 | 1.8 | 8% / 75% | 217,927 | 984.6 | 793.8 – 1,285.8 |  | 268.04 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Mithril Mallet | 0.458 | 0.449 – 0.475 | 0.372 – 0.532 | 2.1 | 12% / 86% | 227,580 | 1,028.3 | 829 – 1,338.3 |  | 260.97 | Bloodlands |
| Blood Summoner | 90 | Crush | Mithril Mallet | 0.277 | 0.271 – 0.287 | 0.225 – 0.322 | 1.3 | 9% / 93% | 268,173 | 1,211.7 | 976.7 – 1,553.2 |  | 339.99 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Mithril Mallet | 0.665 | 0.652 – 0.689 | 0.54 – 0.771 | 3.7 | 17% / 84% | 215,220 | 972.4 | 784.3 – 1,269.5 |  | 260.81 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Mithril Mallet | 0.462 | 0.452 – 0.479 | 0.375 – 0.536 | 0.6 | 13% / 88% | 209,900 | 948.4 | 764.3 – 1,233.1 |  | 241.31 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Mithril Mallet | 0.184 | 0.18 – 0.19 | 0.149 – 0.213 | 1 | 6% / 93% | 269,827 | 1,219.2 | 982.6 – 1,565.7 |  | 356.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Mithril Mallet | 0.298 | 0.291 – 0.308 | 0.242 – 0.345 | 1.6 | 8% / 76% | 228,777 | 1,033.7 | 833.3 – 1,349.8 |  | 293.79 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Mithril Mallet | 0.449 | 0.44 – 0.465 | 0.364 – 0.521 | 1.1 | 15% / 93% | 235,818 | 1,065.5 | 858.8 – 1,362 |  | 266.91 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Mithril Mallet | 0.581 | 0.569 – 0.602 | 0.472 – 0.674 | 3 | 16% / 77% | 235,467 | 1,063.9 | 857.9 – 1,390.4 |  | 304.86 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Mithril Mallet | 0.451 | 0.442 – 0.468 | 0.366 – 0.524 | 2.7 | 11% / 86% | 297,457 | 1,344 | 1,083.7 – 1,750 |  | 399.54 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Mithril Mallet | 0 | 0 – 0.314 | 0 – 0.411 | — | 12% / 82% |  |  | 661.3 – 1,099.6 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Mithril Mallet | 0 | 0 – 0.222 | 0 – 0.292 | — | 7% / 79% |  |  | 707.4 – 1,175.6 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Mithril Mallet | 0.51 | 0.499 – 0.528 | 0.414 – 0.591 | 1.1 | 13% / 87% | 200,541 | 906.1 | 730.3 – 1,178.5 |  | 223.36 | Storm Valley |
| Storm Elemental | 92 | Crush | Mithril Mallet | 0.148 | 0.145 – 0.153 | 0.12 – 0.171 | 0.8 | 4% / 93% | 203,643 | 920.1 | 741.6 – 1,178.7 |  | 190.02 | Storm Valley |
| Storm Fang | 92 | Crush | Mithril Mallet | 0.42 | 0.412 – 0.437 | 0.341 – 0.487 | 2.5 | 11% / 79% | 234,120 | 1,057.8 | 852.9 – 1,382 |  | 265.41 | Storm Valley |
| Storm Lynx | 92 | Crush | Mithril Mallet | 0.565 | 0.556 – 0.589 | 0.459 – 0.656 | 3.6 | 13% / 86% | 225,888 | 1,020.6 | 823.1 – 1,329.7 |  | 245.85 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Mithril Mallet | 0.536 | 0.525 – 0.555 | 0.436 – 0.622 | 3.1 | 13% / 86% | 264,705 | 1,196 | 964.5 – 1,557.6 |  | 356.74 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Mithril Mallet | 0.264 | 0.259 – 0.274 | 0.214 – 0.306 | 1.6 | 7% / 8% | 209,106 | 944.8 | 761.6 – 1,233.8 |  | 289.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Mithril Mallet | 0.241 | 0.237 – 0.251 | 0.196 – 0.28 | 1.5 | 6% / 78% | 206,840 | 934.6 | 753.4 – 1,220.4 |  | 226.95 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Mithril Mallet | 0.003 | 0.004 – 0.929 | 0.003 – 1.219 | 0 | 26% / 85% | 201,863 | 912.1 | 733.1 – 1,185.5 |  | 247.94 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Mithril Mallet | 0 | 0 – 0.278 | 0 – 0.367 | — | 9% / 93% |  |  | 823.2 – 1,311.2 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Mithril Mallet | 0.14 | 0.137 – 0.145 | 0.114 – 0.163 | 0.8 | 4% / 93% | 309,680 | 1,399.2 | 1,127.7 – 1,791.5 |  | 435.3 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Mithril Mallet | 0.244 | 0.239 – 0.253 | 0.198 – 0.284 | 0.9 | 7% / 79% | 189,696 | 857.1 | 690.8 – 1,119.5 |  | 217.32 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Mithril Mallet | 0 | 0 – 0.482 | 0 – 0.633 | — | 15% / 78% |  |  | 669.7 – 1,111.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Mithril Mallet | 0 | 0 – 0.758 | 0 – 0.998 | — | 22% / 85% |  |  | 709.2 – 1,173.6 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Mithril Mallet | 0 | 0 – 0.258 | 0 – 0.339 | — | 9% / 93% |  |  | 667 – 1,062.7 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Mithril Mallet | 0.218 | 0.214 – 0.226 | 0.177 – 0.253 | 0.8 | 6% / 79% | 241,602 | 1,091.6 | 879.8 – 1,425.9 |  | 313.61 | Drowned Abyss |
| Drowned One | 95 | Crush | Mithril Mallet | 0.246 | 0.241 – 0.255 | 0.199 – 0.285 | 1.1 | 8% / 93% | 295,464 | 1,335 | 1,076 – 1,708.9 |  | 394.45 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Mithril Mallet | 0.496 | 0.486 – 0.513 | 0.403 – 0.576 | 2.1 | 13% / 86% | 203,281 | 918.5 | 740.5 – 1,195.4 |  | 191.35 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Mithril Mallet | 0.243 | 0.237 – 0.251 | 0.197 – 0.281 | 0.8 | 8% / 93% | 257,526 | 1,163.6 | 937.8 – 1,489 |  | 345.14 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Mithril Mallet | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 0.1 | 4% / 94% | 155,922 | 704.5 | 567.7 – 899.3 |  | 174.55 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Mithril 2H Crossbow | 0.275 | 0.265 – 0.311 | 0.211 – 0.767 | 412.3 | 9% / 6% | 73 | 0.3 | 0.2 – 0.5 | 580 Ruby Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Mithril 2H Crossbow | 0.28 | 0.269 – 0.318 | 0.214 – 0.852 | 419.9 | 9% / 6% | 61 | 0.3 | 0.2 – 0.4 | 572 Ruby Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Mithril 2H Crossbow | 0.282 | 0.272 – 0.321 | 0.216 – 0.927 | 423.4 | 89% / 5% | 29 | 0.1 | 0.1 – 0.2 | 568 Ruby Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Mithril 2H Crossbow | 0.464 | 0.45 – 0.52 | 0.369 – 0.821 | 348.3 | 86% / 9% | 255 | 1.1 | 0.9 – 1.6 | 645 Ruby Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Mithril 2H Crossbow | 0.476 | 0.462 – 0.536 | 0.376 – 0.906 | 357.3 | 86% / 1% | 138 | 0.6 | 0.5 – 0.9 | 636 Ruby Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Mithril 2H Crossbow | 0.537 | 0.523 – 0.601 | 0.433 – 0.854 | 322.3 | 84% / 11% | 313 | 1.4 | 1.1 – 1.9 | 671 Ruby Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Mithril 2H Crossbow | 0.669 | 0.648 – 0.749 | 0.538 – 1.05 | 334.7 | 86% / 1% | 207 | 0.9 | 0.7 – 1.3 | 659 Ruby Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Mithril 2H Crossbow | 0.522 | 0.509 – 0.584 | 0.422 – 0.818 | 313.3 | 81% / 16% | 1,159 | 5.2 | 4.1 – 7.1 | 681 Ruby Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Mithril 2H Crossbow | 0.603 | 0.59 – 0.658 | 0.491 – 0.865 | 258.3 | 78% / 15% | 744 | 3.4 | 2.6 – 4.4 | 737 Ruby Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Mithril 2H Crossbow | 0.545 | 0.533 – 0.6 | 0.442 – 0.83 | 272.6 | 69% / 24% | 1,867 | 8.4 | 6.6 – 11.2 | 722 Ruby Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Mithril 2H Crossbow | 0.664 | 0.657 – 0.706 | 0.554 – 0.813 | 124.6 | 69% / 23% | 2,232 | 10.1 | 8 – 13 | 873 Ruby Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Mithril 2H Crossbow | 0.629 | 0.619 – 0.684 | 0.518 – 0.886 | 235.9 | 77% / 18% | 1,717 | 7.8 | 6.1 – 10.2 | 760 Ruby Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Mithril 2H Crossbow | 0.687 | 0.674 – 0.761 | 0.554 – 1.009 | 294.5 | 79% / 2% | 1,446 | 6.5 | 5.1 – 8.8 | 700 Ruby Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Mithril 2H Crossbow | 0.795 | 0.781 – 0.854 | 0.662 – 1.027 | 183.5 | 69% / 25% | 3,938 | 17.8 | 14 – 23.2 | 813 Ruby Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Mithril 2H Crossbow | 0.575 | 0.567 – 0.619 | 0.481 – 0.77 | 172.6 | 56% / 46% | 13,903 | 62.8 | 49.1 – 81.9 | 824 Ruby Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Mithril 2H Crossbow | 0.414 | 0.411 – 0.442 | 0.344 – 0.519 | 88.8 | 34% / 42% | 21,479 | 97 | 77 – 125.7 | 910 Ruby Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Mithril 2H Crossbow | 0.709 | 0.697 – 0.753 | 0.59 – 0.861 | 141.8 | 66% / 31% | 6,342 | 28.7 | 22.7 – 37.2 | 855 Ruby Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Mithril 2H Crossbow | 0.453 | 0.448 – 0.485 | 0.376 – 0.588 | 135.8 | 46% / 36% | 13,490 | 61 | 48.2 – 79 | 862 Ruby Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Mithril 2H Crossbow | 0.664 | 0.655 – 0.694 | 0.551 – 0.777 | 66.4 | 53% / 4% | 11,332 | 51.2 | 41.1 – 66.5 | 932 Ruby Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Mithril 2H Crossbow | 0.492 | 0.487 – 0.52 | 0.408 – 0.6 | 77.7 | 39% / 53% | 33,376 | 150.8 | 120.4 – 196.9 | 921 Ruby Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Mithril 2H Crossbow | 0.816 | 0.806 – 0.868 | 0.678 – 1.022 | 136 | 65% / 4% | 11,960 | 54 | 42.8 – 70 | 861 Ruby Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Mithril 2H Crossbow | 0.761 | 0.75 – 0.815 | 0.635 – 0.986 | 163 | 65% / 4% | 14,320 | 64.7 | 50.6 – 84.2 | 834 Ruby Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Mithril 2H Crossbow | 0.419 | 0.418 – 0.448 | 0.347 – 0.55 | 104.7 | 38% / 58% | 25,087 | 113.3 | 89.6 – 146.2 | 893 Ruby Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Mithril 2H Crossbow | 0.426 | 0.423 – 0.451 | 0.355 – 0.511 | 55.5 | 33% / 65% | 51,632 | 233.3 | 187.5 – 303.7 | 943 Ruby Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Mithril 2H Crossbow | 0.326 | 0.324 – 0.345 | 0.27 – 0.389 | 40.7 | 24% / 65% | 36,771 | 166.1 | 133.4 – 217.5 | 958 Ruby Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Mithril 2H Crossbow | 0.701 | 0.692 – 0.75 | 0.585 – 0.894 | 150.3 | 59% / 5% | 20,377 | 92.1 | 72.6 – 119.5 | 847 Ruby Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Mithril 2H Crossbow | 0.35 | 0.347 – 0.368 | 0.29 – 0.413 | 42 | 29% / 5% | 25,395 | 114.7 | 92.1 – 150.2 | 957 Ruby Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Mithril 2H Crossbow | 0.131 | 0.145 – 0.583 | 0.117 – 0.753 | 15.7 | 52% / 66% | 22,352 | 101 | 77.5 – 130.1 | 984 Ruby Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Mithril 2H Crossbow | 0.264 | 0.263 – 0.279 | 0.219 – 0.316 | 29.4 | 22% / 56% | 55,400 | 250.3 | 201.4 – 327.7 | 970 Ruby Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Mithril 2H Crossbow | 0.481 | 0.476 – 0.51 | 0.4 – 0.574 | 62.7 | 42% / 53% | 34,093 | 154 | 123.9 – 199.9 | 936 Ruby Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Mithril 2H Crossbow | 0.755 | 0.745 – 0.789 | 0.626 – 0.885 | 75.5 | 65% / 52% | 36,890 | 166.7 | 133.2 – 217.4 | 923 Ruby Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Mithril 2H Crossbow | 0.305 | 0.321 – 0.354 | 0.265 – 0.797 | 30.5 | 52% / 57% | 30,999 | 140.1 | 110.5 – 182.9 | 969 Ruby Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Mithril 2H Crossbow | 0.45 | 0.447 – 0.475 | 0.372 – 0.533 | 42.2 | 34% / 69% | 59,550 | 269.1 | 216 – 352.1 | 957 Ruby Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Mithril 2H Crossbow | 0.351 | 0.348 – 0.369 | 0.29 – 0.414 | 35.1 | 29% / 58% | 52,688 | 238.1 | 191.2 – 312.5 | 964 Ruby Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Mithril 2H Crossbow | 0.708 | 0.7 – 0.743 | 0.586 – 0.843 | 78.7 | 51% / 58% | 29,001 | 131 | 104.5 – 171 | 920 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Mithril 2H Crossbow | 0.437 | 0.434 – 0.462 | 0.362 – 0.517 | 50.4 | 33% / 69% | 41,041 | 185.4 | 149 – 241.9 | 949 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Mithril 2H Crossbow | 0.273 | 0.271 – 0.286 | 0.226 – 0.321 | 25.6 | 22% / 58% | 35,704 | 161.3 | 129.9 – 211 | 974 Ruby Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Mithril 2H Crossbow | 0.416 | 0.412 – 0.438 | 0.344 – 0.487 | 41.6 | 31% / 7% | 46,381 | 209.6 | 168.2 – 274.3 | 958 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Mithril 2H Crossbow | 0.409 | 0.406 – 0.431 | 0.339 – 0.481 | 37.2 | 28% / 64% | 65,773 | 297.2 | 238.6 – 389.7 | 962 Ruby Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Mithril 2H Crossbow | 0.252 | 0.248 – 0.262 | 0.205 – 0.292 | 9.2 | 23% / 77% | 62,862 | 284 | 229.4 – 371.5 | 991 Ruby Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Mithril 2H Crossbow | 0.272 | 0.269 – 0.285 | 0.223 – 0.319 | 15.4 | 2% / 76% | 69,649 | 314.7 | 254.5 – 413.3 | 984 Ruby Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Mithril 2H Crossbow | 0.376 | 0.374 – 0.397 | 0.311 – 0.447 | 40.3 | 32% / 59% | 50,550 | 228.4 | 183.3 – 299.1 | 959 Ruby Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Mithril 2H Crossbow | 0.329 | 0.327 – 0.346 | 0.272 – 0.388 | 27.4 | 24% / 74% | 72,561 | 327.9 | 263.9 – 428.6 | 972 Ruby Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Mithril 2H Crossbow | 0.19 | 0.2 – 0.222 | 0.165 – 0.438 | 22.8 | 31% / 71% | 74,939 | 338.6 | 271.3 – 442.4 | 977 Ruby Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Mithril 2H Crossbow | 0.61 | 0.604 – 0.64 | 0.507 – 0.717 | 52.3 | 42% / 65% | 37,196 | 168.1 | 135.1 – 219.1 | 947 Ruby Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Mithril 2H Crossbow | 0.026 | 0.029 – 0.522 | 0.024 – 0.682 | 2.2 | 52% / 59% | 33,198 | 150 | 117 – 192.7 | 998 Ruby Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Mithril 2H Crossbow | 0.256 | 0.254 – 0.268 | 0.211 – 0.299 | 20.2 | 19% / 72% | 46,380 | 209.6 | 169.5 – 274.7 | 979 Ruby Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Mithril 2H Crossbow | 0.398 | 0.394 – 0.417 | 0.328 – 0.464 | 31.4 | 33% / 6% | 53,509 | 241.8 | 194.4 – 316.9 | 968 Ruby Bolts | 0.03 | Silted Oasis |
| Sailfish | 48 | Powerful | Mithril 2H Crossbow | 0.164 | 0.171 – 0.19 | 0.141 – 0.36 | 17.6 | 28% / 61% | 71,753 | 324.2 | 260.6 – 423.5 | 982 Ruby Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Mithril 2H Crossbow | 0.293 | 0.29 – 0.307 | 0.242 – 0.343 | 20.9 | 22% / 77% | 78,372 | 354.1 | 286.2 – 464 | 979 Ruby Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Mithril 2H Crossbow | 0.108 | 0.113 – 0.125 | 0.093 – 0.23 | 8.7 | 18% / 65% | 55,264 | 249.7 | 201.6 – 326.1 | 991 Ruby Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Mithril 2H Crossbow | 0.323 | 0.32 – 0.34 | 0.267 – 0.378 | 26.9 | 27% / 63% | 54,143 | 244.6 | 196.9 – 319.7 | 972 Ruby Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Mithril 2H Crossbow | 0.101 | 0.105 – 0.116 | 0.087 – 0.217 | 9.2 | 17% / 67% | 89,998 | 406.6 | 328.3 – 531 | 991 Ruby Bolts | 4.43 | Crescent Lake |
| Wyvern | 51 | Powerful | Mithril 2H Crossbow | 0.191 | 0.188 – 0.199 | 0.156 – 0.222 | 8.8 | 16% / 69% | 66,500 | 300.5 | 242.6 – 392.9 | 991 Ruby Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Mithril 2H Crossbow | 0.223 | 0.22 – 0.233 | 0.183 – 0.261 | 14.8 | 16% / 75% | 82,697 | 373.6 | 302.1 – 490.6 | 985 Ruby Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Mithril 2H Crossbow | 0.193 | 0.191 – 0.202 | 0.159 – 0.228 | 20.6 | 14% / 75% | 107,663 | 486.4 | 393.3 – 637.5 | 979 Ruby Bolts | 3.59 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Mithril 2H Crossbow | 0.194 | 0.192 – 0.203 | 0.159 – 0.228 | 12.7 | 16% / 68% | 67,065 | 303 | 244.9 – 397.2 | 987 Ruby Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Mithril 2H Crossbow | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 6.6 | 7% / 65% | 83,808 | 378.7 | 305.6 – 495.2 | 993 Ruby Bolts | 17.34 | Sea Cliffside |
| Culfish | 54 | Powerful | Mithril 2H Crossbow | 0.237 | 0.248 – 0.275 | 0.205 – 0.567 | 20.4 | 37% / 69% | 78,494 | 354.7 | 284 – 463.2 | 979 Ruby Bolts | 0.02 | Crescent Lake |
| Gas Ball | 54 | Powerful | Mithril 2H Crossbow | 0.268 | 0.267 – 0.285 | 0.224 – 0.327 | 40.2 | 2% / 73% | 94,780 | 428.2 | 343.8 – 560.8 | 959 Ruby Bolts | 1.64 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Mithril 2H Crossbow | 0.032 | 0.036 – 0.589 | 0.029 – 0.774 | 2 | 5% / 69% | 49,616 | 224.2 | 175.3 – 288.4 | 998 Ruby Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Mithril 2H Crossbow | 0.279 | 0.276 – 0.291 | 0.228 – 0.326 | 17.8 | 23% / 67% | 84,067 | 379.8 | 307.4 – 498.4 | 982 Ruby Bolts | 0.88 | Towering Divide |
| Green Dragon | 55 | Powerful | Mithril 2H Crossbow | 0.19 | 0.187 – 0.198 | 0.154 – 0.22 | 7.7 | 14% / 81% | 109,575 | 495.1 | 399.7 – 647.3 | 992 Ruby Bolts | 14.75 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Mithril 2H Crossbow | 0.321 | 0.318 – 0.336 | 0.264 – 0.376 | 18.9 | 22% / 71% | 56,409 | 254.9 | 206.3 – 334.3 | 981 Ruby Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Mithril 2H Crossbow | 0.134 | 0.132 – 0.14 | 0.109 – 0.157 | 8.3 | 1% / 77% | 110,807 | 500.7 | 404.2 – 654.5 | 992 Ruby Bolts | 17.92 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Mithril 2H Crossbow | 0.14 | 0.146 – 0.162 | 0.121 – 0.315 | 10.8 | 25% / 68% | 86,054 | 388.8 | 314.2 – 507.8 | 989 Ruby Bolts | 11.93 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Mithril 2H Crossbow | 0.203 | 0.2 – 0.211 | 0.165 – 0.236 | 10.7 | 16% / 8% | 104,041 | 470.1 | 379.8 – 615.4 | 989 Ruby Bolts | 18.36 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.317 | 0 – 0.417 | — | 32% / 72% |  |  | 379.1 – 624.7 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Mithril 2H Crossbow | 0.466 | 0.459 – 0.486 | 0.381 – 0.542 | 17.5 | 33% / 72% | 88,617 | 400.4 | 324 – 525.5 | 982 Ruby Bolts | 19.12 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Mithril 2H Crossbow | 0.149 | 0.147 – 0.156 | 0.122 – 0.174 | 7.3 | 13% / 74% | 78,323 | 353.9 | 285.6 – 462.7 | 992 Ruby Bolts | 0.83 | Desert Plains |
| Stone Elemental | 60 | Powerful | Mithril 2H Crossbow | 0.011 | 0.012 – 0.283 | 0.009 – 0.374 | 0.6 | 26% / 81% | 86,163 | 389.3 | 313 – 506.1 | 999 Ruby Bolts | 0.05 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Mithril 2H Crossbow | 0.016 | 0.017 – 0.307 | 0.014 – 0.405 | 0.9 | 31% / 7% | 94,129 | 425.3 | 342 – 552.6 | 999 Ruby Bolts | 10.38 | Mausoleum |
| Spiky Slug | 61 | Powerful | Mithril 2H Crossbow | 0.111 | 0.123 – 0.446 | 0.099 – 0.588 | 5.3 | 38% / 76% | 106,529 | 481.3 | 387.9 – 625.8 | 995 Ruby Bolts | 23.65 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Mithril 2H Crossbow | 0.15 | 0.156 – 0.172 | 0.13 – 0.271 | 7.4 | 22% / 72% | 114,213 | 516 | 416.3 – 674.7 | 992 Ruby Bolts | 45.9 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Mithril 2H Crossbow | 0.148 | 0.154 – 0.17 | 0.128 – 0.292 | 7.3 | 19% / 74% | 106,421 | 480.8 | 387.9 – 628.7 | 993 Ruby Bolts | 27.26 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Mithril 2H Crossbow | 0.139 | 0.144 – 0.159 | 0.12 – 0.262 | 6.8 | 19% / 8% | 105,147 | 475.1 | 383.1 – 621.3 | 993 Ruby Bolts | 34.6 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Mithril 2H Crossbow | 0.266 | 0.263 – 0.278 | 0.218 – 0.311 | 13.3 | 19% / 75% | 97,779 | 441.8 | 357.1 – 579.4 | 986 Ruby Bolts | 28.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Mithril 2H Crossbow | 0.086 | 0.085 – 0.09 | 0.07 – 0.1 | 2.4 | 9% / 79% | 102,539 | 463.3 | 373.5 – 605.2 | 998 Ruby Bolts | 12.98 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Mithril 2H Crossbow | 0.109 | 0.107 – 0.113 | 0.089 – 0.127 | 4.8 | 1% / 76% | 139,838 | 631.8 | 509.7 – 826.7 | 995 Ruby Bolts | 59.61 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Mithril 2H Crossbow | 0.219 | 0.227 – 0.25 | 0.188 – 0.434 | 10.2 | 29% / 75% | 111,019 | 501.6 | 405.2 – 655.1 | 990 Ruby Bolts | 33.76 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Mithril 2H Crossbow | 0.207 | 0.204 – 0.216 | 0.169 – 0.241 | 10.3 | 18% / 72% | 118,906 | 537.2 | 434 – 703.2 | 989 Ruby Bolts | 34.87 | Towering Divide |
| Blue Dragon | 65 | Powerful | Mithril 2H Crossbow | 0.136 | 0.134 – 0.142 | 0.111 – 0.158 | 4.8 | 11% / 84% | 142,946 | 645.9 | 521 – 843 | 995 Ruby Bolts | 62.64 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Mithril 2H Crossbow | 0.176 | 0.174 – 0.184 | 0.143 – 0.205 | 7.6 | 14% / 83% | 145,085 | 655.5 | 529.2 – 856.4 | 992 Ruby Bolts | 70.38 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.199 | 0 – 0.263 | — | 19% / 84% |  |  | 489.9 – 811.1 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Mithril 2H Crossbow | 0.177 | 0.174 – 0.184 | 0.144 – 0.205 | 7.2 | 14% / 83% | 138,184 | 624.4 | 503.9 – 815.4 | 993 Ruby Bolts | 56.39 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Mithril 2H Crossbow | 0.155 | 0.153 – 0.162 | 0.126 – 0.18 | 6.4 | 12% / 83% | 145,997 | 659.6 | 532.4 – 861.3 | 994 Ruby Bolts | 88.37 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Mithril 2H Crossbow | 0.141 | 0.138 – 0.146 | 0.115 – 0.163 | 5.3 | 13% / 76% | 128,717 | 581.6 | 469.2 – 760.8 | 994 Ruby Bolts | 82.31 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Mithril 2H Crossbow | 0.341 | 0.336 – 0.356 | 0.278 – 0.396 | 12.8 | 25% / 77% | 100,385 | 453.6 | 366.6 – 594.6 | 987 Ruby Bolts | 27.44 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Mithril 2H Crossbow | 0.137 | 0.134 – 0.142 | 0.111 – 0.159 | 4.8 | 12% / 77% | 157,588 | 712 | 574.4 – 931.6 | 995 Ruby Bolts | 93 | Desert Plains |
| Sea Drake | 70 | Powerful | Mithril 2H Crossbow | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 2.2 | 8% / 75% | 142,154 | 642.3 | 517.8 – 838.9 | 998 Ruby Bolts | 84.43 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.152 | 0 – 0.2 | — | 16% / 79% |  |  | 454.1 – 753 | 0 Ruby Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Mithril 2H Crossbow | 0.19 | 0.187 – 0.198 | 0.155 – 0.221 | 6.9 | 17% / 75% | 130,803 | 591 | 477 – 772.8 | 993 Ruby Bolts | 68.74 | Glowing Depths |
| Glowsquid | 72 | Powerful | Mithril 2H Crossbow | 0.319 | 0.314 – 0.333 | 0.26 – 0.37 | 10.9 | 24% / 78% | 110,708 | 500.2 | 404.2 – 654.9 | 989 Ruby Bolts | 32.82 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Mithril 2H Crossbow | 0.119 | 0.117 – 0.124 | 0.097 – 0.139 | 3.9 | 11% / 78% | 143,764 | 649.6 | 523.9 – 849.4 | 996 Ruby Bolts | 80.6 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Mithril 2H Crossbow | 0.308 | 0.303 – 0.32 | 0.251 – 0.356 | 9.4 | 24% / 79% | 112,803 | 509.7 | 411.6 – 666.7 | 990 Ruby Bolts | 34.98 | Glowing Depths |
| Sand Drake | 73 | Powerful | Mithril 2H Crossbow | 0.144 | 0.141 – 0.15 | 0.117 – 0.167 | 4.7 | 13% / 78% | 183,465 | 828.9 | 668.7 – 1,084.6 | 995 Ruby Bolts | 147.87 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Mithril 2H Crossbow | 0.282 | 0.277 – 0.294 | 0.229 – 0.327 | 6.8 | 23% / 79% | 116,045 | 524.3 | 423.2 – 685.7 | 993 Ruby Bolts | 39.09 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.099 | 0 – 0.13 | — | 14% / 82% |  |  | 419.7 – 697.4 | 0 Ruby Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Mithril 2H Crossbow | 0.151 | 0.149 – 0.158 | 0.123 – 0.176 | 4.6 | 12% / 82% | 141,719 | 640.3 | 516.5 – 836.9 | 995 Ruby Bolts | 82.1 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Mithril 2H Crossbow | 0.178 | 0.174 – 0.184 | 0.144 – 0.206 | 1.4 | 17% / 84% | 125,057 | 565 | 455.5 – 737.6 | 998 Ruby Bolts | 44.75 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Mithril 2H Crossbow | 0.093 | 0.092 – 0.098 | 0.076 – 0.109 | 2.2 | 8% / 86% | 175,134 | 791.3 | 638 – 1,029.9 | 998 Ruby Bolts | 122.54 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Mithril 2H Crossbow | 0.174 | 0.172 – 0.182 | 0.142 – 0.203 | 6.5 | 14% / 85% | 178,133 | 804.9 | 649.5 – 1,049.2 | 993 Ruby Bolts | 99.95 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Mithril 2H Crossbow | 0.088 | 0.091 – 0.1 | 0.075 – 0.152 | 2.8 | 11% / 82% | 158,472 | 716 | 576.5 – 934.7 | 997 Ruby Bolts | 117.05 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Mithril 2H Crossbow | 0.303 | 0.298 – 0.315 | 0.247 – 0.352 | 7.9 | 25% / 82% | 211,417 | 955.2 | 771.2 – 1,248.2 | 992 Ruby Bolts | 203.68 | Windy Plains |
| Baby Wurm | 79 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.097 | 0 – 0.128 | — | 13% / 81% |  |  | 716.5 – 1,190.7 | 0 Ruby Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Mithril 2H Crossbow | 0.099 | 0.103 – 0.114 | 0.086 – 0.174 | 3.3 | 13% / 81% | 143,072 | 646.4 | 520.4 – 845 | 997 Ruby Bolts | 85.12 | Dreary Barrens |
| Nightwing | 79 | Powerful | Mithril 2H Crossbow | 0.051 | 0.057 – 0.207 | 0.046 – 0.272 | 1.7 | 21% / 85% | 156,606 | 707.6 | 569.2 – 921.4 | 998 Ruby Bolts | 104.14 | Dreary Barrens |
| Vampire | 79 | Powerful | Mithril 2H Crossbow | 0.084 | 0.083 – 0.088 | 0.068 – 0.098 | 2.9 | 8% / 8% | 151,407 | 684.1 | 551.6 – 894 | 997 Ruby Bolts | 107.7 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Mithril 2H Crossbow | 0.117 | 0.115 – 0.122 | 0.095 – 0.136 | 2.4 | 1% / 83% | 185,364 | 837.5 | 675.3 – 1,093.4 | 998 Ruby Bolts | 169.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Mithril 2H Crossbow | 0.103 | 0.101 – 0.107 | 0.084 – 0.119 | 2.1 | 1% / 86% | 186,976 | 844.8 | 681.1 – 1,099.5 | 998 Ruby Bolts | 183.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Mithril 2H Crossbow | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 2.1 | 11% / 9% | 235,069 | 1,062.1 | 856.3 – 1,371.8 | 998 Ruby Bolts | 244.37 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Mithril 2H Crossbow | 0.016 | 0.018 – 0.134 | 0.014 – 0.177 | 0.5 | 14% / 85% | 197,652 | 893 | 718 – 1,163.3 | 1,000 Ruby Bolts | 142.64 | Dreary Barrens |
| Moongazer | 81 | Powerful | Mithril 2H Crossbow | 0.091 | 0.093 – 0.101 | 0.078 – 0.132 | 1.8 | 1% / 83% | 46,571 | 210.4 | 169.5 – 274.8 | 998 Ruby Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Mithril 2H Crossbow | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 2.9 | 11% / 87% | 229,656 | 1,037.6 | 836.7 – 1,351.2 | 997 Ruby Bolts | 211.7 | Windy Plains |
| Elder Vampire | 82 | Powerful | Mithril 2H Crossbow | 0.076 | 0.074 – 0.079 | 0.061 – 0.088 | 1.9 | 8% / 81% | 231,734 | 1,047 | 844.1 – 1,367.3 | 998 Ruby Bolts | 256.35 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.103 | 0 – 0.135 | — | 13% / 82% |  |  | 605.4 – 1,005.5 | 0 Ruby Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Mithril 2H Crossbow | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 1.4 | 7% / 82% | 207,671 | 938.3 | 756.4 – 1,225 | 998 Ruby Bolts | 245.64 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.089 | 0 – 0.115 | — | 14% / 83% |  |  | 744.9 – 1,238.4 | 0 Ruby Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Mithril 2H Crossbow | 0.069 | 0.07 – 0.076 | 0.059 – 0.088 | 0.8 | 9% / 86% | 204,587 | 924.4 | 744.9 – 1,201.9 | 999 Ruby Bolts | 217.9 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Mithril 2H Crossbow | 0.153 | 0.158 – 0.175 | 0.131 – 0.257 | 4.8 | 19% / 82% | 181,560 | 820.3 | 660.9 – 1,071 | 995 Ruby Bolts | 175.21 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Mithril 2H Crossbow | 0.163 | 0.16 – 0.169 | 0.132 – 0.189 | 3.5 | 14% / 84% | 240,297 | 1,085.7 | 875.6 – 1,417.4 | 996 Ruby Bolts | 265.7 | Windy Plains |
| Black Dragon | 85 | Powerful | Mithril 2H Crossbow | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 1.4 | 7% / 88% | 218,333 | 986.5 | 795.2 – 1,283.3 | 999 Ruby Bolts | 252.39 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Mithril 2H Crossbow | 0.275 | 0.27 – 0.285 | 0.224 – 0.319 | 5.4 | 27% / 87% | 259,237 | 1,171.3 | 945 – 1,527.5 | 994 Ruby Bolts | 285.51 | Windy Plains |
| Blood Imp | 86 | Powerful | Mithril 2H Crossbow | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 1 | 5% / 83% | 205,114 | 926.8 | 747 – 1,209.7 | 999 Ruby Bolts | 181.34 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Mithril 2H Crossbow | 0.17 | 0.167 – 0.177 | 0.138 – 0.198 | 3.3 | 16% / 84% | 202,989 | 917.2 | 739.6 – 1,197.3 | 997 Ruby Bolts | 228.66 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Mithril 2H Crossbow | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1 | 7% / 83% | 217,555 | 983 | 792.3 – 1,283.1 | 999 Ruby Bolts | 269.27 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Mithril 2H Crossbow | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 1.3 | 8% / 82% | 229,847 | 1,038.5 | 837.1 – 1,355.6 | 999 Ruby Bolts | 268.72 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Mithril 2H Crossbow | 0.061 | 0.059 – 0.063 | 0.049 – 0.07 | 1 | 6% / 88% | 226,286 | 1,022.4 | 824.1 – 1,329.7 | 999 Ruby Bolts | 273.13 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Mithril 2H Crossbow | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 1 | 8% / 83% | 235,266 | 1,063 | 856.8 – 1,387.5 | 999 Ruby Bolts | 295.14 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Mithril 2H Crossbow | 0.086 | 0.084 – 0.089 | 0.07 – 0.099 | 1.6 | 1% / 81% | 243,709 | 1,101.1 | 887.7 – 1,437.9 | 998 Ruby Bolts | 312.33 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Mithril 2H Crossbow | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 1.2 | 8% / 88% | 241,545 | 1,091.4 | 879.7 – 1,419.5 | 999 Ruby Bolts | 291.55 | Bloodlands |
| Blood Summoner | 90 | Powerful | Mithril 2H Crossbow | 0.149 | 0.146 – 0.155 | 0.121 – 0.173 | 2.3 | 15% / 85% | 226,333 | 1,022.6 | 824.5 – 1,335 | 998 Ruby Bolts | 262.25 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Mithril 2H Crossbow | 0.058 | 0.057 – 0.06 | 0.047 – 0.068 | 1.1 | 6% / 86% | 230,620 | 1,042 | 839.9 – 1,355.2 | 999 Ruby Bolts | 291.72 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Mithril 2H Crossbow | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.2 | 6% / 9% | 222,696 | 1,006.2 | 810.9 – 1,302 | 1,000 Ruby Bolts | 269.62 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Mithril 2H Crossbow | 0.105 | 0.102 – 0.108 | 0.085 – 0.121 | 1.9 | 10% / 84% | 225,974 | 1,021 | 823.1 – 1,333.2 | 998 Ruby Bolts | 278.08 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Mithril 2H Crossbow | 0.08 | 0.078 – 0.083 | 0.065 – 0.093 | 1.4 | 9% / 81% | 254,832 | 1,151.4 | 928.1 – 1,503.6 | 998 Ruby Bolts | 337.62 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Mithril 2H Crossbow | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 1 | 13% / 87% | 203,177 | 918 | 739.9 – 1,193.9 | 999 Ruby Bolts | 211.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Mithril 2H Crossbow | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 1.6 | 11% / 82% | 257,971 | 1,165.6 | 939.6 – 1,521.8 | 998 Ruby Bolts | 344.16 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Mithril 2H Crossbow | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 1.5 | 7% / 88% | 315,046 | 1,423.5 | 1,147.5 – 1,851.8 | 998 Ruby Bolts | 433.46 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.059 | 0 – 0.078 | — | 9% / 86% |  |  | 719.1 – 1,193.3 | 0 Ruby Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.042 | 0 – 0.055 | — | 6% / 84% |  |  | 777.4 – 1,292.3 | 0 Ruby Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Mithril 2H Crossbow | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.4 | 6% / 89% | 213,359 | 964 | 776.9 – 1,252.1 | 1,000 Ruby Bolts | 246.51 | Storm Valley |
| Storm Elemental | 92 | Powerful | Mithril 2H Crossbow | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 1.7 | 8% / 85% | 173,459 | 783.7 | 631.8 – 1,019.7 | 998 Ruby Bolts | 142.24 | Storm Valley |
| Storm Fang | 92 | Powerful | Mithril 2H Crossbow | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.9 | 5% / 84% | 257,399 | 1,163 | 937.4 – 1,518.1 | 999 Ruby Bolts | 304.6 | Storm Valley |
| Storm Lynx | 92 | Powerful | Mithril 2H Crossbow | 0.06 | 0.059 – 0.062 | 0.049 – 0.069 | 1.3 | 6% / 89% | 240,896 | 1,088.4 | 877.3 – 1,413.9 | 999 Ruby Bolts | 272.56 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Mithril 2H Crossbow | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.9 | 5% / 88% | 281,468 | 1,271.8 | 1,025 – 1,653.8 | 999 Ruby Bolts | 388.62 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Mithril 2H Crossbow | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1 | 6% / 84% | 229,334 | 1,036.2 | 835.2 – 1,352.3 | 999 Ruby Bolts | 322.83 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Mithril 2H Crossbow | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 1.4 | 7% / 83% | 227,401 | 1,027.5 | 828.2 – 1,341.3 | 999 Ruby Bolts | 258.64 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.106 | 0 – 0.14 | — | 12% / 88% |  |  | 751.1 – 1,210.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.146 | 0 – 0.193 | — | 16% / 84% |  |  | 694.4 – 1,152.7 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Mithril 2H Crossbow | 0.082 | 0.081 – 0.085 | 0.067 – 0.096 | 1.6 | 8% / 86% | 265,064 | 1,197.6 | 965.4 – 1,558.1 | 998 Ruby Bolts | 357.77 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Mithril 2H Crossbow | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 0.5 | 6% / 84% | 208,121 | 940.3 | 757.9 – 1,227.4 | 999 Ruby Bolts | 249.75 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.091 | 0 – 0.119 | — | 12% / 83% |  |  | 740 – 1,229.3 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.128 | 0 – 0.168 | — | 15% / 87% |  |  | 752.9 – 1,221.9 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Mithril 2H Crossbow | 0 | 0 – 0.136 | 0 – 0.179 | — | 15% / 85% |  |  | 565 – 938.2 | 0 Ruby Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Mithril 2H Crossbow | 0.06 | 0.059 – 0.062 | 0.048 – 0.069 | 0.7 | 7% / 84% | 264,808 | 1,196.5 | 964.3 – 1,561.8 | 999 Ruby Bolts | 353.52 | Drowned Abyss |
| Drowned One | 95 | Powerful | Mithril 2H Crossbow | 0.133 | 0.131 – 0.138 | 0.108 – 0.155 | 1.9 | 13% / 86% | 252,651 | 1,141.5 | 920.3 – 1,485.5 | 998 Ruby Bolts | 316.46 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Mithril 2H Crossbow | 0.042 | 0.041 – 0.043 | 0.034 – 0.049 | 0.6 | 5% / 88% | 215,706 | 974.6 | 785.5 – 1,267.1 | 999 Ruby Bolts | 214.46 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Mithril 2H Crossbow | 0.132 | 0.129 – 0.136 | 0.107 – 0.152 | 1.5 | 13% / 86% | 220,794 | 997.6 | 804.2 – 1,297.8 | 998 Ruby Bolts | 278.37 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Mithril 2H Crossbow | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 0.1 | 7% / 88% | 136,289 | 615.8 | 496.2 – 800.4 | 1,000 Ruby Bolts | 140.62 | Kraken's Domain (dungeon) |

### Mốc 50

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Ironsteel Polearm | 0.71 | 0.681 – 0.815 | 0.536 – 2.614 | 456.1 | 91% / 3% | 21 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Ironsteel Polearm | 0.737 | 0.708 – 0.853 | 0.552 – 2.796 | 473.5 | 92% / 4% | 13 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Ironsteel Polearm | 0.704 | 0.676 – 0.808 | 0.532 – 2.315 | 452.4 | 9% / 3% | 447 | 1.6 | 1.2 – 2.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Ironsteel Polearm | 1.293 | 1.243 – 1.469 | 0.993 – 2.725 | 415.5 | 89% / 4% | 78 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Ironsteel Polearm | 1.351 | 1.294 – 1.538 | 1.029 – 2.95 | 434.2 | 91% / 5% | 33 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Ironsteel Polearm | 1.573 | 1.518 – 1.781 | 1.217 – 2.788 | 404.6 | 9% / 5% | 95 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Ironsteel Polearm | 1.589 | 1.537 – 1.785 | 1.27 – 2.64 | 340.5 | 84% / 58% | 2,407 | 8.8 | 6.7 – 12.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Ironsteel Polearm | 1.508 | 1.47 – 1.706 | 1.17 – 2.691 | 387.7 | 84% / 9% | 367 | 1.3 | 1 – 1.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Ironsteel Polearm | 1.927 | 1.868 – 2.158 | 1.522 – 2.99 | 353.9 | 87% / 7% | 210 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Ironsteel Polearm | 1.774 | 1.727 – 2.006 | 1.375 – 3.045 | 380 | 86% / 13% | 532 | 1.9 | 1.5 – 2.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Ironsteel Polearm | 2.602 | 2.554 – 2.789 | 2.156 – 3.248 | 209.1 | 84% / 11% | 715 | 2.6 | 2.1 – 3.4 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Ironsteel Polearm | 1.99 | 1.938 – 2.205 | 1.606 – 2.945 | 319.9 | 81% / 9% | 544 | 2 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Ironsteel Polearm | 1.569 | 1.535 – 1.74 | 1.266 – 2.345 | 288.2 | 7% / 75% | 7,657 | 28 | 21.7 – 37.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Ironsteel Polearm | 1.919 | 1.887 – 2.064 | 1.596 – 2.575 | 189.8 | 66% / 79% | 15,098 | 55.3 | 43.4 – 72.2 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Ironsteel Polearm | 2.276 | 2.231 – 2.519 | 1.834 – 3.226 | 292.7 | 79% / 24% | 4,542 | 16.6 | 12.9 – 22.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Ironsteel Polearm | 2.501 | 2.464 – 2.715 | 2.057 – 3.459 | 229.7 | 77% / 23% | 7,296 | 26.7 | 21 – 35.1 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Ironsteel Polearm | 2.53 | 2.49 – 2.721 | 2.09 – 3.253 | 216.9 | 77% / 15% | 2,231 | 8.2 | 6.4 – 10.7 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Ironsteel Polearm | 1.846 | 1.816 – 2.008 | 1.519 – 2.621 | 237.4 | 66% / 18% | 4,723 | 17.3 | 13.5 – 22.7 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Ironsteel Polearm | 1.525 | 1.507 – 1.601 | 1.266 – 1.796 | 65.4 | 45% / 85% | 28,366 | 103.8 | 83.5 – 134.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Ironsteel Polearm | 2.713 | 2.663 – 2.906 | 2.259 – 3.408 | 183.6 | 72% / 3% | 12,993 | 47.6 | 37.5 – 62 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Ironsteel Polearm | 1.391 | 1.376 – 1.469 | 1.154 – 1.705 | 99.4 | 39% / 85% | 31,022 | 113.6 | 90.1 – 145.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Ironsteel Polearm | 1.329 | 1.316 – 1.413 | 1.107 – 1.657 | 122 | 39% / 85% | 37,388 | 136.9 | 108.2 – 175.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Ironsteel Polearm | 2.236 | 2.199 – 2.431 | 1.837 – 3.108 | 239.6 | 71% / 34% | 9,980 | 36.5 | 28.4 – 48 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Ironsteel Polearm | 2.739 | 2.691 – 2.907 | 2.286 – 3.34 | 153.1 | 68% / 4% | 22,607 | 82.8 | 65.1 – 107.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Ironsteel Polearm | 2.769 | 2.728 – 2.944 | 2.307 – 3.433 | 148.3 | 7% / 41% | 16,746 | 61.3 | 48.4 – 79.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Ironsteel Polearm | 1.085 | 1.079 – 1.158 | 0.901 – 1.374 | 99.7 | 33% / 87% | 42,254 | 154.7 | 122.7 – 197.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Ironsteel Polearm | 1.905 | 1.883 – 2.01 | 1.578 – 2.313 | 98 | 48% / 25% | 9,949 | 36.4 | 28.9 – 46.9 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Ironsteel Polearm | 1.171 | 1.304 – 2.607 | 1.05 – 3.481 | 60.2 | 76% / 41% | 10,840 | 39.7 | 29.3 – 50.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Ironsteel Polearm | 1.502 | 1.485 – 1.588 | 1.246 – 1.809 | 71.5 | 37% / 29% | 22,879 | 83.8 | 67.1 – 109.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Ironsteel Polearm | 2.086 | 2.061 – 2.207 | 1.732 – 2.525 | 116.6 | 54% / 29% | 14,968 | 54.8 | 43.3 – 70.8 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Ironsteel Polearm | 2.565 | 2.52 – 2.699 | 2.122 – 3.074 | 109.9 | 65% / 28% | 16,425 | 60.1 | 47.5 – 77.6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Ironsteel Polearm | 0.411 | 0.433 – 0.48 | 0.355 – 1.106 | 17.6 | 27% / 88% | 53,215 | 194.8 | 155.9 – 253.7 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Ironsteel Polearm | 2.908 | 2.858 – 3.054 | 2.399 – 3.463 | 116.8 | 68% / 49% | 32,443 | 118.8 | 93.8 – 153.5 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Ironsteel Polearm | 1.435 | 1.423 – 1.521 | 1.194 – 1.718 | 61.5 | 35% / 31% | 23,423 | 85.7 | 69 – 111.2 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Ironsteel Polearm | 0.974 | 0.968 – 1.03 | 0.807 – 1.157 | 46.4 | 25% / 88% | 50,424 | 184.6 | 148.2 – 238.9 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Ironsteel Polearm | 2.754 | 2.713 – 2.926 | 2.286 – 3.347 | 136.2 | 67% / 48% | 21,877 | 80.1 | 63.4 – 103.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Ironsteel Polearm | 1.58 | 1.564 – 1.669 | 1.313 – 1.877 | 63.5 | 38% / 3% | 15,341 | 56.2 | 45.2 – 72.9 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Ironsteel Polearm | 2.743 | 2.701 – 2.899 | 2.278 – 3.311 | 117.6 | 65% / 5% | 25,791 | 94.4 | 74.6 – 122 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Ironsteel Polearm | 0.852 | 0.847 – 0.899 | 0.706 – 1.014 | 33.2 | 22% / 89% | 100,085 | 366.4 | 294.4 – 474.7 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Ironsteel Polearm | 2.255 | 2.226 – 2.343 | 1.849 – 2.613 | 35.4 | 57% / 63% | 42,115 | 154.2 | 123.8 – 202.3 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Ironsteel Polearm | 2.396 | 2.372 – 2.507 | 1.995 – 2.8 | 58.1 | 52% / 59% | 43,706 | 160 | 128.6 – 207.9 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Ironsteel Polearm | 1.574 | 1.555 – 1.658 | 1.305 – 1.877 | 72.3 | 38% / 31% | 22,637 | 82.9 | 66.4 – 108 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Ironsteel Polearm | 2.533 | 2.499 – 2.68 | 2.093 – 3.047 | 90.5 | 59% / 54% | 42,280 | 154.8 | 122.6 – 200.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Ironsteel Polearm | 1.147 | 1.208 – 1.363 | 0.999 – 2.93 | 59 | 65% / 53% | 45,051 | 164.9 | 125.5 – 214.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Ironsteel Polearm | 0.76 | 0.754 – 0.799 | 0.629 – 0.889 | 27.9 | 19% / 9% | 57,535 | 210.6 | 169.5 – 272.5 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Ironsteel Polearm | 0.535 | 0.588 – 2.21 | 0.479 – 2.85 | 19.1 | 63% / 34% | 16,206 | 59.3 | 45.2 – 76.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Ironsteel Polearm | 2.75 | 2.702 – 2.874 | 2.264 – 3.256 | 93 | 63% / 53% | 27,007 | 98.9 | 78.3 – 127.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Ironsteel Polearm | 1.811 | 1.793 – 1.898 | 1.508 – 2.127 | 61.3 | 43% / 35% | 26,131 | 95.7 | 76.9 – 124.1 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Ironsteel Polearm | 0.588 | 0.618 – 0.686 | 0.509 – 1.52 | 27 | 33% / 34% | 34,352 | 125.8 | 99.8 – 164.3 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Ironsteel Polearm | 2.452 | 2.42 – 2.57 | 2.032 – 2.885 | 75 | 55% / 63% | 51,800 | 189.6 | 151.6 – 247.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Ironsteel Polearm | 0.545 | 0.57 – 0.633 | 0.47 – 1.375 | 18.9 | 3% / 38% | 27,594 | 101 | 80.9 – 131.8 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Ironsteel Polearm | 1.366 | 1.354 – 1.437 | 1.133 – 1.615 | 48.8 | 32% / 36% | 26,180 | 95.8 | 77 – 125.2 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Ironsteel Polearm | 0.511 | 0.534 – 0.593 | 0.441 – 1.288 | 19.9 | 28% / 39% | 46,194 | 169.1 | 135.3 – 220.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Ironsteel Polearm | 1.817 | 1.796 – 1.898 | 1.498 – 2.111 | 36 | 43% / 43% | 35,344 | 129.4 | 103.9 – 169.8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Ironsteel Polearm | 2.621 | 2.587 – 2.743 | 2.172 – 3.076 | 74.9 | 59% / 59% | 52,201 | 191.1 | 152.8 – 249.2 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Ironsteel Polearm | 1.663 | 1.645 – 1.755 | 1.378 – 2.019 | 76.3 | 39% / 6% | 69,769 | 255.4 | 204 – 333.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Ironsteel Polearm | 1.164 | 1.155 – 1.222 | 0.962 – 1.363 | 32.5 | 27% / 42% | 35,443 | 129.8 | 104.3 – 170.2 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Ironsteel Polearm | 0.398 | 0.396 – 0.418 | 0.329 – 0.468 | 12.8 | 9% / 41% | 46,012 | 168.4 | 136.1 – 220.8 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Ironsteel Polearm | 0.293 | 0.307 – 0.34 | 0.252 – 0.72 | 10.8 | 17% / 9% | 110,768 | 405.5 | 327.2 – 521 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Ironsteel Polearm | 0.569 | 0.567 – 0.604 | 0.474 – 0.684 | 36.6 | 15% / 91% | 127,052 | 465.1 | 373.4 – 599.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Ironsteel Polearm | 0.059 | 0.066 – 0.94 | 0.053 – 1.238 | 1.6 | 29% / 9% | 69,392 | 254 | 202.6 – 324.7 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Ironsteel Polearm | 1.164 | 1.155 – 1.225 | 0.964 – 1.372 | 31.9 | 28% / 41% | 44,475 | 162.8 | 130.9 – 213.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Ironsteel Polearm | 1.769 | 1.75 – 1.851 | 1.457 – 2.06 | 30.7 | 39% / 68% | 78,374 | 286.9 | 230.7 – 375.9 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Ironsteel Polearm | 0.691 | 0.682 – 0.722 | 0.568 – 0.807 | 17.4 | 18% / 91% | 76,270 | 279.2 | 225.9 – 358.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Ironsteel Polearm | 1.878 | 1.86 – 1.973 | 1.558 – 2.213 | 50.3 | 42% / 62% | 74,736 | 273.6 | 219.8 – 357 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Ironsteel Polearm | 0.548 | 0.573 – 0.636 | 0.473 – 1.461 | 18.1 | 33% / 46% | 50,791 | 185.9 | 148.7 – 242.4 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Ironsteel Polearm | 1.847 | 1.827 – 1.933 | 1.519 – 2.148 | 41.7 | 41% / 67% | 73,736 | 269.9 | 216.7 – 353.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Ironsteel Polearm | 0.123 | 0.136 – 1.53 | 0.109 – 1.991 | 3 | 43% / 52% | 70,661 | 258.7 | 202.3 – 332.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Ironsteel Polearm | 0.575 | 0.567 – 0.599 | 0.469 – 0.67 | 9.2 | 15% / 91% | 120,215 | 440.1 | 355.4 – 565.4 |  | 3.19 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Ironsteel Polearm | 1.446 | 1.429 – 1.506 | 1.189 – 1.684 | 30.5 | 34% / 53% | 48,854 | 178.8 | 143.8 – 234.3 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Ironsteel Polearm | 0.467 | 0.515 – 2.252 | 0.417 – 2.932 | 10.9 | 59% / 69% | 63,339 | 231.9 | 179.6 – 298.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Ironsteel Polearm | 0.323 | 0.357 – 1.343 | 0.288 – 1.769 | 8.3 | 38% / 46% | 54,962 | 201.2 | 158.9 – 260.1 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Ironsteel Polearm | 0.168 | 0.186 – 0.624 | 0.149 – 0.826 | 3.4 | 2% / 91% | 135,609 | 496.4 | 399.7 – 636.1 |  | 3.66 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Ironsteel Polearm | 0.619 | 0.644 – 0.712 | 0.532 – 1.288 | 13 | 29% / 52% | 73,531 | 269.2 | 217.5 – 351.4 |  | 0.71 | Mausoleum |
| Phantasm Orb | 62 | Slash | Ironsteel Polearm | 0.312 | 0.323 – 0.357 | 0.269 – 0.622 | 6.6 | 15% / 91% | 137,822 | 504.5 | 406.8 – 649 |  | 5.71 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Ironsteel Polearm | 1.074 | 1.117 – 1.236 | 0.928 – 2.307 | 22.6 | 48% / 68% | 77,889 | 285.1 | 228.6 – 372.6 |  | 0.01 | Mausoleum |
| Sea Pegasus | 62 | Slash | Ironsteel Polearm | 0.563 | 0.555 – 0.588 | 0.461 – 0.657 | 12.1 | 15% / 91% | 126,190 | 461.9 | 373.3 – 593.3 |  | 7.2 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Ironsteel Polearm | 0.567 | 0.557 – 0.589 | 0.461 – 0.657 | 6.6 | 16% / 62% | 72,318 | 264.7 | 213.7 – 346.2 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Ironsteel Polearm | 0.675 | 0.666 – 0.707 | 0.553 – 0.791 | 12.8 | 16% / 58% | 93,725 | 343.1 | 277.3 – 449.8 |  | 1.8 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Ironsteel Polearm | 0.262 | 0.272 – 0.301 | 0.226 – 0.531 | 5.3 | 13% / 91% | 143,160 | 524.1 | 422.3 – 673.8 |  | 9.85 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Ironsteel Polearm | 0.884 | 0.876 – 0.926 | 0.728 – 1.035 | 18.9 | 21% / 50% | 73,298 | 268.3 | 217.2 – 351.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Ironsteel Polearm | 1.331 | 1.313 – 1.388 | 1.088 – 1.546 | 20.1 | 29% / 74% | 110,070 | 402.9 | 325.9 – 528.2 |  | 1.74 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Ironsteel Polearm | 1.652 | 1.633 – 1.723 | 1.361 – 1.924 | 30.3 | 37% / 73% | 111,184 | 407 | 327.3 – 533.1 |  | 3.7 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Ironsteel Polearm | 0.082 | 0.09 – 1.75 | 0.072 – 2.286 | 1.5 | 47% / 75% | 111,147 | 406.9 | 320.2 – 524.5 |  | 0.93 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Ironsteel Polearm | 1.651 | 1.631 – 1.721 | 1.356 – 1.925 | 28.7 | 37% / 74% | 106,822 | 391 | 314.6 – 511.7 |  | 0.9 | Desert Plains |
| Young Black Dragon | 66 | Slash | Ironsteel Polearm | 1.478 | 1.462 – 1.54 | 1.212 – 1.72 | 26 | 33% / 72% | 109,720 | 401.6 | 323.4 – 525.2 |  | 11.01 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Ironsteel Polearm | 0.609 | 0.6 – 0.635 | 0.497 – 0.71 | 9.9 | 15% / 58% | 88,232 | 323 | 260.9 – 422.6 |  | 12.46 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Ironsteel Polearm | 0.406 | 0.401 – 0.424 | 0.331 – 0.473 | 6.5 | 11% / 92% | 125,551 | 459.6 | 370.9 – 590.8 |  | 5.73 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Ironsteel Polearm | 0.597 | 0.589 – 0.623 | 0.486 – 0.693 | 8.9 | 15% / 6% | 110,193 | 403.4 | 325.7 – 527.5 |  | 12.44 | Desert Plains |
| Sea Drake | 70 | Slash | Ironsteel Polearm | 0.385 | 0.378 – 0.401 | 0.313 – 0.447 | 4.1 | 1% / 56% | 95,346 | 349 | 281.5 – 456.5 |  | 10.75 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Ironsteel Polearm | 0 | 0 – 1.4 | 0 – 1.843 | — | 42% / 63% |  |  | 260.6 – 428.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Ironsteel Polearm | 0.909 | 0.897 – 0.948 | 0.742 – 1.059 | 14.1 | 22% / 59% | 91,403 | 334.6 | 270.5 – 439.1 |  | 6.6 | Glowing Depths |
| Glowsquid | 72 | Slash | Ironsteel Polearm | 0.38 | 0.374 – 0.396 | 0.309 – 0.442 | 5.5 | 11% / 92% | 137,004 | 501.5 | 404.7 – 644.8 |  | 7.7 | Glowing Depths |
| Glowing Eel | 73 | Slash | Ironsteel Polearm | 1.18 | 1.161 – 1.23 | 0.964 – 1.37 | 16.3 | 3% / 6% | 99,363 | 363.7 | 294.2 – 477.6 |  | 9.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Ironsteel Polearm | 0.365 | 0.359 – 0.38 | 0.296 – 0.423 | 4.8 | 1% / 92% | 138,634 | 507.5 | 409.4 – 652.6 |  | 9.18 | Glowing Depths |
| Sand Drake | 73 | Slash | Ironsteel Polearm | 0.693 | 0.682 – 0.723 | 0.565 – 0.805 | 9.8 | 17% / 64% | 135,800 | 497.1 | 401.5 – 650.4 |  | 34.94 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Ironsteel Polearm | 0.338 | 0.332 – 0.352 | 0.274 – 0.392 | 3.5 | 1% / 92% | 141,693 | 518.7 | 418.3 – 667.1 |  | 11.76 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Ironsteel Polearm | 0 | 0 – 1.002 | 0 – 1.314 | — | 37% / 69% |  |  | 258.6 – 428.6 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Ironsteel Polearm | 0.311 | 0.307 – 0.325 | 0.253 – 0.361 | 4 | 9% / 92% | 167,896 | 614.6 | 495.7 – 790.4 |  | 42.79 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Ironsteel Polearm | 0.198 | 0.194 – 0.205 | 0.161 – 0.23 | 0.7 | 7% / 93% | 145,179 | 531.5 | 428.3 – 683.9 |  | 13.82 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Ironsteel Polearm | 0.966 | 0.948 – 1.002 | 0.787 – 1.12 | 9.6 | 23% / 79% | 142,177 | 520.5 | 420.3 – 680.8 |  | 25.15 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Ironsteel Polearm | 1.266 | 1.248 – 1.32 | 1.034 – 1.473 | 20.3 | 29% / 78% | 143,481 | 525.2 | 424.8 – 688.5 |  | 12.37 | Windy Plains |
| Sand Sentinel | 77 | Slash | Ironsteel Polearm | 0.177 | 0.183 – 0.202 | 0.152 – 0.313 | 2.5 | 8% / 92% | 186,168 | 681.5 | 548.8 – 876.7 |  | 68.86 | Sea of Sand |
| Wind Elemental | 78 | Slash | Ironsteel Polearm | 0.172 | 0.169 – 0.179 | 0.14 – 0.2 | 1.9 | 5% / 92% | 250,275 | 916.2 | 738.6 – 1,178.7 |  | 137 | Windy Plains |
| Baby Wurm | 79 | Slash | Ironsteel Polearm | 0 | 0 – 0.985 | 0 – 1.287 | — | 35% / 68% |  |  | 438.8 – 727.6 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Ironsteel Polearm | 0.207 | 0.214 – 0.236 | 0.178 – 0.37 | 3 | 1% / 92% | 169,388 | 620.1 | 499.2 – 797.6 |  | 44.87 | Dreary Barrens |
| Nightwing | 79 | Slash | Ironsteel Polearm | 0.827 | 0.912 – 1.775 | 0.739 – 2.336 | 11.9 | 5% / 77% | 127,245 | 465.8 | 375.1 – 606.2 |  | 20.27 | Dreary Barrens |
| Vampire | 79 | Slash | Ironsteel Polearm | 0.535 | 0.527 – 0.558 | 0.435 – 0.622 | 7.8 | 14% / 65% | 111,268 | 407.3 | 328.8 – 532.5 |  | 22.61 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Ironsteel Polearm | 0.247 | 0.242 – 0.256 | 0.2 – 0.286 | 2.1 | 8% / 93% | 215,380 | 788.4 | 635.6 – 1,014.3 |  | 108.23 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Ironsteel Polearm | 1.029 | 1.011 – 1.069 | 0.838 – 1.193 | 8.8 | 26% / 8% | 154,856 | 566.9 | 457.7 – 741.2 |  | 58.49 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Ironsteel Polearm | 0.53 | 0.521 – 0.552 | 0.431 – 0.616 | 4.5 | 15% / 85% | 203,917 | 746.5 | 602.2 – 973.1 |  | 90.35 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Ironsteel Polearm | 0.571 | 0.63 – 1.77 | 0.508 – 2.32 | 8 | 49% / 77% | 160,203 | 586.5 | 471.1 – 763.3 |  | 31.69 | Dreary Barrens |
| Moongazer | 81 | Slash | Ironsteel Polearm | 0.184 | 0.19 – 0.205 | 0.159 – 0.272 | 1.6 | 7% / 93% | 108,251 | 396.3 | 319.3 – 509.8 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Ironsteel Polearm | 0.586 | 0.577 – 0.611 | 0.476 – 0.681 | 6 | 15% / 81% | 190,916 | 698.9 | 564 – 914.1 |  | 64.15 | Windy Plains |
| Elder Vampire | 82 | Slash | Ironsteel Polearm | 0.487 | 0.48 – 0.508 | 0.396 – 0.565 | 5.2 | 13% / 66% | 173,158 | 633.9 | 511.4 – 829.2 |  | 88.51 | Dreary Barrens |
| Scar Golem | 82 | Slash | Ironsteel Polearm | 0 | 0 – 1.006 | 0 – 1.33 | — | 33% / 69% |  |  | 375.1 – 620.5 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Ironsteel Polearm | 0.709 | 0.696 – 0.737 | 0.576 – 0.822 | 6.5 | 2% / 69% | 159,663 | 584.5 | 471.7 – 764.4 |  | 93.84 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Ironsteel Polearm | 0.015 | 0.017 – 0.414 | 0.013 – 0.523 | 0.1 | 17% / 72% | 169,196 | 619.4 | 498.4 – 809.2 |  | 86.62 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Ironsteel Polearm | 0.143 | 0.145 – 0.157 | 0.123 – 0.187 | 0.7 | 6% / 93% | 231,139 | 846.1 | 681.9 – 1,086.7 |  | 146.68 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Ironsteel Polearm | 0.173 | 0.18 – 0.198 | 0.149 – 0.298 | 2.3 | 8% / 92% | 213,751 | 782.5 | 630.2 – 1,006.6 |  | 115.89 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Ironsteel Polearm | 0.161 | 0.157 – 0.167 | 0.13 – 0.186 | 1.5 | 5% / 93% | 277,135 | 1,014.5 | 817.8 – 1,305.3 |  | 187.21 | Windy Plains |
| Black Dragon | 85 | Slash | Ironsteel Polearm | 0.725 | 0.712 – 0.754 | 0.59 – 0.841 | 6.3 | 19% / 82% | 183,176 | 670.5 | 541.1 – 875.5 |  | 101.63 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Ironsteel Polearm | 0.658 | 0.645 – 0.683 | 0.535 – 0.764 | 5.5 | 17% / 81% | 219,030 | 801.8 | 646.9 – 1,048.8 |  | 108.23 | Windy Plains |
| Blood Imp | 86 | Slash | Ironsteel Polearm | 0.318 | 0.312 – 0.331 | 0.258 – 0.369 | 2.8 | 9% / 71% | 161,047 | 589.5 | 475.4 – 770.4 |  | 52.85 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Ironsteel Polearm | 0.189 | 0.185 – 0.196 | 0.153 – 0.219 | 1.6 | 6% / 93% | 233,288 | 854 | 688.4 – 1,098.7 |  | 162.61 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Ironsteel Polearm | 0.614 | 0.602 – 0.637 | 0.499 – 0.712 | 4.8 | 18% / 71% | 170,552 | 624.3 | 503.7 – 816.9 |  | 109.07 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Ironsteel Polearm | 0.326 | 0.32 – 0.338 | 0.265 – 0.378 | 2.5 | 1% / 7% | 180,084 | 659.2 | 531.5 – 861.2 |  | 104.99 | Bloodlands |
| Emerald Dragon | 88 | Slash | Ironsteel Polearm | 0.646 | 0.633 – 0.67 | 0.525 – 0.749 | 4.8 | 18% / 82% | 191,593 | 701.4 | 565.8 – 915.7 |  | 114.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Ironsteel Polearm | 0.306 | 0.3 – 0.318 | 0.248 – 0.355 | 2 | 9% / 71% | 185,542 | 679.2 | 547.6 – 887.1 |  | 122.3 | Bloodlands |
| Drowned Crewman | 89 | Slash | Ironsteel Polearm | 0.392 | 0.385 – 0.406 | 0.319 – 0.455 | 3.2 | 12% / 67% | 186,717 | 683.5 | 551.2 – 893.4 |  | 127.55 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Ironsteel Polearm | 0.781 | 0.766 – 0.812 | 0.635 – 0.907 | 5.2 | 22% / 82% | 205,735 | 753.1 | 607.6 – 983.3 |  | 123.85 | Bloodlands |
| Blood Summoner | 90 | Slash | Ironsteel Polearm | 0.166 | 0.162 – 0.172 | 0.135 – 0.192 | 1.1 | 6% / 93% | 257,519 | 942.7 | 759.8 – 1,212.1 |  | 187.85 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Ironsteel Polearm | 0.929 | 0.911 – 0.965 | 0.756 – 1.077 | 7.4 | 26% / 79% | 192,303 | 704 | 568.2 – 920.4 |  | 126 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Ironsteel Polearm | 0.524 | 0.513 – 0.542 | 0.425 – 0.608 | 1 | 16% / 85% | 192,387 | 704.3 | 567.6 – 918.6 |  | 116.45 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Ironsteel Polearm | 0.224 | 0.22 – 0.232 | 0.182 – 0.26 | 1.7 | 8% / 93% | 258,875 | 947.7 | 764 – 1,219.2 |  | 203.21 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Ironsteel Polearm | 0.363 | 0.358 – 0.379 | 0.295 – 0.422 | 2.8 | 11% / 68% | 197,100 | 721.5 | 581.8 – 942.8 |  | 145.11 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Ironsteel Polearm | 0.288 | 0.282 – 0.298 | 0.234 – 0.334 | 1 | 11% / 93% | 226,643 | 829.7 | 668.7 – 1,063.2 |  | 137.29 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Ironsteel Polearm | 0.461 | 0.452 – 0.48 | 0.374 – 0.535 | 3.4 | 14% / 7% | 205,107 | 750.8 | 605.5 – 981.5 |  | 153.2 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Ironsteel Polearm | 0.765 | 0.751 – 0.796 | 0.623 – 0.888 | 6.7 | 2% / 83% | 269,728 | 987.4 | 796.9 – 1,289.2 |  | 213.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Ironsteel Polearm | 0 | 0 – 0.626 | 0 – 0.822 | — | 25% / 77% |  |  | 479.9 – 797.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Ironsteel Polearm | 0 | 0 – 0.456 | 0 – 0.598 | — | 16% / 73% |  |  | 505.1 – 838.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Ironsteel Polearm | 0.573 | 0.561 – 0.594 | 0.465 – 0.665 | 1.8 | 16% / 83% | 183,008 | 669.9 | 540.1 – 874.8 |  | 103.11 | Storm Valley |
| Storm Elemental | 92 | Slash | Ironsteel Polearm | 0.18 | 0.177 – 0.187 | 0.146 – 0.209 | 1.5 | 6% / 93% | 195,534 | 715.8 | 577 – 919.7 |  | 82.56 | Storm Valley |
| Storm Fang | 92 | Slash | Ironsteel Polearm | 0.281 | 0.276 – 0.292 | 0.229 – 0.327 | 2.4 | 8% / 74% | 207,017 | 757.8 | 611 – 990 |  | 123.89 | Storm Valley |
| Storm Lynx | 92 | Slash | Ironsteel Polearm | 0.626 | 0.616 – 0.652 | 0.509 – 0.727 | 5.8 | 16% / 83% | 205,660 | 752.9 | 607.5 – 983 |  | 110.37 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Ironsteel Polearm | 0.749 | 0.736 – 0.779 | 0.609 – 0.869 | 6.2 | 2% / 82% | 239,755 | 877.7 | 708.3 – 1,145.9 |  | 191.15 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Ironsteel Polearm | 0.545 | 0.534 – 0.564 | 0.443 – 0.632 | 4.6 | 16% / 74% | 184,634 | 675.9 | 545.2 – 884.3 |  | 156.96 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Ironsteel Polearm | 0.299 | 0.294 – 0.312 | 0.243 – 0.347 | 2.6 | 9% / 72% | 181,725 | 665.2 | 536.4 – 869.2 |  | 101.26 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Ironsteel Polearm | 0.039 | 0.043 – 1.013 | 0.035 – 1.34 | 0.4 | 32% / 82% | 183,354 | 671.2 | 539.6 – 873.6 |  | 123.31 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Ironsteel Polearm | 0 | 0 – 0.335 | 0 – 0.441 | — | 13% / 93% |  |  | 640.1 – 1,018.8 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Ironsteel Polearm | 0.172 | 0.168 – 0.178 | 0.139 – 0.199 | 1.4 | 6% / 93% | 297,578 | 1,089.3 | 878.1 – 1,398.9 |  | 265.77 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Ironsteel Polearm | 0.508 | 0.498 – 0.526 | 0.413 – 0.59 | 2.6 | 16% / 74% | 167,534 | 613.3 | 494.5 – 801.3 |  | 103 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Ironsteel Polearm | 0 | 0 – 0.902 | 0 – 1.182 | — | 31% / 72% |  |  | 473.3 – 783.6 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Ironsteel Polearm | 0 | 0 – 1.192 | 0 – 1.563 | — | 38% / 82% |  |  | 518.1 – 856.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Ironsteel Polearm | 0 | 0 – 0.311 | 0 – 0.41 | — | 12% / 93% |  |  | 519.2 – 826.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Ironsteel Polearm | 0.273 | 0.268 – 0.284 | 0.222 – 0.317 | 1.4 | 9% / 73% | 213,257 | 780.7 | 629.3 – 1,019.5 |  | 160.15 | Drowned Abyss |
| Drowned One | 95 | Slash | Ironsteel Polearm | 0.146 | 0.143 – 0.151 | 0.118 – 0.169 | 0.9 | 5% / 93% | 284,236 | 1,040.5 | 838.6 – 1,335.6 |  | 227.97 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Ironsteel Polearm | 0.699 | 0.686 – 0.726 | 0.568 – 0.811 | 4.2 | 2% / 83% | 184,748 | 676.3 | 545.5 – 882.9 |  | 75.19 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Ironsteel Polearm | 0.145 | 0.142 – 0.15 | 0.118 – 0.168 | 0.7 | 5% / 93% | 247,807 | 907.1 | 731.1 – 1,164.1 |  | 200.48 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Ironsteel Polearm | 0.129 | 0.126 – 0.133 | 0.105 – 0.149 | 0.1 | 5% / 93% | 150,110 | 549.5 | 442.8 – 703 |  | 89.19 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Adamant Mallet | 0.984 | 0.941 – 1.124 | 0.746 – 3.905 | 442.8 | 92% / 3% | 22 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Adamant Mallet | 0.991 | 0.949 – 1.134 | 0.75 – 4.257 | 445.7 | 92% / 4% | 14 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Adamant Mallet | 0.951 | 0.912 – 1.08 | 0.725 – 3.512 | 428.1 | 9% / 3% | 468 | 1.7 | 1.3 – 2.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Adamant Mallet | 1.78 | 1.717 – 2.01 | 1.38 – 4.125 | 400.5 | 9% / 4% | 80 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Adamant Mallet | 1.831 | 1.76 – 2.069 | 1.409 – 4.465 | 412 | 91% / 5% | 34 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Adamant Mallet | 2.117 | 2.058 – 2.384 | 1.641 – 4.179 | 381 | 88% / 5% | 99 | 0.4 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Adamant Mallet | 2.326 | 2.253 – 2.598 | 1.845 – 3.892 | 348.9 | 87% / 58% | 2,375 | 8.7 | 6.6 – 12 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Adamant Mallet | 2.109 | 2.054 – 2.385 | 1.635 – 4.081 | 379.6 | 87% / 9% | 372 | 1.4 | 1 – 1.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Adamant Mallet | 2.605 | 2.524 – 2.922 | 2.092 – 4.335 | 335 | 84% / 7% | 216 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Adamant Mallet | 2.422 | 2.353 – 2.724 | 1.904 – 4.529 | 363.2 | 86% / 13% | 547 | 2 | 1.5 – 2.8 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Adamant Mallet | 3.472 | 3.413 – 3.731 | 2.888 – 4.477 | 195.3 | 79% / 11% | 727 | 2.7 | 2.1 – 3.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Adamant Mallet | 2.746 | 2.681 – 3.072 | 2.222 – 4.288 | 308.9 | 81% / 9% | 553 | 2 | 1.6 – 2.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Adamant Mallet | 2.466 | 2.403 – 2.759 | 1.991 – 3.745 | 317 | 8% / 75% | 7,338 | 26.9 | 20.8 – 36.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Adamant Mallet | 2.722 | 2.675 – 2.933 | 2.264 – 3.699 | 188.5 | 66% / 79% | 15,123 | 55.4 | 43.5 – 72.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Adamant Mallet | 3.191 | 3.122 – 3.526 | 2.575 – 4.716 | 287.2 | 8% / 24% | 4,578 | 16.8 | 13 – 22.3 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Adamant Mallet | 3.566 | 3.511 – 3.87 | 2.932 – 4.877 | 229.2 | 75% / 23% | 7,300 | 26.7 | 21 – 35.1 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Adamant Mallet | 3.75 | 3.69 – 4.063 | 3.088 – 5.037 | 225 | 83% / 15% | 2,208 | 8.1 | 6.4 – 10.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Adamant Mallet | 2.973 | 2.909 – 3.255 | 2.412 – 4.26 | 267.6 | 76% / 18% | 4,531 | 16.6 | 12.9 – 21.9 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Adamant Mallet | 2.12 | 2.099 – 2.238 | 1.762 – 2.51 | 63.6 | 44% / 85% | 28,421 | 104 | 83.7 – 134.8 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Adamant Mallet | 3.511 | 3.461 – 3.756 | 2.927 – 4.472 | 166.3 | 64% / 3% | 13,275 | 48.6 | 38 – 63.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Adamant Mallet | 3.004 | 2.956 – 3.194 | 2.505 – 3.732 | 150.2 | 63% / 85% | 29,232 | 107 | 84.4 – 138.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Adamant Mallet | 2.689 | 2.651 – 2.894 | 2.248 – 3.599 | 172.8 | 63% / 85% | 35,175 | 128.8 | 100.8 – 167.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Adamant Mallet | 2.873 | 2.832 – 3.119 | 2.373 – 4.128 | 215.5 | 63% / 34% | 10,304 | 37.7 | 29.7 – 49.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Adamant Mallet | 4.022 | 3.952 – 4.274 | 3.361 – 4.915 | 157.4 | 69% / 4% | 22,490 | 82.3 | 64.6 – 107 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Adamant Mallet | 3.876 | 3.815 – 4.116 | 3.226 – 4.77 | 145.3 | 67% / 41% | 16,806 | 61.5 | 48.6 – 79.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Adamant Mallet | 2.476 | 2.442 – 2.652 | 2.07 – 3.237 | 159.2 | 56% / 87% | 39,400 | 144.2 | 113.1 – 183.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Adamant Mallet | 3.59 | 3.545 – 3.809 | 2.985 – 4.394 | 129.2 | 66% / 25% | 9,597 | 35.1 | 27.8 – 45.5 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Adamant Mallet | 2.001 | 2.237 – 3.848 | 1.805 – 5.128 | 72 | 77% / 41% | 10,701 | 39.2 | 28.9 – 49.9 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Adamant Mallet | 3.241 | 3.205 – 3.422 | 2.691 – 3.961 | 108 | 58% / 29% | 21,961 | 80.4 | 63.5 – 103.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Adamant Mallet | 3.557 | 3.504 – 3.782 | 2.956 – 4.321 | 139.2 | 66% / 29% | 14,576 | 53.4 | 42.2 – 69.2 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Adamant Mallet | 4.79 | 4.704 – 5.062 | 3.982 – 5.692 | 143.7 | 89% / 28% | 15,788 | 57.8 | 45.7 – 75.5 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Adamant Mallet | 0.982 | 1.037 – 1.159 | 0.853 – 2.778 | 29.5 | 48% / 88% | 52,562 | 192.4 | 151 – 249.8 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Adamant Mallet | 3.675 | 3.618 – 3.879 | 3.048 – 4.413 | 103.4 | 59% / 49% | 32,948 | 120.6 | 95.4 – 155.5 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Adamant Mallet | 2.008 | 1.991 – 2.129 | 1.672 – 2.403 | 60.2 | 33% / 31% | 23,455 | 85.9 | 69 – 111.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Adamant Mallet | 2.432 | 2.404 – 2.569 | 2.011 – 2.919 | 81.1 | 46% / 88% | 48,552 | 177.7 | 141.6 – 228.2 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Adamant Mallet | 3.482 | 3.442 – 3.691 | 2.901 – 4.245 | 120.5 | 58% / 48% | 22,282 | 81.6 | 64.5 – 105.4 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Adamant Mallet | 3.405 | 3.356 – 3.575 | 2.807 – 4.055 | 95.8 | 59% / 3% | 14,801 | 54.2 | 43 – 69.8 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Adamant Mallet | 3.332 | 3.295 – 3.519 | 2.765 – 4.079 | 100 | 55% / 5% | 26,317 | 96.3 | 76.4 – 124.2 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Adamant Mallet | 1.183 | 1.179 – 1.251 | 0.979 – 1.418 | 32.3 | 21% / 89% | 100,186 | 366.8 | 294.8 – 475 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Adamant Mallet | 2.446 | 2.42 – 2.553 | 2.014 – 2.855 | 26.9 | 43% / 63% | 42,493 | 155.6 | 125.2 – 203.3 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Adamant Mallet | 3.625 | 3.588 – 3.793 | 3.017 – 4.244 | 61.6 | 54% / 59% | 43,543 | 159.4 | 128.2 – 206.8 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Adamant Mallet | 2.144 | 2.122 – 2.269 | 1.781 – 2.592 | 68.9 | 36% / 31% | 22,720 | 83.2 | 66.7 – 108.2 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Adamant Mallet | 3.818 | 3.765 – 4.026 | 3.159 – 4.579 | 95.5 | 61% / 54% | 42,044 | 153.9 | 122 – 198.2 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Adamant Mallet | 1.308 | 1.383 – 1.567 | 1.144 – 3.657 | 47.1 | 55% / 53% | 45,633 | 167.1 | 127.6 – 218.1 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Adamant Mallet | 1.951 | 1.939 – 2.069 | 1.619 – 2.332 | 50.2 | 36% / 9% | 56,192 | 205.7 | 165.3 – 266 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Adamant Mallet | 1.146 | 1.274 – 3.575 | 1.026 – 4.633 | 28.6 | 71% / 34% | 16,045 | 58.7 | 44.5 – 75.3 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Adamant Mallet | 3.708 | 3.651 – 3.884 | 3.058 – 4.393 | 87.8 | 58% / 53% | 27,166 | 99.5 | 78.9 – 128.9 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Adamant Mallet | 3.377 | 3.337 – 3.545 | 2.793 – 4.031 | 80 | 58% / 35% | 25,600 | 93.7 | 74.7 – 122.2 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Adamant Mallet | 0.742 | 0.787 – 0.893 | 0.642 – 2.075 | 23.8 | 32% / 34% | 34,466 | 126.2 | 100.2 – 164.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Adamant Mallet | 2.655 | 2.632 – 2.811 | 2.209 – 3.161 | 56.9 | 41% / 63% | 52,839 | 193.4 | 155.5 – 251.6 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Adamant Mallet | 1.189 | 1.251 – 1.389 | 1.03 – 3.184 | 28.9 | 49% / 38% | 27,308 | 100 | 79.1 – 130.5 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Adamant Mallet | 1.883 | 1.872 – 1.991 | 1.56 – 2.236 | 47.1 | 31% / 36% | 26,229 | 96 | 77.1 – 125.6 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Adamant Mallet | 1.123 | 1.181 – 1.302 | 0.974 – 2.993 | 30.6 | 47% / 39% | 45,680 | 167.2 | 131.5 – 218.3 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Adamant Mallet | 1.595 | 1.582 – 1.673 | 1.316 – 1.865 | 22.1 | 26% / 43% | 35,862 | 131.3 | 106 – 171.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Adamant Mallet | 3.439 | 3.4 – 3.623 | 2.851 – 4.063 | 68.8 | 54% / 59% | 52,552 | 192.4 | 154.4 – 250.3 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Adamant Mallet | 1.702 | 1.69 – 1.805 | 1.421 – 2.072 | 54.7 | 27% / 6% | 71,439 | 261.5 | 210.2 – 340.6 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Adamant Mallet | 2.698 | 2.675 – 2.839 | 2.241 – 3.186 | 52.8 | 45% / 42% | 34,687 | 127 | 102 – 165.6 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Adamant Mallet | 0.891 | 0.884 – 0.935 | 0.737 – 1.043 | 20.1 | 14% / 41% | 45,668 | 167.2 | 135.2 – 219.2 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Adamant Mallet | 0.724 | 0.759 – 0.842 | 0.625 – 1.9 | 18.6 | 32% / 9% | 109,872 | 402.2 | 321.8 – 518.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Adamant Mallet | 0.769 | 0.767 – 0.821 | 0.64 – 0.944 | 34.6 | 15% / 91% | 127,318 | 466.1 | 374.4 – 601.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Adamant Mallet | 0.305 | 0.338 – 2.287 | 0.272 – 2.997 | 5.7 | 5% / 9% | 69,099 | 252.9 | 197.8 – 322.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Adamant Mallet | 1.624 | 1.611 – 1.708 | 1.344 – 1.907 | 31.1 | 26% / 41% | 44,510 | 162.9 | 131 – 213.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Adamant Mallet | 2.726 | 2.695 – 2.845 | 2.245 – 3.171 | 33.2 | 41% / 68% | 78,174 | 286.2 | 230 – 375.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Adamant Mallet | 0.947 | 0.939 – 0.993 | 0.782 – 1.11 | 16.7 | 17% / 91% | 76,326 | 279.4 | 226 – 358.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Adamant Mallet | 2.367 | 2.345 – 2.489 | 1.96 – 2.774 | 44.4 | 36% / 62% | 75,213 | 275.3 | 221.1 – 360.4 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Adamant Mallet | 1.05 | 1.101 – 1.218 | 0.908 – 3.004 | 24.2 | 47% / 46% | 50,465 | 184.7 | 146.2 – 241 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Adamant Mallet | 2.788 | 2.763 – 2.933 | 2.309 – 3.272 | 44 | 43% / 67% | 73,551 | 269.2 | 216.2 – 352.5 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Adamant Mallet | 0.449 | 0.496 – 2.884 | 0.4 – 3.769 | 7.8 | 57% / 52% | 70,319 | 257.4 | 199.6 – 330.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Adamant Mallet | 1.573 | 1.55 – 1.64 | 1.286 – 1.827 | 17.7 | 29% / 91% | 119,168 | 436.2 | 353 – 559.7 |  | 3.16 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Adamant Mallet | 1.241 | 1.23 – 1.3 | 1.021 – 1.452 | 18.3 | 2% / 53% | 49,480 | 181.1 | 146.6 – 237.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Adamant Mallet | 0.968 | 1.074 – 3.354 | 0.867 – 4.383 | 15.8 | 61% / 69% | 63,018 | 230.7 | 179.2 – 297.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Adamant Mallet | 0.606 | 0.672 – 1.892 | 0.541 – 2.485 | 10.9 | 37% / 46% | 54,815 | 200.7 | 159.1 – 259.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Adamant Mallet | 0.574 | 0.633 – 1.618 | 0.511 – 2.13 | 8.2 | 35% / 91% | 134,948 | 494 | 398.2 – 632.7 |  | 3.64 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Adamant Mallet | 1.204 | 1.257 – 1.387 | 1.039 – 2.647 | 17.8 | 41% / 52% | 73,172 | 267.9 | 215 – 349.9 |  | 0.71 | Mausoleum |
| Phantasm Orb | 62 | Crush | Adamant Mallet | 0.406 | 0.42 – 0.468 | 0.35 – 0.865 | 6 | 15% / 91% | 137,905 | 504.8 | 407 – 649.8 |  | 5.72 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Adamant Mallet | 1.062 | 1.106 – 1.225 | 0.914 – 2.447 | 15.7 | 35% / 68% | 78,455 | 287.2 | 231 – 374.9 |  | 0.01 | Mausoleum |
| Sea Pegasus | 62 | Crush | Adamant Mallet | 0.774 | 0.766 – 0.811 | 0.634 – 0.909 | 11.6 | 14% / 91% | 126,249 | 462.2 | 373.5 – 593.6 |  | 7.21 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Adamant Mallet | 1.41 | 1.388 – 1.468 | 1.149 – 1.635 | 11.5 | 28% / 62% | 71,954 | 263.4 | 212.9 – 345 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Adamant Mallet | 1.679 | 1.659 – 1.757 | 1.385 – 1.961 | 22.2 | 28% / 58% | 92,810 | 339.8 | 274.3 – 445 |  | 1.79 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Adamant Mallet | 0.668 | 0.694 – 0.77 | 0.575 – 1.436 | 9.4 | 24% / 91% | 142,555 | 521.9 | 421.4 – 670.3 |  | 9.81 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Adamant Mallet | 1.232 | 1.22 – 1.291 | 1.014 – 1.442 | 18.5 | 2% / 50% | 73,333 | 268.4 | 217.2 – 352.2 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Adamant Mallet | 2.034 | 2.007 – 2.12 | 1.663 – 2.368 | 21.5 | 31% / 74% | 109,910 | 402.4 | 325 – 527.1 |  | 1.74 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Adamant Mallet | 1.694 | 1.679 – 1.776 | 1.397 – 1.98 | 21.8 | 26% / 73% | 112,186 | 410.7 | 331.7 – 538 |  | 3.73 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Adamant Mallet | 0.297 | 0.328 – 2.668 | 0.264 – 3.502 | 3.9 | 5% / 75% | 110,880 | 405.9 | 318.9 – 523.4 |  | 0.93 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Adamant Mallet | 1.693 | 1.675 – 1.771 | 1.395 – 1.978 | 20.6 | 26% / 74% | 107,730 | 394.4 | 318.8 – 516.9 |  | 0.9 | Desert Plains |
| Young Black Dragon | 66 | Crush | Adamant Mallet | 2.231 | 2.209 – 2.342 | 1.841 – 2.607 | 27.5 | 35% / 72% | 109,550 | 401 | 322.8 – 524.3 |  | 11 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Adamant Mallet | 0.839 | 0.828 – 0.876 | 0.687 – 0.979 | 9.6 | 14% / 58% | 88,264 | 323.1 | 260.9 – 422.7 |  | 12.46 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Adamant Mallet | 1.114 | 1.099 – 1.162 | 0.909 – 1.299 | 12.5 | 21% / 92% | 124,778 | 456.8 | 369.1 – 584.4 |  | 5.7 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Adamant Mallet | 0.813 | 0.802 – 0.849 | 0.666 – 0.948 | 8.5 | 14% / 6% | 110,240 | 403.6 | 325.8 – 527.5 |  | 12.45 | Desert Plains |
| Sea Drake | 70 | Crush | Adamant Mallet | 0.535 | 0.524 – 0.556 | 0.434 – 0.62 | 3.9 | 9% / 56% | 95,357 | 349.1 | 281.6 – 456.5 |  | 10.75 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Adamant Mallet | 0.02 | 0.022 – 1.295 | 0.018 – 1.712 | 0.2 | 26% / 63% | 93,961 | 344 | 276.5 – 447.1 |  | 14.38 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Adamant Mallet | 1.908 | 1.881 – 1.989 | 1.563 – 2.221 | 20.7 | 33% / 59% | 90,779 | 332.3 | 268.6 – 435.5 |  | 6.56 | Glowing Depths |
| Glowsquid | 72 | Crush | Adamant Mallet | 1.044 | 1.028 – 1.089 | 0.851 – 1.214 | 10.7 | 2% / 92% | 136,284 | 498.9 | 403.1 – 639.4 |  | 7.66 | Glowing Depths |
| Glowing Eel | 73 | Crush | Adamant Mallet | 1.026 | 1.011 – 1.07 | 0.836 – 1.193 | 9.9 | 18% / 6% | 100,021 | 366.1 | 295.7 – 479.1 |  | 9.48 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Adamant Mallet | 1.005 | 0.99 – 1.047 | 0.818 – 1.166 | 9.2 | 2% / 92% | 138,003 | 505.2 | 408 – 648.3 |  | 9.14 | Glowing Depths |
| Sand Drake | 73 | Crush | Adamant Mallet | 1.476 | 1.458 – 1.54 | 1.206 – 1.723 | 14.6 | 26% / 64% | 135,127 | 494.7 | 400 – 649.3 |  | 34.77 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Adamant Mallet | 0.938 | 0.922 – 0.975 | 0.763 – 1.088 | 6.8 | 19% / 92% | 141,218 | 517 | 417.2 – 664.5 |  | 11.72 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Adamant Mallet | 0 | 0 – 0.901 | 0 – 1.181 | — | 23% / 69% |  |  | 259.2 – 430.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Adamant Mallet | 0.433 | 0.427 – 0.452 | 0.352 – 0.504 | 3.9 | 8% / 92% | 167,914 | 614.7 | 495.8 – 790.5 |  | 42.79 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Adamant Mallet | 0.568 | 0.557 – 0.589 | 0.461 – 0.659 | 1.4 | 13% / 93% | 145,078 | 531.1 | 428.1 – 683.3 |  | 13.81 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Adamant Mallet | 1.474 | 1.451 – 1.532 | 1.201 – 1.709 | 10.2 | 25% / 79% | 142,082 | 520.1 | 420.1 – 680.7 |  | 25.13 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Adamant Mallet | 1.547 | 1.527 – 1.614 | 1.267 – 1.804 | 17.4 | 24% / 78% | 143,920 | 526.8 | 426.3 – 691.5 |  | 12.4 | Windy Plains |
| Sand Sentinel | 77 | Crush | Adamant Mallet | 0.232 | 0.24 – 0.267 | 0.2 – 0.433 | 2.2 | 8% / 92% | 186,206 | 681.6 | 548.8 – 876.9 |  | 68.87 | Sea of Sand |
| Wind Elemental | 78 | Crush | Adamant Mallet | 0.501 | 0.493 – 0.522 | 0.407 – 0.582 | 3.9 | 1% / 92% | 249,763 | 914.3 | 737.4 – 1,175.8 |  | 136.72 | Windy Plains |
| Baby Wurm | 79 | Crush | Adamant Mallet | 0 | 0 – 0.888 | 0 – 1.164 | — | 21% / 68% |  |  | 439.7 – 729.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Adamant Mallet | 0.271 | 0.281 – 0.312 | 0.234 – 0.513 | 2.7 | 9% / 92% | 169,430 | 620.2 | 499.3 – 797.8 |  | 44.89 | Dreary Barrens |
| Nightwing | 79 | Crush | Adamant Mallet | 1.057 | 1.167 – 1.973 | 0.944 – 2.597 | 10.7 | 38% / 77% | 127,411 | 466.4 | 376.9 – 609.1 |  | 20.3 | Dreary Barrens |
| Vampire | 79 | Crush | Adamant Mallet | 1.329 | 1.311 – 1.385 | 1.085 – 1.544 | 13.6 | 23% / 65% | 110,608 | 404.9 | 327.3 – 531.1 |  | 22.48 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Adamant Mallet | 0.344 | 0.337 – 0.357 | 0.279 – 0.399 | 2.1 | 7% / 93% | 215,391 | 788.5 | 635.7 – 1,014.4 |  | 108.24 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Adamant Mallet | 1.052 | 1.033 – 1.094 | 0.856 – 1.22 | 6.3 | 18% / 8% | 155,256 | 568.3 | 458.7 – 743.3 |  | 58.64 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Adamant Mallet | 1.148 | 1.128 – 1.193 | 0.934 – 1.331 | 6.9 | 22% / 85% | 203,428 | 744.7 | 601 – 970.7 |  | 90.13 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Adamant Mallet | 0.917 | 1.012 – 2.234 | 0.817 – 2.941 | 9 | 43% / 77% | 160,040 | 585.9 | 473 – 763.6 |  | 31.66 | Dreary Barrens |
| Moongazer | 81 | Crush | Adamant Mallet | 0.245 | 0.254 – 0.278 | 0.211 – 0.377 | 1.5 | 7% / 93% | 108,263 | 396.3 | 319.3 – 509.9 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Adamant Mallet | 0.905 | 0.892 – 0.944 | 0.736 – 1.05 | 6.5 | 15% / 81% | 190,820 | 698.5 | 563.7 – 913.5 |  | 64.12 | Windy Plains |
| Elder Vampire | 82 | Crush | Adamant Mallet | 1.218 | 1.198 – 1.269 | 0.992 – 1.413 | 9.1 | 22% / 66% | 172,464 | 631.3 | 509.8 – 825.6 |  | 88.15 | Dreary Barrens |
| Scar Golem | 82 | Crush | Adamant Mallet | 0 | 0 – 0.904 | 0 – 1.197 | — | 2% / 69% |  |  | 376.4 – 623.9 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Adamant Mallet | 0.594 | 0.584 – 0.619 | 0.483 – 0.69 | 3.8 | 11% / 69% | 160,104 | 586.1 | 472.7 – 766.4 |  | 94.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Adamant Mallet | 0.055 | 0.061 – 0.565 | 0.049 – 0.72 | 0.1 | 16% / 72% | 169,182 | 619.3 | 498.4 – 809.2 |  | 86.61 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Adamant Mallet | 0.193 | 0.196 – 0.214 | 0.167 – 0.259 | 0.6 | 6% / 93% | 231,148 | 846.2 | 681.9 – 1,086.7 |  | 146.68 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Adamant Mallet | 0.461 | 0.477 – 0.527 | 0.397 – 0.834 | 4.3 | 16% / 92% | 213,314 | 780.9 | 629 – 1,004.2 |  | 115.65 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Adamant Mallet | 0.222 | 0.218 – 0.231 | 0.18 – 0.258 | 1.4 | 5% / 93% | 277,149 | 1,014.5 | 817.8 – 1,305.3 |  | 187.22 | Windy Plains |
| Black Dragon | 85 | Crush | Adamant Mallet | 1.119 | 1.099 – 1.163 | 0.911 – 1.298 | 6.8 | 2% / 82% | 183,080 | 670.2 | 540.9 – 875.1 |  | 101.57 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Adamant Mallet | 0.642 | 0.631 – 0.669 | 0.522 – 0.745 | 3.8 | 12% / 81% | 219,425 | 803.2 | 647.8 – 1,050.3 |  | 108.43 | Windy Plains |
| Blood Imp | 86 | Crush | Adamant Mallet | 0.806 | 0.792 – 0.839 | 0.655 – 0.936 | 4.9 | 16% / 71% | 160,694 | 588.2 | 474.6 – 769.6 |  | 52.73 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Adamant Mallet | 0.538 | 0.529 – 0.561 | 0.437 – 0.624 | 3.1 | 12% / 93% | 232,916 | 852.6 | 687.6 – 1,096.7 |  | 162.35 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Adamant Mallet | 0.514 | 0.504 – 0.534 | 0.417 – 0.596 | 2.8 | 1% / 71% | 170,898 | 625.6 | 504.5 – 817.5 |  | 109.3 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Adamant Mallet | 0.45 | 0.442 – 0.468 | 0.365 – 0.522 | 2.4 | 9% / 7% | 180,100 | 659.3 | 531.6 – 861.3 |  | 105 | Bloodlands |
| Emerald Dragon | 88 | Crush | Adamant Mallet | 0.982 | 0.967 – 1.024 | 0.799 – 1.14 | 5 | 19% / 82% | 191,533 | 701.1 | 565.7 – 915.4 |  | 114.88 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Adamant Mallet | 0.425 | 0.416 – 0.441 | 0.345 – 0.493 | 2 | 9% / 71% | 185,552 | 679.2 | 547.6 – 887.1 |  | 122.31 | Bloodlands |
| Drowned Crewman | 89 | Crush | Adamant Mallet | 0.54 | 0.529 – 0.561 | 0.438 – 0.626 | 3.1 | 11% / 67% | 186,739 | 683.6 | 551.2 – 893.5 |  | 127.56 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Adamant Mallet | 0.786 | 0.771 – 0.817 | 0.638 – 0.911 | 3.6 | 15% / 82% | 206,057 | 754.3 | 608.4 – 984.7 |  | 124.05 | Bloodlands |
| Blood Summoner | 90 | Crush | Adamant Mallet | 0.473 | 0.463 – 0.49 | 0.384 – 0.548 | 2.2 | 11% / 93% | 257,233 | 941.6 | 759.2 – 1,210.9 |  | 187.64 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Adamant Mallet | 1.145 | 1.122 – 1.187 | 0.931 – 1.328 | 6.4 | 22% / 79% | 192,503 | 704.7 | 568.7 – 921.6 |  | 126.13 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Adamant Mallet | 0.807 | 0.79 – 0.835 | 0.655 – 0.936 | 1.1 | 17% / 85% | 192,371 | 704.2 | 567.6 – 918.6 |  | 116.44 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Adamant Mallet | 0.311 | 0.305 – 0.323 | 0.253 – 0.361 | 1.7 | 7% / 93% | 258,888 | 947.7 | 764 – 1,219.3 |  | 203.22 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Adamant Mallet | 0.503 | 0.495 – 0.524 | 0.409 – 0.584 | 2.7 | 11% / 68% | 197,117 | 721.6 | 581.8 – 942.9 |  | 145.13 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Adamant Mallet | 0.779 | 0.763 – 0.807 | 0.632 – 0.904 | 1.9 | 2% / 93% | 226,437 | 828.9 | 668.2 – 1,062.3 |  | 137.17 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Adamant Mallet | 0.993 | 0.975 – 1.033 | 0.807 – 1.152 | 5.1 | 21% / 7% | 204,747 | 749.5 | 604.7 – 980.6 |  | 152.93 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Adamant Mallet | 0.763 | 0.752 – 0.796 | 0.621 – 0.886 | 4.6 | 14% / 83% | 270,284 | 989.4 | 798.2 – 1,291.8 |  | 213.47 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Adamant Mallet | 0 | 0 – 0.547 | 0 – 0.718 | — | 15% / 77% |  |  | 480 – 798.1 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Adamant Mallet | 0 | 0 – 0.379 | 0 – 0.499 | — | 9% / 73% |  |  | 505.8 – 840.2 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Adamant Mallet | 0.882 | 0.864 – 0.914 | 0.716 – 1.024 | 1.9 | 17% / 83% | 182,982 | 669.8 | 540 – 874.6 |  | 103.1 | Storm Valley |
| Storm Elemental | 92 | Crush | Adamant Mallet | 0.25 | 0.246 – 0.26 | 0.203 – 0.29 | 1.4 | 6% / 93% | 195,543 | 715.8 | 577 – 919.8 |  | 82.56 | Storm Valley |
| Storm Fang | 92 | Crush | Adamant Mallet | 0.714 | 0.702 – 0.744 | 0.58 – 0.829 | 4.3 | 14% / 74% | 206,616 | 756.4 | 610.1 – 989.4 |  | 123.65 | Storm Valley |
| Storm Lynx | 92 | Crush | Adamant Mallet | 0.967 | 0.949 – 1.005 | 0.786 – 1.121 | 6.2 | 17% / 83% | 205,563 | 752.5 | 607.3 – 982.5 |  | 110.32 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Adamant Mallet | 0.906 | 0.892 – 0.945 | 0.736 – 1.051 | 5.2 | 17% / 82% | 239,988 | 878.5 | 708.8 – 1,147 |  | 191.34 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Adamant Mallet | 0.449 | 0.442 – 0.468 | 0.365 – 0.521 | 2.7 | 9% / 74% | 185,002 | 677.2 | 546.1 – 884.9 |  | 157.27 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Adamant Mallet | 0.41 | 0.404 – 0.428 | 0.333 – 0.476 | 2.5 | 8% / 72% | 181,745 | 665.3 | 536.4 – 869.2 |  | 101.27 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Adamant Mallet | 0.153 | 0.169 – 1.564 | 0.136 – 2.067 | 1.1 | 34% / 82% | 183,223 | 670.7 | 539.4 – 872.9 |  | 123.22 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Adamant Mallet | 0 | 0 – 0.472 | 0 – 0.621 | — | 12% / 93% |  |  | 640.2 – 1,018.8 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Adamant Mallet | 0.239 | 0.234 – 0.248 | 0.194 – 0.277 | 1.4 | 5% / 93% | 297,588 | 1,089.4 | 878.1 – 1,398.9 |  | 265.78 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Adamant Mallet | 0.423 | 0.414 – 0.438 | 0.343 – 0.491 | 1.5 | 9% / 74% | 167,718 | 614 | 494.9 – 801.8 |  | 103.11 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Adamant Mallet | 0 | 0 – 0.814 | 0 – 1.074 | — | 2% / 72% |  |  | 474.7 – 787.2 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Adamant Mallet | 0.001 | 0.001 – 1.29 | 0.001 – 1.698 | 0 | 28% / 82% | 184,817 | 676.6 | 543.8 – 883.1 |  | 126.94 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Adamant Mallet | 0 | 0 – 0.44 | 0 – 0.578 | — | 12% / 93% |  |  | 519.2 – 826.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Adamant Mallet | 0.376 | 0.368 – 0.39 | 0.305 – 0.436 | 1.4 | 8% / 73% | 213,269 | 780.7 | 629.3 – 1,019.6 |  | 160.16 | Drowned Abyss |
| Drowned One | 95 | Crush | Adamant Mallet | 0.423 | 0.414 – 0.438 | 0.344 – 0.491 | 1.8 | 1% / 93% | 283,968 | 1,039.5 | 838 – 1,334.5 |  | 227.76 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Adamant Mallet | 0.855 | 0.838 – 0.885 | 0.695 – 0.992 | 3.6 | 17% / 83% | 184,862 | 676.7 | 545.8 – 883.5 |  | 75.23 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Adamant Mallet | 0.417 | 0.408 – 0.432 | 0.338 – 0.483 | 1.4 | 1% / 93% | 247,624 | 906.5 | 730.7 – 1,163.3 |  | 200.34 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Adamant Mallet | 0.18 | 0.176 – 0.185 | 0.146 – 0.208 | 0.1 | 5% / 93% | 150,110 | 549.5 | 442.8 – 703 |  | 89.19 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Adamant 2H Crossbow | 0.286 | 0.274 – 0.324 | 0.218 – 0.901 | 428.6 | 91% / 4% | 52 | 0.2 | 0.1 – 0.3 | 563 Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Adamant 2H Crossbow | 0.289 | 0.277 – 0.33 | 0.22 – 1.002 | 434.1 | 91% / 5% | 44 | 0.2 | 0.1 – 0.2 | 558 Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Adamant 2H Crossbow | 0.287 | 0.276 – 0.327 | 0.219 – 1.104 | 431.2 | 91% / 4% | 20 | 0.1 | 0.1 – 0.1 | 560 Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Adamant 2H Crossbow | 0.496 | 0.482 – 0.557 | 0.385 – 0.962 | 372.1 | 88% / 7% | 179 | 0.7 | 0.5 – 0.9 | 621 Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Adamant 2H Crossbow | 0.518 | 0.502 – 0.584 | 0.402 – 1.05 | 388.3 | 88% / 7% | 95 | 0.3 | 0.3 – 0.5 | 604 Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Adamant 2H Crossbow | 0.587 | 0.569 – 0.657 | 0.464 – 0.984 | 352.1 | 87% / 8% | 222 | 0.8 | 0.6 – 1.1 | 641 Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Adamant 2H Crossbow | 0.71 | 0.689 – 0.795 | 0.558 – 1.222 | 355 | 88% / 8% | 128 | 0.5 | 0.4 – 0.7 | 638 Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Adamant 2H Crossbow | 0.572 | 0.553 – 0.643 | 0.456 – 0.972 | 343.2 | 84% / 11% | 730 | 2.7 | 2 – 3.7 | 650 Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Adamant 2H Crossbow | 0.691 | 0.677 – 0.765 | 0.558 – 1.023 | 296.2 | 83% / 11% | 471 | 1.7 | 1.3 – 2.3 | 698 Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Adamant 2H Crossbow | 0.617 | 0.603 – 0.69 | 0.499 – 1.021 | 308.4 | 76% / 17% | 1,120 | 4.1 | 3.2 – 5.6 | 686 Bone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Adamant 2H Crossbow | 0.837 | 0.823 – 0.89 | 0.7 – 1.04 | 157 | 76% / 17% | 1,448 | 5.3 | 4.2 – 6.9 | 840 Bone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Adamant 2H Crossbow | 0.759 | 0.743 – 0.835 | 0.613 – 1.042 | 284.8 | 82% / 13% | 1,065 | 3.9 | 3 – 5.2 | 710 Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Adamant 2H Crossbow | 0.766 | 0.744 – 0.857 | 0.617 – 1.207 | 328.3 | 83% / 14% | 812 | 3 | 2.3 – 4.1 | 665 Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Adamant 2H Crossbow | 0.923 | 0.908 – 1.001 | 0.763 – 1.291 | 213 | 75% / 18% | 2,307 | 8.4 | 6.7 – 11 | 783 Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Adamant 2H Crossbow | 0.72 | 0.71 – 0.78 | 0.595 – 1.023 | 216.1 | 66% / 33% | 8,455 | 30.9 | 24.4 – 40.5 | 780 Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Adamant 2H Crossbow | 0.616 | 0.611 – 0.658 | 0.512 – 0.799 | 131.9 | 46% / 3% | 13,272 | 48.6 | 38.4 – 62.9 | 866 Bone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Adamant 2H Crossbow | 0.855 | 0.843 – 0.916 | 0.715 – 1.093 | 171.1 | 73% / 22% | 4,117 | 15.1 | 11.8 – 19.6 | 826 Bone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Adamant 2H Crossbow | 0.607 | 0.599 – 0.656 | 0.505 – 0.84 | 182.2 | 59% / 26% | 8,615 | 31.5 | 24.9 – 41.1 | 814 Bone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Adamant 2H Crossbow | 0.936 | 0.922 – 0.983 | 0.771 – 1.109 | 93.6 | 64% / 29% | 6,866 | 25.1 | 19.9 – 32.4 | 905 Bone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Adamant 2H Crossbow | 0.731 | 0.724 – 0.778 | 0.608 – 0.909 | 115.3 | 52% / 4% | 21,817 | 79.9 | 63.1 – 103.2 | 882 Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Adamant 2H Crossbow | 1.027 | 1.012 – 1.1 | 0.858 – 1.313 | 171.2 | 73% / 29% | 7,248 | 26.5 | 20.7 – 34.6 | 826 Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Adamant 2H Crossbow | 0.92 | 0.907 – 0.991 | 0.765 – 1.255 | 197.1 | 73% / 29% | 8,675 | 31.8 | 25 – 41.5 | 799 Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Adamant 2H Crossbow | 0.612 | 0.605 – 0.661 | 0.511 – 0.846 | 153 | 51% / 45% | 16,848 | 61.7 | 48.5 – 80.1 | 844 Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Adamant 2H Crossbow | 0.661 | 0.653 – 0.701 | 0.546 – 0.803 | 86.2 | 44% / 54% | 37,529 | 137.4 | 109.1 – 178.2 | 912 Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Adamant 2H Crossbow | 0.505 | 0.501 – 0.536 | 0.421 – 0.612 | 63.2 | 33% / 53% | 27,137 | 99.3 | 79.9 – 128.9 | 936 Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Adamant 2H Crossbow | 0.888 | 0.874 – 0.956 | 0.739 – 1.182 | 190.3 | 68% / 36% | 12,558 | 46 | 36.1 – 60 | 806 Bone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Adamant 2H Crossbow | 0.531 | 0.527 – 0.564 | 0.442 – 0.641 | 63.8 | 39% / 37% | 17,009 | 62.3 | 50.1 – 80.8 | 935 Bone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Adamant 2H Crossbow | 0.28 | 0.311 – 0.801 | 0.252 – 1.04 | 33.6 | 63% / 55% | 16,758 | 61.3 | 46.3 – 78.7 | 966 Bone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Adamant 2H Crossbow | 0.416 | 0.414 – 0.441 | 0.345 – 0.497 | 46.2 | 29% / 43% | 38,578 | 141.2 | 113.4 – 184.8 | 953 Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Adamant 2H Crossbow | 0.729 | 0.719 – 0.769 | 0.603 – 0.877 | 95 | 55% / 39% | 22,573 | 82.6 | 65.5 – 106.5 | 903 Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Adamant 2H Crossbow | 0.973 | 0.958 – 1.019 | 0.802 – 1.154 | 97.3 | 73% / 38% | 24,535 | 89.8 | 71.2 – 115.7 | 901 Bone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Adamant 2H Crossbow | 0.39 | 0.411 – 0.46 | 0.339 – 1.121 | 39 | 63% / 43% | 20,943 | 76.7 | 58.9 – 100 | 960 Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Adamant 2H Crossbow | 0.698 | 0.691 – 0.738 | 0.58 – 0.836 | 65.4 | 46% / 6% | 46,737 | 171.1 | 137.6 – 222.3 | 933 Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Adamant 2H Crossbow | 0.557 | 0.552 – 0.587 | 0.463 – 0.656 | 55.7 | 39% / 45% | 37,849 | 138.6 | 111.4 – 180.4 | 943 Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Adamant 2H Crossbow | 0.969 | 0.959 – 1.024 | 0.805 – 1.184 | 107.7 | 62% / 44% | 19,246 | 70.5 | 55.6 – 90.9 | 890 Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Adamant 2H Crossbow | 0.666 | 0.659 – 0.704 | 0.552 – 0.808 | 76.9 | 45% / 59% | 31,993 | 117.1 | 93.5 – 152.8 | 922 Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Adamant 2H Crossbow | 0.437 | 0.434 – 0.46 | 0.361 – 0.516 | 40.9 | 3% / 45% | 25,518 | 93.4 | 75 – 122.3 | 958 Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Adamant 2H Crossbow | 0.64 | 0.634 – 0.678 | 0.532 – 0.765 | 64 | 42% / 61% | 36,704 | 134.4 | 108.1 – 174.5 | 935 Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Adamant 2H Crossbow | 0.64 | 0.635 – 0.677 | 0.533 – 0.76 | 58.2 | 38% / 52% | 47,593 | 174.2 | 140.1 – 226.4 | 941 Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Adamant 2H Crossbow | 0.423 | 0.418 – 0.441 | 0.346 – 0.492 | 15.5 | 31% / 7% | 53,191 | 194.7 | 157.5 – 255.8 | 984 Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Adamant 2H Crossbow | 0.445 | 0.44 – 0.466 | 0.367 – 0.519 | 25.2 | 27% / 69% | 57,850 | 211.8 | 170.5 – 277 | 974 Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Adamant 2H Crossbow | 0.595 | 0.589 – 0.628 | 0.494 – 0.704 | 63.8 | 43% / 46% | 36,442 | 133.4 | 107.3 – 173.2 | 935 Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Adamant 2H Crossbow | 0.528 | 0.524 – 0.556 | 0.437 – 0.623 | 44 | 33% / 65% | 58,736 | 215 | 172.7 – 281.5 | 955 Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Adamant 2H Crossbow | 0.276 | 0.291 – 0.324 | 0.24 – 0.694 | 33.2 | 41% / 63% | 60,820 | 222.6 | 175.4 – 290.9 | 966 Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Adamant 2H Crossbow | 0.919 | 0.907 – 0.964 | 0.761 – 1.092 | 78.8 | 55% / 53% | 26,985 | 98.8 | 78.8 – 128.9 | 920 Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Adamant 2H Crossbow | 0.114 | 0.126 – 0.75 | 0.102 – 0.967 | 9.5 | 63% / 45% | 23,839 | 87.3 | 67.3 – 112.1 | 990 Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Adamant 2H Crossbow | 0.405 | 0.402 – 0.426 | 0.335 – 0.479 | 31.9 | 26% / 64% | 37,552 | 137.5 | 110.5 – 180.3 | 967 Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Adamant 2H Crossbow | 0.632 | 0.626 – 0.663 | 0.524 – 0.737 | 49.9 | 44% / 47% | 38,450 | 140.8 | 113.1 – 183.7 | 949 Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Adamant 2H Crossbow | 0.238 | 0.25 – 0.276 | 0.206 – 0.574 | 25.5 | 37% / 5% | 54,430 | 199.2 | 159 – 260.4 | 974 Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Adamant 2H Crossbow | 0.473 | 0.47 – 0.498 | 0.392 – 0.556 | 33.8 | 3% / 71% | 66,250 | 242.5 | 194.9 – 318.4 | 966 Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Adamant 2H Crossbow | 0.158 | 0.165 – 0.183 | 0.136 – 0.372 | 12.8 | 24% / 55% | 43,459 | 159.1 | 128.3 – 207.7 | 987 Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Adamant 2H Crossbow | 0.516 | 0.512 – 0.543 | 0.428 – 0.606 | 43 | 36% / 52% | 41,359 | 151.4 | 121.6 – 198.2 | 956 Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Adamant 2H Crossbow | 0.146 | 0.153 – 0.169 | 0.125 – 0.343 | 13.2 | 22% / 56% | 71,725 | 262.6 | 211.7 – 342.8 | 986 Bone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Adamant 2H Crossbow | 0.316 | 0.312 – 0.33 | 0.258 – 0.367 | 14.6 | 22% / 6% | 54,523 | 199.6 | 161.4 – 262 | 985 Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Adamant 2H Crossbow | 0.361 | 0.358 – 0.378 | 0.298 – 0.422 | 24 | 22% / 68% | 68,850 | 252 | 203.1 – 329.8 | 976 Bone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Adamant 2H Crossbow | 0.304 | 0.303 – 0.322 | 0.252 – 0.365 | 32.6 | 19% / 69% | 90,404 | 330.9 | 266 – 434.1 | 967 Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Adamant 2H Crossbow | 0.315 | 0.312 – 0.33 | 0.259 – 0.368 | 20.5 | 22% / 59% | 54,063 | 197.9 | 160 – 259.4 | 979 Bone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Adamant 2H Crossbow | 0.141 | 0.14 – 0.147 | 0.116 – 0.165 | 10.5 | 1% / 54% | 65,246 | 238.8 | 193 – 312.6 | 989 Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Adamant 2H Crossbow | 0.34 | 0.357 – 0.395 | 0.295 – 0.897 | 29.1 | 5% / 59% | 61,342 | 224.6 | 177.6 – 293.2 | 970 Bone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Adamant 2H Crossbow | 0.42 | 0.417 – 0.447 | 0.351 – 0.518 | 63 | 27% / 64% | 75,025 | 274.6 | 220.9 – 356.5 | 936 Bone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Adamant 2H Crossbow | 0.14 | 0.155 – 0.882 | 0.125 – 1.148 | 8.8 | 62% / 59% | 38,836 | 142.2 | 109.9 – 182.7 | 991 Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Adamant 2H Crossbow | 0.443 | 0.44 – 0.466 | 0.366 – 0.518 | 28.3 | 31% / 57% | 67,268 | 246.2 | 198.1 – 322.1 | 971 Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Adamant 2H Crossbow | 0.313 | 0.309 – 0.326 | 0.255 – 0.364 | 12.7 | 19% / 76% | 95,266 | 348.7 | 281.9 – 457.2 | 987 Bone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Adamant 2H Crossbow | 0.525 | 0.52 – 0.55 | 0.432 – 0.614 | 30.9 | 3% / 62% | 44,860 | 164.2 | 132.1 – 215.2 | 968 Bone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Adamant 2H Crossbow | 0.219 | 0.217 – 0.229 | 0.179 – 0.257 | 13.7 | 14% / 7% | 94,324 | 345.3 | 279.1 – 453 | 986 Bone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Adamant 2H Crossbow | 0.205 | 0.213 – 0.237 | 0.176 – 0.504 | 15.7 | 34% / 58% | 69,168 | 253.2 | 203 – 330.4 | 984 Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Adamant 2H Crossbow | 0.335 | 0.33 – 0.349 | 0.274 – 0.39 | 17.6 | 21% / 75% | 90,240 | 330.3 | 267.3 – 433.5 | 982 Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Adamant 2H Crossbow | 0.013 | 0.014 – 0.515 | 0.011 – 0.677 | 0.8 | 44% / 63% | 91,623 | 335.4 | 265.2 – 432.6 | 999 Bone Bolts | 0.02 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Adamant 2H Crossbow | 0.762 | 0.753 – 0.794 | 0.625 – 0.888 | 28.6 | 45% / 63% | 70,971 | 259.8 | 209 – 339.9 | 971 Bone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Adamant 2H Crossbow | 0.247 | 0.243 – 0.258 | 0.201 – 0.287 | 12.1 | 17% / 67% | 67,102 | 245.6 | 198.5 – 321.9 | 988 Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Adamant 2H Crossbow | 0.062 | 0.069 – 0.462 | 0.055 – 0.608 | 3.4 | 35% / 76% | 75,498 | 276.4 | 220.9 – 358.1 | 996 Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Adamant 2H Crossbow | 0.078 | 0.087 – 0.498 | 0.07 – 0.652 | 4.7 | 42% / 62% | 78,301 | 286.6 | 227.4 – 370.6 | 995 Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Adamant 2H Crossbow | 0.278 | 0.307 – 0.734 | 0.249 – 0.955 | 13.3 | 51% / 69% | 88,857 | 325.3 | 257.9 – 421.3 | 986 Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Adamant 2H Crossbow | 0.228 | 0.237 – 0.26 | 0.196 – 0.446 | 11.2 | 29% / 63% | 94,826 | 347.1 | 280.6 – 453.3 | 989 Bone Bolts | 4.15 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Adamant 2H Crossbow | 0.221 | 0.23 – 0.255 | 0.19 – 0.478 | 10.9 | 26% / 67% | 87,924 | 321.9 | 260.1 – 420.3 | 989 Bone Bolts | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Adamant 2H Crossbow | 0.208 | 0.216 – 0.239 | 0.179 – 0.429 | 10.2 | 26% / 75% | 92,311 | 337.9 | 273 – 441.3 | 990 Bone Bolts | 0.81 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Adamant 2H Crossbow | 0.432 | 0.429 – 0.454 | 0.357 – 0.506 | 21.6 | 25% / 67% | 80,623 | 295.1 | 238.4 – 386.6 | 978 Bone Bolts | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Adamant 2H Crossbow | 0.15 | 0.148 – 0.156 | 0.122 – 0.175 | 4.1 | 13% / 73% | 90,219 | 330.3 | 266.4 – 431.9 | 996 Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Adamant 2H Crossbow | 0.181 | 0.178 – 0.189 | 0.148 – 0.211 | 8 | 13% / 7% | 121,130 | 443.4 | 358 – 579.7 | 992 Bone Bolts | 6.95 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Adamant 2H Crossbow | 0.325 | 0.339 – 0.374 | 0.28 – 0.704 | 15.2 | 39% / 67% | 92,367 | 338.1 | 272.6 – 441.6 | 984 Bone Bolts | 0.05 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Adamant 2H Crossbow | 0.337 | 0.333 – 0.352 | 0.277 – 0.394 | 16.8 | 24% / 64% | 100,144 | 366.6 | 296.6 – 481.3 | 983 Bone Bolts | 0.56 | Towering Divide |
| Blue Dragon | 65 | Powerful | Adamant 2H Crossbow | 0.227 | 0.224 – 0.237 | 0.185 – 0.264 | 8 | 15% / 8% | 127,776 | 467.8 | 377.6 – 611.5 | 992 Bone Bolts | 7.16 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Adamant 2H Crossbow | 0.293 | 0.289 – 0.306 | 0.239 – 0.342 | 12.6 | 19% / 79% | 129,361 | 473.6 | 382.7 – 620.8 | 987 Bone Bolts | 10.93 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Adamant 2H Crossbow | 0.003 | 0.004 – 0.323 | 0.003 – 0.428 | 0.1 | 25% / 8% | 126,956 | 464.7 | 373.6 – 604.7 | 1,000 Bone Bolts | 5.26 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Adamant 2H Crossbow | 0.289 | 0.285 – 0.302 | 0.237 – 0.338 | 11.7 | 19% / 79% | 123,573 | 452.4 | 365.6 – 592.6 | 988 Bone Bolts | 5.12 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Adamant 2H Crossbow | 0.259 | 0.255 – 0.27 | 0.211 – 0.301 | 10.7 | 17% / 78% | 129,354 | 473.5 | 382.6 – 619.9 | 989 Bone Bolts | 21.5 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Adamant 2H Crossbow | 0.232 | 0.229 – 0.242 | 0.189 – 0.27 | 8.8 | 17% / 7% | 112,109 | 410.4 | 331.4 – 536.6 | 991 Bone Bolts | 22.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Adamant 2H Crossbow | 0.566 | 0.558 – 0.59 | 0.462 – 0.659 | 21.2 | 34% / 71% | 84,999 | 311.1 | 251.4 – 407.7 | 978 Bone Bolts | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Adamant 2H Crossbow | 0.229 | 0.225 – 0.238 | 0.186 – 0.265 | 8 | 17% / 71% | 138,196 | 505.9 | 408.4 – 661.4 | 992 Bone Bolts | 23.56 | Desert Plains |
| Sea Drake | 70 | Powerful | Adamant 2H Crossbow | 0.15 | 0.147 – 0.155 | 0.122 – 0.174 | 3.7 | 11% / 68% | 123,174 | 450.9 | 363.7 – 589.6 | 996 Bone Bolts | 21.05 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.253 | 0 – 0.335 | — | 22% / 74% |  |  | 326.6 – 540.4 | 0 Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Adamant 2H Crossbow | 0.313 | 0.309 – 0.327 | 0.256 – 0.365 | 11.3 | 23% / 68% | 112,022 | 410.1 | 331.4 – 537.1 | 988 Bone Bolts | 14.05 | Glowing Depths |
| Glowsquid | 72 | Powerful | Adamant 2H Crossbow | 0.535 | 0.528 – 0.558 | 0.437 – 0.622 | 18.2 | 33% / 72% | 94,430 | 345.7 | 279.7 – 453.5 | 981 Bone Bolts | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Adamant 2H Crossbow | 0.2 | 0.197 – 0.208 | 0.163 – 0.232 | 6.5 | 15% / 72% | 126,745 | 464 | 374.4 – 606.8 | 993 Bone Bolts | 19.05 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Adamant 2H Crossbow | 0.518 | 0.509 – 0.539 | 0.423 – 0.601 | 15.8 | 32% / 72% | 96,692 | 354 | 286.3 – 464.9 | 984 Bone Bolts | 0.41 | Glowing Depths |
| Sand Drake | 73 | Powerful | Adamant 2H Crossbow | 0.241 | 0.238 – 0.252 | 0.197 – 0.28 | 8 | 18% / 72% | 160,822 | 588.7 | 475.3 – 769.6 | 992 Bone Bolts | 51.42 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Adamant 2H Crossbow | 0.479 | 0.472 – 0.5 | 0.391 – 0.556 | 11.5 | 31% / 73% | 99,985 | 366 | 295.8 – 479.4 | 988 Bone Bolts | 0.94 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.172 | 0 – 0.226 | — | 19% / 78% |  |  | 308 – 511.5 | 0 Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Adamant 2H Crossbow | 0.252 | 0.249 – 0.263 | 0.205 – 0.294 | 7.7 | 16% / 76% | 124,099 | 454.3 | 366.7 – 593.9 | 992 Bone Bolts | 17.45 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Adamant 2H Crossbow | 0.313 | 0.306 – 0.324 | 0.254 – 0.363 | 2.5 | 24% / 79% | 111,170 | 407 | 328.1 – 531.7 | 997 Bone Bolts | 1.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Adamant 2H Crossbow | 0.16 | 0.158 – 0.167 | 0.13 – 0.186 | 3.7 | 11% / 83% | 159,590 | 584.2 | 471.2 – 762.7 | 996 Bone Bolts | 37.85 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Adamant 2H Crossbow | 0.292 | 0.288 – 0.305 | 0.238 – 0.34 | 11 | 2% / 82% | 161,322 | 590.5 | 477.2 – 771.4 | 989 Bone Bolts | 22.72 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Adamant 2H Crossbow | 0.134 | 0.139 – 0.154 | 0.116 – 0.255 | 4.3 | 15% / 77% | 139,746 | 511.6 | 412.1 – 669.2 | 996 Bone Bolts | 34.98 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Adamant 2H Crossbow | 0.52 | 0.51 – 0.541 | 0.424 – 0.603 | 13.6 | 34% / 77% | 185,749 | 680 | 549.7 – 891.9 | 986 Bone Bolts | 76.84 | Windy Plains |
| Baby Wurm | 79 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.169 | 0 – 0.222 | — | 18% / 77% |  |  | 525.1 – 872.2 | 0 Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Adamant 2H Crossbow | 0.153 | 0.159 – 0.176 | 0.132 – 0.295 | 5.1 | 17% / 76% | 125,625 | 459.9 | 370.6 – 601.6 | 995 Bone Bolts | 19.63 | Dreary Barrens |
| Nightwing | 79 | Powerful | Adamant 2H Crossbow | 0.133 | 0.148 – 0.346 | 0.119 – 0.457 | 4.5 | 28% / 82% | 142,538 | 521.8 | 420.3 – 680.7 | 995 Bone Bolts | 30.59 | Dreary Barrens |
| Vampire | 79 | Powerful | Adamant 2H Crossbow | 0.142 | 0.14 – 0.148 | 0.116 – 0.165 | 4.8 | 11% / 74% | 135,106 | 494.6 | 399 – 647.1 | 995 Bone Bolts | 34.52 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Adamant 2H Crossbow | 0.204 | 0.2 – 0.212 | 0.166 – 0.236 | 4.1 | 14% / 78% | 164,547 | 602.4 | 485.9 – 787.8 | 996 Bone Bolts | 62.15 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Adamant 2H Crossbow | 0.175 | 0.172 – 0.183 | 0.142 – 0.203 | 3.5 | 13% / 83% | 171,532 | 627.9 | 506.4 – 819.8 | 996 Bone Bolts | 75.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Adamant 2H Crossbow | 0.185 | 0.181 – 0.192 | 0.15 – 0.215 | 3.7 | 15% / 88% | 220,374 | 806.7 | 650.6 – 1,051.1 | 996 Bone Bolts | 111.41 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Adamant 2H Crossbow | 0.057 | 0.063 – 0.225 | 0.051 – 0.299 | 1.9 | 18% / 81% | 179,628 | 657.6 | 529 – 858.6 | 998 Bone Bolts | 45.32 | Dreary Barrens |
| Moongazer | 81 | Powerful | Adamant 2H Crossbow | 0.143 | 0.148 – 0.163 | 0.123 – 0.224 | 2.9 | 13% / 79% | 44,028 | 161.2 | 129.8 – 210.6 | 997 Bone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Adamant 2H Crossbow | 0.207 | 0.204 – 0.216 | 0.169 – 0.241 | 5 | 15% / 84% | 210,899 | 772 | 622.8 – 1,007 | 995 Bone Bolts | 83.53 | Windy Plains |
| Elder Vampire | 82 | Powerful | Adamant 2H Crossbow | 0.13 | 0.127 – 0.135 | 0.105 – 0.15 | 3.2 | 1% / 75% | 207,904 | 761.1 | 613.8 – 994.8 | 997 Bone Bolts | 119.35 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.174 | 0 – 0.231 | — | 17% / 78% |  |  | 445.4 – 739.2 | 0 Bone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Adamant 2H Crossbow | 0.116 | 0.113 – 0.12 | 0.094 – 0.134 | 2.5 | 1% / 78% | 188,871 | 691.4 | 557.5 – 903.3 | 998 Bone Bolts | 122.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Adamant 2H Crossbow | 0 | 0.001 – 0.156 | 0 – 0.199 | 0 | 19% / 79% | 195,020 | 713.9 | 574.5 – 932.8 | 1,000 Bone Bolts | 111.9 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Adamant 2H Crossbow | 0.115 | 0.117 – 0.127 | 0.099 – 0.155 | 1.3 | 12% / 82% | 184,831 | 676.6 | 545.2 – 883.2 | 999 Bone Bolts | 93.78 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Adamant 2H Crossbow | 0.238 | 0.246 – 0.271 | 0.204 – 0.438 | 7.4 | 26% / 77% | 160,382 | 587.1 | 473.6 – 767.6 | 992 Bone Bolts | 67.34 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Adamant 2H Crossbow | 0.279 | 0.275 – 0.291 | 0.227 – 0.324 | 6 | 19% / 79% | 214,426 | 785 | 633.4 – 1,026.7 | 994 Bone Bolts | 117.57 | Windy Plains |
| Black Dragon | 85 | Powerful | Adamant 2H Crossbow | 0.12 | 0.118 – 0.126 | 0.098 – 0.14 | 2.4 | 9% / 85% | 201,558 | 737.8 | 594.9 – 960.5 | 998 Bone Bolts | 124.77 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Adamant 2H Crossbow | 0.475 | 0.466 – 0.494 | 0.387 – 0.551 | 9.3 | 37% / 84% | 238,553 | 873.3 | 705.2 – 1,140.4 | 990 Bone Bolts | 132.97 | Windy Plains |
| Blood Imp | 86 | Powerful | Adamant 2H Crossbow | 0.083 | 0.082 – 0.087 | 0.068 – 0.097 | 1.7 | 7% / 79% | 186,998 | 684.5 | 551.8 – 893.9 | 998 Bone Bolts | 71.22 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Adamant 2H Crossbow | 0.296 | 0.29 – 0.308 | 0.24 – 0.343 | 5.7 | 21% / 8% | 181,796 | 665.5 | 537 – 870.5 | 994 Bone Bolts | 104.25 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Adamant 2H Crossbow | 0.099 | 0.097 – 0.103 | 0.081 – 0.115 | 1.8 | 9% / 79% | 199,052 | 728.7 | 587.4 – 951.5 | 998 Bone Bolts | 139.17 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Adamant 2H Crossbow | 0.126 | 0.123 – 0.13 | 0.102 – 0.146 | 2.2 | 11% / 78% | 209,322 | 766.3 | 617.8 – 1,000.9 | 998 Bone Bolts | 134.31 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Adamant 2H Crossbow | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 1.8 | 9% / 86% | 209,646 | 767.5 | 618.7 – 998.6 | 998 Bone Bolts | 138.76 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Adamant 2H Crossbow | 0.118 | 0.115 – 0.122 | 0.096 – 0.137 | 1.8 | 11% / 78% | 214,741 | 786.1 | 633.7 – 1,026.5 | 998 Bone Bolts | 153.94 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Adamant 2H Crossbow | 0.149 | 0.146 – 0.154 | 0.121 – 0.173 | 2.9 | 13% / 76% | 220,280 | 806.4 | 650.2 – 1,053.8 | 997 Bone Bolts | 163.09 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Adamant 2H Crossbow | 0.132 | 0.13 – 0.137 | 0.107 – 0.153 | 2 | 11% / 85% | 224,124 | 820.5 | 661.5 – 1,067.8 | 998 Bone Bolts | 148.43 | Bloodlands |
| Blood Summoner | 90 | Powerful | Adamant 2H Crossbow | 0.262 | 0.257 – 0.272 | 0.213 – 0.304 | 4 | 2% / 81% | 204,082 | 747.1 | 602.6 – 977.1 | 996 Bone Bolts | 124.94 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Adamant 2H Crossbow | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 1.9 | 8% / 83% | 212,077 | 776.4 | 625.9 – 1,013.7 | 998 Bone Bolts | 151.74 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Adamant 2H Crossbow | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 0.4 | 8% / 88% | 207,936 | 761.2 | 613.4 – 989.5 | 1,000 Bone Bolts | 138.38 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Adamant 2H Crossbow | 0.183 | 0.179 – 0.19 | 0.149 – 0.212 | 3.3 | 14% / 8% | 202,800 | 742.4 | 598.7 – 970.4 | 997 Bone Bolts | 136.43 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Adamant 2H Crossbow | 0.14 | 0.137 – 0.145 | 0.114 – 0.163 | 2.5 | 13% / 77% | 231,124 | 846.1 | 682.2 – 1,105.4 | 997 Bone Bolts | 182.46 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Adamant 2H Crossbow | 0.214 | 0.21 – 0.222 | 0.174 – 0.249 | 1.7 | 17% / 83% | 185,245 | 678.1 | 546.7 – 885.5 | 998 Bone Bolts | 90.66 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Adamant 2H Crossbow | 0.161 | 0.158 – 0.167 | 0.131 – 0.187 | 2.8 | 15% / 77% | 232,919 | 852.6 | 687.5 – 1,114.1 | 997 Bone Bolts | 186.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Adamant 2H Crossbow | 0.128 | 0.126 – 0.134 | 0.104 – 0.149 | 2.6 | 1% / 86% | 293,051 | 1,072.8 | 865 – 1,396.7 | 997 Bone Bolts | 246.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.105 | 0 – 0.138 | — | 13% / 83% |  |  | 541.2 – 899.9 | 0 Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.073 | 0 – 0.096 | — | 8% / 8% |  |  | 580.5 – 964.6 | 0 Bone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Adamant 2H Crossbow | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 0.7 | 8% / 86% | 198,653 | 727.2 | 586.1 – 945.5 | 999 Bone Bolts | 123.6 | Storm Valley |
| Storm Elemental | 92 | Powerful | Adamant 2H Crossbow | 0.151 | 0.148 – 0.156 | 0.123 – 0.175 | 2.9 | 11% / 82% | 157,126 | 575.2 | 463.8 – 750.9 | 997 Bone Bolts | 49.81 | Storm Valley |
| Storm Fang | 92 | Powerful | Adamant 2H Crossbow | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 1.5 | 6% / 8% | 236,594 | 866.1 | 698.2 – 1,131 | 998 Bone Bolts | 155.17 | Storm Valley |
| Storm Lynx | 92 | Powerful | Adamant 2H Crossbow | 0.104 | 0.102 – 0.108 | 0.084 – 0.121 | 2.2 | 8% / 86% | 223,990 | 820 | 661.1 – 1,067.3 | 998 Bone Bolts | 133.41 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Adamant 2H Crossbow | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 1.5 | 6% / 85% | 261,170 | 956.1 | 770.7 – 1,243.8 | 998 Bone Bolts | 221.48 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Adamant 2H Crossbow | 0.087 | 0.086 – 0.091 | 0.071 – 0.101 | 1.7 | 8% / 81% | 211,644 | 774.8 | 624.6 – 1,011.7 | 998 Bone Bolts | 189.1 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Adamant 2H Crossbow | 0.115 | 0.113 – 0.12 | 0.093 – 0.134 | 2.4 | 1% / 79% | 208,464 | 763.1 | 615.3 – 996.9 | 998 Bone Bolts | 127.99 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Adamant 2H Crossbow | 0.001 | 0.001 – 0.182 | 0.001 – 0.241 | 0 | 17% / 85% | 199,851 | 731.6 | 588 – 950.9 | 1,000 Bone Bolts | 145.86 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Adamant 2H Crossbow | 0.001 | 0.001 – 0.253 | 0.001 – 0.333 | 0 | 21% / 8% | 179,800 | 658.2 | 529 – 860 | 1,000 Bone Bolts | 120.92 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Adamant 2H Crossbow | 0.143 | 0.141 – 0.149 | 0.116 – 0.166 | 2.7 | 1% / 82% | 240,744 | 881.3 | 710.6 – 1,150.5 | 997 Bone Bolts | 192.51 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Adamant 2H Crossbow | 0.082 | 0.08 – 0.085 | 0.066 – 0.095 | 1 | 8% / 81% | 192,042 | 703 | 566.6 – 918.2 | 999 Bone Bolts | 128.61 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.157 | 0 – 0.207 | — | 16% / 79% |  |  | 550.1 – 913.1 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.221 | 0 – 0.291 | — | 21% / 85% |  |  | 565.7 – 938.4 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Adamant 2H Crossbow | 0 | 0 – 0.238 | 0 – 0.312 | — | 21% / 81% |  |  | 413.2 – 685.5 | 0 Bone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Adamant 2H Crossbow | 0.105 | 0.103 – 0.109 | 0.086 – 0.122 | 1.3 | 1% / 8% | 243,455 | 891.2 | 718.4 – 1,163.9 | 999 Bone Bolts | 195.15 | Drowned Abyss |
| Drowned One | 95 | Powerful | Adamant 2H Crossbow | 0.235 | 0.23 – 0.243 | 0.191 – 0.272 | 3.4 | 18% / 82% | 229,530 | 840.2 | 677.6 – 1,096.9 | 997 Bone Bolts | 159.62 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Adamant 2H Crossbow | 0.074 | 0.072 – 0.077 | 0.06 – 0.086 | 1 | 6% / 86% | 200,518 | 734 | 591.6 – 954.6 | 999 Bone Bolts | 92.4 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Adamant 2H Crossbow | 0.23 | 0.226 – 0.239 | 0.187 – 0.267 | 2.7 | 18% / 82% | 200,902 | 735.4 | 593 – 960.1 | 997 Bone Bolts | 141.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Adamant 2H Crossbow | 0.11 | 0.107 – 0.113 | 0.089 – 0.127 | 0.2 | 9% / 85% | 125,244 | 458.5 | 369.5 – 598 | 1,000 Bone Bolts | 60.68 | Kraken's Domain (dungeon) |

### Mốc 60

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Rune 2H Sword | 0.715 | 0.685 – 0.823 | 0.54 – 3.063 | 459.9 | 92% / 2% | 16 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Rune 2H Sword | 0.729 | 0.7 – 0.842 | 0.547 – 3.338 | 468.6 | 92% / 3% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Rune 2H Sword | 0.705 | 0.678 – 0.811 | 0.533 – 2.753 | 453.3 | 91% / 25% | 382 | 1.2 | 0.9 – 1.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Rune 2H Sword | 1.329 | 1.276 – 1.51 | 1.013 – 3.17 | 427.1 | 9% / 3% | 57 | 0.2 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Rune 2H Sword | 1.341 | 1.286 – 1.526 | 1.021 – 3.518 | 431.2 | 91% / 4% | 25 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Rune 2H Sword | 1.59 | 1.531 – 1.799 | 1.226 – 3.283 | 408.8 | 9% / 4% | 72 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Rune 2H Sword | 1.714 | 1.666 – 1.932 | 1.343 – 2.996 | 367.3 | 85% / 52% | 2,060 | 6.4 | 4.9 – 8.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Rune 2H Sword | 1.514 | 1.477 – 1.713 | 1.175 – 3.216 | 389.4 | 86% / 6% | 256 | 0.8 | 0.6 – 1.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Rune 2H Sword | 2.047 | 1.992 – 2.301 | 1.586 – 3.376 | 376 | 88% / 6% | 144 | 0.4 | 0.3 – 0.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Rune 2H Sword | 1.855 | 1.793 – 2.099 | 1.441 – 3.545 | 397.5 | 88% / 1% | 311 | 1 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Rune 2H Sword | 2.886 | 2.823 – 3.121 | 2.373 – 3.806 | 231.9 | 85% / 9% | 474 | 1.5 | 1.1 – 1.9 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Rune 2H Sword | 2.135 | 2.066 – 2.4 | 1.702 – 3.411 | 343.1 | 83% / 7% | 337 | 1.1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Rune 2H Sword | 1.738 | 1.692 – 1.945 | 1.403 – 2.779 | 319.2 | 74% / 72% | 6,429 | 19.9 | 15.4 – 27.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Rune 2H Sword | 2.232 | 2.202 – 2.418 | 1.839 – 3.103 | 220.8 | 71% / 76% | 12,958 | 40.1 | 31.7 – 52.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Rune 2H Sword | 2.483 | 2.418 – 2.769 | 2.004 – 3.755 | 319.2 | 81% / 18% | 2,787 | 8.6 | 6.7 – 11.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Rune 2H Sword | 2.864 | 2.8 – 3.13 | 2.328 – 4.04 | 263 | 8% / 17% | 4,522 | 14 | 10.9 – 18.5 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Rune 2H Sword | 2.785 | 2.739 – 3.028 | 2.29 – 3.846 | 238.7 | 8% / 11% | 1,468 | 4.5 | 3.5 – 6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Rune 2H Sword | 2.139 | 2.089 – 2.349 | 1.733 – 3.112 | 274.9 | 7% / 13% | 3,045 | 9.4 | 7.3 – 12.5 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Rune 2H Sword | 2.049 | 2.021 – 2.155 | 1.692 – 2.443 | 87.8 | 53% / 83% | 25,272 | 78.3 | 62.1 – 100.8 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Rune 2H Sword | 3.095 | 3.047 – 3.336 | 2.566 – 4.061 | 209.4 | 75% / 23% | 8,337 | 25.8 | 20.4 – 33.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Rune 2H Sword | 1.848 | 1.826 – 1.966 | 1.535 – 2.304 | 132 | 47% / 83% | 27,409 | 84.9 | 67.2 – 109.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Rune 2H Sword | 1.657 | 1.635 – 1.785 | 1.382 – 2.22 | 152.1 | 47% / 83% | 33,099 | 102.6 | 80.8 – 133.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Rune 2H Sword | 2.6 | 2.538 – 2.863 | 2.104 – 3.66 | 278.6 | 75% / 26% | 6,364 | 19.7 | 15.3 – 26.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Rune 2H Sword | 3.21 | 3.153 – 3.433 | 2.672 – 4.035 | 179.4 | 72% / 3% | 14,532 | 45 | 35.5 – 58.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Rune 2H Sword | 3.255 | 3.203 – 3.482 | 2.719 – 4.147 | 174.4 | 74% / 31% | 10,896 | 33.8 | 26.5 – 44.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Rune 2H Sword | 1.408 | 1.399 – 1.508 | 1.17 – 1.849 | 129.3 | 39% / 86% | 37,833 | 117.2 | 92.7 – 150.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Rune 2H Sword | 2.455 | 2.425 – 2.607 | 2.045 – 3.011 | 126.3 | 55% / 19% | 6,690 | 20.7 | 16.4 – 26.8 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Rune 2H Sword | 1.773 | 1.984 – 3.125 | 1.603 – 4.166 | 91.2 | 79% / 31% | 6,993 | 21.7 | 15.9 – 27.5 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Rune 2H Sword | 2.016 | 1.994 – 2.127 | 1.673 – 2.462 | 96 | 43% / 22% | 15,485 | 48 | 38 – 61.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Rune 2H Sword | 2.561 | 2.524 – 2.724 | 2.131 – 3.196 | 143.2 | 6% / 22% | 10,124 | 31.4 | 24.8 – 40.7 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Rune 2H Sword | 3.052 | 3.013 – 3.239 | 2.536 – 3.733 | 130.8 | 7% / 21% | 11,188 | 34.7 | 27.4 – 44.9 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Rune 2H Sword | 0.507 | 0.534 – 0.594 | 0.439 – 1.525 | 21.7 | 31% / 87% | 49,401 | 153.1 | 121.3 – 199.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Rune 2H Sword | 3.509 | 3.448 – 3.707 | 2.917 – 4.221 | 141 | 72% / 37% | 21,631 | 67 | 53.1 – 86.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Rune 2H Sword | 1.9 | 1.879 – 2.011 | 1.576 – 2.325 | 81.4 | 41% / 23% | 15,822 | 49 | 39 – 63.9 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Rune 2H Sword | 1.288 | 1.277 – 1.367 | 1.073 – 1.569 | 61.4 | 3% / 87% | 46,268 | 143.4 | 115.3 – 186 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Rune 2H Sword | 3.226 | 3.171 – 3.437 | 2.696 – 4.043 | 159.5 | 71% / 36% | 14,569 | 45.1 | 35.4 – 58.7 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Rune 2H Sword | 2.148 | 2.12 – 2.259 | 1.773 – 2.562 | 86.3 | 45% / 23% | 10,463 | 32.4 | 25.8 – 42.1 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Rune 2H Sword | 3.314 | 3.255 – 3.521 | 2.756 – 4.023 | 142 | 7% / 38% | 17,266 | 53.5 | 42.4 – 69.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Rune 2H Sword | 1.176 | 1.169 – 1.247 | 0.974 – 1.401 | 45.8 | 26% / 88% | 92,425 | 286.4 | 230 – 370.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Rune 2H Sword | 3.014 | 2.974 – 3.137 | 2.468 – 3.491 | 47.3 | 63% / 52% | 31,605 | 97.9 | 78.7 – 128.1 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Rune 2H Sword | 3.16 | 3.117 – 3.299 | 2.618 – 3.696 | 76.7 | 59% / 47% | 31,027 | 96.2 | 76.8 – 125.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Rune 2H Sword | 2.056 | 2.035 – 2.171 | 1.706 – 2.519 | 94.4 | 45% / 23% | 15,295 | 47.4 | 37.6 – 61.1 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Rune 2H Sword | 3.231 | 3.183 – 3.415 | 2.683 – 3.898 | 115.4 | 64% / 41% | 28,542 | 88.5 | 69.9 – 114.2 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Rune 2H Sword | 1.265 | 1.334 – 1.535 | 1.099 – 3.552 | 65 | 7% / 4% | 31,177 | 96.6 | 72.2 – 124.5 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Rune 2H Sword | 1.026 | 1.022 – 1.087 | 0.849 – 1.229 | 37.7 | 23% / 89% | 53,374 | 165.4 | 132.8 – 214.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Rune 2H Sword | 1 | 1.109 – 2.715 | 0.898 – 3.503 | 35.7 | 68% / 25% | 11,180 | 34.6 | 26.2 – 44.5 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Rune 2H Sword | 3.406 | 3.346 – 3.577 | 2.811 – 4.078 | 115.2 | 68% / 41% | 18,364 | 56.9 | 45 – 73.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Rune 2H Sword | 2.429 | 2.397 – 2.545 | 2.007 – 2.892 | 82.2 | 51% / 26% | 17,939 | 55.6 | 44.3 – 72.4 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Rune 2H Sword | 0.718 | 0.758 – 0.849 | 0.624 – 2.051 | 33 | 39% / 25% | 23,714 | 73.5 | 57.1 – 95.8 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Rune 2H Sword | 3.136 | 3.09 – 3.291 | 2.585 – 3.721 | 96 | 61% / 53% | 38,909 | 120.6 | 95.6 – 155.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Rune 2H Sword | 0.669 | 0.703 – 0.783 | 0.579 – 1.883 | 23.3 | 35% / 28% | 19,347 | 60 | 47.6 – 78.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Rune 2H Sword | 1.858 | 1.838 – 1.962 | 1.542 – 2.198 | 66.4 | 38% / 26% | 17,870 | 55.4 | 44.5 – 72 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Rune 2H Sword | 0.62 | 0.656 – 0.735 | 0.537 – 1.726 | 24.2 | 33% / 3% | 32,428 | 100.5 | 79.7 – 131.1 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Rune 2H Sword | 2.483 | 2.46 – 2.607 | 2.059 – 2.903 | 49.1 | 5% / 33% | 24,857 | 77 | 61.9 – 100.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Rune 2H Sword | 3.344 | 3.284 – 3.496 | 2.756 – 3.95 | 95.5 | 64% / 46% | 37,254 | 115.5 | 91.5 – 148.7 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Rune 2H Sword | 2.271 | 2.246 – 2.396 | 1.884 – 2.766 | 104.3 | 46% / 49% | 50,627 | 156.9 | 124 – 202.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Rune 2H Sword | 1.599 | 1.584 – 1.682 | 1.325 – 1.886 | 44.7 | 32% / 32% | 24,702 | 76.5 | 61.5 – 100.2 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Rune 2H Sword | 0.544 | 0.542 – 0.575 | 0.45 – 0.65 | 17.5 | 11% / 31% | 32,343 | 100.2 | 81.1 – 131.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Rune 2H Sword | 0.365 | 0.382 – 0.424 | 0.314 – 1.011 | 13.4 | 2% / 9% | 104,230 | 323 | 259.2 – 418.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Rune 2H Sword | 0.739 | 0.737 – 0.788 | 0.619 – 0.921 | 47.5 | 18% / 9% | 118,582 | 367.5 | 295.2 – 475.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Rune 2H Sword | 0.237 | 0.262 – 1.294 | 0.211 – 1.697 | 6.3 | 34% / 9% | 65,138 | 201.8 | 159.1 – 259.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Rune 2H Sword | 1.627 | 1.611 – 1.71 | 1.347 – 1.918 | 44.5 | 33% / 3% | 30,642 | 95 | 76.2 – 124.3 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Rune 2H Sword | 2.486 | 2.458 – 2.6 | 2.042 – 2.889 | 43.2 | 46% / 59% | 61,995 | 192.1 | 154.3 – 251.5 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Rune 2H Sword | 0.977 | 0.968 – 1.025 | 0.807 – 1.141 | 24.6 | 21% / 9% | 71,519 | 221.6 | 178.5 – 287.1 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Rune 2H Sword | 2.568 | 2.539 – 2.706 | 2.129 – 3.034 | 68.8 | 5% / 52% | 56,028 | 173.6 | 139.3 – 225.9 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Rune 2H Sword | 0.668 | 0.703 – 0.782 | 0.579 – 1.992 | 22 | 38% / 34% | 35,821 | 111 | 88 – 144.7 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Rune 2H Sword | 2.555 | 2.53 – 2.673 | 2.127 – 2.985 | 57.6 | 48% / 58% | 57,821 | 179.2 | 144 – 233 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Rune 2H Sword | 0.421 | 0.465 – 2.089 | 0.376 – 2.722 | 10.4 | 51% / 39% | 50,139 | 155.4 | 120.5 – 199.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Rune 2H Sword | 0.814 | 0.803 – 0.852 | 0.667 – 0.954 | 13.1 | 18% / 9% | 113,306 | 351.1 | 283.8 – 451.9 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Rune 2H Sword | 1.972 | 1.954 – 2.075 | 1.633 – 2.312 | 41.6 | 4% / 41% | 35,229 | 109.2 | 87.7 – 142.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Rune 2H Sword | 1.004 | 1.103 – 2.899 | 0.899 – 3.768 | 23.5 | 65% / 6% | 50,523 | 156.6 | 120.7 – 201.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Rune 2H Sword | 0.7 | 0.778 – 1.879 | 0.627 – 2.455 | 18 | 46% / 34% | 38,143 | 118.2 | 92.7 – 152.4 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Rune 2H Sword | 0.358 | 0.396 – 0.879 | 0.319 – 1.165 | 7.3 | 23% / 91% | 128,206 | 397.3 | 320.5 – 510.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Rune 2H Sword | 0.778 | 0.811 – 0.9 | 0.671 – 1.779 | 16.4 | 34% / 39% | 52,547 | 162.8 | 130.8 – 212.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Rune 2H Sword | 0.394 | 0.411 – 0.455 | 0.339 – 0.869 | 8.3 | 18% / 9% | 130,514 | 404.4 | 326.4 – 519.8 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Rune 2H Sword | 1.317 | 1.367 – 1.515 | 1.141 – 3.159 | 27.8 | 55% / 6% | 63,080 | 195.5 | 155.5 – 255.4 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Rune 2H Sword | 0.791 | 0.782 – 0.829 | 0.651 – 0.927 | 17 | 17% / 91% | 119,142 | 369.2 | 298.7 – 474 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Rune 2H Sword | 0.82 | 0.808 – 0.856 | 0.668 – 0.954 | 9.6 | 19% / 52% | 56,487 | 175.1 | 141.4 – 229 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Rune 2H Sword | 0.957 | 0.946 – 1.001 | 0.787 – 1.12 | 18.1 | 19% / 46% | 69,587 | 215.6 | 174.5 – 282.9 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Rune 2H Sword | 0.333 | 0.345 – 0.384 | 0.287 – 0.751 | 6.7 | 15% / 91% | 135,877 | 421.1 | 339.6 – 541.6 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Rune 2H Sword | 1.254 | 1.242 – 1.317 | 1.035 – 1.465 | 26.9 | 25% / 37% | 51,335 | 159.1 | 128.1 – 207.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Rune 2H Sword | 1.899 | 1.873 – 1.971 | 1.55 – 2.203 | 28.7 | 35% / 67% | 92,164 | 285.6 | 229.8 – 373.7 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Rune 2H Sword | 2.301 | 2.277 – 2.41 | 1.904 – 2.687 | 42.3 | 44% / 66% | 92,717 | 287.3 | 230.7 – 376 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Rune 2H Sword | 0.388 | 0.428 – 2.401 | 0.345 – 3.154 | 7.2 | 55% / 68% | 93,881 | 290.9 | 227.3 – 374 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Rune 2H Sword | 2.324 | 2.299 – 2.425 | 1.912 – 2.699 | 40.4 | 43% / 68% | 89,613 | 277.7 | 222.9 – 363.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Rune 2H Sword | 2.037 | 2.021 – 2.142 | 1.686 – 2.386 | 35.9 | 39% / 64% | 90,273 | 279.7 | 224.7 – 367.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Rune 2H Sword | 0.857 | 0.847 – 0.898 | 0.703 – 1.005 | 13.9 | 18% / 46% | 65,375 | 202.6 | 163.8 – 265.8 |  | 0.01 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Rune 2H Sword | 0.572 | 0.566 – 0.599 | 0.469 – 0.672 | 9.2 | 13% / 91% | 119,318 | 369.8 | 298.6 – 475.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Rune 2H Sword | 0.843 | 0.832 – 0.88 | 0.691 – 0.984 | 12.6 | 17% / 48% | 83,198 | 257.8 | 208.4 – 338 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Rune 2H Sword | 0.55 | 0.542 – 0.574 | 0.447 – 0.64 | 5.8 | 12% / 43% | 69,301 | 214.8 | 173.3 – 280.9 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Rune 2H Sword | 0.089 | 0.099 – 1.978 | 0.079 – 2.584 | 1.5 | 5% / 53% | 74,943 | 232.2 | 182.8 – 299.4 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Rune 2H Sword | 1.301 | 1.284 – 1.357 | 1.063 – 1.514 | 20.2 | 27% / 47% | 68,752 | 213.1 | 172.3 – 279.3 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Rune 2H Sword | 0.547 | 0.539 – 0.571 | 0.445 – 0.636 | 8 | 12% / 91% | 130,363 | 404 | 326.1 – 519 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Rune 2H Sword | 1.666 | 1.645 – 1.737 | 1.367 – 1.943 | 23 | 35% / 49% | 76,696 | 237.7 | 191.7 – 311.2 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Rune 2H Sword | 0.53 | 0.521 – 0.551 | 0.431 – 0.614 | 7 | 12% / 91% | 132,028 | 409.1 | 330.2 – 525.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Rune 2H Sword | 0.99 | 0.977 – 1.032 | 0.808 – 1.152 | 14 | 2% / 54% | 108,443 | 336.1 | 271.7 – 440.9 |  | 3.26 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Rune 2H Sword | 0.493 | 0.485 – 0.514 | 0.401 – 0.573 | 5.1 | 12% / 92% | 135,092 | 418.6 | 337.7 – 538.3 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Rune 2H Sword | 0 | 0 – 1.482 | 0 – 1.939 | — | 44% / 61% |  |  | 183.3 – 303.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Rune 2H Sword | 0.445 | 0.439 – 0.464 | 0.363 – 0.518 | 5.8 | 1% / 92% | 160,191 | 496.4 | 400.6 – 638.2 |  | 5.66 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Rune 2H Sword | 0.295 | 0.289 – 0.306 | 0.24 – 0.343 | 1 | 8% / 92% | 138,856 | 430.3 | 346.8 – 553.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Rune 2H Sword | 1.383 | 1.361 – 1.441 | 1.129 – 1.605 | 13.7 | 28% / 73% | 123,708 | 383.4 | 309.9 – 502.9 |  | 0.1 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Rune 2H Sword | 1.788 | 1.77 – 1.875 | 1.474 – 2.085 | 28.7 | 34% / 72% | 123,808 | 383.7 | 308.7 – 502 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Rune 2H Sword | 0.231 | 0.239 – 0.265 | 0.199 – 0.449 | 3.2 | 1% / 92% | 177,968 | 551.5 | 444 – 709.4 |  | 19.96 | Sea of Sand |
| Wind Elemental | 78 | Slash | Rune 2H Sword | 0.25 | 0.246 – 0.26 | 0.203 – 0.291 | 2.8 | 6% / 92% | 239,342 | 741.7 | 598 – 954 |  | 56.83 | Windy Plains |
| Baby Wurm | 79 | Slash | Rune 2H Sword | 0 | 0 – 1.447 | 0 – 1.891 | — | 41% / 59% |  |  | 308.9 – 511.5 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Rune 2H Sword | 0.27 | 0.279 – 0.31 | 0.232 – 0.532 | 3.9 | 12% / 92% | 162,014 | 502.1 | 404.3 – 645.7 |  | 6.7 | Dreary Barrens |
| Nightwing | 79 | Slash | Rune 2H Sword | 1.437 | 1.583 – 2.443 | 1.287 – 3.181 | 20.8 | 57% / 72% | 110,074 | 341.1 | 272.4 – 444 |  | 0.06 | Dreary Barrens |
| Vampire | 79 | Slash | Rune 2H Sword | 0.764 | 0.754 – 0.797 | 0.625 – 0.891 | 11.2 | 16% / 55% | 89,446 | 277.2 | 224 – 363 |  | 0.79 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Rune 2H Sword | 0.36 | 0.354 – 0.376 | 0.293 – 0.418 | 3.1 | 9% / 92% | 206,143 | 638.8 | 515.1 – 821.7 |  | 42.64 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Rune 2H Sword | 1.493 | 1.47 – 1.556 | 1.218 – 1.732 | 12.8 | 31% / 75% | 136,431 | 422.8 | 341.7 – 554.3 |  | 13.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Rune 2H Sword | 0.776 | 0.762 – 0.807 | 0.631 – 0.9 | 6.7 | 17% / 82% | 186,875 | 579.1 | 467.4 – 756.1 |  | 29.29 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Rune 2H Sword | 1.138 | 1.252 – 2.418 | 1.019 – 3.144 | 15.9 | 56% / 71% | 138,006 | 427.7 | 340.8 – 555.6 |  | 0.82 | Dreary Barrens |
| Moongazer | 81 | Slash | Rune 2H Sword | 0.247 | 0.256 – 0.28 | 0.213 – 0.394 | 2.1 | 9% / 92% | 107,794 | 334 | 269.1 – 429.7 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Rune 2H Sword | 0.853 | 0.841 – 0.89 | 0.695 – 0.992 | 8.8 | 17% / 76% | 168,680 | 522.7 | 422.1 – 683.4 |  | 12.17 | Windy Plains |
| Elder Vampire | 82 | Slash | Rune 2H Sword | 0.712 | 0.7 – 0.74 | 0.58 – 0.826 | 7.6 | 15% / 57% | 141,164 | 437.4 | 353.1 – 571.9 |  | 28.85 | Dreary Barrens |
| Scar Golem | 82 | Slash | Rune 2H Sword | 0 | 0 – 1.459 | 0 – 1.929 | — | 39% / 61% |  |  | 266.5 – 439.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Rune 2H Sword | 1.032 | 1.015 – 1.072 | 0.841 – 1.196 | 9.5 | 23% / 61% | 134,528 | 416.9 | 336.7 – 545.3 |  | 35.18 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Rune 2H Sword | 0.1 | 0.11 – 0.592 | 0.089 – 0.759 | 0.4 | 2% / 64% | 143,950 | 446.1 | 358.8 – 582.8 |  | 29.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Rune 2H Sword | 0.201 | 0.206 – 0.223 | 0.173 – 0.277 | 0.9 | 7% / 93% | 221,817 | 687.4 | 553.9 – 884.5 |  | 67.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Rune 2H Sword | 0.228 | 0.236 – 0.263 | 0.197 – 0.433 | 3.1 | 1% / 92% | 204,804 | 634.7 | 510.9 – 816.3 |  | 48.49 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Rune 2H Sword | 0.237 | 0.232 – 0.245 | 0.192 – 0.275 | 2.2 | 6% / 92% | 265,657 | 823.2 | 663.7 – 1,059 |  | 89.7 | Windy Plains |
| Black Dragon | 85 | Slash | Rune 2H Sword | 1.046 | 1.031 – 1.091 | 0.852 – 1.216 | 9.1 | 22% / 77% | 163,106 | 505.4 | 408.2 – 661 |  | 37.22 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Rune 2H Sword | 0.962 | 0.946 – 0.999 | 0.783 – 1.115 | 8.1 | 2% / 77% | 195,095 | 604.6 | 488.1 – 790.3 |  | 36.23 | Windy Plains |
| Blood Imp | 86 | Slash | Rune 2H Sword | 0.464 | 0.457 – 0.483 | 0.377 – 0.539 | 4 | 11% / 63% | 136,933 | 424.3 | 342.3 – 555 |  | 10.38 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Rune 2H Sword | 0.278 | 0.274 – 0.29 | 0.226 – 0.323 | 2.3 | 7% / 92% | 223,846 | 693.7 | 559.3 – 892.4 |  | 79.21 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Rune 2H Sword | 0.899 | 0.883 – 0.934 | 0.732 – 1.043 | 7 | 21% / 64% | 145,781 | 451.8 | 364.6 – 590.7 |  | 43.97 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Rune 2H Sword | 0.475 | 0.468 – 0.495 | 0.386 – 0.551 | 3.6 | 11% / 62% | 151,216 | 468.6 | 377.9 – 612.7 |  | 39.47 | Bloodlands |
| Emerald Dragon | 88 | Slash | Rune 2H Sword | 0.949 | 0.933 – 0.987 | 0.772 – 1.101 | 7 | 21% / 78% | 171,653 | 531.9 | 429.3 – 695.6 |  | 45.1 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Rune 2H Sword | 0.454 | 0.445 – 0.472 | 0.369 – 0.526 | 3 | 11% / 63% | 156,652 | 485.4 | 391.4 – 634.4 |  | 49.78 | Bloodlands |
| Drowned Crewman | 89 | Slash | Rune 2H Sword | 0.577 | 0.566 – 0.599 | 0.469 – 0.669 | 4.7 | 14% / 58% | 153,466 | 475.6 | 383.6 – 622.2 |  | 51.55 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Rune 2H Sword | 1.161 | 1.138 – 1.205 | 0.945 – 1.346 | 7.7 | 26% / 78% | 184,826 | 572.8 | 462.4 – 748.8 |  | 49.02 | Bloodlands |
| Blood Summoner | 90 | Slash | Rune 2H Sword | 0.246 | 0.241 – 0.255 | 0.2 – 0.285 | 1.6 | 7% / 93% | 247,462 | 766.9 | 618.2 – 986.6 |  | 94.65 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Rune 2H Sword | 1.365 | 1.343 – 1.419 | 1.113 – 1.582 | 10.8 | 3% / 74% | 169,865 | 526.4 | 425.4 – 689.2 |  | 51.9 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Rune 2H Sword | 0.785 | 0.768 – 0.812 | 0.637 – 0.911 | 1.5 | 18% / 82% | 174,973 | 542.2 | 437.1 – 708.1 |  | 46.87 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Rune 2H Sword | 0.329 | 0.324 – 0.343 | 0.267 – 0.382 | 2.5 | 9% / 92% | 248,647 | 770.5 | 621.3 – 991.2 |  | 107.26 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Rune 2H Sword | 0.538 | 0.529 – 0.561 | 0.438 – 0.625 | 4.1 | 13% / 59% | 163,292 | 506 | 408.1 – 661.8 |  | 61.95 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Rune 2H Sword | 0.433 | 0.424 – 0.448 | 0.351 – 0.502 | 1.5 | 13% / 93% | 217,994 | 675.5 | 544.5 – 867.9 |  | 62.45 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Rune 2H Sword | 0.683 | 0.67 – 0.711 | 0.555 – 0.792 | 5 | 17% / 63% | 173,914 | 538.9 | 434.8 – 705.1 |  | 67.73 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Rune 2H Sword | 1.127 | 1.108 – 1.171 | 0.918 – 1.306 | 9.8 | 24% / 79% | 243,249 | 753.8 | 608.8 – 986.2 |  | 101.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Rune 2H Sword | 0 | 0 – 0.938 | 0 – 1.231 | — | 3% / 71% |  |  | 360.1 – 598.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Rune 2H Sword | 0.008 | 0.009 – 0.67 | 0.007 – 0.882 | 0.1 | 19% / 67% | 155,636 | 482.3 | 387.7 – 630.1 |  | 44.09 | Storm Valley |
| Storm Dragon | 92 | Slash | Rune 2H Sword | 0.85 | 0.832 – 0.88 | 0.69 – 0.986 | 2.6 | 19% / 8% | 165,416 | 512.6 | 413.3 – 669.7 |  | 39.37 | Storm Valley |
| Storm Elemental | 92 | Slash | Rune 2H Sword | 0.266 | 0.262 – 0.277 | 0.216 – 0.309 | 2.2 | 7% / 93% | 187,999 | 582.6 | 469.7 – 749.5 |  | 28.75 | Storm Valley |
| Storm Fang | 92 | Slash | Rune 2H Sword | 0.414 | 0.406 – 0.43 | 0.337 – 0.481 | 3.6 | 1% / 67% | 179,252 | 555.5 | 448 – 726.3 |  | 49.01 | Storm Valley |
| Storm Lynx | 92 | Slash | Rune 2H Sword | 0.923 | 0.908 – 0.958 | 0.752 – 1.07 | 8.5 | 19% / 79% | 185,296 | 574.2 | 463.6 – 750.6 |  | 40.44 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Rune 2H Sword | 1.103 | 1.085 – 1.149 | 0.898 – 1.279 | 9.1 | 24% / 78% | 215,390 | 667.5 | 539 – 872.9 |  | 91.5 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Rune 2H Sword | 0.79 | 0.779 – 0.824 | 0.643 – 0.917 | 6.7 | 19% / 67% | 160,891 | 498.6 | 402.4 – 652 |  | 78.35 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Rune 2H Sword | 0.439 | 0.432 – 0.458 | 0.357 – 0.51 | 3.9 | 1% / 64% | 155,097 | 480.6 | 387.6 – 628.5 |  | 37.58 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Rune 2H Sword | 0.235 | 0.26 – 1.484 | 0.208 – 1.962 | 2.4 | 38% / 78% | 164,375 | 509.4 | 409.9 – 663.1 |  | 52.7 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Rune 2H Sword | 0.007 | 0.008 – 0.494 | 0.006 – 0.65 | 0.1 | 15% / 93% | 218,119 | 675.9 | 543.3 – 863.8 |  | 93.82 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Rune 2H Sword | 0.254 | 0.25 – 0.265 | 0.206 – 0.295 | 2 | 7% / 93% | 286,317 | 887.2 | 715.3 – 1,141.4 |  | 155.48 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Rune 2H Sword | 0.75 | 0.735 – 0.776 | 0.609 – 0.87 | 3.8 | 19% / 67% | 145,921 | 452.2 | 364.7 – 591.3 |  | 41.74 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Rune 2H Sword | 0.003 | 0.003 – 1.306 | 0.002 – 1.728 | 0 | 37% / 64% | 145,048 | 449.5 | 361.3 – 586 |  | 55.43 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Rune 2H Sword | 0.034 | 0.038 – 1.722 | 0.03 – 2.274 | 0.3 | 45% / 77% | 166,314 | 515.4 | 414.3 – 670 |  | 55.18 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Rune 2H Sword | 0 | 0 – 0.463 | 0 – 0.609 | — | 15% / 93% |  |  | 422.6 – 672.2 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Rune 2H Sword | 0.405 | 0.397 – 0.42 | 0.329 – 0.47 | 2.1 | 1% / 65% | 183,174 | 567.6 | 457.6 – 741.4 |  | 72.16 | Drowned Abyss |
| Drowned One | 95 | Slash | Rune 2H Sword | 0.218 | 0.213 – 0.226 | 0.177 – 0.253 | 1.3 | 6% / 93% | 273,615 | 847.9 | 683.5 – 1,090.9 |  | 122.9 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Rune 2H Sword | 1.032 | 1.014 – 1.073 | 0.84 – 1.197 | 6.2 | 24% / 79% | 166,576 | 516.2 | 416.6 – 675.1 |  | 21.44 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Rune 2H Sword | 0.215 | 0.211 – 0.223 | 0.174 – 0.249 | 1.1 | 6% / 93% | 238,619 | 739.5 | 596 – 951.5 |  | 108.61 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Rune 2H Sword | 0.195 | 0.19 – 0.201 | 0.158 – 0.225 | 0.1 | 6% / 93% | 144,689 | 448.4 | 361.3 – 575 |  | 40.3 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Rune Mallet | 0.997 | 0.952 – 1.139 | 0.755 – 4.538 | 448.5 | 93% / 2% | 16 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Rune Mallet | 1.007 | 0.963 – 1.152 | 0.762 – 4.932 | 453.3 | 92% / 3% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Rune Mallet | 0.974 | 0.932 – 1.11 | 0.739 – 4.076 | 438.1 | 91% / 25% | 393 | 1.2 | 0.9 – 1.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Rune Mallet | 1.826 | 1.75 – 2.055 | 1.407 – 4.778 | 410.9 | 92% / 3% | 59 | 0.2 | 0.1 – 0.3 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Rune Mallet | 1.846 | 1.773 – 2.082 | 1.418 – 5.217 | 415.4 | 92% / 4% | 26 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Rune Mallet | 2.185 | 2.114 – 2.466 | 1.696 – 4.824 | 393.3 | 9% / 4% | 74 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Rune Mallet | 2.455 | 2.385 – 2.752 | 1.902 – 4.498 | 368.2 | 89% / 52% | 2,057 | 6.4 | 4.9 – 8.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Rune Mallet | 2.171 | 2.103 – 2.451 | 1.685 – 4.762 | 390.8 | 89% / 6% | 255 | 0.8 | 0.6 – 1.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Rune Mallet | 2.828 | 2.748 – 3.18 | 2.217 – 4.901 | 363.6 | 87% / 6% | 146 | 0.5 | 0.3 – 0.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Rune Mallet | 2.572 | 2.496 – 2.902 | 1.995 – 5.219 | 385.8 | 88% / 1% | 317 | 1 | 0.8 – 1.4 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Rune Mallet | 4.042 | 3.979 – 4.368 | 3.326 – 5.353 | 227.4 | 83% / 9% | 477 | 1.5 | 1.2 – 1.9 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Rune Mallet | 3.004 | 2.907 – 3.372 | 2.406 – 5.002 | 337.9 | 84% / 7% | 340 | 1.1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Rune Mallet | 2.616 | 2.533 – 2.935 | 2.098 – 4.469 | 336.3 | 84% / 72% | 6,263 | 19.4 | 14.8 – 26.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Rune Mallet | 3.245 | 3.201 – 3.518 | 2.673 – 4.593 | 224.6 | 73% / 76% | 12,892 | 40 | 31.4 – 52.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Rune Mallet | 3.537 | 3.445 – 3.958 | 2.856 – 5.533 | 318.3 | 84% / 18% | 2,791 | 8.7 | 6.7 – 11.8 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Rune Mallet | 4.162 | 4.072 – 4.557 | 3.377 – 5.77 | 267.6 | 8% / 17% | 4,493 | 13.9 | 10.8 – 18.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Rune Mallet | 4.241 | 4.152 – 4.608 | 3.459 – 5.84 | 254.5 | 86% / 11% | 1,437 | 4.5 | 3.5 – 5.9 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Rune Mallet | 3.388 | 3.313 – 3.743 | 2.745 – 5.002 | 305 | 81% / 13% | 2,916 | 9 | 7 – 12.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Rune Mallet | 3.119 | 3.076 – 3.295 | 2.579 – 3.766 | 93.6 | 57% / 83% | 25,109 | 77.8 | 61.7 – 100.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Rune Mallet | 4.079 | 4.038 – 4.399 | 3.395 – 5.654 | 193.2 | 72% / 23% | 8,512 | 26.4 | 20.7 – 34.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Rune Mallet | 3.608 | 3.556 – 3.875 | 3.003 – 4.743 | 180.4 | 71% / 83% | 25,846 | 80.1 | 63.1 – 104.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Rune Mallet | 3.333 | 3.279 – 3.604 | 2.754 – 4.514 | 214.2 | 71% / 83% | 30,620 | 94.9 | 74.7 – 124 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Rune Mallet | 3.517 | 3.44 – 3.846 | 2.858 – 5.069 | 263.7 | 71% / 26% | 6,498 | 20.1 | 15.6 – 26.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Rune Mallet | 4.808 | 4.717 – 5.156 | 3.998 – 6.047 | 188.1 | 76% / 3% | 14,374 | 44.5 | 35 – 58.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Rune Mallet | 4.652 | 4.577 – 4.986 | 3.886 – 5.97 | 174.4 | 74% / 31% | 10,895 | 33.8 | 26.5 – 44.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Rune Mallet | 3.107 | 3.066 – 3.349 | 2.581 – 4.247 | 199.7 | 66% / 86% | 34,704 | 107.5 | 85 – 138.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Rune Mallet | 4.509 | 4.431 – 4.788 | 3.763 – 5.524 | 162.3 | 73% / 19% | 6,408 | 19.9 | 15.5 – 25.8 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Rune Mallet | 2.805 | 3.154 – 4.434 | 2.538 – 5.966 | 101 | 82% / 31% | 6,916 | 21.4 | 15.8 – 27.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Rune Mallet | 4.197 | 4.135 – 4.463 | 3.488 – 5.2 | 139.9 | 68% / 22% | 14,717 | 45.6 | 36.1 – 59.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Rune Mallet | 4.309 | 4.243 – 4.594 | 3.596 – 5.433 | 168.6 | 74% / 22% | 9,816 | 30.4 | 23.7 – 39.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Rune Mallet | 5.487 | 5.384 – 5.797 | 4.573 – 6.598 | 164.6 | 9% / 21% | 10,743 | 33.3 | 26 – 43.8 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Rune Mallet | 1.3 | 1.372 – 1.524 | 1.131 – 4.014 | 39 | 61% / 87% | 48,511 | 150.3 | 115 – 195.3 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Rune Mallet | 4.687 | 4.628 – 4.976 | 3.894 – 5.729 | 131.8 | 68% / 37% | 21,867 | 67.8 | 53.6 – 87.7 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Rune Mallet | 3.005 | 2.972 – 3.181 | 2.493 – 3.68 | 90.2 | 45% / 23% | 15,668 | 48.5 | 38.5 – 62.8 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Rune Mallet | 3.413 | 3.379 – 3.611 | 2.839 – 4.178 | 113.8 | 59% / 87% | 43,630 | 135.2 | 106.8 – 172.3 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Rune Mallet | 4.562 | 4.48 – 4.847 | 3.813 – 5.557 | 157.9 | 67% / 36% | 14,597 | 45.2 | 35.5 – 58.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Rune Mallet | 4.448 | 4.385 – 4.712 | 3.694 – 5.368 | 125.1 | 68% / 23% | 10,010 | 31 | 24.5 – 40.1 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Rune Mallet | 4.375 | 4.322 – 4.655 | 3.635 – 5.45 | 131.2 | 66% / 38% | 17,488 | 54.2 | 42.9 – 70.2 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Rune Mallet | 1.824 | 1.814 – 1.936 | 1.526 – 2.196 | 49.8 | 29% / 88% | 92,036 | 285.2 | 229.1 – 369.1 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Rune Mallet | 3.838 | 3.797 – 4.007 | 3.154 – 4.458 | 42.1 | 56% / 52% | 31,779 | 98.5 | 79.1 – 128.9 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Rune Mallet | 4.939 | 4.862 – 5.16 | 4.078 – 5.805 | 83.9 | 65% / 47% | 30,779 | 95.4 | 75.9 – 124 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Rune Mallet | 3.195 | 3.164 – 3.374 | 2.652 – 3.921 | 102.7 | 5% / 23% | 15,152 | 47 | 37.2 – 60.5 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Rune Mallet | 4.852 | 4.799 – 5.144 | 4.044 – 5.927 | 121.3 | 7% / 41% | 28,347 | 87.8 | 69.4 – 113.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Rune Mallet | 1.618 | 1.711 – 1.961 | 1.41 – 4.837 | 58.2 | 65% / 4% | 31,408 | 97.3 | 72.8 – 126 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Rune Mallet | 3.027 | 2.994 – 3.182 | 2.506 – 3.615 | 77.8 | 49% / 89% | 51,102 | 158.4 | 126.4 – 203.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Rune Mallet | 1.873 | 2.089 – 4.371 | 1.689 – 5.688 | 46.8 | 77% / 25% | 11,049 | 34.2 | 25.7 – 43.8 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Rune Mallet | 4.842 | 4.768 – 5.121 | 4.021 – 5.842 | 114.7 | 68% / 41% | 18,376 | 57 | 45 – 73.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Rune Mallet | 4.509 | 4.432 – 4.737 | 3.736 – 5.379 | 106.8 | 68% / 26% | 17,448 | 54.1 | 42.7 – 69.8 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Rune Mallet | 1.063 | 1.126 – 1.276 | 0.924 – 3.227 | 34.2 | 44% / 25% | 23,684 | 73.4 | 56.7 – 95.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Rune Mallet | 4.025 | 3.967 – 4.23 | 3.321 – 4.8 | 86.2 | 54% / 53% | 39,338 | 121.9 | 96.8 – 158.2 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Rune Mallet | 1.551 | 1.638 – 1.832 | 1.35 – 4.483 | 37.7 | 61% / 28% | 19,055 | 59 | 45.5 – 77 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Rune Mallet | 2.887 | 2.854 – 3.042 | 2.394 – 3.455 | 72.2 | 42% / 26% | 17,757 | 55 | 44.1 – 71.7 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Rune Mallet | 1.494 | 1.577 – 1.753 | 1.303 – 4.308 | 40.8 | 59% / 3% | 31,866 | 98.8 | 75.6 – 128.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Rune Mallet | 2.512 | 2.494 – 2.643 | 2.079 – 2.943 | 34.8 | 35% / 33% | 25,239 | 78.2 | 62.8 – 102.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Rune Mallet | 4.754 | 4.685 – 4.974 | 3.917 – 5.635 | 95.1 | 64% / 46% | 37,274 | 115.5 | 91.6 – 148.8 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Rune Mallet | 2.586 | 2.558 – 2.746 | 2.144 – 3.176 | 83.1 | 36% / 49% | 51,850 | 160.7 | 127.9 – 209 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Rune Mallet | 4.001 | 3.946 – 4.193 | 3.312 – 4.723 | 78.3 | 58% / 32% | 23,817 | 73.8 | 58.9 – 96.4 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Rune Mallet | 1.36 | 1.355 – 1.44 | 1.128 – 1.635 | 30.6 | 19% / 31% | 31,902 | 98.9 | 79.5 – 129.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Rune Mallet | 1.04 | 1.093 – 1.214 | 0.901 – 2.965 | 26.8 | 44% / 9% | 102,792 | 318.5 | 251.5 – 412.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Rune Mallet | 1.184 | 1.178 – 1.262 | 0.991 – 1.47 | 53.3 | 2% / 9% | 117,850 | 365.2 | 293.5 – 471.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Rune Mallet | 0.785 | 0.866 – 3.255 | 0.703 – 4.204 | 14.7 | 62% / 9% | 64,578 | 200.1 | 154.4 – 254.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Rune Mallet | 2.539 | 2.518 – 2.674 | 2.105 – 3.01 | 48.6 | 36% / 3% | 30,507 | 94.5 | 75.9 – 123.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Rune Mallet | 4.143 | 4.103 – 4.352 | 3.438 – 4.85 | 50.4 | 54% / 59% | 61,520 | 190.6 | 153.2 – 248.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Rune Mallet | 1.513 | 1.5 – 1.59 | 1.253 – 1.775 | 26.7 | 23% / 9% | 71,364 | 221.2 | 178 – 286.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Rune Mallet | 3.622 | 3.581 – 3.814 | 3.002 – 4.279 | 67.9 | 48% / 52% | 56,083 | 173.8 | 139.5 – 226 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Rune Mallet | 1.388 | 1.463 – 1.625 | 1.205 – 4.298 | 32 | 6% / 34% | 35,448 | 109.8 | 84.9 – 143.2 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Rune Mallet | 4.206 | 4.153 – 4.41 | 3.489 – 4.936 | 66.4 | 57% / 58% | 57,272 | 177.5 | 142.6 – 230.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Rune Mallet | 1.031 | 1.143 – 3.956 | 0.923 – 5.118 | 17.9 | 67% / 39% | 49,756 | 154.2 | 118.7 – 198.7 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Rune Mallet | 2.504 | 2.475 – 2.61 | 2.057 – 2.921 | 28.2 | 39% / 9% | 111,539 | 345.6 | 278.1 – 447.1 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Rune Mallet | 1.967 | 1.95 – 2.067 | 1.628 – 2.301 | 29 | 28% / 41% | 35,699 | 110.6 | 89 – 144.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Rune Mallet | 1.777 | 1.962 – 4.423 | 1.592 – 5.702 | 29.1 | 7% / 6% | 50,227 | 155.6 | 119.7 – 199.7 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Rune Mallet | 1.28 | 1.422 – 2.969 | 1.146 – 3.858 | 23 | 5% / 34% | 37,943 | 117.6 | 92.1 – 151.8 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Rune Mallet | 1.209 | 1.329 – 2.554 | 1.083 – 3.362 | 17.3 | 48% / 91% | 126,895 | 393.2 | 312.3 – 501.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Rune Mallet | 1.716 | 1.782 – 1.975 | 1.485 – 4.132 | 25.3 | 55% / 39% | 52,062 | 161.3 | 128.6 – 210.8 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Rune Mallet | 0.599 | 0.623 – 0.69 | 0.515 – 1.387 | 8.8 | 2% / 9% | 130,442 | 404.2 | 326.3 – 519.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Rune Mallet | 1.531 | 1.603 – 1.776 | 1.323 – 3.869 | 22.6 | 48% / 6% | 63,422 | 196.5 | 156.8 – 256.6 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Rune Mallet | 1.258 | 1.245 – 1.318 | 1.035 – 1.472 | 18.9 | 19% / 91% | 118,906 | 368.5 | 298.2 – 473.3 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Rune Mallet | 2.335 | 2.301 – 2.434 | 1.907 – 2.709 | 19.1 | 38% / 52% | 55,934 | 173.3 | 140.3 – 227.3 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Rune Mallet | 2.645 | 2.625 – 2.78 | 2.185 – 3.098 | 35 | 38% / 46% | 68,365 | 211.8 | 170.2 – 278.1 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Rune Mallet | 0.978 | 1.019 – 1.129 | 0.842 – 2.261 | 13.8 | 33% / 91% | 134,891 | 418 | 336.8 – 536.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Rune Mallet | 1.944 | 1.927 – 2.044 | 1.611 – 2.277 | 29.2 | 28% / 37% | 51,212 | 158.7 | 127.7 – 207.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Rune Mallet | 3.21 | 3.181 – 3.364 | 2.643 – 3.743 | 34 | 42% / 67% | 91,655 | 284 | 228.2 – 372.9 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Rune Mallet | 2.658 | 2.639 – 2.798 | 2.2 – 3.128 | 34.2 | 35% / 66% | 93,515 | 289.8 | 232.8 – 380.6 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Rune Mallet | 0.84 | 0.927 – 3.894 | 0.75 – 5.081 | 11 | 62% / 68% | 93,521 | 289.8 | 224.9 – 372.7 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Rune Mallet | 2.712 | 2.688 – 2.843 | 2.232 – 3.161 | 33 | 35% / 68% | 90,318 | 279.9 | 224.9 – 367.3 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Rune Mallet | 3.563 | 3.526 – 3.725 | 2.946 – 4.141 | 43.9 | 47% / 64% | 89,503 | 277.4 | 222.7 – 363.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Rune Mallet | 1.35 | 1.333 – 1.413 | 1.109 – 1.581 | 15.4 | 19% / 46% | 65,279 | 202.3 | 163.6 – 265.7 |  | 0.01 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Rune Mallet | 1.798 | 1.773 – 1.879 | 1.479 – 2.1 | 20.2 | 29% / 91% | 117,965 | 365.6 | 295.6 – 468.8 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Rune Mallet | 1.315 | 1.298 – 1.376 | 1.079 – 1.54 | 13.8 | 19% / 48% | 83,099 | 257.5 | 208.2 – 337.8 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Rune Mallet | 0.867 | 0.855 – 0.904 | 0.705 – 1.008 | 6.4 | 13% / 43% | 69,258 | 214.6 | 173.2 – 280.7 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Rune Mallet | 0.18 | 0.199 – 2.08 | 0.16 – 2.738 | 2.1 | 36% / 53% | 74,897 | 232.1 | 185.6 – 300.6 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Rune Mallet | 3.063 | 3.028 – 3.203 | 2.522 – 3.563 | 33.2 | 45% / 47% | 67,817 | 210.2 | 168.9 – 275.8 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Rune Mallet | 1.702 | 1.679 – 1.776 | 1.391 – 1.984 | 17.4 | 27% / 91% | 129,101 | 400.1 | 323.7 – 513.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Crush | Rune Mallet | 1.649 | 1.628 – 1.726 | 1.355 – 1.925 | 16 | 24% / 49% | 77,262 | 239.4 | 193.7 – 314.4 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Rune Mallet | 1.642 | 1.619 – 1.712 | 1.341 – 1.906 | 15.1 | 27% / 91% | 130,926 | 405.7 | 328.1 – 520.4 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Rune Mallet | 2.422 | 2.388 – 2.518 | 1.977 – 2.81 | 24 | 35% / 54% | 107,325 | 332.6 | 268.1 – 435.2 |  | 3.23 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Rune Mallet | 1.55 | 1.524 – 1.614 | 1.263 – 1.798 | 11.2 | 26% / 92% | 134,250 | 416 | 336.2 – 533.1 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Rune Mallet | 0 | 0 – 1.506 | 0 – 1.974 | — | 31% / 61% |  |  | 183.8 – 304.6 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Rune Mallet | 0.711 | 0.7 – 0.741 | 0.578 – 0.827 | 6.5 | 11% / 92% | 160,079 | 496.1 | 400.3 – 637.7 |  | 5.65 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Rune Mallet | 0.964 | 0.944 – 0.997 | 0.783 – 1.118 | 2.3 | 18% / 92% | 138,672 | 429.7 | 346.5 – 552.8 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Rune Mallet | 2.397 | 2.365 – 2.5 | 1.959 – 2.784 | 16.6 | 33% / 73% | 123,334 | 382.2 | 309.2 – 501.8 |  | 0.1 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Rune Mallet | 2.459 | 2.435 – 2.581 | 2.029 – 2.873 | 27.7 | 33% / 72% | 123,948 | 384.1 | 309.1 – 502.2 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Rune Mallet | 0.35 | 0.362 – 0.402 | 0.301 – 0.712 | 3.4 | 11% / 92% | 177,932 | 551.4 | 443.9 – 709.2 |  | 19.96 | Sea of Sand |
| Wind Elemental | 78 | Crush | Rune Mallet | 0.826 | 0.814 – 0.861 | 0.672 – 0.958 | 6.5 | 14% / 92% | 238,444 | 738.9 | 596.3 – 949.9 |  | 56.62 | Windy Plains |
| Baby Wurm | 79 | Crush | Rune Mallet | 0 | 0 – 1.465 | 0 – 1.926 | — | 29% / 59% |  |  | 309.6 – 513.3 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Rune Mallet | 0.406 | 0.421 – 0.468 | 0.351 – 0.843 | 4.1 | 13% / 92% | 161,979 | 501.9 | 404.3 – 645.5 |  | 6.69 | Dreary Barrens |
| Nightwing | 79 | Crush | Rune Mallet | 2.007 | 2.212 – 3.142 | 1.797 – 4.101 | 20.3 | 52% / 72% | 110,127 | 341.3 | 273.9 – 444.1 |  | 0.06 | Dreary Barrens |
| Vampire | 79 | Crush | Rune Mallet | 2.144 | 2.115 – 2.237 | 1.761 – 2.503 | 21.9 | 32% / 55% | 88,453 | 274.1 | 221.3 – 359 |  | 0.78 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Rune Mallet | 0.575 | 0.564 – 0.597 | 0.467 – 0.667 | 3.5 | 1% / 92% | 206,068 | 638.6 | 515 – 821.3 |  | 42.63 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Rune Mallet | 1.732 | 1.704 – 1.801 | 1.411 – 2.009 | 10.4 | 25% / 75% | 136,770 | 423.8 | 342.4 – 554.8 |  | 13.97 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Rune Mallet | 1.89 | 1.862 – 1.969 | 1.541 – 2.193 | 11.3 | 3% / 82% | 185,975 | 576.3 | 465.8 – 752.8 |  | 29.15 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Rune Mallet | 1.798 | 1.982 – 3.461 | 1.611 – 4.5 | 17.6 | 57% / 71% | 137,764 | 426.9 | 340.8 – 554.5 |  | 0.82 | Dreary Barrens |
| Moongazer | 81 | Crush | Rune Mallet | 0.38 | 0.393 – 0.434 | 0.328 – 0.625 | 2.3 | 1% / 92% | 107,777 | 334 | 269 – 429.6 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Rune Mallet | 1.487 | 1.465 – 1.551 | 1.212 – 1.729 | 10.7 | 21% / 76% | 168,345 | 521.7 | 421.5 – 683 |  | 12.15 | Windy Plains |
| Elder Vampire | 82 | Crush | Rune Mallet | 2.002 | 1.969 – 2.087 | 1.635 – 2.323 | 15 | 3% / 57% | 140,094 | 434.1 | 351.1 – 570 |  | 28.63 | Dreary Barrens |
| Scar Golem | 82 | Crush | Rune Mallet | 0.016 | 0.018 – 1.496 | 0.014 – 1.978 | 0.1 | 28% / 61% | 112,675 | 349.2 | 280.7 – 455.8 |  | 20.94 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Rune Mallet | 0.98 | 0.966 – 1.022 | 0.797 – 1.137 | 6.3 | 15% / 61% | 134,967 | 418.2 | 337.5 – 547 |  | 35.29 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Rune Mallet | 0.211 | 0.233 – 0.923 | 0.188 – 1.199 | 0.5 | 22% / 64% | 143,925 | 446 | 358.7 – 582.6 |  | 29.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Rune Mallet | 0.312 | 0.32 – 0.346 | 0.269 – 0.439 | 1 | 8% / 93% | 221,799 | 687.3 | 553.8 – 884.4 |  | 67.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Rune Mallet | 0.695 | 0.72 – 0.795 | 0.599 – 1.369 | 6.5 | 21% / 92% | 204,080 | 632.4 | 509.9 – 813 |  | 48.32 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Rune Mallet | 0.371 | 0.365 – 0.387 | 0.301 – 0.431 | 2.4 | 6% / 92% | 265,599 | 823 | 663.6 – 1,058.8 |  | 89.68 | Windy Plains |
| Black Dragon | 85 | Crush | Rune Mallet | 1.84 | 1.812 – 1.917 | 1.5 – 2.134 | 11.2 | 27% / 77% | 162,753 | 504.4 | 407.6 – 660.5 |  | 37.14 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Rune Mallet | 1.068 | 1.053 – 1.114 | 0.869 – 1.239 | 6.3 | 16% / 77% | 195,456 | 605.7 | 488.8 – 792.2 |  | 36.3 | Windy Plains |
| Blood Imp | 86 | Crush | Rune Mallet | 1.342 | 1.321 – 1.396 | 1.093 – 1.557 | 8.2 | 22% / 63% | 136,354 | 422.5 | 341.1 – 552.4 |  | 10.33 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Rune Mallet | 0.903 | 0.886 – 0.94 | 0.734 – 1.048 | 5.2 | 16% / 92% | 223,175 | 691.6 | 558 – 889.2 |  | 78.97 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Rune Mallet | 0.859 | 0.844 – 0.895 | 0.698 – 0.997 | 4.7 | 14% / 64% | 146,128 | 452.8 | 365.3 – 592.5 |  | 44.07 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Rune Mallet | 0.752 | 0.739 – 0.783 | 0.611 – 0.872 | 4 | 12% / 62% | 151,156 | 468.4 | 377.8 – 612.6 |  | 39.45 | Bloodlands |
| Emerald Dragon | 88 | Crush | Rune Mallet | 1.655 | 1.627 – 1.719 | 1.348 – 1.919 | 8.5 | 25% / 78% | 171,382 | 531.1 | 428.8 – 694.2 |  | 45.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Rune Mallet | 0.715 | 0.701 – 0.741 | 0.581 – 0.83 | 3.3 | 12% / 63% | 156,603 | 485.3 | 391.4 – 634.4 |  | 49.77 | Bloodlands |
| Drowned Crewman | 89 | Crush | Rune Mallet | 0.902 | 0.886 – 0.938 | 0.733 – 1.046 | 5.2 | 15% / 58% | 153,396 | 475.4 | 383.5 – 621.9 |  | 51.52 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Rune Mallet | 1.323 | 1.296 – 1.374 | 1.076 – 1.534 | 6.1 | 21% / 78% | 185,121 | 573.7 | 462.9 – 750.3 |  | 49.1 | Bloodlands |
| Blood Summoner | 90 | Crush | Rune Mallet | 0.798 | 0.783 – 0.829 | 0.648 – 0.926 | 3.7 | 15% / 93% | 246,940 | 765.2 | 617.2 – 984.2 |  | 94.45 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Rune Mallet | 1.89 | 1.86 – 1.969 | 1.54 – 2.192 | 10.5 | 29% / 74% | 169,924 | 526.6 | 425.4 – 689.3 |  | 51.92 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Rune Mallet | 1.369 | 1.341 – 1.417 | 1.111 – 1.588 | 1.9 | 22% / 82% | 174,913 | 542 | 437 – 707.8 |  | 46.85 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Rune Mallet | 0.522 | 0.513 – 0.544 | 0.424 – 0.606 | 2.8 | 1% / 92% | 248,576 | 770.3 | 621.1 – 990.9 |  | 107.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Rune Mallet | 0.847 | 0.832 – 0.882 | 0.688 – 0.983 | 4.5 | 14% / 59% | 163,223 | 505.8 | 408 – 661.7 |  | 61.92 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Rune Mallet | 1.328 | 1.301 – 1.375 | 1.079 – 1.54 | 3.2 | 27% / 93% | 217,610 | 674.3 | 543.8 – 866.5 |  | 62.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Rune Mallet | 1.669 | 1.639 – 1.732 | 1.359 – 1.934 | 8.6 | 29% / 63% | 173,279 | 537 | 433.6 – 702 |  | 67.48 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Rune Mallet | 1.27 | 1.252 – 1.324 | 1.033 – 1.474 | 7.7 | 19% / 79% | 243,769 | 755.4 | 609.8 – 987.6 |  | 101.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Rune Mallet | 0 | 0 – 0.932 | 0 – 1.223 | — | 2% / 71% |  |  | 360.2 – 598.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Rune Mallet | 0.026 | 0.029 – 0.637 | 0.023 – 0.839 | 0.1 | 13% / 67% | 155,624 | 482.2 | 387.7 – 630.1 |  | 44.09 | Storm Valley |
| Storm Dragon | 92 | Crush | Rune Mallet | 1.488 | 1.458 – 1.541 | 1.209 – 1.726 | 3.2 | 23% / 8% | 165,317 | 512.3 | 413.1 – 669.6 |  | 39.35 | Storm Valley |
| Storm Elemental | 92 | Crush | Rune Mallet | 0.419 | 0.413 – 0.437 | 0.341 – 0.487 | 2.4 | 8% / 93% | 187,956 | 582.5 | 469.6 – 749.3 |  | 28.74 | Storm Valley |
| Storm Fang | 92 | Crush | Rune Mallet | 1.185 | 1.169 – 1.236 | 0.965 – 1.375 | 7.2 | 2% / 67% | 178,590 | 553.4 | 446.7 – 723.6 |  | 48.83 | Storm Valley |
| Storm Lynx | 92 | Crush | Rune Mallet | 1.605 | 1.58 – 1.669 | 1.308 – 1.862 | 10.3 | 24% / 79% | 184,945 | 573.1 | 463 – 750.1 |  | 40.36 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Rune Mallet | 1.519 | 1.494 – 1.581 | 1.237 – 1.762 | 8.8 | 23% / 78% | 215,462 | 667.7 | 539.1 – 873 |  | 91.53 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Rune Mallet | 0.751 | 0.739 – 0.782 | 0.61 – 0.872 | 4.5 | 13% / 67% | 161,261 | 499.7 | 403.1 – 653.8 |  | 78.53 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Rune Mallet | 0.683 | 0.673 – 0.712 | 0.555 – 0.795 | 4.2 | 11% / 64% | 155,042 | 480.4 | 387.5 – 628.5 |  | 37.57 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Rune Mallet | 0.548 | 0.606 – 2.571 | 0.487 – 3.388 | 3.9 | 46% / 78% | 164,118 | 508.6 | 409.6 – 662.7 |  | 52.62 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Rune Mallet | 0.034 | 0.038 – 0.785 | 0.03 – 1.036 | 0.2 | 17% / 93% | 218,082 | 675.8 | 543.3 – 863.1 |  | 93.8 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Rune Mallet | 0.403 | 0.395 – 0.419 | 0.327 – 0.467 | 2.3 | 7% / 93% | 286,251 | 887 | 715.2 – 1,141.1 |  | 155.44 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Rune Mallet | 0.711 | 0.696 – 0.737 | 0.577 – 0.825 | 2.5 | 12% / 67% | 146,111 | 452.8 | 365.1 – 591.5 |  | 41.79 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Rune Mallet | 0.027 | 0.029 – 1.358 | 0.024 – 1.793 | 0.2 | 27% / 64% | 145,025 | 449.4 | 361.3 – 586.6 |  | 55.42 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Rune Mallet | 0.109 | 0.121 – 2.13 | 0.097 – 2.819 | 0.7 | 38% / 77% | 166,246 | 515.2 | 414.2 – 670.7 |  | 55.16 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Rune Mallet | 0 | 0 – 0.73 | 0 – 0.966 | — | 16% / 93% |  |  | 422.4 – 671.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Rune Mallet | 0.637 | 0.624 – 0.66 | 0.517 – 0.739 | 2.3 | 11% / 65% | 183,134 | 567.5 | 457.6 – 741.3 |  | 72.15 | Drowned Abyss |
| Drowned One | 95 | Crush | Rune Mallet | 0.71 | 0.697 – 0.738 | 0.577 – 0.824 | 3 | 14% / 93% | 273,137 | 846.4 | 682.5 – 1,088.7 |  | 122.69 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Rune Mallet | 1.43 | 1.404 – 1.487 | 1.163 – 1.659 | 6 | 23% / 79% | 166,607 | 516.3 | 416.6 – 675.3 |  | 21.44 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Rune Mallet | 0.702 | 0.688 – 0.727 | 0.57 – 0.814 | 2.4 | 14% / 93% | 238,287 | 738.4 | 595.4 – 949.9 |  | 108.46 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Rune Mallet | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 0.1 | 6% / 93% | 144,687 | 448.4 | 361.3 – 575 |  | 40.3 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Rune 2H Crossbow | 0.295 | 0.282 – 0.337 | 0.224 – 1.114 | 442.9 | 92% / 3% | 39 | 0.1 | 0.1 – 0.2 | 548 Emerald Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Rune 2H Crossbow | 0.293 | 0.28 – 0.334 | 0.222 – 1.248 | 439.3 | 92% / 4% | 33 | 0.1 | 0.1 – 0.1 | 552 Emerald Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Rune 2H Crossbow | 0.294 | 0.281 – 0.336 | 0.223 – 1.365 | 441.6 | 92% / 3% | 15 | 0.1 | 0 – 0.1 | 550 Emerald Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Rune 2H Crossbow | 0.523 | 0.505 – 0.589 | 0.406 – 1.187 | 392 | 9% / 5% | 134 | 0.4 | 0.3 – 0.6 | 600 Emerald Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Rune 2H Crossbow | 0.542 | 0.523 – 0.614 | 0.419 – 1.29 | 406.8 | 9% / 5% | 70 | 0.2 | 0.2 – 0.3 | 585 Emerald Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Rune 2H Crossbow | 0.625 | 0.608 – 0.702 | 0.484 – 1.215 | 375.2 | 9% / 6% | 166 | 0.5 | 0.4 – 0.7 | 618 Emerald Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Rune 2H Crossbow | 0.782 | 0.756 – 0.881 | 0.607 – 1.456 | 391 | 9% / 6% | 90 | 0.3 | 0.2 – 0.4 | 601 Emerald Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Rune 2H Crossbow | 0.633 | 0.615 – 0.712 | 0.49 – 1.178 | 379.6 | 88% / 9% | 491 | 1.5 | 1.2 – 2.1 | 613 Emerald Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Rune 2H Crossbow | 0.782 | 0.757 – 0.871 | 0.628 – 1.252 | 335.1 | 86% / 9% | 330 | 1 | 0.8 – 1.4 | 658 Emerald Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Rune 2H Crossbow | 0.719 | 0.698 – 0.813 | 0.567 – 1.278 | 359.3 | 82% / 13% | 682 | 2.1 | 1.6 – 2.9 | 634 Emerald Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Rune 2H Crossbow | 1.062 | 1.046 – 1.139 | 0.882 – 1.351 | 199.1 | 82% / 13% | 988 | 3.1 | 2.4 – 4 | 797 Emerald Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Rune 2H Crossbow | 0.829 | 0.809 – 0.924 | 0.67 – 1.29 | 310.7 | 86% / 1% | 725 | 2.2 | 1.7 – 3 | 683 Emerald Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Rune 2H Crossbow | 0.813 | 0.787 – 0.908 | 0.645 – 1.496 | 348.4 | 87% / 11% | 474 | 1.5 | 1.1 – 2 | 645 Emerald Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Rune 2H Crossbow | 1.148 | 1.123 – 1.256 | 0.932 – 1.625 | 264.9 | 82% / 14% | 1,386 | 4.3 | 3.3 – 5.7 | 730 Emerald Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Rune 2H Crossbow | 0.936 | 0.914 – 1.03 | 0.757 – 1.329 | 280.8 | 75% / 26% | 5,351 | 16.6 | 12.9 – 22 | 714 Emerald Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Rune 2H Crossbow | 0.892 | 0.879 – 0.963 | 0.743 – 1.231 | 191.3 | 62% / 23% | 8,441 | 26.2 | 20.6 – 34.2 | 805 Emerald Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Rune 2H Crossbow | 1.061 | 1.044 – 1.145 | 0.877 – 1.411 | 212.1 | 8% / 17% | 2,814 | 8.7 | 6.9 – 11.4 | 784 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Rune 2H Crossbow | 0.84 | 0.824 – 0.914 | 0.686 – 1.158 | 252.1 | 7% / 2% | 5,659 | 17.5 | 13.7 – 23.1 | 743 Emerald Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Rune 2H Crossbow | 1.279 | 1.263 – 1.357 | 1.064 – 1.557 | 127.9 | 74% / 22% | 4,345 | 13.5 | 10.7 – 17.4 | 870 Emerald Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Rune 2H Crossbow | 1.048 | 1.034 – 1.123 | 0.874 – 1.347 | 165.5 | 66% / 3% | 14,115 | 43.7 | 34.2 – 56.9 | 831 Emerald Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Rune 2H Crossbow | 1.29 | 1.27 – 1.394 | 1.066 – 1.687 | 215.1 | 8% / 21% | 4,487 | 13.9 | 10.9 – 18.2 | 781 Emerald Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Rune 2H Crossbow | 1.156 | 1.135 – 1.257 | 0.945 – 1.614 | 247.8 | 8% / 21% | 5,311 | 16.5 | 12.8 – 21.7 | 747 Emerald Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Rune 2H Crossbow | 0.887 | 0.875 – 0.961 | 0.73 – 1.234 | 221.6 | 65% / 34% | 10,702 | 33.2 | 26.1 – 43.5 | 774 Emerald Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Rune 2H Crossbow | 1.015 | 1.003 – 1.081 | 0.843 – 1.276 | 132.4 | 6% / 42% | 25,568 | 79.2 | 62.7 – 102.6 | 865 Emerald Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Rune 2H Crossbow | 0.874 | 0.865 – 0.923 | 0.726 – 1.069 | 109.2 | 49% / 41% | 18,333 | 56.8 | 44.9 – 73.3 | 889 Emerald Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Rune 2H Crossbow | 1.126 | 1.106 – 1.224 | 0.924 – 1.551 | 241.3 | 77% / 27% | 7,852 | 24.3 | 18.9 – 32 | 754 Emerald Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Rune 2H Crossbow | 0.897 | 0.887 – 0.947 | 0.745 – 1.097 | 107.6 | 55% / 29% | 11,767 | 36.5 | 28.8 – 47 | 890 Emerald Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Rune 2H Crossbow | 0.55 | 0.614 – 1.083 | 0.496 – 1.44 | 66 | 73% / 44% | 11,776 | 36.5 | 27.1 – 46.6 | 933 Emerald Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Rune 2H Crossbow | 0.734 | 0.725 – 0.776 | 0.607 – 0.89 | 81.5 | 43% / 33% | 26,983 | 83.6 | 66.6 – 108.9 | 917 Emerald Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Rune 2H Crossbow | 1.035 | 1.022 – 1.1 | 0.86 – 1.276 | 135 | 68% / 3% | 15,599 | 48.3 | 38.2 – 62.6 | 862 Emerald Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Rune 2H Crossbow | 1.282 | 1.263 – 1.358 | 1.065 – 1.546 | 128.2 | 8% / 29% | 17,137 | 53.1 | 42 – 68.7 | 869 Emerald Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Rune 2H Crossbow | 0.479 | 0.507 – 0.572 | 0.419 – 1.534 | 48 | 73% / 32% | 14,048 | 43.5 | 32.7 – 56.7 | 951 Emerald Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Rune 2H Crossbow | 1.131 | 1.112 – 1.191 | 0.938 – 1.355 | 106 | 62% / 49% | 33,687 | 104.4 | 82.4 – 134.7 | 892 Emerald Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Rune 2H Crossbow | 0.934 | 0.921 – 0.987 | 0.772 – 1.125 | 93.4 | 56% / 35% | 26,108 | 80.9 | 64.1 – 104.4 | 905 Emerald Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Rune 2H Crossbow | 1.333 | 1.314 – 1.416 | 1.111 – 1.642 | 148.2 | 73% / 32% | 12,413 | 38.5 | 30.4 – 49.9 | 849 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Rune 2H Crossbow | 1.071 | 1.059 – 1.136 | 0.892 – 1.305 | 123.6 | 61% / 48% | 22,726 | 70.4 | 55.7 – 91.1 | 874 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Rune 2H Crossbow | 0.779 | 0.77 – 0.82 | 0.646 – 0.922 | 73.1 | 45% / 35% | 17,980 | 55.7 | 44.6 – 72.6 | 926 Emerald Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Rune 2H Crossbow | 1.041 | 1.03 – 1.099 | 0.864 – 1.268 | 104.1 | 59% / 5% | 26,789 | 83 | 65.6 – 107.1 | 894 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Rune 2H Crossbow | 1.073 | 1.06 – 1.132 | 0.889 – 1.306 | 97.6 | 54% / 4% | 31,630 | 98 | 77.8 – 126.3 | 900 Emerald Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Rune 2H Crossbow | 0.799 | 0.789 – 0.831 | 0.655 – 0.928 | 29.2 | 46% / 63% | 43,351 | 134.3 | 108.1 – 175.8 | 970 Emerald Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Rune 2H Crossbow | 0.794 | 0.787 – 0.835 | 0.658 – 0.932 | 44.9 | 4% / 61% | 46,728 | 144.8 | 116.3 – 189.5 | 954 Emerald Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Rune 2H Crossbow | 0.974 | 0.962 – 1.027 | 0.808 – 1.173 | 104.3 | 59% / 35% | 25,105 | 77.8 | 61.5 – 100.3 | 894 Emerald Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Rune 2H Crossbow | 0.917 | 0.907 – 0.967 | 0.76 – 1.099 | 76.4 | 49% / 56% | 45,595 | 141.3 | 112.9 – 184.4 | 922 Emerald Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Rune 2H Crossbow | 0.411 | 0.435 – 0.488 | 0.36 – 1.133 | 49.4 | 58% / 52% | 46,468 | 144 | 109.9 – 187.8 | 950 Emerald Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Rune 2H Crossbow | 1.349 | 1.327 – 1.424 | 1.12 – 1.625 | 115.6 | 68% / 4% | 17,820 | 55.2 | 43.6 – 71.3 | 882 Emerald Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Rune 2H Crossbow | 0.323 | 0.356 – 1.054 | 0.289 – 1.366 | 26.9 | 73% / 35% | 17,005 | 52.7 | 40 – 67.6 | 973 Emerald Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Rune 2H Crossbow | 0.724 | 0.718 – 0.765 | 0.603 – 0.859 | 57.1 | 38% / 54% | 28,816 | 89.3 | 71.8 – 116.1 | 942 Emerald Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Rune 2H Crossbow | 1.016 | 1.003 – 1.066 | 0.84 – 1.212 | 80.2 | 61% / 36% | 27,028 | 83.8 | 66.8 – 109.2 | 918 Emerald Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Rune 2H Crossbow | 0.369 | 0.391 – 0.437 | 0.322 – 0.99 | 39.6 | 54% / 38% | 38,826 | 120.3 | 93.2 – 157.3 | 960 Emerald Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Rune 2H Crossbow | 0.847 | 0.839 – 0.891 | 0.705 – 0.997 | 60.5 | 44% / 63% | 53,583 | 166.1 | 133.5 – 215.5 | 938 Emerald Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Rune 2H Crossbow | 0.253 | 0.266 – 0.296 | 0.219 – 0.672 | 20.5 | 35% / 43% | 32,377 | 100.3 | 80.1 – 130.9 | 979 Emerald Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Rune 2H Crossbow | 0.9 | 0.889 – 0.946 | 0.746 – 1.067 | 75 | 53% / 4% | 29,123 | 90.2 | 72.2 – 117.7 | 924 Emerald Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Rune 2H Crossbow | 0.238 | 0.249 – 0.277 | 0.205 – 0.635 | 21.6 | 33% / 45% | 54,096 | 167.6 | 133.6 – 218.7 | 978 Emerald Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Rune 2H Crossbow | 0.574 | 0.569 – 0.602 | 0.474 – 0.67 | 26.5 | 32% / 5% | 42,814 | 132.7 | 106.8 – 173.4 | 973 Emerald Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Rune 2H Crossbow | 0.637 | 0.634 – 0.675 | 0.528 – 0.76 | 42.5 | 33% / 59% | 55,183 | 171 | 137.3 – 223.8 | 957 Emerald Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Rune 2H Crossbow | 0.521 | 0.518 – 0.554 | 0.435 – 0.641 | 55.9 | 28% / 6% | 72,413 | 224.4 | 180.4 – 292.1 | 943 Emerald Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Rune 2H Crossbow | 0.579 | 0.574 – 0.608 | 0.478 – 0.678 | 37.7 | 32% / 48% | 41,314 | 128 | 102.8 – 167.9 | 962 Emerald Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Rune 2H Crossbow | 0.257 | 0.256 – 0.272 | 0.213 – 0.306 | 19.3 | 14% / 42% | 48,056 | 148.9 | 120.5 – 195.3 | 980 Emerald Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Rune 2H Crossbow | 0.467 | 0.495 – 0.554 | 0.407 – 1.387 | 40 | 64% / 47% | 44,430 | 137.7 | 105.5 – 179.3 | 959 Emerald Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Rune 2H Crossbow | 0.718 | 0.713 – 0.766 | 0.596 – 0.915 | 107.7 | 4% / 54% | 55,602 | 172.3 | 136 – 222.3 | 890 Emerald Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Rune 2H Crossbow | 0.39 | 0.432 – 1.25 | 0.349 – 1.612 | 24.4 | 72% / 47% | 28,008 | 86.8 | 66.5 – 111.5 | 975 Emerald Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Rune 2H Crossbow | 0.802 | 0.794 – 0.843 | 0.666 – 0.948 | 51.2 | 46% / 45% | 49,639 | 153.8 | 123.6 – 200.6 | 948 Emerald Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Rune 2H Crossbow | 0.567 | 0.562 – 0.595 | 0.468 – 0.663 | 23 | 29% / 7% | 81,684 | 253.1 | 204.2 – 331.4 | 977 Emerald Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Rune 2H Crossbow | 0.93 | 0.922 – 0.981 | 0.774 – 1.097 | 54.7 | 44% / 52% | 33,613 | 104.2 | 83.7 – 135.7 | 944 Emerald Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Rune 2H Crossbow | 0.395 | 0.393 – 0.416 | 0.327 – 0.469 | 24.7 | 2% / 63% | 78,070 | 241.9 | 194.9 – 316.5 | 975 Emerald Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Rune 2H Crossbow | 0.327 | 0.343 – 0.379 | 0.282 – 0.915 | 25.1 | 49% / 47% | 52,804 | 163.6 | 129.6 – 213.5 | 974 Emerald Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Rune 2H Crossbow | 0.604 | 0.599 – 0.633 | 0.498 – 0.707 | 31.8 | 31% / 69% | 76,935 | 238.4 | 191.7 – 312.6 | 968 Emerald Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Rune 2H Crossbow | 0.123 | 0.136 – 0.881 | 0.11 – 1.154 | 7.1 | 6% / 53% | 73,300 | 227.2 | 176.1 – 292.1 | 993 Emerald Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Rune 2H Crossbow | 1.278 | 1.262 – 1.334 | 1.05 – 1.486 | 47.9 | 61% / 52% | 53,204 | 164.9 | 132.4 – 215.5 | 951 Emerald Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Rune 2H Crossbow | 0.452 | 0.448 – 0.474 | 0.372 – 0.528 | 22.2 | 25% / 59% | 55,986 | 173.5 | 140.1 – 227.2 | 977 Emerald Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Rune 2H Crossbow | 0.237 | 0.261 – 0.834 | 0.211 – 1.09 | 12.9 | 51% / 7% | 65,108 | 201.8 | 157.9 – 260 | 987 Emerald Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Rune 2H Crossbow | 0.265 | 0.293 – 0.86 | 0.237 – 1.126 | 15.9 | 59% / 51% | 61,503 | 190.6 | 148.6 – 245.5 | 984 Emerald Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Rune 2H Crossbow | 0.61 | 0.671 – 1.153 | 0.547 – 1.5 | 29.1 | 65% / 6% | 70,933 | 219.8 | 172.3 – 284.3 | 970 Emerald Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Rune 2H Crossbow | 0.374 | 0.391 – 0.432 | 0.323 – 0.81 | 18.4 | 44% / 53% | 76,000 | 235.5 | 189 – 307.7 | 981 Emerald Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Rune 2H Crossbow | 0.361 | 0.377 – 0.416 | 0.312 – 0.873 | 17.8 | 38% / 57% | 69,964 | 216.8 | 173.7 – 283 | 982 Emerald Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Rune 2H Crossbow | 0.34 | 0.355 – 0.393 | 0.293 – 0.778 | 16.7 | 38% / 68% | 79,060 | 245 | 196.7 – 319.9 | 983 Emerald Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Rune 2H Crossbow | 0.794 | 0.787 – 0.835 | 0.658 – 0.931 | 39.7 | 38% / 58% | 63,636 | 197.2 | 158.3 – 258.3 | 960 Emerald Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Rune 2H Crossbow | 0.289 | 0.285 – 0.302 | 0.236 – 0.336 | 7.9 | 19% / 66% | 78,274 | 242.6 | 195.8 – 317.1 | 992 Emerald Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Rune 2H Crossbow | 0.339 | 0.334 – 0.354 | 0.278 – 0.396 | 14.9 | 19% / 62% | 102,758 | 318.4 | 257.5 – 418.1 | 985 Emerald Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Rune 2H Crossbow | 0.511 | 0.531 – 0.591 | 0.442 – 1.245 | 24 | 56% / 58% | 73,504 | 227.8 | 181.7 – 297.6 | 976 Emerald Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Rune 2H Crossbow | 0.628 | 0.623 – 0.659 | 0.517 – 0.733 | 31.4 | 36% / 55% | 80,319 | 248.9 | 200.1 – 326.3 | 968 Emerald Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Rune 2H Crossbow | 0.42 | 0.415 – 0.439 | 0.344 – 0.491 | 14.8 | 22% / 75% | 113,195 | 350.8 | 283.6 – 460.5 | 985 Emerald Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Rune 2H Crossbow | 0.542 | 0.535 – 0.567 | 0.447 – 0.632 | 23.2 | 28% / 73% | 112,893 | 349.8 | 282.2 – 458 | 976 Emerald Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Rune 2H Crossbow | 0.063 | 0.07 – 0.6 | 0.056 – 0.79 | 2.8 | 37% / 76% | 113,332 | 351.2 | 280 – 454.5 | 997 Emerald Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Rune 2H Crossbow | 0.537 | 0.531 – 0.562 | 0.443 – 0.627 | 21.8 | 28% / 74% | 108,330 | 335.7 | 271.1 – 439.8 | 978 Emerald Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Rune 2H Crossbow | 0.475 | 0.471 – 0.497 | 0.392 – 0.556 | 19.5 | 25% / 73% | 113,317 | 351.1 | 284.2 – 460.4 | 980 Emerald Bolts | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Rune 2H Crossbow | 0.439 | 0.433 – 0.458 | 0.359 – 0.512 | 16.7 | 25% / 62% | 94,597 | 293.1 | 237.1 – 384.9 | 983 Emerald Bolts | 0.97 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Rune 2H Crossbow | 1.034 | 1.024 – 1.082 | 0.852 – 1.204 | 38.8 | 51% / 63% | 69,052 | 214 | 171.8 – 280.4 | 960 Emerald Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Rune 2H Crossbow | 0.426 | 0.42 – 0.444 | 0.349 – 0.497 | 14.8 | 25% / 63% | 117,684 | 364.7 | 294.9 – 478.8 | 985 Emerald Bolts | 0.39 | Desert Plains |
| Sea Drake | 70 | Powerful | Rune 2H Crossbow | 0.28 | 0.276 – 0.292 | 0.228 – 0.326 | 6.9 | 17% / 6% | 103,297 | 320.1 | 258.4 – 418.6 | 993 Emerald Bolts | 0.34 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Rune 2H Crossbow | 0.006 | 0.006 – 0.471 | 0.005 – 0.622 | 0.2 | 33% / 68% | 102,374 | 317.2 | 255 – 412.3 | 1,000 Emerald Bolts | 1.44 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Rune 2H Crossbow | 0.591 | 0.583 – 0.616 | 0.484 – 0.688 | 21.4 | 34% / 6% | 93,409 | 289.5 | 233.9 – 379.2 | 978 Emerald Bolts | 0.01 | Glowing Depths |
| Glowsquid | 72 | Powerful | Rune 2H Crossbow | 0.993 | 0.981 – 1.032 | 0.814 – 1.155 | 33.9 | 49% / 64% | 77,543 | 240.3 | 193.1 – 315.5 | 966 Emerald Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Rune 2H Crossbow | 0.379 | 0.373 – 0.395 | 0.309 – 0.44 | 12.2 | 22% / 65% | 109,770 | 340.2 | 274.9 – 445.8 | 988 Emerald Bolts | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Rune 2H Crossbow | 0.951 | 0.941 – 0.993 | 0.784 – 1.109 | 29.1 | 48% / 65% | 80,042 | 248 | 199.5 – 324.6 | 970 Emerald Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Rune 2H Crossbow | 0.455 | 0.449 – 0.474 | 0.372 – 0.53 | 15 | 27% / 65% | 138,461 | 429.1 | 347 – 563.4 | 985 Emerald Bolts | 10.18 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Rune 2H Crossbow | 0.907 | 0.894 – 0.945 | 0.741 – 1.053 | 21.8 | 46% / 66% | 83,406 | 258.5 | 208.8 – 338.6 | 978 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.339 | 0 – 0.445 | — | 28% / 73% |  |  | 234.1 – 388.2 | 0 Emerald Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Rune 2H Crossbow | 0.481 | 0.473 – 0.501 | 0.393 – 0.558 | 14.6 | 23% / 7% | 106,648 | 330.5 | 267.2 – 433.8 | 985 Emerald Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Rune 2H Crossbow | 0.612 | 0.6 – 0.634 | 0.497 – 0.71 | 4.9 | 35% / 74% | 97,248 | 301.4 | 243.1 – 394.3 | 995 Emerald Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Rune 2H Crossbow | 0.306 | 0.301 – 0.319 | 0.249 – 0.355 | 7 | 17% / 79% | 144,712 | 448.4 | 362 – 586.4 | 993 Emerald Bolts | 2.99 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Rune 2H Crossbow | 0.541 | 0.535 – 0.566 | 0.445 – 0.632 | 20.3 | 29% / 78% | 144,352 | 447.3 | 361.8 – 586.4 | 979 Emerald Bolts | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Rune 2H Crossbow | 0.225 | 0.233 – 0.259 | 0.194 – 0.482 | 7.2 | 22% / 72% | 121,391 | 376.2 | 303.4 – 491.9 | 993 Emerald Bolts | 2.71 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Rune 2H Crossbow | 0.962 | 0.951 – 1.003 | 0.789 – 1.121 | 25.1 | 5% / 71% | 159,201 | 493.3 | 397.3 – 645.3 | 974 Emerald Bolts | 19.99 | Windy Plains |
| Baby Wurm | 79 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.334 | 0 – 0.437 | — | 27% / 72% |  |  | 398.1 – 660.5 | 0 Emerald Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Rune 2H Crossbow | 0.256 | 0.266 – 0.295 | 0.22 – 0.553 | 8.5 | 25% / 7% | 108,443 | 336.1 | 271.2 – 438.8 | 991 Emerald Bolts | 0.06 | Dreary Barrens |
| Nightwing | 79 | Powerful | Rune 2H Crossbow | 0.348 | 0.384 – 0.645 | 0.311 – 0.849 | 11.7 | 42% / 77% | 127,663 | 395.6 | 319.7 – 516.7 | 988 Emerald Bolts | 1.55 | Dreary Barrens |
| Vampire | 79 | Powerful | Rune 2H Crossbow | 0.273 | 0.269 – 0.284 | 0.222 – 0.316 | 9.3 | 16% / 68% | 118,904 | 368.5 | 297.6 – 481.9 | 990 Emerald Bolts | 4.32 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Rune 2H Crossbow | 0.388 | 0.382 – 0.404 | 0.315 – 0.45 | 7.8 | 2% / 73% | 144,041 | 446.4 | 360.3 – 583.6 | 992 Emerald Bolts | 14.71 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Rune 2H Crossbow | 0.339 | 0.333 – 0.353 | 0.276 – 0.393 | 6.8 | 19% / 8% | 155,647 | 482.3 | 389.3 – 630.7 | 993 Emerald Bolts | 24.1 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Rune 2H Crossbow | 0.356 | 0.35 – 0.37 | 0.29 – 0.414 | 7.1 | 23% / 86% | 206,072 | 638.6 | 515.4 – 832.3 | 993 Emerald Bolts | 43.03 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Rune 2H Crossbow | 0.175 | 0.194 – 0.422 | 0.156 – 0.558 | 5.7 | 27% / 77% | 161,368 | 500.1 | 403.1 – 652.4 | 994 Emerald Bolts | 4.97 | Dreary Barrens |
| Moongazer | 81 | Powerful | Rune 2H Crossbow | 0.25 | 0.259 – 0.285 | 0.215 – 0.427 | 5 | 2% / 74% | 41,039 | 127.2 | 102.5 – 166.4 | 995 Emerald Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Rune 2H Crossbow | 0.4 | 0.394 – 0.417 | 0.326 – 0.465 | 9.6 | 23% / 81% | 192,564 | 596.7 | 481.9 – 780.6 | 990 Emerald Bolts | 24.1 | Windy Plains |
| Elder Vampire | 82 | Powerful | Rune 2H Crossbow | 0.25 | 0.246 – 0.26 | 0.204 – 0.29 | 6.3 | 15% / 7% | 184,300 | 571.1 | 460.9 – 747 | 994 Emerald Bolts | 47.81 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.339 | 0 – 0.447 | — | 25% / 73% |  |  | 339 – 561.4 | 0 Emerald Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Rune 2H Crossbow | 0.224 | 0.22 – 0.233 | 0.182 – 0.26 | 4.8 | 14% / 73% | 170,249 | 527.6 | 425.6 – 690.3 | 995 Emerald Bolts | 54.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Rune 2H Crossbow | 0.033 | 0.036 – 0.302 | 0.029 – 0.386 | 0.3 | 28% / 74% | 176,281 | 546.3 | 439.2 – 713.7 | 1,000 Emerald Bolts | 45.82 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Rune 2H Crossbow | 0.211 | 0.217 – 0.235 | 0.182 – 0.306 | 2.3 | 17% / 78% | 165,577 | 513.1 | 413.4 – 670.2 | 998 Emerald Bolts | 32.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Rune 2H Crossbow | 0.397 | 0.413 – 0.458 | 0.342 – 0.818 | 12.4 | 39% / 71% | 138,652 | 429.7 | 347.2 – 561.1 | 987 Emerald Bolts | 18.38 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Rune 2H Crossbow | 0.534 | 0.526 – 0.557 | 0.435 – 0.62 | 11.4 | 28% / 74% | 188,705 | 584.8 | 472.6 – 766 | 988 Emerald Bolts | 42.02 | Windy Plains |
| Black Dragon | 85 | Powerful | Rune 2H Crossbow | 0.231 | 0.227 – 0.24 | 0.188 – 0.268 | 4.7 | 14% / 82% | 185,450 | 574.7 | 463.6 – 750.3 | 995 Emerald Bolts | 53.04 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Rune 2H Crossbow | 0.899 | 0.882 – 0.934 | 0.735 – 1.043 | 17.6 | 54% / 81% | 216,774 | 671.8 | 543.5 – 881.6 | 982 Emerald Bolts | 51.87 | Windy Plains |
| Blood Imp | 86 | Powerful | Rune 2H Crossbow | 0.163 | 0.16 – 0.17 | 0.133 – 0.19 | 3.3 | 11% / 74% | 169,189 | 524.3 | 422.8 – 685.4 | 997 Emerald Bolts | 20.72 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Rune 2H Crossbow | 0.57 | 0.56 – 0.592 | 0.464 – 0.66 | 11 | 31% / 75% | 160,038 | 495.9 | 400.8 – 649.4 | 989 Emerald Bolts | 38.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Rune 2H Crossbow | 0.193 | 0.19 – 0.201 | 0.157 – 0.224 | 3.5 | 13% / 75% | 180,735 | 560.1 | 451.7 – 732.2 | 996 Emerald Bolts | 65.08 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Rune 2H Crossbow | 0.244 | 0.24 – 0.254 | 0.198 – 0.283 | 4.3 | 16% / 73% | 187,819 | 582 | 469.5 – 761.3 | 996 Emerald Bolts | 58.83 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Rune 2H Crossbow | 0.205 | 0.202 – 0.214 | 0.167 – 0.239 | 3.5 | 13% / 83% | 193,689 | 600.2 | 484.1 – 783.6 | 996 Emerald Bolts | 62.04 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Rune 2H Crossbow | 0.232 | 0.227 – 0.24 | 0.188 – 0.269 | 3.6 | 16% / 73% | 193,271 | 598.9 | 483 – 783 | 996 Emerald Bolts | 71.92 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Rune 2H Crossbow | 0.29 | 0.285 – 0.302 | 0.236 – 0.337 | 5.5 | 19% / 7% | 195,645 | 606.3 | 489.2 – 793.1 | 994 Emerald Bolts | 76.66 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Rune 2H Crossbow | 0.257 | 0.252 – 0.267 | 0.209 – 0.298 | 4 | 16% / 82% | 206,261 | 639.2 | 515.5 – 834.5 | 996 Emerald Bolts | 66.03 | Bloodlands |
| Blood Summoner | 90 | Powerful | Rune 2H Crossbow | 0.511 | 0.501 – 0.531 | 0.416 – 0.593 | 7.9 | 29% / 76% | 181,284 | 561.8 | 453.5 – 734.4 | 992 Emerald Bolts | 49.48 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Rune 2H Crossbow | 0.198 | 0.194 – 0.206 | 0.161 – 0.23 | 3.7 | 12% / 8% | 193,615 | 600 | 483.9 – 784.5 | 996 Emerald Bolts | 70.15 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Rune 2H Crossbow | 0.168 | 0.165 – 0.174 | 0.136 – 0.195 | 0.8 | 11% / 85% | 193,888 | 600.8 | 484.2 – 781.3 | 999 Emerald Bolts | 62.53 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Rune 2H Crossbow | 0.354 | 0.347 – 0.368 | 0.288 – 0.41 | 6.3 | 2% / 75% | 179,709 | 556.9 | 449.4 – 728.3 | 994 Emerald Bolts | 57.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Rune 2H Crossbow | 0.272 | 0.267 – 0.283 | 0.221 – 0.315 | 4.8 | 19% / 71% | 206,087 | 638.6 | 515.2 – 835.6 | 995 Emerald Bolts | 89.77 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Rune 2H Crossbow | 0.422 | 0.413 – 0.437 | 0.343 – 0.489 | 3.4 | 26% / 8% | 167,156 | 518 | 417.7 – 677.2 | 996 Emerald Bolts | 30.94 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Rune 2H Crossbow | 0.314 | 0.308 – 0.327 | 0.255 – 0.364 | 5.4 | 22% / 71% | 208,113 | 644.9 | 520.3 – 843.6 | 994 Emerald Bolts | 92.78 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Rune 2H Crossbow | 0.249 | 0.245 – 0.26 | 0.203 – 0.289 | 5 | 15% / 83% | 270,419 | 838 | 676.1 – 1,094.1 | 995 Emerald Bolts | 129.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.21 | 0 – 0.275 | — | 19% / 79% |  |  | 423.8 – 704.6 | 0 Emerald Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.144 | 0 – 0.19 | — | 12% / 76% |  |  | 449.9 – 747.1 | 0 Emerald Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Rune 2H Crossbow | 0.184 | 0.18 – 0.19 | 0.149 – 0.213 | 1.3 | 12% / 84% | 184,594 | 572 | 461.1 – 746.7 | 999 Emerald Bolts | 53.66 | Storm Valley |
| Storm Elemental | 92 | Powerful | Rune 2H Crossbow | 0.288 | 0.284 – 0.301 | 0.234 – 0.335 | 5.5 | 16% / 78% | 140,902 | 436.6 | 352.3 – 571.2 | 994 Emerald Bolts | 8.98 | Storm Valley |
| Storm Fang | 92 | Powerful | Rune 2H Crossbow | 0.144 | 0.142 – 0.15 | 0.117 – 0.168 | 2.9 | 1% / 76% | 216,085 | 669.6 | 540 – 875.1 | 997 Emerald Bolts | 69.96 | Storm Valley |
| Storm Lynx | 92 | Powerful | Rune 2H Crossbow | 0.199 | 0.196 – 0.207 | 0.161 – 0.231 | 4.3 | 12% / 84% | 207,684 | 643.6 | 519.1 – 840.2 | 996 Emerald Bolts | 56.31 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Rune 2H Crossbow | 0.153 | 0.151 – 0.16 | 0.125 – 0.178 | 3 | 9% / 82% | 241,086 | 747.1 | 602.4 – 975.3 | 997 Emerald Bolts | 116.76 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Rune 2H Crossbow | 0.17 | 0.167 – 0.177 | 0.138 – 0.197 | 3.4 | 11% / 77% | 194,062 | 601.4 | 485 – 786.1 | 997 Emerald Bolts | 105.51 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Rune 2H Crossbow | 0.225 | 0.221 – 0.234 | 0.183 – 0.261 | 4.7 | 15% / 74% | 188,603 | 584.5 | 471.5 – 764.7 | 995 Emerald Bolts | 55.17 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Rune 2H Crossbow | 0.037 | 0.041 – 0.351 | 0.033 – 0.466 | 0.9 | 25% / 83% | 184,930 | 573.1 | 460.8 – 747.5 | 999 Emerald Bolts | 69.49 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Rune 2H Crossbow | 0.044 | 0.049 – 0.485 | 0.039 – 0.641 | 1 | 31% / 76% | 160,482 | 497.3 | 399.9 – 649.1 | 999 Emerald Bolts | 51.45 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Rune 2H Crossbow | 0.277 | 0.273 – 0.289 | 0.226 – 0.322 | 5.2 | 16% / 78% | 216,606 | 671.2 | 541.5 – 878.1 | 995 Emerald Bolts | 92.6 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Rune 2H Crossbow | 0.161 | 0.157 – 0.167 | 0.131 – 0.186 | 1.9 | 11% / 77% | 176,105 | 545.7 | 439.9 – 712.7 | 998 Emerald Bolts | 59.09 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Rune 2H Crossbow | 0 | 0 – 0.309 | 0 – 0.405 | — | 24% / 75% |  |  | 423.6 – 702 | 0 Emerald Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Rune 2H Crossbow | 0.001 | 0.001 – 0.427 | 0.001 – 0.563 | 0 | 31% / 82% | 184,911 | 573 | 460.6 – 747.9 | 1,000 Emerald Bolts | 71.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Rune 2H Crossbow | 0.007 | 0.007 – 0.458 | 0.006 – 0.605 | 0.1 | 3% / 76% | 131,235 | 406.7 | 326.9 – 530.8 | 1,000 Emerald Bolts | 16.61 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Rune 2H Crossbow | 0.208 | 0.203 – 0.215 | 0.169 – 0.241 | 2.5 | 15% / 75% | 221,175 | 685.4 | 552.6 – 895.5 | 997 Emerald Bolts | 99.2 | Drowned Abyss |
| Drowned One | 95 | Powerful | Rune 2H Crossbow | 0.458 | 0.449 – 0.475 | 0.372 – 0.531 | 6.5 | 27% / 78% | 205,825 | 637.8 | 514.8 – 834.1 | 993 Emerald Bolts | 69.74 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Rune 2H Crossbow | 0.144 | 0.141 – 0.149 | 0.117 – 0.167 | 2 | 9% / 83% | 185,523 | 574.9 | 463.5 – 750.6 | 998 Emerald Bolts | 32.52 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Rune 2H Crossbow | 0.452 | 0.443 – 0.468 | 0.367 – 0.524 | 5.2 | 26% / 78% | 180,560 | 559.5 | 451.4 – 732 | 995 Emerald Bolts | 62.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Rune 2H Crossbow | 0.217 | 0.212 – 0.224 | 0.176 – 0.251 | 0.3 | 13% / 82% | 114,454 | 354.7 | 285.8 – 463.4 | 1,000 Emerald Bolts | 21.11 | Kraken's Domain (dungeon) |

### Mốc 70

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Dawnsteel Spear | 0.753 | 0.726 – 0.875 | 0.561 – 3.447 | 484.1 | 93% / 2% | 12 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dawnsteel Spear | 0.759 | 0.73 – 0.882 | 0.565 – 3.771 | 487.7 | 93% / 2% | 7 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dawnsteel Spear | 0.742 | 0.714 – 0.86 | 0.555 – 3.098 | 477.1 | 92% / 22% | 318 | 0.4 | 0.3 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dawnsteel Spear | 1.401 | 1.346 – 1.609 | 1.061 – 3.593 | 450.5 | 91% / 3% | 43 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dawnsteel Spear | 1.419 | 1.358 – 1.627 | 1.073 – 3.957 | 456.2 | 92% / 3% | 18 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dawnsteel Spear | 1.701 | 1.628 – 1.938 | 1.29 – 3.683 | 437.4 | 91% / 3% | 53 | 0.1 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dawnsteel Spear | 1.85 | 1.789 – 2.093 | 1.437 – 3.402 | 396.5 | 88% / 46% | 1,730 | 2 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dawnsteel Spear | 1.671 | 1.614 – 1.901 | 1.273 – 3.579 | 429.7 | 88% / 5% | 186 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dawnsteel Spear | 2.172 | 2.098 – 2.454 | 1.686 – 3.837 | 398.9 | 9% / 4% | 107 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dawnsteel Spear | 1.969 | 1.896 – 2.236 | 1.506 – 4.027 | 422 | 89% / 8% | 204 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dawnsteel Spear | 3.216 | 3.144 – 3.494 | 2.62 – 4.422 | 258.4 | 88% / 7% | 310 | 0.3 | 0.3 – 0.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dawnsteel Spear | 2.372 | 2.31 – 2.683 | 1.839 – 3.85 | 381.2 | 86% / 5% | 229 | 0.3 | 0.2 – 0.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dawnsteel Spear | 1.943 | 1.886 – 2.194 | 1.534 – 3.29 | 356.9 | 79% / 69% | 5,409 | 6.1 | 4.7 – 8.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dawnsteel Spear | 2.629 | 2.573 – 2.872 | 2.14 – 3.723 | 260 | 77% / 74% | 11,169 | 12.6 | 9.8 – 16.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dawnsteel Spear | 2.749 | 2.665 – 3.092 | 2.172 – 4.316 | 353.5 | 85% / 14% | 1,806 | 2 | 1.6 – 2.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dawnsteel Spear | 3.328 | 3.253 – 3.676 | 2.696 – 4.615 | 305.6 | 83% / 13% | 2,878 | 3.2 | 2.5 – 4.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dawnsteel Spear | 3.203 | 3.128 – 3.512 | 2.595 – 4.458 | 274.5 | 84% / 9% | 998 | 1.1 | 0.9 – 1.5 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dawnsteel Spear | 2.468 | 2.405 – 2.753 | 1.994 – 3.727 | 317.4 | 76% / 1% | 2,046 | 2.3 | 1.8 – 3.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dawnsteel Spear | 2.774 | 2.738 – 2.938 | 2.304 – 3.348 | 118.9 | 63% / 82% | 22,571 | 25.5 | 20.2 – 32.9 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dawnsteel Spear | 3.609 | 3.541 – 3.908 | 2.954 – 4.814 | 244.2 | 8% / 18% | 5,462 | 6.2 | 4.8 – 8.1 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dawnsteel Spear | 2.471 | 2.43 – 2.65 | 2.061 – 3.185 | 176.5 | 59% / 82% | 23,972 | 27.1 | 21.3 – 35.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dawnsteel Spear | 2.226 | 2.197 – 2.404 | 1.846 – 3.051 | 204.4 | 59% / 82% | 28,612 | 32.4 | 25.5 – 42.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dawnsteel Spear | 2.942 | 2.869 – 3.257 | 2.378 – 4.306 | 315.2 | 8% / 2% | 4,183 | 4.7 | 3.7 – 6.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dawnsteel Spear | 3.758 | 3.693 – 4.046 | 3.114 – 4.852 | 210.1 | 78% / 23% | 9,815 | 11.1 | 8.8 – 14.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dawnsteel Spear | 3.892 | 3.822 – 4.181 | 3.224 – 4.947 | 208.5 | 79% / 24% | 7,327 | 8.3 | 6.5 – 10.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dawnsteel Spear | 1.975 | 1.946 – 2.133 | 1.644 – 2.712 | 181.3 | 51% / 84% | 33,107 | 37.4 | 29.5 – 48.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dawnsteel Spear | 3.172 | 3.118 – 3.372 | 2.646 – 3.957 | 163.1 | 65% / 15% | 4,603 | 5.2 | 4.1 – 6.8 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dawnsteel Spear | 2.268 | 2.553 – 3.615 | 2.059 – 4.811 | 116.7 | 83% / 24% | 4,807 | 5.4 | 4 – 6.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dawnsteel Spear | 2.82 | 2.787 – 3 | 2.344 – 3.514 | 134.3 | 56% / 17% | 10,751 | 12.2 | 9.6 – 15.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dawnsteel Spear | 3.214 | 3.157 – 3.439 | 2.675 – 4.071 | 179.6 | 69% / 17% | 7,049 | 8 | 6.3 – 10.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dawnsteel Spear | 3.754 | 3.689 – 3.988 | 3.135 – 4.595 | 160.9 | 76% / 16% | 7,851 | 8.9 | 7 – 11.5 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dawnsteel Spear | 0.732 | 0.772 – 0.866 | 0.635 – 2.289 | 31.4 | 42% / 86% | 45,910 | 51.9 | 40.1 – 67.5 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dawnsteel Spear | 4.194 | 4.127 – 4.453 | 3.5 – 5.097 | 168.5 | 77% / 28% | 14,793 | 16.7 | 13.1 – 21.8 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dawnsteel Spear | 2.839 | 2.805 – 3.011 | 2.358 – 3.453 | 121.7 | 54% / 18% | 11,017 | 12.4 | 9.8 – 16.1 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dawnsteel Spear | 1.911 | 1.89 – 2.021 | 1.585 – 2.344 | 91 | 4% / 86% | 42,021 | 47.5 | 37.6 – 60.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dawnsteel Spear | 3.9 | 3.823 – 4.183 | 3.246 – 4.9 | 192.8 | 77% / 28% | 9,866 | 11.2 | 8.8 – 14.6 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dawnsteel Spear | 2.948 | 2.914 – 3.122 | 2.455 – 3.62 | 118.5 | 57% / 18% | 7,353 | 8.3 | 6.6 – 10.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dawnsteel Spear | 4.003 | 3.941 – 4.252 | 3.345 – 4.938 | 171.6 | 76% / 29% | 11,792 | 13.3 | 10.4 – 17.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dawnsteel Spear | 1.761 | 1.743 – 1.861 | 1.463 – 2.11 | 68.6 | 35% / 87% | 84,820 | 95.9 | 77 – 124 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dawnsteel Spear | 3.952 | 3.905 – 4.123 | 3.288 – 4.607 | 62 | 71% / 41% | 22,291 | 25.2 | 20.3 – 32.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dawnsteel Spear | 4.138 | 4.058 – 4.335 | 3.421 – 4.87 | 100.4 | 68% / 37% | 21,654 | 24.5 | 19.4 – 31.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dawnsteel Spear | 2.879 | 2.843 – 3.063 | 2.392 – 3.577 | 132.2 | 57% / 18% | 10,705 | 12.1 | 9.6 – 15.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dawnsteel Spear | 3.995 | 3.926 – 4.244 | 3.323 – 4.85 | 142.7 | 72% / 32% | 19,812 | 22.4 | 17.7 – 29.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dawnsteel Spear | 1.495 | 1.565 – 1.818 | 1.294 – 4.344 | 76.9 | 76% / 31% | 21,834 | 24.7 | 18.1 – 31.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dawnsteel Spear | 1.555 | 1.543 – 1.648 | 1.295 – 1.862 | 57.1 | 3% / 88% | 49,214 | 55.6 | 44.7 – 72.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dawnsteel Spear | 1.506 | 1.665 – 3.356 | 1.35 – 4.393 | 53.8 | 75% / 2% | 8,023 | 9.1 | 6.7 – 11.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dawnsteel Spear | 4.175 | 4.102 – 4.421 | 3.47 – 5.057 | 141.3 | 75% / 32% | 12,713 | 14.4 | 11.4 – 18.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dawnsteel Spear | 3.291 | 3.247 – 3.479 | 2.733 – 3.969 | 111.4 | 62% / 2% | 12,704 | 14.4 | 11.3 – 18.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dawnsteel Spear | 1.021 | 1.08 – 1.223 | 0.893 – 3.002 | 46.9 | 52% / 2% | 17,126 | 19.4 | 14.7 – 25.2 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dawnsteel Spear | 4.019 | 3.959 – 4.248 | 3.338 – 4.843 | 123 | 7% / 41% | 27,257 | 30.8 | 24.4 – 39.9 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dawnsteel Spear | 0.975 | 1.028 – 1.142 | 0.846 – 2.849 | 33.9 | 47% / 22% | 14,031 | 15.9 | 12.3 – 20.7 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dawnsteel Spear | 2.711 | 2.679 – 2.859 | 2.244 – 3.289 | 96.8 | 5% / 21% | 12,678 | 14.3 | 11.4 – 18.5 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dawnsteel Spear | 0.902 | 0.954 – 1.072 | 0.785 – 2.63 | 35.1 | 44% / 23% | 23,536 | 26.6 | 20.6 – 34.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dawnsteel Spear | 3.536 | 3.49 – 3.691 | 2.931 – 4.107 | 69.9 | 61% / 25% | 17,669 | 20 | 16 – 26 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dawnsteel Spear | 4.18 | 4.113 – 4.408 | 3.461 – 5.027 | 119.4 | 72% / 36% | 26,038 | 29.4 | 23.3 – 38 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dawnsteel Spear | 3.082 | 3.04 – 3.28 | 2.562 – 3.865 | 141.5 | 58% / 38% | 34,718 | 39.2 | 31.1 – 50.9 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dawnsteel Spear | 2.413 | 2.386 – 2.545 | 2.001 – 2.853 | 67.5 | 43% / 25% | 17,712 | 20 | 16.1 – 26 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dawnsteel Spear | 0.839 | 0.836 – 0.889 | 0.696 – 1.008 | 27 | 14% / 24% | 23,557 | 26.6 | 21.4 – 34.8 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dawnsteel Spear | 0.531 | 0.557 – 0.618 | 0.459 – 1.542 | 19.5 | 27% / 89% | 98,118 | 110.9 | 88.3 – 143.9 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dawnsteel Spear | 1.118 | 1.107 – 1.192 | 0.928 – 1.411 | 71.8 | 24% / 89% | 109,525 | 123.8 | 99.2 – 159.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dawnsteel Spear | 0.486 | 0.539 – 2.015 | 0.434 – 2.631 | 13 | 46% / 89% | 61,280 | 69.3 | 53.7 – 88.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dawnsteel Spear | 2.474 | 2.445 – 2.599 | 2.051 – 2.915 | 67.7 | 43% / 24% | 22,006 | 24.9 | 20 – 32.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dawnsteel Spear | 3.609 | 3.572 – 3.775 | 3.001 – 4.211 | 62.7 | 58% / 49% | 46,891 | 53 | 42.6 – 68.8 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dawnsteel Spear | 1.486 | 1.474 – 1.563 | 1.23 – 1.742 | 37.5 | 28% / 89% | 66,953 | 75.7 | 60.8 – 98.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dawnsteel Spear | 3.626 | 3.558 – 3.795 | 2.991 – 4.295 | 97.1 | 61% / 4% | 39,490 | 44.6 | 35.4 – 57.5 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dawnsteel Spear | 0.97 | 1.023 – 1.136 | 0.842 – 3.034 | 32 | 51% / 27% | 26,127 | 29.5 | 22.8 – 38.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dawnsteel Spear | 3.619 | 3.561 – 3.778 | 2.991 – 4.249 | 81.6 | 6% / 48% | 43,092 | 48.7 | 38.8 – 63.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dawnsteel Spear | 0.802 | 0.883 – 2.963 | 0.718 – 3.831 | 19.8 | 62% / 31% | 36,615 | 41.4 | 31.7 – 53.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dawnsteel Spear | 1.28 | 1.263 – 1.339 | 1.055 – 1.496 | 20.6 | 24% / 89% | 106,815 | 120.8 | 97.6 – 156.6 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dawnsteel Spear | 3.031 | 2.999 – 3.17 | 2.518 – 3.539 | 63.9 | 53% / 32% | 25,157 | 28.4 | 22.9 – 36.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dawnsteel Spear | 1.511 | 1.674 – 3.711 | 1.354 – 4.771 | 35.3 | 72% / 5% | 38,903 | 44 | 33.7 – 56.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dawnsteel Spear | 1.223 | 1.346 – 2.738 | 1.096 – 3.535 | 31.4 | 58% / 27% | 27,788 | 31.4 | 24.3 – 40.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dawnsteel Spear | 0.646 | 0.713 – 1.385 | 0.577 – 1.819 | 13.2 | 31% / 9% | 121,406 | 137.3 | 110.1 – 176 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dawnsteel Spear | 1.147 | 1.195 – 1.33 | 0.992 – 2.762 | 24.2 | 45% / 31% | 38,517 | 43.5 | 34.8 – 56.9 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dawnsteel Spear | 0.585 | 0.609 – 0.675 | 0.503 – 1.346 | 12.3 | 24% / 9% | 123,744 | 139.9 | 112.9 – 180.3 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dawnsteel Spear | 1.686 | 1.774 – 1.953 | 1.461 – 4.201 | 35.5 | 65% / 5% | 48,491 | 54.8 | 42.9 – 71.7 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dawnsteel Spear | 1.22 | 1.209 – 1.28 | 1.008 – 1.426 | 26.1 | 23% / 9% | 112,385 | 127.1 | 102.3 – 164.5 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dawnsteel Spear | 1.309 | 1.292 – 1.364 | 1.069 – 1.528 | 15.3 | 25% / 41% | 41,870 | 47.3 | 38.3 – 62.2 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dawnsteel Spear | 1.478 | 1.465 – 1.553 | 1.223 – 1.729 | 27.9 | 26% / 36% | 50,942 | 57.6 | 46.4 – 75.3 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dawnsteel Spear | 0.49 | 0.512 – 0.568 | 0.422 – 1.15 | 9.8 | 2% / 9% | 129,112 | 146 | 117.9 – 187.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dawnsteel Spear | 1.934 | 1.916 – 2.035 | 1.601 – 2.268 | 41.4 | 34% / 29% | 37,361 | 42.2 | 33.9 – 55.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dawnsteel Spear | 2.86 | 2.834 – 3.009 | 2.369 – 3.352 | 43.3 | 46% / 6% | 75,267 | 85.1 | 68.3 – 111.4 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dawnsteel Spear | 3.438 | 3.402 – 3.596 | 2.858 – 4.013 | 63.1 | 56% / 58% | 74,293 | 84 | 67.5 – 109 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dawnsteel Spear | 0.753 | 0.831 – 3.328 | 0.673 – 4.333 | 14 | 65% / 61% | 77,908 | 88.1 | 67.9 – 113.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dawnsteel Spear | 3.449 | 3.413 – 3.605 | 2.873 – 4.02 | 59.9 | 56% / 6% | 72,521 | 82 | 65.9 – 106.4 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dawnsteel Spear | 3.187 | 3.143 – 3.328 | 2.64 – 3.71 | 56.1 | 52% / 55% | 71,465 | 80.8 | 64.9 – 105.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dawnsteel Spear | 1.352 | 1.341 – 1.417 | 1.115 – 1.58 | 22 | 24% / 36% | 48,092 | 54.4 | 43.9 – 71.2 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dawnsteel Spear | 0.92 | 0.908 – 0.959 | 0.751 – 1.073 | 14.8 | 17% / 91% | 113,392 | 128.2 | 103.7 – 164.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dawnsteel Spear | 1.332 | 1.314 – 1.39 | 1.094 – 1.555 | 19.9 | 23% / 37% | 61,322 | 69.3 | 56.1 – 90.9 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dawnsteel Spear | 0.883 | 0.87 – 0.92 | 0.719 – 1.026 | 9.3 | 16% / 33% | 51,285 | 58 | 46.8 – 75.8 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dawnsteel Spear | 0.281 | 0.31 – 2.874 | 0.249 – 3.73 | 4.6 | 61% / 41% | 55,728 | 63 | 48.9 – 81 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dawnsteel Spear | 2.027 | 2.004 – 2.113 | 1.669 – 2.36 | 31.4 | 35% / 36% | 50,429 | 57 | 45.8 – 74.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dawnsteel Spear | 0.857 | 0.846 – 0.895 | 0.702 – 1 | 12.5 | 17% / 91% | 124,130 | 140.3 | 113.4 – 180.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dawnsteel Spear | 2.594 | 2.569 – 2.717 | 2.138 – 3.02 | 35.9 | 47% / 38% | 55,788 | 63.1 | 50.6 – 82.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dawnsteel Spear | 0.831 | 0.818 – 0.866 | 0.677 – 0.966 | 10.9 | 16% / 91% | 125,862 | 142.3 | 115 – 182.8 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dawnsteel Spear | 1.56 | 1.54 – 1.626 | 1.277 – 1.817 | 22 | 27% / 43% | 81,670 | 92.3 | 74.5 – 120.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dawnsteel Spear | 0.787 | 0.775 – 0.819 | 0.641 – 0.913 | 8.1 | 16% / 91% | 128,982 | 145.8 | 117.7 – 187.4 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dawnsteel Spear | 0.003 | 0.003 – 2.315 | 0.002 – 3.033 | 0 | 56% / 51% | 61,612 | 69.7 | 56 – 90.5 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dawnsteel Spear | 0.712 | 0.702 – 0.742 | 0.58 – 0.828 | 9.2 | 14% / 92% | 152,980 | 172.9 | 139.7 – 221.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dawnsteel Spear | 0.481 | 0.471 – 0.498 | 0.39 – 0.558 | 1.6 | 11% / 92% | 133,147 | 150.5 | 121.3 – 193.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dawnsteel Spear | 2.204 | 2.171 – 2.295 | 1.799 – 2.556 | 21.8 | 37% / 67% | 106,075 | 119.9 | 96.8 – 157.1 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dawnsteel Spear | 2.8 | 2.766 – 2.927 | 2.298 – 3.252 | 45 | 46% / 65% | 104,246 | 117.9 | 94.7 – 154.2 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dawnsteel Spear | 0.346 | 0.358 – 0.398 | 0.298 – 0.712 | 4.8 | 13% / 92% | 170,474 | 192.7 | 155.3 – 247.8 |  | 0.03 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dawnsteel Spear | 0.396 | 0.39 – 0.413 | 0.322 – 0.461 | 4.4 | 8% / 92% | 229,292 | 259.2 | 209.1 – 333.4 |  | 8.87 | Windy Plains |
| Baby Wurm | 79 | Slash | Dawnsteel Spear | 0 | 0 – 2.276 | 0 – 2.993 | — | 54% / 49% |  |  | 88.3 – 145.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dawnsteel Spear | 0.405 | 0.419 – 0.464 | 0.349 – 0.842 | 5.8 | 15% / 91% | 155,196 | 175.5 | 141.4 – 225.6 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dawnsteel Spear | 2.169 | 2.386 – 3.355 | 1.943 – 4.382 | 31.3 | 67% / 65% | 93,112 | 105.3 | 83.6 – 136.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dawnsteel Spear | 1.202 | 1.187 – 1.256 | 0.988 – 1.405 | 17.6 | 21% / 44% | 67,852 | 76.7 | 62.1 – 100.7 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dawnsteel Spear | 0.581 | 0.57 – 0.605 | 0.472 – 0.674 | 5 | 12% / 92% | 197,629 | 223.4 | 180.2 – 287.3 |  | 5.25 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dawnsteel Spear | 2.385 | 2.351 – 2.487 | 1.948 – 2.769 | 20.4 | 41% / 69% | 117,943 | 133.3 | 107.8 – 174.8 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dawnsteel Spear | 1.232 | 1.213 – 1.284 | 1.004 – 1.429 | 10.6 | 23% / 79% | 170,249 | 192.5 | 155.5 – 252 |  | 1.06 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dawnsteel Spear | 1.791 | 1.967 – 3.312 | 1.604 – 4.305 | 25 | 66% / 64% | 116,581 | 131.8 | 104.2 – 170.5 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dawnsteel Spear | 0.379 | 0.392 – 0.432 | 0.326 – 0.628 | 3.2 | 12% / 92% | 107,274 | 121.3 | 97.7 – 156 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dawnsteel Spear | 1.374 | 1.352 – 1.431 | 1.122 – 1.594 | 14.1 | 23% / 7% | 147,455 | 166.7 | 134.8 – 218.8 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dawnsteel Spear | 1.13 | 1.112 – 1.177 | 0.921 – 1.31 | 12.1 | 2% / 46% | 108,949 | 123.2 | 99.5 – 161.4 |  | 2.42 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dawnsteel Spear | 0.043 | 0.047 – 2.295 | 0.038 – 3.022 | 0.4 | 52% / 51% | 90,271 | 102.1 | 81.5 – 132 |  | 1.37 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dawnsteel Spear | 1.637 | 1.615 – 1.706 | 1.337 – 1.901 | 15 | 31% / 52% | 107,658 | 121.7 | 98.4 – 159.8 |  | 4.94 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dawnsteel Spear | 0.245 | 0.272 – 0.945 | 0.219 – 1.221 | 0.9 | 27% / 56% | 119,385 | 135 | 108.5 – 176.3 |  | 2.74 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dawnsteel Spear | 0.316 | 0.325 – 0.352 | 0.273 – 0.451 | 1.5 | 1% / 92% | 213,315 | 241.2 | 194.3 – 310.3 |  | 15.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dawnsteel Spear | 0.343 | 0.355 – 0.395 | 0.296 – 0.688 | 4.6 | 13% / 92% | 196,526 | 222.2 | 179 – 285.7 |  | 7.65 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dawnsteel Spear | 0.378 | 0.372 – 0.394 | 0.307 – 0.439 | 3.5 | 8% / 92% | 255,133 | 288.4 | 232.6 – 371 |  | 24.24 | Windy Plains |
| Black Dragon | 85 | Slash | Dawnsteel Spear | 1.71 | 1.681 – 1.781 | 1.396 – 1.984 | 14.9 | 3% / 72% | 143,823 | 162.6 | 131.5 – 213.5 |  | 4.01 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dawnsteel Spear | 1.536 | 1.512 – 1.601 | 1.253 – 1.782 | 12.9 | 27% / 71% | 171,188 | 193.5 | 156.4 – 253.8 |  | 2.19 | Windy Plains |
| Blood Imp | 86 | Slash | Dawnsteel Spear | 0.747 | 0.737 – 0.779 | 0.608 – 0.867 | 6.5 | 14% / 55% | 112,645 | 127.3 | 102.8 – 166.6 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dawnsteel Spear | 0.45 | 0.442 – 0.468 | 0.366 – 0.522 | 3.7 | 1% / 92% | 215,144 | 243.2 | 196.2 – 312.8 |  | 23.74 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dawnsteel Spear | 1.448 | 1.424 – 1.507 | 1.18 – 1.68 | 11.3 | 29% / 55% | 119,280 | 134.8 | 109 – 176.6 |  | 7.82 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dawnsteel Spear | 0.773 | 0.761 – 0.804 | 0.629 – 0.897 | 5.8 | 15% / 52% | 122,858 | 138.9 | 112.1 – 181.7 |  | 5.62 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dawnsteel Spear | 1.538 | 1.511 – 1.599 | 1.254 – 1.781 | 11.3 | 28% / 73% | 152,556 | 172.5 | 139.4 – 225.9 |  | 6.55 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dawnsteel Spear | 0.737 | 0.724 – 0.767 | 0.599 – 0.855 | 4.9 | 15% / 54% | 128,279 | 145 | 117 – 189.7 |  | 9.67 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dawnsteel Spear | 0.931 | 0.914 – 0.968 | 0.758 – 1.08 | 7.6 | 18% / 48% | 120,695 | 136.4 | 110.2 – 178.4 |  | 10.72 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dawnsteel Spear | 1.861 | 1.829 – 1.938 | 1.518 – 2.159 | 12.3 | 35% / 73% | 163,914 | 185.3 | 149.8 – 242.9 |  | 7.35 | Bloodlands |
| Blood Summoner | 90 | Slash | Dawnsteel Spear | 0.398 | 0.39 – 0.414 | 0.323 – 0.461 | 2.6 | 9% / 92% | 238,206 | 269.3 | 217.1 – 346.4 |  | 32.37 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dawnsteel Spear | 2.2 | 2.161 – 2.29 | 1.798 – 2.552 | 17.5 | 4% / 68% | 147,622 | 166.9 | 135 – 219 |  | 9.36 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dawnsteel Spear | 1.284 | 1.257 – 1.329 | 1.042 – 1.489 | 2.5 | 25% / 78% | 158,526 | 179.2 | 144.5 – 234.2 |  | 7.22 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dawnsteel Spear | 0.536 | 0.526 – 0.558 | 0.436 – 0.622 | 4.1 | 12% / 92% | 239,274 | 270.5 | 218.2 – 347.9 |  | 44.15 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dawnsteel Spear | 0.874 | 0.858 – 0.908 | 0.711 – 1.014 | 6.7 | 17% / 49% | 129,955 | 146.9 | 118.6 – 192.1 |  | 16.26 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dawnsteel Spear | 0.706 | 0.692 – 0.732 | 0.574 – 0.82 | 2.5 | 17% / 93% | 210,062 | 237.5 | 191.5 – 305.5 |  | 13.17 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dawnsteel Spear | 1.105 | 1.087 – 1.148 | 0.9 – 1.281 | 8.1 | 22% / 53% | 142,260 | 160.8 | 129.8 – 210.2 |  | 19.18 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dawnsteel Spear | 1.796 | 1.767 – 1.872 | 1.467 – 2.085 | 15.6 | 32% / 74% | 216,631 | 244.9 | 198.1 – 321.7 |  | 33.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dawnsteel Spear | 0 | 0 – 1.541 | 0 – 2.021 | — | 4% / 64% |  |  | 113.6 – 188.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dawnsteel Spear | 0.062 | 0.069 – 1.084 | 0.055 – 1.429 | 0.5 | 26% / 58% | 130,820 | 147.9 | 118.9 – 193.1 |  | 7.39 | Storm Valley |
| Storm Dragon | 92 | Slash | Dawnsteel Spear | 1.38 | 1.353 – 1.429 | 1.122 – 1.601 | 4.2 | 26% / 75% | 148,671 | 168.1 | 135.6 – 219.8 |  | 5.01 | Storm Valley |
| Storm Elemental | 92 | Slash | Dawnsteel Spear | 0.429 | 0.422 – 0.447 | 0.349 – 0.498 | 3.5 | 9% / 92% | 181,043 | 204.7 | 165.1 – 263.2 |  | 1.48 | Storm Valley |
| Storm Fang | 92 | Slash | Dawnsteel Spear | 0.675 | 0.661 – 0.699 | 0.549 – 0.783 | 5.9 | 13% / 59% | 151,222 | 171 | 137.9 – 223.6 |  | 7.91 | Storm Valley |
| Storm Lynx | 92 | Slash | Dawnsteel Spear | 1.475 | 1.451 – 1.536 | 1.204 – 1.711 | 13.6 | 26% / 75% | 165,559 | 187.2 | 151.3 – 245.5 |  | 4.2 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dawnsteel Spear | 1.783 | 1.753 – 1.856 | 1.456 – 2.068 | 14.7 | 32% / 73% | 191,322 | 216.3 | 174.9 – 283.9 |  | 30.54 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dawnsteel Spear | 1.291 | 1.268 – 1.341 | 1.052 – 1.495 | 10.9 | 25% / 59% | 135,443 | 153.1 | 123.7 – 200.5 |  | 31.05 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dawnsteel Spear | 0.707 | 0.697 – 0.737 | 0.575 – 0.82 | 6.3 | 14% / 56% | 128,913 | 145.7 | 117.6 – 190.6 |  | 5.03 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dawnsteel Spear | 0.557 | 0.616 – 2.367 | 0.496 – 3.116 | 5.7 | 5% / 73% | 146,190 | 165.3 | 132.6 – 214.7 |  | 10.65 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dawnsteel Spear | 0.045 | 0.05 – 0.789 | 0.04 – 1.044 | 0.5 | 2% / 92% | 210,279 | 237.7 | 191.1 – 302.6 |  | 38.58 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dawnsteel Spear | 0.411 | 0.404 – 0.428 | 0.334 – 0.477 | 3.3 | 9% / 93% | 275,901 | 311.9 | 251.6 – 401.2 |  | 73.25 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dawnsteel Spear | 1.227 | 1.202 – 1.27 | 0.998 – 1.423 | 6.2 | 25% / 59% | 122,777 | 138.8 | 112 – 181.5 |  | 7.2 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dawnsteel Spear | 0.066 | 0.072 – 2.096 | 0.058 – 2.76 | 0.6 | 49% / 55% | 119,911 | 135.6 | 109 – 176 |  | 15.45 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dawnsteel Spear | 0.181 | 0.2 – 2.668 | 0.161 – 3.501 | 1.7 | 57% / 72% | 147,726 | 167 | 133.2 – 216 |  | 12 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dawnsteel Spear | 0.002 | 0.002 – 0.741 | 0.002 – 0.98 | 0 | 19% / 92% | 170,636 | 192.9 | 155.1 – 246 |  | 5.3 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dawnsteel Spear | 0.659 | 0.646 – 0.686 | 0.535 – 0.764 | 3.4 | 13% / 57% | 153,600 | 173.7 | 140 – 227 |  | 21.55 | Drowned Abyss |
| Drowned One | 95 | Slash | Dawnsteel Spear | 0.355 | 0.348 – 0.368 | 0.288 – 0.411 | 2.2 | 8% / 93% | 263,858 | 298.3 | 240.5 – 383.8 |  | 53.58 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dawnsteel Spear | 1.689 | 1.656 – 1.753 | 1.376 – 1.956 | 10.1 | 32% / 74% | 148,687 | 168.1 | 135.8 – 220 |  | 0.14 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dawnsteel Spear | 0.349 | 0.342 – 0.362 | 0.283 – 0.405 | 1.7 | 8% / 93% | 230,239 | 260.3 | 209.8 – 334.9 |  | 48.32 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dawnsteel Spear | 0.319 | 0.312 – 0.33 | 0.259 – 0.369 | 0.2 | 8% / 93% | 139,758 | 158 | 127.3 – 203.1 |  | 8.32 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Dawnsteel Mallet | 0.992 | 0.947 – 1.133 | 0.751 – 5.247 | 446.3 | 93% / 2% | 13 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Dawnsteel Mallet | 1.012 | 0.968 – 1.158 | 0.765 – 5.663 | 455.2 | 93% / 2% | 8 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Dawnsteel Mallet | 0.987 | 0.945 – 1.128 | 0.748 – 4.678 | 444.3 | 92% / 22% | 339 | 0.4 | 0.3 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Dawnsteel Mallet | 1.866 | 1.793 – 2.109 | 1.425 – 5.447 | 419.8 | 92% / 3% | 45 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Dawnsteel Mallet | 1.917 | 1.837 – 2.18 | 1.456 – 5.858 | 431.3 | 92% / 3% | 19 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Dawnsteel Mallet | 2.27 | 2.178 – 2.557 | 1.751 – 5.473 | 408.6 | 91% / 3% | 56 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Dawnsteel Mallet | 2.554 | 2.474 – 2.873 | 1.98 – 5.086 | 383.1 | 91% / 46% | 1,770 | 2 | 1.5 – 2.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Dawnsteel Mallet | 2.267 | 2.184 – 2.565 | 1.749 – 5.394 | 408.1 | 9% / 5% | 193 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Dawnsteel Mallet | 2.938 | 2.859 – 3.304 | 2.276 – 5.605 | 377.7 | 89% / 4% | 111 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Dawnsteel Mallet | 2.666 | 2.575 – 3.015 | 2.069 – 5.927 | 399.9 | 9% / 8% | 212 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Dawnsteel Mallet | 4.492 | 4.401 – 4.883 | 3.666 – 6.221 | 252.7 | 86% / 7% | 312 | 0.3 | 0.3 – 0.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Dawnsteel Mallet | 3.185 | 3.092 – 3.573 | 2.51 – 5.649 | 358.3 | 87% / 5% | 238 | 0.3 | 0.2 – 0.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Dawnsteel Mallet | 2.785 | 2.704 – 3.124 | 2.197 – 5.051 | 358.1 | 87% / 69% | 5,398 | 6.1 | 4.7 – 8.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Dawnsteel Mallet | 3.805 | 3.722 – 4.161 | 3.093 – 5.42 | 263.5 | 79% / 74% | 11,115 | 12.6 | 9.8 – 16.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Dawnsteel Mallet | 3.905 | 3.784 – 4.371 | 3.091 – 6.262 | 351.4 | 86% / 14% | 1,812 | 2 | 1.6 – 2.8 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Dawnsteel Mallet | 4.538 | 4.445 – 5.021 | 3.657 – 6.627 | 291.7 | 84% / 13% | 2,937 | 3.3 | 2.6 – 4.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Dawnsteel Mallet | 4.611 | 4.502 – 5.041 | 3.734 – 6.55 | 276.6 | 88% / 9% | 995 | 1.1 | 0.9 – 1.5 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Dawnsteel Mallet | 3.638 | 3.535 – 4.072 | 2.931 – 5.759 | 327.4 | 84% / 1% | 2,015 | 2.3 | 1.8 – 3.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Dawnsteel Mallet | 4.085 | 4.034 – 4.332 | 3.397 – 4.978 | 122.5 | 67% / 82% | 22,476 | 25.4 | 20.1 – 32.8 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Dawnsteel Mallet | 4.907 | 4.828 – 5.321 | 4.035 – 6.711 | 232.4 | 78% / 18% | 5,549 | 6.3 | 4.9 – 8.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Dawnsteel Mallet | 4.168 | 4.108 – 4.502 | 3.453 – 5.702 | 208.4 | 77% / 82% | 23,022 | 26 | 20.5 – 34 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Dawnsteel Mallet | 3.906 | 3.829 – 4.247 | 3.189 – 5.375 | 251.1 | 77% / 82% | 26,892 | 30.4 | 23.7 – 40 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Dawnsteel Mallet | 3.917 | 3.839 – 4.352 | 3.158 – 6.014 | 293.8 | 77% / 2% | 4,318 | 4.9 | 3.8 – 6.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Dawnsteel Mallet | 5.451 | 5.363 – 5.885 | 4.506 – 7.093 | 213.3 | 81% / 23% | 9,774 | 11.1 | 8.7 – 14.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Dawnsteel Mallet | 5.369 | 5.297 – 5.781 | 4.456 – 7.09 | 201.3 | 79% / 24% | 7,395 | 8.4 | 6.6 – 10.9 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Dawnsteel Mallet | 3.639 | 3.582 – 3.954 | 2.993 – 5.16 | 233.9 | 74% / 84% | 30,930 | 35 | 27.4 – 45.9 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Dawnsteel Mallet | 5.213 | 5.118 – 5.59 | 4.335 – 6.59 | 187.7 | 79% / 15% | 4,465 | 5 | 4 – 6.6 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Dawnsteel Mallet | 3.485 | 3.979 – 5.102 | 3.169 – 6.776 | 125.5 | 85% / 24% | 4,758 | 5.4 | 4 – 6.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Dawnsteel Mallet | 5.05 | 4.975 – 5.394 | 4.214 – 6.367 | 168.3 | 75% / 17% | 10,319 | 11.7 | 9.1 – 15.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Dawnsteel Mallet | 4.953 | 4.877 – 5.327 | 4.121 – 6.468 | 193.8 | 79% / 17% | 6,924 | 7.8 | 6.2 – 10.2 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Dawnsteel Mallet | 6.122 | 5.966 – 6.469 | 5.096 – 7.452 | 183.7 | 92% / 16% | 7,633 | 8.6 | 6.8 – 11.4 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Dawnsteel Mallet | 1.528 | 1.618 – 1.83 | 1.336 – 5.025 | 45.9 | 69% / 86% | 45,210 | 51.1 | 38.5 – 66.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Dawnsteel Mallet | 5.54 | 5.449 – 5.921 | 4.627 – 6.99 | 155.8 | 75% / 28% | 15,024 | 17 | 13.3 – 22.1 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Dawnsteel Mallet | 4.175 | 4.135 – 4.436 | 3.481 – 5.146 | 125.3 | 58% / 18% | 10,971 | 12.4 | 9.8 – 16 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Dawnsteel Mallet | 4.292 | 4.23 – 4.565 | 3.57 – 5.367 | 143.1 | 68% / 86% | 39,562 | 44.7 | 35.4 – 57.6 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Dawnsteel Mallet | 5.201 | 5.126 – 5.585 | 4.329 – 6.784 | 180 | 74% / 28% | 10,027 | 11.3 | 8.9 – 14.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Dawnsteel Mallet | 5.24 | 5.166 – 5.572 | 4.365 – 6.49 | 147.4 | 75% / 18% | 7,106 | 8 | 6.3 – 10.4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Dawnsteel Mallet | 5.289 | 5.212 – 5.661 | 4.422 – 6.768 | 158.7 | 73% / 29% | 11,980 | 13.5 | 10.6 – 17.6 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Dawnsteel Mallet | 2.742 | 2.712 – 2.897 | 2.273 – 3.333 | 74.8 | 39% / 87% | 84,246 | 95.2 | 76.2 – 122.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Dawnsteel Mallet | 5.243 | 5.177 – 5.481 | 4.354 – 6.105 | 57.5 | 66% / 41% | 22,398 | 25.3 | 20.4 – 32.9 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Dawnsteel Mallet | 6.152 | 6.052 – 6.458 | 5.098 – 7.318 | 104.5 | 73% / 37% | 21,553 | 24.4 | 19.3 – 31.4 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Dawnsteel Mallet | 4.368 | 4.302 – 4.642 | 3.63 – 5.38 | 140.4 | 61% / 18% | 10,602 | 12 | 9.5 – 15.5 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Dawnsteel Mallet | 5.844 | 5.757 – 6.205 | 4.866 – 7.196 | 146.1 | 76% / 32% | 19,732 | 22.3 | 17.6 – 28.9 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Dawnsteel Mallet | 1.84 | 1.944 – 2.273 | 1.599 – 5.778 | 66.2 | 73% / 31% | 22,091 | 25 | 18.4 – 32.1 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Dawnsteel Mallet | 4.112 | 4.069 – 4.34 | 3.412 – 5.012 | 105.7 | 61% / 88% | 46,625 | 52.7 | 41.6 – 67.3 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Dawnsteel Mallet | 2.729 | 3.031 – 5.053 | 2.456 – 6.729 | 68.2 | 82% / 2% | 7,898 | 8.9 | 6.7 – 11.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Dawnsteel Mallet | 5.83 | 5.743 – 6.197 | 4.845 – 7.097 | 138.1 | 75% / 32% | 12,761 | 14.4 | 11.4 – 18.7 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Dawnsteel Mallet | 5.389 | 5.322 – 5.72 | 4.486 – 6.58 | 127.7 | 75% / 2% | 12,466 | 14.1 | 11.2 – 18.2 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Dawnsteel Mallet | 1.419 | 1.506 – 1.717 | 1.24 – 4.519 | 45.6 | 56% / 2% | 17,149 | 19.4 | 14.7 – 25.2 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Dawnsteel Mallet | 5.316 | 5.233 – 5.624 | 4.414 – 6.414 | 113.9 | 65% / 41% | 27,547 | 31.1 | 24.6 – 40.2 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Dawnsteel Mallet | 1.845 | 1.95 – 2.179 | 1.612 – 5.718 | 44.9 | 7% / 22% | 13,868 | 15.7 | 11.9 – 20.4 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Dawnsteel Mallet | 4.129 | 4.083 – 4.359 | 3.424 – 5.028 | 103.2 | 55% / 21% | 12,586 | 14.2 | 11.3 – 18.4 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Dawnsteel Mallet | 1.771 | 1.877 – 2.132 | 1.549 – 5.439 | 48.3 | 68% / 23% | 23,209 | 26.2 | 19.8 – 34.2 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Dawnsteel Mallet | 3.824 | 3.787 – 4.013 | 3.177 – 4.508 | 52.9 | 47% / 25% | 17,999 | 20.4 | 16.4 – 26.5 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Dawnsteel Mallet | 5.781 | 5.712 – 6.115 | 4.804 – 7.043 | 115.6 | 72% / 36% | 26,154 | 29.6 | 23.4 – 38.2 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Dawnsteel Mallet | 3.72 | 3.697 – 3.964 | 3.099 – 4.752 | 119.6 | 49% / 38% | 35,626 | 40.3 | 31.8 – 52.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Dawnsteel Mallet | 5.19 | 5.108 – 5.442 | 4.293 – 6.176 | 101.5 | 67% / 25% | 17,051 | 19.3 | 15.3 – 24.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Dawnsteel Mallet | 2.058 | 2.048 – 2.188 | 1.719 – 2.476 | 46.3 | 26% / 24% | 23,080 | 26.1 | 21 – 34.1 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Dawnsteel Mallet | 1.394 | 1.473 – 1.653 | 1.213 – 4.264 | 35.9 | 56% / 89% | 96,452 | 109 | 83.8 – 141.4 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Dawnsteel Mallet | 1.732 | 1.719 – 1.851 | 1.436 – 2.205 | 77.9 | 27% / 89% | 108,791 | 123 | 98.2 – 157.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Dawnsteel Mallet | 1.425 | 1.583 – 4.266 | 1.276 – 5.5 | 26.7 | 7% / 89% | 60,413 | 68.3 | 52.4 – 86.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Dawnsteel Mallet | 3.801 | 3.756 – 4.006 | 3.151 – 4.532 | 72.8 | 48% / 24% | 21,883 | 24.7 | 19.8 – 32.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Dawnsteel Mallet | 5.565 | 5.49 – 5.845 | 4.613 – 6.556 | 67.7 | 65% / 49% | 46,636 | 52.7 | 42.3 – 68.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Dawnsteel Mallet | 2.323 | 2.31 – 2.446 | 1.924 – 2.746 | 41 | 31% / 89% | 66,702 | 75.4 | 60.5 – 97.8 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Dawnsteel Mallet | 5.014 | 4.941 – 5.274 | 4.139 – 5.982 | 94 | 6% / 4% | 39,629 | 44.8 | 35.5 – 57.8 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Dawnsteel Mallet | 1.664 | 1.757 – 1.958 | 1.449 – 5.6 | 38.4 | 69% / 27% | 25,950 | 29.3 | 22.3 – 38.1 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Dawnsteel Mallet | 5.576 | 5.485 – 5.826 | 4.597 – 6.565 | 88 | 66% / 48% | 42,786 | 48.4 | 38.4 – 62.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Dawnsteel Mallet | 1.802 | 1.983 – 4.895 | 1.614 – 6.352 | 31.2 | 74% / 31% | 36,182 | 40.9 | 31.3 – 52.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Dawnsteel Mallet | 3.781 | 3.746 – 3.97 | 3.131 – 4.425 | 42.5 | 52% / 89% | 104,372 | 118 | 94.7 – 152.9 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Dawnsteel Mallet | 3.048 | 3.02 – 3.205 | 2.525 – 3.577 | 45 | 37% / 32% | 25,676 | 29 | 23.3 – 38 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Dawnsteel Mallet | 2.674 | 2.968 – 5.455 | 2.404 – 7.07 | 43.8 | 76% / 5% | 38,556 | 43.6 | 33.4 – 56.1 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Dawnsteel Mallet | 2.138 | 2.366 – 4.082 | 1.921 – 5.303 | 38.5 | 62% / 27% | 27,583 | 31.2 | 24.1 – 40.2 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Dawnsteel Mallet | 2.045 | 2.251 – 3.682 | 1.832 – 4.816 | 29.2 | 6% / 9% | 119,394 | 135 | 106.2 – 171 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Dawnsteel Mallet | 2.133 | 2.234 – 2.469 | 1.851 – 5.507 | 31.5 | 65% / 31% | 38,223 | 43.2 | 34 – 56.4 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Dawnsteel Mallet | 0.856 | 0.894 – 0.992 | 0.736 – 2.13 | 12.6 | 27% / 9% | 123,705 | 139.8 | 112.6 – 180.3 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Dawnsteel Mallet | 2.018 | 2.122 – 2.341 | 1.751 – 5.476 | 29.8 | 6% / 5% | 48,786 | 55.2 | 43.4 – 72 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Dawnsteel Mallet | 1.923 | 1.91 – 2.021 | 1.593 – 2.265 | 28.8 | 26% / 9% | 112,066 | 126.7 | 101.9 – 163.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Dawnsteel Mallet | 3.644 | 3.597 – 3.796 | 2.988 – 4.241 | 29.8 | 51% / 41% | 41,241 | 46.6 | 37.5 – 61 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Dawnsteel Mallet | 4.041 | 4.002 – 4.239 | 3.358 – 4.742 | 53.5 | 51% / 36% | 49,576 | 56 | 45 – 73.1 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Dawnsteel Mallet | 1.398 | 1.461 – 1.622 | 1.207 – 3.5 | 19.7 | 45% / 9% | 127,808 | 144.5 | 115.6 – 186.4 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Dawnsteel Mallet | 2.969 | 2.953 – 3.132 | 2.459 – 3.519 | 44.5 | 37% / 29% | 37,238 | 42.1 | 33.8 – 55.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Dawnsteel Mallet | 4.774 | 4.729 – 5.016 | 3.962 – 5.589 | 50.5 | 55% / 6% | 74,682 | 84.4 | 67.8 – 110.2 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Dawnsteel Mallet | 4.121 | 4.082 – 4.325 | 3.424 – 4.843 | 53 | 48% / 58% | 75,116 | 84.9 | 68.2 – 110.7 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Dawnsteel Mallet | 1.594 | 1.767 – 5.059 | 1.428 – 6.54 | 20.8 | 7% / 61% | 77,363 | 87.5 | 67.5 – 112.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Dawnsteel Mallet | 4.097 | 4.059 – 4.302 | 3.398 – 4.822 | 49.8 | 47% / 6% | 73,317 | 82.9 | 66.6 – 108.2 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Dawnsteel Mallet | 5.068 | 5.016 – 5.301 | 4.214 – 5.929 | 62.5 | 6% / 55% | 70,975 | 80.2 | 64.5 – 104.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Dawnsteel Mallet | 2.103 | 2.085 – 2.207 | 1.737 – 2.458 | 24 | 26% / 36% | 47,994 | 54.3 | 43.7 – 71 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Dawnsteel Mallet | 2.788 | 2.763 – 2.923 | 2.296 – 3.26 | 31.4 | 39% / 91% | 111,447 | 126 | 101.3 – 162.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Dawnsteel Mallet | 2.06 | 2.041 – 2.156 | 1.699 – 2.408 | 21.6 | 26% / 37% | 61,217 | 69.2 | 55.9 – 90.7 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Dawnsteel Mallet | 1.377 | 1.355 – 1.436 | 1.122 – 1.6 | 10.2 | 17% / 33% | 51,240 | 57.9 | 46.8 – 75.8 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Dawnsteel Mallet | 0.565 | 0.625 – 3.247 | 0.503 – 4.226 | 6.5 | 48% / 41% | 55,621 | 62.9 | 49.3 – 81.1 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Dawnsteel Mallet | 4.492 | 4.449 – 4.712 | 3.724 – 5.223 | 48.7 | 57% / 36% | 49,510 | 56 | 45 – 73.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Dawnsteel Mallet | 2.683 | 2.653 – 2.789 | 2.199 – 3.116 | 27.4 | 37% / 91% | 122,218 | 138.2 | 111.2 – 177.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Crush | Dawnsteel Mallet | 2.592 | 2.567 – 2.714 | 2.14 – 3.024 | 25.1 | 32% / 38% | 56,424 | 63.8 | 51.4 – 83.4 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Dawnsteel Mallet | 2.554 | 2.522 – 2.668 | 2.103 – 2.982 | 23.4 | 36% / 91% | 124,234 | 140.4 | 113.3 – 180 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Dawnsteel Mallet | 3.732 | 3.688 – 3.894 | 3.076 – 4.333 | 36.9 | 47% / 43% | 80,404 | 90.9 | 73 – 119.2 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Dawnsteel Mallet | 2.426 | 2.394 – 2.532 | 1.983 – 2.829 | 17.5 | 35% / 91% | 127,740 | 144.4 | 116.8 – 185.3 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Dawnsteel Mallet | 0.074 | 0.082 – 2.41 | 0.066 – 3.173 | 0.3 | 41% / 51% | 61,592 | 69.6 | 56 – 90.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Dawnsteel Mallet | 1.118 | 1.103 – 1.166 | 0.915 – 1.304 | 10.2 | 15% / 92% | 152,836 | 172.8 | 139.6 – 221.5 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Dawnsteel Mallet | 1.565 | 1.535 – 1.62 | 1.272 – 1.816 | 3.8 | 25% / 92% | 132,861 | 150.2 | 121.2 – 193.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Dawnsteel Mallet | 3.753 | 3.711 – 3.912 | 3.076 – 4.377 | 26 | 45% / 67% | 105,612 | 119.4 | 96.1 – 156.1 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Dawnsteel Mallet | 3.83 | 3.79 – 4.006 | 3.168 – 4.46 | 43.1 | 45% / 65% | 104,459 | 118.1 | 94.8 – 154.6 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Dawnsteel Mallet | 0.509 | 0.527 – 0.587 | 0.439 – 1.128 | 4.9 | 14% / 92% | 170,449 | 192.7 | 155.3 – 247.8 |  | 0.03 | Sea of Sand |
| Wind Elemental | 78 | Crush | Dawnsteel Mallet | 1.304 | 1.284 – 1.359 | 1.062 – 1.519 | 10.2 | 19% / 92% | 227,935 | 257.7 | 208.2 – 330.4 |  | 8.82 | Windy Plains |
| Baby Wurm | 79 | Crush | Dawnsteel Mallet | 0.003 | 0.003 – 2.371 | 0.002 – 3.109 | 0 | 39% / 49% | 102,210 | 115.5 | 92.9 – 150.8 |  | 5.8 | Sea of Sand |
| Dark Wizard | 79 | Crush | Dawnsteel Mallet | 0.597 | 0.619 – 0.684 | 0.515 – 1.336 | 6 | 17% / 91% | 155,166 | 175.4 | 141.4 – 225.5 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Crush | Dawnsteel Mallet | 3.191 | 3.503 – 4.445 | 2.859 – 5.792 | 32.3 | 63% / 65% | 93,020 | 105.2 | 83.9 – 136.6 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Dawnsteel Mallet | 3.306 | 3.278 – 3.465 | 2.727 – 3.872 | 33.8 | 43% / 44% | 66,707 | 75.4 | 60.6 – 99 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Dawnsteel Mallet | 0.921 | 0.904 – 0.958 | 0.749 – 1.069 | 5.5 | 13% / 92% | 197,519 | 223.3 | 180.2 – 287.1 |  | 5.25 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Dawnsteel Mallet | 2.734 | 2.697 – 2.85 | 2.234 – 3.175 | 16.4 | 34% / 69% | 118,439 | 133.9 | 108.3 – 175.8 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Dawnsteel Mallet | 2.985 | 2.945 – 3.116 | 2.439 – 3.479 | 17.9 | 4% / 79% | 168,959 | 191 | 154.6 – 250.7 |  | 1.05 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Dawnsteel Mallet | 2.879 | 3.169 – 4.724 | 2.579 – 6.123 | 28.2 | 67% / 64% | 116,198 | 131.4 | 104.3 – 170.1 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Dawnsteel Mallet | 0.568 | 0.588 – 0.65 | 0.489 – 0.994 | 3.4 | 13% / 92% | 107,256 | 121.3 | 97.6 – 156 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Dawnsteel Mallet | 2.367 | 2.334 – 2.468 | 1.934 – 2.749 | 17 | 28% / 7% | 147,012 | 166.2 | 134.5 – 218.2 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Crush | Dawnsteel Mallet | 3.157 | 3.112 – 3.282 | 2.577 – 3.663 | 23.7 | 41% / 46% | 107,648 | 121.7 | 98.1 – 159.3 |  | 2.39 | Dreary Barrens |
| Scar Golem | 82 | Crush | Dawnsteel Mallet | 0.167 | 0.185 – 2.37 | 0.148 – 3.128 | 1.2 | 37% / 51% | 90,201 | 102 | 82 – 132.6 |  | 1.37 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Dawnsteel Mallet | 1.574 | 1.55 – 1.641 | 1.283 – 1.826 | 10.1 | 21% / 52% | 108,206 | 122.3 | 98.8 – 160.1 |  | 4.96 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Dawnsteel Mallet | 0.51 | 0.573 – 1.454 | 0.466 – 1.905 | 1.3 | 3% / 56% | 119,336 | 134.9 | 108.5 – 176.2 |  | 2.74 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Dawnsteel Mallet | 0.48 | 0.496 – 0.537 | 0.414 – 0.712 | 1.6 | 11% / 92% | 213,294 | 241.1 | 194.3 – 310.2 |  | 15.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Dawnsteel Mallet | 1.021 | 1.059 – 1.164 | 0.879 – 2.172 | 9.6 | 29% / 92% | 195,525 | 221.1 | 178.5 – 283.6 |  | 7.61 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Dawnsteel Mallet | 0.594 | 0.585 – 0.619 | 0.483 – 0.689 | 3.8 | 9% / 92% | 255,043 | 288.3 | 232.6 – 370.8 |  | 24.23 | Windy Plains |
| Black Dragon | 85 | Crush | Dawnsteel Mallet | 2.937 | 2.893 – 3.062 | 2.4 – 3.411 | 17.9 | 36% / 72% | 143,376 | 162.1 | 131.2 – 212.7 |  | 3.99 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Dawnsteel Mallet | 1.704 | 1.678 – 1.777 | 1.389 – 1.981 | 10 | 21% / 71% | 171,697 | 194.1 | 156.8 – 254 |  | 2.2 | Windy Plains |
| Blood Imp | 86 | Crush | Dawnsteel Mallet | 2.137 | 2.103 – 2.228 | 1.744 – 2.48 | 13 | 29% / 55% | 111,893 | 126.5 | 102.2 – 165.9 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Dawnsteel Mallet | 1.442 | 1.422 – 1.504 | 1.174 – 1.673 | 8.4 | 22% / 92% | 214,123 | 242.1 | 195.4 – 310.9 |  | 23.63 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Dawnsteel Mallet | 1.378 | 1.356 – 1.435 | 1.121 – 1.599 | 7.5 | 19% / 55% | 119,743 | 135.4 | 109.3 – 177 |  | 7.85 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Dawnsteel Mallet | 1.206 | 1.188 – 1.258 | 0.981 – 1.399 | 6.4 | 17% / 52% | 122,790 | 138.8 | 112 – 181.6 |  | 5.62 | Bloodlands |
| Emerald Dragon | 88 | Crush | Dawnsteel Mallet | 2.652 | 2.607 – 2.762 | 2.164 – 3.076 | 13.6 | 34% / 73% | 152,187 | 172.1 | 139.1 – 225.7 |  | 6.53 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Dawnsteel Mallet | 1.146 | 1.127 – 1.193 | 0.932 – 1.33 | 5.3 | 16% / 54% | 128,222 | 145 | 117 – 189.6 |  | 9.66 | Bloodlands |
| Drowned Crewman | 89 | Crush | Dawnsteel Mallet | 1.432 | 1.412 – 1.494 | 1.166 – 1.666 | 8.2 | 2% / 48% | 120,623 | 136.4 | 110.1 – 178.3 |  | 10.71 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Dawnsteel Mallet | 2.113 | 2.08 – 2.202 | 1.722 – 2.452 | 9.8 | 28% / 73% | 164,340 | 185.8 | 150.1 – 243.1 |  | 7.37 | Bloodlands |
| Blood Summoner | 90 | Crush | Dawnsteel Mallet | 1.292 | 1.269 – 1.344 | 1.051 – 1.499 | 6 | 2% / 92% | 237,392 | 268.4 | 216.6 – 345 |  | 32.26 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Dawnsteel Mallet | 3.049 | 2.996 – 3.174 | 2.492 – 3.538 | 16.9 | 4% / 68% | 147,701 | 167 | 135.1 – 219.2 |  | 9.36 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Dawnsteel Mallet | 2.231 | 2.186 – 2.308 | 1.812 – 2.589 | 3 | 3% / 78% | 158,438 | 179.1 | 144.4 – 234.1 |  | 7.22 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Dawnsteel Mallet | 0.85 | 0.835 – 0.885 | 0.691 – 0.986 | 4.5 | 13% / 92% | 239,165 | 270.4 | 218.1 – 347.7 |  | 44.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Dawnsteel Mallet | 1.364 | 1.342 – 1.421 | 1.11 – 1.582 | 7.3 | 19% / 49% | 129,872 | 146.8 | 118.5 – 192 |  | 16.25 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Dawnsteel Mallet | 2.171 | 2.127 – 2.247 | 1.765 – 2.518 | 5.3 | 36% / 93% | 209,455 | 236.8 | 191.1 – 304.5 |  | 13.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Dawnsteel Mallet | 2.691 | 2.645 – 2.801 | 2.196 – 3.121 | 13.8 | 39% / 53% | 141,424 | 159.9 | 129.3 – 209.8 |  | 19.07 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Dawnsteel Mallet | 2.034 | 2.003 – 2.12 | 1.659 – 2.361 | 12.4 | 26% / 74% | 217,356 | 245.7 | 198.6 – 322.1 |  | 33.15 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Dawnsteel Mallet | 0 | 0 – 1.524 | 0 – 1.998 | — | 28% / 64% |  |  | 113.7 – 188.9 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Dawnsteel Mallet | 0.128 | 0.141 – 1.021 | 0.113 – 1.351 | 0.7 | 17% / 58% | 130,792 | 147.9 | 118.9 – 193.2 |  | 7.39 | Storm Valley |
| Storm Dragon | 92 | Crush | Dawnsteel Mallet | 2.405 | 2.357 – 2.49 | 1.956 – 2.791 | 5.2 | 31% / 75% | 148,529 | 167.9 | 135.5 – 219.7 |  | 5 | Storm Valley |
| Storm Elemental | 92 | Crush | Dawnsteel Mallet | 0.677 | 0.666 – 0.705 | 0.55 – 0.786 | 3.9 | 1% / 92% | 180,975 | 204.6 | 165 – 263.1 |  | 1.47 | Storm Valley |
| Storm Fang | 92 | Crush | Dawnsteel Mallet | 1.916 | 1.883 – 1.994 | 1.562 – 2.221 | 11.7 | 26% / 59% | 150,324 | 169.9 | 137.3 – 222.6 |  | 7.86 | Storm Valley |
| Storm Lynx | 92 | Crush | Dawnsteel Mallet | 2.563 | 2.522 – 2.67 | 2.094 – 2.974 | 16.5 | 32% / 75% | 165,058 | 186.6 | 150.9 – 245 |  | 4.18 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Dawnsteel Mallet | 2.442 | 2.402 – 2.542 | 1.994 – 2.833 | 14.1 | 31% / 73% | 191,441 | 216.4 | 175 – 284 |  | 30.56 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Dawnsteel Mallet | 1.207 | 1.19 – 1.259 | 0.982 – 1.4 | 7.2 | 17% / 59% | 135,969 | 153.7 | 124.1 – 201 |  | 31.17 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Dawnsteel Mallet | 1.105 | 1.089 – 1.153 | 0.899 – 1.283 | 6.9 | 15% / 56% | 128,835 | 145.7 | 117.6 – 190.5 |  | 5.03 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Dawnsteel Mallet | 1.238 | 1.366 – 3.883 | 1.103 – 5.102 | 8.9 | 58% / 73% | 145,714 | 164.7 | 131.7 – 213.9 |  | 10.62 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Dawnsteel Mallet | 0.161 | 0.178 – 1.25 | 0.143 – 1.656 | 1.1 | 22% / 92% | 210,135 | 237.6 | 191.1 – 302.3 |  | 38.56 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Dawnsteel Mallet | 0.65 | 0.639 – 0.677 | 0.528 – 0.755 | 3.7 | 1% / 93% | 275,801 | 311.8 | 251.5 – 401 |  | 73.22 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Dawnsteel Mallet | 1.145 | 1.126 – 1.193 | 0.931 – 1.329 | 4 | 17% / 59% | 123,047 | 139.1 | 112.2 – 181.9 |  | 7.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Dawnsteel Mallet | 0.196 | 0.217 – 2.156 | 0.174 – 2.852 | 1.3 | 36% / 55% | 119,827 | 135.5 | 109 – 176.3 |  | 15.43 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Dawnsteel Mallet | 0.467 | 0.517 – 3.378 | 0.415 – 4.447 | 3.1 | 51% / 72% | 147,518 | 166.8 | 133.9 – 216.5 |  | 11.99 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Dawnsteel Mallet | 0.044 | 0.048 – 1.175 | 0.039 – 1.559 | 0.3 | 22% / 92% | 170,592 | 192.9 | 155 – 245.7 |  | 5.3 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Dawnsteel Mallet | 1.03 | 1.01 – 1.071 | 0.837 – 1.194 | 3.8 | 15% / 57% | 153,550 | 173.6 | 140 – 227 |  | 21.55 | Drowned Abyss |
| Drowned One | 95 | Crush | Dawnsteel Mallet | 1.157 | 1.135 – 1.203 | 0.941 – 1.342 | 5 | 19% / 93% | 263,107 | 297.5 | 240 – 382.5 |  | 53.43 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Dawnsteel Mallet | 2.313 | 2.269 – 2.402 | 1.884 – 2.679 | 9.7 | 31% / 74% | 148,751 | 168.2 | 135.8 – 220 |  | 0.14 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Dawnsteel Mallet | 1.146 | 1.123 – 1.186 | 0.931 – 1.329 | 4 | 18% / 93% | 229,712 | 259.7 | 209.5 – 334 |  | 48.21 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Dawnsteel Mallet | 0.505 | 0.494 – 0.522 | 0.409 – 0.584 | 0.2 | 8% / 93% | 139,755 | 158 | 127.3 – 203.1 |  | 8.32 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Dawnsteel 2H Crossbow | 0.296 | 0.283 – 0.338 | 0.224 – 1.336 | 444.1 | 93% / 3% | 30 | 0 | 0 – 0.1 | 547 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Dawnsteel 2H Crossbow | 0.298 | 0.285 – 0.341 | 0.226 – 1.48 | 447.5 | 93% / 3% | 26 | 0 | 0 – 0 | 544 Dragon Bone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Dawnsteel 2H Crossbow | 0.303 | 0.29 – 0.347 | 0.229 – 1.602 | 454.4 | 93% / 2% | 12 | 0 | 0 – 0 | 537 Dragon Bone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Dawnsteel 2H Crossbow | 0.542 | 0.52 – 0.61 | 0.419 – 1.402 | 406.4 | 91% / 4% | 102 | 0.1 | 0.1 – 0.2 | 586 Dragon Bone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Dawnsteel 2H Crossbow | 0.558 | 0.536 – 0.63 | 0.428 – 1.53 | 418.5 | 91% / 4% | 54 | 0.1 | 0.1 – 0.1 | 573 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Dawnsteel 2H Crossbow | 0.655 | 0.633 – 0.739 | 0.509 – 1.423 | 393.2 | 91% / 5% | 127 | 0.1 | 0.1 – 0.2 | 599 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Dawnsteel 2H Crossbow | 0.775 | 0.749 – 0.872 | 0.602 – 1.759 | 387.8 | 91% / 4% | 70 | 0.1 | 0.1 – 0.1 | 605 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Dawnsteel 2H Crossbow | 0.661 | 0.639 – 0.748 | 0.514 – 1.385 | 396.9 | 89% / 7% | 378 | 0.4 | 0.3 – 0.6 | 595 Dragon Bone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Dawnsteel 2H Crossbow | 0.85 | 0.826 – 0.952 | 0.662 – 1.455 | 364.3 | 88% / 7% | 248 | 0.3 | 0.2 – 0.4 | 629 Dragon Bone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Dawnsteel 2H Crossbow | 0.757 | 0.737 – 0.857 | 0.587 – 1.512 | 378.7 | 85% / 1% | 494 | 0.6 | 0.4 – 0.8 | 614 Dragon Bone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Dawnsteel 2H Crossbow | 1.214 | 1.189 – 1.313 | 0.999 – 1.624 | 227.6 | 85% / 11% | 700 | 0.8 | 0.6 – 1 | 768 Dragon Bone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Dawnsteel 2H Crossbow | 0.915 | 0.886 – 1.02 | 0.728 – 1.494 | 343.2 | 88% / 8% | 512 | 0.6 | 0.4 – 0.8 | 650 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Dawnsteel 2H Crossbow | 0.889 | 0.865 – 1.001 | 0.69 – 1.722 | 381.2 | 89% / 8% | 292 | 0.3 | 0.2 – 0.5 | 611 Dragon Bone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Dawnsteel 2H Crossbow | 1.303 | 1.276 – 1.438 | 1.056 – 1.899 | 300.8 | 85% / 11% | 889 | 1 | 0.8 – 1.4 | 693 Dragon Bone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Dawnsteel 2H Crossbow | 1.019 | 0.996 – 1.14 | 0.826 – 1.599 | 305.8 | 8% / 2% | 3,726 | 4.2 | 3.3 – 5.7 | 688 Dragon Bone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Dawnsteel 2H Crossbow | 1.104 | 1.086 – 1.2 | 0.909 – 1.556 | 236.6 | 69% / 18% | 5,701 | 6.5 | 5 – 8.5 | 759 Dragon Bone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Dawnsteel 2H Crossbow | 1.207 | 1.185 – 1.312 | 0.99 – 1.691 | 241.3 | 83% / 14% | 1,986 | 2.2 | 1.8 – 3 | 754 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Dawnsteel 2H Crossbow | 0.959 | 0.939 – 1.06 | 0.774 – 1.397 | 287.8 | 76% / 16% | 3,969 | 4.5 | 3.5 – 6 | 707 Dragon Bone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Dawnsteel 2H Crossbow | 1.558 | 1.532 – 1.655 | 1.302 – 1.921 | 155.8 | 79% / 17% | 2,888 | 3.3 | 2.6 – 4.2 | 841 Dragon Bone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Dawnsteel 2H Crossbow | 1.269 | 1.252 – 1.366 | 1.054 – 1.695 | 200.3 | 72% / 24% | 9,747 | 11 | 8.7 – 14.4 | 796 Dragon Bone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Dawnsteel 2H Crossbow | 1.476 | 1.448 – 1.6 | 1.207 – 2.013 | 246 | 83% / 17% | 3,002 | 3.4 | 2.6 – 4.5 | 749 Dragon Bone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Dawnsteel 2H Crossbow | 1.312 | 1.281 – 1.442 | 1.061 – 1.9 | 281.2 | 83% / 17% | 3,534 | 4 | 3.1 – 5.3 | 713 Dragon Bone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Dawnsteel 2H Crossbow | 1.032 | 1.011 – 1.128 | 0.841 – 1.536 | 258.1 | 72% / 27% | 7,382 | 8.3 | 6.5 – 11 | 737 Dragon Bone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Dawnsteel 2H Crossbow | 1.313 | 1.292 – 1.401 | 1.097 – 1.656 | 171.2 | 68% / 33% | 17,863 | 20.2 | 15.8 – 26.3 | 825 Dragon Bone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Dawnsteel 2H Crossbow | 1.16 | 1.145 – 1.24 | 0.966 – 1.477 | 145 | 59% / 32% | 12,802 | 14.5 | 11.4 – 18.8 | 852 Dragon Bone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Dawnsteel 2H Crossbow | 1.279 | 1.25 – 1.405 | 1.036 – 1.843 | 274.1 | 81% / 21% | 5,311 | 6 | 4.7 – 7.9 | 720 Dragon Bone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Dawnsteel 2H Crossbow | 1.184 | 1.166 – 1.258 | 0.984 – 1.457 | 142.1 | 64% / 22% | 8,379 | 9.5 | 7.5 – 12.3 | 855 Dragon Bone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Dawnsteel 2H Crossbow | 0.802 | 0.904 – 1.31 | 0.726 – 1.736 | 96.2 | 78% / 34% | 8,304 | 9.4 | 6.9 – 12 | 902 Dragon Bone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Dawnsteel 2H Crossbow | 1.025 | 1.015 – 1.09 | 0.853 – 1.273 | 113.9 | 55% / 26% | 19,307 | 21.8 | 17.2 – 28.2 | 884 Dragon Bone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Dawnsteel 2H Crossbow | 1.276 | 1.256 – 1.362 | 1.064 – 1.609 | 166.5 | 74% / 24% | 11,280 | 12.8 | 10 – 16.6 | 830 Dragon Bone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Dawnsteel 2H Crossbow | 1.536 | 1.507 – 1.627 | 1.278 – 1.852 | 153.7 | 83% / 23% | 12,483 | 14.1 | 11.1 – 18.4 | 843 Dragon Bone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Dawnsteel 2H Crossbow | 0.532 | 0.564 – 0.642 | 0.464 – 1.869 | 53.2 | 78% / 25% | 9,939 | 11.2 | 8.3 – 14.5 | 946 Dragon Bone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Dawnsteel 2H Crossbow | 1.442 | 1.422 – 1.533 | 1.197 – 1.754 | 135.2 | 69% / 38% | 23,863 | 27 | 21.4 – 35 | 862 Dragon Bone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Dawnsteel 2H Crossbow | 1.208 | 1.194 – 1.281 | 1.007 – 1.484 | 120.8 | 65% / 28% | 19,122 | 21.6 | 17.1 – 27.9 | 877 Dragon Bone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Dawnsteel 2H Crossbow | 1.607 | 1.579 – 1.719 | 1.339 – 2.023 | 178.6 | 78% / 25% | 8,539 | 9.7 | 7.6 – 12.6 | 818 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Dawnsteel 2H Crossbow | 1.367 | 1.344 – 1.452 | 1.142 – 1.678 | 157.7 | 68% / 38% | 15,988 | 18.1 | 14.2 – 23.5 | 839 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Dawnsteel 2H Crossbow | 1.088 | 1.076 – 1.149 | 0.902 – 1.325 | 102 | 56% / 27% | 12,949 | 14.6 | 11.6 – 18.9 | 896 Dragon Bone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Dawnsteel 2H Crossbow | 1.348 | 1.331 – 1.432 | 1.12 – 1.658 | 134.8 | 67% / 39% | 19,037 | 21.5 | 17 – 27.9 | 863 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Dawnsteel 2H Crossbow | 1.407 | 1.392 – 1.495 | 1.171 – 1.737 | 128 | 63% / 31% | 21,836 | 24.7 | 19.5 – 31.9 | 870 Dragon Bone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Dawnsteel 2H Crossbow | 1.2 | 1.184 – 1.25 | 0.985 – 1.393 | 43.9 | 57% / 54% | 34,322 | 38.8 | 31.2 – 50.8 | 955 Dragon Bone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Dawnsteel 2H Crossbow | 1.171 | 1.159 – 1.237 | 0.972 – 1.388 | 66.3 | 51% / 52% | 36,559 | 41.3 | 33.2 – 53.7 | 932 Dragon Bone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Dawnsteel 2H Crossbow | 1.229 | 1.213 – 1.307 | 1.021 – 1.517 | 131.7 | 67% / 28% | 18,411 | 20.8 | 16.5 – 26.9 | 866 Dragon Bone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Dawnsteel 2H Crossbow | 1.274 | 1.259 – 1.344 | 1.056 – 1.543 | 106.1 | 59% / 46% | 33,958 | 38.4 | 30.3 – 49.5 | 892 Dragon Bone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Dawnsteel 2H Crossbow | 0.491 | 0.52 – 0.595 | 0.428 – 1.467 | 59 | 66% / 42% | 34,204 | 38.7 | 28.9 – 50 | 940 Dragon Bone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Dawnsteel 2H Crossbow | 1.677 | 1.647 – 1.778 | 1.394 – 2.033 | 143.8 | 74% / 31% | 12,355 | 14 | 11.1 – 18.1 | 853 Dragon Bone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Dawnsteel 2H Crossbow | 0.547 | 0.611 – 1.306 | 0.494 – 1.699 | 45.6 | 78% / 28% | 12,552 | 14.2 | 10.6 – 18.1 | 954 Dragon Bone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Dawnsteel 2H Crossbow | 1.068 | 1.054 – 1.131 | 0.882 – 1.287 | 84.3 | 49% / 43% | 20,985 | 23.7 | 18.9 – 30.8 | 914 Dragon Bone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Dawnsteel 2H Crossbow | 1.333 | 1.311 – 1.406 | 1.105 – 1.601 | 105.2 | 68% / 28% | 19,811 | 22.4 | 17.7 – 28.9 | 893 Dragon Bone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Dawnsteel 2H Crossbow | 0.458 | 0.484 – 0.542 | 0.4 – 1.334 | 49.1 | 63% / 3% | 29,137 | 32.9 | 25 – 42.9 | 950 Dragon Bone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Dawnsteel 2H Crossbow | 1.227 | 1.208 – 1.29 | 1.012 – 1.463 | 87.6 | 55% / 54% | 42,111 | 47.6 | 37.8 – 61.7 | 911 Dragon Bone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Dawnsteel 2H Crossbow | 0.348 | 0.366 – 0.407 | 0.302 – 1.021 | 28.2 | 45% / 34% | 23,980 | 27.1 | 21.3 – 35.4 | 971 Dragon Bone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Dawnsteel 2H Crossbow | 1.212 | 1.197 – 1.281 | 1.004 – 1.467 | 101 | 62% / 32% | 21,459 | 24.3 | 19.2 – 31.3 | 897 Dragon Bone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Dawnsteel 2H Crossbow | 0.323 | 0.341 – 0.381 | 0.28 – 0.936 | 29.3 | 43% / 35% | 40,107 | 45.3 | 35.5 – 59.2 | 970 Dragon Bone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Dawnsteel 2H Crossbow | 0.883 | 0.875 – 0.926 | 0.731 – 1.033 | 40.8 | 41% / 4% | 31,793 | 35.9 | 28.9 – 47.1 | 958 Dragon Bone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Dawnsteel 2H Crossbow | 0.969 | 0.959 – 1.025 | 0.805 – 1.152 | 64.6 | 42% / 49% | 42,252 | 47.8 | 38.4 – 62 | 934 Dragon Bone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Dawnsteel 2H Crossbow | 0.772 | 0.765 – 0.821 | 0.64 – 0.959 | 82.7 | 37% / 51% | 55,760 | 63 | 50.2 – 82 | 916 Dragon Bone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Dawnsteel 2H Crossbow | 0.862 | 0.854 – 0.908 | 0.717 – 1.016 | 56.2 | 41% / 38% | 30,291 | 34.2 | 27.5 – 44.6 | 943 Dragon Bone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Dawnsteel 2H Crossbow | 0.391 | 0.389 – 0.413 | 0.324 – 0.468 | 29.3 | 19% / 33% | 35,952 | 40.6 | 32.7 – 53.2 | 970 Dragon Bone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Dawnsteel 2H Crossbow | 0.544 | 0.575 – 0.647 | 0.475 – 1.755 | 46.6 | 71% / 37% | 31,956 | 36.1 | 27.2 – 47 | 952 Dragon Bone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Dawnsteel 2H Crossbow | 0.983 | 0.971 – 1.06 | 0.819 – 1.336 | 147.5 | 51% / 43% | 39,184 | 44.3 | 35 – 57.5 | 850 Dragon Bone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Dawnsteel 2H Crossbow | 0.689 | 0.756 – 1.564 | 0.617 – 2.018 | 43 | 77% / 37% | 19,871 | 22.5 | 17.1 – 28.9 | 956 Dragon Bone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Dawnsteel 2H Crossbow | 1.163 | 1.148 – 1.221 | 0.964 – 1.372 | 74.2 | 57% / 36% | 36,808 | 41.6 | 33.3 – 54.3 | 924 Dragon Bone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Dawnsteel 2H Crossbow | 0.882 | 0.874 – 0.924 | 0.727 – 1.027 | 35.8 | 37% / 63% | 68,848 | 77.8 | 62.5 – 102.1 | 964 Dragon Bone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Dawnsteel 2H Crossbow | 1.352 | 1.334 – 1.417 | 1.119 – 1.603 | 79.5 | 56% / 41% | 23,919 | 27 | 21.6 – 35.3 | 919 Dragon Bone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Dawnsteel 2H Crossbow | 0.608 | 0.605 – 0.642 | 0.504 – 0.724 | 38 | 26% / 54% | 62,538 | 70.7 | 56.8 – 92.7 | 961 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Dawnsteel 2H Crossbow | 0.415 | 0.438 – 0.486 | 0.36 – 1.28 | 31.9 | 6% / 37% | 39,668 | 44.9 | 34.7 – 58.5 | 968 Dragon Bone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Dawnsteel 2H Crossbow | 0.909 | 0.902 – 0.957 | 0.753 – 1.076 | 47.9 | 4% / 62% | 64,403 | 72.8 | 58.5 – 95.2 | 951 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Dawnsteel 2H Crossbow | 0.302 | 0.336 – 1.186 | 0.271 – 1.535 | 17.4 | 68% / 42% | 55,732 | 63 | 48.5 – 81.2 | 982 Dragon Bone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Dawnsteel 2H Crossbow | 1.694 | 1.676 – 1.772 | 1.408 – 1.978 | 63.5 | 69% / 41% | 38,376 | 43.4 | 34.9 – 56.3 | 935 Dragon Bone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Dawnsteel 2H Crossbow | 0.69 | 0.684 – 0.726 | 0.571 – 0.808 | 33.9 | 33% / 5% | 44,473 | 50.3 | 40.4 – 66 | 965 Dragon Bone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Dawnsteel 2H Crossbow | 0.47 | 0.522 – 1.193 | 0.421 – 1.552 | 25.6 | 61% / 64% | 55,180 | 62.4 | 48.3 – 80.2 | 974 Dragon Bone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Dawnsteel 2H Crossbow | 0.504 | 0.554 – 1.163 | 0.451 – 1.502 | 30.2 | 67% / 41% | 46,514 | 52.6 | 40.6 – 67.7 | 969 Dragon Bone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Dawnsteel 2H Crossbow | 0.906 | 1.014 – 1.499 | 0.819 – 1.936 | 43.1 | 72% / 51% | 54,800 | 62 | 48.4 – 79.8 | 956 Dragon Bone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dawnsteel 2H Crossbow | 0.511 | 0.531 – 0.59 | 0.442 – 1.222 | 25.1 | 55% / 43% | 58,121 | 65.7 | 52.4 – 85.9 | 974 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Dawnsteel 2H Crossbow | 0.492 | 0.516 – 0.571 | 0.426 – 1.314 | 24.2 | 49% / 47% | 52,998 | 59.9 | 47.6 – 78.2 | 975 Dragon Bone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dawnsteel 2H Crossbow | 0.473 | 0.493 – 0.549 | 0.409 – 1.199 | 23.3 | 49% / 61% | 66,557 | 75.2 | 60 – 98.2 | 976 Dragon Bone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Dawnsteel 2H Crossbow | 1.209 | 1.196 – 1.265 | 1.007 – 1.416 | 60.5 | 49% / 47% | 47,722 | 54 | 43.4 – 70 | 938 Dragon Bone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Dawnsteel 2H Crossbow | 0.454 | 0.448 – 0.474 | 0.372 – 0.53 | 12.4 | 24% / 59% | 65,921 | 74.5 | 60.2 – 97.7 | 987 Dragon Bone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Dawnsteel 2H Crossbow | 0.521 | 0.517 – 0.547 | 0.43 – 0.61 | 23 | 25% / 53% | 83,732 | 94.7 | 76.4 – 123.9 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Dawnsteel 2H Crossbow | 0.632 | 0.659 – 0.73 | 0.548 – 1.694 | 29.6 | 65% / 48% | 56,296 | 63.6 | 50.1 – 83.1 | 970 Dragon Bone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dawnsteel 2H Crossbow | 0.969 | 0.957 – 1.012 | 0.801 – 1.126 | 48.4 | 46% / 45% | 61,677 | 69.7 | 56 – 91.1 | 951 Dragon Bone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Dawnsteel 2H Crossbow | 0.653 | 0.647 – 0.684 | 0.539 – 0.763 | 23.1 | 28% / 7% | 99,290 | 112.2 | 90.5 – 147 | 976 Dragon Bone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dawnsteel 2H Crossbow | 0.832 | 0.824 – 0.871 | 0.685 – 0.972 | 35.6 | 36% / 68% | 97,283 | 110 | 88.3 – 144.3 | 964 Dragon Bone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Dawnsteel 2H Crossbow | 0.206 | 0.228 – 0.937 | 0.184 – 1.218 | 9 | 48% / 71% | 100,043 | 113.1 | 88.5 – 145.6 | 991 Dragon Bone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dawnsteel 2H Crossbow | 0.821 | 0.815 – 0.863 | 0.679 – 0.961 | 33.3 | 36% / 69% | 93,901 | 106.2 | 85.3 – 139.3 | 966 Dragon Bone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Dawnsteel 2H Crossbow | 0.739 | 0.732 – 0.775 | 0.609 – 0.864 | 30.4 | 32% / 67% | 97,968 | 110.8 | 89.1 – 145.1 | 969 Dragon Bone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dawnsteel 2H Crossbow | 0.678 | 0.671 – 0.711 | 0.56 – 0.791 | 25.8 | 33% / 54% | 77,875 | 88 | 70.9 – 115.1 | 974 Dragon Bone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dawnsteel 2H Crossbow | 1.493 | 1.473 – 1.554 | 1.226 – 1.73 | 56 | 6% / 54% | 54,509 | 61.6 | 49.5 – 80.2 | 943 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dawnsteel 2H Crossbow | 0.665 | 0.657 – 0.695 | 0.548 – 0.777 | 23.2 | 32% / 55% | 97,974 | 110.8 | 89.3 – 145 | 976 Dragon Bone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dawnsteel 2H Crossbow | 0.446 | 0.439 – 0.465 | 0.363 – 0.518 | 11 | 22% / 51% | 84,066 | 95 | 76.8 – 124.5 | 989 Dragon Bone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Dawnsteel 2H Crossbow | 0.064 | 0.071 – 0.73 | 0.057 – 0.96 | 2.5 | 42% / 6% | 87,560 | 99 | 78.6 – 127.9 | 998 Dragon Bone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dawnsteel 2H Crossbow | 0.923 | 0.911 – 0.959 | 0.757 – 1.073 | 33.4 | 44% / 5% | 74,914 | 84.7 | 68.1 – 111.2 | 966 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dawnsteel 2H Crossbow | 1.412 | 1.399 – 1.484 | 1.171 – 1.648 | 48.1 | 59% / 55% | 62,136 | 70.2 | 56.4 – 91.8 | 951 Dragon Bone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Dawnsteel 2H Crossbow | 0.593 | 0.585 – 0.618 | 0.484 – 0.69 | 19.1 | 28% / 57% | 91,951 | 104 | 84.1 – 136.3 | 980 Dragon Bone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dawnsteel 2H Crossbow | 1.405 | 1.389 – 1.464 | 1.154 – 1.631 | 43 | 58% / 56% | 64,643 | 73.1 | 58.7 – 95.7 | 956 Dragon Bone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dawnsteel 2H Crossbow | 0.704 | 0.697 – 0.738 | 0.581 – 0.823 | 23.2 | 34% / 57% | 116,266 | 131.4 | 106 – 172.1 | 976 Dragon Bone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dawnsteel 2H Crossbow | 1.35 | 1.332 – 1.403 | 1.108 – 1.571 | 32.4 | 57% / 57% | 68,006 | 76.9 | 61.8 – 100.8 | 967 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 0.544 | 0 – 0.714 | 0 | 36% / 67% | 86,765 | 98.1 | 78.8 – 128 | 1,000 Dragon Bone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Dawnsteel 2H Crossbow | 0.746 | 0.737 – 0.778 | 0.61 – 0.869 | 22.6 | 3% / 64% | 89,968 | 101.7 | 82.1 – 133.2 | 977 Dragon Bone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dawnsteel 2H Crossbow | 0.984 | 0.965 – 1.019 | 0.801 – 1.141 | 7.9 | 45% / 68% | 84,187 | 95.2 | 76.8 – 124.4 | 992 Dragon Bone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Dawnsteel 2H Crossbow | 0.485 | 0.477 – 0.505 | 0.395 – 0.562 | 11.2 | 22% / 75% | 130,542 | 147.6 | 119.3 – 193.3 | 989 Dragon Bone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Dawnsteel 2H Crossbow | 0.831 | 0.824 – 0.874 | 0.688 – 0.973 | 31.2 | 37% / 73% | 127,966 | 144.7 | 116.3 – 189.6 | 968 Dragon Bone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Dawnsteel 2H Crossbow | 0.316 | 0.329 – 0.364 | 0.271 – 0.737 | 10.2 | 28% / 65% | 103,809 | 117.4 | 94.8 – 153.3 | 990 Dragon Bone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dawnsteel 2H Crossbow | 1.4 | 1.384 – 1.459 | 1.153 – 1.626 | 36.5 | 6% / 64% | 134,655 | 152.2 | 122.2 – 199.7 | 963 Dragon Bone Bolts | 0.02 | Windy Plains |
| Baby Wurm | 79 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 0.534 | 0 – 0.7 | — | 34% / 65% |  |  | 127.6 – 211.3 | 0 Dragon Bone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Dawnsteel 2H Crossbow | 0.361 | 0.376 – 0.415 | 0.31 – 0.855 | 12 | 33% / 63% | 91,862 | 103.8 | 83.8 – 135.6 | 988 Dragon Bone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dawnsteel 2H Crossbow | 0.634 | 0.703 – 0.997 | 0.568 – 1.297 | 21.4 | 53% / 72% | 113,244 | 128 | 102.6 – 166.7 | 978 Dragon Bone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Dawnsteel 2H Crossbow | 0.424 | 0.419 – 0.443 | 0.347 – 0.495 | 14.5 | 21% / 61% | 101,885 | 115.2 | 93.1 – 151.2 | 985 Dragon Bone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Dawnsteel 2H Crossbow | 0.617 | 0.607 – 0.642 | 0.503 – 0.716 | 12.3 | 26% / 67% | 124,265 | 140.5 | 113.5 – 184.1 | 987 Dragon Bone Bolts | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dawnsteel 2H Crossbow | 0.536 | 0.527 – 0.558 | 0.437 – 0.621 | 10.7 | 25% / 76% | 140,434 | 158.8 | 128.3 – 207.8 | 989 Dragon Bone Bolts | 0.83 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dawnsteel 2H Crossbow | 0.569 | 0.559 – 0.591 | 0.464 – 0.659 | 11.4 | 29% / 83% | 192,288 | 217.4 | 175.7 – 283.9 | 988 Dragon Bone Bolts | 5.25 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Dawnsteel 2H Crossbow | 0.353 | 0.39 – 0.661 | 0.316 – 0.87 | 11.5 | 35% / 72% | 143,541 | 162.3 | 131.2 – 211.9 | 988 Dragon Bone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Dawnsteel 2H Crossbow | 0.366 | 0.378 – 0.416 | 0.315 – 0.677 | 7.3 | 26% / 68% | 37,650 | 42.6 | 34.3 – 55.7 | 992 Dragon Bone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Dawnsteel 2H Crossbow | 0.627 | 0.619 – 0.654 | 0.512 – 0.731 | 15.1 | 29% / 78% | 175,048 | 197.9 | 160 – 259.9 | 985 Dragon Bone Bolts | 0.1 | Windy Plains |
| Elder Vampire | 82 | Powerful | Dawnsteel 2H Crossbow | 0.392 | 0.386 – 0.408 | 0.319 – 0.455 | 9.8 | 2% / 63% | 159,505 | 180.3 | 145.6 – 235.9 | 990 Dragon Bone Bolts | 7.8 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Dawnsteel 2H Crossbow | 0.007 | 0.008 – 0.534 | 0.006 – 0.706 | 0.2 | 33% / 67% | 126,268 | 142.8 | 114.8 – 186.1 | 1,000 Dragon Bone Bolts | 5 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Dawnsteel 2H Crossbow | 0.355 | 0.349 – 0.369 | 0.289 – 0.412 | 7.6 | 18% / 67% | 150,744 | 170.4 | 137.6 – 222.8 | 992 Dragon Bone Bolts | 12.04 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Dawnsteel 2H Crossbow | 0.117 | 0.129 – 0.47 | 0.104 – 0.61 | 1 | 37% / 69% | 158,139 | 178.8 | 143.8 – 233.5 | 999 Dragon Bone Bolts | 7.77 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Dawnsteel 2H Crossbow | 0.316 | 0.327 – 0.358 | 0.272 – 0.491 | 3.5 | 22% / 73% | 147,132 | 166.3 | 134 – 217.5 | 996 Dragon Bone Bolts | 2.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Dawnsteel 2H Crossbow | 0.559 | 0.583 – 0.643 | 0.482 – 1.255 | 17.5 | 5% / 64% | 118,192 | 133.6 | 107.2 – 174.6 | 982 Dragon Bone Bolts | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Dawnsteel 2H Crossbow | 0.853 | 0.838 – 0.888 | 0.697 – 0.99 | 18.3 | 36% / 69% | 163,863 | 185.3 | 149.9 – 243.1 | 981 Dragon Bone Bolts | 4.25 | Windy Plains |
| Black Dragon | 85 | Powerful | Dawnsteel 2H Crossbow | 0.37 | 0.364 – 0.385 | 0.301 – 0.43 | 7.5 | 17% / 79% | 169,969 | 192.2 | 155.1 – 251.2 | 992 Dragon Bone Bolts | 9.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Dawnsteel 2H Crossbow | 1.288 | 1.269 – 1.338 | 1.051 – 1.493 | 25.3 | 63% / 77% | 196,293 | 221.9 | 178.7 – 290.3 | 974 Dragon Bone Bolts | 7.22 | Windy Plains |
| Blood Imp | 86 | Powerful | Dawnsteel 2H Crossbow | 0.262 | 0.257 – 0.272 | 0.213 – 0.304 | 5.3 | 14% / 68% | 150,563 | 170.2 | 137.3 – 222.7 | 995 Dragon Bone Bolts | 0.32 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Dawnsteel 2H Crossbow | 0.901 | 0.888 – 0.94 | 0.737 – 1.047 | 17.4 | 4% / 69% | 139,433 | 157.6 | 127.5 – 206.9 | 982 Dragon Bone Bolts | 4.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Dawnsteel 2H Crossbow | 0.312 | 0.306 – 0.324 | 0.254 – 0.361 | 5.7 | 17% / 69% | 161,565 | 182.7 | 147.4 – 238.9 | 994 Dragon Bone Bolts | 18.14 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Dawnsteel 2H Crossbow | 0.392 | 0.385 – 0.407 | 0.319 – 0.455 | 6.9 | 21% / 67% | 166,942 | 188.7 | 152.3 – 246.8 | 993 Dragon Bone Bolts | 12.87 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Dawnsteel 2H Crossbow | 0.333 | 0.327 – 0.346 | 0.271 – 0.386 | 5.7 | 16% / 8% | 178,327 | 201.6 | 162.7 – 263.7 | 994 Dragon Bone Bolts | 13.47 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Dawnsteel 2H Crossbow | 0.373 | 0.366 – 0.388 | 0.303 – 0.432 | 5.7 | 21% / 68% | 172,424 | 194.9 | 157.3 – 255 | 994 Dragon Bone Bolts | 21.67 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Dawnsteel 2H Crossbow | 0.461 | 0.454 – 0.481 | 0.375 – 0.535 | 8.8 | 25% / 64% | 171,666 | 194.1 | 156.7 – 253.8 | 991 Dragon Bone Bolts | 24.8 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Dawnsteel 2H Crossbow | 0.416 | 0.408 – 0.432 | 0.339 – 0.482 | 6.4 | 21% / 79% | 189,064 | 213.8 | 172.5 – 279.5 | 994 Dragon Bone Bolts | 14.56 | Bloodlands |
| Blood Summoner | 90 | Powerful | Dawnsteel 2H Crossbow | 0.819 | 0.803 – 0.851 | 0.668 – 0.949 | 12.6 | 38% / 71% | 159,634 | 180.5 | 145.9 – 236.6 | 987 Dragon Bone Bolts | 7.74 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Dawnsteel 2H Crossbow | 0.316 | 0.311 – 0.33 | 0.257 – 0.366 | 5.8 | 16% / 75% | 175,606 | 198.5 | 160.2 – 259.7 | 994 Dragon Bone Bolts | 19.35 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Dawnsteel 2H Crossbow | 0.274 | 0.268 – 0.283 | 0.222 – 0.318 | 1.2 | 14% / 83% | 180,498 | 204.1 | 164.5 – 266.4 | 999 Dragon Bone Bolts | 14.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Dawnsteel 2H Crossbow | 0.563 | 0.554 – 0.587 | 0.459 – 0.653 | 10.1 | 26% / 69% | 157,220 | 177.8 | 143.6 – 232.6 | 990 Dragon Bone Bolts | 11.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Dawnsteel 2H Crossbow | 0.44 | 0.432 – 0.457 | 0.358 – 0.51 | 7.8 | 24% / 65% | 181,756 | 205.5 | 165.9 – 268.6 | 992 Dragon Bone Bolts | 34.25 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Dawnsteel 2H Crossbow | 0.678 | 0.666 – 0.705 | 0.552 – 0.787 | 5.5 | 33% / 75% | 150,036 | 169.6 | 136.9 – 221.9 | 994 Dragon Bone Bolts | 2.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Dawnsteel 2H Crossbow | 0.509 | 0.499 – 0.528 | 0.415 – 0.59 | 8.7 | 28% / 65% | 183,131 | 207 | 167.2 – 270.7 | 991 Dragon Bone Bolts | 36.43 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Dawnsteel 2H Crossbow | 0.398 | 0.392 – 0.415 | 0.324 – 0.462 | 8.1 | 19% / 8% | 248,621 | 281.1 | 226.9 – 367.4 | 992 Dragon Bone Bolts | 55.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Dawnsteel 2H Crossbow | 0 | 0 – 0.342 | 0 – 0.448 | — | 24% / 75% |  |  | 141.7 – 235.5 | 0 Dragon Bone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Dawnsteel 2H Crossbow | 0.011 | 0.013 – 0.232 | 0.01 – 0.304 | 0.2 | 15% / 72% | 170,167 | 192.4 | 154.7 – 251.3 | 1,000 Dragon Bone Bolts | 15.87 | Storm Valley |
| Storm Dragon | 92 | Powerful | Dawnsteel 2H Crossbow | 0.298 | 0.292 – 0.308 | 0.242 – 0.346 | 2.1 | 15% / 81% | 171,082 | 193.4 | 155.9 – 252.6 | 998 Dragon Bone Bolts | 10.46 | Storm Valley |
| Storm Elemental | 92 | Powerful | Dawnsteel 2H Crossbow | 0.461 | 0.454 – 0.48 | 0.375 – 0.535 | 8.9 | 21% / 73% | 125,039 | 141.4 | 114.2 – 184.8 | 991 Dragon Bone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Dawnsteel 2H Crossbow | 0.23 | 0.227 – 0.24 | 0.187 – 0.267 | 4.7 | 12% / 71% | 194,663 | 220.1 | 177.5 – 287.9 | 995 Dragon Bone Bolts | 16.86 | Storm Valley |
| Storm Lynx | 92 | Powerful | Dawnsteel 2H Crossbow | 0.319 | 0.314 – 0.333 | 0.26 – 0.37 | 6.8 | 15% / 81% | 191,976 | 217 | 175.2 – 283.8 | 993 Dragon Bone Bolts | 9.87 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Dawnsteel 2H Crossbow | 0.248 | 0.243 – 0.258 | 0.202 – 0.288 | 4.8 | 12% / 79% | 221,573 | 250.5 | 202.1 – 327.8 | 995 Dragon Bone Bolts | 50.41 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Dawnsteel 2H Crossbow | 0.274 | 0.269 – 0.285 | 0.222 – 0.317 | 5.4 | 15% / 72% | 175,697 | 198.6 | 160.3 – 259.9 | 994 Dragon Bone Bolts | 46.82 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Dawnsteel 2H Crossbow | 0.358 | 0.353 – 0.373 | 0.291 – 0.415 | 7.4 | 19% / 69% | 169,301 | 191.4 | 154.5 – 250.3 | 992 Dragon Bone Bolts | 11.26 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Dawnsteel 2H Crossbow | 0.129 | 0.143 – 0.557 | 0.115 – 0.737 | 3.1 | 32% / 79% | 170,357 | 192.6 | 155 – 251.4 | 997 Dragon Bone Bolts | 21 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Dawnsteel 2H Crossbow | 0.161 | 0.178 – 0.761 | 0.143 – 1.004 | 3.8 | 4% / 7% | 141,438 | 159.9 | 128.8 – 208.3 | 996 Dragon Bone Bolts | 10.31 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Dawnsteel 2H Crossbow | 0.446 | 0.439 – 0.464 | 0.363 – 0.517 | 8.4 | 2% / 73% | 193,180 | 218.4 | 176.3 – 285.5 | 991 Dragon Bone Bolts | 31.41 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Dawnsteel 2H Crossbow | 0.26 | 0.254 – 0.269 | 0.211 – 0.301 | 3 | 15% / 72% | 159,427 | 180.2 | 145.3 – 235.6 | 997 Dragon Bone Bolts | 15.23 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Dawnsteel 2H Crossbow | 0.012 | 0.014 – 0.486 | 0.011 – 0.643 | 0.3 | 31% / 7% | 159,803 | 180.7 | 145.2 – 235.8 | 1,000 Dragon Bone Bolts | 30.42 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Dawnsteel 2H Crossbow | 0.044 | 0.049 – 0.678 | 0.039 – 0.897 | 1 | 4% / 78% | 169,628 | 191.8 | 154.2 – 249.4 | 999 Dragon Bone Bolts | 22.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Dawnsteel 2H Crossbow | 0.072 | 0.08 – 0.725 | 0.064 – 0.959 | 1.5 | 39% / 71% | 116,188 | 131.4 | 105.7 – 170.9 | 998 Dragon Bone Bolts | 0.07 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Dawnsteel 2H Crossbow | 0.333 | 0.327 – 0.347 | 0.271 – 0.386 | 4 | 19% / 7% | 199,499 | 225.5 | 181.9 – 295 | 996 Dragon Bone Bolts | 40.36 | Drowned Abyss |
| Drowned One | 95 | Powerful | Dawnsteel 2H Crossbow | 0.73 | 0.718 – 0.759 | 0.595 – 0.846 | 10.4 | 34% / 73% | 183,247 | 207.2 | 167.4 – 271.2 | 989 Dragon Bone Bolts | 15.66 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Dawnsteel 2H Crossbow | 0.232 | 0.228 – 0.241 | 0.188 – 0.269 | 3.2 | 12% / 8% | 170,960 | 193.3 | 155.9 – 252.6 | 997 Dragon Bone Bolts | 2.22 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Dawnsteel 2H Crossbow | 0.721 | 0.709 – 0.748 | 0.587 – 0.835 | 8.3 | 34% / 73% | 161,188 | 182.2 | 147.1 – 238.2 | 992 Dragon Bone Bolts | 14.7 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Dawnsteel 2H Crossbow | 0.353 | 0.345 – 0.365 | 0.286 – 0.408 | 0.6 | 17% / 78% | 104,048 | 117.6 | 94.8 – 153.7 | 999 Dragon Bone Bolts | 1.39 | Kraken's Domain (dungeon) |

### Mốc 80

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Dragon Scimitar | 0.812 | 0.787 – 0.958 | 0.594 – 3.91 | 521.8 | 93% / 1% | 7 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragon Scimitar | 0.831 | 0.805 – 0.988 | 0.605 – 4.174 | 534.2 | 93% / 1% | 4 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragon Scimitar | 0.812 | 0.79 – 0.959 | 0.594 – 3.483 | 522 | 92% / 35% | 450 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragon Scimitar | 1.517 | 1.464 – 1.765 | 1.129 – 4.146 | 487.7 | 92% / 2% | 25 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragon Scimitar | 1.59 | 1.533 – 1.866 | 1.17 – 4.371 | 511.2 | 93% / 2% | 10 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragon Scimitar | 1.88 | 1.812 – 2.184 | 1.402 – 4.19 | 483.5 | 92% / 2% | 31 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragon Scimitar | 2.086 | 2.001 – 2.389 | 1.584 – 3.868 | 446.9 | 89% / 63% | 2,182 | 2.5 | 1.9 – 3.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragon Scimitar | 1.815 | 1.755 – 2.099 | 1.364 – 4.173 | 466.7 | 89% / 3% | 110 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragon Scimitar | 2.482 | 2.39 – 2.858 | 1.877 – 4.316 | 455.9 | 91% / 3% | 61 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragon Scimitar | 2.175 | 2.094 – 2.515 | 1.635 – 4.617 | 466.1 | 9% / 5% | 118 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragon Scimitar | 3.792 | 3.705 – 4.147 | 3.071 – 5.163 | 304.7 | 89% / 4% | 185 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragon Scimitar | 2.612 | 2.513 – 2.971 | 2 – 4.422 | 419.8 | 88% / 3% | 135 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragon Scimitar | 2.258 | 2.194 – 2.572 | 1.735 – 3.787 | 414.7 | 82% / 78% | 5,437 | 6.2 | 4.6 – 8.6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragon Scimitar | 3.179 | 3.1 – 3.508 | 2.569 – 4.398 | 314.4 | 8% / 81% | 10,041 | 11.3 | 8.7 – 15.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragon Scimitar | 3.176 | 3.067 – 3.604 | 2.45 – 4.904 | 408.3 | 86% / 9% | 775 | 0.9 | 0.7 – 1.2 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragon Scimitar | 3.748 | 3.628 – 4.177 | 2.986 – 5.448 | 344.2 | 86% / 8% | 1,272 | 1.4 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragon Scimitar | 3.778 | 3.675 – 4.18 | 3.046 – 5.183 | 323.8 | 86% / 6% | 488 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragon Scimitar | 2.864 | 2.783 – 3.245 | 2.241 – 4.428 | 368.2 | 8% / 7% | 1,008 | 1.1 | 0.9 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragon Scimitar | 3.639 | 3.565 – 3.845 | 3.026 – 4.366 | 156 | 69% / 86% | 20,203 | 22.8 | 17.9 – 29.4 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragon Scimitar | 4.265 | 4.167 – 4.655 | 3.44 – 5.71 | 288.6 | 83% / 11% | 2,528 | 2.9 | 2.2 – 3.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragon Scimitar | 3.112 | 3.066 – 3.363 | 2.563 – 4.099 | 222.3 | 66% / 86% | 21,282 | 24.1 | 18.8 – 30.8 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragon Scimitar | 2.804 | 2.747 – 3.06 | 2.285 – 3.897 | 257.5 | 66% / 86% | 25,091 | 28.4 | 21.8 – 37 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragon Scimitar | 3.375 | 3.278 – 3.792 | 2.657 – 5.061 | 361.6 | 83% / 13% | 1,967 | 2.2 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragon Scimitar | 4.494 | 4.402 – 4.867 | 3.669 – 5.858 | 251.2 | 81% / 15% | 4,698 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragon Scimitar | 4.755 | 4.645 – 5.151 | 3.878 – 5.99 | 254.8 | 82% / 15% | 3,498 | 4 | 3.1 – 5.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragon Scimitar | 2.609 | 2.565 – 2.837 | 2.143 – 3.605 | 239.6 | 6% / 88% | 28,762 | 32.5 | 25.2 – 41.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragon Scimitar | 3.969 | 3.908 – 4.255 | 3.292 – 5.001 | 204.1 | 71% / 9% | 2,405 | 2.7 | 2.1 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragon Scimitar | 2.768 | 3.135 – 4.263 | 2.485 – 5.755 | 142.3 | 85% / 15% | 2,394 | 2.7 | 2 – 3.4 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragon Scimitar | 3.702 | 3.638 – 3.954 | 3.088 – 4.65 | 176.3 | 63% / 11% | 5,591 | 6.3 | 5 – 8.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragon Scimitar | 3.965 | 3.901 – 4.263 | 3.265 – 5.055 | 221.6 | 74% / 11% | 3,671 | 4.2 | 3.3 – 5.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragon Scimitar | 4.569 | 4.474 – 4.891 | 3.799 – 5.669 | 195.8 | 8% / 1% | 4,131 | 4.7 | 3.7 – 6.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragon Scimitar | 1.064 | 1.124 – 1.265 | 0.93 – 3.282 | 45.6 | 51% / 89% | 42,201 | 47.7 | 35.8 – 61.4 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragon Scimitar | 5.135 | 5.022 – 5.446 | 4.257 – 6.278 | 206.3 | 81% / 18% | 7,414 | 8.4 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragon Scimitar | 3.755 | 3.69 – 3.989 | 3.136 – 4.596 | 160.9 | 62% / 11% | 5,787 | 6.5 | 5.1 – 8.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragon Scimitar | 2.802 | 2.767 – 2.976 | 2.329 – 3.42 | 133.4 | 49% / 89% | 37,405 | 42.3 | 33.5 – 54 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragon Scimitar | 4.801 | 4.693 – 5.159 | 3.95 – 6.003 | 237.4 | 8% / 18% | 4,889 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragon Scimitar | 4.037 | 3.95 – 4.276 | 3.359 – 4.84 | 162.2 | 64% / 11% | 3,850 | 4.3 | 3.4 – 5.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragon Scimitar | 4.841 | 4.753 – 5.188 | 4.012 – 6.046 | 207.5 | 8% / 19% | 5,941 | 6.7 | 5.3 – 8.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragon Scimitar | 2.603 | 2.566 – 2.749 | 2.158 – 3.124 | 101.4 | 43% / 9% | 76,105 | 86 | 68.2 – 109.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragon Scimitar | 5.226 | 5.138 – 5.429 | 4.318 – 6.045 | 81.9 | 75% / 26% | 11,552 | 13.1 | 10.4 – 17 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragon Scimitar | 5.269 | 5.158 – 5.542 | 4.361 – 6.231 | 127.8 | 73% / 23% | 11,087 | 12.5 | 9.9 – 16.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragon Scimitar | 3.809 | 3.744 – 4.06 | 3.181 – 4.71 | 174.9 | 64% / 12% | 5,623 | 6.4 | 5 – 8.3 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragon Scimitar | 5.055 | 4.954 – 5.34 | 4.208 – 6.105 | 180.5 | 76% / 2% | 10,001 | 11.3 | 8.9 – 14.7 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragon Scimitar | 1.836 | 1.919 – 2.232 | 1.596 – 5.291 | 94.4 | 79% / 2% | 11,340 | 12.8 | 9.2 – 16.3 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragon Scimitar | 2.338 | 2.304 – 2.453 | 1.93 – 2.784 | 85.9 | 37% / 9% | 44,355 | 50.1 | 39.8 – 64.2 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragon Scimitar | 1.981 | 2.196 – 4.182 | 1.783 – 5.518 | 70.8 | 78% / 13% | 4,365 | 4.9 | 3.6 – 6.3 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragon Scimitar | 5.16 | 5.064 – 5.456 | 4.31 – 6.23 | 174.6 | 78% / 2% | 6,424 | 7.3 | 5.7 – 9.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragon Scimitar | 4.261 | 4.185 – 4.519 | 3.542 – 5.166 | 144.2 | 68% / 13% | 6,792 | 7.7 | 6.1 – 10 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragon Scimitar | 1.391 | 1.465 – 1.68 | 1.21 – 4.034 | 63.9 | 6% / 12% | 9,326 | 10.5 | 7.8 – 13.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragon Scimitar | 5.037 | 4.936 – 5.318 | 4.189 – 6.083 | 154.2 | 74% / 26% | 14,079 | 15.9 | 12.5 – 20.7 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragon Scimitar | 1.375 | 1.454 – 1.631 | 1.203 – 3.976 | 47.8 | 56% / 14% | 7,714 | 8.7 | 6.6 – 11.4 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragon Scimitar | 3.79 | 3.726 – 4.004 | 3.145 – 4.56 | 135.3 | 59% / 13% | 6,752 | 7.6 | 6 – 9.9 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragon Scimitar | 1.298 | 1.371 – 1.546 | 1.134 – 3.724 | 50.6 | 54% / 15% | 12,944 | 14.6 | 11.1 – 19.1 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragon Scimitar | 4.625 | 4.546 – 4.831 | 3.809 – 5.426 | 91.5 | 68% / 16% | 9,700 | 11 | 8.7 – 14.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragon Scimitar | 5.269 | 5.157 – 5.56 | 4.363 – 6.3 | 150.5 | 76% / 23% | 13,348 | 15.1 | 11.9 – 19.6 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragon Scimitar | 4.038 | 3.963 – 4.327 | 3.358 – 5.06 | 185.4 | 65% / 24% | 17,703 | 20 | 15.8 – 26.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragon Scimitar | 3.566 | 3.498 – 3.735 | 2.947 – 4.206 | 99.7 | 52% / 16% | 9,571 | 10.8 | 8.6 – 13.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragon Scimitar | 1.271 | 1.266 – 1.348 | 1.053 – 1.519 | 40.9 | 18% / 15% | 13,010 | 14.7 | 11.8 – 19.3 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragon Scimitar | 0.78 | 0.821 – 0.917 | 0.677 – 2.259 | 28.6 | 33% / 91% | 90,750 | 102.6 | 80.5 – 132 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragon Scimitar | 1.649 | 1.637 – 1.758 | 1.368 – 2.097 | 106 | 30% / 91% | 98,136 | 111 | 87.6 – 141.4 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragon Scimitar | 0.794 | 0.879 – 2.936 | 0.711 – 3.792 | 21.3 | 55% / 91% | 56,707 | 64.1 | 48.9 – 80.5 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragon Scimitar | 3.633 | 3.564 – 3.801 | 3.001 – 4.269 | 99.4 | 53% / 15% | 11,914 | 13.5 | 10.7 – 17.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragon Scimitar | 4.817 | 4.741 – 5.032 | 3.977 – 5.662 | 83.7 | 65% / 31% | 24,816 | 28.1 | 22.3 – 36.5 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragon Scimitar | 2.225 | 2.204 – 2.33 | 1.851 – 2.608 | 56.1 | 34% / 91% | 61,299 | 69.3 | 55.7 – 89.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragon Scimitar | 4.743 | 4.66 – 4.993 | 3.925 – 5.639 | 127 | 67% / 25% | 20,474 | 23.1 | 18.3 – 29.9 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragon Scimitar | 1.338 | 1.415 – 1.578 | 1.169 – 4.159 | 44.1 | 59% / 17% | 14,526 | 16.4 | 12.5 – 21.4 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragon Scimitar | 4.805 | 4.71 – 5.038 | 3.979 – 5.647 | 108.4 | 67% / 3% | 22,762 | 25.7 | 20.3 – 33.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragon Scimitar | 1.185 | 1.301 – 3.928 | 1.061 – 5.061 | 29.3 | 68% / 19% | 20,436 | 23.1 | 17.3 – 29.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragon Scimitar | 1.933 | 1.916 – 2.027 | 1.592 – 2.255 | 31.1 | 3% / 91% | 98,678 | 111.6 | 89.7 – 143.1 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragon Scimitar | 4.121 | 4.053 – 4.3 | 3.399 – 4.838 | 86.9 | 61% / 2% | 13,945 | 15.8 | 12.5 – 20.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragon Scimitar | 2.052 | 2.26 – 4.683 | 1.839 – 6.067 | 48 | 76% / 32% | 21,009 | 23.8 | 17.8 – 30.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragon Scimitar | 1.777 | 1.947 – 3.655 | 1.592 – 4.714 | 45.7 | 65% / 17% | 15,438 | 17.4 | 13.3 – 22.4 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragon Scimitar | 1.021 | 1.132 – 2.068 | 0.914 – 2.719 | 20.8 | 38% / 92% | 112,304 | 127 | 100.4 – 160.8 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragon Scimitar | 1.662 | 1.722 – 1.914 | 1.441 – 4.039 | 35 | 54% / 2% | 21,552 | 24.4 | 19.1 – 31.8 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragon Scimitar | 0.874 | 0.913 – 1.006 | 0.754 – 2.048 | 18.4 | 29% / 92% | 114,919 | 129.9 | 104.1 – 166.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragon Scimitar | 2.196 | 2.299 – 2.543 | 1.898 – 5.517 | 46.3 | 71% / 32% | 26,358 | 29.8 | 22.9 – 38.9 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragon Scimitar | 1.857 | 1.84 – 1.952 | 1.538 – 2.177 | 39.8 | 29% / 92% | 103,566 | 117.1 | 94 – 150.3 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragon Scimitar | 2.043 | 2.014 – 2.124 | 1.668 – 2.37 | 23.9 | 31% / 26% | 23,496 | 26.6 | 21.4 – 34.8 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragon Scimitar | 2.217 | 2.196 – 2.333 | 1.836 – 2.606 | 41.9 | 32% / 23% | 28,452 | 32.2 | 25.8 – 42.1 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragon Scimitar | 0.732 | 0.764 – 0.85 | 0.63 – 1.744 | 14.7 | 25% / 92% | 120,117 | 135.8 | 109.3 – 173.6 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragon Scimitar | 2.904 | 2.875 – 3.038 | 2.416 – 3.388 | 62.2 | 41% / 18% | 20,697 | 23.4 | 18.8 – 30.4 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragon Scimitar | 4.178 | 4.135 – 4.37 | 3.473 – 4.877 | 63.2 | 56% / 4% | 43,454 | 49.1 | 39.5 – 63.8 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragon Scimitar | 4.636 | 4.564 – 4.838 | 3.825 – 5.44 | 85.2 | 63% / 39% | 42,182 | 47.7 | 37.9 – 61.9 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragon Scimitar | 1.135 | 1.25 – 4.414 | 1.017 – 5.714 | 21.1 | 7% / 42% | 46,458 | 52.5 | 39.9 – 67.6 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragon Scimitar | 4.688 | 4.614 – 4.887 | 3.875 – 5.481 | 81.5 | 63% / 4% | 41,904 | 47.4 | 37.7 – 61.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragon Scimitar | 4.419 | 4.356 – 4.605 | 3.658 – 5.159 | 77.8 | 6% / 36% | 39,511 | 44.7 | 35.7 – 58.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragon Scimitar | 2.059 | 2.041 – 2.158 | 1.696 – 2.4 | 33.5 | 29% / 23% | 27,022 | 30.6 | 24.6 – 40.1 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragon Scimitar | 1.393 | 1.378 – 1.459 | 1.149 – 1.628 | 22.4 | 22% / 92% | 105,343 | 119.1 | 96.1 – 152.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragon Scimitar | 2.022 | 2 – 2.117 | 1.666 – 2.355 | 30.2 | 29% / 24% | 34,573 | 39.1 | 31.4 – 51.2 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragon Scimitar | 1.343 | 1.325 – 1.4 | 1.098 – 1.567 | 14.2 | 19% / 21% | 29,088 | 32.9 | 26.6 – 43.1 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragon Scimitar | 0.478 | 0.527 – 3.872 | 0.426 – 5.011 | 7.9 | 67% / 26% | 31,949 | 36.1 | 27.8 – 46.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragon Scimitar | 3.041 | 3.002 – 3.177 | 2.506 – 3.533 | 47.1 | 44% / 23% | 28,313 | 32 | 25.7 – 41.9 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragon Scimitar | 1.322 | 1.304 – 1.38 | 1.081 – 1.539 | 19.3 | 21% / 92% | 115,487 | 130.6 | 105.7 – 166.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragon Scimitar | 3.837 | 3.792 – 3.998 | 3.15 – 4.45 | 53 | 56% / 24% | 31,543 | 35.7 | 28.7 – 46.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragon Scimitar | 1.279 | 1.262 – 1.334 | 1.046 – 1.486 | 16.8 | 2% / 92% | 117,245 | 132.6 | 107.2 – 168.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragon Scimitar | 2.355 | 2.328 – 2.463 | 1.939 – 2.739 | 33.3 | 34% / 27% | 46,169 | 52.2 | 42 – 68.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragon Scimitar | 1.213 | 1.194 – 1.264 | 0.99 – 1.408 | 12.5 | 19% / 92% | 120,376 | 136.1 | 110 – 174.1 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragon Scimitar | 0.032 | 0.035 – 3.298 | 0.028 – 4.315 | 0.2 | 63% / 33% | 35,756 | 40.4 | 32.4 – 52.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragon Scimitar | 1.099 | 1.085 – 1.145 | 0.897 – 1.277 | 14.3 | 17% / 93% | 142,437 | 161 | 130.2 – 205.7 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragon Scimitar | 0.756 | 0.74 – 0.783 | 0.614 – 0.877 | 2.6 | 13% / 93% | 124,262 | 140.5 | 113.3 – 180.6 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragon Scimitar | 3.318 | 3.278 – 3.452 | 2.726 – 3.86 | 32.8 | 45% / 51% | 70,397 | 79.6 | 64 – 104.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragon Scimitar | 4.093 | 4.033 – 4.261 | 3.397 – 4.758 | 65.8 | 55% / 48% | 65,737 | 74.3 | 59.7 – 96.6 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragon Scimitar | 0.521 | 0.54 – 0.599 | 0.449 – 1.096 | 7.2 | 16% / 93% | 159,308 | 180.1 | 145.3 – 231.5 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragon Scimitar | 0.614 | 0.606 – 0.641 | 0.5 – 0.715 | 6.9 | 1% / 93% | 214,294 | 242.3 | 195.5 – 311.4 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragon Scimitar | 0 | 0 – 3.311 | 0 – 4.32 | — | 62% / 31% |  |  | 50.9 – 83.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragon Scimitar | 0.61 | 0.633 – 0.696 | 0.526 – 1.295 | 8.7 | 19% / 93% | 145,272 | 164.2 | 132.6 – 210.9 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragon Scimitar | 2.999 | 3.277 – 4.413 | 2.688 – 5.706 | 43.3 | 72% / 47% | 59,760 | 67.6 | 53 – 87.4 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragon Scimitar | 1.845 | 1.825 – 1.928 | 1.522 – 2.152 | 26.9 | 26% / 28% | 38,644 | 43.7 | 35.2 – 57.1 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragon Scimitar | 0.9 | 0.886 – 0.937 | 0.733 – 1.044 | 7.7 | 15% / 93% | 184,783 | 208.9 | 168.6 – 268.4 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragon Scimitar | 3.65 | 3.594 – 3.79 | 2.975 – 4.226 | 31.3 | 51% / 54% | 81,115 | 91.7 | 73.7 – 120.2 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragon Scimitar | 1.927 | 1.894 – 2.006 | 1.575 – 2.236 | 16.5 | 29% / 7% | 135,775 | 153.5 | 124.2 – 201.5 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragon Scimitar | 2.514 | 2.75 – 4.406 | 2.252 – 5.695 | 35.1 | 71% / 45% | 72,840 | 82.3 | 64.6 – 106.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragon Scimitar | 0.577 | 0.597 – 0.658 | 0.497 – 0.976 | 5 | 14% / 93% | 108,200 | 122.3 | 98.6 – 157.3 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragon Scimitar | 2.101 | 2.071 – 2.188 | 1.715 – 2.438 | 21.6 | 29% / 56% | 103,801 | 117.3 | 94.8 – 153.7 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragon Scimitar | 1.728 | 1.704 – 1.803 | 1.411 – 2.012 | 18.5 | 25% / 29% | 62,353 | 70.5 | 57 – 92.5 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragon Scimitar | 0.118 | 0.131 – 3.33 | 0.105 – 4.332 | 1.2 | 6% / 33% | 52,699 | 59.6 | 46.7 – 76.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragon Scimitar | 2.542 | 2.505 – 2.643 | 2.075 – 2.949 | 23.3 | 38% / 33% | 62,507 | 70.7 | 57 – 92.5 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragon Scimitar | 0.446 | 0.495 – 1.473 | 0.401 – 1.919 | 1.6 | 33% / 36% | 70,994 | 80.3 | 64.6 – 104.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragon Scimitar | 0.49 | 0.503 – 0.546 | 0.422 – 0.711 | 2.3 | 12% / 93% | 199,751 | 225.8 | 181.9 – 289.4 |  | 0.09 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragon Scimitar | 0.518 | 0.537 – 0.597 | 0.447 – 1.063 | 6.9 | 16% / 93% | 184,319 | 208.4 | 168.1 – 267.9 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragon Scimitar | 0.585 | 0.576 – 0.61 | 0.476 – 0.679 | 5.4 | 1% / 93% | 238,996 | 270.2 | 218 – 347.4 |  | 1.04 | Windy Plains |
| Black Dragon | 85 | Slash | Dragon Scimitar | 2.612 | 2.575 – 2.718 | 2.133 – 3.031 | 22.7 | 37% / 59% | 104,170 | 117.8 | 95 – 154.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragon Scimitar | 2.367 | 2.334 – 2.468 | 1.934 – 2.748 | 19.9 | 34% / 58% | 122,757 | 138.8 | 112.3 – 181.9 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragon Scimitar | 1.167 | 1.149 – 1.216 | 0.951 – 1.354 | 10.1 | 18% / 35% | 66,435 | 75.1 | 60.7 – 98.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragon Scimitar | 0.703 | 0.69 – 0.732 | 0.572 – 0.816 | 5.8 | 12% / 93% | 201,663 | 228 | 184 – 292.9 |  | 1.7 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragon Scimitar | 2.252 | 2.216 – 2.344 | 1.841 – 2.613 | 17.6 | 35% / 36% | 70,738 | 80 | 64.7 – 105 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragon Scimitar | 1.215 | 1.192 – 1.262 | 0.99 – 1.408 | 9.2 | 19% / 34% | 71,588 | 80.9 | 65.4 – 105.8 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragon Scimitar | 2.387 | 2.345 – 2.484 | 1.951 – 2.769 | 17.5 | 35% / 61% | 112,881 | 127.6 | 103.3 – 167.5 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragon Scimitar | 1.148 | 1.13 – 1.195 | 0.934 – 1.332 | 7.6 | 18% / 34% | 75,300 | 85.1 | 68.7 – 111.3 |  | 0.01 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragon Scimitar | 1.433 | 1.411 – 1.494 | 1.169 – 1.663 | 11.7 | 22% / 3% | 69,512 | 78.6 | 63.5 – 103 |  | 0.1 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragon Scimitar | 2.906 | 2.854 – 3.021 | 2.374 – 3.371 | 19.2 | 43% / 61% | 121,346 | 137.2 | 111 – 179.9 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragon Scimitar | 0.626 | 0.614 – 0.651 | 0.509 – 0.726 | 4.1 | 11% / 93% | 223,675 | 252.9 | 204 – 324.4 |  | 3.41 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragon Scimitar | 3.375 | 3.328 – 3.505 | 2.754 – 3.907 | 26.8 | 5% / 53% | 101,111 | 114.3 | 92 – 149.4 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragon Scimitar | 2.019 | 1.978 – 2.089 | 1.64 – 2.342 | 3.9 | 3% / 68% | 124,035 | 140.2 | 113.1 – 183.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragon Scimitar | 0.835 | 0.823 – 0.87 | 0.68 – 0.969 | 6.4 | 15% / 93% | 224,890 | 254.2 | 205.2 – 326.8 |  | 6.86 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragon Scimitar | 1.355 | 1.334 – 1.412 | 1.104 – 1.572 | 10.4 | 22% / 31% | 75,103 | 84.9 | 68.6 – 111.1 |  | 0.64 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragon Scimitar | 1.119 | 1.097 – 1.159 | 0.909 – 1.299 | 3.9 | 21% / 93% | 197,023 | 222.8 | 179.7 – 284.9 |  | 0.01 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragon Scimitar | 1.719 | 1.692 – 1.79 | 1.402 – 1.994 | 12.6 | 28% / 34% | 83,575 | 94.5 | 76.4 – 123.9 |  | 0.89 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragon Scimitar | 2.794 | 2.747 – 2.903 | 2.28 – 3.24 | 24.3 | 4% / 63% | 162,663 | 183.9 | 148.2 – 240.6 |  | 1.64 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragon Scimitar | 0 | 0 – 2.436 | 0 – 3.195 | — | 49% / 47% |  |  | 75.7 – 125.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragon Scimitar | 0.144 | 0.16 – 1.69 | 0.128 – 2.229 | 1.1 | 32% / 39% | 80,807 | 91.4 | 73.5 – 119.2 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragon Scimitar | 2.172 | 2.128 – 2.248 | 1.767 – 2.519 | 6.7 | 32% / 64% | 113,285 | 128.1 | 103.4 – 167.5 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragon Scimitar | 0.668 | 0.659 – 0.697 | 0.544 – 0.776 | 5.5 | 12% / 93% | 170,007 | 192.2 | 155.1 – 246.5 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragon Scimitar | 1.03 | 1.015 – 1.073 | 0.839 – 1.195 | 8.9 | 16% / 39% | 92,835 | 105 | 84.8 – 137.2 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragon Scimitar | 2.294 | 2.254 – 2.386 | 1.873 – 2.661 | 21.1 | 32% / 64% | 125,100 | 141.4 | 114.3 – 185.3 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragon Scimitar | 2.759 | 2.712 – 2.871 | 2.253 – 3.201 | 22.7 | 4% / 61% | 141,068 | 159.5 | 128.7 – 208.8 |  | 1.67 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragon Scimitar | 1.992 | 1.96 – 2.076 | 1.628 – 2.311 | 16.9 | 31% / 4% | 84,105 | 95.1 | 76.9 – 124.8 |  | 3.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragon Scimitar | 1.098 | 1.081 – 1.145 | 0.894 – 1.276 | 9.7 | 17% / 37% | 77,014 | 87.1 | 70.3 – 113.9 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragon Scimitar | 0.935 | 1.032 – 3.44 | 0.834 – 4.48 | 9.6 | 59% / 6% | 107,936 | 122 | 96.3 – 157.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragon Scimitar | 0.104 | 0.115 – 1.233 | 0.092 – 1.625 | 1 | 25% / 93% | 198,132 | 224 | 180.1 – 283.7 |  | 6.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragon Scimitar | 0.648 | 0.636 – 0.674 | 0.527 – 0.752 | 5.2 | 11% / 93% | 259,282 | 293.1 | 236.5 – 375.7 |  | 19.57 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragon Scimitar | 1.919 | 1.882 – 1.99 | 1.563 – 2.223 | 9.7 | 31% / 4% | 76,043 | 86 | 69.4 – 112.5 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragon Scimitar | 0.166 | 0.184 – 3.092 | 0.147 – 4.046 | 1.6 | 58% / 36% | 72,203 | 81.6 | 64.6 – 105.4 |  | 0.72 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragon Scimitar | 0.358 | 0.396 – 3.746 | 0.318 – 4.88 | 3.4 | 64% / 59% | 109,001 | 123.2 | 96.7 – 159 |  | 0.01 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragon Scimitar | 0.015 | 0.017 – 1.155 | 0.013 – 1.528 | 0.1 | 24% / 93% | 160,905 | 181.9 | 146.2 – 230.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragon Scimitar | 1.036 | 1.017 – 1.077 | 0.843 – 1.202 | 5.4 | 17% / 38% | 93,027 | 105.2 | 84.9 – 137.6 |  | 1.15 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragon Scimitar | 0.555 | 0.546 – 0.578 | 0.451 – 0.644 | 3.4 | 1% / 93% | 248,193 | 280.6 | 226.3 – 359.5 |  | 9 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragon Scimitar | 2.643 | 2.588 – 2.743 | 2.159 – 3.066 | 15.8 | 39% / 62% | 110,999 | 125.5 | 101.5 – 164.8 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragon Scimitar | 0.551 | 0.54 – 0.571 | 0.448 – 0.639 | 2.7 | 1% / 93% | 216,681 | 245 | 197.5 – 313.7 |  | 8.41 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragon Scimitar | 0.506 | 0.495 – 0.523 | 0.41 – 0.585 | 0.3 | 9% / 94% | 131,486 | 148.7 | 119.8 – 189.8 |  | 0.01 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Dragon Mallet | 1.02 | 0.977 – 1.172 | 0.77 – 5.841 | 459.1 | 93% / 1% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Dragon Mallet | 1.012 | 0.968 – 1.159 | 0.765 – 6.455 | 455.3 | 93% / 2% | 6 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Dragon Mallet | 1.011 | 0.967 – 1.158 | 0.765 – 5.233 | 455.1 | 93% / 2% | 295 | 0.3 | 0.2 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Dragon Mallet | 1.901 | 1.824 – 2.157 | 1.448 – 6.117 | 427.8 | 93% / 2% | 36 | 0 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Dragon Mallet | 1.928 | 1.847 – 2.192 | 1.463 – 6.655 | 433.8 | 93% / 2% | 15 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Dragon Mallet | 2.33 | 2.239 – 2.633 | 1.785 – 6.141 | 419.5 | 92% / 3% | 44 | 0.1 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Dragon Mallet | 2.642 | 2.541 – 2.968 | 2.052 – 5.684 | 396.3 | 91% / 41% | 1,536 | 1.7 | 1.3 – 2.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Dragon Mallet | 2.309 | 2.217 – 2.604 | 1.773 – 6.102 | 415.6 | 91% / 4% | 153 | 0.2 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Dragon Mallet | 2.986 | 2.894 – 3.363 | 2.315 – 6.336 | 383.9 | 9% / 3% | 88 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Dragon Mallet | 2.674 | 2.578 – 3.02 | 2.073 – 6.803 | 401.1 | 91% / 6% | 169 | 0.2 | 0.1 – 0.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Dragon Mallet | 4.916 | 4.8 – 5.381 | 3.981 – 6.937 | 276.5 | 88% / 5% | 243 | 0.3 | 0.2 – 0.4 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Dragon Mallet | 3.32 | 3.229 – 3.728 | 2.571 – 6.361 | 373.5 | 89% / 4% | 186 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Dragon Mallet | 2.934 | 2.856 – 3.299 | 2.273 – 5.641 | 377.3 | 88% / 65% | 4,859 | 5.5 | 4.2 – 7.6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Dragon Mallet | 4.176 | 4.088 – 4.618 | 3.369 – 6.088 | 289.1 | 82% / 71% | 9,736 | 11 | 8.5 – 14.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Dragon Mallet | 4.009 | 3.894 – 4.497 | 3.136 – 7.027 | 360.8 | 88% / 11% | 1,252 | 1.4 | 1.1 – 2 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Dragon Mallet | 5.081 | 4.938 – 5.627 | 4.095 – 7.389 | 326.6 | 86% / 11% | 1,951 | 2.2 | 1.7 – 3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Dragon Mallet | 5.147 | 5.006 – 5.641 | 4.166 – 7.212 | 308.9 | 9% / 7% | 699 | 0.8 | 0.6 – 1.1 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Dragon Mallet | 3.901 | 3.78 – 4.365 | 3.089 – 6.355 | 351.1 | 86% / 8% | 1,439 | 1.6 | 1.2 – 2.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Dragon Mallet | 4.832 | 4.757 – 5.131 | 4.022 – 5.947 | 145 | 72% / 8% | 20,166 | 22.8 | 18 – 29.6 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Dragon Mallet | 5.527 | 5.404 – 6.037 | 4.496 – 7.658 | 261.8 | 81% / 14% | 3,823 | 4.3 | 3.4 – 5.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Dragon Mallet | 4.654 | 4.583 – 5.056 | 3.828 – 6.528 | 232.7 | 81% / 8% | 20,618 | 23.3 | 18.3 – 30.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Dragon Mallet | 4.269 | 4.17 – 4.688 | 3.46 – 6.151 | 274.5 | 81% / 8% | 24,067 | 27.2 | 21.2 – 36 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Dragon Mallet | 4.33 | 4.211 – 4.846 | 3.491 – 6.868 | 324.8 | 81% / 16% | 2,994 | 3.4 | 2.6 – 4.7 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Dragon Mallet | 5.926 | 5.829 – 6.436 | 4.873 – 8.186 | 231.9 | 84% / 19% | 6,906 | 7.8 | 6.1 – 10.3 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Dragon Mallet | 5.86 | 5.777 – 6.346 | 4.829 – 8.15 | 219.7 | 82% / 19% | 5,234 | 5.9 | 4.7 – 7.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Dragon Mallet | 4.057 | 3.969 – 4.434 | 3.302 – 5.925 | 260.8 | 78% / 83% | 27,931 | 31.6 | 24.6 – 41.7 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Dragon Mallet | 5.748 | 5.659 – 6.194 | 4.766 – 7.551 | 206.9 | 82% / 12% | 3,281 | 3.7 | 2.9 – 4.8 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Dragon Mallet | 4.192 | 4.741 – 5.762 | 3.765 – 7.663 | 150.9 | 87% / 19% | 3,365 | 3.8 | 2.8 – 4.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Dragon Mallet | 5.763 | 5.652 – 6.187 | 4.797 – 7.374 | 192.1 | 79% / 14% | 7,496 | 8.5 | 6.7 – 11.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Dragon Mallet | 5.598 | 5.516 – 6.057 | 4.616 – 7.402 | 219.1 | 82% / 14% | 5,027 | 5.7 | 4.5 – 7.5 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Dragon Mallet | 6.836 | 6.678 – 7.224 | 5.668 – 8.35 | 205.1 | 92% / 13% | 5,573 | 6.3 | 5 – 8.4 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Dragon Mallet | 1.683 | 1.785 – 2.037 | 1.471 – 5.888 | 50.5 | 74% / 85% | 42,261 | 47.8 | 35.4 – 61.6 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Dragon Mallet | 6.392 | 6.279 – 6.858 | 5.321 – 8.171 | 179.8 | 79% / 23% | 10,778 | 12.2 | 9.6 – 15.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Dragon Mallet | 5.094 | 5.01 – 5.434 | 4.251 – 6.399 | 152.8 | 65% / 14% | 7,971 | 9 | 7.1 – 11.7 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Dragon Mallet | 4.992 | 4.92 – 5.341 | 4.161 – 6.361 | 166.4 | 74% / 85% | 36,191 | 40.9 | 32 – 53.2 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Dragon Mallet | 6.037 | 5.929 – 6.504 | 5.003 – 7.843 | 209 | 78% / 23% | 7,137 | 8.1 | 6.4 – 10.5 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Dragon Mallet | 6.067 | 5.974 – 6.461 | 5.068 – 7.573 | 170.6 | 79% / 14% | 5,201 | 5.9 | 4.6 – 7.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Dragon Mallet | 6.106 | 6.009 – 6.557 | 5.083 – 7.945 | 183.2 | 77% / 24% | 8,601 | 9.7 | 7.7 – 12.7 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Dragon Mallet | 3.679 | 3.638 – 3.903 | 3.053 – 4.538 | 100.3 | 49% / 87% | 77,264 | 87.3 | 69.2 – 111.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Dragon Mallet | 6.488 | 6.404 – 6.775 | 5.378 – 7.558 | 71.2 | 72% / 33% | 16,350 | 18.5 | 14.8 – 24.1 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Dragon Mallet | 7.135 | 7.047 – 7.565 | 5.926 – 8.617 | 121.2 | 77% / 29% | 15,612 | 17.6 | 13.9 – 22.8 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Dragon Mallet | 5.177 | 5.096 – 5.531 | 4.315 – 6.546 | 166.4 | 68% / 15% | 7,746 | 8.8 | 6.8 – 11.4 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Dragon Mallet | 6.74 | 6.637 – 7.168 | 5.624 – 8.411 | 168.5 | 8% / 26% | 14,183 | 16 | 12.5 – 20.9 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Dragon Mallet | 1.998 | 2.103 – 2.551 | 1.733 – 6.727 | 71.9 | 77% / 25% | 16,277 | 18.4 | 13.4 – 23.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Dragon Mallet | 5.018 | 4.955 – 5.324 | 4.173 – 6.14 | 129 | 67% / 87% | 42,852 | 48.5 | 38.3 – 62.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Dragon Mallet | 3.439 | 3.867 – 5.788 | 3.112 – 7.686 | 86 | 84% / 16% | 5,836 | 6.6 | 4.9 – 8.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Dragon Mallet | 6.734 | 6.619 – 7.158 | 5.629 – 8.307 | 159.5 | 79% / 25% | 9,166 | 10.4 | 8.1 – 13.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Dragon Mallet | 6.263 | 6.164 – 6.648 | 5.219 – 7.691 | 148.3 | 79% / 16% | 9,179 | 10.4 | 8.2 – 13.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Dragon Mallet | 1.656 | 1.755 – 2.027 | 1.446 – 5.557 | 53.2 | 64% / 16% | 12,854 | 14.5 | 10.8 – 18.8 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Dragon Mallet | 6.366 | 6.272 – 6.765 | 5.29 – 7.737 | 136.4 | 71% / 33% | 20,007 | 22.6 | 17.9 – 29.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Dragon Mallet | 2.024 | 2.147 – 2.439 | 1.769 – 6.673 | 49.2 | 75% / 18% | 10,434 | 11.8 | 8.8 – 15.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Dragon Mallet | 5.219 | 5.153 – 5.539 | 4.336 – 6.35 | 130.5 | 63% / 17% | 9,221 | 10.4 | 8.2 – 13.5 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Dragon Mallet | 1.97 | 2.088 – 2.375 | 1.719 – 6.453 | 53.7 | 74% / 19% | 17,461 | 19.7 | 14.7 – 25.5 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Dragon Mallet | 5.112 | 5.051 – 5.381 | 4.238 – 6.035 | 70.8 | 56% / 2% | 13,387 | 15.1 | 12.1 – 19.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Dragon Mallet | 6.778 | 6.68 – 7.202 | 5.632 – 8.309 | 135.6 | 77% / 29% | 18,922 | 21.4 | 16.9 – 27.7 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Dragon Mallet | 4.829 | 4.761 – 5.167 | 4.033 – 6.177 | 155.2 | 58% / 31% | 25,507 | 28.8 | 22.7 – 37.5 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Dragon Mallet | 6.229 | 6.134 – 6.576 | 5.163 – 7.489 | 121.9 | 73% / 2% | 12,604 | 14.2 | 11.3 – 18.4 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Dragon Mallet | 2.861 | 2.835 – 3.033 | 2.381 – 3.482 | 64.4 | 33% / 19% | 17,147 | 19.4 | 15.6 – 25.2 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Dragon Mallet | 1.633 | 1.732 – 1.96 | 1.425 – 5.291 | 42 | 64% / 88% | 91,009 | 102.9 | 78.1 – 133.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Dragon Mallet | 2.272 | 2.265 – 2.438 | 1.885 – 3.073 | 102.2 | 34% / 89% | 100,646 | 113.8 | 90.1 – 145.2 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Dragon Mallet | 2.172 | 2.398 – 4.988 | 1.946 – 6.443 | 40.7 | 75% / 88% | 56,528 | 63.9 | 48.8 – 80.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Dragon Mallet | 5.025 | 4.954 – 5.296 | 4.159 – 6.02 | 96.2 | 57% / 19% | 16,177 | 18.3 | 14.5 – 23.6 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Dragon Mallet | 6.829 | 6.732 – 7.141 | 5.639 – 8.065 | 83 | 71% / 4% | 34,264 | 38.7 | 30.8 – 50.4 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Dragon Mallet | 3.224 | 3.197 – 3.403 | 2.683 – 3.826 | 56.9 | 39% / 88% | 62,368 | 70.5 | 56.7 – 91.3 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Dragon Mallet | 6.214 | 6.127 – 6.568 | 5.16 – 7.5 | 116.5 | 67% / 32% | 28,735 | 32.5 | 25.7 – 42 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Dragon Mallet | 1.851 | 1.956 – 2.183 | 1.615 – 6.666 | 42.7 | 74% / 22% | 19,621 | 22.2 | 16.6 – 28.8 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Dragon Mallet | 6.736 | 6.622 – 7.071 | 5.583 – 8.027 | 106.4 | 72% / 38% | 31,387 | 35.5 | 28 – 45.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Dragon Mallet | 2.59 | 2.875 – 5.761 | 2.329 – 7.434 | 44.8 | 78% / 25% | 27,093 | 30.6 | 23.3 – 39.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Dragon Mallet | 5.025 | 4.969 – 5.259 | 4.181 – 5.85 | 56.5 | 6% / 89% | 97,856 | 110.6 | 88.9 – 143.2 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Dragon Mallet | 4.249 | 4.205 – 4.46 | 3.533 – 5.002 | 62.7 | 47% / 26% | 19,208 | 21.7 | 17.5 – 28.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Dragon Mallet | 3.611 | 4.036 – 6.504 | 3.254 – 8.401 | 59.1 | 8% / 4% | 28,522 | 32.2 | 24.5 – 41.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Dragon Mallet | 2.994 | 3.343 – 5.108 | 2.696 – 6.603 | 53.9 | 68% / 22% | 20,642 | 23.3 | 17.9 – 30.1 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Dragon Mallet | 2.813 | 3.131 – 4.616 | 2.548 – 5.967 | 40.2 | 67% / 9% | 112,650 | 127.4 | 99.9 – 160.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Dragon Mallet | 2.426 | 2.556 – 2.836 | 2.102 – 6.732 | 35.8 | 71% / 25% | 28,964 | 32.8 | 25.4 – 42.7 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Dragon Mallet | 1.119 | 1.17 – 1.299 | 0.964 – 3.016 | 16.5 | 33% / 89% | 117,511 | 132.8 | 106.4 – 172.6 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Dragon Mallet | 2.369 | 2.486 – 2.744 | 2.054 – 6.949 | 35 | 67% / 4% | 36,663 | 41.5 | 32 – 54 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Dragon Mallet | 2.699 | 2.684 – 2.848 | 2.235 – 3.205 | 40.5 | 33% / 89% | 105,625 | 119.4 | 95.9 – 154.8 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Dragon Mallet | 4.923 | 4.867 – 5.135 | 4.049 – 5.711 | 40.3 | 6% / 33% | 31,057 | 35.1 | 28.2 – 46 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Dragon Mallet | 5.318 | 5.25 – 5.573 | 4.409 – 6.234 | 70.4 | 6% / 29% | 37,073 | 41.9 | 33.6 – 54.6 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Dragon Mallet | 1.787 | 1.87 – 2.071 | 1.547 – 4.813 | 25.1 | 55% / 9% | 121,337 | 137.2 | 108.8 – 177.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Dragon Mallet | 4.173 | 4.132 – 4.396 | 3.47 – 4.926 | 62.6 | 47% / 23% | 27,851 | 31.5 | 25.3 – 40.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Dragon Mallet | 6.19 | 6.116 – 6.475 | 5.138 – 7.233 | 65.5 | 63% / 51% | 58,936 | 66.6 | 53.6 – 86.6 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Dragon Mallet | 5.515 | 5.443 – 5.792 | 4.572 – 6.501 | 70.9 | 57% / 49% | 58,624 | 66.3 | 53.1 – 86.3 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Dragon Mallet | 2.481 | 2.752 – 6.175 | 2.223 – 7.982 | 32.4 | 75% / 53% | 61,961 | 70 | 53.8 – 89.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Dragon Mallet | 5.454 | 5.395 – 5.76 | 4.525 – 6.45 | 66.3 | 57% / 51% | 57,968 | 65.5 | 52.7 – 85.2 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Dragon Mallet | 6.342 | 6.251 – 6.637 | 5.25 – 7.459 | 78.2 | 67% / 45% | 53,988 | 61 | 48.7 – 79.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Dragon Mallet | 2.975 | 2.953 – 3.129 | 2.463 – 3.484 | 33.9 | 32% / 29% | 36,283 | 41 | 33 – 53.9 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Dragon Mallet | 3.907 | 3.871 – 4.109 | 3.236 – 4.584 | 44 | 48% / 9% | 105,294 | 119 | 95.6 – 154.2 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Dragon Mallet | 2.933 | 2.907 – 3.076 | 2.416 – 3.432 | 30.7 | 32% / 3% | 46,367 | 52.4 | 42.1 – 68.7 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Dragon Mallet | 1.979 | 1.953 – 2.063 | 1.615 – 2.302 | 14.6 | 21% / 27% | 39,007 | 44.1 | 35.7 – 57.9 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Dragon Mallet | 1.147 | 1.275 – 4.4 | 1.026 – 5.726 | 13.2 | 58% / 33% | 42,355 | 47.9 | 37.2 – 61.6 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Dragon Mallet | 5.673 | 5.615 – 5.947 | 4.721 – 6.672 | 61.5 | 65% / 29% | 37,324 | 42.2 | 33.9 – 54.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Dragon Mallet | 3.766 | 3.726 – 3.942 | 3.101 – 4.382 | 38.5 | 46% / 9% | 115,766 | 130.9 | 105 – 169.5 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Crush | Dragon Mallet | 3.678 | 3.645 – 3.854 | 3.032 – 4.29 | 35.6 | 41% / 31% | 42,813 | 48.4 | 38.9 – 63.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Dragon Mallet | 3.645 | 3.603 – 3.812 | 3.002 – 4.24 | 33.5 | 45% / 91% | 117,868 | 133.3 | 107.1 – 172.1 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Dragon Mallet | 5.076 | 5.013 – 5.299 | 4.195 – 5.901 | 50.2 | 57% / 35% | 60,652 | 68.6 | 55.1 – 89.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Dragon Mallet | 3.514 | 3.469 – 3.65 | 2.868 – 4.076 | 25.3 | 44% / 91% | 121,521 | 137.4 | 110.6 – 176.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Dragon Mallet | 0.351 | 0.388 – 3.494 | 0.311 – 4.617 | 1.6 | 51% / 41% | 47,536 | 53.7 | 43.2 – 69.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Dragon Mallet | 1.611 | 1.59 – 1.679 | 1.319 – 1.88 | 14.6 | 19% / 91% | 146,045 | 165.1 | 133.5 – 211.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Dragon Mallet | 2.281 | 2.236 – 2.369 | 1.855 – 2.646 | 5.5 | 31% / 92% | 127,458 | 144.1 | 116.3 – 185.3 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Dragon Mallet | 5.231 | 5.179 – 5.47 | 4.313 – 6.082 | 36.2 | 55% / 6% | 88,639 | 100.2 | 80.5 – 131.5 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Dragon Mallet | 5.186 | 5.136 – 5.461 | 4.319 – 6.1 | 58.3 | 55% / 58% | 85,989 | 97.2 | 78.2 – 126.3 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Dragon Mallet | 0.678 | 0.703 – 0.782 | 0.585 – 1.613 | 6.6 | 18% / 91% | 163,507 | 184.8 | 149.1 – 237.6 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | Dragon Mallet | 1.898 | 1.871 – 1.978 | 1.55 – 2.202 | 14.8 | 23% / 91% | 218,018 | 246.5 | 199.3 – 316.4 |  | 0.01 | Windy Plains |
| Baby Wurm | 79 | Crush | Dragon Mallet | 0.131 | 0.144 – 3.435 | 0.116 – 4.534 | 0.5 | 49% / 39% | 78,658 | 88.9 | 71.5 – 115.8 |  | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Crush | Dragon Mallet | 0.79 | 0.82 – 0.911 | 0.681 – 1.902 | 7.9 | 21% / 91% | 148,852 | 168.3 | 135.8 – 216.3 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Crush | Dragon Mallet | 4.319 | 4.739 – 5.583 | 3.87 – 7.279 | 43.7 | 69% / 58% | 77,265 | 87.3 | 69.2 – 113.2 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Dragon Mallet | 4.656 | 4.612 – 4.884 | 3.858 – 5.426 | 47.6 | 53% / 35% | 50,424 | 57 | 45.8 – 74.5 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Dragon Mallet | 1.328 | 1.31 – 1.385 | 1.081 – 1.541 | 8 | 17% / 92% | 189,527 | 214.3 | 173 – 275.3 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Dragon Mallet | 3.963 | 3.914 – 4.119 | 3.235 – 4.602 | 23.8 | 42% / 63% | 101,145 | 114.3 | 92.2 – 149.7 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Dragon Mallet | 4.337 | 4.275 – 4.504 | 3.538 – 5.031 | 26 | 5% / 75% | 152,277 | 172.2 | 138.6 – 225.1 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Dragon Mallet | 3.925 | 4.344 – 5.789 | 3.517 – 7.553 | 38.4 | 72% / 56% | 95,496 | 108 | 85.1 – 140 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Dragon Mallet | 0.774 | 0.801 – 0.887 | 0.666 – 1.435 | 4.6 | 16% / 92% | 106,725 | 120.7 | 97.2 – 155.2 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Dragon Mallet | 3.382 | 3.342 – 3.53 | 2.784 – 3.948 | 24.4 | 35% / 64% | 126,380 | 142.9 | 115.1 – 186.9 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Crush | Dragon Mallet | 4.522 | 4.466 – 4.693 | 3.708 – 5.239 | 33.9 | 51% / 37% | 81,760 | 92.4 | 74.3 – 121.4 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Crush | Dragon Mallet | 0.514 | 0.569 – 3.437 | 0.456 – 4.525 | 3.7 | 47% / 41% | 69,732 | 78.8 | 63.1 – 102.2 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Dragon Mallet | 2.27 | 2.24 – 2.365 | 1.853 – 2.637 | 14.6 | 26% / 42% | 83,676 | 94.6 | 76.5 – 124.2 |  | 0.01 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Dragon Mallet | 0.948 | 1.077 – 2.07 | 0.87 – 2.752 | 2.4 | 37% / 46% | 94,644 | 107 | 86.1 – 139.7 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Dragon Mallet | 0.678 | 0.699 – 0.766 | 0.584 – 1.057 | 2.2 | 14% / 92% | 205,424 | 232.2 | 187.1 – 298.8 |  | 1.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Dragon Mallet | 1.361 | 1.416 – 1.565 | 1.17 – 3.104 | 12.8 | 36% / 91% | 187,603 | 212.1 | 171.1 – 272.4 |  | 0.01 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Dragon Mallet | 0.857 | 0.845 – 0.895 | 0.697 – 0.997 | 5.5 | 11% / 92% | 245,171 | 277.2 | 223.6 – 356.4 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Crush | Dragon Mallet | 4.234 | 4.187 – 4.403 | 3.466 – 4.919 | 25.8 | 46% / 67% | 124,552 | 140.8 | 113.4 – 184.1 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Dragon Mallet | 2.517 | 2.475 – 2.622 | 2.055 – 2.92 | 14.8 | 27% / 66% | 149,218 | 168.7 | 136.4 – 221.5 |  | 0 | Windy Plains |
| Blood Imp | 86 | Crush | Dragon Mallet | 3.136 | 3.082 – 3.264 | 2.562 – 3.638 | 19.1 | 36% / 45% | 87,633 | 99.1 | 80.2 – 129.9 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Dragon Mallet | 2.092 | 2.06 – 2.181 | 1.706 – 2.427 | 12.2 | 27% / 92% | 205,571 | 232.4 | 187.8 – 297.4 |  | 3.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Dragon Mallet | 2 | 1.97 – 2.085 | 1.63 – 2.325 | 10.9 | 24% / 45% | 94,352 | 106.7 | 86.2 – 139.7 |  | 0.29 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Dragon Mallet | 1.757 | 1.731 – 1.833 | 1.431 – 2.042 | 9.3 | 21% / 43% | 95,347 | 107.8 | 87 – 141 |  | 0.01 | Bloodlands |
| Emerald Dragon | 88 | Crush | Dragon Mallet | 3.857 | 3.803 – 4.022 | 3.151 – 4.478 | 19.8 | 43% / 68% | 133,468 | 150.9 | 122.1 – 197.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Dragon Mallet | 1.675 | 1.651 – 1.747 | 1.363 – 1.944 | 7.7 | 2% / 44% | 100,231 | 113.3 | 91.5 – 148.2 |  | 0.55 | Bloodlands |
| Drowned Crewman | 89 | Crush | Dragon Mallet | 2.122 | 2.086 – 2.207 | 1.73 – 2.458 | 12.2 | 25% / 38% | 92,516 | 104.6 | 84.5 – 137.1 |  | 0.88 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Dragon Mallet | 3.119 | 3.067 – 3.247 | 2.546 – 3.618 | 14.4 | 35% / 68% | 144,599 | 163.5 | 132.2 – 214.6 |  | 0.01 | Bloodlands |
| Blood Summoner | 90 | Crush | Dragon Mallet | 1.89 | 1.858 – 1.962 | 1.539 – 2.191 | 8.7 | 26% / 92% | 228,416 | 258.2 | 208.5 – 331.5 |  | 6.14 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Dragon Mallet | 4.381 | 4.329 – 4.562 | 3.585 – 5.097 | 24.3 | 49% / 62% | 125,927 | 142.4 | 114.7 – 186.3 |  | 0.18 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Dragon Mallet | 3.305 | 3.238 – 3.421 | 2.686 – 3.834 | 4.5 | 38% / 74% | 142,417 | 161 | 129.9 – 210.7 |  | 0.01 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Dragon Mallet | 1.242 | 1.221 – 1.292 | 1.011 – 1.442 | 6.7 | 17% / 92% | 230,234 | 260.3 | 210.1 – 334.6 |  | 10.11 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Dragon Mallet | 1.965 | 1.939 – 2.049 | 1.605 – 2.292 | 10.5 | 24% / 4% | 99,906 | 113 | 91.3 – 147.8 |  | 2.1 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Dragon Mallet | 3.181 | 3.118 – 3.304 | 2.589 – 3.688 | 7.7 | 46% / 93% | 201,748 | 228.1 | 184.1 – 293.1 |  | 0.74 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Dragon Mallet | 3.919 | 3.856 – 4.086 | 3.201 – 4.547 | 20.2 | 48% / 44% | 110,100 | 124.5 | 100.7 – 163.2 |  | 2.66 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Dragon Mallet | 2.957 | 2.918 – 3.087 | 2.416 – 3.446 | 18 | 32% / 7% | 192,223 | 217.3 | 175.8 – 285.1 |  | 5.15 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Dragon Mallet | 0 | 0 – 2.261 | 0 – 2.966 | — | 34% / 57% |  |  | 96.4 – 160.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Dragon Mallet | 0.326 | 0.361 – 1.492 | 0.289 – 1.978 | 1.8 | 22% / 5% | 106,524 | 120.4 | 96.9 – 157.3 |  | 0.08 | Storm Valley |
| Storm Dragon | 92 | Crush | Dragon Mallet | 3.528 | 3.459 – 3.665 | 2.872 – 4.09 | 7.6 | 39% / 71% | 132,062 | 149.3 | 120.5 – 195.2 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Crush | Dragon Mallet | 0.99 | 0.976 – 1.032 | 0.805 – 1.149 | 5.7 | 13% / 92% | 174,394 | 197.2 | 159.1 – 253.5 |  | 0 | Storm Valley |
| Storm Fang | 92 | Crush | Dragon Mallet | 2.747 | 2.711 – 2.865 | 2.245 – 3.204 | 16.7 | 33% / 5% | 121,922 | 137.8 | 111.5 – 181 |  | 0.02 | Storm Valley |
| Storm Lynx | 92 | Crush | Dragon Mallet | 3.685 | 3.64 – 3.835 | 3.011 – 4.284 | 23.7 | 4% / 7% | 145,966 | 165 | 133.1 – 216 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Dragon Mallet | 3.539 | 3.49 – 3.69 | 2.891 – 4.109 | 20.4 | 39% / 68% | 167,867 | 189.8 | 153.5 – 248.8 |  | 4.92 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Dragon Mallet | 1.778 | 1.75 – 1.851 | 1.449 – 2.063 | 10.5 | 21% / 51% | 111,310 | 125.8 | 101.7 – 164.7 |  | 6.52 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Dragon Mallet | 1.606 | 1.583 – 1.675 | 1.309 – 1.868 | 10 | 19% / 46% | 102,386 | 115.8 | 93.5 – 151.5 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Dragon Mallet | 2.129 | 2.343 – 5.048 | 1.907 – 6.582 | 15.3 | 66% / 67% | 127,600 | 144.3 | 114.3 – 187.1 |  | 0.46 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Dragon Mallet | 0.394 | 0.435 – 1.809 | 0.349 – 2.393 | 2.8 | 28% / 92% | 202,546 | 229 | 184.3 – 292.1 |  | 8.86 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Dragon Mallet | 0.947 | 0.933 – 0.988 | 0.77 – 1.099 | 5.4 | 13% / 92% | 265,955 | 300.7 | 242.6 – 386.6 |  | 27.17 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Dragon Mallet | 1.687 | 1.656 – 1.754 | 1.372 – 1.957 | 6 | 21% / 5% | 100,515 | 113.6 | 91.7 – 148.6 |  | 0.15 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Dragon Mallet | 0.557 | 0.616 – 3.149 | 0.495 – 4.145 | 3.8 | 45% / 46% | 95,167 | 107.6 | 86.6 – 139.8 |  | 2.15 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Dragon Mallet | 1.073 | 1.185 – 4.567 | 0.955 – 5.973 | 7.1 | 6% / 67% | 129,518 | 146.4 | 116.4 – 189.7 |  | 0.71 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Dragon Mallet | 0.184 | 0.203 – 1.714 | 0.163 – 2.267 | 1.1 | 27% / 92% | 164,627 | 186.1 | 149.7 – 237.2 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Dragon Mallet | 1.514 | 1.486 – 1.575 | 1.231 – 1.756 | 5.5 | 19% / 48% | 123,591 | 139.7 | 112.7 – 182.8 |  | 3.16 | Drowned Abyss |
| Drowned One | 95 | Crush | Dragon Mallet | 1.68 | 1.656 – 1.752 | 1.367 – 1.949 | 7.2 | 23% / 92% | 253,627 | 286.7 | 231.4 – 368.6 |  | 12.81 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Dragon Mallet | 3.381 | 3.325 – 3.522 | 2.76 – 3.921 | 14.2 | 38% / 69% | 131,197 | 148.3 | 119.9 – 194.6 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Dragon Mallet | 1.672 | 1.641 – 1.739 | 1.36 – 1.94 | 5.8 | 23% / 92% | 221,589 | 250.5 | 202.1 – 322.1 |  | 11.81 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Dragon Mallet | 0.747 | 0.731 – 0.773 | 0.606 – 0.865 | 0.3 | 11% / 93% | 135,129 | 152.8 | 123.1 – 196.6 |  | 0.37 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Dragon 2H Crossbow | 0.303 | 0.29 – 0.346 | 0.229 – 1.545 | 454.2 | 93% / 2% | 24 | 0 | 0 – 0 | 537 Diamond Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Dragon 2H Crossbow | 0.303 | 0.29 – 0.347 | 0.229 – 1.719 | 454.8 | 93% / 2% | 20 | 0 | 0 – 0 | 536 Diamond Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Dragon 2H Crossbow | 0.302 | 0.288 – 0.345 | 0.228 – 1.887 | 452.6 | 93% / 2% | 9 | 0 | 0 – 0 | 539 Diamond Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Dragon 2H Crossbow | 0.559 | 0.537 – 0.632 | 0.428 – 1.617 | 419.5 | 92% / 3% | 82 | 0.1 | 0.1 – 0.1 | 572 Diamond Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Dragon 2H Crossbow | 0.572 | 0.548 – 0.649 | 0.435 – 1.771 | 428.6 | 92% / 3% | 43 | 0.1 | 0 – 0.1 | 563 Diamond Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Dragon 2H Crossbow | 0.675 | 0.648 – 0.759 | 0.522 – 1.648 | 405.3 | 92% / 4% | 102 | 0.1 | 0.1 – 0.2 | 587 Diamond Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Dragon 2H Crossbow | 0.83 | 0.797 – 0.936 | 0.638 – 1.986 | 415.1 | 92% / 4% | 54 | 0.1 | 0.1 – 0.1 | 577 Diamond Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Dragon 2H Crossbow | 0.674 | 0.65 – 0.762 | 0.521 – 1.621 | 404.3 | 9% / 6% | 303 | 0.3 | 0.3 – 0.5 | 588 Diamond Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Dragon 2H Crossbow | 0.878 | 0.855 – 0.987 | 0.681 – 1.684 | 376.5 | 9% / 6% | 200 | 0.2 | 0.2 – 0.3 | 616 Diamond Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Dragon 2H Crossbow | 0.788 | 0.764 – 0.893 | 0.612 – 1.771 | 393.9 | 87% / 8% | 388 | 0.4 | 0.3 – 0.6 | 598 Diamond Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Dragon 2H Crossbow | 1.366 | 1.336 – 1.485 | 1.113 – 1.887 | 256.1 | 87% / 9% | 548 | 0.6 | 0.5 – 0.8 | 739 Diamond Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Dragon 2H Crossbow | 0.984 | 0.956 – 1.103 | 0.762 – 1.701 | 369 | 89% / 7% | 397 | 0.5 | 0.3 – 0.6 | 624 Diamond Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Dragon 2H Crossbow | 0.933 | 0.901 – 1.054 | 0.724 – 1.972 | 399.9 | 9% / 7% | 212 | 0.2 | 0.2 – 0.3 | 592 Diamond Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Dragon 2H Crossbow | 1.401 | 1.363 – 1.559 | 1.13 – 2.169 | 323.2 | 87% / 9% | 596 | 0.7 | 0.5 – 0.9 | 670 Diamond Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Dragon 2H Crossbow | 1.121 | 1.086 – 1.258 | 0.9 – 1.863 | 336.5 | 83% / 16% | 2,647 | 3 | 2.3 – 4.1 | 657 Diamond Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Dragon 2H Crossbow | 1.245 | 1.219 – 1.365 | 1.01 – 1.856 | 266.7 | 75% / 14% | 4,048 | 4.6 | 3.5 – 6 | 728 Diamond Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Dragon 2H Crossbow | 1.351 | 1.321 – 1.48 | 1.096 – 1.932 | 270.2 | 86% / 11% | 1,482 | 1.7 | 1.3 – 2.2 | 724 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Dragon 2H Crossbow | 1.044 | 1.018 – 1.168 | 0.844 – 1.658 | 313.2 | 8% / 13% | 2,975 | 3.4 | 2.6 – 4.6 | 681 Diamond Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Dragon 2H Crossbow | 1.833 | 1.799 – 1.963 | 1.526 – 2.295 | 183.3 | 82% / 14% | 1,982 | 2.2 | 1.8 – 2.9 | 813 Diamond Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Dragon 2H Crossbow | 1.475 | 1.452 – 1.601 | 1.213 – 2.023 | 232.9 | 77% / 19% | 6,921 | 7.8 | 6.1 – 10.3 | 763 Diamond Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Dragon 2H Crossbow | 1.629 | 1.592 – 1.786 | 1.322 – 2.316 | 271.6 | 86% / 13% | 2,075 | 2.4 | 1.8 – 3.1 | 723 Diamond Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Dragon 2H Crossbow | 1.452 | 1.417 – 1.612 | 1.174 – 2.175 | 311.1 | 86% / 13% | 2,423 | 2.7 | 2.1 – 3.7 | 683 Diamond Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Dragon 2H Crossbow | 1.186 | 1.162 – 1.32 | 0.958 – 1.809 | 296.5 | 77% / 21% | 5,229 | 5.9 | 4.6 – 7.9 | 698 Diamond Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Dragon 2H Crossbow | 1.537 | 1.517 – 1.654 | 1.276 – 2.01 | 200.4 | 74% / 27% | 12,982 | 14.7 | 11.6 – 19.2 | 796 Diamond Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Dragon 2H Crossbow | 1.417 | 1.397 – 1.524 | 1.182 – 1.877 | 177.2 | 67% / 26% | 9,250 | 10.5 | 8.2 – 13.7 | 819 Diamond Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Dragon 2H Crossbow | 1.438 | 1.404 – 1.589 | 1.164 – 2.144 | 308.1 | 84% / 17% | 3,685 | 4.2 | 3.2 – 5.6 | 686 Diamond Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Dragon 2H Crossbow | 1.395 | 1.375 – 1.494 | 1.163 – 1.811 | 167.3 | 71% / 18% | 6,369 | 7.2 | 5.6 – 9.4 | 829 Diamond Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Dragon 2H Crossbow | 1.047 | 1.187 – 1.47 | 0.952 – 1.985 | 125.6 | 82% / 28% | 6,118 | 6.9 | 5.1 – 8.7 | 872 Diamond Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Dragon 2H Crossbow | 1.301 | 1.284 – 1.391 | 1.083 – 1.658 | 144.6 | 63% / 21% | 14,604 | 16.5 | 13.1 – 21.4 | 853 Diamond Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Dragon 2H Crossbow | 1.501 | 1.476 – 1.611 | 1.248 – 1.921 | 195.8 | 78% / 19% | 8,406 | 9.5 | 7.5 – 12.4 | 800 Diamond Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Dragon 2H Crossbow | 1.723 | 1.695 – 1.836 | 1.44 – 2.158 | 172.3 | 86% / 19% | 9,432 | 10.7 | 8.3 – 14 | 824 Diamond Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Dragon 2H Crossbow | 0.573 | 0.607 – 0.695 | 0.5 – 2.181 | 57.3 | 82% / 2% | 7,272 | 8.2 | 6 – 10.6 | 942 Diamond Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Dragon 2H Crossbow | 1.696 | 1.667 – 1.803 | 1.418 – 2.122 | 159 | 74% / 31% | 17,557 | 19.9 | 15.6 – 25.8 | 838 Diamond Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Dragon 2H Crossbow | 1.487 | 1.465 – 1.581 | 1.239 – 1.85 | 148.7 | 71% / 22% | 14,229 | 16.1 | 12.7 – 20.9 | 848 Diamond Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Dragon 2H Crossbow | 1.853 | 1.823 – 1.993 | 1.536 – 2.382 | 205.8 | 81% / 2% | 6,068 | 6.9 | 5.4 – 9 | 790 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Dragon 2H Crossbow | 1.596 | 1.567 – 1.712 | 1.328 – 2.04 | 184.2 | 74% / 3% | 11,772 | 13.3 | 10.5 – 17.4 | 812 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Dragon 2H Crossbow | 1.397 | 1.379 – 1.482 | 1.16 – 1.711 | 130.9 | 64% / 22% | 9,845 | 11.1 | 8.8 – 14.4 | 866 Diamond Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Dragon 2H Crossbow | 1.651 | 1.625 – 1.753 | 1.376 – 2.043 | 165.1 | 72% / 32% | 13,882 | 15.7 | 12.3 – 20.4 | 832 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Dragon 2H Crossbow | 1.748 | 1.718 – 1.859 | 1.462 – 2.181 | 158.9 | 7% / 25% | 15,506 | 17.5 | 13.8 – 22.8 | 838 Diamond Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Dragon 2H Crossbow | 1.59 | 1.574 – 1.663 | 1.324 – 1.852 | 58.2 | 65% / 44% | 26,060 | 29.5 | 23.7 – 38.3 | 941 Diamond Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Dragon 2H Crossbow | 1.585 | 1.56 – 1.662 | 1.306 – 1.879 | 89.7 | 6% / 43% | 27,451 | 31 | 24.6 – 40.2 | 909 Diamond Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Dragon 2H Crossbow | 1.521 | 1.495 – 1.615 | 1.269 – 1.875 | 163 | 73% / 23% | 13,659 | 15.4 | 12.1 – 20.1 | 834 Diamond Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Dragon 2H Crossbow | 1.604 | 1.583 – 1.703 | 1.333 – 1.96 | 133.7 | 67% / 38% | 25,085 | 28.4 | 22.4 – 36.7 | 864 Diamond Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Dragon 2H Crossbow | 0.555 | 0.586 – 0.679 | 0.483 – 1.782 | 66.7 | 72% / 34% | 25,675 | 29 | 21.4 – 37.3 | 932 Diamond Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Dragon 2H Crossbow | 1.918 | 1.888 – 2.047 | 1.598 – 2.417 | 164.4 | 78% / 25% | 8,893 | 10.1 | 7.9 – 13.1 | 832 Diamond Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Dragon 2H Crossbow | 0.786 | 0.883 – 1.523 | 0.709 – 2.019 | 65.5 | 82% / 22% | 9,522 | 10.8 | 8 – 13.8 | 933 Diamond Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Dragon 2H Crossbow | 1.416 | 1.402 – 1.497 | 1.177 – 1.733 | 111.8 | 58% / 35% | 15,423 | 17.4 | 13.8 – 22.5 | 886 Diamond Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Dragon 2H Crossbow | 1.628 | 1.607 – 1.727 | 1.352 – 1.97 | 128.5 | 74% / 23% | 14,948 | 16.9 | 13.4 – 21.9 | 869 Diamond Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Dragon 2H Crossbow | 0.519 | 0.55 – 0.635 | 0.453 – 1.61 | 55.6 | 7% / 24% | 22,328 | 25.2 | 18.9 – 32.8 | 943 Diamond Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Dragon 2H Crossbow | 1.587 | 1.567 – 1.678 | 1.318 – 1.914 | 113.3 | 63% / 45% | 31,721 | 35.9 | 28.3 – 46.3 | 884 Diamond Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Dragon 2H Crossbow | 0.445 | 0.47 – 0.526 | 0.387 – 1.417 | 36.1 | 56% / 28% | 18,756 | 21.2 | 16.3 – 27.6 | 963 Diamond Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Dragon 2H Crossbow | 1.522 | 1.503 – 1.615 | 1.264 – 1.853 | 126.8 | 69% / 25% | 16,077 | 18.2 | 14.4 – 23.5 | 871 Diamond Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Dragon 2H Crossbow | 0.418 | 0.443 – 0.5 | 0.364 – 1.317 | 38 | 53% / 29% | 31,364 | 35.5 | 27.2 – 46.1 | 961 Diamond Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Dragon 2H Crossbow | 1.264 | 1.252 – 1.324 | 1.053 – 1.485 | 58.3 | 52% / 33% | 24,494 | 27.7 | 22.3 – 36 | 940 Diamond Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Dragon 2H Crossbow | 1.369 | 1.351 – 1.441 | 1.131 – 1.639 | 91.3 | 53% / 4% | 31,260 | 35.3 | 28 – 45.7 | 907 Diamond Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Dragon 2H Crossbow | 1.101 | 1.092 – 1.173 | 0.917 – 1.378 | 118 | 46% / 41% | 40,937 | 46.3 | 36.6 – 59.8 | 880 Diamond Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Dragon 2H Crossbow | 1.222 | 1.208 – 1.282 | 1.011 – 1.459 | 79.7 | 52% / 31% | 23,307 | 26.4 | 21 – 34.4 | 919 Diamond Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Dragon 2H Crossbow | 0.577 | 0.574 – 0.612 | 0.478 – 0.689 | 43.2 | 23% / 27% | 27,529 | 31.1 | 25 – 40.7 | 956 Diamond Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Dragon 2H Crossbow | 0.605 | 0.641 – 0.729 | 0.528 – 2.122 | 51.9 | 76% / 29% | 23,690 | 26.8 | 19.8 – 34.6 | 947 Diamond Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Dragon 2H Crossbow | 1.287 | 1.268 – 1.388 | 1.071 – 1.76 | 193.1 | 6% / 34% | 27,601 | 31.2 | 24.5 – 40.8 | 803 Diamond Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Dragon 2H Crossbow | 0.987 | 1.103 – 1.839 | 0.89 – 2.412 | 61.7 | 81% / 29% | 14,512 | 16.4 | 12.4 – 21 | 937 Diamond Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Dragon 2H Crossbow | 1.469 | 1.449 – 1.552 | 1.215 – 1.779 | 93.8 | 65% / 29% | 27,857 | 31.5 | 25 – 40.6 | 904 Diamond Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Dragon 2H Crossbow | 1.263 | 1.251 – 1.328 | 1.049 – 1.494 | 51.2 | 47% / 56% | 56,613 | 64 | 51.4 – 83.5 | 948 Diamond Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Dragon 2H Crossbow | 1.746 | 1.726 – 1.844 | 1.448 – 2.103 | 102.7 | 64% / 33% | 17,411 | 19.7 | 15.6 – 25.4 | 895 Diamond Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Dragon 2H Crossbow | 0.852 | 0.847 – 0.904 | 0.712 – 1.029 | 53.2 | 33% / 44% | 47,871 | 54.1 | 43.5 – 70.6 | 946 Diamond Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Dragon 2H Crossbow | 0.489 | 0.516 – 0.574 | 0.426 – 1.657 | 37.6 | 67% / 3% | 30,717 | 34.7 | 26.4 – 45.2 | 962 Diamond Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Dragon 2H Crossbow | 1.308 | 1.293 – 1.378 | 1.084 – 1.547 | 68.8 | 5% / 54% | 52,322 | 59.1 | 47.5 – 77 | 930 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Dragon 2H Crossbow | 0.544 | 0.598 – 1.479 | 0.487 – 1.903 | 31.4 | 73% / 34% | 42,752 | 48.3 | 37 – 62 | 968 Diamond Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Dragon 2H Crossbow | 2.083 | 2.053 – 2.179 | 1.724 – 2.45 | 78.1 | 74% / 33% | 28,274 | 32 | 25.5 – 41.7 | 920 Diamond Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Dragon 2H Crossbow | 1.014 | 1.004 – 1.065 | 0.841 – 1.191 | 49.9 | 41% / 41% | 34,555 | 39.1 | 31.4 – 51 | 949 Diamond Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Dragon 2H Crossbow | 0.749 | 0.833 – 1.51 | 0.677 – 1.957 | 40.9 | 68% / 56% | 45,647 | 51.6 | 39.6 – 66.5 | 958 Diamond Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Dragon 2H Crossbow | 0.766 | 0.846 – 1.456 | 0.686 – 1.871 | 45.9 | 73% / 33% | 35,441 | 40.1 | 30.8 – 51.6 | 953 Diamond Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Dragon 2H Crossbow | 1.299 | 1.433 – 1.822 | 1.165 – 2.361 | 61.9 | 77% / 41% | 40,506 | 45.8 | 35.6 – 59 | 937 Diamond Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Dragon 2H Crossbow | 0.622 | 0.653 – 0.721 | 0.54 – 1.619 | 30.6 | 63% / 35% | 45,037 | 50.9 | 40.2 – 66.5 | 969 Diamond Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Dragon 2H Crossbow | 0.622 | 0.654 – 0.721 | 0.539 – 1.803 | 30.6 | 59% / 38% | 39,505 | 44.7 | 34.7 – 58.3 | 969 Diamond Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Dragon 2H Crossbow | 0.596 | 0.626 – 0.691 | 0.517 – 1.642 | 29.3 | 58% / 53% | 54,521 | 61.6 | 48.5 – 80.5 | 970 Diamond Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Dragon 2H Crossbow | 1.626 | 1.605 – 1.706 | 1.344 – 1.938 | 81.3 | 58% / 38% | 35,025 | 39.6 | 31.5 – 51.6 | 917 Diamond Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Dragon 2H Crossbow | 0.685 | 0.676 – 0.716 | 0.564 – 0.801 | 18.7 | 31% / 51% | 54,723 | 61.9 | 50.1 – 81.2 | 981 Diamond Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Dragon 2H Crossbow | 0.759 | 0.753 – 0.799 | 0.628 – 0.895 | 33.5 | 31% / 45% | 66,744 | 75.5 | 60.6 – 99 | 966 Diamond Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Dragon 2H Crossbow | 0.729 | 0.767 – 0.851 | 0.632 – 2.143 | 34.1 | 71% / 38% | 42,146 | 47.6 | 36.9 – 62.1 | 965 Diamond Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Dragon 2H Crossbow | 1.36 | 1.341 – 1.42 | 1.127 – 1.583 | 68 | 56% / 36% | 46,842 | 53 | 42.5 – 68.9 | 931 Diamond Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Dragon 2H Crossbow | 0.956 | 0.949 – 1.005 | 0.79 – 1.119 | 33.7 | 35% / 65% | 85,816 | 97 | 78 – 127.4 | 966 Diamond Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Dragon 2H Crossbow | 1.202 | 1.19 – 1.262 | 0.998 – 1.417 | 51.5 | 45% / 61% | 82,106 | 92.8 | 74.6 – 121 | 948 Diamond Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Dragon 2H Crossbow | 0.426 | 0.474 – 1.319 | 0.382 – 1.702 | 18.5 | 58% / 66% | 87,020 | 98.4 | 76.5 – 126.7 | 981 Diamond Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Dragon 2H Crossbow | 1.201 | 1.19 – 1.262 | 0.996 – 1.414 | 48.7 | 45% / 62% | 79,789 | 90.2 | 72.5 – 117.8 | 950 Diamond Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Dragon 2H Crossbow | 1.08 | 1.07 – 1.136 | 0.894 – 1.267 | 44.4 | 4% / 61% | 83,059 | 93.9 | 75.4 – 122.9 | 955 Diamond Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Dragon 2H Crossbow | 0.997 | 0.988 – 1.044 | 0.823 – 1.165 | 37.9 | 41% / 44% | 60,825 | 68.8 | 55.2 – 90.2 | 961 Diamond Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Dragon 2H Crossbow | 1.894 | 1.869 – 1.983 | 1.57 – 2.218 | 71 | 68% / 44% | 41,202 | 46.6 | 37.3 – 60.6 | 928 Diamond Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Dragon 2H Crossbow | 0.983 | 0.974 – 1.03 | 0.81 – 1.145 | 34.3 | 41% / 46% | 77,553 | 87.7 | 70.4 – 115.1 | 965 Diamond Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Dragon 2H Crossbow | 0.671 | 0.662 – 0.7 | 0.549 – 0.78 | 16.5 | 28% / 41% | 65,342 | 73.9 | 59.8 – 97 | 983 Diamond Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Dragon 2H Crossbow | 0.199 | 0.22 – 1.063 | 0.177 – 1.395 | 7.7 | 53% / 53% | 73,429 | 83 | 64.9 – 106.8 | 992 Diamond Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Dragon 2H Crossbow | 1.298 | 1.286 – 1.364 | 1.075 – 1.52 | 46.9 | 55% / 41% | 57,948 | 65.5 | 52.6 – 85.7 | 952 Diamond Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Dragon 2H Crossbow | 1.874 | 1.854 – 1.96 | 1.557 – 2.188 | 63.9 | 66% / 46% | 47,482 | 53.7 | 43.2 – 69.7 | 935 Diamond Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Dragon 2H Crossbow | 0.869 | 0.861 – 0.912 | 0.717 – 1.014 | 28 | 36% / 49% | 75,172 | 85 | 68.4 – 111.2 | 971 Diamond Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Dragon 2H Crossbow | 1.849 | 1.829 – 1.935 | 1.539 – 2.153 | 56.6 | 66% / 47% | 50,042 | 56.6 | 45.5 – 73.6 | 942 Diamond Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Dragon 2H Crossbow | 1.054 | 1.041 – 1.1 | 0.868 – 1.225 | 34.7 | 44% / 49% | 93,937 | 106.2 | 85.3 – 139.4 | 965 Diamond Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Dragon 2H Crossbow | 1.836 | 1.809 – 1.907 | 1.504 – 2.124 | 44.1 | 65% / 48% | 53,219 | 60.2 | 48.3 – 78.8 | 955 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Dragon 2H Crossbow | 0.035 | 0.039 – 0.828 | 0.031 – 1.09 | 0.5 | 46% / 61% | 76,027 | 86 | 69.1 – 112.1 | 1,000 Diamond Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Dragon 2H Crossbow | 1.091 | 1.082 – 1.144 | 0.899 – 1.277 | 33.1 | 38% / 56% | 73,804 | 83.4 | 67.1 – 109.5 | 966 Diamond Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Dragon 2H Crossbow | 1.451 | 1.424 – 1.508 | 1.183 – 1.681 | 11.6 | 55% / 62% | 71,562 | 80.9 | 65.4 – 106 | 988 Diamond Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Dragon 2H Crossbow | 0.721 | 0.712 – 0.752 | 0.589 – 0.841 | 16.6 | 28% / 71% | 116,584 | 131.8 | 106.6 – 173.1 | 983 Diamond Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Dragon 2H Crossbow | 1.243 | 1.231 – 1.302 | 1.03 – 1.447 | 46.6 | 47% / 68% | 111,690 | 126.3 | 101.4 – 165.2 | 952 Diamond Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Dragon 2H Crossbow | 0.431 | 0.449 – 0.497 | 0.371 – 1.109 | 13.9 | 36% / 58% | 86,713 | 98 | 78.8 – 128 | 986 Diamond Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Dragon 2H Crossbow | 1.839 | 1.819 – 1.922 | 1.522 – 2.136 | 48 | 67% / 57% | 111,219 | 125.7 | 101 – 164.3 | 951 Diamond Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Dragon 2H Crossbow | 0.004 | 0.004 – 0.812 | 0.003 – 1.065 | 0.1 | 43% / 59% | 127,896 | 144.6 | 116.2 – 188.7 | 1,000 Diamond Bolts | 1.89 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Dragon 2H Crossbow | 0.487 | 0.508 – 0.564 | 0.42 – 1.26 | 16.2 | 42% / 55% | 75,701 | 85.6 | 68.6 – 111.7 | 984 Diamond Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Dragon 2H Crossbow | 0.979 | 1.077 – 1.354 | 0.877 – 1.763 | 33 | 62% / 67% | 99,085 | 112 | 89.4 – 145.5 | 966 Diamond Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Dragon 2H Crossbow | 0.626 | 0.621 – 0.657 | 0.516 – 0.732 | 21.4 | 26% / 54% | 86,278 | 97.5 | 78.8 – 127.8 | 978 Diamond Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Dragon 2H Crossbow | 0.924 | 0.911 – 0.963 | 0.755 – 1.076 | 18.5 | 33% / 6% | 104,914 | 118.6 | 96 – 155.6 | 981 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Dragon 2H Crossbow | 0.807 | 0.796 – 0.841 | 0.659 – 0.937 | 16.1 | 32% / 71% | 125,430 | 141.8 | 114.7 – 186.2 | 984 Diamond Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Dragon 2H Crossbow | 0.856 | 0.843 – 0.892 | 0.699 – 0.994 | 17.1 | 37% / 8% | 178,654 | 202 | 163.4 – 265.1 | 983 Diamond Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Dragon 2H Crossbow | 0.622 | 0.685 – 0.992 | 0.557 – 1.292 | 20.3 | 44% / 66% | 125,771 | 142.2 | 114 – 185 | 979 Diamond Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Dragon 2H Crossbow | 0.501 | 0.52 – 0.577 | 0.431 – 1.003 | 10 | 32% / 61% | 33,861 | 38.3 | 30.9 – 50 | 990 Diamond Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Dragon 2H Crossbow | 0.947 | 0.935 – 0.985 | 0.773 – 1.101 | 22.7 | 37% / 74% | 157,794 | 178.4 | 143.9 – 233.6 | 977 Diamond Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Dragon 2H Crossbow | 0.586 | 0.578 – 0.612 | 0.48 – 0.684 | 14.6 | 25% / 56% | 136,714 | 154.6 | 125 – 202.9 | 985 Diamond Bolts | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Dragon 2H Crossbow | 0.066 | 0.073 – 0.802 | 0.059 – 1.056 | 1.6 | 41% / 61% | 110,805 | 125.3 | 100.8 – 162.8 | 998 Diamond Bolts | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Dragon 2H Crossbow | 0.542 | 0.532 – 0.564 | 0.442 – 0.628 | 11.6 | 23% / 61% | 132,212 | 149.5 | 120.8 – 195.8 | 988 Diamond Bolts | 1.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Dragon 2H Crossbow | 0.263 | 0.296 – 0.699 | 0.24 – 0.915 | 2.2 | 46% / 63% | 139,266 | 157.4 | 126.7 – 205.6 | 998 Diamond Bolts | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Dragon 2H Crossbow | 0.458 | 0.473 – 0.52 | 0.394 – 0.756 | 5 | 28% / 68% | 129,175 | 146 | 117.7 – 191.1 | 995 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Dragon 2H Crossbow | 0.717 | 0.746 – 0.825 | 0.619 – 1.777 | 22.4 | 59% / 56% | 98,311 | 111.2 | 88.7 – 145.1 | 977 Diamond Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Dragon 2H Crossbow | 1.275 | 1.257 – 1.324 | 1.04 – 1.478 | 27.3 | 46% / 62% | 139,566 | 157.8 | 127 – 206.3 | 972 Diamond Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Dragon 2H Crossbow | 0.554 | 0.546 – 0.578 | 0.452 – 0.645 | 11.2 | 22% / 75% | 154,808 | 175 | 141.4 – 229.2 | 988 Diamond Bolts | 0.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Dragon 2H Crossbow | 1.715 | 1.683 – 1.778 | 1.397 – 1.987 | 33.6 | 7% / 73% | 176,325 | 199.3 | 160.2 – 261.7 | 966 Diamond Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Dragon 2H Crossbow | 0.391 | 0.386 – 0.408 | 0.318 – 0.455 | 7.9 | 17% / 63% | 133,406 | 150.8 | 121.8 – 197.2 | 992 Diamond Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Dragon 2H Crossbow | 1.347 | 1.331 – 1.399 | 1.101 – 1.563 | 26.1 | 5% / 63% | 119,221 | 134.8 | 108.5 – 176.2 | 973 Diamond Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Dragon 2H Crossbow | 0.471 | 0.464 – 0.491 | 0.383 – 0.546 | 8.6 | 21% / 64% | 143,319 | 162 | 130.8 – 211.8 | 991 Diamond Bolts | 2.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Dragon 2H Crossbow | 0.59 | 0.581 – 0.616 | 0.481 – 0.686 | 10.4 | 27% / 6% | 145,115 | 164.1 | 132.5 – 214.7 | 989 Diamond Bolts | 1.16 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Dragon 2H Crossbow | 0.502 | 0.495 – 0.523 | 0.408 – 0.583 | 8.6 | 21% / 77% | 163,278 | 184.6 | 149.1 – 241.3 | 991 Diamond Bolts | 0.89 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Dragon 2H Crossbow | 0.569 | 0.56 – 0.591 | 0.464 – 0.66 | 8.8 | 26% / 61% | 150,603 | 170.3 | 137.5 – 222.6 | 991 Diamond Bolts | 3.56 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Dragon 2H Crossbow | 0.706 | 0.694 – 0.735 | 0.576 – 0.819 | 13.5 | 32% / 57% | 146,423 | 165.5 | 133.8 – 217.1 | 986 Diamond Bolts | 4.35 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Dragon 2H Crossbow | 0.628 | 0.619 – 0.654 | 0.512 – 0.729 | 9.7 | 26% / 75% | 172,109 | 194.6 | 157.2 – 254.6 | 990 Diamond Bolts | 1.02 | Bloodlands |
| Blood Summoner | 90 | Powerful | Dragon 2H Crossbow | 1.235 | 1.216 – 1.287 | 1.009 – 1.433 | 19 | 48% / 65% | 138,342 | 156.4 | 126.6 – 205.1 | 981 Diamond Bolts | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Dragon 2H Crossbow | 0.483 | 0.476 – 0.503 | 0.393 – 0.56 | 8.9 | 2% / 71% | 157,747 | 178.3 | 144 – 233.2 | 991 Diamond Bolts | 2.45 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Dragon 2H Crossbow | 0.423 | 0.414 – 0.437 | 0.343 – 0.491 | 1.9 | 18% / 8% | 167,482 | 189.3 | 152.7 – 247.3 | 998 Diamond Bolts | 1.06 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Dragon 2H Crossbow | 0.854 | 0.842 – 0.89 | 0.697 – 0.992 | 15.2 | 33% / 63% | 135,052 | 152.7 | 123.5 – 200.5 | 984 Diamond Bolts | 0.42 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Dragon 2H Crossbow | 0.67 | 0.658 – 0.697 | 0.546 – 0.776 | 12 | 31% / 58% | 156,114 | 176.5 | 142.6 – 231.3 | 988 Diamond Bolts | 7.08 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Dragon 2H Crossbow | 1.045 | 1.025 – 1.085 | 0.851 – 1.211 | 8.5 | 42% / 71% | 133,273 | 150.7 | 121.7 – 196.9 | 991 Diamond Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Dragon 2H Crossbow | 0.767 | 0.755 – 0.799 | 0.626 – 0.89 | 13.2 | 36% / 58% | 157,761 | 178.4 | 144.2 – 233.9 | 987 Diamond Bolts | 7.71 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Dragon 2H Crossbow | 0.598 | 0.59 – 0.624 | 0.488 – 0.697 | 12.1 | 24% / 76% | 227,052 | 256.7 | 207.4 – 336.4 | 988 Diamond Bolts | 12.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Dragon 2H Crossbow | 0 | 0 – 0.528 | 0 – 0.693 | — | 31% / 71% |  |  | 129.3 – 214.9 | 0 Diamond Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Dragon 2H Crossbow | 0.05 | 0.056 – 0.351 | 0.044 – 0.464 | 0.9 | 19% / 66% | 153,062 | 173.1 | 139.2 – 226 | 999 Diamond Bolts | 1.93 | Storm Valley |
| Storm Dragon | 92 | Powerful | Dragon 2H Crossbow | 0.455 | 0.446 – 0.471 | 0.369 – 0.527 | 3.2 | 19% / 78% | 157,845 | 178.4 | 143.9 – 233.3 | 997 Diamond Bolts | 0.32 | Storm Valley |
| Storm Elemental | 92 | Powerful | Dragon 2H Crossbow | 0.7 | 0.69 – 0.73 | 0.571 – 0.813 | 13.5 | 26% / 67% | 109,710 | 124 | 100.3 – 162.7 | 986 Diamond Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Dragon 2H Crossbow | 0.35 | 0.345 – 0.365 | 0.285 – 0.407 | 7.1 | 16% / 66% | 174,821 | 197.6 | 159.5 – 258.4 | 993 Diamond Bolts | 1.9 | Storm Valley |
| Storm Lynx | 92 | Powerful | Dragon 2H Crossbow | 0.479 | 0.472 – 0.5 | 0.39 – 0.558 | 10.3 | 19% / 78% | 176,543 | 199.6 | 161.2 – 261.2 | 990 Diamond Bolts | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Dragon 2H Crossbow | 0.373 | 0.368 – 0.389 | 0.304 – 0.434 | 7.2 | 15% / 75% | 202,308 | 228.7 | 184.6 – 299.1 | 993 Diamond Bolts | 11.6 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Dragon 2H Crossbow | 0.415 | 0.409 – 0.433 | 0.338 – 0.481 | 8.2 | 19% / 67% | 158,138 | 178.8 | 144.3 – 233.7 | 992 Diamond Bolts | 16.3 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Dragon 2H Crossbow | 0.543 | 0.535 – 0.566 | 0.443 – 0.63 | 11.2 | 24% / 63% | 149,086 | 168.6 | 136.2 – 220.7 | 988 Diamond Bolts | 0.65 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Dragon 2H Crossbow | 0.292 | 0.323 – 0.839 | 0.26 – 1.104 | 7 | 4% / 76% | 155,750 | 176.1 | 142 – 229.5 | 993 Diamond Bolts | 3.18 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Dragon 2H Crossbow | 0.375 | 0.414 – 1.147 | 0.334 – 1.51 | 8.8 | 51% / 64% | 122,476 | 138.5 | 110.9 – 179.9 | 991 Diamond Bolts | 0.44 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Dragon 2H Crossbow | 0.669 | 0.66 – 0.698 | 0.546 – 0.78 | 12.6 | 25% / 68% | 170,127 | 192.3 | 155.4 – 252.1 | 987 Diamond Bolts | 5.17 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Dragon 2H Crossbow | 0.397 | 0.39 – 0.412 | 0.323 – 0.461 | 4.7 | 18% / 67% | 143,500 | 162.2 | 130.9 – 212.3 | 995 Diamond Bolts | 1.95 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Dragon 2H Crossbow | 0.078 | 0.086 – 0.737 | 0.069 – 0.973 | 1.8 | 4% / 64% | 142,482 | 161.1 | 129.6 – 209.6 | 998 Diamond Bolts | 6.58 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Dragon 2H Crossbow | 0.168 | 0.185 – 1.029 | 0.149 – 1.355 | 3.7 | 5% / 74% | 154,270 | 174.4 | 140.1 – 226.5 | 996 Diamond Bolts | 3.64 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Dragon 2H Crossbow | 0.228 | 0.252 – 1.099 | 0.203 – 1.446 | 4.6 | 5% / 65% | 101,199 | 114.4 | 92 – 148.7 | 995 Diamond Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Dragon 2H Crossbow | 0.508 | 0.5 – 0.528 | 0.413 – 0.59 | 6.2 | 24% / 64% | 176,790 | 199.9 | 161.3 – 261.4 | 994 Diamond Bolts | 8.88 | Drowned Abyss |
| Drowned One | 95 | Powerful | Dragon 2H Crossbow | 1.122 | 1.102 – 1.167 | 0.917 – 1.302 | 16 | 43% / 68% | 160,929 | 181.9 | 147.2 – 238.9 | 984 Diamond Bolts | 1.09 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Dragon 2H Crossbow | 0.357 | 0.35 – 0.372 | 0.29 – 0.414 | 5 | 15% / 76% | 156,575 | 177 | 142.8 – 231.6 | 995 Diamond Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Dragon 2H Crossbow | 1.11 | 1.089 – 1.154 | 0.905 – 1.286 | 12.8 | 43% / 68% | 142,041 | 160.6 | 129.8 – 210.5 | 987 Diamond Bolts | 1.2 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Dragon 2H Crossbow | 0.545 | 0.533 – 0.564 | 0.443 – 0.632 | 0.9 | 22% / 74% | 93,878 | 106.1 | 85.5 – 138.6 | 999 Diamond Bolts | 0 | Kraken's Domain (dungeon) |

### Mốc 90

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Dragonrune Greatsword | 0.722 | 0.692 – 0.833 | 0.544 – 4.829 | 464.3 | 94% / 1% | 8 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragonrune Greatsword | 0.725 | 0.695 – 0.837 | 0.545 – 5.293 | 466.1 | 94% / 1% | 5 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragonrune Greatsword | 0.726 | 0.696 – 0.838 | 0.546 – 4.304 | 466.6 | 93% / 18% | 259 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragonrune Greatsword | 1.366 | 1.306 – 1.558 | 1.036 – 4.993 | 439.1 | 93% / 2% | 29 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragonrune Greatsword | 1.402 | 1.34 – 1.603 | 1.061 – 5.409 | 450.7 | 94% / 2% | 12 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragonrune Greatsword | 1.685 | 1.612 – 1.915 | 1.279 – 5.056 | 433.3 | 93% / 2% | 35 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragonrune Greatsword | 1.937 | 1.86 – 2.184 | 1.488 – 4.598 | 415.1 | 91% / 37% | 1,337 | 1.4 | 1.1 – 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragonrune Greatsword | 1.683 | 1.613 – 1.916 | 1.278 – 4.95 | 432.9 | 92% / 3% | 122 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragonrune Greatsword | 2.26 | 2.169 – 2.548 | 1.731 – 5.148 | 415 | 92% / 3% | 68 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragonrune Greatsword | 2.002 | 1.92 – 2.274 | 1.524 – 5.494 | 429.1 | 92% / 5% | 132 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragonrune Greatsword | 3.91 | 3.794 – 4.278 | 3.128 – 5.652 | 314.2 | 91% / 4% | 188 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragonrune Greatsword | 2.474 | 2.388 – 2.792 | 1.922 – 5.178 | 397.6 | 91% / 4% | 146 | 0.2 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragonrune Greatsword | 2.147 | 2.078 – 2.431 | 1.667 – 4.541 | 394.4 | 87% / 62% | 4,482 | 4.8 | 3.7 – 6.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragonrune Greatsword | 3.352 | 3.252 – 3.717 | 2.698 – 5.021 | 331.5 | 86% / 69% | 8,369 | 9 | 6.9 – 12.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragonrune Greatsword | 2.992 | 2.902 – 3.371 | 2.32 – 5.704 | 384.6 | 9% / 9% | 866 | 0.9 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragonrune Greatsword | 3.829 | 3.711 – 4.275 | 2.997 – 6.027 | 351.6 | 9% / 9% | 1,349 | 1.4 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragonrune Greatsword | 3.854 | 3.74 – 4.266 | 3.071 – 5.771 | 330.3 | 9% / 6% | 519 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragonrune Greatsword | 2.855 | 2.775 – 3.216 | 2.237 – 5.145 | 367.1 | 86% / 7% | 1,066 | 1.1 | 0.9 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragonrune Greatsword | 4.265 | 4.184 – 4.562 | 3.55 – 5.309 | 182.8 | 8% / 78% | 17,927 | 19.3 | 15.2 – 25.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragonrune Greatsword | 4.471 | 4.374 – 4.91 | 3.624 – 6.422 | 302.5 | 88% / 12% | 2,635 | 2.8 | 2.2 – 3.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragonrune Greatsword | 3.561 | 3.491 – 3.878 | 2.904 – 5.092 | 254.3 | 78% / 78% | 18,712 | 20.2 | 15.7 – 26.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragonrune Greatsword | 3.196 | 3.132 – 3.54 | 2.576 – 4.747 | 293.5 | 78% / 78% | 21,894 | 23.6 | 18.3 – 31.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragonrune Greatsword | 3.382 | 3.286 – 3.801 | 2.646 – 5.766 | 362.4 | 88% / 13% | 2,082 | 2.2 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragonrune Greatsword | 4.801 | 4.694 – 5.226 | 3.893 – 6.716 | 268.4 | 87% / 15% | 4,882 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragonrune Greatsword | 4.901 | 4.79 – 5.326 | 3.985 – 6.777 | 262.6 | 87% / 16% | 3,680 | 4 | 3.1 – 5.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragonrune Greatsword | 2.983 | 2.914 – 3.285 | 2.417 – 4.635 | 273.9 | 75% / 82% | 25,740 | 27.7 | 21.6 – 36.7 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragonrune Greatsword | 4.441 | 4.374 – 4.819 | 3.654 – 6.052 | 228.4 | 81% / 1% | 2,456 | 2.6 | 2.1 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragonrune Greatsword | 3.69 | 4.103 – 4.721 | 3.318 – 6.136 | 189.8 | 89% / 16% | 2,398 | 2.6 | 1.9 – 3.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragonrune Greatsword | 4.467 | 4.397 – 4.821 | 3.694 – 5.84 | 212.7 | 77% / 11% | 5,625 | 6.1 | 4.8 – 7.9 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragonrune Greatsword | 4.286 | 4.21 – 4.66 | 3.521 – 6.054 | 239.6 | 83% / 11% | 3,773 | 4.1 | 3.2 – 5.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragonrune Greatsword | 5.047 | 4.96 – 5.419 | 4.168 – 6.467 | 216.3 | 86% / 11% | 4,237 | 4.6 | 3.6 – 6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragonrune Greatsword | 1.186 | 1.258 – 1.449 | 1.036 – 4.522 | 50.8 | 7% / 84% | 39,893 | 43 | 31.7 – 55.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragonrune Greatsword | 5.458 | 5.357 – 5.87 | 4.5 – 7.103 | 219.3 | 87% / 19% | 7,705 | 8.3 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragonrune Greatsword | 4.569 | 4.494 – 4.907 | 3.8 – 5.865 | 195.8 | 76% / 12% | 5,844 | 6.3 | 5 – 8.2 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragonrune Greatsword | 3.834 | 3.764 – 4.111 | 3.192 – 4.885 | 182.6 | 69% / 84% | 33,507 | 36.1 | 28.4 – 47.1 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragonrune Greatsword | 5 | 4.899 – 5.422 | 4.088 – 6.855 | 247.2 | 87% / 18% | 5,095 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragonrune Greatsword | 4.691 | 4.602 – 5.04 | 3.901 – 6.034 | 188.5 | 78% / 12% | 3,920 | 4.2 | 3.3 – 5.5 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragonrune Greatsword | 5.269 | 5.165 – 5.693 | 4.338 – 6.959 | 225.8 | 86% / 19% | 6,129 | 6.6 | 5.2 – 8.7 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragonrune Greatsword | 3.822 | 3.764 – 4.073 | 3.185 – 4.8 | 148.9 | 65% / 86% | 69,164 | 74.5 | 58.8 – 96.3 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragonrune Greatsword | 6.178 | 6.064 – 6.459 | 5.095 – 7.248 | 96.9 | 84% / 27% | 11,985 | 12.9 | 10.2 – 16.6 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragonrune Greatsword | 6.115 | 6.009 – 6.481 | 5.096 – 7.414 | 148.3 | 82% / 24% | 11,466 | 12.4 | 9.8 – 16.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragonrune Greatsword | 4.509 | 4.439 – 4.859 | 3.738 – 5.91 | 207 | 78% / 12% | 5,695 | 6.1 | 4.8 – 8 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragonrune Greatsword | 5.626 | 5.533 – 6.034 | 4.67 – 7.059 | 200.9 | 84% / 21% | 10,329 | 11.1 | 8.8 – 14.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragonrune Greatsword | 1.637 | 1.711 – 2.149 | 1.42 – 5.74 | 84.2 | 86% / 2% | 12,117 | 13.1 | 9.1 – 16.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragonrune Greatsword | 3.711 | 3.664 – 3.944 | 3.084 – 4.564 | 136.3 | 61% / 86% | 40,294 | 43.4 | 34.4 – 55.8 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragonrune Greatsword | 3.148 | 3.55 – 4.656 | 2.848 – 6.119 | 112.4 | 85% / 13% | 4,378 | 4.7 | 3.5 – 6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragonrune Greatsword | 5.703 | 5.596 – 6.114 | 4.747 – 7.161 | 192.9 | 85% / 21% | 6,656 | 7.2 | 5.6 – 9.4 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragonrune Greatsword | 5.055 | 4.977 – 5.381 | 4.223 – 6.301 | 171 | 8% / 13% | 6,906 | 7.4 | 5.8 – 9.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragonrune Greatsword | 1.416 | 1.498 – 1.78 | 1.231 – 5.05 | 65 | 75% / 13% | 9,842 | 10.6 | 7.7 – 13.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragonrune Greatsword | 5.773 | 5.674 – 6.162 | 4.815 – 7.147 | 176.7 | 83% / 27% | 14,446 | 15.6 | 12.2 – 20.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragonrune Greatsword | 1.478 | 1.566 – 1.78 | 1.291 – 5.301 | 51.4 | 73% / 15% | 8,078 | 8.7 | 6.4 – 11.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragonrune Greatsword | 4.783 | 4.709 – 5.084 | 3.995 – 5.921 | 170.8 | 74% / 14% | 6,817 | 7.3 | 5.7 – 9.6 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragonrune Greatsword | 1.43 | 1.515 – 1.733 | 1.248 – 5.086 | 55.7 | 71% / 15% | 13,532 | 14.6 | 10.8 – 18.8 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragonrune Greatsword | 5.677 | 5.574 – 5.96 | 4.691 – 6.787 | 112.3 | 79% / 17% | 9,877 | 10.6 | 8.4 – 13.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragonrune Greatsword | 5.884 | 5.793 – 6.251 | 4.909 – 7.288 | 168.1 | 84% / 24% | 13,842 | 14.9 | 11.6 – 19.5 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragonrune Greatsword | 4.696 | 4.622 – 5.081 | 3.879 – 6.365 | 215.6 | 78% / 25% | 17,961 | 19.4 | 15.2 – 25.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragonrune Greatsword | 4.736 | 4.678 – 5.029 | 3.935 – 5.822 | 132.4 | 71% / 16% | 9,686 | 10.4 | 8.3 – 13.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragonrune Greatsword | 2.236 | 2.212 – 2.378 | 1.857 – 2.764 | 71.9 | 32% / 16% | 13,221 | 14.2 | 11.4 – 18.6 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragonrune Greatsword | 1.08 | 1.146 – 1.31 | 0.941 – 3.83 | 39.7 | 57% / 87% | 86,938 | 93.7 | 70.8 – 121.5 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragonrune Greatsword | 2.647 | 2.61 – 2.852 | 2.21 – 3.685 | 170.2 | 52% / 88% | 88,578 | 95.5 | 74.5 – 121 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragonrune Greatsword | 2.042 | 2.279 – 3.95 | 1.839 – 5.128 | 54.7 | 72% / 87% | 53,060 | 57.2 | 43.5 – 73.1 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragonrune Greatsword | 4.879 | 4.817 – 5.181 | 4.05 – 5.933 | 133.5 | 71% / 15% | 12,064 | 13 | 10.3 – 16.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragonrune Greatsword | 6.12 | 6.017 – 6.425 | 5.073 – 7.279 | 106.3 | 78% / 32% | 25,577 | 27.6 | 21.8 – 35.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragonrune Greatsword | 3.77 | 3.72 – 3.98 | 3.119 – 4.534 | 95 | 58% / 88% | 57,048 | 61.5 | 48.8 – 78.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragonrune Greatsword | 5.639 | 5.546 – 5.983 | 4.703 – 6.925 | 151 | 79% / 26% | 21,058 | 22.7 | 17.9 – 29.5 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragonrune Greatsword | 1.373 | 1.458 – 1.671 | 1.2 – 5.294 | 45.3 | 75% / 18% | 15,244 | 16.4 | 12.2 – 21.3 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragonrune Greatsword | 5.886 | 5.793 – 6.226 | 4.882 – 7.093 | 132.8 | 79% / 31% | 23,377 | 25.2 | 19.9 – 32.6 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragonrune Greatsword | 2.572 | 2.862 – 4.617 | 2.317 – 6.104 | 63.6 | 8% / 2% | 20,693 | 22.3 | 16.9 – 28.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragonrune Greatsword | 3.571 | 3.536 – 3.736 | 2.973 – 4.195 | 57.4 | 52% / 88% | 93,368 | 100.6 | 80.9 – 130.3 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragonrune Greatsword | 5.352 | 5.255 – 5.616 | 4.421 – 6.397 | 112.8 | 76% / 21% | 14,108 | 15.2 | 12 – 19.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragonrune Greatsword | 3.536 | 3.921 – 5.279 | 3.191 – 7.019 | 82.7 | 84% / 33% | 21,365 | 23 | 17.4 – 29.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragonrune Greatsword | 3.068 | 3.447 – 4.554 | 2.772 – 5.98 | 78.9 | 78% / 18% | 15,675 | 16.9 | 12.8 – 21.7 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragonrune Greatsword | 2.464 | 2.724 – 3.502 | 2.208 – 4.518 | 50.3 | 61% / 89% | 106,689 | 115 | 90.3 – 145.8 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragonrune Greatsword | 1.861 | 1.963 – 2.171 | 1.612 – 5.613 | 39.2 | 72% / 2% | 22,530 | 24.3 | 18.6 – 31.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragonrune Greatsword | 1.306 | 1.371 – 1.514 | 1.132 – 3.777 | 27.5 | 51% / 89% | 111,137 | 119.8 | 94.2 – 155 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragonrune Greatsword | 2.141 | 2.261 – 2.524 | 1.871 – 6.691 | 45.1 | 81% / 33% | 27,781 | 29.9 | 22.6 – 38.9 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragonrune Greatsword | 3.358 | 3.319 – 3.537 | 2.784 – 3.989 | 72 | 51% / 89% | 97,699 | 105.3 | 84.3 – 135.7 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragonrune Greatsword | 3.803 | 3.758 – 3.972 | 3.121 – 4.417 | 44.5 | 54% / 27% | 24,138 | 26 | 20.9 – 34 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragonrune Greatsword | 4.001 | 3.952 – 4.203 | 3.315 – 4.728 | 75.6 | 54% / 23% | 28,796 | 31 | 24.8 – 40.5 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragonrune Greatsword | 1.104 | 1.158 – 1.283 | 0.954 – 3.283 | 22.2 | 44% / 89% | 116,575 | 125.6 | 99.5 – 162.9 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragonrune Greatsword | 4.61 | 4.54 – 4.829 | 3.807 – 5.474 | 98.8 | 64% / 19% | 20,916 | 22.5 | 17.9 – 29.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragonrune Greatsword | 5.818 | 5.723 – 6.07 | 4.797 – 6.819 | 88 | 73% / 42% | 44,626 | 48.1 | 38.2 – 62.3 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragonrune Greatsword | 5.939 | 5.834 – 6.24 | 4.916 – 7.069 | 109.1 | 77% / 4% | 43,198 | 46.6 | 36.8 – 60.1 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragonrune Greatsword | 2.753 | 3.02 – 5.322 | 2.457 – 6.87 | 51.3 | 81% / 44% | 47,487 | 51.2 | 39 – 65.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragonrune Greatsword | 5.986 | 5.881 – 6.282 | 4.958 – 7.12 | 104 | 77% / 42% | 42,975 | 46.3 | 36.6 – 59.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragonrune Greatsword | 5.765 | 5.674 – 6.044 | 4.768 – 6.86 | 101.5 | 75% / 37% | 40,603 | 43.8 | 34.7 – 56.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragonrune Greatsword | 3.804 | 3.765 – 3.986 | 3.165 – 4.458 | 61.9 | 51% / 24% | 27,573 | 29.7 | 23.9 – 38.5 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragonrune Greatsword | 2.631 | 2.606 – 2.764 | 2.179 – 3.081 | 42.3 | 38% / 9% | 101,258 | 109.1 | 87.6 – 141.4 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragonrune Greatsword | 3.785 | 3.748 – 3.962 | 3.15 – 4.406 | 56.6 | 5% / 25% | 35,354 | 38.1 | 30.6 – 49.6 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragonrune Greatsword | 2.583 | 2.557 – 2.706 | 2.131 – 3.014 | 27.2 | 34% / 22% | 30,177 | 32.5 | 26.2 – 42.5 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragonrune Greatsword | 1.806 | 1.992 – 4.843 | 1.617 – 6.244 | 29.8 | 79% / 27% | 32,505 | 35 | 26.9 – 44.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragonrune Greatsword | 4.825 | 4.763 – 5.044 | 3.999 – 5.645 | 74.7 | 66% / 24% | 28,829 | 31.1 | 24.9 – 40.5 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragonrune Greatsword | 2.505 | 2.48 – 2.623 | 2.065 – 2.919 | 36.6 | 36% / 9% | 111,432 | 120.1 | 96.4 – 155.8 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragonrune Greatsword | 5.286 | 5.22 – 5.52 | 4.382 – 6.187 | 73.1 | 73% / 25% | 32,123 | 34.6 | 27.7 – 45.1 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragonrune Greatsword | 2.395 | 2.375 – 2.514 | 1.979 – 2.803 | 31.4 | 35% / 9% | 113,523 | 122.3 | 98.4 – 158.4 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragonrune Greatsword | 4.213 | 4.172 – 4.411 | 3.51 – 4.93 | 59.5 | 57% / 28% | 47,093 | 50.8 | 40.8 – 65.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragonrune Greatsword | 2.314 | 2.288 – 2.42 | 1.908 – 2.702 | 23.8 | 34% / 9% | 116,877 | 126 | 101.5 – 162.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragonrune Greatsword | 0.883 | 0.976 – 4.444 | 0.785 – 5.832 | 5.7 | 77% / 34% | 36,998 | 39.9 | 31.7 – 51.7 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragonrune Greatsword | 2.086 | 2.065 – 2.186 | 1.721 – 2.434 | 27.1 | 3% / 91% | 138,801 | 149.6 | 120.4 – 192.5 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragonrune Greatsword | 1.493 | 1.465 – 1.551 | 1.214 – 1.732 | 5.1 | 23% / 91% | 122,814 | 132.4 | 106.8 – 170.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragonrune Greatsword | 5.319 | 5.256 – 5.549 | 4.369 – 6.176 | 52.6 | 67% / 53% | 72,144 | 77.8 | 62.5 – 101.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragonrune Greatsword | 5.607 | 5.513 – 5.855 | 4.62 – 6.598 | 90.1 | 72% / 49% | 67,370 | 72.6 | 57.5 – 93.9 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragonrune Greatsword | 0.814 | 0.849 – 0.938 | 0.7 – 2.083 | 11.3 | 28% / 91% | 156,711 | 168.9 | 136.1 – 216.9 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragonrune Greatsword | 1.191 | 1.176 – 1.246 | 0.976 – 1.393 | 13.3 | 17% / 91% | 210,358 | 226.7 | 183.3 – 291.1 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragonrune Greatsword | 0.526 | 0.582 – 4.503 | 0.467 – 5.91 | 3.1 | 76% / 32% | 61,440 | 66.2 | 52.8 – 85.7 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragonrune Greatsword | 0.94 | 0.981 – 1.089 | 0.809 – 2.429 | 13.4 | 34% / 91% | 142,579 | 153.7 | 123.5 – 197.3 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragonrune Greatsword | 4.465 | 4.868 – 5.519 | 4.009 – 7.075 | 64.5 | 82% / 49% | 61,256 | 66 | 51.3 – 85.5 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragonrune Greatsword | 3.442 | 3.41 – 3.616 | 2.856 – 4.043 | 50.3 | 47% / 29% | 39,526 | 42.6 | 34.2 – 55.6 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragonrune Greatsword | 1.753 | 1.729 – 1.827 | 1.431 – 2.034 | 15 | 26% / 91% | 181,389 | 195.5 | 158.1 – 250.9 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragonrune Greatsword | 5.449 | 5.379 – 5.673 | 4.473 – 6.321 | 46.7 | 7% / 55% | 82,956 | 89.4 | 71.8 – 117 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragonrune Greatsword | 3.677 | 3.63 – 3.818 | 3.016 – 4.266 | 31.5 | 51% / 7% | 136,742 | 147.4 | 118.5 – 193.2 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragonrune Greatsword | 4.03 | 4.453 – 5.512 | 3.614 – 7.141 | 56.3 | 82% / 47% | 75,127 | 81 | 63.4 – 104.6 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragonrune Greatsword | 0.948 | 0.984 – 1.085 | 0.817 – 1.891 | 8.1 | 26% / 91% | 105,951 | 114.2 | 92.2 – 146.7 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragonrune Greatsword | 4.002 | 3.955 – 4.174 | 3.29 – 4.643 | 41.2 | 5% / 58% | 105,678 | 113.9 | 91.4 – 149.1 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragonrune Greatsword | 3.314 | 3.274 – 3.463 | 2.731 – 3.85 | 35.5 | 45% / 3% | 64,214 | 69.2 | 55.6 – 90.8 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragonrune Greatsword | 1.16 | 1.279 – 4.545 | 1.036 – 5.941 | 11.9 | 75% / 34% | 54,206 | 58.4 | 45.6 – 75.2 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragonrune Greatsword | 4.412 | 4.362 – 4.597 | 3.629 – 5.119 | 40.5 | 62% / 34% | 63,839 | 68.8 | 55.2 – 90.1 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragonrune Greatsword | 1.456 | 1.679 – 2.567 | 1.335 – 3.463 | 5.2 | 56% / 38% | 74,317 | 80.1 | 64.5 – 104.7 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragonrune Greatsword | 0.855 | 0.883 – 0.973 | 0.736 – 1.413 | 4 | 22% / 92% | 198,006 | 213.4 | 171.9 – 274.4 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragonrune Greatsword | 0.812 | 0.847 – 0.94 | 0.698 – 2.009 | 10.9 | 28% / 91% | 181,301 | 195.4 | 157.6 – 251 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragonrune Greatsword | 1.139 | 1.123 – 1.188 | 0.928 – 1.325 | 10.5 | 17% / 91% | 235,387 | 253.7 | 205 – 325.4 |  | 0 | Windy Plains |
| Black Dragon | 85 | Slash | Dragonrune Greatsword | 4.669 | 4.615 – 4.858 | 3.831 – 5.416 | 40.6 | 6% / 6% | 105,851 | 114.1 | 91.6 – 149.4 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragonrune Greatsword | 4.402 | 4.344 – 4.577 | 3.611 – 5.111 | 37 | 57% / 59% | 124,790 | 134.5 | 108 – 176.4 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragonrune Greatsword | 2.25 | 2.22 – 2.348 | 1.843 – 2.62 | 19.6 | 31% / 37% | 68,949 | 74.3 | 60.1 – 97.4 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragonrune Greatsword | 1.359 | 1.339 – 1.417 | 1.108 – 1.583 | 11.3 | 21% / 92% | 198,702 | 214.2 | 173.1 – 274.3 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragonrune Greatsword | 4.067 | 4.02 – 4.236 | 3.345 – 4.735 | 31.7 | 59% / 37% | 72,469 | 78.1 | 62.8 – 102.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragonrune Greatsword | 2.348 | 2.315 – 2.448 | 1.919 – 2.731 | 17.8 | 33% / 35% | 74,532 | 80.3 | 65 – 105.4 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragonrune Greatsword | 4.38 | 4.324 – 4.548 | 3.592 – 5.081 | 32.2 | 58% / 63% | 114,838 | 123.8 | 99.5 – 162.3 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragonrune Greatsword | 2.241 | 2.212 – 2.337 | 1.83 – 2.607 | 14.8 | 32% / 36% | 78,501 | 84.6 | 68.4 – 111.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragonrune Greatsword | 2.787 | 2.752 – 2.905 | 2.281 – 3.248 | 22.8 | 4% / 31% | 72,173 | 77.8 | 62.8 – 101.8 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragonrune Greatsword | 4.836 | 4.774 – 5.022 | 3.966 – 5.61 | 31.9 | 65% / 62% | 123,474 | 133.1 | 107 – 174.5 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragonrune Greatsword | 1.232 | 1.213 – 1.283 | 1.003 – 1.43 | 8.1 | 19% / 92% | 220,948 | 238.1 | 192.2 – 305.9 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragonrune Greatsword | 5.123 | 5.065 – 5.343 | 4.214 – 5.944 | 40.7 | 69% / 55% | 103,950 | 112 | 89.9 – 146.7 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragonrune Greatsword | 3.953 | 3.874 – 4.095 | 3.217 – 4.582 | 7.7 | 53% / 69% | 126,819 | 136.7 | 110.3 – 178.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragonrune Greatsword | 1.638 | 1.614 – 1.707 | 1.336 – 1.903 | 12.5 | 26% / 91% | 221,197 | 238.4 | 192.7 – 305.8 |  | 0.58 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragonrune Greatsword | 2.662 | 2.626 – 2.776 | 2.175 – 3.091 | 20.4 | 38% / 32% | 78,054 | 84.1 | 68 – 110.3 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragonrune Greatsword | 2.221 | 2.177 – 2.304 | 1.808 – 2.575 | 7.7 | 37% / 92% | 195,199 | 210.4 | 169.8 – 270.3 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragonrune Greatsword | 3.348 | 3.303 – 3.479 | 2.733 – 3.884 | 24.6 | 49% / 36% | 86,476 | 93.2 | 75.1 – 121.9 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragonrune Greatsword | 4.758 | 4.702 – 4.96 | 3.911 – 5.521 | 41.3 | 63% / 64% | 164,439 | 177.2 | 142.3 – 232 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragonrune Greatsword | 0 | 0 – 3.877 | 0 – 5.079 | — | 69% / 48% |  |  | 74.9 – 124.3 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragonrune Greatsword | 1.055 | 1.165 – 3.211 | 0.939 – 4.227 | 8.2 | 55% / 41% | 83,377 | 89.9 | 72.2 – 116.9 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragonrune Greatsword | 4.203 | 4.122 – 4.359 | 3.429 – 4.872 | 12.9 | 54% / 65% | 115,902 | 124.9 | 101 – 163.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragonrune Greatsword | 1.304 | 1.286 – 1.36 | 1.063 – 1.521 | 10.8 | 2% / 92% | 167,799 | 180.8 | 146.1 – 231.8 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragonrune Greatsword | 2.008 | 1.982 – 2.095 | 1.641 – 2.341 | 17.4 | 28% / 41% | 96,405 | 103.9 | 84.1 – 136.4 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragonrune Greatsword | 4.238 | 4.189 – 4.423 | 3.489 – 4.917 | 38.9 | 55% / 65% | 126,500 | 136.3 | 109.4 – 178.7 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragonrune Greatsword | 4.758 | 4.691 – 4.944 | 3.904 – 5.518 | 39.2 | 63% / 62% | 143,292 | 154.4 | 124 – 202.3 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragonrune Greatsword | 3.791 | 3.739 – 3.937 | 3.101 – 4.392 | 32.1 | 54% / 42% | 86,030 | 92.7 | 74.5 – 121.6 |  | 0.54 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragonrune Greatsword | 2.175 | 2.141 – 2.267 | 1.777 – 2.523 | 19.3 | 3% / 38% | 80,075 | 86.3 | 69.9 – 113.2 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragonrune Greatsword | 2.462 | 2.716 – 4.782 | 2.205 – 6.216 | 25.3 | 74% / 61% | 109,775 | 118.3 | 93.3 – 152.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragonrune Greatsword | 0.764 | 0.845 – 2.374 | 0.681 – 3.126 | 7.7 | 44% / 92% | 194,930 | 210.1 | 169 – 268.6 |  | 0.51 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragonrune Greatsword | 1.256 | 1.238 – 1.31 | 1.024 – 1.461 | 10.2 | 2% / 92% | 256,100 | 276 | 223 – 353.9 |  | 6.35 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragonrune Greatsword | 3.663 | 3.61 – 3.82 | 2.993 – 4.253 | 18.5 | 54% / 41% | 78,310 | 84.4 | 68.3 – 110.7 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragonrune Greatsword | 1.21 | 1.335 – 4.283 | 1.08 – 5.567 | 11.7 | 74% / 37% | 74,258 | 80 | 62.7 – 103.3 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragonrune Greatsword | 1.697 | 1.867 – 4.921 | 1.52 – 6.376 | 16 | 77% / 61% | 111,075 | 119.7 | 93.8 – 154.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragonrune Greatsword | 0.466 | 0.516 – 2.252 | 0.414 – 2.965 | 4 | 43% / 92% | 158,819 | 171.2 | 137.8 – 218.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragonrune Greatsword | 2.037 | 2.004 – 2.122 | 1.66 – 2.363 | 10.6 | 29% / 39% | 97,151 | 104.7 | 84.6 – 137.1 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragonrune Greatsword | 1.103 | 1.084 – 1.147 | 0.898 – 1.28 | 6.8 | 18% / 92% | 245,595 | 264.7 | 213.6 – 340.2 |  | 1.08 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragonrune Greatsword | 4.637 | 4.562 – 4.814 | 3.783 – 5.365 | 27.7 | 62% / 63% | 113,165 | 122 | 98.2 – 159.5 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragonrune Greatsword | 1.084 | 1.067 – 1.129 | 0.881 – 1.258 | 5.4 | 17% / 92% | 214,631 | 231.3 | 186.6 – 297.4 |  | 1.25 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragonrune Greatsword | 1.014 | 0.991 – 1.049 | 0.823 – 1.175 | 0.7 | 17% / 93% | 130,860 | 141 | 113.7 – 181.5 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Dragonrune Greatsword | 1.032 | 0.99 – 1.191 | 0.777 – 6.903 | 464.6 | 94% / 1% | 8 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Dragonrune Greatsword | 1.035 | 0.993 – 1.194 | 0.778 – 7.554 | 465.8 | 94% / 1% | 5 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Dragonrune Greatsword | 1.036 | 0.994 – 1.196 | 0.779 – 6.146 | 466.4 | 93% / 18% | 259 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Dragonrune Greatsword | 1.955 | 1.867 – 2.229 | 1.483 – 7.145 | 439.9 | 93% / 2% | 29 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Dragonrune Greatsword | 2.002 | 1.912 – 2.288 | 1.515 – 7.721 | 450.4 | 93% / 2% | 12 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Dragonrune Greatsword | 2.399 | 2.299 – 2.727 | 1.822 – 7.199 | 431.8 | 93% / 2% | 35 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Dragonrune Greatsword | 2.783 | 2.674 – 3.142 | 2.13 – 6.608 | 417.4 | 92% / 37% | 1,331 | 1.4 | 1.1 – 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Dragonrune Greatsword | 2.413 | 2.311 – 2.747 | 1.831 – 7.094 | 434.2 | 92% / 3% | 121 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Dragonrune Greatsword | 3.207 | 3.076 – 3.613 | 2.468 – 7.305 | 412.4 | 91% / 3% | 68 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Dragonrune Greatsword | 2.853 | 2.737 – 3.238 | 2.173 – 7.829 | 428 | 92% / 5% | 132 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Dragonrune Greatsword | 5.506 | 5.357 – 6.036 | 4.455 – 7.983 | 309.7 | 9% / 4% | 189 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Dragonrune Greatsword | 3.524 | 3.403 – 3.977 | 2.737 – 7.375 | 396.4 | 9% / 4% | 147 | 0.2 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Dragonrune Greatsword | 3.12 | 3.011 – 3.525 | 2.419 – 6.555 | 401.2 | 9% / 62% | 4,430 | 4.8 | 3.6 – 6.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Dragonrune Greatsword | 4.755 | 4.616 – 5.281 | 3.829 – 7.106 | 329.2 | 85% / 69% | 8,399 | 9.1 | 7 – 12.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Dragonrune Greatsword | 4.27 | 4.145 – 4.811 | 3.311 – 8.142 | 384.3 | 9% / 9% | 866 | 0.9 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Dragonrune Greatsword | 5.421 | 5.251 – 6.053 | 4.282 – 8.533 | 348.5 | 88% / 9% | 1,356 | 1.5 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Dragonrune Greatsword | 5.564 | 5.38 – 6.145 | 4.388 – 8.256 | 333.8 | 91% / 6% | 516 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Dragonrune Greatsword | 4.153 | 4.04 – 4.662 | 3.216 – 7.483 | 373.8 | 89% / 7% | 1,054 | 1.1 | 0.9 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Dragonrune Greatsword | 5.984 | 5.877 – 6.399 | 4.981 – 7.452 | 179.5 | 78% / 78% | 18,000 | 19.4 | 15.3 – 25.3 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Dragonrune Greatsword | 6.226 | 6.103 – 6.86 | 5.024 – 9.066 | 294.9 | 85% / 12% | 2,665 | 2.9 | 2.2 – 3.9 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Dragonrune Greatsword | 5.393 | 5.272 – 5.905 | 4.375 – 7.72 | 269.6 | 85% / 78% | 18,318 | 19.7 | 15.3 – 26.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Dragonrune Greatsword | 4.824 | 4.71 – 5.353 | 3.903 – 7.238 | 310.1 | 85% / 78% | 21,363 | 23 | 17.9 – 31.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Dragonrune Greatsword | 4.72 | 4.576 – 5.312 | 3.729 – 8.097 | 354 | 85% / 13% | 2,110 | 2.3 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Dragonrune Greatsword | 6.846 | 6.694 – 7.465 | 5.553 – 9.594 | 267.9 | 87% / 15% | 4,886 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Dragonrune Greatsword | 6.901 | 6.745 – 7.52 | 5.621 – 9.617 | 258.8 | 86% / 16% | 3,700 | 4 | 3.1 – 5.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Dragonrune Greatsword | 4.572 | 4.482 – 5.08 | 3.686 – 7.111 | 293.9 | 83% / 82% | 25,014 | 27 | 20.9 – 36.1 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Dragonrune Greatsword | 6.607 | 6.49 – 7.153 | 5.435 – 8.998 | 237.8 | 86% / 1% | 2,425 | 2.6 | 2 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Dragonrune Greatsword | 5.265 | 5.855 – 6.737 | 4.733 – 8.752 | 189.5 | 89% / 16% | 2,399 | 2.6 | 1.9 – 3.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Dragonrune Greatsword | 6.772 | 6.663 – 7.317 | 5.576 – 8.872 | 225.8 | 83% / 11% | 5,529 | 6 | 4.7 – 7.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Dragonrune Greatsword | 6.271 | 6.152 – 6.81 | 5.13 – 8.831 | 245.4 | 86% / 11% | 3,744 | 4 | 3.1 – 5.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Dragonrune Greatsword | 7.641 | 7.451 – 8.13 | 6.284 – 9.616 | 229.2 | 93% / 11% | 4,165 | 4.5 | 3.5 – 6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Dragonrune Greatsword | 1.918 | 2.03 – 2.344 | 1.672 – 7.185 | 57.5 | 80% / 84% | 39,606 | 42.7 | 31 – 54.7 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Dragonrune Greatsword | 7.55 | 7.423 – 8.141 | 6.244 – 9.803 | 212.3 | 83% / 19% | 7,775 | 8.4 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Dragonrune Greatsword | 6.353 | 6.231 – 6.824 | 5.286 – 8.155 | 190.6 | 73% / 12% | 5,883 | 6.3 | 5 – 8.3 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Dragonrune Greatsword | 6.13 | 6.036 – 6.585 | 5.083 – 7.8 | 204.3 | 79% / 84% | 32,593 | 35.1 | 27.7 – 45.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Dragonrune Greatsword | 6.915 | 6.793 – 7.519 | 5.682 – 9.487 | 239.4 | 83% / 18% | 5,150 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Dragonrune Greatsword | 7.095 | 6.988 – 7.625 | 5.894 – 9.127 | 199.6 | 83% / 12% | 3,865 | 4.2 | 3.3 – 5.5 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Dragonrune Greatsword | 7.264 | 7.153 – 7.859 | 5.995 – 9.592 | 217.9 | 82% / 19% | 6,193 | 6.7 | 5.3 – 8.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Dragonrune Greatsword | 5.194 | 5.123 – 5.526 | 4.319 – 6.513 | 141.7 | 61% / 86% | 69,768 | 75.2 | 59.5 – 96.9 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Dragonrune Greatsword | 8.285 | 8.144 – 8.65 | 6.824 – 9.716 | 90.9 | 78% / 27% | 12,065 | 13 | 10.3 – 16.8 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Dragonrune Greatsword | 8.704 | 8.555 – 9.236 | 7.252 – 10.552 | 147.8 | 82% / 24% | 11,474 | 12.4 | 9.8 – 16.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Dragonrune Greatsword | 6.29 | 6.202 – 6.772 | 5.219 – 8.254 | 202.2 | 75% / 12% | 5,731 | 6.2 | 4.9 – 8.1 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Dragonrune Greatsword | 8.014 | 7.881 – 8.596 | 6.654 – 10.058 | 200.3 | 84% / 21% | 10,336 | 11.1 | 8.8 – 14.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Dragonrune Greatsword | 2.241 | 2.347 – 2.934 | 1.942 – 7.964 | 80.7 | 82% / 2% | 12,164 | 13.1 | 9.2 – 16.7 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Dragonrune Greatsword | 6.339 | 6.23 – 6.729 | 5.288 – 7.802 | 163 | 75% / 86% | 39,022 | 42.1 | 32.9 – 54.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Dragonrune Greatsword | 4.58 | 5.158 – 6.775 | 4.151 – 8.892 | 114.5 | 87% / 13% | 4,368 | 4.7 | 3.5 – 5.9 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Dragonrune Greatsword | 7.973 | 7.821 – 8.552 | 6.631 – 10.013 | 188.8 | 83% / 21% | 6,691 | 7.2 | 5.7 – 9.4 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Dragonrune Greatsword | 7.486 | 7.356 – 7.994 | 6.241 – 9.329 | 177.3 | 83% / 13% | 6,852 | 7.4 | 5.8 – 9.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Dragonrune Greatsword | 1.958 | 2.074 – 2.459 | 1.704 – 7.011 | 62.9 | 73% / 13% | 9,864 | 10.6 | 7.8 – 13.7 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Dragonrune Greatsword | 7.769 | 7.647 – 8.25 | 6.476 – 9.622 | 166.5 | 77% / 27% | 14,630 | 15.8 | 12.3 – 20.5 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Dragonrune Greatsword | 2.318 | 2.455 – 2.795 | 2.021 – 8.191 | 56.4 | 8% / 15% | 8,034 | 8.7 | 6.4 – 11.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Dragonrune Greatsword | 6.625 | 6.52 – 7.035 | 5.521 – 8.198 | 165.6 | 72% / 14% | 6,861 | 7.4 | 5.8 – 9.6 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Dragonrune Greatsword | 2.259 | 2.387 – 2.741 | 1.966 – 7.922 | 61.6 | 79% / 15% | 13,446 | 14.5 | 10.6 – 18.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Dragonrune Greatsword | 6.969 | 6.867 – 7.322 | 5.747 – 8.299 | 96.5 | 67% / 17% | 10,057 | 10.8 | 8.6 – 14 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Dragonrune Greatsword | 8.19 | 8.052 – 8.691 | 6.829 – 10.157 | 163.8 | 82% / 24% | 13,916 | 15 | 11.7 – 19.5 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Dragonrune Greatsword | 6.045 | 5.954 – 6.513 | 5.029 – 8.218 | 194.3 | 68% / 25% | 18,462 | 19.9 | 15.7 – 26 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Dragonrune Greatsword | 7.453 | 7.336 – 7.914 | 6.205 – 9.173 | 145.8 | 79% / 16% | 9,532 | 10.3 | 8.1 – 13.3 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Dragonrune Greatsword | 4.403 | 4.355 – 4.683 | 3.654 – 5.474 | 99.1 | 45% / 16% | 12,826 | 13.8 | 11 – 17.8 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Dragonrune Greatsword | 1.951 | 2.07 – 2.382 | 1.705 – 6.705 | 50.2 | 73% / 87% | 85,968 | 92.7 | 68.7 – 119.6 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Dragonrune Greatsword | 3.45 | 3.417 – 3.734 | 2.881 – 4.82 | 155.3 | 47% / 88% | 90,205 | 97.2 | 76.4 – 122.5 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Dragonrune Greatsword | 3.233 | 3.603 – 6.169 | 2.913 – 8.069 | 60.6 | 8% / 87% | 52,722 | 56.8 | 42.8 – 71.7 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Dragonrune Greatsword | 6.691 | 6.607 – 7.1 | 5.558 – 8.143 | 128.1 | 68% / 15% | 12,140 | 13.1 | 10.3 – 16.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Dragonrune Greatsword | 8.695 | 8.549 – 9.13 | 7.209 – 10.341 | 105.8 | 77% / 32% | 25,594 | 27.6 | 21.8 – 35.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Dragonrune Greatsword | 4.994 | 4.927 – 5.273 | 4.123 – 5.987 | 88.1 | 53% / 88% | 57,494 | 62 | 49.2 – 79.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Dragonrune Greatsword | 7.677 | 7.558 – 8.153 | 6.388 – 9.436 | 143.9 | 75% / 26% | 21,238 | 22.9 | 18.1 – 29.7 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Dragonrune Greatsword | 2.085 | 2.212 – 2.542 | 1.823 – 7.961 | 48.1 | 8% / 18% | 15,198 | 16.4 | 12.1 – 21.2 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Dragonrune Greatsword | 8.367 | 8.236 – 8.852 | 6.943 – 10.083 | 132.1 | 78% / 31% | 23,395 | 25.2 | 19.9 – 32.6 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Dragonrune Greatsword | 3.82 | 4.248 – 6.82 | 3.438 – 9.036 | 66.1 | 83% / 2% | 20,636 | 22.2 | 16.8 – 28.5 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Dragonrune Greatsword | 6.734 | 6.644 – 7.033 | 5.579 – 7.878 | 75.8 | 7% / 88% | 91,512 | 98.6 | 78.8 – 127 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Dragonrune Greatsword | 6.195 | 6.104 – 6.509 | 5.102 – 7.379 | 91.4 | 6% / 21% | 14,456 | 15.6 | 12.3 – 20.1 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Dragonrune Greatsword | 5.035 | 5.585 – 7.518 | 4.545 – 9.994 | 82.4 | 84% / 33% | 21,371 | 23 | 17.4 – 29.6 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Dragonrune Greatsword | 4.274 | 4.801 – 6.364 | 3.861 – 8.344 | 76.9 | 76% / 18% | 15,709 | 16.9 | 12.9 – 21.8 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Dragonrune Greatsword | 4.234 | 4.67 – 6.008 | 3.795 – 7.781 | 60.5 | 75% / 89% | 105,520 | 113.7 | 88.3 – 144.6 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Dragonrune Greatsword | 2.86 | 3.019 – 3.33 | 2.474 – 8.564 | 42.2 | 78% / 2% | 22,459 | 24.2 | 18.5 – 31.5 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Dragonrune Greatsword | 1.673 | 1.754 – 1.94 | 1.447 – 4.878 | 24.7 | 46% / 89% | 111,469 | 120.1 | 95 – 155.6 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Dragonrune Greatsword | 2.816 | 2.972 – 3.314 | 2.456 – 8.909 | 41.5 | 74% / 33% | 27,887 | 30.1 | 22.9 – 39 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Dragonrune Greatsword | 4.312 | 4.267 – 4.559 | 3.581 – 5.125 | 64.7 | 45% / 89% | 98,481 | 106.1 | 85.4 – 137.4 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Dragonrune Greatsword | 6.842 | 6.748 – 7.133 | 5.644 – 7.956 | 56 | 69% / 27% | 23,841 | 25.7 | 20.6 – 33.4 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Dragonrune Greatsword | 7.119 | 7.013 – 7.444 | 5.862 – 8.433 | 94.2 | 69% / 23% | 28,205 | 30.4 | 24.1 – 39.2 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Dragonrune Greatsword | 2.309 | 2.43 – 2.682 | 2.003 – 6.724 | 32.5 | 66% / 89% | 115,324 | 124.3 | 96.4 – 161 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Dragonrune Greatsword | 6.192 | 6.103 – 6.492 | 5.097 – 7.331 | 92.9 | 6% / 19% | 21,056 | 22.7 | 18 – 29.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Dragonrune Greatsword | 8.245 | 8.109 – 8.6 | 6.8 – 9.663 | 87.3 | 72% / 42% | 44,661 | 48.1 | 38.2 – 62.4 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Dragonrune Greatsword | 7.539 | 7.428 – 7.891 | 6.218 – 8.943 | 96.9 | 67% / 4% | 43,801 | 47.2 | 37.4 – 60.8 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Dragonrune Greatsword | 3.915 | 4.295 – 7.57 | 3.495 – 9.773 | 51.1 | 8% / 44% | 47,499 | 51.2 | 39 – 65.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Dragonrune Greatsword | 7.581 | 7.462 – 7.921 | 6.241 – 8.972 | 92.2 | 67% / 42% | 43,553 | 46.9 | 37.2 – 60.6 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Dragonrune Greatsword | 8.18 | 8.052 – 8.574 | 6.763 – 9.73 | 100.8 | 74% / 37% | 40,635 | 43.8 | 34.7 – 56.5 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Dragonrune Greatsword | 4.817 | 4.771 – 5.048 | 4.005 – 5.663 | 54.9 | 45% / 24% | 27,784 | 29.9 | 24.1 – 39 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Dragonrune Greatsword | 5.873 | 5.801 – 6.143 | 4.873 – 6.847 | 66.1 | 61% / 9% | 98,692 | 106.4 | 85.5 – 137.5 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Dragonrune Greatsword | 4.778 | 4.733 – 5.018 | 3.964 – 5.567 | 50 | 44% / 25% | 35,606 | 38.4 | 30.8 – 50.1 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Dragonrune Greatsword | 3.229 | 3.197 – 3.385 | 2.666 – 3.769 | 23.8 | 3% / 22% | 30,285 | 32.6 | 26.3 – 42.7 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Dragonrune Greatsword | 2.219 | 2.453 – 5.991 | 1.987 – 7.741 | 25.6 | 68% / 27% | 32,647 | 35.2 | 27.1 – 45.2 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Dragonrune Greatsword | 7.603 | 7.479 – 7.926 | 6.281 – 8.902 | 82.5 | 73% / 24% | 28,584 | 30.8 | 24.5 – 40.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Dragonrune Greatsword | 5.729 | 5.668 – 5.989 | 4.772 – 6.673 | 58.6 | 59% / 9% | 108,835 | 117.3 | 94.3 – 151.4 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Crush | Dragonrune Greatsword | 5.785 | 5.728 – 6.058 | 4.812 – 6.767 | 56 | 55% / 25% | 32,728 | 35.3 | 28.4 – 45.9 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Dragonrune Greatsword | 5.562 | 5.509 – 5.844 | 4.617 – 6.485 | 51.1 | 58% / 9% | 111,173 | 119.8 | 96.3 – 154.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Dragonrune Greatsword | 7.003 | 6.909 – 7.319 | 5.805 – 8.197 | 69.3 | 67% / 28% | 46,596 | 50.2 | 40.3 – 65.3 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Dragonrune Greatsword | 5.464 | 5.403 – 5.703 | 4.498 – 6.339 | 39.3 | 58% / 9% | 114,979 | 123.9 | 99.5 – 160.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Dragonrune Greatsword | 1.038 | 1.148 – 5.236 | 0.922 – 6.893 | 4.7 | 63% / 34% | 37,036 | 39.9 | 32 – 51.8 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Dragonrune Greatsword | 2.641 | 2.615 – 2.769 | 2.181 – 3.083 | 24 | 27% / 91% | 139,249 | 150.1 | 121 – 192.8 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Dragonrune Greatsword | 3.855 | 3.78 – 4.003 | 3.14 – 4.467 | 9.2 | 43% / 91% | 122,294 | 131.8 | 106.4 – 169.1 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Dragonrune Greatsword | 7.512 | 7.423 – 7.836 | 6.169 – 8.722 | 52 | 66% / 53% | 72,190 | 77.8 | 62.5 – 101.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Dragonrune Greatsword | 7.338 | 7.218 – 7.664 | 6.061 – 8.628 | 82.5 | 66% / 49% | 67,942 | 73.2 | 58.3 – 95.3 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Dragonrune Greatsword | 1.029 | 1.071 – 1.185 | 0.885 – 2.643 | 10 | 25% / 91% | 156,921 | 169.1 | 136.4 – 217.3 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | Dragonrune Greatsword | 3.103 | 3.066 – 3.243 | 2.557 – 3.622 | 24.3 | 32% / 91% | 207,975 | 224.1 | 180.6 – 287.3 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Crush | Dragonrune Greatsword | 0.61 | 0.675 – 5.237 | 0.541 – 6.895 | 2.5 | 62% / 32% | 61,476 | 66.3 | 53.3 – 86 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Dragonrune Greatsword | 1.188 | 1.242 – 1.377 | 1.022 – 3.08 | 11.9 | 3% / 91% | 142,806 | 153.9 | 123.9 – 197.7 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Crush | Dragonrune Greatsword | 5.967 | 6.508 – 7.359 | 5.349 – 9.471 | 60.3 | 76% / 49% | 61,534 | 66.3 | 51.8 – 86 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Dragonrune Greatsword | 6.636 | 6.546 – 6.939 | 5.5 – 7.763 | 67.9 | 64% / 29% | 38,780 | 41.8 | 33.6 – 54.4 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Dragonrune Greatsword | 2.215 | 2.184 – 2.308 | 1.808 – 2.573 | 13.3 | 23% / 91% | 181,714 | 195.8 | 158.3 – 251.5 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Dragonrune Greatsword | 6.298 | 6.225 – 6.554 | 5.176 – 7.312 | 37.8 | 56% / 55% | 83,748 | 90.3 | 72.5 – 118.3 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Dragonrune Greatsword | 6.453 | 6.364 – 6.707 | 5.295 – 7.485 | 38.7 | 63% / 7% | 135,705 | 146.3 | 117.4 – 191.7 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Dragonrune Greatsword | 5.547 | 6.134 – 7.595 | 4.981 – 9.846 | 54.3 | 78% / 47% | 75,294 | 81.2 | 63.7 – 104.9 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Dragonrune Greatsword | 1.196 | 1.24 – 1.369 | 1.031 – 2.389 | 7.2 | 23% / 91% | 106,054 | 114.3 | 92.2 – 146.9 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Dragonrune Greatsword | 5.577 | 5.515 – 5.816 | 4.588 – 6.47 | 40.2 | 49% / 58% | 105,790 | 114 | 91.5 – 149.3 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Crush | Dragonrune Greatsword | 6.57 | 6.489 – 6.849 | 5.394 – 7.622 | 49.3 | 63% / 3% | 63,278 | 68.2 | 54.8 – 89 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Crush | Dragonrune Greatsword | 1.329 | 1.467 – 5.24 | 1.185 – 6.844 | 9.6 | 6% / 34% | 54,338 | 58.6 | 46 – 75.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Dragonrune Greatsword | 3.74 | 3.695 – 3.901 | 3.072 – 4.366 | 24 | 36% / 34% | 64,957 | 70 | 56.4 – 91.6 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Dragonrune Greatsword | 1.886 | 2.175 – 3.325 | 1.73 – 4.487 | 4.7 | 51% / 38% | 74,354 | 80.1 | 64.6 – 104.7 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Dragonrune Greatsword | 1.077 | 1.113 – 1.226 | 0.927 – 1.782 | 3.5 | 19% / 92% | 198,101 | 213.5 | 171.9 – 274.6 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Dragonrune Greatsword | 2.041 | 2.131 – 2.358 | 1.761 – 4.997 | 19.1 | 5% / 91% | 179,757 | 193.7 | 155.2 – 248.5 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Dragonrune Greatsword | 1.435 | 1.415 – 1.497 | 1.169 – 1.669 | 9.2 | 15% / 91% | 235,687 | 254 | 205.1 – 326 |  | 0 | Windy Plains |
| Black Dragon | 85 | Crush | Dragonrune Greatsword | 6.565 | 6.486 – 6.829 | 5.386 – 7.615 | 39.9 | 59% / 6% | 105,923 | 114.2 | 91.6 – 149.5 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Dragonrune Greatsword | 4.132 | 4.082 – 4.304 | 3.381 – 4.808 | 24.3 | 37% / 59% | 126,468 | 136.3 | 109.8 – 178.3 |  | 0 | Windy Plains |
| Blood Imp | 86 | Crush | Dragonrune Greatsword | 5.097 | 5.03 – 5.302 | 4.185 – 5.936 | 31 | 5% / 37% | 68,128 | 73.4 | 59 – 96.2 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Dragonrune Greatsword | 3.485 | 3.437 – 3.633 | 2.846 – 4.055 | 20.2 | 38% / 92% | 196,866 | 212.2 | 171.6 – 271.8 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Dragonrune Greatsword | 3.313 | 3.269 – 3.458 | 2.714 – 3.861 | 18.1 | 33% / 37% | 73,509 | 79.2 | 64.1 – 104 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Dragonrune Greatsword | 2.936 | 2.897 – 3.061 | 2.398 – 3.414 | 15.5 | 29% / 35% | 74,703 | 80.5 | 65.1 – 105.8 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Crush | Dragonrune Greatsword | 6.148 | 6.068 – 6.384 | 5.041 – 7.132 | 31.6 | 57% / 63% | 114,907 | 123.8 | 99.6 – 162.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Dragonrune Greatsword | 2.801 | 2.762 – 2.921 | 2.285 – 3.257 | 12.9 | 28% / 36% | 78,651 | 84.8 | 68.5 – 111.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Crush | Dragonrune Greatsword | 3.487 | 3.44 – 3.637 | 2.849 – 4.058 | 20 | 35% / 31% | 72,387 | 78 | 63.1 – 102.3 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Dragonrune Greatsword | 5.137 | 5.074 – 5.345 | 4.196 – 5.971 | 23.7 | 48% / 62% | 124,538 | 134.2 | 108.2 – 175.7 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Crush | Dragonrune Greatsword | 3.176 | 3.123 – 3.308 | 2.593 – 3.684 | 14.7 | 35% / 92% | 219,465 | 236.5 | 191.2 – 302.2 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Dragonrune Greatsword | 6.569 | 6.491 – 6.852 | 5.414 – 7.63 | 36.5 | 62% / 55% | 104,410 | 112.5 | 90.3 – 147.6 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Dragonrune Greatsword | 5.521 | 5.412 – 5.719 | 4.493 – 6.4 | 7.5 | 52% / 69% | 126,842 | 136.7 | 110.3 – 178.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Dragonrune Greatsword | 2.071 | 2.04 – 2.159 | 1.688 – 2.408 | 11.1 | 23% / 91% | 221,526 | 238.8 | 192.9 – 306.2 |  | 0.58 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Dragonrune Greatsword | 3.337 | 3.289 – 3.479 | 2.727 – 3.876 | 17.9 | 33% / 32% | 78,257 | 84.3 | 68.2 – 110.7 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Dragonrune Greatsword | 5.077 | 4.981 – 5.277 | 4.141 – 5.883 | 12.3 | 59% / 92% | 194,270 | 209.4 | 169.2 – 267.9 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Dragonrune Greatsword | 5.944 | 5.865 – 6.17 | 4.87 – 6.895 | 30.6 | 61% / 36% | 85,936 | 92.6 | 74.5 – 121.3 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Dragonrune Greatsword | 4.887 | 4.834 – 5.093 | 4.022 – 5.695 | 29.7 | 45% / 64% | 166,471 | 179.4 | 144.3 – 234.9 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Dragonrune Greatsword | 0 | 0 – 3.842 | 0 – 5.039 | — | 48% / 48% |  |  | 75 – 124.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Dragonrune Greatsword | 0.819 | 0.906 – 2.501 | 0.728 – 3.31 | 4.5 | 3% / 41% | 83,699 | 90.2 | 72.7 – 117.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Dragonrune Greatsword | 5.879 | 5.766 – 6.096 | 4.796 – 6.814 | 12.6 | 53% / 65% | 115,934 | 125 | 101 – 163.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Crush | Dragonrune Greatsword | 1.645 | 1.622 – 1.716 | 1.341 – 1.919 | 9.5 | 18% / 92% | 168,017 | 181.1 | 146.2 – 232.3 |  | 0 | Storm Valley |
| Storm Fang | 92 | Crush | Dragonrune Greatsword | 4.588 | 4.536 – 4.773 | 3.761 – 5.332 | 27.9 | 45% / 41% | 95,359 | 102.8 | 82.7 – 134.4 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Crush | Dragonrune Greatsword | 5.934 | 5.866 – 6.193 | 4.888 – 6.888 | 38.1 | 54% / 65% | 126,603 | 136.4 | 109.5 – 178.9 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Dragonrune Greatsword | 5.782 | 5.71 – 5.999 | 4.742 – 6.708 | 33.4 | 53% / 62% | 144,182 | 155.4 | 124.9 – 204 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Dragonrune Greatsword | 2.956 | 2.915 – 3.082 | 2.416 – 3.433 | 17.5 | 29% / 42% | 87,350 | 94.1 | 76.2 – 123.5 |  | 0.55 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Dragonrune Greatsword | 2.715 | 2.672 – 2.829 | 2.219 – 3.15 | 16.9 | 26% / 38% | 80,278 | 86.5 | 70 – 113.6 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Dragonrune Greatsword | 3.49 | 3.851 – 6.777 | 3.126 – 8.813 | 25.1 | 74% / 61% | 109,797 | 118.3 | 93.4 – 152.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Dragonrune Greatsword | 0.971 | 1.074 – 3.02 | 0.865 – 3.976 | 6.8 | 39% / 92% | 195,100 | 210.3 | 169.6 – 269.2 |  | 0.52 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Dragonrune Greatsword | 1.583 | 1.56 – 1.651 | 1.289 – 1.841 | 9 | 17% / 92% | 256,417 | 276.4 | 223.2 – 354.7 |  | 6.36 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Dragonrune Greatsword | 2.828 | 2.784 – 2.947 | 2.304 – 3.281 | 10 | 29% / 41% | 79,001 | 85.1 | 68.8 – 111.4 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Dragonrune Greatsword | 1.371 | 1.514 – 4.883 | 1.222 – 6.352 | 9.3 | 58% / 37% | 74,443 | 80.2 | 63.6 – 103.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Dragonrune Greatsword | 2.181 | 2.401 – 6.322 | 1.952 – 8.214 | 14.4 | 7% / 61% | 111,261 | 119.9 | 94.2 – 154.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Dragonrune Greatsword | 0.591 | 0.654 – 2.857 | 0.525 – 3.769 | 3.6 | 38% / 92% | 158,893 | 171.2 | 137.9 – 219 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Dragonrune Greatsword | 2.539 | 2.498 – 2.647 | 2.068 – 2.946 | 9.2 | 26% / 39% | 97,286 | 104.8 | 84.7 – 137.1 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Crush | Dragonrune Greatsword | 2.859 | 2.81 – 2.975 | 2.332 – 3.313 | 12.2 | 32% / 92% | 244,209 | 263.2 | 212.7 – 336.8 |  | 1.07 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Dragonrune Greatsword | 5.603 | 5.51 – 5.826 | 4.574 – 6.5 | 23.4 | 52% / 63% | 113,673 | 122.5 | 98.8 – 160.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Dragonrune Greatsword | 2.809 | 2.764 – 2.927 | 2.288 – 3.259 | 9.7 | 32% / 92% | 213,671 | 230.3 | 186 – 295.4 |  | 1.24 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Dragonrune Greatsword | 1.275 | 1.247 – 1.319 | 1.035 – 1.477 | 0.6 | 15% / 93% | 130,871 | 141.1 | 113.7 – 181.5 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Griffin 2H Crossbow | 0.308 | 0.295 – 0.354 | 0.232 – 1.913 | 461.6 | 93% / 2% | 21 | 0 | 0 – 0 | 529 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Griffin 2H Crossbow | 0.307 | 0.294 – 0.353 | 0.232 – 2.138 | 460.6 | 93% / 2% | 17 | 0 | 0 – 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Griffin 2H Crossbow | 0.309 | 0.296 – 0.356 | 0.233 – 2.337 | 463.7 | 93% / 2% | 8 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Griffin 2H Crossbow | 0.58 | 0.555 – 0.66 | 0.44 – 1.979 | 434.8 | 92% / 3% | 69 | 0.1 | 0.1 – 0.1 | 557 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Griffin 2H Crossbow | 0.579 | 0.554 – 0.659 | 0.439 – 2.21 | 434.1 | 92% / 3% | 36 | 0 | 0 – 0.1 | 558 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Griffin 2H Crossbow | 0.699 | 0.672 – 0.79 | 0.535 – 2.026 | 419.4 | 92% / 4% | 86 | 0.1 | 0.1 – 0.1 | 572 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Griffin 2H Crossbow | 0.844 | 0.811 – 0.955 | 0.644 – 2.483 | 422.2 | 92% / 3% | 46 | 0.1 | 0 – 0.1 | 570 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Griffin 2H Crossbow | 0.697 | 0.67 – 0.788 | 0.534 – 1.996 | 418.4 | 91% / 5% | 255 | 0.3 | 0.2 – 0.4 | 574 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Griffin 2H Crossbow | 0.928 | 0.896 – 1.048 | 0.721 – 2.048 | 397.8 | 9% / 5% | 166 | 0.2 | 0.1 – 0.2 | 594 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Griffin 2H Crossbow | 0.811 | 0.782 – 0.92 | 0.627 – 2.195 | 405.6 | 88% / 7% | 330 | 0.4 | 0.3 – 0.5 | 587 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Griffin 2H Crossbow | 1.583 | 1.551 – 1.737 | 1.279 – 2.226 | 296.8 | 88% / 7% | 446 | 0.5 | 0.4 – 0.7 | 698 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Griffin 2H Crossbow | 1.032 | 1 – 1.163 | 0.8 – 2.071 | 386.9 | 9% / 6% | 334 | 0.4 | 0.3 – 0.5 | 606 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Griffin 2H Crossbow | 0.944 | 0.909 – 1.067 | 0.73 – 2.483 | 404.4 | 91% / 6% | 182 | 0.2 | 0.1 – 0.3 | 588 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Griffin 2H Crossbow | 1.574 | 1.529 – 1.768 | 1.23 – 2.571 | 363.2 | 88% / 7% | 455 | 0.5 | 0.4 – 0.7 | 630 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Griffin 2H Crossbow | 1.229 | 1.195 – 1.391 | 0.962 – 2.229 | 368.8 | 85% / 14% | 2,100 | 2.3 | 1.7 – 3.1 | 624 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Griffin 2H Crossbow | 1.424 | 1.392 – 1.593 | 1.153 – 2.27 | 305.1 | 77% / 13% | 3,210 | 3.5 | 2.7 – 4.7 | 689 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Griffin 2H Crossbow | 1.603 | 1.561 – 1.771 | 1.294 – 2.286 | 320.7 | 87% / 1% | 1,164 | 1.2 | 1 – 1.7 | 673 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Griffin 2H Crossbow | 1.145 | 1.108 – 1.288 | 0.913 – 2.044 | 343.6 | 82% / 11% | 2,398 | 2.6 | 2 – 3.5 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Griffin 2H Crossbow | 2.106 | 2.073 – 2.274 | 1.744 – 2.832 | 210.6 | 84% / 12% | 1,567 | 1.7 | 1.3 – 2.2 | 785 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Griffin 2H Crossbow | 1.756 | 1.714 – 1.931 | 1.421 – 2.459 | 277.2 | 8% / 17% | 5,480 | 5.9 | 4.6 – 7.8 | 717 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Griffin 2H Crossbow | 1.884 | 1.837 – 2.078 | 1.523 – 2.77 | 313.9 | 87% / 11% | 1,606 | 1.7 | 1.3 – 2.4 | 680 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Griffin 2H Crossbow | 1.615 | 1.563 – 1.803 | 1.284 – 2.597 | 346 | 87% / 11% | 1,890 | 2 | 1.6 – 2.8 | 647 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Griffin 2H Crossbow | 1.365 | 1.321 – 1.534 | 1.09 – 2.21 | 341.3 | 79% / 18% | 4,102 | 4.4 | 3.4 – 6.1 | 652 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Griffin 2H Crossbow | 1.794 | 1.766 – 1.949 | 1.476 – 2.506 | 234 | 77% / 23% | 10,432 | 11.2 | 8.8 – 14.8 | 761 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Griffin 2H Crossbow | 1.718 | 1.692 – 1.861 | 1.419 – 2.364 | 214.7 | 71% / 23% | 7,426 | 8 | 6.3 – 10.5 | 781 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Griffin 2H Crossbow | 1.601 | 1.549 – 1.792 | 1.276 – 2.58 | 343 | 85% / 14% | 2,894 | 3.1 | 2.4 – 4.3 | 650 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Griffin 2H Crossbow | 1.681 | 1.658 – 1.81 | 1.395 – 2.268 | 201.7 | 74% / 16% | 5,165 | 5.6 | 4.4 – 7.3 | 794 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Griffin 2H Crossbow | 1.435 | 1.58 – 1.78 | 1.289 – 2.366 | 172.2 | 83% / 24% | 4,860 | 5.2 | 4 – 6.6 | 824 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Griffin 2H Crossbow | 1.61 | 1.587 – 1.73 | 1.341 – 2.135 | 178.9 | 68% / 18% | 11,868 | 12.8 | 10.1 – 16.7 | 818 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Griffin 2H Crossbow | 1.706 | 1.683 – 1.85 | 1.406 – 2.37 | 222.6 | 81% / 17% | 6,882 | 7.4 | 5.8 – 9.7 | 773 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Griffin 2H Crossbow | 2.06 | 2.015 – 2.208 | 1.708 – 2.613 | 206 | 87% / 16% | 7,658 | 8.2 | 6.5 – 10.9 | 790 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Griffin 2H Crossbow | 0.606 | 0.642 – 0.78 | 0.528 – 2.589 | 60.6 | 84% / 17% | 6,025 | 6.5 | 4.6 – 8.4 | 938 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Griffin 2H Crossbow | 2.045 | 2.005 – 2.196 | 1.702 – 2.637 | 191.7 | 77% / 27% | 14,165 | 15.3 | 12 – 19.9 | 804 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Griffin 2H Crossbow | 1.807 | 1.775 – 1.94 | 1.504 – 2.316 | 180.7 | 74% / 19% | 11,631 | 12.5 | 9.9 – 16.3 | 816 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Griffin 2H Crossbow | 2.107 | 2.072 – 2.289 | 1.733 – 2.953 | 234.1 | 83% / 18% | 4,865 | 5.2 | 4.1 – 6.9 | 761 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Griffin 2H Crossbow | 1.843 | 1.814 – 1.998 | 1.524 – 2.554 | 212.6 | 77% / 26% | 9,485 | 10.2 | 8.1 – 13.3 | 783 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Griffin 2H Crossbow | 1.726 | 1.7 – 1.844 | 1.441 – 2.18 | 161.8 | 68% / 19% | 8,042 | 8.7 | 6.8 – 11.3 | 835 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Griffin 2H Crossbow | 1.977 | 1.947 – 2.126 | 1.644 – 2.552 | 197.7 | 76% / 27% | 11,211 | 12.1 | 9.5 – 15.8 | 798 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Griffin 2H Crossbow | 2.122 | 2.084 – 2.282 | 1.766 – 2.747 | 192.9 | 73% / 22% | 12,357 | 13.3 | 10.5 – 17.4 | 803 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Griffin 2H Crossbow | 2.059 | 2.032 – 2.153 | 1.706 – 2.417 | 75.3 | 69% / 38% | 21,620 | 23.3 | 18.6 – 30.4 | 923 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Griffin 2H Crossbow | 2.016 | 1.992 – 2.132 | 1.675 – 2.458 | 114.1 | 65% / 37% | 22,516 | 24.3 | 19.2 – 31.3 | 884 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Griffin 2H Crossbow | 1.812 | 1.779 – 1.946 | 1.507 – 2.329 | 194.1 | 76% / 2% | 11,170 | 12 | 9.5 – 15.7 | 802 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Griffin 2H Crossbow | 1.995 | 1.964 – 2.124 | 1.663 – 2.498 | 166.3 | 71% / 33% | 20,334 | 21.9 | 17.1 – 28.5 | 830 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Griffin 2H Crossbow | 0.598 | 0.63 – 0.791 | 0.519 – 2.143 | 71.8 | 75% / 29% | 21,536 | 23.2 | 16.7 – 29.8 | 927 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Griffin 2H Crossbow | 2.303 | 2.268 – 2.478 | 1.916 – 2.992 | 197.4 | 81% / 22% | 7,107 | 7.7 | 6 – 10 | 799 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Griffin 2H Crossbow | 1.19 | 1.346 – 1.82 | 1.078 – 2.429 | 99.1 | 83% / 19% | 7,779 | 8.4 | 6.2 – 10.7 | 899 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Griffin 2H Crossbow | 1.797 | 1.773 – 1.917 | 1.494 – 2.278 | 141.8 | 63% / 3% | 12,588 | 13.6 | 10.7 – 17.6 | 855 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Griffin 2H Crossbow | 2 | 1.964 – 2.125 | 1.671 – 2.444 | 157.9 | 77% / 2% | 12,245 | 13.2 | 10.4 – 17.1 | 839 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Griffin 2H Crossbow | 0.572 | 0.606 – 0.71 | 0.498 – 1.982 | 61.3 | 73% / 21% | 18,873 | 20.3 | 15 – 26.2 | 938 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Griffin 2H Crossbow | 1.964 | 1.938 – 2.089 | 1.632 – 2.444 | 140.3 | 68% / 39% | 25,943 | 28 | 22.1 – 36.2 | 857 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Griffin 2H Crossbow | 0.514 | 0.546 – 0.622 | 0.449 – 1.82 | 41.7 | 61% / 24% | 15,811 | 17 | 12.8 – 22.1 | 958 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Griffin 2H Crossbow | 1.893 | 1.861 – 2.012 | 1.582 – 2.324 | 157.8 | 73% / 22% | 13,166 | 14.2 | 11.1 – 18.4 | 839 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Griffin 2H Crossbow | 0.487 | 0.518 – 0.599 | 0.427 – 1.695 | 44.3 | 59% / 25% | 26,452 | 28.5 | 21.4 – 37.1 | 955 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Griffin 2H Crossbow | 1.692 | 1.672 – 1.775 | 1.4 – 2.02 | 78.1 | 58% / 28% | 20,301 | 21.9 | 17.5 – 28.6 | 920 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Griffin 2H Crossbow | 1.772 | 1.752 – 1.876 | 1.475 – 2.175 | 118.1 | 59% / 34% | 25,645 | 27.6 | 21.8 – 35.7 | 880 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Griffin 2H Crossbow | 1.395 | 1.377 – 1.504 | 1.163 – 1.895 | 149.4 | 53% / 35% | 33,310 | 35.9 | 28.3 – 46.6 | 848 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Griffin 2H Crossbow | 1.616 | 1.599 – 1.705 | 1.34 – 1.968 | 105.4 | 58% / 27% | 19,231 | 20.7 | 16.4 – 26.7 | 893 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Griffin 2H Crossbow | 0.789 | 0.783 – 0.838 | 0.658 – 0.967 | 59.2 | 27% / 23% | 22,980 | 24.8 | 19.9 – 32.2 | 940 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Griffin 2H Crossbow | 0.654 | 0.693 – 0.801 | 0.572 – 2.575 | 56.1 | 79% / 25% | 19,733 | 21.3 | 15.5 – 27.4 | 943 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Griffin 2H Crossbow | 1.585 | 1.559 – 1.724 | 1.304 – 2.256 | 237.8 | 65% / 3% | 21,744 | 23.4 | 18.3 – 30.8 | 758 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Griffin 2H Crossbow | 1.485 | 1.664 – 2.245 | 1.342 – 3.006 | 92.8 | 83% / 25% | 11,730 | 12.6 | 9.5 – 16.1 | 905 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Griffin 2H Crossbow | 1.913 | 1.888 – 2.029 | 1.589 – 2.311 | 122.1 | 69% / 25% | 22,959 | 24.7 | 19.6 – 32 | 876 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Griffin 2H Crossbow | 1.779 | 1.757 – 1.865 | 1.475 – 2.096 | 72.1 | 54% / 5% | 48,175 | 51.9 | 41.6 – 67.6 | 926 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Griffin 2H Crossbow | 2.197 | 2.17 – 2.332 | 1.827 – 2.698 | 129.3 | 68% / 28% | 14,107 | 15.2 | 12 – 19.7 | 868 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Griffin 2H Crossbow | 1.203 | 1.19 – 1.271 | 0.997 – 1.471 | 75.2 | 39% / 38% | 39,583 | 42.7 | 34.1 – 55.6 | 923 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Griffin 2H Crossbow | 0.544 | 0.577 – 0.649 | 0.475 – 2.075 | 41.9 | 71% / 26% | 25,983 | 28 | 20.8 – 36.4 | 957 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Griffin 2H Crossbow | 1.77 | 1.746 – 1.871 | 1.464 – 2.13 | 93.2 | 57% / 48% | 43,999 | 47.4 | 37.6 – 61.2 | 905 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Griffin 2H Crossbow | 0.925 | 1.032 – 1.828 | 0.833 – 2.373 | 53.4 | 76% / 3% | 35,484 | 38.2 | 29.1 – 49 | 946 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Griffin 2H Crossbow | 2.629 | 2.589 – 2.757 | 2.171 – 3.13 | 98.6 | 77% / 28% | 23,078 | 24.9 | 19.7 – 32 | 900 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Griffin 2H Crossbow | 1.44 | 1.421 – 1.508 | 1.194 – 1.695 | 70.8 | 48% / 35% | 28,635 | 30.9 | 24.7 – 40.2 | 928 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Griffin 2H Crossbow | 1.22 | 1.355 – 1.922 | 1.097 – 2.495 | 66.6 | 72% / 5% | 38,809 | 41.8 | 32 – 53.9 | 932 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Griffin 2H Crossbow | 1.175 | 1.313 – 1.76 | 1.058 – 2.317 | 70.5 | 76% / 29% | 29,400 | 31.7 | 24.2 – 40.8 | 928 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Griffin 2H Crossbow | 1.79 | 1.978 – 2.303 | 1.619 – 2.978 | 85.2 | 79% / 35% | 33,108 | 35.7 | 27.3 – 45.9 | 913 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Griffin 2H Crossbow | 0.721 | 0.758 – 0.835 | 0.625 – 2.119 | 35.5 | 68% / 3% | 38,083 | 41 | 31.7 – 53.4 | 964 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Griffin 2H Crossbow | 0.724 | 0.765 – 0.848 | 0.628 – 2.397 | 35.6 | 64% / 32% | 32,904 | 35.5 | 27.1 – 46.2 | 964 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Griffin 2H Crossbow | 0.696 | 0.735 – 0.817 | 0.605 – 2.17 | 34.2 | 63% / 47% | 46,622 | 50.2 | 38.6 – 65.5 | 965 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Griffin 2H Crossbow | 2.129 | 2.104 – 2.248 | 1.766 – 2.566 | 106.5 | 63% / 33% | 28,516 | 30.7 | 24.3 – 39.6 | 892 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Griffin 2H Crossbow | 0.997 | 0.987 – 1.045 | 0.822 – 1.163 | 27.2 | 36% / 44% | 46,410 | 50 | 40.3 – 65.4 | 972 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Griffin 2H Crossbow | 1.086 | 1.079 – 1.145 | 0.9 – 1.289 | 47.9 | 36% / 39% | 55,895 | 60.2 | 48.4 – 78.7 | 951 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Griffin 2H Crossbow | 0.817 | 0.862 – 0.96 | 0.711 – 2.735 | 38.3 | 74% / 33% | 35,220 | 38 | 28.8 – 49.4 | 961 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Griffin 2H Crossbow | 1.751 | 1.727 – 1.841 | 1.446 – 2.088 | 87.6 | 62% / 31% | 39,073 | 42.1 | 33.4 – 54.6 | 911 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Griffin 2H Crossbow | 1.373 | 1.36 – 1.442 | 1.138 – 1.616 | 48.5 | 41% / 6% | 76,726 | 82.7 | 66.4 – 108 | 951 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Griffin 2H Crossbow | 1.679 | 1.659 – 1.766 | 1.392 – 1.986 | 72 | 52% / 56% | 71,864 | 77.5 | 62 – 100.9 | 927 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Griffin 2H Crossbow | 0.829 | 0.91 – 1.721 | 0.743 – 2.221 | 36.1 | 63% / 61% | 77,933 | 84 | 64.7 – 108.3 | 963 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Griffin 2H Crossbow | 1.675 | 1.657 – 1.766 | 1.389 – 1.982 | 67.9 | 52% / 57% | 70,320 | 75.8 | 60.9 – 98.6 | 931 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Griffin 2H Crossbow | 1.524 | 1.509 – 1.606 | 1.267 – 1.8 | 62.6 | 47% / 55% | 72,793 | 78.5 | 63.1 – 101.8 | 936 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Griffin 2H Crossbow | 1.407 | 1.394 – 1.479 | 1.169 – 1.661 | 53.4 | 48% / 38% | 51,012 | 55 | 44.2 – 71.7 | 946 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Griffin 2H Crossbow | 2.452 | 2.409 – 2.561 | 2.019 – 2.881 | 91.9 | 72% / 38% | 33,835 | 36.5 | 28.9 – 47.1 | 906 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Griffin 2H Crossbow | 1.41 | 1.397 – 1.48 | 1.169 – 1.644 | 49.2 | 48% / 4% | 65,113 | 70.2 | 56.4 – 91.6 | 950 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Griffin 2H Crossbow | 0.966 | 0.956 – 1.012 | 0.797 – 1.128 | 23.8 | 32% / 36% | 55,321 | 59.6 | 48.1 – 78 | 976 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Griffin 2H Crossbow | 0.49 | 0.539 – 1.458 | 0.439 – 1.89 | 18.9 | 59% / 46% | 62,437 | 67.3 | 52.4 – 86.7 | 981 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Griffin 2H Crossbow | 1.762 | 1.743 – 1.844 | 1.464 – 2.059 | 63.7 | 6% / 35% | 48,438 | 52.2 | 42 – 67.8 | 935 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Griffin 2H Crossbow | 2.363 | 2.334 – 2.48 | 1.954 – 2.82 | 80.6 | 71% / 39% | 39,233 | 42.3 | 33.7 – 55.1 | 918 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Griffin 2H Crossbow | 1.249 | 1.237 – 1.31 | 1.034 – 1.463 | 40.3 | 42% / 42% | 63,084 | 68 | 54.6 – 89 | 959 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Griffin 2H Crossbow | 2.402 | 2.371 – 2.511 | 1.991 – 2.812 | 73.5 | 7% / 4% | 41,315 | 44.5 | 35.6 – 58 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Griffin 2H Crossbow | 1.478 | 1.465 – 1.553 | 1.226 – 1.736 | 48.7 | 51% / 42% | 78,838 | 85 | 68.3 – 111 | 950 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Griffin 2H Crossbow | 2.415 | 2.378 – 2.514 | 1.985 – 2.796 | 58 | 69% / 42% | 44,128 | 47.6 | 38.2 – 61.8 | 941 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Griffin 2H Crossbow | 0.187 | 0.207 – 1.201 | 0.166 – 1.58 | 2.8 | 53% / 56% | 68,117 | 73.4 | 59.1 – 95.6 | 997 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Griffin 2H Crossbow | 1.57 | 1.556 – 1.65 | 1.301 – 1.844 | 47.6 | 44% / 5% | 62,958 | 67.8 | 54.5 – 88.7 | 952 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Griffin 2H Crossbow | 2.046 | 1.998 – 2.118 | 1.672 – 2.374 | 16.4 | 61% / 56% | 63,548 | 68.5 | 55.4 – 89.9 | 983 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Griffin 2H Crossbow | 1.04 | 1.03 – 1.091 | 0.859 – 1.215 | 24 | 32% / 67% | 107,622 | 116 | 93.5 – 151.8 | 976 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Griffin 2H Crossbow | 1.734 | 1.714 – 1.815 | 1.44 – 2.031 | 65 | 54% / 64% | 100,890 | 108.7 | 87.5 – 141.2 | 934 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Griffin 2H Crossbow | 0.547 | 0.571 – 0.632 | 0.471 – 1.603 | 17.6 | 42% / 52% | 75,629 | 81.5 | 64.9 – 106.3 | 982 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Griffin 2H Crossbow | 2.403 | 2.378 – 2.513 | 1.998 – 2.805 | 62.7 | 71% / 51% | 95,621 | 103.1 | 82.9 – 133.7 | 936 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Griffin 2H Crossbow | 0.096 | 0.106 – 1.173 | 0.085 – 1.549 | 1.3 | 51% / 53% | 113,789 | 122.6 | 98.6 – 159.5 | 999 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Griffin 2H Crossbow | 0.613 | 0.642 – 0.713 | 0.529 – 1.82 | 20.4 | 49% / 48% | 65,037 | 70.1 | 55.7 – 91.4 | 979 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Griffin 2H Crossbow | 1.443 | 1.583 – 1.816 | 1.296 – 2.344 | 48.6 | 67% / 63% | 89,534 | 96.5 | 76.1 – 124.8 | 950 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Griffin 2H Crossbow | 0.915 | 0.906 – 0.96 | 0.754 – 1.066 | 31.2 | 3% / 48% | 74,214 | 80 | 64.3 – 104.8 | 968 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Griffin 2H Crossbow | 1.352 | 1.338 – 1.409 | 1.109 – 1.576 | 27 | 39% / 55% | 92,281 | 99.5 | 80 – 130 | 972 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Griffin 2H Crossbow | 1.172 | 1.157 – 1.222 | 0.962 – 1.367 | 23.4 | 37% / 67% | 115,841 | 124.8 | 100.7 – 163.4 | 976 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Griffin 2H Crossbow | 1.236 | 1.221 – 1.288 | 1.013 – 1.442 | 24.7 | 44% / 78% | 169,932 | 183.1 | 147.5 – 239.6 | 975 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Griffin 2H Crossbow | 1.016 | 1.129 – 1.406 | 0.912 – 1.844 | 33.1 | 52% / 62% | 113,882 | 122.7 | 98 – 159.4 | 966 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Griffin 2H Crossbow | 0.662 | 0.688 – 0.755 | 0.569 – 1.475 | 13.2 | 38% / 56% | 30,735 | 33.1 | 26.7 – 43.2 | 986 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Griffin 2H Crossbow | 1.347 | 1.337 – 1.413 | 1.112 – 1.578 | 32.3 | 43% / 71% | 146,632 | 158 | 127 – 207.3 | 967 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Griffin 2H Crossbow | 0.858 | 0.847 – 0.895 | 0.704 – 1.001 | 21.5 | 29% / 5% | 119,273 | 128.6 | 103.8 – 168.4 | 978 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Griffin 2H Crossbow | 0.246 | 0.272 – 1.167 | 0.219 – 1.534 | 5.9 | 48% / 55% | 99,136 | 106.8 | 85.2 – 138.5 | 994 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Griffin 2H Crossbow | 0.777 | 0.767 – 0.81 | 0.635 – 0.906 | 16.6 | 27% / 56% | 118,435 | 127.6 | 103.3 – 167.6 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Griffin 2H Crossbow | 0.502 | 0.573 – 0.955 | 0.461 – 1.294 | 4.2 | 53% / 58% | 126,514 | 136.3 | 109.8 – 178.1 | 996 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Griffin 2H Crossbow | 0.619 | 0.639 – 0.704 | 0.532 – 1.12 | 6.8 | 33% / 64% | 118,085 | 127.3 | 102.6 – 166.4 | 993 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Griffin 2H Crossbow | 0.84 | 0.879 – 0.974 | 0.727 – 2.348 | 26.2 | 64% / 5% | 85,383 | 92 | 72.8 – 120.1 | 973 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Griffin 2H Crossbow | 1.811 | 1.79 – 1.891 | 1.491 – 2.102 | 38.8 | 53% / 57% | 123,562 | 133.2 | 106.9 – 174.5 | 960 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Griffin 2H Crossbow | 0.814 | 0.804 – 0.849 | 0.665 – 0.95 | 16.5 | 26% / 72% | 145,251 | 156.5 | 126.6 – 205.5 | 983 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Griffin 2H Crossbow | 2.221 | 2.192 – 2.312 | 1.821 – 2.574 | 43.5 | 73% / 7% | 163,538 | 176.2 | 141.5 – 230.7 | 956 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Griffin 2H Crossbow | 0.575 | 0.567 – 0.6 | 0.469 – 0.669 | 11.7 | 2% / 58% | 120,700 | 130.1 | 105.1 – 170.4 | 988 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Griffin 2H Crossbow | 1.912 | 1.887 – 1.988 | 1.569 – 2.217 | 37 | 57% / 58% | 105,992 | 114.2 | 91.7 – 149.8 | 962 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Griffin 2H Crossbow | 0.689 | 0.679 – 0.718 | 0.562 – 0.8 | 12.5 | 25% / 59% | 129,855 | 139.9 | 113.1 – 183.4 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Griffin 2H Crossbow | 0.874 | 0.86 – 0.911 | 0.714 – 1.014 | 15.4 | 31% / 55% | 129,984 | 140.1 | 113.3 – 184 | 984 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Griffin 2H Crossbow | 0.738 | 0.727 – 0.769 | 0.602 – 0.857 | 12.6 | 24% / 74% | 153,920 | 165.9 | 134.1 – 217.5 | 987 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Griffin 2H Crossbow | 0.827 | 0.816 – 0.862 | 0.675 – 0.961 | 12.7 | 31% / 56% | 135,590 | 146.1 | 118.1 – 191.6 | 987 Jadestone Bolts | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Griffin 2H Crossbow | 1.036 | 1.019 – 1.08 | 0.846 – 1.202 | 19.8 | 37% / 51% | 128,687 | 138.7 | 112.2 – 181.8 | 980 Jadestone Bolts | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Griffin 2H Crossbow | 0.932 | 0.916 – 0.97 | 0.761 – 1.081 | 14.3 | 31% / 72% | 161,505 | 174.1 | 140.7 – 228.4 | 985 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Griffin 2H Crossbow | 1.786 | 1.756 – 1.854 | 1.457 – 2.067 | 27.5 | 54% / 6% | 124,530 | 134.2 | 108 – 175.5 | 972 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Griffin 2H Crossbow | 0.696 | 0.687 – 0.728 | 0.571 – 0.814 | 12.9 | 23% / 67% | 146,399 | 157.8 | 127.5 – 206.9 | 987 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Griffin 2H Crossbow | 0.626 | 0.614 – 0.648 | 0.509 – 0.727 | 2.9 | 21% / 78% | 159,868 | 172.3 | 138.9 – 225.2 | 997 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Griffin 2H Crossbow | 1.259 | 1.241 – 1.31 | 1.028 – 1.462 | 22.5 | 38% / 57% | 120,393 | 129.8 | 104.7 – 169.9 | 977 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Griffin 2H Crossbow | 0.974 | 0.96 – 1.015 | 0.796 – 1.131 | 17.4 | 36% / 52% | 138,166 | 148.9 | 120.5 – 195.4 | 982 Jadestone Bolts | 0.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Griffin 2H Crossbow | 1.561 | 1.528 – 1.615 | 1.273 – 1.809 | 12.7 | 49% / 67% | 122,871 | 132.4 | 107 – 173.6 | 987 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Griffin 2H Crossbow | 1.123 | 1.107 – 1.171 | 0.917 – 1.304 | 19.2 | 42% / 52% | 139,366 | 150.2 | 121.6 – 197 | 980 Jadestone Bolts | 0.98 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Griffin 2H Crossbow | 0.883 | 0.871 – 0.921 | 0.722 – 1.027 | 17.9 | 29% / 73% | 213,524 | 230.1 | 186.2 – 302 | 982 Jadestone Bolts | 1.91 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Griffin 2H Crossbow | 0 | 0 – 0.781 | 0 – 1.024 | — | 36% / 67% |  |  | 115.1 – 191.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Griffin 2H Crossbow | 0.144 | 0.159 – 0.515 | 0.128 – 0.682 | 2.6 | 22% / 62% | 140,606 | 151.5 | 122 – 197.8 | 997 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Griffin 2H Crossbow | 0.672 | 0.659 – 0.698 | 0.546 – 0.779 | 4.8 | 22% / 75% | 149,858 | 161.5 | 130.3 – 211.3 | 995 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Powerful | Griffin 2H Crossbow | 1.033 | 1.018 – 1.077 | 0.844 – 1.201 | 19.9 | 31% / 63% | 99,739 | 107.5 | 87 – 140.9 | 980 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Griffin 2H Crossbow | 0.513 | 0.505 – 0.535 | 0.418 – 0.597 | 10.4 | 18% / 62% | 160,309 | 172.8 | 139.6 – 226.1 | 989 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Powerful | Griffin 2H Crossbow | 0.703 | 0.694 – 0.733 | 0.575 – 0.821 | 15.1 | 22% / 75% | 166,938 | 179.9 | 145.5 – 236.2 | 985 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Griffin 2H Crossbow | 0.548 | 0.54 – 0.571 | 0.447 – 0.639 | 10.5 | 18% / 72% | 190,481 | 205.3 | 165.9 – 268.7 | 989 Jadestone Bolts | 1.96 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Griffin 2H Crossbow | 0.605 | 0.596 – 0.631 | 0.493 – 0.703 | 11.9 | 22% / 63% | 145,348 | 156.7 | 126.6 – 205.2 | 988 Jadestone Bolts | 4.39 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Griffin 2H Crossbow | 0.798 | 0.786 – 0.832 | 0.652 – 0.927 | 16.5 | 29% / 58% | 135,136 | 145.6 | 117.8 – 191.2 | 983 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Griffin 2H Crossbow | 0.597 | 0.659 – 1.214 | 0.534 – 1.592 | 14.3 | 47% / 73% | 146,168 | 157.5 | 126.3 – 204.8 | 985 Jadestone Bolts | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Griffin 2H Crossbow | 0.755 | 0.832 – 1.588 | 0.676 – 2.084 | 17.7 | 57% / 59% | 109,777 | 118.3 | 93.9 – 153.6 | 982 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Griffin 2H Crossbow | 0.986 | 0.973 – 1.029 | 0.806 – 1.148 | 18.6 | 3% / 64% | 155,314 | 167.4 | 135.5 – 219.6 | 981 Jadestone Bolts | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Griffin 2H Crossbow | 0.587 | 0.575 – 0.609 | 0.477 – 0.68 | 6.9 | 22% / 62% | 131,925 | 142.2 | 114.8 – 185.9 | 993 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Griffin 2H Crossbow | 0.256 | 0.283 – 1.078 | 0.228 – 1.419 | 5.8 | 46% / 59% | 129,442 | 139.5 | 111.9 – 181.2 | 994 Jadestone Bolts | 0.73 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Griffin 2H Crossbow | 0.441 | 0.487 – 1.43 | 0.393 – 1.865 | 9.7 | 56% / 71% | 144,284 | 155.5 | 123.7 – 201.2 | 990 Jadestone Bolts | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Griffin 2H Crossbow | 0.552 | 0.609 – 1.558 | 0.493 – 2.033 | 11.2 | 56% / 6% | 91,242 | 98.3 | 78.3 – 127.5 | 989 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Griffin 2H Crossbow | 0.751 | 0.739 – 0.78 | 0.612 – 0.87 | 9.1 | 28% / 6% | 161,327 | 173.9 | 140.4 – 227.4 | 991 Jadestone Bolts | 1.29 | Drowned Abyss |
| Drowned One | 95 | Powerful | Griffin 2H Crossbow | 1.641 | 1.613 – 1.706 | 1.34 – 1.904 | 23.4 | 5% / 63% | 146,570 | 158 | 127.4 – 206.8 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Griffin 2H Crossbow | 0.524 | 0.516 – 0.546 | 0.426 – 0.608 | 7.3 | 17% / 73% | 147,855 | 159.3 | 128.6 – 208.3 | 992 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Griffin 2H Crossbow | 1.617 | 1.593 – 1.686 | 1.321 – 1.877 | 18.7 | 5% / 64% | 129,833 | 139.9 | 113.2 – 183.6 | 981 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Griffin 2H Crossbow | 0.812 | 0.795 – 0.841 | 0.659 – 0.942 | 1.3 | 25% / 7% | 87,776 | 94.6 | 76.2 – 123.5 | 999 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |

### Mốc 99

480 dòng (quái × stance cho Strength XP).

| Quái | Lv | Stance | Đồ | Strength XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Slash | Dragonrune Greatsword | 0.74 | 0.711 – 0.858 | 0.554 – 5.122 | 476 | 94% / 1% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragonrune Greatsword | 0.729 | 0.7 – 0.843 | 0.548 – 5.7 | 468.9 | 94% / 2% | 6 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragonrune Greatsword | 0.729 | 0.699 – 0.842 | 0.547 – 4.646 | 468.4 | 93% / 2% | 25 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragonrune Greatsword | 1.387 | 1.326 – 1.584 | 1.051 – 5.345 | 446 | 93% / 2% | 36 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragonrune Greatsword | 1.404 | 1.342 – 1.605 | 1.063 – 5.85 | 451.3 | 94% / 2% | 14 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragonrune Greatsword | 1.724 | 1.648 – 1.967 | 1.306 – 5.374 | 443.2 | 93% / 3% | 44 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragonrune Greatsword | 1.925 | 1.846 – 2.168 | 1.481 – 5.008 | 412.4 | 92% / 3% | 124 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragonrune Greatsword | 1.698 | 1.625 – 1.934 | 1.288 – 5.329 | 436.6 | 92% / 4% | 140 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragonrune Greatsword | 2.275 | 2.187 – 2.569 | 1.739 – 5.55 | 417.9 | 93% / 4% | 87 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragonrune Greatsword | 2.026 | 1.941 – 2.307 | 1.538 – 5.898 | 434.2 | 92% / 6% | 149 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragonrune Greatsword | 4.175 | 4.035 – 4.595 | 3.283 – 5.921 | 335.5 | 92% / 6% | 232 | 0.1 | 0.1 – 0.2 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragonrune Greatsword | 2.55 | 2.448 – 2.875 | 1.965 – 5.514 | 409.8 | 91% / 4% | 177 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragonrune Greatsword | 2.167 | 2.095 – 2.452 | 1.684 – 4.899 | 398.1 | 88% / 6% | 456 | 0.3 | 0.2 – 0.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragonrune Greatsword | 3.397 | 3.29 – 3.779 | 2.726 – 5.333 | 335.9 | 87% / 8% | 987 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragonrune Greatsword | 3.063 | 2.959 – 3.454 | 2.378 – 6.108 | 393.8 | 9% / 11% | 990 | 0.6 | 0.5 – 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragonrune Greatsword | 3.925 | 3.812 – 4.392 | 3.052 – 6.439 | 360.5 | 9% / 1% | 1,486 | 1 | 0.7 – 1.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragonrune Greatsword | 3.965 | 3.835 – 4.409 | 3.128 – 6.12 | 339.9 | 90% / 7% | 618 | 0.4 | 0.3 – 0.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragonrune Greatsword | 2.856 | 2.775 – 3.217 | 2.235 – 5.606 | 367.2 | 87% / 8% | 1,318 | 0.8 | 0.6 – 1.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragonrune Greatsword | 4.46 | 4.373 – 4.79 | 3.711 – 5.722 | 191.1 | 81% / 13% | 2,938 | 1.9 | 1.5 – 2.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragonrune Greatsword | 4.677 | 4.559 – 5.138 | 3.778 – 6.796 | 316.5 | 89% / 13% | 2,867 | 1.8 | 1.4 – 2.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragonrune Greatsword | 3.832 | 3.743 – 4.206 | 3.105 – 5.472 | 273.7 | 8% / 13% | 2,951 | 1.9 | 1.5 – 2.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragonrune Greatsword | 3.374 | 3.294 – 3.774 | 2.73 – 5.112 | 309.8 | 8% / 13% | 3,463 | 2.2 | 1.7 – 3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragonrune Greatsword | 3.468 | 3.372 – 3.892 | 2.685 – 6.181 | 371.6 | 88% / 15% | 2,286 | 1.5 | 1.1 – 2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragonrune Greatsword | 5.06 | 4.944 – 5.56 | 4.089 – 7.09 | 282.9 | 87% / 18% | 5,598 | 3.6 | 2.8 – 4.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragonrune Greatsword | 5.169 | 5.047 – 5.66 | 4.186 – 7.187 | 276.9 | 88% / 18% | 4,054 | 2.6 | 2 – 3.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragonrune Greatsword | 3.222 | 3.158 – 3.585 | 2.602 – 4.972 | 295.9 | 76% / 16% | 4,871 | 3.1 | 2.4 – 4.2 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragonrune Greatsword | 4.645 | 4.566 – 5.051 | 3.818 – 6.536 | 238.9 | 82% / 12% | 2,994 | 1.9 | 1.5 – 2.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragonrune Greatsword | 3.949 | 4.336 – 4.956 | 3.533 – 6.439 | 203.1 | 9% / 19% | 2,759 | 1.8 | 1.3 – 2.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragonrune Greatsword | 4.682 | 4.612 – 5.074 | 3.857 – 6.362 | 223 | 78% / 14% | 6,861 | 4.4 | 3.5 – 5.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragonrune Greatsword | 4.612 | 4.513 – 5.034 | 3.758 – 6.46 | 257.8 | 84% / 13% | 4,217 | 2.7 | 2.1 – 3.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragonrune Greatsword | 5.133 | 5.051 – 5.557 | 4.23 – 6.973 | 220 | 87% / 13% | 4,832 | 3.1 | 2.5 – 4.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragonrune Greatsword | 1.231 | 1.306 – 1.516 | 1.079 – 4.832 | 52.8 | 72% / 19% | 9,098 | 5.8 | 4.3 – 7.6 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragonrune Greatsword | 5.753 | 5.62 – 6.195 | 4.729 – 7.61 | 231.2 | 87% / 21% | 8,462 | 5.4 | 4.3 – 7.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragonrune Greatsword | 4.795 | 4.721 – 5.169 | 3.976 – 6.381 | 205.5 | 78% / 15% | 7,051 | 4.5 | 3.6 – 5.9 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragonrune Greatsword | 4.069 | 4.007 – 4.381 | 3.386 – 5.364 | 193.8 | 71% / 2% | 7,634 | 4.9 | 3.9 – 6.4 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragonrune Greatsword | 5.249 | 5.129 – 5.702 | 4.274 – 7.288 | 259.6 | 87% / 21% | 5,589 | 3.6 | 2.8 – 4.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragonrune Greatsword | 5.041 | 4.964 – 5.427 | 4.183 – 6.517 | 202.5 | 79% / 15% | 4,766 | 3.1 | 2.4 – 4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragonrune Greatsword | 5.448 | 5.357 – 5.894 | 4.481 – 7.495 | 233.5 | 87% / 22% | 6,769 | 4.3 | 3.4 – 5.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragonrune Greatsword | 4.17 | 4.107 – 4.456 | 3.48 – 5.276 | 162.5 | 68% / 24% | 18,856 | 12.1 | 9.5 – 15.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragonrune Greatsword | 6.602 | 6.47 – 6.915 | 5.468 – 7.759 | 103.5 | 85% / 3% | 13,270 | 8.5 | 6.8 – 11 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragonrune Greatsword | 6.521 | 6.403 – 6.911 | 5.451 – 7.952 | 158.2 | 83% / 29% | 13,287 | 8.5 | 6.7 – 11.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragonrune Greatsword | 4.683 | 4.609 – 5.074 | 3.869 – 6.426 | 215 | 79% / 15% | 6,886 | 4.4 | 3.5 – 5.8 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragonrune Greatsword | 5.925 | 5.821 – 6.369 | 4.904 – 7.585 | 211.6 | 85% / 25% | 11,948 | 7.7 | 6.1 – 10.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragonrune Greatsword | 1.678 | 1.755 – 2.224 | 1.456 – 6.107 | 86.3 | 87% / 23% | 13,493 | 8.7 | 6 – 11 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragonrune Greatsword | 4.028 | 3.969 – 4.297 | 3.356 – 5.058 | 148 | 64% / 24% | 11,059 | 7.1 | 5.6 – 9.2 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragonrune Greatsword | 3.591 | 4.024 – 4.834 | 3.257 – 6.414 | 128.2 | 86% / 15% | 4,931 | 3.2 | 2.4 – 4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragonrune Greatsword | 6.084 | 5.97 – 6.52 | 5.044 – 7.671 | 205.8 | 86% / 24% | 7,384 | 4.8 | 3.7 – 6.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragonrune Greatsword | 5.427 | 5.327 – 5.812 | 4.518 – 6.803 | 183.6 | 81% / 16% | 7,805 | 5 | 4 – 6.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragonrune Greatsword | 1.47 | 1.551 – 1.865 | 1.277 – 5.453 | 67.5 | 77% / 16% | 12,050 | 7.8 | 5.6 – 9.9 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragonrune Greatsword | 6.068 | 5.957 – 6.508 | 5.045 – 7.676 | 185.7 | 84% / 31% | 15,957 | 10.3 | 8.1 – 13.4 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragonrune Greatsword | 1.544 | 1.635 – 1.861 | 1.348 – 5.768 | 53.7 | 75% / 18% | 9,984 | 6.4 | 4.7 – 8.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragonrune Greatsword | 5.031 | 4.942 – 5.399 | 4.187 – 6.434 | 179.7 | 76% / 17% | 8,247 | 5.3 | 4.2 – 6.9 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragonrune Greatsword | 1.477 | 1.564 – 1.821 | 1.291 – 5.386 | 57.6 | 73% / 19% | 16,731 | 10.8 | 7.9 – 13.9 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragonrune Greatsword | 6.096 | 6.014 – 6.455 | 5.063 – 7.361 | 120.6 | 81% / 21% | 12,407 | 8 | 6.3 – 10.3 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragonrune Greatsword | 6.365 | 6.247 – 6.789 | 5.299 – 7.836 | 181.9 | 85% / 27% | 15,361 | 9.9 | 7.8 – 12.9 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragonrune Greatsword | 4.971 | 4.9 – 5.396 | 4.09 – 6.897 | 228.3 | 79% / 28% | 19,738 | 12.7 | 10 – 16.7 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragonrune Greatsword | 5.147 | 5.071 – 5.475 | 4.283 – 6.376 | 143.9 | 73% / 2% | 11,839 | 7.6 | 6 – 9.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragonrune Greatsword | 2.61 | 2.583 – 2.774 | 2.165 – 3.216 | 83.9 | 34% / 18% | 14,969 | 9.6 | 7.7 – 12.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragonrune Greatsword | 1.169 | 1.241 – 1.407 | 1.02 – 4.332 | 43 | 6% / 28% | 27,840 | 17.9 | 13.3 – 23.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragonrune Greatsword | 2.998 | 2.968 – 3.233 | 2.495 – 4.16 | 192.7 | 56% / 33% | 32,010 | 20.6 | 16.2 – 26.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragonrune Greatsword | 2.386 | 2.677 – 4.268 | 2.151 – 5.61 | 63.9 | 74% / 28% | 16,876 | 10.8 | 8.2 – 13.9 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragonrune Greatsword | 5.24 | 5.159 – 5.566 | 4.359 – 6.427 | 143.3 | 73% / 19% | 14,580 | 9.4 | 7.4 – 12.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragonrune Greatsword | 6.58 | 6.463 – 6.938 | 5.453 – 7.912 | 114.3 | 79% / 39% | 29,771 | 19.1 | 15.1 – 24.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragonrune Greatsword | 4.168 | 4.12 – 4.399 | 3.457 – 5.052 | 105.1 | 61% / 31% | 19,940 | 12.8 | 10.1 – 16.5 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragonrune Greatsword | 6.029 | 5.925 – 6.404 | 5.034 – 7.484 | 161.5 | 8% / 3% | 23,476 | 15.1 | 11.8 – 19.6 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragonrune Greatsword | 1.433 | 1.52 – 1.736 | 1.254 – 5.816 | 47.2 | 76% / 2% | 17,460 | 11.2 | 8.3 – 14.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragonrune Greatsword | 6.182 | 6.089 – 6.574 | 5.138 – 7.576 | 139.4 | 8% / 37% | 27,261 | 17.5 | 13.9 – 22.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragonrune Greatsword | 2.993 | 3.345 – 5.102 | 2.702 – 6.687 | 74 | 81% / 23% | 23,481 | 15.1 | 11.4 – 19.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragonrune Greatsword | 4.103 | 4.053 – 4.293 | 3.405 – 4.796 | 66 | 55% / 31% | 32,851 | 21.1 | 17 – 27.4 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragonrune Greatsword | 5.802 | 5.714 – 6.13 | 4.815 – 6.983 | 122.3 | 77% / 27% | 17,702 | 11.4 | 9 – 14.7 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragonrune Greatsword | 3.94 | 4.428 – 5.819 | 3.567 – 7.646 | 92.1 | 85% / 39% | 24,856 | 16 | 12 – 20.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragonrune Greatsword | 3.508 | 3.931 – 4.874 | 3.173 – 6.487 | 90.2 | 79% / 22% | 18,938 | 12.2 | 9.2 – 15.6 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragonrune Greatsword | 2.871 | 3.169 – 3.894 | 2.573 – 5.068 | 58.6 | 64% / 39% | 46,090 | 29.6 | 23.2 – 38.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragonrune Greatsword | 1.953 | 2.062 – 2.285 | 1.694 – 6.147 | 41.2 | 74% / 23% | 25,814 | 16.6 | 12.6 – 21.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragonrune Greatsword | 1.426 | 1.5 – 1.659 | 1.237 – 4.298 | 30.1 | 55% / 36% | 44,573 | 28.7 | 22.2 – 37.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragonrune Greatsword | 2.223 | 2.345 – 2.609 | 1.944 – 7.304 | 46.9 | 82% / 37% | 31,030 | 19.9 | 15 – 26 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragonrune Greatsword | 3.845 | 3.794 – 4.037 | 3.176 – 4.587 | 82.4 | 54% / 36% | 39,355 | 25.3 | 20.1 – 32.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragonrune Greatsword | 4.321 | 4.268 – 4.511 | 3.564 – 5.024 | 50.5 | 58% / 34% | 29,739 | 19.1 | 15.4 – 24.9 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragonrune Greatsword | 4.552 | 4.484 – 4.762 | 3.756 – 5.38 | 86.1 | 58% / 29% | 35,298 | 22.7 | 18 – 29.4 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragonrune Greatsword | 1.234 | 1.295 – 1.432 | 1.068 – 3.815 | 24.8 | 48% / 37% | 47,888 | 30.8 | 24.2 – 40.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragonrune Greatsword | 5.001 | 4.942 – 5.28 | 4.151 – 6.027 | 107.2 | 67% / 24% | 25,352 | 16.3 | 12.9 – 21 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragonrune Greatsword | 6.345 | 6.229 – 6.634 | 5.231 – 7.45 | 96 | 74% / 5% | 51,867 | 33.4 | 26.4 – 43 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragonrune Greatsword | 6.302 | 6.224 – 6.667 | 5.233 – 7.605 | 115.8 | 78% / 46% | 47,986 | 30.9 | 24.4 – 39.9 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragonrune Greatsword | 3.178 | 3.511 – 5.81 | 2.849 – 7.518 | 59.2 | 82% / 52% | 54,951 | 35.3 | 26.9 – 45.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragonrune Greatsword | 6.537 | 6.418 – 6.859 | 5.399 – 7.763 | 113.6 | 78% / 47% | 47,591 | 30.6 | 24.2 – 39.5 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragonrune Greatsword | 6.306 | 6.194 – 6.62 | 5.215 – 7.532 | 111.1 | 77% / 44% | 47,248 | 30.4 | 24 – 39.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragonrune Greatsword | 4.31 | 4.254 – 4.521 | 3.573 – 5.08 | 70.2 | 55% / 29% | 33,451 | 21.5 | 17.2 – 28 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragonrune Greatsword | 3.059 | 3.031 – 3.212 | 2.537 – 3.592 | 49.2 | 42% / 42% | 46,793 | 30.1 | 24.2 – 39.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragonrune Greatsword | 4.211 | 4.169 – 4.446 | 3.501 – 4.985 | 63 | 54% / 3% | 42,988 | 27.6 | 22.2 – 35.9 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragonrune Greatsword | 2.99 | 2.965 – 3.136 | 2.467 – 3.501 | 31.5 | 37% / 27% | 36,788 | 23.6 | 19 – 31 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragonrune Greatsword | 2.2 | 2.439 – 5.296 | 1.972 – 6.814 | 36.3 | 8% / 35% | 40,990 | 26.4 | 20.2 – 33.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragonrune Greatsword | 5.219 | 5.153 – 5.471 | 4.315 – 6.203 | 80.8 | 68% / 28% | 32,896 | 21.1 | 16.9 – 27.6 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragonrune Greatsword | 2.873 | 2.847 – 3.023 | 2.379 – 3.382 | 42 | 4% / 44% | 53,715 | 34.5 | 27.7 – 45.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragonrune Greatsword | 5.843 | 5.752 – 6.089 | 4.831 – 6.819 | 80.8 | 75% / 32% | 40,442 | 26 | 20.7 – 33.9 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragonrune Greatsword | 2.802 | 2.779 – 2.945 | 2.32 – 3.283 | 36.8 | 38% / 45% | 56,281 | 36.2 | 29.1 – 47.5 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragonrune Greatsword | 4.753 | 4.691 – 4.971 | 3.941 – 5.558 | 67.2 | 6% / 33% | 53,657 | 34.5 | 27.7 – 44.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragonrune Greatsword | 2.709 | 2.682 – 2.838 | 2.235 – 3.16 | 27.9 | 37% / 46% | 59,486 | 38.2 | 30.8 – 50 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragonrune Greatsword | 1.199 | 1.324 – 4.866 | 1.068 – 6.35 | 7.7 | 78% / 43% | 46,884 | 30.1 | 23.9 – 39 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragonrune Greatsword | 2.459 | 2.432 – 2.571 | 2.025 – 2.862 | 31.9 | 33% / 54% | 81,735 | 52.5 | 42.2 – 68.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragonrune Greatsword | 1.771 | 1.736 – 1.833 | 1.44 – 2.054 | 6.1 | 26% / 6% | 80,224 | 51.6 | 41.6 – 67.5 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragonrune Greatsword | 5.855 | 5.791 – 6.123 | 4.875 – 6.818 | 57.9 | 69% / 59% | 79,996 | 51.4 | 41.4 – 66.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragonrune Greatsword | 6.128 | 6.013 – 6.418 | 5.06 – 7.26 | 98.5 | 74% / 55% | 73,632 | 47.3 | 37.6 – 61 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragonrune Greatsword | 0.918 | 0.955 – 1.057 | 0.789 – 2.455 | 12.7 | 31% / 56% | 95,832 | 61.6 | 49.5 – 80.5 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragonrune Greatsword | 1.393 | 1.376 – 1.458 | 1.144 – 1.631 | 15.6 | 19% / 55% | 127,145 | 81.7 | 66.1 – 107.4 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragonrune Greatsword | 0.791 | 0.875 – 4.942 | 0.703 – 6.481 | 4.6 | 77% / 41% | 77,926 | 50.1 | 39.8 – 64.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragonrune Greatsword | 1.058 | 1.103 – 1.224 | 0.911 – 2.847 | 15.1 | 37% / 53% | 82,923 | 53.3 | 42.7 – 69.6 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragonrune Greatsword | 4.911 | 5.349 – 5.968 | 4.42 – 7.572 | 71 | 83% / 54% | 66,752 | 42.9 | 33.2 – 55.4 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragonrune Greatsword | 3.93 | 3.897 – 4.143 | 3.272 – 4.637 | 57.4 | 51% / 36% | 48,694 | 31.3 | 25.2 – 40.7 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragonrune Greatsword | 2.04 | 2.014 – 2.129 | 1.67 – 2.379 | 17.5 | 29% / 59% | 115,686 | 74.4 | 60.2 – 97.6 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragonrune Greatsword | 6.053 | 5.972 – 6.303 | 4.968 – 7.017 | 51.9 | 72% / 6% | 88,449 | 56.9 | 45.7 – 74.1 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragonrune Greatsword | 4.225 | 4.173 – 4.393 | 3.466 – 4.908 | 36.2 | 54% / 74% | 141,413 | 90.9 | 73 – 119.3 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragonrune Greatsword | 4.591 | 5.016 – 5.812 | 4.116 – 7.489 | 64.2 | 83% / 53% | 83,030 | 53.4 | 41.5 – 69.1 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragonrune Greatsword | 1.075 | 1.116 – 1.232 | 0.925 – 2.223 | 9.2 | 28% / 6% | 69,028 | 44.4 | 35.8 – 58 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragonrune Greatsword | 4.529 | 4.487 – 4.756 | 3.752 – 5.288 | 46.6 | 54% / 64% | 114,693 | 73.7 | 59.2 – 96.5 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragonrune Greatsword | 3.806 | 3.771 – 3.999 | 3.151 – 4.463 | 40.8 | 49% / 38% | 79,284 | 51 | 40.9 – 66.7 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragonrune Greatsword | 1.488 | 1.642 – 5.001 | 1.333 – 6.469 | 15.3 | 77% / 43% | 68,628 | 44.1 | 34.4 – 56.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragonrune Greatsword | 4.958 | 4.898 – 5.165 | 4.07 – 5.753 | 45.5 | 64% / 44% | 80,679 | 51.9 | 41.7 – 67.8 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragonrune Greatsword | 1.742 | 2.027 – 2.852 | 1.611 – 3.876 | 6.2 | 59% / 47% | 90,965 | 58.5 | 47.1 – 76.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragonrune Greatsword | 0.977 | 1.01 – 1.112 | 0.84 – 1.665 | 4.6 | 24% / 67% | 142,644 | 91.7 | 73.9 – 120 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragonrune Greatsword | 0.916 | 0.955 – 1.055 | 0.788 – 2.362 | 12.3 | 3% / 55% | 108,602 | 69.8 | 56.2 – 91.2 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragonrune Greatsword | 1.326 | 1.309 – 1.386 | 1.086 – 1.55 | 12.2 | 19% / 61% | 155,659 | 100.1 | 80.9 – 131.1 |  | 0 | Windy Plains |
| Black Dragon | 85 | Slash | Dragonrune Greatsword | 5.25 | 5.181 – 5.467 | 4.309 – 6.09 | 45.6 | 63% / 66% | 113,723 | 73.1 | 58.7 – 95.6 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragonrune Greatsword | 4.984 | 4.925 – 5.188 | 4.09 – 5.782 | 41.9 | 6% / 63% | 131,680 | 84.7 | 68 – 110.8 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragonrune Greatsword | 2.649 | 2.616 – 2.761 | 2.171 – 3.087 | 23 | 34% / 46% | 85,322 | 54.9 | 44.2 – 71.8 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragonrune Greatsword | 1.608 | 1.586 – 1.675 | 1.312 – 1.869 | 13.3 | 23% / 62% | 132,500 | 85.2 | 68.9 – 111.7 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragonrune Greatsword | 4.626 | 4.566 – 4.808 | 3.795 – 5.373 | 36 | 62% / 47% | 91,669 | 58.9 | 47.3 – 77.3 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragonrune Greatsword | 2.788 | 2.745 – 2.905 | 2.276 – 3.234 | 21.1 | 36% / 43% | 91,029 | 58.5 | 47.3 – 76.7 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragonrune Greatsword | 4.939 | 4.876 – 5.134 | 4.052 – 5.737 | 36.3 | 61% / 68% | 122,621 | 78.8 | 63.3 – 103.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragonrune Greatsword | 2.649 | 2.612 – 2.762 | 2.165 – 3.077 | 17.5 | 35% / 44% | 95,951 | 61.7 | 49.9 – 81 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragonrune Greatsword | 3.258 | 3.223 – 3.397 | 2.676 – 3.803 | 26.7 | 43% / 39% | 88,110 | 56.6 | 45.6 – 74 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragonrune Greatsword | 5.444 | 5.366 – 5.658 | 4.459 – 6.307 | 35.9 | 67% / 66% | 129,289 | 83.1 | 66.8 – 109.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragonrune Greatsword | 1.454 | 1.431 – 1.511 | 1.185 – 1.686 | 9.6 | 21% / 64% | 152,740 | 98.2 | 79.3 – 128.5 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragonrune Greatsword | 5.739 | 5.664 – 5.978 | 4.698 – 6.643 | 45.5 | 71% / 6% | 111,949 | 72 | 57.8 – 94.2 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragonrune Greatsword | 4.564 | 4.473 – 4.73 | 3.717 – 5.289 | 8.9 | 57% / 73% | 132,991 | 85.5 | 69 – 111.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragonrune Greatsword | 1.928 | 1.902 – 2.009 | 1.574 – 2.239 | 14.8 | 28% / 61% | 146,707 | 94.3 | 76.3 – 123.8 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragonrune Greatsword | 3.14 | 3.094 – 3.264 | 2.563 – 3.642 | 24 | 42% / 4% | 95,312 | 61.3 | 49.4 – 80.2 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragonrune Greatsword | 2.603 | 2.556 – 2.702 | 2.12 – 3.016 | 9 | 4% / 7% | 146,078 | 93.9 | 75.8 – 122.8 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragonrune Greatsword | 3.881 | 3.835 – 4.028 | 3.179 – 4.502 | 28.5 | 53% / 41% | 99,054 | 63.7 | 51.2 – 83.3 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragonrune Greatsword | 5.363 | 5.294 – 5.584 | 4.398 – 6.216 | 46.6 | 66% / 68% | 171,215 | 110.1 | 88.4 – 144 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragonrune Greatsword | 0.004 | 0.004 – 4.321 | 0.003 – 5.655 | 0 | 71% / 58% | 108,591 | 69.8 | 56.1 – 91.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragonrune Greatsword | 1.361 | 1.502 – 3.624 | 1.215 – 4.758 | 10.6 | 58% / 52% | 104,894 | 67.4 | 54 – 87.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragonrune Greatsword | 4.834 | 4.72 – 5 | 3.947 – 5.608 | 14.8 | 58% / 7% | 122,947 | 79 | 63.9 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragonrune Greatsword | 1.533 | 1.514 – 1.599 | 1.252 – 1.789 | 12.6 | 22% / 66% | 119,706 | 77 | 62.2 – 100.9 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragonrune Greatsword | 2.345 | 2.313 – 2.448 | 1.927 – 2.739 | 20.4 | 31% / 51% | 118,692 | 76.3 | 61.7 – 100 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragonrune Greatsword | 4.821 | 4.765 – 5.029 | 3.957 – 5.598 | 44.3 | 58% / 7% | 133,944 | 86.1 | 69.2 – 112.7 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragonrune Greatsword | 5.31 | 5.242 – 5.529 | 4.358 – 6.16 | 43.8 | 66% / 66% | 150,671 | 96.9 | 77.8 – 126.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragonrune Greatsword | 4.275 | 4.224 – 4.454 | 3.519 – 4.966 | 36.2 | 58% / 53% | 107,541 | 69.1 | 55.5 – 90.7 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragonrune Greatsword | 2.522 | 2.489 – 2.627 | 2.059 – 2.935 | 22.4 | 33% / 47% | 97,847 | 62.9 | 50.8 – 82.4 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragonrune Greatsword | 2.933 | 3.228 – 5.255 | 2.628 – 6.798 | 30.2 | 76% / 67% | 117,691 | 75.7 | 59.4 – 97.8 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragonrune Greatsword | 1.037 | 1.145 – 2.825 | 0.926 – 3.708 | 10.4 | 48% / 63% | 132,533 | 85.2 | 68.2 – 110.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragonrune Greatsword | 1.488 | 1.465 – 1.551 | 1.214 – 1.727 | 12 | 21% / 67% | 185,272 | 119.1 | 96.2 – 156.1 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragonrune Greatsword | 4.231 | 4.156 – 4.4 | 3.455 – 4.908 | 21.3 | 57% / 52% | 98,292 | 63.2 | 51.1 – 82.8 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragonrune Greatsword | 1.565 | 1.726 – 4.732 | 1.401 – 6.182 | 15.1 | 76% / 48% | 94,054 | 60.5 | 47.4 – 78 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragonrune Greatsword | 2.103 | 2.316 – 5.413 | 1.884 – 7.062 | 19.9 | 79% / 65% | 116,890 | 75.2 | 58.8 – 96.9 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragonrune Greatsword | 0.672 | 0.742 – 2.678 | 0.598 – 3.526 | 5.8 | 46% / 64% | 109,466 | 70.4 | 56.6 – 91.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragonrune Greatsword | 2.388 | 2.35 – 2.489 | 1.947 – 2.77 | 12.4 | 32% / 49% | 118,801 | 76.4 | 61.7 – 100.1 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragonrune Greatsword | 1.291 | 1.272 – 1.347 | 1.051 – 1.498 | 7.9 | 19% / 67% | 176,694 | 113.6 | 91.7 – 148.5 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragonrune Greatsword | 5.162 | 5.094 – 5.359 | 4.228 – 5.988 | 30.9 | 65% / 67% | 118,836 | 76.4 | 61.4 – 100.1 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragonrune Greatsword | 1.292 | 1.267 – 1.341 | 1.051 – 1.499 | 6.4 | 19% / 67% | 155,564 | 100 | 80.7 – 130.8 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragonrune Greatsword | 1.196 | 1.169 – 1.237 | 0.97 – 1.385 | 0.8 | 18% / 73% | 102,376 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Crush | Dragonrune Greatsword | 1.058 | 1.016 – 1.226 | 0.792 – 7.321 | 476.2 | 94% / 1% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Crush | Dragonrune Greatsword | 1.041 | 0.999 – 1.203 | 0.782 – 8.137 | 468.6 | 94% / 2% | 6 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Crush | Dragonrune Greatsword | 1.04 | 0.999 – 1.202 | 0.781 – 6.633 | 468.2 | 93% / 2% | 25 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Crush | Dragonrune Greatsword | 1.985 | 1.897 – 2.267 | 1.504 – 7.65 | 446.7 | 93% / 2% | 36 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Dragonrune Greatsword | 2.005 | 1.915 – 2.292 | 1.517 – 8.351 | 451.1 | 94% / 2% | 14 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Crush | Dragonrune Greatsword | 2.455 | 2.348 – 2.801 | 1.861 – 7.654 | 441.9 | 93% / 3% | 44 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Dragonrune Greatsword | 2.764 | 2.653 – 3.116 | 2.118 – 7.194 | 414.6 | 93% / 3% | 124 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Crush | Dragonrune Greatsword | 2.432 | 2.328 – 2.772 | 1.845 – 7.635 | 437.8 | 92% / 4% | 140 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Crush | Dragonrune Greatsword | 3.232 | 3.103 – 3.645 | 2.481 – 7.88 | 415.5 | 92% / 4% | 87 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Crush | Dragonrune Greatsword | 2.888 | 2.767 – 3.288 | 2.192 – 8.407 | 433.2 | 92% / 6% | 149 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Crush | Dragonrune Greatsword | 5.89 | 5.714 – 6.492 | 4.681 – 8.419 | 331.3 | 9% / 6% | 234 | 0.1 | 0.1 – 0.2 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Crush | Dragonrune Greatsword | 3.633 | 3.497 – 4.107 | 2.802 – 7.855 | 408.7 | 91% / 4% | 177 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Dragonrune Greatsword | 3.144 | 3.031 – 3.555 | 2.432 – 7.085 | 404.2 | 9% / 6% | 452 | 0.3 | 0.2 – 0.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Crush | Dragonrune Greatsword | 4.822 | 4.673 – 5.378 | 3.877 – 7.615 | 333.8 | 86% / 8% | 990 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Crush | Dragonrune Greatsword | 4.372 | 4.225 – 4.93 | 3.395 – 8.719 | 393.5 | 9% / 11% | 990 | 0.6 | 0.5 – 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Crush | Dragonrune Greatsword | 5.563 | 5.4 – 6.231 | 4.348 – 9.148 | 357.6 | 89% / 1% | 1,492 | 1 | 0.7 – 1.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Crush | Dragonrune Greatsword | 5.718 | 5.532 – 6.345 | 4.481 – 8.788 | 343.1 | 91% / 7% | 615 | 0.4 | 0.3 – 0.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Crush | Dragonrune Greatsword | 4.147 | 4.034 – 4.654 | 3.212 – 8.125 | 373.3 | 89% / 8% | 1,305 | 0.8 | 0.6 – 1.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Crush | Dragonrune Greatsword | 6.269 | 6.152 – 6.736 | 5.212 – 8.045 | 188.1 | 8% / 13% | 2,949 | 1.9 | 1.5 – 2.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Crush | Dragonrune Greatsword | 6.532 | 6.378 – 7.221 | 5.285 – 9.602 | 309.4 | 86% / 13% | 2,898 | 1.9 | 1.4 – 2.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Dragonrune Greatsword | 5.764 | 5.64 – 6.341 | 4.65 – 8.217 | 288.2 | 85% / 13% | 2,891 | 1.9 | 1.4 – 2.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Dragonrune Greatsword | 5.061 | 4.92 – 5.649 | 4.079 – 7.656 | 325.3 | 85% / 13% | 3,383 | 2.2 | 1.7 – 3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Crush | Dragonrune Greatsword | 4.852 | 4.715 – 5.461 | 3.812 – 8.648 | 363.9 | 85% / 15% | 2,314 | 1.5 | 1.1 – 2.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Crush | Dragonrune Greatsword | 7.217 | 7.049 – 7.929 | 5.833 – 10.129 | 282.4 | 87% / 18% | 5,602 | 3.6 | 2.8 – 4.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Crush | Dragonrune Greatsword | 7.29 | 7.121 – 7.957 | 5.908 – 10.247 | 273.4 | 87% / 18% | 4,075 | 2.6 | 2 – 3.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Dragonrune Greatsword | 4.895 | 4.773 – 5.477 | 3.956 – 7.565 | 314.7 | 84% / 16% | 4,738 | 3 | 2.4 – 4.2 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Crush | Dragonrune Greatsword | 6.88 | 6.74 – 7.463 | 5.624 – 9.637 | 247.7 | 86% / 12% | 2,958 | 1.9 | 1.5 – 2.5 |  | 0 | Murkwoods |
| Treant | 36 | Crush | Dragonrune Greatsword | 5.634 | 6.186 – 7.073 | 5.042 – 9.187 | 202.8 | 9% / 19% | 2,760 | 1.8 | 1.3 – 2.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Crush | Dragonrune Greatsword | 7.053 | 6.933 – 7.642 | 5.803 – 9.574 | 235.1 | 84% / 14% | 6,751 | 4.3 | 3.4 – 5.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Dragonrune Greatsword | 6.73 | 6.576 – 7.341 | 5.471 – 9.422 | 263.4 | 86% / 13% | 4,185 | 2.7 | 2.1 – 3.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Dragonrune Greatsword | 7.731 | 7.563 – 8.277 | 6.357 – 10.224 | 231.9 | 93% / 13% | 4,756 | 3.1 | 2.4 – 4.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Crush | Dragonrune Greatsword | 1.965 | 2.079 – 2.423 | 1.715 – 7.662 | 59 | 81% / 19% | 9,037 | 5.8 | 4.2 – 7.5 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Crush | Dragonrune Greatsword | 7.986 | 7.856 – 8.626 | 6.577 – 10.569 | 224.6 | 84% / 21% | 8,536 | 5.5 | 4.3 – 7.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Crush | Dragonrune Greatsword | 6.688 | 6.602 – 7.202 | 5.553 – 8.905 | 200.6 | 75% / 15% | 7,095 | 4.6 | 3.6 – 6 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Dragonrune Greatsword | 6.422 | 6.319 – 6.936 | 5.308 – 8.429 | 214.1 | 81% / 2% | 7,437 | 4.8 | 3.8 – 6.2 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Crush | Dragonrune Greatsword | 7.285 | 7.138 – 7.926 | 5.947 – 10.188 | 252.2 | 84% / 21% | 5,646 | 3.6 | 2.8 – 4.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Crush | Dragonrune Greatsword | 7.576 | 7.453 – 8.154 | 6.264 – 9.786 | 213.1 | 84% / 15% | 4,702 | 3 | 2.4 – 4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Crush | Dragonrune Greatsword | 7.539 | 7.429 – 8.177 | 6.206 – 10.39 | 226.2 | 83% / 22% | 6,836 | 4.4 | 3.5 – 5.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Crush | Dragonrune Greatsword | 5.706 | 5.613 – 6.104 | 4.765 – 7.223 | 155.6 | 64% / 24% | 19,015 | 12.2 | 9.6 – 15.9 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Crush | Dragonrune Greatsword | 8.913 | 8.746 – 9.332 | 7.356 – 10.557 | 97.8 | 79% / 3% | 13,356 | 8.6 | 6.8 – 11.1 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Crush | Dragonrune Greatsword | 9.285 | 9.121 – 9.841 | 7.76 – 11.347 | 157.7 | 83% / 29% | 13,296 | 8.6 | 6.7 – 11.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Crush | Dragonrune Greatsword | 6.549 | 6.452 – 7.091 | 5.425 – 8.984 | 210.5 | 77% / 15% | 6,927 | 4.5 | 3.5 – 5.8 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Crush | Dragonrune Greatsword | 8.444 | 8.296 – 9.075 | 6.99 – 10.809 | 211.1 | 85% / 25% | 11,956 | 7.7 | 6.1 – 10.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Crush | Dragonrune Greatsword | 2.306 | 2.411 – 3.05 | 1.999 – 8.483 | 83 | 83% / 23% | 13,543 | 8.7 | 6 – 11.1 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Dragonrune Greatsword | 6.728 | 6.621 – 7.183 | 5.626 – 8.478 | 173 | 77% / 24% | 10,726 | 6.9 | 5.4 – 9 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Dragonrune Greatsword | 5.215 | 5.824 – 7.013 | 4.723 – 9.285 | 130.4 | 88% / 15% | 4,919 | 3.2 | 2.4 – 4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Crush | Dragonrune Greatsword | 8.525 | 8.395 – 9.142 | 7.075 – 10.767 | 201.9 | 84% / 24% | 7,421 | 4.8 | 3.8 – 6.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Dragonrune Greatsword | 8.005 | 7.85 – 8.579 | 6.659 – 9.966 | 189.6 | 84% / 16% | 7,746 | 5 | 3.9 – 6.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Crush | Dragonrune Greatsword | 2.04 | 2.156 – 2.586 | 1.773 – 7.59 | 65.6 | 74% / 16% | 12,075 | 7.8 | 5.6 – 10 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Crush | Dragonrune Greatsword | 8.218 | 8.081 – 8.785 | 6.857 – 10.427 | 176.1 | 79% / 31% | 16,151 | 10.4 | 8.2 – 13.6 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Crush | Dragonrune Greatsword | 2.399 | 2.536 – 2.894 | 2.09 – 8.9 | 58.4 | 81% / 18% | 9,933 | 6.4 | 4.7 – 8.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Crush | Dragonrune Greatsword | 6.993 | 6.879 – 7.496 | 5.84 – 8.963 | 174.8 | 74% / 17% | 8,297 | 5.3 | 4.2 – 7 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Crush | Dragonrune Greatsword | 2.309 | 2.446 – 2.85 | 2.01 – 8.374 | 63 | 81% / 19% | 16,633 | 10.7 | 7.8 – 13.8 |  | 0 | Crescent Lake |
| Wyvern | 51 | Crush | Dragonrune Greatsword | 7.615 | 7.515 – 8.037 | 6.314 – 9.175 | 105.4 | 69% / 21% | 12,626 | 8.1 | 6.4 – 10.5 |  | 0 | Dragon's Pass |
| Harpy | 52 | Crush | Dragonrune Greatsword | 8.885 | 8.73 – 9.469 | 7.405 – 10.981 | 177.7 | 83% / 27% | 15,441 | 9.9 | 7.8 – 13 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Crush | Dragonrune Greatsword | 6.481 | 6.391 – 7.04 | 5.369 – 8.957 | 208.3 | 7% / 28% | 20,261 | 13 | 10.3 – 17 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Crush | Dragonrune Greatsword | 8.01 | 7.876 – 8.512 | 6.692 – 9.923 | 156.7 | 8% / 2% | 11,657 | 7.5 | 5.9 – 9.7 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Dragonrune Greatsword | 5.109 | 5.055 – 5.434 | 4.25 – 6.333 | 115 | 49% / 18% | 14,451 | 9.3 | 7.3 – 12 |  | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Dragonrune Greatsword | 2.053 | 2.175 – 2.474 | 1.792 – 7.416 | 52.8 | 74% / 28% | 27,547 | 17.7 | 13.1 – 22.9 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Crush | Dragonrune Greatsword | 3.97 | 3.925 – 4.284 | 3.306 – 5.502 | 178.6 | 51% / 33% | 32,582 | 20.9 | 16.5 – 27.3 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Dragonrune Greatsword | 3.734 | 4.18 – 6.625 | 3.364 – 8.741 | 70 | 82% / 28% | 16,764 | 10.8 | 8.1 – 13.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Crush | Dragonrune Greatsword | 7.222 | 7.12 – 7.677 | 6.002 – 8.86 | 138.3 | 7% / 19% | 14,668 | 9.4 | 7.5 – 12.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Crush | Dragonrune Greatsword | 9.353 | 9.189 – 9.864 | 7.752 – 11.244 | 113.8 | 79% / 39% | 29,790 | 19.1 | 15.1 – 24.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Dragonrune Greatsword | 5.581 | 5.516 – 5.889 | 4.622 – 6.775 | 98.5 | 57% / 31% | 20,090 | 12.9 | 10.2 – 16.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Crush | Dragonrune Greatsword | 8.252 | 8.115 – 8.77 | 6.89 – 10.263 | 154.7 | 76% / 3% | 23,670 | 15.2 | 12 – 19.8 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Dragonrune Greatsword | 2.163 | 2.295 – 2.624 | 1.89 – 8.711 | 49.9 | 81% / 2% | 17,410 | 11.2 | 8.2 – 14.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Crush | Dragonrune Greatsword | 8.792 | 8.663 – 9.347 | 7.307 – 10.775 | 138.8 | 8% / 37% | 27,281 | 17.5 | 13.9 – 22.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Dragonrune Greatsword | 4.425 | 4.93 – 7.537 | 3.998 – 9.877 | 76.6 | 84% / 23% | 23,414 | 15.1 | 11.3 – 19.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Dragonrune Greatsword | 7.456 | 7.34 – 7.768 | 6.155 – 8.733 | 83.9 | 72% / 31% | 32,207 | 20.7 | 16.5 – 26.9 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Crush | Dragonrune Greatsword | 6.893 | 6.793 – 7.267 | 5.713 – 8.255 | 101.7 | 63% / 27% | 18,126 | 11.7 | 9.2 – 15 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Dragonrune Greatsword | 5.613 | 6.313 – 8.293 | 5.081 – 10.893 | 91.8 | 85% / 39% | 24,863 | 16 | 12 – 20.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Crush | Dragonrune Greatsword | 4.901 | 5.504 – 6.811 | 4.434 – 9.052 | 88.2 | 77% / 22% | 18,980 | 12.2 | 9.3 – 15.6 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Crush | Dragonrune Greatsword | 4.823 | 5.306 – 6.542 | 4.342 – 8.442 | 68.9 | 76% / 39% | 45,574 | 29.3 | 22.7 – 37.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Dragonrune Greatsword | 2.978 | 3.146 – 3.479 | 2.588 – 9.336 | 43.9 | 79% / 23% | 25,738 | 16.6 | 12.5 – 21.5 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Crush | Dragonrune Greatsword | 1.856 | 1.95 – 2.156 | 1.608 – 5.618 | 27.4 | 5% / 36% | 44,699 | 28.7 | 22.5 – 37.5 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Crush | Dragonrune Greatsword | 2.948 | 3.114 – 3.464 | 2.574 – 9.721 | 43.5 | 76% / 37% | 31,142 | 20 | 15.1 – 26 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Crush | Dragonrune Greatsword | 5.013 | 4.953 – 5.273 | 4.155 – 5.972 | 75.2 | 49% / 36% | 39,670 | 25.5 | 20.4 – 33.3 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Crush | Dragonrune Greatsword | 7.546 | 7.438 – 7.864 | 6.268 – 8.795 | 61.7 | 71% / 34% | 29,380 | 18.9 | 15.2 – 24.5 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Crush | Dragonrune Greatsword | 7.866 | 7.723 – 8.255 | 6.517 – 9.352 | 104.1 | 71% / 29% | 34,586 | 22.2 | 17.6 – 28.7 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Dragonrune Greatsword | 2.456 | 2.584 – 2.85 | 2.129 – 7.475 | 34.5 | 68% / 37% | 47,401 | 30.5 | 23.5 – 39.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Crush | Dragonrune Greatsword | 6.771 | 6.69 – 7.156 | 5.612 – 8.175 | 101.6 | 63% / 24% | 25,514 | 16.4 | 13 – 21.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Crush | Dragonrune Greatsword | 9 | 8.837 – 9.409 | 7.417 – 10.567 | 95.3 | 74% / 5% | 51,907 | 33.4 | 26.5 – 43 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Crush | Dragonrune Greatsword | 8.108 | 8.014 – 8.555 | 6.726 – 9.799 | 104.2 | 7% / 46% | 48,624 | 31.3 | 24.7 – 40.3 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Dragonrune Greatsword | 4.521 | 4.995 – 8.27 | 4.052 – 10.697 | 59 | 82% / 52% | 54,965 | 35.3 | 26.9 – 45.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Crush | Dragonrune Greatsword | 8.396 | 8.237 – 8.806 | 6.948 – 9.967 | 102.1 | 7% / 47% | 48,220 | 31 | 24.5 – 40 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Crush | Dragonrune Greatsword | 8.955 | 8.796 – 9.404 | 7.407 – 10.692 | 110.4 | 76% / 44% | 47,284 | 30.4 | 24 – 39.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Crush | Dragonrune Greatsword | 5.551 | 5.493 – 5.83 | 4.614 – 6.535 | 63.2 | 49% / 29% | 33,705 | 21.7 | 17.4 – 28.1 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Dragonrune Greatsword | 6.541 | 6.458 – 6.837 | 5.423 – 7.655 | 73.6 | 64% / 42% | 45,567 | 29.3 | 23.4 – 38.2 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Crush | Dragonrune Greatsword | 5.401 | 5.357 – 5.699 | 4.494 – 6.409 | 56.5 | 48% / 3% | 43,289 | 27.8 | 22.4 – 36.2 |  | 0 | Desert Plains |
| Sea Drake | 70 | Crush | Dragonrune Greatsword | 3.74 | 3.707 – 3.926 | 3.086 – 4.369 | 27.6 | 32% / 27% | 36,940 | 23.8 | 19.1 – 31.1 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Crush | Dragonrune Greatsword | 2.749 | 3.052 – 6.624 | 2.463 – 8.548 | 31.7 | 7% / 35% | 41,188 | 26.5 | 20.4 – 34 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Dragonrune Greatsword | 8.13 | 8.004 – 8.518 | 6.704 – 9.641 | 88.2 | 75% / 28% | 32,628 | 21 | 16.6 – 27.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Dragonrune Greatsword | 6.317 | 6.246 – 6.617 | 5.246 – 7.415 | 64.6 | 62% / 44% | 52,421 | 33.7 | 27.1 – 43.8 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Crush | Dragonrune Greatsword | 6.616 | 6.544 – 6.919 | 5.497 – 7.723 | 64 | 58% / 32% | 41,194 | 26.5 | 21.3 – 34.4 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Dragonrune Greatsword | 6.264 | 6.203 – 6.553 | 5.215 – 7.306 | 57.5 | 62% / 45% | 55,043 | 35.4 | 28.4 – 46 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Dragonrune Greatsword | 7.747 | 7.64 – 8.087 | 6.416 – 9.059 | 76.6 | 69% / 33% | 53,101 | 34.1 | 27.3 – 44.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Dragonrune Greatsword | 6.17 | 6.098 – 6.451 | 5.064 – 7.168 | 44.4 | 61% / 46% | 58,453 | 37.6 | 30.2 – 49.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Dragonrune Greatsword | 1.44 | 1.59 – 5.857 | 1.282 – 7.71 | 6.5 | 66% / 43% | 46,944 | 30.2 | 24.1 – 39.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Crush | Dragonrune Greatsword | 3.115 | 3.082 – 3.253 | 2.569 – 3.632 | 28.3 | 29% / 54% | 82,046 | 52.8 | 42.4 – 69 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Dragonrune Greatsword | 4.569 | 4.477 – 4.734 | 3.725 – 5.292 | 11 | 46% / 6% | 79,822 | 51.3 | 41.5 – 67.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Crush | Dragonrune Greatsword | 8.28 | 8.189 – 8.66 | 6.893 – 9.642 | 57.3 | 68% / 59% | 80,046 | 51.5 | 41.4 – 66.9 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Crush | Dragonrune Greatsword | 8.104 | 7.966 – 8.465 | 6.674 – 9.587 | 91.2 | 68% / 55% | 74,242 | 47.7 | 37.8 – 61.7 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Crush | Dragonrune Greatsword | 1.16 | 1.206 – 1.336 | 0.997 – 3.115 | 11.2 | 27% / 56% | 95,977 | 61.7 | 49.7 – 80.6 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | Dragonrune Greatsword | 3.621 | 3.584 – 3.8 | 2.986 – 4.222 | 28.3 | 35% / 55% | 125,464 | 80.7 | 64.9 – 105.5 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Crush | Dragonrune Greatsword | 0.94 | 1.04 – 5.884 | 0.835 – 7.746 | 3.8 | 64% / 41% | 77,988 | 50.1 | 40.2 – 65 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Crush | Dragonrune Greatsword | 1.339 | 1.395 – 1.549 | 1.152 – 3.612 | 13.4 | 32% / 53% | 83,071 | 53.4 | 42.9 – 69.7 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Crush | Dragonrune Greatsword | 6.61 | 7.199 – 8.103 | 5.957 – 10.22 | 66.8 | 78% / 54% | 67,053 | 43.1 | 33.5 – 55.8 |  | 0 | Dreary Barrens |
| Vampire | 79 | Crush | Dragonrune Greatsword | 7.261 | 7.168 – 7.62 | 6.019 – 8.564 | 74.3 | 67% / 36% | 47,806 | 30.7 | 24.6 – 40.1 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Crush | Dragonrune Greatsword | 2.579 | 2.546 – 2.689 | 2.111 – 3.011 | 15.5 | 25% / 59% | 115,928 | 74.5 | 60.3 – 97.9 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Crush | Dragonrune Greatsword | 7.186 | 7.096 – 7.481 | 5.897 – 8.336 | 43.1 | 59% / 6% | 89,284 | 57.4 | 46.1 – 75.1 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Crush | Dragonrune Greatsword | 7.209 | 7.118 – 7.505 | 5.916 – 8.362 | 43.2 | 65% / 74% | 140,360 | 90.2 | 72.5 – 118.1 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Crush | Dragonrune Greatsword | 6.344 | 6.936 – 8.024 | 5.687 – 10.351 | 62.1 | 8% / 53% | 83,220 | 53.5 | 41.7 – 69.4 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Crush | Dragonrune Greatsword | 1.357 | 1.408 – 1.555 | 1.169 – 2.81 | 8.1 | 25% / 6% | 69,104 | 44.4 | 35.9 – 58.1 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Crush | Dragonrune Greatsword | 6.337 | 6.277 – 6.654 | 5.248 – 7.402 | 45.6 | 53% / 64% | 114,811 | 73.8 | 59.3 – 96.6 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Crush | Dragonrune Greatsword | 7.216 | 7.146 – 7.566 | 5.998 – 8.406 | 54.1 | 66% / 38% | 78,159 | 50.2 | 40.4 – 65.5 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Crush | Dragonrune Greatsword | 1.749 | 1.93 – 5.877 | 1.563 – 7.643 | 12.6 | 63% / 43% | 68,821 | 44.2 | 34.7 – 57.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Crush | Dragonrune Greatsword | 4.393 | 4.342 – 4.579 | 3.61 – 5.123 | 28.2 | 39% / 44% | 82,170 | 52.8 | 42.5 – 69.1 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Crush | Dragonrune Greatsword | 2.288 | 2.663 – 3.745 | 2.115 – 5.09 | 5.7 | 55% / 47% | 91,012 | 58.5 | 47.2 – 76.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Crush | Dragonrune Greatsword | 1.231 | 1.272 – 1.403 | 1.06 – 2.099 | 4 | 21% / 67% | 142,723 | 91.8 | 73.9 – 120 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Dragonrune Greatsword | 2.268 | 2.363 – 2.615 | 1.959 – 5.812 | 21.3 | 53% / 55% | 107,593 | 69.2 | 55.2 – 90.2 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Crush | Dragonrune Greatsword | 1.67 | 1.648 – 1.746 | 1.367 – 1.952 | 10.7 | 16% / 61% | 155,890 | 100.2 | 81 – 131.2 |  | 0 | Windy Plains |
| Black Dragon | 85 | Crush | Dragonrune Greatsword | 7.396 | 7.299 – 7.703 | 6.071 – 8.58 | 45 | 62% / 66% | 113,799 | 73.2 | 58.8 – 95.7 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Crush | Dragonrune Greatsword | 4.841 | 4.783 – 5.045 | 3.969 – 5.636 | 28.5 | 4% / 63% | 133,561 | 85.9 | 69.1 – 112.3 |  | 0 | Windy Plains |
| Blood Imp | 86 | Crush | Dragonrune Greatsword | 5.897 | 5.825 – 6.129 | 4.838 – 6.85 | 35.9 | 54% / 46% | 84,178 | 54.1 | 43.5 – 71 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Dragonrune Greatsword | 4.116 | 4.057 – 4.278 | 3.36 – 4.775 | 23.9 | 41% / 62% | 131,054 | 84.2 | 67.9 – 110.3 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Crush | Dragonrune Greatsword | 3.916 | 3.863 – 4.082 | 3.197 – 4.559 | 21.4 | 36% / 47% | 93,094 | 59.9 | 48.4 – 78.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Crush | Dragonrune Greatsword | 3.488 | 3.435 – 3.636 | 2.85 – 4.046 | 18.5 | 32% / 43% | 91,277 | 58.7 | 47.5 – 77 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Crush | Dragonrune Greatsword | 6.949 | 6.859 – 7.221 | 5.7 – 8.073 | 35.7 | 6% / 68% | 122,692 | 78.9 | 63.4 – 103.5 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Crush | Dragonrune Greatsword | 3.312 | 3.264 – 3.452 | 2.705 – 3.843 | 15.3 | 31% / 44% | 96,168 | 61.8 | 50 – 81.2 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Crush | Dragonrune Greatsword | 4.079 | 4.028 – 4.253 | 3.349 – 4.76 | 23.4 | 38% / 39% | 88,415 | 56.8 | 45.8 – 74.4 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Crush | Dragonrune Greatsword | 6.023 | 5.94 – 6.253 | 4.913 – 6.981 | 27.8 | 52% / 66% | 130,397 | 83.8 | 67.5 – 109.6 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Crush | Dragonrune Greatsword | 3.743 | 3.677 – 3.896 | 3.059 – 4.342 | 17.3 | 39% / 64% | 151,532 | 97.4 | 78.8 – 127.9 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Crush | Dragonrune Greatsword | 7.456 | 7.353 – 7.746 | 6.114 – 8.643 | 41.4 | 65% / 6% | 112,444 | 72.3 | 58 – 94.6 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Crush | Dragonrune Greatsword | 6.395 | 6.269 – 6.628 | 5.208 – 7.412 | 8.7 | 55% / 73% | 133,014 | 85.5 | 69 – 111.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Crush | Dragonrune Greatsword | 2.438 | 2.405 – 2.541 | 1.99 – 2.834 | 13.1 | 25% / 61% | 146,963 | 94.5 | 76.4 – 123.9 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Crush | Dragonrune Greatsword | 3.938 | 3.88 – 4.103 | 3.216 – 4.569 | 21.1 | 36% / 4% | 95,605 | 61.5 | 49.7 – 80.5 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Dragonrune Greatsword | 5.726 | 5.622 – 5.958 | 4.673 – 6.64 | 13.9 | 62% / 7% | 145,344 | 93.4 | 75.5 – 122.6 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Dragonrune Greatsword | 6.683 | 6.6 – 6.938 | 5.481 – 7.753 | 34.4 | 64% / 41% | 98,445 | 63.3 | 50.9 – 83.1 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Crush | Dragonrune Greatsword | 5.763 | 5.689 – 5.986 | 4.727 – 6.697 | 35 | 49% / 68% | 173,331 | 111.4 | 89.5 – 146.3 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Crush | Dragonrune Greatsword | 0.004 | 0.004 – 4.493 | 0.003 – 5.892 | 0 | 52% / 58% | 108,592 | 69.8 | 56.1 – 91.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Crush | Dragonrune Greatsword | 1.088 | 1.202 – 2.907 | 0.968 – 3.84 | 5.9 | 33% / 52% | 105,399 | 67.8 | 54.6 – 88.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Crush | Dragonrune Greatsword | 6.781 | 6.623 – 7.015 | 5.536 – 7.867 | 14.5 | 57% / 7% | 122,981 | 79.1 | 63.9 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Crush | Dragonrune Greatsword | 1.934 | 1.909 – 2.017 | 1.579 – 2.256 | 11.2 | 2% / 66% | 119,889 | 77.1 | 62.3 – 100.9 |  | 0 | Storm Valley |
| Storm Fang | 92 | Crush | Dragonrune Greatsword | 5.337 | 5.274 – 5.562 | 4.393 – 6.211 | 32.5 | 5% / 51% | 117,200 | 75.3 | 60.6 – 98.8 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Crush | Dragonrune Greatsword | 6.77 | 6.693 – 7.064 | 5.558 – 7.859 | 43.5 | 57% / 7% | 134,051 | 86.2 | 69.2 – 112.8 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Crush | Dragonrune Greatsword | 6.595 | 6.51 – 6.858 | 5.413 – 7.652 | 38 | 57% / 66% | 151,590 | 97.5 | 78.2 – 127.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Crush | Dragonrune Greatsword | 3.429 | 3.382 – 3.579 | 2.816 – 4.004 | 20.3 | 32% / 53% | 109,345 | 70.3 | 56.9 – 92.2 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Crush | Dragonrune Greatsword | 3.15 | 3.107 – 3.285 | 2.573 – 3.666 | 19.6 | 29% / 47% | 98,134 | 63.1 | 51.1 – 82.7 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Crush | Dragonrune Greatsword | 4.162 | 4.58 – 7.455 | 3.728 – 9.648 | 30 | 75% / 67% | 117,717 | 75.7 | 59.5 – 97.8 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Crush | Dragonrune Greatsword | 1.319 | 1.456 – 3.595 | 1.176 – 4.732 | 9.3 | 42% / 63% | 132,690 | 85.3 | 68.5 – 111 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Crush | Dragonrune Greatsword | 1.875 | 1.846 – 1.954 | 1.528 – 2.175 | 10.6 | 19% / 67% | 185,544 | 119.3 | 96.4 – 156.2 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Crush | Dragonrune Greatsword | 3.352 | 3.294 – 3.486 | 2.733 – 3.883 | 11.8 | 31% / 52% | 99,266 | 63.8 | 51.6 – 83.6 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Crush | Dragonrune Greatsword | 1.823 | 2.012 – 5.543 | 1.629 – 7.236 | 12.3 | 61% / 48% | 94,325 | 60.6 | 47.8 – 78.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Crush | Dragonrune Greatsword | 2.734 | 3.013 – 7.038 | 2.449 – 9.201 | 18.1 | 72% / 65% | 117,108 | 75.3 | 59.1 – 97.1 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Crush | Dragonrune Greatsword | 0.852 | 0.942 – 3.399 | 0.757 – 4.475 | 5.2 | 41% / 64% | 109,539 | 70.4 | 56.8 – 91.7 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Crush | Dragonrune Greatsword | 2.978 | 2.932 – 3.103 | 2.427 – 3.455 | 10.8 | 28% / 49% | 118,994 | 76.5 | 61.8 – 100.2 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Crush | Dragonrune Greatsword | 3.342 | 3.287 – 3.482 | 2.728 – 3.877 | 14.3 | 35% / 67% | 175,529 | 112.8 | 91.2 – 148.1 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Crush | Dragonrune Greatsword | 6.378 | 6.293 – 6.623 | 5.207 – 7.399 | 26.7 | 56% / 67% | 119,357 | 76.7 | 61.8 – 100.3 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Dragonrune Greatsword | 3.346 | 3.282 – 3.476 | 2.728 – 3.876 | 11.6 | 34% / 67% | 154,735 | 99.5 | 80.4 – 130.3 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Crush | Dragonrune Greatsword | 1.504 | 1.47 – 1.556 | 1.22 – 1.742 | 0.7 | 16% / 73% | 102,386 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Powerful | Storm Lynx 2H Crossbow | 0.307 | 0.294 – 0.353 | 0.232 – 2.084 | 460.5 | 93% / 2% | 18 | 0 | 0 – 0 | 530 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Scout | 1 | Powerful | Storm Lynx 2H Crossbow | 0.306 | 0.293 – 0.352 | 0.231 – 2.328 | 459.1 | 94% / 2% | 15 | 0 | 0 – 0 | 532 Jadestone Bolts | 0 | Golbin Forest |
| Mind Golbin | 2 | Powerful | Storm Lynx 2H Crossbow | 0.309 | 0.296 – 0.356 | 0.233 – 2.538 | 463.8 | 93% / 1% | 7 | 0 | 0 – 0 | 527 Jadestone Bolts | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Powerful | Storm Lynx 2H Crossbow | 0.591 | 0.566 – 0.675 | 0.448 – 2.121 | 443.6 | 93% / 2% | 60 | 0 | 0 – 0.1 | 548 Jadestone Bolts | 0 | Golbin Forest |
| Evil Plant | 5 | Powerful | Storm Lynx 2H Crossbow | 0.588 | 0.562 – 0.671 | 0.446 – 2.373 | 441.1 | 93% / 3% | 31 | 0 | 0 – 0 | 550 Jadestone Bolts | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Powerful | Storm Lynx 2H Crossbow | 0.711 | 0.682 – 0.806 | 0.542 – 2.182 | 426.5 | 92% / 3% | 75 | 0.1 | 0 – 0.1 | 565 Jadestone Bolts | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Powerful | Storm Lynx 2H Crossbow | 0.861 | 0.825 – 0.979 | 0.655 – 2.66 | 430.5 | 93% / 3% | 40 | 0 | 0 – 0 | 561 Jadestone Bolts | 0 | Corrupted Farmlands |
| Green Slime | 12 | Powerful | Storm Lynx 2H Crossbow | 0.702 | 0.674 – 0.793 | 0.537 – 2.17 | 420.9 | 91% / 4% | 223 | 0.1 | 0.1 – 0.2 | 571 Jadestone Bolts | 0 | Slime Forest |
| Hobgolbin | 12 | Powerful | Storm Lynx 2H Crossbow | 0.966 | 0.926 – 1.09 | 0.742 – 2.183 | 413.8 | 91% / 4% | 144 | 0.1 | 0.1 – 0.1 | 578 Jadestone Bolts | 0 | Golbin Forest |
| Red Slime | 14 | Powerful | Storm Lynx 2H Crossbow | 0.824 | 0.793 – 0.936 | 0.634 – 2.378 | 412 | 89% / 6% | 284 | 0.2 | 0.1 – 0.2 | 580 Jadestone Bolts | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Powerful | Storm Lynx 2H Crossbow | 1.661 | 1.621 – 1.823 | 1.344 – 2.4 | 311.5 | 89% / 7% | 388 | 0.2 | 0.2 – 0.3 | 682 Jadestone Bolts | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Storm Lynx 2H Crossbow | 1.038 | 1.004 – 1.169 | 0.805 – 2.256 | 389.2 | 91% / 5% | 291 | 0.2 | 0.1 – 0.3 | 603 Jadestone Bolts | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Storm Lynx 2H Crossbow | 0.962 | 0.923 – 1.085 | 0.741 – 2.674 | 412.5 | 91% / 5% | 157 | 0.1 | 0.1 – 0.1 | 580 Jadestone Bolts | 0 | Slime Forest |
| Jack O Lantern | 21 | Powerful | Storm Lynx 2H Crossbow | 1.586 | 1.54 – 1.777 | 1.231 – 2.806 | 365.9 | 89% / 6% | 366 | 0.2 | 0.2 – 0.3 | 627 Jadestone Bolts | 0 | Corrupted Farmlands |
| Black Slime | 22 | Powerful | Storm Lynx 2H Crossbow | 1.277 | 1.244 – 1.444 | 0.99 – 2.399 | 383.1 | 86% / 12% | 1,718 | 1.1 | 0.8 – 1.5 | 610 Jadestone Bolts | 0 | Slime Forest |
| Bee | 23 | Powerful | Storm Lynx 2H Crossbow | 1.481 | 1.443 – 1.657 | 1.196 – 2.481 | 317.3 | 8% / 11% | 2,600 | 1.7 | 1.3 – 2.3 | 676 Jadestone Bolts | 0 | Stinging Nest |
| Undead Farmer | 23 | Powerful | Storm Lynx 2H Crossbow | 1.61 | 1.567 – 1.786 | 1.299 – 2.467 | 322.1 | 88% / 8% | 989 | 0.6 | 0.5 – 0.9 | 672 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Powerful | Storm Lynx 2H Crossbow | 1.194 | 1.159 – 1.349 | 0.942 – 2.202 | 358.1 | 83% / 1% | 1,999 | 1.3 | 1 – 1.8 | 635 Jadestone Bolts | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Powerful | Storm Lynx 2H Crossbow | 2.287 | 2.24 – 2.476 | 1.881 – 3.084 | 228.7 | 85% / 1% | 1,251 | 0.8 | 0.6 – 1.1 | 767 Jadestone Bolts | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Storm Lynx 2H Crossbow | 1.875 | 1.838 – 2.076 | 1.514 – 2.658 | 296.1 | 81% / 15% | 4,490 | 2.9 | 2.2 – 3.9 | 698 Jadestone Bolts | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Storm Lynx 2H Crossbow | 1.962 | 1.906 – 2.177 | 1.581 – 2.98 | 326.9 | 88% / 1% | 1,296 | 0.8 | 0.6 – 1.1 | 667 Jadestone Bolts | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Storm Lynx 2H Crossbow | 1.65 | 1.599 – 1.847 | 1.3 – 2.819 | 353.5 | 88% / 1% | 1,537 | 1 | 0.8 – 1.4 | 640 Jadestone Bolts | 0 | Slime Forest |
| Bug Swarm | 32 | Powerful | Storm Lynx 2H Crossbow | 1.37 | 1.326 – 1.54 | 1.093 – 2.449 | 342.6 | 81% / 16% | 3,460 | 2.2 | 1.7 – 3 | 651 Jadestone Bolts | 0 | Green Mangroves |
| Giant Hornet | 33 | Powerful | Storm Lynx 2H Crossbow | 1.934 | 1.896 – 2.104 | 1.579 – 2.737 | 252.3 | 79% / 21% | 8,589 | 5.5 | 4.3 – 7.3 | 743 Jadestone Bolts | 0 | Stinging Nest |
| Carrion Crow | 36 | Powerful | Storm Lynx 2H Crossbow | 1.9 | 1.868 – 2.064 | 1.563 – 2.607 | 237.5 | 74% / 2% | 6,044 | 3.9 | 3 – 5.1 | 758 Jadestone Bolts | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Storm Lynx 2H Crossbow | 1.618 | 1.567 – 1.809 | 1.286 – 2.785 | 346.8 | 86% / 13% | 2,392 | 1.5 | 1.2 – 2.1 | 646 Jadestone Bolts | 0 | Green Mangroves |
| Murkwood Spider | 36 | Powerful | Storm Lynx 2H Crossbow | 1.804 | 1.779 – 1.954 | 1.49 – 2.495 | 216.5 | 77% / 14% | 4,332 | 2.8 | 2.2 – 3.6 | 779 Jadestone Bolts | 0 | Murkwoods |
| Treant | 36 | Powerful | Storm Lynx 2H Crossbow | 1.528 | 1.718 – 1.948 | 1.374 – 2.566 | 183.4 | 85% / 21% | 4,053 | 2.6 | 1.9 – 3.3 | 813 Jadestone Bolts | 0 | Misty Thicket |
| Angry Wasp | 38 | Powerful | Storm Lynx 2H Crossbow | 1.734 | 1.708 – 1.87 | 1.444 – 2.379 | 192.7 | 71% / 16% | 9,969 | 6.4 | 5 – 8.4 | 804 Jadestone Bolts | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Storm Lynx 2H Crossbow | 1.839 | 1.808 – 2 | 1.51 – 2.59 | 239.9 | 82% / 15% | 5,753 | 3.7 | 2.9 – 4.9 | 755 Jadestone Bolts | 0 | Green Mangroves |
| Silkback Scarab | 40 | Powerful | Storm Lynx 2H Crossbow | 2.184 | 2.144 – 2.345 | 1.802 – 2.832 | 218.4 | 88% / 14% | 6,448 | 4.2 | 3.3 – 5.5 | 777 Jadestone Bolts | 0 | Silted Oasis |
| Will O Wisp | 41 | Powerful | Storm Lynx 2H Crossbow | 0.624 | 0.662 – 0.82 | 0.543 – 2.737 | 62.4 | 85% / 15% | 5,020 | 3.2 | 2.2 – 4.1 | 936 Jadestone Bolts | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Storm Lynx 2H Crossbow | 2.218 | 2.182 – 2.391 | 1.838 – 2.887 | 208 | 8% / 23% | 11,773 | 7.6 | 6 – 9.9 | 788 Jadestone Bolts | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Storm Lynx 2H Crossbow | 1.962 | 1.933 – 2.111 | 1.632 – 2.557 | 196.2 | 77% / 17% | 9,731 | 6.3 | 4.9 – 8.2 | 800 Jadestone Bolts | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Storm Lynx 2H Crossbow | 2.262 | 2.217 – 2.46 | 1.847 – 3.193 | 251.4 | 85% / 15% | 3,970 | 2.5 | 2 – 3.4 | 744 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Storm Lynx 2H Crossbow | 1.999 | 1.969 – 2.17 | 1.643 – 2.797 | 230.6 | 79% / 23% | 7,856 | 5 | 4 – 6.6 | 765 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Powerful | Storm Lynx 2H Crossbow | 1.92 | 1.886 – 2.059 | 1.598 – 2.439 | 180 | 72% / 17% | 6,728 | 4.3 | 3.4 – 5.6 | 816 Jadestone Bolts | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Storm Lynx 2H Crossbow | 2.099 | 2.067 – 2.266 | 1.74 – 2.817 | 209.9 | 78% / 24% | 9,374 | 6 | 4.8 – 7.9 | 786 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Powerful | Storm Lynx 2H Crossbow | 2.249 | 2.214 – 2.425 | 1.865 – 3.053 | 204.4 | 76% / 19% | 10,180 | 6.5 | 5.2 – 8.6 | 792 Jadestone Bolts | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Storm Lynx 2H Crossbow | 2.388 | 2.349 – 2.491 | 1.97 – 2.786 | 87.4 | 72% / 34% | 18,057 | 11.6 | 9.2 – 15.1 | 911 Jadestone Bolts | 0 | Venom Pit (dungeon) |
| Drake | 45 | Powerful | Storm Lynx 2H Crossbow | 2.27 | 2.242 – 2.409 | 1.888 – 2.769 | 128.5 | 69% / 32% | 18,774 | 12.1 | 9.6 – 15.6 | 869 Jadestone Bolts | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Storm Lynx 2H Crossbow | 1.928 | 1.899 – 2.079 | 1.599 – 2.572 | 206.6 | 78% / 17% | 9,391 | 6 | 4.8 – 7.9 | 789 Jadestone Bolts | 0 | Green Mangroves |
| Sea Griffin | 45 | Powerful | Storm Lynx 2H Crossbow | 2.187 | 2.148 – 2.345 | 1.821 – 2.768 | 182.3 | 74% / 29% | 16,910 | 10.9 | 8.6 – 14.2 | 814 Jadestone Bolts | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Storm Lynx 2H Crossbow | 0.633 | 0.665 – 0.817 | 0.549 – 2.38 | 76 | 78% / 26% | 18,189 | 11.7 | 8.2 – 14.9 | 922 Jadestone Bolts | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Storm Lynx 2H Crossbow | 2.467 | 2.428 – 2.661 | 2.042 – 3.259 | 211.4 | 82% / 19% | 5,840 | 3.8 | 3 – 4.9 | 784 Jadestone Bolts | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Storm Lynx 2H Crossbow | 1.383 | 1.558 – 2.001 | 1.254 – 2.63 | 115.2 | 85% / 17% | 6,542 | 4.2 | 3.1 – 5.3 | 883 Jadestone Bolts | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Powerful | Storm Lynx 2H Crossbow | 2.045 | 2.014 – 2.185 | 1.707 – 2.574 | 161.4 | 67% / 26% | 10,288 | 6.6 | 5.2 – 8.6 | 836 Jadestone Bolts | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Storm Lynx 2H Crossbow | 2.15 | 2.118 – 2.288 | 1.795 – 2.7 | 169.8 | 79% / 17% | 10,342 | 6.7 | 5.2 – 8.7 | 827 Jadestone Bolts | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Storm Lynx 2H Crossbow | 0.604 | 0.639 – 0.756 | 0.525 – 2.194 | 64.7 | 76% / 19% | 16,075 | 10.3 | 7.5 – 13.3 | 934 Jadestone Bolts | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Storm Lynx 2H Crossbow | 2.179 | 2.143 – 2.327 | 1.82 – 2.736 | 155.7 | 71% / 34% | 21,673 | 13.9 | 10.9 – 18.1 | 841 Jadestone Bolts | 0 | Toxic Bog |
| Spirit Stag | 50 | Powerful | Storm Lynx 2H Crossbow | 0.56 | 0.595 – 0.681 | 0.49 – 2.068 | 45.5 | 65% / 21% | 13,508 | 8.7 | 6.5 – 11.3 | 954 Jadestone Bolts | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Storm Lynx 2H Crossbow | 2.063 | 2.03 – 2.198 | 1.724 – 2.579 | 171.9 | 75% / 19% | 11,078 | 7.1 | 5.6 – 9.3 | 825 Jadestone Bolts | 0 | Towering Divide |
| Nightfang Fish | 51 | Powerful | Storm Lynx 2H Crossbow | 0.541 | 0.574 – 0.651 | 0.473 – 1.998 | 49.2 | 64% / 22% | 22,562 | 14.5 | 10.7 – 18.8 | 950 Jadestone Bolts | 0 | Crescent Lake |
| Wyvern | 51 | Powerful | Storm Lynx 2H Crossbow | 1.963 | 1.935 – 2.064 | 1.622 – 2.345 | 90.6 | 62% / 25% | 17,363 | 11.2 | 8.8 – 14.4 | 908 Jadestone Bolts | 0 | Dragon's Pass |
| Harpy | 52 | Powerful | Storm Lynx 2H Crossbow | 2.055 | 2.025 – 2.184 | 1.708 – 2.513 | 137 | 63% / 3% | 21,172 | 13.6 | 10.8 – 17.6 | 860 Jadestone Bolts | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Storm Lynx 2H Crossbow | 1.623 | 1.6 – 1.748 | 1.356 – 2.208 | 173.9 | 59% / 31% | 27,519 | 17.7 | 13.9 – 23.1 | 823 Jadestone Bolts | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Powerful | Storm Lynx 2H Crossbow | 1.871 | 1.848 – 1.984 | 1.556 – 2.28 | 122 | 62% / 24% | 16,173 | 10.4 | 8.2 – 13.4 | 876 Jadestone Bolts | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Storm Lynx 2H Crossbow | 0.967 | 0.957 – 1.027 | 0.803 – 1.191 | 72.5 | 31% / 21% | 19,426 | 12.5 | 10 – 16.3 | 926 Jadestone Bolts | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Storm Lynx 2H Crossbow | 0.677 | 0.716 – 0.845 | 0.591 – 2.793 | 58 | 81% / 22% | 16,576 | 10.7 | 7.6 – 13.7 | 941 Jadestone Bolts | 0 | Crescent Lake |
| Gas Ball | 54 | Powerful | Storm Lynx 2H Crossbow | 1.732 | 1.695 – 1.891 | 1.41 – 2.508 | 259.7 | 69% / 26% | 17,736 | 11.4 | 8.9 – 15 | 735 Jadestone Bolts | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Storm Lynx 2H Crossbow | 1.706 | 1.927 – 2.44 | 1.541 – 3.229 | 106.6 | 84% / 22% | 9,721 | 6.2 | 4.7 – 7.9 | 891 Jadestone Bolts | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Storm Lynx 2H Crossbow | 2.074 | 2.048 – 2.204 | 1.723 – 2.554 | 132.4 | 72% / 22% | 19,416 | 12.5 | 9.9 – 16.2 | 865 Jadestone Bolts | 0 | Towering Divide |
| Green Dragon | 55 | Powerful | Storm Lynx 2H Crossbow | 2.106 | 2.073 – 2.199 | 1.737 – 2.475 | 85.4 | 59% / 44% | 40,528 | 26.1 | 20.7 – 33.8 | 913 Jadestone Bolts | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Powerful | Storm Lynx 2H Crossbow | 2.406 | 2.374 – 2.565 | 2.001 – 3.024 | 141.6 | 72% / 25% | 11,694 | 7.5 | 6 – 9.8 | 856 Jadestone Bolts | 0 | Murkwoods |
| SeaGullwing | 56 | Powerful | Storm Lynx 2H Crossbow | 1.467 | 1.451 – 1.552 | 1.217 – 1.8 | 91.7 | 44% / 34% | 32,841 | 21.1 | 16.7 – 27.3 | 906 Jadestone Bolts | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Storm Lynx 2H Crossbow | 0.573 | 0.608 – 0.696 | 0.5 – 2.261 | 44 | 74% / 23% | 22,253 | 14.3 | 10.6 – 18.6 | 955 Jadestone Bolts | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Powerful | Storm Lynx 2H Crossbow | 2.067 | 2.038 – 2.183 | 1.716 – 2.491 | 108.8 | 62% / 42% | 36,857 | 23.7 | 18.7 – 30.6 | 889 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Storm Lynx 2H Crossbow | 1.126 | 1.263 – 1.978 | 1.015 – 2.615 | 64.9 | 79% / 26% | 30,089 | 19.3 | 14.7 – 24.8 | 934 Jadestone Bolts | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Storm Lynx 2H Crossbow | 2.933 | 2.881 – 3.081 | 2.426 – 3.501 | 110 | 79% / 25% | 19,271 | 12.4 | 9.8 – 16 | 888 Jadestone Bolts | 0 | Silted Oasis |
| Sand Scorpion | 60 | Powerful | Storm Lynx 2H Crossbow | 1.681 | 1.659 – 1.779 | 1.389 – 2.018 | 82.7 | 54% / 32% | 24,563 | 15.8 | 12.6 – 20.6 | 916 Jadestone Bolts | 0 | Desert Plains |
| Stone Elemental | 60 | Powerful | Storm Lynx 2H Crossbow | 1.434 | 1.603 – 2.106 | 1.296 – 2.774 | 78.2 | 75% / 44% | 32,809 | 21.1 | 16.1 – 27.1 | 920 Jadestone Bolts | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Storm Lynx 2H Crossbow | 1.364 | 1.527 – 1.971 | 1.232 – 2.591 | 81.8 | 78% / 25% | 24,877 | 16 | 12.2 – 20.5 | 917 Jadestone Bolts | 0 | Mausoleum |
| Spiky Slug | 61 | Powerful | Storm Lynx 2H Crossbow | 2.064 | 2.261 – 2.533 | 1.863 – 3.231 | 98.3 | 81% / 31% | 27,554 | 17.7 | 13.6 – 22.8 | 900 Jadestone Bolts | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Storm Lynx 2H Crossbow | 0.775 | 0.818 – 0.908 | 0.673 – 2.382 | 38.1 | 71% / 26% | 32,639 | 21 | 16.1 – 27.3 | 961 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Orb | 62 | Powerful | Storm Lynx 2H Crossbow | 0.78 | 0.826 – 0.926 | 0.679 – 2.693 | 38.4 | 68% / 28% | 27,660 | 17.8 | 13.5 – 23.1 | 961 Jadestone Bolts | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Storm Lynx 2H Crossbow | 0.758 | 0.801 – 0.892 | 0.66 – 2.505 | 37.3 | 67% / 41% | 39,683 | 25.5 | 19.4 – 33.2 | 962 Jadestone Bolts | 0 | Mausoleum |
| Sea Pegasus | 62 | Powerful | Storm Lynx 2H Crossbow | 2.388 | 2.36 – 2.53 | 1.989 – 2.918 | 119.4 | 67% / 29% | 23,733 | 15.3 | 12.1 – 19.7 | 878 Jadestone Bolts | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Powerful | Storm Lynx 2H Crossbow | 1.257 | 1.246 – 1.317 | 1.036 – 1.465 | 34.3 | 41% / 39% | 39,558 | 25.4 | 20.4 – 33.4 | 965 Jadestone Bolts | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Powerful | Storm Lynx 2H Crossbow | 1.329 | 1.318 – 1.409 | 1.107 – 1.585 | 58.6 | 42% / 34% | 47,469 | 30.5 | 24.5 – 39.6 | 940 Jadestone Bolts | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Storm Lynx 2H Crossbow | 0.86 | 0.911 – 1.028 | 0.75 – 3 | 40.3 | 77% / 29% | 29,724 | 19.1 | 14.4 – 24.8 | 959 Jadestone Bolts | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Storm Lynx 2H Crossbow | 2.014 | 1.986 – 2.123 | 1.669 – 2.41 | 100.7 | 66% / 27% | 33,014 | 21.2 | 16.8 – 27.4 | 897 Jadestone Bolts | 0 | Towering Divide |
| Blue Dragon | 65 | Powerful | Storm Lynx 2H Crossbow | 1.685 | 1.668 – 1.773 | 1.404 – 1.982 | 59.5 | 47% / 55% | 67,798 | 43.6 | 35 – 56.6 | 939 Jadestone Bolts | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Storm Lynx 2H Crossbow | 2.002 | 1.972 – 2.095 | 1.652 – 2.37 | 85.8 | 58% / 5% | 62,190 | 40 | 31.8 – 51.9 | 912 Jadestone Bolts | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Powerful | Storm Lynx 2H Crossbow | 1.037 | 1.151 – 1.953 | 0.933 – 2.534 | 45.1 | 67% / 57% | 69,387 | 44.6 | 34.2 – 57.5 | 954 Jadestone Bolts | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Storm Lynx 2H Crossbow | 2.006 | 1.979 – 2.102 | 1.658 – 2.376 | 81.3 | 57% / 52% | 61,303 | 39.4 | 31.4 – 51.3 | 917 Jadestone Bolts | 0 | Desert Plains |
| Young Black Dragon | 66 | Powerful | Storm Lynx 2H Crossbow | 1.859 | 1.835 – 1.949 | 1.54 – 2.194 | 76.4 | 53% / 5% | 62,886 | 40.4 | 32.3 – 52.8 | 922 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Storm Lynx 2H Crossbow | 1.723 | 1.703 – 1.806 | 1.43 – 2.024 | 65.4 | 54% / 33% | 43,202 | 27.8 | 22.3 – 36.1 | 933 Jadestone Bolts | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Storm Lynx 2H Crossbow | 2.716 | 2.673 – 2.849 | 2.247 – 3.232 | 101.9 | 74% / 33% | 28,355 | 18.2 | 14.4 – 23.5 | 896 Jadestone Bolts | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Storm Lynx 2H Crossbow | 1.699 | 1.682 – 1.782 | 1.415 – 1.998 | 59.3 | 54% / 35% | 55,274 | 35.5 | 28.6 – 46.1 | 940 Jadestone Bolts | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Storm Lynx 2H Crossbow | 1.207 | 1.195 – 1.267 | 0.995 – 1.408 | 29.7 | 37% / 31% | 47,182 | 30.3 | 24.4 – 39.7 | 970 Jadestone Bolts | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Powerful | Storm Lynx 2H Crossbow | 0.667 | 0.736 – 1.717 | 0.597 – 2.22 | 25.6 | 63% / 41% | 53,988 | 34.7 | 26.8 – 44.6 | 974 Jadestone Bolts | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Storm Lynx 2H Crossbow | 2.032 | 2.006 – 2.128 | 1.685 – 2.388 | 73.5 | 65% / 31% | 41,230 | 26.5 | 21.2 – 34.5 | 925 Jadestone Bolts | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Storm Lynx 2H Crossbow | 2.736 | 2.688 – 2.859 | 2.252 – 3.211 | 93.3 | 74% / 34% | 32,801 | 21.1 | 16.7 – 27.2 | 905 Jadestone Bolts | 0 | Glowing Depths |
| Glowing Eel | 73 | Powerful | Storm Lynx 2H Crossbow | 1.561 | 1.546 – 1.639 | 1.295 – 1.815 | 50.4 | 48% / 37% | 54,356 | 35 | 28.1 – 45.6 | 949 Jadestone Bolts | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Storm Lynx 2H Crossbow | 2.719 | 2.675 – 2.839 | 2.245 – 3.196 | 83.2 | 73% / 36% | 34,681 | 22.3 | 17.7 – 29 | 915 Jadestone Bolts | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Storm Lynx 2H Crossbow | 1.801 | 1.784 – 1.886 | 1.501 – 2.099 | 59.4 | 56% / 37% | 67,080 | 43.1 | 34.7 – 56 | 940 Jadestone Bolts | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Storm Lynx 2H Crossbow | 2.691 | 2.661 – 2.815 | 2.235 – 3.143 | 64.6 | 73% / 36% | 37,186 | 23.9 | 19.2 – 31.1 | 934 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Powerful | Storm Lynx 2H Crossbow | 0.321 | 0.355 – 1.459 | 0.285 – 1.921 | 4.8 | 58% / 51% | 60,740 | 39 | 31.4 – 50.8 | 995 Jadestone Bolts | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Powerful | Storm Lynx 2H Crossbow | 1.919 | 1.9 – 2.019 | 1.598 – 2.257 | 58.1 | 51% / 43% | 52,872 | 34 | 27.3 – 44.2 | 941 Jadestone Bolts | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Storm Lynx 2H Crossbow | 2.394 | 2.351 – 2.49 | 1.956 – 2.777 | 19.1 | 65% / 51% | 55,458 | 35.6 | 28.9 – 46.8 | 980 Jadestone Bolts | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Powerful | Storm Lynx 2H Crossbow | 1.308 | 1.296 – 1.372 | 1.078 – 1.527 | 30.2 | 37% / 64% | 98,323 | 63.2 | 50.8 – 82.8 | 969 Jadestone Bolts | 0 | Dragon's Pass |
| Wind Drifter | 76 | Powerful | Storm Lynx 2H Crossbow | 2.041 | 2.013 – 2.138 | 1.691 – 2.4 | 76.5 | 59% / 59% | 90,119 | 57.9 | 46.3 – 75.6 | 922 Jadestone Bolts | 0 | Windy Plains |
| Sand Sentinel | 77 | Powerful | Storm Lynx 2H Crossbow | 0.641 | 0.67 – 0.744 | 0.553 – 1.978 | 20.7 | 48% / 46% | 64,503 | 41.5 | 32.8 – 54.1 | 979 Jadestone Bolts | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Storm Lynx 2H Crossbow | 2.747 | 2.712 – 2.869 | 2.277 – 3.199 | 71.7 | 74% / 45% | 80,930 | 52 | 41.7 – 67.8 | 927 Jadestone Bolts | 0 | Windy Plains |
| Baby Wurm | 79 | Powerful | Storm Lynx 2H Crossbow | 0.197 | 0.218 – 1.439 | 0.175 – 1.895 | 2.7 | 56% / 48% | 100,672 | 64.7 | 52.1 – 84.2 | 997 Jadestone Bolts | 0 | Sea of Sand |
| Dark Wizard | 79 | Powerful | Storm Lynx 2H Crossbow | 0.707 | 0.742 – 0.821 | 0.612 – 2.206 | 23.6 | 54% / 43% | 55,059 | 35.4 | 27.9 – 46.2 | 976 Jadestone Bolts | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Storm Lynx 2H Crossbow | 1.699 | 1.845 – 2.08 | 1.53 – 2.615 | 57.3 | 7% / 58% | 80,466 | 51.7 | 40.6 – 67 | 942 Jadestone Bolts | 0 | Dreary Barrens |
| Vampire | 79 | Powerful | Storm Lynx 2H Crossbow | 1.127 | 1.117 – 1.186 | 0.933 – 1.321 | 38.4 | 35% / 42% | 63,428 | 40.8 | 32.7 – 53.5 | 961 Jadestone Bolts | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Powerful | Storm Lynx 2H Crossbow | 1.668 | 1.654 – 1.749 | 1.374 – 1.954 | 33.4 | 45% / 49% | 79,624 | 51.2 | 41.1 – 67.2 | 966 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Storm Lynx 2H Crossbow | 1.478 | 1.459 – 1.54 | 1.215 – 1.722 | 29.6 | 42% / 63% | 105,944 | 68.1 | 54.8 – 89.2 | 970 Jadestone Bolts | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Storm Lynx 2H Crossbow | 1.56 | 1.54 – 1.62 | 1.279 – 1.81 | 31.2 | 5% / 76% | 160,710 | 103.3 | 83.1 – 135.4 | 968 Jadestone Bolts | 0 | Moonscarred Crater |
| Dreadspine | 81 | Powerful | Storm Lynx 2H Crossbow | 1.285 | 1.412 – 1.687 | 1.154 – 2.189 | 41.9 | 57% / 57% | 101,566 | 65.3 | 51.8 – 84.6 | 957 Jadestone Bolts | 0 | Dreary Barrens |
| Moongazer | 81 | Powerful | Storm Lynx 2H Crossbow | 0.788 | 0.821 – 0.905 | 0.679 – 1.843 | 15.8 | 43% / 5% | 27,616 | 17.8 | 14.3 – 23.2 | 984 Jadestone Bolts | 0 | Moonscarred Crater |
| Zephyr | 81 | Powerful | Storm Lynx 2H Crossbow | 1.706 | 1.687 – 1.785 | 1.403 – 1.984 | 40.9 | 49% / 67% | 135,044 | 86.8 | 69.7 – 113.7 | 958 Jadestone Bolts | 0 | Windy Plains |
| Elder Vampire | 82 | Powerful | Storm Lynx 2H Crossbow | 1.071 | 1.06 – 1.123 | 0.884 – 1.25 | 26.8 | 33% / 44% | 102,459 | 65.9 | 53 – 86.1 | 973 Jadestone Bolts | 0 | Dreary Barrens |
| Scar Golem | 82 | Powerful | Storm Lynx 2H Crossbow | 0.388 | 0.428 – 1.436 | 0.346 – 1.869 | 9.3 | 54% / 51% | 88,366 | 56.8 | 44.9 – 73.5 | 990 Jadestone Bolts | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Powerful | Storm Lynx 2H Crossbow | 0.975 | 0.962 – 1.018 | 0.801 – 1.139 | 20.9 | 31% / 51% | 105,733 | 68 | 54.9 – 89.1 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Storm Lynx 2H Crossbow | 0.672 | 0.776 – 1.138 | 0.622 – 1.546 | 5.6 | 58% / 53% | 113,037 | 72.7 | 58.6 – 95 | 994 Jadestone Bolts | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Powerful | Storm Lynx 2H Crossbow | 0.749 | 0.776 – 0.855 | 0.643 – 1.414 | 8.2 | 37% / 59% | 106,444 | 68.4 | 55.2 – 89.5 | 992 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Storm Lynx 2H Crossbow | 0.918 | 0.964 – 1.065 | 0.796 – 2.702 | 28.7 | 68% / 44% | 72,768 | 46.8 | 36.5 – 61.1 | 971 Jadestone Bolts | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Powerful | Storm Lynx 2H Crossbow | 2.189 | 2.161 – 2.28 | 1.797 – 2.541 | 46.9 | 58% / 52% | 107,774 | 69.3 | 55.6 – 90.7 | 952 Jadestone Bolts | 0 | Windy Plains |
| Black Dragon | 85 | Powerful | Storm Lynx 2H Crossbow | 1.016 | 1.005 – 1.063 | 0.837 – 1.187 | 20.6 | 3% / 69% | 135,182 | 86.9 | 70.3 – 113.9 | 979 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Storm Lynx 2H Crossbow | 2.505 | 2.474 – 2.615 | 2.063 – 2.912 | 49.1 | 76% / 66% | 150,880 | 97 | 77.9 – 126.7 | 950 Jadestone Bolts | 0 | Windy Plains |
| Blood Imp | 86 | Powerful | Storm Lynx 2H Crossbow | 0.723 | 0.714 – 0.754 | 0.592 – 0.844 | 14.7 | 23% / 53% | 107,696 | 69.2 | 56 – 90.9 | 985 Jadestone Bolts | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Storm Lynx 2H Crossbow | 2.265 | 2.236 – 2.359 | 1.859 – 2.628 | 43.9 | 62% / 53% | 92,995 | 59.8 | 48 – 78.3 | 955 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Powerful | Storm Lynx 2H Crossbow | 0.878 | 0.864 – 0.915 | 0.717 – 1.02 | 16 | 28% / 54% | 117,313 | 75.4 | 61 – 99 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Storm Lynx 2H Crossbow | 1.097 | 1.082 – 1.144 | 0.896 – 1.276 | 19.4 | 36% / 5% | 114,248 | 73.5 | 59.5 – 96.3 | 980 Jadestone Bolts | 0 | Bloodlands |
| Emerald Dragon | 88 | Powerful | Storm Lynx 2H Crossbow | 0.94 | 0.927 – 0.98 | 0.768 – 1.091 | 16.1 | 28% / 71% | 143,904 | 92.5 | 74.8 – 121.5 | 984 Jadestone Bolts | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Storm Lynx 2H Crossbow | 1.059 | 1.043 – 1.104 | 0.866 – 1.23 | 16.3 | 35% / 51% | 119,826 | 77 | 62.3 – 101.2 | 983 Jadestone Bolts | 0 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Storm Lynx 2H Crossbow | 1.302 | 1.283 – 1.353 | 1.062 – 1.51 | 24.9 | 43% / 45% | 110,732 | 71.2 | 57.3 – 93.1 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Storm Lynx 2H Crossbow | 1.179 | 1.161 – 1.229 | 0.963 – 1.367 | 18.1 | 35% / 69% | 150,381 | 96.7 | 78.2 – 126.8 | 982 Jadestone Bolts | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Storm Lynx 2H Crossbow | 2.133 | 2.106 – 2.213 | 1.75 – 2.475 | 32.8 | 59% / 56% | 110,744 | 71.2 | 57.2 – 93.4 | 966 Jadestone Bolts | 0 | Bloodlands |
| Drowned Rifleman | 90 | Powerful | Storm Lynx 2H Crossbow | 0.889 | 0.877 – 0.927 | 0.728 – 1.037 | 16.5 | 27% / 63% | 133,964 | 86.1 | 69.7 – 113.1 | 983 Jadestone Bolts | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Powerful | Storm Lynx 2H Crossbow | 0.793 | 0.778 – 0.824 | 0.645 – 0.921 | 3.6 | 24% / 76% | 151,513 | 97.4 | 78.6 – 127.4 | 996 Jadestone Bolts | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Powerful | Storm Lynx 2H Crossbow | 1.583 | 1.564 – 1.65 | 1.298 – 1.843 | 28.3 | 44% / 52% | 105,596 | 67.9 | 54.6 – 88.8 | 971 Jadestone Bolts | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Storm Lynx 2H Crossbow | 1.21 | 1.197 – 1.266 | 0.997 – 1.413 | 21.6 | 41% / 46% | 119,666 | 76.9 | 62.1 – 100.8 | 978 Jadestone Bolts | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Storm Lynx 2H Crossbow | 1.925 | 1.89 – 2.002 | 1.572 – 2.233 | 15.6 | 55% / 63% | 112,053 | 72 | 58.3 – 94.6 | 984 Jadestone Bolts | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Storm Lynx 2H Crossbow | 1.419 | 1.399 – 1.475 | 1.159 – 1.647 | 24.3 | 48% / 46% | 120,936 | 77.8 | 62.6 – 101.7 | 975 Jadestone Bolts | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Storm Lynx 2H Crossbow | 1.098 | 1.086 – 1.149 | 0.905 – 1.282 | 22.2 | 33% / 7% | 199,378 | 128.2 | 103.5 – 167.9 | 977 Jadestone Bolts | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Storm Lynx 2H Crossbow | 0 | 0 – 1.001 | 0 – 1.313 | — | 41% / 64% |  |  | 63.9 – 106.2 | 0 Jadestone Bolts | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Powerful | Storm Lynx 2H Crossbow | 0.226 | 0.25 – 0.646 | 0.201 – 0.855 | 4.1 | 26% / 58% | 128,828 | 82.8 | 66.7 – 108.1 | 996 Jadestone Bolts | 0 | Storm Valley |
| Storm Dragon | 92 | Powerful | Storm Lynx 2H Crossbow | 0.854 | 0.838 – 0.888 | 0.695 – 0.991 | 6.1 | 25% / 73% | 141,145 | 90.7 | 73.2 – 118.7 | 994 Jadestone Bolts | 0 | Storm Valley |
| Storm Elemental | 92 | Powerful | Storm Lynx 2H Crossbow | 1.292 | 1.277 – 1.348 | 1.063 – 1.508 | 24.9 | 35% / 58% | 89,535 | 57.6 | 46.4 – 75.3 | 975 Jadestone Bolts | 0 | Storm Valley |
| Storm Fang | 92 | Powerful | Storm Lynx 2H Crossbow | 0.649 | 0.64 – 0.677 | 0.53 – 0.755 | 13.2 | 21% / 57% | 145,330 | 93.4 | 75.5 – 122.5 | 987 Jadestone Bolts | 0 | Storm Valley |
| Storm Lynx | 92 | Powerful | Storm Lynx 2H Crossbow | 0.885 | 0.873 – 0.924 | 0.727 – 1.034 | 19 | 26% / 72% | 156,673 | 100.7 | 81.5 – 132.1 | 981 Jadestone Bolts | 0 | Storm Valley |
| Kelsarin Archer | 93 | Powerful | Storm Lynx 2H Crossbow | 0.694 | 0.685 – 0.723 | 0.567 – 0.809 | 13.3 | 2% / 69% | 177,232 | 113.9 | 92.1 – 149.4 | 986 Jadestone Bolts | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Powerful | Storm Lynx 2H Crossbow | 0.764 | 0.755 – 0.797 | 0.624 – 0.892 | 15.1 | 25% / 59% | 133,314 | 85.7 | 69.3 – 112.5 | 985 Jadestone Bolts | 0.34 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Storm Lynx 2H Crossbow | 0.988 | 0.977 – 1.033 | 0.814 – 1.155 | 20.4 | 33% / 53% | 120,644 | 77.6 | 62.7 – 101.7 | 979 Jadestone Bolts | 0 | Kelsarin Wastes |
| Dracolith | 94 | Powerful | Storm Lynx 2H Crossbow | 0.816 | 0.906 – 1.493 | 0.731 – 1.965 | 19.6 | 53% / 7% | 136,263 | 87.6 | 69.8 – 113.9 | 980 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Powerful | Storm Lynx 2H Crossbow | 1.008 | 1.115 – 1.916 | 0.903 – 2.489 | 23.6 | 62% / 54% | 97,106 | 62.4 | 49.4 – 80.8 | 976 Jadestone Bolts | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Powerful | Storm Lynx 2H Crossbow | 1.232 | 1.22 – 1.291 | 1.017 – 1.439 | 23.2 | 34% / 6% | 140,087 | 90.1 | 72.6 – 117.9 | 976 Jadestone Bolts | 0 | Kelsarin Wastes |
| Krakeling | 94 | Powerful | Storm Lynx 2H Crossbow | 0.746 | 0.731 – 0.774 | 0.607 – 0.864 | 8.8 | 25% / 58% | 120,999 | 77.8 | 62.8 – 101.7 | 991 Jadestone Bolts | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Powerful | Storm Lynx 2H Crossbow | 0.409 | 0.451 – 1.327 | 0.364 – 1.736 | 9.2 | 53% / 55% | 117,292 | 75.4 | 60.1 – 97.7 | 991 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Storm Lynx 2H Crossbow | 0.636 | 0.701 – 1.715 | 0.569 – 2.24 | 14 | 61% / 68% | 133,959 | 86.1 | 68 – 111.6 | 986 Jadestone Bolts | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Powerful | Storm Lynx 2H Crossbow | 0.783 | 0.864 – 1.863 | 0.701 – 2.433 | 15.9 | 61% / 55% | 81,158 | 52.2 | 41.3 – 67.7 | 984 Jadestone Bolts | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Storm Lynx 2H Crossbow | 0.957 | 0.941 – 0.995 | 0.78 – 1.109 | 11.6 | 32% / 55% | 144,973 | 93.2 | 75.3 – 122.1 | 988 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | Storm Lynx 2H Crossbow | 1.98 | 1.957 – 2.064 | 1.624 – 2.308 | 28.3 | 56% / 59% | 132,069 | 84.9 | 68.3 – 111.1 | 971 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Powerful | Storm Lynx 2H Crossbow | 0.669 | 0.658 – 0.696 | 0.545 – 0.776 | 9.3 | 2% / 7% | 137,989 | 88.7 | 71.6 – 116 | 990 Jadestone Bolts | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Storm Lynx 2H Crossbow | 2.002 | 1.971 – 2.082 | 1.634 – 2.322 | 23.1 | 55% / 6% | 117,304 | 75.4 | 60.8 – 98.7 | 976 Jadestone Bolts | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Powerful | Storm Lynx 2H Crossbow | 1.04 | 1.018 – 1.076 | 0.844 – 1.206 | 1.6 | 29% / 67% | 81,194 | 52.2 | 42.1 – 68.2 | 998 Jadestone Bolts | 0 | Kraken's Domain (dungeon) |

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
