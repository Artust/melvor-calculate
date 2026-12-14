# Attack

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Fen

The stance data identifies XP recipients per damage. Choose an Attack-granting stance with a weapon that supplies its matching accuracy bonus. Fight sustainable targets with reliable hit chance and a manageable food bill. Compare complete kill cycles including turn order and enemy defenses before treating a higher weapon power number as faster training.

## Liên quan trong data

Melee: tăng accuracy và dùng được vũ khí melee theo level.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)
- [areas](../combat/areas.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Stab | Melee | 0.4 |
| Slash | Melee | 0.12 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Bảng không xếp hạng: bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, stance).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`.

### Mốc 1

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Shrimp/giờ | Shrimp/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Stone Sword | 0.531 | 0.522 – 0.578 | 0.437 – 0.75 | 239 | 53% / 51% | 2,606 | 224.5 | 174.8 – 295.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Stone Sword | 0.547 | 0.537 – 0.595 | 0.448 – 0.788 | 246.3 | 52% / 61% | 3,477 | 299.5 | 233.4 – 394.3 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Stone Sword | 0.358 | 0.353 – 0.385 | 0.299 – 0.489 | 161.2 | 35% / 82% | 5,720 | 492.8 | 386 – 640.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Stone Sword | 0.427 | 0.422 – 0.454 | 0.354 – 0.53 | 96 | 31% / 65% | 7,544 | 649.9 | 515.4 – 837.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Stone Sword | 0.564 | 0.559 – 0.601 | 0.47 – 0.713 | 127 | 41% / 73% | 6,182 | 532.6 | 421.1 – 689.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Stone Sword | 0.344 | 0.341 – 0.364 | 0.286 – 0.412 | 61.9 | 23% / 71% | 7,888 | 679.5 | 546.5 – 881.6 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Stone Sword | 0.22 | 0.218 – 0.232 | 0.182 – 0.26 | 33 | 16% / 88% | 14,794 | 1,274.4 | 1,024.2 – 1,651 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Stone Sword | 0.14 | 0.139 – 0.148 | 0.116 – 0.167 | 25.1 | 12% / 79% | 18,978 | 1,635 | 1,316.7 – 2,138.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Stone Sword | 0.174 | 0.173 – 0.183 | 0.144 – 0.205 | 22.3 | 14% / 77% | 11,864 | 1,022 | 825 – 1,338.5 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Stone Sword | 0.22 | 0.219 – 0.232 | 0.182 – 0.262 | 33 | 18% / 86% | 23,739 | 2,045.1 | 1,643.6 – 2,665.8 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Stone Sword | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 2.6 | 9% / 84% | 18,865 | 1,625.2 | 1,310.4 – 2,121.6 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Stone Sword | 0.203 | 0.202 – 0.213 | 0.168 – 0.238 | 22.9 | 18% / 81% | 20,206 | 1,740.7 | 1,404.5 – 2,279.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Stone Sword | 0.072 | 0.071 – 0.076 | 0.059 – 0.085 | 9.3 | 7% / 91% | 28,869 | 2,487 | 2,008.4 – 3,192.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Stone Sword | 0.046 | 0.046 – 0.048 | 0.038 – 0.054 | 3.2 | 5% / 92% | 41,859 | 3,606.1 | 2,908.1 – 4,638.2 |  | 249.55 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Stone Sword | 0.11 | 0.109 – 0.115 | 0.09 – 0.129 | 9.9 | 11% / 89% | 63,718 | 5,489.2 | 4,433.6 – 7,104.7 |  | 402.87 | Slime Forest |
| Bee | 23 | Stab | Stone Sword | 0.084 | 0.083 – 0.088 | 0.069 – 0.098 | 5.4 | 8% / 9% | 98,505 | 8,486 | 6,846.9 – 10,935.3 |  | 622.4 | Stinging Nest |
| Undead Farmer | 23 | Stab | Stone Sword | 0.109 | 0.107 – 0.114 | 0.089 – 0.127 | 6.5 | 1% / 86% | 35,494 | 3,057.8 | 2,467.8 – 3,986 |  | 175.31 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Stone Sword | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 4.7 | 6% / 87% | 62,482 | 5,382.7 | 4,342.2 – 7,017.8 |  | 390.38 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Stone Sword | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.4 | 3% / 93% | 59,151 | 5,095.7 | 4,106.7 – 6,548.7 |  | 370.72 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Stone Sword | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 2 | 5% / 91% | 109,912 | 9,468.7 | 7,633.6 – 12,232.2 |  | 705.91 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Stone Sword | 0.024 | 0.023 – 0.025 | 0.019 – 0.027 | 1.2 | 3% / 93% | 64,494 | 5,556.1 | 4,478.4 – 7,139.1 |  | 414.22 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Stone Sword | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 1.5 | 3% / 93% | 79,778 | 6,872.7 | 5,540.1 – 8,831.2 |  | 508.18 | Slime Forest |
| Bug Swarm | 32 | Stab | Stone Sword | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 3.1 | 5% / 91% | 74,260 | 6,397.4 | 5,158.9 – 8,236.1 |  | 464.58 | Green Mangroves |
| Giant Hornet | 33 | Stab | Stone Sword | 0.049 | 0.048 – 0.05 | 0.039 – 0.056 | 1.9 | 7% / 91% | 127,571 | 10,990 | 8,859.9 – 14,138.9 |  | 835.93 | Stinging Nest |
| Carrion Crow | 36 | Stab | Stone Sword | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 1.6 | 6% / 92% | 87,592 | 7,545.8 | 6,082.9 – 9,708.3 |  | 572.12 | Toxic Bog |
| Creeper Vines | 36 | Stab | Stone Sword | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 1.1 | 3% / 93% | 79,392 | 6,839.5 | 5,512.8 – 8,756.9 |  | 520.15 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Stone Sword | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.9 | 4% / 89% | 69,257 | 5,966.4 | 4,808.9 – 7,715.3 |  | 448.57 | Murkwoods |
| Treant | 36 | Stab | Stone Sword | 0 | 0 – 0.054 | 0 – 0.072 | — | 9% / 92% |  |  | 3,361.1 – 5,353.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Stone Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.6 | 3% / 9% | 133,244 | 11,478.8 | 9,251.2 – 14,847.2 |  | 861.91 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Stone Sword | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.7 | 3% / 9% | 88,029 | 7,583.5 | 6,111.9 – 9,808.6 |  | 566.54 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Stone Sword | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 0.6 | 4% / 9% | 99,213 | 8,547 | 6,888.4 – 11,055.1 |  | 596.63 | Silted Oasis |
| Will O Wisp | 41 | Stab | Stone Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 2% / 94% | 86,767 | 7,474.8 | 6,023.6 – 9,547 |  | 568.09 | Misty Thicket |
| Siltspinner | 42 | Stab | Stone Sword | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.7 | 4% / 92% | 126,080 | 10,861.6 | 8,754 – 13,976.5 |  | 721.63 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Stone Sword | 0.024 | 0.023 – 0.024 | 0.019 – 0.027 | 0.7 | 4% / 91% | 120,119 | 10,348 | 8,340 – 13,383.5 |  | 741.4 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Stone Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.3 | 2% / 94% | 84,183 | 7,252.2 | 5,844.5 – 9,261.5 |  | 549.01 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Stone Sword | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.9 | 4% / 92% | 88,556 | 7,628.9 | 6,148.8 – 9,816.4 |  | 577.98 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Stone Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.5 | 3% / 9% | 80,026 | 6,894.1 | 5,556 – 8,918.5 |  | 524.78 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Stone Sword | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.7 | 4% / 92% | 96,345 | 8,299.9 | 6,689.3 – 10,680.2 |  | 620.88 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 2% / 94% | 161,588 | 13,920.5 | 11,218 – 17,745.5 |  | 987.66 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Stone Sword | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.2 | 3% / 93% | 114,644 | 9,876.4 | 7,959 – 12,703.2 |  | 686.57 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Stone Sword | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.4 | 4% / 93% | 127,993 | 11,026.4 | 8,886.2 – 14,189.2 |  | 766.51 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Stone Sword | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.8 | 5% / 91% | 112,802 | 9,717.7 | 7,832.3 – 12,566.7 |  | 692.2 | Green Mangroves |
| Sea Griffin | 45 | Stab | Stone Sword | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 0.7 | 5% / 92% | 139,044 | 11,978.4 | 9,654.1 – 15,413.6 |  | 773.19 | Sea Cliffside |
| Spitterfish | 45 | Stab | Stone Sword | 0.021 | 0.021 – 0.023 | 0.018 – 0.025 | 0.8 | 4% / 92% | 148,052 | 12,754.4 | 10,278.9 – 16,412 |  | 862.37 | Crescent Lake |
| Toxic Moth | 45 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 2% / 94% | 91,611 | 7,892.1 | 6,359.9 – 10,056.7 |  | 589.6 | Toxic Bog |
| Oak Treant | 46 | Stab | Stone Sword | 0 | 0 – 0.016 | 0 – 0.021 | — | 4% / 91% |  |  | 4,707.4 – 7,505.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Stone Sword | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.6 | 5% / 93% | 88,982 | 7,665.6 | 6,178.1 – 9,864.1 |  | 580.77 | Murkwoods |
| Silt Scuttler | 47 | Stab | Stone Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 2% / 91% | 114,496 | 9,863.6 | 7,948.9 – 12,718.8 |  | 639.53 | Silted Oasis |
| Sailfish | 48 | Stab | Stone Sword | 0.02 | 0.02 – 0.022 | 0.017 – 0.024 | 0.7 | 4% / 91% | 147,175 | 12,678.8 | 10,217.9 – 16,346.7 |  | 853.53 | Crescent Lake |
| Plaguewing | 50 | Stab | Stone Sword | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 3% / 93% | 139,328 | 12,002.8 | 9,673 – 15,435.6 |  | 820.36 | Toxic Bog |
| Spirit Stag | 50 | Stab | Stone Sword | 0.011 | 0.011 – 0.012 | 0.01 – 0.014 | 0.3 | 2% / 91% | 105,136 | 9,057.2 | 7,298.9 – 11,655.5 |  | 653.85 | Misty Thicket |
| Wolf | 50 | Stab | Stone Sword | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.5 | 4% / 91% | 109,221 | 9,409.2 | 7,583.1 – 12,110 |  | 694.72 | Towering Divide |
| Nightfang Fish | 51 | Stab | Stone Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.3 | 2% / 91% | 167,077 | 14,393.4 | 11,599 – 18,522.4 |  | 892.4 | Crescent Lake |
| Wyvern | 51 | Stab | Stone Sword | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 92% | 119,982 | 10,336.2 | 8,329.4 – 13,301.7 |  | 723.02 | Dragon's Pass |
| Harpy | 52 | Stab | Stone Sword | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.5 | 4% / 93% | 147,972 | 12,747.5 | 10,273.4 – 16,403.9 |  | 880.59 | Towering Divide |
| Silt Mosquito | 52 | Stab | Stone Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.3 | 2% / 93% | 192,725 | 16,602.9 | 13,380.1 – 21,365.6 |  | 1,006.65 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Stone Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 2% / 92% | 121,472 | 10,464.6 | 8,433.1 – 13,466.8 |  | 749.76 | Murkwoods |
| Sea Pelican | 53 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | % / 91% | 157,232 | 13,545.2 | 10,915.2 – 17,431.7 |  | 780.56 | Sea Cliffside |
| Culfish | 54 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 162,908 | 14,034.2 | 11,309.4 – 17,859.2 |  | 875.99 | Crescent Lake |
| Gas Ball | 54 | Stab | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 1% / 94% | 191,196 | 16,471.1 | 13,273.5 – 20,941.3 |  | 985.42 | Blackstone Basin |
| Willow Treant | 54 | Stab | Stone Sword | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 94% |  |  | 6,759.9 – 10,779.7 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Stone Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.4 | 4% / 92% | 155,046 | 13,356.9 | 10,764.2 – 17,188.4 |  | 862.17 | Towering Divide |
| Green Dragon | 55 | Stab | Stone Sword | 0.018 | 0.018 – 0.018 | 0.015 – 0.021 | 0.2 | 3% / 93% | 177,942 | 15,329.4 | 12,353.4 – 19,665 |  | 885.31 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Stone Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1% / 94% | 111,719 | 9,624.4 | 7,755.8 – 12,241.1 |  | 678.76 | Murkwoods |
| SeaGullwing | 56 | Stab | Stone Sword | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 3% / 93% | 187,413 | 16,145.3 | 13,011.1 – 20,746.6 |  | 924.31 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 2% / 92% | 152,804 | 13,163.8 | 10,608 – 16,940.4 |  | 789.3 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Stone Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.3 | 3% / 93% | 167,509 | 14,430.5 | 11,629.3 – 18,523.7 |  | 826.15 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Stone Sword | 0 | 0 – 0.009 | 0 – 0.012 | — | 2% / 92% |  |  | 12,338.3 – 19,675.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 94% | 172,527 | 14,862.9 | 11,977 – 18,898.2 |  | 804.66 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 1% / 92% | 127,176 | 10,956 | 8,828.8 – 14,099.4 |  | 713.53 | Desert Plains |
| Stone Elemental | 60 | Stab | Stone Sword | 0 | 0 – 0.024 | 0 – 0.031 | — | 5% / 93% |  |  | 9,021 – 14,383.3 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Stone Sword | 0 | 0 – 0.02 | 0 – 0.026 | — | 5% / 92% |  |  | 10,643 – 16,969.9 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 2% / 94% |  |  | 12,630.5 – 20,142.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 92% | 190,428 | 16,405 | 13,219.8 – 21,111.9 |  | 880.69 | Mausoleum |
| Phantasm Orb | 62 | Stab | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 94% | 193,704 | 16,687.2 | 13,447.1 – 21,203.8 |  | 897.72 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Stone Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 2% / 93% | 167,221 | 14,405.8 | 11,608.9 – 18,465.7 |  | 774.99 | Mausoleum |
| Sea Pegasus | 62 | Stab | Stone Sword | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 94% | 177,734 | 15,311.4 | 12,338.5 – 19,453.9 |  | 813.41 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 93% | 155,831 | 13,424.6 | 10,818 – 17,276.4 |  | 817.58 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 92% | 217,783 | 18,761.6 | 15,118.9 – 24,144.6 |  | 998.78 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Stone Sword | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1% / 94% | 198,794 | 17,125.8 | 13,800.5 – 21,752.8 |  | 906.01 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Stone Sword | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 3% / 92% | 196,145 | 16,897.5 | 13,617.1 – 21,745.2 |  | 959 | Towering Divide |
| Blue Dragon | 65 | Stab | Stone Sword | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 2% / 93% | 214,198 | 18,452.8 | 14,870.2 – 23,585.3 |  | 948.41 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 93% | 221,319 | 19,066.2 | 15,364.5 – 24,369.3 |  | 958.34 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Stone Sword | 0 | 0 – 0.018 | 0 – 0.024 | — | 4% / 94% |  |  | 13,897.4 – 22,160.6 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 94% | 208,473 | 17,959.5 | 14,472.6 – 22,944.4 |  | 940.3 | Desert Plains |
| Young Black Dragon | 66 | Stab | Stone Sword | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.2 | 3% / 93% | 221,366 | 19,070.2 | 15,367.9 – 24,414 |  | 908.9 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 93% | 198,276 | 17,081.1 | 13,764.7 – 21,981.8 |  | 833.34 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1% / 94% | 170,577 | 14,694.9 | 11,841.6 – 18,651.4 |  | 802.34 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.1 | 2% / 93% | 239,049 | 20,593.6 | 16,595.2 – 26,502.2 |  | 1,030.97 | Desert Plains |
| Sea Drake | 70 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 92% | 220,121 | 18,963 | 15,281 – 24,404 |  | 949.34 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Stone Sword | 0 | 0 – 0.007 | 0 – 0.01 | — | 2% / 93% |  |  | 12,793.6 – 20,402.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 202,956 | 17,484.2 | 14,089.4 – 22,500.9 |  | 902.32 | Glowing Depths |
| Glowsquid | 72 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 184,619 | 15,904.6 | 12,816.4 – 20,182.3 |  | 862.88 | Glowing Depths |
| Glowing Eel | 73 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 214,927 | 18,515.6 | 14,920.5 – 23,828.1 |  | 943.92 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 185,858 | 16,011.3 | 12,902.4 – 20,314.7 |  | 865 | Glowing Depths |
| Sand Drake | 73 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0 | 1% / 93% | 272,329 | 23,460.6 | 18,905.3 – 30,185.1 |  | 1,072.43 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 188,910 | 16,274.2 | 13,114.2 – 20,645.7 |  | 870 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 1% / 93% |  |  | 11,307.7 – 18,033.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 222,959 | 19,207.5 | 15,478 – 24,351.4 |  | 917.21 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 190,994 | 16,453.7 | 13,258.8 – 20,844.7 |  | 874.09 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Stone Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 94% | 246,572 | 21,241.7 | 17,117.4 – 27,078.5 |  | 991.3 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Stone Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 2% / 94% | 253,862 | 21,869.8 | 17,623.7 – 27,870.5 |  | 1,090.48 | Windy Plains |
| Sand Sentinel | 77 | Stab | Stone Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 244,820 | 21,090.8 | 16,995.5 – 26,733.7 |  | 941.22 | Sea of Sand |
| Wind Elemental | 78 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 328,069 | 28,262.5 | 22,774.7 – 35,821.6 |  | 1,135.75 | Windy Plains |
| Baby Wurm | 79 | Stab | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 1% / 93% |  |  | 19,181.8 – 30,591.2 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 221,725 | 19,101.2 | 15,392.3 – 24,219 |  | 915.67 | Dreary Barrens |
| Nightwing | 79 | Stab | Stone Sword | 0 | 0 – 0.013 | 0 – 0.017 | — | 3% / 94% |  |  | 14,735.6 – 23,498.8 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1% / 93% | 216,745 | 18,672.2 | 15,046.7 – 24,019.8 |  | 900.34 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Stone Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 280,360 | 24,152.4 | 19,462.7 – 30,606.2 |  | 1,000.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 259,726 | 22,374.9 | 18,030.4 – 28,494.7 |  | 926.95 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 94% | 302,832 | 26,088.4 | 21,022.8 – 33,128.6 |  | 1,078.95 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Stone Sword | 0 | 0 – 0.016 | 0 – 0.021 | — | 3% / 94% |  |  | 18,529.9 – 29,549 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 274,009 | 23,605.4 | 19,021.8 – 29,910.2 |  | 967.96 | Moonscarred Crater |
| Zephyr | 81 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1% / 94% | 315,041 | 27,140.2 | 21,870.5 – 34,558.5 |  | 1,158.07 | Windy Plains |
| Elder Vampire | 82 | Stab | Stone Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 93% | 327,007 | 28,171 | 22,701.1 – 36,206.8 |  | 1,122.69 | Dreary Barrens |
| Scar Golem | 82 | Stab | Stone Sword | 0 | 0 – 0.006 | 0 – 0.007 | — | 1% / 93% |  |  | 16,005.6 – 25,525.5 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 286,959 | 24,721 | 19,920.9 – 31,689.7 |  | 942.92 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Stone Sword | 0 | 0 – 0.01 | 0 – 0.013 | — | 2% / 93% |  |  | 19,377.7 – 30,903.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 296,658 | 25,556.5 | 20,594.1 – 32,359.7 |  | 985.78 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 1% / 94% | 276,334 | 23,805.7 | 19,183.3 – 30,174.5 |  | 969.58 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 357,212 | 30,773.2 | 24,797.8 – 38,987.1 |  | 1,157.17 | Windy Plains |
| Black Dragon | 85 | Stab | Stone Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 2% / 94% | 294,314 | 25,354.6 | 20,431.6 – 32,263.9 |  | 953.42 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 1% / 94% | 354,200 | 30,513.6 | 24,588.8 – 38,828.7 |  | 1,190.38 | Windy Plains |
| Blood Imp | 86 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 279,110 | 24,044.8 | 19,376 – 30,803.3 |  | 1,082.95 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 298,602 | 25,724 | 20,729.1 – 32,584.5 |  | 959.76 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Stone Sword | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 295,378 | 25,446.3 | 20,505.3 – 32,584.3 |  | 949.4 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 1% / 93% | 314,386 | 27,083.7 | 21,824.9 – 34,704.5 |  | 1,048.06 | Bloodlands |
| Emerald Dragon | 88 | Stab | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0 | 1% / 94% | 301,451 | 25,969.4 | 20,927 – 33,030.9 |  | 958.44 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 1% / 93% | 319,652 | 27,537.4 | 22,190.5 – 35,272.1 |  | 1,021.04 | Bloodlands |
| Drowned Crewman | 89 | Stab | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 2% / 93% | 337,712 | 29,093.2 | 23,444.3 – 37,340.8 |  | 1,062.24 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 322,614 | 27,792.6 | 22,396.1 – 35,340.8 |  | 1,028.91 | Bloodlands |
| Blood Summoner | 90 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | % / 94% | 326,459 | 28,123.8 | 22,662.9 – 35,615.9 |  | 1,034.76 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Stone Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 312,252 | 26,899.9 | 21,676.9 – 34,244.5 |  | 964.44 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 291,292 | 25,094.2 | 20,221.6 – 31,869 |  | 927.58 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 328,015 | 28,257.9 | 22,770.9 – 35,799.6 |  | 1,005.56 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Stone Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 1% / 93% | 350,142 | 30,164 | 24,307.2 – 38,694.9 |  | 1,070.19 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0 | 1% / 94% | 285,845 | 24,625 | 19,843.5 – 31,180.3 |  | 978.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 353,057 | 30,415.2 | 24,509.4 – 38,980.8 |  | 1,072.71 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 416,655 | 35,894 | 28,924.5 – 45,625.4 |  | 1,188.31 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 1% / 94% |  |  | 17,909.7 – 28,562.7 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Stone Sword | 0 | 0 – 0.003 | 0 – 0.003 | — | 1% / 93% |  |  | 19,701.6 – 31,420.2 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Stone Sword | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 279,749 | 24,099.8 | 19,420.3 – 30,633.6 |  | 919.23 | Storm Valley |
| Storm Elemental | 92 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 246,894 | 21,269.5 | 17,139.5 – 26,932.5 |  | 944.02 | Storm Valley |
| Storm Fang | 92 | Stab | Stone Sword | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0 | 1% / 93% | 341,876 | 29,452 | 23,733.2 – 37,674.2 |  | 1,137.86 | Storm Valley |
| Storm Lynx | 92 | Stab | Stone Sword | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 94% | 316,888 | 27,299.3 | 21,998.7 – 34,704.1 |  | 1,056.4 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Stone Sword | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 372,260 | 32,069.5 | 25,842.6 – 40,761.5 |  | 1,057.26 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 303,329 | 26,131.2 | 21,057.2 – 33,407.2 |  | 860.3 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Stone Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 93% | 305,078 | 26,281.9 | 21,178.8 – 33,635.5 |  | 1,042.22 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Stone Sword | 0 | 0 – 0.012 | 0 – 0.016 | — | 3% / 94% |  |  | 18,911.8 – 30,159.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 18,996.4 – 30,295.4 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 373,716 | 32,195 | 25,943.5 – 40,765.4 |  | 1,061.4 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 93% | 275,294 | 23,716.1 | 19,111 – 30,325 |  | 911.85 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Stone Sword | 0 | 0 – 0.005 | 0 – 0.007 | — | 1% / 93% |  |  | 18,865 – 30,085.7 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Stone Sword | 0 | 0 – 0.009 | 0 – 0.013 | — | 2% / 94% |  |  | 19,056.3 – 30,390.2 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 1% / 94% |  |  | 15,354.1 – 24,486.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 93% | 352,426 | 30,360.8 | 24,465.6 – 38,838.2 |  | 1,073.97 | Drowned Abyss |
| Drowned One | 95 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 356,096 | 30,677 | 24,720.3 – 38,843.3 |  | 1,085.15 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 283,816 | 24,450.2 | 19,702.7 – 31,070.3 |  | 1,030.58 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | % / 94% | 309,766 | 26,685.7 | 21,504 – 33,789.5 |  | 941.17 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | % / 94% | 186,970 | 16,107.1 | 12,979.5 – 20,394.8 |  | 649.44 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Stone Sword | 0.165 | 0.162 – 0.179 | 0.135 – 0.234 | 247 | 55% / 51% | 2,578 | 222.1 | 173.1 – 292.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Stone Sword | 0.182 | 0.178 – 0.2 | 0.148 – 0.262 | 273.3 | 6% / 61% | 3,350 | 288.6 | 224.5 – 381.8 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Stone Sword | 0.119 | 0.117 – 0.128 | 0.099 – 0.161 | 178.7 | 4% / 82% | 5,598 | 482.3 | 379.3 – 629.2 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Stone Sword | 0.133 | 0.131 – 0.141 | 0.11 – 0.165 | 99.5 | 33% / 65% | 7,514 | 647.3 | 513.4 – 834.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Stone Sword | 0.19 | 0.188 – 0.203 | 0.158 – 0.24 | 142.6 | 47% / 73% | 6,069 | 522.8 | 414 – 677.9 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Stone Sword | 0.154 | 0.152 – 0.163 | 0.128 – 0.186 | 92.7 | 36% / 71% | 7,624 | 656.8 | 520.4 – 847.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Stone Sword | 0.067 | 0.067 – 0.071 | 0.056 – 0.08 | 33.7 | 16% / 88% | 14,782 | 1,273.4 | 1,023.2 – 1,650 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Stone Sword | 0.062 | 0.062 – 0.066 | 0.051 – 0.074 | 37.2 | 18% / 79% | 18,739 | 1,614.3 | 1,296 – 2,117.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Stone Sword | 0.085 | 0.085 – 0.09 | 0.07 – 0.101 | 36.5 | 24% / 77% | 11,689 | 1,007 | 808.5 – 1,321 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Stone Sword | 0.078 | 0.077 – 0.082 | 0.065 – 0.093 | 38.9 | 22% / 86% | 23,591 | 2,032.3 | 1,631.3 – 2,642.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Stone Sword | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 4.8 | 17% / 84% | 18,822 | 1,621.5 | 1,308.1 – 2,117 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Stone Sword | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 17.2 | 13% / 81% | 20,326 | 1,751 | 1,416.7 – 2,298.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Stone Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 9.4 | 7% / 91% | 28,866 | 2,486.8 | 2,008.3 – 3,192.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Stone Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 3.8 | 6% / 92% | 41,835 | 3,604 | 2,906.7 – 4,635.1 |  | 249.4 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Stone Sword | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 10.2 | 11% / 89% | 63,697 | 5,487.4 | 4,432.8 – 7,103.6 |  | 402.73 | Slime Forest |
| Bee | 23 | Slash | Stone Sword | 0.031 | 0.031 – 0.032 | 0.025 – 0.036 | 6.7 | 1% / 9% | 98,382 | 8,475.4 | 6,840.2 – 10,928.6 |  | 621.62 | Stinging Nest |
| Undead Farmer | 23 | Slash | Stone Sword | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 6.7 | 1% / 86% | 35,488 | 3,057.2 | 2,467.4 – 3,985 |  | 175.28 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Stone Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 4.8 | 6% / 87% | 62,476 | 5,382.2 | 4,341.9 – 7,017.6 |  | 390.35 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.5 | 4% / 93% | 59,146 | 5,095.3 | 4,106.4 – 6,548.2 |  | 370.68 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Stone Sword | 0.019 | 0.019 – 0.02 | 0.016 – 0.023 | 3.1 | 8% / 91% | 109,786 | 9,457.9 | 7,626.8 – 12,205.7 |  | 705.1 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 1.2 | 3% / 93% | 64,494 | 5,556.1 | 4,478.4 – 7,139.1 |  | 414.22 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Stone Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 1.5 | 3% / 93% | 79,778 | 6,872.7 | 5,540.1 – 8,831.2 |  | 508.18 | Slime Forest |
| Bug Swarm | 32 | Slash | Stone Sword | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 4.8 | 8% / 91% | 74,130 | 6,386.2 | 5,151.9 – 8,222.4 |  | 463.77 | Green Mangroves |
| Giant Hornet | 33 | Slash | Stone Sword | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 1.9 | 7% / 91% | 127,566 | 10,989.6 | 8,859.6 – 14,138.2 |  | 835.9 | Stinging Nest |
| Carrion Crow | 36 | Slash | Stone Sword | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 2 | 7% / 92% | 87,559 | 7,543.1 | 6,081.1 – 9,704.1 |  | 571.91 | Toxic Bog |
| Creeper Vines | 36 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 1.1 | 3% / 93% | 79,392 | 6,839.4 | 5,512.8 – 8,756.8 |  | 520.15 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.9 | 4% / 89% | 69,257 | 5,966.3 | 4,808.8 – 7,715.1 |  | 448.56 | Murkwoods |
| Treant | 36 | Slash | Stone Sword | 0 | 0 – 0.017 | 0 – 0.022 | — | 1% / 92% |  |  | 3,360.9 – 5,353.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Stone Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.6 | 3% / 9% | 133,244 | 11,478.7 | 9,251.2 – 14,847.1 |  | 861.91 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 1.1 | 5% / 9% | 87,991 | 7,580.3 | 6,109.9 – 9,800.7 |  | 566.3 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Stone Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 1 | 6% / 9% | 99,177 | 8,543.9 | 6,886.4 – 11,047.4 |  | 596.41 | Silted Oasis |
| Will O Wisp | 41 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.3 | 2% / 94% | 86,767 | 7,474.8 | 6,023.6 – 9,547.1 |  | 568.09 | Misty Thicket |
| Siltspinner | 42 | Slash | Stone Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 1.1 | 7% / 92% | 126,032 | 10,857.4 | 8,751.4 – 13,970.2 |  | 721.36 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.5 | 3% / 91% | 120,150 | 10,350.7 | 8,341.7 – 13,390.3 |  | 741.6 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0.3 | 2% / 94% | 84,183 | 7,252.2 | 5,844.5 – 9,261.5 |  | 549.01 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Stone Sword | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 1.4 | 7% / 92% | 88,511 | 7,625 | 6,146.4 – 9,810.6 |  | 577.69 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.5 | 3% / 9% | 80,025 | 6,894 | 5,556 – 8,918.4 |  | 524.78 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Stone Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 1.1 | 6% / 92% | 96,308 | 8,296.8 | 6,687.4 – 10,675.4 |  | 620.65 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Stone Sword | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0.2 | 2% / 94% | 161,582 | 13,920 | 11,217.7 – 17,744.9 |  | 987.62 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Stone Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.3 | 5% / 93% | 114,631 | 9,875.2 | 7,958.3 – 12,701.9 |  | 686.49 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Stone Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.4 | 4% / 93% | 127,993 | 11,026.3 | 8,886.1 – 14,189.2 |  | 766.51 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.6 | 3% / 91% | 112,836 | 9,720.6 | 7,834.1 – 12,574 |  | 692.41 | Green Mangroves |
| Sea Griffin | 45 | Slash | Stone Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.7 | 5% / 92% | 139,043 | 11,978.3 | 9,654 – 15,413.4 |  | 773.18 | Sea Cliffside |
| Spitterfish | 45 | Slash | Stone Sword | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 1.2 | 6% / 92% | 147,990 | 12,749 | 10,275.2 – 16,403.9 |  | 862 | Crescent Lake |
| Toxic Moth | 45 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.2 | 2% / 94% | 91,611 | 7,892.1 | 6,359.9 – 10,056.7 |  | 589.6 | Toxic Bog |
| Oak Treant | 46 | Slash | Stone Sword | 0 | 0 – 0.008 | 0 – 0.01 | — | 6% / 91% |  |  | 4,706.4 – 7,503 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Stone Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.8 | 6% / 93% | 88,969 | 7,664.5 | 6,177.4 – 9,862.4 |  | 580.68 | Murkwoods |
| Silt Scuttler | 47 | Slash | Stone Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.4 | 4% / 91% | 114,476 | 9,861.9 | 7,947.8 – 12,716.7 |  | 639.42 | Silted Oasis |
| Sailfish | 48 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.4 | 3% / 91% | 147,210 | 12,681.9 | 10,220 – 16,350.4 |  | 853.73 | Crescent Lake |
| Plaguewing | 50 | Slash | Stone Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.6 | 5% / 93% | 139,298 | 12,000.2 | 9,671.3 – 15,432.7 |  | 820.18 | Toxic Bog |
| Spirit Stag | 50 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 2% / 91% | 105,136 | 9,057.2 | 7,298.9 – 11,655.5 |  | 653.85 | Misty Thicket |
| Wolf | 50 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.3 | 3% / 91% | 109,243 | 9,411 | 7,584.3 – 12,112.3 |  | 694.86 | Towering Divide |
| Nightfang Fish | 51 | Slash | Stone Sword | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.3 | 2% / 91% | 167,076 | 14,393.3 | 11,599 – 18,522.3 |  | 892.39 | Crescent Lake |
| Wyvern | 51 | Slash | Stone Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 3% / 92% | 119,965 | 10,334.8 | 8,328.5 – 13,299.6 |  | 722.92 | Dragon's Pass |
| Harpy | 52 | Slash | Stone Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.6 | 5% / 93% | 147,956 | 12,746.1 | 10,272.5 – 16,401.8 |  | 880.49 | Towering Divide |
| Silt Mosquito | 52 | Slash | Stone Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.6 | 3% / 93% | 192,680 | 16,599 | 13,377.7 – 21,359.8 |  | 1,006.42 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Stone Sword | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.2 | 2% / 92% | 121,472 | 10,464.6 | 8,433.1 – 13,466.8 |  | 749.76 | Murkwoods |
| Sea Pelican | 53 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 1% / 91% | 157,226 | 13,544.7 | 10,914.9 – 17,430.9 |  | 780.53 | Sea Cliffside |
| Culfish | 54 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 94% | 162,908 | 14,034.2 | 11,309.4 – 17,859.2 |  | 875.99 | Crescent Lake |
| Gas Ball | 54 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.3 | 1% / 94% | 191,187 | 16,470.4 | 13,273.1 – 20,940.5 |  | 985.38 | Blackstone Basin |
| Willow Treant | 54 | Slash | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 2% / 94% |  |  | 6,759.9 – 10,779.6 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 2% / 92% | 155,066 | 13,358.7 | 10,765.3 – 17,191.1 |  | 862.28 | Towering Divide |
| Green Dragon | 55 | Slash | Stone Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 3% / 93% | 177,942 | 15,329.3 | 12,353.4 – 19,665 |  | 885.31 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 94% | 111,717 | 9,624.2 | 7,755.6 – 12,240.9 |  | 678.74 | Murkwoods |
| SeaGullwing | 56 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.4 | 3% / 93% | 187,399 | 16,144.1 | 13,010.4 – 20,745.2 |  | 924.25 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 3% / 92% | 152,786 | 13,162.2 | 10,606.9 – 16,938.1 |  | 789.21 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Stone Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.3 | 3% / 93% | 167,508 | 14,430.5 | 11,629.2 – 18,523.6 |  | 826.14 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Stone Sword | 0 | 0 – 0.005 | 0 – 0.006 | — | 4% / 92% |  |  | 12,337.2 – 19,672.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 1% / 94% | 172,527 | 14,862.9 | 11,977 – 18,898.2 |  | 804.66 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Stone Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 3% / 92% | 127,161 | 10,954.7 | 8,828 – 14,097.4 |  | 713.44 | Desert Plains |
| Stone Elemental | 60 | Slash | Stone Sword | 0 | 0 – 0.007 | 0 – 0.01 | — | 5% / 93% |  |  | 9,020.9 – 14,383.1 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 3% / 92% |  |  | 10,644.2 – 16,972.9 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Stone Sword | 0 | 0 – 0.002 | 0 – 0.002 | — | 2% / 94% |  |  | 12,630.5 – 20,142.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Stone Sword | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.2 | 2% / 92% | 190,415 | 16,403.9 | 13,219 – 21,110.2 |  | 880.63 | Mausoleum |
| Phantasm Orb | 62 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 1% / 94% | 193,701 | 16,687 | 13,447 – 21,203.5 |  | 897.71 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Stone Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.3 | 4% / 93% | 167,202 | 14,404.1 | 11,607.8 – 18,463.8 |  | 774.9 | Mausoleum |
| Sea Pegasus | 62 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 1% / 94% | 177,732 | 15,311.2 | 12,338.4 – 19,453.7 |  | 813.4 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 93% | 155,831 | 13,424.6 | 10,818 – 17,276.4 |  | 817.58 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 92% | 217,783 | 18,761.6 | 15,118.9 – 24,144.6 |  | 998.78 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0.1 | 1% / 94% | 198,795 | 17,125.8 | 13,800.5 – 21,752.8 |  | 906.01 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 92% | 196,162 | 16,899 | 13,618 – 21,747.4 |  | 959.08 | Towering Divide |
| Blue Dragon | 65 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 2% / 93% | 214,198 | 18,452.8 | 14,870.2 – 23,585.3 |  | 948.41 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 3% / 93% | 221,299 | 19,064.5 | 15,363.4 – 24,367.5 |  | 958.26 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Stone Sword | 0 | 0 – 0.005 | 0 – 0.007 | — | 4% / 94% |  |  | 13,897.3 – 22,160.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Stone Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 3% / 94% | 208,456 | 17,958 | 14,471.7 – 22,942.7 |  | 940.22 | Desert Plains |
| Young Black Dragon | 66 | Slash | Stone Sword | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 3% / 93% | 221,366 | 19,070.2 | 15,367.9 – 24,414 |  | 908.9 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 93% | 198,285 | 17,081.9 | 13,765.2 – 21,983 |  | 833.38 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 1% / 94% | 170,577 | 14,694.9 | 11,841.6 – 18,651.4 |  | 802.34 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 93% | 239,060 | 20,594.5 | 16,595.8 – 26,503.5 |  | 1,031.01 | Desert Plains |
| Sea Drake | 70 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1% / 92% | 220,126 | 18,963.4 | 15,281.3 – 24,404.6 |  | 949.36 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.006 | — | 3% / 93% |  |  | 12,792.6 – 20,399.6 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 93% | 202,947 | 17,483.5 | 14,089 – 22,499.7 |  | 902.28 | Glowing Depths |
| Glowsquid | 72 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 184,619 | 15,904.6 | 12,816.4 – 20,182.3 |  | 862.88 | Glowing Depths |
| Glowing Eel | 73 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 2% / 93% | 214,913 | 18,514.3 | 14,919.7 – 23,826.2 |  | 943.86 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 185,858 | 16,011.3 | 12,902.4 – 20,314.7 |  | 865 | Glowing Depths |
| Sand Drake | 73 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 93% | 272,320 | 23,459.9 | 18,904.8 – 30,184.3 |  | 1,072.39 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 188,910 | 16,274.2 | 13,114.2 – 20,645.7 |  | 870 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 3% / 93% |  |  | 11,307.4 – 18,032.5 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 222,958 | 19,207.4 | 15,477.9 – 24,351.3 |  | 917.2 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 190,994 | 16,453.7 | 13,258.8 – 20,844.7 |  | 874.09 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 2% / 94% | 246,572 | 21,241.7 | 17,117.4 – 27,078.5 |  | 991.3 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 2% / 94% | 253,854 | 21,869.1 | 17,623.2 – 27,869.7 |  | 1,090.45 | Windy Plains |
| Sand Sentinel | 77 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 244,819 | 21,090.7 | 16,995.5 – 26,733.5 |  | 941.22 | Sea of Sand |
| Wind Elemental | 78 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 328,069 | 28,262.5 | 22,774.7 – 35,821.6 |  | 1,135.75 | Windy Plains |
| Baby Wurm | 79 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 3% / 93% |  |  | 19,181.4 – 30,589.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 221,724 | 19,101.1 | 15,392.2 – 24,218.9 |  | 915.67 | Dreary Barrens |
| Nightwing | 79 | Slash | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 4% / 94% |  |  | 14,734.7 – 23,496.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 1% / 93% | 216,745 | 18,672.2 | 15,046.7 – 24,019.8 |  | 900.34 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 280,359 | 24,152.4 | 19,462.6 – 30,606.2 |  | 1,000.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 2% / 94% | 259,718 | 22,374.2 | 18,030 – 28,493.9 |  | 926.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 94% | 302,827 | 26,088 | 21,022.5 – 33,128.1 |  | 1,078.93 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Stone Sword | 0 | 0 – 0.006 | 0 – 0.008 | — | 4% / 94% |  |  | 18,529.3 – 29,547.4 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 274,008 | 23,605.3 | 19,021.8 – 29,910.1 |  | 967.96 | Moonscarred Crater |
| Zephyr | 81 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 1% / 94% | 315,041 | 27,140.2 | 21,870.5 – 34,558.5 |  | 1,158.07 | Windy Plains |
| Elder Vampire | 82 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 327,007 | 28,171 | 22,701.1 – 36,206.8 |  | 1,122.69 | Dreary Barrens |
| Scar Golem | 82 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 3% / 93% |  |  | 16,005 – 25,523.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 93% | 286,950 | 24,720.2 | 19,920.4 – 31,688.9 |  | 942.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Stone Sword | 0 | 0 – 0.002 | 0 – 0.002 | — | 1% / 93% |  |  | 19,377.8 – 30,903.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 296,657 | 25,556.5 | 20,594 – 32,359.6 |  | 985.77 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 276,334 | 23,805.7 | 19,183.3 – 30,174.5 |  | 969.58 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 357,212 | 30,773.1 | 24,797.8 – 38,987 |  | 1,157.17 | Windy Plains |
| Black Dragon | 85 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 94% | 294,314 | 25,354.6 | 20,431.6 – 32,263.9 |  | 953.42 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Stone Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 354,193 | 30,513 | 24,588.4 – 38,828 |  | 1,190.36 | Windy Plains |
| Blood Imp | 86 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 279,110 | 24,044.8 | 19,376 – 30,803.3 |  | 1,082.95 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 298,602 | 25,724 | 20,729.1 – 32,584.5 |  | 959.76 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 93% | 295,371 | 25,445.7 | 20,504.9 – 32,583.7 |  | 949.38 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 314,390 | 27,084.1 | 21,825.2 – 34,704.9 |  | 1,048.07 | Bloodlands |
| Emerald Dragon | 88 | Slash | Stone Sword | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 301,451 | 25,969.4 | 20,927 – 33,030.9 |  | 958.44 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 319,656 | 27,537.8 | 22,190.7 – 35,272.5 |  | 1,021.06 | Bloodlands |
| Drowned Crewman | 89 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 337,718 | 29,093.8 | 23,444.6 – 37,341.4 |  | 1,062.26 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 2% / 94% | 322,608 | 27,792 | 22,395.7 – 35,340.2 |  | 1,028.89 | Bloodlands |
| Blood Summoner | 90 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 326,459 | 28,123.8 | 22,662.9 – 35,615.9 |  | 1,034.76 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Stone Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 2% / 94% | 312,248 | 26,899.5 | 21,676.6 – 34,244.1 |  | 964.42 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 291,292 | 25,094.2 | 20,221.6 – 31,869 |  | 927.58 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 328,014 | 28,257.8 | 22,770.9 – 35,799.6 |  | 1,005.55 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Stone Sword | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 1% / 93% | 350,148 | 30,164.6 | 24,307.5 – 38,695.5 |  | 1,070.21 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 94% | 285,845 | 24,625 | 19,843.5 – 31,180.3 |  | 978.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 353,052 | 30,414.8 | 24,509.2 – 38,980.4 |  | 1,072.69 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 94% | 416,645 | 35,893.2 | 28,924 – 45,624.5 |  | 1,188.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 2% / 94% |  |  | 17,909.6 – 28,562.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Stone Sword | 0 | 0 – 0.002 | 0 – 0.002 | — | 1% / 93% |  |  | 19,701.3 – 31,419.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 279,749 | 24,099.8 | 19,420.3 – 30,633.6 |  | 919.23 | Storm Valley |
| Storm Elemental | 92 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 246,894 | 21,269.4 | 17,139.5 – 26,932.4 |  | 944.02 | Storm Valley |
| Storm Fang | 92 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 341,876 | 29,452 | 23,733.2 – 37,674.2 |  | 1,137.86 | Storm Valley |
| Storm Lynx | 92 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1% / 94% | 316,888 | 27,299.3 | 21,998.7 – 34,704.1 |  | 1,056.4 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 2% / 94% | 372,255 | 32,069.1 | 25,842.4 – 40,761.1 |  | 1,057.25 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 303,322 | 26,130.6 | 21,056.9 – 33,406.5 |  | 860.28 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 305,083 | 26,282.3 | 21,179 – 33,636 |  | 1,042.24 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.005 | — | 3% / 94% |  |  | 18,911.7 – 30,159.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Stone Sword | 0 | 0 – 0.001 | 0 – 0.002 | — | 1% / 94% |  |  | 18,996.3 – 30,295.2 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 373,716 | 32,194.9 | 25,943.5 – 40,765.3 |  | 1,061.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Stone Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1% / 93% | 275,291 | 23,715.8 | 19,110.8 – 30,324.6 |  | 911.84 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Stone Sword | 0 | 0 – 0.003 | 0 – 0.004 | — | 3% / 93% |  |  | 18,864.3 – 30,083.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Stone Sword | 0 | 0 – 0.004 | 0 – 0.006 | — | 3% / 94% |  |  | 19,055.7 – 30,388.5 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Stone Sword | 0 | 0 – 0.001 | 0 – 0.002 | — | 1% / 94% |  |  | 15,354.1 – 24,486.7 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1% / 93% | 352,429 | 30,361.1 | 24,465.8 – 38,838.5 |  | 1,073.98 | Drowned Abyss |
| Drowned One | 95 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 356,096 | 30,677 | 24,720.3 – 38,843.3 |  | 1,085.16 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Stone Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 2% / 94% | 283,813 | 24,450 | 19,702.5 – 31,070.1 |  | 1,030.58 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | % / 94% | 309,766 | 26,685.7 | 21,504 – 33,789.5 |  | 941.17 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Stone Sword | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | % / 94% | 186,970 | 16,107.1 | 12,979.5 – 20,394.8 |  | 649.44 | Kraken's Domain (dungeon) |

### Mốc 10

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Sardine/giờ | Sardine/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Copper Dagger | 0.845 | 0.823 – 0.959 | 0.655 – 1.314 | 380.1 | 75% / 18% | 745 | 18.2 | 13.8 – 25.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Copper Dagger | 0.889 | 0.868 – 1.014 | 0.69 – 1.374 | 399.9 | 75% / 22% | 1,008 | 24.6 | 18.7 – 34.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Copper Dagger | 0.726 | 0.706 – 0.806 | 0.585 – 1.091 | 326.7 | 64% / 81% | 4,504 | 109.8 | 84.2 – 151 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Copper Dagger | 1.044 | 1.026 – 1.125 | 0.859 – 1.345 | 234.9 | 61% / 27% | 2,596 | 63.3 | 49.5 – 83.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Copper Dagger | 1.173 | 1.147 – 1.28 | 0.953 – 1.579 | 263.9 | 69% / 34% | 2,399 | 58.5 | 45.4 – 77.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Copper Dagger | 0.928 | 0.914 – 0.994 | 0.774 – 1.192 | 167 | 49% / 32% | 3,144 | 76.7 | 59.9 – 99.8 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Copper Dagger | 0.658 | 0.65 – 0.695 | 0.545 – 0.801 | 98.7 | 34% / 88% | 13,685 | 333.7 | 264.8 – 426.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Copper Dagger | 0.513 | 0.507 – 0.545 | 0.425 – 0.632 | 92.3 | 25% / 51% | 11,354 | 276.8 | 219.3 – 357.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Copper Dagger | 0.659 | 0.65 – 0.698 | 0.544 – 0.799 | 84.7 | 31% / 43% | 6,221 | 151.7 | 120.6 – 197 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Copper Dagger | 0.826 | 0.817 – 0.876 | 0.689 – 1.014 | 123.9 | 39% / 68% | 16,921 | 412.6 | 326.2 – 533.6 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Copper Dagger | 0.314 | 0.31 – 0.328 | 0.257 – 0.366 | 17.6 | 19% / 61% | 13,641 | 332.6 | 269.1 – 436.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Copper Dagger | 0.82 | 0.808 – 0.861 | 0.675 – 0.971 | 92.2 | 38% / 55% | 12,706 | 309.8 | 245.4 – 400.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Copper Dagger | 0.303 | 0.302 – 0.321 | 0.253 – 0.364 | 39 | 15% / 91% | 27,901 | 680.3 | 546 – 876.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Copper Dagger | 0.238 | 0.235 – 0.249 | 0.196 – 0.279 | 16.5 | 12% / 92% | 41,190 | 1,004.3 | 812.4 – 1,283.4 |  | 158.67 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Copper Dagger | 0.545 | 0.541 – 0.577 | 0.452 – 0.647 | 49 | 24% / 8% | 54,431 | 1,327.1 | 1,066.1 – 1,732.9 |  | 278.6 | Slime Forest |
| Bee | 23 | Stab | Copper Dagger | 0.437 | 0.432 – 0.458 | 0.36 – 0.51 | 28.1 | 18% / 79% | 85,081 | 2,074.4 | 1,669.3 – 2,713.2 |  | 427.49 | Stinging Nest |
| Undead Farmer | 23 | Stab | Copper Dagger | 0.504 | 0.5 – 0.53 | 0.417 – 0.59 | 30.2 | 22% / 7% | 28,213 | 687.9 | 553.2 – 901 |  | 66.14 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Copper Dagger | 0.282 | 0.28 – 0.296 | 0.233 – 0.334 | 25.4 | 13% / 73% | 51,495 | 1,255.5 | 1,011 – 1,642.1 |  | 239.28 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Copper Dagger | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 2.3 | 7% / 93% | 58,946 | 1,437.2 | 1,158.8 – 1,848.8 |  | 320.64 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Copper Dagger | 0.25 | 0.247 – 0.262 | 0.205 – 0.293 | 11.8 | 11% / 83% | 99,325 | 2,421.7 | 1,957 – 3,162.8 |  | 573.02 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Copper Dagger | 0.137 | 0.135 – 0.143 | 0.112 – 0.159 | 6.8 | 7% / 93% | 64,026 | 1,561 | 1,259.9 – 2,006.6 |  | 369.37 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Copper Dagger | 0.135 | 0.133 – 0.141 | 0.11 – 0.158 | 8.7 | 7% / 93% | 79,075 | 1,928 | 1,556.7 – 2,475.4 |  | 448.06 | Slime Forest |
| Bug Swarm | 32 | Stab | Copper Dagger | 0.245 | 0.243 – 0.257 | 0.202 – 0.287 | 18.4 | 11% / 84% | 67,410 | 1,643.5 | 1,330.1 – 2,142.9 |  | 367.81 | Green Mangroves |
| Giant Hornet | 33 | Stab | Copper Dagger | 0.325 | 0.32 – 0.339 | 0.265 – 0.378 | 12.7 | 14% / 85% | 117,916 | 2,875 | 2,323.6 – 3,753.9 |  | 727.63 | Stinging Nest |
| Carrion Crow | 36 | Stab | Copper Dagger | 0.292 | 0.288 – 0.304 | 0.238 – 0.34 | 10.9 | 13% / 86% | 81,317 | 1,982.6 | 1,602.2 – 2,580.5 |  | 503.6 | Toxic Bog |
| Creeper Vines | 36 | Stab | Copper Dagger | 0.108 | 0.107 – 0.113 | 0.088 – 0.126 | 6.9 | 6% / 93% | 78,823 | 1,921.8 | 1,551.2 – 2,465.2 |  | 480.01 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Copper Dagger | 0.172 | 0.17 – 0.18 | 0.14 – 0.2 | 6.2 | 8% / 8% | 61,414 | 1,497.4 | 1,208.3 – 1,958.4 |  | 361.32 | Murkwoods |
| Treant | 36 | Stab | Copper Dagger | 0 | 0 – 0.379 | 0 – 0.501 | — | 2% / 86% |  |  | 881.7 – 1,433.4 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Copper Dagger | 0.131 | 0.129 – 0.136 | 0.106 – 0.152 | 4.3 | 6% / 82% | 120,323 | 2,933.7 | 2,366.4 – 3,830 |  | 744.67 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Copper Dagger | 0.12 | 0.118 – 0.125 | 0.097 – 0.139 | 4.7 | 6% / 82% | 79,583 | 1,940.3 | 1,565.3 – 2,533.2 |  | 491.49 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Copper Dagger | 0.166 | 0.163 – 0.173 | 0.135 – 0.193 | 5 | 8% / 81% | 89,321 | 2,177.8 | 1,757 – 2,849.2 |  | 524.64 | Silted Oasis |
| Will O Wisp | 41 | Stab | Copper Dagger | 0.059 | 0.061 – 0.066 | 0.051 – 0.085 | 1.8 | 5% / 93% | 86,548 | 2,110.2 | 1,700.3 – 2,698.3 |  | 534.92 | Misty Thicket |
| Siltspinner | 42 | Stab | Copper Dagger | 0.197 | 0.194 – 0.205 | 0.16 – 0.229 | 5.5 | 9% / 87% | 118,742 | 2,895.1 | 2,335.9 – 3,775.3 |  | 667.57 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Copper Dagger | 0.185 | 0.183 – 0.193 | 0.151 – 0.215 | 5.6 | 9% / 83% | 109,399 | 2,667.3 | 2,152.2 – 3,482.5 |  | 656.57 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Copper Dagger | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 2.6 | 4% / 93% | 83,907 | 2,045.8 | 1,649.5 – 2,615.8 |  | 519.89 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Copper Dagger | 0.199 | 0.196 – 0.207 | 0.162 – 0.231 | 6.9 | 9% / 87% | 83,240 | 2,029.5 | 1,638 – 2,645.3 |  | 515.65 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Copper Dagger | 0.127 | 0.125 – 0.132 | 0.103 – 0.147 | 3.6 | 6% / 82% | 72,760 | 1,774 | 1,430.7 – 2,315.9 |  | 446.94 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Copper Dagger | 0.178 | 0.174 – 0.185 | 0.144 – 0.206 | 5.3 | 9% / 87% | 90,931 | 2,217 | 1,788.8 – 2,891.3 |  | 561.92 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Copper Dagger | 0.055 | 0.054 – 0.057 | 0.044 – 0.064 | 1.5 | 3% / 94% | 161,240 | 3,931.3 | 3,169 – 5,016.4 |  | 960.07 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Copper Dagger | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 0.8 | 6% / 89% | 110,341 | 2,690.3 | 2,168.3 – 3,479.3 |  | 645.79 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Copper Dagger | 0.173 | 0.169 – 0.179 | 0.14 – 0.2 | 2.9 | 9% / 89% | 122,459 | 2,985.7 | 2,407.6 – 3,875.8 |  | 716.71 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Copper Dagger | 0.203 | 0.2 – 0.211 | 0.165 – 0.235 | 6.5 | 1% / 83% | 102,766 | 2,505.6 | 2,022.1 – 3,271.5 |  | 613.88 | Green Mangroves |
| Sea Griffin | 45 | Stab | Copper Dagger | 0.219 | 0.216 – 0.228 | 0.178 – 0.254 | 5.5 | 11% / 88% | 131,943 | 3,217 | 2,595.6 – 4,195.1 |  | 722.36 | Sea Cliffside |
| Spitterfish | 45 | Stab | Copper Dagger | 0.134 | 0.138 – 0.149 | 0.115 – 0.194 | 4.8 | 8% / 88% | 140,227 | 3,418.9 | 2,754.6 – 4,455.3 |  | 800.92 | Crescent Lake |
| Toxic Moth | 45 | Stab | Copper Dagger | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1.5 | 3% / 94% | 91,419 | 2,228.9 | 1,796.7 – 2,842.9 |  | 564.59 | Toxic Bog |
| Oak Treant | 46 | Stab | Copper Dagger | 0 | 0 – 0.125 | 0 – 0.165 | — | 8% / 84% |  |  | 1,224.5 – 2,033.1 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Copper Dagger | 0.196 | 0.192 – 0.203 | 0.159 – 0.227 | 4.6 | 1% / 88% | 84,469 | 2,059.5 | 1,661.4 – 2,685 |  | 523.27 | Murkwoods |
| Silt Scuttler | 47 | Stab | Copper Dagger | 0.082 | 0.081 – 0.086 | 0.067 – 0.095 | 1.9 | 5% / 84% | 105,586 | 2,574.3 | 2,075.4 – 3,361.3 |  | 580.45 | Silted Oasis |
| Sailfish | 48 | Stab | Copper Dagger | 0.132 | 0.136 – 0.146 | 0.113 – 0.187 | 4.2 | 9% / 84% | 135,349 | 3,300 | 2,658.8 – 4,308.3 |  | 770.04 | Crescent Lake |
| Plaguewing | 50 | Stab | Copper Dagger | 0.119 | 0.116 – 0.123 | 0.096 – 0.138 | 2.5 | 6% / 9% | 133,928 | 3,265.4 | 2,632.9 – 4,216.1 |  | 772.32 | Toxic Bog |
| Spirit Stag | 50 | Stab | Copper Dagger | 0.072 | 0.074 – 0.08 | 0.062 – 0.1 | 1.8 | 5% / 85% | 97,615 | 2,380 | 1,917.8 – 3,106.8 |  | 589.33 | Misty Thicket |
| Wolf | 50 | Stab | Copper Dagger | 0.16 | 0.157 – 0.166 | 0.13 – 0.185 | 4 | 9% / 84% | 100,829 | 2,458.4 | 1,982.8 – 3,207.5 |  | 618.58 | Towering Divide |
| Nightfang Fish | 51 | Stab | Copper Dagger | 0.068 | 0.069 – 0.075 | 0.058 – 0.093 | 1.8 | 5% / 85% | 155,613 | 3,794.1 | 3,057.3 – 4,936.2 |  | 820.4 | Crescent Lake |
| Wyvern | 51 | Stab | Copper Dagger | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 0.8 | 3% / 86% | 112,243 | 2,736.7 | 2,205.7 – 3,558.5 |  | 660.44 | Dragon's Pass |
| Harpy | 52 | Stab | Copper Dagger | 0.167 | 0.164 – 0.174 | 0.136 – 0.194 | 3.3 | 9% / 89% | 141,510 | 3,450.2 | 2,782.4 – 4,470.7 |  | 823.7 | Towering Divide |
| Silt Mosquito | 52 | Stab | Copper Dagger | 0.083 | 0.082 – 0.087 | 0.068 – 0.097 | 2.7 | 4% / 89% | 184,611 | 4,501.1 | 3,629.3 – 5,828.4 |  | 952.88 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Copper Dagger | 0.081 | 0.08 – 0.084 | 0.066 – 0.094 | 1.6 | 5% / 86% | 113,665 | 2,771.3 | 2,234 – 3,605.6 |  | 682.17 | Murkwoods |
| Sea Pelican | 53 | Stab | Copper Dagger | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 1% / 86% | 147,055 | 3,585.4 | 2,889.4 – 4,660.8 |  | 722.95 | Sea Cliffside |
| Culfish | 54 | Stab | Copper Dagger | 0.037 | 0.038 – 0.041 | 0.032 – 0.05 | 0.9 | 3% / 94% | 162,665 | 3,966 | 3,195.9 – 5,050.8 |  | 863.03 | Crescent Lake |
| Gas Ball | 54 | Stab | Copper Dagger | 0.037 | 0.037 – 0.039 | 0.03 – 0.043 | 1.7 | 2% / 94% | 190,796 | 4,651.9 | 3,750.1 – 5,919 |  | 972.35 | Blackstone Basin |
| Willow Treant | 54 | Stab | Copper Dagger | 0 | 0 – 0.061 | 0 – 0.08 | — | 5% / 94% |  |  | 1,910.2 – 3,044.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Copper Dagger | 0.13 | 0.127 – 0.134 | 0.105 – 0.15 | 2.5 | 7% / 86% | 144,770 | 3,529.7 | 2,846 – 4,595.1 |  | 792.58 | Towering Divide |
| Green Dragon | 55 | Stab | Copper Dagger | 0.108 | 0.106 – 0.112 | 0.088 – 0.125 | 1.3 | 7% / 9% | 172,396 | 4,203.3 | 3,388.1 – 5,433.3 |  | 849.33 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Copper Dagger | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.7 | 3% / 94% | 111,586 | 2,720.6 | 2,192.7 – 3,462.7 |  | 661.11 | Murkwoods |
| SeaGullwing | 56 | Stab | Copper Dagger | 0.103 | 0.101 – 0.106 | 0.084 – 0.119 | 1.9 | 6% / 9% | 180,294 | 4,395.8 | 3,543.9 – 5,679 |  | 880.78 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Copper Dagger | 0.043 | 0.044 – 0.048 | 0.037 – 0.06 | 1 | 3% / 87% | 143,904 | 3,508.6 | 2,827.3 – 4,562.5 |  | 734.93 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Copper Dagger | 0.114 | 0.111 – 0.118 | 0.092 – 0.132 | 1.8 | 7% / 9% | 162,023 | 3,950.4 | 3,184.6 – 5,104.1 |  | 791.53 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Copper Dagger | 0 | 0 – 0.062 | 0 – 0.081 | — | 5% / 88% |  |  | 3,314.1 – 5,382.1 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Copper Dagger | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.4 | 3% / 94% | 172,371 | 4,202.7 | 3,386.9 – 5,347.1 |  | 797.69 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Copper Dagger | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.6 | 3% / 88% | 120,682 | 2,942.4 | 2,371.4 – 3,825.7 |  | 666.19 | Desert Plains |
| Stone Elemental | 60 | Stab | Copper Dagger | 0 | 0 – 0.152 | 0 – 0.2 | — | 11% / 9% |  |  | 2,472.6 – 3,941.3 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Copper Dagger | 0 | 0 – 0.128 | 0 – 0.168 | — | 1% / 87% |  |  | 2,838.7 – 4,641.8 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Copper Dagger | 0 | 0 – 0.037 | 0 – 0.049 | — | 3% / 94% |  |  | 3,571.5 – 5,693.9 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Copper Dagger | 0.037 | 0.038 – 0.041 | 0.032 – 0.046 | 0.6 | 3% / 88% | 180,831 | 4,408.9 | 3,553 – 5,731.9 |  | 830 | Mausoleum |
| Phantasm Orb | 62 | Stab | Copper Dagger | 0.025 | 0.025 – 0.027 | 0.021 – 0.031 | 0.4 | 2% / 94% | 193,538 | 4,718.8 | 3,802.6 – 5,999.4 |  | 890.14 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Copper Dagger | 0.072 | 0.072 – 0.079 | 0.062 – 0.091 | 1.1 | 5% / 9% | 162,043 | 3,950.9 | 3,184 – 5,108.2 |  | 745.29 | Mausoleum |
| Sea Pegasus | 62 | Stab | Copper Dagger | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.4 | 2% / 94% | 177,574 | 4,329.5 | 3,489.2 – 5,504.1 |  | 806.76 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Copper Dagger | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 0.2 | 3% / 89% | 149,972 | 3,656.5 | 2,946.7 – 4,731.4 |  | 777.38 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Copper Dagger | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 0.5 | 3% / 88% | 208,298 | 5,078.6 | 4,093 – 6,602.7 |  | 948.28 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Copper Dagger | 0.025 | 0.025 – 0.027 | 0.022 – 0.031 | 0.3 | 2% / 94% | 198,633 | 4,843 | 3,902.7 – 6,154.8 |  | 898.77 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Copper Dagger | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 1.3 | 6% / 87% | 185,824 | 4,530.7 | 3,652 – 5,893.4 |  | 900.2 | Towering Divide |
| Blue Dragon | 65 | Stab | Copper Dagger | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 0.8 | 5% / 91% | 209,110 | 5,098.4 | 4,109.2 – 6,560.5 |  | 919.85 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Copper Dagger | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.8 | 4% / 91% | 215,790 | 5,261.3 | 4,240.4 – 6,770.1 |  | 928.73 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Copper Dagger | 0 | 0 – 0.099 | 0 – 0.13 | — | 8% / 91% |  |  | 3,841.9 – 6,122.1 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Copper Dagger | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.7 | 4% / 91% | 203,462 | 4,960.7 | 3,998.1 – 6,383.4 |  | 911.34 | Desert Plains |
| Young Black Dragon | 66 | Stab | Copper Dagger | 0.083 | 0.081 – 0.086 | 0.067 – 0.096 | 1 | 6% / 91% | 215,384 | 5,251.4 | 4,232.7 – 6,772 |  | 879.8 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Copper Dagger | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 0.6 | 4% / 89% | 189,890 | 4,629.8 | 3,731.4 – 6,015.1 |  | 793.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Copper Dagger | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.2 | 2% / 94% | 170,466 | 4,156.2 | 3,349.4 – 5,277.8 |  | 795.41 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Copper Dagger | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 0.5 | 4% / 89% | 229,392 | 5,592.9 | 4,507.5 – 7,255.7 |  | 983.39 | Desert Plains |
| Sea Drake | 70 | Stab | Copper Dagger | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 3% / 88% | 210,225 | 5,125.6 | 4,130.6 – 6,662.4 |  | 901.23 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Copper Dagger | 0 | 0 – 0.038 | 0 – 0.049 | — | 4% / 89% |  |  | 3,479.6 – 5,595.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Copper Dagger | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 0.3 | 2% / 89% | 194,377 | 4,739.2 | 3,819.2 – 6,159.2 |  | 858.47 | Glowing Depths |
| Glowsquid | 72 | Stab | Copper Dagger | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.2 | 2% / 94% | 184,510 | 4,498.6 | 3,625.3 – 5,711.2 |  | 855.63 | Glowing Depths |
| Glowing Eel | 73 | Stab | Copper Dagger | 0.028 | 0.027 – 0.029 | 0.023 – 0.033 | 0.3 | 2% / 89% | 205,786 | 5,017.4 | 4,043.4 – 6,516.5 |  | 898.04 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Copper Dagger | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.2 | 2% / 94% | 185,756 | 4,529 | 3,649.7 – 5,748.8 |  | 857.86 | Glowing Depths |
| Sand Drake | 73 | Stab | Copper Dagger | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.2 | 2% / 9% | 262,677 | 6,404.5 | 5,161.1 – 8,287.1 |  | 1,029.74 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Copper Dagger | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.1 | 2% / 94% | 188,816 | 4,603.6 | 3,709.8 – 5,842.7 |  | 863.11 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Copper Dagger | 0 | 0 – 0.021 | 0 – 0.027 | — | 3% / 9% |  |  | 3,100.9 – 4,955.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Copper Dagger | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 1% / 94% | 222,859 | 5,433.6 | 4,378.7 – 6,891.4 |  | 912.06 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Copper Dagger | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0 | 1% / 94% | 190,935 | 4,655.3 | 3,751.4 – 5,899.4 |  | 867.46 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Copper Dagger | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.3 | 4% / 92% | 242,041 | 5,901.3 | 4,755.8 – 7,594.2 |  | 968.4 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Copper Dagger | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 0.6 | 4% / 92% | 248,869 | 6,067.8 | 4,890.3 – 7,808.1 |  | 1,062.71 | Windy Plains |
| Sand Sentinel | 77 | Stab | Copper Dagger | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 1% / 94% | 244,716 | 5,966.6 | 4,808.1 – 7,565.6 |  | 936.86 | Sea of Sand |
| Wind Elemental | 78 | Stab | Copper Dagger | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 1% / 94% | 327,944 | 7,995.8 | 6,443.3 – 10,137.8 |  | 1,131.76 | Windy Plains |
| Baby Wurm | 79 | Stab | Copper Dagger | 0 | 0 – 0.02 | 0 – 0.026 | — | 3% / 9% |  |  | 5,250.9 – 8,413.6 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Copper Dagger | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.1 | 1% / 94% | 221,622 | 5,403.5 | 4,354.3 – 6,853.8 |  | 910.46 | Dreary Barrens |
| Nightwing | 79 | Stab | Copper Dagger | 0 | 0 – 0.059 | 0 – 0.077 | — | 6% / 92% |  |  | 4,085.6 – 6,513.4 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Copper Dagger | 0.026 | 0.026 – 0.028 | 0.021 – 0.031 | 0.3 | 2% / 9% | 209,127 | 5,098.9 | 4,109 – 6,597.2 |  | 864.07 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Copper Dagger | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.1 | 1% / 94% | 280,261 | 6,833.2 | 5,506.4 – 8,661.9 |  | 996.83 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Copper Dagger | 0.026 | 0.025 – 0.026 | 0.021 – 0.03 | 0.1 | 3% / 92% | 255,245 | 6,223.3 | 5,015 – 8,008.7 |  | 907.86 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Copper Dagger | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.1 | 1% / 93% | 299,571 | 7,304 | 5,885.8 – 9,375.6 |  | 1,063.71 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Copper Dagger | 0 | 0 – 0.071 | 0 – 0.093 | — | 7% / 92% |  |  | 5,136 – 8,187.4 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Copper Dagger | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 1% / 94% | 273,913 | 6,678.4 | 5,381.7 – 8,464.8 |  | 964.42 | Moonscarred Crater |
| Zephyr | 81 | Stab | Copper Dagger | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.2 | 3% / 92% | 309,955 | 7,557.2 | 6,090 – 9,725.3 |  | 1,135.15 | Windy Plains |
| Elder Vampire | 82 | Stab | Copper Dagger | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 2% / 9% | 316,093 | 7,706.8 | 6,210.6 – 9,972.6 |  | 1,081.9 | Dreary Barrens |
| Scar Golem | 82 | Stab | Copper Dagger | 0 | 0 – 0.022 | 0 – 0.028 | — | 3% / 9% |  |  | 4,388.8 – 7,013.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Copper Dagger | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 2% / 9% | 278,159 | 6,781.9 | 5,465.2 – 8,776.4 |  | 911.53 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Copper Dagger | 0 | 0 – 0.032 | 0 – 0.042 | — | 5% / 91% |  |  | 5,343 – 8,520.6 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Copper Dagger | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 296,580 | 7,231.1 | 5,827 – 9,158 |  | 982.76 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Copper Dagger | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 1% / 94% | 276,217 | 6,734.6 | 5,427 – 8,539.3 |  | 966.02 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Copper Dagger | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0 | 1% / 94% | 357,097 | 8,706.6 | 7,016 – 11,033.8 |  | 1,153.78 | Windy Plains |
| Black Dragon | 85 | Stab | Copper Dagger | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.2 | 3% / 93% | 289,927 | 7,068.9 | 5,696.5 – 9,096.9 |  | 936.75 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Copper Dagger | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.1 | 2% / 92% | 348,662 | 8,500.9 | 6,850.4 – 10,940 |  | 1,168.39 | Windy Plains |
| Blood Imp | 86 | Stab | Copper Dagger | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.1 | 2% / 91% | 271,515 | 6,620 | 5,334.6 – 8,550.8 |  | 1,048.92 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Copper Dagger | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 298,509 | 7,278.1 | 5,864.9 – 9,221.8 |  | 957.01 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Copper Dagger | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 1% / 91% | 286,970 | 6,996.8 | 5,638.2 – 9,045.3 |  | 920.02 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Copper Dagger | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.1 | 3% / 91% | 305,569 | 7,450.2 | 6,003.8 – 9,633.4 |  | 1,015.79 | Bloodlands |
| Emerald Dragon | 88 | Stab | Copper Dagger | 0.028 | 0.027 – 0.028 | 0.022 – 0.032 | 0.1 | 3% / 93% | 297,229 | 7,246.9 | 5,839.9 – 9,326.1 |  | 942.67 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Copper Dagger | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.1 | 3% / 91% | 310,928 | 7,580.9 | 6,109 – 9,791.1 |  | 990.68 | Bloodlands |
| Drowned Crewman | 89 | Stab | Copper Dagger | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.2 | 3% / 9% | 327,176 | 7,977.1 | 6,428.3 – 10,322.4 |  | 1,026.61 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Copper Dagger | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.1 | 2% / 93% | 318,028 | 7,754 | 6,248.5 – 9,978.8 |  | 1,011.74 | Bloodlands |
| Blood Summoner | 90 | Stab | Copper Dagger | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0 | 1% / 94% | 326,366 | 7,957.3 | 6,412.2 – 10,079.8 |  | 1,031.91 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Copper Dagger | 0.032 | 0.031 – 0.033 | 0.026 – 0.036 | 0.2 | 4% / 92% | 306,900 | 7,482.7 | 6,030 – 9,629.5 |  | 945.73 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Copper Dagger | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0 | 3% / 93% | 288,071 | 7,023.6 | 5,659.9 – 9,019.4 |  | 915.03 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Copper Dagger | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0 | 1% / 94% | 327,908 | 7,994.9 | 6,442.6 – 10,131.7 |  | 1,002.96 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Copper Dagger | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.1 | 3% / 9% | 339,570 | 8,279.2 | 6,671.8 – 10,713.5 |  | 1,035.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Copper Dagger | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0 | 2% / 94% | 285,778 | 6,967.7 | 5,614.8 – 8,822.6 |  | 974.94 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Copper Dagger | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 1% / 91% | 343,174 | 8,367.1 | 6,742.5 – 10,821 |  | 1,040.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Copper Dagger | 0.019 | 0.018 – 0.02 | 0.015 – 0.022 | 0.1 | 2% / 93% | 411,038 | 10,021.7 | 8,076 – 12,897.1 |  | 1,170.1 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Copper Dagger | 0 | 0 – 0.014 | 0 – 0.018 | — | 2% / 92% |  |  | 4,958.5 – 7,907.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Copper Dagger | 0 | 0 – 0.009 | 0 – 0.011 | — | 1% / 91% |  |  | 5,431.9 – 8,662.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Copper Dagger | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 0.1 | 3% / 93% | 276,180 | 6,733.7 | 5,426.2 – 8,665.8 |  | 905.04 | Storm Valley |
| Storm Elemental | 92 | Stab | Copper Dagger | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 246,826 | 6,018 | 4,849.5 – 7,622.2 |  | 939.84 | Storm Valley |
| Storm Fang | 92 | Stab | Copper Dagger | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 1% / 91% | 333,529 | 8,131.9 | 6,553 – 10,465.2 |  | 1,106.96 | Storm Valley |
| Storm Lynx | 92 | Stab | Copper Dagger | 0.025 | 0.025 – 0.026 | 0.021 – 0.03 | 0.2 | 3% / 93% | 312,760 | 7,625.6 | 6,145.1 – 9,813.4 |  | 1,039.69 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Copper Dagger | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.1 | 3% / 93% | 367,093 | 8,950.3 | 7,212.6 – 11,518.2 |  | 1,040.66 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Copper Dagger | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 1% / 91% | 295,690 | 7,209.4 | 5,809.6 – 9,277.9 |  | 837.08 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Copper Dagger | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.1 | 3% / 91% | 297,236 | 7,247.1 | 5,840 – 9,336.6 |  | 1,012.37 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Copper Dagger | 0 | 0 – 0.041 | 0 – 0.054 | — | 5% / 93% |  |  | 5,274.1 – 8,409.7 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Copper Dagger | 0 | 0 – 0.011 | 0 – 0.015 | — | 2% / 94% |  |  | 5,374.6 – 8,571 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Copper Dagger | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 1% / 94% | 373,617 | 9,109.4 | 7,340.6 – 11,536.4 |  | 1,059.15 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Copper Dagger | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0 | 1% / 91% | 268,267 | 6,540.8 | 5,270.8 – 8,418.3 |  | 886.11 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Copper Dagger | 0 | 0 – 0.018 | 0 – 0.024 | — | 3% / 91% |  |  | 5,189.4 – 8,275.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Copper Dagger | 0 | 0 – 0.032 | 0 – 0.041 | — | 4% / 93% |  |  | 5,312.4 – 8,471.2 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Copper Dagger | 0 | 0 – 0.011 | 0 – 0.014 | — | 2% / 94% |  |  | 4,344.1 – 6,927.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Copper Dagger | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.1 | 2% / 91% | 343,681 | 8,379.5 | 6,752.5 – 10,783.7 |  | 1,044.99 | Drowned Abyss |
| Drowned One | 95 | Stab | Copper Dagger | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 356,004 | 8,679.9 | 6,994.5 – 10,991.9 |  | 1,082.46 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Copper Dagger | 0.025 | 0.024 – 0.025 | 0.02 – 0.028 | 0.1 | 3% / 93% | 280,011 | 6,827.1 | 5,501.6 – 8,785.9 |  | 1,013.13 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Copper Dagger | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0 | 1% / 94% | 309,688 | 7,550.7 | 6,084.6 – 9,561.3 |  | 938.86 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Copper Dagger | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 1% / 94% | 186,934 | 4,557.7 | 3,672.7 – 5,771 |  | 647.26 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Copper 2H Sword | 0.239 | 0.232 – 0.27 | 0.189 – 0.438 | 358.6 | 79% / 2% | 871 | 21.2 | 16.1 – 29.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Copper 2H Sword | 0.247 | 0.24 – 0.28 | 0.193 – 0.474 | 370.4 | 81% / 25% | 1,201 | 29.3 | 22.2 – 40.6 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Copper 2H Sword | 0.217 | 0.211 – 0.243 | 0.175 – 0.377 | 326.2 | 72% / 7% | 3,929 | 95.8 | 73.7 – 131.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Copper 2H Sword | 0.324 | 0.318 – 0.352 | 0.265 – 0.452 | 242.7 | 67% / 3% | 2,899 | 70.7 | 55 – 93 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Copper 2H Sword | 0.369 | 0.36 – 0.405 | 0.299 – 0.522 | 276.5 | 75% / 38% | 2,687 | 65.5 | 50.9 – 86.7 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Copper 2H Sword | 0.351 | 0.346 – 0.381 | 0.29 – 0.489 | 210.4 | 7% / 36% | 3,334 | 81.3 | 64.1 – 106.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Copper 2H Sword | 0.23 | 0.228 – 0.245 | 0.191 – 0.292 | 114.8 | 41% / 83% | 12,664 | 308.8 | 243.9 – 398.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Copper 2H Sword | 0.241 | 0.238 – 0.259 | 0.201 – 0.319 | 144.7 | 44% / 56% | 11,725 | 285.9 | 226.1 – 370.8 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Copper 2H Sword | 0.341 | 0.335 – 0.362 | 0.284 – 0.419 | 146.1 | 57% / 49% | 6,485 | 158.1 | 125 – 205.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Copper 2H Sword | 0.31 | 0.306 – 0.332 | 0.259 – 0.408 | 155 | 53% / 71% | 17,107 | 417.1 | 327.9 – 541.9 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Copper 2H Sword | 0.203 | 0.201 – 0.213 | 0.168 – 0.237 | 38.2 | 42% / 65% | 14,127 | 344.4 | 276.4 – 451.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Copper 2H Sword | 0.213 | 0.21 – 0.225 | 0.176 – 0.26 | 79.8 | 34% / 59% | 13,945 | 340 | 271.1 – 443.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Copper 2H Sword | 0.108 | 0.107 – 0.115 | 0.09 – 0.132 | 46.1 | 18% / 88% | 26,871 | 655.1 | 526.2 – 848.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Copper 2H Sword | 0.1 | 0.099 – 0.105 | 0.083 – 0.117 | 23.1 | 16% / 9% | 39,956 | 974.2 | 785.9 – 1,262.5 |  | 153.92 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Copper 2H Sword | 0.195 | 0.193 – 0.206 | 0.162 – 0.235 | 58.4 | 29% / 81% | 55,040 | 1,342 | 1,078.9 – 1,744 |  | 281.71 | Slime Forest |
| Bee | 23 | Slash | Copper 2H Sword | 0.184 | 0.183 – 0.195 | 0.152 – 0.22 | 39.5 | 26% / 81% | 86,077 | 2,098.7 | 1,684.6 – 2,745.1 |  | 432.5 | Stinging Nest |
| Undead Farmer | 23 | Slash | Copper 2H Sword | 0.185 | 0.183 – 0.194 | 0.153 – 0.216 | 36.9 | 26% / 73% | 29,134 | 710.3 | 570.3 – 931.7 |  | 68.3 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Copper 2H Sword | 0.1 | 0.099 – 0.106 | 0.083 – 0.12 | 29.9 | 16% / 76% | 52,941 | 1,290.8 | 1,038.2 – 1,690.3 |  | 246 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Copper 2H Sword | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 3.4 | 9% / 91% | 58,026 | 1,414.8 | 1,140.9 – 1,819.6 |  | 315.64 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Copper 2H Sword | 0.141 | 0.14 – 0.148 | 0.116 – 0.165 | 22.3 | 2% / 84% | 99,918 | 2,436.1 | 1,966.7 – 3,176.6 |  | 576.44 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Copper 2H Sword | 0.049 | 0.049 – 0.052 | 0.04 – 0.058 | 8.2 | 8% / 92% | 63,018 | 1,536.5 | 1,240.5 – 1,973.5 |  | 363.56 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Copper 2H Sword | 0.048 | 0.047 – 0.05 | 0.039 – 0.057 | 10.2 | 8% / 92% | 77,818 | 1,897.3 | 1,532.7 – 2,432.6 |  | 440.93 | Slime Forest |
| Bug Swarm | 32 | Slash | Copper 2H Sword | 0.132 | 0.131 – 0.139 | 0.109 – 0.157 | 32.9 | 19% / 85% | 67,385 | 1,643 | 1,320.4 – 2,141.7 |  | 367.68 | Green Mangroves |
| Giant Hornet | 33 | Slash | Copper 2H Sword | 0.117 | 0.116 – 0.123 | 0.096 – 0.137 | 15.3 | 17% / 87% | 119,029 | 2,902.1 | 2,346.9 – 3,779.4 |  | 734.49 | Stinging Nest |
| Carrion Crow | 36 | Slash | Copper 2H Sword | 0.127 | 0.125 – 0.133 | 0.104 – 0.148 | 15.8 | 19% / 87% | 81,898 | 1,996.8 | 1,615 – 2,600.7 |  | 507.2 | Toxic Bog |
| Creeper Vines | 36 | Slash | Copper 2H Sword | 0.039 | 0.038 – 0.041 | 0.032 – 0.046 | 8.3 | 7% / 92% | 77,814 | 1,897.2 | 1,531.8 – 2,436.6 |  | 473.86 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Copper 2H Sword | 0.063 | 0.062 – 0.065 | 0.051 – 0.073 | 7.5 | 1% / 81% | 62,642 | 1,527.3 | 1,232.9 – 1,996.9 |  | 368.55 | Murkwoods |
| Treant | 36 | Slash | Copper 2H Sword | 0 | 0 – 0.138 | 0 – 0.182 | — | 24% / 87% |  |  | 889.5 – 1,423.4 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Copper 2H Sword | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 5.2 | 8% / 83% | 122,394 | 2,984.2 | 2,407.6 – 3,896.1 |  | 757.49 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Copper 2H Sword | 0.069 | 0.068 – 0.072 | 0.057 – 0.081 | 9 | 11% / 83% | 80,643 | 1,966.2 | 1,587.7 – 2,569.7 |  | 498.04 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Copper 2H Sword | 0.092 | 0.091 – 0.096 | 0.075 – 0.108 | 9.2 | 16% / 83% | 90,587 | 2,208.7 | 1,783.6 – 2,886.4 |  | 532.07 | Silted Oasis |
| Will O Wisp | 41 | Slash | Copper 2H Sword | 0.02 | 0.02 – 0.022 | 0.017 – 0.031 | 2 | 5% / 93% | 85,714 | 2,089.8 | 1,683.5 – 2,688.6 |  | 529.76 | Misty Thicket |
| Siltspinner | 42 | Slash | Copper 2H Sword | 0.107 | 0.105 – 0.112 | 0.087 – 0.124 | 10 | 17% / 88% | 119,379 | 2,910.7 | 2,351 – 3,789.5 |  | 671.15 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Copper 2H Sword | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 4.3 | 7% / 84% | 111,301 | 2,713.7 | 2,188.9 – 3,540.3 |  | 667.99 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Copper 2H Sword | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 3.1 | 5% / 93% | 83,076 | 2,025.5 | 1,633.4 – 2,605.3 |  | 514.74 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Copper 2H Sword | 0.107 | 0.106 – 0.112 | 0.088 – 0.125 | 12.3 | 17% / 88% | 83,614 | 2,038.6 | 1,647.5 – 2,653.5 |  | 517.97 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Copper 2H Sword | 0.046 | 0.045 – 0.048 | 0.037 – 0.054 | 4.3 | 8% / 84% | 73,935 | 1,802.6 | 1,454.1 – 2,353.4 |  | 454.15 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Copper 2H Sword | 0.096 | 0.095 – 0.1 | 0.079 – 0.112 | 9.6 | 16% / 88% | 91,405 | 2,228.6 | 1,799.9 – 2,902 |  | 564.85 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Copper 2H Sword | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 2.2 | 4% / 93% | 159,860 | 3,897.6 | 3,142.4 – 5,013.3 |  | 951.85 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Copper 2H Sword | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 1.4 | 12% / 9% | 111,012 | 2,706.7 | 2,181.8 – 3,498.2 |  | 649.72 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Copper 2H Sword | 0.063 | 0.062 – 0.065 | 0.051 – 0.073 | 3.6 | 11% / 9% | 123,282 | 3,005.8 | 2,424.2 – 3,877.3 |  | 721.53 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Copper 2H Sword | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 5.1 | 8% / 84% | 104,541 | 2,548.9 | 2,056.4 – 3,324.3 |  | 624.48 | Green Mangroves |
| Sea Griffin | 45 | Slash | Copper 2H Sword | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 6.6 | 13% / 89% | 132,898 | 3,240.3 | 2,615.1 – 4,213.2 |  | 727.59 | Sea Cliffside |
| Spitterfish | 45 | Slash | Copper 2H Sword | 0.067 | 0.069 – 0.076 | 0.057 – 0.107 | 8 | 15% / 89% | 141,045 | 3,438.9 | 2,774.9 – 4,472.6 |  | 805.59 | Crescent Lake |
| Toxic Moth | 45 | Slash | Copper 2H Sword | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 1.8 | 4% / 93% | 90,699 | 2,211.4 | 1,782.7 – 2,842.1 |  | 560.15 | Toxic Bog |
| Oak Treant | 46 | Slash | Copper 2H Sword | 0 | 0 – 0.07 | 0 – 0.093 | — | 14% / 85% |  |  | 1,239.7 – 2,055.5 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Copper 2H Sword | 0.086 | 0.085 – 0.09 | 0.07 – 0.1 | 6.8 | 14% / 89% | 85,039 | 2,073.4 | 1,673.4 – 2,691.7 |  | 526.8 | Murkwoods |
| Silt Scuttler | 47 | Slash | Copper 2H Sword | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 3.9 | 9% / 85% | 106,907 | 2,606.6 | 2,102.3 – 3,396.5 |  | 587.72 | Silted Oasis |
| Sailfish | 48 | Slash | Copper 2H Sword | 0.027 | 0.028 – 0.031 | 0.024 – 0.043 | 2.9 | 7% / 85% | 137,488 | 3,352.2 | 2,700.2 – 4,366.1 |  | 782.21 | Crescent Lake |
| Plaguewing | 50 | Slash | Copper 2H Sword | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 4.8 | 12% / 9% | 134,517 | 3,279.7 | 2,645.8 – 4,225.8 |  | 775.72 | Toxic Bog |
| Spirit Stag | 50 | Slash | Copper 2H Sword | 0.024 | 0.025 – 0.027 | 0.021 – 0.036 | 2 | 6% / 86% | 98,888 | 2,411.1 | 1,942.5 – 3,136.8 |  | 597.02 | Misty Thicket |
| Wolf | 50 | Slash | Copper 2H Sword | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 3.1 | 7% / 86% | 102,312 | 2,494.5 | 2,011.6 – 3,248.8 |  | 627.68 | Towering Divide |
| Nightfang Fish | 51 | Slash | Copper 2H Sword | 0.022 | 0.023 – 0.025 | 0.019 – 0.034 | 2 | 6% / 86% | 157,548 | 3,841.2 | 3,094.7 – 4,997.7 |  | 830.6 | Crescent Lake |
| Wyvern | 51 | Slash | Copper 2H Sword | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 2 | 9% / 87% | 113,334 | 2,763.3 | 2,227.7 – 3,596.1 |  | 666.86 | Dragon's Pass |
| Harpy | 52 | Slash | Copper 2H Sword | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 5 | 13% / 9% | 142,369 | 3,471.2 | 2,800.4 – 4,471.7 |  | 828.71 | Towering Divide |
| Silt Mosquito | 52 | Slash | Copper 2H Sword | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 5.3 | 8% / 9% | 185,476 | 4,522.2 | 3,648.5 – 5,824.3 |  | 957.35 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Copper 2H Sword | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 1.9 | 6% / 87% | 114,969 | 2,803.1 | 2,259.8 – 3,647.8 |  | 690 | Murkwoods |
| Sea Pelican | 53 | Slash | Copper 2H Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.8 | 2% / 87% | 148,773 | 3,627.3 | 2,923.5 – 4,716.6 |  | 731.4 | Sea Cliffside |
| Culfish | 54 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.018 | 1.1 | 4% / 93% | 161,598 | 3,940 | 3,174.7 – 5,050.3 |  | 857.37 | Crescent Lake |
| Gas Ball | 54 | Slash | Copper 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 2.4 | 3% / 93% | 189,570 | 4,622 | 3,726.6 – 5,915.1 |  | 966.11 | Blackstone Basin |
| Willow Treant | 54 | Slash | Copper 2H Sword | 0 | 0 – 0.022 | 0 – 0.029 | — | 6% / 93% |  |  | 1,897.4 – 3,023.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Copper 2H Sword | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 1.9 | 6% / 87% | 146,581 | 3,573.9 | 2,881.2 – 4,650.7 |  | 802.5 | Towering Divide |
| Green Dragon | 55 | Slash | Copper 2H Sword | 0.039 | 0.038 – 0.041 | 0.032 – 0.045 | 1.6 | 8% / 91% | 173,274 | 4,224.7 | 3,405.6 – 5,451.8 |  | 853.65 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Copper 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 1 | 4% / 93% | 110,880 | 2,703.4 | 2,179 – 3,461.8 |  | 656.93 | Murkwoods |
| SeaGullwing | 56 | Slash | Copper 2H Sword | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 2.9 | 9% / 9% | 181,367 | 4,422 | 3,565.7 – 5,707.9 |  | 886.02 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Copper 2H Sword | 0.024 | 0.025 – 0.027 | 0.021 – 0.037 | 1.9 | 7% / 87% | 145,319 | 3,543.1 | 2,854.5 – 4,609.2 |  | 742.16 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Copper 2H Sword | 0.042 | 0.041 – 0.043 | 0.034 – 0.049 | 2.2 | 8% / 91% | 162,861 | 3,970.8 | 3,201.4 – 5,128.6 |  | 795.62 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Copper 2H Sword | 0 | 0 – 0.036 | 0 – 0.048 | — | 9% / 88% |  |  | 3,341.7 – 5,377.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Copper 2H Sword | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.4 | 3% / 93% | 171,361 | 4,178.1 | 3,367.1 – 5,346.7 |  | 793.02 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Copper 2H Sword | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 1.6 | 7% / 88% | 121,594 | 2,964.6 | 2,389.9 – 3,857.1 |  | 671.22 | Desert Plains |
| Stone Elemental | 60 | Slash | Copper 2H Sword | 0 | 0 – 0.056 | 0 – 0.074 | — | 13% / 91% |  |  | 2,484.4 – 3,954.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Copper 2H Sword | 0 | 0 – 0.031 | 0 – 0.041 | — | 8% / 88% |  |  | 2,868.9 – 4,646.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Copper 2H Sword | 0 | 0 – 0.014 | 0 – 0.018 | — | 4% / 94% |  |  | 3,554.5 – 5,666.5 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Copper 2H Sword | 0.021 | 0.022 – 0.024 | 0.018 – 0.028 | 1.1 | 6% / 88% | 182,408 | 4,447.4 | 3,583.9 – 5,783.6 |  | 837.23 | Mausoleum |
| Phantasm Orb | 62 | Slash | Copper 2H Sword | 0.01 | 0.011 – 0.011 | 0.009 – 0.013 | 0.5 | 3% / 93% | 192,497 | 4,693.4 | 3,782.2 – 5,998.7 |  | 885.36 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Copper 2H Sword | 0.039 | 0.039 – 0.043 | 0.033 – 0.052 | 1.9 | 1% / 91% | 162,796 | 3,969.2 | 3,198.6 – 5,117.7 |  | 748.75 | Mausoleum |
| Sea Pegasus | 62 | Slash | Copper 2H Sword | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.6 | 3% / 94% | 176,623 | 4,306.4 | 3,470.7 – 5,503.1 |  | 802.44 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Copper 2H Sword | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 3% / 9% | 150,991 | 3,681.4 | 2,966.7 – 4,763.4 |  | 782.66 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Copper 2H Sword | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.6 | 3% / 89% | 209,924 | 5,118.3 | 4,125 – 6,622 |  | 955.68 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.4 | 3% / 94% | 197,645 | 4,818.9 | 3,883.3 – 6,154.5 |  | 894.3 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Copper 2H Sword | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 1 | 4% / 88% | 187,638 | 4,574.9 | 3,687.4 – 5,949.6 |  | 908.98 | Towering Divide |
| Blue Dragon | 65 | Slash | Copper 2H Sword | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.9 | 6% / 92% | 209,933 | 5,118.5 | 4,125.5 – 6,586.1 |  | 923.47 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Copper 2H Sword | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 1.5 | 8% / 92% | 216,584 | 5,280.7 | 4,256.7 – 6,794.1 |  | 932.15 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Copper 2H Sword | 0 | 0 – 0.037 | 0 – 0.048 | — | 1% / 92% |  |  | 3,856 – 6,143.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Copper 2H Sword | 0.034 | 0.034 – 0.035 | 0.028 – 0.04 | 1.4 | 7% / 92% | 204,186 | 4,978.4 | 4,013 – 6,405.3 |  | 914.58 | Desert Plains |
| Young Black Dragon | 66 | Slash | Copper 2H Sword | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 1.2 | 7% / 91% | 216,342 | 5,274.7 | 4,251.7 – 6,786.8 |  | 883.71 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Copper 2H Sword | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.5 | 3% / 89% | 191,358 | 4,665.6 | 3,760.1 – 6,035.7 |  | 799.83 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.3 | 2% / 94% | 169,721 | 4,138.1 | 3,334.8 – 5,277.5 |  | 791.93 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.4 | 3% / 9% | 231,081 | 5,634.1 | 4,540.5 – 7,289 |  | 990.63 | Desert Plains |
| Sea Drake | 70 | Slash | Copper 2H Sword | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.2 | 2% / 89% | 211,948 | 5,167.6 | 4,164.4 – 6,700.7 |  | 908.61 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Copper 2H Sword | 0 | 0 – 0.028 | 0 – 0.036 | — | 9% / 9% |  |  | 3,500.1 – 5,617.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Copper 2H Sword | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.6 | 5% / 89% | 195,809 | 4,774.1 | 3,847.7 – 6,175 |  | 864.79 | Glowing Depths |
| Glowsquid | 72 | Slash | Copper 2H Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 2% / 94% | 183,738 | 4,479.8 | 3,610.2 – 5,710.9 |  | 852.05 | Glowing Depths |
| Glowing Eel | 73 | Slash | Copper 2H Sword | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.7 | 6% / 89% | 207,156 | 5,050.8 | 4,070.7 – 6,532.4 |  | 904.01 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.2 | 2% / 94% | 185,003 | 4,510.7 | 3,635 – 5,748.6 |  | 854.39 | Glowing Depths |
| Sand Drake | 73 | Slash | Copper 2H Sword | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.4 | 4% / 9% | 264,305 | 6,444.1 | 5,193.4 – 8,336.7 |  | 1,036.12 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 2% / 94% | 188,072 | 4,585.5 | 3,695.2 – 5,842.6 |  | 859.71 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Copper 2H Sword | 0 | 0 – 0.016 | 0 – 0.021 | — | 8% / 91% |  |  | 3,116.4 – 4,969.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Copper 2H Sword | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 2% / 94% | 222,091 | 5,414.9 | 4,363.6 – 6,891 |  | 908.92 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1% / 94% | 190,402 | 4,642.3 | 3,740.9 – 5,899.3 |  | 865.04 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Copper 2H Sword | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.4 | 5% / 92% | 242,801 | 5,919.9 | 4,770.8 – 7,618 |  | 971.44 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Copper 2H Sword | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.9 | 6% / 92% | 249,680 | 6,087.6 | 4,906.6 – 7,833.1 |  | 1,066.18 | Windy Plains |
| Sand Sentinel | 77 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 94% | 243,915 | 5,947 | 4,792.3 – 7,565.3 |  | 933.79 | Sea of Sand |
| Wind Elemental | 78 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 326,901 | 7,970.3 | 6,422.8 – 10,137.7 |  | 1,128.16 | Windy Plains |
| Baby Wurm | 79 | Slash | Copper 2H Sword | 0 | 0 – 0.015 | 0 – 0.02 | — | 7% / 91% |  |  | 5,278.8 – 8,424.1 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.006 | 0.005 – 0.007 | 0.2 | 2% / 94% | 220,840 | 5,384.4 | 4,339 – 6,853.5 |  | 907.25 | Dreary Barrens |
| Nightwing | 79 | Slash | Copper 2H Sword | 0 | 0 – 0.033 | 0 – 0.043 | — | 1% / 92% |  |  | 4,098.4 – 6,531.7 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Copper 2H Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 3% / 9% | 210,445 | 5,131 | 4,135 – 6,638.4 |  | 869.51 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Copper 2H Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 2% / 94% | 279,410 | 6,812.4 | 5,489.7 – 8,661.7 |  | 993.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Copper 2H Sword | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 5% / 92% | 255,993 | 6,241.5 | 5,029.9 – 8,032 |  | 910.52 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 3% / 93% | 300,115 | 7,317.3 | 5,896.6 – 9,374.9 |  | 1,065.64 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Copper 2H Sword | 0 | 0 – 0.032 | 0 – 0.042 | — | 1% / 92% |  |  | 5,153.7 – 8,214 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Copper 2H Sword | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 2% / 94% | 273,103 | 6,658.7 | 5,365.8 – 8,464.7 |  | 961.57 | Moonscarred Crater |
| Zephyr | 81 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 3% / 93% | 310,817 | 7,578.2 | 6,107 – 9,752.3 |  | 1,138.31 | Windy Plains |
| Elder Vampire | 82 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 3% / 9% | 317,991 | 7,753.1 | 6,247.9 – 10,032.2 |  | 1,088.4 | Dreary Barrens |
| Scar Golem | 82 | Slash | Copper 2H Sword | 0 | 0 – 0.016 | 0 – 0.021 | — | 7% / 91% |  |  | 4,410.4 – 7,032.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 4% / 91% | 279,529 | 6,815.3 | 5,492.3 – 8,795.5 |  | 916.01 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Copper 2H Sword | 0 | 0 – 0.007 | 0 – 0.009 | — | 3% / 91% |  |  | 5,367.5 – 8,559.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 295,884 | 7,214.1 | 5,813.3 – 9,158 |  | 980.45 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Copper 2H Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 94% | 275,322 | 6,712.8 | 5,409.4 – 8,539.1 |  | 962.89 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Copper 2H Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 356,084 | 8,681.9 | 6,996.1 – 11,033.7 |  | 1,150.5 | Windy Plains |
| Black Dragon | 85 | Slash | Copper 2H Sword | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.2 | 4% / 93% | 290,669 | 7,087 | 5,711.1 – 9,120.1 |  | 939.15 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Copper 2H Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 4% / 93% | 349,604 | 8,523.9 | 6,869.1 – 10,969.3 |  | 1,171.55 | Windy Plains |
| Blood Imp | 86 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 91% | 272,842 | 6,652.3 | 5,360.7 – 8,561 |  | 1,054.04 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 297,707 | 7,258.5 | 5,849.2 – 9,221.7 |  | 954.44 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 4% / 91% | 288,288 | 7,028.9 | 5,664.3 – 9,045.5 |  | 924.24 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 91% | 307,103 | 7,487.6 | 6,033.9 – 9,636 |  | 1,020.89 | Bloodlands |
| Emerald Dragon | 88 | Slash | Copper 2H Sword | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.2 | 4% / 93% | 297,946 | 7,264.4 | 5,854.1 – 9,347.3 |  | 944.95 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 2% / 91% | 312,445 | 7,617.9 | 6,138.8 – 9,803.6 |  | 995.51 | Bloodlands |
| Drowned Crewman | 89 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 91% | 329,009 | 8,021.8 | 6,464.3 – 10,365.4 |  | 1,032.36 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Copper 2H Sword | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 4% / 93% | 318,806 | 7,773 | 6,263.9 – 10,000.6 |  | 1,014.21 | Bloodlands |
| Blood Summoner | 90 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 325,552 | 7,937.5 | 6,396.3 – 10,079.7 |  | 1,029.34 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Copper 2H Sword | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 5% / 93% | 307,843 | 7,505.7 | 6,048.6 – 9,658.9 |  | 948.63 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0 | 3% / 93% | 288,626 | 7,037.1 | 5,670.8 – 9,019.3 |  | 916.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Copper 2H Sword | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 2% / 94% | 326,982 | 7,972.3 | 6,424.4 – 10,131.5 |  | 1,000.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Copper 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 2% / 91% | 341,409 | 8,324.1 | 6,707.9 – 10,741.4 |  | 1,041.16 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Copper 2H Sword | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 2% / 94% | 285,196 | 6,953.5 | 5,603.4 – 8,820.8 |  | 972.95 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Copper 2H Sword | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 3% / 91% | 344,884 | 8,408.8 | 6,776.2 – 10,821.4 |  | 1,045.56 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Copper 2H Sword | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 4% / 93% | 411,977 | 10,044.6 | 8,094.6 – 12,910.5 |  | 1,172.77 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Copper 2H Sword | 0 | 0 – 0.011 | 0 – 0.014 | — | 5% / 92% |  |  | 4,976.1 – 7,935.9 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Copper 2H Sword | 0 | 0 – 0.007 | 0 – 0.009 | — | 3% / 91% |  |  | 5,454.6 – 8,698.5 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 3% / 93% | 276,794 | 6,748.6 | 5,438.3 – 8,669.5 |  | 907.05 | Storm Valley |
| Storm Elemental | 92 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 246,232 | 6,003.5 | 4,837.8 – 7,622.1 |  | 937.58 | Storm Valley |
| Storm Fang | 92 | Slash | Copper 2H Sword | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 2% / 92% | 334,987 | 8,167.5 | 6,581.7 – 10,510.9 |  | 1,111.8 | Storm Valley |
| Storm Lynx | 92 | Slash | Copper 2H Sword | 0.009 | 0.009 – 0.01 | 0.007 – 0.011 | 0.2 | 3% / 93% | 313,458 | 7,642.6 | 6,158.9 – 9,820.6 |  | 1,042.01 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Copper 2H Sword | 0.012 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 4% / 93% | 368,002 | 8,972.4 | 7,230.6 – 11,534.4 |  | 1,043.24 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 3% / 91% | 296,884 | 7,238.5 | 5,833.2 – 9,315.2 |  | 840.46 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Copper 2H Sword | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 91% | 298,601 | 7,280.4 | 5,866.8 – 9,369.2 |  | 1,017.02 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Copper 2H Sword | 0 | 0 – 0.015 | 0 – 0.02 | — | 6% / 93% |  |  | 5,287.2 – 8,430.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Copper 2H Sword | 0 | 0 – 0.005 | 0 – 0.006 | — | 3% / 94% |  |  | 5,360.1 – 8,547.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Copper 2H Sword | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1% / 94% | 372,749 | 9,088.2 | 7,323.6 – 11,536.2 |  | 1,056.69 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Copper 2H Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 3% / 91% | 269,379 | 6,567.9 | 5,292.7 – 8,452.3 |  | 889.78 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.014 | 0 – 0.018 | — | 6% / 91% |  |  | 5,212.5 – 8,311.5 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.018 | 0 – 0.023 | — | 8% / 93% |  |  | 5,325.7 – 8,491.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Copper 2H Sword | 0 | 0 – 0.005 | 0 – 0.006 | — | 3% / 94% |  |  | 4,332.8 – 6,909.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Copper 2H Sword | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 2% / 92% | 345,200 | 8,416.5 | 6,782.3 – 10,831.4 |  | 1,049.62 | Drowned Abyss |
| Drowned One | 95 | Slash | Copper 2H Sword | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1% / 94% | 355,196 | 8,660.2 | 6,978.7 – 10,991.8 |  | 1,080.01 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Copper 2H Sword | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.2 | 4% / 93% | 280,688 | 6,843.6 | 5,514.9 – 8,792.5 |  | 1,015.58 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Copper 2H Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 308,999 | 7,533.9 | 6,071 – 9,561.3 |  | 936.77 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Copper 2H Sword | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1% / 94% | 186,593 | 4,549.4 | 3,666 – 5,768.3 |  | 646.08 | Kraken's Domain (dungeon) |

### Mốc 20

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Perch/giờ | Perch/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Iron Dagger | 0.973 | 0.938 – 1.114 | 0.741 – 1.79 | 437.6 | 83% / 9% | 64 | 0.8 | 0.6 – 1.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Iron Dagger | 1.005 | 0.966 – 1.161 | 0.762 – 1.89 | 452.3 | 83% / 11% | 40 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Iron Dagger | 0.915 | 0.89 – 1.046 | 0.704 – 1.569 | 411.6 | 77% / 74% | 1,189 | 15.5 | 11.7 – 21.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Iron Dagger | 1.445 | 1.405 – 1.599 | 1.165 – 2.006 | 325 | 75% / 13% | 274 | 3.6 | 2.8 – 4.9 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Iron Dagger | 1.566 | 1.518 – 1.752 | 1.238 – 2.204 | 352.3 | 8% / 16% | 140 | 1.8 | 1.4 – 2.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Iron Dagger | 1.473 | 1.441 – 1.607 | 1.196 – 1.998 | 265.1 | 69% / 16% | 460 | 6 | 4.7 – 7.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Iron Dagger | 1.284 | 1.259 – 1.378 | 1.069 – 1.637 | 192.5 | 57% / 84% | 5,634 | 73.5 | 57.7 – 95.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Iron Dagger | 1.039 | 1.021 – 1.117 | 0.864 – 1.39 | 187.1 | 44% / 25% | 2,390 | 31.2 | 24.5 – 40.7 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Iron Dagger | 1.393 | 1.369 – 1.482 | 1.16 – 1.72 | 179.2 | 53% / 22% | 1,338 | 17.5 | 13.7 – 22.8 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Iron Dagger | 1.521 | 1.496 – 1.641 | 1.251 – 1.99 | 228.1 | 61% / 39% | 3,772 | 49.2 | 38.7 – 64.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Iron Dagger | 0.883 | 0.875 – 0.927 | 0.732 – 1.027 | 49.7 | 33% / 34% | 3,847 | 50.2 | 40.3 – 65.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Iron Dagger | 1.593 | 1.565 – 1.694 | 1.326 – 1.963 | 179.2 | 61% / 26% | 2,908 | 38 | 29.9 – 49.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Iron Dagger | 0.696 | 0.688 – 0.738 | 0.577 – 0.854 | 89.5 | 27% / 89% | 15,738 | 205.4 | 162.9 – 263 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Iron Dagger | 0.582 | 0.579 – 0.613 | 0.482 – 0.688 | 40.3 | 2% / 9% | 26,587 | 347 | 278.6 – 449.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Iron Dagger | 1.25 | 1.236 – 1.322 | 1.038 – 1.518 | 112.5 | 41% / 63% | 23,129 | 301.9 | 238.3 – 389.8 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Iron Dagger | 1.029 | 1.018 – 1.087 | 0.854 – 1.222 | 66.1 | 31% / 62% | 37,364 | 487.7 | 392 – 633.8 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Iron Dagger | 1.19 | 1.175 – 1.249 | 0.986 – 1.403 | 71.4 | 38% / 44% | 10,824 | 141.3 | 113.2 – 184 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Iron Dagger | 0.67 | 0.665 – 0.711 | 0.559 – 0.809 | 60.3 | 23% / 51% | 22,938 | 299.4 | 240.8 – 388.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Iron Dagger | 0.251 | 0.247 – 0.261 | 0.204 – 0.291 | 7.5 | 11% / 92% | 41,381 | 540.1 | 436 – 694.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Iron Dagger | 0.652 | 0.646 – 0.684 | 0.537 – 0.763 | 30.9 | 19% / 7% | 52,181 | 681.1 | 547.7 – 892.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Iron Dagger | 0.353 | 0.349 – 0.369 | 0.29 – 0.413 | 17.7 | 12% / 92% | 45,939 | 599.6 | 485.2 – 765.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Iron Dagger | 0.347 | 0.344 – 0.364 | 0.286 – 0.406 | 22.3 | 12% / 92% | 56,557 | 738.2 | 595.9 – 942.9 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Iron Dagger | 0.599 | 0.596 – 0.635 | 0.496 – 0.715 | 44.9 | 18% / 72% | 37,941 | 495.2 | 397.7 – 648.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Iron Dagger | 0.829 | 0.821 – 0.869 | 0.682 – 0.97 | 32.4 | 24% / 75% | 68,554 | 894.8 | 719.2 – 1,173.7 |  | 6.69 | Stinging Nest |
| Carrion Crow | 36 | Stab | Iron Dagger | 0.752 | 0.746 – 0.79 | 0.621 – 0.879 | 28.2 | 22% / 76% | 49,188 | 642 | 516.6 – 839.8 |  | 14.3 | Toxic Bog |
| Creeper Vines | 36 | Stab | Iron Dagger | 0.281 | 0.279 – 0.295 | 0.232 – 0.33 | 18.1 | 1% / 92% | 59,825 | 780.9 | 631.9 – 995.8 |  | 16.05 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Iron Dagger | 0.46 | 0.454 – 0.479 | 0.376 – 0.536 | 16.6 | 14% / 64% | 35,786 | 467.1 | 377.9 – 613.3 |  | 0.12 | Murkwoods |
| Treant | 36 | Stab | Iron Dagger | 0 | 0 – 0.981 | 0 – 1.277 | — | 35% / 76% |  |  | 284.1 – 464 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Iron Dagger | 0.349 | 0.345 – 0.365 | 0.286 – 0.408 | 11.7 | 11% / 68% | 73,945 | 965.2 | 780 – 1,264.4 |  | 64.49 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Iron Dagger | 0.325 | 0.32 – 0.338 | 0.265 – 0.377 | 12.7 | 1% / 68% | 49,762 | 649.5 | 525 – 851.5 |  | 53.39 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Iron Dagger | 0.452 | 0.445 – 0.471 | 0.368 – 0.525 | 13.6 | 15% / 67% | 55,351 | 722.5 | 584 – 947.7 |  | 114.61 | Silted Oasis |
| Will O Wisp | 41 | Stab | Iron Dagger | 0.142 | 0.147 – 0.163 | 0.122 – 0.237 | 4.2 | 8% / 93% | 68,164 | 889.7 | 716.6 – 1,144.2 |  | 48.56 | Misty Thicket |
| Siltspinner | 42 | Stab | Iron Dagger | 0.535 | 0.528 – 0.558 | 0.438 – 0.624 | 15 | 16% / 79% | 78,060 | 1,018.9 | 823.9 – 1,337.9 |  | 181.77 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Iron Dagger | 0.51 | 0.503 – 0.532 | 0.417 – 0.592 | 15.3 | 16% / 7% | 69,383 | 905.6 | 732.4 – 1,189.4 |  | 127.09 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Iron Dagger | 0.214 | 0.211 – 0.223 | 0.174 – 0.249 | 7.1 | 8% / 93% | 66,181 | 863.8 | 697.2 – 1,110.3 |  | 62.52 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Iron Dagger | 0.525 | 0.519 – 0.549 | 0.432 – 0.614 | 18.2 | 16% / 79% | 54,266 | 708.3 | 573.2 – 929.3 |  | 26.64 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Iron Dagger | 0.346 | 0.341 – 0.36 | 0.283 – 0.403 | 9.7 | 11% / 69% | 46,517 | 607.2 | 490.4 – 794.4 |  | 17.69 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Iron Dagger | 0.491 | 0.483 – 0.512 | 0.401 – 0.57 | 14.7 | 15% / 8% | 60,303 | 787.1 | 636.5 – 1,033.3 |  | 55.05 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Iron Dagger | 0.155 | 0.153 – 0.162 | 0.126 – 0.18 | 4.2 | 6% / 93% | 128,457 | 1,676.7 | 1,352.5 – 2,152.1 |  | 273.59 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Iron Dagger | 0.24 | 0.235 – 0.248 | 0.195 – 0.278 | 2.6 | 11% / 84% | 76,444 | 997.8 | 804.5 – 1,302.5 |  | 155.81 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Iron Dagger | 0.5 | 0.491 – 0.519 | 0.407 – 0.579 | 8.5 | 16% / 82% | 83,773 | 1,093.5 | 882.9 – 1,429.3 |  | 171.17 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Iron Dagger | 0.55 | 0.542 – 0.574 | 0.45 – 0.639 | 17.7 | 18% / 7% | 66,377 | 866.4 | 701 – 1,137 |  | 130.49 | Green Mangroves |
| Sea Griffin | 45 | Stab | Iron Dagger | 0.605 | 0.597 – 0.631 | 0.494 – 0.706 | 15.1 | 18% / 81% | 88,952 | 1,161.1 | 938.9 – 1,524.7 |  | 225.22 | Sea Cliffside |
| Spitterfish | 45 | Stab | Iron Dagger | 0.312 | 0.325 – 0.359 | 0.268 – 0.523 | 11.2 | 15% / 8% | 94,828 | 1,237.8 | 1,000.4 – 1,617.5 |  | 214.42 | Crescent Lake |
| Toxic Moth | 45 | Stab | Iron Dagger | 0.161 | 0.158 – 0.168 | 0.131 – 0.187 | 4.1 | 6% / 93% | 73,120 | 954.4 | 769.8 – 1,224.2 |  | 103.48 | Toxic Bog |
| Oak Treant | 46 | Stab | Iron Dagger | 0 | 0 – 0.346 | 0 – 0.459 | — | 14% / 72% |  |  | 436.4 – 722.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Iron Dagger | 0.554 | 0.545 – 0.577 | 0.452 – 0.643 | 13.1 | 17% / 81% | 57,674 | 752.8 | 608.5 – 987.2 |  | 35.92 | Murkwoods |
| Silt Scuttler | 47 | Stab | Iron Dagger | 0.235 | 0.232 – 0.245 | 0.191 – 0.273 | 5.6 | 8% / 73% | 71,307 | 930.8 | 751 – 1,217.5 |  | 186.67 | Silted Oasis |
| Sailfish | 48 | Stab | Iron Dagger | 0.315 | 0.326 – 0.359 | 0.271 – 0.513 | 10.1 | 16% / 72% | 90,728 | 1,184.2 | 956.6 – 1,547.3 |  | 222.91 | Crescent Lake |
| Plaguewing | 50 | Stab | Iron Dagger | 0.34 | 0.335 – 0.354 | 0.277 – 0.395 | 7.3 | 11% / 84% | 95,286 | 1,243.8 | 1,003.9 – 1,624 |  | 215.64 | Toxic Bog |
| Spirit Stag | 50 | Stab | Iron Dagger | 0.18 | 0.186 – 0.204 | 0.155 – 0.285 | 4.4 | 9% / 74% | 67,549 | 881.7 | 710.2 – 1,153.4 |  | 128.23 | Misty Thicket |
| Wolf | 50 | Stab | Iron Dagger | 0.459 | 0.451 – 0.477 | 0.375 – 0.532 | 11.5 | 15% / 73% | 68,318 | 891.7 | 720.7 – 1,168.1 |  | 107.21 | Towering Divide |
| Nightfang Fish | 51 | Stab | Iron Dagger | 0.168 | 0.173 – 0.19 | 0.144 – 0.266 | 4.6 | 8% / 75% | 109,227 | 1,425.7 | 1,148.5 – 1,865.3 |  | 300.39 | Crescent Lake |
| Wyvern | 51 | Stab | Iron Dagger | 0.168 | 0.165 – 0.174 | 0.136 – 0.195 | 2.3 | 6% / 77% | 79,802 | 1,041.6 | 839.8 – 1,360.7 |  | 176.73 | Dragon's Pass |
| Harpy | 52 | Stab | Iron Dagger | 0.48 | 0.473 – 0.501 | 0.391 – 0.557 | 9.6 | 15% / 83% | 100,367 | 1,310.1 | 1,058 – 1,711.9 |  | 221.81 | Towering Divide |
| Silt Mosquito | 52 | Stab | Iron Dagger | 0.227 | 0.224 – 0.238 | 0.186 – 0.267 | 7.3 | 7% / 83% | 131,790 | 1,720.2 | 1,388.5 – 2,246.8 |  | 362.76 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Iron Dagger | 0.236 | 0.232 – 0.246 | 0.192 – 0.274 | 4.6 | 8% / 76% | 80,784 | 1,054.5 | 850.6 – 1,379.6 |  | 164.03 | Murkwoods |
| Sea Pelican | 53 | Stab | Iron Dagger | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 1 | 2% / 76% | 104,781 | 1,367.7 | 1,102.4 – 1,786.4 |  | 310.09 | Sea Cliffside |
| Culfish | 54 | Stab | Iron Dagger | 0.093 | 0.097 – 0.106 | 0.081 – 0.145 | 2.4 | 5% / 93% | 134,870 | 1,760.4 | 1,418.2 – 2,252.5 |  | 374.82 | Crescent Lake |
| Gas Ball | 54 | Stab | Iron Dagger | 0.103 | 0.102 – 0.108 | 0.085 – 0.122 | 4.7 | 4% / 94% | 157,969 | 2,061.9 | 1,663.3 – 2,635 |  | 461.44 | Blackstone Basin |
| Willow Treant | 54 | Stab | Iron Dagger | 0 | 0 – 0.182 | 0 – 0.24 | — | 9% / 93% |  |  | 845.5 – 1,345.5 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Iron Dagger | 0.379 | 0.372 – 0.394 | 0.308 – 0.44 | 7.3 | 13% / 76% | 102,607 | 1,339.3 | 1,081.1 – 1,751.2 |  | 274.75 | Towering Divide |
| Green Dragon | 55 | Stab | Iron Dagger | 0.332 | 0.325 – 0.344 | 0.269 – 0.385 | 4 | 11% / 86% | 126,913 | 1,656.6 | 1,336.2 – 2,158.8 |  | 368.73 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Iron Dagger | 0.112 | 0.11 – 0.117 | 0.091 – 0.13 | 2 | 4% / 93% | 92,977 | 1,213.6 | 978.4 – 1,551.4 |  | 215.06 | Murkwoods |
| SeaGullwing | 56 | Stab | Iron Dagger | 0.307 | 0.301 – 0.319 | 0.25 – 0.357 | 5.8 | 1% / 84% | 131,837 | 1,720.8 | 1,388.5 – 2,245.7 |  | 386.58 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Iron Dagger | 0.108 | 0.112 – 0.123 | 0.093 – 0.176 | 2.5 | 6% / 78% | 105,394 | 1,375.7 | 1,108 – 1,797.3 |  | 302.48 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Iron Dagger | 0.348 | 0.342 – 0.362 | 0.283 – 0.404 | 5.5 | 12% / 85% | 120,550 | 1,573.5 | 1,269.6 – 2,052.2 |  | 355.77 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Iron Dagger | 0 | 0 – 0.184 | 0 – 0.243 | — | 8% / 8% |  |  | 1,321.1 – 2,193.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Iron Dagger | 0.106 | 0.103 – 0.109 | 0.086 – 0.122 | 1.2 | 5% / 94% | 144,728 | 1,889.1 | 1,522.7 – 2,413.5 |  | 446.27 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Iron Dagger | 0.127 | 0.125 – 0.133 | 0.103 – 0.148 | 1.9 | 5% / 81% | 90,906 | 1,186.6 | 956.6 – 1,549.5 |  | 243.02 | Desert Plains |
| Stone Elemental | 60 | Stab | Iron Dagger | 0 | 0 – 0.459 | 0 – 0.603 | — | 18% / 86% |  |  | 992 – 1,630.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Iron Dagger | 0 | 0 – 0.386 | 0 – 0.508 | — | 17% / 78% |  |  | 1,115.7 – 1,848.8 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Iron Dagger | 0 | 0 – 0.117 | 0 – 0.154 | — | 6% / 94% |  |  | 1,619.3 – 2,579.8 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Iron Dagger | 0.104 | 0.106 – 0.115 | 0.089 – 0.144 | 1.5 | 5% / 8% | 136,296 | 1,779 | 1,433.5 – 2,323.2 |  | 420.21 | Mausoleum |
| Phantasm Orb | 62 | Stab | Iron Dagger | 0.07 | 0.072 – 0.078 | 0.061 – 0.095 | 1 | 4% / 94% | 164,017 | 2,140.9 | 1,725.2 – 2,732.2 |  | 506.93 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Iron Dagger | 0.195 | 0.2 – 0.216 | 0.168 – 0.276 | 2.9 | 9% / 86% | 122,838 | 1,603.4 | 1,291.9 – 2,087.2 |  | 375.93 | Mausoleum |
| Sea Pegasus | 62 | Stab | Iron Dagger | 0.088 | 0.086 – 0.091 | 0.071 – 0.102 | 1.3 | 4% / 94% | 150,719 | 1,967.3 | 1,585.8 – 2,510.3 |  | 467.7 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Iron Dagger | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 0.7 | 5% / 84% | 115,842 | 1,512.1 | 1,218.7 – 1,973.7 |  | 329.14 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Iron Dagger | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 1.6 | 5% / 82% | 159,742 | 2,085.1 | 1,680.8 – 2,722.4 |  | 493.38 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Iron Dagger | 0.071 | 0.073 – 0.079 | 0.061 – 0.097 | 1 | 4% / 94% | 169,282 | 2,209.6 | 1,780.6 – 2,818.1 |  | 525.71 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Iron Dagger | 0.269 | 0.264 – 0.28 | 0.218 – 0.312 | 4 | 1% / 79% | 139,491 | 1,820.7 | 1,468.6 – 2,381.2 |  | 423.03 | Towering Divide |
| Blue Dragon | 65 | Stab | Iron Dagger | 0.235 | 0.23 – 0.243 | 0.191 – 0.273 | 2.5 | 9% / 88% | 161,635 | 2,109.8 | 1,701.1 – 2,746.6 |  | 501.39 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Iron Dagger | 0.185 | 0.182 – 0.192 | 0.151 – 0.215 | 2.4 | 7% / 88% | 166,879 | 2,178.2 | 1,756.2 – 2,835.5 |  | 518.55 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Iron Dagger | 0 | 0 – 0.315 | 0 – 0.413 | — | 14% / 88% |  |  | 1,597.7 – 2,573 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Iron Dagger | 0.185 | 0.182 – 0.192 | 0.15 – 0.215 | 2.2 | 7% / 88% | 158,255 | 2,065.7 | 1,665.4 – 2,688.7 |  | 489.8 | Desert Plains |
| Young Black Dragon | 66 | Stab | Iron Dagger | 0.264 | 0.258 – 0.273 | 0.214 – 0.306 | 3.2 | 1% / 87% | 165,998 | 2,166.7 | 1,747.3 – 2,822.2 |  | 513.6 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Iron Dagger | 0.177 | 0.173 – 0.183 | 0.143 – 0.205 | 2 | 7% / 82% | 147,106 | 1,920.1 | 1,548 – 2,507 |  | 455.79 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Iron Dagger | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.8 | 3% / 94% | 146,952 | 1,918.1 | 1,546 – 2,443.3 |  | 454.08 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Iron Dagger | 0.169 | 0.166 – 0.176 | 0.138 – 0.197 | 1.8 | 7% / 83% | 179,280 | 2,340.1 | 1,886.5 – 3,055.6 |  | 556.36 | Desert Plains |
| Sea Drake | 70 | Stab | Iron Dagger | 0.108 | 0.105 – 0.111 | 0.087 – 0.125 | 0.8 | 5% / 81% | 162,901 | 2,126.3 | 1,713.7 – 2,777.4 |  | 505.13 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Iron Dagger | 0 | 0 – 0.124 | 0 – 0.163 | — | 6% / 84% |  |  | 1,477.9 – 2,455.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Iron Dagger | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 1 | 4% / 82% | 152,132 | 1,985.7 | 1,600.5 – 2,592 |  | 471.84 | Glowing Depths |
| Glowsquid | 72 | Stab | Iron Dagger | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 0.7 | 3% / 94% | 159,631 | 2,083.6 | 1,679.3 – 2,653.1 |  | 494.48 | Glowing Depths |
| Glowing Eel | 73 | Stab | Iron Dagger | 0.094 | 0.092 – 0.098 | 0.077 – 0.11 | 0.9 | 4% / 83% | 162,702 | 2,123.7 | 1,711.7 – 2,772.1 |  | 504.77 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Iron Dagger | 0.061 | 0.059 – 0.063 | 0.049 – 0.07 | 0.6 | 3% / 94% | 161,072 | 2,102.4 | 1,694.4 – 2,676.3 |  | 498.57 | Glowing Depths |
| Sand Drake | 73 | Stab | Iron Dagger | 0.069 | 0.067 – 0.071 | 0.056 – 0.08 | 0.7 | 3% / 84% | 209,313 | 2,732.1 | 2,201.9 – 3,566.2 |  | 637.74 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Iron Dagger | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 0.4 | 3% / 94% | 164,036 | 2,141.1 | 1,725.5 – 2,725 |  | 509.4 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Iron Dagger | 0 | 0 – 0.068 | 0 – 0.089 | — | 5% / 86% |  |  | 1,342.2 – 2,222 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Iron Dagger | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0.4 | 2% / 94% | 193,952 | 2,531.6 | 2,040.2 – 3,218.5 |  | 595.38 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Iron Dagger | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.1 | 2% / 94% | 166,448 | 2,172.6 | 1,750.8 – 2,758.6 |  | 516.24 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Iron Dagger | 0.15 | 0.147 – 0.156 | 0.122 – 0.175 | 1 | 7% / 89% | 194,241 | 2,535.4 | 2,043.6 – 3,283.5 |  | 597.44 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Iron Dagger | 0.174 | 0.17 – 0.18 | 0.141 – 0.202 | 1.9 | 7% / 89% | 200,004 | 2,610.6 | 2,104.6 – 3,386 |  | 620.73 | Windy Plains |
| Sand Sentinel | 77 | Stab | Iron Dagger | 0.034 | 0.034 – 0.037 | 0.029 – 0.043 | 0.3 | 2% / 94% | 213,883 | 2,791.8 | 2,249.7 – 3,548.1 |  | 642.1 | Sea of Sand |
| Wind Elemental | 78 | Stab | Iron Dagger | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.2 | 2% / 94% | 287,068 | 3,747 | 3,019.6 – 4,761.5 |  | 821.23 | Windy Plains |
| Baby Wurm | 79 | Stab | Iron Dagger | 0 | 0 – 0.068 | 0 – 0.09 | — | 5% / 85% |  |  | 2,291.9 – 3,810.7 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Iron Dagger | 0.04 | 0.041 – 0.044 | 0.035 – 0.051 | 0.4 | 2% / 94% | 194,357 | 2,536.9 | 2,044.3 – 3,225.8 |  | 596.64 | Dreary Barrens |
| Nightwing | 79 | Stab | Iron Dagger | 0 | 0 – 0.198 | 0 – 0.26 | — | 1% / 89% |  |  | 1,769.7 – 2,848.1 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Iron Dagger | 0.09 | 0.088 – 0.093 | 0.073 – 0.105 | 0.9 | 4% / 84% | 168,806 | 2,203.4 | 1,775.9 – 2,875.9 |  | 519.9 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Iron Dagger | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 2% / 94% | 246,213 | 3,213.8 | 2,589.8 – 4,082.5 |  | 714.89 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Iron Dagger | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 0.6 | 5% / 9% | 208,028 | 2,715.3 | 2,188.4 – 3,512.3 |  | 614.18 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Iron Dagger | 0.047 | 0.046 – 0.048 | 0.038 – 0.054 | 0.3 | 3% / 91% | 252,941 | 3,301.6 | 2,660.7 – 4,248.7 |  | 738.95 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Iron Dagger | 0 | 0 – 0.242 | 0 – 0.317 | — | 12% / 89% |  |  | 2,226.3 – 3,581.8 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Iron Dagger | 0.03 | 0.03 – 0.033 | 0.026 – 0.037 | 0.2 | 2% / 94% | 131,380 | 1,714.9 | 1,381.9 – 2,178.1 |  | 383.66 | Moonscarred Crater |
| Zephyr | 81 | Stab | Iron Dagger | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.7 | 4% / 9% | 253,025 | 3,302.7 | 2,661.8 – 4,271.7 |  | 755.07 | Windy Plains |
| Elder Vampire | 82 | Stab | Iron Dagger | 0.077 | 0.076 – 0.08 | 0.063 – 0.09 | 0.6 | 4% / 85% | 257,118 | 3,356.1 | 2,704.8 – 4,378.8 |  | 737.43 | Dreary Barrens |
| Scar Golem | 82 | Stab | Iron Dagger | 0 | 0 – 0.076 | 0 – 0.1 | — | 5% / 86% |  |  | 1,930 – 3,194.5 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Iron Dagger | 0.049 | 0.047 – 0.05 | 0.039 – 0.056 | 0.3 | 3% / 86% | 228,820 | 2,986.7 | 2,406.9 – 3,882.5 |  | 641.57 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Iron Dagger | 0 | 0 – 0.094 | 0 – 0.122 | — | 8% / 87% |  |  | 2,360.5 – 3,869.2 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Iron Dagger | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.1 | 2% / 94% | 261,976 | 3,419.5 | 2,755.6 – 4,337.9 |  | 731.03 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Iron Dagger | 0.039 | 0.04 – 0.043 | 0.034 – 0.049 | 0.4 | 2% / 94% | 243,741 | 3,181.5 | 2,563.8 – 4,043.3 |  | 700.27 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Iron Dagger | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 1% / 94% | 315,224 | 4,114.5 | 3,315.7 – 5,224.7 |  | 867.08 | Windy Plains |
| Black Dragon | 85 | Stab | Iron Dagger | 0.108 | 0.105 – 0.111 | 0.087 – 0.125 | 0.7 | 6% / 9% | 239,068 | 3,120.5 | 2,514.9 – 4,036.1 |  | 670.59 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Iron Dagger | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 0.3 | 3% / 9% | 287,590 | 3,753.8 | 3,025.2 – 4,856.7 |  | 822.54 | Windy Plains |
| Blood Imp | 86 | Stab | Iron Dagger | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.3 | 3% / 87% | 224,693 | 2,932.9 | 2,363.5 – 3,812.4 |  | 679.16 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Iron Dagger | 0.028 | 0.027 – 0.029 | 0.023 – 0.032 | 0.2 | 2% / 94% | 264,450 | 3,451.8 | 2,781.7 – 4,381.9 |  | 723.24 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Iron Dagger | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.2 | 2% / 87% | 238,398 | 3,111.8 | 2,507.7 – 4,044.7 |  | 658.07 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Iron Dagger | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 0.4 | 5% / 86% | 252,767 | 3,299.3 | 2,658.9 – 4,289.1 |  | 710.96 | Bloodlands |
| Emerald Dragon | 88 | Stab | Iron Dagger | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 0.5 | 5% / 9% | 246,890 | 3,222.6 | 2,597.1 – 4,168.8 |  | 683.16 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Iron Dagger | 0.073 | 0.071 – 0.075 | 0.059 – 0.084 | 0.3 | 5% / 86% | 258,167 | 3,369.8 | 2,715.7 – 4,380.5 |  | 708.96 | Bloodlands |
| Drowned Crewman | 89 | Stab | Iron Dagger | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 0.5 | 6% / 85% | 269,434 | 3,516.8 | 2,834.3 – 4,572.3 |  | 733.6 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Iron Dagger | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 0.3 | 4% / 9% | 265,212 | 3,461.7 | 2,789.8 – 4,478.9 |  | 734.81 | Bloodlands |
| Blood Summoner | 90 | Stab | Iron Dagger | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.1 | 2% / 94% | 290,458 | 3,791.3 | 3,055.2 – 4,811 |  | 785.99 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Iron Dagger | 0.105 | 0.102 – 0.108 | 0.085 – 0.121 | 0.6 | 6% / 9% | 254,508 | 3,322 | 2,677.3 – 4,297 |  | 691.9 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Iron Dagger | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 0.1 | 5% / 91% | 241,357 | 3,150.4 | 2,538.7 – 4,054.3 |  | 667.96 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Iron Dagger | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.1 | 2% / 94% | 292,269 | 3,814.9 | 3,074.2 – 4,844.1 |  | 773.63 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Iron Dagger | 0.087 | 0.085 – 0.09 | 0.07 – 0.101 | 0.5 | 6% / 86% | 281,033 | 3,668.3 | 2,956.3 – 4,768.9 |  | 749.96 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Iron Dagger | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.1 | 3% / 94% | 254,739 | 3,325 | 2,679.5 – 4,215.4 |  | 719.72 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Iron Dagger | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.2 | 2% / 86% | 286,256 | 3,736.4 | 3,011 – 4,856.6 |  | 761.7 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Iron Dagger | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.4 | 4% / 91% | 344,876 | 4,501.6 | 3,627.8 – 5,817.2 |  | 889.98 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Iron Dagger | 0 | 0 – 0.039 | 0 – 0.051 | — | 4% / 89% |  |  | 2,246.2 – 3,621.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Iron Dagger | 0 | 0 – 0.029 | 0 – 0.038 | — | 2% / 87% |  |  | 2,444.7 – 3,981.6 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Iron Dagger | 0.079 | 0.077 – 0.081 | 0.064 – 0.091 | 0.2 | 5% / 91% | 231,642 | 3,023.6 | 2,436.6 – 3,905.1 |  | 651.13 | Storm Valley |
| Storm Elemental | 92 | Stab | Iron Dagger | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.1 | 1% / 94% | 220,093 | 2,872.8 | 2,315.1 – 3,644.8 |  | 655.19 | Storm Valley |
| Storm Fang | 92 | Stab | Iron Dagger | 0.041 | 0.04 – 0.043 | 0.033 – 0.048 | 0.2 | 2% / 87% | 279,957 | 3,654.2 | 2,944.8 – 4,749.9 |  | 786.11 | Storm Valley |
| Storm Lynx | 92 | Stab | Iron Dagger | 0.093 | 0.091 – 0.096 | 0.075 – 0.108 | 0.6 | 5% / 91% | 261,848 | 3,417.8 | 2,754.6 – 4,417.2 |  | 742.36 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Iron Dagger | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 0.5 | 5% / 91% | 307,789 | 4,017.5 | 3,237.8 – 5,197.1 |  | 791.44 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Iron Dagger | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 0.2 | 2% / 88% | 249,333 | 3,254.5 | 2,622.7 – 4,230.2 |  | 633.26 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Iron Dagger | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 0.5 | 4% / 87% | 248,568 | 3,244.5 | 2,614.8 – 4,217.9 |  | 707.19 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Iron Dagger | 0 | 0 – 0.151 | 0 – 0.198 | — | 9% / 9% |  |  | 2,364.3 – 3,778 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Iron Dagger | 0 | 0 – 0.042 | 0 – 0.055 | — | 3% / 94% |  |  | 2,572.1 – 4,101.3 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Iron Dagger | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.1 | 1% / 94% | 334,177 | 4,361.9 | 3,515 – 5,533.1 |  | 840 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Iron Dagger | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.1 | 2% / 87% | 226,256 | 2,953.3 | 2,379.9 – 3,838.5 |  | 631.9 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Iron Dagger | 0 | 0 – 0.065 | 0 – 0.086 | — | 5% / 87% |  |  | 2,335.2 – 3,827.9 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Iron Dagger | 0 | 0 – 0.113 | 0 – 0.148 | — | 7% / 9% |  |  | 2,388.1 – 3,815.5 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Iron Dagger | 0 | 0 – 0.038 | 0 – 0.049 | — | 3% / 94% |  |  | 2,081.3 – 3,318.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Iron Dagger | 0.064 | 0.063 – 0.066 | 0.052 – 0.074 | 0.2 | 4% / 87% | 288,708 | 3,768.4 | 3,036.9 – 4,898.3 |  | 767.17 | Drowned Abyss |
| Drowned One | 95 | Stab | Iron Dagger | 0.02 | 0.02 – 0.021 | 0.017 – 0.024 | 0.1 | 2% / 94% | 318,698 | 4,159.9 | 3,352.2 – 5,276.3 |  | 838.75 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Iron Dagger | 0.076 | 0.074 – 0.079 | 0.061 – 0.088 | 0.3 | 5% / 91% | 235,413 | 3,072.8 | 2,476.3 – 3,971.9 |  | 694.73 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Iron Dagger | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.1 | 2% / 94% | 277,531 | 3,622.5 | 2,919.2 – 4,594.4 |  | 728.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Iron Dagger | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0 | 1% / 94% | 167,580 | 2,187.4 | 1,762.6 – 2,771.9 |  | 475.76 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Iron 2H Sword | 0.275 | 0.267 – 0.312 | 0.211 – 0.597 | 411.9 | 85% / 1% | 78 | 1 | 0.8 – 1.4 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Iron 2H Sword | 0.276 | 0.266 – 0.313 | 0.212 – 0.656 | 413.3 | 86% / 13% | 51 | 0.7 | 0.5 – 0.9 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Iron 2H Sword | 0.256 | 0.25 – 0.292 | 0.199 – 0.531 | 384.6 | 81% / 58% | 977 | 12.8 | 9.7 – 17.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Iron 2H Sword | 0.426 | 0.415 – 0.475 | 0.344 – 0.644 | 319.4 | 78% / 15% | 375 | 4.9 | 3.8 – 6.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Iron 2H Sword | 0.456 | 0.441 – 0.512 | 0.364 – 0.724 | 342 | 83% / 19% | 230 | 3 | 2.3 – 4.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Iron 2H Sword | 0.483 | 0.473 – 0.534 | 0.39 – 0.694 | 289.8 | 8% / 19% | 573 | 7.5 | 5.8 – 10 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Iron 2H Sword | 0.408 | 0.402 – 0.439 | 0.338 – 0.543 | 203.8 | 61% / 77% | 5,397 | 70.4 | 55.6 – 92.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Iron 2H Sword | 0.417 | 0.409 – 0.453 | 0.34 – 0.577 | 250 | 64% / 29% | 2,734 | 35.7 | 27.8 – 47 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Iron 2H Sword | 0.506 | 0.498 – 0.548 | 0.418 – 0.68 | 217 | 72% / 25% | 1,540 | 20.1 | 15.8 – 26.3 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Iron 2H Sword | 0.484 | 0.475 – 0.526 | 0.397 – 0.685 | 242 | 69% / 46% | 4,855 | 63.4 | 49.4 – 83.4 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Iron 2H Sword | 0.475 | 0.467 – 0.496 | 0.391 – 0.559 | 89 | 62% / 39% | 4,560 | 59.5 | 47.2 – 77 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Iron 2H Sword | 0.418 | 0.412 – 0.448 | 0.349 – 0.548 | 156.7 | 54% / 31% | 3,749 | 48.9 | 38.4 – 63.6 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Iron 2H Sword | 0.223 | 0.222 – 0.238 | 0.185 – 0.289 | 95.7 | 3% / 85% | 15,503 | 202.4 | 160.5 – 258.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Iron 2H Sword | 0.219 | 0.217 – 0.232 | 0.183 – 0.267 | 50.5 | 26% / 87% | 26,304 | 343.3 | 275.9 – 447.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Iron 2H Sword | 0.414 | 0.41 – 0.441 | 0.345 – 0.524 | 124.2 | 47% / 67% | 26,117 | 340.9 | 269.5 – 440.9 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Iron 2H Sword | 0.411 | 0.406 – 0.436 | 0.34 – 0.5 | 88.1 | 43% / 67% | 42,033 | 548.6 | 435.3 – 710.8 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Iron 2H Sword | 0.401 | 0.397 – 0.424 | 0.332 – 0.482 | 80.3 | 43% / 52% | 13,110 | 171.1 | 136.4 – 223.1 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Iron 2H Sword | 0.224 | 0.222 – 0.238 | 0.187 – 0.277 | 67.2 | 26% / 57% | 26,860 | 350.6 | 281.6 – 455.8 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Iron 2H Sword | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 10.2 | 15% / 9% | 41,720 | 544.6 | 439.9 – 701.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Iron 2H Sword | 0.332 | 0.329 – 0.351 | 0.276 – 0.395 | 52.4 | 33% / 74% | 56,629 | 739.2 | 594 – 963.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Iron 2H Sword | 0.116 | 0.116 – 0.123 | 0.096 – 0.139 | 19.4 | 13% / 9% | 46,357 | 605.1 | 489.8 – 782.8 |  | 0.09 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Iron 2H Sword | 0.113 | 0.113 – 0.12 | 0.094 – 0.136 | 24.3 | 13% / 9% | 57,039 | 744.5 | 599.9 – 964.5 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Iron 2H Sword | 0.3 | 0.297 – 0.317 | 0.249 – 0.367 | 75.1 | 32% / 76% | 40,235 | 525.2 | 419.9 – 685 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Iron 2H Sword | 0.287 | 0.284 – 0.302 | 0.237 – 0.336 | 37.4 | 28% / 78% | 74,084 | 967 | 776.3 – 1,268.1 |  | 15.6 | Stinging Nest |
| Carrion Crow | 36 | Slash | Iron 2H Sword | 0.31 | 0.308 – 0.327 | 0.257 – 0.365 | 38.8 | 3% / 79% | 52,678 | 687.6 | 551.9 – 901.1 |  | 23.49 | Toxic Bog |
| Creeper Vines | 36 | Slash | Iron 2H Sword | 0.093 | 0.093 – 0.099 | 0.077 – 0.112 | 20 | 11% / 91% | 60,347 | 787.7 | 637.2 – 1,010.2 |  | 22.55 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Iron 2H Sword | 0.152 | 0.151 – 0.16 | 0.126 – 0.179 | 18.2 | 16% / 68% | 39,662 | 517.7 | 418.9 – 679.2 |  | 1.11 | Murkwoods |
| Treant | 36 | Slash | Iron 2H Sword | 0.008 | 0.009 – 0.346 | 0.007 – 0.452 | 0.9 | 4% / 79% | 31,409 | 410 | 320.4 – 526.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Iron 2H Sword | 0.118 | 0.117 – 0.124 | 0.097 – 0.139 | 13.1 | 12% / 72% | 80,672 | 1,053 | 851.1 – 1,380.8 |  | 83.01 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Iron 2H Sword | 0.175 | 0.173 – 0.183 | 0.144 – 0.204 | 22.8 | 19% / 72% | 53,789 | 702.1 | 566.5 – 919.3 |  | 67.4 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Iron 2H Sword | 0.236 | 0.234 – 0.247 | 0.195 – 0.275 | 23.6 | 25% / 71% | 60,008 | 783.3 | 631.6 – 1,025.2 |  | 130.51 | Silted Oasis |
| Will O Wisp | 41 | Slash | Iron 2H Sword | 0.042 | 0.044 – 0.049 | 0.036 – 0.081 | 4.2 | 9% / 91% | 68,892 | 899.2 | 724.3 – 1,156.4 |  | 56.91 | Misty Thicket |
| Siltspinner | 42 | Slash | Iron 2H Sword | 0.278 | 0.275 – 0.291 | 0.229 – 0.324 | 26 | 28% / 82% | 82,493 | 1,076.8 | 866.9 – 1,407.3 |  | 200.74 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Iron 2H Sword | 0.109 | 0.107 – 0.114 | 0.089 – 0.127 | 10.9 | 12% / 73% | 75,783 | 989.2 | 799.3 – 1,295.1 |  | 148.39 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Iron 2H Sword | 0.073 | 0.072 – 0.076 | 0.06 – 0.086 | 8.1 | 8% / 92% | 66,826 | 872.3 | 704.2 – 1,120.5 |  | 71.05 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Iron 2H Sword | 0.274 | 0.272 – 0.287 | 0.226 – 0.321 | 31.6 | 27% / 81% | 57,254 | 747.3 | 600.8 – 977 |  | 36.44 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Iron 2H Sword | 0.12 | 0.119 – 0.126 | 0.099 – 0.141 | 11.3 | 13% / 73% | 50,484 | 659 | 532.6 – 863 |  | 24.24 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Iron 2H Sword | 0.252 | 0.25 – 0.264 | 0.208 – 0.294 | 25.2 | 25% / 82% | 63,646 | 830.8 | 669 – 1,085.7 |  | 68.55 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Iron 2H Sword | 0.061 | 0.061 – 0.064 | 0.05 – 0.072 | 5.6 | 7% / 92% | 129,888 | 1,695.4 | 1,368 – 2,179.8 |  | 286.97 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Iron 2H Sword | 0.132 | 0.13 – 0.137 | 0.107 – 0.153 | 4.8 | 2% / 86% | 80,606 | 1,052.1 | 848.8 – 1,371.9 |  | 174.01 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Iron 2H Sword | 0.171 | 0.169 – 0.178 | 0.139 – 0.199 | 9.7 | 18% / 84% | 88,637 | 1,157 | 934.4 – 1,510.8 |  | 191.82 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Iron 2H Sword | 0.122 | 0.12 – 0.127 | 0.1 – 0.142 | 13 | 13% / 74% | 72,330 | 944.1 | 763.1 – 1,238 |  | 149.84 | Green Mangroves |
| Sea Griffin | 45 | Slash | Iron 2H Sword | 0.209 | 0.207 – 0.219 | 0.172 – 0.245 | 17.4 | 21% / 83% | 94,314 | 1,231.1 | 996 – 1,608.2 |  | 245.65 | Sea Cliffside |
| Spitterfish | 45 | Slash | Iron 2H Sword | 0.143 | 0.149 – 0.165 | 0.123 – 0.269 | 17.1 | 25% / 83% | 100,299 | 1,309.2 | 1,056.5 – 1,710.3 |  | 237.6 | Crescent Lake |
| Toxic Moth | 45 | Slash | Iron 2H Sword | 0.054 | 0.053 – 0.057 | 0.044 – 0.064 | 4.7 | 6% / 92% | 73,968 | 965.5 | 778.9 – 1,241.5 |  | 113.28 | Toxic Bog |
| Oak Treant | 46 | Slash | Iron 2H Sword | 0 | 0 – 0.185 | 0 – 0.244 | — | 24% / 75% |  |  | 467.5 – 771.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Iron 2H Sword | 0.234 | 0.231 – 0.244 | 0.191 – 0.272 | 18.5 | 24% / 83% | 60,928 | 795.3 | 643.6 – 1,036.9 |  | 47.45 | Murkwoods |
| Silt Scuttler | 47 | Slash | Iron 2H Sword | 0.131 | 0.129 – 0.136 | 0.107 – 0.152 | 10.3 | 15% / 76% | 76,307 | 996 | 804.6 – 1,303.6 |  | 203.38 | Silted Oasis |
| Sailfish | 48 | Slash | Iron 2H Sword | 0.06 | 0.063 – 0.07 | 0.052 – 0.114 | 6.5 | 11% / 75% | 98,092 | 1,280.4 | 1,032.4 – 1,674.5 |  | 247.81 | Crescent Lake |
| Plaguewing | 50 | Slash | Iron 2H Sword | 0.184 | 0.182 – 0.192 | 0.15 – 0.215 | 13.2 | 19% / 86% | 99,742 | 1,301.9 | 1,052.3 – 1,697.6 |  | 235.36 | Toxic Bog |
| Spirit Stag | 50 | Slash | Iron 2H Sword | 0.054 | 0.056 – 0.062 | 0.047 – 0.099 | 4.4 | 1% / 77% | 72,250 | 943.1 | 759.7 – 1,233.7 |  | 144.35 | Misty Thicket |
| Wolf | 50 | Slash | Iron 2H Sword | 0.099 | 0.097 – 0.103 | 0.081 – 0.115 | 8.2 | 11% / 76% | 73,615 | 960.9 | 775.8 – 1,256.1 |  | 124.19 | Towering Divide |
| Nightfang Fish | 51 | Slash | Iron 2H Sword | 0.051 | 0.052 – 0.058 | 0.044 – 0.092 | 4.6 | 9% / 78% | 116,492 | 1,520.5 | 1,224.9 – 1,989.4 |  | 322.34 | Crescent Lake |
| Wyvern | 51 | Slash | Iron 2H Sword | 0.123 | 0.12 – 0.128 | 0.1 – 0.142 | 5.7 | 14% / 8% | 84,434 | 1,102.1 | 889.3 – 1,441.6 |  | 194.42 | Dragon's Pass |
| Harpy | 52 | Slash | Iron 2H Sword | 0.202 | 0.199 – 0.21 | 0.165 – 0.235 | 13.4 | 21% / 85% | 105,512 | 1,377.2 | 1,113.3 – 1,797.9 |  | 243.59 | Towering Divide |
| Silt Mosquito | 52 | Slash | Iron 2H Sword | 0.129 | 0.128 – 0.136 | 0.106 – 0.152 | 13.9 | 13% / 85% | 137,984 | 1,801.1 | 1,456 – 2,351 |  | 384.07 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Iron 2H Sword | 0.08 | 0.079 – 0.084 | 0.065 – 0.094 | 5.2 | 9% / 79% | 85,789 | 1,119.8 | 903.4 – 1,464.9 |  | 181.37 | Murkwoods |
| Sea Pelican | 53 | Slash | Iron 2H Sword | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 2 | 3% / 79% | 111,361 | 1,453.6 | 1,171.9 – 1,898.4 |  | 332.99 | Sea Cliffside |
| Culfish | 54 | Slash | Iron 2H Sword | 0.029 | 0.03 – 0.033 | 0.025 – 0.05 | 2.5 | 6% / 92% | 136,350 | 1,779.7 | 1,433.2 – 2,289.4 |  | 384.88 | Crescent Lake |
| Gas Ball | 54 | Slash | Iron 2H Sword | 0.042 | 0.042 – 0.044 | 0.034 – 0.049 | 6.3 | 5% / 93% | 159,643 | 2,083.8 | 1,681.6 – 2,678.8 |  | 471.47 | Blackstone Basin |
| Willow Treant | 54 | Slash | Iron 2H Sword | 0 | 0 – 0.063 | 0 – 0.083 | — | 1% / 92% |  |  | 854.5 – 1,359.4 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Iron 2H Sword | 0.082 | 0.081 – 0.085 | 0.066 – 0.095 | 5.2 | 9% / 78% | 109,425 | 1,428.3 | 1,152.3 – 1,868.5 |  | 296.74 | Towering Divide |
| Green Dragon | 55 | Slash | Iron 2H Sword | 0.115 | 0.113 – 0.119 | 0.093 – 0.133 | 4.7 | 13% / 87% | 132,773 | 1,733 | 1,398 – 2,259.5 |  | 392.26 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Iron 2H Sword | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 2.7 | 6% / 93% | 93,949 | 1,226.3 | 988.8 – 1,577.4 |  | 223.1 | Murkwoods |
| SeaGullwing | 56 | Slash | Iron 2H Sword | 0.13 | 0.128 – 0.135 | 0.105 – 0.151 | 8.1 | 14% / 86% | 138,183 | 1,803.7 | 1,456.2 – 2,349.9 |  | 411.82 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Iron 2H Sword | 0.054 | 0.056 – 0.063 | 0.047 – 0.101 | 4.2 | 11% / 8% | 111,254 | 1,452.2 | 1,169.6 – 1,899.4 |  | 324.05 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Iron 2H Sword | 0.121 | 0.119 – 0.126 | 0.099 – 0.141 | 6.4 | 14% / 87% | 125,976 | 1,644.3 | 1,327 – 2,143.6 |  | 376.8 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Iron 2H Sword | 0 | 0 – 0.103 | 0 – 0.136 | — | 14% / 82% |  |  | 1,386.9 – 2,299.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Iron 2H Sword | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 1.3 | 5% / 93% | 146,295 | 1,909.5 | 1,539.2 – 2,456.9 |  | 453.16 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Iron 2H Sword | 0.093 | 0.092 – 0.098 | 0.076 – 0.109 | 4.6 | 11% / 83% | 95,115 | 1,241.5 | 1,001.5 – 1,620.9 |  | 257.33 | Desert Plains |
| Stone Elemental | 60 | Slash | Iron 2H Sword | 0 | 0 – 0.162 | 0 – 0.213 | — | 21% / 87% |  |  | 1,034.8 – 1,671.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Iron 2H Sword | 0 | 0 – 0.09 | 0 – 0.119 | — | 13% / 8% |  |  | 1,180.6 – 1,958 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Iron 2H Sword | 0 | 0 – 0.04 | 0 – 0.053 | — | 7% / 93% |  |  | 1,638.3 – 2,609.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Iron 2H Sword | 0.054 | 0.056 – 0.061 | 0.047 – 0.083 | 2.7 | 1% / 82% | 143,080 | 1,867.6 | 1,504.5 – 2,438 |  | 443.04 | Mausoleum |
| Phantasm Orb | 62 | Slash | Iron 2H Sword | 0.026 | 0.027 – 0.03 | 0.023 – 0.039 | 1.3 | 5% / 93% | 165,760 | 2,163.6 | 1,743.3 – 2,783.6 |  | 514.44 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Iron 2H Sword | 0.096 | 0.1 – 0.109 | 0.083 – 0.151 | 4.7 | 16% / 87% | 127,954 | 1,670.1 | 1,345.5 – 2,175.9 |  | 393.9 | Mausoleum |
| Sea Pegasus | 62 | Slash | Iron 2H Sword | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 1.8 | 5% / 93% | 152,282 | 1,987.7 | 1,602.4 – 2,556.7 |  | 472.26 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Iron 2H Sword | 0.029 | 0.029 – 0.031 | 0.024 – 0.034 | 0.8 | 5% / 85% | 120,834 | 1,577.2 | 1,271.2 – 2,050.9 |  | 349.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Iron 2H Sword | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 1.9 | 5% / 84% | 167,104 | 2,181.2 | 1,758.4 – 2,848 |  | 517.26 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Iron 2H Sword | 0.022 | 0.023 – 0.025 | 0.019 – 0.033 | 1 | 4% / 93% | 171,079 | 2,233.1 | 1,799.3 – 2,869.6 |  | 531.6 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Iron 2H Sword | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 2.9 | 7% / 81% | 146,950 | 1,918.1 | 1,546.7 – 2,506.6 |  | 447.54 | Towering Divide |
| Blue Dragon | 65 | Slash | Iron 2H Sword | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 2.9 | 1% / 89% | 167,836 | 2,190.7 | 1,766.5 – 2,848.7 |  | 520.69 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Iron 2H Sword | 0.104 | 0.102 – 0.108 | 0.085 – 0.121 | 4.5 | 12% / 89% | 173,064 | 2,259 | 1,822.2 – 2,939.1 |  | 537.15 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Iron 2H Sword | 0 | 0 – 0.111 | 0 – 0.146 | — | 16% / 89% |  |  | 1,657 – 2,659.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Iron 2H Sword | 0.103 | 0.101 – 0.107 | 0.084 – 0.119 | 4.2 | 12% / 89% | 163,996 | 2,140.6 | 1,726.6 – 2,779.9 |  | 508.31 | Desert Plains |
| Young Black Dragon | 66 | Slash | Iron 2H Sword | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 3.8 | 11% / 88% | 172,572 | 2,252.5 | 1,816.7 – 2,934.9 |  | 534.14 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Iron 2H Sword | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 1.4 | 5% / 84% | 153,802 | 2,007.5 | 1,618.2 – 2,620.8 |  | 475.54 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Iron 2H Sword | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.9 | 4% / 93% | 148,475 | 1,938 | 1,562 – 2,485.1 |  | 459.87 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Iron 2H Sword | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 1.2 | 5% / 84% | 187,110 | 2,442.3 | 1,968.6 – 3,188 |  | 580.48 | Desert Plains |
| Sea Drake | 70 | Slash | Iron 2H Sword | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.5 | 3% / 83% | 170,463 | 2,225 | 1,793.2 – 2,904.3 |  | 528.68 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Iron 2H Sword | 0 | 0 – 0.085 | 0 – 0.113 | — | 14% / 85% |  |  | 1,533.2 – 2,543.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Iron 2H Sword | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 2 | 8% / 84% | 158,596 | 2,070.1 | 1,668.9 – 2,702.9 |  | 492.55 | Glowing Depths |
| Glowsquid | 72 | Slash | Iron 2H Sword | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.8 | 4% / 93% | 161,281 | 2,105.2 | 1,696.7 – 2,697.6 |  | 500.46 | Glowing Depths |
| Glowing Eel | 73 | Slash | Iron 2H Sword | 0.07 | 0.069 – 0.072 | 0.057 – 0.081 | 2.2 | 1% / 85% | 169,119 | 2,207.5 | 1,779.8 – 2,881.6 |  | 525.22 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Iron 2H Sword | 0.021 | 0.02 – 0.022 | 0.017 – 0.024 | 0.6 | 3% / 93% | 162,733 | 2,124.1 | 1,711.9 – 2,720.7 |  | 504.63 | Glowing Depths |
| Sand Drake | 73 | Slash | Iron 2H Sword | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 1.3 | 6% / 86% | 217,318 | 2,836.6 | 2,286.5 – 3,689.9 |  | 660.09 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Iron 2H Sword | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 0.5 | 3% / 93% | 165,781 | 2,163.9 | 1,743.9 – 2,770.6 |  | 515.57 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Iron 2H Sword | 0 | 0 – 0.049 | 0 – 0.064 | — | 12% / 87% |  |  | 1,388.1 – 2,263.8 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Iron 2H Sword | 0.018 | 0.018 – 0.018 | 0.015 – 0.021 | 0.5 | 3% / 94% | 196,063 | 2,559.2 | 2,062.5 – 3,270.6 |  | 600.42 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Iron 2H Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 2% / 94% | 168,419 | 2,198.3 | 1,771.5 – 2,803.2 |  | 523.07 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Iron 2H Sword | 0.052 | 0.051 – 0.054 | 0.042 – 0.061 | 1.2 | 8% / 9% | 200,569 | 2,618 | 2,110.2 – 3,384.4 |  | 615.72 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Iron 2H Sword | 0.076 | 0.074 – 0.079 | 0.061 – 0.088 | 2.8 | 1% / 9% | 206,444 | 2,694.7 | 2,172.8 – 3,478.3 |  | 639.64 | Windy Plains |
| Sand Sentinel | 77 | Slash | Iron 2H Sword | 0.013 | 0.013 – 0.015 | 0.011 – 0.018 | 0.4 | 3% / 94% | 216,188 | 2,821.8 | 2,273.9 – 3,604.2 |  | 645.17 | Sea of Sand |
| Wind Elemental | 78 | Slash | Iron 2H Sword | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 2% / 94% | 290,175 | 3,787.6 | 3,052.3 – 4,836.5 |  | 825.87 | Windy Plains |
| Baby Wurm | 79 | Slash | Iron 2H Sword | 0 | 0 – 0.049 | 0 – 0.064 | — | 12% / 87% |  |  | 2,369.3 – 3,882.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Iron 2H Sword | 0.015 | 0.016 – 0.017 | 0.013 – 0.021 | 0.5 | 3% / 93% | 196,296 | 2,562.2 | 2,064.7 – 3,275.4 |  | 600.11 | Dreary Barrens |
| Nightwing | 79 | Slash | Iron 2H Sword | 0 | 0 – 0.104 | 0 – 0.137 | 0 | 17% / 9% | 181,191 | 2,365 | 1,901 – 3,060.8 |  | 558.33 | Dreary Barrens |
| Vampire | 79 | Slash | Iron 2H Sword | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 1.1 | 5% / 86% | 175,065 | 2,285.1 | 1,841.8 – 2,971.9 |  | 538.79 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Iron 2H Sword | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.3 | 3% / 94% | 248,829 | 3,247.9 | 2,617.4 – 4,145 |  | 717.46 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Iron 2H Sword | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 1.1 | 9% / 9% | 214,300 | 2,797.2 | 2,254.6 – 3,616.5 |  | 628.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Iron 2H Sword | 0.028 | 0.027 – 0.029 | 0.022 – 0.032 | 0.6 | 5% / 92% | 258,918 | 3,379.6 | 2,723.7 – 4,348.9 |  | 752.6 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Iron 2H Sword | 0 | 0 – 0.102 | 0 – 0.134 | — | 17% / 9% |  |  | 2,296.8 – 3,685.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Iron 2H Sword | 0.012 | 0.012 – 0.013 | 0.01 – 0.015 | 0.2 | 2% / 94% | 138,667 | 1,810 | 1,458.6 – 2,309.3 |  | 416.25 | Moonscarred Crater |
| Zephyr | 81 | Slash | Iron 2H Sword | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 0.8 | 5% / 9% | 260,591 | 3,401.4 | 2,741.4 – 4,399 |  | 772.53 | Windy Plains |
| Elder Vampire | 82 | Slash | Iron 2H Sword | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.7 | 4% / 86% | 266,297 | 3,475.9 | 2,801.4 – 4,519.4 |  | 758.26 | Dreary Barrens |
| Scar Golem | 82 | Slash | Iron 2H Sword | 0 | 0 – 0.054 | 0 – 0.071 | — | 11% / 87% |  |  | 1,991.8 – 3,246.1 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Iron 2H Sword | 0.037 | 0.037 – 0.039 | 0.03 – 0.043 | 0.8 | 7% / 87% | 236,137 | 3,082.2 | 2,484.2 – 4,007.9 |  | 656.91 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Iron 2H Sword | 0 | 0 – 0.02 | 0 – 0.026 | — | 6% / 88% |  |  | 2,435.2 – 3,938.9 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Iron 2H Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 264,852 | 3,457 | 2,785.8 – 4,401.2 |  | 733.71 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Iron 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.017 | 0.4 | 3% / 94% | 246,079 | 3,212 | 2,588.3 – 4,102.3 |  | 702.34 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Iron 2H Sword | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 94% | 318,504 | 4,157.4 | 3,350.2 – 5,302 |  | 869.42 | Windy Plains |
| Black Dragon | 85 | Slash | Iron 2H Sword | 0.037 | 0.036 – 0.039 | 0.03 – 0.043 | 0.8 | 6% / 91% | 245,834 | 3,208.8 | 2,586.2 – 4,142.1 |  | 683.53 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Iron 2H Sword | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.7 | 6% / 91% | 295,753 | 3,860.4 | 3,111.3 – 4,984.7 |  | 839.07 | Windy Plains |
| Blood Imp | 86 | Slash | Iron 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 3% / 88% | 231,777 | 3,025.3 | 2,438.1 – 3,932.7 |  | 697.27 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Iron 2H Sword | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 2% / 94% | 267,172 | 3,487.3 | 2,810.3 – 4,445.2 |  | 725.49 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Iron 2H Sword | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.6 | 6% / 88% | 245,618 | 3,206 | 2,583.8 – 4,168.2 |  | 672.76 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Iron 2H Sword | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 3% / 87% | 260,920 | 3,405.7 | 2,744.6 – 4,427 |  | 728.76 | Bloodlands |
| Emerald Dragon | 88 | Slash | Iron 2H Sword | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.5 | 6% / 91% | 253,604 | 3,310.2 | 2,667.8 – 4,262.4 |  | 696 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Iron 2H Sword | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.2 | 3% / 88% | 266,319 | 3,476.2 | 2,801.3 – 4,518.5 |  | 725.93 | Bloodlands |
| Drowned Crewman | 89 | Slash | Iron 2H Sword | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.4 | 4% / 87% | 278,574 | 3,636.2 | 2,930.3 – 4,726.8 |  | 751.25 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Iron 2H Sword | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.6 | 7% / 91% | 272,287 | 3,554.1 | 2,864.4 – 4,573.4 |  | 746.88 | Bloodlands |
| Blood Summoner | 90 | Slash | Iron 2H Sword | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 2% / 94% | 293,394 | 3,829.6 | 3,086.1 – 4,878.1 |  | 788.38 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Iron 2H Sword | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.8 | 9% / 9% | 261,771 | 3,416.8 | 2,753.9 – 4,418.6 |  | 704.21 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Iron 2H Sword | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.1 | 5% / 92% | 247,473 | 3,230.2 | 2,603 – 4,157 |  | 678.02 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Iron 2H Sword | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 3% / 94% | 295,006 | 3,850.6 | 3,103.1 – 4,910.6 |  | 775.32 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Iron 2H Sword | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.3 | 4% / 87% | 290,298 | 3,789.2 | 3,053.7 – 4,925.6 |  | 768.65 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Iron 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.1 | 4% / 94% | 257,428 | 3,360.2 | 2,707.8 – 4,273.1 |  | 722.97 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Iron 2H Sword | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 5% / 88% | 295,066 | 3,851.4 | 3,103.8 – 5,006.7 |  | 777.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Iron 2H Sword | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.8 | 7% / 91% | 353,706 | 4,616.8 | 3,721 – 5,940.8 |  | 902.87 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Iron 2H Sword | 0 | 0 – 0.029 | 0 – 0.038 | — | 8% / 89% |  |  | 2,305.6 – 3,708.4 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Iron 2H Sword | 0 | 0 – 0.022 | 0 – 0.029 | — | 6% / 88% |  |  | 2,513.6 – 4,051.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Iron 2H Sword | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.2 | 5% / 91% | 237,596 | 3,101.3 | 2,499.2 – 3,991 |  | 661.92 | Storm Valley |
| Storm Elemental | 92 | Slash | Iron 2H Sword | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 94% | 222,279 | 2,901.3 | 2,338.1 – 3,694.5 |  | 658.83 | Storm Valley |
| Storm Fang | 92 | Slash | Iron 2H Sword | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 3% / 88% | 288,063 | 3,760 | 3,030.1 – 4,887.6 |  | 802.02 | Storm Valley |
| Storm Lynx | 92 | Slash | Iron 2H Sword | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.7 | 6% / 91% | 268,624 | 3,506.3 | 2,825.9 – 4,511.8 |  | 755.14 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Iron 2H Sword | 0.037 | 0.037 – 0.039 | 0.03 – 0.043 | 0.7 | 7% / 91% | 315,848 | 4,122.7 | 3,322.7 – 5,305 |  | 803.28 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Iron 2H Sword | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 0.5 | 5% / 89% | 256,201 | 3,344.1 | 2,695.1 – 4,346.6 |  | 645.25 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Iron 2H Sword | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.3 | 3% / 88% | 256,056 | 3,342.2 | 2,693.4 – 4,344.6 |  | 722.64 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Iron 2H Sword | 0 | 0 – 0.053 | 0 – 0.069 | — | 11% / 91% |  |  | 2,426.3 – 3,866.4 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Iron 2H Sword | 0 | 0 – 0.017 | 0 – 0.023 | — | 4% / 94% |  |  | 2,595.7 – 4,138.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Iron 2H Sword | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 2% / 94% | 337,451 | 4,404.7 | 3,549.5 – 5,607.1 |  | 842.17 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Iron 2H Sword | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.3 | 5% / 88% | 232,537 | 3,035.2 | 2,446 – 3,945.4 |  | 645.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.046 | 0 – 0.06 | — | 1% / 88% |  |  | 2,402 – 3,883.7 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.061 | 0 – 0.08 | — | 13% / 91% |  |  | 2,449.6 – 3,903.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Iron 2H Sword | 0 | 0 – 0.016 | 0 – 0.021 | — | 4% / 94% |  |  | 2,100.4 – 3,349.1 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Iron 2H Sword | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 3% / 88% | 297,150 | 3,878.6 | 3,125.6 – 5,041.3 |  | 783.97 | Drowned Abyss |
| Drowned One | 95 | Slash | Iron 2H Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 94% | 321,828 | 4,200.7 | 3,385.1 – 5,346.6 |  | 841.23 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Iron 2H Sword | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 0.5 | 7% / 91% | 241,475 | 3,151.9 | 2,540.2 – 4,056 |  | 707.71 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Iron 2H Sword | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 2% / 94% | 280,234 | 3,657.8 | 2,947.6 – 4,654.9 |  | 730.52 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Iron 2H Sword | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 2% / 94% | 169,325 | 2,210.2 | 1,781 – 2,808.6 |  | 478.31 | Kraken's Domain (dungeon) |

### Mốc 30

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Steel Spear | 0.979 | 0.939 – 1.117 | 0.745 – 2.538 | 440.4 | 89% / 6% | 45 | 0.2 | 0.1 – 0.3 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Steel Spear | 1 | 0.96 – 1.148 | 0.758 – 2.744 | 450 | 89% / 8% | 28 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Steel Spear | 0.938 | 0.903 – 1.069 | 0.717 – 2.258 | 422.2 | 86% / 45% | 715 | 3.2 | 2.4 – 4.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Steel Spear | 1.649 | 1.603 – 1.861 | 1.287 – 2.744 | 370.9 | 85% / 9% | 174 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Steel Spear | 1.708 | 1.659 – 1.927 | 1.325 – 3.021 | 384.4 | 88% / 11% | 76 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Steel Spear | 1.923 | 1.862 – 2.144 | 1.529 – 2.817 | 346.1 | 82% / 11% | 227 | 1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Steel Spear | 1.853 | 1.808 – 2.039 | 1.5 – 2.598 | 277.9 | 77% / 7% | 3,760 | 17 | 13.2 – 22.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Steel Spear | 1.714 | 1.674 – 1.895 | 1.387 – 2.517 | 308.6 | 7% / 18% | 1,234 | 5.6 | 4.3 – 7.6 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Steel Spear | 2.002 | 1.961 – 2.184 | 1.631 – 2.87 | 257.4 | 75% / 15% | 715 | 3.2 | 2.5 – 4.3 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Steel Spear | 2.08 | 2.029 – 2.3 | 1.682 – 3.071 | 311.9 | 79% / 28% | 1,970 | 8.9 | 6.9 – 12.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Steel Spear | 2.08 | 2.054 – 2.201 | 1.728 – 2.511 | 117 | 62% / 24% | 2,179 | 9.8 | 7.8 – 12.7 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Steel Spear | 2.241 | 2.197 – 2.437 | 1.829 – 3.042 | 252.1 | 78% / 19% | 1,667 | 7.5 | 5.9 – 9.9 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Steel Spear | 1.475 | 1.461 – 1.59 | 1.227 – 2.055 | 189.6 | 55% / 82% | 11,702 | 52.9 | 41.5 – 69 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Steel Spear | 1.429 | 1.413 – 1.508 | 1.185 – 1.751 | 98.9 | 42% / 84% | 21,589 | 97.5 | 77.4 – 125.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Steel Spear | 2.338 | 2.297 – 2.52 | 1.937 – 3.027 | 210.4 | 69% / 5% | 14,589 | 65.9 | 52 – 86 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Steel Spear | 2.291 | 2.258 – 2.445 | 1.908 – 2.887 | 147.3 | 6% / 48% | 23,597 | 106.6 | 84.2 – 138.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Steel Spear | 2.419 | 2.382 – 2.569 | 2.014 – 2.972 | 145.2 | 66% / 31% | 6,439 | 29.1 | 23 – 37.7 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Steel Spear | 1.612 | 1.591 – 1.722 | 1.341 – 2.068 | 145 | 48% / 36% | 13,647 | 61.7 | 48.8 – 80 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Steel Spear | 0.755 | 0.747 – 0.79 | 0.623 – 0.881 | 22.6 | 24% / 88% | 36,513 | 165 | 133.1 – 214.7 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Steel Spear | 1.7 | 1.681 – 1.798 | 1.406 – 2.041 | 80.5 | 4% / 59% | 37,808 | 170.8 | 136.1 – 222.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Steel Spear | 0.925 | 0.92 – 0.981 | 0.766 – 1.105 | 46.2 | 25% / 88% | 40,129 | 181.3 | 145.6 – 234.8 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Steel Spear | 0.886 | 0.879 – 0.94 | 0.739 – 1.072 | 57 | 25% / 88% | 49,067 | 221.7 | 178.2 – 287.1 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Steel Spear | 1.479 | 1.47 – 1.577 | 1.229 – 1.888 | 111 | 39% / 63% | 27,930 | 126.2 | 99.7 – 162.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Steel Spear | 2.215 | 2.179 – 2.317 | 1.827 – 2.615 | 86.7 | 51% / 68% | 53,054 | 239.7 | 190.3 – 310.9 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Steel Spear | 2.034 | 2.009 – 2.136 | 1.685 – 2.408 | 76.3 | 47% / 69% | 38,609 | 174.4 | 139.4 – 227.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Steel Spear | 0.732 | 0.728 – 0.778 | 0.612 – 0.881 | 47 | 21% / 9% | 53,153 | 240.2 | 192.9 – 310.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Steel Spear | 1.25 | 1.238 – 1.314 | 1.035 – 1.471 | 45 | 3% / 51% | 26,074 | 117.8 | 94.6 – 154.2 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Steel Spear | 0.323 | 0.357 – 2.362 | 0.289 – 3.039 | 11.6 | 64% / 69% | 23,842 | 107.7 | 80.9 – 137.9 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Steel Spear | 0.956 | 0.95 – 1.007 | 0.791 – 1.134 | 31.9 | 23% / 57% | 56,718 | 256.3 | 206 – 336 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Steel Spear | 0.876 | 0.87 – 0.924 | 0.726 – 1.042 | 34.3 | 21% / 58% | 38,467 | 173.8 | 139.6 – 228.2 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Steel Spear | 1.251 | 1.24 – 1.316 | 1.035 – 1.466 | 37.5 | 3% / 56% | 42,229 | 190.8 | 153.2 – 250.2 |  | 1.85 | Silted Oasis |
| Will O Wisp | 41 | Stab | Steel Spear | 0.321 | 0.334 – 0.37 | 0.276 – 0.682 | 9.6 | 17% / 9% | 62,712 | 283.4 | 228.8 – 364.1 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Steel Spear | 1.512 | 1.498 – 1.591 | 1.252 – 1.773 | 42.5 | 34% / 73% | 64,481 | 291.3 | 233.9 – 381.3 |  | 7.78 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Steel Spear | 1.407 | 1.394 – 1.48 | 1.165 – 1.65 | 42.2 | 35% / 60% | 54,561 | 246.5 | 197.9 – 322.6 |  | 0.58 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Steel Spear | 0.601 | 0.596 – 0.63 | 0.495 – 0.703 | 20 | 16% / 9% | 60,482 | 273.3 | 221.1 – 351.4 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Steel Spear | 1.465 | 1.451 – 1.541 | 1.216 – 1.733 | 50.7 | 33% / 72% | 44,494 | 201 | 161.5 – 262.2 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Steel Spear | 0.974 | 0.965 – 1.023 | 0.806 – 1.139 | 27.4 | 24% / 59% | 36,588 | 165.3 | 133.1 – 216.1 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Steel Spear | 1.378 | 1.365 – 1.45 | 1.141 – 1.616 | 41.3 | 31% / 73% | 50,113 | 226.4 | 181.8 – 296.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Steel Spear | 0.442 | 0.437 – 0.463 | 0.362 – 0.518 | 12.1 | 12% / 91% | 118,656 | 536.1 | 433.2 – 688.5 |  | 9.54 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Steel Spear | 0.791 | 0.778 – 0.822 | 0.644 – 0.917 | 8.7 | 23% / 79% | 66,804 | 301.8 | 243.7 – 394.6 |  | 2.29 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Steel Spear | 1.45 | 1.436 – 1.521 | 1.198 – 1.692 | 24.6 | 33% / 78% | 72,268 | 326.5 | 263 – 427.2 |  | 2.75 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Steel Spear | 1.501 | 1.487 – 1.576 | 1.244 – 1.767 | 48.2 | 37% / 6% | 52,305 | 236.3 | 189.8 – 308.8 |  | 1.71 | Green Mangroves |
| Sea Griffin | 45 | Stab | Steel Spear | 1.693 | 1.678 – 1.782 | 1.402 – 1.994 | 42.3 | 39% / 75% | 75,083 | 339.2 | 272.4 – 444 |  | 18.05 | Sea Cliffside |
| Spitterfish | 45 | Stab | Steel Spear | 0.69 | 0.723 – 0.8 | 0.597 – 1.475 | 24.8 | 31% / 74% | 80,504 | 363.7 | 291.6 – 475.4 |  | 8.13 | Crescent Lake |
| Toxic Moth | 45 | Stab | Steel Spear | 0.462 | 0.456 – 0.483 | 0.379 – 0.541 | 11.9 | 12% / 91% | 67,661 | 305.7 | 247.1 – 392.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Steel Spear | 0.007 | 0.008 – 0.991 | 0.006 – 1.305 | 0.2 | 29% / 63% | 35,829 | 161.9 | 129.1 – 209.2 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Steel Spear | 1.608 | 1.589 – 1.678 | 1.325 – 1.866 | 38.1 | 36% / 75% | 48,745 | 220.2 | 176.8 – 288.7 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Steel Spear | 0.678 | 0.67 – 0.709 | 0.557 – 0.794 | 16.1 | 17% / 64% | 58,416 | 263.9 | 213.5 – 346.6 |  | 20.92 | Silted Oasis |
| Sailfish | 48 | Stab | Steel Spear | 0.7 | 0.731 – 0.812 | 0.605 – 1.431 | 22.5 | 33% / 63% | 74,234 | 335.4 | 268.9 – 438.3 |  | 15.84 | Crescent Lake |
| Plaguewing | 50 | Stab | Steel Spear | 0.996 | 0.985 – 1.042 | 0.821 – 1.164 | 21.4 | 22% / 79% | 83,142 | 375.7 | 303.5 – 492.2 |  | 9.14 | Toxic Bog |
| Spirit Stag | 50 | Stab | Steel Spear | 0.412 | 0.428 – 0.474 | 0.354 – 0.825 | 10 | 19% / 66% | 56,524 | 255.4 | 206.3 – 333.5 |  | 1.16 | Misty Thicket |
| Wolf | 50 | Stab | Steel Spear | 1.284 | 1.273 – 1.347 | 1.058 – 1.502 | 32.1 | 32% / 64% | 55,961 | 252.8 | 203.2 – 331.6 |  | 0.03 | Towering Divide |
| Nightfang Fish | 51 | Stab | Steel Spear | 0.383 | 0.4 – 0.442 | 0.33 – 0.766 | 10.4 | 17% / 67% | 92,063 | 416 | 336.1 – 543.2 |  | 53.46 | Crescent Lake |
| Wyvern | 51 | Stab | Steel Spear | 0.504 | 0.497 – 0.526 | 0.41 – 0.586 | 7 | 13% / 7% | 68,103 | 307.7 | 248.4 – 402.4 |  | 7.19 | Dragon's Pass |
| Harpy | 52 | Stab | Steel Spear | 1.411 | 1.396 – 1.474 | 1.163 – 1.645 | 28.2 | 32% / 78% | 86,746 | 391.9 | 315.4 – 512.7 |  | 7.93 | Towering Divide |
| Silt Mosquito | 52 | Stab | Steel Spear | 0.658 | 0.653 – 0.691 | 0.544 – 0.77 | 21.1 | 15% / 78% | 114,579 | 517.7 | 418.4 – 678.3 |  | 65.27 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Steel Spear | 0.698 | 0.688 – 0.727 | 0.569 – 0.81 | 13.7 | 17% / 69% | 68,532 | 309.6 | 250.3 – 406.2 |  | 3.22 | Murkwoods |
| Sea Pelican | 53 | Stab | Steel Spear | 0.132 | 0.13 – 0.138 | 0.108 – 0.155 | 3 | 3% / 68% | 89,317 | 403.6 | 325.4 – 527.4 |  | 68 | Sea Cliffside |
| Culfish | 54 | Stab | Steel Spear | 0.219 | 0.227 – 0.253 | 0.189 – 0.43 | 5.6 | 11% / 92% | 126,579 | 571.9 | 461 – 735.3 |  | 81.66 | Crescent Lake |
| Gas Ball | 54 | Stab | Steel Spear | 0.289 | 0.288 – 0.306 | 0.239 – 0.345 | 13 | 8% / 92% | 147,772 | 667.7 | 539.6 – 853.9 |  | 109.6 | Blackstone Basin |
| Willow Treant | 54 | Stab | Steel Spear | 0 | 0 – 0.543 | 0 – 0.718 | — | 18% / 92% |  |  | 273.8 – 434.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Steel Spear | 1.097 | 1.083 – 1.145 | 0.902 – 1.282 | 21 | 27% / 68% | 86,718 | 391.8 | 316.7 – 513.4 |  | 39.85 | Towering Divide |
| Green Dragon | 55 | Stab | Steel Spear | 1.015 | 1 – 1.058 | 0.828 – 1.179 | 12.3 | 24% / 82% | 113,494 | 512.8 | 414.4 – 669.7 |  | 80.48 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Steel Spear | 0.334 | 0.329 – 0.348 | 0.271 – 0.388 | 5.9 | 9% / 92% | 87,419 | 395 | 318.7 – 507.8 |  | 14.04 | Murkwoods |
| SeaGullwing | 56 | Stab | Steel Spear | 0.92 | 0.908 – 0.96 | 0.752 – 1.07 | 17.3 | 21% / 79% | 116,176 | 524.9 | 424.7 – 689 |  | 85.48 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Steel Spear | 0.253 | 0.261 – 0.289 | 0.218 – 0.53 | 5.8 | 12% / 71% | 91,259 | 412.3 | 332.4 – 539.3 |  | 63.87 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Steel Spear | 1.062 | 1.047 – 1.107 | 0.868 – 1.235 | 16.8 | 25% / 82% | 107,498 | 485.7 | 392.9 – 634.5 |  | 80.32 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Steel Spear | 0 | 0 – 0.557 | 0 – 0.737 | — | 17% / 74% |  |  | 400.7 – 663.1 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Steel Spear | 0.327 | 0.321 – 0.339 | 0.266 – 0.38 | 3.7 | 1% / 92% | 136,473 | 616.6 | 497.3 – 793 |  | 125.84 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Steel Spear | 0.389 | 0.383 – 0.406 | 0.316 – 0.453 | 5.7 | 1% / 75% | 80,053 | 361.7 | 291.9 – 473.1 |  | 36.74 | Desert Plains |
| Stone Elemental | 60 | Stab | Steel Spear | 0 | 0 – 1.378 | 0 – 1.815 | — | 39% / 82% |  |  | 307 – 504.7 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Steel Spear | 0.006 | 0.006 – 1.157 | 0.005 – 1.524 | 0.1 | 36% / 71% | 97,187 | 439.1 | 352.5 – 569.4 |  | 65.02 | Mausoleum |
| Spiky Slug | 61 | Stab | Steel Spear | 0.004 | 0.005 – 0.354 | 0.004 – 0.47 | 0.1 | 12% / 93% | 152,544 | 689.2 | 554 – 880.6 |  | 140.45 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Steel Spear | 0.26 | 0.269 – 0.298 | 0.224 – 0.44 | 3.8 | 11% / 74% | 120,167 | 543 | 437.2 – 710 |  | 108.85 | Mausoleum |
| Phantasm Orb | 62 | Stab | Steel Spear | 0.18 | 0.186 – 0.205 | 0.155 – 0.292 | 2.6 | 8% / 92% | 155,335 | 701.8 | 565.3 – 902.8 |  | 146.89 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Steel Spear | 0.489 | 0.507 – 0.559 | 0.421 – 0.854 | 7.2 | 19% / 82% | 110,633 | 499.9 | 403.2 – 652.7 |  | 95.58 | Mausoleum |
| Sea Pegasus | 62 | Stab | Steel Spear | 0.267 | 0.263 – 0.278 | 0.217 – 0.31 | 4 | 8% / 92% | 142,672 | 644.6 | 519.9 – 829 |  | 137.99 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Steel Spear | 0.289 | 0.283 – 0.299 | 0.234 – 0.335 | 2.4 | 1% / 79% | 104,485 | 472.1 | 380.6 – 616.7 |  | 71.46 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Steel Spear | 0.382 | 0.377 – 0.399 | 0.311 – 0.445 | 5.1 | 1% / 77% | 142,555 | 644.1 | 519.6 – 842.7 |  | 131.82 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Steel Spear | 0.182 | 0.188 – 0.208 | 0.157 – 0.298 | 2.6 | 8% / 92% | 160,650 | 725.9 | 584.6 – 933.7 |  | 157.11 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Steel Spear | 0.819 | 0.806 – 0.854 | 0.668 – 0.951 | 12.3 | 22% / 73% | 122,206 | 552.2 | 446.2 – 723.6 |  | 100.88 | Towering Divide |
| Blue Dragon | 65 | Stab | Steel Spear | 0.743 | 0.73 – 0.772 | 0.605 – 0.862 | 7.9 | 19% / 85% | 147,661 | 667.2 | 538.6 – 871.2 |  | 139.36 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Steel Spear | 0.578 | 0.57 – 0.603 | 0.471 – 0.672 | 7.4 | 14% / 84% | 151,911 | 686.4 | 554 – 896.2 |  | 148.92 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Steel Spear | 0 | 0 – 0.986 | 0 – 1.304 | — | 29% / 85% |  |  | 505.1 – 827.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Steel Spear | 0.573 | 0.565 – 0.598 | 0.466 – 0.666 | 7 | 14% / 85% | 144,460 | 652.7 | 526.8 – 852.2 |  | 133.21 | Desert Plains |
| Young Black Dragon | 66 | Stab | Steel Spear | 0.819 | 0.807 – 0.854 | 0.667 – 0.953 | 10.1 | 21% / 84% | 150,822 | 681.5 | 550.5 – 889.9 |  | 165.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Steel Spear | 0.558 | 0.548 – 0.58 | 0.454 – 0.647 | 6.3 | 16% / 77% | 131,950 | 596.2 | 481.1 – 779.7 |  | 146.86 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Steel Spear | 0.224 | 0.22 – 0.233 | 0.182 – 0.26 | 2.5 | 7% / 93% | 139,988 | 632.5 | 510 – 813.6 |  | 131.48 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Steel Spear | 0.536 | 0.527 – 0.558 | 0.436 – 0.622 | 5.6 | 15% / 78% | 161,578 | 730 | 589.1 – 955 |  | 172.22 | Desert Plains |
| Sea Drake | 70 | Stab | Steel Spear | 0.351 | 0.344 – 0.363 | 0.285 – 0.407 | 2.6 | 11% / 76% | 145,927 | 659.3 | 531.6 – 861.5 |  | 155.28 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Steel Spear | 0 | 0 – 0.392 | 0 – 0.516 | — | 13% / 79% |  |  | 463.1 – 768.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Steel Spear | 0.298 | 0.293 – 0.311 | 0.242 – 0.346 | 3.2 | 8% / 77% | 136,708 | 617.7 | 498.1 – 807.4 |  | 136.78 | Glowing Depths |
| Glowsquid | 72 | Stab | Steel Spear | 0.207 | 0.203 – 0.215 | 0.168 – 0.24 | 2.1 | 7% / 93% | 152,323 | 688.2 | 554.9 – 885.4 |  | 145.44 | Glowing Depths |
| Glowing Eel | 73 | Stab | Steel Spear | 0.302 | 0.297 – 0.314 | 0.245 – 0.35 | 2.9 | 9% / 78% | 146,619 | 662.5 | 534.2 – 865.7 |  | 151.64 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Steel Spear | 0.198 | 0.194 – 0.205 | 0.16 – 0.229 | 1.8 | 6% / 93% | 153,846 | 695.1 | 560.4 – 894.3 |  | 148.6 | Glowing Depths |
| Sand Drake | 73 | Stab | Steel Spear | 0.22 | 0.216 – 0.229 | 0.178 – 0.255 | 2.2 | 6% / 8% | 190,600 | 861.2 | 694.3 – 1,124.8 |  | 260.45 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Steel Spear | 0.177 | 0.173 – 0.183 | 0.144 – 0.205 | 1.3 | 6% / 93% | 156,908 | 709 | 571.5 – 912.2 |  | 154.7 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Steel Spear | 0 | 0 – 0.237 | 0 – 0.311 | — | 11% / 82% |  |  | 427.2 – 710 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Steel Spear | 0.139 | 0.136 – 0.144 | 0.113 – 0.162 | 1.3 | 5% / 93% | 185,732 | 839.2 | 676.4 – 1,077.1 |  | 240.9 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Steel Spear | 0.097 | 0.095 – 0.1 | 0.079 – 0.112 | 0.2 | 4% / 93% | 159,838 | 722.2 | 582 – 924.1 |  | 160.25 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Steel Spear | 0.503 | 0.494 – 0.523 | 0.409 – 0.584 | 3.5 | 15% / 87% | 180,434 | 815.2 | 657.5 – 1,062 |  | 216.35 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Steel Spear | 0.555 | 0.547 – 0.579 | 0.451 – 0.644 | 6.2 | 15% / 87% | 185,053 | 836.1 | 674.7 – 1,090 |  | 193.94 | Windy Plains |
| Sand Sentinel | 77 | Stab | Steel Spear | 0.095 | 0.097 – 0.106 | 0.082 – 0.138 | 0.9 | 4% / 93% | 205,152 | 926.9 | 746.9 – 1,188.7 |  | 316.39 | Sea of Sand |
| Wind Elemental | 78 | Stab | Steel Spear | 0.092 | 0.09 – 0.095 | 0.074 – 0.106 | 0.7 | 3% / 93% | 275,492 | 1,244.7 | 1,003.2 – 1,595.8 |  | 484.17 | Windy Plains |
| Baby Wurm | 79 | Stab | Steel Spear | 0 | 0 – 0.237 | 0 – 0.311 | — | 11% / 82% |  |  | 729.1 – 1,212 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Steel Spear | 0.112 | 0.115 – 0.124 | 0.096 – 0.164 | 1.1 | 5% / 93% | 186,432 | 842.4 | 678.7 – 1,081.5 |  | 244.55 | Dreary Barrens |
| Nightwing | 79 | Stab | Steel Spear | 0.083 | 0.091 – 0.646 | 0.073 – 0.849 | 0.8 | 21% / 86% | 162,972 | 736.4 | 592.1 – 957.5 |  | 188.23 | Dreary Barrens |
| Vampire | 79 | Stab | Steel Spear | 0.29 | 0.285 – 0.302 | 0.236 – 0.337 | 3 | 9% / 8% | 154,156 | 696.5 | 561.6 – 910.3 |  | 183.82 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Steel Spear | 0.105 | 0.102 – 0.108 | 0.085 – 0.121 | 0.6 | 4% / 93% | 236,589 | 1,069 | 861.5 – 1,369.4 |  | 406.3 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Steel Spear | 0.321 | 0.315 – 0.333 | 0.261 – 0.373 | 1.9 | 1% / 87% | 193,943 | 876.3 | 706.5 – 1,140.3 |  | 315.1 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Steel Spear | 0.158 | 0.155 – 0.164 | 0.128 – 0.183 | 0.9 | 5% / 9% | 240,011 | 1,084.4 | 874 – 1,402.2 |  | 402.01 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Steel Spear | 0.022 | 0.025 – 0.786 | 0.02 – 1.031 | 0.2 | 25% / 86% | 205,373 | 927.9 | 745.9 – 1,206.1 |  | 253.9 | Dreary Barrens |
| Moongazer | 81 | Stab | Steel Spear | 0.091 | 0.092 – 0.1 | 0.079 – 0.117 | 0.6 | 4% / 93% | 117,274 | 529.9 | 427 – 678.5 |  | 78.35 | Moonscarred Crater |
| Zephyr | 81 | Stab | Steel Spear | 0.309 | 0.303 – 0.32 | 0.251 – 0.358 | 2.2 | 9% / 88% | 236,636 | 1,069.2 | 862 – 1,391.6 |  | 367.46 | Windy Plains |
| Elder Vampire | 82 | Stab | Steel Spear | 0.257 | 0.251 – 0.266 | 0.208 – 0.298 | 1.9 | 8% / 81% | 235,771 | 1,065.3 | 858.8 – 1,391.2 |  | 410.68 | Dreary Barrens |
| Scar Golem | 82 | Stab | Steel Spear | 0 | 0 – 0.255 | 0 – 0.335 | — | 1% / 82% |  |  | 616.1 – 1,023.6 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Steel Spear | 0.164 | 0.16 – 0.17 | 0.133 – 0.19 | 1.1 | 6% / 82% | 211,269 | 954.6 | 769.4 – 1,246 |  | 380.86 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Steel Spear | 0 | 0 – 0.325 | 0 – 0.423 | — | 17% / 84% |  |  | 760.1 – 1,263.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Steel Spear | 0.063 | 0.063 – 0.067 | 0.053 – 0.076 | 0.2 | 3% / 94% | 252,550 | 1,141.1 | 919.5 – 1,457 |  | 458.67 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Steel Spear | 0.111 | 0.114 – 0.123 | 0.096 – 0.158 | 1 | 5% / 93% | 234,269 | 1,058.5 | 852.9 – 1,357.4 |  | 410.33 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Steel Spear | 0.068 | 0.066 – 0.07 | 0.055 – 0.078 | 0.4 | 3% / 93% | 303,402 | 1,370.8 | 1,104.8 – 1,754.5 |  | 557.47 | Windy Plains |
| Black Dragon | 85 | Stab | Steel Spear | 0.37 | 0.363 – 0.384 | 0.301 – 0.43 | 2.2 | 12% / 88% | 224,362 | 1,013.7 | 817.3 – 1,319.5 |  | 403.19 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Steel Spear | 0.196 | 0.192 – 0.203 | 0.159 – 0.227 | 1.1 | 6% / 88% | 269,464 | 1,217.5 | 981.4 – 1,583.5 |  | 471.76 | Windy Plains |
| Blood Imp | 86 | Stab | Steel Spear | 0.161 | 0.158 – 0.167 | 0.131 – 0.187 | 1 | 6% / 83% | 208,530 | 942.2 | 759.4 – 1,229.9 |  | 309.97 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Steel Spear | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.6 | 4% / 93% | 254,805 | 1,151.3 | 927.9 – 1,472.4 |  | 469.65 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Steel Spear | 0.138 | 0.135 – 0.143 | 0.112 – 0.16 | 0.8 | 5% / 83% | 221,195 | 999.4 | 805.5 – 1,304.5 |  | 404.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Steel Spear | 0.275 | 0.269 – 0.284 | 0.223 – 0.319 | 1.4 | 1% / 83% | 234,586 | 1,059.9 | 854.4 – 1,383.7 |  | 421.51 | Bloodlands |
| Emerald Dragon | 88 | Stab | Steel Spear | 0.322 | 0.315 – 0.333 | 0.261 – 0.373 | 1.7 | 11% / 89% | 232,390 | 1,050 | 846.4 – 1,364 |  | 422.51 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Steel Spear | 0.254 | 0.249 – 0.263 | 0.206 – 0.295 | 1.2 | 1% / 83% | 240,041 | 1,084.6 | 874.2 – 1,415.7 |  | 441.37 | Bloodlands |
| Drowned Crewman | 89 | Stab | Steel Spear | 0.323 | 0.317 – 0.335 | 0.262 – 0.375 | 1.9 | 12% / 82% | 248,863 | 1,124.4 | 906.5 – 1,468.4 |  | 459.29 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Steel Spear | 0.232 | 0.227 – 0.24 | 0.188 – 0.269 | 1.1 | 8% / 89% | 249,544 | 1,127.5 | 908.8 – 1,464.7 |  | 454.62 | Bloodlands |
| Blood Summoner | 90 | Stab | Steel Spear | 0.082 | 0.08 – 0.084 | 0.066 – 0.095 | 0.4 | 4% / 94% | 280,332 | 1,266.6 | 1,020.8 – 1,618.4 |  | 519.8 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Steel Spear | 0.368 | 0.361 – 0.382 | 0.299 – 0.427 | 2 | 13% / 87% | 238,398 | 1,077.1 | 868.4 – 1,401.8 |  | 439.99 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Steel Spear | 0.252 | 0.246 – 0.261 | 0.204 – 0.292 | 0.3 | 1% / 9% | 228,473 | 1,032.3 | 831.9 – 1,335.6 |  | 416.51 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Steel Spear | 0.093 | 0.091 – 0.096 | 0.075 – 0.107 | 0.5 | 4% / 93% | 281,917 | 1,273.8 | 1,026.6 – 1,630.1 |  | 526.77 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Steel Spear | 0.303 | 0.297 – 0.314 | 0.246 – 0.352 | 1.6 | 12% / 82% | 260,194 | 1,175.6 | 947.7 – 1,535 |  | 484.94 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Steel Spear | 0.137 | 0.134 – 0.142 | 0.111 – 0.159 | 0.3 | 7% / 94% | 246,230 | 1,112.5 | 896.6 – 1,418.4 |  | 442.31 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Steel Spear | 0.133 | 0.13 – 0.137 | 0.108 – 0.154 | 0.7 | 5% / 83% | 265,923 | 1,201.5 | 968.4 – 1,568.3 |  | 495.99 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Steel Spear | 0.232 | 0.227 – 0.24 | 0.188 – 0.269 | 1.4 | 8% / 89% | 325,138 | 1,469.1 | 1,184.2 – 1,904.2 |  | 609.48 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Steel Spear | 0 | 0 – 0.139 | 0 – 0.183 | — | 7% / 86% |  |  | 730.2 – 1,209.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Steel Spear | 0 | 0 – 0.101 | 0 – 0.132 | — | 5% / 84% |  |  | 789.8 – 1,313.1 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Steel Spear | 0.28 | 0.274 – 0.29 | 0.227 – 0.325 | 0.6 | 1% / 89% | 218,956 | 989.3 | 797.3 – 1,279.6 |  | 393.02 | Storm Valley |
| Storm Elemental | 92 | Stab | Steel Spear | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 0.4 | 3% / 94% | 212,586 | 960.5 | 774.1 – 1,226.8 |  | 340.53 | Storm Valley |
| Storm Fang | 92 | Stab | Steel Spear | 0.142 | 0.139 – 0.147 | 0.115 – 0.164 | 0.9 | 5% / 84% | 261,498 | 1,181.5 | 952.3 – 1,541.8 |  | 471.6 | Storm Valley |
| Storm Lynx | 92 | Stab | Steel Spear | 0.321 | 0.315 – 0.333 | 0.261 – 0.373 | 2.1 | 1% / 89% | 247,113 | 1,116.5 | 900.1 – 1,444.6 |  | 438.96 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Steel Spear | 0.298 | 0.291 – 0.308 | 0.242 – 0.345 | 1.7 | 1% / 89% | 290,094 | 1,310.7 | 1,056.6 – 1,702.2 |  | 543.65 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Steel Spear | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 0.7 | 5% / 85% | 232,991 | 1,052.7 | 848.4 – 1,373.6 |  | 437 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Steel Spear | 0.255 | 0.25 – 0.264 | 0.207 – 0.296 | 1.6 | 9% / 84% | 231,854 | 1,047.6 | 844.5 – 1,367.8 |  | 410.67 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Steel Spear | 0 | 0 – 0.519 | 0 – 0.681 | — | 2% / 89% |  |  | 770.5 – 1,238.1 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Steel Spear | 0 | 0 – 0.142 | 0 – 0.187 | — | 7% / 93% |  |  | 859.4 – 1,369.8 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Steel Spear | 0.071 | 0.07 – 0.074 | 0.058 – 0.082 | 0.4 | 3% / 94% | 323,020 | 1,459.5 | 1,176.2 – 1,863.3 |  | 605.26 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Steel Spear | 0.11 | 0.108 – 0.114 | 0.089 – 0.128 | 0.4 | 4% / 84% | 211,402 | 955.2 | 769.8 – 1,246.1 |  | 382.6 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Steel Spear | 0 | 0 – 0.224 | 0 – 0.294 | — | 1% / 84% |  |  | 752.1 – 1,249.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Steel Spear | 0 | 0 – 0.39 | 0 – 0.512 | — | 15% / 88% |  |  | 777.8 – 1,251.1 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Steel Spear | 0 | 0 – 0.13 | 0 – 0.171 | — | 7% / 93% |  |  | 696 – 1,109.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Steel Spear | 0.226 | 0.222 – 0.234 | 0.184 – 0.263 | 0.8 | 9% / 84% | 269,932 | 1,219.6 | 983 – 1,592 |  | 502.93 | Drowned Abyss |
| Drowned One | 95 | Stab | Steel Spear | 0.072 | 0.07 – 0.074 | 0.058 – 0.083 | 0.3 | 3% / 94% | 308,184 | 1,392.5 | 1,122.2 – 1,777.3 |  | 575.91 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Steel Spear | 0.271 | 0.265 – 0.281 | 0.22 – 0.314 | 1.1 | 1% / 89% | 222,259 | 1,004.2 | 809.4 – 1,301.6 |  | 363.52 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Steel Spear | 0.071 | 0.069 – 0.073 | 0.057 – 0.082 | 0.2 | 3% / 94% | 268,482 | 1,213.1 | 977.6 – 1,548 |  | 502.54 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Steel Spear | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0 | 3% / 94% | 162,359 | 733.6 | 591.1 – 934.3 |  | 289.35 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Steel Spear | 0.292 | 0.281 – 0.333 | 0.222 – 0.756 | 437.4 | 88% / 6% | 45 | 0.2 | 0.1 – 0.3 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Steel Spear | 0.3 | 0.288 – 0.344 | 0.227 – 0.822 | 449.5 | 89% / 8% | 28 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Steel Spear | 0.28 | 0.271 – 0.318 | 0.214 – 0.675 | 419.3 | 85% / 45% | 719 | 3.2 | 2.5 – 4.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Steel Spear | 0.487 | 0.473 – 0.551 | 0.382 – 0.819 | 365.3 | 83% / 9% | 176 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Steel Spear | 0.51 | 0.496 – 0.577 | 0.395 – 0.901 | 382.2 | 87% / 11% | 77 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Steel Spear | 0.587 | 0.569 – 0.656 | 0.464 – 0.859 | 352.1 | 84% / 11% | 225 | 1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Steel Spear | 0.532 | 0.521 – 0.583 | 0.432 – 0.747 | 266.2 | 72% / 7% | 3,822 | 17.3 | 13.4 – 22.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Steel Spear | 0.532 | 0.518 – 0.59 | 0.43 – 0.781 | 319.4 | 74% / 18% | 1,214 | 5.5 | 4.2 – 7.5 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Steel Spear | 0.627 | 0.613 – 0.687 | 0.509 – 0.9 | 268.9 | 79% / 15% | 704 | 3.2 | 2.5 – 4.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Steel Spear | 0.618 | 0.603 – 0.683 | 0.5 – 0.912 | 308.8 | 78% / 28% | 1,979 | 8.9 | 6.9 – 12.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Steel Spear | 0.71 | 0.699 – 0.752 | 0.589 – 0.858 | 133.1 | 72% / 24% | 2,138 | 9.7 | 7.6 – 12.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Steel Spear | 0.597 | 0.588 – 0.647 | 0.492 – 0.812 | 223.9 | 67% / 19% | 1,731 | 7.8 | 6.2 – 10.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Steel Spear | 0.373 | 0.368 – 0.403 | 0.312 – 0.516 | 159.9 | 45% / 82% | 12,141 | 54.9 | 43 – 71.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Steel Spear | 0.4 | 0.395 – 0.422 | 0.332 – 0.49 | 92.2 | 39% / 84% | 21,752 | 98.3 | 77.9 – 126.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Steel Spear | 0.651 | 0.64 – 0.701 | 0.542 – 0.845 | 195.4 | 62% / 5% | 14,873 | 67.2 | 52.9 – 87.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Steel Spear | 0.675 | 0.664 – 0.72 | 0.561 – 0.85 | 144.6 | 59% / 48% | 23,674 | 107 | 84.6 – 138.8 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Steel Spear | 0.661 | 0.653 – 0.702 | 0.549 – 0.811 | 132.2 | 59% / 31% | 6,539 | 29.6 | 23.4 – 38.3 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Steel Spear | 0.398 | 0.397 – 0.425 | 0.332 – 0.511 | 119.5 | 38% / 36% | 14,064 | 63.5 | 50.2 – 82.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Steel Spear | 0.212 | 0.209 – 0.222 | 0.175 – 0.247 | 21.2 | 22% / 88% | 36,568 | 165.2 | 133.5 – 215.1 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Steel Spear | 0.617 | 0.609 – 0.65 | 0.51 – 0.743 | 97.3 | 49% / 59% | 37,101 | 167.6 | 133 – 216 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Steel Spear | 0.22 | 0.219 – 0.233 | 0.182 – 0.264 | 36.7 | 2% / 88% | 40,540 | 183.2 | 147.1 – 237.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Steel Spear | 0.211 | 0.21 – 0.225 | 0.176 – 0.255 | 45.3 | 2% / 88% | 49,687 | 224.5 | 180.3 – 290.7 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Steel Spear | 0.528 | 0.522 – 0.564 | 0.439 – 0.675 | 132 | 47% / 63% | 27,254 | 123.1 | 97.4 – 159.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Steel Spear | 0.545 | 0.538 – 0.573 | 0.452 – 0.643 | 71.1 | 41% / 68% | 53,979 | 243.9 | 195.4 – 317.6 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Steel Spear | 0.589 | 0.581 – 0.619 | 0.488 – 0.696 | 73.6 | 45% / 69% | 38,725 | 175 | 140 – 228.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Steel Spear | 0.175 | 0.174 – 0.185 | 0.145 – 0.21 | 37.5 | 16% / 9% | 53,700 | 242.6 | 194.8 – 314.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Steel Spear | 0.3 | 0.297 – 0.315 | 0.248 – 0.352 | 36 | 24% / 51% | 26,326 | 119 | 95.5 – 156.1 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Steel Spear | 0.086 | 0.095 – 0.632 | 0.077 – 0.815 | 10.3 | 57% / 69% | 23,874 | 107.9 | 81.6 – 138.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Steel Spear | 0.228 | 0.227 – 0.24 | 0.189 – 0.27 | 25.3 | 18% / 57% | 57,108 | 258 | 207.8 – 337.5 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Steel Spear | 0.334 | 0.333 – 0.353 | 0.277 – 0.397 | 43.6 | 27% / 58% | 38,089 | 172.1 | 138.2 – 225.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Steel Spear | 0.459 | 0.455 – 0.483 | 0.38 – 0.539 | 45.9 | 38% / 56% | 41,852 | 189.1 | 151.9 – 247.4 |  | 1.83 | Silted Oasis |
| Will O Wisp | 41 | Slash | Steel Spear | 0.076 | 0.079 – 0.087 | 0.065 – 0.162 | 7.6 | 13% / 9% | 62,845 | 283.9 | 229.1 – 364.9 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Steel Spear | 0.541 | 0.536 – 0.568 | 0.449 – 0.634 | 50.7 | 41% / 73% | 63,918 | 288.8 | 232 – 376.7 |  | 7.72 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Steel Spear | 0.215 | 0.213 – 0.226 | 0.178 – 0.252 | 21.5 | 17% / 60% | 55,765 | 252 | 203.5 – 330.1 |  | 0.59 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Steel Spear | 0.142 | 0.141 – 0.149 | 0.117 – 0.167 | 15.8 | 13% / 9% | 60,750 | 274.5 | 222 – 352.5 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Steel Spear | 0.526 | 0.521 – 0.553 | 0.438 – 0.62 | 60.7 | 4% / 72% | 44,015 | 198.9 | 159.9 – 258.1 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Steel Spear | 0.234 | 0.232 – 0.245 | 0.193 – 0.273 | 21.9 | 19% / 59% | 36,799 | 166.3 | 134.3 – 217.8 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Steel Spear | 0.495 | 0.491 – 0.52 | 0.411 – 0.58 | 49.5 | 38% / 73% | 49,676 | 224.4 | 180.3 – 293 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Steel Spear | 0.124 | 0.123 – 0.13 | 0.102 – 0.145 | 11.3 | 11% / 91% | 118,749 | 536.5 | 433.6 – 689.1 |  | 9.55 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Steel Spear | 0.298 | 0.293 – 0.31 | 0.243 – 0.345 | 10.9 | 29% / 79% | 66,651 | 301.1 | 243.3 – 394.3 |  | 2.29 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Steel Spear | 0.346 | 0.342 – 0.362 | 0.285 – 0.405 | 19.6 | 26% / 78% | 72,649 | 328.2 | 265.6 – 430.4 |  | 2.76 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Steel Spear | 0.235 | 0.233 – 0.247 | 0.195 – 0.276 | 25.2 | 19% / 6% | 53,598 | 242.2 | 195 – 316.8 |  | 1.75 | Green Mangroves |
| Sea Griffin | 45 | Slash | Steel Spear | 0.408 | 0.406 – 0.43 | 0.338 – 0.481 | 34 | 31% / 75% | 75,746 | 342.2 | 275 – 449.4 |  | 18.21 | Sea Cliffside |
| Spitterfish | 45 | Slash | Steel Spear | 0.249 | 0.262 – 0.289 | 0.216 – 0.529 | 29.9 | 37% / 74% | 80,072 | 361.8 | 289.5 – 472.4 |  | 8.08 | Crescent Lake |
| Toxic Moth | 45 | Slash | Steel Spear | 0.108 | 0.107 – 0.113 | 0.089 – 0.127 | 9.3 | 9% / 91% | 67,842 | 306.5 | 247.5 – 393.9 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Steel Spear | 0.003 | 0.003 – 0.363 | 0.002 – 0.476 | 0.2 | 35% / 63% | 35,828 | 161.9 | 127.8 – 208.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Steel Spear | 0.467 | 0.462 – 0.488 | 0.385 – 0.543 | 36.9 | 35% / 75% | 48,806 | 220.5 | 177.1 – 289.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Steel Spear | 0.262 | 0.26 – 0.275 | 0.216 – 0.306 | 20.7 | 21% / 64% | 58,135 | 262.7 | 212.3 – 344.2 |  | 20.82 | Silted Oasis |
| Sailfish | 48 | Slash | Steel Spear | 0.107 | 0.112 – 0.124 | 0.092 – 0.221 | 11.4 | 16% / 63% | 75,090 | 339.3 | 274.2 – 443.1 |  | 16.02 | Crescent Lake |
| Plaguewing | 50 | Slash | Steel Spear | 0.372 | 0.368 – 0.39 | 0.307 – 0.434 | 26.6 | 28% / 79% | 82,687 | 373.6 | 300.8 – 488.4 |  | 9.09 | Toxic Bog |
| Spirit Stag | 50 | Slash | Steel Spear | 0.098 | 0.102 – 0.113 | 0.084 – 0.197 | 7.9 | 15% / 66% | 56,646 | 255.9 | 206.5 – 334.6 |  | 1.17 | Misty Thicket |
| Wolf | 50 | Slash | Steel Spear | 0.197 | 0.195 – 0.206 | 0.162 – 0.231 | 16.4 | 16% / 64% | 56,886 | 257 | 207.9 – 337.5 |  | 0.03 | Towering Divide |
| Nightfang Fish | 51 | Slash | Steel Spear | 0.091 | 0.095 – 0.105 | 0.079 – 0.183 | 8.3 | 14% / 67% | 92,268 | 416.9 | 336.4 – 545 |  | 53.58 | Crescent Lake |
| Wyvern | 51 | Slash | Steel Spear | 0.252 | 0.248 – 0.262 | 0.205 – 0.292 | 11.6 | 21% / 7% | 67,779 | 306.2 | 247.5 – 401.2 |  | 7.16 | Dragon's Pass |
| Harpy | 52 | Slash | Steel Spear | 0.41 | 0.406 – 0.429 | 0.338 – 0.478 | 27.3 | 31% / 78% | 86,826 | 392.3 | 315.8 – 512.9 |  | 7.94 | Towering Divide |
| Silt Mosquito | 52 | Slash | Steel Spear | 0.256 | 0.254 – 0.269 | 0.212 – 0.299 | 27.4 | 19% / 78% | 113,831 | 514.3 | 413.9 – 672.4 |  | 64.85 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Steel Spear | 0.166 | 0.163 – 0.173 | 0.135 – 0.193 | 10.8 | 13% / 69% | 68,733 | 310.6 | 250.9 – 406.6 |  | 3.23 | Murkwoods |
| Sea Pelican | 53 | Slash | Steel Spear | 0.055 | 0.054 – 0.058 | 0.045 – 0.065 | 4.1 | 5% / 68% | 89,210 | 403.1 | 325.1 – 527.2 |  | 67.92 | Sea Cliffside |
| Culfish | 54 | Slash | Steel Spear | 0.052 | 0.054 – 0.06 | 0.045 – 0.102 | 4.5 | 8% / 92% | 126,733 | 572.6 | 461.3 – 736.4 |  | 81.76 | Crescent Lake |
| Gas Ball | 54 | Slash | Steel Spear | 0.082 | 0.081 – 0.086 | 0.068 – 0.097 | 12.2 | 8% / 92% | 147,890 | 668.2 | 540 – 855.1 |  | 109.69 | Blackstone Basin |
| Willow Treant | 54 | Slash | Steel Spear | 0 | 0 – 0.129 | 0 – 0.17 | — | 14% / 92% |  |  | 274.3 – 435.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Steel Spear | 0.166 | 0.164 – 0.173 | 0.136 – 0.193 | 10.6 | 14% / 68% | 87,661 | 396.1 | 320 – 518.5 |  | 40.29 | Towering Divide |
| Green Dragon | 55 | Slash | Steel Spear | 0.242 | 0.238 – 0.252 | 0.197 – 0.281 | 9.8 | 19% / 82% | 113,793 | 514.1 | 415.2 – 671.8 |  | 80.69 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Steel Spear | 0.094 | 0.093 – 0.098 | 0.076 – 0.109 | 5.5 | 9% / 92% | 87,452 | 395.1 | 318.8 – 508 |  | 14.05 | Murkwoods |
| SeaGullwing | 56 | Slash | Steel Spear | 0.271 | 0.267 – 0.282 | 0.221 – 0.315 | 16.9 | 21% / 79% | 116,216 | 525.1 | 424.8 – 689.3 |  | 85.51 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Steel Spear | 0.1 | 0.103 – 0.114 | 0.086 – 0.208 | 7.7 | 16% / 71% | 91,088 | 411.6 | 332.1 – 538.1 |  | 63.75 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Steel Spear | 0.255 | 0.251 – 0.266 | 0.208 – 0.296 | 13.4 | 2% / 82% | 107,872 | 487.4 | 394 – 636.6 |  | 80.6 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Steel Spear | 0 | 0 – 0.212 | 0 – 0.281 | — | 21% / 74% |  |  | 399.7 – 660.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Steel Spear | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 2.9 | 8% / 92% | 136,585 | 617.1 | 497.6 – 793.8 |  | 125.94 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Steel Spear | 0.197 | 0.194 – 0.205 | 0.16 – 0.228 | 9.7 | 17% / 75% | 79,730 | 360.2 | 290.9 – 471.3 |  | 36.59 | Desert Plains |
| Stone Elemental | 60 | Slash | Steel Spear | 0 | 0 – 0.333 | 0 – 0.439 | — | 31% / 82% |  |  | 308.2 – 507.9 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Steel Spear | 0.001 | 0.001 – 0.188 | 0.001 – 0.248 | 0.1 | 19% / 71% | 97,192 | 439.1 | 353 – 573.2 |  | 65.02 | Mausoleum |
| Spiky Slug | 61 | Slash | Steel Spear | 0.001 | 0.001 – 0.084 | 0.001 – 0.111 | 0.1 | 1% / 93% | 152,546 | 689.2 | 554 – 882 |  | 140.45 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Steel Spear | 0.103 | 0.106 – 0.118 | 0.088 – 0.174 | 5 | 14% / 74% | 120,017 | 542.3 | 436.9 – 709.4 |  | 108.72 | Mausoleum |
| Phantasm Orb | 62 | Slash | Steel Spear | 0.051 | 0.052 – 0.058 | 0.044 – 0.082 | 2.5 | 7% / 92% | 155,360 | 702 | 565.4 – 903 |  | 146.92 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Steel Spear | 0.182 | 0.189 – 0.208 | 0.157 – 0.318 | 9 | 24% / 82% | 110,433 | 499 | 402.8 – 651.6 |  | 95.41 | Mausoleum |
| Sea Pegasus | 62 | Slash | Steel Spear | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 3.8 | 7% / 92% | 142,708 | 644.8 | 520 – 829.3 |  | 138.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Steel Spear | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 1.9 | 8% / 79% | 104,539 | 472.3 | 380.8 – 616.8 |  | 71.5 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Steel Spear | 0.09 | 0.089 – 0.094 | 0.073 – 0.105 | 4 | 8% / 77% | 142,713 | 644.8 | 520.1 – 843.3 |  | 131.96 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Steel Spear | 0.043 | 0.044 – 0.049 | 0.037 – 0.07 | 2 | 6% / 92% | 160,742 | 726.3 | 585 – 934.3 |  | 157.19 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Steel Spear | 0.121 | 0.119 – 0.126 | 0.098 – 0.141 | 6 | 11% / 73% | 122,994 | 555.7 | 448.4 – 726.9 |  | 101.53 | Towering Divide |
| Blue Dragon | 65 | Slash | Steel Spear | 0.176 | 0.173 – 0.183 | 0.143 – 0.204 | 6.2 | 15% / 85% | 147,913 | 668.3 | 539.3 – 872.2 |  | 139.59 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Steel Spear | 0.222 | 0.219 – 0.231 | 0.181 – 0.258 | 9.5 | 18% / 84% | 151,588 | 684.9 | 553.1 – 894.4 |  | 148.6 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Steel Spear | 0 | 0 – 0.238 | 0 – 0.314 | — | 23% / 85% |  |  | 506.3 – 832.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Steel Spear | 0.22 | 0.217 – 0.23 | 0.179 – 0.256 | 8.9 | 18% / 85% | 144,168 | 651.4 | 526 – 850.6 |  | 132.94 | Desert Plains |
| Young Black Dragon | 66 | Slash | Steel Spear | 0.194 | 0.192 – 0.203 | 0.158 – 0.226 | 8 | 16% / 84% | 151,151 | 682.9 | 551.4 – 892.4 |  | 165.45 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Steel Spear | 0.08 | 0.078 – 0.083 | 0.065 – 0.093 | 3 | 7% / 77% | 132,400 | 598.2 | 482.4 – 781.8 |  | 147.36 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Steel Spear | 0.052 | 0.052 – 0.055 | 0.043 – 0.061 | 2 | 5% / 93% | 140,066 | 632.9 | 510.2 – 814.2 |  | 131.56 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Steel Spear | 0.076 | 0.075 – 0.08 | 0.062 – 0.089 | 2.7 | 7% / 78% | 162,065 | 732.2 | 590.4 – 956.8 |  | 172.73 | Desert Plains |
| Sea Drake | 70 | Slash | Steel Spear | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 1.2 | 5% / 76% | 146,135 | 660.3 | 532.2 – 862.4 |  | 155.5 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Steel Spear | 0 | 0 – 0.187 | 0 – 0.245 | — | 21% / 79% |  |  | 461.9 – 765.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Steel Spear | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 4.3 | 11% / 77% | 136,559 | 617 | 497.7 – 807.1 |  | 136.63 | Glowing Depths |
| Glowsquid | 72 | Slash | Steel Spear | 0.049 | 0.048 – 0.051 | 0.039 – 0.056 | 1.6 | 5% / 93% | 152,396 | 688.6 | 555.1 – 885.9 |  | 145.51 | Glowing Depths |
| Glowing Eel | 73 | Slash | Steel Spear | 0.152 | 0.149 – 0.158 | 0.123 – 0.176 | 4.9 | 15% / 78% | 146,322 | 661.1 | 533.4 – 865 |  | 151.34 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Steel Spear | 0.046 | 0.045 – 0.048 | 0.037 – 0.054 | 1.4 | 5% / 93% | 153,908 | 695.4 | 560.5 – 894.7 |  | 148.66 | Glowing Depths |
| Sand Drake | 73 | Slash | Steel Spear | 0.089 | 0.087 – 0.093 | 0.072 – 0.103 | 2.9 | 9% / 8% | 190,452 | 860.5 | 693.9 – 1,124.6 |  | 260.25 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Steel Spear | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 1 | 5% / 93% | 156,953 | 709.1 | 571.6 – 912.5 |  | 154.74 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Steel Spear | 0 | 0 – 0.116 | 0 – 0.152 | — | 18% / 82% |  |  | 426.9 – 709.3 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Steel Spear | 0.039 | 0.038 – 0.041 | 0.032 – 0.046 | 1.2 | 4% / 93% | 185,746 | 839.2 | 676.5 – 1,077.2 |  | 240.91 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Steel Spear | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 3% / 93% | 159,847 | 722.2 | 582 – 924.1 |  | 160.26 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Steel Spear | 0.119 | 0.116 – 0.123 | 0.096 – 0.138 | 2.7 | 12% / 87% | 180,573 | 815.9 | 657.9 – 1,062.3 |  | 216.52 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Steel Spear | 0.165 | 0.162 – 0.172 | 0.134 – 0.191 | 6.2 | 14% / 87% | 185,066 | 836.2 | 674.8 – 1,090.2 |  | 193.96 | Windy Plains |
| Sand Sentinel | 77 | Slash | Steel Spear | 0.027 | 0.028 – 0.03 | 0.023 – 0.039 | 0.9 | 4% / 93% | 205,163 | 927 | 746.9 – 1,188.8 |  | 316.4 | Sea of Sand |
| Wind Elemental | 78 | Slash | Steel Spear | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.6 | 3% / 93% | 275,537 | 1,245 | 1,003.3 – 1,596 |  | 484.25 | Windy Plains |
| Baby Wurm | 79 | Slash | Steel Spear | 0 | 0 – 0.115 | 0 – 0.151 | — | 17% / 82% |  |  | 728.8 – 1,210.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Steel Spear | 0.032 | 0.032 – 0.035 | 0.027 – 0.046 | 1.1 | 5% / 93% | 186,445 | 842.4 | 678.8 – 1,081.6 |  | 244.57 | Dreary Barrens |
| Nightwing | 79 | Slash | Steel Spear | 0.03 | 0.033 – 0.232 | 0.026 – 0.304 | 1 | 25% / 86% | 162,945 | 736.2 | 592.1 – 957.5 |  | 188.2 | Dreary Barrens |
| Vampire | 79 | Slash | Steel Spear | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 2.3 | 7% / 8% | 154,256 | 697 | 561.9 – 910.5 |  | 183.94 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Steel Spear | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 0.6 | 4% / 93% | 236,598 | 1,069 | 861.5 – 1,369.4 |  | 406.31 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Steel Spear | 0.125 | 0.122 – 0.13 | 0.102 – 0.145 | 2.5 | 13% / 87% | 193,830 | 875.8 | 706.1 – 1,140.1 |  | 314.91 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Steel Spear | 0.064 | 0.063 – 0.067 | 0.052 – 0.075 | 1.3 | 7% / 9% | 239,928 | 1,084.1 | 873.8 – 1,401.3 |  | 401.87 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Steel Spear | 0.006 | 0.007 – 0.227 | 0.006 – 0.298 | 0.2 | 25% / 86% | 205,375 | 927.9 | 745.9 – 1,206.1 |  | 253.91 | Dreary Barrens |
| Moongazer | 81 | Slash | Steel Spear | 0.026 | 0.026 – 0.028 | 0.022 – 0.033 | 0.5 | 4% / 93% | 117,278 | 529.9 | 427 – 678.5 |  | 78.35 | Moonscarred Crater |
| Zephyr | 81 | Slash | Steel Spear | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 1.7 | 7% / 88% | 236,754 | 1,069.7 | 862.4 – 1,391.9 |  | 367.64 | Windy Plains |
| Elder Vampire | 82 | Slash | Steel Spear | 0.061 | 0.059 – 0.063 | 0.049 – 0.07 | 1.5 | 6% / 81% | 235,869 | 1,065.7 | 859.1 – 1,391.7 |  | 410.86 | Dreary Barrens |
| Scar Golem | 82 | Slash | Steel Spear | 0 | 0 – 0.124 | 0 – 0.163 | — | 16% / 82% |  |  | 615.4 – 1,021.9 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Steel Spear | 0.086 | 0.084 – 0.089 | 0.07 – 0.1 | 1.8 | 1% / 82% | 211,098 | 953.8 | 768.9 – 1,245.4 |  | 380.55 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Steel Spear | 0 | 0 – 0.048 | 0 – 0.062 | — | 8% / 84% |  |  | 760.4 – 1,264.3 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Steel Spear | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.2 | 3% / 94% | 252,553 | 1,141.1 | 919.5 – 1,457 |  | 458.68 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Steel Spear | 0.026 | 0.027 – 0.029 | 0.022 – 0.037 | 0.8 | 4% / 93% | 234,324 | 1,058.7 | 853.1 – 1,357.7 |  | 410.42 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Steel Spear | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.4 | 2% / 93% | 303,409 | 1,370.9 | 1,104.8 – 1,754.5 |  | 557.49 | Windy Plains |
| Black Dragon | 85 | Slash | Steel Spear | 0.087 | 0.086 – 0.09 | 0.071 – 0.101 | 1.8 | 9% / 88% | 224,473 | 1,014.2 | 817.6 – 1,319.7 |  | 403.39 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Steel Spear | 0.079 | 0.077 – 0.081 | 0.064 – 0.091 | 1.5 | 9% / 88% | 269,356 | 1,217 | 981.1 – 1,583.3 |  | 471.58 | Windy Plains |
| Blood Imp | 86 | Slash | Steel Spear | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.8 | 4% / 83% | 208,575 | 942.4 | 759.5 – 1,230.1 |  | 310.04 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Steel Spear | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 3% / 93% | 254,838 | 1,151.4 | 927.9 – 1,472.6 |  | 469.71 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Steel Spear | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 1.3 | 9% / 83% | 221,068 | 998.8 | 805.1 – 1,303.9 |  | 404.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Steel Spear | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.7 | 5% / 83% | 234,772 | 1,060.8 | 854.9 – 1,384.6 |  | 421.84 | Bloodlands |
| Emerald Dragon | 88 | Slash | Steel Spear | 0.076 | 0.074 – 0.078 | 0.061 – 0.088 | 1.3 | 9% / 89% | 232,474 | 1,050.4 | 846.7 – 1,364.5 |  | 422.67 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Steel Spear | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.5 | 5% / 83% | 240,194 | 1,085.3 | 874.6 – 1,416.6 |  | 441.65 | Bloodlands |
| Drowned Crewman | 89 | Slash | Steel Spear | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 0.9 | 6% / 82% | 249,110 | 1,125.5 | 907.2 – 1,470.2 |  | 459.75 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Steel Spear | 0.091 | 0.089 – 0.094 | 0.074 – 0.106 | 1.4 | 11% / 89% | 249,459 | 1,127.1 | 908.5 – 1,464.2 |  | 454.47 | Bloodlands |
| Blood Summoner | 90 | Slash | Steel Spear | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.3 | 3% / 94% | 280,356 | 1,266.7 | 1,020.8 – 1,618.5 |  | 519.85 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Steel Spear | 0.109 | 0.107 – 0.113 | 0.089 – 0.127 | 2 | 13% / 87% | 238,404 | 1,077.2 | 868.4 – 1,401.8 |  | 440 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Steel Spear | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 0.3 | 8% / 9% | 228,490 | 1,032.4 | 832 – 1,335.8 |  | 416.55 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Steel Spear | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.5 | 4% / 93% | 281,926 | 1,273.8 | 1,026.6 – 1,630.1 |  | 526.78 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Steel Spear | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.8 | 5% / 82% | 260,422 | 1,176.7 | 948.3 – 1,535.9 |  | 485.37 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Steel Spear | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.3 | 5% / 94% | 246,248 | 1,112.6 | 896.6 – 1,418.5 |  | 442.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Steel Spear | 0.054 | 0.052 – 0.056 | 0.043 – 0.062 | 0.9 | 7% / 83% | 265,859 | 1,201.2 | 968.2 – 1,568 |  | 495.87 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Steel Spear | 0.091 | 0.089 – 0.094 | 0.074 – 0.106 | 1.9 | 1% / 89% | 324,992 | 1,468.4 | 1,183.8 – 1,903.2 |  | 609.21 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Steel Spear | 0 | 0 – 0.07 | 0 – 0.092 | — | 12% / 86% |  |  | 730.1 – 1,209 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Steel Spear | 0 | 0 – 0.053 | 0 – 0.07 | — | 8% / 84% |  |  | 789.5 – 1,312.3 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Steel Spear | 0.066 | 0.064 – 0.068 | 0.053 – 0.076 | 0.5 | 8% / 89% | 218,985 | 989.4 | 797.4 – 1,280 |  | 393.08 | Storm Valley |
| Storm Elemental | 92 | Slash | Steel Spear | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.4 | 3% / 94% | 212,592 | 960.5 | 774.1 – 1,226.8 |  | 340.53 | Storm Valley |
| Storm Fang | 92 | Slash | Steel Spear | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.7 | 4% / 84% | 261,547 | 1,181.7 | 952.4 – 1,541.9 |  | 471.69 | Storm Valley |
| Storm Lynx | 92 | Slash | Steel Spear | 0.075 | 0.074 – 0.078 | 0.061 – 0.088 | 1.6 | 8% / 89% | 247,226 | 1,117 | 900.5 – 1,445.4 |  | 439.16 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Steel Spear | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 1.7 | 1% / 89% | 290,096 | 1,310.7 | 1,056.6 – 1,702.2 |  | 543.65 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Steel Spear | 0.064 | 0.063 – 0.066 | 0.052 – 0.074 | 1.3 | 8% / 85% | 232,861 | 1,052.1 | 848.1 – 1,373.4 |  | 436.75 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Steel Spear | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.7 | 4% / 84% | 232,055 | 1,048.5 | 845 – 1,368.6 |  | 411.02 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Steel Spear | 0 | 0 – 0.124 | 0 – 0.162 | — | 16% / 89% |  |  | 771.1 – 1,239.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Steel Spear | 0 | 0 – 0.04 | 0 – 0.052 | — | 6% / 93% |  |  | 859.5 – 1,369.9 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Steel Spear | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.4 | 3% / 94% | 323,027 | 1,459.5 | 1,176.2 – 1,863.3 |  | 605.28 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Steel Spear | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 0.7 | 8% / 84% | 211,339 | 954.9 | 769.6 – 1,246 |  | 382.49 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Steel Spear | 0 | 0 – 0.107 | 0 – 0.141 | — | 16% / 84% |  |  | 751.5 – 1,248.2 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Steel Spear | 0 | 0 – 0.142 | 0 – 0.186 | — | 19% / 88% |  |  | 777.4 – 1,249.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Steel Spear | 0 | 0 – 0.037 | 0 – 0.048 | — | 6% / 93% |  |  | 696 – 1,109.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Steel Spear | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 0.4 | 4% / 84% | 270,054 | 1,220.2 | 983.3 – 1,592.7 |  | 503.16 | Drowned Abyss |
| Drowned One | 95 | Slash | Steel Spear | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 3% / 94% | 308,206 | 1,392.5 | 1,122.2 – 1,777.4 |  | 575.95 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Steel Spear | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 1.1 | 1% / 89% | 222,260 | 1,004.2 | 809.4 – 1,301.6 |  | 363.53 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Steel Spear | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 2% / 94% | 268,497 | 1,213.1 | 977.6 – 1,548.1 |  | 502.57 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Steel Spear | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0 | 2% / 94% | 162,359 | 733.6 | 591.1 – 934.3 |  | 289.35 | Kraken's Domain (dungeon) |

### Mốc 40

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Strawberry Cake/giờ | Strawberry Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Mithril Spear | 1.016 | 0.978 – 1.171 | 0.768 – 3.106 | 457.2 | 91% / 4% | 29 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Mithril Spear | 1.045 | 1.003 – 1.209 | 0.784 – 3.34 | 470.3 | 91% / 5% | 18 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Mithril Spear | 0.998 | 0.958 – 1.145 | 0.757 – 2.737 | 449.1 | 89% / 36% | 542 | 2.5 | 1.8 – 3.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Mithril Spear | 1.802 | 1.738 – 2.044 | 1.393 – 3.284 | 405.6 | 88% / 6% | 110 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Mithril Spear | 1.821 | 1.754 – 2.062 | 1.404 – 3.649 | 409.8 | 9% / 7% | 48 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Mithril Spear | 2.025 | 1.969 – 2.279 | 1.59 – 3.44 | 364.5 | 86% / 8% | 141 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Mithril Spear | 2.155 | 2.096 – 2.386 | 1.738 – 3.199 | 323.2 | 82% / 64% | 2,835 | 12.8 | 9.9 – 17.6 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Mithril Spear | 1.939 | 1.879 – 2.184 | 1.538 – 3.203 | 349.1 | 77% / 12% | 648 | 2.9 | 2.2 – 4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Mithril Spear | 2.439 | 2.379 – 2.699 | 1.971 – 3.554 | 313.5 | 8% / 1% | 364 | 1.6 | 1.3 – 2.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Mithril Spear | 2.345 | 2.272 – 2.643 | 1.855 – 3.767 | 351.7 | 83% / 18% | 974 | 4.4 | 3.4 – 6.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Mithril Spear | 2.838 | 2.79 – 3.015 | 2.372 – 3.476 | 159.7 | 72% / 16% | 1,202 | 5.4 | 4.3 – 7.1 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Mithril Spear | 2.688 | 2.63 – 2.967 | 2.179 – 3.71 | 302.4 | 83% / 13% | 889 | 4 | 3.1 – 5.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Mithril Spear | 2.008 | 1.966 – 2.192 | 1.636 – 2.825 | 258.1 | 67% / 78% | 9,186 | 41.5 | 32.3 – 54.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Mithril Spear | 2.2 | 2.164 – 2.349 | 1.836 – 2.765 | 152.3 | 57% / 82% | 17,772 | 80.3 | 63.2 – 104.3 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Mithril Spear | 2.911 | 2.845 – 3.173 | 2.368 – 3.904 | 262 | 76% / 34% | 7,667 | 34.6 | 26.9 – 45.7 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Mithril Spear | 3.095 | 3.048 – 3.32 | 2.572 – 3.945 | 199 | 7% / 32% | 12,438 | 56.2 | 44.4 – 73.5 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Mithril Spear | 3.154 | 3.091 – 3.376 | 2.623 – 3.918 | 189.2 | 75% / 21% | 3,613 | 16.3 | 12.8 – 21.3 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Mithril Spear | 2.257 | 2.228 – 2.435 | 1.872 – 3.081 | 203.1 | 61% / 24% | 7,589 | 34.3 | 27.1 – 44.8 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Mithril Spear | 1.339 | 1.329 – 1.409 | 1.108 – 1.58 | 40.2 | 34% / 87% | 32,101 | 145 | 116.4 – 188.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Mithril Spear | 2.648 | 2.623 – 2.814 | 2.208 – 3.29 | 125.5 | 55% / 43% | 22,462 | 101.5 | 80.2 – 131.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Mithril Spear | 1.564 | 1.546 – 1.652 | 1.295 – 1.878 | 78.2 | 35% / 87% | 34,888 | 157.6 | 125.8 – 203 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Mithril Spear | 1.441 | 1.427 – 1.534 | 1.196 – 1.796 | 92.7 | 35% / 87% | 42,458 | 191.8 | 152 – 245.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Mithril Spear | 2.288 | 2.256 – 2.462 | 1.912 – 3.06 | 171.6 | 54% / 48% | 17,285 | 78.1 | 61 – 101.8 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Mithril Spear | 3.239 | 3.194 – 3.432 | 2.691 – 3.908 | 126.7 | 64% / 54% | 35,671 | 161.2 | 127.5 – 208.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Mithril Spear | 3.098 | 3.06 – 3.278 | 2.573 – 3.739 | 116.2 | 61% / 56% | 26,426 | 119.4 | 94.3 – 154.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Mithril Spear | 1.216 | 1.204 – 1.292 | 1.009 – 1.496 | 78.2 | 29% / 88% | 46,955 | 212.2 | 169.3 – 272.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Mithril Spear | 2.097 | 2.071 – 2.205 | 1.737 – 2.501 | 75.5 | 42% / 35% | 15,497 | 70 | 56 – 91.3 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Mithril Spear | 0.928 | 1.029 – 3.135 | 0.831 – 4.117 | 33.4 | 73% / 56% | 16,755 | 75.7 | 56.5 – 96.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Mithril Spear | 1.644 | 1.631 – 1.741 | 1.367 – 1.955 | 54.8 | 33% / 4% | 35,308 | 159.5 | 128.2 – 207.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Mithril Spear | 1.486 | 1.475 – 1.576 | 1.238 – 1.78 | 58.2 | 3% / 4% | 24,133 | 109 | 87.7 – 141.7 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Mithril Spear | 2.137 | 2.115 – 2.251 | 1.776 – 2.524 | 64.1 | 43% / 39% | 26,117 | 118 | 94.9 – 153.2 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Mithril Spear | 0.5 | 0.522 – 0.58 | 0.431 – 1.184 | 15 | 24% / 89% | 57,460 | 259.6 | 208.9 – 337.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Mithril Spear | 2.574 | 2.543 – 2.706 | 2.134 – 3.037 | 72.4 | 48% / 62% | 47,902 | 216.4 | 173.3 – 282 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Mithril Spear | 2.412 | 2.382 – 2.529 | 2 – 2.843 | 72.4 | 49% / 43% | 34,754 | 157 | 125.7 – 204.6 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Mithril Spear | 1.056 | 1.048 – 1.111 | 0.874 – 1.237 | 35.2 | 23% / 89% | 54,924 | 248.2 | 199.3 – 321.7 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Mithril Spear | 2.447 | 2.416 – 2.584 | 2.021 – 2.931 | 84.7 | 47% / 62% | 32,767 | 148.1 | 117.7 – 192.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Mithril Spear | 1.709 | 1.693 – 1.795 | 1.416 – 2.006 | 48.1 | 33% / 42% | 23,427 | 105.8 | 85 – 138.3 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Mithril Spear | 2.348 | 2.32 – 2.472 | 1.947 – 2.773 | 70.4 | 44% / 63% | 37,610 | 169.9 | 136.2 – 221.2 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Mithril Spear | 0.772 | 0.766 – 0.811 | 0.637 – 0.904 | 21.1 | 16% / 9% | 108,790 | 491.5 | 397.2 – 634.3 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Mithril Spear | 1.506 | 1.483 – 1.57 | 1.231 – 1.748 | 16.5 | 33% / 72% | 54,222 | 245 | 198.2 – 321.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Mithril Spear | 2.598 | 2.568 – 2.711 | 2.132 – 3.017 | 44.1 | 46% / 69% | 56,947 | 257.3 | 206.6 – 336.8 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Mithril Spear | 2.517 | 2.483 – 2.636 | 2.081 – 2.989 | 80.9 | 52% / 44% | 33,544 | 151.6 | 120.8 – 197.5 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Mithril Spear | 2.923 | 2.886 – 3.057 | 2.423 – 3.421 | 73.1 | 54% / 66% | 57,193 | 258.4 | 206.8 – 336.8 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Mithril Spear | 1.071 | 1.13 – 1.25 | 0.928 – 2.527 | 38.6 | 43% / 65% | 62,317 | 281.6 | 220.4 – 368.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Mithril Spear | 0.81 | 0.804 – 0.85 | 0.668 – 0.948 | 20.8 | 17% / 9% | 62,127 | 280.7 | 226.9 – 361.5 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Mithril Spear | 0.173 | 0.192 – 1.745 | 0.154 – 2.293 | 4.3 | 4% / 47% | 24,700 | 111.6 | 87.1 – 143.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Mithril Spear | 2.761 | 2.728 – 2.888 | 2.292 – 3.22 | 65.4 | 51% / 65% | 37,277 | 168.4 | 135.4 – 218.8 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Mithril Spear | 1.208 | 1.196 – 1.268 | 0.996 – 1.412 | 28.6 | 23% / 49% | 40,545 | 183.2 | 147.4 – 239.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Mithril Spear | 1.089 | 1.146 – 1.262 | 0.944 – 2.472 | 35 | 46% / 47% | 50,784 | 229.4 | 181.9 – 299.9 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Mithril Spear | 1.742 | 1.727 – 1.833 | 1.442 – 2.042 | 37.3 | 32% / 72% | 67,552 | 305.2 | 245 – 400.2 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Mithril Spear | 0.652 | 0.68 – 0.752 | 0.562 – 1.449 | 15.9 | 26% / 52% | 40,985 | 185.2 | 149.2 – 241.8 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Mithril Spear | 2.232 | 2.21 – 2.338 | 1.857 – 2.616 | 55.8 | 45% / 49% | 38,638 | 174.6 | 140.3 – 227.2 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Mithril Spear | 0.603 | 0.631 – 0.7 | 0.52 – 1.351 | 16.4 | 25% / 54% | 67,908 | 306.8 | 247 – 400.8 |  | 0.77 | Crescent Lake |
| Wyvern | 51 | Stab | Mithril Spear | 0.912 | 0.899 – 0.951 | 0.744 – 1.063 | 12.6 | 18% / 57% | 51,686 | 233.5 | 188.7 – 306.1 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Mithril Spear | 2.472 | 2.45 – 2.595 | 2.05 – 2.879 | 49.4 | 45% / 69% | 68,804 | 310.9 | 249.8 – 405.8 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Mithril Spear | 1.155 | 1.148 – 1.216 | 0.956 – 1.365 | 37.1 | 21% / 7% | 92,338 | 417.2 | 334.9 – 547.2 |  | 0.21 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Mithril Spear | 1.21 | 1.201 – 1.27 | 0.999 – 1.415 | 23.7 | 24% / 56% | 51,454 | 232.5 | 187.4 – 304.3 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Mithril Spear | 0.24 | 0.237 – 0.252 | 0.197 – 0.283 | 5.4 | 5% / 55% | 67,147 | 303.4 | 244.8 – 396.9 |  | 8.66 | Sea Cliffside |
| Culfish | 54 | Stab | Mithril Spear | 0.348 | 0.363 – 0.402 | 0.3 – 0.76 | 9 | 15% / 91% | 118,002 | 533.2 | 430.4 – 685.1 |  | 5.72 | Crescent Lake |
| Gas Ball | 54 | Stab | Mithril Spear | 0.502 | 0.5 – 0.532 | 0.416 – 0.604 | 22.6 | 11% / 91% | 136,971 | 618.9 | 499.5 – 793.4 |  | 17.42 | Blackstone Basin |
| Willow Treant | 54 | Stab | Mithril Spear | 0 | 0 – 0.962 | 0 – 1.277 | — | 26% / 91% |  |  | 254.2 – 402.6 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Mithril Spear | 1.949 | 1.93 – 2.041 | 1.607 – 2.269 | 37.3 | 39% / 55% | 63,882 | 288.6 | 231.7 – 378.5 |  | 0.02 | Towering Divide |
| Green Dragon | 55 | Stab | Mithril Spear | 1.856 | 1.83 – 1.932 | 1.516 – 2.154 | 22.6 | 34% / 76% | 94,990 | 429.2 | 346.4 – 562 |  | 6.41 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Mithril Spear | 0.606 | 0.598 – 0.632 | 0.495 – 0.707 | 10.7 | 13% / 91% | 81,532 | 368.4 | 297.6 – 473.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Mithril Spear | 1.63 | 1.616 – 1.71 | 1.343 – 1.904 | 30.6 | 3% / 72% | 94,968 | 429.1 | 345.1 – 562.2 |  | 8.54 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Mithril Spear | 0.396 | 0.413 – 0.458 | 0.341 – 0.934 | 9.1 | 17% / 6% | 71,076 | 321.1 | 259.3 – 419.4 |  | 5.42 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Mithril Spear | 1.92 | 1.899 – 2.001 | 1.579 – 2.236 | 30.3 | 36% / 75% | 89,803 | 405.8 | 326.3 – 531.5 |  | 9.64 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Mithril Spear | 0.003 | 0.003 – 0.99 | 0.003 – 1.307 | 0.1 | 24% / 64% | 93,166 | 420.9 | 338.4 – 547.1 |  | 15.87 | Blackstone Basin |
| Silt Mass | 58 | Stab | Mithril Spear | 0.596 | 0.588 – 0.622 | 0.485 – 0.693 | 6.7 | 14% / 91% | 127,750 | 577.2 | 465.9 – 742 |  | 47.17 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Mithril Spear | 0.703 | 0.694 – 0.735 | 0.575 – 0.822 | 10.4 | 14% / 65% | 64,740 | 292.5 | 236.3 – 382.9 |  | 0.02 | Desert Plains |
| Stone Elemental | 60 | Stab | Mithril Spear | 0.178 | 0.197 – 2.42 | 0.158 – 3.153 | 2.9 | 54% / 76% | 76,184 | 344.2 | 269.2 – 442.9 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Mithril Spear | 0.206 | 0.229 – 2.058 | 0.183 – 2.686 | 3.7 | 5% / 6% | 75,840 | 342.7 | 268 – 441.1 |  | 4.48 | Mausoleum |
| Spiky Slug | 61 | Stab | Mithril Spear | 0.079 | 0.087 – 0.647 | 0.07 – 0.857 | 1.1 | 17% / 92% | 143,595 | 648.8 | 521.8 – 826.4 |  | 52.28 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Mithril Spear | 0.43 | 0.445 – 0.492 | 0.371 – 0.808 | 6.3 | 15% / 64% | 96,952 | 438.1 | 353.2 – 572.9 |  | 32.34 | Mausoleum |
| Phantasm Orb | 62 | Stab | Mithril Spear | 0.299 | 0.309 – 0.343 | 0.257 – 0.536 | 4.4 | 11% / 92% | 146,028 | 659.8 | 531.5 – 848.5 |  | 57.94 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Mithril Spear | 0.803 | 0.835 – 0.916 | 0.691 – 1.563 | 11.8 | 27% / 76% | 94,214 | 425.7 | 344 – 555.9 |  | 24.13 | Mausoleum |
| Sea Pegasus | 62 | Stab | Mithril Spear | 0.491 | 0.484 – 0.512 | 0.4 – 0.571 | 7.4 | 11% / 92% | 133,979 | 605.4 | 488.6 – 778.1 |  | 57.36 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Mithril Spear | 0.561 | 0.551 – 0.584 | 0.456 – 0.65 | 4.6 | 14% / 72% | 88,248 | 398.7 | 321.6 – 521.7 |  | 6.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Mithril Spear | 0.707 | 0.696 – 0.737 | 0.576 – 0.822 | 9.3 | 14% / 68% | 117,930 | 532.8 | 430.3 – 696.9 |  | 42.01 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Mithril Spear | 0.303 | 0.313 – 0.347 | 0.261 – 0.548 | 4.3 | 12% / 92% | 151,320 | 683.7 | 550.7 – 879.2 |  | 67.25 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Mithril Spear | 1.487 | 1.468 – 1.55 | 1.217 – 1.733 | 22.3 | 3% / 62% | 96,832 | 437.5 | 353.2 – 573 |  | 21.99 | Towering Divide |
| Blue Dragon | 65 | Stab | Mithril Spear | 1.369 | 1.347 – 1.426 | 1.117 – 1.588 | 14.5 | 26% / 8% | 128,063 | 578.6 | 467.8 – 759.5 |  | 47 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Mithril Spear | 1.058 | 1.044 – 1.103 | 0.866 – 1.234 | 13.6 | 2% / 8% | 131,718 | 595.1 | 481.1 – 780.7 |  | 54.48 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Mithril Spear | 0 | 0 – 1.8 | 0 – 2.369 | — | 41% / 81% |  |  | 438.4 – 720.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Mithril Spear | 1.068 | 1.051 – 1.113 | 0.871 – 1.239 | 13 | 2% / 8% | 125,762 | 568.2 | 459.3 – 745.1 |  | 42.67 | Desert Plains |
| Young Black Dragon | 66 | Stab | Mithril Spear | 1.509 | 1.488 – 1.575 | 1.236 – 1.759 | 18.6 | 29% / 78% | 129,492 | 585.1 | 473.5 – 767.5 |  | 68.37 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Mithril Spear | 1.03 | 1.015 – 1.074 | 0.84 – 1.197 | 11.7 | 22% / 68% | 109,468 | 494.6 | 399.7 – 648 |  | 62.06 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Mithril Spear | 0.419 | 0.413 – 0.437 | 0.341 – 0.487 | 4.7 | 1% / 92% | 132,278 | 597.7 | 482.1 – 768.5 |  | 52.78 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Mithril Spear | 1.001 | 0.985 – 1.043 | 0.815 – 1.161 | 10.5 | 22% / 7% | 135,193 | 610.8 | 493.5 – 799.6 |  | 70.64 | Desert Plains |
| Sea Drake | 70 | Stab | Mithril Spear | 0.666 | 0.653 – 0.693 | 0.541 – 0.773 | 4.9 | 15% / 67% | 120,304 | 543.6 | 438.5 – 711.2 |  | 63.05 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Mithril Spear | 0 | 0 – 0.73 | 0 – 0.965 | — | 18% / 72% |  |  | 393.8 – 652.1 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Mithril Spear | 0.556 | 0.548 – 0.58 | 0.453 – 0.645 | 6 | 12% / 69% | 114,324 | 516.5 | 416.8 – 675.6 |  | 52.47 | Glowing Depths |
| Glowsquid | 72 | Stab | Mithril Spear | 0.39 | 0.384 – 0.407 | 0.317 – 0.453 | 4 | 9% / 92% | 144,177 | 651.4 | 525.4 – 837.8 |  | 60.81 | Glowing Depths |
| Glowing Eel | 73 | Stab | Mithril Spear | 0.57 | 0.559 – 0.593 | 0.463 – 0.661 | 5.5 | 12% / 7% | 123,453 | 557.8 | 450.1 – 729.7 |  | 61.23 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Mithril Spear | 0.373 | 0.366 – 0.388 | 0.303 – 0.433 | 3.4 | 9% / 92% | 145,770 | 658.6 | 531.2 – 847.1 |  | 63.29 | Glowing Depths |
| Sand Drake | 73 | Stab | Mithril Spear | 0.413 | 0.406 – 0.43 | 0.335 – 0.479 | 4.1 | 9% / 73% | 163,429 | 738.4 | 595.6 – 965.8 |  | 120.14 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Mithril Spear | 0.341 | 0.334 – 0.354 | 0.277 – 0.396 | 2.5 | 9% / 92% | 148,835 | 672.5 | 542.2 – 865.1 |  | 68.73 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Mithril Spear | 0 | 0 – 0.474 | 0 – 0.622 | — | 16% / 76% |  |  | 373.4 – 620.3 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Mithril Spear | 0.263 | 0.259 – 0.274 | 0.214 – 0.305 | 2.4 | 6% / 93% | 176,335 | 796.7 | 642.4 – 1,024.9 |  | 126.08 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Mithril Spear | 0.194 | 0.19 – 0.201 | 0.158 – 0.225 | 0.5 | 6% / 93% | 152,076 | 687.1 | 553.8 – 882.3 |  | 72.63 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Mithril Spear | 0.972 | 0.953 – 1.008 | 0.791 – 1.127 | 6.7 | 21% / 83% | 160,628 | 725.8 | 585.8 – 947.6 |  | 101.03 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Mithril Spear | 1.044 | 1.028 – 1.088 | 0.852 – 1.212 | 11.8 | 21% / 82% | 163,983 | 740.9 | 598.8 – 967.7 |  | 81.08 | Windy Plains |
| Sand Sentinel | 77 | Stab | Mithril Spear | 0.164 | 0.169 – 0.186 | 0.141 – 0.262 | 1.6 | 6% / 93% | 195,123 | 881.6 | 710.2 – 1,134.3 |  | 170.79 | Sea of Sand |
| Wind Elemental | 78 | Stab | Mithril Spear | 0.175 | 0.172 – 0.182 | 0.142 – 0.203 | 1.4 | 5% / 93% | 262,135 | 1,184.4 | 954.7 – 1,523.9 |  | 283.53 | Windy Plains |
| Baby Wurm | 79 | Stab | Mithril Spear | 0 | 0 – 0.468 | 0 – 0.615 | — | 15% / 75% |  |  | 636.3 – 1,057.2 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Mithril Spear | 0.193 | 0.199 – 0.218 | 0.166 – 0.311 | 1.9 | 7% / 93% | 177,401 | 801.5 | 645.7 – 1,031.2 |  | 128.53 | Dreary Barrens |
| Nightwing | 79 | Stab | Mithril Spear | 0.369 | 0.408 – 1.215 | 0.328 – 1.607 | 3.7 | 3% / 82% | 145,260 | 656.3 | 528.5 – 855.1 |  | 87.05 | Dreary Barrens |
| Vampire | 79 | Stab | Mithril Spear | 0.543 | 0.535 – 0.567 | 0.442 – 0.631 | 5.6 | 12% / 73% | 132,754 | 599.8 | 484 – 784.6 |  | 86.03 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Mithril Spear | 0.203 | 0.199 – 0.211 | 0.165 – 0.236 | 1.2 | 6% / 93% | 225,418 | 1,018.5 | 821 – 1,309.7 |  | 233.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Mithril Spear | 0.627 | 0.615 – 0.649 | 0.509 – 0.728 | 3.8 | 14% / 84% | 174,372 | 787.9 | 635.4 – 1,028.5 |  | 159.59 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Mithril Spear | 0.307 | 0.3 – 0.318 | 0.249 – 0.356 | 1.8 | 8% / 88% | 221,693 | 1,001.7 | 807.5 – 1,303.4 |  | 217.75 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Mithril Spear | 0.247 | 0.273 – 1.469 | 0.219 – 1.942 | 2.4 | 36% / 82% | 182,682 | 825.4 | 664.2 – 1,074.5 |  | 119.86 | Dreary Barrens |
| Moongazer | 81 | Stab | Mithril Spear | 0.165 | 0.168 – 0.182 | 0.142 – 0.226 | 1 | 6% / 93% | 108,713 | 491.2 | 395.8 – 631.3 |  | 5.57 | Moonscarred Crater |
| Zephyr | 81 | Stab | Mithril Spear | 0.594 | 0.584 – 0.619 | 0.483 – 0.689 | 4.3 | 13% / 84% | 213,056 | 962.6 | 776.5 – 1,255.9 |  | 182.54 | Windy Plains |
| Elder Vampire | 82 | Stab | Mithril Spear | 0.493 | 0.484 – 0.511 | 0.401 – 0.573 | 3.7 | 12% / 74% | 204,579 | 924.3 | 745.5 – 1,208.6 |  | 215.98 | Dreary Barrens |
| Scar Golem | 82 | Stab | Mithril Spear | 0 | 0 – 0.491 | 0 – 0.647 | — | 14% / 76% |  |  | 540.7 – 897.6 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Mithril Spear | 0.319 | 0.312 – 0.331 | 0.259 – 0.37 | 2 | 8% / 76% | 185,793 | 839.5 | 676.8 – 1,096.4 |  | 209.95 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Mithril Spear | 0 | 0 – 0.651 | 0 – 0.829 | — | 24% / 78% |  |  | 674.4 – 1,120.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Mithril Spear | 0.12 | 0.121 – 0.131 | 0.104 – 0.149 | 0.4 | 5% / 93% | 241,257 | 1,090.1 | 878.4 – 1,395.9 |  | 280.56 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Mithril Spear | 0.193 | 0.199 – 0.218 | 0.166 – 0.301 | 1.8 | 7% / 93% | 223,414 | 1,009.4 | 813.2 – 1,298.7 |  | 240.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Mithril Spear | 0.132 | 0.129 – 0.137 | 0.107 – 0.153 | 0.8 | 4% / 93% | 289,569 | 1,308.3 | 1,054.5 – 1,680.4 |  | 350.99 | Windy Plains |
| Black Dragon | 85 | Stab | Mithril Spear | 0.724 | 0.71 – 0.75 | 0.588 – 0.84 | 4.4 | 17% / 85% | 203,146 | 917.9 | 740.4 – 1,196.5 |  | 225.5 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Mithril Spear | 0.383 | 0.375 – 0.397 | 0.311 – 0.444 | 2.2 | 9% / 85% | 244,161 | 1,103.2 | 889.4 – 1,439.1 |  | 256.32 | Windy Plains |
| Blood Imp | 86 | Stab | Mithril Spear | 0.315 | 0.309 – 0.327 | 0.256 – 0.366 | 1.9 | 8% / 78% | 184,817 | 835 | 673.2 – 1,090.5 |  | 152.23 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Mithril Spear | 0.188 | 0.184 – 0.195 | 0.153 – 0.218 | 1.1 | 5% / 93% | 243,458 | 1,100 | 886.6 – 1,411.6 |  | 300.6 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Mithril Spear | 0.271 | 0.265 – 0.281 | 0.22 – 0.314 | 1.5 | 7% / 78% | 196,091 | 886 | 714.2 – 1,157 |  | 231.37 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Mithril Spear | 0.541 | 0.53 – 0.56 | 0.439 – 0.627 | 2.9 | 14% / 77% | 207,043 | 935.5 | 754.3 – 1,222.5 |  | 232.46 | Bloodlands |
| Emerald Dragon | 88 | Stab | Mithril Spear | 0.636 | 0.623 – 0.658 | 0.516 – 0.738 | 3.3 | 16% / 86% | 211,413 | 955.2 | 770.3 – 1,244.2 |  | 242.47 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Mithril Spear | 0.507 | 0.497 – 0.525 | 0.412 – 0.589 | 2.3 | 14% / 77% | 212,538 | 960.3 | 774.2 – 1,254.5 |  | 255.44 | Bloodlands |
| Drowned Crewman | 89 | Stab | Mithril Spear | 0.638 | 0.625 – 0.661 | 0.518 – 0.74 | 3.7 | 17% / 75% | 217,516 | 982.8 | 792.6 – 1,285 |  | 267.53 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Mithril Spear | 0.461 | 0.451 – 0.477 | 0.374 – 0.534 | 2.1 | 12% / 86% | 227,578 | 1,028.3 | 829 – 1,338.3 |  | 260.97 | Bloodlands |
| Blood Summoner | 90 | Stab | Mithril Spear | 0.162 | 0.159 – 0.168 | 0.132 – 0.188 | 0.8 | 5% / 93% | 268,318 | 1,212.3 | 977.1 – 1,553.9 |  | 340.17 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Mithril Spear | 0.727 | 0.713 – 0.754 | 0.591 – 0.843 | 4 | 18% / 84% | 215,144 | 972.1 | 784 – 1,269.1 |  | 260.71 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Mithril Spear | 0.51 | 0.498 – 0.527 | 0.414 – 0.591 | 0.7 | 14% / 88% | 209,886 | 948.3 | 764.3 – 1,233 |  | 241.29 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Mithril Spear | 0.182 | 0.178 – 0.189 | 0.148 – 0.211 | 1 | 6% / 93% | 269,829 | 1,219.2 | 982.6 – 1,565.7 |  | 356.41 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Mithril Spear | 0.594 | 0.583 – 0.617 | 0.483 – 0.689 | 3.2 | 16% / 76% | 228,406 | 1,032 | 832.2 – 1,348.9 |  | 293.31 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Mithril Spear | 0.279 | 0.273 – 0.288 | 0.226 – 0.323 | 0.7 | 1% / 93% | 235,917 | 1,065.9 | 859.1 – 1,362.5 |  | 267.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Mithril Spear | 0.265 | 0.259 – 0.274 | 0.215 – 0.307 | 1.4 | 7% / 77% | 235,859 | 1,065.7 | 859 – 1,391.7 |  | 305.37 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Mithril Spear | 0.454 | 0.445 – 0.471 | 0.368 – 0.526 | 2.8 | 11% / 86% | 297,453 | 1,344 | 1,083.7 – 1,749.9 |  | 399.53 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Mithril Spear | 0 | 0 – 0.283 | 0 – 0.372 | — | 1% / 82% |  |  | 661.3 – 1,099.6 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Mithril Spear | 0 | 0 – 0.199 | 0 – 0.262 | — | 7% / 79% |  |  | 707.5 – 1,175.8 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Mithril Spear | 0.56 | 0.548 – 0.58 | 0.455 – 0.65 | 1.2 | 14% / 87% | 200,518 | 906 | 730.3 – 1,178.4 |  | 223.34 | Storm Valley |
| Storm Elemental | 92 | Stab | Mithril Spear | 0.147 | 0.144 – 0.152 | 0.119 – 0.171 | 0.8 | 4% / 93% | 203,644 | 920.1 | 741.6 – 1,178.7 |  | 190.02 | Storm Valley |
| Storm Fang | 92 | Stab | Mithril Spear | 0.277 | 0.272 – 0.288 | 0.225 – 0.322 | 1.7 | 7% / 79% | 234,328 | 1,058.8 | 853.5 – 1,382.5 |  | 265.65 | Storm Valley |
| Storm Lynx | 92 | Stab | Mithril Spear | 0.627 | 0.615 – 0.651 | 0.51 – 0.728 | 4 | 15% / 86% | 225,796 | 1,020.2 | 822.9 – 1,329.5 |  | 245.75 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Mithril Spear | 0.589 | 0.577 – 0.61 | 0.478 – 0.683 | 3.4 | 14% / 86% | 264,622 | 1,195.6 | 964.2 – 1,557.5 |  | 356.63 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Mithril Spear | 0.238 | 0.233 – 0.247 | 0.193 – 0.276 | 1.4 | 6% / 8% | 209,138 | 944.9 | 761.7 – 1,234 |  | 289.34 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Mithril Spear | 0.502 | 0.492 – 0.52 | 0.408 – 0.583 | 3.1 | 13% / 78% | 206,498 | 933 | 752.4 – 1,219.5 |  | 226.57 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Mithril Spear | 0 | 0 – 1.008 | 0 – 1.324 | — | 28% / 85% |  |  | 701.1 – 1,155.3 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Mithril Spear | 0 | 0 – 0.276 | 0 – 0.364 | — | 9% / 93% |  |  | 823.2 – 1,311.2 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Mithril Spear | 0.14 | 0.137 – 0.145 | 0.114 – 0.162 | 0.8 | 4% / 93% | 309,681 | 1,399.2 | 1,127.7 – 1,791.5 |  | 435.3 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Mithril Spear | 0.221 | 0.216 – 0.228 | 0.179 – 0.256 | 0.8 | 6% / 79% | 189,713 | 857.2 | 690.9 – 1,119.7 |  | 217.34 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Mithril Spear | 0 | 0 – 0.441 | 0 – 0.579 | — | 14% / 78% |  |  | 669.8 – 1,112.2 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Mithril Spear | 0 | 0 – 0.764 | 0 – 1.004 | — | 22% / 85% |  |  | 709.2 – 1,173.5 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Mithril Spear | 0 | 0 – 0.256 | 0 – 0.337 | — | 9% / 93% |  |  | 667 – 1,062.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Mithril Spear | 0.452 | 0.442 – 0.468 | 0.366 – 0.524 | 1.6 | 13% / 79% | 241,392 | 1,090.7 | 879.2 – 1,424.2 |  | 313.34 | Drowned Abyss |
| Drowned One | 95 | Stab | Mithril Spear | 0.143 | 0.14 – 0.148 | 0.116 – 0.166 | 0.6 | 5% / 93% | 295,596 | 1,335.6 | 1,076.4 – 1,709.5 |  | 394.62 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Mithril Spear | 0.543 | 0.532 – 0.563 | 0.441 – 0.63 | 2.3 | 14% / 86% | 203,240 | 918.3 | 740.4 – 1,195.3 |  | 191.31 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Mithril Spear | 0.142 | 0.139 – 0.147 | 0.115 – 0.165 | 0.5 | 5% / 93% | 257,618 | 1,164 | 938.1 – 1,489.5 |  | 345.26 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Mithril Spear | 0.102 | 0.099 – 0.105 | 0.082 – 0.117 | 0.1 | 4% / 94% | 155,922 | 704.5 | 567.7 – 899.3 |  | 174.55 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Mithril Spear | 0.303 | 0.292 – 0.349 | 0.23 – 0.927 | 455.1 | 9% / 4% | 29 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Mithril Spear | 0.313 | 0.301 – 0.362 | 0.235 – 1.001 | 469.9 | 91% / 5% | 18 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Mithril Spear | 0.298 | 0.286 – 0.341 | 0.226 – 0.817 | 447 | 88% / 36% | 544 | 2.5 | 1.8 – 3.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Mithril Spear | 0.535 | 0.518 – 0.608 | 0.415 – 0.983 | 401.5 | 87% / 6% | 111 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Mithril Spear | 0.544 | 0.524 – 0.618 | 0.42 – 1.09 | 408.3 | 89% / 7% | 49 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Mithril Spear | 0.614 | 0.597 – 0.692 | 0.479 – 1.044 | 368.6 | 87% / 8% | 140 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Mithril Spear | 0.629 | 0.614 – 0.697 | 0.509 – 0.935 | 314.7 | 79% / 64% | 2,872 | 13 | 10.1 – 17.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Mithril Spear | 0.594 | 0.577 – 0.671 | 0.469 – 0.982 | 356.5 | 8% / 12% | 641 | 2.9 | 2.2 – 4 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Mithril Spear | 0.751 | 0.731 – 0.832 | 0.606 – 1.094 | 322.1 | 84% / 1% | 360 | 1.6 | 1.2 – 2.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Mithril Spear | 0.699 | 0.677 – 0.787 | 0.554 – 1.123 | 349.4 | 83% / 18% | 978 | 4.4 | 3.4 – 6.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Mithril Spear | 0.92 | 0.905 – 0.976 | 0.769 – 1.129 | 172.5 | 79% / 16% | 1,183 | 5.3 | 4.2 – 7 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Mithril Spear | 0.75 | 0.733 – 0.825 | 0.607 – 1.039 | 281.4 | 75% / 13% | 917 | 4.1 | 3.2 – 5.5 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Mithril Spear | 0.551 | 0.542 – 0.599 | 0.454 – 0.776 | 236.2 | 59% / 78% | 9,465 | 42.8 | 33.4 – 56.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Mithril Spear | 0.63 | 0.62 – 0.671 | 0.524 – 0.791 | 145.3 | 54% / 82% | 17,923 | 81 | 64 – 105 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Mithril Spear | 0.836 | 0.82 – 0.907 | 0.683 – 1.122 | 250.8 | 72% / 34% | 7,786 | 35.2 | 27.4 – 46.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Mithril Spear | 0.918 | 0.904 – 0.986 | 0.764 – 1.171 | 196.8 | 69% / 32% | 12,473 | 56.4 | 44.4 – 73.7 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Mithril Spear | 0.895 | 0.88 – 0.958 | 0.746 – 1.114 | 179.1 | 7% / 21% | 3,659 | 16.5 | 13 – 21.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Mithril Spear | 0.601 | 0.593 – 0.647 | 0.501 – 0.818 | 180.4 | 53% / 24% | 7,810 | 35.3 | 27.8 – 46 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Mithril Spear | 0.376 | 0.373 – 0.395 | 0.311 – 0.444 | 37.5 | 32% / 87% | 32,190 | 145.4 | 116.8 – 189.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Mithril Spear | 0.888 | 0.877 – 0.945 | 0.738 – 1.107 | 140.3 | 62% / 43% | 22,072 | 99.7 | 79 – 129.3 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Mithril Spear | 0.374 | 0.371 – 0.397 | 0.312 – 0.448 | 62.4 | 28% / 87% | 35,500 | 160.4 | 129 – 208 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Mithril Spear | 0.346 | 0.343 – 0.369 | 0.287 – 0.43 | 74.1 | 28% / 87% | 43,344 | 195.8 | 156.7 – 252.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Mithril Spear | 0.762 | 0.749 – 0.82 | 0.634 – 1.017 | 190.4 | 61% / 48% | 16,883 | 76.3 | 59.9 – 99.6 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Mithril Spear | 0.867 | 0.854 – 0.917 | 0.72 – 1.046 | 113.1 | 56% / 54% | 36,239 | 163.7 | 129.3 – 211.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Mithril Spear | 0.91 | 0.899 – 0.963 | 0.756 – 1.098 | 113.8 | 59% / 56% | 26,499 | 119.7 | 94.6 – 154.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Mithril Spear | 0.292 | 0.29 – 0.31 | 0.243 – 0.36 | 62.5 | 23% / 88% | 47,769 | 215.8 | 173.6 – 279.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Mithril Spear | 0.505 | 0.501 – 0.535 | 0.421 – 0.602 | 60.6 | 34% / 35% | 15,751 | 71.2 | 57.2 – 92.3 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Mithril Spear | 0.259 | 0.288 – 0.885 | 0.232 – 1.155 | 31.1 | 68% / 56% | 16,796 | 75.9 | 56.7 – 97.1 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Mithril Spear | 0.393 | 0.391 – 0.417 | 0.326 – 0.469 | 43.7 | 26% / 4% | 35,731 | 161.4 | 129.6 – 211.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Mithril Spear | 0.562 | 0.556 – 0.593 | 0.466 – 0.674 | 73.3 | 39% / 4% | 23,736 | 107.2 | 85.8 – 139.8 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Mithril Spear | 0.77 | 0.76 – 0.808 | 0.638 – 0.909 | 77 | 52% / 39% | 25,750 | 116.3 | 92.9 – 151.8 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Mithril Spear | 0.118 | 0.123 – 0.137 | 0.101 – 0.28 | 11.8 | 19% / 89% | 57,651 | 260.5 | 210.1 – 337.8 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Mithril Spear | 0.887 | 0.875 – 0.928 | 0.733 – 1.048 | 83.2 | 56% / 62% | 47,334 | 213.9 | 170.2 – 278.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Mithril Spear | 0.374 | 0.372 – 0.395 | 0.31 – 0.443 | 37.4 | 24% / 43% | 36,090 | 163.1 | 130.9 – 213.8 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Mithril Spear | 0.25 | 0.248 – 0.263 | 0.207 – 0.292 | 27.8 | 18% / 89% | 55,355 | 250.1 | 201.3 – 323.6 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Mithril Spear | 0.851 | 0.84 – 0.897 | 0.705 – 1.022 | 98.2 | 55% / 62% | 32,275 | 145.8 | 115.7 – 187.9 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Mithril Spear | 0.411 | 0.407 – 0.432 | 0.34 – 0.482 | 38.5 | 27% / 42% | 23,667 | 106.9 | 85.8 – 140.2 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Mithril Spear | 0.829 | 0.817 – 0.868 | 0.684 – 0.98 | 82.9 | 52% / 63% | 37,097 | 167.6 | 133.4 – 218.1 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Mithril Spear | 0.217 | 0.215 – 0.228 | 0.179 – 0.254 | 19.7 | 15% / 9% | 108,942 | 492.2 | 398.3 – 634.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Mithril Spear | 0.566 | 0.557 – 0.59 | 0.462 – 0.656 | 20.7 | 41% / 72% | 53,988 | 243.9 | 197.2 – 319.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Mithril Spear | 0.622 | 0.614 – 0.65 | 0.512 – 0.722 | 35.2 | 37% / 69% | 57,490 | 259.8 | 208.6 – 341 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Mithril Spear | 0.404 | 0.402 – 0.427 | 0.334 – 0.481 | 43.3 | 27% / 44% | 34,948 | 157.9 | 126.8 – 206.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Mithril Spear | 0.721 | 0.714 – 0.755 | 0.6 – 0.845 | 60.1 | 44% / 66% | 58,012 | 262.1 | 210.8 – 340.3 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Mithril Spear | 0.382 | 0.404 – 0.445 | 0.331 – 0.895 | 45.9 | 52% / 65% | 61,834 | 279.4 | 217.2 – 365 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Mithril Spear | 0.19 | 0.189 – 0.199 | 0.156 – 0.223 | 16.3 | 13% / 9% | 62,421 | 282 | 228.1 – 362.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Mithril Spear | 0.063 | 0.07 – 0.634 | 0.056 – 0.83 | 5.3 | 49% / 47% | 24,676 | 111.5 | 86.2 – 143.1 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Mithril Spear | 0.805 | 0.796 – 0.842 | 0.669 – 0.939 | 63.5 | 49% / 65% | 37,353 | 168.8 | 135.7 – 219.1 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Mithril Spear | 0.465 | 0.46 – 0.487 | 0.383 – 0.543 | 36.7 | 3% / 49% | 40,202 | 181.6 | 145.8 – 238.3 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Mithril Spear | 0.167 | 0.175 – 0.194 | 0.144 – 0.389 | 17.9 | 23% / 47% | 51,703 | 233.6 | 187.2 – 305.1 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Mithril Spear | 0.647 | 0.641 – 0.68 | 0.536 – 0.76 | 46.2 | 39% / 72% | 66,915 | 302.3 | 242.8 – 395.5 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Mithril Spear | 0.155 | 0.161 – 0.178 | 0.133 – 0.346 | 12.6 | 21% / 52% | 41,126 | 185.8 | 150 – 242.6 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Mithril Spear | 0.346 | 0.343 – 0.364 | 0.286 – 0.405 | 28.9 | 22% / 49% | 39,763 | 179.7 | 144.6 – 235.1 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Mithril Spear | 0.143 | 0.15 – 0.166 | 0.123 – 0.323 | 13.1 | 2% / 54% | 68,148 | 307.9 | 248.5 – 402 |  | 0.77 | Crescent Lake |
| Wyvern | 51 | Slash | Mithril Spear | 0.453 | 0.446 – 0.472 | 0.37 – 0.527 | 20.9 | 3% / 57% | 51,245 | 231.5 | 187.2 – 303.4 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Mithril Spear | 0.718 | 0.711 – 0.753 | 0.595 – 0.837 | 47.9 | 44% / 69% | 68,921 | 311.4 | 250.1 – 407.1 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Mithril Spear | 0.446 | 0.442 – 0.47 | 0.37 – 0.527 | 47.8 | 27% / 7% | 91,292 | 412.5 | 331.3 – 539.2 |  | 0.21 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Mithril Spear | 0.288 | 0.285 – 0.302 | 0.237 – 0.337 | 18.8 | 19% / 56% | 51,718 | 233.7 | 189.1 – 306.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Mithril Spear | 0.1 | 0.099 – 0.105 | 0.082 – 0.118 | 7.5 | 6% / 55% | 67,002 | 302.7 | 244.4 – 395.8 |  | 8.64 | Sea Cliffside |
| Culfish | 54 | Slash | Mithril Spear | 0.082 | 0.086 – 0.095 | 0.071 – 0.18 | 7.1 | 12% / 91% | 118,232 | 534.2 | 430.9 – 686.9 |  | 5.73 | Crescent Lake |
| Gas Ball | 54 | Slash | Mithril Spear | 0.141 | 0.141 – 0.15 | 0.117 – 0.17 | 21.2 | 11% / 91% | 137,167 | 619.8 | 500.8 – 794.7 |  | 17.44 | Blackstone Basin |
| Willow Treant | 54 | Slash | Mithril Spear | 0 | 0 – 0.228 | 0 – 0.303 | — | 2% / 91% |  |  | 255.1 – 403.8 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Mithril Spear | 0.296 | 0.293 – 0.31 | 0.244 – 0.347 | 18.9 | 19% / 55% | 65,128 | 294.3 | 238.2 – 386 |  | 0.02 | Towering Divide |
| Green Dragon | 55 | Slash | Mithril Spear | 0.442 | 0.436 – 0.461 | 0.361 – 0.513 | 17.9 | 27% / 76% | 95,451 | 431.3 | 349 – 565.9 |  | 6.44 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Mithril Spear | 0.17 | 0.168 – 0.178 | 0.139 – 0.199 | 10 | 12% / 91% | 81,590 | 368.6 | 297.8 – 473.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Mithril Spear | 0.479 | 0.475 – 0.502 | 0.395 – 0.56 | 29.9 | 29% / 72% | 95,031 | 429.4 | 345.4 – 562.3 |  | 8.55 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Mithril Spear | 0.155 | 0.162 – 0.18 | 0.134 – 0.364 | 11.9 | 23% / 6% | 70,870 | 320.2 | 258.3 – 418.2 |  | 5.4 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Mithril Spear | 0.461 | 0.456 – 0.481 | 0.379 – 0.538 | 24.3 | 29% / 75% | 90,374 | 408.3 | 329.1 – 534.3 |  | 9.7 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Mithril Spear | 0.001 | 0.001 – 0.377 | 0.001 – 0.496 | 0.1 | 3% / 64% | 93,164 | 420.9 | 337.4 – 545.2 |  | 15.87 | Blackstone Basin |
| Silt Mass | 58 | Slash | Mithril Spear | 0.14 | 0.138 – 0.146 | 0.114 – 0.163 | 5.2 | 11% / 91% | 127,942 | 578.1 | 466.4 – 743.3 |  | 47.24 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Mithril Spear | 0.353 | 0.349 – 0.37 | 0.29 – 0.413 | 17.4 | 24% / 65% | 64,272 | 290.4 | 235 – 381.1 |  | 0.02 | Desert Plains |
| Stone Elemental | 60 | Slash | Mithril Spear | 0.044 | 0.048 – 0.596 | 0.039 – 0.78 | 2.4 | 44% / 76% | 76,225 | 344.4 | 271.3 – 444.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Mithril Spear | 0.033 | 0.037 – 0.337 | 0.029 – 0.443 | 2 | 27% / 6% | 75,974 | 343.3 | 276.2 – 445.9 |  | 4.49 | Mausoleum |
| Spiky Slug | 61 | Slash | Mithril Spear | 0.019 | 0.021 – 0.152 | 0.017 – 0.202 | 0.9 | 14% / 92% | 143,631 | 649 | 521.9 – 827.3 |  | 52.29 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Mithril Spear | 0.17 | 0.176 – 0.194 | 0.146 – 0.318 | 8.3 | 2% / 64% | 96,753 | 437.2 | 352.8 – 571.4 |  | 32.27 | Mausoleum |
| Phantasm Orb | 62 | Slash | Mithril Spear | 0.084 | 0.087 – 0.097 | 0.072 – 0.151 | 4.1 | 11% / 92% | 146,070 | 660 | 531.6 – 848.8 |  | 57.96 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Mithril Spear | 0.299 | 0.311 – 0.341 | 0.257 – 0.58 | 14.7 | 34% / 76% | 93,938 | 424.4 | 342.7 – 554.4 |  | 24.06 | Mausoleum |
| Sea Pegasus | 62 | Slash | Mithril Spear | 0.138 | 0.136 – 0.144 | 0.112 – 0.16 | 6.9 | 1% / 92% | 134,044 | 605.6 | 488.8 – 778.5 |  | 57.39 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Mithril Spear | 0.132 | 0.13 – 0.138 | 0.107 – 0.153 | 3.6 | 11% / 72% | 88,337 | 399.1 | 321.9 – 521.9 |  | 6.12 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Mithril Spear | 0.167 | 0.164 – 0.174 | 0.136 – 0.194 | 7.3 | 11% / 68% | 118,173 | 533.9 | 431 – 698.1 |  | 42.1 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Mithril Spear | 0.071 | 0.073 – 0.081 | 0.061 – 0.129 | 3.3 | 9% / 92% | 151,465 | 684.4 | 551 – 880.2 |  | 67.32 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Mithril Spear | 0.22 | 0.217 – 0.23 | 0.18 – 0.257 | 11 | 15% / 62% | 97,974 | 442.7 | 357.7 – 579.6 |  | 22.25 | Towering Divide |
| Blue Dragon | 65 | Slash | Mithril Spear | 0.324 | 0.319 – 0.338 | 0.264 – 0.376 | 11.4 | 21% / 8% | 128,470 | 580.5 | 469.1 – 760.3 |  | 47.15 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Mithril Spear | 0.405 | 0.399 – 0.422 | 0.331 – 0.472 | 17.3 | 26% / 8% | 131,210 | 592.8 | 479.6 – 778.1 |  | 54.27 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Mithril Spear | 0 | 0 – 0.433 | 0 – 0.57 | — | 33% / 81% |  |  | 440.2 – 725.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Mithril Spear | 0.409 | 0.403 – 0.426 | 0.334 – 0.475 | 16.6 | 26% / 8% | 125,294 | 566.1 | 457.9 – 743.3 |  | 42.51 | Desert Plains |
| Young Black Dragon | 66 | Slash | Mithril Spear | 0.358 | 0.353 – 0.373 | 0.293 – 0.418 | 14.7 | 23% / 78% | 130,017 | 587.5 | 475 – 771.2 |  | 68.64 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Mithril Spear | 0.147 | 0.145 – 0.154 | 0.12 – 0.172 | 5.6 | 1% / 68% | 110,161 | 497.7 | 401.6 – 651.1 |  | 62.45 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Mithril Spear | 0.098 | 0.097 – 0.102 | 0.08 – 0.114 | 3.7 | 8% / 92% | 132,419 | 598.3 | 482.5 – 769.5 |  | 52.84 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Mithril Spear | 0.143 | 0.141 – 0.149 | 0.116 – 0.166 | 5 | 1% / 7% | 135,957 | 614.3 | 495.6 – 803.7 |  | 71.04 | Desert Plains |
| Sea Drake | 70 | Slash | Mithril Spear | 0.092 | 0.09 – 0.095 | 0.074 – 0.106 | 2.3 | 7% / 67% | 120,632 | 545 | 439.4 – 712 |  | 63.22 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Mithril Spear | 0 | 0 – 0.345 | 0 – 0.457 | — | 29% / 72% |  |  | 392 – 647.5 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Mithril Spear | 0.221 | 0.218 – 0.231 | 0.18 – 0.257 | 8 | 16% / 69% | 114,093 | 515.5 | 416.2 – 673.9 |  | 52.37 | Glowing Depths |
| Glowsquid | 72 | Slash | Mithril Spear | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 3.1 | 7% / 92% | 144,306 | 652 | 525.8 – 838.6 |  | 60.86 | Glowing Depths |
| Glowing Eel | 73 | Slash | Mithril Spear | 0.286 | 0.281 – 0.297 | 0.233 – 0.331 | 9.2 | 21% / 7% | 122,983 | 555.7 | 448.7 – 726.7 |  | 61 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Mithril Spear | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 2.7 | 7% / 92% | 145,884 | 659.1 | 531.5 – 847.9 |  | 63.33 | Glowing Depths |
| Sand Drake | 73 | Slash | Mithril Spear | 0.167 | 0.164 – 0.174 | 0.136 – 0.194 | 5.5 | 12% / 73% | 163,192 | 737.3 | 594.9 – 964.5 |  | 119.96 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Mithril Spear | 0.08 | 0.078 – 0.083 | 0.065 – 0.092 | 1.9 | 7% / 92% | 148,918 | 672.9 | 542.4 – 865.6 |  | 68.77 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Mithril Spear | 0 | 0 – 0.232 | 0 – 0.304 | — | 26% / 76% |  |  | 372.9 – 619.1 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Mithril Spear | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 2.2 | 6% / 93% | 176,360 | 796.8 | 642.5 – 1,025.1 |  | 126.1 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Mithril Spear | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 0.4 | 5% / 93% | 152,093 | 687.2 | 553.8 – 882.4 |  | 72.64 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Mithril Spear | 0.229 | 0.224 – 0.237 | 0.186 – 0.265 | 5.3 | 16% / 83% | 160,868 | 726.8 | 586.4 – 949 |  | 101.18 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Mithril Spear | 0.309 | 0.305 – 0.322 | 0.252 – 0.359 | 11.6 | 2% / 82% | 164,009 | 741 | 598.9 – 967.9 |  | 81.1 | Windy Plains |
| Sand Sentinel | 77 | Slash | Mithril Spear | 0.046 | 0.048 – 0.052 | 0.04 – 0.074 | 1.5 | 6% / 93% | 195,142 | 881.7 | 710.3 – 1,134.4 |  | 170.81 | Sea of Sand |
| Wind Elemental | 78 | Slash | Mithril Spear | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 1.1 | 4% / 93% | 262,218 | 1,184.8 | 955 – 1,524.4 |  | 283.62 | Windy Plains |
| Baby Wurm | 79 | Slash | Mithril Spear | 0 | 0 – 0.227 | 0 – 0.298 | — | 24% / 75% |  |  | 635.6 – 1,055.4 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Mithril Spear | 0.054 | 0.056 – 0.062 | 0.047 – 0.088 | 1.8 | 7% / 93% | 177,422 | 801.6 | 645.8 – 1,031.3 |  | 128.55 | Dreary Barrens |
| Nightwing | 79 | Slash | Mithril Spear | 0.132 | 0.146 – 0.433 | 0.117 – 0.573 | 4.5 | 35% / 82% | 145,153 | 655.8 | 528.3 – 854.2 |  | 86.99 | Dreary Barrens |
| Vampire | 79 | Slash | Mithril Spear | 0.128 | 0.126 – 0.133 | 0.104 – 0.149 | 4.4 | 9% / 73% | 132,916 | 600.5 | 484.4 – 785.6 |  | 86.13 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Mithril Spear | 0.057 | 0.056 – 0.059 | 0.047 – 0.067 | 1.1 | 5% / 93% | 225,434 | 1,018.6 | 821 – 1,309.8 |  | 233.67 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Mithril Spear | 0.244 | 0.239 – 0.252 | 0.198 – 0.283 | 4.9 | 18% / 84% | 174,174 | 787 | 634.9 – 1,027.4 |  | 159.41 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Mithril Spear | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 2.5 | 1% / 88% | 221,546 | 1,001 | 807.1 – 1,303.1 |  | 217.61 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Mithril Spear | 0.071 | 0.079 – 0.424 | 0.063 – 0.56 | 2.3 | 35% / 82% | 182,699 | 825.5 | 664.3 – 1,074.6 |  | 119.87 | Dreary Barrens |
| Moongazer | 81 | Slash | Mithril Spear | 0.046 | 0.047 – 0.051 | 0.04 – 0.064 | 0.9 | 5% / 93% | 108,720 | 491.2 | 395.8 – 631.4 |  | 5.57 | Moonscarred Crater |
| Zephyr | 81 | Slash | Mithril Spear | 0.139 | 0.137 – 0.145 | 0.113 – 0.161 | 3.3 | 1% / 84% | 213,262 | 963.6 | 777.1 – 1,257.5 |  | 182.71 | Windy Plains |
| Elder Vampire | 82 | Slash | Mithril Spear | 0.116 | 0.114 – 0.121 | 0.095 – 0.135 | 2.9 | 9% / 74% | 204,744 | 925.1 | 746 – 1,208.9 |  | 216.15 | Dreary Barrens |
| Scar Golem | 82 | Slash | Mithril Spear | 0 | 0 – 0.238 | 0 – 0.313 | — | 23% / 76% |  |  | 539.6 – 894.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Mithril Spear | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 3.6 | 14% / 76% | 185,503 | 838.1 | 676 – 1,095.8 |  | 209.62 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Mithril Spear | 0 | 0 – 0.096 | 0 – 0.122 | — | 12% / 78% |  |  | 674.9 – 1,122 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Mithril Spear | 0.034 | 0.034 – 0.037 | 0.029 – 0.042 | 0.4 | 4% / 93% | 241,263 | 1,090.1 | 878.5 – 1,395.9 |  | 280.57 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Mithril Spear | 0.045 | 0.046 – 0.051 | 0.039 – 0.07 | 1.4 | 6% / 93% | 223,506 | 1,009.9 | 813.6 – 1,299.3 |  | 240.56 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Mithril Spear | 0.037 | 0.037 – 0.039 | 0.03 – 0.043 | 0.8 | 3% / 93% | 289,583 | 1,308.4 | 1,054.5 – 1,680.5 |  | 351 | Windy Plains |
| Black Dragon | 85 | Slash | Mithril Spear | 0.17 | 0.167 – 0.176 | 0.138 – 0.198 | 3.5 | 13% / 85% | 203,344 | 918.8 | 741 – 1,196.9 |  | 225.72 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Mithril Spear | 0.153 | 0.15 – 0.159 | 0.125 – 0.178 | 3 | 12% / 85% | 243,972 | 1,102.3 | 888.9 – 1,438.7 |  | 256.13 | Windy Plains |
| Blood Imp | 86 | Slash | Mithril Spear | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 1.5 | 6% / 78% | 184,894 | 835.4 | 673.4 – 1,090.9 |  | 152.3 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Mithril Spear | 0.044 | 0.043 – 0.045 | 0.036 – 0.051 | 0.8 | 4% / 93% | 243,519 | 1,100.3 | 886.8 – 1,412 |  | 300.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Mithril Spear | 0.142 | 0.139 – 0.147 | 0.115 – 0.164 | 2.6 | 13% / 78% | 195,871 | 885 | 713.6 – 1,156.3 |  | 231.11 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Mithril Spear | 0.075 | 0.074 – 0.078 | 0.061 – 0.088 | 1.3 | 7% / 77% | 207,367 | 936.9 | 755.2 – 1,223.6 |  | 232.82 | Bloodlands |
| Emerald Dragon | 88 | Slash | Mithril Spear | 0.149 | 0.146 – 0.155 | 0.121 – 0.173 | 2.6 | 12% / 86% | 211,566 | 955.9 | 770.8 – 1,244.5 |  | 242.65 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Mithril Spear | 0.071 | 0.069 – 0.073 | 0.057 – 0.082 | 1.1 | 7% / 77% | 212,811 | 961.5 | 775 – 1,255.8 |  | 255.77 | Bloodlands |
| Drowned Crewman | 89 | Slash | Mithril Spear | 0.091 | 0.089 – 0.094 | 0.074 – 0.105 | 1.7 | 8% / 75% | 217,944 | 984.7 | 793.8 – 1,285.8 |  | 268.06 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Mithril Spear | 0.181 | 0.177 – 0.187 | 0.147 – 0.21 | 2.8 | 15% / 86% | 227,425 | 1,027.6 | 828.6 – 1,338 |  | 260.8 | Bloodlands |
| Blood Summoner | 90 | Slash | Mithril Spear | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 0.6 | 4% / 93% | 268,364 | 1,212.5 | 977.2 – 1,554.2 |  | 340.23 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Mithril Spear | 0.215 | 0.211 – 0.223 | 0.175 – 0.249 | 4 | 18% / 84% | 215,156 | 972.1 | 784.1 – 1,269.1 |  | 260.73 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Mithril Spear | 0.119 | 0.117 – 0.123 | 0.097 – 0.138 | 0.5 | 11% / 88% | 209,918 | 948.5 | 764.4 – 1,233.1 |  | 241.33 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Mithril Spear | 0.051 | 0.05 – 0.053 | 0.042 – 0.06 | 0.9 | 5% / 93% | 269,845 | 1,219.2 | 982.7 – 1,565.8 |  | 356.43 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Mithril Spear | 0.084 | 0.083 – 0.087 | 0.068 – 0.098 | 1.5 | 8% / 76% | 228,798 | 1,033.8 | 833.3 – 1,350 |  | 293.82 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Mithril Spear | 0.065 | 0.064 – 0.067 | 0.053 – 0.075 | 0.5 | 7% / 93% | 235,953 | 1,066.1 | 859.2 – 1,362.7 |  | 267.07 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Mithril Spear | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 1.8 | 1% / 77% | 235,745 | 1,065.2 | 858.7 – 1,390.9 |  | 305.22 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Mithril Spear | 0.178 | 0.175 – 0.185 | 0.145 – 0.207 | 3.6 | 14% / 86% | 297,193 | 1,342.8 | 1,083 – 1,749.4 |  | 399.18 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Mithril Spear | 0 | 0 – 0.142 | 0 – 0.186 | — | 17% / 82% |  |  | 661.2 – 1,099.4 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Mithril Spear | 0 | 0 – 0.105 | 0 – 0.138 | — | 11% / 79% |  |  | 706.9 – 1,174.5 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Mithril Spear | 0.132 | 0.129 – 0.136 | 0.107 – 0.153 | 0.9 | 11% / 87% | 200,572 | 906.2 | 730.4 – 1,178.5 |  | 223.39 | Storm Valley |
| Storm Elemental | 92 | Slash | Mithril Spear | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.8 | 4% / 93% | 203,654 | 920.2 | 741.6 – 1,178.7 |  | 190.03 | Storm Valley |
| Storm Fang | 92 | Slash | Mithril Spear | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 1.3 | 6% / 79% | 234,415 | 1,059.2 | 853.8 – 1,383.2 |  | 265.74 | Storm Valley |
| Storm Lynx | 92 | Slash | Mithril Spear | 0.147 | 0.144 – 0.153 | 0.12 – 0.171 | 3.2 | 11% / 86% | 225,998 | 1,021.1 | 823.4 – 1,329.9 |  | 245.97 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Mithril Spear | 0.175 | 0.172 – 0.182 | 0.143 – 0.204 | 3.4 | 14% / 86% | 264,628 | 1,195.7 | 964.2 – 1,557.5 |  | 356.64 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Mithril Spear | 0.126 | 0.123 – 0.13 | 0.102 – 0.146 | 2.5 | 11% / 8% | 208,909 | 943.9 | 761.1 – 1,233.2 |  | 289.02 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Mithril Spear | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 1.4 | 6% / 78% | 206,851 | 934.6 | 753.4 – 1,220.5 |  | 226.96 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Mithril Spear | 0 | 0 – 0.24 | 0 – 0.315 | — | 22% / 85% |  |  | 702.1 – 1,159.6 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Mithril Spear | 0 | 0 – 0.077 | 0 – 0.102 | — | 9% / 93% |  |  | 823.3 – 1,311.5 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Mithril Spear | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.8 | 4% / 93% | 309,695 | 1,399.3 | 1,127.8 – 1,791.6 |  | 435.32 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Mithril Spear | 0.117 | 0.114 – 0.12 | 0.095 – 0.135 | 1.4 | 11% / 79% | 189,598 | 856.6 | 690.5 – 1,118.8 |  | 217.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Mithril Spear | 0 | 0 – 0.211 | 0 – 0.276 | — | 22% / 78% |  |  | 668.7 – 1,109.4 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Mithril Spear | 0 | 0 – 0.278 | 0 – 0.365 | — | 26% / 85% |  |  | 708.5 – 1,170.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Mithril Spear | 0 | 0 – 0.072 | 0 – 0.095 | — | 9% / 93% |  |  | 667.1 – 1,062.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Mithril Spear | 0.063 | 0.061 – 0.065 | 0.051 – 0.073 | 0.8 | 6% / 79% | 241,610 | 1,091.7 | 879.8 – 1,426 |  | 313.62 | Drowned Abyss |
| Drowned One | 95 | Slash | Mithril Spear | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.5 | 4% / 93% | 295,638 | 1,335.8 | 1,076.5 – 1,709.8 |  | 394.68 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Mithril Spear | 0.162 | 0.158 – 0.167 | 0.131 – 0.188 | 2.3 | 14% / 86% | 203,244 | 918.3 | 740.4 – 1,195.3 |  | 191.31 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Mithril Spear | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.4 | 4% / 93% | 257,647 | 1,164.1 | 938.1 – 1,489.7 |  | 345.3 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Mithril Spear | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 0.1 | 3% / 94% | 155,922 | 704.5 | 567.7 – 899.3 |  | 174.56 | Kraken's Domain (dungeon) |

### Mốc 50

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Apple Pie/giờ | Apple Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Ironsteel Polearm | 1.016 | 0.973 – 1.167 | 0.768 – 3.744 | 457.3 | 92% / 3% | 21 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Ironsteel Polearm | 1.052 | 1.011 – 1.219 | 0.789 – 3.994 | 473.6 | 92% / 4% | 13 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Ironsteel Polearm | 1.008 | 0.969 – 1.159 | 0.762 – 3.317 | 453.4 | 9% / 3% | 446 | 1.6 | 1.2 – 2.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Ironsteel Polearm | 1.857 | 1.785 – 2.107 | 1.424 – 3.917 | 417.9 | 9% / 4% | 78 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Ironsteel Polearm | 1.933 | 1.852 – 2.202 | 1.47 – 4.221 | 435.1 | 91% / 5% | 33 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Ironsteel Polearm | 2.229 | 2.152 – 2.525 | 1.728 – 3.952 | 401.3 | 88% / 5% | 95 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Ironsteel Polearm | 2.304 | 2.231 – 2.58 | 1.833 – 3.78 | 345.6 | 85% / 58% | 2,388 | 8.7 | 6.7 – 12 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Ironsteel Polearm | 2.121 | 2.066 – 2.407 | 1.644 – 3.799 | 381.7 | 82% / 9% | 371 | 1.4 | 1 – 1.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Ironsteel Polearm | 2.701 | 2.615 – 3.028 | 2.146 – 4.191 | 347.2 | 84% / 7% | 212 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Ironsteel Polearm | 2.54 | 2.474 – 2.873 | 1.969 – 4.362 | 381 | 87% / 13% | 531 | 1.9 | 1.5 – 2.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Ironsteel Polearm | 3.527 | 3.455 – 3.779 | 2.932 – 4.391 | 198.4 | 78% / 11% | 724 | 2.6 | 2.1 – 3.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Ironsteel Polearm | 2.969 | 2.877 – 3.292 | 2.386 – 4.372 | 334 | 86% / 9% | 532 | 1.9 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Ironsteel Polearm | 2.344 | 2.294 – 2.605 | 1.9 – 3.509 | 301.4 | 74% / 75% | 7,510 | 27.5 | 21.3 – 37.1 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Ironsteel Polearm | 2.788 | 2.745 – 3.001 | 2.321 – 3.741 | 193 | 68% / 79% | 15,037 | 55 | 43.2 – 71.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Ironsteel Polearm | 3.329 | 3.259 – 3.682 | 2.695 – 4.713 | 299.6 | 81% / 24% | 4,496 | 16.5 | 12.7 – 22.1 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Ironsteel Polearm | 3.579 | 3.526 – 3.886 | 2.943 – 4.951 | 230.1 | 77% / 23% | 7,291 | 26.7 | 20.9 – 35 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Ironsteel Polearm | 3.724 | 3.664 – 4.006 | 3.068 – 4.794 | 223.4 | 8% / 15% | 2,212 | 8.1 | 6.4 – 10.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Ironsteel Polearm | 2.793 | 2.738 – 3.037 | 2.28 – 3.979 | 251.4 | 71% / 18% | 4,634 | 17 | 13.2 – 22.4 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Ironsteel Polearm | 2.264 | 2.233 – 2.377 | 1.877 – 2.663 | 67.9 | 47% / 85% | 28,287 | 103.5 | 83.1 – 133.9 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Ironsteel Polearm | 3.607 | 3.551 – 3.844 | 3.013 – 4.536 | 170.8 | 66% / 3% | 13,201 | 48.3 | 37.8 – 63 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Ironsteel Polearm | 2.404 | 2.376 – 2.547 | 2.002 – 2.951 | 120.2 | 49% / 85% | 30,289 | 110.9 | 87.6 – 142.1 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Ironsteel Polearm | 2.283 | 2.251 – 2.428 | 1.901 – 2.853 | 146.8 | 49% / 85% | 36,310 | 132.9 | 105 – 171.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Ironsteel Polearm | 2.989 | 2.949 – 3.241 | 2.462 – 4.143 | 224.2 | 65% / 34% | 10,187 | 37.3 | 29.4 – 48.9 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Ironsteel Polearm | 4.144 | 4.071 – 4.4 | 3.458 – 5.039 | 162.2 | 72% / 4% | 22,360 | 81.8 | 64.1 – 106.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Ironsteel Polearm | 3.97 | 3.91 – 4.222 | 3.309 – 4.922 | 148.9 | 7% / 41% | 16,735 | 61.3 | 48.3 – 79.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Ironsteel Polearm | 1.871 | 1.861 – 1.994 | 1.559 – 2.401 | 120.3 | 4% / 87% | 41,264 | 151.1 | 119.4 – 193 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Ironsteel Polearm | 3.158 | 3.12 – 3.341 | 2.622 – 3.822 | 113.7 | 57% / 25% | 9,772 | 35.8 | 28.2 – 46.2 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Ironsteel Polearm | 1.739 | 1.935 – 3.862 | 1.56 – 5.146 | 62.6 | 79% / 41% | 10,813 | 39.6 | 29.2 – 50.6 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Ironsteel Polearm | 2.601 | 2.567 – 2.756 | 2.147 – 3.148 | 86.7 | 45% / 29% | 22,497 | 82.3 | 65.4 – 106.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Ironsteel Polearm | 2.371 | 2.345 – 2.506 | 1.961 – 2.881 | 92.8 | 42% / 29% | 15,380 | 56.3 | 44.6 – 72.7 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Ironsteel Polearm | 3.264 | 3.217 – 3.437 | 2.699 – 3.893 | 97.9 | 57% / 28% | 16,651 | 61 | 48.4 – 78.5 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Ironsteel Polearm | 0.726 | 0.764 – 0.849 | 0.627 – 1.935 | 21.8 | 33% / 88% | 52,986 | 194 | 154.6 – 252.3 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Ironsteel Polearm | 3.804 | 3.739 – 3.991 | 3.152 – 4.532 | 107 | 61% / 49% | 32,813 | 120.1 | 94.8 – 155 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Ironsteel Polearm | 3.463 | 3.41 – 3.653 | 2.872 – 4.168 | 103.9 | 62% / 31% | 22,343 | 81.8 | 64.7 – 105.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Ironsteel Polearm | 1.708 | 1.694 – 1.803 | 1.422 – 2.024 | 56.9 | 31% / 88% | 49,854 | 182.5 | 146.7 – 236.3 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Ironsteel Polearm | 3.589 | 3.545 – 3.81 | 2.981 – 4.353 | 124.2 | 6% / 48% | 22,186 | 81.2 | 64.2 – 105 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Ironsteel Polearm | 2.724 | 2.692 – 2.861 | 2.256 – 3.24 | 76.6 | 47% / 3% | 15,121 | 55.4 | 44.2 – 72.2 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Ironsteel Polearm | 3.538 | 3.479 – 3.734 | 2.934 – 4.254 | 106.1 | 58% / 5% | 26,132 | 95.7 | 75.5 – 123.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Ironsteel Polearm | 1.264 | 1.256 – 1.333 | 1.047 – 1.504 | 34.5 | 23% / 89% | 99,951 | 365.9 | 293.9 – 474.2 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Ironsteel Polearm | 2.613 | 2.577 – 2.712 | 2.132 – 3.031 | 28.7 | 46% / 63% | 42,412 | 155.3 | 124.9 – 203.2 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Ironsteel Polearm | 3.911 | 3.862 – 4.09 | 3.244 – 4.572 | 66.4 | 6% / 59% | 43,313 | 158.6 | 127.4 – 206.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Ironsteel Polearm | 3.591 | 3.529 – 3.772 | 2.963 – 4.3 | 115.4 | 64% / 31% | 21,562 | 78.9 | 62.4 – 102 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Ironsteel Polearm | 3.978 | 3.927 – 4.2 | 3.296 – 4.795 | 99.5 | 65% / 54% | 41,853 | 153.2 | 121.5 – 197.4 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Ironsteel Polearm | 1.464 | 1.545 – 1.737 | 1.278 – 3.781 | 52.7 | 58% / 53% | 45,358 | 166 | 126.6 – 216.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Ironsteel Polearm | 1.347 | 1.337 – 1.417 | 1.115 – 1.578 | 34.6 | 24% / 9% | 57,131 | 209.1 | 168 – 271.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Ironsteel Polearm | 0.667 | 0.734 – 2.777 | 0.598 – 3.588 | 16.7 | 55% / 34% | 16,247 | 59.5 | 45.8 – 76.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Ironsteel Polearm | 3.939 | 3.87 – 4.118 | 3.243 – 4.665 | 93.3 | 63% / 53% | 26,999 | 98.8 | 78.3 – 127.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Ironsteel Polearm | 1.976 | 1.958 – 2.077 | 1.637 – 2.329 | 46.8 | 33% / 35% | 26,542 | 97.2 | 78 – 127.1 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Ironsteel Polearm | 1.477 | 1.558 – 1.723 | 1.285 – 3.707 | 47.5 | 6% / 34% | 33,614 | 123 | 94.5 – 160.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Ironsteel Polearm | 2.84 | 2.811 – 2.986 | 2.365 – 3.342 | 60.9 | 44% / 63% | 52,611 | 192.6 | 154.9 – 249.9 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Ironsteel Polearm | 0.955 | 1.001 – 1.109 | 0.826 – 2.396 | 23.2 | 37% / 38% | 27,470 | 100.6 | 80.2 – 131.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Ironsteel Polearm | 3.42 | 3.367 – 3.571 | 2.822 – 4.017 | 85.5 | 59% / 36% | 25,150 | 92.1 | 73.2 – 119.5 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Ironsteel Polearm | 0.894 | 0.938 – 1.037 | 0.774 – 2.24 | 24.4 | 34% / 39% | 45,980 | 168.3 | 134.1 – 219.9 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Ironsteel Polearm | 1.536 | 1.515 – 1.605 | 1.265 – 1.795 | 21.3 | 25% / 43% | 35,893 | 131.4 | 106.2 – 172.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Ironsteel Polearm | 3.756 | 3.706 – 3.932 | 3.112 – 4.408 | 75.1 | 59% / 59% | 52,188 | 191 | 152.7 – 249.2 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Ironsteel Polearm | 1.808 | 1.794 – 1.919 | 1.508 – 2.182 | 58.1 | 29% / 6% | 71,176 | 260.6 | 209.5 – 338.7 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Ironsteel Polearm | 2.034 | 2.016 – 2.134 | 1.685 – 2.385 | 39.8 | 33% / 42% | 35,172 | 128.8 | 103.3 – 168.7 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Ironsteel Polearm | 0.398 | 0.396 – 0.418 | 0.328 – 0.469 | 9 | 6% / 41% | 46,195 | 169.1 | 136.6 – 221.1 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Ironsteel Polearm | 0.516 | 0.54 – 0.599 | 0.444 – 1.263 | 13.3 | 21% / 9% | 110,482 | 404.4 | 325.7 – 520.1 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Ironsteel Polearm | 0.841 | 0.838 – 0.893 | 0.7 – 1.01 | 37.8 | 16% / 91% | 126,882 | 464.5 | 372.8 – 598.8 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Ironsteel Polearm | 0.105 | 0.116 – 1.653 | 0.093 – 2.158 | 2 | 36% / 9% | 69,366 | 253.9 | 200.5 – 324.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Ironsteel Polearm | 3.111 | 3.08 – 3.262 | 2.592 – 3.659 | 59.6 | 53% / 41% | 43,176 | 158.1 | 127.1 – 205.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Ironsteel Polearm | 3.086 | 3.053 – 3.223 | 2.543 – 3.583 | 37.5 | 47% / 68% | 77,812 | 284.9 | 228.7 – 373.5 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Ironsteel Polearm | 1.024 | 1.012 – 1.071 | 0.843 – 1.197 | 18.1 | 18% / 91% | 76,217 | 279 | 225.8 – 358.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Ironsteel Polearm | 2.665 | 2.64 – 2.799 | 2.211 – 3.139 | 50 | 42% / 62% | 74,763 | 273.7 | 219.9 – 357.2 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Ironsteel Polearm | 0.582 | 0.609 – 0.675 | 0.501 – 1.563 | 13.4 | 24% / 46% | 51,035 | 186.8 | 150.1 – 243.9 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Ironsteel Polearm | 3.186 | 3.147 – 3.326 | 2.634 – 3.704 | 50.3 | 5% / 67% | 73,058 | 267.4 | 214.9 – 349 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Ironsteel Polearm | 0.135 | 0.149 – 1.685 | 0.119 – 2.209 | 2.3 | 33% / 52% | 70,713 | 258.9 | 205.2 – 334.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Ironsteel Polearm | 1.019 | 1.006 – 1.063 | 0.833 – 1.189 | 11.5 | 19% / 91% | 119,939 | 439.1 | 354.9 – 563.9 |  | 3.18 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Ironsteel Polearm | 1.205 | 1.189 – 1.257 | 0.987 – 1.404 | 17.8 | 2% / 53% | 49,507 | 181.2 | 146.6 – 237.8 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Ironsteel Polearm | 0.736 | 0.811 – 3.54 | 0.658 – 4.598 | 12 | 65% / 69% | 63,265 | 231.6 | 178.8 – 298 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Ironsteel Polearm | 0.748 | 0.825 – 3.081 | 0.669 – 4.016 | 13.5 | 63% / 46% | 54,671 | 200.1 | 155 – 257.6 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Ironsteel Polearm | 0.297 | 0.329 – 1.101 | 0.264 – 1.455 | 4.2 | 24% / 91% | 135,496 | 496 | 399.5 – 635.6 |  | 3.66 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Ironsteel Polearm | 0.654 | 0.68 – 0.754 | 0.563 – 1.373 | 9.7 | 21% / 52% | 73,788 | 270.1 | 218.1 – 352.7 |  | 0.71 | Mausoleum |
| Phantasm Orb | 62 | Stab | Ironsteel Polearm | 0.462 | 0.478 – 0.528 | 0.398 – 0.921 | 6.8 | 16% / 91% | 137,787 | 504.4 | 406.8 – 648.7 |  | 5.71 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Ironsteel Polearm | 1.205 | 1.258 – 1.387 | 1.039 – 2.592 | 17.8 | 38% / 68% | 78,284 | 286.6 | 230.3 – 374.4 |  | 0.01 | Mausoleum |
| Sea Pegasus | 62 | Stab | Ironsteel Polearm | 0.834 | 0.824 – 0.872 | 0.683 – 0.975 | 12.5 | 15% / 91% | 126,131 | 461.7 | 373.1 – 592.9 |  | 7.2 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Ironsteel Polearm | 0.999 | 0.983 – 1.038 | 0.814 – 1.159 | 8.2 | 2% / 62% | 72,203 | 264.3 | 213.4 – 345.5 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Ironsteel Polearm | 1.191 | 1.176 – 1.247 | 0.979 – 1.395 | 15.8 | 2% / 58% | 93,434 | 342 | 276.6 – 449.2 |  | 1.8 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Ironsteel Polearm | 0.467 | 0.483 – 0.534 | 0.402 – 0.943 | 6.6 | 16% / 91% | 142,971 | 523.4 | 422 – 672.8 |  | 9.84 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Ironsteel Polearm | 2.47 | 2.448 – 2.587 | 2.037 – 2.888 | 37 | 42% / 50% | 71,919 | 263.3 | 211.4 – 345.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Ironsteel Polearm | 2.341 | 2.307 – 2.432 | 1.91 – 2.715 | 24.8 | 36% / 74% | 109,538 | 401 | 323 – 524.6 |  | 1.73 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Ironsteel Polearm | 1.806 | 1.783 – 1.885 | 1.486 – 2.109 | 23.2 | 28% / 73% | 112,018 | 410.1 | 330.8 – 536.8 |  | 3.72 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Ironsteel Polearm | 0.137 | 0.152 – 2.936 | 0.122 – 3.82 | 1.8 | 56% / 75% | 111,116 | 406.8 | 318 – 523 |  | 0.93 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Ironsteel Polearm | 1.801 | 1.777 – 1.877 | 1.476 – 2.099 | 21.9 | 28% / 74% | 107,583 | 393.8 | 318 – 515.9 |  | 0.9 | Desert Plains |
| Young Black Dragon | 66 | Stab | Ironsteel Polearm | 2.591 | 2.558 – 2.691 | 2.125 – 3.01 | 31.9 | 41% / 72% | 109,041 | 399.2 | 320.9 – 523.4 |  | 10.95 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Ironsteel Polearm | 1.763 | 1.739 – 1.839 | 1.442 – 2.052 | 20.1 | 31% / 58% | 87,307 | 319.6 | 258.5 – 419 |  | 12.33 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Ironsteel Polearm | 0.723 | 0.713 – 0.755 | 0.589 – 0.841 | 8.1 | 14% / 92% | 125,344 | 458.9 | 370.4 – 589.4 |  | 5.72 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Ironsteel Polearm | 1.735 | 1.709 – 1.809 | 1.417 – 2.015 | 18.1 | 3% / 6% | 109,147 | 399.6 | 323.3 – 524.2 |  | 12.33 | Desert Plains |
| Sea Drake | 70 | Stab | Ironsteel Polearm | 1.162 | 1.143 – 1.208 | 0.946 – 1.348 | 8.6 | 21% / 56% | 94,906 | 347.4 | 280.5 – 454.2 |  | 10.7 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Ironsteel Polearm | 0 | 0 – 1.232 | 0 – 1.63 | — | 26% / 63% |  |  | 262.8 – 433.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Ironsteel Polearm | 0.954 | 0.939 – 0.994 | 0.777 – 1.11 | 10.3 | 16% / 59% | 91,757 | 335.9 | 271.4 – 439.6 |  | 6.63 | Glowing Depths |
| Glowsquid | 72 | Stab | Ironsteel Polearm | 0.676 | 0.666 – 0.705 | 0.55 – 0.786 | 6.9 | 13% / 92% | 136,812 | 500.8 | 404.2 – 643.8 |  | 7.69 | Glowing Depths |
| Glowing Eel | 73 | Stab | Ironsteel Polearm | 0.982 | 0.968 – 1.024 | 0.8 – 1.14 | 9.5 | 17% / 6% | 100,064 | 366.3 | 295.8 – 479.2 |  | 9.48 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Ironsteel Polearm | 0.65 | 0.64 – 0.677 | 0.529 – 0.754 | 6 | 13% / 92% | 138,466 | 506.9 | 409 – 651.6 |  | 9.17 | Glowing Depths |
| Sand Drake | 73 | Stab | Ironsteel Polearm | 0.715 | 0.705 – 0.746 | 0.582 – 0.832 | 7.1 | 12% / 64% | 136,180 | 498.5 | 402.4 – 651.9 |  | 35.04 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Ironsteel Polearm | 0.602 | 0.591 – 0.626 | 0.489 – 0.698 | 4.3 | 12% / 92% | 141,569 | 518.2 | 418 – 666.4 |  | 11.75 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Ironsteel Polearm | 0 | 0 – 0.854 | 0 – 1.12 | — | 22% / 69% |  |  | 259.2 – 430.2 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Ironsteel Polearm | 0.459 | 0.453 – 0.479 | 0.373 – 0.533 | 4.2 | 9% / 92% | 167,873 | 614.5 | 495.7 – 790.3 |  | 42.78 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Ironsteel Polearm | 0.354 | 0.347 – 0.367 | 0.288 – 0.411 | 0.8 | 9% / 93% | 145,154 | 531.4 | 428.3 – 683.7 |  | 13.82 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Ironsteel Polearm | 1.71 | 1.677 – 1.776 | 1.394 – 1.981 | 11.8 | 29% / 79% | 141,843 | 519.2 | 419.6 – 680.3 |  | 25.09 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Ironsteel Polearm | 1.781 | 1.756 – 1.857 | 1.455 – 2.072 | 20 | 29% / 78% | 143,527 | 525.4 | 425 – 688.8 |  | 12.37 | Windy Plains |
| Sand Sentinel | 77 | Stab | Ironsteel Polearm | 0.261 | 0.27 – 0.298 | 0.225 – 0.462 | 2.5 | 8% / 92% | 186,152 | 681.5 | 548.7 – 876.6 |  | 68.85 | Sea of Sand |
| Wind Elemental | 78 | Stab | Ironsteel Polearm | 0.308 | 0.303 – 0.321 | 0.251 – 0.358 | 2.4 | 6% / 92% | 250,149 | 915.7 | 738.3 – 1,178 |  | 136.93 | Windy Plains |
| Baby Wurm | 79 | Stab | Ironsteel Polearm | 0 | 0 – 0.847 | 0 – 1.111 | — | 21% / 68% |  |  | 439.8 – 730 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Ironsteel Polearm | 0.306 | 0.316 – 0.349 | 0.263 – 0.546 | 3.1 | 1% / 92% | 169,371 | 620 | 499.1 – 797.5 |  | 44.87 | Dreary Barrens |
| Nightwing | 79 | Stab | Ironsteel Polearm | 0.969 | 1.069 – 2.079 | 0.864 – 2.738 | 9.8 | 41% / 77% | 127,528 | 466.8 | 377 – 609.6 |  | 20.32 | Dreary Barrens |
| Vampire | 79 | Stab | Ironsteel Polearm | 0.945 | 0.931 – 0.986 | 0.77 – 1.099 | 9.7 | 17% / 65% | 111,057 | 406.5 | 328.3 – 531.9 |  | 22.57 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Ironsteel Polearm | 0.364 | 0.357 – 0.377 | 0.296 – 0.422 | 2.2 | 8% / 93% | 215,364 | 788.4 | 635.6 – 1,014.2 |  | 108.23 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Ironsteel Polearm | 1.105 | 1.085 – 1.149 | 0.899 – 1.282 | 6.6 | 2% / 8% | 155,206 | 568.2 | 458.5 – 743 |  | 58.62 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Ironsteel Polearm | 0.545 | 0.535 – 0.567 | 0.443 – 0.632 | 3.3 | 11% / 85% | 204,184 | 747.5 | 602.8 – 973.6 |  | 90.47 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Ironsteel Polearm | 0.823 | 0.909 – 2.553 | 0.733 – 3.345 | 8.1 | 5% / 77% | 160,190 | 586.4 | 470.9 – 762.9 |  | 31.69 | Dreary Barrens |
| Moongazer | 81 | Stab | Ironsteel Polearm | 0.272 | 0.28 – 0.303 | 0.234 – 0.401 | 1.6 | 8% / 93% | 108,245 | 396.2 | 319.3 – 509.8 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Ironsteel Polearm | 1.042 | 1.028 – 1.087 | 0.848 – 1.212 | 7.5 | 18% / 81% | 190,626 | 697.8 | 563.3 – 912.4 |  | 64.06 | Windy Plains |
| Elder Vampire | 82 | Stab | Ironsteel Polearm | 0.86 | 0.848 – 0.897 | 0.7 – 0.998 | 6.5 | 16% / 66% | 172,940 | 633.1 | 510.9 – 828 |  | 88.39 | Dreary Barrens |
| Scar Golem | 82 | Stab | Ironsteel Polearm | 0 | 0 – 0.865 | 0 – 1.145 | — | 2% / 69% |  |  | 376.5 – 624.2 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Ironsteel Polearm | 0.565 | 0.555 – 0.588 | 0.459 – 0.655 | 3.6 | 11% / 69% | 160,135 | 586.2 | 472.8 – 766.5 |  | 94.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Ironsteel Polearm | 0.043 | 0.047 – 1.172 | 0.038 – 1.48 | 0.1 | 34% / 72% | 169,187 | 619.3 | 497.8 – 809.2 |  | 86.61 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Ironsteel Polearm | 0.211 | 0.214 – 0.232 | 0.182 – 0.275 | 0.7 | 6% / 93% | 231,134 | 846.1 | 681.8 – 1,086.7 |  | 146.67 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Ironsteel Polearm | 0.31 | 0.321 – 0.354 | 0.267 – 0.532 | 2.9 | 1% / 92% | 213,624 | 782 | 629.7 – 1,005.9 |  | 115.82 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Ironsteel Polearm | 0.236 | 0.232 – 0.245 | 0.192 – 0.274 | 1.5 | 5% / 93% | 277,123 | 1,014.5 | 817.8 – 1,305.2 |  | 187.2 | Windy Plains |
| Black Dragon | 85 | Stab | Ironsteel Polearm | 1.282 | 1.261 – 1.333 | 1.044 – 1.488 | 7.8 | 23% / 82% | 182,893 | 669.5 | 540.5 – 874.8 |  | 101.47 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Ironsteel Polearm | 0.685 | 0.671 – 0.71 | 0.556 – 0.794 | 4 | 13% / 81% | 219,368 | 803 | 647.7 – 1,050.2 |  | 108.4 | Windy Plains |
| Blood Imp | 86 | Stab | Ironsteel Polearm | 0.562 | 0.552 – 0.586 | 0.457 – 0.652 | 3.4 | 11% / 71% | 160,939 | 589.1 | 475.1 – 770.2 |  | 52.81 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Ironsteel Polearm | 0.337 | 0.331 – 0.35 | 0.274 – 0.391 | 2 | 8% / 93% | 233,194 | 853.6 | 688.2 – 1,098.2 |  | 162.54 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Ironsteel Polearm | 0.488 | 0.479 – 0.506 | 0.397 – 0.567 | 2.7 | 1% / 71% | 170,922 | 625.7 | 504.5 – 817.5 |  | 109.31 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Ironsteel Polearm | 0.971 | 0.952 – 1.009 | 0.789 – 1.127 | 5.1 | 2% / 7% | 179,592 | 657.4 | 530.4 – 860.1 |  | 104.7 | Bloodlands |
| Emerald Dragon | 88 | Stab | Ironsteel Polearm | 1.145 | 1.122 – 1.188 | 0.931 – 1.328 | 5.9 | 22% / 82% | 191,369 | 700.5 | 565.3 – 914.6 |  | 114.79 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Ironsteel Polearm | 0.913 | 0.896 – 0.951 | 0.742 – 1.06 | 4.2 | 2% / 71% | 185,125 | 677.7 | 546.6 – 886.4 |  | 122.03 | Bloodlands |
| Drowned Crewman | 89 | Stab | Ironsteel Polearm | 1.146 | 1.123 – 1.188 | 0.932 – 1.329 | 6.6 | 24% / 67% | 186,076 | 681.2 | 549.7 – 890.8 |  | 127.11 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Ironsteel Polearm | 0.829 | 0.813 – 0.861 | 0.674 – 0.962 | 3.8 | 16% / 82% | 206,014 | 754.1 | 608.2 – 984.5 |  | 124.02 | Bloodlands |
| Blood Summoner | 90 | Stab | Ironsteel Polearm | 0.297 | 0.291 – 0.307 | 0.241 – 0.344 | 1.4 | 7% / 93% | 257,446 | 942.4 | 759.7 – 1,211.8 |  | 187.79 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Ironsteel Polearm | 1.309 | 1.283 – 1.359 | 1.065 – 1.518 | 7.3 | 25% / 79% | 192,324 | 704 | 568.3 – 920.5 |  | 126.02 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Ironsteel Polearm | 0.932 | 0.912 – 0.965 | 0.757 – 1.081 | 1.3 | 19% / 85% | 192,338 | 704.1 | 567.5 – 918.6 |  | 116.42 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Ironsteel Polearm | 0.331 | 0.324 – 0.343 | 0.269 – 0.384 | 1.8 | 8% / 93% | 258,860 | 947.6 | 763.9 – 1,219.1 |  | 203.2 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Ironsteel Polearm | 1.067 | 1.048 – 1.11 | 0.867 – 1.238 | 5.7 | 23% / 68% | 196,509 | 719.4 | 580.4 – 941 |  | 144.68 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Ironsteel Polearm | 0.513 | 0.502 – 0.531 | 0.416 – 0.596 | 1.2 | 13% / 93% | 226,586 | 829.5 | 668.6 – 1,063 |  | 137.26 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Ironsteel Polearm | 0.476 | 0.467 – 0.495 | 0.386 – 0.552 | 2.5 | 1% / 7% | 205,304 | 751.5 | 606 – 981.8 |  | 153.35 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Ironsteel Polearm | 0.812 | 0.797 – 0.845 | 0.66 – 0.942 | 4.9 | 15% / 83% | 270,202 | 989.1 | 798 – 1,291.4 |  | 213.41 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Ironsteel Polearm | 0 | 0 – 0.521 | 0 – 0.684 | — | 15% / 77% |  |  | 480.1 – 798.1 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Ironsteel Polearm | 0 | 0 – 0.36 | 0 – 0.473 | — | 9% / 73% |  |  | 505.8 – 840.3 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Ironsteel Polearm | 1.016 | 0.995 – 1.053 | 0.825 – 1.179 | 2.2 | 2% / 83% | 182,929 | 669.6 | 539.9 – 874.3 |  | 103.07 | Storm Valley |
| Storm Elemental | 92 | Stab | Ironsteel Polearm | 0.266 | 0.26 – 0.276 | 0.216 – 0.309 | 1.5 | 6% / 93% | 195,525 | 715.8 | 577 – 919.7 |  | 82.55 | Storm Valley |
| Storm Fang | 92 | Stab | Ironsteel Polearm | 0.499 | 0.49 – 0.518 | 0.405 – 0.579 | 3 | 1% / 74% | 206,892 | 757.4 | 610.7 – 989.8 |  | 123.81 | Storm Valley |
| Storm Lynx | 92 | Stab | Ironsteel Polearm | 1.111 | 1.092 – 1.154 | 0.904 – 1.289 | 7.1 | 2% / 83% | 205,367 | 751.8 | 606.8 – 981.8 |  | 110.21 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Ironsteel Polearm | 1.047 | 1.028 – 1.089 | 0.852 – 1.215 | 6 | 2% / 82% | 239,788 | 877.8 | 708.3 – 1,146.1 |  | 191.18 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Ironsteel Polearm | 0.43 | 0.422 – 0.446 | 0.349 – 0.499 | 2.5 | 9% / 74% | 185,024 | 677.3 | 546.1 – 884.9 |  | 157.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Ironsteel Polearm | 0.896 | 0.88 – 0.932 | 0.728 – 1.039 | 5.6 | 18% / 72% | 181,185 | 663.3 | 535.2 – 867.6 |  | 100.96 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Ironsteel Polearm | 0.069 | 0.076 – 1.769 | 0.061 – 2.341 | 0.5 | 39% / 82% | 183,337 | 671.1 | 539.6 – 873.5 |  | 123.3 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Ironsteel Polearm | 0 | 0 – 0.497 | 0 – 0.655 | — | 13% / 93% |  |  | 640.1 – 1,018.5 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Ironsteel Polearm | 0.253 | 0.248 – 0.263 | 0.205 – 0.293 | 1.4 | 6% / 93% | 297,565 | 1,089.3 | 878.1 – 1,398.8 |  | 265.75 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Ironsteel Polearm | 0.401 | 0.393 – 0.416 | 0.326 – 0.466 | 1.4 | 9% / 74% | 167,731 | 614 | 494.9 – 801.9 |  | 103.12 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Ironsteel Polearm | 0 | 0 – 0.786 | 0 – 1.032 | — | 19% / 72% |  |  | 474.8 – 787.4 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Ironsteel Polearm | 0 | 0 – 1.367 | 0 – 1.793 | — | 3% / 82% |  |  | 519.2 – 859.5 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Ironsteel Polearm | 0 | 0 – 0.461 | 0 – 0.608 | — | 13% / 93% |  |  | 519.1 – 826.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Ironsteel Polearm | 0.82 | 0.804 – 0.85 | 0.666 – 0.952 | 3 | 18% / 73% | 212,916 | 779.4 | 628.5 – 1,018.6 |  | 159.89 | Drowned Abyss |
| Drowned One | 95 | Stab | Ironsteel Polearm | 0.261 | 0.256 – 0.271 | 0.212 – 0.303 | 1.1 | 6% / 93% | 284,170 | 1,040.3 | 838.5 – 1,335.4 |  | 227.92 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Ironsteel Polearm | 0.979 | 0.96 – 1.016 | 0.796 – 1.136 | 4.1 | 2% / 83% | 184,764 | 676.4 | 545.5 – 883 |  | 75.19 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Ironsteel Polearm | 0.26 | 0.254 – 0.269 | 0.211 – 0.301 | 0.9 | 6% / 93% | 247,761 | 907 | 731 – 1,163.9 |  | 200.45 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Ironsteel Polearm | 0.19 | 0.185 – 0.196 | 0.154 – 0.22 | 0.1 | 5% / 93% | 150,109 | 549.5 | 442.8 – 703 |  | 89.19 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Ironsteel Polearm | 0.304 | 0.292 – 0.349 | 0.23 – 1.12 | 456.1 | 91% / 3% | 21 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Ironsteel Polearm | 0.316 | 0.303 – 0.366 | 0.237 – 1.198 | 473.5 | 92% / 4% | 13 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Ironsteel Polearm | 0.302 | 0.29 – 0.346 | 0.228 – 0.992 | 452.4 | 9% / 3% | 447 | 1.6 | 1.2 – 2.3 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Ironsteel Polearm | 0.554 | 0.533 – 0.629 | 0.425 – 1.168 | 415.5 | 89% / 4% | 78 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Ironsteel Polearm | 0.579 | 0.555 – 0.659 | 0.441 – 1.264 | 434.2 | 91% / 5% | 33 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Ironsteel Polearm | 0.674 | 0.65 – 0.763 | 0.522 – 1.195 | 404.6 | 9% / 5% | 95 | 0.3 | 0.3 – 0.5 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Ironsteel Polearm | 0.681 | 0.659 – 0.765 | 0.544 – 1.132 | 340.5 | 84% / 58% | 2,407 | 8.8 | 6.7 – 12.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Ironsteel Polearm | 0.646 | 0.63 – 0.731 | 0.501 – 1.153 | 387.7 | 84% / 9% | 367 | 1.3 | 1 – 1.9 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Ironsteel Polearm | 0.826 | 0.801 – 0.925 | 0.652 – 1.282 | 353.9 | 87% / 7% | 210 | 0.8 | 0.6 – 1.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Ironsteel Polearm | 0.76 | 0.74 – 0.86 | 0.589 – 1.305 | 380 | 86% / 13% | 532 | 1.9 | 1.5 – 2.7 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Ironsteel Polearm | 1.115 | 1.095 – 1.195 | 0.924 – 1.392 | 209.1 | 84% / 11% | 715 | 2.6 | 2.1 – 3.4 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Ironsteel Polearm | 0.853 | 0.831 – 0.945 | 0.689 – 1.262 | 319.9 | 81% / 9% | 544 | 2 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Ironsteel Polearm | 0.672 | 0.658 – 0.746 | 0.542 – 1.005 | 288.2 | 7% / 75% | 7,657 | 28 | 21.7 – 37.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Ironsteel Polearm | 0.822 | 0.809 – 0.885 | 0.684 – 1.104 | 189.8 | 66% / 79% | 15,098 | 55.3 | 43.4 – 72.2 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Ironsteel Polearm | 0.976 | 0.956 – 1.08 | 0.786 – 1.383 | 292.7 | 79% / 24% | 4,542 | 16.6 | 12.9 – 22.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Ironsteel Polearm | 1.072 | 1.056 – 1.163 | 0.881 – 1.483 | 229.7 | 77% / 23% | 7,296 | 26.7 | 21 – 35.1 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Ironsteel Polearm | 1.084 | 1.067 – 1.166 | 0.895 – 1.394 | 216.9 | 77% / 15% | 2,231 | 8.2 | 6.4 – 10.7 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Ironsteel Polearm | 0.791 | 0.778 – 0.86 | 0.651 – 1.123 | 237.4 | 66% / 18% | 4,723 | 17.3 | 13.5 – 22.7 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Ironsteel Polearm | 0.654 | 0.646 – 0.686 | 0.543 – 0.77 | 65.4 | 45% / 85% | 28,366 | 103.8 | 83.5 – 134.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Ironsteel Polearm | 1.163 | 1.141 – 1.246 | 0.968 – 1.461 | 183.6 | 72% / 3% | 12,993 | 47.6 | 37.5 – 62 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Ironsteel Polearm | 0.596 | 0.59 – 0.629 | 0.495 – 0.731 | 99.4 | 39% / 85% | 31,022 | 113.6 | 90.1 – 145.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Ironsteel Polearm | 0.569 | 0.564 – 0.606 | 0.475 – 0.71 | 122 | 39% / 85% | 37,388 | 136.9 | 108.2 – 175.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Ironsteel Polearm | 0.958 | 0.942 – 1.042 | 0.787 – 1.332 | 239.6 | 71% / 34% | 9,980 | 36.5 | 28.4 – 48 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Ironsteel Polearm | 1.174 | 1.153 – 1.246 | 0.98 – 1.432 | 153.1 | 68% / 4% | 22,607 | 82.8 | 65.1 – 107.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Ironsteel Polearm | 1.187 | 1.169 – 1.262 | 0.989 – 1.471 | 148.3 | 7% / 41% | 16,746 | 61.3 | 48.4 – 79.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Ironsteel Polearm | 0.465 | 0.462 – 0.496 | 0.386 – 0.589 | 99.7 | 33% / 87% | 42,254 | 154.7 | 122.7 – 197.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Ironsteel Polearm | 0.817 | 0.807 – 0.861 | 0.676 – 0.991 | 98 | 48% / 25% | 9,949 | 36.4 | 28.9 – 46.9 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Ironsteel Polearm | 0.502 | 0.559 – 1.117 | 0.45 – 1.492 | 60.2 | 76% / 41% | 10,840 | 39.7 | 29.3 – 50.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Ironsteel Polearm | 0.644 | 0.636 – 0.68 | 0.534 – 0.775 | 71.5 | 37% / 29% | 22,879 | 83.8 | 67.1 – 109.1 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Ironsteel Polearm | 0.894 | 0.883 – 0.946 | 0.742 – 1.082 | 116.6 | 54% / 29% | 14,968 | 54.8 | 43.3 – 70.8 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Ironsteel Polearm | 1.099 | 1.08 – 1.157 | 0.909 – 1.317 | 109.9 | 65% / 28% | 16,425 | 60.1 | 47.5 – 77.6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Ironsteel Polearm | 0.176 | 0.185 – 0.206 | 0.152 – 0.474 | 17.6 | 27% / 88% | 53,215 | 194.8 | 155.9 – 253.7 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Ironsteel Polearm | 1.246 | 1.225 – 1.309 | 1.028 – 1.484 | 116.8 | 68% / 49% | 32,443 | 118.8 | 93.8 – 153.5 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Ironsteel Polearm | 0.615 | 0.61 – 0.652 | 0.512 – 0.736 | 61.5 | 35% / 31% | 23,423 | 85.7 | 69 – 111.2 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Ironsteel Polearm | 0.417 | 0.415 – 0.441 | 0.346 – 0.496 | 46.4 | 25% / 88% | 50,424 | 184.6 | 148.2 – 238.9 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Ironsteel Polearm | 1.18 | 1.163 – 1.254 | 0.98 – 1.434 | 136.2 | 67% / 48% | 21,877 | 80.1 | 63.4 – 103.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Ironsteel Polearm | 0.677 | 0.67 – 0.716 | 0.563 – 0.805 | 63.5 | 38% / 3% | 15,341 | 56.2 | 45.2 – 72.9 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Ironsteel Polearm | 1.176 | 1.158 – 1.242 | 0.976 – 1.419 | 117.6 | 65% / 5% | 25,791 | 94.4 | 74.6 – 122 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Ironsteel Polearm | 0.365 | 0.363 – 0.385 | 0.302 – 0.434 | 33.2 | 22% / 89% | 100,085 | 366.4 | 294.4 – 474.7 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Ironsteel Polearm | 0.966 | 0.954 – 1.004 | 0.793 – 1.12 | 35.4 | 57% / 63% | 42,115 | 154.2 | 123.8 – 202.3 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Ironsteel Polearm | 1.027 | 1.017 – 1.074 | 0.855 – 1.2 | 58.1 | 52% / 59% | 43,706 | 160 | 128.6 – 207.9 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Ironsteel Polearm | 0.674 | 0.666 – 0.711 | 0.559 – 0.805 | 72.3 | 38% / 31% | 22,637 | 82.9 | 66.4 – 108 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Ironsteel Polearm | 1.085 | 1.071 – 1.149 | 0.897 – 1.306 | 90.5 | 59% / 54% | 42,280 | 154.8 | 122.6 – 200.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Ironsteel Polearm | 0.492 | 0.517 – 0.584 | 0.428 – 1.256 | 59 | 65% / 53% | 45,051 | 164.9 | 125.5 – 214.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Ironsteel Polearm | 0.326 | 0.323 – 0.342 | 0.27 – 0.381 | 27.9 | 19% / 9% | 57,535 | 210.6 | 169.5 – 272.5 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Ironsteel Polearm | 0.229 | 0.252 – 0.947 | 0.205 – 1.222 | 19.1 | 63% / 34% | 16,206 | 59.3 | 45.2 – 76.4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Ironsteel Polearm | 1.179 | 1.158 – 1.232 | 0.97 – 1.395 | 93 | 63% / 53% | 27,007 | 98.9 | 78.3 – 127.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Ironsteel Polearm | 0.776 | 0.768 – 0.814 | 0.646 – 0.912 | 61.3 | 43% / 35% | 26,131 | 95.7 | 76.9 – 124.1 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Ironsteel Polearm | 0.252 | 0.265 – 0.294 | 0.218 – 0.651 | 27 | 33% / 34% | 34,352 | 125.8 | 99.8 – 164.3 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Ironsteel Polearm | 1.051 | 1.037 – 1.101 | 0.871 – 1.237 | 75 | 55% / 63% | 51,800 | 189.6 | 151.6 – 247.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Ironsteel Polearm | 0.234 | 0.244 – 0.271 | 0.202 – 0.589 | 18.9 | 3% / 38% | 27,594 | 101 | 80.9 – 131.8 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Ironsteel Polearm | 0.586 | 0.58 – 0.616 | 0.486 – 0.692 | 48.8 | 32% / 36% | 26,180 | 95.8 | 77 – 125.2 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Ironsteel Polearm | 0.219 | 0.229 – 0.254 | 0.189 – 0.552 | 19.9 | 28% / 39% | 46,194 | 169.1 | 135.3 – 220.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Ironsteel Polearm | 0.779 | 0.77 – 0.814 | 0.642 – 0.905 | 36 | 43% / 43% | 35,344 | 129.4 | 103.9 – 169.8 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Ironsteel Polearm | 1.123 | 1.109 – 1.176 | 0.931 – 1.318 | 74.9 | 59% / 59% | 52,201 | 191.1 | 152.8 – 249.2 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Ironsteel Polearm | 0.713 | 0.705 – 0.752 | 0.59 – 0.865 | 76.3 | 39% / 6% | 69,769 | 255.4 | 204 – 333.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Ironsteel Polearm | 0.499 | 0.495 – 0.524 | 0.412 – 0.584 | 32.5 | 27% / 42% | 35,443 | 129.8 | 104.3 – 170.2 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Ironsteel Polearm | 0.171 | 0.17 – 0.179 | 0.141 – 0.201 | 12.8 | 9% / 41% | 46,012 | 168.4 | 136.1 – 220.8 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Ironsteel Polearm | 0.126 | 0.132 – 0.146 | 0.108 – 0.308 | 10.8 | 17% / 9% | 110,768 | 405.5 | 327.2 – 521 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Ironsteel Polearm | 0.244 | 0.243 – 0.259 | 0.203 – 0.293 | 36.6 | 15% / 91% | 127,052 | 465.1 | 373.4 – 599.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Ironsteel Polearm | 0.025 | 0.028 – 0.403 | 0.023 – 0.531 | 1.6 | 29% / 9% | 69,392 | 254 | 202.6 – 324.7 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Ironsteel Polearm | 0.499 | 0.495 – 0.525 | 0.413 – 0.588 | 31.9 | 28% / 41% | 44,475 | 162.8 | 130.9 – 213.5 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Ironsteel Polearm | 0.758 | 0.75 – 0.793 | 0.624 – 0.883 | 30.7 | 39% / 68% | 78,374 | 286.9 | 230.7 – 375.9 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Ironsteel Polearm | 0.296 | 0.292 – 0.31 | 0.243 – 0.346 | 17.4 | 18% / 91% | 76,270 | 279.2 | 225.9 – 358.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Ironsteel Polearm | 0.805 | 0.797 – 0.846 | 0.668 – 0.948 | 50.3 | 42% / 62% | 74,736 | 273.6 | 219.8 – 357 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Ironsteel Polearm | 0.235 | 0.245 – 0.273 | 0.203 – 0.626 | 18.1 | 33% / 46% | 50,791 | 185.9 | 148.7 – 242.4 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Ironsteel Polearm | 0.792 | 0.783 – 0.828 | 0.651 – 0.92 | 41.7 | 41% / 67% | 73,736 | 269.9 | 216.7 – 353.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Ironsteel Polearm | 0.053 | 0.058 – 0.656 | 0.047 – 0.853 | 3 | 43% / 52% | 70,661 | 258.7 | 202.3 – 332.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Ironsteel Polearm | 0.246 | 0.243 – 0.257 | 0.201 – 0.287 | 9.2 | 15% / 91% | 120,215 | 440.1 | 355.4 – 565.4 |  | 3.19 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Ironsteel Polearm | 0.62 | 0.612 – 0.646 | 0.51 – 0.722 | 30.5 | 34% / 53% | 48,854 | 178.8 | 143.8 – 234.3 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Ironsteel Polearm | 0.2 | 0.221 – 0.965 | 0.179 – 1.256 | 10.9 | 59% / 69% | 63,339 | 231.9 | 179.6 – 298.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Ironsteel Polearm | 0.139 | 0.153 – 0.576 | 0.123 – 0.758 | 8.3 | 38% / 46% | 54,962 | 201.2 | 158.9 – 260.1 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Ironsteel Polearm | 0.072 | 0.08 – 0.268 | 0.064 – 0.354 | 3.4 | 2% / 91% | 135,609 | 496.4 | 399.7 – 636.1 |  | 3.66 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Ironsteel Polearm | 0.265 | 0.276 – 0.305 | 0.228 – 0.552 | 13 | 29% / 52% | 73,531 | 269.2 | 217.5 – 351.4 |  | 0.71 | Mausoleum |
| Phantasm Orb | 62 | Slash | Ironsteel Polearm | 0.134 | 0.138 – 0.153 | 0.115 – 0.267 | 6.6 | 15% / 91% | 137,822 | 504.5 | 406.8 – 649 |  | 5.71 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Ironsteel Polearm | 0.46 | 0.479 – 0.53 | 0.398 – 0.989 | 22.6 | 48% / 68% | 77,889 | 285.1 | 228.6 – 372.6 |  | 0.01 | Mausoleum |
| Sea Pegasus | 62 | Slash | Ironsteel Polearm | 0.241 | 0.238 – 0.252 | 0.198 – 0.282 | 12.1 | 15% / 91% | 126,190 | 461.9 | 373.3 – 593.3 |  | 7.2 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Ironsteel Polearm | 0.243 | 0.239 – 0.252 | 0.198 – 0.282 | 6.6 | 16% / 62% | 72,318 | 264.7 | 213.7 – 346.2 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Ironsteel Polearm | 0.289 | 0.286 – 0.303 | 0.237 – 0.339 | 12.8 | 16% / 58% | 93,725 | 343.1 | 277.3 – 449.8 |  | 1.8 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Ironsteel Polearm | 0.112 | 0.116 – 0.129 | 0.097 – 0.228 | 5.3 | 13% / 91% | 143,160 | 524.1 | 422.3 – 673.8 |  | 9.85 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Ironsteel Polearm | 0.379 | 0.376 – 0.397 | 0.312 – 0.444 | 18.9 | 21% / 50% | 73,298 | 268.3 | 217.2 – 351.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Ironsteel Polearm | 0.571 | 0.563 – 0.595 | 0.466 – 0.662 | 20.1 | 29% / 74% | 110,070 | 402.9 | 325.9 – 528.2 |  | 1.74 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Ironsteel Polearm | 0.708 | 0.7 – 0.738 | 0.583 – 0.825 | 30.3 | 37% / 73% | 111,184 | 407 | 327.3 – 533.1 |  | 3.7 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Ironsteel Polearm | 0.035 | 0.039 – 0.75 | 0.031 – 0.98 | 1.5 | 47% / 75% | 111,147 | 406.9 | 320.2 – 524.5 |  | 0.93 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Ironsteel Polearm | 0.708 | 0.699 – 0.738 | 0.581 – 0.825 | 28.7 | 37% / 74% | 106,822 | 391 | 314.6 – 511.7 |  | 0.9 | Desert Plains |
| Young Black Dragon | 66 | Slash | Ironsteel Polearm | 0.633 | 0.626 – 0.66 | 0.519 – 0.737 | 26 | 33% / 72% | 109,720 | 401.6 | 323.4 – 525.2 |  | 11.01 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Ironsteel Polearm | 0.261 | 0.257 – 0.272 | 0.213 – 0.304 | 9.9 | 15% / 58% | 88,232 | 323 | 260.9 – 422.6 |  | 12.46 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Ironsteel Polearm | 0.174 | 0.172 – 0.182 | 0.142 – 0.203 | 6.5 | 11% / 92% | 125,551 | 459.6 | 370.9 – 590.8 |  | 5.73 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Ironsteel Polearm | 0.256 | 0.252 – 0.267 | 0.208 – 0.297 | 8.9 | 15% / 6% | 110,193 | 403.4 | 325.7 – 527.5 |  | 12.44 | Desert Plains |
| Sea Drake | 70 | Slash | Ironsteel Polearm | 0.165 | 0.162 – 0.172 | 0.134 – 0.192 | 4.1 | 1% / 56% | 95,346 | 349 | 281.5 – 456.5 |  | 10.75 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Ironsteel Polearm | 0 | 0 – 0.6 | 0 – 0.79 | — | 42% / 63% |  |  | 260.6 – 428.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Ironsteel Polearm | 0.39 | 0.385 – 0.406 | 0.318 – 0.454 | 14.1 | 22% / 59% | 91,403 | 334.6 | 270.5 – 439.1 |  | 6.6 | Glowing Depths |
| Glowsquid | 72 | Slash | Ironsteel Polearm | 0.163 | 0.16 – 0.17 | 0.132 – 0.189 | 5.5 | 11% / 92% | 137,004 | 501.5 | 404.7 – 644.8 |  | 7.7 | Glowing Depths |
| Glowing Eel | 73 | Slash | Ironsteel Polearm | 0.506 | 0.498 – 0.527 | 0.413 – 0.587 | 16.3 | 3% / 6% | 99,363 | 363.7 | 294.2 – 477.6 |  | 9.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Ironsteel Polearm | 0.156 | 0.154 – 0.163 | 0.127 – 0.181 | 4.8 | 1% / 92% | 138,634 | 507.5 | 409.4 – 652.6 |  | 9.18 | Glowing Depths |
| Sand Drake | 73 | Slash | Ironsteel Polearm | 0.297 | 0.292 – 0.31 | 0.242 – 0.345 | 9.8 | 17% / 64% | 135,800 | 497.1 | 401.5 – 650.4 |  | 34.94 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Ironsteel Polearm | 0.145 | 0.142 – 0.151 | 0.118 – 0.168 | 3.5 | 1% / 92% | 141,693 | 518.7 | 418.3 – 667.1 |  | 11.76 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Ironsteel Polearm | 0 | 0 – 0.429 | 0 – 0.563 | — | 37% / 69% |  |  | 258.6 – 428.6 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Ironsteel Polearm | 0.133 | 0.131 – 0.139 | 0.108 – 0.155 | 4 | 9% / 92% | 167,896 | 614.6 | 495.7 – 790.4 |  | 42.79 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Ironsteel Polearm | 0.085 | 0.083 – 0.088 | 0.069 – 0.099 | 0.7 | 7% / 93% | 145,179 | 531.5 | 428.3 – 683.9 |  | 13.82 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Ironsteel Polearm | 0.414 | 0.406 – 0.43 | 0.337 – 0.48 | 9.6 | 23% / 79% | 142,177 | 520.5 | 420.3 – 680.8 |  | 25.15 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Ironsteel Polearm | 0.542 | 0.535 – 0.566 | 0.443 – 0.631 | 20.3 | 29% / 78% | 143,481 | 525.2 | 424.8 – 688.5 |  | 12.37 | Windy Plains |
| Sand Sentinel | 77 | Slash | Ironsteel Polearm | 0.076 | 0.078 – 0.087 | 0.065 – 0.134 | 2.5 | 8% / 92% | 186,168 | 681.5 | 548.8 – 876.7 |  | 68.86 | Sea of Sand |
| Wind Elemental | 78 | Slash | Ironsteel Polearm | 0.074 | 0.072 – 0.077 | 0.06 – 0.086 | 1.9 | 5% / 92% | 250,275 | 916.2 | 738.6 – 1,178.7 |  | 137 | Windy Plains |
| Baby Wurm | 79 | Slash | Ironsteel Polearm | 0 | 0 – 0.422 | 0 – 0.552 | — | 35% / 68% |  |  | 438.8 – 727.6 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Ironsteel Polearm | 0.089 | 0.092 – 0.101 | 0.076 – 0.159 | 3 | 1% / 92% | 169,388 | 620.1 | 499.2 – 797.6 |  | 44.87 | Dreary Barrens |
| Nightwing | 79 | Slash | Ironsteel Polearm | 0.355 | 0.391 – 0.76 | 0.317 – 1.001 | 11.9 | 5% / 77% | 127,245 | 465.8 | 375.1 – 606.2 |  | 20.27 | Dreary Barrens |
| Vampire | 79 | Slash | Ironsteel Polearm | 0.229 | 0.226 – 0.239 | 0.186 – 0.267 | 7.8 | 14% / 65% | 111,268 | 407.3 | 328.8 – 532.5 |  | 22.61 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Ironsteel Polearm | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 2.1 | 8% / 93% | 215,380 | 788.4 | 635.6 – 1,014.3 |  | 108.23 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Ironsteel Polearm | 0.441 | 0.433 – 0.458 | 0.359 – 0.511 | 8.8 | 26% / 8% | 154,856 | 566.9 | 457.7 – 741.2 |  | 58.49 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Ironsteel Polearm | 0.227 | 0.223 – 0.237 | 0.185 – 0.264 | 4.5 | 15% / 85% | 203,917 | 746.5 | 602.2 – 973.1 |  | 90.35 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Ironsteel Polearm | 0.245 | 0.27 – 0.759 | 0.218 – 0.994 | 8 | 49% / 77% | 160,203 | 586.5 | 471.1 – 763.3 |  | 31.69 | Dreary Barrens |
| Moongazer | 81 | Slash | Ironsteel Polearm | 0.079 | 0.081 – 0.088 | 0.068 – 0.117 | 1.6 | 7% / 93% | 108,251 | 396.3 | 319.3 – 509.8 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Ironsteel Polearm | 0.251 | 0.247 – 0.262 | 0.204 – 0.292 | 6 | 15% / 81% | 190,916 | 698.9 | 564 – 914.1 |  | 64.15 | Windy Plains |
| Elder Vampire | 82 | Slash | Ironsteel Polearm | 0.209 | 0.206 – 0.218 | 0.17 – 0.242 | 5.2 | 13% / 66% | 173,158 | 633.9 | 511.4 – 829.2 |  | 88.51 | Dreary Barrens |
| Scar Golem | 82 | Slash | Ironsteel Polearm | 0 | 0 – 0.431 | 0 – 0.57 | — | 33% / 69% |  |  | 375.1 – 620.5 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Ironsteel Polearm | 0.304 | 0.298 – 0.316 | 0.247 – 0.352 | 6.5 | 2% / 69% | 159,663 | 584.5 | 471.7 – 764.4 |  | 93.84 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Ironsteel Polearm | 0.006 | 0.007 – 0.178 | 0.006 – 0.224 | 0.1 | 17% / 72% | 169,196 | 619.4 | 498.4 – 809.2 |  | 86.62 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Ironsteel Polearm | 0.061 | 0.062 – 0.067 | 0.053 – 0.08 | 0.7 | 6% / 93% | 231,139 | 846.1 | 681.9 – 1,086.7 |  | 146.68 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Ironsteel Polearm | 0.074 | 0.077 – 0.085 | 0.064 – 0.128 | 2.3 | 8% / 92% | 213,751 | 782.5 | 630.2 – 1,006.6 |  | 115.89 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Ironsteel Polearm | 0.069 | 0.068 – 0.071 | 0.056 – 0.08 | 1.5 | 5% / 93% | 277,135 | 1,014.5 | 817.8 – 1,305.3 |  | 187.21 | Windy Plains |
| Black Dragon | 85 | Slash | Ironsteel Polearm | 0.311 | 0.305 – 0.323 | 0.253 – 0.36 | 6.3 | 19% / 82% | 183,176 | 670.5 | 541.1 – 875.5 |  | 101.63 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Ironsteel Polearm | 0.282 | 0.277 – 0.293 | 0.23 – 0.327 | 5.5 | 17% / 81% | 219,030 | 801.8 | 646.9 – 1,048.8 |  | 108.23 | Windy Plains |
| Blood Imp | 86 | Slash | Ironsteel Polearm | 0.136 | 0.134 – 0.142 | 0.111 – 0.158 | 2.8 | 9% / 71% | 161,047 | 589.5 | 475.4 – 770.4 |  | 52.85 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Ironsteel Polearm | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 1.6 | 6% / 93% | 233,288 | 854 | 688.4 – 1,098.7 |  | 162.61 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Ironsteel Polearm | 0.263 | 0.258 – 0.273 | 0.214 – 0.305 | 4.8 | 18% / 71% | 170,552 | 624.3 | 503.7 – 816.9 |  | 109.07 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Ironsteel Polearm | 0.14 | 0.137 – 0.145 | 0.114 – 0.162 | 2.5 | 1% / 7% | 180,084 | 659.2 | 531.5 – 861.2 |  | 104.99 | Bloodlands |
| Emerald Dragon | 88 | Slash | Ironsteel Polearm | 0.277 | 0.271 – 0.287 | 0.225 – 0.321 | 4.8 | 18% / 82% | 191,593 | 701.4 | 565.8 – 915.7 |  | 114.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Ironsteel Polearm | 0.131 | 0.129 – 0.136 | 0.106 – 0.152 | 2 | 9% / 71% | 185,542 | 679.2 | 547.6 – 887.1 |  | 122.3 | Bloodlands |
| Drowned Crewman | 89 | Slash | Ironsteel Polearm | 0.168 | 0.165 – 0.174 | 0.137 – 0.195 | 3.2 | 12% / 67% | 186,717 | 683.5 | 551.2 – 893.4 |  | 127.55 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Ironsteel Polearm | 0.335 | 0.328 – 0.348 | 0.272 – 0.389 | 5.2 | 22% / 82% | 205,735 | 753.1 | 607.6 – 983.3 |  | 123.85 | Bloodlands |
| Blood Summoner | 90 | Slash | Ironsteel Polearm | 0.071 | 0.07 – 0.073 | 0.058 – 0.082 | 1.1 | 6% / 93% | 257,519 | 942.7 | 759.8 – 1,212.1 |  | 187.85 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Ironsteel Polearm | 0.398 | 0.39 – 0.414 | 0.324 – 0.462 | 7.4 | 26% / 79% | 192,303 | 704 | 568.2 – 920.4 |  | 126 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Ironsteel Polearm | 0.225 | 0.22 – 0.233 | 0.182 – 0.261 | 1 | 16% / 85% | 192,387 | 704.3 | 567.6 – 918.6 |  | 116.45 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Ironsteel Polearm | 0.096 | 0.094 – 0.1 | 0.078 – 0.112 | 1.7 | 8% / 93% | 258,875 | 947.7 | 764 – 1,219.2 |  | 203.21 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Ironsteel Polearm | 0.156 | 0.153 – 0.162 | 0.127 – 0.181 | 2.8 | 11% / 68% | 197,100 | 721.5 | 581.8 – 942.8 |  | 145.11 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Ironsteel Polearm | 0.123 | 0.121 – 0.128 | 0.1 – 0.143 | 1 | 11% / 93% | 226,643 | 829.7 | 668.7 – 1,063.2 |  | 137.29 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Ironsteel Polearm | 0.198 | 0.194 – 0.206 | 0.161 – 0.229 | 3.4 | 14% / 7% | 205,107 | 750.8 | 605.5 – 981.5 |  | 153.2 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Ironsteel Polearm | 0.328 | 0.322 – 0.341 | 0.267 – 0.38 | 6.7 | 2% / 83% | 269,728 | 987.4 | 796.9 – 1,289.2 |  | 213.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Ironsteel Polearm | 0 | 0 – 0.269 | 0 – 0.352 | — | 25% / 77% |  |  | 479.9 – 797.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Ironsteel Polearm | 0 | 0 – 0.196 | 0 – 0.256 | — | 16% / 73% |  |  | 505.1 – 838.4 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Ironsteel Polearm | 0.246 | 0.24 – 0.254 | 0.199 – 0.285 | 1.8 | 16% / 83% | 183,008 | 669.9 | 540.1 – 874.8 |  | 103.11 | Storm Valley |
| Storm Elemental | 92 | Slash | Ironsteel Polearm | 0.077 | 0.076 – 0.08 | 0.063 – 0.09 | 1.5 | 6% / 93% | 195,534 | 715.8 | 577 – 919.7 |  | 82.56 | Storm Valley |
| Storm Fang | 92 | Slash | Ironsteel Polearm | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 2.4 | 8% / 74% | 207,017 | 757.8 | 611 – 990 |  | 123.89 | Storm Valley |
| Storm Lynx | 92 | Slash | Ironsteel Polearm | 0.269 | 0.264 – 0.279 | 0.218 – 0.311 | 5.8 | 16% / 83% | 205,660 | 752.9 | 607.5 – 983 |  | 110.37 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Ironsteel Polearm | 0.321 | 0.315 – 0.334 | 0.261 – 0.372 | 6.2 | 2% / 82% | 239,755 | 877.7 | 708.3 – 1,145.9 |  | 191.15 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Ironsteel Polearm | 0.234 | 0.229 – 0.242 | 0.19 – 0.271 | 4.6 | 16% / 74% | 184,634 | 675.9 | 545.2 – 884.3 |  | 156.96 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Ironsteel Polearm | 0.128 | 0.126 – 0.134 | 0.104 – 0.149 | 2.6 | 9% / 72% | 181,725 | 665.2 | 536.4 – 869.2 |  | 101.26 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Ironsteel Polearm | 0.017 | 0.018 – 0.434 | 0.015 – 0.574 | 0.4 | 32% / 82% | 183,354 | 671.2 | 539.6 – 873.6 |  | 123.31 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Ironsteel Polearm | 0 | 0 – 0.143 | 0 – 0.189 | — | 13% / 93% |  |  | 640.1 – 1,018.8 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Ironsteel Polearm | 0.074 | 0.072 – 0.076 | 0.06 – 0.085 | 1.4 | 6% / 93% | 297,578 | 1,089.3 | 878.1 – 1,398.9 |  | 265.77 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Ironsteel Polearm | 0.218 | 0.213 – 0.226 | 0.177 – 0.253 | 2.6 | 16% / 74% | 167,534 | 613.3 | 494.5 – 801.3 |  | 103 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Ironsteel Polearm | 0 | 0 – 0.387 | 0 – 0.507 | — | 31% / 72% |  |  | 473.3 – 783.6 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Ironsteel Polearm | 0 | 0 – 0.511 | 0 – 0.67 | — | 38% / 82% |  |  | 518.1 – 856.8 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Ironsteel Polearm | 0 | 0 – 0.133 | 0 – 0.176 | — | 12% / 93% |  |  | 519.2 – 826.6 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Ironsteel Polearm | 0.117 | 0.115 – 0.121 | 0.095 – 0.136 | 1.4 | 9% / 73% | 213,257 | 780.7 | 629.3 – 1,019.5 |  | 160.15 | Drowned Abyss |
| Drowned One | 95 | Slash | Ironsteel Polearm | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 0.9 | 5% / 93% | 284,236 | 1,040.5 | 838.6 – 1,335.6 |  | 227.97 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Ironsteel Polearm | 0.3 | 0.294 – 0.311 | 0.244 – 0.348 | 4.2 | 2% / 83% | 184,748 | 676.3 | 545.5 – 882.9 |  | 75.19 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Ironsteel Polearm | 0.062 | 0.061 – 0.064 | 0.05 – 0.072 | 0.7 | 5% / 93% | 247,807 | 907.1 | 731.1 – 1,164.1 |  | 200.48 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Ironsteel Polearm | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 0.1 | 5% / 93% | 150,110 | 549.5 | 442.8 – 703 |  | 89.19 | Kraken's Domain (dungeon) |

### Mốc 60

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Cherry Pie/giờ | Cherry Pie/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Rune Spear | 1.064 | 1.024 – 1.234 | 0.795 – 4.235 | 478.8 | 92% / 2% | 15 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Rune Spear | 1.078 | 1.039 – 1.253 | 0.803 – 4.605 | 485.1 | 92% / 3% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Rune Spear | 1.052 | 1.01 – 1.218 | 0.788 – 3.799 | 473.2 | 91% / 25% | 367 | 1.1 | 0.8 – 1.6 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Rune Spear | 1.982 | 1.898 – 2.269 | 1.501 – 4.398 | 445.9 | 91% / 3% | 55 | 0.2 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Rune Spear | 1.993 | 1.912 – 2.283 | 1.509 – 4.868 | 448.5 | 92% / 4% | 24 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Rune Spear | 2.297 | 2.21 – 2.602 | 1.766 – 4.586 | 413.4 | 9% / 4% | 71 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Rune Spear | 2.564 | 2.49 – 2.894 | 1.989 – 4.239 | 384.7 | 87% / 52% | 2,002 | 6.2 | 4.7 – 8.6 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Rune Spear | 2.226 | 2.174 – 2.529 | 1.726 – 4.453 | 400.8 | 85% / 6% | 251 | 0.8 | 0.6 – 1.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Rune Spear | 2.884 | 2.804 – 3.255 | 2.252 – 4.743 | 370.9 | 87% / 6% | 145 | 0.5 | 0.3 – 0.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Rune Spear | 2.739 | 2.637 – 3.111 | 2.11 – 4.941 | 410.8 | 88% / 1% | 304 | 0.9 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Rune Spear | 4.132 | 4.064 – 4.448 | 3.398 – 5.2 | 232.4 | 82% / 9% | 474 | 1.5 | 1.1 – 1.9 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Rune Spear | 3.282 | 3.189 – 3.68 | 2.549 – 4.904 | 369.3 | 88% / 7% | 323 | 1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Rune Spear | 2.662 | 2.575 – 2.991 | 2.124 – 4.126 | 342.2 | 79% / 72% | 6,206 | 19.2 | 14.6 – 26.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Rune Spear | 3.353 | 3.298 – 3.629 | 2.757 – 4.52 | 232.2 | 73% / 76% | 12,764 | 39.5 | 31 – 52 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Rune Spear | 3.653 | 3.547 – 4.051 | 2.942 – 5.458 | 328.7 | 84% / 18% | 2,747 | 8.5 | 6.5 – 11.7 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Rune Spear | 4.215 | 4.119 – 4.592 | 3.42 – 5.744 | 271 | 81% / 17% | 4,472 | 13.9 | 10.8 – 18.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Rune Spear | 4.245 | 4.144 – 4.605 | 3.462 – 5.567 | 254.7 | 83% / 11% | 1,436 | 4.5 | 3.5 – 5.9 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Rune Spear | 3.246 | 3.18 – 3.592 | 2.615 – 4.718 | 292.1 | 76% / 13% | 2,971 | 9.2 | 7.1 – 12.3 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Rune Spear | 3.125 | 3.082 – 3.287 | 2.584 – 3.734 | 93.8 | 57% / 83% | 25,103 | 77.8 | 61.6 – 100.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Rune Spear | 4.31 | 4.244 – 4.634 | 3.574 – 5.542 | 204.2 | 72% / 23% | 8,394 | 26 | 20.5 – 34 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Rune Spear | 3.132 | 3.079 – 3.348 | 2.616 – 3.957 | 156.6 | 58% / 83% | 26,615 | 82.5 | 64.8 – 107.2 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Rune Spear | 2.887 | 2.838 – 3.103 | 2.401 – 3.808 | 185.6 | 58% / 83% | 31,762 | 98.4 | 77.5 – 128.4 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Rune Spear | 3.592 | 3.511 – 3.934 | 2.913 – 5.025 | 269.4 | 71% / 26% | 6,448 | 20 | 15.5 – 26.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Rune Spear | 4.87 | 4.772 – 5.216 | 4.052 – 6.048 | 190.6 | 77% / 3% | 14,330 | 44.4 | 34.9 – 58 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Rune Spear | 4.866 | 4.774 – 5.186 | 4.051 – 6.008 | 182.5 | 75% / 31% | 10,786 | 33.4 | 26.3 – 43.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Rune Spear | 2.555 | 2.519 – 2.744 | 2.13 – 3.373 | 164.2 | 51% / 86% | 36,281 | 112.4 | 87.9 – 145.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Rune Spear | 3.959 | 3.898 – 4.208 | 3.293 – 4.888 | 142.5 | 65% / 19% | 6,562 | 20.3 | 16.1 – 26.4 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Rune Spear | 2.472 | 2.746 – 4.554 | 2.221 – 6.051 | 89 | 82% / 31% | 7,010 | 21.7 | 15.9 – 27.5 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Rune Spear | 3.59 | 3.547 – 3.804 | 2.981 – 4.359 | 119.7 | 56% / 22% | 15,071 | 46.7 | 36.9 – 60.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Rune Spear | 3.265 | 3.225 – 3.466 | 2.718 – 4.013 | 127.8 | 52% / 22% | 10,310 | 31.9 | 25.3 – 41.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Rune Spear | 4.184 | 4.127 – 4.436 | 3.476 – 5.05 | 125.5 | 65% / 21% | 11,257 | 34.9 | 27.6 – 45.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Rune Spear | 0.993 | 1.045 – 1.162 | 0.861 – 2.842 | 29.8 | 42% / 87% | 48,986 | 151.8 | 118.8 – 197.3 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Rune Spear | 4.671 | 4.612 – 4.959 | 3.881 – 5.683 | 131.4 | 68% / 37% | 21,878 | 67.8 | 53.6 – 87.8 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Rune Spear | 4.343 | 4.287 – 4.61 | 3.609 – 5.27 | 130.3 | 69% / 23% | 14,962 | 46.4 | 36.7 – 60 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Rune Spear | 2.41 | 2.383 – 2.549 | 1.993 – 2.916 | 80.3 | 4% / 87% | 45,313 | 140.4 | 111.9 – 180.6 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Rune Spear | 4.417 | 4.345 – 4.695 | 3.686 – 5.483 | 152.9 | 67% / 36% | 14,686 | 45.5 | 35.8 – 59.1 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Rune Spear | 3.722 | 3.679 – 3.928 | 3.087 – 4.484 | 104.7 | 57% / 23% | 10,248 | 31.8 | 25.1 – 41 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Rune Spear | 4.549 | 4.473 – 4.813 | 3.776 – 5.497 | 136.5 | 66% / 38% | 17,380 | 53.9 | 42.6 – 69.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Rune Spear | 1.839 | 1.828 – 1.95 | 1.526 – 2.197 | 50.1 | 29% / 88% | 91,997 | 285.1 | 229 – 368.9 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Rune Spear | 3.805 | 3.76 – 3.968 | 3.127 – 4.416 | 41.8 | 56% / 52% | 31,791 | 98.5 | 79.1 – 128.9 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Rune Spear | 5.061 | 4.981 – 5.283 | 4.176 – 5.944 | 85.9 | 67% / 47% | 30,709 | 95.2 | 75.6 – 123.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Rune Spear | 4.361 | 4.291 – 4.636 | 3.624 – 5.296 | 140.2 | 7% / 23% | 14,506 | 45 | 35.6 – 58.3 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Rune Spear | 5.056 | 4.984 – 5.348 | 4.197 – 6.085 | 126.4 | 71% / 41% | 28,179 | 87.3 | 69 – 113 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Rune Spear | 1.762 | 1.861 – 2.138 | 1.533 – 4.782 | 63.4 | 65% / 4% | 31,231 | 96.8 | 73 – 125.4 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Rune Spear | 1.942 | 1.929 – 2.054 | 1.611 – 2.302 | 49.9 | 3% / 89% | 52,682 | 163.2 | 131.2 – 211.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Rune Spear | 1.187 | 1.314 – 3.648 | 1.063 – 4.719 | 29.7 | 63% / 25% | 11,252 | 34.9 | 26.4 – 44.7 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Rune Spear | 5.019 | 4.923 – 5.274 | 4.143 – 5.954 | 118.9 | 7% / 41% | 18,288 | 56.7 | 44.8 – 73.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Rune Spear | 2.867 | 2.832 – 3.011 | 2.377 – 3.378 | 67.9 | 41% / 26% | 18,224 | 56.5 | 45.3 – 73.4 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Rune Spear | 1.753 | 1.85 – 2.1 | 1.529 – 4.622 | 56.4 | 67% / 25% | 23,128 | 71.7 | 54.6 – 93.2 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Rune Spear | 3.981 | 3.923 – 4.183 | 3.285 – 4.748 | 85.3 | 54% / 53% | 39,379 | 122 | 97 – 158.4 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Rune Spear | 1.296 | 1.366 – 1.518 | 1.125 – 3.461 | 31.5 | 46% / 28% | 19,180 | 59.4 | 46.7 – 77.6 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Rune Spear | 4.353 | 4.277 – 4.572 | 3.603 – 5.193 | 108.8 | 66% / 26% | 17,041 | 52.8 | 41.7 – 68.2 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Rune Spear | 1.218 | 1.279 – 1.411 | 1.056 – 3.243 | 33.2 | 43% / 3% | 32,121 | 99.5 | 77.6 – 130 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Rune Spear | 2.261 | 2.241 – 2.371 | 1.862 – 2.646 | 31.3 | 31% / 33% | 25,332 | 78.5 | 63.1 – 102.9 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Rune Spear | 4.864 | 4.777 – 5.092 | 4.013 – 5.771 | 97.3 | 67% / 46% | 37,182 | 115.2 | 91.4 – 148.4 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Rune Spear | 2.579 | 2.552 – 2.731 | 2.139 – 3.164 | 82.9 | 36% / 49% | 51,861 | 160.7 | 127.9 – 209.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Rune Spear | 2.951 | 2.922 – 3.093 | 2.457 – 3.468 | 57.7 | 42% / 32% | 24,358 | 75.5 | 60.7 – 98.1 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Rune Spear | 0.586 | 0.583 – 0.62 | 0.485 – 0.697 | 13.2 | 8% / 31% | 32,487 | 100.7 | 81.4 – 132 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Rune Spear | 0.709 | 0.741 – 0.824 | 0.612 – 1.874 | 18.2 | 27% / 9% | 103,710 | 321.4 | 257.1 – 417.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Rune Spear | 1.202 | 1.195 – 1.278 | 1.005 – 1.479 | 54.1 | 2% / 9% | 117,748 | 364.9 | 293.2 – 471.4 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Rune Spear | 0.342 | 0.378 – 2.438 | 0.304 – 3.191 | 6.4 | 45% / 9% | 65,134 | 201.8 | 157.3 – 256.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Rune Spear | 4.172 | 4.108 – 4.368 | 3.451 – 4.914 | 79.9 | 62% / 3% | 29,484 | 91.4 | 72.8 – 119.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Rune Spear | 4.358 | 4.308 – 4.571 | 3.62 – 5.069 | 53 | 57% / 59% | 61,347 | 190.1 | 152.8 – 247.9 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Rune Spear | 1.498 | 1.485 – 1.573 | 1.24 – 1.755 | 26.4 | 23% / 9% | 71,385 | 221.2 | 178.1 – 286.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Rune Spear | 3.818 | 3.772 – 4.018 | 3.165 – 4.51 | 71.6 | 52% / 52% | 55,856 | 173.1 | 138.7 – 225.4 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Rune Spear | 0.793 | 0.831 – 0.922 | 0.684 – 2.303 | 18.3 | 3% / 34% | 35,960 | 111.4 | 88.8 – 145.3 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Rune Spear | 4.441 | 4.383 – 4.63 | 3.681 – 5.158 | 70.1 | 59% / 58% | 57,039 | 176.8 | 141.7 – 230.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Rune Spear | 0.397 | 0.438 – 2.47 | 0.353 – 3.231 | 6.9 | 42% / 39% | 50,323 | 155.9 | 122 – 200.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Rune Spear | 1.55 | 1.53 – 1.618 | 1.267 – 1.808 | 17.4 | 24% / 9% | 112,795 | 349.5 | 282.8 – 451 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Rune Spear | 1.777 | 1.76 – 1.865 | 1.466 – 2.075 | 26.2 | 25% / 41% | 35,804 | 111 | 89.3 – 145.1 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Rune Spear | 1.374 | 1.511 – 4.526 | 1.231 – 5.854 | 22.5 | 71% / 6% | 50,575 | 156.7 | 120.4 – 201.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Rune Spear | 1.335 | 1.474 – 3.986 | 1.195 – 5.165 | 24 | 69% / 34% | 37,904 | 117.5 | 90.5 – 150.9 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Rune Spear | 0.602 | 0.665 – 1.639 | 0.536 – 2.162 | 8.6 | 31% / 91% | 128,037 | 396.8 | 319.9 – 508.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Rune Spear | 0.908 | 0.946 – 1.046 | 0.781 – 2.017 | 13.4 | 27% / 39% | 52,711 | 163.3 | 131.8 – 213.2 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Rune Spear | 0.643 | 0.669 – 0.741 | 0.554 – 1.373 | 9.5 | 2% / 9% | 130,354 | 403.9 | 326.2 – 519 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Rune Spear | 1.672 | 1.737 – 1.927 | 1.446 – 3.873 | 24.7 | 48% / 6% | 63,284 | 196.1 | 156.7 – 256.3 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Rune Spear | 1.246 | 1.233 – 1.305 | 1.026 – 1.458 | 18.7 | 19% / 91% | 118,928 | 368.5 | 298.3 – 473.4 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Rune Spear | 1.547 | 1.521 – 1.611 | 1.262 – 1.794 | 12.7 | 25% / 52% | 56,309 | 174.5 | 141 – 228.8 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Rune Spear | 1.777 | 1.761 – 1.865 | 1.467 – 2.077 | 23.5 | 25% / 46% | 69,195 | 214.4 | 172.9 – 280.7 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Rune Spear | 0.654 | 0.68 – 0.751 | 0.564 – 1.424 | 9.2 | 2% / 91% | 135,526 | 420 | 339.1 – 539.6 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Rune Spear | 3.63 | 3.588 – 3.806 | 3.018 – 4.225 | 54.5 | 53% / 37% | 49,851 | 154.5 | 124.2 – 201.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Rune Spear | 3.461 | 3.427 – 3.619 | 2.854 – 4.024 | 36.6 | 46% / 67% | 91,397 | 283.2 | 227.4 – 371.5 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Rune Spear | 2.666 | 2.643 – 2.797 | 2.202 – 3.123 | 34.3 | 35% / 66% | 93,505 | 289.8 | 232.8 – 380.5 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Rune Spear | 0.487 | 0.537 – 4.025 | 0.433 – 5.213 | 6.3 | 64% / 68% | 93,966 | 291.2 | 225.5 – 374.2 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Rune Spear | 2.68 | 2.656 – 2.81 | 2.206 – 3.124 | 32.6 | 35% / 68% | 90,355 | 280 | 225.1 – 367.3 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Rune Spear | 3.788 | 3.749 – 3.96 | 3.135 – 4.401 | 46.7 | 51% / 64% | 89,237 | 276.5 | 222.1 – 361.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Rune Spear | 2.656 | 2.621 – 2.765 | 2.179 – 3.094 | 30.3 | 39% / 46% | 64,273 | 199.2 | 160.2 – 260.9 |  | 0.01 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Rune Spear | 1.096 | 1.081 – 1.143 | 0.896 – 1.278 | 12.3 | 17% / 91% | 118,934 | 368.6 | 297.9 – 473.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Rune Spear | 2.6 | 2.572 – 2.706 | 2.131 – 3.023 | 27.2 | 38% / 48% | 81,943 | 253.9 | 204.4 – 331.9 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Rune Spear | 1.764 | 1.736 – 1.838 | 1.439 – 2.046 | 13 | 26% / 43% | 68,788 | 213.2 | 172.3 – 279.5 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Rune Spear | 0.04 | 0.044 – 1.883 | 0.035 – 2.479 | 0.5 | 33% / 53% | 75,021 | 232.5 | 186.4 – 301.2 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Rune Spear | 1.434 | 1.416 – 1.499 | 1.176 – 1.675 | 15.6 | 21% / 47% | 69,081 | 214.1 | 173.1 – 281.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Rune Spear | 1.025 | 1.012 – 1.069 | 0.839 – 1.196 | 10.5 | 17% / 91% | 130,028 | 402.9 | 325.5 – 517.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Rune Spear | 1.497 | 1.472 – 1.56 | 1.222 – 1.737 | 14.5 | 22% / 49% | 77,380 | 239.8 | 193.9 – 314.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Rune Spear | 0.99 | 0.976 – 1.032 | 0.806 – 1.151 | 9.1 | 16% / 91% | 131,738 | 408.2 | 329.7 – 523.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Rune Spear | 1.09 | 1.073 – 1.136 | 0.888 – 1.267 | 10.8 | 16% / 54% | 108,803 | 337.2 | 272.4 – 441.4 |  | 3.27 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Rune Spear | 0.936 | 0.919 – 0.973 | 0.762 – 1.086 | 6.7 | 16% / 92% | 134,862 | 417.9 | 337.3 – 537.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Rune Spear | 0 | 0 – 1.33 | 0 – 1.751 | — | 28% / 61% |  |  | 183.9 – 304.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Rune Spear | 0.706 | 0.696 – 0.736 | 0.574 – 0.819 | 6.4 | 11% / 92% | 160,086 | 496.1 | 400.4 – 637.7 |  | 5.65 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Rune Spear | 0.558 | 0.546 – 0.579 | 0.453 – 0.647 | 1.3 | 11% / 92% | 138,810 | 430.1 | 346.7 – 553.5 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Rune Spear | 2.6 | 2.559 – 2.711 | 2.125 – 3.017 | 18 | 36% / 73% | 123,155 | 381.6 | 308.8 – 500.8 |  | 0.1 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Rune Spear | 2.655 | 2.63 – 2.785 | 2.188 – 3.1 | 29.9 | 36% / 72% | 123,662 | 383.2 | 308.2 – 501.8 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Rune Spear | 0.372 | 0.385 – 0.427 | 0.321 – 0.703 | 3.6 | 11% / 92% | 177,892 | 551.3 | 443.9 – 709 |  | 19.96 | Sea of Sand |
| Wind Elemental | 78 | Stab | Rune Spear | 0.477 | 0.47 – 0.497 | 0.388 – 0.554 | 3.7 | 8% / 92% | 239,112 | 741 | 597.6 – 953 |  | 56.78 | Windy Plains |
| Baby Wurm | 79 | Stab | Rune Spear | 0 | 0 – 1.326 | 0 – 1.733 | — | 26% / 59% |  |  | 309.8 – 513.7 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Rune Spear | 0.436 | 0.451 – 0.5 | 0.375 – 0.833 | 4.4 | 13% / 92% | 161,930 | 501.8 | 404.2 – 645.3 |  | 6.69 | Dreary Barrens |
| Nightwing | 79 | Stab | Rune Spear | 1.736 | 1.914 – 3.156 | 1.555 – 4.113 | 17.6 | 52% / 72% | 110,440 | 342.2 | 274.2 – 444.6 |  | 0.06 | Dreary Barrens |
| Vampire | 79 | Stab | Rune Spear | 1.438 | 1.419 – 1.499 | 1.174 – 1.674 | 14.7 | 21% / 55% | 89,119 | 276.2 | 223.3 – 362.5 |  | 0.79 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Rune Spear | 0.566 | 0.556 – 0.59 | 0.46 – 0.657 | 3.4 | 1% / 92% | 206,078 | 638.6 | 515 – 821.4 |  | 42.63 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Rune Spear | 1.718 | 1.688 – 1.785 | 1.4 – 1.99 | 10.3 | 25% / 75% | 136,782 | 423.9 | 342.4 – 554.8 |  | 13.97 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Rune Spear | 0.846 | 0.83 – 0.88 | 0.688 – 0.981 | 5.1 | 13% / 82% | 187,177 | 580 | 468 – 757.3 |  | 29.33 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Rune Spear | 1.536 | 1.694 – 3.581 | 1.375 – 4.663 | 15 | 59% / 71% | 138,131 | 428.1 | 340 – 555.1 |  | 0.82 | Dreary Barrens |
| Moongazer | 81 | Stab | Rune Spear | 0.397 | 0.41 – 0.45 | 0.342 – 0.618 | 2.4 | 1% / 92% | 107,766 | 333.9 | 269 – 429.6 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Rune Spear | 1.623 | 1.597 – 1.691 | 1.324 – 1.883 | 11.7 | 23% / 76% | 168,175 | 521.1 | 421.2 – 682.7 |  | 12.14 | Windy Plains |
| Elder Vampire | 82 | Stab | Rune Spear | 1.323 | 1.303 – 1.379 | 1.078 – 1.535 | 9.9 | 2% / 57% | 140,831 | 436.4 | 352.5 – 571 |  | 28.78 | Dreary Barrens |
| Scar Golem | 82 | Stab | Rune Spear | 0 | 0 – 1.331 | 0 – 1.762 | — | 25% / 61% |  |  | 267.9 – 443.3 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Rune Spear | 0.876 | 0.86 – 0.911 | 0.712 – 1.016 | 5.6 | 14% / 61% | 135,060 | 418.5 | 337.7 – 547.5 |  | 35.32 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Rune Spear | 0.231 | 0.255 – 1.796 | 0.206 – 2.288 | 0.6 | 42% / 64% | 143,917 | 446 | 358.6 – 582.6 |  | 29.68 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Rune Spear | 0.32 | 0.326 – 0.355 | 0.276 – 0.435 | 1.1 | 8% / 93% | 221,792 | 687.3 | 553.9 – 884.4 |  | 67.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Rune Spear | 0.446 | 0.461 – 0.511 | 0.384 – 0.819 | 4.2 | 13% / 92% | 204,569 | 633.9 | 510.6 – 815.2 |  | 48.43 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Rune Spear | 0.369 | 0.362 – 0.383 | 0.3 – 0.429 | 2.4 | 6% / 92% | 265,602 | 823.1 | 663.6 – 1,058.8 |  | 89.68 | Windy Plains |
| Black Dragon | 85 | Stab | Rune Spear | 1.985 | 1.952 – 2.067 | 1.619 – 2.303 | 12.1 | 3% / 77% | 162,605 | 503.9 | 407.2 – 660.3 |  | 37.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Rune Spear | 1.057 | 1.041 – 1.101 | 0.86 – 1.227 | 6.2 | 16% / 77% | 195,469 | 605.7 | 488.8 – 792.2 |  | 36.3 | Windy Plains |
| Blood Imp | 86 | Stab | Rune Spear | 0.873 | 0.858 – 0.909 | 0.71 – 1.013 | 5.3 | 14% / 63% | 136,754 | 423.8 | 341.9 – 554.4 |  | 10.36 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Rune Spear | 0.529 | 0.519 – 0.551 | 0.43 – 0.614 | 3.1 | 1% / 92% | 223,672 | 693.1 | 558.9 – 891.5 |  | 79.15 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Rune Spear | 0.762 | 0.748 – 0.792 | 0.62 – 0.884 | 4.2 | 13% / 64% | 146,207 | 453.1 | 365.4 – 592.6 |  | 44.1 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Rune Spear | 1.518 | 1.488 – 1.577 | 1.236 – 1.76 | 8 | 25% / 62% | 150,528 | 466.5 | 376.6 – 609.8 |  | 39.29 | Bloodlands |
| Emerald Dragon | 88 | Stab | Rune Spear | 1.781 | 1.752 – 1.854 | 1.451 – 2.067 | 9.2 | 28% / 78% | 171,267 | 530.7 | 428.6 – 694.1 |  | 45 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Rune Spear | 1.445 | 1.416 – 1.495 | 1.175 – 1.675 | 6.7 | 25% / 63% | 156,064 | 483.6 | 390.3 – 632.5 |  | 49.6 | Bloodlands |
| Drowned Crewman | 89 | Stab | Rune Spear | 1.776 | 1.745 – 1.845 | 1.447 – 2.058 | 10.2 | 3% / 58% | 152,608 | 472.9 | 382 – 618.9 |  | 51.26 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Rune Spear | 1.314 | 1.288 – 1.36 | 1.069 – 1.524 | 6.1 | 21% / 78% | 185,129 | 573.7 | 462.9 – 750.4 |  | 49.1 | Bloodlands |
| Blood Summoner | 90 | Stab | Rune Spear | 0.467 | 0.458 – 0.484 | 0.379 – 0.542 | 2.2 | 9% / 93% | 247,326 | 766.4 | 617.9 – 986 |  | 94.6 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Rune Spear | 2.051 | 2.012 – 2.131 | 1.672 – 2.375 | 11.4 | 32% / 74% | 169,768 | 526.1 | 425.2 – 689.1 |  | 51.87 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Rune Spear | 1.482 | 1.451 – 1.532 | 1.203 – 1.719 | 2 | 25% / 82% | 174,885 | 541.9 | 436.9 – 707.8 |  | 46.84 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Rune Spear | 0.519 | 0.509 – 0.539 | 0.421 – 0.602 | 2.8 | 1% / 92% | 248,580 | 770.3 | 621.1 – 990.9 |  | 107.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Rune Spear | 1.675 | 1.644 – 1.739 | 1.364 – 1.941 | 9 | 29% / 59% | 162,481 | 503.5 | 406.6 – 658.4 |  | 61.64 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Rune Spear | 0.816 | 0.799 – 0.845 | 0.662 – 0.947 | 2 | 17% / 93% | 217,887 | 675.2 | 544.3 – 867.5 |  | 62.41 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Rune Spear | 0.746 | 0.733 – 0.777 | 0.606 – 0.865 | 3.8 | 13% / 63% | 174,125 | 539.6 | 435.2 – 705.6 |  | 67.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Rune Spear | 1.271 | 1.247 – 1.32 | 1.034 – 1.473 | 7.7 | 19% / 79% | 243,767 | 755.4 | 609.8 – 987.6 |  | 101.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Rune Spear | 0 | 0 – 0.828 | 0 – 1.087 | — | 18% / 71% |  |  | 360.2 – 598.9 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Rune Spear | 0.001 | 0.001 – 0.565 | 0.001 – 0.741 | 0 | 11% / 67% | 155,645 | 482.3 | 387.7 – 630.2 |  | 44.09 | Storm Valley |
| Storm Dragon | 92 | Stab | Rune Spear | 1.598 | 1.566 – 1.655 | 1.298 – 1.854 | 3.4 | 25% / 8% | 165,277 | 512.2 | 413.1 – 669.6 |  | 39.34 | Storm Valley |
| Storm Elemental | 92 | Stab | Rune Spear | 0.416 | 0.409 – 0.433 | 0.338 – 0.483 | 2.4 | 8% / 93% | 187,959 | 582.5 | 469.6 – 749.3 |  | 28.74 | Storm Valley |
| Storm Fang | 92 | Stab | Rune Spear | 0.778 | 0.763 – 0.81 | 0.633 – 0.903 | 4.7 | 13% / 67% | 179,044 | 554.8 | 447.6 – 725.9 |  | 48.96 | Storm Valley |
| Storm Lynx | 92 | Stab | Rune Spear | 1.745 | 1.712 – 1.812 | 1.423 – 2.021 | 11.2 | 26% / 79% | 184,774 | 572.6 | 462.8 – 749.9 |  | 40.33 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Rune Spear | 1.638 | 1.612 – 1.704 | 1.335 – 1.901 | 9.4 | 25% / 78% | 215,309 | 667.2 | 538.8 – 872.7 |  | 91.46 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Rune Spear | 0.666 | 0.655 – 0.694 | 0.541 – 0.773 | 3.9 | 11% / 67% | 161,344 | 500 | 403.3 – 653.9 |  | 78.57 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Rune Spear | 1.395 | 1.371 – 1.448 | 1.136 – 1.617 | 8.7 | 23% / 64% | 154,340 | 478.3 | 386.2 – 625.3 |  | 37.4 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Rune Spear | 0.332 | 0.367 – 2.742 | 0.294 – 3.61 | 2.4 | 49% / 78% | 164,379 | 509.4 | 409.9 – 662.1 |  | 52.7 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Rune Spear | 0.002 | 0.002 – 0.775 | 0.002 – 1.023 | 0 | 17% / 93% | 218,132 | 676 | 543.3 – 863.2 |  | 93.82 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Rune Spear | 0.399 | 0.392 – 0.414 | 0.324 – 0.463 | 2.3 | 7% / 93% | 286,256 | 887.1 | 715.2 – 1,141.2 |  | 155.45 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Rune Spear | 0.628 | 0.615 – 0.651 | 0.51 – 0.729 | 2.2 | 11% / 67% | 146,155 | 452.9 | 365.1 – 591.6 |  | 41.8 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Rune Spear | 0 | 0 – 1.22 | 0 – 1.604 | — | 24% / 64% |  |  | 345.2 – 571.7 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Rune Spear | 0.011 | 0.012 – 2.11 | 0.009 – 2.789 | 0.1 | 38% / 77% | 166,357 | 515.5 | 414.4 – 670.8 |  | 55.2 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Rune Spear | 0 | 0 – 0.732 | 0 – 0.96 | — | 16% / 93% |  |  | 422.4 – 671.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Rune Spear | 1.298 | 1.272 – 1.344 | 1.055 – 1.506 | 4.7 | 23% / 65% | 182,683 | 566.1 | 456.7 – 740.7 |  | 71.97 | Drowned Abyss |
| Drowned One | 95 | Stab | Rune Spear | 0.416 | 0.407 – 0.431 | 0.338 – 0.482 | 1.8 | 8% / 93% | 273,489 | 847.5 | 683.2 – 1,090.3 |  | 122.84 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Rune Spear | 1.542 | 1.511 – 1.602 | 1.254 – 1.788 | 6.5 | 25% / 79% | 166,527 | 516 | 416.5 – 674.9 |  | 21.43 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Rune Spear | 0.409 | 0.4 – 0.424 | 0.332 – 0.474 | 1.4 | 8% / 93% | 238,534 | 739.2 | 595.8 – 951 |  | 108.58 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Rune Spear | 0.304 | 0.297 – 0.314 | 0.246 – 0.351 | 0.1 | 6% / 93% | 144,687 | 448.4 | 361.3 – 575 |  | 40.3 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Rune 2H Sword | 0.307 | 0.294 – 0.352 | 0.231 – 1.313 | 459.9 | 92% / 2% | 16 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Rune 2H Sword | 0.312 | 0.3 – 0.361 | 0.235 – 1.431 | 468.6 | 92% / 3% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Rune 2H Sword | 0.302 | 0.291 – 0.347 | 0.229 – 1.18 | 453.3 | 91% / 25% | 382 | 1.2 | 0.9 – 1.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Rune 2H Sword | 0.57 | 0.547 – 0.647 | 0.434 – 1.359 | 427.1 | 9% / 3% | 57 | 0.2 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Rune 2H Sword | 0.575 | 0.551 – 0.654 | 0.438 – 1.508 | 431.2 | 91% / 4% | 25 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Rune 2H Sword | 0.681 | 0.656 – 0.771 | 0.525 – 1.407 | 408.8 | 9% / 4% | 72 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Rune 2H Sword | 0.735 | 0.714 – 0.828 | 0.575 – 1.284 | 367.3 | 85% / 52% | 2,060 | 6.4 | 4.9 – 8.8 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Rune 2H Sword | 0.649 | 0.633 – 0.734 | 0.504 – 1.378 | 389.4 | 86% / 6% | 256 | 0.8 | 0.6 – 1.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Rune 2H Sword | 0.877 | 0.854 – 0.986 | 0.68 – 1.447 | 376 | 88% / 6% | 144 | 0.4 | 0.3 – 0.6 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Rune 2H Sword | 0.795 | 0.769 – 0.9 | 0.618 – 1.519 | 397.5 | 88% / 1% | 311 | 1 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Rune 2H Sword | 1.237 | 1.21 – 1.338 | 1.017 – 1.631 | 231.9 | 85% / 9% | 474 | 1.5 | 1.1 – 1.9 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Rune 2H Sword | 0.915 | 0.885 – 1.029 | 0.73 – 1.462 | 343.1 | 83% / 7% | 337 | 1.1 | 0.8 – 1.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Rune 2H Sword | 0.745 | 0.725 – 0.834 | 0.601 – 1.191 | 319.2 | 74% / 72% | 6,429 | 19.9 | 15.4 – 27.2 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Rune 2H Sword | 0.957 | 0.944 – 1.036 | 0.788 – 1.33 | 220.8 | 71% / 76% | 12,958 | 40.1 | 31.7 – 52.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Rune 2H Sword | 1.064 | 1.036 – 1.187 | 0.859 – 1.609 | 319.2 | 81% / 18% | 2,787 | 8.6 | 6.7 – 11.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Rune 2H Sword | 1.227 | 1.2 – 1.341 | 0.998 – 1.732 | 263 | 8% / 17% | 4,522 | 14 | 10.9 – 18.5 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Rune 2H Sword | 1.194 | 1.174 – 1.298 | 0.981 – 1.648 | 238.7 | 8% / 11% | 1,468 | 4.5 | 3.5 – 6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Rune 2H Sword | 0.916 | 0.895 – 1.007 | 0.743 – 1.334 | 274.9 | 7% / 13% | 3,045 | 9.4 | 7.3 – 12.5 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Rune 2H Sword | 0.878 | 0.866 – 0.924 | 0.725 – 1.047 | 87.8 | 53% / 83% | 25,272 | 78.3 | 62.1 – 100.8 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Rune 2H Sword | 1.327 | 1.306 – 1.43 | 1.099 – 1.74 | 209.4 | 75% / 23% | 8,337 | 25.8 | 20.4 – 33.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Rune 2H Sword | 0.792 | 0.783 – 0.843 | 0.658 – 0.987 | 132 | 47% / 83% | 27,409 | 84.9 | 67.2 – 109.3 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Rune 2H Sword | 0.71 | 0.701 – 0.765 | 0.592 – 0.951 | 152.1 | 47% / 83% | 33,099 | 102.6 | 80.8 – 133.2 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Rune 2H Sword | 1.114 | 1.088 – 1.227 | 0.902 – 1.568 | 278.6 | 75% / 26% | 6,364 | 19.7 | 15.3 – 26.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Rune 2H Sword | 1.376 | 1.351 – 1.471 | 1.145 – 1.729 | 179.4 | 72% / 3% | 14,532 | 45 | 35.5 – 58.7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Rune 2H Sword | 1.395 | 1.373 – 1.492 | 1.165 – 1.777 | 174.4 | 74% / 31% | 10,896 | 33.8 | 26.5 – 44.1 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Rune 2H Sword | 0.603 | 0.6 – 0.646 | 0.502 – 0.792 | 129.3 | 39% / 86% | 37,833 | 117.2 | 92.7 – 150.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Rune 2H Sword | 1.052 | 1.039 – 1.117 | 0.876 – 1.29 | 126.3 | 55% / 19% | 6,690 | 20.7 | 16.4 – 26.8 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Rune 2H Sword | 0.76 | 0.85 – 1.339 | 0.687 – 1.786 | 91.2 | 79% / 31% | 6,993 | 21.7 | 15.9 – 27.5 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Rune 2H Sword | 0.864 | 0.854 – 0.912 | 0.717 – 1.055 | 96 | 43% / 22% | 15,485 | 48 | 38 – 61.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Rune 2H Sword | 1.098 | 1.082 – 1.167 | 0.913 – 1.37 | 143.2 | 6% / 22% | 10,124 | 31.4 | 24.8 – 40.7 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Rune 2H Sword | 1.308 | 1.292 – 1.388 | 1.087 – 1.6 | 130.8 | 7% / 21% | 11,188 | 34.7 | 27.4 – 44.9 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Rune 2H Sword | 0.217 | 0.229 – 0.254 | 0.188 – 0.653 | 21.7 | 31% / 87% | 49,401 | 153.1 | 121.3 – 199.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Rune 2H Sword | 1.504 | 1.478 – 1.589 | 1.25 – 1.809 | 141 | 72% / 37% | 21,631 | 67 | 53.1 – 86.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Rune 2H Sword | 0.814 | 0.805 – 0.862 | 0.675 – 0.996 | 81.4 | 41% / 23% | 15,822 | 49 | 39 – 63.9 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Rune 2H Sword | 0.552 | 0.547 – 0.586 | 0.46 – 0.672 | 61.4 | 3% / 87% | 46,268 | 143.4 | 115.3 – 186 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Rune 2H Sword | 1.382 | 1.359 – 1.473 | 1.156 – 1.733 | 159.5 | 71% / 36% | 14,569 | 45.1 | 35.4 – 58.7 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Rune 2H Sword | 0.921 | 0.908 – 0.968 | 0.76 – 1.098 | 86.3 | 45% / 23% | 10,463 | 32.4 | 25.8 – 42.1 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Rune 2H Sword | 1.42 | 1.395 – 1.509 | 1.181 – 1.724 | 142 | 7% / 38% | 17,266 | 53.5 | 42.4 – 69.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Rune 2H Sword | 0.504 | 0.501 – 0.534 | 0.417 – 0.6 | 45.8 | 26% / 88% | 92,425 | 286.4 | 230 – 370.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Rune 2H Sword | 1.292 | 1.275 – 1.344 | 1.058 – 1.496 | 47.3 | 63% / 52% | 31,605 | 97.9 | 78.7 – 128.1 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Rune 2H Sword | 1.355 | 1.336 – 1.414 | 1.122 – 1.584 | 76.7 | 59% / 47% | 31,027 | 96.2 | 76.8 – 125.5 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Rune 2H Sword | 0.881 | 0.872 – 0.931 | 0.731 – 1.08 | 94.4 | 45% / 23% | 15,295 | 47.4 | 37.6 – 61.1 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Rune 2H Sword | 1.385 | 1.364 – 1.464 | 1.15 – 1.671 | 115.4 | 64% / 41% | 28,542 | 88.5 | 69.9 – 114.2 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Rune 2H Sword | 0.542 | 0.572 – 0.658 | 0.471 – 1.522 | 65 | 7% / 4% | 31,177 | 96.6 | 72.2 – 124.5 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Rune 2H Sword | 0.44 | 0.438 – 0.466 | 0.364 – 0.527 | 37.7 | 23% / 89% | 53,374 | 165.4 | 132.8 – 214.6 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Rune 2H Sword | 0.428 | 0.475 – 1.163 | 0.385 – 1.501 | 35.7 | 68% / 25% | 11,180 | 34.6 | 26.2 – 44.5 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Rune 2H Sword | 1.46 | 1.434 – 1.533 | 1.204 – 1.748 | 115.2 | 68% / 41% | 18,364 | 56.9 | 45 – 73.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Rune 2H Sword | 1.041 | 1.027 – 1.091 | 0.86 – 1.239 | 82.2 | 51% / 26% | 17,939 | 55.6 | 44.3 – 72.4 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Rune 2H Sword | 0.308 | 0.325 – 0.364 | 0.267 – 0.879 | 33 | 39% / 25% | 23,714 | 73.5 | 57.1 – 95.8 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Rune 2H Sword | 1.344 | 1.324 – 1.411 | 1.108 – 1.595 | 96 | 61% / 53% | 38,909 | 120.6 | 95.6 – 155.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Rune 2H Sword | 0.287 | 0.301 – 0.335 | 0.248 – 0.807 | 23.3 | 35% / 28% | 19,347 | 60 | 47.6 – 78.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Rune 2H Sword | 0.796 | 0.788 – 0.841 | 0.661 – 0.942 | 66.4 | 38% / 26% | 17,870 | 55.4 | 44.5 – 72 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Rune 2H Sword | 0.266 | 0.281 – 0.315 | 0.23 – 0.74 | 24.2 | 33% / 3% | 32,428 | 100.5 | 79.7 – 131.1 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Rune 2H Sword | 1.064 | 1.054 – 1.117 | 0.882 – 1.244 | 49.1 | 5% / 33% | 24,857 | 77 | 61.9 – 100.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Rune 2H Sword | 1.433 | 1.407 – 1.498 | 1.181 – 1.693 | 95.5 | 64% / 46% | 37,254 | 115.5 | 91.5 – 148.7 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Rune 2H Sword | 0.973 | 0.963 – 1.027 | 0.807 – 1.185 | 104.3 | 46% / 49% | 50,627 | 156.9 | 124 – 202.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Rune 2H Sword | 0.685 | 0.679 – 0.721 | 0.568 – 0.808 | 44.7 | 32% / 32% | 24,702 | 76.5 | 61.5 – 100.2 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Rune 2H Sword | 0.233 | 0.233 – 0.247 | 0.193 – 0.279 | 17.5 | 11% / 31% | 32,343 | 100.2 | 81.1 – 131.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Rune 2H Sword | 0.156 | 0.164 – 0.182 | 0.135 – 0.433 | 13.4 | 2% / 9% | 104,230 | 323 | 259.2 – 418.3 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Rune 2H Sword | 0.317 | 0.316 – 0.338 | 0.265 – 0.395 | 47.5 | 18% / 9% | 118,582 | 367.5 | 295.2 – 475.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Rune 2H Sword | 0.102 | 0.112 – 0.554 | 0.09 – 0.727 | 6.3 | 34% / 9% | 65,138 | 201.8 | 159.1 – 259.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Rune 2H Sword | 0.697 | 0.691 – 0.733 | 0.577 – 0.822 | 44.5 | 33% / 3% | 30,642 | 95 | 76.2 – 124.3 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Rune 2H Sword | 1.066 | 1.054 – 1.114 | 0.875 – 1.238 | 43.2 | 46% / 59% | 61,995 | 192.1 | 154.3 – 251.5 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Rune 2H Sword | 0.419 | 0.415 – 0.439 | 0.346 – 0.489 | 24.6 | 21% / 9% | 71,519 | 221.6 | 178.5 – 287.1 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Rune 2H Sword | 1.101 | 1.088 – 1.16 | 0.912 – 1.3 | 68.8 | 5% / 52% | 56,028 | 173.6 | 139.3 – 225.9 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Rune 2H Sword | 0.286 | 0.301 – 0.335 | 0.248 – 0.854 | 22 | 38% / 34% | 35,821 | 111 | 88 – 144.7 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Rune 2H Sword | 1.095 | 1.084 – 1.145 | 0.912 – 1.279 | 57.6 | 48% / 58% | 57,821 | 179.2 | 144 – 233 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Rune 2H Sword | 0.181 | 0.199 – 0.895 | 0.161 – 1.167 | 10.4 | 51% / 39% | 50,139 | 155.4 | 120.5 – 199.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Rune 2H Sword | 0.349 | 0.344 – 0.365 | 0.286 – 0.409 | 13.1 | 18% / 9% | 113,306 | 351.1 | 283.8 – 451.9 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Rune 2H Sword | 0.845 | 0.837 – 0.889 | 0.7 – 0.991 | 41.6 | 4% / 41% | 35,229 | 109.2 | 87.7 – 142.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Rune 2H Sword | 0.43 | 0.473 – 1.243 | 0.385 – 1.615 | 23.5 | 65% / 6% | 50,523 | 156.6 | 120.7 – 201.2 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Rune 2H Sword | 0.3 | 0.333 – 0.805 | 0.269 – 1.052 | 18 | 46% / 34% | 38,143 | 118.2 | 92.7 – 152.4 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Rune 2H Sword | 0.154 | 0.17 – 0.377 | 0.137 – 0.499 | 7.3 | 23% / 91% | 128,206 | 397.3 | 320.5 – 510.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Rune 2H Sword | 0.334 | 0.348 – 0.386 | 0.287 – 0.762 | 16.4 | 34% / 39% | 52,547 | 162.8 | 130.8 – 212.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Rune 2H Sword | 0.169 | 0.176 – 0.195 | 0.145 – 0.372 | 8.3 | 18% / 9% | 130,514 | 404.4 | 326.4 – 519.8 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Rune 2H Sword | 0.564 | 0.586 – 0.649 | 0.489 – 1.354 | 27.8 | 55% / 6% | 63,080 | 195.5 | 155.5 – 255.4 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Rune 2H Sword | 0.339 | 0.335 – 0.355 | 0.279 – 0.397 | 17 | 17% / 91% | 119,142 | 369.2 | 298.7 – 474 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Rune 2H Sword | 0.352 | 0.346 – 0.367 | 0.286 – 0.409 | 9.6 | 19% / 52% | 56,487 | 175.1 | 141.4 – 229 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Rune 2H Sword | 0.41 | 0.406 – 0.429 | 0.338 – 0.48 | 18.1 | 19% / 46% | 69,587 | 215.6 | 174.5 – 282.9 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Rune 2H Sword | 0.143 | 0.148 – 0.164 | 0.123 – 0.322 | 6.7 | 15% / 91% | 135,877 | 421.1 | 339.6 – 541.6 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Rune 2H Sword | 0.537 | 0.532 – 0.564 | 0.444 – 0.628 | 26.9 | 25% / 37% | 51,335 | 159.1 | 128.1 – 207.9 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Rune 2H Sword | 0.814 | 0.803 – 0.845 | 0.664 – 0.944 | 28.7 | 35% / 67% | 92,164 | 285.6 | 229.8 – 373.7 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Rune 2H Sword | 0.986 | 0.976 – 1.033 | 0.816 – 1.151 | 42.3 | 44% / 66% | 92,717 | 287.3 | 230.7 – 376 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Rune 2H Sword | 0.166 | 0.184 – 1.029 | 0.148 – 1.352 | 7.2 | 55% / 68% | 93,881 | 290.9 | 227.3 – 374 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Rune 2H Sword | 0.996 | 0.985 – 1.039 | 0.819 – 1.157 | 40.4 | 43% / 68% | 89,613 | 277.7 | 222.9 – 363.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Rune 2H Sword | 0.873 | 0.866 – 0.918 | 0.723 – 1.023 | 35.9 | 39% / 64% | 90,273 | 279.7 | 224.7 – 367.1 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Rune 2H Sword | 0.367 | 0.363 – 0.385 | 0.301 – 0.431 | 13.9 | 18% / 46% | 65,375 | 202.6 | 163.8 – 265.8 |  | 0.01 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Rune 2H Sword | 0.245 | 0.242 – 0.257 | 0.201 – 0.288 | 9.2 | 13% / 91% | 119,318 | 369.8 | 298.6 – 475.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Rune 2H Sword | 0.361 | 0.357 – 0.377 | 0.296 – 0.422 | 12.6 | 17% / 48% | 83,198 | 257.8 | 208.4 – 338 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Rune 2H Sword | 0.236 | 0.232 – 0.246 | 0.192 – 0.274 | 5.8 | 12% / 43% | 69,301 | 214.8 | 173.3 – 280.9 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Rune 2H Sword | 0.038 | 0.042 – 0.848 | 0.034 – 1.107 | 1.5 | 5% / 53% | 74,943 | 232.2 | 182.8 – 299.4 |  | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Rune 2H Sword | 0.558 | 0.55 – 0.581 | 0.456 – 0.649 | 20.2 | 27% / 47% | 68,752 | 213.1 | 172.3 – 279.3 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Rune 2H Sword | 0.234 | 0.231 – 0.245 | 0.191 – 0.273 | 8 | 12% / 91% | 130,363 | 404 | 326.1 – 519 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Rune 2H Sword | 0.714 | 0.705 – 0.744 | 0.586 – 0.833 | 23 | 35% / 49% | 76,696 | 237.7 | 191.7 – 311.2 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Rune 2H Sword | 0.227 | 0.223 – 0.236 | 0.185 – 0.263 | 7 | 12% / 91% | 132,028 | 409.1 | 330.2 – 525.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Rune 2H Sword | 0.424 | 0.419 – 0.442 | 0.346 – 0.494 | 14 | 2% / 54% | 108,443 | 336.1 | 271.7 – 440.9 |  | 3.26 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Rune 2H Sword | 0.211 | 0.208 – 0.22 | 0.172 – 0.245 | 5.1 | 12% / 92% | 135,092 | 418.6 | 337.7 – 538.3 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Rune 2H Sword | 0 | 0 – 0.635 | 0 – 0.831 | — | 44% / 61% |  |  | 183.3 – 303.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Rune 2H Sword | 0.191 | 0.188 – 0.199 | 0.156 – 0.222 | 5.8 | 1% / 92% | 160,191 | 496.4 | 400.6 – 638.2 |  | 5.66 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Rune 2H Sword | 0.127 | 0.124 – 0.131 | 0.103 – 0.147 | 1 | 8% / 92% | 138,856 | 430.3 | 346.8 – 553.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Rune 2H Sword | 0.593 | 0.583 – 0.618 | 0.484 – 0.688 | 13.7 | 28% / 73% | 123,708 | 383.4 | 309.9 – 502.9 |  | 0.1 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Rune 2H Sword | 0.766 | 0.759 – 0.804 | 0.632 – 0.893 | 28.7 | 34% / 72% | 123,808 | 383.7 | 308.7 – 502 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Rune 2H Sword | 0.099 | 0.102 – 0.114 | 0.085 – 0.193 | 3.2 | 1% / 92% | 177,968 | 551.5 | 444 – 709.4 |  | 19.96 | Sea of Sand |
| Wind Elemental | 78 | Slash | Rune 2H Sword | 0.107 | 0.105 – 0.112 | 0.087 – 0.124 | 2.8 | 6% / 92% | 239,342 | 741.7 | 598 – 954 |  | 56.83 | Windy Plains |
| Baby Wurm | 79 | Slash | Rune 2H Sword | 0 | 0 – 0.62 | 0 – 0.81 | — | 41% / 59% |  |  | 308.9 – 511.5 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Rune 2H Sword | 0.116 | 0.12 – 0.133 | 0.1 – 0.228 | 3.9 | 12% / 92% | 162,014 | 502.1 | 404.3 – 645.7 |  | 6.7 | Dreary Barrens |
| Nightwing | 79 | Slash | Rune 2H Sword | 0.616 | 0.678 – 1.047 | 0.551 – 1.363 | 20.8 | 57% / 72% | 110,074 | 341.1 | 272.4 – 444 |  | 0.06 | Dreary Barrens |
| Vampire | 79 | Slash | Rune 2H Sword | 0.328 | 0.323 – 0.342 | 0.268 – 0.382 | 11.2 | 16% / 55% | 89,446 | 277.2 | 224 – 363 |  | 0.79 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Rune 2H Sword | 0.154 | 0.152 – 0.161 | 0.126 – 0.179 | 3.1 | 9% / 92% | 206,143 | 638.8 | 515.1 – 821.7 |  | 42.64 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Rune 2H Sword | 0.64 | 0.63 – 0.667 | 0.522 – 0.742 | 12.8 | 31% / 75% | 136,431 | 422.8 | 341.7 – 554.3 |  | 13.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Rune 2H Sword | 0.333 | 0.326 – 0.346 | 0.271 – 0.386 | 6.7 | 17% / 82% | 186,875 | 579.1 | 467.4 – 756.1 |  | 29.29 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Rune 2H Sword | 0.488 | 0.536 – 1.036 | 0.437 – 1.347 | 15.9 | 56% / 71% | 138,006 | 427.7 | 340.8 – 555.6 |  | 0.82 | Dreary Barrens |
| Moongazer | 81 | Slash | Rune 2H Sword | 0.106 | 0.11 – 0.12 | 0.091 – 0.169 | 2.1 | 9% / 92% | 107,794 | 334 | 269.1 – 429.7 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Rune 2H Sword | 0.366 | 0.36 – 0.381 | 0.298 – 0.425 | 8.8 | 17% / 76% | 168,680 | 522.7 | 422.1 – 683.4 |  | 12.17 | Windy Plains |
| Elder Vampire | 82 | Slash | Rune 2H Sword | 0.305 | 0.3 – 0.317 | 0.248 – 0.354 | 7.6 | 15% / 57% | 141,164 | 437.4 | 353.1 – 571.9 |  | 28.85 | Dreary Barrens |
| Scar Golem | 82 | Slash | Rune 2H Sword | 0 | 0 – 0.625 | 0 – 0.827 | — | 39% / 61% |  |  | 266.5 – 439.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Rune 2H Sword | 0.442 | 0.435 – 0.459 | 0.36 – 0.512 | 9.5 | 23% / 61% | 134,528 | 416.9 | 336.7 – 545.3 |  | 35.18 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Rune 2H Sword | 0.043 | 0.047 – 0.254 | 0.038 – 0.325 | 0.4 | 2% / 64% | 143,950 | 446.1 | 358.8 – 582.8 |  | 29.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Rune 2H Sword | 0.086 | 0.088 – 0.096 | 0.074 – 0.119 | 0.9 | 7% / 93% | 221,817 | 687.4 | 553.9 – 884.5 |  | 67.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Rune 2H Sword | 0.098 | 0.101 – 0.113 | 0.084 – 0.185 | 3.1 | 1% / 92% | 204,804 | 634.7 | 510.9 – 816.3 |  | 48.49 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Rune 2H Sword | 0.102 | 0.099 – 0.105 | 0.082 – 0.118 | 2.2 | 6% / 92% | 265,657 | 823.2 | 663.7 – 1,059 |  | 89.7 | Windy Plains |
| Black Dragon | 85 | Slash | Rune 2H Sword | 0.448 | 0.442 – 0.468 | 0.365 – 0.521 | 9.1 | 22% / 77% | 163,106 | 505.4 | 408.2 – 661 |  | 37.22 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Rune 2H Sword | 0.412 | 0.405 – 0.428 | 0.336 – 0.478 | 8.1 | 2% / 77% | 195,095 | 604.6 | 488.1 – 790.3 |  | 36.23 | Windy Plains |
| Blood Imp | 86 | Slash | Rune 2H Sword | 0.199 | 0.196 – 0.207 | 0.162 – 0.231 | 4 | 11% / 63% | 136,933 | 424.3 | 342.3 – 555 |  | 10.38 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Rune 2H Sword | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 2.3 | 7% / 92% | 223,846 | 693.7 | 559.3 – 892.4 |  | 79.21 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Rune 2H Sword | 0.385 | 0.378 – 0.401 | 0.314 – 0.447 | 7 | 21% / 64% | 145,781 | 451.8 | 364.6 – 590.7 |  | 43.97 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Rune 2H Sword | 0.203 | 0.2 – 0.212 | 0.165 – 0.236 | 3.6 | 11% / 62% | 151,216 | 468.6 | 377.9 – 612.7 |  | 39.47 | Bloodlands |
| Emerald Dragon | 88 | Slash | Rune 2H Sword | 0.406 | 0.4 – 0.423 | 0.331 – 0.472 | 7 | 21% / 78% | 171,653 | 531.9 | 429.3 – 695.6 |  | 45.1 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Rune 2H Sword | 0.195 | 0.191 – 0.202 | 0.158 – 0.226 | 3 | 11% / 63% | 156,652 | 485.4 | 391.4 – 634.4 |  | 49.78 | Bloodlands |
| Drowned Crewman | 89 | Slash | Rune 2H Sword | 0.247 | 0.242 – 0.257 | 0.201 – 0.287 | 4.7 | 14% / 58% | 153,466 | 475.6 | 383.6 – 622.2 |  | 51.55 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Rune 2H Sword | 0.498 | 0.488 – 0.516 | 0.405 – 0.577 | 7.7 | 26% / 78% | 184,826 | 572.8 | 462.4 – 748.8 |  | 49.02 | Bloodlands |
| Blood Summoner | 90 | Slash | Rune 2H Sword | 0.105 | 0.103 – 0.109 | 0.086 – 0.122 | 1.6 | 7% / 93% | 247,462 | 766.9 | 618.2 – 986.6 |  | 94.65 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Rune 2H Sword | 0.585 | 0.576 – 0.608 | 0.477 – 0.678 | 10.8 | 3% / 74% | 169,865 | 526.4 | 425.4 – 689.2 |  | 51.9 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Rune 2H Sword | 0.336 | 0.329 – 0.348 | 0.273 – 0.39 | 1.5 | 18% / 82% | 174,973 | 542.2 | 437.1 – 708.1 |  | 46.87 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Rune 2H Sword | 0.141 | 0.139 – 0.147 | 0.114 – 0.164 | 2.5 | 9% / 92% | 248,647 | 770.5 | 621.3 – 991.2 |  | 107.26 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Rune 2H Sword | 0.231 | 0.227 – 0.24 | 0.188 – 0.268 | 4.1 | 13% / 59% | 163,292 | 506 | 408.1 – 661.8 |  | 61.95 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Rune 2H Sword | 0.185 | 0.182 – 0.192 | 0.15 – 0.215 | 1.5 | 13% / 93% | 217,994 | 675.5 | 544.5 – 867.9 |  | 62.45 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Rune 2H Sword | 0.293 | 0.287 – 0.304 | 0.238 – 0.339 | 5 | 17% / 63% | 173,914 | 538.9 | 434.8 – 705.1 |  | 67.73 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Rune 2H Sword | 0.483 | 0.475 – 0.502 | 0.394 – 0.56 | 9.8 | 24% / 79% | 243,249 | 753.8 | 608.8 – 986.2 |  | 101.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Rune 2H Sword | 0 | 0 – 0.402 | 0 – 0.527 | — | 3% / 71% |  |  | 360.1 – 598.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Rune 2H Sword | 0.004 | 0.004 – 0.287 | 0.003 – 0.378 | 0.1 | 19% / 67% | 155,636 | 482.3 | 387.7 – 630.1 |  | 44.09 | Storm Valley |
| Storm Dragon | 92 | Slash | Rune 2H Sword | 0.364 | 0.357 – 0.377 | 0.296 – 0.422 | 2.6 | 19% / 8% | 165,416 | 512.6 | 413.3 – 669.7 |  | 39.37 | Storm Valley |
| Storm Elemental | 92 | Slash | Rune 2H Sword | 0.114 | 0.112 – 0.119 | 0.093 – 0.132 | 2.2 | 7% / 93% | 187,999 | 582.6 | 469.7 – 749.5 |  | 28.75 | Storm Valley |
| Storm Fang | 92 | Slash | Rune 2H Sword | 0.178 | 0.174 – 0.184 | 0.144 – 0.206 | 3.6 | 1% / 67% | 179,252 | 555.5 | 448 – 726.3 |  | 49.01 | Storm Valley |
| Storm Lynx | 92 | Slash | Rune 2H Sword | 0.396 | 0.389 – 0.411 | 0.322 – 0.459 | 8.5 | 19% / 79% | 185,296 | 574.2 | 463.6 – 750.6 |  | 40.44 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Rune 2H Sword | 0.472 | 0.465 – 0.493 | 0.385 – 0.548 | 9.1 | 24% / 78% | 215,390 | 667.5 | 539 – 872.9 |  | 91.5 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Rune 2H Sword | 0.339 | 0.334 – 0.353 | 0.276 – 0.393 | 6.7 | 19% / 67% | 160,891 | 498.6 | 402.4 – 652 |  | 78.35 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Rune 2H Sword | 0.188 | 0.185 – 0.196 | 0.153 – 0.218 | 3.9 | 1% / 64% | 155,097 | 480.6 | 387.6 – 628.5 |  | 37.58 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Rune 2H Sword | 0.101 | 0.111 – 0.636 | 0.089 – 0.841 | 2.4 | 38% / 78% | 164,375 | 509.4 | 409.9 – 663.1 |  | 52.7 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Rune 2H Sword | 0.003 | 0.003 – 0.212 | 0.003 – 0.279 | 0.1 | 15% / 93% | 218,119 | 675.9 | 543.3 – 863.8 |  | 93.82 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Rune 2H Sword | 0.109 | 0.107 – 0.113 | 0.088 – 0.126 | 2 | 7% / 93% | 286,317 | 887.2 | 715.3 – 1,141.4 |  | 155.48 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Rune 2H Sword | 0.321 | 0.315 – 0.333 | 0.261 – 0.373 | 3.8 | 19% / 67% | 145,921 | 452.2 | 364.7 – 591.3 |  | 41.74 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Rune 2H Sword | 0.001 | 0.001 – 0.56 | 0.001 – 0.74 | 0 | 37% / 64% | 145,048 | 449.5 | 361.3 – 586 |  | 55.43 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Rune 2H Sword | 0.015 | 0.016 – 0.738 | 0.013 – 0.975 | 0.3 | 45% / 77% | 166,314 | 515.4 | 414.3 – 670 |  | 55.18 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Rune 2H Sword | 0 | 0 – 0.199 | 0 – 0.261 | — | 15% / 93% |  |  | 422.6 – 672.2 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Rune 2H Sword | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 2.1 | 1% / 65% | 183,174 | 567.6 | 457.6 – 741.4 |  | 72.16 | Drowned Abyss |
| Drowned One | 95 | Slash | Rune 2H Sword | 0.093 | 0.091 – 0.097 | 0.076 – 0.108 | 1.3 | 6% / 93% | 273,615 | 847.9 | 683.5 – 1,090.9 |  | 122.9 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Rune 2H Sword | 0.442 | 0.434 – 0.46 | 0.36 – 0.513 | 6.2 | 24% / 79% | 166,576 | 516.2 | 416.6 – 675.1 |  | 21.44 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Rune 2H Sword | 0.092 | 0.09 – 0.096 | 0.075 – 0.107 | 1.1 | 6% / 93% | 238,619 | 739.5 | 596 – 951.5 |  | 108.61 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Rune 2H Sword | 0.083 | 0.082 – 0.086 | 0.068 – 0.097 | 0.1 | 6% / 93% | 144,689 | 448.4 | 361.3 – 575 |  | 40.3 | Kraken's Domain (dungeon) |

### Mốc 70

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Dawnsteel Spear | 1.078 | 1.038 – 1.253 | 0.804 – 4.937 | 485.3 | 93% / 2% | 12 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Dawnsteel Spear | 1.085 | 1.043 – 1.262 | 0.807 – 5.391 | 488.1 | 93% / 2% | 7 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Dawnsteel Spear | 1.063 | 1.023 – 1.233 | 0.795 – 4.437 | 478.3 | 92% / 22% | 318 | 0.4 | 0.3 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Dawnsteel Spear | 2.011 | 1.928 – 2.307 | 1.522 – 5.162 | 452.6 | 92% / 3% | 43 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Dawnsteel Spear | 2.032 | 1.944 – 2.33 | 1.536 – 5.664 | 457.1 | 93% / 3% | 18 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Dawnsteel Spear | 2.423 | 2.32 – 2.76 | 1.841 – 5.246 | 436.1 | 91% / 3% | 53 | 0.1 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Dawnsteel Spear | 2.673 | 2.581 – 3.027 | 2.072 – 4.89 | 400.9 | 89% / 46% | 1,717 | 1.9 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Dawnsteel Spear | 2.375 | 2.292 – 2.702 | 1.81 – 5.088 | 427.5 | 87% / 5% | 187 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Dawnsteel Spear | 3.079 | 2.978 – 3.481 | 2.391 – 5.445 | 395.9 | 89% / 4% | 107 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Dawnsteel Spear | 2.824 | 2.716 – 3.208 | 2.157 – 5.777 | 423.7 | 9% / 8% | 204 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Dawnsteel Spear | 4.492 | 4.401 – 4.888 | 3.666 – 6.21 | 252.7 | 85% / 7% | 312 | 0.3 | 0.3 – 0.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Dawnsteel Spear | 3.479 | 3.37 – 3.928 | 2.7 – 5.559 | 391.4 | 9% / 5% | 225 | 0.2 | 0.2 – 0.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Dawnsteel Spear | 2.861 | 2.78 – 3.242 | 2.24 – 4.821 | 367.9 | 83% / 69% | 5,314 | 6 | 4.6 – 8.3 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Dawnsteel Spear | 3.833 | 3.75 – 4.194 | 3.112 – 5.426 | 265.3 | 79% / 74% | 11,086 | 12.5 | 9.7 – 16.6 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Dawnsteel Spear | 3.996 | 3.882 – 4.485 | 3.148 – 6.263 | 359.6 | 87% / 14% | 1,788 | 2 | 1.5 – 2.8 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Dawnsteel Spear | 4.791 | 4.68 – 5.277 | 3.878 – 6.65 | 308 | 84% / 13% | 2,868 | 3.2 | 2.5 – 4.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Dawnsteel Spear | 4.676 | 4.565 – 5.135 | 3.782 – 6.495 | 280.6 | 86% / 9% | 990 | 1.1 | 0.9 – 1.5 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Dawnsteel Spear | 3.662 | 3.555 – 4.091 | 2.949 – 5.558 | 329.6 | 81% / 1% | 2,008 | 2.3 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Dawnsteel Spear | 4.154 | 4.098 – 4.405 | 3.45 – 5.014 | 124.6 | 67% / 82% | 22,421 | 25.4 | 20 – 32.7 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Dawnsteel Spear | 5.035 | 4.947 – 5.442 | 4.141 – 6.719 | 238.5 | 78% / 18% | 5,504 | 6.2 | 4.8 – 8.2 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Dawnsteel Spear | 3.968 | 3.908 – 4.26 | 3.299 – 5.101 | 198.4 | 68% / 82% | 23,320 | 26.4 | 20.8 – 34.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Dawnsteel Spear | 3.559 | 3.505 – 3.862 | 2.927 – 4.881 | 228.8 | 68% / 82% | 27,714 | 31.3 | 24.6 – 41.1 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Dawnsteel Spear | 4.118 | 4.021 – 4.552 | 3.332 – 6.03 | 308.8 | 77% / 2% | 4,224 | 4.8 | 3.7 – 6.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Dawnsteel Spear | 5.588 | 5.499 – 6.009 | 4.609 – 7.209 | 218.7 | 82% / 23% | 9,706 | 11 | 8.7 – 14.4 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Dawnsteel Spear | 5.633 | 5.537 – 6.049 | 4.663 – 7.165 | 211.2 | 8% / 24% | 7,301 | 8.2 | 6.5 – 10.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Dawnsteel Spear | 3.291 | 3.241 – 3.571 | 2.724 – 4.526 | 211.6 | 62% / 84% | 31,856 | 36 | 28.4 – 47 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Dawnsteel Spear | 4.948 | 4.862 – 5.29 | 4.123 – 6.175 | 178.1 | 72% / 15% | 4,519 | 5.1 | 4 – 6.7 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Dawnsteel Spear | 3.335 | 3.75 – 5.282 | 3.031 – 7.038 | 120 | 85% / 24% | 4,788 | 5.4 | 4 – 6.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Dawnsteel Spear | 4.614 | 4.538 – 4.904 | 3.851 – 5.765 | 153.8 | 66% / 17% | 10,504 | 11.9 | 9.3 – 15.4 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Dawnsteel Spear | 4.278 | 4.215 – 4.571 | 3.567 – 5.422 | 167.4 | 63% / 17% | 7,157 | 8.1 | 6.3 – 10.5 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Dawnsteel Spear | 5.169 | 5.078 – 5.489 | 4.316 – 6.319 | 155.1 | 73% / 16% | 7,907 | 8.9 | 7 – 11.6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Dawnsteel Spear | 1.353 | 1.434 – 1.607 | 1.18 – 4.165 | 40.6 | 55% / 86% | 45,464 | 51.4 | 39.3 – 66.8 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Dawnsteel Spear | 5.832 | 5.731 – 6.189 | 4.862 – 7.09 | 164 | 75% / 28% | 14,875 | 16.8 | 13.2 – 21.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Dawnsteel Spear | 5.401 | 5.304 – 5.736 | 4.508 – 6.561 | 162 | 75% / 18% | 10,500 | 11.9 | 9.3 – 15.4 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Dawnsteel Spear | 3.506 | 3.467 – 3.71 | 2.919 – 4.304 | 116.9 | 53% / 86% | 40,799 | 46.1 | 36.4 – 58.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Dawnsteel Spear | 5.416 | 5.314 – 5.807 | 4.503 – 6.818 | 187.5 | 74% / 28% | 9,933 | 11.2 | 8.8 – 14.7 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Dawnsteel Spear | 4.79 | 4.729 – 5.089 | 3.98 – 5.889 | 134.7 | 66% / 18% | 7,214 | 8.2 | 6.5 – 10.6 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Dawnsteel Spear | 5.545 | 5.457 – 5.888 | 4.622 – 6.832 | 166.3 | 73% / 29% | 11,868 | 13.4 | 10.5 – 17.5 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Dawnsteel Spear | 2.8 | 2.771 – 2.957 | 2.321 – 3.36 | 76.4 | 39% / 87% | 84,097 | 95.1 | 76 – 122.5 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Dawnsteel Spear | 5.289 | 5.224 – 5.528 | 4.394 – 6.16 | 58 | 66% / 41% | 22,386 | 25.3 | 20.4 – 32.9 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Dawnsteel Spear | 6.431 | 6.305 – 6.743 | 5.322 – 7.561 | 109.2 | 74% / 37% | 21,437 | 24.2 | 19.1 – 31.3 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Dawnsteel Spear | 5.255 | 5.175 – 5.583 | 4.385 – 6.547 | 168.9 | 77% / 18% | 10,242 | 11.6 | 9 – 15.1 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Dawnsteel Spear | 6.077 | 5.973 – 6.448 | 5.07 – 7.405 | 151.9 | 77% / 32% | 19,594 | 22.1 | 17.4 – 28.8 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Dawnsteel Spear | 2.06 | 2.162 – 2.504 | 1.783 – 6 | 74.2 | 73% / 31% | 21,900 | 24.8 | 18.2 – 31.7 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Dawnsteel Spear | 2.936 | 2.905 – 3.1 | 2.434 – 3.523 | 75.5 | 41% / 88% | 48,235 | 54.5 | 43.6 – 70.3 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Dawnsteel Spear | 2.061 | 2.281 – 4.616 | 1.847 – 6.036 | 51.5 | 71% / 2% | 8,042 | 9.1 | 6.8 – 11.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Dawnsteel Spear | 6.074 | 5.964 – 6.429 | 5.049 – 7.355 | 143.9 | 76% / 32% | 12,673 | 14.3 | 11.3 – 18.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Dawnsteel Spear | 4.185 | 4.13 – 4.417 | 3.466 – 5.044 | 99.1 | 54% / 2% | 12,882 | 14.6 | 11.6 – 18.8 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Dawnsteel Spear | 2.04 | 2.146 – 2.45 | 1.772 – 5.787 | 65.6 | 74% / 2% | 16,783 | 19 | 14.1 – 24.4 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Dawnsteel Spear | 5.391 | 5.307 – 5.696 | 4.477 – 6.502 | 115.5 | 65% / 41% | 27,496 | 31.1 | 24.6 – 40.1 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Dawnsteel Spear | 1.732 | 1.828 – 2.031 | 1.511 – 4.99 | 42.1 | 59% / 22% | 13,908 | 15.7 | 12 – 20.5 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Dawnsteel Spear | 5.397 | 5.323 – 5.734 | 4.478 – 6.562 | 134.9 | 73% / 21% | 12,131 | 13.7 | 10.8 – 17.8 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Dawnsteel Spear | 1.633 | 1.726 – 1.943 | 1.426 – 4.681 | 44.5 | 56% / 23% | 23,302 | 26.3 | 20.1 – 34.4 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Dawnsteel Spear | 3.561 | 3.527 – 3.735 | 2.953 – 4.139 | 49.3 | 42% / 25% | 18,069 | 20.4 | 16.4 – 26.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Dawnsteel Spear | 6.102 | 6.01 – 6.436 | 5.053 – 7.329 | 122 | 74% / 36% | 25,960 | 29.4 | 23.2 – 38 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Dawnsteel Spear | 3.81 | 3.775 – 4.051 | 3.176 – 4.784 | 122.5 | 49% / 38% | 35,506 | 40.1 | 31.7 – 51.9 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Dawnsteel Spear | 4.378 | 4.312 – 4.58 | 3.612 – 5.183 | 85.7 | 55% / 25% | 17,359 | 19.6 | 15.6 – 25.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Dawnsteel Spear | 0.909 | 0.906 – 0.962 | 0.752 – 1.091 | 20.4 | 11% / 24% | 23,718 | 26.8 | 21.7 – 35.1 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Dawnsteel Spear | 1.006 | 1.057 – 1.17 | 0.871 – 2.879 | 25.9 | 36% / 89% | 97,470 | 110.2 | 87.1 – 142.7 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Dawnsteel Spear | 1.771 | 1.756 – 1.887 | 1.469 – 2.231 | 79.7 | 27% / 89% | 108,580 | 122.8 | 97.9 – 157.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Dawnsteel Spear | 0.877 | 0.974 – 3.608 | 0.786 – 4.673 | 16.4 | 58% / 89% | 61,063 | 69 | 53.2 – 87.7 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Dawnsteel Spear | 5.489 | 5.376 – 5.751 | 4.55 – 6.501 | 105.1 | 7% / 24% | 21,105 | 23.9 | 18.9 – 30.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Dawnsteel Spear | 5.909 | 5.835 – 6.171 | 4.899 – 6.883 | 71.9 | 67% / 49% | 46,423 | 52.5 | 42 – 68.4 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Dawnsteel Spear | 2.371 | 2.349 – 2.495 | 1.963 – 2.781 | 41.8 | 31% / 89% | 66,643 | 75.3 | 60.5 – 97.7 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Dawnsteel Spear | 5.354 | 5.251 – 5.611 | 4.426 – 6.346 | 100.4 | 63% / 4% | 39,344 | 44.5 | 35.3 – 57.3 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Dawnsteel Spear | 1.121 | 1.178 – 1.312 | 0.971 – 3.56 | 25.9 | 41% / 27% | 26,295 | 29.7 | 23.3 – 38.8 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Dawnsteel Spear | 5.827 | 5.727 – 6.085 | 4.797 – 6.837 | 92 | 68% / 48% | 42,595 | 48.2 | 38.1 – 62.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Dawnsteel Spear | 1.018 | 1.122 – 3.783 | 0.911 – 4.909 | 17.6 | 55% / 31% | 36,699 | 41.5 | 32 – 53.5 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Dawnsteel Spear | 2.441 | 2.416 – 2.55 | 2.013 – 2.848 | 27.5 | 32% / 89% | 106,049 | 119.9 | 96.5 – 155.1 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Dawnsteel Spear | 2.799 | 2.773 – 2.934 | 2.317 – 3.274 | 41.3 | 34% / 32% | 25,777 | 29.1 | 23.4 – 38.1 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Dawnsteel Spear | 2.311 | 2.559 – 5.655 | 2.071 – 7.277 | 37.8 | 77% / 5% | 38,800 | 43.9 | 33.4 – 56.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Dawnsteel Spear | 2.273 | 2.498 – 5.047 | 2.037 – 6.493 | 40.9 | 76% / 27% | 27,511 | 31.1 | 23.8 – 40 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Dawnsteel Spear | 1.23 | 1.355 – 2.617 | 1.101 – 3.415 | 17.6 | 41% / 9% | 120,856 | 136.6 | 108.3 – 174.2 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Dawnsteel Spear | 1.312 | 1.369 – 1.522 | 1.132 – 3.171 | 19.4 | 36% / 31% | 38,710 | 43.8 | 35.1 – 57.1 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Dawnsteel Spear | 0.934 | 0.973 – 1.079 | 0.804 – 2.142 | 13.8 | 27% / 9% | 123,557 | 139.7 | 112.6 – 180.2 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Dawnsteel Spear | 2.214 | 2.327 – 2.565 | 1.92 – 5.539 | 32.7 | 6% / 5% | 48,638 | 55 | 43.3 – 71.8 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Dawnsteel Spear | 1.948 | 1.931 – 2.047 | 1.612 – 2.279 | 29.2 | 26% / 9% | 112,022 | 126.7 | 101.9 – 163.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Dawnsteel Spear | 2.484 | 2.45 – 2.59 | 2.03 – 2.891 | 20.3 | 34% / 41% | 41,652 | 47.1 | 38.1 – 61.7 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Dawnsteel Spear | 2.798 | 2.775 – 2.943 | 2.317 – 3.279 | 37 | 34% / 36% | 50,455 | 57 | 45.8 – 74.8 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Dawnsteel Spear | 0.94 | 0.981 – 1.089 | 0.809 – 2.191 | 13.2 | 27% / 9% | 128,665 | 145.5 | 117.3 – 187.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Dawnsteel Spear | 5.051 | 4.983 – 5.271 | 4.185 – 5.908 | 75.8 | 64% / 29% | 35,996 | 40.7 | 32.5 – 53.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Dawnsteel Spear | 5.091 | 5.042 – 5.339 | 4.231 – 5.932 | 53.9 | 59% / 6% | 74,413 | 84.1 | 67.6 – 109.6 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Dawnsteel Spear | 4.214 | 4.173 – 4.418 | 3.503 – 4.904 | 54.2 | 48% / 58% | 75,019 | 84.8 | 68.2 – 110.5 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Dawnsteel Spear | 1.193 | 1.317 – 5.243 | 1.068 – 6.812 | 15.6 | 72% / 61% | 77,785 | 87.9 | 67.7 – 113.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Dawnsteel Spear | 4.212 | 4.168 – 4.417 | 3.496 – 4.897 | 51.2 | 47% / 6% | 73,207 | 82.8 | 66.5 – 107.9 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Dawnsteel Spear | 5.44 | 5.361 – 5.663 | 4.511 – 6.326 | 67.1 | 62% / 55% | 70,620 | 79.8 | 64.1 – 103.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Dawnsteel Spear | 4.13 | 4.077 – 4.316 | 3.409 – 4.799 | 47.1 | 52% / 36% | 46,836 | 53 | 42.5 – 69.3 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Dawnsteel Spear | 1.762 | 1.738 – 1.838 | 1.439 – 2.05 | 19.8 | 24% / 91% | 112,802 | 127.5 | 103.2 – 163.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Dawnsteel Spear | 4.093 | 4.042 – 4.264 | 3.361 – 4.751 | 42.8 | 51% / 37% | 59,860 | 67.7 | 54.3 – 88.6 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Dawnsteel Spear | 2.855 | 2.816 – 2.975 | 2.332 – 3.314 | 21.1 | 36% / 33% | 50,665 | 57.3 | 46.3 – 75.1 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Dawnsteel Spear | 0.289 | 0.32 – 2.977 | 0.257 – 3.885 | 3.3 | 44% / 41% | 55,802 | 63.1 | 49.6 – 81.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Dawnsteel Spear | 2.302 | 2.276 – 2.403 | 1.893 – 2.687 | 25 | 28% / 36% | 50,770 | 57.4 | 46.2 – 75.1 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Dawnsteel Spear | 1.643 | 1.621 – 1.714 | 1.346 – 1.917 | 16.8 | 22% / 91% | 123,581 | 139.7 | 113 – 179.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Dawnsteel Spear | 2.348 | 2.326 – 2.459 | 1.937 – 2.744 | 22.7 | 29% / 38% | 56,563 | 64 | 51.6 – 83.7 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Dawnsteel Spear | 1.595 | 1.574 – 1.662 | 1.302 – 1.854 | 14.7 | 22% / 91% | 125,376 | 141.7 | 114.6 – 181.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Dawnsteel Spear | 1.743 | 1.72 – 1.818 | 1.424 – 2.032 | 17.2 | 21% / 43% | 82,079 | 92.8 | 75.1 – 121.8 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Dawnsteel Spear | 1.511 | 1.487 – 1.572 | 1.232 – 1.753 | 10.9 | 21% / 91% | 128,613 | 145.4 | 117.5 – 186.8 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Dawnsteel Spear | 0.002 | 0.003 – 2.219 | 0.002 – 2.905 | 0 | 37% / 51% | 61,612 | 69.7 | 56 – 90.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Dawnsteel Spear | 1.133 | 1.117 – 1.182 | 0.924 – 1.318 | 10.3 | 15% / 92% | 152,813 | 172.8 | 139.6 – 221.5 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Dawnsteel Spear | 0.928 | 0.909 – 0.961 | 0.754 – 1.077 | 2.2 | 14% / 92% | 133,069 | 150.4 | 121.3 – 193.5 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Dawnsteel Spear | 4.183 | 4.119 – 4.341 | 3.411 – 4.841 | 29 | 49% / 67% | 105,282 | 119 | 95.8 – 155.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Dawnsteel Spear | 4.238 | 4.184 – 4.424 | 3.481 – 4.924 | 47.7 | 49% / 65% | 103,949 | 117.5 | 94.4 – 153.7 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Dawnsteel Spear | 0.551 | 0.571 – 0.633 | 0.475 – 1.134 | 5.3 | 14% / 92% | 170,378 | 192.6 | 155.2 – 247.7 |  | 0.03 | Sea of Sand |
| Wind Elemental | 78 | Stab | Dawnsteel Spear | 0.766 | 0.756 – 0.8 | 0.623 – 0.892 | 6 | 11% / 92% | 228,922 | 258.8 | 208.8 – 332.7 |  | 8.86 | Windy Plains |
| Baby Wurm | 79 | Stab | Dawnsteel Spear | 0 | 0 – 2.163 | 0 – 2.838 | — | 36% / 49% |  |  | 88.7 – 146.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Dawnsteel Spear | 0.646 | 0.668 – 0.739 | 0.557 – 1.342 | 6.5 | 17% / 91% | 155,089 | 175.3 | 141.4 – 225.4 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Stab | Dawnsteel Spear | 2.925 | 3.219 – 4.521 | 2.62 – 5.912 | 29.6 | 63% / 65% | 93,284 | 105.5 | 83.8 – 136.8 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Dawnsteel Spear | 2.283 | 2.26 – 2.393 | 1.885 – 2.666 | 23.4 | 29% / 44% | 67,444 | 76.2 | 61.5 – 99.8 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Dawnsteel Spear | 0.925 | 0.908 – 0.963 | 0.752 – 1.073 | 5.5 | 13% / 92% | 197,514 | 223.3 | 180.2 – 287.1 |  | 5.25 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Dawnsteel Spear | 2.77 | 2.727 – 2.888 | 2.264 – 3.217 | 16.6 | 34% / 69% | 118,413 | 133.9 | 108.3 – 175.8 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Dawnsteel Spear | 1.368 | 1.349 – 1.427 | 1.114 – 1.588 | 8.2 | 18% / 79% | 170,661 | 192.9 | 155.8 – 252.2 |  | 1.06 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Dawnsteel Spear | 2.649 | 2.909 – 4.901 | 2.373 – 6.365 | 25.9 | 68% / 64% | 116,473 | 131.7 | 104.1 – 170.2 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Dawnsteel Spear | 0.603 | 0.624 – 0.689 | 0.519 – 1 | 3.6 | 13% / 92% | 107,233 | 121.2 | 97.6 – 155.9 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Dawnsteel Spear | 2.633 | 2.592 – 2.745 | 2.151 – 3.055 | 19 | 31% / 7% | 146,720 | 165.9 | 134.2 – 217.6 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Stab | Dawnsteel Spear | 2.147 | 2.112 – 2.237 | 1.754 – 2.492 | 16.1 | 27% / 46% | 108,500 | 122.7 | 99.2 – 161.1 |  | 2.41 | Dreary Barrens |
| Scar Golem | 82 | Stab | Dawnsteel Spear | 0.04 | 0.044 – 2.155 | 0.035 – 2.849 | 0.3 | 34% / 51% | 90,285 | 102.1 | 82.1 – 132.7 |  | 1.37 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Dawnsteel Spear | 1.414 | 1.393 – 1.474 | 1.151 – 1.644 | 9.1 | 19% / 52% | 108,321 | 122.5 | 98.9 – 160.2 |  | 4.97 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Dawnsteel Spear | 0.728 | 0.807 – 2.794 | 0.651 – 3.624 | 1.8 | 55% / 56% | 119,270 | 134.8 | 108.5 – 176.1 |  | 2.74 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Dawnsteel Spear | 0.503 | 0.517 – 0.56 | 0.434 – 0.717 | 1.6 | 11% / 92% | 213,278 | 241.1 | 194.3 – 310.2 |  | 15.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Dawnsteel Spear | 0.661 | 0.685 – 0.76 | 0.571 – 1.323 | 6.2 | 17% / 92% | 196,204 | 221.8 | 178.8 – 285.2 |  | 7.63 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Dawnsteel Spear | 0.601 | 0.59 – 0.626 | 0.488 – 0.697 | 3.9 | 9% / 92% | 255,032 | 288.3 | 232.6 – 370.8 |  | 24.23 | Windy Plains |
| Black Dragon | 85 | Stab | Dawnsteel Spear | 3.256 | 3.196 – 3.384 | 2.66 – 3.778 | 19.8 | 4% / 72% | 143,086 | 161.8 | 130.9 – 212.1 |  | 3.98 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Dawnsteel Spear | 1.727 | 1.7 – 1.8 | 1.407 – 2.003 | 10.2 | 21% / 71% | 171,673 | 194.1 | 156.8 – 254 |  | 2.2 | Windy Plains |
| Blood Imp | 86 | Stab | Dawnsteel Spear | 1.425 | 1.405 – 1.486 | 1.161 – 1.654 | 8.7 | 19% / 55% | 112,394 | 127.1 | 102.6 – 166.1 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Dawnsteel Spear | 0.869 | 0.853 – 0.904 | 0.707 – 1.008 | 5 | 13% / 92% | 214,856 | 242.9 | 196 – 312.3 |  | 23.71 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Dawnsteel Spear | 1.247 | 1.227 – 1.298 | 1.015 – 1.447 | 6.8 | 17% / 55% | 119,831 | 135.5 | 109.3 – 177.2 |  | 7.86 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Dawnsteel Spear | 2.474 | 2.433 – 2.576 | 2.019 – 2.869 | 13.1 | 34% / 52% | 121,944 | 137.9 | 111.4 – 180.8 |  | 5.58 | Bloodlands |
| Emerald Dragon | 88 | Stab | Dawnsteel Spear | 2.935 | 2.885 – 3.056 | 2.397 – 3.405 | 15.1 | 38% / 73% | 151,958 | 171.8 | 138.9 – 225.6 |  | 6.52 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Dawnsteel Spear | 2.369 | 2.327 – 2.462 | 1.931 – 2.743 | 10.9 | 34% / 54% | 127,481 | 144.1 | 116.5 – 188.7 |  | 9.61 | Bloodlands |
| Drowned Crewman | 89 | Stab | Dawnsteel Spear | 2.921 | 2.868 – 3.037 | 2.387 – 3.389 | 16.8 | 4% / 48% | 119,564 | 135.2 | 109.3 – 177.5 |  | 10.62 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Dawnsteel Spear | 2.135 | 2.101 – 2.223 | 1.74 – 2.477 | 9.8 | 28% / 73% | 164,323 | 185.8 | 150 – 243.1 |  | 7.37 | Bloodlands |
| Blood Summoner | 90 | Stab | Dawnsteel Spear | 0.769 | 0.754 – 0.8 | 0.625 – 0.892 | 3.5 | 12% / 92% | 237,980 | 269.1 | 217 – 346 |  | 32.34 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Dawnsteel Spear | 3.342 | 3.283 – 3.477 | 2.731 – 3.877 | 18.6 | 43% / 68% | 147,452 | 166.7 | 134.9 – 218.7 |  | 9.35 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Dawnsteel Spear | 2.464 | 2.414 – 2.551 | 2.002 – 2.859 | 3.4 | 33% / 78% | 158,387 | 179.1 | 144.4 – 234.1 |  | 7.22 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Dawnsteel Spear | 0.855 | 0.839 – 0.89 | 0.695 – 0.992 | 4.6 | 13% / 92% | 239,158 | 270.4 | 218.1 – 347.7 |  | 44.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Dawnsteel Spear | 2.755 | 2.709 – 2.869 | 2.25 – 3.196 | 14.8 | 39% / 49% | 128,878 | 145.7 | 117.8 – 191.3 |  | 16.13 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Dawnsteel Spear | 1.358 | 1.331 – 1.406 | 1.103 – 1.576 | 3.3 | 23% / 93% | 209,880 | 237.3 | 191.3 – 305.2 |  | 13.16 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Dawnsteel Spear | 1.233 | 1.211 – 1.282 | 1.003 – 1.43 | 6.3 | 17% / 53% | 142,521 | 161.1 | 130 – 210.7 |  | 19.22 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Dawnsteel Spear | 2.06 | 2.028 – 2.148 | 1.681 – 2.39 | 12.5 | 26% / 74% | 217,320 | 245.7 | 198.6 – 322.1 |  | 33.14 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Dawnsteel Spear | 0 | 0 – 1.385 | 0 – 1.816 | — | 25% / 64% |  |  | 113.7 – 189 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Dawnsteel Spear | 0.053 | 0.058 – 0.925 | 0.047 – 1.221 | 0.3 | 15% / 58% | 130,846 | 147.9 | 118.9 – 193.3 |  | 7.39 | Storm Valley |
| Storm Dragon | 92 | Stab | Dawnsteel Spear | 2.641 | 2.588 – 2.737 | 2.148 – 3.064 | 5.7 | 34% / 75% | 148,452 | 167.8 | 135.4 – 219.5 |  | 5 | Storm Valley |
| Storm Elemental | 92 | Stab | Dawnsteel Spear | 0.683 | 0.671 – 0.711 | 0.555 – 0.792 | 3.9 | 1% / 92% | 180,968 | 204.6 | 165 – 263.1 |  | 1.47 | Storm Valley |
| Storm Fang | 92 | Stab | Dawnsteel Spear | 1.29 | 1.265 – 1.337 | 1.05 – 1.496 | 7.8 | 17% / 59% | 150,914 | 170.6 | 137.7 – 223.1 |  | 7.89 | Storm Valley |
| Storm Lynx | 92 | Stab | Dawnsteel Spear | 2.815 | 2.773 – 2.935 | 2.3 – 3.266 | 18.1 | 35% / 75% | 164,780 | 186.3 | 150.8 – 244.4 |  | 4.18 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Dawnsteel Spear | 2.688 | 2.644 – 2.8 | 2.196 – 3.119 | 15.5 | 34% / 73% | 191,160 | 216.1 | 174.8 – 283.9 |  | 30.52 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Dawnsteel Spear | 1.104 | 1.084 – 1.147 | 0.898 – 1.28 | 6.5 | 15% / 59% | 136,055 | 153.8 | 124.1 – 201.2 |  | 31.19 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Dawnsteel Spear | 2.273 | 2.236 – 2.368 | 1.855 – 2.637 | 14.1 | 31% / 56% | 127,876 | 144.6 | 116.9 – 189.7 |  | 4.99 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Dawnsteel Spear | 0.969 | 1.071 – 4.109 | 0.863 – 5.381 | 7 | 61% / 73% | 146,003 | 165.1 | 131.3 – 213.8 |  | 10.64 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Dawnsteel Spear | 0.073 | 0.081 – 1.265 | 0.065 – 1.673 | 0.5 | 22% / 92% | 210,267 | 237.7 | 191.1 – 302.2 |  | 38.58 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Dawnsteel Spear | 0.653 | 0.642 – 0.681 | 0.531 – 0.758 | 3.7 | 1% / 93% | 275,796 | 311.8 | 251.5 – 401 |  | 73.22 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Dawnsteel Spear | 1.048 | 1.027 – 1.084 | 0.851 – 1.215 | 3.7 | 15% / 59% | 123,091 | 139.2 | 112.2 – 182 |  | 7.22 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Dawnsteel Spear | 0.062 | 0.068 – 1.984 | 0.055 – 2.626 | 0.4 | 32% / 55% | 119,938 | 135.6 | 109 – 176.7 |  | 15.45 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Dawnsteel Spear | 0.232 | 0.257 – 3.428 | 0.206 – 4.509 | 1.5 | 51% / 72% | 147,752 | 167 | 133.8 – 216.5 |  | 12 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Dawnsteel Spear | 0.003 | 0.003 – 1.185 | 0.002 – 1.567 | 0 | 22% / 92% | 170,636 | 192.9 | 155.1 – 245.7 |  | 5.3 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Dawnsteel Spear | 2.129 | 2.088 – 2.211 | 1.733 – 2.468 | 7.8 | 31% / 57% | 152,920 | 172.9 | 139.6 – 226 |  | 21.46 | Drowned Abyss |
| Drowned One | 95 | Stab | Dawnsteel Spear | 0.686 | 0.672 – 0.711 | 0.557 – 0.796 | 2.9 | 11% / 93% | 263,651 | 298.1 | 240.4 – 383.4 |  | 53.54 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Dawnsteel Spear | 2.552 | 2.503 – 2.65 | 2.08 – 2.956 | 10.7 | 33% / 74% | 148,597 | 168 | 135.7 – 219.9 |  | 0.14 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Dawnsteel Spear | 0.675 | 0.662 – 0.701 | 0.548 – 0.783 | 2.3 | 11% / 93% | 230,096 | 260.1 | 209.7 – 334.6 |  | 48.29 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Dawnsteel Spear | 0.507 | 0.495 – 0.524 | 0.411 – 0.586 | 0.2 | 8% / 93% | 139,755 | 158 | 127.3 – 203.1 |  | 8.32 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Dawnsteel Spear | 0.323 | 0.311 – 0.375 | 0.241 – 1.477 | 484.1 | 93% / 2% | 12 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dawnsteel Spear | 0.325 | 0.313 – 0.378 | 0.242 – 1.616 | 487.7 | 93% / 2% | 7 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dawnsteel Spear | 0.318 | 0.306 – 0.369 | 0.238 – 1.328 | 477.1 | 92% / 22% | 318 | 0.4 | 0.3 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dawnsteel Spear | 0.601 | 0.577 – 0.689 | 0.455 – 1.54 | 450.5 | 91% / 3% | 43 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dawnsteel Spear | 0.608 | 0.582 – 0.697 | 0.46 – 1.696 | 456.2 | 92% / 3% | 18 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dawnsteel Spear | 0.729 | 0.698 – 0.831 | 0.553 – 1.579 | 437.4 | 91% / 3% | 53 | 0.1 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dawnsteel Spear | 0.793 | 0.767 – 0.897 | 0.616 – 1.458 | 396.5 | 88% / 46% | 1,730 | 2 | 1.5 – 2.7 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dawnsteel Spear | 0.716 | 0.692 – 0.815 | 0.546 – 1.534 | 429.7 | 88% / 5% | 186 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dawnsteel Spear | 0.931 | 0.899 – 1.052 | 0.723 – 1.644 | 398.9 | 9% / 4% | 107 | 0.1 | 0.1 – 0.2 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dawnsteel Spear | 0.844 | 0.813 – 0.958 | 0.645 – 1.726 | 422 | 89% / 8% | 204 | 0.2 | 0.2 – 0.3 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dawnsteel Spear | 1.378 | 1.347 – 1.497 | 1.123 – 1.895 | 258.4 | 88% / 7% | 310 | 0.3 | 0.3 – 0.5 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dawnsteel Spear | 1.016 | 0.99 – 1.15 | 0.788 – 1.65 | 381.2 | 86% / 5% | 229 | 0.3 | 0.2 – 0.4 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dawnsteel Spear | 0.833 | 0.808 – 0.94 | 0.657 – 1.41 | 356.9 | 79% / 69% | 5,409 | 6.1 | 4.7 – 8.5 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dawnsteel Spear | 1.127 | 1.103 – 1.231 | 0.917 – 1.596 | 260 | 77% / 74% | 11,169 | 12.6 | 9.8 – 16.7 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dawnsteel Spear | 1.178 | 1.142 – 1.325 | 0.931 – 1.85 | 353.5 | 85% / 14% | 1,806 | 2 | 1.6 – 2.8 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dawnsteel Spear | 1.426 | 1.394 – 1.575 | 1.155 – 1.978 | 305.6 | 83% / 13% | 2,878 | 3.2 | 2.5 – 4.4 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dawnsteel Spear | 1.373 | 1.341 – 1.505 | 1.112 – 1.911 | 274.5 | 84% / 9% | 998 | 1.1 | 0.9 – 1.5 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dawnsteel Spear | 1.058 | 1.031 – 1.18 | 0.854 – 1.597 | 317.4 | 76% / 1% | 2,046 | 2.3 | 1.8 – 3.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dawnsteel Spear | 1.189 | 1.173 – 1.259 | 0.987 – 1.435 | 118.9 | 63% / 82% | 22,571 | 25.5 | 20.2 – 32.9 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dawnsteel Spear | 1.547 | 1.518 – 1.675 | 1.266 – 2.063 | 244.2 | 8% / 18% | 5,462 | 6.2 | 4.8 – 8.1 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dawnsteel Spear | 1.059 | 1.041 – 1.136 | 0.883 – 1.365 | 176.5 | 59% / 82% | 23,972 | 27.1 | 21.3 – 35.4 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dawnsteel Spear | 0.954 | 0.942 – 1.03 | 0.791 – 1.308 | 204.4 | 59% / 82% | 28,612 | 32.4 | 25.5 – 42.3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dawnsteel Spear | 1.261 | 1.229 – 1.396 | 1.019 – 1.846 | 315.2 | 8% / 2% | 4,183 | 4.7 | 3.7 – 6.4 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dawnsteel Spear | 1.611 | 1.583 – 1.734 | 1.335 – 2.079 | 210.1 | 78% / 23% | 9,815 | 11.1 | 8.8 – 14.5 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dawnsteel Spear | 1.668 | 1.638 – 1.792 | 1.382 – 2.12 | 208.5 | 79% / 24% | 7,327 | 8.3 | 6.5 – 10.8 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dawnsteel Spear | 0.846 | 0.834 – 0.914 | 0.704 – 1.163 | 181.3 | 51% / 84% | 33,107 | 37.4 | 29.5 – 48.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dawnsteel Spear | 1.359 | 1.336 – 1.445 | 1.134 – 1.696 | 163.1 | 65% / 15% | 4,603 | 5.2 | 4.1 – 6.8 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dawnsteel Spear | 0.972 | 1.094 – 1.549 | 0.882 – 2.062 | 116.7 | 83% / 24% | 4,807 | 5.4 | 4 – 6.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dawnsteel Spear | 1.209 | 1.194 – 1.286 | 1.004 – 1.506 | 134.3 | 56% / 17% | 10,751 | 12.2 | 9.6 – 15.7 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dawnsteel Spear | 1.377 | 1.353 – 1.474 | 1.146 – 1.745 | 179.6 | 69% / 17% | 7,049 | 8 | 6.3 – 10.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dawnsteel Spear | 1.609 | 1.581 – 1.709 | 1.344 – 1.969 | 160.9 | 76% / 16% | 7,851 | 8.9 | 7 – 11.5 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dawnsteel Spear | 0.314 | 0.331 – 0.371 | 0.272 – 0.981 | 31.4 | 42% / 86% | 45,910 | 51.9 | 40.1 – 67.5 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dawnsteel Spear | 1.797 | 1.769 – 1.908 | 1.5 – 2.184 | 168.5 | 77% / 28% | 14,793 | 16.7 | 13.1 – 21.8 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dawnsteel Spear | 1.217 | 1.202 – 1.29 | 1.011 – 1.48 | 121.7 | 54% / 18% | 11,017 | 12.4 | 9.8 – 16.1 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dawnsteel Spear | 0.819 | 0.81 – 0.866 | 0.679 – 1.004 | 91 | 4% / 86% | 42,021 | 47.5 | 37.6 – 60.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dawnsteel Spear | 1.671 | 1.639 – 1.792 | 1.391 – 2.1 | 192.8 | 77% / 28% | 9,866 | 11.2 | 8.8 – 14.6 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dawnsteel Spear | 1.264 | 1.249 – 1.338 | 1.052 – 1.551 | 118.5 | 57% / 18% | 7,353 | 8.3 | 6.6 – 10.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dawnsteel Spear | 1.716 | 1.689 – 1.822 | 1.434 – 2.116 | 171.6 | 76% / 29% | 11,792 | 13.3 | 10.4 – 17.4 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dawnsteel Spear | 0.755 | 0.747 – 0.797 | 0.627 – 0.904 | 68.6 | 35% / 87% | 84,820 | 95.9 | 77 – 124 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dawnsteel Spear | 1.694 | 1.674 – 1.767 | 1.409 – 1.974 | 62 | 71% / 41% | 22,291 | 25.2 | 20.3 – 32.7 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dawnsteel Spear | 1.774 | 1.739 – 1.858 | 1.466 – 2.087 | 100.4 | 68% / 37% | 21,654 | 24.5 | 19.4 – 31.6 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dawnsteel Spear | 1.234 | 1.219 – 1.313 | 1.025 – 1.533 | 132.2 | 57% / 18% | 10,705 | 12.1 | 9.6 – 15.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dawnsteel Spear | 1.712 | 1.683 – 1.819 | 1.424 – 2.079 | 142.7 | 72% / 32% | 19,812 | 22.4 | 17.7 – 29.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dawnsteel Spear | 0.641 | 0.67 – 0.779 | 0.555 – 1.862 | 76.9 | 76% / 31% | 21,834 | 24.7 | 18.1 – 31.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dawnsteel Spear | 0.666 | 0.661 – 0.706 | 0.555 – 0.798 | 57.1 | 3% / 88% | 49,214 | 55.6 | 44.7 – 72.1 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dawnsteel Spear | 0.645 | 0.714 – 1.438 | 0.578 – 1.883 | 53.8 | 75% / 2% | 8,023 | 9.1 | 6.7 – 11.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dawnsteel Spear | 1.79 | 1.758 – 1.895 | 1.487 – 2.167 | 141.3 | 75% / 32% | 12,713 | 14.4 | 11.4 – 18.6 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dawnsteel Spear | 1.411 | 1.391 – 1.491 | 1.171 – 1.701 | 111.4 | 62% / 2% | 12,704 | 14.4 | 11.3 – 18.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dawnsteel Spear | 0.438 | 0.463 – 0.524 | 0.383 – 1.286 | 46.9 | 52% / 2% | 17,126 | 19.4 | 14.7 – 25.2 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dawnsteel Spear | 1.722 | 1.697 – 1.82 | 1.431 – 2.075 | 123 | 7% / 41% | 27,257 | 30.8 | 24.4 – 39.9 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dawnsteel Spear | 0.418 | 0.441 – 0.489 | 0.363 – 1.221 | 33.9 | 47% / 22% | 14,031 | 15.9 | 12.3 – 20.7 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dawnsteel Spear | 1.162 | 1.148 – 1.225 | 0.962 – 1.41 | 96.8 | 5% / 21% | 12,678 | 14.3 | 11.4 – 18.5 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dawnsteel Spear | 0.387 | 0.409 – 0.46 | 0.336 – 1.127 | 35.1 | 44% / 23% | 23,536 | 26.6 | 20.6 – 34.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dawnsteel Spear | 1.515 | 1.496 – 1.582 | 1.256 – 1.76 | 69.9 | 61% / 25% | 17,669 | 20 | 16 – 26 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dawnsteel Spear | 1.792 | 1.763 – 1.889 | 1.483 – 2.155 | 119.4 | 72% / 36% | 26,038 | 29.4 | 23.3 – 38 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dawnsteel Spear | 1.321 | 1.303 – 1.406 | 1.098 – 1.656 | 141.5 | 58% / 38% | 34,718 | 39.2 | 31.1 – 50.9 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dawnsteel Spear | 1.034 | 1.023 – 1.091 | 0.857 – 1.222 | 67.5 | 43% / 25% | 17,712 | 20 | 16.1 – 26 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dawnsteel Spear | 0.36 | 0.358 – 0.381 | 0.298 – 0.432 | 27 | 14% / 24% | 23,557 | 26.6 | 21.4 – 34.8 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dawnsteel Spear | 0.228 | 0.239 – 0.265 | 0.197 – 0.661 | 19.5 | 27% / 89% | 98,118 | 110.9 | 88.3 – 143.9 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dawnsteel Spear | 0.479 | 0.475 – 0.511 | 0.398 – 0.605 | 71.8 | 24% / 89% | 109,525 | 123.8 | 99.2 – 159.6 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dawnsteel Spear | 0.208 | 0.231 – 0.864 | 0.186 – 1.128 | 13 | 46% / 89% | 61,280 | 69.3 | 53.7 – 88.2 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dawnsteel Spear | 1.06 | 1.048 – 1.114 | 0.879 – 1.25 | 67.7 | 43% / 24% | 22,006 | 24.9 | 20 – 32.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dawnsteel Spear | 1.547 | 1.531 – 1.618 | 1.286 – 1.805 | 62.7 | 58% / 49% | 46,891 | 53 | 42.6 – 68.8 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dawnsteel Spear | 0.637 | 0.631 – 0.67 | 0.527 – 0.746 | 37.5 | 28% / 89% | 66,953 | 75.7 | 60.8 – 98.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dawnsteel Spear | 1.554 | 1.525 – 1.627 | 1.282 – 1.841 | 97.1 | 61% / 4% | 39,490 | 44.6 | 35.4 – 57.5 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dawnsteel Spear | 0.416 | 0.438 – 0.487 | 0.361 – 1.3 | 32 | 51% / 27% | 26,127 | 29.5 | 22.8 – 38.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dawnsteel Spear | 1.551 | 1.526 – 1.619 | 1.282 – 1.821 | 81.6 | 6% / 48% | 43,092 | 48.7 | 38.8 – 63.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dawnsteel Spear | 0.344 | 0.379 – 1.27 | 0.308 – 1.642 | 19.8 | 62% / 31% | 36,615 | 41.4 | 31.7 – 53.3 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dawnsteel Spear | 0.549 | 0.541 – 0.574 | 0.452 – 0.641 | 20.6 | 24% / 89% | 106,815 | 120.8 | 97.6 – 156.6 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dawnsteel Spear | 1.299 | 1.285 – 1.359 | 1.079 – 1.517 | 63.9 | 53% / 32% | 25,157 | 28.4 | 22.9 – 36.9 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dawnsteel Spear | 0.647 | 0.718 – 1.59 | 0.58 – 2.045 | 35.3 | 72% / 5% | 38,903 | 44 | 33.7 – 56.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dawnsteel Spear | 0.524 | 0.577 – 1.173 | 0.47 – 1.515 | 31.4 | 58% / 27% | 27,788 | 31.4 | 24.3 – 40.5 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dawnsteel Spear | 0.277 | 0.305 – 0.594 | 0.247 – 0.779 | 13.2 | 31% / 9% | 121,406 | 137.3 | 110.1 – 176 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dawnsteel Spear | 0.491 | 0.512 – 0.57 | 0.425 – 1.184 | 24.2 | 45% / 31% | 38,517 | 43.5 | 34.8 – 56.9 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dawnsteel Spear | 0.251 | 0.261 – 0.289 | 0.215 – 0.577 | 12.3 | 24% / 9% | 123,744 | 139.9 | 112.9 – 180.3 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dawnsteel Spear | 0.723 | 0.76 – 0.837 | 0.626 – 1.8 | 35.5 | 65% / 5% | 48,491 | 54.8 | 42.9 – 71.7 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dawnsteel Spear | 0.523 | 0.518 – 0.549 | 0.432 – 0.611 | 26.1 | 23% / 9% | 112,385 | 127.1 | 102.3 – 164.5 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dawnsteel Spear | 0.561 | 0.554 – 0.585 | 0.458 – 0.655 | 15.3 | 25% / 41% | 41,870 | 47.3 | 38.3 – 62.2 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dawnsteel Spear | 0.633 | 0.628 – 0.665 | 0.524 – 0.741 | 27.9 | 26% / 36% | 50,942 | 57.6 | 46.4 – 75.3 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dawnsteel Spear | 0.21 | 0.22 – 0.243 | 0.181 – 0.493 | 9.8 | 2% / 9% | 129,112 | 146 | 117.9 – 187.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dawnsteel Spear | 0.829 | 0.821 – 0.872 | 0.686 – 0.972 | 41.4 | 34% / 29% | 37,361 | 42.2 | 33.9 – 55.3 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dawnsteel Spear | 1.226 | 1.214 – 1.289 | 1.015 – 1.436 | 43.3 | 46% / 6% | 75,267 | 85.1 | 68.3 – 111.4 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dawnsteel Spear | 1.474 | 1.458 – 1.541 | 1.225 – 1.72 | 63.1 | 56% / 58% | 74,293 | 84 | 67.5 – 109 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dawnsteel Spear | 0.323 | 0.356 – 1.426 | 0.289 – 1.857 | 14 | 65% / 61% | 77,908 | 88.1 | 67.9 – 113.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dawnsteel Spear | 1.478 | 1.463 – 1.545 | 1.231 – 1.723 | 59.9 | 56% / 6% | 72,521 | 82 | 65.9 – 106.4 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dawnsteel Spear | 1.366 | 1.347 – 1.426 | 1.131 – 1.59 | 56.1 | 52% / 55% | 71,465 | 80.8 | 64.9 – 105.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dawnsteel Spear | 0.58 | 0.575 – 0.607 | 0.478 – 0.677 | 22 | 24% / 36% | 48,092 | 54.4 | 43.9 – 71.2 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dawnsteel Spear | 0.394 | 0.389 – 0.411 | 0.322 – 0.46 | 14.8 | 17% / 91% | 113,392 | 128.2 | 103.7 – 164.6 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dawnsteel Spear | 0.571 | 0.563 – 0.596 | 0.469 – 0.667 | 19.9 | 23% / 37% | 61,322 | 69.3 | 56.1 – 90.9 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dawnsteel Spear | 0.378 | 0.373 – 0.395 | 0.308 – 0.44 | 9.3 | 16% / 33% | 51,285 | 58 | 46.8 – 75.8 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dawnsteel Spear | 0.12 | 0.133 – 1.232 | 0.107 – 1.599 | 4.6 | 61% / 41% | 55,728 | 63 | 48.9 – 81 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dawnsteel Spear | 0.869 | 0.859 – 0.906 | 0.715 – 1.012 | 31.4 | 35% / 36% | 50,429 | 57 | 45.8 – 74.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dawnsteel Spear | 0.367 | 0.363 – 0.383 | 0.301 – 0.428 | 12.5 | 17% / 91% | 124,130 | 140.3 | 113.4 – 180.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dawnsteel Spear | 1.111 | 1.101 – 1.164 | 0.916 – 1.294 | 35.9 | 47% / 38% | 55,788 | 63.1 | 50.6 – 82.8 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dawnsteel Spear | 0.356 | 0.351 – 0.371 | 0.29 – 0.414 | 10.9 | 16% / 91% | 125,862 | 142.3 | 115 – 182.8 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dawnsteel Spear | 0.669 | 0.66 – 0.697 | 0.547 – 0.779 | 22 | 27% / 43% | 81,670 | 92.3 | 74.5 – 120.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dawnsteel Spear | 0.337 | 0.332 – 0.351 | 0.275 – 0.391 | 8.1 | 16% / 91% | 128,982 | 145.8 | 117.7 – 187.4 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dawnsteel Spear | 0.001 | 0.001 – 0.992 | 0.001 – 1.3 | 0 | 56% / 51% | 61,612 | 69.7 | 56 – 90.5 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dawnsteel Spear | 0.305 | 0.301 – 0.318 | 0.248 – 0.355 | 9.2 | 14% / 92% | 152,980 | 172.9 | 139.7 – 221.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dawnsteel Spear | 0.206 | 0.202 – 0.213 | 0.167 – 0.239 | 1.6 | 11% / 92% | 133,147 | 150.5 | 121.3 – 193.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dawnsteel Spear | 0.944 | 0.93 – 0.983 | 0.771 – 1.096 | 21.8 | 37% / 67% | 106,075 | 119.9 | 96.8 – 157.1 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dawnsteel Spear | 1.2 | 1.186 – 1.254 | 0.985 – 1.394 | 45 | 46% / 65% | 104,246 | 117.9 | 94.7 – 154.2 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dawnsteel Spear | 0.148 | 0.153 – 0.17 | 0.128 – 0.305 | 4.8 | 13% / 92% | 170,474 | 192.7 | 155.3 – 247.8 |  | 0.03 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dawnsteel Spear | 0.17 | 0.167 – 0.177 | 0.138 – 0.197 | 4.4 | 8% / 92% | 229,292 | 259.2 | 209.1 – 333.4 |  | 8.87 | Windy Plains |
| Baby Wurm | 79 | Slash | Dawnsteel Spear | 0 | 0 – 0.975 | 0 – 1.283 | — | 54% / 49% |  |  | 88.3 – 145.9 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dawnsteel Spear | 0.174 | 0.18 – 0.199 | 0.15 – 0.361 | 5.8 | 15% / 91% | 155,196 | 175.5 | 141.4 – 225.6 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dawnsteel Spear | 0.929 | 1.023 – 1.438 | 0.833 – 1.878 | 31.3 | 67% / 65% | 93,112 | 105.3 | 83.6 – 136.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dawnsteel Spear | 0.515 | 0.509 – 0.538 | 0.423 – 0.602 | 17.6 | 21% / 44% | 67,852 | 76.7 | 62.1 – 100.7 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dawnsteel Spear | 0.249 | 0.244 – 0.259 | 0.202 – 0.289 | 5 | 12% / 92% | 197,629 | 223.4 | 180.2 – 287.3 |  | 5.25 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dawnsteel Spear | 1.022 | 1.007 – 1.066 | 0.835 – 1.187 | 20.4 | 41% / 69% | 117,943 | 133.3 | 107.8 – 174.8 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dawnsteel Spear | 0.528 | 0.52 – 0.55 | 0.43 – 0.612 | 10.6 | 23% / 79% | 170,249 | 192.5 | 155.5 – 252 |  | 1.06 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dawnsteel Spear | 0.767 | 0.843 – 1.419 | 0.687 – 1.845 | 25 | 66% / 64% | 116,581 | 131.8 | 104.2 – 170.5 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dawnsteel Spear | 0.162 | 0.168 – 0.185 | 0.14 – 0.269 | 3.2 | 12% / 92% | 107,274 | 121.3 | 97.7 – 156 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dawnsteel Spear | 0.589 | 0.579 – 0.614 | 0.481 – 0.683 | 14.1 | 23% / 7% | 147,455 | 166.7 | 134.8 – 218.8 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dawnsteel Spear | 0.484 | 0.477 – 0.505 | 0.395 – 0.562 | 12.1 | 2% / 46% | 108,949 | 123.2 | 99.5 – 161.4 |  | 2.42 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dawnsteel Spear | 0.018 | 0.02 – 0.984 | 0.016 – 1.295 | 0.4 | 52% / 51% | 90,271 | 102.1 | 81.5 – 132 |  | 1.37 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dawnsteel Spear | 0.702 | 0.692 – 0.731 | 0.573 – 0.815 | 15 | 31% / 52% | 107,658 | 121.7 | 98.4 – 159.8 |  | 4.94 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dawnsteel Spear | 0.105 | 0.117 – 0.405 | 0.094 – 0.523 | 0.9 | 27% / 56% | 119,385 | 135 | 108.5 – 176.3 |  | 2.74 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dawnsteel Spear | 0.136 | 0.139 – 0.151 | 0.117 – 0.193 | 1.5 | 1% / 92% | 213,315 | 241.2 | 194.3 – 310.3 |  | 15.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dawnsteel Spear | 0.147 | 0.152 – 0.169 | 0.127 – 0.295 | 4.6 | 13% / 92% | 196,526 | 222.2 | 179 – 285.7 |  | 7.65 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dawnsteel Spear | 0.162 | 0.159 – 0.169 | 0.132 – 0.188 | 3.5 | 8% / 92% | 255,133 | 288.4 | 232.6 – 371 |  | 24.24 | Windy Plains |
| Black Dragon | 85 | Slash | Dawnsteel Spear | 0.733 | 0.72 – 0.763 | 0.599 – 0.85 | 14.9 | 3% / 72% | 143,823 | 162.6 | 131.5 – 213.5 |  | 4.01 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dawnsteel Spear | 0.658 | 0.648 – 0.686 | 0.537 – 0.764 | 12.9 | 27% / 71% | 171,188 | 193.5 | 156.4 – 253.8 |  | 2.19 | Windy Plains |
| Blood Imp | 86 | Slash | Dawnsteel Spear | 0.32 | 0.316 – 0.334 | 0.261 – 0.372 | 6.5 | 14% / 55% | 112,645 | 127.3 | 102.8 – 166.6 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dawnsteel Spear | 0.193 | 0.189 – 0.201 | 0.157 – 0.224 | 3.7 | 1% / 92% | 215,144 | 243.2 | 196.2 – 312.8 |  | 23.74 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dawnsteel Spear | 0.621 | 0.61 – 0.646 | 0.506 – 0.72 | 11.3 | 29% / 55% | 119,280 | 134.8 | 109 – 176.6 |  | 7.82 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dawnsteel Spear | 0.331 | 0.326 – 0.345 | 0.269 – 0.384 | 5.8 | 15% / 52% | 122,858 | 138.9 | 112.1 – 181.7 |  | 5.62 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dawnsteel Spear | 0.659 | 0.648 – 0.685 | 0.537 – 0.763 | 11.3 | 28% / 73% | 152,556 | 172.5 | 139.4 – 225.9 |  | 6.55 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dawnsteel Spear | 0.316 | 0.31 – 0.329 | 0.257 – 0.366 | 4.9 | 15% / 54% | 128,279 | 145 | 117 – 189.7 |  | 9.67 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dawnsteel Spear | 0.399 | 0.392 – 0.415 | 0.325 – 0.463 | 7.6 | 18% / 48% | 120,695 | 136.4 | 110.2 – 178.4 |  | 10.72 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dawnsteel Spear | 0.798 | 0.784 – 0.831 | 0.65 – 0.925 | 12.3 | 35% / 73% | 163,914 | 185.3 | 149.8 – 242.9 |  | 7.35 | Bloodlands |
| Blood Summoner | 90 | Slash | Dawnsteel Spear | 0.17 | 0.167 – 0.177 | 0.138 – 0.198 | 2.6 | 9% / 92% | 238,206 | 269.3 | 217.1 – 346.4 |  | 32.37 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dawnsteel Spear | 0.943 | 0.926 – 0.981 | 0.77 – 1.094 | 17.5 | 4% / 68% | 147,622 | 166.9 | 135 – 219 |  | 9.36 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dawnsteel Spear | 0.55 | 0.539 – 0.57 | 0.447 – 0.638 | 2.5 | 25% / 78% | 158,526 | 179.2 | 144.5 – 234.2 |  | 7.22 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dawnsteel Spear | 0.23 | 0.226 – 0.239 | 0.187 – 0.267 | 4.1 | 12% / 92% | 239,274 | 270.5 | 218.2 – 347.9 |  | 44.15 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dawnsteel Spear | 0.375 | 0.368 – 0.389 | 0.305 – 0.434 | 6.7 | 17% / 49% | 129,955 | 146.9 | 118.6 – 192.1 |  | 16.26 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dawnsteel Spear | 0.303 | 0.296 – 0.314 | 0.246 – 0.351 | 2.5 | 17% / 93% | 210,062 | 237.5 | 191.5 – 305.5 |  | 13.17 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dawnsteel Spear | 0.474 | 0.466 – 0.492 | 0.386 – 0.549 | 8.1 | 22% / 53% | 142,260 | 160.8 | 129.8 – 210.2 |  | 19.18 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dawnsteel Spear | 0.77 | 0.757 – 0.802 | 0.629 – 0.893 | 15.6 | 32% / 74% | 216,631 | 244.9 | 198.1 – 321.7 |  | 33.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dawnsteel Spear | 0 | 0 – 0.66 | 0 – 0.866 | — | 4% / 64% |  |  | 113.6 – 188.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dawnsteel Spear | 0.026 | 0.029 – 0.465 | 0.024 – 0.612 | 0.5 | 26% / 58% | 130,820 | 147.9 | 118.9 – 193.1 |  | 7.39 | Storm Valley |
| Storm Dragon | 92 | Slash | Dawnsteel Spear | 0.592 | 0.58 – 0.613 | 0.481 – 0.686 | 4.2 | 26% / 75% | 148,671 | 168.1 | 135.6 – 219.8 |  | 5.01 | Storm Valley |
| Storm Elemental | 92 | Slash | Dawnsteel Spear | 0.184 | 0.181 – 0.192 | 0.149 – 0.213 | 3.5 | 9% / 92% | 181,043 | 204.7 | 165.1 – 263.2 |  | 1.48 | Storm Valley |
| Storm Fang | 92 | Slash | Dawnsteel Spear | 0.289 | 0.283 – 0.299 | 0.235 – 0.335 | 5.9 | 13% / 59% | 151,222 | 171 | 137.9 – 223.6 |  | 7.91 | Storm Valley |
| Storm Lynx | 92 | Slash | Dawnsteel Spear | 0.632 | 0.622 – 0.658 | 0.516 – 0.733 | 13.6 | 26% / 75% | 165,559 | 187.2 | 151.3 – 245.5 |  | 4.2 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dawnsteel Spear | 0.764 | 0.751 – 0.795 | 0.624 – 0.886 | 14.7 | 32% / 73% | 191,322 | 216.3 | 174.9 – 283.9 |  | 30.54 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dawnsteel Spear | 0.553 | 0.543 – 0.575 | 0.451 – 0.641 | 10.9 | 25% / 59% | 135,443 | 153.1 | 123.7 – 200.5 |  | 31.05 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dawnsteel Spear | 0.303 | 0.298 – 0.316 | 0.246 – 0.351 | 6.3 | 14% / 56% | 128,913 | 145.7 | 117.6 – 190.6 |  | 5.03 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dawnsteel Spear | 0.239 | 0.264 – 1.014 | 0.212 – 1.336 | 5.7 | 5% / 73% | 146,190 | 165.3 | 132.6 – 214.7 |  | 10.65 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dawnsteel Spear | 0.019 | 0.022 – 0.338 | 0.017 – 0.448 | 0.5 | 2% / 92% | 210,279 | 237.7 | 191.1 – 302.6 |  | 38.58 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dawnsteel Spear | 0.176 | 0.173 – 0.184 | 0.143 – 0.205 | 3.3 | 9% / 93% | 275,901 | 311.9 | 251.6 – 401.2 |  | 73.25 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dawnsteel Spear | 0.526 | 0.515 – 0.544 | 0.428 – 0.61 | 6.2 | 25% / 59% | 122,777 | 138.8 | 112 – 181.5 |  | 7.2 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dawnsteel Spear | 0.028 | 0.031 – 0.898 | 0.025 – 1.183 | 0.6 | 49% / 55% | 119,911 | 135.6 | 109 – 176 |  | 15.45 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dawnsteel Spear | 0.078 | 0.086 – 1.144 | 0.069 – 1.501 | 1.7 | 57% / 72% | 147,726 | 167 | 133.2 – 216 |  | 12 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dawnsteel Spear | 0.001 | 0.001 – 0.318 | 0.001 – 0.42 | 0 | 19% / 92% | 170,636 | 192.9 | 155.1 – 246 |  | 5.3 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dawnsteel Spear | 0.282 | 0.277 – 0.294 | 0.229 – 0.328 | 3.4 | 13% / 57% | 153,600 | 173.7 | 140 – 227 |  | 21.55 | Drowned Abyss |
| Drowned One | 95 | Slash | Dawnsteel Spear | 0.152 | 0.149 – 0.158 | 0.123 – 0.176 | 2.2 | 8% / 93% | 263,858 | 298.3 | 240.5 – 383.8 |  | 53.58 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dawnsteel Spear | 0.724 | 0.71 – 0.751 | 0.59 – 0.839 | 10.1 | 32% / 74% | 148,687 | 168.1 | 135.8 – 220 |  | 0.14 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dawnsteel Spear | 0.15 | 0.147 – 0.155 | 0.121 – 0.174 | 1.7 | 8% / 93% | 230,239 | 260.3 | 209.8 – 334.9 |  | 48.32 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dawnsteel Spear | 0.137 | 0.134 – 0.141 | 0.111 – 0.158 | 0.2 | 8% / 93% | 139,758 | 158 | 127.3 – 203.1 |  | 8.32 | Kraken's Domain (dungeon) |

### Mốc 80

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Lasagna/giờ | Lasagna/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Dragon Spear | 1.093 | 1.049 – 1.273 | 0.812 – 5.619 | 491.8 | 93% / 1% | 9 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Dragon Spear | 1.084 | 1.04 – 1.26 | 0.807 – 6.206 | 487.7 | 93% / 2% | 6 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Dragon Spear | 1.081 | 1.041 – 1.257 | 0.805 – 5.064 | 486.4 | 93% / 2% | 277 | 0.3 | 0.2 – 0.5 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Dragon Spear | 2.034 | 1.946 – 2.333 | 1.537 – 5.914 | 457.6 | 93% / 2% | 34 | 0 | 0 – 0.1 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Dragon Spear | 2.071 | 1.987 – 2.391 | 1.558 – 6.427 | 466.1 | 93% / 2% | 14 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Dragon Spear | 2.456 | 2.349 – 2.806 | 1.862 – 6.01 | 442.1 | 92% / 3% | 42 | 0.1 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Dragon Spear | 2.78 | 2.671 – 3.145 | 2.132 – 5.567 | 416.9 | 91% / 41% | 1,482 | 1.7 | 1.3 – 2.4 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Dragon Spear | 2.427 | 2.334 – 2.766 | 1.849 – 5.858 | 436.9 | 89% / 4% | 147 | 0.2 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Dragon Spear | 3.213 | 3.091 – 3.64 | 2.471 – 6.174 | 413.1 | 9% / 3% | 84 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Dragon Spear | 2.901 | 2.778 – 3.304 | 2.205 – 6.567 | 435.2 | 91% / 6% | 159 | 0.2 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Dragon Spear | 5.101 | 4.989 – 5.582 | 4.117 – 6.942 | 286.9 | 87% / 5% | 239 | 0.3 | 0.2 – 0.4 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Dragon Spear | 3.63 | 3.487 – 4.094 | 2.801 – 6.262 | 408.4 | 91% / 4% | 175 | 0.2 | 0.1 – 0.3 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Dragon Spear | 3.075 | 3 – 3.489 | 2.388 – 5.455 | 395.4 | 86% / 65% | 4,713 | 5.3 | 4 – 7.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Dragon Spear | 4.422 | 4.322 – 4.884 | 3.581 – 6.155 | 306.1 | 83% / 71% | 9,497 | 10.7 | 8.3 – 14.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Dragon Spear | 4.261 | 4.138 – 4.8 | 3.304 – 6.938 | 383.5 | 89% / 11% | 1,206 | 1.4 | 1 – 1.9 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Dragon Spear | 5.16 | 5.005 – 5.715 | 4.153 – 7.547 | 331.7 | 87% / 11% | 1,936 | 2.2 | 1.7 – 3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Dragon Spear | 5.108 | 4.992 – 5.6 | 4.136 – 7.268 | 306.5 | 88% / 7% | 701 | 0.8 | 0.6 – 1.1 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Dragon Spear | 3.976 | 3.86 – 4.491 | 3.138 – 6.348 | 357.9 | 84% / 8% | 1,423 | 1.6 | 1.2 – 2.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Dragon Spear | 5.134 | 5.031 – 5.437 | 4.269 – 6.218 | 154 | 73% / 8% | 19,947 | 22.6 | 17.7 – 29.3 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Dragon Spear | 5.597 | 5.475 – 6.125 | 4.546 – 7.823 | 265.1 | 82% / 14% | 3,806 | 4.3 | 3.3 – 5.7 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Dragon Spear | 4.601 | 4.526 – 4.978 | 3.783 – 6.161 | 230 | 74% / 8% | 20,692 | 23.4 | 18.4 – 30.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Dragon Spear | 4.207 | 4.111 – 4.609 | 3.413 – 5.811 | 270.4 | 74% / 8% | 24,204 | 27.4 | 21.2 – 36.1 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Dragon Spear | 4.658 | 4.512 – 5.203 | 3.694 – 6.842 | 349.4 | 82% / 16% | 2,882 | 3.3 | 2.5 – 4.5 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Dragon Spear | 6.231 | 6.109 – 6.745 | 5.1 – 8.314 | 243.8 | 85% / 19% | 6,796 | 7.7 | 6 – 10.1 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Dragon Spear | 6.381 | 6.233 – 6.89 | 5.244 – 8.267 | 239.3 | 84% / 19% | 5,099 | 5.8 | 4.5 – 7.6 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Dragon Spear | 4.009 | 3.926 – 4.375 | 3.266 – 5.538 | 257.7 | 7% / 83% | 28,051 | 31.7 | 24.7 – 41.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Dragon Spear | 5.674 | 5.587 – 6.106 | 4.705 – 7.332 | 204.2 | 78% / 12% | 3,293 | 3.7 | 2.9 – 4.9 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Dragon Spear | 4.224 | 4.72 – 5.759 | 3.794 – 7.829 | 152.1 | 88% / 19% | 3,360 | 3.8 | 2.8 – 4.8 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Dragon Spear | 5.527 | 5.426 – 5.931 | 4.6 – 7.029 | 184.2 | 73% / 14% | 7,571 | 8.6 | 6.7 – 11.2 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Dragon Spear | 5.216 | 5.136 – 5.603 | 4.326 – 6.657 | 204.1 | 71% / 14% | 5,126 | 5.8 | 4.6 – 7.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Dragon Spear | 6.019 | 5.912 – 6.44 | 5.01 – 7.559 | 180.6 | 78% / 13% | 5,749 | 6.5 | 5.1 – 8.5 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Dragon Spear | 1.646 | 1.739 – 1.962 | 1.439 – 5.389 | 49.4 | 64% / 85% | 42,312 | 47.8 | 35.8 – 61.9 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Dragon Spear | 6.68 | 6.554 – 7.159 | 5.554 – 8.351 | 187.9 | 8% / 23% | 10,669 | 12.1 | 9.5 – 15.7 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Dragon Spear | 6.193 | 6.075 – 6.625 | 5.149 – 7.682 | 185.8 | 80% / 14% | 7,654 | 8.7 | 6.8 – 11.3 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Dragon Spear | 4.575 | 4.5 – 4.863 | 3.817 – 5.699 | 152.5 | 63% / 85% | 36,808 | 41.6 | 32.8 – 53.8 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Dragon Spear | 6.176 | 6.076 – 6.661 | 5.105 – 8.011 | 213.8 | 79% / 23% | 7,092 | 8 | 6.3 – 10.5 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Dragon Spear | 5.921 | 5.828 – 6.287 | 4.936 – 7.229 | 166.5 | 73% / 14% | 5,227 | 5.9 | 4.6 – 7.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Dragon Spear | 6.395 | 6.27 – 6.862 | 5.322 – 8.102 | 191.8 | 78% / 24% | 8,507 | 9.6 | 7.5 – 12.6 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Dragon Spear | 4.013 | 3.968 – 4.239 | 3.331 – 4.893 | 109.4 | 51% / 87% | 76,465 | 86.5 | 68.2 – 110.1 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Dragon Spear | 6.773 | 6.684 – 7.048 | 5.615 – 7.849 | 74.3 | 73% / 33% | 16,293 | 18.4 | 14.7 – 24 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Dragon Spear | 7.489 | 7.381 – 7.927 | 6.221 – 9.03 | 127.2 | 79% / 29% | 15,503 | 17.5 | 13.9 – 22.7 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Dragon Spear | 6.244 | 6.114 – 6.681 | 5.184 – 7.722 | 200.7 | 81% / 15% | 7,420 | 8.4 | 6.6 – 11 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Dragon Spear | 7.102 | 6.979 – 7.545 | 5.92 – 8.688 | 177.6 | 82% / 26% | 14,025 | 15.9 | 12.5 – 20.7 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Dragon Spear | 2.255 | 2.355 – 2.797 | 1.954 – 6.939 | 81.2 | 78% / 25% | 16,112 | 18.2 | 13.2 – 23.2 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Dragon Spear | 4.183 | 4.138 – 4.417 | 3.472 – 5.092 | 107.6 | 53% / 87% | 43,932 | 49.7 | 39.2 – 63.4 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Dragon Spear | 2.852 | 3.201 – 5.473 | 2.574 – 7.268 | 71.3 | 77% / 16% | 5,932 | 6.7 | 5 – 8.6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Dragon Spear | 7.128 | 7 – 7.562 | 5.949 – 8.662 | 168.8 | 81% / 25% | 9,062 | 10.2 | 8 – 13.3 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Dragon Spear | 5.469 | 5.4 – 5.803 | 4.544 – 6.619 | 129.5 | 64% / 16% | 9,386 | 10.6 | 8.4 – 13.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Dragon Spear | 2.238 | 2.354 – 2.722 | 1.939 – 6.744 | 72 | 79% / 16% | 12,594 | 14.2 | 10.5 – 18.2 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Dragon Spear | 6.479 | 6.384 – 6.888 | 5.385 – 7.92 | 138.8 | 72% / 33% | 19,950 | 22.6 | 17.9 – 29.2 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Dragon Spear | 2.058 | 2.175 – 2.437 | 1.799 – 6.308 | 50.1 | 67% / 18% | 10,424 | 11.8 | 8.9 – 15.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Dragon Spear | 6.45 | 6.332 – 6.848 | 5.386 – 7.834 | 161.2 | 79% / 17% | 8,887 | 10.1 | 7.9 – 13.1 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Dragon Spear | 1.969 | 2.08 – 2.363 | 1.719 – 5.994 | 53.7 | 66% / 19% | 17,461 | 19.7 | 14.8 – 25.7 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Dragon Spear | 5.1 | 5.034 – 5.341 | 4.228 – 5.974 | 70.6 | 54% / 2% | 13,390 | 15.1 | 12.1 – 19.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Dragon Spear | 7.284 | 7.141 – 7.7 | 6.055 – 8.748 | 145.7 | 79% / 29% | 18,695 | 21.1 | 16.7 – 27.4 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Dragon Spear | 5.193 | 5.111 – 5.516 | 4.33 – 6.437 | 166.9 | 6% / 31% | 25,145 | 28.4 | 22.2 – 37 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Dragon Spear | 5.72 | 5.617 – 6.007 | 4.728 – 6.838 | 111.9 | 65% / 2% | 12,750 | 14.4 | 11.4 – 18.6 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Dragon Spear | 1.388 | 1.383 – 1.469 | 1.149 – 1.665 | 31.2 | 14% / 19% | 17,767 | 20.1 | 16.1 – 26.3 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Dragon Spear | 1.367 | 1.444 – 1.621 | 1.188 – 4.19 | 35.1 | 48% / 88% | 91,674 | 103.6 | 79.8 – 134.6 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Dragon Spear | 2.485 | 2.482 – 2.654 | 2.065 – 3.265 | 111.8 | 36% / 89% | 99,550 | 112.5 | 88.8 – 143.3 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Dragon Spear | 1.634 | 1.798 – 4.689 | 1.464 – 6.037 | 30.6 | 67% / 88% | 57,135 | 64.6 | 49.2 – 81.3 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Dragon Spear | 6.468 | 6.388 – 6.864 | 5.372 – 7.82 | 123.8 | 76% / 19% | 15,672 | 17.7 | 14 – 22.9 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Dragon Spear | 7.353 | 7.231 – 7.666 | 6.06 – 8.621 | 89.4 | 74% / 4% | 34,021 | 38.5 | 30.5 – 49.8 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Dragon Spear | 3.464 | 3.431 – 3.657 | 2.884 – 4.104 | 61.1 | 41% / 88% | 62,082 | 70.2 | 56.4 – 91 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Dragon Spear | 6.552 | 6.465 – 6.949 | 5.442 – 7.912 | 122.8 | 71% / 32% | 28,524 | 32.2 | 25.5 – 41.7 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Dragon Spear | 1.51 | 1.594 – 1.771 | 1.313 – 5.138 | 34.8 | 53% / 22% | 19,786 | 22.4 | 17.1 – 29.1 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Dragon Spear | 7.177 | 7.045 – 7.528 | 5.927 – 8.451 | 113.3 | 75% / 38% | 31,138 | 35.2 | 27.8 – 45.5 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Dragon Spear | 1.844 | 2.029 – 5.014 | 1.652 – 6.446 | 31.9 | 64% / 25% | 27,467 | 31.1 | 23.7 – 39.8 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Dragon Spear | 3.646 | 3.613 – 3.822 | 3.019 – 4.267 | 41 | 43% / 89% | 99,498 | 112.5 | 90.3 – 145.8 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Dragon Spear | 4.153 | 4.11 – 4.347 | 3.456 – 4.864 | 61.3 | 44% / 26% | 19,238 | 21.8 | 17.5 – 28.2 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Dragon Spear | 3.33 | 3.691 – 6.715 | 2.99 – 8.703 | 54.5 | 82% / 4% | 28,665 | 32.4 | 24.5 – 41.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Dragon Spear | 3.234 | 3.571 – 6.055 | 2.899 – 7.841 | 58.2 | 8% / 22% | 20,546 | 23.2 | 17.6 – 29.8 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Dragon Spear | 2.151 | 2.367 – 3.88 | 1.927 – 5.039 | 30.7 | 53% / 9% | 113,782 | 128.6 | 100.8 – 163.7 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Dragon Spear | 1.815 | 1.903 – 2.105 | 1.572 – 4.751 | 26.8 | 47% / 25% | 29,240 | 33.1 | 26.2 – 43.2 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Dragon Spear | 1.315 | 1.372 – 1.514 | 1.135 – 3.287 | 19.4 | 35% / 89% | 117,158 | 132.4 | 106 – 171.9 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Dragon Spear | 2.68 | 2.789 – 3.094 | 2.321 – 7.201 | 39.5 | 68% / 4% | 36,485 | 41.2 | 31.8 – 53.9 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Dragon Spear | 2.919 | 2.892 – 3.07 | 2.417 – 3.442 | 43.8 | 34% / 89% | 105,255 | 119 | 95.5 – 154.2 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Dragon Spear | 3.807 | 3.765 – 3.976 | 3.135 – 4.433 | 31.1 | 45% / 33% | 31,358 | 35.5 | 28.5 – 46.5 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Dragon Spear | 4.165 | 4.125 – 4.37 | 3.464 – 4.906 | 55.1 | 45% / 29% | 37,694 | 42.6 | 34.2 – 55.5 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Dragon Spear | 1.321 | 1.379 – 1.526 | 1.14 – 3.339 | 18.6 | 36% / 9% | 122,169 | 138.1 | 110.5 – 179.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Dragon Spear | 6.45 | 6.331 – 6.72 | 5.319 – 7.532 | 96.7 | 71% / 23% | 26,816 | 30.3 | 24.1 – 39 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Dragon Spear | 6.692 | 6.605 – 6.988 | 5.548 – 7.81 | 70.9 | 67% / 51% | 58,593 | 66.2 | 53.1 – 86.2 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Dragon Spear | 5.877 | 5.799 – 6.14 | 4.87 – 6.875 | 75.6 | 59% / 49% | 58,324 | 65.9 | 52.7 – 86 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Dragon Spear | 2.114 | 2.327 – 6.445 | 1.893 – 8.325 | 27.6 | 77% / 53% | 62,274 | 70.4 | 53.7 – 90.3 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Dragon Spear | 5.894 | 5.82 – 6.156 | 4.887 – 6.89 | 71.7 | 59% / 51% | 57,629 | 65.2 | 52.2 – 84.9 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Dragon Spear | 6.821 | 6.715 – 7.125 | 5.63 – 8.011 | 84.1 | 7% / 45% | 53,635 | 60.6 | 48.2 – 78.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Dragon Spear | 5.656 | 5.593 – 5.915 | 4.698 – 6.599 | 64.4 | 62% / 29% | 35,113 | 39.7 | 31.9 – 51.5 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Dragon Spear | 2.659 | 2.631 – 2.785 | 2.191 – 3.098 | 29.9 | 31% / 9% | 106,872 | 120.8 | 97.2 – 156.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Dragon Spear | 5.619 | 5.554 – 5.873 | 4.674 – 6.545 | 58.8 | 62% / 3% | 44,995 | 50.9 | 40.9 – 66.1 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Dragon Spear | 4.351 | 4.295 – 4.518 | 3.568 – 5.047 | 32.1 | 47% / 27% | 38,301 | 43.3 | 34.8 – 56.8 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Dragon Spear | 0.814 | 0.898 – 4.317 | 0.726 – 5.661 | 9.4 | 56% / 33% | 42,523 | 48.1 | 37.3 – 61.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Dragon Spear | 3.422 | 3.393 – 3.596 | 2.833 – 4.01 | 37.1 | 37% / 29% | 38,315 | 43.3 | 34.8 – 56.8 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Dragon Spear | 2.506 | 2.482 – 2.625 | 2.069 – 2.924 | 25.6 | 3% / 9% | 117,350 | 132.7 | 106.8 – 171.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Dragon Spear | 3.58 | 3.549 – 3.752 | 2.95 – 4.171 | 34.6 | 38% / 31% | 42,856 | 48.5 | 38.9 – 63.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Dragon Spear | 2.417 | 2.389 – 2.53 | 1.993 – 2.823 | 22.2 | 29% / 91% | 119,272 | 134.8 | 108.9 – 173.5 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Dragon Spear | 2.649 | 2.62 – 2.766 | 2.182 – 3.092 | 26.2 | 28% / 35% | 62,216 | 70.3 | 56.6 – 92 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Dragon Spear | 2.321 | 2.287 – 2.42 | 1.897 – 2.696 | 16.7 | 28% / 91% | 122,613 | 138.6 | 112.1 – 177.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Dragon Spear | 0.146 | 0.162 – 3.428 | 0.13 – 4.513 | 0.7 | 49% / 41% | 47,580 | 53.8 | 43.2 – 69.9 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Dragon Spear | 1.728 | 1.705 – 1.804 | 1.415 – 2.017 | 15.7 | 2% / 91% | 145,885 | 164.9 | 133.4 – 211.7 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Dragon Spear | 1.457 | 1.428 – 1.509 | 1.184 – 1.69 | 3.5 | 19% / 92% | 127,717 | 144.4 | 116.5 – 185.7 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Dragon Spear | 5.851 | 5.785 – 6.088 | 4.811 – 6.788 | 40.5 | 6% / 6% | 88,236 | 99.8 | 80.1 – 130.6 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Dragon Spear | 5.817 | 5.748 – 6.088 | 4.829 – 6.802 | 65.4 | 6% / 58% | 85,327 | 96.5 | 77.6 – 125.3 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Dragon Spear | 0.787 | 0.816 – 0.901 | 0.678 – 1.746 | 7.6 | 19% / 91% | 163,332 | 184.7 | 149 – 237.3 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Stab | Dragon Spear | 1.194 | 1.177 – 1.246 | 0.973 – 1.388 | 9.3 | 14% / 91% | 219,261 | 247.9 | 200.2 – 318.1 |  | 0.01 | Windy Plains |
| Baby Wurm | 79 | Stab | Dragon Spear | 0.015 | 0.017 – 3.367 | 0.014 – 4.432 | 0.1 | 47% / 39% | 78,696 | 89 | 71.5 – 115.8 |  | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Stab | Dragon Spear | 0.913 | 0.949 – 1.052 | 0.786 – 2.055 | 9.1 | 23% / 91% | 148,663 | 168.1 | 135.7 – 216 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Stab | Dragon Spear | 4.199 | 4.612 – 5.821 | 3.763 – 7.534 | 42.5 | 7% / 58% | 77,364 | 87.5 | 68.9 – 113.3 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Dragon Spear | 3.469 | 3.438 – 3.635 | 2.859 – 4.041 | 35.5 | 38% / 35% | 51,079 | 57.8 | 46.4 – 75.8 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Dragon Spear | 1.418 | 1.398 – 1.479 | 1.154 – 1.649 | 8.5 | 18% / 92% | 189,423 | 214.2 | 172.9 – 275 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Dragon Spear | 4.274 | 4.214 – 4.44 | 3.488 – 4.952 | 25.6 | 44% / 63% | 100,948 | 114.1 | 91.9 – 149.2 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Dragon Spear | 2.129 | 2.095 – 2.219 | 1.737 – 2.47 | 12.8 | 24% / 75% | 154,389 | 174.5 | 141.1 – 228.8 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Dragon Spear | 3.81 | 4.182 – 6.194 | 3.413 – 8.004 | 37.3 | 75% / 56% | 95,610 | 108.1 | 84.8 – 139.4 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Dragon Spear | 0.879 | 0.91 – 1.005 | 0.756 – 1.548 | 5.3 | 17% / 92% | 106,656 | 120.6 | 97.2 – 155 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Dragon Spear | 3.999 | 3.95 – 4.153 | 3.279 – 4.64 | 28.8 | 41% / 64% | 125,794 | 142.2 | 114.4 – 186.1 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Stab | Dragon Spear | 3.252 | 3.213 – 3.394 | 2.675 – 3.796 | 24.4 | 36% / 37% | 82,582 | 93.4 | 75.2 – 122.2 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Stab | Dragon Spear | 0.275 | 0.304 – 3.331 | 0.244 – 4.385 | 2 | 45% / 41% | 69,855 | 79 | 63.2 – 102.3 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Dragon Spear | 2.232 | 2.189 – 2.323 | 1.822 – 2.589 | 14.3 | 25% / 42% | 83,696 | 94.6 | 76.5 – 124.2 |  | 0.01 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Dragon Spear | 1.427 | 1.609 – 3.798 | 1.306 – 4.962 | 3.6 | 65% / 46% | 94,528 | 106.9 | 86 – 139.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Dragon Spear | 0.756 | 0.78 – 0.85 | 0.651 – 1.131 | 2.5 | 14% / 92% | 205,370 | 232.2 | 187.1 – 298.7 |  | 1.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Dragon Spear | 0.948 | 0.984 – 1.085 | 0.816 – 2.042 | 8.9 | 23% / 91% | 188,353 | 212.9 | 171.9 – 273.4 |  | 0.01 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Dragon Spear | 0.934 | 0.917 – 0.971 | 0.759 – 1.083 | 6 | 11% / 92% | 245,047 | 277 | 223.6 – 356.2 |  | 3.13 | Windy Plains |
| Black Dragon | 85 | Stab | Dragon Spear | 4.902 | 4.838 – 5.088 | 4.011 – 5.686 | 29.8 | 52% / 67% | 124,023 | 140.2 | 112.8 – 183.6 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Dragon Spear | 2.663 | 2.627 – 2.776 | 2.175 – 3.094 | 15.7 | 28% / 66% | 149,085 | 168.6 | 136.3 – 221.4 |  | 0 | Windy Plains |
| Blood Imp | 86 | Stab | Dragon Spear | 2.196 | 2.166 – 2.289 | 1.792 – 2.556 | 13.3 | 25% / 45% | 88,154 | 99.7 | 80.6 – 130.7 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Dragon Spear | 1.345 | 1.324 – 1.402 | 1.095 – 1.561 | 7.8 | 17% / 92% | 206,491 | 233.4 | 188.5 – 300 |  | 3.79 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Dragon Spear | 1.94 | 1.91 – 2.021 | 1.581 – 2.25 | 10.6 | 23% / 45% | 94,384 | 106.7 | 86.2 – 139.7 |  | 0.29 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Dragon Spear | 3.816 | 3.762 – 3.978 | 3.117 – 4.429 | 20.2 | 45% / 43% | 94,278 | 106.6 | 86.2 – 139.7 |  | 0.01 | Bloodlands |
| Emerald Dragon | 88 | Stab | Dragon Spear | 4.53 | 4.453 – 4.711 | 3.698 – 5.255 | 23.3 | 49% / 68% | 132,988 | 150.3 | 121.3 – 196.8 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Dragon Spear | 3.692 | 3.627 – 3.843 | 3.017 – 4.283 | 17 | 44% / 44% | 99,273 | 112.2 | 90.8 – 147.3 |  | 0.54 | Bloodlands |
| Drowned Crewman | 89 | Stab | Dragon Spear | 4.45 | 4.376 – 4.623 | 3.632 – 5.156 | 25.5 | 52% / 38% | 91,241 | 103.2 | 83.1 – 134.9 |  | 0.87 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Dragon Spear | 3.321 | 3.267 – 3.462 | 2.713 – 3.855 | 15.3 | 37% / 68% | 144,459 | 163.3 | 132.1 – 214.5 |  | 0.01 | Bloodlands |
| Blood Summoner | 90 | Stab | Dragon Spear | 1.213 | 1.19 – 1.26 | 0.986 – 1.407 | 5.6 | 16% / 92% | 229,150 | 259.1 | 209 – 333.1 |  | 6.16 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Dragon Spear | 5.042 | 4.952 – 5.234 | 4.112 – 5.833 | 28 | 55% / 62% | 125,443 | 141.8 | 114.1 – 185.5 |  | 0.18 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Dragon Spear | 3.877 | 3.799 – 4.014 | 3.152 – 4.498 | 5.3 | 44% / 74% | 142,304 | 160.9 | 129.8 – 210.5 |  | 0.01 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Dragon Spear | 1.336 | 1.314 – 1.389 | 1.087 – 1.55 | 7.2 | 17% / 92% | 230,115 | 260.2 | 210 – 334.4 |  | 10.11 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Dragon Spear | 4.261 | 4.187 – 4.432 | 3.478 – 4.943 | 22.8 | 51% / 4% | 98,640 | 111.5 | 90 – 146 |  | 2.07 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Dragon Spear | 2.161 | 2.118 – 2.235 | 1.757 – 2.507 | 5.3 | 3% / 93% | 202,262 | 228.7 | 184.5 – 294 |  | 0.74 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Dragon Spear | 1.922 | 1.892 – 2.003 | 1.566 – 2.23 | 9.9 | 23% / 44% | 111,277 | 125.8 | 101.6 – 164.6 |  | 2.69 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Dragon Spear | 3.2 | 3.155 – 3.336 | 2.614 – 3.714 | 19.5 | 34% / 7% | 191,928 | 217 | 175.6 – 284.5 |  | 5.14 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Dragon Spear | 0 | 0 – 2.193 | 0 – 2.876 | — | 33% / 57% |  |  | 96.4 – 160.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Dragon Spear | 0.207 | 0.229 – 1.445 | 0.183 – 1.911 | 1.1 | 2% / 5% | 106,595 | 120.5 | 96.9 – 157.4 |  | 0.08 | Storm Valley |
| Storm Dragon | 92 | Stab | Dragon Spear | 4.142 | 4.061 – 4.295 | 3.373 – 4.8 | 8.9 | 45% / 71% | 131,883 | 149.1 | 120.4 – 194.9 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Stab | Dragon Spear | 1.067 | 1.051 – 1.111 | 0.868 – 1.238 | 6.2 | 14% / 92% | 174,314 | 197.1 | 159 – 253.3 |  | 0 | Storm Valley |
| Storm Fang | 92 | Stab | Dragon Spear | 1.975 | 1.944 – 2.056 | 1.61 – 2.291 | 12 | 23% / 5% | 122,516 | 138.5 | 111.9 – 181.5 |  | 0.02 | Storm Valley |
| Storm Lynx | 92 | Stab | Dragon Spear | 4.296 | 4.249 – 4.468 | 3.522 – 4.992 | 27.6 | 46% / 7% | 145,367 | 164.3 | 132.3 – 214.9 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Dragon Spear | 4.146 | 4.086 – 4.309 | 3.384 – 4.809 | 23.9 | 45% / 68% | 167,255 | 189.1 | 152.4 – 247.5 |  | 4.9 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Dragon Spear | 1.709 | 1.683 – 1.781 | 1.393 – 1.983 | 10.1 | 2% / 51% | 111,357 | 125.9 | 101.7 – 164.8 |  | 6.52 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Dragon Spear | 3.524 | 3.475 – 3.669 | 2.877 – 4.09 | 21.9 | 41% / 46% | 101,131 | 114.3 | 92.3 – 149.8 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Dragon Spear | 1.867 | 2.057 – 5.402 | 1.663 – 7.065 | 13.4 | 69% / 67% | 127,849 | 144.5 | 113.8 – 187.1 |  | 0.46 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Dragon Spear | 0.281 | 0.311 – 1.981 | 0.25 – 2.608 | 2 | 3% / 92% | 202,710 | 229.2 | 184.4 – 292.3 |  | 8.87 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Dragon Spear | 1.028 | 1.009 – 1.069 | 0.836 – 1.192 | 5.8 | 13% / 92% | 265,830 | 300.5 | 242.5 – 386.4 |  | 27.16 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Dragon Spear | 1.637 | 1.604 – 1.699 | 1.331 – 1.899 | 5.8 | 2% / 5% | 100,533 | 113.7 | 91.7 – 148.7 |  | 0.15 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Dragon Spear | 0.325 | 0.36 – 3.068 | 0.289 – 4.04 | 2.2 | 43% / 46% | 95,319 | 107.8 | 86.7 – 139.9 |  | 2.15 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Dragon Spear | 0.752 | 0.832 – 4.787 | 0.669 – 6.242 | 5 | 62% / 67% | 129,800 | 146.8 | 116.1 – 189.5 |  | 0.71 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Dragon Spear | 0.09 | 0.099 – 1.867 | 0.08 – 2.452 | 0.6 | 29% / 92% | 164,723 | 186.2 | 149.7 – 237.3 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Dragon Spear | 3.317 | 3.26 – 3.451 | 2.705 – 3.845 | 12.1 | 4% / 48% | 122,758 | 138.8 | 112.2 – 181.9 |  | 3.14 | Drowned Abyss |
| Drowned One | 95 | Stab | Dragon Spear | 1.073 | 1.055 – 1.117 | 0.872 – 1.246 | 4.6 | 14% / 92% | 254,304 | 287.5 | 231.9 – 369.7 |  | 12.85 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Dragon Spear | 3.954 | 3.885 – 4.116 | 3.231 – 4.587 | 16.6 | 44% / 69% | 130,871 | 148 | 119.7 – 194.3 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Dragon Spear | 1.068 | 1.047 – 1.106 | 0.867 – 1.239 | 3.7 | 14% / 92% | 222,064 | 251.1 | 202.5 – 322.9 |  | 11.83 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Dragon Spear | 0.805 | 0.787 – 0.832 | 0.653 – 0.931 | 0.4 | 11% / 93% | 135,126 | 152.8 | 123.1 – 196.6 |  | 0.37 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Dragon Scimitar | 0.348 | 0.337 – 0.411 | 0.255 – 1.676 | 521.8 | 93% / 1% | 7 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragon Scimitar | 0.356 | 0.345 – 0.423 | 0.259 – 1.789 | 534.2 | 93% / 1% | 4 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragon Scimitar | 0.348 | 0.338 – 0.411 | 0.255 – 1.493 | 522 | 92% / 35% | 450 | 0.5 | 0.4 – 0.7 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragon Scimitar | 0.65 | 0.627 – 0.756 | 0.484 – 1.777 | 487.7 | 92% / 2% | 25 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragon Scimitar | 0.682 | 0.657 – 0.8 | 0.501 – 1.873 | 511.2 | 93% / 2% | 10 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragon Scimitar | 0.806 | 0.776 – 0.936 | 0.601 – 1.796 | 483.5 | 92% / 2% | 31 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragon Scimitar | 0.894 | 0.858 – 1.024 | 0.679 – 1.658 | 446.9 | 89% / 63% | 2,182 | 2.5 | 1.9 – 3.5 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragon Scimitar | 0.778 | 0.752 – 0.9 | 0.585 – 1.788 | 466.7 | 89% / 3% | 110 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragon Scimitar | 1.064 | 1.024 – 1.225 | 0.804 – 1.85 | 455.9 | 91% / 3% | 61 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragon Scimitar | 0.932 | 0.897 – 1.078 | 0.701 – 1.979 | 466.1 | 9% / 5% | 118 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragon Scimitar | 1.625 | 1.588 – 1.777 | 1.316 – 2.213 | 304.7 | 89% / 4% | 185 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragon Scimitar | 1.12 | 1.077 – 1.273 | 0.857 – 1.895 | 419.8 | 88% / 3% | 135 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragon Scimitar | 0.968 | 0.94 – 1.102 | 0.743 – 1.623 | 414.7 | 82% / 78% | 5,437 | 6.2 | 4.6 – 8.6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragon Scimitar | 1.363 | 1.329 – 1.503 | 1.101 – 1.885 | 314.4 | 8% / 81% | 10,041 | 11.3 | 8.7 – 15.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragon Scimitar | 1.361 | 1.315 – 1.545 | 1.05 – 2.102 | 408.3 | 86% / 9% | 775 | 0.9 | 0.7 – 1.2 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragon Scimitar | 1.606 | 1.555 – 1.79 | 1.28 – 2.335 | 344.2 | 86% / 8% | 1,272 | 1.4 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragon Scimitar | 1.619 | 1.575 – 1.791 | 1.306 – 2.221 | 323.8 | 86% / 6% | 488 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragon Scimitar | 1.227 | 1.193 – 1.391 | 0.961 – 1.898 | 368.2 | 8% / 7% | 1,008 | 1.1 | 0.9 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragon Scimitar | 1.56 | 1.528 – 1.648 | 1.297 – 1.871 | 156 | 69% / 86% | 20,203 | 22.8 | 17.9 – 29.4 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragon Scimitar | 1.828 | 1.786 – 1.995 | 1.474 – 2.447 | 288.6 | 83% / 11% | 2,528 | 2.9 | 2.2 – 3.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragon Scimitar | 1.334 | 1.314 – 1.441 | 1.099 – 1.757 | 222.3 | 66% / 86% | 21,282 | 24.1 | 18.8 – 30.8 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragon Scimitar | 1.202 | 1.177 – 1.312 | 0.979 – 1.67 | 257.5 | 66% / 86% | 25,091 | 28.4 | 21.8 – 37 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragon Scimitar | 1.446 | 1.405 – 1.625 | 1.139 – 2.169 | 361.6 | 83% / 13% | 1,967 | 2.2 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragon Scimitar | 1.926 | 1.887 – 2.086 | 1.573 – 2.51 | 251.2 | 81% / 15% | 4,698 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragon Scimitar | 2.038 | 1.991 – 2.208 | 1.662 – 2.567 | 254.8 | 82% / 15% | 3,498 | 4 | 3.1 – 5.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragon Scimitar | 1.118 | 1.099 – 1.216 | 0.918 – 1.545 | 239.6 | 6% / 88% | 28,762 | 32.5 | 25.2 – 41.8 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragon Scimitar | 1.701 | 1.675 – 1.824 | 1.411 – 2.143 | 204.1 | 71% / 9% | 2,405 | 2.7 | 2.1 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragon Scimitar | 1.186 | 1.343 – 1.827 | 1.065 – 2.467 | 142.3 | 85% / 15% | 2,394 | 2.7 | 2 – 3.4 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragon Scimitar | 1.587 | 1.559 – 1.694 | 1.324 – 1.993 | 176.3 | 63% / 11% | 5,591 | 6.3 | 5 – 8.3 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragon Scimitar | 1.699 | 1.672 – 1.827 | 1.399 – 2.166 | 221.6 | 74% / 11% | 3,671 | 4.2 | 3.3 – 5.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragon Scimitar | 1.958 | 1.917 – 2.096 | 1.628 – 2.429 | 195.8 | 8% / 1% | 4,131 | 4.7 | 3.7 – 6.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragon Scimitar | 0.456 | 0.482 – 0.542 | 0.398 – 1.407 | 45.6 | 51% / 89% | 42,201 | 47.7 | 35.8 – 61.4 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragon Scimitar | 2.201 | 2.152 – 2.334 | 1.825 – 2.69 | 206.3 | 81% / 18% | 7,414 | 8.4 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragon Scimitar | 1.609 | 1.581 – 1.709 | 1.344 – 1.97 | 160.9 | 62% / 11% | 5,787 | 6.5 | 5.1 – 8.5 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragon Scimitar | 1.201 | 1.186 – 1.276 | 0.998 – 1.466 | 133.4 | 49% / 89% | 37,405 | 42.3 | 33.5 – 54 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragon Scimitar | 2.058 | 2.011 – 2.211 | 1.693 – 2.573 | 237.4 | 8% / 18% | 4,889 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragon Scimitar | 1.73 | 1.693 – 1.833 | 1.44 – 2.075 | 162.2 | 64% / 11% | 3,850 | 4.3 | 3.4 – 5.7 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragon Scimitar | 2.075 | 2.037 – 2.223 | 1.72 – 2.591 | 207.5 | 8% / 19% | 5,941 | 6.7 | 5.3 – 8.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragon Scimitar | 1.116 | 1.1 – 1.178 | 0.925 – 1.339 | 101.4 | 43% / 9% | 76,105 | 86 | 68.2 – 109.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragon Scimitar | 2.24 | 2.202 – 2.327 | 1.851 – 2.591 | 81.9 | 75% / 26% | 11,552 | 13.1 | 10.4 – 17 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragon Scimitar | 2.258 | 2.211 – 2.375 | 1.869 – 2.671 | 127.8 | 73% / 23% | 11,087 | 12.5 | 9.9 – 16.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragon Scimitar | 1.633 | 1.605 – 1.74 | 1.363 – 2.018 | 174.9 | 64% / 12% | 5,623 | 6.4 | 5 – 8.3 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragon Scimitar | 2.166 | 2.123 – 2.288 | 1.803 – 2.616 | 180.5 | 76% / 2% | 10,001 | 11.3 | 8.9 – 14.7 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragon Scimitar | 0.787 | 0.823 – 0.957 | 0.684 – 2.268 | 94.4 | 79% / 2% | 11,340 | 12.8 | 9.2 – 16.3 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragon Scimitar | 1.002 | 0.987 – 1.051 | 0.827 – 1.193 | 85.9 | 37% / 9% | 44,355 | 50.1 | 39.8 – 64.2 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragon Scimitar | 0.849 | 0.941 – 1.792 | 0.764 – 2.365 | 70.8 | 78% / 13% | 4,365 | 4.9 | 3.6 – 6.3 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragon Scimitar | 2.212 | 2.17 – 2.338 | 1.847 – 2.67 | 174.6 | 78% / 2% | 6,424 | 7.3 | 5.7 – 9.5 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragon Scimitar | 1.826 | 1.794 – 1.937 | 1.518 – 2.214 | 144.2 | 68% / 13% | 6,792 | 7.7 | 6.1 – 10 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragon Scimitar | 0.596 | 0.628 – 0.72 | 0.518 – 1.729 | 63.9 | 6% / 12% | 9,326 | 10.5 | 7.8 – 13.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragon Scimitar | 2.159 | 2.115 – 2.279 | 1.795 – 2.607 | 154.2 | 74% / 26% | 14,079 | 15.9 | 12.5 – 20.7 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragon Scimitar | 0.589 | 0.623 – 0.699 | 0.515 – 1.704 | 47.8 | 56% / 14% | 7,714 | 8.7 | 6.6 – 11.4 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragon Scimitar | 1.624 | 1.597 – 1.716 | 1.348 – 1.954 | 135.3 | 59% / 13% | 6,752 | 7.6 | 6 – 9.9 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragon Scimitar | 0.556 | 0.588 – 0.663 | 0.486 – 1.596 | 50.6 | 54% / 15% | 12,944 | 14.6 | 11.1 – 19.1 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragon Scimitar | 1.982 | 1.948 – 2.071 | 1.632 – 2.325 | 91.5 | 68% / 16% | 9,700 | 11 | 8.7 – 14.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragon Scimitar | 2.258 | 2.21 – 2.383 | 1.87 – 2.7 | 150.5 | 76% / 23% | 13,348 | 15.1 | 11.9 – 19.6 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragon Scimitar | 1.731 | 1.699 – 1.855 | 1.439 – 2.169 | 185.4 | 65% / 24% | 17,703 | 20 | 15.8 – 26.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragon Scimitar | 1.528 | 1.499 – 1.601 | 1.263 – 1.802 | 99.7 | 52% / 16% | 9,571 | 10.8 | 8.6 – 13.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragon Scimitar | 0.545 | 0.542 – 0.578 | 0.451 – 0.651 | 40.9 | 18% / 15% | 13,010 | 14.7 | 11.8 – 19.3 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragon Scimitar | 0.334 | 0.352 – 0.393 | 0.29 – 0.968 | 28.6 | 33% / 91% | 90,750 | 102.6 | 80.5 – 132 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragon Scimitar | 0.707 | 0.702 – 0.754 | 0.586 – 0.899 | 106 | 30% / 91% | 98,136 | 111 | 87.6 – 141.4 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragon Scimitar | 0.34 | 0.377 – 1.258 | 0.305 – 1.625 | 21.3 | 55% / 91% | 56,707 | 64.1 | 48.9 – 80.5 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragon Scimitar | 1.557 | 1.527 – 1.629 | 1.286 – 1.83 | 99.4 | 53% / 15% | 11,914 | 13.5 | 10.7 – 17.4 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragon Scimitar | 2.064 | 2.032 – 2.156 | 1.704 – 2.426 | 83.7 | 65% / 31% | 24,816 | 28.1 | 22.3 – 36.5 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragon Scimitar | 0.954 | 0.944 – 0.999 | 0.793 – 1.118 | 56.1 | 34% / 91% | 61,299 | 69.3 | 55.7 – 89.4 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragon Scimitar | 2.033 | 1.997 – 2.14 | 1.682 – 2.417 | 127 | 67% / 25% | 20,474 | 23.1 | 18.3 – 29.9 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragon Scimitar | 0.573 | 0.606 – 0.676 | 0.501 – 1.783 | 44.1 | 59% / 17% | 14,526 | 16.4 | 12.5 – 21.4 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragon Scimitar | 2.059 | 2.018 – 2.159 | 1.705 – 2.42 | 108.4 | 67% / 3% | 22,762 | 25.7 | 20.3 – 33.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragon Scimitar | 0.508 | 0.557 – 1.683 | 0.455 – 2.169 | 29.3 | 68% / 19% | 20,436 | 23.1 | 17.3 – 29.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragon Scimitar | 0.828 | 0.821 – 0.869 | 0.682 – 0.966 | 31.1 | 3% / 91% | 98,678 | 111.6 | 89.7 – 143.1 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragon Scimitar | 1.766 | 1.737 – 1.843 | 1.457 – 2.074 | 86.9 | 61% / 2% | 13,945 | 15.8 | 12.5 – 20.4 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragon Scimitar | 0.88 | 0.969 – 2.007 | 0.788 – 2.6 | 48 | 76% / 32% | 21,009 | 23.8 | 17.8 – 30.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragon Scimitar | 0.762 | 0.834 – 1.567 | 0.682 – 2.02 | 45.7 | 65% / 17% | 15,438 | 17.4 | 13.3 – 22.4 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragon Scimitar | 0.438 | 0.485 – 0.886 | 0.392 – 1.165 | 20.8 | 38% / 92% | 112,304 | 127 | 100.4 – 160.8 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragon Scimitar | 0.712 | 0.738 – 0.82 | 0.617 – 1.731 | 35 | 54% / 2% | 21,552 | 24.4 | 19.1 – 31.8 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragon Scimitar | 0.375 | 0.391 – 0.431 | 0.323 – 0.878 | 18.4 | 29% / 92% | 114,919 | 129.9 | 104.1 – 166.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragon Scimitar | 0.941 | 0.985 – 1.09 | 0.814 – 2.365 | 46.3 | 71% / 32% | 26,358 | 29.8 | 22.9 – 38.9 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragon Scimitar | 0.796 | 0.789 – 0.836 | 0.659 – 0.933 | 39.8 | 29% / 92% | 103,566 | 117.1 | 94 – 150.3 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragon Scimitar | 0.876 | 0.863 – 0.91 | 0.715 – 1.016 | 23.9 | 31% / 26% | 23,496 | 26.6 | 21.4 – 34.8 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragon Scimitar | 0.95 | 0.941 – 1 | 0.787 – 1.117 | 41.9 | 32% / 23% | 28,452 | 32.2 | 25.8 – 42.1 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragon Scimitar | 0.314 | 0.327 – 0.364 | 0.27 – 0.748 | 14.7 | 25% / 92% | 120,117 | 135.8 | 109.3 – 173.6 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragon Scimitar | 1.245 | 1.232 – 1.302 | 1.035 – 1.452 | 62.2 | 41% / 18% | 20,697 | 23.4 | 18.8 – 30.4 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragon Scimitar | 1.791 | 1.772 – 1.873 | 1.489 – 2.09 | 63.2 | 56% / 4% | 43,454 | 49.1 | 39.5 – 63.8 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragon Scimitar | 1.987 | 1.956 – 2.073 | 1.639 – 2.331 | 85.2 | 63% / 39% | 42,182 | 47.7 | 37.9 – 61.9 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragon Scimitar | 0.487 | 0.535 – 1.892 | 0.436 – 2.449 | 21.1 | 7% / 42% | 46,458 | 52.5 | 39.9 – 67.6 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragon Scimitar | 2.009 | 1.977 – 2.094 | 1.661 – 2.349 | 81.5 | 63% / 4% | 41,904 | 47.4 | 37.7 – 61.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragon Scimitar | 1.894 | 1.867 – 1.974 | 1.568 – 2.211 | 77.8 | 6% / 36% | 39,511 | 44.7 | 35.7 – 58.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragon Scimitar | 0.882 | 0.875 – 0.925 | 0.727 – 1.028 | 33.5 | 29% / 23% | 27,022 | 30.6 | 24.6 – 40.1 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragon Scimitar | 0.597 | 0.591 – 0.625 | 0.493 – 0.698 | 22.4 | 22% / 92% | 105,343 | 119.1 | 96.1 – 152.1 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragon Scimitar | 0.866 | 0.857 – 0.907 | 0.714 – 1.009 | 30.2 | 29% / 24% | 34,573 | 39.1 | 31.4 – 51.2 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragon Scimitar | 0.575 | 0.568 – 0.6 | 0.47 – 0.672 | 14.2 | 19% / 21% | 29,088 | 32.9 | 26.6 – 43.1 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragon Scimitar | 0.205 | 0.226 – 1.659 | 0.182 – 2.148 | 7.9 | 67% / 26% | 31,949 | 36.1 | 27.8 – 46.4 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragon Scimitar | 1.303 | 1.286 – 1.362 | 1.074 – 1.514 | 47.1 | 44% / 23% | 28,313 | 32 | 25.7 – 41.9 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragon Scimitar | 0.567 | 0.559 – 0.591 | 0.463 – 0.66 | 19.3 | 21% / 92% | 115,487 | 130.6 | 105.7 – 166.6 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragon Scimitar | 1.644 | 1.625 – 1.714 | 1.35 – 1.907 | 53 | 56% / 24% | 31,543 | 35.7 | 28.7 – 46.5 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragon Scimitar | 0.548 | 0.541 – 0.572 | 0.448 – 0.637 | 16.8 | 2% / 92% | 117,245 | 132.6 | 107.2 – 168.9 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragon Scimitar | 1.009 | 0.998 – 1.056 | 0.831 – 1.174 | 33.3 | 34% / 27% | 46,169 | 52.2 | 42 – 68.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragon Scimitar | 0.52 | 0.512 – 0.542 | 0.424 – 0.603 | 12.5 | 19% / 92% | 120,376 | 136.1 | 110 – 174.1 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragon Scimitar | 0.014 | 0.015 – 1.413 | 0.012 – 1.849 | 0.2 | 63% / 33% | 35,756 | 40.4 | 32.4 – 52.4 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragon Scimitar | 0.471 | 0.465 – 0.491 | 0.385 – 0.547 | 14.3 | 17% / 93% | 142,437 | 161 | 130.2 – 205.7 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragon Scimitar | 0.324 | 0.317 – 0.335 | 0.263 – 0.376 | 2.6 | 13% / 93% | 124,262 | 140.5 | 113.3 – 180.6 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragon Scimitar | 1.422 | 1.405 – 1.479 | 1.168 – 1.654 | 32.8 | 45% / 51% | 70,397 | 79.6 | 64 – 104.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragon Scimitar | 1.754 | 1.728 – 1.826 | 1.456 – 2.039 | 65.8 | 55% / 48% | 65,737 | 74.3 | 59.7 – 96.6 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragon Scimitar | 0.223 | 0.232 – 0.257 | 0.193 – 0.47 | 7.2 | 16% / 93% | 159,308 | 180.1 | 145.3 – 231.5 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragon Scimitar | 0.263 | 0.26 – 0.275 | 0.214 – 0.306 | 6.9 | 1% / 93% | 214,294 | 242.3 | 195.5 – 311.4 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragon Scimitar | 0 | 0 – 1.419 | 0 – 1.852 | — | 62% / 31% |  |  | 50.9 – 83.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragon Scimitar | 0.262 | 0.271 – 0.298 | 0.225 – 0.555 | 8.7 | 19% / 93% | 145,272 | 164.2 | 132.6 – 210.9 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragon Scimitar | 1.286 | 1.405 – 1.891 | 1.152 – 2.446 | 43.3 | 72% / 47% | 59,760 | 67.6 | 53 – 87.4 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragon Scimitar | 0.79 | 0.782 – 0.826 | 0.652 – 0.922 | 26.9 | 26% / 28% | 38,644 | 43.7 | 35.2 – 57.1 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragon Scimitar | 0.386 | 0.38 – 0.402 | 0.314 – 0.448 | 7.7 | 15% / 93% | 184,783 | 208.9 | 168.6 – 268.4 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragon Scimitar | 1.564 | 1.54 – 1.624 | 1.275 – 1.811 | 31.3 | 51% / 54% | 81,115 | 91.7 | 73.7 – 120.2 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragon Scimitar | 0.826 | 0.812 – 0.86 | 0.675 – 0.958 | 16.5 | 29% / 7% | 135,775 | 153.5 | 124.2 – 201.5 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragon Scimitar | 1.077 | 1.179 – 1.888 | 0.965 – 2.441 | 35.1 | 71% / 45% | 72,840 | 82.3 | 64.6 – 106.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragon Scimitar | 0.247 | 0.256 – 0.282 | 0.213 – 0.418 | 5 | 14% / 93% | 108,200 | 122.3 | 98.6 – 157.3 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragon Scimitar | 0.9 | 0.888 – 0.938 | 0.735 – 1.045 | 21.6 | 29% / 56% | 103,801 | 117.3 | 94.8 – 153.7 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragon Scimitar | 0.74 | 0.731 – 0.773 | 0.605 – 0.863 | 18.5 | 25% / 29% | 62,353 | 70.5 | 57 – 92.5 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragon Scimitar | 0.051 | 0.056 – 1.427 | 0.045 – 1.857 | 1.2 | 6% / 33% | 52,699 | 59.6 | 46.7 – 76.7 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragon Scimitar | 1.089 | 1.073 – 1.133 | 0.889 – 1.264 | 23.3 | 38% / 33% | 62,507 | 70.7 | 57 – 92.5 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragon Scimitar | 0.191 | 0.212 – 0.631 | 0.172 – 0.822 | 1.6 | 33% / 36% | 70,994 | 80.3 | 64.6 – 104.8 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragon Scimitar | 0.21 | 0.216 – 0.234 | 0.181 – 0.305 | 2.3 | 12% / 93% | 199,751 | 225.8 | 181.9 – 289.4 |  | 0.09 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragon Scimitar | 0.222 | 0.23 – 0.256 | 0.191 – 0.455 | 6.9 | 16% / 93% | 184,319 | 208.4 | 168.1 – 267.9 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragon Scimitar | 0.251 | 0.247 – 0.262 | 0.204 – 0.291 | 5.4 | 1% / 93% | 238,996 | 270.2 | 218 – 347.4 |  | 1.04 | Windy Plains |
| Black Dragon | 85 | Slash | Dragon Scimitar | 1.119 | 1.104 – 1.165 | 0.914 – 1.299 | 22.7 | 37% / 59% | 104,170 | 117.8 | 95 – 154.2 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragon Scimitar | 1.014 | 1 – 1.058 | 0.829 – 1.178 | 19.9 | 34% / 58% | 122,757 | 138.8 | 112.3 – 181.9 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragon Scimitar | 0.5 | 0.492 – 0.521 | 0.407 – 0.58 | 10.1 | 18% / 35% | 66,435 | 75.1 | 60.7 – 98.3 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragon Scimitar | 0.301 | 0.296 – 0.314 | 0.245 – 0.35 | 5.8 | 12% / 93% | 201,663 | 228 | 184 – 292.9 |  | 1.7 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragon Scimitar | 0.965 | 0.95 – 1.005 | 0.789 – 1.12 | 17.6 | 35% / 36% | 70,738 | 80 | 64.7 – 105 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragon Scimitar | 0.521 | 0.511 – 0.541 | 0.424 – 0.604 | 9.2 | 19% / 34% | 71,588 | 80.9 | 65.4 – 105.8 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragon Scimitar | 1.023 | 1.005 – 1.065 | 0.836 – 1.187 | 17.5 | 35% / 61% | 112,881 | 127.6 | 103.3 – 167.5 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragon Scimitar | 0.492 | 0.484 – 0.512 | 0.401 – 0.571 | 7.6 | 18% / 34% | 75,300 | 85.1 | 68.7 – 111.3 |  | 0.01 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragon Scimitar | 0.614 | 0.605 – 0.64 | 0.501 – 0.713 | 11.7 | 22% / 3% | 69,512 | 78.6 | 63.5 – 103 |  | 0.1 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragon Scimitar | 1.245 | 1.223 – 1.295 | 1.017 – 1.445 | 19.2 | 43% / 61% | 121,346 | 137.2 | 111 – 179.9 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragon Scimitar | 0.268 | 0.263 – 0.279 | 0.218 – 0.311 | 4.1 | 11% / 93% | 223,675 | 252.9 | 204 – 324.4 |  | 3.41 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragon Scimitar | 1.447 | 1.426 – 1.502 | 1.18 – 1.674 | 26.8 | 5% / 53% | 101,111 | 114.3 | 92 – 149.4 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragon Scimitar | 0.865 | 0.848 – 0.895 | 0.703 – 1.004 | 3.9 | 3% / 68% | 124,035 | 140.2 | 113.1 – 183.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragon Scimitar | 0.358 | 0.352 – 0.373 | 0.291 – 0.415 | 6.4 | 15% / 93% | 224,890 | 254.2 | 205.2 – 326.8 |  | 6.86 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragon Scimitar | 0.581 | 0.572 – 0.605 | 0.473 – 0.674 | 10.4 | 22% / 31% | 75,103 | 84.9 | 68.6 – 111.1 |  | 0.64 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragon Scimitar | 0.48 | 0.47 – 0.496 | 0.39 – 0.556 | 3.9 | 21% / 93% | 197,023 | 222.8 | 179.7 – 284.9 |  | 0.01 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragon Scimitar | 0.737 | 0.725 – 0.767 | 0.601 – 0.855 | 12.6 | 28% / 34% | 83,575 | 94.5 | 76.4 – 123.9 |  | 0.89 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragon Scimitar | 1.198 | 1.177 – 1.244 | 0.977 – 1.389 | 24.3 | 4% / 63% | 162,663 | 183.9 | 148.2 – 240.6 |  | 1.64 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragon Scimitar | 0 | 0 – 1.044 | 0 – 1.369 | — | 49% / 47% |  |  | 75.7 – 125.8 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragon Scimitar | 0.062 | 0.068 – 0.724 | 0.055 – 0.955 | 1.1 | 32% / 39% | 80,807 | 91.4 | 73.5 – 119.2 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragon Scimitar | 0.931 | 0.912 – 0.964 | 0.757 – 1.079 | 6.7 | 32% / 64% | 113,285 | 128.1 | 103.4 – 167.5 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragon Scimitar | 0.286 | 0.282 – 0.299 | 0.233 – 0.332 | 5.5 | 12% / 93% | 170,007 | 192.2 | 155.1 – 246.5 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragon Scimitar | 0.441 | 0.435 – 0.46 | 0.359 – 0.512 | 8.9 | 16% / 39% | 92,835 | 105 | 84.8 – 137.2 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragon Scimitar | 0.983 | 0.966 – 1.023 | 0.803 – 1.14 | 21.1 | 32% / 64% | 125,100 | 141.4 | 114.3 – 185.3 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragon Scimitar | 1.183 | 1.162 – 1.23 | 0.966 – 1.372 | 22.7 | 4% / 61% | 141,068 | 159.5 | 128.7 – 208.8 |  | 1.67 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragon Scimitar | 0.854 | 0.84 – 0.89 | 0.698 – 0.991 | 16.9 | 31% / 4% | 84,105 | 95.1 | 76.9 – 124.8 |  | 3.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragon Scimitar | 0.47 | 0.463 – 0.491 | 0.383 – 0.547 | 9.7 | 17% / 37% | 77,014 | 87.1 | 70.3 – 113.9 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragon Scimitar | 0.401 | 0.442 – 1.474 | 0.357 – 1.92 | 9.6 | 59% / 6% | 107,936 | 122 | 96.3 – 157.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragon Scimitar | 0.045 | 0.049 – 0.529 | 0.04 – 0.697 | 1 | 25% / 93% | 198,132 | 224 | 180.1 – 283.7 |  | 6.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragon Scimitar | 0.278 | 0.273 – 0.289 | 0.226 – 0.322 | 5.2 | 11% / 93% | 259,282 | 293.1 | 236.5 – 375.7 |  | 19.57 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragon Scimitar | 0.822 | 0.806 – 0.853 | 0.67 – 0.953 | 9.7 | 31% / 4% | 76,043 | 86 | 69.4 – 112.5 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragon Scimitar | 0.071 | 0.079 – 1.325 | 0.063 – 1.734 | 1.6 | 58% / 36% | 72,203 | 81.6 | 64.6 – 105.4 |  | 0.72 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragon Scimitar | 0.153 | 0.17 – 1.606 | 0.136 – 2.091 | 3.4 | 64% / 59% | 109,001 | 123.2 | 96.7 – 159 |  | 0.01 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragon Scimitar | 0.006 | 0.007 – 0.495 | 0.006 – 0.655 | 0.1 | 24% / 93% | 160,905 | 181.9 | 146.2 – 230.8 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragon Scimitar | 0.444 | 0.436 – 0.462 | 0.361 – 0.515 | 5.4 | 17% / 38% | 93,027 | 105.2 | 84.9 – 137.6 |  | 1.15 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragon Scimitar | 0.238 | 0.234 – 0.248 | 0.193 – 0.276 | 3.4 | 1% / 93% | 248,193 | 280.6 | 226.3 – 359.5 |  | 9 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragon Scimitar | 1.133 | 1.109 – 1.175 | 0.925 – 1.314 | 15.8 | 39% / 62% | 110,999 | 125.5 | 101.5 – 164.8 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragon Scimitar | 0.236 | 0.231 – 0.245 | 0.192 – 0.274 | 2.7 | 1% / 93% | 216,681 | 245 | 197.5 – 313.7 |  | 8.41 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragon Scimitar | 0.217 | 0.212 – 0.224 | 0.176 – 0.251 | 0.3 | 9% / 94% | 131,486 | 148.7 | 119.8 – 189.8 |  | 0.01 | Kraken's Domain (dungeon) |

### Mốc 90

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Orange Cake/giờ | Orange Cake/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Black Dragon Spear | 1.087 | 1.044 – 1.266 | 0.809 – 6.473 | 489.4 | 94% / 1% | 8 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Black Dragon Spear | 1.098 | 1.054 – 1.28 | 0.815 – 7.044 | 494.1 | 94% / 1% | 5 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Black Dragon Spear | 1.088 | 1.046 – 1.267 | 0.809 – 5.769 | 489.8 | 93% / 18% | 248 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Black Dragon Spear | 2.1 | 2.017 – 2.431 | 1.574 – 6.623 | 472.5 | 93% / 2% | 27 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Black Dragon Spear | 2.066 | 1.98 – 2.383 | 1.554 – 7.402 | 464.7 | 93% / 2% | 12 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Black Dragon Spear | 2.499 | 2.392 – 2.86 | 1.892 – 6.832 | 449.8 | 92% / 2% | 34 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Black Dragon Spear | 2.878 | 2.758 – 3.275 | 2.191 – 6.247 | 431.7 | 91% / 37% | 1,297 | 1.4 | 1.1 – 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Black Dragon Spear | 2.466 | 2.36 – 2.821 | 1.871 – 6.687 | 444 | 9% / 3% | 119 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Black Dragon Spear | 3.335 | 3.198 – 3.786 | 2.541 – 6.941 | 428.7 | 91% / 3% | 67 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Black Dragon Spear | 3.008 | 2.888 – 3.449 | 2.277 – 7.382 | 451.2 | 92% / 5% | 126 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Black Dragon Spear | 5.615 | 5.473 – 6.17 | 4.536 – 7.798 | 315.8 | 89% / 4% | 187 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Black Dragon Spear | 3.677 | 3.528 – 4.144 | 2.827 – 7.155 | 413.6 | 92% / 4% | 142 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Black Dragon Spear | 3.153 | 3.04 – 3.578 | 2.438 – 6.209 | 405.4 | 87% / 62% | 4,398 | 4.7 | 3.6 – 6.6 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Black Dragon Spear | 4.744 | 4.607 – 5.256 | 3.821 – 6.944 | 328.4 | 85% / 69% | 8,408 | 9.1 | 7 – 12.5 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Black Dragon Spear | 4.508 | 4.346 – 5.1 | 3.484 – 7.723 | 405.7 | 9% / 9% | 835 | 0.9 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Black Dragon Spear | 5.572 | 5.41 – 6.231 | 4.368 – 8.337 | 358.2 | 88% / 9% | 1,335 | 1.4 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Black Dragon Spear | 5.524 | 5.359 – 6.09 | 4.406 – 8.083 | 331.5 | 89% / 6% | 518 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Black Dragon Spear | 4.281 | 4.172 – 4.842 | 3.32 – 7.066 | 385.3 | 86% / 7% | 1,034 | 1.1 | 0.8 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Black Dragon Spear | 5.818 | 5.72 – 6.198 | 4.86 – 7.193 | 174.5 | 77% / 78% | 18,112 | 19.5 | 15.3 – 25.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Black Dragon Spear | 6.306 | 6.176 – 6.955 | 5.102 – 8.745 | 298.7 | 84% / 12% | 2,650 | 2.9 | 2.2 – 3.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Black Dragon Spear | 5.038 | 4.939 – 5.479 | 4.112 – 7.131 | 251.9 | 77% / 78% | 18,776 | 20.2 | 15.8 – 26.7 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Black Dragon Spear | 4.601 | 4.509 – 5.094 | 3.715 – 6.675 | 295.8 | 77% / 78% | 21,821 | 23.5 | 18.2 – 31.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Black Dragon Spear | 4.754 | 4.613 – 5.362 | 3.753 – 7.907 | 356.5 | 84% / 13% | 2,102 | 2.3 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Black Dragon Spear | 6.822 | 6.671 – 7.456 | 5.536 – 9.411 | 266.9 | 86% / 15% | 4,892 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Black Dragon Spear | 6.86 | 6.709 – 7.467 | 5.59 – 9.439 | 257.2 | 86% / 16% | 3,708 | 4 | 3.1 – 5.3 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Black Dragon Spear | 4.451 | 4.353 – 4.913 | 3.594 – 6.418 | 286.2 | 74% / 82% | 25,296 | 27.3 | 21.1 – 36.3 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Black Dragon Spear | 6.291 | 6.193 – 6.814 | 5.178 – 8.442 | 226.5 | 8% / 1% | 2,462 | 2.6 | 2.1 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Black Dragon Spear | 5.002 | 5.549 – 6.522 | 4.495 – 8.641 | 180.1 | 89% / 16% | 2,428 | 2.6 | 1.9 – 3.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Black Dragon Spear | 6.226 | 6.13 – 6.709 | 5.16 – 8.175 | 207.5 | 76% / 11% | 5,663 | 6.1 | 4.8 – 8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Black Dragon Spear | 5.93 | 5.832 – 6.39 | 4.875 – 7.756 | 232 | 75% / 11% | 3,812 | 4.1 | 3.2 – 5.4 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Black Dragon Spear | 6.886 | 6.768 – 7.379 | 5.709 – 8.652 | 206.6 | 81% / 11% | 4,291 | 4.6 | 3.6 – 6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Black Dragon Spear | 1.826 | 1.929 – 2.194 | 1.593 – 6.387 | 54.8 | 69% / 84% | 39,724 | 42.8 | 31.6 – 55 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Black Dragon Spear | 7.626 | 7.501 – 8.186 | 6.303 – 9.56 | 214.5 | 82% / 19% | 7,754 | 8.4 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Black Dragon Spear | 7.027 | 6.899 – 7.536 | 5.819 – 8.801 | 210.8 | 82% / 12% | 5,733 | 6.2 | 4.9 – 8.1 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Black Dragon Spear | 5.468 | 5.365 – 5.848 | 4.551 – 6.788 | 182.2 | 68% / 84% | 33,521 | 36.1 | 28.5 – 47.1 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Black Dragon Spear | 7.003 | 6.866 – 7.565 | 5.737 – 9.164 | 242.4 | 82% / 18% | 5,129 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Black Dragon Spear | 6.816 | 6.677 – 7.287 | 5.672 – 8.446 | 191.7 | 77% / 12% | 3,904 | 4.2 | 3.3 – 5.5 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Black Dragon Spear | 7.254 | 7.139 – 7.801 | 5.987 – 9.282 | 217.6 | 81% / 19% | 6,195 | 6.7 | 5.3 – 8.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Black Dragon Spear | 4.931 | 4.869 – 5.245 | 4.098 – 6.093 | 134.5 | 58% / 86% | 70,363 | 75.8 | 60 – 97.4 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Black Dragon Spear | 8.147 | 8.012 – 8.456 | 6.714 – 9.448 | 89.4 | 76% / 27% | 12,086 | 13 | 10.3 – 16.9 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Black Dragon Spear | 8.658 | 8.496 – 9.154 | 7.197 – 10.383 | 147 | 82% / 24% | 11,485 | 12.4 | 9.8 – 16.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Black Dragon Spear | 6.825 | 6.716 – 7.34 | 5.627 – 8.736 | 219.4 | 83% / 12% | 5,604 | 6 | 4.8 – 7.9 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Black Dragon Spear | 7.97 | 7.805 – 8.538 | 6.623 – 9.907 | 199.2 | 84% / 21% | 10,351 | 11.2 | 8.8 – 14.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Black Dragon Spear | 2.386 | 2.496 – 3.104 | 2.07 – 7.862 | 85.9 | 81% / 2% | 12,094 | 13 | 9.3 – 16.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Black Dragon Spear | 5.214 | 5.146 – 5.538 | 4.332 – 6.34 | 134.1 | 6% / 86% | 40,401 | 43.5 | 34.5 – 55.9 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Black Dragon Spear | 3.892 | 4.355 – 6.267 | 3.515 – 8.311 | 97.3 | 8% / 13% | 4,454 | 4.8 | 3.5 – 6.1 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Black Dragon Spear | 8.044 | 7.882 – 8.596 | 6.693 – 9.914 | 190.5 | 83% / 21% | 6,677 | 7.2 | 5.7 – 9.4 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Black Dragon Spear | 6.405 | 6.296 – 6.795 | 5.343 – 7.852 | 151.7 | 69% / 13% | 7,071 | 7.6 | 6 – 9.9 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Black Dragon Spear | 2.389 | 2.508 – 2.905 | 2.068 – 7.734 | 76.8 | 82% / 13% | 9,715 | 10.5 | 7.5 – 13.4 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Black Dragon Spear | 7.596 | 7.465 – 8.065 | 6.338 – 9.308 | 162.8 | 76% / 27% | 14,697 | 15.8 | 12.4 – 20.6 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Black Dragon Spear | 2.258 | 2.386 – 2.712 | 1.97 – 7.393 | 54.9 | 72% / 15% | 8,047 | 8.7 | 6.4 – 11.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Black Dragon Spear | 7.268 | 7.133 – 7.744 | 6.05 – 8.973 | 181.7 | 81% / 14% | 6,726 | 7.2 | 5.7 – 9.4 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Black Dragon Spear | 2.159 | 2.283 – 2.642 | 1.881 – 6.952 | 58.9 | 7% / 15% | 13,486 | 14.5 | 10.8 – 18.8 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Black Dragon Spear | 6.395 | 6.29 – 6.678 | 5.272 – 7.525 | 88.5 | 61% / 17% | 10,147 | 10.9 | 8.7 – 14.2 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Black Dragon Spear | 8.183 | 8.045 – 8.681 | 6.823 – 9.989 | 163.7 | 81% / 24% | 13,918 | 15 | 11.7 – 19.5 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Black Dragon Spear | 6.003 | 5.891 – 6.455 | 4.996 – 7.762 | 192.9 | 65% / 25% | 18,494 | 19.9 | 15.7 – 26 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Black Dragon Spear | 6.824 | 6.715 – 7.215 | 5.659 – 8.213 | 133.5 | 69% / 16% | 9,673 | 10.4 | 8.2 – 13.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Black Dragon Spear | 1.822 | 1.816 – 1.935 | 1.52 – 2.2 | 41 | 17% / 16% | 13,670 | 14.7 | 11.8 – 19.3 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Black Dragon Spear | 1.644 | 1.741 – 1.946 | 1.435 – 5.377 | 42.3 | 55% / 87% | 86,697 | 93.4 | 70.7 – 121.1 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Black Dragon Spear | 3.224 | 3.183 – 3.472 | 2.683 – 4.343 | 145.1 | 43% / 88% | 91,318 | 98.4 | 77.8 – 124.8 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Black Dragon Spear | 2.448 | 2.699 – 5.524 | 2.192 – 7.141 | 45.9 | 71% / 87% | 53,565 | 57.7 | 43.7 – 73.5 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Black Dragon Spear | 7.467 | 7.339 – 7.932 | 6.211 – 9.063 | 143 | 79% / 15% | 11,928 | 12.9 | 10.2 – 16.7 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Black Dragon Spear | 8.575 | 8.401 – 8.982 | 7.105 – 10.169 | 104.3 | 77% / 32% | 25,637 | 27.6 | 21.8 – 35.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Black Dragon Spear | 4.634 | 4.57 – 4.854 | 3.83 – 5.479 | 81.8 | 49% / 88% | 57,902 | 62.4 | 49.7 – 80.2 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Black Dragon Spear | 7.583 | 7.467 – 8.056 | 6.306 – 9.247 | 142.2 | 74% / 26% | 21,283 | 22.9 | 18.2 – 29.7 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Black Dragon Spear | 1.737 | 1.841 – 2.076 | 1.514 – 6.299 | 40.1 | 6% / 18% | 15,329 | 16.5 | 12.4 – 21.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Black Dragon Spear | 8.173 | 8.059 – 8.657 | 6.79 – 9.856 | 129 | 78% / 31% | 23,480 | 25.3 | 20 – 32.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Black Dragon Spear | 2.732 | 3.03 – 5.859 | 2.457 – 7.603 | 47.3 | 69% / 2% | 21,061 | 22.7 | 17.2 – 29.2 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Black Dragon Spear | 4.936 | 4.88 – 5.17 | 4.105 – 5.745 | 55.5 | 5% / 88% | 93,557 | 100.8 | 81 – 130.5 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Black Dragon Spear | 5.421 | 5.346 – 5.676 | 4.484 – 6.401 | 80 | 52% / 21% | 14,642 | 15.8 | 12.6 – 20.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Black Dragon Spear | 4.524 | 5.017 – 7.603 | 4.062 – 9.942 | 74 | 84% / 33% | 21,570 | 23.2 | 17.5 – 29.9 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Black Dragon Spear | 4.287 | 4.749 – 6.776 | 3.852 – 8.885 | 77.2 | 83% / 18% | 15,705 | 16.9 | 12.8 – 21.7 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Black Dragon Spear | 3.024 | 3.358 – 4.867 | 2.718 – 6.287 | 43.2 | 6% / 89% | 107,502 | 115.9 | 90.7 – 146.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Black Dragon Spear | 2.198 | 2.313 – 2.55 | 1.907 – 6.164 | 32.4 | 55% / 2% | 22,693 | 24.5 | 19 – 31.9 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Black Dragon Spear | 1.638 | 1.702 – 1.893 | 1.417 – 4.398 | 24.2 | 42% / 89% | 111,528 | 120.2 | 95.4 – 155.7 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Black Dragon Spear | 2.955 | 3.122 – 3.441 | 2.558 – 8.584 | 43.6 | 72% / 33% | 27,826 | 30 | 22.9 – 39 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Black Dragon Spear | 3.887 | 3.853 – 4.101 | 3.237 – 4.59 | 58.3 | 41% / 89% | 99,166 | 106.9 | 85.9 – 138.5 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Black Dragon Spear | 5.193 | 5.13 – 5.406 | 4.262 – 6.024 | 42.5 | 53% / 27% | 24,189 | 26.1 | 20.9 – 34.1 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Black Dragon Spear | 5.5 | 5.431 – 5.764 | 4.56 – 6.485 | 72.8 | 53% / 23% | 28,886 | 31.1 | 24.9 – 40.6 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Black Dragon Spear | 1.637 | 1.715 – 1.9 | 1.416 – 4.474 | 23 | 43% / 89% | 116,473 | 125.5 | 99.7 – 162.7 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Black Dragon Spear | 7.456 | 7.322 – 7.823 | 6.163 – 8.865 | 111.8 | 75% / 19% | 20,606 | 22.2 | 17.5 – 28.7 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Black Dragon Spear | 8.132 | 8.003 – 8.479 | 6.711 – 9.49 | 86.1 | 72% / 42% | 44,721 | 48.2 | 38.3 – 62.5 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Black Dragon Spear | 7.248 | 7.121 – 7.574 | 5.967 – 8.506 | 93.2 | 65% / 4% | 43,986 | 47.4 | 37.6 – 61.2 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Black Dragon Spear | 3.194 | 3.509 – 7.419 | 2.862 – 9.566 | 41.7 | 8% / 44% | 47,980 | 51.7 | 39.3 – 66.5 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Black Dragon Spear | 7.312 | 7.191 – 7.63 | 6.027 – 8.573 | 88.9 | 64% / 42% | 43,713 | 47.1 | 37.4 – 61 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Black Dragon Spear | 8.148 | 7.99 – 8.537 | 6.735 – 9.595 | 100.5 | 74% / 37% | 40,653 | 43.8 | 34.7 – 56.5 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Black Dragon Spear | 6.973 | 6.868 – 7.259 | 5.769 – 8.121 | 79.4 | 67% / 24% | 27,047 | 29.1 | 23.2 – 38 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Black Dragon Spear | 3.59 | 3.551 – 3.757 | 2.956 – 4.176 | 40.4 | 37% / 9% | 101,462 | 109.3 | 87.8 – 141.8 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Black Dragon Spear | 6.967 | 6.878 – 7.256 | 5.776 – 8.081 | 72.9 | 67% / 25% | 34,730 | 37.4 | 30 – 48.8 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Black Dragon Spear | 5.698 | 5.637 – 5.961 | 4.682 – 6.624 | 42 | 54% / 22% | 29,708 | 32 | 25.7 – 41.9 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Black Dragon Spear | 1.543 | 1.7 – 5.499 | 1.382 – 7.156 | 17.8 | 62% / 27% | 32,913 | 35.5 | 27.4 – 45.7 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Black Dragon Spear | 4.596 | 4.554 – 4.826 | 3.813 – 5.412 | 49.8 | 44% / 24% | 29,621 | 31.9 | 25.6 – 41.7 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Black Dragon Spear | 3.437 | 3.395 – 3.578 | 2.826 – 3.994 | 35.1 | 35% / 9% | 111,602 | 120.3 | 96.6 – 155.9 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Black Dragon Spear | 4.841 | 4.794 – 5.068 | 4.01 – 5.624 | 46.9 | 46% / 25% | 33,051 | 35.6 | 28.6 – 46.6 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Black Dragon Spear | 3.336 | 3.292 – 3.465 | 2.735 – 3.872 | 30.6 | 34% / 9% | 113,617 | 122.5 | 98.5 – 158.5 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Black Dragon Spear | 3.567 | 3.534 – 3.737 | 2.939 – 4.166 | 35.3 | 33% / 28% | 48,332 | 52.1 | 41.8 – 68.4 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Black Dragon Spear | 3.157 | 3.117 – 3.291 | 2.581 – 3.677 | 22.7 | 33% / 9% | 117,008 | 126.1 | 101.8 – 162.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Black Dragon Spear | 0.533 | 0.589 – 4.518 | 0.473 – 5.949 | 2.4 | 56% / 34% | 37,122 | 40 | 32.2 – 52 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Black Dragon Spear | 2.365 | 2.334 – 2.468 | 1.943 – 2.762 | 21.5 | 24% / 91% | 139,614 | 150.5 | 121.5 – 193 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Black Dragon Spear | 2.012 | 1.974 – 2.094 | 1.635 – 2.334 | 4.8 | 23% / 91% | 122,850 | 132.4 | 106.8 – 170.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Black Dragon Spear | 7.337 | 7.248 – 7.649 | 6.024 – 8.514 | 50.8 | 66% / 53% | 72,284 | 77.9 | 62.6 – 101.6 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Black Dragon Spear | 7.252 | 7.137 – 7.559 | 5.994 – 8.49 | 81.6 | 65% / 49% | 68,015 | 73.3 | 58.4 – 95.5 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Black Dragon Spear | 0.991 | 1.029 – 1.142 | 0.853 – 2.359 | 9.6 | 23% / 91% | 156,980 | 169.2 | 136.6 – 217.4 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Stab | Black Dragon Spear | 1.641 | 1.618 – 1.712 | 1.339 – 1.908 | 12.8 | 17% / 91% | 210,462 | 226.8 | 183.3 – 291.3 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Stab | Black Dragon Spear | 0.222 | 0.245 – 4.598 | 0.196 – 6 | 0.9 | 54% / 32% | 61,576 | 66.4 | 53.4 – 86.2 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Black Dragon Spear | 1.152 | 1.201 – 1.327 | 0.99 – 2.764 | 11.5 | 27% / 91% | 142,860 | 154 | 124.2 – 197.8 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Stab | Black Dragon Spear | 5.537 | 6.013 – 7.082 | 4.949 – 9.172 | 56 | 74% / 49% | 61,824 | 66.6 | 52.2 – 86.2 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Black Dragon Spear | 4.696 | 4.651 – 4.924 | 3.892 – 5.458 | 48 | 45% / 29% | 39,623 | 42.7 | 34.3 – 55.8 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Black Dragon Spear | 1.981 | 1.947 – 2.063 | 1.615 – 2.298 | 11.9 | 21% / 91% | 181,978 | 196.1 | 158.5 – 251.9 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Black Dragon Spear | 5.734 | 5.665 – 5.973 | 4.716 – 6.665 | 34.4 | 52% / 55% | 84,049 | 90.6 | 72.8 – 119 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Black Dragon Spear | 2.911 | 2.87 – 3.036 | 2.379 – 3.389 | 17.5 | 28% / 7% | 138,766 | 149.6 | 121 – 196.3 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Black Dragon Spear | 5.017 | 5.522 – 7.316 | 4.497 – 9.488 | 49.1 | 78% / 47% | 75,715 | 81.6 | 64 – 105.3 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Black Dragon Spear | 1.136 | 1.176 – 1.299 | 0.976 – 2.12 | 6.8 | 2% / 91% | 106,093 | 114.3 | 92.2 – 147 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Black Dragon Spear | 5.399 | 5.341 – 5.65 | 4.445 – 6.282 | 38.9 | 49% / 58% | 105,935 | 114.2 | 91.6 – 149.6 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Stab | Black Dragon Spear | 4.451 | 4.399 – 4.644 | 3.665 – 5.177 | 33.4 | 43% / 3% | 64,358 | 69.4 | 55.7 – 91 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Stab | Black Dragon Spear | 0.745 | 0.823 – 4.491 | 0.662 – 5.849 | 5.4 | 52% / 34% | 54,574 | 58.8 | 46.5 – 76 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Black Dragon Spear | 3.003 | 2.962 – 3.134 | 2.453 – 3.496 | 19.3 | 29% / 34% | 65,279 | 70.3 | 57 – 92.3 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Black Dragon Spear | 2.206 | 2.505 – 4.575 | 2.025 – 6.071 | 5.5 | 7% / 38% | 74,293 | 80.1 | 64.5 – 104.6 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Black Dragon Spear | 1.002 | 1.035 – 1.136 | 0.863 – 1.577 | 3.3 | 17% / 92% | 198,151 | 213.6 | 172 – 274.7 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Black Dragon Spear | 1.194 | 1.245 – 1.376 | 1.027 – 2.747 | 11.2 | 27% / 91% | 181,241 | 195.3 | 157.7 – 250.9 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Black Dragon Spear | 1.271 | 1.253 – 1.326 | 1.034 – 1.478 | 8.2 | 14% / 91% | 235,943 | 254.3 | 205.3 – 326.6 |  | 0 | Windy Plains |
| Black Dragon | 85 | Stab | Black Dragon Spear | 6.453 | 6.362 – 6.706 | 5.295 – 7.477 | 39.2 | 59% / 6% | 105,999 | 114.2 | 91.7 – 149.7 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Black Dragon Spear | 3.693 | 3.642 – 3.846 | 3.016 – 4.286 | 21.7 | 33% / 59% | 126,809 | 136.7 | 110.4 – 179 |  | 0 | Windy Plains |
| Blood Imp | 86 | Stab | Black Dragon Spear | 3.03 | 2.99 – 3.163 | 2.476 – 3.53 | 18.4 | 30% / 37% | 69,029 | 74.4 | 60.2 – 97.6 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Black Dragon Spear | 1.86 | 1.832 – 1.938 | 1.516 – 2.158 | 10.8 | 2% / 92% | 198,798 | 214.2 | 173.1 – 274.6 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Black Dragon Spear | 2.665 | 2.63 – 2.777 | 2.176 – 3.097 | 14.5 | 27% / 37% | 73,779 | 79.5 | 64.3 – 104.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Black Dragon Spear | 5.222 | 5.143 – 5.421 | 4.26 – 6.042 | 27.6 | 53% / 35% | 73,766 | 79.5 | 64 – 104 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Stab | Black Dragon Spear | 6.058 | 5.936 – 6.283 | 4.938 – 7.013 | 31.1 | 56% / 63% | 114,963 | 123.9 | 99.6 – 162.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Black Dragon Spear | 5.039 | 4.955 – 5.241 | 4.114 – 5.846 | 23.3 | 52% / 36% | 77,812 | 83.9 | 67.6 – 109.8 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Stab | Black Dragon Spear | 5.795 | 5.706 – 6.011 | 4.734 – 6.712 | 33.2 | 59% / 31% | 71,390 | 76.9 | 61.8 – 101 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Black Dragon Spear | 4.585 | 4.522 – 4.778 | 3.745 – 5.322 | 21.2 | 43% / 62% | 124,869 | 134.6 | 108.8 – 176.3 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Stab | Black Dragon Spear | 1.67 | 1.643 – 1.737 | 1.359 – 1.938 | 7.7 | 19% / 92% | 221,043 | 238.2 | 192.3 – 306.1 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Black Dragon Spear | 6.463 | 6.379 – 6.717 | 5.301 – 7.49 | 35.9 | 61% / 55% | 104,476 | 112.6 | 90.4 – 147.8 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Black Dragon Spear | 5.374 | 5.267 – 5.566 | 4.373 – 6.231 | 7.3 | 52% / 69% | 126,868 | 136.7 | 110.4 – 178.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Black Dragon Spear | 1.846 | 1.818 – 1.924 | 1.504 – 2.142 | 9.9 | 21% / 91% | 221,801 | 239.1 | 193.1 – 306.6 |  | 0.58 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Black Dragon Spear | 5.595 | 5.513 – 5.807 | 4.562 – 6.476 | 30 | 58% / 32% | 77,274 | 83.3 | 67 – 109.1 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Black Dragon Spear | 2.981 | 2.923 – 3.098 | 2.426 – 3.457 | 7.2 | 35% / 92% | 195,292 | 210.5 | 169.9 – 270.5 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Black Dragon Spear | 2.67 | 2.627 – 2.781 | 2.179 – 3.098 | 13.7 | 27% / 36% | 87,458 | 94.3 | 76.2 – 123.7 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Black Dragon Spear | 4.349 | 4.302 – 4.534 | 3.571 – 5.076 | 26.4 | 4% / 64% | 167,043 | 180 | 144.9 – 235.3 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Black Dragon Spear | 0 | 0 – 3.064 | 0 – 4.019 | — | 39% / 48% |  |  | 75 – 124.7 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Black Dragon Spear | 0.471 | 0.521 – 1.99 | 0.418 – 2.631 | 2.6 | 24% / 41% | 83,861 | 90.4 | 72.7 – 118 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Black Dragon Spear | 5.678 | 5.571 – 5.901 | 4.631 – 6.579 | 12.2 | 53% / 65% | 115,986 | 125 | 101 – 163.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Stab | Black Dragon Spear | 1.455 | 1.435 – 1.518 | 1.186 – 1.697 | 8.4 | 16% / 92% | 168,207 | 181.3 | 146.4 – 232.8 |  | 0 | Storm Valley |
| Storm Fang | 92 | Stab | Black Dragon Spear | 2.738 | 2.694 – 2.853 | 2.238 – 3.177 | 16.6 | 27% / 41% | 96,484 | 104 | 84.1 – 136.5 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Stab | Black Dragon Spear | 5.728 | 5.672 – 5.999 | 4.722 – 6.669 | 36.8 | 54% / 65% | 126,781 | 136.6 | 109.7 – 179.2 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Black Dragon Spear | 5.603 | 5.532 – 5.817 | 4.595 – 6.5 | 32.3 | 53% / 62% | 144,340 | 155.6 | 125 – 204 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Black Dragon Spear | 2.361 | 2.322 – 2.459 | 1.927 – 2.739 | 14 | 24% / 42% | 87,670 | 94.5 | 76.4 – 124 |  | 0.55 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Black Dragon Spear | 4.841 | 4.777 – 5.025 | 3.954 – 5.615 | 30.1 | 49% / 38% | 79,179 | 85.3 | 68.6 – 111.8 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Black Dragon Spear | 2.868 | 3.161 – 6.593 | 2.569 – 8.614 | 20.6 | 73% / 61% | 110,311 | 118.9 | 93.5 – 153.4 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Black Dragon Spear | 0.629 | 0.696 – 2.703 | 0.559 – 3.56 | 4.4 | 35% / 92% | 195,581 | 210.8 | 169.8 – 269.8 |  | 0.52 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Black Dragon Spear | 1.429 | 1.401 – 1.484 | 1.163 – 1.657 | 8.1 | 16% / 92% | 256,646 | 276.6 | 223.3 – 355.3 |  | 6.37 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Black Dragon Spear | 2.279 | 2.235 – 2.365 | 1.855 – 2.642 | 8 | 23% / 41% | 79,158 | 85.3 | 68.9 – 111.5 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Black Dragon Spear | 0.817 | 0.903 – 4.224 | 0.727 – 5.543 | 5.5 | 51% / 37% | 74,730 | 80.5 | 64.1 – 104.3 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Black Dragon Spear | 1.516 | 1.673 – 6.05 | 1.352 – 7.921 | 10 | 67% / 61% | 111,768 | 120.5 | 94.3 – 155.3 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Black Dragon Spear | 0.313 | 0.347 – 2.577 | 0.278 – 3.393 | 1.9 | 34% / 92% | 159,168 | 171.5 | 138 – 219.3 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Black Dragon Spear | 4.625 | 4.541 – 4.809 | 3.78 – 5.366 | 16.9 | 48% / 39% | 96,525 | 104 | 84.2 – 136.6 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Stab | Black Dragon Spear | 1.492 | 1.465 – 1.551 | 1.214 – 1.731 | 6.4 | 17% / 92% | 245,687 | 264.8 | 213.7 – 340.4 |  | 1.08 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Black Dragon Spear | 5.439 | 5.346 – 5.659 | 4.441 – 6.31 | 22.8 | 52% / 63% | 113,754 | 122.6 | 98.9 – 160.5 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Black Dragon Spear | 1.472 | 1.446 – 1.532 | 1.196 – 1.708 | 5.1 | 17% / 92% | 214,690 | 231.4 | 186.7 – 297.5 |  | 1.25 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Black Dragon Spear | 1.126 | 1.101 – 1.164 | 0.913 – 1.303 | 0.5 | 13% / 93% | 130,881 | 141.1 | 113.7 – 181.5 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Dragonrune Greatsword | 0.309 | 0.297 – 0.357 | 0.233 – 2.07 | 464.3 | 94% / 1% | 8 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragonrune Greatsword | 0.311 | 0.298 – 0.359 | 0.234 – 2.268 | 466.1 | 94% / 1% | 5 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragonrune Greatsword | 0.311 | 0.298 – 0.359 | 0.234 – 1.845 | 466.6 | 93% / 18% | 259 | 0.3 | 0.2 – 0.4 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragonrune Greatsword | 0.586 | 0.56 – 0.667 | 0.444 – 2.14 | 439.1 | 93% / 2% | 29 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragonrune Greatsword | 0.601 | 0.574 – 0.687 | 0.455 – 2.318 | 450.7 | 94% / 2% | 12 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragonrune Greatsword | 0.722 | 0.691 – 0.821 | 0.548 – 2.167 | 433.3 | 93% / 2% | 35 | 0 | 0 – 0.1 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragonrune Greatsword | 0.83 | 0.797 – 0.936 | 0.638 – 1.97 | 415.1 | 91% / 37% | 1,337 | 1.4 | 1.1 – 2 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragonrune Greatsword | 0.722 | 0.691 – 0.821 | 0.548 – 2.122 | 432.9 | 92% / 3% | 122 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragonrune Greatsword | 0.968 | 0.93 – 1.092 | 0.742 – 2.207 | 415 | 92% / 3% | 68 | 0.1 | 0.1 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragonrune Greatsword | 0.858 | 0.823 – 0.975 | 0.653 – 2.354 | 429.1 | 92% / 5% | 132 | 0.1 | 0.1 – 0.2 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragonrune Greatsword | 1.676 | 1.626 – 1.833 | 1.341 – 2.422 | 314.2 | 91% / 4% | 188 | 0.2 | 0.2 – 0.3 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragonrune Greatsword | 1.06 | 1.024 – 1.197 | 0.824 – 2.219 | 397.6 | 91% / 4% | 146 | 0.2 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragonrune Greatsword | 0.92 | 0.891 – 1.042 | 0.715 – 1.946 | 394.4 | 87% / 62% | 4,482 | 4.8 | 3.7 – 6.7 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragonrune Greatsword | 1.437 | 1.393 – 1.593 | 1.156 – 2.152 | 331.5 | 86% / 69% | 8,369 | 9 | 6.9 – 12.4 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragonrune Greatsword | 1.282 | 1.244 – 1.445 | 0.994 – 2.445 | 384.6 | 9% / 9% | 866 | 0.9 | 0.7 – 1.3 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragonrune Greatsword | 1.641 | 1.59 – 1.832 | 1.285 – 2.583 | 351.6 | 9% / 9% | 1,349 | 1.4 | 1.1 – 2 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragonrune Greatsword | 1.652 | 1.603 – 1.828 | 1.316 – 2.474 | 330.3 | 9% / 6% | 519 | 0.6 | 0.4 – 0.8 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragonrune Greatsword | 1.224 | 1.189 – 1.378 | 0.959 – 2.205 | 367.1 | 86% / 7% | 1,066 | 1.1 | 0.9 – 1.6 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragonrune Greatsword | 1.828 | 1.793 – 1.955 | 1.522 – 2.275 | 182.8 | 8% / 78% | 17,927 | 19.3 | 15.2 – 25.2 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragonrune Greatsword | 1.916 | 1.875 – 2.104 | 1.553 – 2.752 | 302.5 | 88% / 12% | 2,635 | 2.8 | 2.2 – 3.8 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragonrune Greatsword | 1.526 | 1.496 – 1.662 | 1.245 – 2.182 | 254.3 | 78% / 78% | 18,712 | 20.2 | 15.7 – 26.6 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragonrune Greatsword | 1.37 | 1.343 – 1.517 | 1.104 – 2.034 | 293.5 | 78% / 78% | 21,894 | 23.6 | 18.3 – 31.6 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragonrune Greatsword | 1.45 | 1.408 – 1.629 | 1.134 – 2.471 | 362.4 | 88% / 13% | 2,082 | 2.2 | 1.7 – 3.1 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragonrune Greatsword | 2.058 | 2.012 – 2.24 | 1.669 – 2.878 | 268.4 | 87% / 15% | 4,882 | 5.3 | 4.1 – 7 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragonrune Greatsword | 2.101 | 2.053 – 2.283 | 1.708 – 2.905 | 262.6 | 87% / 16% | 3,680 | 4 | 3.1 – 5.2 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragonrune Greatsword | 1.278 | 1.249 – 1.408 | 1.036 – 1.986 | 273.9 | 75% / 82% | 25,740 | 27.7 | 21.6 – 36.7 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragonrune Greatsword | 1.903 | 1.875 – 2.065 | 1.566 – 2.594 | 228.4 | 81% / 1% | 2,456 | 2.6 | 2.1 – 3.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragonrune Greatsword | 1.582 | 1.758 – 2.023 | 1.422 – 2.63 | 189.8 | 89% / 16% | 2,398 | 2.6 | 1.9 – 3.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragonrune Greatsword | 1.914 | 1.884 – 2.066 | 1.583 – 2.503 | 212.7 | 77% / 11% | 5,625 | 6.1 | 4.8 – 7.9 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragonrune Greatsword | 1.837 | 1.804 – 1.997 | 1.509 – 2.595 | 239.6 | 83% / 11% | 3,773 | 4.1 | 3.2 – 5.3 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragonrune Greatsword | 2.163 | 2.126 – 2.322 | 1.786 – 2.772 | 216.3 | 86% / 11% | 4,237 | 4.6 | 3.6 – 6 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragonrune Greatsword | 0.508 | 0.539 – 0.621 | 0.444 – 1.938 | 50.8 | 7% / 84% | 39,893 | 43 | 31.7 – 55.2 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragonrune Greatsword | 2.339 | 2.296 – 2.515 | 1.928 – 3.044 | 219.3 | 87% / 19% | 7,705 | 8.3 | 6.6 – 10.9 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragonrune Greatsword | 1.958 | 1.926 – 2.103 | 1.628 – 2.514 | 195.8 | 76% / 12% | 5,844 | 6.3 | 5 – 8.2 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragonrune Greatsword | 1.643 | 1.613 – 1.762 | 1.368 – 2.094 | 182.6 | 69% / 84% | 33,507 | 36.1 | 28.4 – 47.1 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragonrune Greatsword | 2.143 | 2.099 – 2.324 | 1.752 – 2.938 | 247.2 | 87% / 18% | 5,095 | 5.5 | 4.3 – 7.3 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragonrune Greatsword | 2.01 | 1.972 – 2.16 | 1.672 – 2.586 | 188.5 | 78% / 12% | 3,920 | 4.2 | 3.3 – 5.5 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragonrune Greatsword | 2.258 | 2.213 – 2.44 | 1.859 – 2.982 | 225.8 | 86% / 19% | 6,129 | 6.6 | 5.2 – 8.7 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragonrune Greatsword | 1.638 | 1.613 – 1.746 | 1.365 – 2.057 | 148.9 | 65% / 86% | 69,164 | 74.5 | 58.8 – 96.3 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragonrune Greatsword | 2.647 | 2.599 – 2.768 | 2.184 – 3.106 | 96.9 | 84% / 27% | 11,985 | 12.9 | 10.2 – 16.6 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragonrune Greatsword | 2.621 | 2.575 – 2.778 | 2.184 – 3.178 | 148.3 | 82% / 24% | 11,466 | 12.4 | 9.8 – 16.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragonrune Greatsword | 1.932 | 1.903 – 2.082 | 1.602 – 2.533 | 207 | 78% / 12% | 5,695 | 6.1 | 4.8 – 8 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragonrune Greatsword | 2.411 | 2.371 – 2.586 | 2.001 – 3.025 | 200.9 | 84% / 21% | 10,329 | 11.1 | 8.8 – 14.6 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragonrune Greatsword | 0.702 | 0.733 – 0.921 | 0.609 – 2.46 | 84.2 | 86% / 2% | 12,117 | 13.1 | 9.1 – 16.6 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragonrune Greatsword | 1.591 | 1.57 – 1.69 | 1.322 – 1.956 | 136.3 | 61% / 86% | 40,294 | 43.4 | 34.4 – 55.8 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragonrune Greatsword | 1.349 | 1.522 – 1.996 | 1.22 – 2.622 | 112.4 | 85% / 13% | 4,378 | 4.7 | 3.5 – 6 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragonrune Greatsword | 2.444 | 2.398 – 2.62 | 2.034 – 3.069 | 192.9 | 85% / 21% | 6,656 | 7.2 | 5.6 – 9.4 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragonrune Greatsword | 2.167 | 2.133 – 2.306 | 1.81 – 2.7 | 171 | 8% / 13% | 6,906 | 7.4 | 5.8 – 9.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragonrune Greatsword | 0.607 | 0.642 – 0.763 | 0.528 – 2.164 | 65 | 75% / 13% | 9,842 | 10.6 | 7.7 – 13.6 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragonrune Greatsword | 2.474 | 2.432 – 2.641 | 2.064 – 3.063 | 176.7 | 83% / 27% | 14,446 | 15.6 | 12.2 – 20.3 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragonrune Greatsword | 0.633 | 0.671 – 0.763 | 0.553 – 2.272 | 51.4 | 73% / 15% | 8,078 | 8.7 | 6.4 – 11.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragonrune Greatsword | 2.05 | 2.018 – 2.179 | 1.712 – 2.538 | 170.8 | 74% / 14% | 6,817 | 7.3 | 5.7 – 9.6 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragonrune Greatsword | 0.613 | 0.649 – 0.743 | 0.535 – 2.18 | 55.7 | 71% / 15% | 13,532 | 14.6 | 10.8 – 18.8 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragonrune Greatsword | 2.433 | 2.389 – 2.554 | 2.01 – 2.909 | 112.3 | 79% / 17% | 9,877 | 10.6 | 8.4 – 13.7 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragonrune Greatsword | 2.522 | 2.483 – 2.679 | 2.104 – 3.124 | 168.1 | 84% / 24% | 13,842 | 14.9 | 11.6 – 19.5 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragonrune Greatsword | 2.013 | 1.981 – 2.178 | 1.663 – 2.728 | 215.6 | 78% / 25% | 17,961 | 19.4 | 15.2 – 25.3 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragonrune Greatsword | 2.03 | 2.005 – 2.155 | 1.687 – 2.495 | 132.4 | 71% / 16% | 9,686 | 10.4 | 8.3 – 13.5 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragonrune Greatsword | 0.958 | 0.948 – 1.019 | 0.796 – 1.185 | 71.9 | 32% / 16% | 13,221 | 14.2 | 11.4 – 18.6 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragonrune Greatsword | 0.463 | 0.491 – 0.562 | 0.403 – 1.641 | 39.7 | 57% / 87% | 86,938 | 93.7 | 70.8 – 121.5 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragonrune Greatsword | 1.134 | 1.119 – 1.222 | 0.947 – 1.579 | 170.2 | 52% / 88% | 88,578 | 95.5 | 74.5 – 121 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragonrune Greatsword | 0.875 | 0.977 – 1.693 | 0.788 – 2.198 | 54.7 | 72% / 87% | 53,060 | 57.2 | 43.5 – 73.1 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragonrune Greatsword | 2.091 | 2.064 – 2.221 | 1.736 – 2.543 | 133.5 | 71% / 15% | 12,064 | 13 | 10.3 – 16.8 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragonrune Greatsword | 2.623 | 2.579 – 2.753 | 2.174 – 3.119 | 106.3 | 78% / 32% | 25,577 | 27.6 | 21.8 – 35.6 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragonrune Greatsword | 1.616 | 1.594 – 1.706 | 1.337 – 1.943 | 95 | 58% / 88% | 57,048 | 61.5 | 48.8 – 78.6 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragonrune Greatsword | 2.417 | 2.377 – 2.564 | 2.015 – 2.968 | 151 | 79% / 26% | 21,058 | 22.7 | 17.9 – 29.5 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragonrune Greatsword | 0.588 | 0.625 – 0.716 | 0.514 – 2.269 | 45.3 | 75% / 18% | 15,244 | 16.4 | 12.2 – 21.3 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragonrune Greatsword | 2.523 | 2.483 – 2.668 | 2.092 – 3.04 | 132.8 | 79% / 31% | 23,377 | 25.2 | 19.9 – 32.6 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragonrune Greatsword | 1.103 | 1.227 – 1.979 | 0.993 – 2.616 | 63.6 | 8% / 2% | 20,693 | 22.3 | 16.9 – 28.6 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragonrune Greatsword | 1.53 | 1.516 – 1.601 | 1.274 – 1.798 | 57.4 | 52% / 88% | 93,368 | 100.6 | 80.9 – 130.3 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragonrune Greatsword | 2.294 | 2.252 – 2.407 | 1.895 – 2.742 | 112.8 | 76% / 21% | 14,108 | 15.2 | 12 – 19.6 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragonrune Greatsword | 1.515 | 1.68 – 2.262 | 1.368 – 3.008 | 82.7 | 84% / 33% | 21,365 | 23 | 17.4 – 29.5 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragonrune Greatsword | 1.315 | 1.477 – 1.952 | 1.188 – 2.563 | 78.9 | 78% / 18% | 15,675 | 16.9 | 12.8 – 21.7 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragonrune Greatsword | 1.056 | 1.167 – 1.501 | 0.946 – 1.936 | 50.3 | 61% / 89% | 106,689 | 115 | 90.3 – 145.8 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragonrune Greatsword | 0.798 | 0.841 – 0.93 | 0.691 – 2.405 | 39.2 | 72% / 2% | 22,530 | 24.3 | 18.6 – 31.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragonrune Greatsword | 0.56 | 0.588 – 0.649 | 0.485 – 1.619 | 27.5 | 51% / 89% | 111,137 | 119.8 | 94.2 – 155 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragonrune Greatsword | 0.917 | 0.969 – 1.082 | 0.802 – 2.868 | 45.1 | 81% / 33% | 27,781 | 29.9 | 22.6 – 38.9 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragonrune Greatsword | 1.439 | 1.422 – 1.516 | 1.193 – 1.71 | 72 | 51% / 89% | 97,699 | 105.3 | 84.3 – 135.7 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragonrune Greatsword | 1.63 | 1.611 – 1.702 | 1.338 – 1.893 | 44.5 | 54% / 27% | 24,138 | 26 | 20.9 – 34 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragonrune Greatsword | 1.715 | 1.694 – 1.801 | 1.421 – 2.026 | 75.6 | 54% / 23% | 28,796 | 31 | 24.8 – 40.5 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragonrune Greatsword | 0.473 | 0.496 – 0.55 | 0.409 – 1.407 | 22.2 | 44% / 89% | 116,575 | 125.6 | 99.5 – 162.9 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragonrune Greatsword | 1.976 | 1.946 – 2.07 | 1.632 – 2.346 | 98.8 | 64% / 19% | 20,916 | 22.5 | 17.9 – 29.1 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragonrune Greatsword | 2.493 | 2.453 – 2.601 | 2.056 – 2.923 | 88 | 73% / 42% | 44,626 | 48.1 | 38.2 – 62.3 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragonrune Greatsword | 2.545 | 2.5 – 2.674 | 2.107 – 3.03 | 109.1 | 77% / 4% | 43,198 | 46.6 | 36.8 – 60.1 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragonrune Greatsword | 1.18 | 1.294 – 2.281 | 1.053 – 2.944 | 51.3 | 81% / 44% | 47,487 | 51.2 | 39 – 65.8 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragonrune Greatsword | 2.565 | 2.52 – 2.692 | 2.125 – 3.052 | 104 | 77% / 42% | 42,975 | 46.3 | 36.6 – 59.7 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragonrune Greatsword | 2.471 | 2.432 – 2.59 | 2.044 – 2.94 | 101.5 | 75% / 37% | 40,603 | 43.8 | 34.7 – 56.4 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragonrune Greatsword | 1.63 | 1.614 – 1.708 | 1.356 – 1.91 | 61.9 | 51% / 24% | 27,573 | 29.7 | 23.9 – 38.5 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragonrune Greatsword | 1.127 | 1.117 – 1.184 | 0.934 – 1.321 | 42.3 | 38% / 9% | 101,258 | 109.1 | 87.6 – 141.4 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragonrune Greatsword | 1.622 | 1.606 – 1.698 | 1.35 – 1.888 | 56.6 | 5% / 25% | 35,354 | 38.1 | 30.6 – 49.6 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragonrune Greatsword | 1.107 | 1.096 – 1.16 | 0.913 – 1.292 | 27.2 | 34% / 22% | 30,177 | 32.5 | 26.2 – 42.5 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragonrune Greatsword | 0.774 | 0.854 – 2.075 | 0.693 – 2.676 | 29.8 | 79% / 27% | 32,505 | 35 | 26.9 – 44.9 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragonrune Greatsword | 2.068 | 2.041 – 2.162 | 1.714 – 2.419 | 74.7 | 66% / 24% | 28,829 | 31.1 | 24.9 – 40.5 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragonrune Greatsword | 1.073 | 1.063 – 1.124 | 0.885 – 1.251 | 36.6 | 36% / 9% | 111,432 | 120.1 | 96.4 – 155.8 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragonrune Greatsword | 2.265 | 2.237 – 2.366 | 1.878 – 2.652 | 73.1 | 73% / 25% | 32,123 | 34.6 | 27.7 – 45.1 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragonrune Greatsword | 1.026 | 1.018 – 1.077 | 0.848 – 1.202 | 31.4 | 35% / 9% | 113,523 | 122.3 | 98.4 – 158.4 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragonrune Greatsword | 1.806 | 1.788 – 1.89 | 1.504 – 2.113 | 59.5 | 57% / 28% | 47,093 | 50.8 | 40.8 – 65.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragonrune Greatsword | 0.992 | 0.98 – 1.037 | 0.818 – 1.158 | 23.8 | 34% / 9% | 116,877 | 126 | 101.5 – 162.9 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragonrune Greatsword | 0.378 | 0.418 – 1.905 | 0.337 – 2.499 | 5.7 | 77% / 34% | 36,998 | 39.9 | 31.7 – 51.7 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragonrune Greatsword | 0.894 | 0.885 – 0.937 | 0.738 – 1.043 | 27.1 | 3% / 91% | 138,801 | 149.6 | 120.4 – 192.5 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragonrune Greatsword | 0.64 | 0.628 – 0.665 | 0.52 – 0.742 | 5.1 | 23% / 91% | 122,814 | 132.4 | 106.8 – 170.2 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragonrune Greatsword | 2.28 | 2.253 – 2.378 | 1.873 – 2.647 | 52.6 | 67% / 53% | 72,144 | 77.8 | 62.5 – 101.4 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragonrune Greatsword | 2.403 | 2.363 – 2.509 | 1.98 – 2.828 | 90.1 | 72% / 49% | 67,370 | 72.6 | 57.5 – 93.9 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragonrune Greatsword | 0.349 | 0.364 – 0.402 | 0.3 – 0.893 | 11.3 | 28% / 91% | 156,711 | 168.9 | 136.1 – 216.9 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragonrune Greatsword | 0.511 | 0.504 – 0.534 | 0.418 – 0.597 | 13.3 | 17% / 91% | 210,358 | 226.7 | 183.3 – 291.1 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragonrune Greatsword | 0.225 | 0.249 – 1.93 | 0.2 – 2.533 | 3.1 | 76% / 32% | 61,440 | 66.2 | 52.8 – 85.7 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragonrune Greatsword | 0.403 | 0.42 – 0.467 | 0.346 – 1.041 | 13.4 | 34% / 91% | 142,579 | 153.7 | 123.5 – 197.3 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragonrune Greatsword | 1.913 | 2.087 – 2.365 | 1.718 – 3.032 | 64.5 | 82% / 49% | 61,256 | 66 | 51.3 – 85.5 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragonrune Greatsword | 1.475 | 1.461 – 1.55 | 1.224 – 1.733 | 50.3 | 47% / 29% | 39,526 | 42.6 | 34.2 – 55.6 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragonrune Greatsword | 0.751 | 0.741 – 0.783 | 0.614 – 0.872 | 15 | 26% / 91% | 181,389 | 195.5 | 158.1 – 250.9 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragonrune Greatsword | 2.335 | 2.305 – 2.431 | 1.917 – 2.709 | 46.7 | 7% / 55% | 82,956 | 89.4 | 71.8 – 117 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragonrune Greatsword | 1.576 | 1.556 – 1.637 | 1.292 – 1.828 | 31.5 | 51% / 7% | 136,742 | 147.4 | 118.5 – 193.2 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragonrune Greatsword | 1.727 | 1.908 – 2.362 | 1.549 – 3.061 | 56.3 | 82% / 47% | 75,127 | 81 | 63.4 – 104.6 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragonrune Greatsword | 0.406 | 0.421 – 0.465 | 0.35 – 0.81 | 8.1 | 26% / 91% | 105,951 | 114.2 | 92.2 – 146.7 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragonrune Greatsword | 1.715 | 1.695 – 1.789 | 1.41 – 1.99 | 41.2 | 5% / 58% | 105,678 | 113.9 | 91.4 – 149.1 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragonrune Greatsword | 1.42 | 1.403 – 1.484 | 1.171 – 1.65 | 35.5 | 45% / 3% | 64,214 | 69.2 | 55.6 – 90.8 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragonrune Greatsword | 0.497 | 0.548 – 1.948 | 0.444 – 2.546 | 11.9 | 75% / 34% | 54,206 | 58.4 | 45.6 – 75.2 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragonrune Greatsword | 1.891 | 1.869 – 1.97 | 1.555 – 2.194 | 40.5 | 62% / 34% | 63,839 | 68.8 | 55.2 – 90.1 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragonrune Greatsword | 0.624 | 0.719 – 1.1 | 0.572 – 1.484 | 5.2 | 56% / 38% | 74,317 | 80.1 | 64.5 – 104.7 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragonrune Greatsword | 0.366 | 0.378 – 0.417 | 0.315 – 0.606 | 4 | 22% / 92% | 198,006 | 213.4 | 171.9 – 274.4 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragonrune Greatsword | 0.348 | 0.363 – 0.403 | 0.299 – 0.861 | 10.9 | 28% / 91% | 181,301 | 195.4 | 157.6 – 251 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragonrune Greatsword | 0.488 | 0.481 – 0.509 | 0.398 – 0.568 | 10.5 | 17% / 91% | 235,387 | 253.7 | 205 – 325.4 |  | 0 | Windy Plains |
| Black Dragon | 85 | Slash | Dragonrune Greatsword | 2.001 | 1.978 – 2.082 | 1.642 – 2.321 | 40.6 | 6% / 6% | 105,851 | 114.1 | 91.6 – 149.4 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragonrune Greatsword | 1.887 | 1.862 – 1.962 | 1.548 – 2.191 | 37 | 57% / 59% | 124,790 | 134.5 | 108 – 176.4 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragonrune Greatsword | 0.964 | 0.951 – 1.006 | 0.79 – 1.123 | 19.6 | 31% / 37% | 68,949 | 74.3 | 60.1 – 97.4 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragonrune Greatsword | 0.582 | 0.574 – 0.607 | 0.475 – 0.678 | 11.3 | 21% / 92% | 198,702 | 214.2 | 173.1 – 274.3 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragonrune Greatsword | 1.743 | 1.723 – 1.815 | 1.434 – 2.029 | 31.7 | 59% / 37% | 72,469 | 78.1 | 62.8 – 102.4 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragonrune Greatsword | 1.006 | 0.992 – 1.049 | 0.822 – 1.17 | 17.8 | 33% / 35% | 74,532 | 80.3 | 65 – 105.4 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragonrune Greatsword | 1.877 | 1.853 – 1.949 | 1.54 – 2.178 | 32.2 | 58% / 63% | 114,838 | 123.8 | 99.5 – 162.3 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragonrune Greatsword | 0.961 | 0.948 – 1.002 | 0.784 – 1.117 | 14.8 | 32% / 36% | 78,501 | 84.6 | 68.4 – 111.1 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragonrune Greatsword | 1.194 | 1.179 – 1.245 | 0.978 – 1.392 | 22.8 | 4% / 31% | 72,173 | 77.8 | 62.8 – 101.8 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragonrune Greatsword | 2.072 | 2.046 – 2.152 | 1.7 – 2.404 | 31.9 | 65% / 62% | 123,474 | 133.1 | 107 – 174.5 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragonrune Greatsword | 0.528 | 0.52 – 0.55 | 0.43 – 0.613 | 8.1 | 19% / 92% | 220,948 | 238.1 | 192.2 – 305.9 |  | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragonrune Greatsword | 2.196 | 2.171 – 2.29 | 1.806 – 2.547 | 40.7 | 69% / 55% | 103,950 | 112 | 89.9 – 146.7 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragonrune Greatsword | 1.694 | 1.661 – 1.755 | 1.379 – 1.964 | 7.7 | 53% / 69% | 126,819 | 136.7 | 110.3 – 178.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragonrune Greatsword | 0.702 | 0.692 – 0.732 | 0.573 – 0.816 | 12.5 | 26% / 91% | 221,197 | 238.4 | 192.7 – 305.8 |  | 0.58 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragonrune Greatsword | 1.141 | 1.125 – 1.19 | 0.932 – 1.325 | 20.4 | 38% / 32% | 78,054 | 84.1 | 68 – 110.3 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragonrune Greatsword | 0.952 | 0.933 – 0.988 | 0.775 – 1.104 | 7.7 | 37% / 92% | 195,199 | 210.4 | 169.8 – 270.3 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragonrune Greatsword | 1.435 | 1.415 – 1.491 | 1.171 – 1.665 | 24.6 | 49% / 36% | 86,476 | 93.2 | 75.1 – 121.9 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragonrune Greatsword | 2.039 | 2.015 – 2.126 | 1.676 – 2.366 | 41.3 | 63% / 64% | 164,439 | 177.2 | 142.3 – 232 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragonrune Greatsword | 0 | 0 – 1.662 | 0 – 2.176 | — | 69% / 48% |  |  | 74.9 – 124.3 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragonrune Greatsword | 0.452 | 0.499 – 1.376 | 0.403 – 1.811 | 8.2 | 55% / 41% | 83,377 | 89.9 | 72.2 – 116.9 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragonrune Greatsword | 1.801 | 1.766 – 1.868 | 1.47 – 2.088 | 12.9 | 54% / 65% | 115,902 | 124.9 | 101 – 163.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragonrune Greatsword | 0.559 | 0.551 – 0.583 | 0.456 – 0.652 | 10.8 | 2% / 92% | 167,799 | 180.8 | 146.1 – 231.8 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragonrune Greatsword | 0.861 | 0.849 – 0.898 | 0.703 – 1.004 | 17.4 | 28% / 41% | 96,405 | 103.9 | 84.1 – 136.4 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragonrune Greatsword | 1.816 | 1.796 – 1.895 | 1.495 – 2.107 | 38.9 | 55% / 65% | 126,500 | 136.3 | 109.4 – 178.7 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragonrune Greatsword | 2.039 | 2.01 – 2.119 | 1.673 – 2.365 | 39.2 | 63% / 62% | 143,292 | 154.4 | 124 – 202.3 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragonrune Greatsword | 1.625 | 1.602 – 1.687 | 1.329 – 1.882 | 32.1 | 54% / 42% | 86,030 | 92.7 | 74.5 – 121.6 |  | 0.54 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragonrune Greatsword | 0.932 | 0.918 – 0.972 | 0.761 – 1.081 | 19.3 | 3% / 38% | 80,075 | 86.3 | 69.9 – 113.2 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragonrune Greatsword | 1.055 | 1.164 – 2.049 | 0.945 – 2.664 | 25.3 | 74% / 61% | 109,775 | 118.3 | 93.3 – 152.9 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragonrune Greatsword | 0.328 | 0.362 – 1.018 | 0.292 – 1.34 | 7.7 | 44% / 92% | 194,930 | 210.1 | 169 – 268.6 |  | 0.51 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragonrune Greatsword | 0.538 | 0.53 – 0.562 | 0.439 – 0.626 | 10.2 | 2% / 92% | 256,100 | 276 | 223 – 353.9 |  | 6.35 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragonrune Greatsword | 1.57 | 1.547 – 1.637 | 1.283 – 1.823 | 18.5 | 54% / 41% | 78,310 | 84.4 | 68.3 – 110.7 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragonrune Greatsword | 0.518 | 0.572 – 1.835 | 0.463 – 2.386 | 11.7 | 74% / 37% | 74,258 | 80 | 62.7 – 103.3 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragonrune Greatsword | 0.727 | 0.8 – 2.109 | 0.651 – 2.733 | 16 | 77% / 61% | 111,075 | 119.7 | 93.8 – 154.4 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragonrune Greatsword | 0.2 | 0.221 – 0.965 | 0.178 – 1.27 | 4 | 43% / 92% | 158,819 | 171.2 | 137.8 – 218.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragonrune Greatsword | 0.873 | 0.859 – 0.909 | 0.711 – 1.013 | 10.6 | 29% / 39% | 97,151 | 104.7 | 84.6 – 137.1 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragonrune Greatsword | 0.473 | 0.465 – 0.491 | 0.385 – 0.548 | 6.8 | 18% / 92% | 245,595 | 264.7 | 213.6 – 340.2 |  | 1.08 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragonrune Greatsword | 1.987 | 1.955 – 2.063 | 1.621 – 2.299 | 27.7 | 62% / 63% | 113,165 | 122 | 98.2 – 159.5 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragonrune Greatsword | 0.465 | 0.457 – 0.484 | 0.378 – 0.539 | 5.4 | 17% / 92% | 214,631 | 231.3 | 186.6 – 297.4 |  | 1.25 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragonrune Greatsword | 0.435 | 0.425 – 0.45 | 0.353 – 0.503 | 0.7 | 17% / 93% | 130,860 | 141 | 113.7 – 181.5 |  | 0 | Kraken's Domain (dungeon) |

### Mốc 99

320 dòng (quái × stance cho Attack XP).

| Quái | Lv | Stance | Đồ | Attack XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Trúng / bị trúng | Máu mất/giờ | Whale/giờ | Whale/giờ P10–P90 | Ammo·rune/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Stab | Black Dragon Spear | 1.099 | 1.056 – 1.282 | 0.815 – 6.953 | 494.8 | 94% / 1% | 9 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Stab | Black Dragon Spear | 1.102 | 1.058 – 1.285 | 0.817 – 7.626 | 495.9 | 94% / 2% | 5 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Stab | Black Dragon Spear | 1.084 | 1.042 – 1.261 | 0.807 – 6.281 | 487.9 | 93% / 2% | 24 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Stab | Black Dragon Spear | 2.086 | 2.003 – 2.412 | 1.566 – 7.231 | 469.4 | 93% / 2% | 34 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Stab | Black Dragon Spear | 2.106 | 2.024 – 2.439 | 1.578 – 7.917 | 473.8 | 93% / 2% | 13 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Stab | Black Dragon Spear | 2.555 | 2.447 – 2.938 | 1.929 – 7.295 | 459.9 | 92% / 3% | 42 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Stab | Black Dragon Spear | 2.931 | 2.804 – 3.344 | 2.223 – 6.69 | 439.7 | 91% / 3% | 118 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Stab | Black Dragon Spear | 2.555 | 2.464 – 2.947 | 1.929 – 7.092 | 460 | 9% / 4% | 134 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Stab | Black Dragon Spear | 3.427 | 3.278 – 3.911 | 2.598 – 7.383 | 440.6 | 91% / 4% | 83 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Stab | Black Dragon Spear | 3.03 | 2.903 – 3.478 | 2.292 – 7.993 | 454.4 | 92% / 6% | 144 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Stab | Black Dragon Spear | 5.8 | 5.637 – 6.383 | 4.652 – 8.323 | 326.2 | 89% / 6% | 236 | 0.1 | 0.1 – 0.2 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Black Dragon Spear | 3.813 | 3.657 – 4.33 | 2.902 – 7.579 | 429 | 92% / 4% | 171 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Stab | Black Dragon Spear | 3.285 | 3.163 – 3.736 | 2.511 – 6.566 | 422.3 | 88% / 6% | 437 | 0.3 | 0.2 – 0.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Stab | Black Dragon Spear | 4.989 | 4.829 – 5.562 | 3.97 – 7.412 | 345.4 | 85% / 8% | 973 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Black Dragon Spear | 4.506 | 4.343 – 5.096 | 3.483 – 8.42 | 405.5 | 9% / 11% | 970 | 0.6 | 0.5 – 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Stab | Black Dragon Spear | 5.66 | 5.496 – 6.341 | 4.404 – 8.953 | 363.9 | 89% / 1% | 1,478 | 0.9 | 0.7 – 1.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Stab | Black Dragon Spear | 5.722 | 5.537 – 6.369 | 4.508 – 8.57 | 343.3 | 9% / 7% | 615 | 0.4 | 0.3 – 0.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Stab | Black Dragon Spear | 4.257 | 4.147 – 4.815 | 3.301 – 7.637 | 383.1 | 86% / 8% | 1,284 | 0.8 | 0.6 – 1.1 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Black Dragon Spear | 6.343 | 6.215 – 6.777 | 5.277 – 7.837 | 190.3 | 78% / 13% | 2,941 | 1.9 | 1.5 – 2.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Stab | Black Dragon Spear | 6.68 | 6.511 – 7.375 | 5.396 – 9.315 | 316.4 | 85% / 13% | 2,868 | 1.8 | 1.4 – 2.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Stab | Black Dragon Spear | 5.598 | 5.463 – 6.135 | 4.528 – 7.55 | 279.9 | 79% / 13% | 2,926 | 1.9 | 1.5 – 2.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Stab | Black Dragon Spear | 4.847 | 4.73 – 5.362 | 3.92 – 7.188 | 311.6 | 79% / 13% | 3,454 | 2.2 | 1.7 – 3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Stab | Black Dragon Spear | 5.003 | 4.873 – 5.662 | 3.892 – 8.408 | 375.3 | 85% / 15% | 2,272 | 1.5 | 1.1 – 2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Black Dragon Spear | 7.395 | 7.24 – 8.074 | 5.964 – 9.945 | 289.4 | 87% / 18% | 5,546 | 3.6 | 2.8 – 4.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Black Dragon Spear | 7.196 | 7.034 – 7.862 | 5.838 – 10.132 | 269.9 | 86% / 18% | 4,095 | 2.6 | 2 – 3.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Stab | Black Dragon Spear | 4.688 | 4.587 – 5.183 | 3.8 – 6.9 | 301.4 | 76% / 16% | 4,833 | 3.1 | 2.4 – 4.2 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Stab | Black Dragon Spear | 6.895 | 6.752 – 7.457 | 5.635 – 9.021 | 248.2 | 82% / 12% | 2,956 | 1.9 | 1.5 – 2.5 |  | 0 | Murkwoods |
| Treant | 36 | Stab | Black Dragon Spear | 5.335 | 6.05 – 7.026 | 4.795 – 9.23 | 192 | 89% / 19% | 2,798 | 1.8 | 1.3 – 2.3 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Stab | Black Dragon Spear | 6.772 | 6.662 – 7.308 | 5.575 – 8.847 | 225.7 | 78% / 14% | 6,836 | 4.4 | 3.5 – 5.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Stab | Black Dragon Spear | 6.235 | 6.118 – 6.754 | 5.103 – 8.43 | 244 | 76% / 13% | 4,298 | 2.8 | 2.1 – 3.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Stab | Black Dragon Spear | 7.218 | 7.102 – 7.77 | 5.961 – 9.334 | 216.6 | 82% / 13% | 4,854 | 3.1 | 2.5 – 4.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Stab | Black Dragon Spear | 1.896 | 2.007 – 2.322 | 1.653 – 6.855 | 56.9 | 71% / 19% | 9,058 | 5.8 | 4.3 – 7.5 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Stab | Black Dragon Spear | 8.109 | 7.962 – 8.727 | 6.671 – 10.265 | 228.1 | 83% / 21% | 8,497 | 5.5 | 4.3 – 7.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Black Dragon Spear | 7.514 | 7.381 – 8.078 | 6.188 – 9.419 | 225.4 | 83% / 15% | 6,870 | 4.4 | 3.5 – 5.8 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Stab | Black Dragon Spear | 5.829 | 5.726 – 6.258 | 4.85 – 7.43 | 194.3 | 7% / 2% | 7,628 | 4.9 | 3.9 – 6.4 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Stab | Black Dragon Spear | 7.398 | 7.231 – 8.038 | 6.031 – 9.849 | 256.1 | 83% / 21% | 5,616 | 3.6 | 2.8 – 4.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Stab | Black Dragon Spear | 7.129 | 7.021 – 7.653 | 5.919 – 9.103 | 200.5 | 78% / 15% | 4,779 | 3.1 | 2.4 – 4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Stab | Black Dragon Spear | 7.72 | 7.593 – 8.314 | 6.347 – 10.035 | 231.6 | 82% / 22% | 6,786 | 4.4 | 3.4 – 5.7 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Black Dragon Spear | 5.425 | 5.346 – 5.787 | 4.52 – 6.811 | 147.9 | 61% / 24% | 19,191 | 12.3 | 9.7 – 16 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Stab | Black Dragon Spear | 8.705 | 8.547 – 9.101 | 7.174 – 10.221 | 95.5 | 78% / 3% | 13,390 | 8.6 | 6.8 – 11.1 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Black Dragon Spear | 9.229 | 9.072 – 9.779 | 7.71 – 11.202 | 156.7 | 83% / 29% | 13,311 | 8.6 | 6.7 – 11.2 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Black Dragon Spear | 7.291 | 7.127 – 7.859 | 5.998 – 9.389 | 234.4 | 84% / 15% | 6,712 | 4.3 | 3.4 – 5.7 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Black Dragon Spear | 8.504 | 8.362 – 9.124 | 7.032 – 10.643 | 212.6 | 85% / 25% | 11,933 | 7.7 | 6 – 10 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Stab | Black Dragon Spear | 2.465 | 2.576 – 3.233 | 2.14 – 8.379 | 88.8 | 82% / 23% | 13,456 | 8.7 | 6 – 11 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Stab | Black Dragon Spear | 5.771 | 5.679 – 6.125 | 4.809 – 7.032 | 148.4 | 62% / 24% | 11,053 | 7.1 | 5.6 – 9.2 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Stab | Black Dragon Spear | 4.561 | 5.075 – 6.68 | 4.108 – 8.858 | 114 | 81% / 15% | 5,014 | 3.2 | 2.4 – 4.1 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Black Dragon Spear | 8.54 | 8.371 – 9.146 | 7.086 – 10.623 | 202.3 | 84% / 24% | 7,418 | 4.8 | 3.8 – 6.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Stab | Black Dragon Spear | 7.049 | 6.938 – 7.485 | 5.878 – 8.617 | 167 | 71% / 16% | 7,968 | 5.1 | 4 – 6.7 |  | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Black Dragon Spear | 2.442 | 2.558 – 3.056 | 2.115 – 8.193 | 78.5 | 83% / 16% | 11,905 | 7.7 | 5.5 – 9.8 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Stab | Black Dragon Spear | 8.208 | 8.067 – 8.735 | 6.85 – 10.13 | 175.9 | 77% / 31% | 16,155 | 10.4 | 8.2 – 13.6 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Stab | Black Dragon Spear | 2.357 | 2.494 – 2.842 | 2.054 – 8.014 | 57.3 | 74% / 18% | 9,944 | 6.4 | 4.7 – 8.2 |  | 0 | Misty Thicket |
| Wolf | 50 | Stab | Black Dragon Spear | 7.773 | 7.613 – 8.32 | 6.467 – 9.652 | 194.3 | 82% / 17% | 8,096 | 5.2 | 4.1 – 6.8 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Stab | Black Dragon Spear | 2.28 | 2.409 – 2.766 | 1.984 – 7.696 | 62.2 | 72% / 19% | 16,647 | 10.7 | 7.9 – 13.8 |  | 0 | Crescent Lake |
| Wyvern | 51 | Stab | Black Dragon Spear | 7.044 | 6.939 – 7.39 | 5.812 – 8.384 | 97.5 | 64% / 21% | 12,740 | 8.2 | 6.5 – 10.6 |  | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Black Dragon Spear | 8.742 | 8.593 – 9.3 | 7.3 – 10.809 | 174.8 | 82% / 27% | 15,496 | 10 | 7.8 – 13 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Stab | Black Dragon Spear | 6.419 | 6.319 – 6.92 | 5.322 – 8.573 | 206.3 | 68% / 28% | 20,314 | 13.1 | 10.3 – 17.1 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Stab | Black Dragon Spear | 7.314 | 7.189 – 7.769 | 6.085 – 8.878 | 143.1 | 71% / 2% | 11,850 | 7.6 | 6 – 9.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Stab | Black Dragon Spear | 2.121 | 2.11 – 2.254 | 1.773 – 2.574 | 47.7 | 19% / 18% | 15,573 | 10 | 8 – 13.1 |  | 0 | Sea Cliffside |
| Culfish | 54 | Stab | Black Dragon Spear | 1.767 | 1.873 – 2.122 | 1.544 – 5.992 | 45.4 | 58% / 28% | 27,766 | 17.9 | 13.4 – 23.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Black Dragon Spear | 3.647 | 3.599 – 3.933 | 3.04 – 5.006 | 164.1 | 46% / 33% | 33,173 | 21.3 | 16.7 – 27.7 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Stab | Black Dragon Spear | 2.929 | 3.258 – 6.013 | 2.631 – 7.846 | 54.9 | 73% / 28% | 17,042 | 11 | 8.2 – 14 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Black Dragon Spear | 8.19 | 8.025 – 8.678 | 6.811 – 9.883 | 156.8 | 8% / 19% | 14,346 | 9.2 | 7.2 – 12 |  | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Black Dragon Spear | 9.362 | 9.189 – 9.822 | 7.73 – 11.105 | 113.9 | 78% / 39% | 29,786 | 19.1 | 15.1 – 24.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Stab | Black Dragon Spear | 5.245 | 5.17 – 5.52 | 4.337 – 6.277 | 92.6 | 53% / 31% | 20,225 | 13 | 10.3 – 16.8 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Black Dragon Spear | 8.339 | 8.199 – 8.859 | 6.967 – 10.148 | 156.4 | 76% / 3% | 23,623 | 15.2 | 11.9 – 19.7 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Stab | Black Dragon Spear | 1.847 | 1.96 – 2.224 | 1.612 – 6.984 | 42.6 | 63% / 2% | 17,546 | 11.3 | 8.4 – 14.6 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Black Dragon Spear | 8.886 | 8.732 – 9.394 | 7.386 – 10.71 | 140.3 | 79% / 37% | 27,233 | 17.5 | 13.9 – 22.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Stab | Black Dragon Spear | 3.345 | 3.693 – 6.461 | 2.998 – 8.424 | 57.9 | 71% / 23% | 23,898 | 15.4 | 11.6 – 19.7 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Stab | Black Dragon Spear | 5.646 | 5.587 – 5.905 | 4.693 – 6.591 | 63.5 | 54% / 31% | 32,938 | 21.2 | 17 – 27.5 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Stab | Black Dragon Spear | 6.139 | 6.046 – 6.443 | 5.057 – 7.289 | 90.6 | 56% / 27% | 18,356 | 11.8 | 9.3 – 15.3 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Stab | Black Dragon Spear | 5.288 | 5.832 – 8.183 | 4.759 – 10.722 | 86.5 | 85% / 39% | 25,012 | 16.1 | 12.1 – 20.6 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Black Dragon Spear | 4.898 | 5.409 – 7.341 | 4.403 – 9.627 | 88.2 | 84% / 22% | 18,981 | 12.2 | 9.2 – 15.6 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Stab | Black Dragon Spear | 3.605 | 3.991 – 5.421 | 3.243 – 6.996 | 51.5 | 63% / 39% | 46,443 | 29.9 | 23.3 – 38.6 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Stab | Black Dragon Spear | 2.382 | 2.515 – 2.79 | 2.065 – 6.971 | 35.1 | 58% / 23% | 25,980 | 16.7 | 12.9 – 21.8 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Black Dragon Spear | 1.827 | 1.906 – 2.114 | 1.583 – 5.104 | 27 | 45% / 36% | 44,719 | 28.8 | 22.7 – 37.5 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Stab | Black Dragon Spear | 3.11 | 3.283 – 3.613 | 2.693 – 9.469 | 45.9 | 74% / 37% | 31,062 | 20 | 15.1 – 26 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Black Dragon Spear | 4.576 | 4.513 – 4.803 | 3.793 – 5.393 | 68.6 | 44% / 36% | 39,957 | 25.7 | 20.6 – 33.4 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Stab | Black Dragon Spear | 5.984 | 5.901 – 6.232 | 4.899 – 6.938 | 49 | 56% / 34% | 29,788 | 19.1 | 15.4 – 25 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Stab | Black Dragon Spear | 6.402 | 6.303 – 6.671 | 5.282 – 7.488 | 84.7 | 56% / 29% | 35,351 | 22.7 | 18.1 – 29.5 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Stab | Black Dragon Spear | 1.836 | 1.922 – 2.129 | 1.589 – 5.227 | 25.8 | 47% / 37% | 47,837 | 30.8 | 24.3 – 40.1 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Black Dragon Spear | 7.975 | 7.87 – 8.439 | 6.623 – 9.629 | 119.6 | 76% / 24% | 24,990 | 16.1 | 12.7 – 20.8 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Black Dragon Spear | 8.836 | 8.68 – 9.234 | 7.274 – 10.371 | 93.6 | 74% / 5% | 52,008 | 33.4 | 26.5 – 43.1 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Stab | Black Dragon Spear | 7.922 | 7.797 – 8.307 | 6.554 – 9.42 | 101.9 | 67% / 46% | 48,757 | 31.4 | 24.8 – 40.4 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Stab | Black Dragon Spear | 3.833 | 4.245 – 8.202 | 3.435 – 10.599 | 50 | 81% / 52% | 55,500 | 35.7 | 27 – 45.7 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Stab | Black Dragon Spear | 8.103 | 7.95 – 8.477 | 6.691 – 9.521 | 98.5 | 67% / 47% | 48,415 | 31.1 | 24.7 – 40.1 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Black Dragon Spear | 8.88 | 8.707 – 9.312 | 7.349 – 10.528 | 109.5 | 76% / 44% | 47,334 | 30.4 | 24 – 39.3 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Black Dragon Spear | 7.645 | 7.518 – 7.975 | 6.306 – 8.96 | 87.1 | 69% / 29% | 32,829 | 21.1 | 16.8 – 27.4 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Stab | Black Dragon Spear | 4.141 | 4.102 – 4.351 | 3.43 – 4.86 | 46.6 | 4% / 42% | 46,923 | 30.2 | 24.2 – 39.5 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Black Dragon Spear | 7.671 | 7.553 – 7.993 | 6.344 – 8.944 | 80.3 | 69% / 3% | 42,177 | 27.1 | 21.6 – 35.4 |  | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Black Dragon Spear | 6.542 | 6.459 – 6.817 | 5.37 – 7.593 | 48.3 | 58% / 27% | 36,140 | 23.2 | 18.7 – 30.4 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Stab | Black Dragon Spear | 2.05 | 2.254 – 6.144 | 1.837 – 7.942 | 23.7 | 65% / 35% | 41,538 | 26.7 | 20.6 – 34.3 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Stab | Black Dragon Spear | 5.369 | 5.316 – 5.632 | 4.471 – 6.316 | 58.2 | 48% / 28% | 33,722 | 21.7 | 17.4 – 28.2 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Stab | Black Dragon Spear | 4.002 | 3.959 – 4.181 | 3.291 – 4.654 | 40.9 | 38% / 44% | 53,775 | 34.6 | 27.8 – 45.3 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Stab | Black Dragon Spear | 5.609 | 5.555 – 5.881 | 4.663 – 6.551 | 54.3 | 5% / 32% | 41,632 | 26.8 | 21.5 – 34.9 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Stab | Black Dragon Spear | 3.854 | 3.819 – 4.038 | 3.177 – 4.49 | 35.4 | 37% / 45% | 56,362 | 36.2 | 29.1 – 47.6 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Stab | Black Dragon Spear | 4.159 | 4.12 – 4.371 | 3.444 – 4.877 | 41.1 | 36% / 33% | 55,185 | 35.5 | 28.5 – 46.5 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Stab | Black Dragon Spear | 3.716 | 3.676 – 3.866 | 3.046 – 4.319 | 26.8 | 36% / 46% | 59,556 | 38.3 | 30.8 – 50 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Stab | Black Dragon Spear | 0.84 | 0.929 – 5.227 | 0.746 – 6.878 | 3.8 | 59% / 43% | 47,074 | 30.3 | 24.3 – 39.3 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Black Dragon Spear | 2.755 | 2.729 – 2.89 | 2.275 – 3.218 | 25 | 26% / 54% | 82,328 | 52.9 | 42.6 – 69.2 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Stab | Black Dragon Spear | 2.378 | 2.334 – 2.474 | 1.934 – 2.759 | 5.7 | 25% / 6% | 80,254 | 51.6 | 41.6 – 67.5 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Black Dragon Spear | 8.264 | 8.144 – 8.594 | 6.782 – 9.564 | 57.2 | 68% / 59% | 80,056 | 51.5 | 41.4 – 66.9 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Stab | Black Dragon Spear | 7.963 | 7.831 – 8.319 | 6.562 – 9.398 | 89.6 | 68% / 55% | 74,374 | 47.8 | 37.9 – 61.9 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Black Dragon Spear | 1.119 | 1.164 – 1.289 | 0.963 – 2.778 | 10.8 | 25% / 56% | 96,016 | 61.7 | 49.8 – 80.6 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Stab | Black Dragon Spear | 1.895 | 1.871 – 1.983 | 1.556 – 2.22 | 14.8 | 18% / 55% | 127,243 | 81.8 | 66.2 – 107.4 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Stab | Black Dragon Spear | 0.439 | 0.485 – 5.212 | 0.39 – 6.855 | 1.8 | 58% / 41% | 78,152 | 50.2 | 40.4 – 65.2 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Stab | Black Dragon Spear | 1.302 | 1.355 – 1.499 | 1.12 – 3.26 | 13 | 29% / 53% | 83,103 | 53.4 | 43 – 69.8 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Stab | Black Dragon Spear | 6.22 | 6.76 – 7.718 | 5.576 – 9.961 | 62.9 | 76% / 54% | 67,342 | 43.3 | 33.7 – 56.1 |  | 0 | Dreary Barrens |
| Vampire | 79 | Stab | Black Dragon Spear | 5.446 | 5.393 – 5.704 | 4.53 – 6.367 | 55.7 | 49% / 36% | 48,785 | 31.4 | 25.2 – 40.8 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Black Dragon Spear | 2.309 | 2.278 – 2.405 | 1.884 – 2.683 | 13.8 | 23% / 59% | 116,122 | 74.7 | 60.4 – 98 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Stab | Black Dragon Spear | 6.615 | 6.541 – 6.883 | 5.438 – 7.673 | 39.7 | 56% / 6% | 89,610 | 57.6 | 46.2 – 75.5 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Stab | Black Dragon Spear | 3.416 | 3.37 – 3.562 | 2.795 – 3.976 | 20.5 | 31% / 74% | 143,766 | 92.4 | 74.7 – 121.1 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Stab | Black Dragon Spear | 5.835 | 6.398 – 8.107 | 5.218 – 10.495 | 57.1 | 79% / 53% | 83,671 | 53.8 | 42 – 69.5 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Stab | Black Dragon Spear | 1.29 | 1.336 – 1.473 | 1.111 – 2.497 | 7.7 | 22% / 6% | 69,132 | 44.4 | 35.9 – 58.1 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Stab | Black Dragon Spear | 6.302 | 6.225 – 6.573 | 5.172 – 7.319 | 45.4 | 52% / 64% | 114,842 | 73.8 | 59.3 – 96.6 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Stab | Black Dragon Spear | 5.204 | 5.148 – 5.438 | 4.284 – 6.052 | 39 | 47% / 38% | 79,431 | 51.1 | 41 – 66.9 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Stab | Black Dragon Spear | 1.106 | 1.221 – 5.132 | 0.985 – 6.686 | 8 | 56% / 43% | 69,150 | 44.5 | 34.9 – 57.4 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Stab | Black Dragon Spear | 3.534 | 3.49 – 3.684 | 2.893 – 4.118 | 22.7 | 32% / 44% | 82,646 | 53.1 | 42.9 – 69.6 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Black Dragon Spear | 2.653 | 3.037 – 5.035 | 2.438 – 6.757 | 6.6 | 72% / 47% | 90,927 | 58.5 | 47.1 – 76.3 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Stab | Black Dragon Spear | 1.154 | 1.191 – 1.307 | 0.993 – 1.865 | 3.8 | 19% / 67% | 142,760 | 91.8 | 73.9 – 120 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Stab | Black Dragon Spear | 1.35 | 1.405 – 1.555 | 1.161 – 3.229 | 12.7 | 3% / 55% | 108,558 | 69.8 | 56.2 – 91.1 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Stab | Black Dragon Spear | 1.512 | 1.489 – 1.576 | 1.232 – 1.754 | 9.7 | 15% / 61% | 156,054 | 100.3 | 81 – 131.3 |  | 0 | Windy Plains |
| Black Dragon | 85 | Stab | Black Dragon Spear | 7.215 | 7.122 – 7.513 | 5.921 – 8.375 | 43.9 | 62% / 66% | 113,933 | 73.2 | 58.8 – 95.9 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Stab | Black Dragon Spear | 4.357 | 4.295 – 4.525 | 3.555 – 5.053 | 25.6 | 36% / 63% | 133,960 | 86.1 | 69.3 – 112.6 |  | 0 | Windy Plains |
| Blood Imp | 86 | Stab | Black Dragon Spear | 3.561 | 3.514 – 3.712 | 2.914 – 4.147 | 21.7 | 33% / 46% | 85,443 | 54.9 | 44.4 – 72 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Stab | Black Dragon Spear | 2.184 | 2.15 – 2.276 | 1.782 – 2.534 | 12.7 | 22% / 62% | 132,590 | 85.2 | 68.9 – 111.8 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Stab | Black Dragon Spear | 3.177 | 3.126 – 3.309 | 2.596 – 3.686 | 17.3 | 29% / 47% | 93,485 | 60.1 | 48.6 – 78.9 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Black Dragon Spear | 5.97 | 5.891 – 6.199 | 4.884 – 6.922 | 31.6 | 56% / 43% | 90,031 | 57.9 | 46.5 – 75.9 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Stab | Black Dragon Spear | 6.782 | 6.696 – 7.043 | 5.563 – 7.882 | 34.9 | 6% / 68% | 122,804 | 79 | 63.4 – 103.7 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Black Dragon Spear | 5.792 | 5.708 – 6.014 | 4.725 – 6.704 | 26.7 | 56% / 44% | 95,028 | 61.1 | 49.2 – 79.9 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Stab | Black Dragon Spear | 6.565 | 6.47 – 6.825 | 5.383 – 7.605 | 37.6 | 62% / 39% | 87,099 | 56 | 45 – 73.4 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Stab | Black Dragon Spear | 5.47 | 5.362 – 5.679 | 4.464 – 6.339 | 25.2 | 47% / 66% | 130,746 | 84.1 | 67.7 – 109.9 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Stab | Black Dragon Spear | 1.96 | 1.932 – 2.043 | 1.596 – 2.274 | 9.1 | 21% / 64% | 152,826 | 98.2 | 79.3 – 128.5 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Stab | Black Dragon Spear | 7.282 | 7.181 – 7.565 | 5.974 – 8.44 | 40.5 | 64% / 6% | 112,559 | 72.4 | 58.1 – 94.8 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Stab | Black Dragon Spear | 6.25 | 6.127 – 6.469 | 5.089 – 7.244 | 8.5 | 55% / 73% | 133,041 | 85.5 | 69.1 – 111.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Stab | Black Dragon Spear | 2.163 | 2.131 – 2.255 | 1.764 – 2.514 | 11.6 | 23% / 61% | 147,187 | 94.6 | 76.5 – 124 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Black Dragon Spear | 6.356 | 6.258 – 6.597 | 5.189 – 7.363 | 34 | 61% / 4% | 94,315 | 60.6 | 48.7 – 79.6 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Stab | Black Dragon Spear | 3.532 | 3.463 – 3.662 | 2.876 – 4.094 | 8.6 | 39% / 7% | 146,146 | 94 | 75.9 – 122.8 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Stab | Black Dragon Spear | 3.15 | 3.099 – 3.281 | 2.574 – 3.654 | 16.2 | 3% / 41% | 100,335 | 64.5 | 52.2 – 84.7 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Stab | Black Dragon Spear | 5.162 | 5.095 – 5.359 | 4.233 – 5.988 | 31.4 | 44% / 68% | 174,001 | 111.9 | 89.9 – 146.6 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Stab | Black Dragon Spear | 0 | 0 – 3.621 | 0 – 4.749 | — | 42% / 58% |  |  | 53.9 – 89.5 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Stab | Black Dragon Spear | 0.675 | 0.747 – 2.35 | 0.6 – 3.11 | 3.7 | 26% / 52% | 105,643 | 67.9 | 54.7 – 88.6 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Stab | Black Dragon Spear | 6.545 | 6.42 – 6.811 | 5.342 – 7.591 | 14 | 56% / 7% | 123,046 | 79.1 | 64 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Stab | Black Dragon Spear | 1.73 | 1.703 – 1.804 | 1.409 – 2.011 | 10 | 18% / 66% | 120,035 | 77.2 | 62.3 – 101 |  | 0 | Storm Valley |
| Storm Fang | 92 | Stab | Black Dragon Spear | 3.2 | 3.155 – 3.337 | 2.615 – 3.716 | 19.5 | 3% / 51% | 118,805 | 76.4 | 61.8 – 100.2 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Stab | Black Dragon Spear | 6.679 | 6.59 – 6.953 | 5.473 – 7.738 | 42.9 | 57% / 7% | 134,134 | 86.2 | 69.2 – 112.9 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Stab | Black Dragon Spear | 6.518 | 6.41 – 6.776 | 5.325 – 7.545 | 37.6 | 56% / 66% | 151,662 | 97.5 | 78.3 – 127.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Stab | Black Dragon Spear | 2.782 | 2.741 – 2.901 | 2.273 – 3.231 | 16.5 | 26% / 53% | 109,782 | 70.6 | 57.1 – 92.7 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Black Dragon Spear | 5.63 | 5.555 – 5.847 | 4.612 – 6.524 | 34.9 | 53% / 47% | 96,562 | 62.1 | 49.9 – 81.5 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Stab | Black Dragon Spear | 3.549 | 3.899 – 7.253 | 3.179 – 9.397 | 25.6 | 75% / 67% | 118,263 | 76 | 59.6 – 98.2 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Stab | Black Dragon Spear | 0.901 | 0.995 – 3.168 | 0.802 – 4.171 | 6.3 | 38% / 63% | 133,090 | 85.6 | 69 – 111.3 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Stab | Black Dragon Spear | 1.648 | 1.624 – 1.719 | 1.342 – 1.918 | 9.3 | 17% / 67% | 185,790 | 119.4 | 96.5 – 156.2 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Stab | Black Dragon Spear | 2.679 | 2.63 – 2.782 | 2.182 – 3.104 | 9.4 | 25% / 52% | 99,509 | 64 | 51.7 – 83.7 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Stab | Black Dragon Spear | 1.188 | 1.312 – 4.841 | 1.058 – 6.299 | 8 | 54% / 48% | 94,744 | 60.9 | 48.2 – 78.8 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Stab | Black Dragon Spear | 2.032 | 2.242 – 6.697 | 1.817 – 8.762 | 13.4 | 69% / 65% | 117,674 | 75.7 | 59.2 – 97.6 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Stab | Black Dragon Spear | 0.503 | 0.556 – 2.994 | 0.446 – 3.947 | 3.1 | 37% / 64% | 109,778 | 70.6 | 56.8 – 91.9 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Black Dragon Spear | 5.402 | 5.301 – 5.614 | 4.412 – 6.266 | 19.7 | 52% / 49% | 117,911 | 75.8 | 61.3 – 99.4 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Stab | Black Dragon Spear | 1.746 | 1.722 – 1.821 | 1.421 – 2.026 | 7.5 | 19% / 67% | 176,771 | 113.7 | 91.7 – 148.6 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Stab | Black Dragon Spear | 6.273 | 6.17 – 6.514 | 5.118 – 7.263 | 26.3 | 55% / 67% | 119,412 | 76.8 | 61.8 – 100.4 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Stab | Black Dragon Spear | 1.75 | 1.715 – 1.818 | 1.423 – 2.03 | 6.1 | 18% / 67% | 155,617 | 100 | 80.7 – 130.8 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Stab | Black Dragon Spear | 1.33 | 1.3 – 1.375 | 1.079 – 1.54 | 0.6 | 14% / 73% | 102,395 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Slash | Dragonrune Greatsword | 0.317 | 0.305 – 0.368 | 0.238 – 2.195 | 476 | 94% / 1% | 10 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Scout | 1 | Slash | Dragonrune Greatsword | 0.313 | 0.3 – 0.361 | 0.235 – 2.443 | 468.9 | 94% / 2% | 6 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Mind Golbin | 2 | Slash | Dragonrune Greatsword | 0.312 | 0.3 – 0.361 | 0.234 – 1.991 | 468.4 | 93% / 2% | 25 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Slash | Dragonrune Greatsword | 0.595 | 0.568 – 0.679 | 0.451 – 2.291 | 446 | 93% / 2% | 36 | 0 | 0 – 0 |  | 0 | Golbin Forest |
| Evil Plant | 5 | Slash | Dragonrune Greatsword | 0.602 | 0.575 – 0.688 | 0.455 – 2.507 | 451.3 | 94% / 2% | 14 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Dragonrune Greatsword | 0.739 | 0.706 – 0.843 | 0.56 – 2.303 | 443.2 | 93% / 3% | 44 | 0 | 0 – 0 |  | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Slash | Dragonrune Greatsword | 0.825 | 0.791 – 0.929 | 0.635 – 2.146 | 412.4 | 92% / 3% | 124 | 0.1 | 0.1 – 0.1 |  | 0 | Corrupted Farmlands |
| Green Slime | 12 | Slash | Dragonrune Greatsword | 0.728 | 0.697 – 0.829 | 0.552 – 2.284 | 436.6 | 92% / 4% | 140 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Dragonrune Greatsword | 0.975 | 0.937 – 1.101 | 0.745 – 2.379 | 417.9 | 93% / 4% | 87 | 0.1 | 0 – 0.1 |  | 0 | Golbin Forest |
| Red Slime | 14 | Slash | Dragonrune Greatsword | 0.868 | 0.832 – 0.989 | 0.659 – 2.528 | 434.2 | 92% / 6% | 149 | 0.1 | 0.1 – 0.1 |  | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Dragonrune Greatsword | 1.789 | 1.729 – 1.969 | 1.407 – 2.538 | 335.5 | 92% / 6% | 232 | 0.1 | 0.1 – 0.2 |  | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Slash | Dragonrune Greatsword | 1.093 | 1.049 – 1.232 | 0.842 – 2.363 | 409.8 | 91% / 4% | 177 | 0.1 | 0.1 – 0.2 |  | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Slash | Dragonrune Greatsword | 0.929 | 0.898 – 1.051 | 0.722 – 2.1 | 398.1 | 88% / 6% | 456 | 0.3 | 0.2 – 0.4 |  | 0 | Slime Forest |
| Jack O Lantern | 21 | Slash | Dragonrune Greatsword | 1.456 | 1.41 – 1.619 | 1.168 – 2.286 | 335.9 | 87% / 8% | 987 | 0.6 | 0.5 – 0.9 |  | 0 | Corrupted Farmlands |
| Black Slime | 22 | Slash | Dragonrune Greatsword | 1.313 | 1.268 – 1.48 | 1.019 – 2.618 | 393.8 | 9% / 11% | 990 | 0.6 | 0.5 – 0.9 |  | 0 | Slime Forest |
| Bee | 23 | Slash | Dragonrune Greatsword | 1.682 | 1.634 – 1.882 | 1.308 – 2.76 | 360.5 | 9% / 1% | 1,486 | 1 | 0.7 – 1.3 |  | 0 | Stinging Nest |
| Undead Farmer | 23 | Slash | Dragonrune Greatsword | 1.699 | 1.644 – 1.889 | 1.341 – 2.623 | 339.9 | 90% / 7% | 618 | 0.4 | 0.3 – 0.6 |  | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Slash | Dragonrune Greatsword | 1.224 | 1.19 – 1.379 | 0.958 – 2.402 | 367.2 | 87% / 8% | 1,318 | 0.8 | 0.6 – 1.2 |  | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Slash | Dragonrune Greatsword | 1.911 | 1.874 – 2.053 | 1.59 – 2.452 | 191.1 | 81% / 13% | 2,938 | 1.9 | 1.5 – 2.5 |  | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Dragonrune Greatsword | 2.005 | 1.954 – 2.202 | 1.619 – 2.913 | 316.5 | 89% / 13% | 2,867 | 1.8 | 1.4 – 2.5 |  | 0 | Stinging Nest |
| Bog Bloomer | 28 | Slash | Dragonrune Greatsword | 1.642 | 1.604 – 1.803 | 1.331 – 2.345 | 273.7 | 8% / 13% | 2,951 | 1.9 | 1.5 – 2.5 |  | 0 | Toxic Bog |
| Rainbow Slime | 28 | Slash | Dragonrune Greatsword | 1.446 | 1.412 – 1.618 | 1.17 – 2.191 | 309.8 | 8% / 13% | 3,463 | 2.2 | 1.7 – 3 |  | 0 | Slime Forest |
| Bug Swarm | 32 | Slash | Dragonrune Greatsword | 1.486 | 1.445 – 1.668 | 1.151 – 2.649 | 371.6 | 88% / 15% | 2,286 | 1.5 | 1.1 – 2 |  | 0 | Green Mangroves |
| Giant Hornet | 33 | Slash | Dragonrune Greatsword | 2.169 | 2.119 – 2.383 | 1.753 – 3.039 | 282.9 | 87% / 18% | 5,598 | 3.6 | 2.8 – 4.8 |  | 0 | Stinging Nest |
| Carrion Crow | 36 | Slash | Dragonrune Greatsword | 2.215 | 2.163 – 2.426 | 1.794 – 3.08 | 276.9 | 88% / 18% | 4,054 | 2.6 | 2 – 3.5 |  | 0 | Toxic Bog |
| Creeper Vines | 36 | Slash | Dragonrune Greatsword | 1.381 | 1.353 – 1.536 | 1.115 – 2.131 | 295.9 | 76% / 16% | 4,871 | 3.1 | 2.4 – 4.2 |  | 0 | Green Mangroves |
| Murkwood Spider | 36 | Slash | Dragonrune Greatsword | 1.991 | 1.957 – 2.165 | 1.637 – 2.801 | 238.9 | 82% / 12% | 2,994 | 1.9 | 1.5 – 2.5 |  | 0 | Murkwoods |
| Treant | 36 | Slash | Dragonrune Greatsword | 1.692 | 1.858 – 2.124 | 1.514 – 2.76 | 203.1 | 9% / 19% | 2,759 | 1.8 | 1.3 – 2.2 |  | 0 | Misty Thicket |
| Angry Wasp | 38 | Slash | Dragonrune Greatsword | 2.007 | 1.977 – 2.175 | 1.653 – 2.727 | 223 | 78% / 14% | 6,861 | 4.4 | 3.5 – 5.8 |  | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Slash | Dragonrune Greatsword | 1.977 | 1.934 – 2.157 | 1.611 – 2.768 | 257.8 | 84% / 13% | 4,217 | 2.7 | 2.1 – 3.6 |  | 0 | Green Mangroves |
| Silkback Scarab | 40 | Slash | Dragonrune Greatsword | 2.2 | 2.165 – 2.382 | 1.813 – 2.989 | 220 | 87% / 13% | 4,832 | 3.1 | 2.5 – 4.1 |  | 0 | Silted Oasis |
| Will O Wisp | 41 | Slash | Dragonrune Greatsword | 0.528 | 0.56 – 0.65 | 0.463 – 2.071 | 52.8 | 72% / 19% | 9,098 | 5.8 | 4.3 – 7.6 |  | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Dragonrune Greatsword | 2.466 | 2.408 – 2.655 | 2.027 – 3.261 | 231.2 | 87% / 21% | 8,462 | 5.4 | 4.3 – 7.2 |  | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Slash | Dragonrune Greatsword | 2.055 | 2.023 – 2.215 | 1.704 – 2.735 | 205.5 | 78% / 15% | 7,051 | 4.5 | 3.6 – 5.9 |  | 0 | Toxic Bog |
| Toxic Sludge | 42 | Slash | Dragonrune Greatsword | 1.744 | 1.717 – 1.877 | 1.451 – 2.299 | 193.8 | 71% / 2% | 7,634 | 4.9 | 3.9 – 6.4 |  | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Dragonrune Greatsword | 2.25 | 2.198 – 2.444 | 1.832 – 3.123 | 259.6 | 87% / 21% | 5,589 | 3.6 | 2.8 – 4.8 |  | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Slash | Dragonrune Greatsword | 2.16 | 2.127 – 2.326 | 1.792 – 2.793 | 202.5 | 79% / 15% | 4,766 | 3.1 | 2.4 – 4 |  | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Dragonrune Greatsword | 2.335 | 2.296 – 2.526 | 1.921 – 3.212 | 233.5 | 87% / 22% | 6,769 | 4.3 | 3.4 – 5.8 |  | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Slash | Dragonrune Greatsword | 1.787 | 1.76 – 1.91 | 1.491 – 2.261 | 162.5 | 68% / 24% | 18,856 | 12.1 | 9.5 – 15.8 |  | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Dragonrune Greatsword | 2.829 | 2.773 – 2.963 | 2.343 – 3.325 | 103.5 | 85% / 3% | 13,270 | 8.5 | 6.8 – 11 |  | 0 | Venom Pit (dungeon) |
| Drake | 45 | Slash | Dragonrune Greatsword | 2.795 | 2.744 – 2.962 | 2.336 – 3.408 | 158.2 | 83% / 29% | 13,287 | 8.5 | 6.7 – 11.1 |  | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Slash | Dragonrune Greatsword | 2.007 | 1.975 – 2.174 | 1.658 – 2.754 | 215 | 79% / 15% | 6,886 | 4.4 | 3.5 – 5.8 |  | 0 | Green Mangroves |
| Sea Griffin | 45 | Slash | Dragonrune Greatsword | 2.539 | 2.495 – 2.729 | 2.102 – 3.251 | 211.6 | 85% / 25% | 11,948 | 7.7 | 6.1 – 10.1 |  | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Dragonrune Greatsword | 0.719 | 0.752 – 0.953 | 0.624 – 2.617 | 86.3 | 87% / 23% | 13,493 | 8.7 | 6 – 11 |  | 0 | Crescent Lake |
| Toxic Moth | 45 | Slash | Dragonrune Greatsword | 1.726 | 1.701 – 1.842 | 1.438 – 2.168 | 148 | 64% / 24% | 11,059 | 7.1 | 5.6 – 9.2 |  | 0 | Toxic Bog |
| Oak Treant | 46 | Slash | Dragonrune Greatsword | 1.539 | 1.725 – 2.072 | 1.396 – 2.749 | 128.2 | 86% / 15% | 4,931 | 3.2 | 2.4 – 4 |  | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Slash | Dragonrune Greatsword | 2.607 | 2.558 – 2.794 | 2.162 – 3.287 | 205.8 | 86% / 24% | 7,384 | 4.8 | 3.7 – 6.2 |  | 0 | Murkwoods |
| Silt Scuttler | 47 | Slash | Dragonrune Greatsword | 2.326 | 2.283 – 2.491 | 1.936 – 2.916 | 183.6 | 81% / 16% | 7,805 | 5 | 4 – 6.5 |  | 0 | Silted Oasis |
| Sailfish | 48 | Slash | Dragonrune Greatsword | 0.63 | 0.665 – 0.799 | 0.547 – 2.337 | 67.5 | 77% / 16% | 12,050 | 7.8 | 5.6 – 9.9 |  | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Dragonrune Greatsword | 2.6 | 2.553 – 2.789 | 2.162 – 3.29 | 185.7 | 84% / 31% | 15,957 | 10.3 | 8.1 – 13.4 |  | 0 | Toxic Bog |
| Spirit Stag | 50 | Slash | Dragonrune Greatsword | 0.662 | 0.701 – 0.798 | 0.578 – 2.472 | 53.7 | 75% / 18% | 9,984 | 6.4 | 4.7 – 8.3 |  | 0 | Misty Thicket |
| Wolf | 50 | Slash | Dragonrune Greatsword | 2.156 | 2.118 – 2.314 | 1.795 – 2.757 | 179.7 | 76% / 17% | 8,247 | 5.3 | 4.2 – 6.9 |  | 0 | Towering Divide |
| Nightfang Fish | 51 | Slash | Dragonrune Greatsword | 0.633 | 0.67 – 0.781 | 0.553 – 2.308 | 57.6 | 73% / 19% | 16,731 | 10.8 | 7.9 – 13.9 |  | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Dragonrune Greatsword | 2.613 | 2.578 – 2.767 | 2.17 – 3.155 | 120.6 | 81% / 21% | 12,407 | 8 | 6.3 – 10.3 |  | 0 | Dragon's Pass |
| Harpy | 52 | Slash | Dragonrune Greatsword | 2.728 | 2.677 – 2.909 | 2.271 – 3.358 | 181.9 | 85% / 27% | 15,361 | 9.9 | 7.8 – 12.9 |  | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Dragonrune Greatsword | 2.131 | 2.1 – 2.312 | 1.753 – 2.956 | 228.3 | 79% / 28% | 19,738 | 12.7 | 10 – 16.7 |  | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Slash | Dragonrune Greatsword | 2.206 | 2.173 – 2.346 | 1.835 – 2.733 | 143.9 | 73% / 2% | 11,839 | 7.6 | 6 – 9.9 |  | 0 | Murkwoods |
| Sea Pelican | 53 | Slash | Dragonrune Greatsword | 1.119 | 1.107 – 1.189 | 0.928 – 1.378 | 83.9 | 34% / 18% | 14,969 | 9.6 | 7.7 – 12.5 |  | 0 | Sea Cliffside |
| Culfish | 54 | Slash | Dragonrune Greatsword | 0.501 | 0.532 – 0.603 | 0.437 – 1.857 | 43 | 6% / 28% | 27,840 | 17.9 | 13.3 – 23.2 |  | 0 | Crescent Lake |
| Gas Ball | 54 | Slash | Dragonrune Greatsword | 1.285 | 1.272 – 1.386 | 1.069 – 1.783 | 192.7 | 56% / 33% | 32,010 | 20.6 | 16.2 – 26.9 |  | 0 | Blackstone Basin |
| Willow Treant | 54 | Slash | Dragonrune Greatsword | 1.022 | 1.147 – 1.829 | 0.922 – 2.404 | 63.9 | 74% / 28% | 16,876 | 10.8 | 8.2 – 13.9 |  | 0 | Misty Thicket |
| Dire Wolf | 55 | Slash | Dragonrune Greatsword | 2.246 | 2.211 – 2.385 | 1.868 – 2.754 | 143.3 | 73% / 19% | 14,580 | 9.4 | 7.4 – 12.2 |  | 0 | Towering Divide |
| Green Dragon | 55 | Slash | Dragonrune Greatsword | 2.82 | 2.77 – 2.973 | 2.337 – 3.391 | 114.3 | 79% / 39% | 29,771 | 19.1 | 15.1 – 24.7 |  | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Slash | Dragonrune Greatsword | 1.786 | 1.766 – 1.885 | 1.482 – 2.165 | 105.1 | 61% / 31% | 19,940 | 12.8 | 10.1 – 16.5 |  | 0 | Murkwoods |
| SeaGullwing | 56 | Slash | Dragonrune Greatsword | 2.584 | 2.539 – 2.745 | 2.157 – 3.207 | 161.5 | 8% / 3% | 23,476 | 15.1 | 11.8 – 19.6 |  | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Slash | Dragonrune Greatsword | 0.614 | 0.652 – 0.744 | 0.537 – 2.493 | 47.2 | 76% / 2% | 17,460 | 11.2 | 8.3 – 14.5 |  | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Slash | Dragonrune Greatsword | 2.65 | 2.61 – 2.817 | 2.202 – 3.247 | 139.4 | 8% / 37% | 27,261 | 17.5 | 13.9 – 22.7 |  | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Slash | Dragonrune Greatsword | 1.282 | 1.433 – 2.187 | 1.158 – 2.866 | 74 | 81% / 23% | 23,481 | 15.1 | 11.4 – 19.4 |  | 0 | Blackstone Basin |
| Silt Mass | 58 | Slash | Dragonrune Greatsword | 1.759 | 1.737 – 1.84 | 1.459 – 2.055 | 66 | 55% / 31% | 32,851 | 21.1 | 17 – 27.4 |  | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Dragonrune Greatsword | 2.486 | 2.449 – 2.627 | 2.064 – 2.993 | 122.3 | 77% / 27% | 17,702 | 11.4 | 9 – 14.7 |  | 0 | Desert Plains |
| Stone Elemental | 60 | Slash | Dragonrune Greatsword | 1.689 | 1.898 – 2.494 | 1.529 – 3.277 | 92.1 | 85% / 39% | 24,856 | 16 | 12 – 20.4 |  | 0 | Towering Divide |
| Stone Gargoyle | 60 | Slash | Dragonrune Greatsword | 1.503 | 1.685 – 2.089 | 1.36 – 2.78 | 90.2 | 79% / 22% | 18,938 | 12.2 | 9.2 – 15.6 |  | 0 | Mausoleum |
| Spiky Slug | 61 | Slash | Dragonrune Greatsword | 1.23 | 1.358 – 1.669 | 1.103 – 2.172 | 58.6 | 64% / 39% | 46,090 | 29.6 | 23.2 – 38.3 |  | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Slash | Dragonrune Greatsword | 0.837 | 0.883 – 0.979 | 0.726 – 2.635 | 41.2 | 74% / 23% | 25,814 | 16.6 | 12.6 – 21.6 |  | 0 | Mausoleum |
| Phantasm Orb | 62 | Slash | Dragonrune Greatsword | 0.611 | 0.643 – 0.711 | 0.53 – 1.842 | 30.1 | 55% / 36% | 44,573 | 28.7 | 22.2 – 37.4 |  | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Dragonrune Greatsword | 0.953 | 1.005 – 1.118 | 0.833 – 3.13 | 46.9 | 82% / 37% | 31,030 | 19.9 | 15 – 26 |  | 0 | Mausoleum |
| Sea Pegasus | 62 | Slash | Dragonrune Greatsword | 1.648 | 1.626 – 1.73 | 1.361 – 1.966 | 82.4 | 54% / 36% | 39,355 | 25.3 | 20.1 – 32.9 |  | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Slash | Dragonrune Greatsword | 1.852 | 1.829 – 1.933 | 1.528 – 2.153 | 50.5 | 58% / 34% | 29,739 | 19.1 | 15.4 – 24.9 |  | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Slash | Dragonrune Greatsword | 1.951 | 1.922 – 2.041 | 1.61 – 2.306 | 86.1 | 58% / 29% | 35,298 | 22.7 | 18 – 29.4 |  | 0 | Desert Plains |
| Phantasm Guardian | 64 | Slash | Dragonrune Greatsword | 0.529 | 0.555 – 0.614 | 0.458 – 1.635 | 24.8 | 48% / 37% | 47,888 | 30.8 | 24.2 – 40.2 |  | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Slash | Dragonrune Greatsword | 2.143 | 2.118 – 2.263 | 1.779 – 2.583 | 107.2 | 67% / 24% | 25,352 | 16.3 | 12.9 – 21 |  | 0 | Towering Divide |
| Blue Dragon | 65 | Slash | Dragonrune Greatsword | 2.719 | 2.67 – 2.843 | 2.242 – 3.193 | 96 | 74% / 5% | 51,867 | 33.4 | 26.4 – 43 |  | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Dragonrune Greatsword | 2.701 | 2.667 – 2.857 | 2.243 – 3.259 | 115.8 | 78% / 46% | 47,986 | 30.9 | 24.4 – 39.9 |  | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Slash | Dragonrune Greatsword | 1.362 | 1.505 – 2.49 | 1.221 – 3.222 | 59.2 | 82% / 52% | 54,951 | 35.3 | 26.9 – 45.4 |  | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Dragonrune Greatsword | 2.802 | 2.75 – 2.94 | 2.314 – 3.327 | 113.6 | 78% / 47% | 47,591 | 30.6 | 24.2 – 39.5 |  | 0 | Desert Plains |
| Young Black Dragon | 66 | Slash | Dragonrune Greatsword | 2.703 | 2.655 – 2.837 | 2.235 – 3.228 | 111.1 | 77% / 44% | 47,248 | 30.4 | 24 – 39.2 |  | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Slash | Dragonrune Greatsword | 1.847 | 1.823 – 1.938 | 1.531 – 2.177 | 70.2 | 55% / 29% | 33,451 | 21.5 | 17.2 – 28 |  | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Slash | Dragonrune Greatsword | 1.311 | 1.299 – 1.377 | 1.087 – 1.54 | 49.2 | 42% / 42% | 46,793 | 30.1 | 24.2 – 39.3 |  | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Slash | Dragonrune Greatsword | 1.805 | 1.787 – 1.906 | 1.5 – 2.136 | 63 | 54% / 3% | 42,988 | 27.6 | 22.2 – 35.9 |  | 0 | Desert Plains |
| Sea Drake | 70 | Slash | Dragonrune Greatsword | 1.282 | 1.271 – 1.344 | 1.057 – 1.5 | 31.5 | 37% / 27% | 36,788 | 23.6 | 19 – 31 |  | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Slash | Dragonrune Greatsword | 0.943 | 1.045 – 2.27 | 0.845 – 2.92 | 36.3 | 8% / 35% | 40,990 | 26.4 | 20.2 – 33.8 |  | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Slash | Dragonrune Greatsword | 2.237 | 2.208 – 2.345 | 1.849 – 2.659 | 80.8 | 68% / 28% | 32,896 | 21.1 | 16.9 – 27.6 |  | 0 | Glowing Depths |
| Glowsquid | 72 | Slash | Dragonrune Greatsword | 1.231 | 1.22 – 1.296 | 1.02 – 1.45 | 42 | 4% / 44% | 53,715 | 34.5 | 27.7 – 45.2 |  | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Dragonrune Greatsword | 2.504 | 2.465 – 2.61 | 2.07 – 2.923 | 80.8 | 75% / 32% | 40,442 | 26 | 20.7 – 33.9 |  | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Slash | Dragonrune Greatsword | 1.201 | 1.191 – 1.262 | 0.994 – 1.407 | 36.8 | 38% / 45% | 56,281 | 36.2 | 29.1 – 47.5 |  | 0 | Glowing Depths |
| Sand Drake | 73 | Slash | Dragonrune Greatsword | 2.037 | 2.01 – 2.131 | 1.689 – 2.382 | 67.2 | 6% / 33% | 53,657 | 34.5 | 27.7 – 44.9 |  | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Slash | Dragonrune Greatsword | 1.161 | 1.149 – 1.216 | 0.958 – 1.354 | 27.9 | 37% / 46% | 59,486 | 38.2 | 30.8 – 50 |  | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Slash | Dragonrune Greatsword | 0.514 | 0.567 – 2.085 | 0.458 – 2.721 | 7.7 | 78% / 43% | 46,884 | 30.1 | 23.9 – 39 |  | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Slash | Dragonrune Greatsword | 1.054 | 1.042 – 1.102 | 0.868 – 1.227 | 31.9 | 33% / 54% | 81,735 | 52.5 | 42.2 – 68.9 |  | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Slash | Dragonrune Greatsword | 0.759 | 0.744 – 0.786 | 0.617 – 0.88 | 6.1 | 26% / 6% | 80,224 | 51.6 | 41.6 – 67.5 |  | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Slash | Dragonrune Greatsword | 2.509 | 2.482 – 2.624 | 2.089 – 2.922 | 57.9 | 69% / 59% | 79,996 | 51.4 | 41.4 – 66.8 |  | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Dragonrune Greatsword | 2.626 | 2.577 – 2.751 | 2.168 – 3.111 | 98.5 | 74% / 55% | 73,632 | 47.3 | 37.6 – 61 |  | 0 | Windy Plains |
| Sand Sentinel | 77 | Slash | Dragonrune Greatsword | 0.393 | 0.409 – 0.453 | 0.338 – 1.052 | 12.7 | 31% / 56% | 95,832 | 61.6 | 49.5 – 80.5 |  | 0 | Sea of Sand |
| Wind Elemental | 78 | Slash | Dragonrune Greatsword | 0.597 | 0.59 – 0.625 | 0.49 – 0.699 | 15.6 | 19% / 55% | 127,145 | 81.7 | 66.1 – 107.4 |  | 0 | Windy Plains |
| Baby Wurm | 79 | Slash | Dragonrune Greatsword | 0.339 | 0.375 – 2.118 | 0.301 – 2.778 | 4.6 | 77% / 41% | 77,926 | 50.1 | 39.8 – 64.8 |  | 0 | Sea of Sand |
| Dark Wizard | 79 | Slash | Dragonrune Greatsword | 0.454 | 0.473 – 0.525 | 0.391 – 1.22 | 15.1 | 37% / 53% | 82,923 | 53.3 | 42.7 – 69.6 |  | 0 | Dreary Barrens |
| Nightwing | 79 | Slash | Dragonrune Greatsword | 2.105 | 2.292 – 2.558 | 1.894 – 3.245 | 71 | 83% / 54% | 66,752 | 42.9 | 33.2 – 55.4 |  | 0 | Dreary Barrens |
| Vampire | 79 | Slash | Dragonrune Greatsword | 1.684 | 1.67 – 1.776 | 1.402 – 1.987 | 57.4 | 51% / 36% | 48,694 | 31.3 | 25.2 – 40.7 |  | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Slash | Dragonrune Greatsword | 0.875 | 0.863 – 0.912 | 0.716 – 1.02 | 17.5 | 29% / 59% | 115,686 | 74.4 | 60.2 – 97.6 |  | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Dragonrune Greatsword | 2.594 | 2.56 – 2.701 | 2.129 – 3.007 | 51.9 | 72% / 6% | 88,449 | 56.9 | 45.7 – 74.1 |  | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Slash | Dragonrune Greatsword | 1.811 | 1.789 – 1.883 | 1.486 – 2.103 | 36.2 | 54% / 74% | 141,413 | 90.9 | 73 – 119.3 |  | 0 | Moonscarred Crater |
| Dreadspine | 81 | Slash | Dragonrune Greatsword | 1.968 | 2.15 – 2.491 | 1.764 – 3.21 | 64.2 | 83% / 53% | 83,030 | 53.4 | 41.5 – 69.1 |  | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Dragonrune Greatsword | 0.461 | 0.478 – 0.528 | 0.397 – 0.953 | 9.2 | 28% / 6% | 69,028 | 44.4 | 35.8 – 58 |  | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Dragonrune Greatsword | 1.941 | 1.923 – 2.038 | 1.608 – 2.266 | 46.6 | 54% / 64% | 114,693 | 73.7 | 59.2 – 96.5 |  | 0 | Windy Plains |
| Elder Vampire | 82 | Slash | Dragonrune Greatsword | 1.631 | 1.616 – 1.714 | 1.351 – 1.913 | 40.8 | 49% / 38% | 79,284 | 51 | 40.9 – 66.7 |  | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Dragonrune Greatsword | 0.638 | 0.704 – 2.143 | 0.571 – 2.772 | 15.3 | 77% / 43% | 68,628 | 44.1 | 34.4 – 56.8 |  | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Dragonrune Greatsword | 2.125 | 2.099 – 2.213 | 1.744 – 2.466 | 45.5 | 64% / 44% | 80,679 | 51.9 | 41.7 – 67.8 |  | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Slash | Dragonrune Greatsword | 0.747 | 0.869 – 1.222 | 0.69 – 1.661 | 6.2 | 59% / 47% | 90,965 | 58.5 | 47.1 – 76.5 |  | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Dragonrune Greatsword | 0.419 | 0.433 – 0.477 | 0.36 – 0.713 | 4.6 | 24% / 67% | 142,644 | 91.7 | 73.9 – 120 |  | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Slash | Dragonrune Greatsword | 0.393 | 0.409 – 0.452 | 0.338 – 1.012 | 12.3 | 3% / 55% | 108,602 | 69.8 | 56.2 – 91.2 |  | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Dragonrune Greatsword | 0.568 | 0.561 – 0.594 | 0.465 – 0.664 | 12.2 | 19% / 61% | 155,659 | 100.1 | 80.9 – 131.1 |  | 0 | Windy Plains |
| Black Dragon | 85 | Slash | Dragonrune Greatsword | 2.25 | 2.22 – 2.343 | 1.847 – 2.61 | 45.6 | 63% / 66% | 113,723 | 73.1 | 58.7 – 95.6 |  | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Dragonrune Greatsword | 2.136 | 2.111 – 2.223 | 1.753 – 2.478 | 41.9 | 6% / 63% | 131,680 | 84.7 | 68 – 110.8 |  | 0 | Windy Plains |
| Blood Imp | 86 | Slash | Dragonrune Greatsword | 1.135 | 1.121 – 1.183 | 0.93 – 1.323 | 23 | 34% / 46% | 85,322 | 54.9 | 44.2 – 71.8 |  | 0 | Bloodlands |
| Sapphire Dragon | 86 | Slash | Dragonrune Greatsword | 0.689 | 0.68 – 0.718 | 0.562 – 0.801 | 13.3 | 23% / 62% | 132,500 | 85.2 | 68.9 – 111.7 |  | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Dragonrune Greatsword | 1.983 | 1.957 – 2.061 | 1.626 – 2.303 | 36 | 62% / 47% | 91,669 | 58.9 | 47.3 – 77.3 |  | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Slash | Dragonrune Greatsword | 1.195 | 1.177 – 1.245 | 0.976 – 1.386 | 21.1 | 36% / 43% | 91,029 | 58.5 | 47.3 – 76.7 |  | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Dragonrune Greatsword | 2.117 | 2.09 – 2.2 | 1.736 – 2.459 | 36.3 | 61% / 68% | 122,621 | 78.8 | 63.3 – 103.4 |  | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Slash | Dragonrune Greatsword | 1.135 | 1.12 – 1.184 | 0.928 – 1.319 | 17.5 | 35% / 44% | 95,951 | 61.7 | 49.9 – 81 |  | 0 | Bloodlands |
| Drowned Crewman | 89 | Slash | Dragonrune Greatsword | 1.396 | 1.381 – 1.456 | 1.147 – 1.63 | 26.7 | 43% / 39% | 88,110 | 56.6 | 45.6 – 74 |  | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Dragonrune Greatsword | 2.333 | 2.3 – 2.425 | 1.911 – 2.703 | 35.9 | 67% / 66% | 129,289 | 83.1 | 66.8 – 109.1 |  | 0 | Bloodlands |
| Blood Summoner | 90 | Slash | Dragonrune Greatsword | 0.623 | 0.613 – 0.648 | 0.508 – 0.723 | 9.6 | 21% / 64% | 152,740 | 98.2 | 79.3 – 128.5 |  | 0 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Dragonrune Greatsword | 2.46 | 2.428 – 2.562 | 2.013 – 2.847 | 45.5 | 71% / 6% | 111,949 | 72 | 57.8 – 94.2 |  | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Dragonrune Greatsword | 1.956 | 1.917 – 2.027 | 1.593 – 2.267 | 8.9 | 57% / 73% | 132,991 | 85.5 | 69 – 111.8 |  | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Slash | Dragonrune Greatsword | 0.826 | 0.815 – 0.861 | 0.674 – 0.96 | 14.8 | 28% / 61% | 146,707 | 94.3 | 76.3 – 123.8 |  | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Slash | Dragonrune Greatsword | 1.346 | 1.326 – 1.399 | 1.099 – 1.561 | 24 | 42% / 4% | 95,312 | 61.3 | 49.4 – 80.2 |  | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Slash | Dragonrune Greatsword | 1.115 | 1.095 – 1.158 | 0.908 – 1.292 | 9 | 4% / 7% | 146,078 | 93.9 | 75.8 – 122.8 |  | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Slash | Dragonrune Greatsword | 1.663 | 1.643 – 1.726 | 1.362 – 1.929 | 28.5 | 53% / 41% | 99,054 | 63.7 | 51.2 – 83.3 |  | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Dragonrune Greatsword | 2.299 | 2.269 – 2.393 | 1.885 – 2.664 | 46.6 | 66% / 68% | 171,215 | 110.1 | 88.4 – 144 |  | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Dragonrune Greatsword | 0.002 | 0.002 – 1.852 | 0.001 – 2.424 | 0 | 71% / 58% | 108,591 | 69.8 | 56.1 – 91.2 |  | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Dragonrune Greatsword | 0.584 | 0.644 – 1.553 | 0.521 – 2.039 | 10.6 | 58% / 52% | 104,894 | 67.4 | 54 – 87.7 |  | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Dragonrune Greatsword | 2.072 | 2.023 – 2.143 | 1.692 – 2.403 | 14.8 | 58% / 7% | 122,947 | 79 | 63.9 – 103.8 |  | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Dragonrune Greatsword | 0.657 | 0.649 – 0.685 | 0.536 – 0.767 | 12.6 | 22% / 66% | 119,706 | 77 | 62.2 – 100.9 |  | 0 | Storm Valley |
| Storm Fang | 92 | Slash | Dragonrune Greatsword | 1.005 | 0.991 – 1.049 | 0.826 – 1.174 | 20.4 | 31% / 51% | 118,692 | 76.3 | 61.7 – 100 |  | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Dragonrune Greatsword | 2.066 | 2.042 – 2.155 | 1.696 – 2.399 | 44.3 | 58% / 7% | 133,944 | 86.1 | 69.2 – 112.7 |  | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Dragonrune Greatsword | 2.276 | 2.247 – 2.369 | 1.868 – 2.64 | 43.8 | 66% / 66% | 150,671 | 96.9 | 77.8 – 126.8 |  | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Dragonrune Greatsword | 1.832 | 1.81 – 1.909 | 1.508 – 2.128 | 36.2 | 58% / 53% | 107,541 | 69.1 | 55.5 – 90.7 |  | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Slash | Dragonrune Greatsword | 1.081 | 1.067 – 1.126 | 0.883 – 1.258 | 22.4 | 33% / 47% | 97,847 | 62.9 | 50.8 – 82.4 |  | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Dragonrune Greatsword | 1.257 | 1.383 – 2.252 | 1.126 – 2.913 | 30.2 | 76% / 67% | 117,691 | 75.7 | 59.4 – 97.8 |  | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Dragonrune Greatsword | 0.445 | 0.49 – 1.211 | 0.397 – 1.589 | 10.4 | 48% / 63% | 132,533 | 85.2 | 68.2 – 110.7 |  | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Dragonrune Greatsword | 0.638 | 0.628 – 0.665 | 0.52 – 0.74 | 12 | 21% / 67% | 185,272 | 119.1 | 96.2 – 156.1 |  | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Dragonrune Greatsword | 1.813 | 1.781 – 1.886 | 1.481 – 2.104 | 21.3 | 57% / 52% | 98,292 | 63.2 | 51.1 – 82.8 |  | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Dragonrune Greatsword | 0.671 | 0.74 – 2.028 | 0.601 – 2.65 | 15.1 | 76% / 48% | 94,054 | 60.5 | 47.4 – 78 |  | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Dragonrune Greatsword | 0.901 | 0.993 – 2.32 | 0.807 – 3.026 | 19.9 | 79% / 65% | 116,890 | 75.2 | 58.8 – 96.9 |  | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Dragonrune Greatsword | 0.288 | 0.318 – 1.148 | 0.256 – 1.511 | 5.8 | 46% / 64% | 109,466 | 70.4 | 56.6 – 91.5 |  | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Slash | Dragonrune Greatsword | 1.023 | 1.007 – 1.067 | 0.835 – 1.187 | 12.4 | 32% / 49% | 118,801 | 76.4 | 61.7 – 100.1 |  | 0 | Drowned Abyss |
| Drowned One | 95 | Slash | Dragonrune Greatsword | 0.553 | 0.545 – 0.577 | 0.45 – 0.642 | 7.9 | 19% / 67% | 176,694 | 113.6 | 91.7 – 148.5 |  | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Dragonrune Greatsword | 2.212 | 2.183 – 2.297 | 1.812 – 2.566 | 30.9 | 65% / 67% | 118,836 | 76.4 | 61.4 – 100.1 |  | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Slash | Dragonrune Greatsword | 0.554 | 0.543 – 0.575 | 0.451 – 0.642 | 6.4 | 19% / 67% | 155,564 | 100 | 80.7 – 130.8 |  | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Dragonrune Greatsword | 0.512 | 0.501 – 0.53 | 0.416 – 0.594 | 0.8 | 18% / 73% | 102,376 | 65.8 | 53 – 86 |  | 0 | Kraken's Domain (dungeon) |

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
| Melee Initiate | 0% |  |
| Apprentice Swordsman | 5% | +10% Attack XP |
| Journeyman Swordsman | 10% | +8% Stab Attack Bonus; +8% Slash Attack Bonus; +8% Crush Attack Bonus; +8% Block Attack Bonus |
| Skilled Swordsman | 20% | -10% Evasion Rating [khi: Đang đánh ở Combat Areas]; -10% Evasion Rating [khi: Đang đánh ở Slayer Zones] |
| Veteran Swordsman | 40% | +10% Attack XP; +5% of max hit as min hit for Melee only |
| Prime Swordsman | 65% | Coming Soon |
| Expert Swordsman | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 36 |
| Easy | 2 | 39 |
| Adept | 3 | 36 |
| Intermediate | 5 | 25 |
| Hard | 8 | 21 |
| Expert | 12 | 3 |
| **Tổng** |  | 160 |


### Danh sách task

#### Novice (36 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 10 |
| 2 | Combat Kill Enemy ×100 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×70 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Melee] |
| 14 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Melee] |
| 15 | Combat Kill Enemy ×70 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Melee] |
| 16 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 17 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 18 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 19 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 20 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 21 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 22 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 23 | Combat Kill Enemy ×20 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 24 | Combat Kill Enemy ×90 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Magic] |
| 25 | Combat Kill Enemy ×80 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Magic] |
| 26 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Magic] |
| 27 | Combat Kill Enemy ×60 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 28 | Combat Kill Enemy ×50 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 29 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 30 | Combat Kill Enemy ×40 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 31 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 32 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 33 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 34 | Combat Kill Enemy ×30 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 35 | Combat Kill Enemy ×1 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 36 | Khi: Đang trang bị Amulet of Melee |


#### Easy (39 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 30 |
| 2 | Combat Kill Enemy ×800 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 11 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 12 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 13 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Melee] |
| 14 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Melee] |
| 15 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Melee] |
| 16 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 17 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 18 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 19 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 20 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 21 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 22 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 23 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 24 | Combat Kill Enemy ×600 (Player Combat Style: Melee) [Quái combat lv 1–9; Dùng style Magic] |
| 25 | Combat Kill Enemy ×500 (Player Combat Style: Melee) [Quái combat lv 10–19; Dùng style Magic] |
| 26 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 20–29; Dùng style Magic] |
| 27 | Combat Kill Enemy ×400 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 28 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 29 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 30 | Combat Kill Enemy ×300 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 31 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 32 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 33 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 34 | Combat Kill Enemy ×200 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 35 | Combat Kill Enemy ×28 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 36 | Combat Kill Enemy ×1 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Melee) |
| 37 | Combat Kill Enemy ×1 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 38 | Combat Kill Enemy ×1 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 39 | Khi: Đang trang bị Bone Scythe |


#### Adept (36 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 60 |
| 2 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 7 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 8 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 9 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Melee] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Melee] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Melee] |
| 13 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Melee] |
| 14 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 15 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 16 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 17 | Combat Kill Enemy ×700 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 18 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 30–39; Dùng style Magic] |
| 19 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 40–49; Dùng style Magic] |
| 20 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 50–59; Dùng style Magic] |
| 21 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 60–69; Dùng style Magic] |
| 22 | Combat Kill Enemy ×1,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 23 | Combat Kill Enemy ×900 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 24 | Combat Kill Enemy ×900 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 25 | Combat Kill Enemy ×800 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 26 | Combat Kill Enemy ×120 (Enemy: Kythiss, the Venom Queen, Player Combat Style: Melee) |
| 27 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 2.13m) |
| 28 | Combat Kill Enemy ×1 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 29 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 3.72m) |
| 30 | Combat Kill Enemy ×30 (Enemy: Morgis, the Grave Corruptor, Player Combat Style: Melee) |
| 31 | Combat Kill Enemy ×15 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 32 | Combat Kill Enemy ×20 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 33 | Combat Kill Enemy ×1 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 34 | Combat Kill Enemy ×1 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 35 | Khi: Đang trang bị Elite Amulet of Melee |
| 36 | Khi: Đang trang bị Toxic Razors Scimitar |


#### Intermediate (25 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 80 |
| 2 | Combat Kill Enemy ×4,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 5 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 6 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Melee] |
| 7 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Melee] |
| 8 | Combat Kill Enemy ×3,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 9 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 10 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 70–79; Dùng style Magic] |
| 11 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 80–89; Dùng style Magic] |
| 12 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 13 | Combat Kill Enemy ×2,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 14 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 1.46m) |
| 15 | Combat Kill Enemy ×80 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 16 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 2.33m) |
| 17 | Combat Kill Enemy ×40 (Enemy: Mesmeris, the Slumbering Princess, Player Combat Style: Melee) |
| 18 | Combat Kill Enemy ×80 (Enemy: Qazarak, the Shiftsand Guardian, Player Combat Style: Melee) |
| 19 | Combat Kill Enemy ×80 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 20 | Combat Kill Enemy ×20 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 21 | Khi: Đang trang bị Staggering Lash Greatsword |
| 22 | Khi: Đang trang bị Phantasm Sword |
| 23 | Khi: Đang trang bị Scorpion Sting Mallet |
| 24 | Khi: Đang trang bị Vicious Stabs Dagger |
| 25 | Khi: Đang trang bị Lacerating Swipes Claws |


#### Hard (21 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 92 |
| 2 | Combat Kill Enemy ×8,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Ranged] |
| 3 | Combat Kill Enemy ×7,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Ranged] |
| 4 | Combat Kill Enemy ×7,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Melee] |
| 5 | Combat Kill Enemy ×4,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Melee] |
| 6 | Combat Kill Enemy ×6,000 (Player Combat Style: Melee) [Quái combat lv 90–94; Dùng style Magic] |
| 7 | Combat Kill Enemy ×5,000 (Player Combat Style: Melee) [Quái combat lv 94–99; Dùng style Magic] |
| 8 | Combat Kill Enemy Time ×1 (Enemy: Kythiss, the Venom Queen, trong 1.05m) |
| 9 | Combat Kill Enemy ×240 (Enemy: King Black Dragon, Player Combat Style: Melee) |
| 10 | Combat Kill Enemy Time ×1 (Enemy: King Black Dragon, trong 1.93m) |
| 11 | Combat Kill Enemy ×160 (Enemy: Sanguis, the Crimson Arcanist, Player Combat Style: Melee) |
| 12 | Combat Kill Enemy ×40 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 13 | Khi: Đang trang bị Vampire Cloak |
| 14 | Khi: Đang trang bị Starblight Sword |
| 15 | Khi: Đang trang bị Palace Scimitar |
| 16 | Khi: Đang trang bị Starslash Katana |
| 17 | Khi: Đang trang bị Blood Reap Scythe |
| 18 | Khi: Đang trang bị Kelsarin Maul |
| 19 | Khi: Đang trang bị Flaying Grasp Whip |
| 20 | Khi: Đang trang bị Dark Abyss Mallet |
| 21 | Khi: Đang trang bị Dracolith Ravager Amulet |


#### Expert (3 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Attack 99 |
| 2 | Combat Kill Enemy ×120 (Enemy: Kraken, the Drowned Overlord, Player Combat Style: Melee) |
| 3 | Đạt: Có pet Fen |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Fen |  | Ngẫu nhiên khi nhận XP Attack (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +1% Accuracy Rating |


## Shop liên quan

### Purchase ở mục khác yêu cầu level Attack (1)

| Lv | Tên |
|---|---|
| 10 | Battle Loadout |

Chi tiết: [shop](../shop/README.md).


## Astrology liên quan

4 node Astrology có bonus cho Attack (xem [astrology](astrology.md)).

| Constellation | Node | Loại | Bonus | Yêu cầu mở |
|---|---|---|---|---|
| Iridan | D1 | Minor | +2% Attack XP |  |
| Iridan | D2 | Minor | +2% Attack XP | Attack 20 |
| Iridan | D3 | Minor | +2% Attack XP | Attack 50 |
| Iridan | D4 | Minor | +2% Attack XP | Attack 80 |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Attack (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Trang bị**: Stone Mallet, Stone Sword |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Iridan |
| 10 | **Shop**: Battle Loadout<br>**Trang bị**: Copper 2H Sword, Copper Dagger, Copper Mallet, Copper Scimitar, Copper Sword |
| 15 | **Distraction**: Tangled Netting |
| 20 | **Astrology node**: Iridan C2, Iridan D2<br>**Trang bị**: Iron 2H Sword, Iron Dagger, Iron Mallet, Iron Scimitar, Iron Sword |
| 23 | **Trang bị**: Bone Scythe |
| 30 | **Trang bị**: Steel 2H Sword, Steel Dagger, Steel Mallet, Steel Scimitar, Steel Spear, Steel Sword |
| 40 | **Trang bị**: Mithril 2H Sword, Mithril Dagger, Mithril Mallet, Mithril Scimitar, Mithril Spear, Mithril Sword |
| 42 | **Trang bị**: Toxic Razors Scimitar |
| 50 | **Astrology node**: Iridan C3, Iridan D3<br>**Trang bị**: Adamant 2H Sword, Adamant Dagger, Adamant Mallet, Adamant Scimitar, Adamant Spear, Adamant Sword, Ironsteel Polearm |
| 51 | **Trang bị**: Nightfang Dagger |
| 55 | **Trang bị**: Black Fang Claws, Black Fang Dagger, Black Fang Mallet, Staggering Lash Greatsword |
| 60 | **Trang bị**: Gold Black Opal Ring, Rune 2H Sword, Rune Dagger, Rune Mallet, Rune Scimitar, Rune Spear, Rune Sword, Vicious Stabs Dagger |
| 62 | **Nâng cấp item**: Scorpion Mallet<br>**Trang bị**: Phantasm Sword, Scorpion Sting Mallet |
| 65 | **Trang bị**: Lacerating Swipes Claws |
| 70 | **Trang bị**: Dawnsteel 2H Sword, Dawnsteel Dagger, Dawnsteel Mallet, Dawnsteel Scimitar, Dawnsteel Spear, Dawnsteel Sword |
| 72 | **Trang bị**: Wildebeast Claws, Wildebeast Dagger, Wildebeast Mallet |
| 75 | **Trang bị**: Meteorite Morning Star, Meteorite Twin Blades |
| 80 | **Astrology node**: Iridan C4, Iridan D4<br>**Trang bị**: Dragon 2H Sword, Dragon Dagger, Dragon Mallet, Dragon Scimitar, Dragon Spear, Dragon Sword, Starblight Sword, Vampire Cloak |
| 82 | **Trang bị**: Palace Scimitar |
| 83 | **Trang bị**: Scabjaw Beast Dagger, Scabjaw Beast Mallet, Starslash Katana |
| 85 | **Trang bị**: Gar Belra Ring, Griffin Claws |
| 88 | **Trang bị**: Black Dragon Spear |
| 90 | **Trang bị**: Blood Reap Scythe, Blood Sapping Dagger, Dracolith Ravager Amulet, Dragonrune Greatsword, Refined Meteorite Morning Star, Refined Meteorite Twin Blades |
| 92 | **Trang bị**: Kelsarin Maul, Storm Fang 2H Sword, Wurm Dagger |
| 95 | **Trang bị**: Dark Abyss Mallet, Flaying Grasp Whip |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Train the intended stance

The stance data identifies XP recipients per damage. Choose an Attack-granting stance with a weapon that supplies its matching accuracy bonus. Fight sustainable targets with reliable hit chance and a manageable food bill. Compare complete kill cycles including turn order and enemy defenses before treating a higher weapon power number as faster training.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Attack Rank 2: +10% XP gained. Attack Rank 5: +10% XP gained. D1: +2% XP gained. D2: +2% XP gained. D3: +2% XP gained. D4: +2% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
