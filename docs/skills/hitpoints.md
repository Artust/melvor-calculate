# Hitpoints

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Combat**
- Điều kiện unlock: Smithing Item Gained: Stone Sword ≥ 1; Cooking Item Gained: Shrimp ≥ 10
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Toby

Hitpoints XP is listed alongside other damage XP in attack stances. Train it while pursuing useful weapon or Slayer progression. More incoming damage is not evidence of faster Hitpoints training. Sustain outgoing damage, reliable kills and sufficient food while comparing the target loot needed for your next upgrades.

## Liên quan trong data

Quyết định máu tối đa; nhận XP từ mọi sát thương gây ra.

Skill combat không có recipe/action như skill thường. Chi tiết chiến đấu:

- [styles](../combat/styles.md)
- [monsters](../combat/monsters.md)

### Stance cho XP skill này

| Stance | Combat style | XP / sát thương |
|---|---|---|
| Stab | Melee | 0.133 |
| Slash | Melee | 0.133 |
| Crush | Melee | 0.133 |
| Block | Melee | 0.133 |
| Accurate | Ranged | 0.133 |
| Powerful | Ranged | 0.133 |
| Long-Range | Ranged | 0.133 |
| Empowered | Magic | 0.133 |
| Focused | Magic | 0.133 |



## XP/giây

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định và người chơi giả định ở cuối mục. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất). Level: mọi skill combat = mốc (style level = combat level), đồ đổi theo mốc mỗi 10 level. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc (vd tên quái, style).

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Block | 0.203 | 0.198 – 0.223 | 0.165 – 0.288 | 274.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Block | 0.202 | 0.198 – 0.222 | 0.164 – 0.291 | 273.9 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Crush | 0.143 | 0.142 – 0.155 | 0.119 – 0.208 | 194.1 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Crush | 0.205 | 0.203 – 0.219 | 0.17 – 0.267 | 138.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Crush | 0.228 | 0.225 – 0.245 | 0.19 – 0.3 | 154 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.171 | 0.169 – 0.181 | 0.142 – 0.206 | 92.7 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Crush | 0.119 | 0.119 – 0.127 | 0.1 – 0.146 | 53.8 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Crush | 0.1 | 0.099 – 0.106 | 0.083 – 0.12 | 53.9 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.094 | 0.094 – 0.099 | 0.078 – 0.111 | 36.5 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Crush | 0.091 | 0.091 – 0.097 | 0.076 – 0.109 | 41.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 4.8 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 22.9 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 18.1 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Crush | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 4.3 | 249.27 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Crush | 0.046 | 0.046 – 0.048 | 0.038 – 0.054 | 12.5 | 401.81 | Slime Forest |
| Bee | 23 | Melee · Crush | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 6.7 | 621.6 | Stinging Nest |
| Undead Farmer | 23 | Melee · Crush | 0.065 | 0.065 – 0.068 | 0.053 – 0.076 | 11.8 | 174.36 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Crush | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 8.6 | 388.82 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Crush | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.6 | 370.65 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 3.1 | 705.1 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 2.5 | 413.67 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 3.2 | 507.32 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 4.8 | 463.77 | Green Mangroves |
| Giant Hornet | 33 | Melee · Crush | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 2.4 | 835.47 | Stinging Nest |
| Carrion Crow | 36 | Melee · Crush | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 2 | 571.86 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 2.3 | 519.52 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Crush | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 1.7 | 448.19 | Murkwoods |
| Treant | 36 | Melee · Stab | 0 | 0 – 0.018 | 0 – 0.024 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 1.2 | 848.32 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 1.8 | 565.9 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 6 | 593.37 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.6 | 567.92 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 1.1 | 721.36 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.7 | 741.4 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.7 | 548.79 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 1.4 | 577.69 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Crush | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.9 | 524.55 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 0.012 | 0.011 – 0.012 | 0.01 – 0.014 | 1.1 | 620.65 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.3 | 987.59 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.3 | 686.49 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Crush | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.5 | 766.42 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.8 | 692.2 | Green Mangroves |
| Sea Griffin | 45 | Melee · Crush | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.9 | 773.03 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 1.2 | 862 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.4 | 589.46 | Toxic Bog |
| Oak Treant | 46 | Melee · Stab | 0 | 0 – 0.005 | 0 – 0.007 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Crush | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.8 | 580.66 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.8 | 639.22 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.7 | 853.53 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.6 | 820.18 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.6 | 646.24 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.5 | 694.72 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.6 | 882.42 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 722.92 | Dragon's Pass |
| Harpy | 52 | Melee · Crush | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.6 | 880.47 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.6 | 1,006.42 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.4 | 741.94 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.2 | 780.47 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.3 | 875.83 | Crescent Lake |
| Gas Ball | 54 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.3 | 985.34 | Blackstone Basin |
| Willow Treant | 54 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.4 | 862.17 | Towering Divide |
| Green Dragon | 55 | Melee · Crush | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.3 | 885.26 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 678.73 | Murkwoods |
| SeaGullwing | 56 | Melee · Crush | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.4 | 924.24 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.007 | 0.007 – 0.007 | 0.006 – 0.009 | 0.5 | 789.06 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Crush | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.4 | 826.08 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 804.59 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 713.44 | Desert Plains |
| Stone Elemental | 60 | Melee · Stab | 0 | 0 – 0.008 | 0 – 0.01 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Stab | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.3 | 880.52 | Mausoleum |
| Phantasm Orb | 62 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 897.7 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.3 | 774.9 | Mausoleum |
| Sea Pegasus | 62 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 813.39 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.1 | 812.57 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.2 | 991.7 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 905.93 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 959 | Towering Divide |
| Blue Dragon | 65 | Melee · Crush | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 948.38 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 958.26 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Stab | 0 | 0 – 0.006 | 0 – 0.008 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 940.22 | Desert Plains |
| Young Black Dragon | 66 | Melee · Crush | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.2 | 908.85 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 833.34 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 802.29 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1,030.97 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 949.34 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.003 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 902.21 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0.1 | 862.83 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 943.86 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 864.96 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 1,072.33 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 869.97 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 917.2 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 874.09 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Crush | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 991.28 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1,090.45 | Windy Plains |
| Sand Sentinel | 77 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 941.22 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,135.72 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 915.66 | Dreary Barrens |
| Nightwing | 79 | Melee · Stab | 0 | 0 – 0.004 | 0 – 0.006 | — | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 895.18 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,000.59 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 926.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 0.2 | 1,076.84 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Stab | 0 | 0 – 0.005 | 0 – 0.007 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 967.96 | Moonscarred Crater |
| Zephyr | 81 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,158.06 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,116.59 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 942.89 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 985.77 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 969.55 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,157.17 | Windy Plains |
| Black Dragon | 85 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 953.4 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,190.36 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,078.15 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 959.75 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 949.38 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1,048.06 | Bloodlands |
| Emerald Dragon | 88 | Melee · Crush | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 958.43 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1,021.04 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,062.24 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1,028.89 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,034.74 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 964.42 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 927.57 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,005.55 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1,070.19 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0 | 978.12 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,072.67 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,188.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.001 | 0 – 0.002 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 919.23 | Storm Valley |
| Storm Elemental | 92 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 944.02 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 1,133.34 | Storm Valley |
| Storm Lynx | 92 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,056.38 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,057.25 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 860.28 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1,042.22 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Stab | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.001 | 0 – 0.002 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,061.4 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 911.84 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.002 | 0 – 0.002 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1,073.97 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,085.14 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 1,030.58 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 941.16 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Crush | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 649.44 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.155 | 0.153 – 0.168 | 0.129 – 0.208 | 210.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.151 | 0.149 – 0.164 | 0.125 – 0.211 | 204.2 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.169 | 0.167 – 0.184 | 0.139 – 0.236 | 229.2 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.135 | 0.134 – 0.143 | 0.112 – 0.164 | 91.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.144 | 0.142 – 0.152 | 0.119 – 0.175 | 97.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.13 | 0.129 – 0.137 | 0.108 – 0.156 | 70.5 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.129 | 0.128 – 0.136 | 0.107 – 0.153 | 58 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 22.2 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 27.7 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.046 | 0.045 – 0.048 | 0.038 – 0.053 | 20.6 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 3.6 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 0.034 | 0.034 – 0.036 | 0.028 – 0.04 | 11.6 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 0.052 | 0.051 – 0.054 | 0.043 – 0.061 | 20.1 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | 0.036 | 0.036 – 0.038 | 0.03 – 0.042 | 7.6 | 236.26 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.024 | 0.024 – 0.025 | 0.019 – 0.028 | 6.5 | 400.03 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 2.9 | 626.33 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 6.4 | 176.95 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 4.6 | 393.46 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Accurate | 0.013 | 0.013 – 0.013 | 0.011 – 0.015 | 1.2 | 359.11 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 1.1 | 708.55 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 2.9 | 401.02 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 3.7 | 491.76 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 1.9 | 466.39 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 1.2 | 831.3 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.8 | 573.71 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | 0.014 | 0.014 – 0.014 | 0.011 – 0.016 | 2.7 | 506.89 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.9 | 450.99 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 0 | 0 – 0.012 | 0 – 0.015 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.6 | 865.92 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.6 | 569.19 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 1.5 | 590.55 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.7 | 556.56 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.4 | 723.13 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.3 | 744.81 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.8 | 537.94 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.5 | 579.25 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.5 | 527.08 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.4 | 622.13 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.6 | 970.94 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 687.47 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.2 | 763.64 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 695.39 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.4 | 769.96 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.5 | 864.04 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | 0.006 | 0.006 – 0.007 | 0.005 – 0.008 | 0.5 | 580.04 | Toxic Bog |
| Oak Treant | 46 | Ranged · Long-Range | 0 | 0 – 0.004 | 0 – 0.006 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.3 | 581.82 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.2 | 641.98 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.3 | 857.09 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.2 | 821.49 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.3 | 656.13 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.2 | 697.46 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 895.37 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 723.62 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.2 | 881.95 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.2 | 1,008.15 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 752.11 | Murkwoods |
| Sea Pelican | 53 | Ranged · Long-Range | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 775.67 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.4 | 863.9 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.7 | 973.18 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Long-Range | 0 | 0 – 0.006 | 0 – 0.008 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 865.08 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 882.83 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.3 | 670.04 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 925.54 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 791.58 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 823.77 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.003 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 794.8 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 713.99 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Long-Range | 0 | 0 – 0.004 | 0 – 0.006 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 882.89 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 887.72 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 775.83 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 804.47 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 819.11 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 1,000.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.2 | 896.52 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 961.56 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 946.36 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 959.18 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 941.09 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 906.68 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0.1 | 835.12 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 794.98 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,033.07 | Desert Plains |
| Sea Drake | 70 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 951.46 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 904.21 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 855.31 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 944.45 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 857.64 | Glowing Depths |
| Sand Drake | 73 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,074.32 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 862.79 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 907.5 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 868.96 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 989.61 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1,091.16 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 931.74 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,128.08 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 908.92 | Dreary Barrens |
| Nightwing | 79 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 901.9 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 994.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 927.5 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,079.53 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.003 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Long-Range | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 959.12 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1,156.21 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1,124.55 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 943.32 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Long-Range | 0 | 0 – 0.001 | 0 – 0.002 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Long-Range | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 978.61 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 962.97 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1,150.24 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 952.09 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1,190.99 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,084.41 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 954.33 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 949.77 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,049.52 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 957.18 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,022.43 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,063.89 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,029.41 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 1,029.32 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 964.99 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 926.6 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 996.78 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,071.8 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 973.96 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Long-Range | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,069.79 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,188.86 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.002 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 918.11 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 939.25 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,139.24 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 1,055.11 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,057.76 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 860.59 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,043.56 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1,056.23 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 912.17 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Long-Range | 0 | 0 – 0.002 | 0 – 0.002 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,075.29 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 1,079.97 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,031.04 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 936.76 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 645.76 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.208 | 0.203 – 0.228 | 0.168 – 0.287 | 281 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.125 | 0.123 – 0.135 | 0.104 – 0.168 | 169.3 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Empowered | 0.133 | 0.132 – 0.144 | 0.111 – 0.193 | 180.4 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.195 | 0.193 – 0.207 | 0.162 – 0.24 | 132 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.095 | 0.094 – 0.101 | 0.079 – 0.115 | 64.1 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Empowered | 0.167 | 0.165 – 0.176 | 0.138 – 0.202 | 90.1 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Empowered | 0.078 | 0.077 – 0.082 | 0.064 – 0.093 | 35 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Empowered | 0.093 | 0.093 – 0.099 | 0.078 – 0.112 | 50.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Empowered | 0.096 | 0.095 – 0.101 | 0.079 – 0.112 | 37 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 8.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 4.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 0.076 | 0.076 – 0.08 | 0.063 – 0.089 | 25.9 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 10.1 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 2.9 | 236.38 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 2.4 | 409.73 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 1.2 | 621.12 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 0.062 | 0.061 – 0.065 | 0.051 – 0.072 | 11.2 | 172.51 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 8.4 | 385.18 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.4 | 358.45 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.5 | 703.98 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 1.3 | 400.65 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 1.6 | 491.53 | Slime Forest |
| Bug Swarm | 32 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.9 | 463.91 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.4 | 841.81 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.4 | 570.89 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 1.3 | 506.55 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 1.7 | 445.27 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0 | 0 – 0.006 | 0 – 0.008 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 1.2 | 856.52 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 1.4 | 569.8 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.8 | 600.62 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.2 | 555.87 | Misty Thicket |
| Siltspinner | 42 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.2 | 720.15 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.8 | 737.57 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.4 | 537.31 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.2 | 576.87 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.9 | 521.77 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.2 | 619.66 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0.2 | 969.93 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 685.45 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0.1 | 769.41 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 1.1 | 688.54 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 776.66 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.2 | 860.82 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.2 | 579.44 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0 | 0 – 0.013 | 0 – 0.017 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 579.58 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.6 | 642.78 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.7 | 849.53 | Crescent Lake |
| Plaguewing | 50 | Magic · Focused | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0.1 | 819.14 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.6 | 650.9 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.6 | 691.61 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.6 | 888.51 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.3 | 724.87 | Dragon's Pass |
| Harpy | 52 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 878.96 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 1,005 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.5 | 746.74 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 784.07 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.2 | 863.13 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0.2 | 972.67 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.4 | 858.81 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 887.72 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 669.45 | Murkwoods |
| SeaGullwing | 56 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 922.7 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.4 | 792.34 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 828.53 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 794.07 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.3 | 714.94 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 0 | 0 – 0.005 | 0 – 0.007 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.002 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.2 | 883.7 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 887.02 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0.1 | 773.98 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 803.84 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 815.68 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.2 | 996.08 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 895.84 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0.3 | 956.01 | Towering Divide |
| Blue Dragon | 65 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 947.42 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 957.32 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 939.33 | Desert Plains |
| Young Black Dragon | 66 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 907.84 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 831.25 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.1 | 794.44 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,028.49 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 946.79 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.006 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 904.94 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.001 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 854.74 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 945.54 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 857.08 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,075.03 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 862.23 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 910.11 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 865.98 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 992.88 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,089.45 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 934.29 | Sea of Sand |
| Wind Elemental | 78 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,123.75 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 905.08 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 898.38 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 990.56 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 926.22 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,079.72 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 961.49 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,159.68 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,120.38 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 944.11 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 980.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 962.46 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,149.73 | Windy Plains |
| Black Dragon | 85 | Magic · Focused | 0 | 0 – 0 | 0 – 0.001 | 0 | 952.75 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,189.52 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,081.14 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 953.91 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 950.53 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1,046.3 | Bloodlands |
| Emerald Dragon | 88 | Magic · Focused | 0 | 0 – 0 | 0 – 0.001 | 0 | 957.81 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1,019.38 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,060.26 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 1,028.23 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,028.89 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 963.58 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0 | 0 – 0 | 0 – 0 | 0 | 928.45 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 996.17 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,068.26 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 973.62 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,074.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 1,187.58 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Focused | 0 | 0 – 0 | 0 – 0.001 | 0 | 918.65 | Storm Valley |
| Storm Elemental | 92 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 936.5 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,136.16 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.001 | 0 – 0.001 | 0 – 0.001 | 0 | 1,057.59 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 1,056.51 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 861.18 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.003 | 0.002 – 0.003 | 0.002 – 0.003 | 0.1 | 1,040.62 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,053.24 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0 | 912.82 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.001 | 0 – 0.001 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.002 | 0.002 – 0.003 | 0.002 – 0.003 | 0 | 1,072.38 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,079.56 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Focused | 0.001 | 0 – 0.001 | 0 – 0.001 | 0 | 1,029.86 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 936.41 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0 – 0.001 | 0 | 645.49 | Kraken's Domain (dungeon) |

### Mốc 10

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.281 | 0.274 – 0.319 | 0.218 – 0.437 | 380.1 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.295 | 0.289 – 0.337 | 0.229 – 0.457 | 399.9 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Block | 0.243 | 0.236 – 0.272 | 0.196 – 0.422 | 328.5 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Block | 0.395 | 0.387 – 0.433 | 0.321 – 0.551 | 267.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Crush | 0.417 | 0.407 – 0.458 | 0.337 – 0.595 | 282 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.389 | 0.383 – 0.422 | 0.322 – 0.542 | 210.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Crush | 0.35 | 0.345 – 0.375 | 0.293 – 0.456 | 157.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Crush | 0.326 | 0.322 – 0.352 | 0.272 – 0.453 | 176.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.378 | 0.372 – 0.401 | 0.315 – 0.465 | 146.1 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Slash | 0.344 | 0.339 – 0.368 | 0.287 – 0.453 | 155 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 0.226 | 0.223 – 0.236 | 0.186 – 0.263 | 38.2 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.273 | 0.269 – 0.286 | 0.224 – 0.323 | 92.2 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.207 | 0.205 – 0.219 | 0.172 – 0.253 | 80 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Crush | 0.113 | 0.112 – 0.12 | 0.093 – 0.135 | 23.5 | 153.84 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Crush | 0.243 | 0.241 – 0.257 | 0.202 – 0.295 | 65.8 | 279.46 | Slime Forest |
| Bee | 23 | Melee · Slash | 0.204 | 0.203 – 0.216 | 0.169 – 0.244 | 39.5 | 432.5 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 0.361 | 0.357 – 0.378 | 0.3 – 0.423 | 65.2 | 63.13 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 0.205 | 0.203 – 0.217 | 0.171 – 0.245 | 55.4 | 230.02 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Crush | 0.039 | 0.038 – 0.04 | 0.032 – 0.045 | 3.5 | 315.6 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 0.156 | 0.155 – 0.164 | 0.129 – 0.183 | 22.3 | 576.44 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.104 | 0.103 – 0.109 | 0.085 – 0.122 | 15.6 | 360.78 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.103 | 0.102 – 0.108 | 0.085 – 0.12 | 19.8 | 436.55 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 0.146 | 0.145 – 0.154 | 0.121 – 0.174 | 32.9 | 367.68 | Green Mangroves |
| Giant Hornet | 33 | Melee · Crush | 0.148 | 0.147 – 0.155 | 0.122 – 0.174 | 17.5 | 732.82 | Stinging Nest |
| Carrion Crow | 36 | Melee · Slash | 0.14 | 0.139 – 0.147 | 0.115 – 0.164 | 15.8 | 507.2 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.08 | 0.08 – 0.084 | 0.066 – 0.094 | 15.5 | 470.39 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 0.138 | 0.136 – 0.144 | 0.113 – 0.161 | 14.9 | 356.35 | Murkwoods |
| Treant | 36 | Melee · Stab | 0 | 0 – 0.126 | 0 – 0.167 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 0.108 | 0.107 – 0.113 | 0.088 – 0.126 | 10.8 | 736.69 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 0.116 | 0.114 – 0.121 | 0.095 – 0.136 | 13.6 | 495.69 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 0.438 | 0.433 – 0.456 | 0.36 – 0.508 | 39.5 | 515.48 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.041 | 0.042 – 0.046 | 0.035 – 0.066 | 3.7 | 528.84 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 10 | 671.15 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 0.062 | 0.061 – 0.064 | 0.05 – 0.071 | 5.6 | 656.57 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.061 | 0.06 – 0.063 | 0.049 – 0.071 | 6.1 | 513.2 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 0.119 | 0.117 – 0.124 | 0.097 – 0.139 | 12.3 | 517.97 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 0.103 | 0.102 – 0.107 | 0.084 – 0.12 | 8.7 | 442.88 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 9.6 | 564.85 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Crush | 0.027 | 0.027 – 0.028 | 0.022 – 0.032 | 2.2 | 951.79 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 0.044 | 0.043 – 0.045 | 0.036 – 0.051 | 1.4 | 649.72 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Crush | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 4.1 | 721.15 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 0.068 | 0.066 – 0.07 | 0.055 – 0.078 | 6.5 | 613.88 | Green Mangroves |
| Sea Griffin | 45 | Melee · Crush | 0.101 | 0.1 – 0.106 | 0.083 – 0.118 | 7.6 | 726.85 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.074 | 0.077 – 0.084 | 0.064 – 0.119 | 8 | 805.59 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 3.6 | 559.13 | Toxic Bog |
| Oak Treant | 46 | Melee · Stab | 0 | 0 – 0.042 | 0 – 0.055 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Slash | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 6.8 | 526.8 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 0.082 | 0.081 – 0.086 | 0.067 – 0.096 | 5.9 | 586.51 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.044 | 0.045 – 0.049 | 0.038 – 0.062 | 4.2 | 770.04 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 0.075 | 0.073 – 0.078 | 0.061 – 0.087 | 4.8 | 775.72 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.055 | 0.057 – 0.062 | 0.048 – 0.084 | 4 | 586.18 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 4 | 618.58 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.052 | 0.054 – 0.059 | 0.045 – 0.078 | 4.3 | 816.03 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.048 | 0.046 – 0.049 | 0.039 – 0.055 | 2 | 666.86 | Dragon's Pass |
| Harpy | 52 | Melee · Slash | 0.083 | 0.082 – 0.086 | 0.068 – 0.097 | 5 | 828.71 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.054 | 0.054 – 0.057 | 0.044 – 0.063 | 5.3 | 957.35 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 4 | 678.68 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 1.2 | 731.04 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.027 | 0.028 – 0.03 | 0.023 – 0.04 | 2.1 | 856.5 | Crescent Lake |
| Gas Ball | 54 | Melee · Crush | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 2.5 | 966.01 | Blackstone Basin |
| Willow Treant | 54 | Melee · Stab | 0 | 0 – 0.02 | 0 – 0.027 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 2.5 | 792.58 | Towering Divide |
| Green Dragon | 55 | Melee · Crush | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1.8 | 853.44 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Crush | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 1 | 656.91 | Murkwoods |
| SeaGullwing | 56 | Melee · Slash | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 2.9 | 886.02 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.04 | 0.041 – 0.045 | 0.034 – 0.063 | 2.8 | 741.46 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Crush | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 2.5 | 795.37 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Stab | 0 | 0 – 0.021 | 0 – 0.027 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.9 | 792.66 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 1.6 | 671.22 | Desert Plains |
| Stone Elemental | 60 | Melee · Stab | 0 | 0 – 0.051 | 0 – 0.067 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0 | 0 – 0.043 | 0 – 0.056 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Stab | 0 | 0 – 0.012 | 0 – 0.016 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.036 | 0.037 – 0.04 | 0.031 – 0.049 | 1.6 | 836.75 | Mausoleum |
| Phantasm Orb | 62 | Melee · Crush | 0.012 | 0.012 – 0.013 | 0.01 – 0.015 | 0.5 | 885.35 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.043 | 0.043 – 0.047 | 0.037 – 0.057 | 1.9 | 748.75 | Mausoleum |
| Sea Pegasus | 62 | Melee · Crush | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0.6 | 802.43 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.5 | 775.92 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 1.4 | 945.73 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.019 | 0.019 – 0.021 | 0.017 – 0.025 | 0.8 | 893.93 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 1.3 | 900.2 | Towering Divide |
| Blue Dragon | 65 | Melee · Crush | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 1.1 | 923.34 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 1.5 | 932.15 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Stab | 0 | 0 – 0.033 | 0 – 0.043 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.038 | 0.037 – 0.039 | 0.031 – 0.044 | 1.4 | 914.58 | Desert Plains |
| Young Black Dragon | 66 | Melee · Crush | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 1.4 | 883.54 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.6 | 793.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.6 | 791.69 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.5 | 983.39 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 901.23 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Stab | 0 | 0 – 0.013 | 0 – 0.016 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 1 | 864.47 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.5 | 851.83 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.7 | 904.01 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.4 | 854.21 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.7 | 1,035.85 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.3 | 859.58 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Crush | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 908.91 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 865.02 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Crush | 0.02 | 0.019 – 0.021 | 0.016 – 0.023 | 0.4 | 971.39 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.9 | 1,066.18 | Windy Plains |
| Sand Sentinel | 77 | Melee · Crush | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 933.79 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.2 | 1,128.06 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Crush | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.2 | 907.24 | Dreary Barrens |
| Nightwing | 79 | Melee · Stab | 0 | 0 – 0.02 | 0 – 0.026 | — | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.024 | 0.023 – 0.024 | 0.019 – 0.027 | 0.7 | 862.43 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 993.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 910.52 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 0.058 | 0.057 – 0.06 | 0.047 – 0.068 | 1.1 | 1,062.19 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Stab | 0 | 0 – 0.024 | 0 – 0.031 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Crush | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 961.57 | Moonscarred Crater |
| Zephyr | 81 | Melee · Crush | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.3 | 1,138.27 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.4 | 1,080.12 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 916.01 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0 | 0 – 0.011 | 0 – 0.014 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0 | 980.45 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.3 | 962.76 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,150.5 | Windy Plains |
| Black Dragon | 85 | Melee · Crush | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 939.12 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 1,171.55 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.2 | 1,047.6 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 954.38 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0.2 | 924.24 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 1,015.79 | Bloodlands |
| Emerald Dragon | 88 | Melee · Crush | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.2 | 944.92 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 990.68 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 1,026.61 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 1,014.21 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1,029.29 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Slash | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 948.63 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Crush | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.1 | 916.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Crush | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,000.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 1,035.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.1 | 972.91 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 1,045.48 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.2 | 1,172.77 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Crush | 0.012 | 0.011 – 0.012 | 0.009 – 0.014 | 0.1 | 907.04 | Storm Valley |
| Storm Elemental | 92 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 937.58 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.011 | 0.011 – 0.011 | 0.009 – 0.012 | 0.2 | 1,105.72 | Storm Valley |
| Storm Lynx | 92 | Melee · Crush | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.2 | 1,041.98 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.2 | 1,043.24 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 840.46 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,012.37 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Stab | 0 | 0 – 0.014 | 0 – 0.018 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 1,056.69 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.1 | 889.78 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.006 | 0 – 0.008 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Stab | 0 | 0 – 0.011 | 0 – 0.014 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,044.99 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1,079.97 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.2 | 1,015.58 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 936.75 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Crush | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 646.08 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.237 | 0.231 – 0.264 | 0.191 – 0.359 | 321 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.245 | 0.238 – 0.274 | 0.197 – 0.38 | 331.4 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.261 | 0.253 – 0.295 | 0.206 – 0.409 | 353.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.291 | 0.286 – 0.313 | 0.242 – 0.378 | 196.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.317 | 0.311 – 0.34 | 0.262 – 0.408 | 214.2 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.312 | 0.307 – 0.331 | 0.26 – 0.386 | 168.9 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.345 | 0.34 – 0.367 | 0.289 – 0.429 | 155.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.16 | 0.158 – 0.169 | 0.132 – 0.194 | 86.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.275 | 0.27 – 0.289 | 0.228 – 0.328 | 106.4 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.18 | 0.178 – 0.191 | 0.149 – 0.219 | 81.3 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 0.147 | 0.145 – 0.153 | 0.121 – 0.171 | 24.8 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 0.15 | 0.149 – 0.158 | 0.125 – 0.178 | 50.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 0.208 | 0.205 – 0.22 | 0.172 – 0.254 | 80.3 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 0.186 | 0.184 – 0.195 | 0.153 – 0.217 | 38.8 | 133.31 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.124 | 0.123 – 0.131 | 0.103 – 0.146 | 33.6 | 299.58 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 15.4 | 468.45 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 0.173 | 0.171 – 0.181 | 0.142 – 0.202 | 31.2 | 75.21 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.098 | 0.097 – 0.103 | 0.081 – 0.114 | 26.4 | 266.27 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 6.4 | 291.42 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Accurate | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 7.2 | 609.11 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Accurate | 0.113 | 0.112 – 0.118 | 0.092 – 0.132 | 17 | 339.31 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | 0.11 | 0.109 – 0.115 | 0.09 – 0.128 | 21.2 | 410.57 | Slime Forest |
| Bug Swarm | 32 | Ranged · Accurate | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 11.2 | 389.57 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.068 | 0.068 – 0.071 | 0.056 – 0.08 | 8.1 | 755.06 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.052 | 0.052 – 0.055 | 0.043 – 0.061 | 5.9 | 527.27 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | 0.086 | 0.086 – 0.09 | 0.071 – 0.101 | 16.7 | 448.16 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.06 | 0.059 – 0.063 | 0.049 – 0.07 | 6.5 | 387.92 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 0 | 0 – 0.086 | 0 – 0.114 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 4.6 | 791.16 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Accurate | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 4.3 | 522.05 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 0.141 | 0.138 – 0.146 | 0.115 – 0.163 | 12.7 | 545.89 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | 0.048 | 0.049 – 0.054 | 0.041 – 0.072 | 4.3 | 508.32 | Misty Thicket |
| Siltspinner | 42 | Ranged · Accurate | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 3.4 | 692.03 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Accurate | 0.026 | 0.026 – 0.028 | 0.021 – 0.031 | 2.4 | 696.1 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Accurate | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 6.6 | 493.57 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Accurate | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 4.2 | 535.08 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 3.7 | 473.04 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Accurate | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 3.2 | 581.79 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 4.4 | 919.5 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Accurate | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.4 | 661.07 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 1.8 | 731.81 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Accurate | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 2.9 | 650.67 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.046 | 0.045 – 0.048 | 0.037 – 0.053 | 3.5 | 740.35 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | 0.028 | 0.029 – 0.031 | 0.024 – 0.039 | 3 | 827.49 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Accurate | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 4 | 541.85 | Toxic Bog |
| Oak Treant | 46 | Ranged · Long-Range | 0 | 0 – 0.036 | 0 – 0.048 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 2.5 | 540.46 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Accurate | 0.025 | 0.025 – 0.026 | 0.02 – 0.029 | 1.8 | 609.69 | Silted Oasis |
| Sailfish | 48 | Ranged · Accurate | 0.019 | 0.02 – 0.022 | 0.017 – 0.027 | 1.9 | 811.38 | Crescent Lake |
| Plaguewing | 50 | Ranged · Accurate | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 1.5 | 790.99 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.026 | 0.026 – 0.029 | 0.022 – 0.035 | 1.9 | 616.26 | Misty Thicket |
| Wolf | 50 | Ranged · Accurate | 0.023 | 0.022 – 0.024 | 0.019 – 0.027 | 1.7 | 650.22 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.025 | 0.025 – 0.027 | 0.021 – 0.033 | 2 | 856.16 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.03 | 0.03 – 0.031 | 0.025 – 0.035 | 1.3 | 686.06 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 1.8 | 846.88 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Accurate | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 1.5 | 978.03 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 1.7 | 709.99 | Murkwoods |
| Sea Pelican | 53 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.3 | 753.26 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | 0.032 | 0.033 – 0.035 | 0.027 – 0.045 | 2.5 | 833.96 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 5.1 | 941.36 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Long-Range | 0 | 0 – 0.042 | 0 – 0.055 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Accurate | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 1.1 | 827.17 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.8 | 862.12 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 1.9 | 640.39 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 1 | 902.35 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Accurate | 0.014 | 0.014 – 0.015 | 0.012 – 0.018 | 0.9 | 762.21 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 1.1 | 804.05 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Long-Range | 0 | 0 – 0.018 | 0 – 0.024 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Accurate | 0.029 | 0.028 – 0.03 | 0.024 – 0.034 | 1 | 774.17 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 1 | 686.34 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 0 | 0 – 0.033 | 0 – 0.043 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Long-Range | 0 | 0 – 0.018 | 0 – 0.024 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Long-Range | 0 | 0 – 0.027 | 0 – 0.036 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Accurate | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.5 | 856.57 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Long-Range | 0.024 | 0.025 – 0.027 | 0.021 – 0.031 | 1.1 | 861.57 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Accurate | 0.014 | 0.014 – 0.015 | 0.012 – 0.018 | 0.6 | 759.68 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 1.3 | 785.28 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.2 | 795.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.6 | 974.23 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | 0.023 | 0.023 – 0.025 | 0.019 – 0.029 | 1 | 876.13 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Accurate | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.6 | 930.94 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.5 | 930.34 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Accurate | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.4 | 943.13 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0 | 0 – 0.021 | 0 – 0.027 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Accurate | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.4 | 924.92 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.6 | 891.24 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Accurate | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.2 | 815.24 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Accurate | 0.02 | 0.02 – 0.021 | 0.016 – 0.024 | 0.7 | 777.89 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Accurate | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.2 | 1,008.84 | Desert Plains |
| Sea Drake | 70 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 927.28 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0 | 0 – 0.015 | 0 – 0.02 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Accurate | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.3 | 881.39 | Glowing Depths |
| Glowsquid | 72 | Ranged · Accurate | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.6 | 837.62 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.5 | 920.74 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Accurate | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.5 | 840.39 | Glowing Depths |
| Sand Drake | 73 | Ranged · Accurate | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.2 | 1,052.66 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Accurate | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 846.03 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | 0 | 0 – 0.008 | 0 – 0.011 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 896.35 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Accurate | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 855.35 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 976.9 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.6 | 1,075.64 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.3 | 921.51 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Accurate | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.4 | 1,113.47 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | 0 | 0 – 0.008 | 0 – 0.011 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.4 | 894.41 | Dreary Barrens |
| Nightwing | 79 | Ranged · Long-Range | 0 | 0 – 0.01 | 0 – 0.014 | — | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.3 | 883.07 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | 0.009 | 0.009 – 0.009 | 0.007 – 0.011 | 0.2 | 981.72 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 917.54 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,070.72 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 0 | 0 – 0.012 | 0 – 0.016 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 0.01 | 0.01 – 0.01 | 0.008 – 0.012 | 0.2 | 950.16 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.5 | 1,143.47 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 1,104.52 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0 | 0 – 0.009 | 0 – 0.011 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 928.05 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Long-Range | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 971.23 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Accurate | 0.011 | 0.011 – 0.012 | 0.01 – 0.014 | 0.3 | 950.28 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.2 | 1,137.27 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.006 | 0.005 – 0.006 | 0.005 – 0.007 | 0.1 | 943.4 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Accurate | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 1,179.59 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.1 | 1,066.71 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Accurate | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.1 | 944.11 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 935.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0.1 | 1,033.79 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 948.95 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1,007.75 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,046.92 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,020.61 | Bloodlands |
| Blood Summoner | 90 | Ranged · Accurate | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,019.02 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 955.99 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0 | 919.82 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 988.81 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Accurate | 0.004 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 1,055.35 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Accurate | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 965.04 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,058.58 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 1,179.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Long-Range | 0 | 0 – 0.006 | 0 – 0.007 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 910.52 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 926.29 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,123.77 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1,046.13 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,049.78 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 849.48 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 1,028.77 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0 | 0 – 0.009 | 0 – 0.011 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0 | 0 – 0.011 | 0 – 0.014 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1,046.86 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 899.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Long-Range | 0 | 0 – 0.005 | 0 – 0.007 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0 | 0 – 0.01 | 0 – 0.014 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Accurate | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0 | 1,061.32 | Drowned Abyss |
| Drowned One | 95 | Ranged · Accurate | 0.007 | 0.006 – 0.007 | 0.005 – 0.008 | 0.1 | 1,070.16 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.1 | 1,021.7 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Accurate | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 928.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0 | 641.36 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.241 | 0.234 – 0.267 | 0.194 – 0.348 | 326 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.188 | 0.184 – 0.204 | 0.153 – 0.263 | 253.7 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Empowered | 0.21 | 0.205 – 0.232 | 0.17 – 0.303 | 284.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.286 | 0.28 – 0.306 | 0.238 – 0.361 | 193.2 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.177 | 0.175 – 0.187 | 0.147 – 0.214 | 119.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Empowered | 0.28 | 0.275 – 0.297 | 0.233 – 0.341 | 151.5 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Empowered | 0.147 | 0.145 – 0.155 | 0.122 – 0.175 | 66.2 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Empowered | 0.173 | 0.171 – 0.183 | 0.143 – 0.211 | 93.9 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Empowered | 0.185 | 0.183 – 0.193 | 0.153 – 0.215 | 71.6 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.049 | 0.049 – 0.052 | 0.041 – 0.058 | 22.3 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 9.7 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 0.149 | 0.147 – 0.155 | 0.123 – 0.173 | 50.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.056 | 0.055 – 0.059 | 0.046 – 0.065 | 21.6 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 7.5 | 140.23 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 4.9 | 316.28 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 2.5 | 471.74 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 0.122 | 0.12 – 0.127 | 0.1 – 0.141 | 22 | 74.65 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 18.9 | 264.57 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 1 | 296.16 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 1.1 | 610.81 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 2.5 | 342.63 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 3.6 | 415.94 | Slime Forest |
| Bug Swarm | 32 | Magic · Focused | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 1.7 | 392.13 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.8 | 771.58 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.7 | 528.32 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 2.6 | 452.87 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 3.3 | 385.46 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0 | 0 – 0.011 | 0 – 0.015 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 2.4 | 786.48 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 2.9 | 524.86 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 1.5 | 562.65 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.6 | 508.54 | Misty Thicket |
| Siltspinner | 42 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.4 | 692.66 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 1.9 | 691.38 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.8 | 494.9 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.5 | 535.95 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 1.7 | 470.36 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.4 | 582.27 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.005 | 0.4 | 920.78 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 660.32 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 739.5 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 2.2 | 646.4 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.005 | 0.3 | 750.24 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.004 | 0.004 – 0.005 | 0.004 – 0.005 | 0.5 | 827.98 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.4 | 542.44 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0 | 0 – 0.025 | 0 – 0.032 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 540.33 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 1.2 | 612 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.017 | 0.017 – 0.019 | 0.015 – 0.021 | 1.7 | 806.18 | Crescent Lake |
| Plaguewing | 50 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.2 | 790.9 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 1.1 | 613.02 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 1.2 | 646.43 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.016 | 0.016 – 0.017 | 0.014 – 0.019 | 1.3 | 851.77 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.5 | 688.99 | Dragon's Pass |
| Harpy | 52 | Magic · Focused | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.2 | 846.42 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0.2 | 977.84 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.015 | 0.015 – 0.016 | 0.012 – 0.017 | 0.9 | 706.68 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.3 | 755.32 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.4 | 833.9 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.5 | 943.97 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.014 | 0.014 – 0.015 | 0.011 – 0.016 | 0.8 | 822.82 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 868.32 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.2 | 640.2 | Murkwoods |
| SeaGullwing | 56 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 901.4 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.9 | 764.07 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 810.27 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0 | 0 – 0.014 | 0 – 0.018 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.005 | 0.004 – 0.005 | 0.004 – 0.005 | 0.2 | 773.29 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.5 | 688.6 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.006 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 0 | 0 – 0.011 | 0 – 0.014 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.5 | 858.32 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 865.5 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.003 | 0.003 – 0.003 | 0.002 – 0.003 | 0.1 | 759.17 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 784.8 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 793.18 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.4 | 970.8 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0.1 | 875.37 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.011 | 0.011 – 0.012 | 0.009 – 0.013 | 0.5 | 926.89 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 935.33 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 942.56 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.003 | 0 – 0.004 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Focused | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 924.38 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 896.74 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.3 | 812.32 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.003 | 0.003 – 0.004 | 0.003 – 0.004 | 0.1 | 777.2 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 1,005.38 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 923.69 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0 | 0 – 0.012 | 0 – 0.015 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.3 | 882.91 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 836.84 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.2 | 923.05 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.003 – 0.004 | 0.1 | 839.56 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.008 | 0.008 – 0.009 | 0.007 – 0.009 | 0.2 | 1,054.12 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.003 | 0.003 – 0.003 | 0.002 – 0.004 | 0.1 | 845.12 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.01 | 0 – 0.013 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 895.61 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 854.58 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 980.84 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0.1 | 1,075.17 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0.1 | 920.77 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,112.65 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.01 | 0 – 0.013 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 893.65 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.008 | 0.008 – 0.008 | 0.006 – 0.009 | 0.2 | 880.47 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 980.85 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 916.98 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,071.13 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 949.35 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,147.9 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.2 | 1,101.37 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.009 | 0 – 0.012 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 929.63 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0 | 0 – 0.005 | 0 – 0.006 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 970.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.003 | 0.1 | 949.49 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,136.43 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 946.46 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,178.98 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1,064.22 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 943.36 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 936.93 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1,031.31 | Bloodlands |
| Emerald Dragon | 88 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 950.04 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 1,005.39 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,044.1 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,020.08 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,018.24 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 955.2 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 922 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.002 – 0.002 | 0 | 987.98 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 1,052.61 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.002 | 0.001 – 0.002 | 0.001 – 0.002 | 0 | 964.42 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0.1 | 1,059.74 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,179.24 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.007 | 0 – 0.009 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.004 | 0 – 0.005 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 913.01 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 927.88 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1,121.41 | Storm Valley |
| Storm Lynx | 92 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,047.27 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,049.08 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 850.65 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 1,026.51 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.003 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.003 | 0 – 0.003 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.002 | 0 | 1,046.14 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 900.7 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.009 | 0 – 0.011 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.002 | 0 – 0.002 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.003 | 0 – 0.003 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.005 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 1,059.07 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 1,069.41 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Focused | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 1,021.03 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.002 | 0.002 – 0.002 | 0.001 – 0.002 | 0 | 927.75 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.001 | 0.001 – 0.001 | 0.001 – 0.001 | 0 | 640.97 | Kraken's Domain (dungeon) |

### Mốc 20

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.323 | 0.312 – 0.37 | 0.246 – 0.595 | 437.6 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.334 | 0.321 – 0.386 | 0.253 – 0.628 | 452.3 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.304 | 0.296 – 0.348 | 0.234 – 0.522 | 411.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Block | 0.496 | 0.48 – 0.555 | 0.398 – 0.754 | 335.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.521 | 0.505 – 0.582 | 0.412 – 0.733 | 352.3 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.535 | 0.524 – 0.592 | 0.432 – 0.769 | 289.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Crush | 0.499 | 0.492 – 0.541 | 0.411 – 0.7 | 225.1 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Crush | 0.501 | 0.49 – 0.55 | 0.407 – 0.709 | 271.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.561 | 0.552 – 0.607 | 0.463 – 0.754 | 217 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Block | 0.538 | 0.529 – 0.585 | 0.441 – 0.762 | 242.8 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 0.526 | 0.517 – 0.549 | 0.434 – 0.619 | 89 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.53 | 0.52 – 0.563 | 0.441 – 0.653 | 179.2 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.405 | 0.4 – 0.435 | 0.339 – 0.536 | 156.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Crush | 0.256 | 0.254 – 0.272 | 0.214 – 0.312 | 53.3 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Crush | 0.515 | 0.508 – 0.549 | 0.428 – 0.648 | 139.4 | 0 | Slime Forest |
| Bee | 23 | Melee · Slash | 0.456 | 0.45 – 0.483 | 0.376 – 0.554 | 88.1 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 0.66 | 0.651 – 0.699 | 0.548 – 0.797 | 119.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 0.453 | 0.449 – 0.481 | 0.378 – 0.56 | 122.6 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Crush | 0.117 | 0.115 – 0.122 | 0.096 – 0.136 | 10.5 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 0.368 | 0.365 – 0.389 | 0.305 – 0.437 | 52.4 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.247 | 0.246 – 0.261 | 0.205 – 0.294 | 37.2 | 0.09 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.234 | 0.233 – 0.248 | 0.195 – 0.282 | 45.2 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 0.333 | 0.329 – 0.352 | 0.276 – 0.407 | 75.1 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Crush | 0.357 | 0.355 – 0.378 | 0.296 – 0.426 | 42 | 15.53 | Stinging Nest |
| Carrion Crow | 36 | Melee · Slash | 0.344 | 0.341 – 0.362 | 0.285 – 0.404 | 38.8 | 23.49 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.191 | 0.19 – 0.202 | 0.159 – 0.229 | 36.9 | 22.15 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 0.338 | 0.336 – 0.356 | 0.28 – 0.4 | 36.6 | 1.05 | Murkwoods |
| Treant | 36 | Melee · Crush | 0.024 | 0.027 – 0.433 | 0.022 – 0.565 | 2.6 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 0.274 | 0.272 – 0.288 | 0.227 – 0.32 | 27.5 | 79.09 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 0.287 | 0.285 – 0.303 | 0.238 – 0.34 | 33.8 | 66.63 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 0.775 | 0.764 – 0.807 | 0.642 – 0.9 | 69.9 | 124.19 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.088 | 0.092 – 0.102 | 0.076 – 0.173 | 8 | 56.69 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 0.308 | 0.305 – 0.323 | 0.254 – 0.359 | 26 | 200.74 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 0.17 | 0.167 – 0.177 | 0.139 – 0.197 | 15.3 | 127.09 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.158 | 0.156 – 0.165 | 0.13 – 0.185 | 15.8 | 70.49 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 0.304 | 0.301 – 0.319 | 0.25 – 0.356 | 31.6 | 36.44 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 0.273 | 0.27 – 0.285 | 0.224 – 0.319 | 23.1 | 23.22 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 0.279 | 0.277 – 0.293 | 0.231 – 0.326 | 25.2 | 68.55 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Crush | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 5.9 | 286.88 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 0.146 | 0.143 – 0.152 | 0.119 – 0.17 | 4.8 | 174.01 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Crush | 0.219 | 0.216 – 0.229 | 0.179 – 0.255 | 11.2 | 191.52 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 0.183 | 0.18 – 0.191 | 0.149 – 0.213 | 17.7 | 130.49 | Green Mangroves |
| Sea Griffin | 45 | Melee · Crush | 0.263 | 0.261 – 0.276 | 0.216 – 0.307 | 19.7 | 245.07 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.158 | 0.165 – 0.183 | 0.136 – 0.299 | 17.1 | 237.6 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.122 | 0.12 – 0.127 | 0.099 – 0.142 | 9.4 | 112.73 | Toxic Bog |
| Oak Treant | 46 | Melee · Stab | 0 | 0 – 0.115 | 0 – 0.153 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Slash | 0.259 | 0.256 – 0.27 | 0.212 – 0.301 | 18.5 | 47.45 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 0.226 | 0.223 – 0.236 | 0.185 – 0.263 | 16.1 | 202.16 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.105 | 0.108 – 0.119 | 0.09 – 0.171 | 10.1 | 222.91 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 0.204 | 0.202 – 0.213 | 0.167 – 0.238 | 13.2 | 235.36 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.127 | 0.132 – 0.146 | 0.11 – 0.229 | 9.3 | 140.31 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 0.153 | 0.15 – 0.159 | 0.124 – 0.177 | 11.5 | 107.21 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.119 | 0.124 – 0.137 | 0.102 – 0.215 | 9.8 | 313.59 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.136 | 0.133 – 0.141 | 0.111 – 0.158 | 5.7 | 194.42 | Dragon's Pass |
| Harpy | 52 | Melee · Slash | 0.223 | 0.221 – 0.233 | 0.182 – 0.261 | 13.4 | 243.59 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.143 | 0.142 – 0.15 | 0.118 – 0.168 | 13.9 | 384.07 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 0.189 | 0.186 – 0.197 | 0.154 – 0.22 | 11.1 | 176.6 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.05 | 0.05 – 0.053 | 0.041 – 0.059 | 3.4 | 332.52 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.061 | 0.063 – 0.071 | 0.053 – 0.112 | 4.7 | 383.98 | Crescent Lake |
| Gas Ball | 54 | Melee · Crush | 0.048 | 0.048 – 0.051 | 0.04 – 0.057 | 6.5 | 471.34 | Blackstone Basin |
| Willow Treant | 54 | Melee · Stab | 0 | 0 – 0.061 | 0 – 0.08 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 0.126 | 0.124 – 0.131 | 0.103 – 0.146 | 7.3 | 274.75 | Towering Divide |
| Green Dragon | 55 | Melee · Crush | 0.146 | 0.144 – 0.152 | 0.119 – 0.169 | 5.3 | 391.98 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Crush | 0.052 | 0.052 – 0.055 | 0.043 – 0.061 | 2.8 | 223.08 | Murkwoods |
| SeaGullwing | 56 | Melee · Slash | 0.144 | 0.142 – 0.15 | 0.117 – 0.167 | 8.1 | 411.82 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.091 | 0.094 – 0.105 | 0.078 – 0.175 | 6.3 | 323.34 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Crush | 0.154 | 0.152 – 0.161 | 0.126 – 0.179 | 7.3 | 376.43 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Stab | 0 | 0 – 0.061 | 0 – 0.081 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 2.7 | 452.52 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.104 | 0.102 – 0.108 | 0.084 – 0.12 | 4.6 | 257.33 | Desert Plains |
| Stone Elemental | 60 | Melee · Stab | 0 | 0 – 0.152 | 0 – 0.2 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0 | 0 – 0.128 | 0 – 0.169 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Stab | 0 | 0 – 0.039 | 0 – 0.051 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.092 | 0.095 – 0.104 | 0.079 – 0.144 | 4.1 | 442.41 | Mausoleum |
| Phantasm Orb | 62 | Melee · Crush | 0.03 | 0.031 – 0.034 | 0.026 – 0.045 | 1.3 | 514.42 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.107 | 0.11 – 0.121 | 0.092 – 0.168 | 4.7 | 393.9 | Mausoleum |
| Sea Pegasus | 62 | Melee · Crush | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 1.9 | 472.22 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.074 | 0.072 – 0.076 | 0.06 – 0.086 | 1.8 | 344.77 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 4.2 | 509.17 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.05 | 0.051 – 0.056 | 0.043 – 0.076 | 2.1 | 531.03 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.089 | 0.088 – 0.093 | 0.073 – 0.104 | 4 | 423.03 | Towering Divide |
| Blue Dragon | 65 | Melee · Crush | 0.104 | 0.102 – 0.108 | 0.084 – 0.12 | 3.3 | 520.45 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.115 | 0.113 – 0.12 | 0.094 – 0.134 | 4.5 | 537.15 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Stab | 0 | 0 – 0.105 | 0 – 0.138 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.114 | 0.112 – 0.119 | 0.093 – 0.132 | 4.2 | 508.31 | Desert Plains |
| Young Black Dragon | 66 | Melee · Crush | 0.117 | 0.115 – 0.122 | 0.095 – 0.136 | 4.3 | 533.81 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 2 | 455.79 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.056 | 0.054 – 0.058 | 0.045 – 0.064 | 1.9 | 459.42 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.056 | 0.055 – 0.058 | 0.046 – 0.065 | 1.8 | 556.36 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.8 | 505.13 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Stab | 0 | 0 – 0.041 | 0 – 0.054 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.096 | 0.094 – 0.1 | 0.078 – 0.112 | 3.1 | 491.98 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 1.6 | 500.04 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.077 | 0.076 – 0.08 | 0.063 – 0.09 | 2.2 | 525.22 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 1.3 | 504.27 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.072 | 0.071 – 0.075 | 0.059 – 0.084 | 2.1 | 659.54 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.043 | 0.042 – 0.044 | 0.035 – 0.049 | 0.9 | 515.32 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.022 | 0 – 0.029 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Crush | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.6 | 600.4 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.2 | 523.02 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Crush | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 1.4 | 615.59 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 2.8 | 639.64 | Windy Plains |
| Sand Sentinel | 77 | Melee · Crush | 0.015 | 0.015 – 0.017 | 0.013 – 0.021 | 0.4 | 645.17 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.5 | 825.63 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.023 | 0 – 0.03 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Crush | 0.018 | 0.018 – 0.019 | 0.015 – 0.024 | 0.5 | 600.1 | Dreary Barrens |
| Nightwing | 79 | Melee · Crush | 0.002 | 0.002 – 0.096 | 0.002 – 0.126 | 0.1 | 558.3 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.076 | 0.075 – 0.08 | 0.062 – 0.089 | 2.4 | 532.39 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Crush | 0.015 | 0.015 – 0.015 | 0.012 – 0.017 | 0.3 | 717.45 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.06 | 0.059 – 0.062 | 0.049 – 0.069 | 1.1 | 628.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 0.205 | 0.201 – 0.212 | 0.167 – 0.238 | 3.7 | 747.88 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Stab | 0 | 0 – 0.08 | 0 – 0.105 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Crush | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 416.24 | Moonscarred Crater |
| Zephyr | 81 | Melee · Crush | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 0.9 | 772.43 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 1.5 | 750.03 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.025 | 0 – 0.033 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.8 | 656.91 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0 | 0 – 0.031 | 0 – 0.041 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Crush | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.1 | 733.7 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.029 | 0.029 – 0.032 | 0.025 – 0.038 | 0.8 | 702.05 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Crush | 0.01 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 869.42 | Windy Plains |
| Black Dragon | 85 | Melee · Crush | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.9 | 683.45 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.7 | 839.07 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.8 | 691.34 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.023 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 725.33 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.034 | 0.033 – 0.035 | 0.028 – 0.04 | 0.6 | 672.76 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.4 | 710.96 | Bloodlands |
| Emerald Dragon | 88 | Melee · Crush | 0.041 | 0.04 – 0.042 | 0.033 – 0.047 | 0.6 | 695.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0.3 | 708.96 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.5 | 733.6 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.6 | 746.88 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.3 | 788.27 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Slash | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 0.8 | 704.21 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Crush | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.1 | 678.01 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Crush | 0.013 | 0.012 – 0.013 | 0.01 – 0.015 | 0.2 | 775.31 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.029 | 0.028 – 0.03 | 0.023 – 0.034 | 0.5 | 749.96 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 0.2 | 722.89 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 0.6 | 777.44 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.8 | 902.87 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.013 | 0 – 0.017 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.01 | 0 – 0.013 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Crush | 0.035 | 0.034 – 0.036 | 0.029 – 0.041 | 0.2 | 661.9 | Storm Valley |
| Storm Elemental | 92 | Melee · Crush | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.2 | 658.83 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 0.7 | 795.94 | Storm Valley |
| Storm Lynx | 92 | Melee · Crush | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.8 | 755.05 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 0.7 | 803.28 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.5 | 645.25 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.5 | 707.19 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Stab | 0 | 0 – 0.05 | 0 – 0.066 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.014 | 0 – 0.018 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Crush | 0.01 | 0.01 – 0.01 | 0.008 – 0.011 | 0.2 | 842.17 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.3 | 645.45 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.022 | 0 – 0.029 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Stab | 0 | 0 – 0.037 | 0 – 0.049 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.013 | 0 – 0.016 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.2 | 767.17 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 841.13 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 0.037 | 0.036 – 0.038 | 0.03 – 0.043 | 0.5 | 707.71 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.2 | 730.45 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Crush | 0.007 | 0.007 – 0.007 | 0.005 – 0.008 | 0 | 478.31 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.288 | 0.281 – 0.326 | 0.223 – 0.489 | 389.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.294 | 0.288 – 0.335 | 0.229 – 0.521 | 398.5 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.303 | 0.295 – 0.344 | 0.233 – 0.561 | 409.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.401 | 0.392 – 0.439 | 0.325 – 0.556 | 271.2 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.428 | 0.419 – 0.473 | 0.345 – 0.596 | 289.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.435 | 0.428 – 0.471 | 0.358 – 0.578 | 235.7 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.507 | 0.499 – 0.547 | 0.417 – 0.664 | 228.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Powerful | 0.348 | 0.343 – 0.376 | 0.29 – 0.478 | 188.6 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.45 | 0.442 – 0.479 | 0.376 – 0.556 | 173.9 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.35 | 0.345 – 0.375 | 0.292 – 0.462 | 157.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 0.378 | 0.373 – 0.394 | 0.314 – 0.441 | 64 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Powerful | 0.373 | 0.37 – 0.397 | 0.311 – 0.46 | 126.3 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Powerful | 0.431 | 0.425 – 0.463 | 0.359 – 0.569 | 166.6 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 0.41 | 0.404 – 0.431 | 0.338 – 0.489 | 85.4 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.28 | 0.277 – 0.294 | 0.232 – 0.335 | 75.7 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.184 | 0.183 – 0.194 | 0.152 – 0.22 | 35.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 0.394 | 0.389 – 0.413 | 0.327 – 0.462 | 71.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.227 | 0.225 – 0.24 | 0.189 – 0.271 | 61.3 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 0.211 | 0.208 – 0.22 | 0.172 – 0.245 | 19 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 0.151 | 0.15 – 0.159 | 0.125 – 0.179 | 21.6 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 0.314 | 0.312 – 0.332 | 0.26 – 0.373 | 47.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 0.304 | 0.302 – 0.322 | 0.253 – 0.364 | 58.8 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 0.145 | 0.144 – 0.153 | 0.12 – 0.173 | 32.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.171 | 0.169 – 0.179 | 0.141 – 0.2 | 20.1 | 31.21 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.133 | 0.131 – 0.139 | 0.109 – 0.155 | 14.9 | 37.51 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 0.252 | 0.25 – 0.267 | 0.209 – 0.299 | 48.7 | 4.57 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.156 | 0.154 – 0.163 | 0.128 – 0.181 | 16.9 | 4.31 | Murkwoods |
| Treant | 36 | Ranged · Powerful | 0 | 0 – 0.17 | 0 – 0.225 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.12 | 0.118 – 0.125 | 0.098 – 0.14 | 12 | 114.28 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 0.143 | 0.141 – 0.15 | 0.118 – 0.168 | 16.9 | 86.64 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 0.366 | 0.362 – 0.38 | 0.301 – 0.425 | 33.1 | 147.2 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.121 | 0.126 – 0.14 | 0.104 – 0.23 | 10.9 | 26.54 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 0.129 | 0.127 – 0.134 | 0.105 – 0.15 | 10.9 | 227.38 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 0.098 | 0.097 – 0.103 | 0.08 – 0.115 | 8.9 | 177.27 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 0.211 | 0.209 – 0.221 | 0.174 – 0.247 | 21.2 | 36.2 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 0.125 | 0.124 – 0.131 | 0.103 – 0.147 | 13 | 51.85 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.119 | 0.117 – 0.124 | 0.097 – 0.138 | 10 | 35.93 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 0.116 | 0.114 – 0.121 | 0.095 – 0.135 | 10.4 | 89.37 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Accurate | 0.141 | 0.139 – 0.147 | 0.115 – 0.164 | 11.5 | 207.4 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 0.056 | 0.055 – 0.058 | 0.046 – 0.065 | 1.9 | 194.5 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.097 | 0.096 – 0.102 | 0.079 – 0.113 | 5 | 214.99 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 0.109 | 0.107 – 0.114 | 0.089 – 0.127 | 10.5 | 177.97 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.123 | 0.121 – 0.128 | 0.1 – 0.143 | 9.2 | 268.52 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.072 | 0.075 – 0.083 | 0.062 – 0.123 | 7.8 | 266.61 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 0.17 | 0.168 – 0.178 | 0.14 – 0.199 | 13.2 | 70.51 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0 | 0 – 0.147 | 0 – 0.195 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.095 | 0.093 – 0.099 | 0.077 – 0.11 | 6.8 | 62.22 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 0.107 | 0.106 – 0.112 | 0.087 – 0.125 | 7.6 | 224.75 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.061 | 0.063 – 0.07 | 0.052 – 0.101 | 5.9 | 280.4 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 0.079 | 0.078 – 0.082 | 0.064 – 0.092 | 5.1 | 260.28 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.063 | 0.065 – 0.071 | 0.054 – 0.097 | 4.6 | 165.8 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 0.089 | 0.088 – 0.093 | 0.073 – 0.104 | 6.7 | 147.33 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.059 | 0.061 – 0.067 | 0.051 – 0.091 | 4.8 | 357.37 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 3.7 | 219.03 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.082 | 0.081 – 0.085 | 0.067 – 0.095 | 4.9 | 270.1 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.054 | 0.054 – 0.057 | 0.044 – 0.063 | 5.3 | 418.47 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 4.8 | 205.13 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 1.6 | 360.43 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.089 | 0.092 – 0.102 | 0.076 – 0.155 | 6.9 | 318.66 | Crescent Lake |
| Gas Ball | 54 | Ranged · Accurate | 0.099 | 0.098 – 0.104 | 0.081 – 0.116 | 13.4 | 392.11 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0 | 0 – 0.157 | 0 – 0.207 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 4.2 | 326.07 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.064 | 0.063 – 0.067 | 0.052 – 0.074 | 2.4 | 415.36 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Accurate | 0.104 | 0.102 – 0.108 | 0.084 – 0.12 | 5.5 | 178.59 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 2.8 | 439.37 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.051 | 0.052 – 0.058 | 0.043 – 0.083 | 3.5 | 350.62 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.068 | 0.067 – 0.071 | 0.056 – 0.079 | 3.2 | 398.17 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0 | 0 – 0.082 | 0 – 0.109 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 0.113 | 0.111 – 0.118 | 0.092 – 0.132 | 3.8 | 388.45 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 3 | 277.59 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | 0 | 0 – 0.074 | 0 – 0.097 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0 | 0 – 0.079 | 0 – 0.104 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 0 | 0 – 0.113 | 0 – 0.149 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.048 | 0.049 – 0.053 | 0.041 – 0.067 | 2.1 | 469.61 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.063 | 0.065 – 0.07 | 0.054 – 0.09 | 2.8 | 449.19 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.045 | 0.047 – 0.051 | 0.039 – 0.066 | 2 | 414.28 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Accurate | 0.082 | 0.081 – 0.086 | 0.067 – 0.096 | 3.7 | 415.38 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.7 | 373.38 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.043 | 0.043 – 0.045 | 0.035 – 0.051 | 1.7 | 547.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.072 | 0.075 – 0.081 | 0.062 – 0.108 | 3 | 467.62 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 2.3 | 481.27 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.045 | 0.044 – 0.046 | 0.036 – 0.052 | 1.4 | 540.55 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 1.7 | 559.06 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | 0 | 0 – 0.048 | 0 – 0.064 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 1.6 | 529.96 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.051 | 0.05 – 0.053 | 0.041 – 0.059 | 1.9 | 552.47 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 1.1 | 500.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 0.082 | 0.08 – 0.085 | 0.067 – 0.095 | 2.8 | 408.72 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 1 | 610.16 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.4 | 557.78 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | 0 | 0 – 0.036 | 0 – 0.047 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 1.5 | 515.45 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 0.075 | 0.073 – 0.077 | 0.061 – 0.086 | 2.3 | 447.13 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 1.5 | 552.21 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 0.07 | 0.069 – 0.073 | 0.057 – 0.081 | 1.9 | 453.34 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 1 | 684.43 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 0.063 | 0.062 – 0.065 | 0.051 – 0.073 | 1.4 | 463.36 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.02 | 0 – 0.026 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | 0.044 | 0.043 – 0.045 | 0.036 – 0.051 | 1.2 | 550.98 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.3 | 480.22 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.6 | 631.58 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.056 | 0.055 – 0.058 | 0.046 – 0.066 | 1.9 | 659.52 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | 0.034 | 0.034 – 0.037 | 0.029 – 0.044 | 1 | 599.44 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 1.6 | 767.98 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.02 | 0 – 0.026 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.038 | 0.039 – 0.042 | 0.033 – 0.05 | 1.1 | 553.23 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0 | 0 – 0.047 | 0 – 0.062 | — | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.031 | 0.031 – 0.032 | 0.025 – 0.036 | 1 | 560.59 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | 0.032 | 0.031 – 0.033 | 0.026 – 0.037 | 0.6 | 671.4 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.022 | 0.021 – 0.023 | 0.018 – 0.025 | 0.4 | 642.42 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.4 | 765.91 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | 0 | 0 – 0.031 | 0 – 0.041 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 0.031 | 0.031 – 0.033 | 0.026 – 0.037 | 0.6 | 200.36 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.073 | 0.071 – 0.076 | 0.059 – 0.085 | 1.6 | 788.56 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.6 | 785.68 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | 0 | 0 – 0.022 | 0 – 0.029 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.5 | 677.57 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0 | 0 – 0.018 | 0 – 0.024 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.02 | 0.019 – 0.021 | 0.017 – 0.023 | 0.2 | 695.24 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.044 | 0.044 – 0.048 | 0.038 – 0.058 | 1.2 | 654.25 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Accurate | 0.043 | 0.042 – 0.045 | 0.035 – 0.05 | 0.8 | 818.63 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.02 | 0.02 – 0.021 | 0.016 – 0.023 | 0.4 | 694.6 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 1 | 853.82 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 719.79 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.6 | 683.56 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.022 | 0.022 – 0.023 | 0.018 – 0.025 | 0.4 | 692.32 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.2 | 751.32 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 706.64 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.013 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 747.3 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.018 | 0.017 – 0.018 | 0.014 – 0.021 | 0.3 | 777.03 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.2 | 760.9 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.4 | 745.69 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.3 | 718.48 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.013 | 0.013 – 0.013 | 0.01 – 0.015 | 0.1 | 688.89 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Accurate | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.4 | 733.39 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.016 | 0.016 – 0.017 | 0.013 – 0.019 | 0.3 | 792.84 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.2 | 688.09 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.3 | 796.63 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 916.26 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.011 | 0 – 0.015 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | 0 | 0 – 0.009 | 0 – 0.011 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.1 | 671.82 | Storm Valley |
| Storm Elemental | 92 | Ranged · Accurate | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.4 | 622.29 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.015 | 0.014 – 0.015 | 0.012 – 0.017 | 0.3 | 823.47 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 766.69 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.2 | 817.03 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.019 | 0.019 – 0.02 | 0.016 – 0.022 | 0.3 | 661.58 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.3 | 743.9 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | 0 | 0 – 0.023 | 0 – 0.03 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | 0 | 0 – 0.031 | 0 – 0.041 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | 0.022 | 0.021 – 0.022 | 0.018 – 0.025 | 0.4 | 803.42 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.2 | 663 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | 0 | 0 – 0.019 | 0 – 0.025 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0 | 0 – 0.027 | 0 – 0.035 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | 0 | 0 – 0.028 | 0 – 0.037 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.012 | 0.012 – 0.012 | 0.01 – 0.014 | 0.1 | 805 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.3 | 800.82 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.012 | 0.011 – 0.012 | 0.01 – 0.014 | 0.1 | 720.97 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.3 | 695.83 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0 | 457.05 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.325 | 0.313 – 0.372 | 0.248 – 0.596 | 440.2 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.292 | 0.285 – 0.333 | 0.226 – 0.496 | 394.6 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.31 | 0.3 – 0.355 | 0.237 – 0.589 | 419.1 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.499 | 0.483 – 0.552 | 0.4 – 0.683 | 338 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.385 | 0.377 – 0.421 | 0.313 – 0.535 | 260.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Empowered | 0.515 | 0.503 – 0.566 | 0.417 – 0.711 | 278.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Empowered | 0.414 | 0.409 – 0.447 | 0.344 – 0.575 | 186.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Empowered | 0.503 | 0.492 – 0.552 | 0.408 – 0.715 | 272.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Empowered | 0.532 | 0.524 – 0.573 | 0.441 – 0.699 | 205.6 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.164 | 0.163 – 0.174 | 0.136 – 0.202 | 74.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 0.484 | 0.476 – 0.505 | 0.4 – 0.569 | 81.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 0.528 | 0.519 – 0.565 | 0.44 – 0.661 | 178.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.24 | 0.239 – 0.256 | 0.199 – 0.305 | 92.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.178 | 0.177 – 0.187 | 0.147 – 0.21 | 37.1 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.117 | 0.117 – 0.125 | 0.097 – 0.141 | 31.7 | 0 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.077 | 0.077 – 0.081 | 0.064 – 0.091 | 14.9 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 0.567 | 0.558 – 0.595 | 0.469 – 0.675 | 102.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 0.354 | 0.35 – 0.373 | 0.293 – 0.43 | 95.7 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.074 | 0.073 – 0.078 | 0.061 – 0.087 | 6.7 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.057 | 0.056 – 0.06 | 0.047 – 0.067 | 8.1 | 0.14 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.124 | 0.123 – 0.131 | 0.103 – 0.147 | 18.7 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.121 | 0.121 – 0.128 | 0.1 – 0.145 | 23.4 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Focused | 0.055 | 0.054 – 0.058 | 0.045 – 0.065 | 12.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.065 | 0.064 – 0.068 | 0.053 – 0.077 | 7.7 | 52.52 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.054 | 0.053 – 0.057 | 0.044 – 0.064 | 6.1 | 54.66 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.109 | 0.109 – 0.116 | 0.09 – 0.131 | 21.1 | 10.42 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 0.257 | 0.254 – 0.269 | 0.212 – 0.299 | 27.8 | 0.1 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0 | 0 – 0.112 | 0 – 0.148 | — | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 0.204 | 0.202 – 0.214 | 0.168 – 0.238 | 20.4 | 68.4 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 0.238 | 0.236 – 0.25 | 0.197 – 0.278 | 28.1 | 58.82 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 0.182 | 0.179 – 0.19 | 0.149 – 0.213 | 16.4 | 131.51 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.042 | 0.043 – 0.048 | 0.036 – 0.073 | 3.8 | 36.14 | Misty Thicket |
| Siltspinner | 42 | Magic · Focused | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 4.1 | 253.19 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.178 | 0.176 – 0.186 | 0.146 – 0.208 | 16.1 | 143.91 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.077 | 0.076 – 0.081 | 0.063 – 0.09 | 7.8 | 47.28 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 5 | 69.15 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 0.203 | 0.2 – 0.212 | 0.166 – 0.237 | 17.2 | 17.98 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Focused | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 4 | 109.84 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 4.4 | 227.01 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.7 | 216.32 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 1.5 | 243.3 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 0.217 | 0.215 – 0.228 | 0.179 – 0.254 | 21 | 147.05 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 3.5 | 298.19 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.03 | 0.031 – 0.034 | 0.026 – 0.047 | 3.2 | 295.52 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.057 | 0.057 – 0.06 | 0.047 – 0.067 | 4.4 | 84.25 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0 | 0 – 0.27 | 0 – 0.357 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Focused | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 2.8 | 79.09 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 0.18 | 0.178 – 0.188 | 0.147 – 0.21 | 12.8 | 207.53 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.106 | 0.11 – 0.122 | 0.091 – 0.18 | 10.2 | 250.63 | Crescent Lake |
| Plaguewing | 50 | Magic · Focused | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 1.8 | 284.66 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.104 | 0.107 – 0.118 | 0.089 – 0.169 | 7.6 | 139.46 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.159 | 0.156 – 0.165 | 0.129 – 0.184 | 11.9 | 118.12 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.096 | 0.1 – 0.11 | 0.083 – 0.159 | 7.9 | 329.05 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.123 | 0.122 – 0.129 | 0.1 – 0.144 | 5.1 | 192.6 | Dragon's Pass |
| Harpy | 52 | Magic · Focused | 0.033 | 0.033 – 0.034 | 0.027 – 0.038 | 2 | 297.4 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 1.8 | 452.06 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.142 | 0.14 – 0.148 | 0.116 – 0.165 | 8.4 | 176.51 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.042 | 0.041 – 0.043 | 0.034 – 0.048 | 2.8 | 339.64 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.031 | 0.032 – 0.036 | 0.027 – 0.053 | 2.4 | 323.88 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 4.2 | 407.11 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0 | 0 – 0.075 | 0 – 0.1 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.133 | 0.131 – 0.138 | 0.108 – 0.154 | 7.6 | 303.02 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.7 | 446.55 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 2.1 | 188.16 | Murkwoods |
| SeaGullwing | 56 | Magic · Focused | 0.019 | 0.018 – 0.019 | 0.015 – 0.022 | 1.1 | 468.37 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.079 | 0.082 – 0.091 | 0.068 – 0.141 | 5.5 | 327.74 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 1 | 425.96 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0 | 0 – 0.139 | 0 – 0.182 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 1.3 | 394.31 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.112 | 0.11 – 0.117 | 0.091 – 0.13 | 5 | 260.59 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0 | 0 – 0.044 | 0 – 0.058 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 0 | 0 – 0.11 | 0 – 0.145 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0 | 0 – 0.036 | 0 – 0.047 | — | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.078 | 0.081 – 0.087 | 0.067 – 0.116 | 3.5 | 450.71 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.023 | 0.024 – 0.026 | 0.02 – 0.034 | 1 | 456.29 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.017 | 0.017 – 0.019 | 0.015 – 0.023 | 0.8 | 435.1 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 1.4 | 420.44 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.055 | 0.054 – 0.057 | 0.044 – 0.063 | 1.4 | 344.66 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.079 | 0.077 – 0.082 | 0.064 – 0.092 | 3.1 | 522.37 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.024 | 0.025 – 0.027 | 0.021 – 0.035 | 1 | 473.12 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.095 | 0.093 – 0.099 | 0.077 – 0.111 | 4.3 | 455.97 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.013 | 0.013 – 0.014 | 0.011 – 0.015 | 0.4 | 567.94 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Focused | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.7 | 582.22 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.02 | 0 – 0.027 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Focused | 0.017 | 0.016 – 0.017 | 0.013 – 0.019 | 0.6 | 551.97 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.015 | 0.015 – 0.016 | 0.012 – 0.018 | 0.6 | 578.21 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.062 | 0.061 – 0.065 | 0.051 – 0.073 | 2.1 | 484.67 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.9 | 415.07 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.06 | 0.059 – 0.062 | 0.049 – 0.07 | 1.9 | 589.81 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.8 | 540.21 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0 | 0 – 0.076 | 0 – 0.1 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.078 | 0.076 – 0.081 | 0.063 – 0.091 | 2.5 | 500.55 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.7 | 453.24 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 2.1 | 537.64 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.6 | 458.5 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.068 | 0.067 – 0.071 | 0.055 – 0.079 | 2 | 671.02 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.02 | 0.019 – 0.02 | 0.016 – 0.023 | 0.4 | 469.47 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.042 | 0 – 0.056 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.5 | 556.77 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.1 | 486.78 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.008 | 0.008 – 0.008 | 0.007 – 0.009 | 0.2 | 654.01 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Focused | 0.01 | 0.01 – 0.011 | 0.008 – 0.012 | 0.3 | 681.47 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.013 | 0.013 – 0.014 | 0.011 – 0.017 | 0.4 | 602.59 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.3 | 770.43 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.058 | 0 – 0.076 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.015 | 0.3 | 557.03 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0 | 0 – 0.018 | 0 – 0.023 | — | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.057 | 0.056 – 0.059 | 0.046 – 0.066 | 1.7 | 545.71 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.011 | 0.011 – 0.011 | 0.009 – 0.013 | 0.2 | 673.84 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Focused | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 656.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 0.8 | 749.69 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0 | 0 – 0.017 | 0 – 0.023 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.015 | 0.2 | 300.24 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.2 | 813.13 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 1.1 | 772.76 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.064 | 0 – 0.085 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.038 | 0.037 – 0.04 | 0.031 – 0.044 | 0.7 | 670.54 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0 | 0 – 0.025 | 0 – 0.032 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 698.52 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.015 | 0.015 – 0.017 | 0.013 – 0.02 | 0.4 | 656.15 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.009 | 0.009 – 0.009 | 0.007 – 0.01 | 0.2 | 821.12 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 713.02 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Focused | 0.007 | 0.007 – 0.007 | 0.006 – 0.008 | 0.1 | 873.41 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.6 | 703.63 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 685.16 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.4 | 685.13 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.5 | 741.77 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 722.89 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.026 | 0.025 – 0.027 | 0.021 – 0.03 | 0.4 | 737.19 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.033 | 0.033 – 0.034 | 0.027 – 0.039 | 0.6 | 767.57 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Focused | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0.1 | 774.51 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.009 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 747.74 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Focused | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 732.45 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.004 | 0.004 – 0.004 | 0.003 – 0.004 | 0 | 702.53 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.009 | 0.009 – 0.01 | 0.008 – 0.011 | 0.1 | 732.93 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.5 | 785.11 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.006 | 0.006 – 0.007 | 0.005 – 0.007 | 0.1 | 690.45 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 0.5 | 792.37 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Focused | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 931.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.034 | 0 – 0.045 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.023 | 0 – 0.03 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 686.67 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.008 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 624.91 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.5 | 811.67 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.006 | 0.006 – 0.006 | 0.005 – 0.007 | 0.1 | 784.22 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Focused | 0.006 | 0.005 – 0.006 | 0.004 – 0.006 | 0.1 | 829.1 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 0.6 | 657.16 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.5 | 733.53 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.009 | 0 – 0.012 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.013 | 0 – 0.017 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.008 | 0.008 – 0.009 | 0.007 – 0.01 | 0.1 | 803.65 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.3 | 656.29 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.04 | 0 – 0.053 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.008 | 0 – 0.011 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.011 | 0 – 0.015 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.023 | 0.022 – 0.024 | 0.018 – 0.026 | 0.2 | 796.31 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 801.58 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Focused | 0.004 | 0.004 – 0.004 | 0.004 – 0.005 | 0.1 | 735.04 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.007 | 0.007 – 0.008 | 0.006 – 0.009 | 0.1 | 696.61 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.005 | 0.005 – 0.005 | 0.004 – 0.006 | 0 | 459.08 | Kraken's Domain (dungeon) |

### Mốc 30

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.325 | 0.312 – 0.371 | 0.248 – 0.844 | 440.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.333 | 0.319 – 0.382 | 0.252 – 0.912 | 450 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.312 | 0.3 – 0.355 | 0.238 – 0.751 | 422.2 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Block | 0.55 | 0.535 – 0.619 | 0.427 – 0.931 | 372 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Block | 0.576 | 0.558 – 0.651 | 0.447 – 0.986 | 389.7 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.65 | 0.63 – 0.728 | 0.514 – 0.952 | 352.1 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Crush | 0.624 | 0.609 – 0.686 | 0.504 – 0.903 | 281.3 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Slash | 0.59 | 0.575 – 0.654 | 0.476 – 0.866 | 319.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.695 | 0.68 – 0.762 | 0.564 – 0.998 | 268.9 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 0.692 | 0.675 – 0.765 | 0.559 – 1.021 | 311.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 0.787 | 0.775 – 0.834 | 0.652 – 0.951 | 133.1 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.745 | 0.731 – 0.81 | 0.608 – 1.012 | 252.1 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.569 | 0.561 – 0.617 | 0.469 – 0.799 | 220.1 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 0.475 | 0.47 – 0.501 | 0.394 – 0.582 | 98.9 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 0.777 | 0.764 – 0.838 | 0.644 – 1.006 | 210.4 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 0.762 | 0.751 – 0.813 | 0.634 – 0.96 | 147.3 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 0.895 | 0.88 – 0.951 | 0.748 – 1.105 | 161.6 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 0.685 | 0.673 – 0.736 | 0.57 – 0.885 | 185.4 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Stab | 0.251 | 0.248 – 0.263 | 0.207 – 0.293 | 22.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 0.683 | 0.675 – 0.721 | 0.566 – 0.824 | 97.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.453 | 0.449 – 0.48 | 0.377 – 0.547 | 68.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.423 | 0.419 – 0.45 | 0.351 – 0.525 | 81.8 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 0.585 | 0.579 – 0.625 | 0.486 – 0.748 | 132 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 0.737 | 0.724 – 0.77 | 0.608 – 0.87 | 86.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Stab | 0.676 | 0.668 – 0.71 | 0.56 – 0.8 | 76.3 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.361 | 0.357 – 0.382 | 0.3 – 0.44 | 69.8 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 0.659 | 0.651 – 0.69 | 0.546 – 0.773 | 71.3 | 0 | Murkwoods |
| Treant | 36 | Melee · Crush | 0.163 | 0.181 – 0.751 | 0.145 – 0.968 | 17.6 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 0.53 | 0.525 – 0.558 | 0.441 – 0.626 | 53.2 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 0.553 | 0.547 – 0.584 | 0.459 – 0.654 | 65.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 1.054 | 1.035 – 1.102 | 0.869 – 1.236 | 95.1 | 1.74 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.153 | 0.16 – 0.177 | 0.132 – 0.343 | 13.8 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 0.6 | 0.594 – 0.63 | 0.497 – 0.703 | 50.7 | 7.72 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 0.468 | 0.463 – 0.492 | 0.387 – 0.549 | 42.2 | 0.58 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.302 | 0.301 – 0.319 | 0.25 – 0.359 | 30.3 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 0.583 | 0.577 – 0.613 | 0.486 – 0.687 | 60.7 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 0.534 | 0.529 – 0.56 | 0.442 – 0.623 | 45.1 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 0.549 | 0.544 – 0.576 | 0.455 – 0.643 | 49.5 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 0.147 | 0.145 – 0.154 | 0.12 – 0.172 | 12.1 | 9.54 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 0.331 | 0.325 – 0.344 | 0.27 – 0.383 | 10.9 | 2.29 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Stab | 0.482 | 0.477 – 0.506 | 0.398 – 0.563 | 24.6 | 2.75 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 0.499 | 0.494 – 0.524 | 0.414 – 0.588 | 48.2 | 1.71 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 0.563 | 0.558 – 0.592 | 0.466 – 0.663 | 42.3 | 18.05 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.277 | 0.291 – 0.321 | 0.24 – 0.586 | 29.9 | 8.08 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.238 | 0.236 – 0.25 | 0.196 – 0.279 | 18.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 0.028 | 0.031 – 0.576 | 0.025 – 0.756 | 2.1 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Stab | 0.535 | 0.528 – 0.558 | 0.44 – 0.621 | 38.1 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 0.449 | 0.444 – 0.47 | 0.37 – 0.523 | 32 | 20.57 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.233 | 0.243 – 0.27 | 0.201 – 0.476 | 22.5 | 15.84 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 0.413 | 0.408 – 0.432 | 0.341 – 0.482 | 26.6 | 9.09 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.224 | 0.233 – 0.258 | 0.193 – 0.454 | 16.4 | 1.12 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 0.427 | 0.423 – 0.448 | 0.352 – 0.499 | 32.1 | 0.03 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.211 | 0.22 – 0.243 | 0.182 – 0.429 | 17.3 | 51.42 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.279 | 0.275 – 0.291 | 0.227 – 0.324 | 11.6 | 7.16 | Dragon's Pass |
| Harpy | 52 | Melee · Stab | 0.469 | 0.464 – 0.49 | 0.387 – 0.547 | 28.2 | 7.93 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.284 | 0.281 – 0.298 | 0.235 – 0.332 | 27.4 | 64.85 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 0.39 | 0.385 – 0.406 | 0.319 – 0.454 | 22.9 | 3.09 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.103 | 0.102 – 0.108 | 0.085 – 0.121 | 7 | 67.72 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.109 | 0.113 – 0.126 | 0.094 – 0.226 | 8.4 | 81.43 | Crescent Lake |
| Gas Ball | 54 | Melee · Stab | 0.096 | 0.096 – 0.102 | 0.08 – 0.115 | 13 | 109.6 | Blackstone Basin |
| Willow Treant | 54 | Melee · Stab | 0 | 0 – 0.18 | 0 – 0.239 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 0.365 | 0.36 – 0.381 | 0.3 – 0.426 | 21 | 39.85 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 0.338 | 0.333 – 0.352 | 0.275 – 0.392 | 12.3 | 80.48 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Stab | 0.111 | 0.109 – 0.116 | 0.09 – 0.129 | 5.9 | 14.04 | Murkwoods |
| SeaGullwing | 56 | Melee · Stab | 0.306 | 0.302 – 0.319 | 0.25 – 0.356 | 17.3 | 85.48 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.16 | 0.166 – 0.184 | 0.137 – 0.354 | 11.1 | 63.53 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 0.353 | 0.348 – 0.368 | 0.288 – 0.411 | 16.8 | 80.32 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Stab | 0 | 0 – 0.185 | 0 – 0.245 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.174 | 0.171 – 0.181 | 0.141 – 0.202 | 5.9 | 125.56 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.218 | 0.215 – 0.227 | 0.177 – 0.253 | 9.7 | 36.59 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 0.009 | 0.011 – 0.426 | 0.008 – 0.561 | 0.5 | 36.65 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Crush | 0.009 | 0.01 – 0.218 | 0.008 – 0.289 | 0.5 | 64.99 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.011 | 0.012 – 0.183 | 0.01 – 0.242 | 0.5 | 140.39 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.17 | 0.176 – 0.194 | 0.147 – 0.302 | 7.5 | 108.44 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.06 | 0.062 – 0.068 | 0.051 – 0.097 | 2.6 | 146.89 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.202 | 0.21 – 0.231 | 0.174 – 0.352 | 9 | 95.41 | Mausoleum |
| Sea Pegasus | 62 | Melee · Stab | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 4 | 137.99 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.172 | 0.169 – 0.178 | 0.14 – 0.2 | 4.2 | 70.25 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.228 | 0.225 – 0.237 | 0.186 – 0.265 | 9.1 | 128.93 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.093 | 0.096 – 0.106 | 0.08 – 0.16 | 3.9 | 156.88 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.272 | 0.268 – 0.284 | 0.222 – 0.316 | 12.3 | 100.88 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 0.247 | 0.243 – 0.257 | 0.201 – 0.286 | 7.9 | 139.36 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.246 | 0.242 – 0.257 | 0.2 – 0.286 | 9.5 | 148.6 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Stab | 0 | 0 – 0.328 | 0 – 0.434 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.244 | 0.241 – 0.255 | 0.199 – 0.284 | 8.9 | 132.94 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 0.272 | 0.268 – 0.284 | 0.222 – 0.317 | 10.1 | 165.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.185 | 0.182 – 0.193 | 0.151 – 0.215 | 6.3 | 146.86 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.121 | 0.119 – 0.126 | 0.098 – 0.141 | 4.1 | 131.27 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.178 | 0.175 – 0.185 | 0.145 – 0.207 | 5.6 | 172.22 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.117 | 0.114 – 0.121 | 0.095 – 0.135 | 2.6 | 155.28 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Stab | 0 | 0 – 0.131 | 0 – 0.172 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.209 | 0.205 – 0.217 | 0.17 – 0.243 | 6.8 | 136.28 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.112 | 0.11 – 0.117 | 0.091 – 0.13 | 3.5 | 145.24 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.168 | 0.166 – 0.175 | 0.137 – 0.195 | 4.9 | 151.34 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.107 | 0.104 – 0.111 | 0.087 – 0.124 | 3 | 148.42 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.16 | 0.157 – 0.166 | 0.13 – 0.186 | 4.8 | 259.76 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.097 | 0.095 – 0.1 | 0.079 – 0.112 | 2.1 | 154.57 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.079 | 0 – 0.103 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Stab | 0.046 | 0.045 – 0.048 | 0.038 – 0.054 | 1.3 | 240.9 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 0.4 | 160.22 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 0.167 | 0.164 – 0.174 | 0.136 – 0.194 | 3.5 | 216.35 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Stab | 0.184 | 0.182 – 0.192 | 0.15 – 0.214 | 6.2 | 193.94 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.032 | 0.032 – 0.035 | 0.027 – 0.046 | 0.9 | 316.39 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 1.2 | 483.93 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.079 | 0 – 0.103 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.037 | 0.038 – 0.041 | 0.032 – 0.054 | 1.1 | 244.55 | Dreary Barrens |
| Nightwing | 79 | Melee · Crush | 0.043 | 0.048 – 0.21 | 0.038 – 0.278 | 1.3 | 188.14 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.172 | 0.169 – 0.179 | 0.14 – 0.199 | 5.3 | 180.83 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Stab | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 0.6 | 406.3 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.139 | 0.136 – 0.143 | 0.113 – 0.161 | 2.5 | 314.91 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 0.476 | 0.466 – 0.493 | 0.387 – 0.551 | 8.6 | 397.35 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 0.019 | 0.021 – 0.239 | 0.017 – 0.314 | 0.6 | 253.81 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.03 | 0.031 – 0.033 | 0.026 – 0.039 | 0.6 | 78.35 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 0.103 | 0.101 – 0.106 | 0.083 – 0.119 | 2.2 | 367.46 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.152 | 0.149 – 0.157 | 0.123 – 0.176 | 3.4 | 404.67 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.085 | 0 – 0.111 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.095 | 0.093 – 0.099 | 0.077 – 0.111 | 1.8 | 380.55 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0 | 0 – 0.108 | 0 – 0.141 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.021 | 0.021 – 0.022 | 0.018 – 0.025 | 0.2 | 458.67 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.059 | 0.06 – 0.066 | 0.051 – 0.087 | 1.6 | 410.07 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Stab | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.4 | 557.47 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 0.123 | 0.121 – 0.128 | 0.1 – 0.143 | 2.2 | 403.19 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.087 | 0.085 – 0.09 | 0.071 – 0.101 | 1.5 | 471.58 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.098 | 0.096 – 0.102 | 0.08 – 0.114 | 1.8 | 306.48 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.9 | 469.47 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 1.3 | 404.48 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.091 | 0.089 – 0.095 | 0.074 – 0.106 | 1.4 | 421.51 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 1.7 | 422.51 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.084 | 0.083 – 0.087 | 0.069 – 0.098 | 1.2 | 441.37 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.107 | 0.105 – 0.111 | 0.087 – 0.125 | 1.9 | 459.29 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 1.4 | 454.47 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.045 | 0.044 – 0.047 | 0.037 – 0.053 | 0.6 | 519.67 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Stab | 0.122 | 0.12 – 0.127 | 0.1 – 0.142 | 2 | 439.99 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 0.3 | 416.51 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Stab | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.5 | 526.77 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.101 | 0.099 – 0.104 | 0.082 – 0.117 | 1.6 | 484.94 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.073 | 0.071 – 0.075 | 0.059 – 0.084 | 0.5 | 442.22 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.096 | 0.094 – 0.1 | 0.078 – 0.112 | 1.5 | 495.58 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 1.9 | 609.21 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.046 | 0 – 0.061 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.034 | 0 – 0.044 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 0.093 | 0.091 – 0.096 | 0.076 – 0.108 | 0.6 | 393.02 | Storm Valley |
| Storm Elemental | 92 | Melee · Stab | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.4 | 340.53 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.086 | 0.085 – 0.089 | 0.07 – 0.1 | 1.6 | 466.89 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 0.107 | 0.105 – 0.111 | 0.087 – 0.124 | 2.1 | 438.96 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Stab | 0.099 | 0.097 – 0.102 | 0.08 – 0.115 | 1.7 | 543.65 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.071 | 0.069 – 0.073 | 0.058 – 0.082 | 1.3 | 436.75 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.085 | 0.083 – 0.088 | 0.069 – 0.098 | 1.6 | 410.67 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Stab | 0 | 0 – 0.173 | 0 – 0.226 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.047 | 0 – 0.062 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Stab | 0.024 | 0.023 – 0.025 | 0.019 – 0.027 | 0.4 | 605.26 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.064 | 0.063 – 0.067 | 0.052 – 0.075 | 0.7 | 382.49 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.074 | 0 – 0.098 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Stab | 0 | 0 – 0.13 | 0 – 0.17 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.043 | 0 – 0.057 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 0.8 | 502.93 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.04 | 0.039 – 0.042 | 0.033 – 0.047 | 0.5 | 575.79 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Stab | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 1.1 | 363.52 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.4 | 502.45 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Stab | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0 | 289.35 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.31 | 0.299 – 0.353 | 0.238 – 0.629 | 420.1 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.318 | 0.307 – 0.362 | 0.242 – 0.682 | 430.5 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.323 | 0.312 – 0.369 | 0.246 – 0.743 | 437.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.485 | 0.471 – 0.538 | 0.391 – 0.716 | 328.5 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.504 | 0.488 – 0.567 | 0.403 – 0.778 | 341.3 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.545 | 0.535 – 0.601 | 0.44 – 0.75 | 295.2 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.643 | 0.629 – 0.708 | 0.518 – 0.893 | 290 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Powerful | 0.477 | 0.467 – 0.52 | 0.388 – 0.692 | 258.1 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.595 | 0.585 – 0.641 | 0.489 – 0.763 | 230 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.516 | 0.508 – 0.561 | 0.424 – 0.714 | 232.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 0.616 | 0.604 – 0.642 | 0.511 – 0.716 | 104.3 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Powerful | 0.544 | 0.535 – 0.585 | 0.453 – 0.725 | 184.2 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Powerful | 0.606 | 0.596 – 0.658 | 0.498 – 0.851 | 234.1 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 0.676 | 0.665 – 0.718 | 0.562 – 0.829 | 140.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.503 | 0.497 – 0.535 | 0.418 – 0.619 | 136.3 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.349 | 0.346 – 0.37 | 0.29 – 0.42 | 67.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 0.64 | 0.628 – 0.672 | 0.528 – 0.757 | 115.5 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.417 | 0.412 – 0.441 | 0.347 – 0.509 | 112.9 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 0.467 | 0.461 – 0.487 | 0.384 – 0.542 | 42.1 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 0.311 | 0.31 – 0.33 | 0.258 – 0.371 | 44.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 0.612 | 0.603 – 0.647 | 0.506 – 0.74 | 92 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 0.568 | 0.562 – 0.603 | 0.471 – 0.708 | 109.7 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 0.284 | 0.281 – 0.301 | 0.236 – 0.35 | 64 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.339 | 0.336 – 0.357 | 0.281 – 0.398 | 39.9 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.265 | 0.262 – 0.278 | 0.218 – 0.31 | 29.9 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 0.497 | 0.492 – 0.525 | 0.412 – 0.605 | 96.1 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.31 | 0.307 – 0.324 | 0.255 – 0.361 | 33.6 | 0 | Murkwoods |
| Treant | 36 | Ranged · Powerful | 0.02 | 0.022 – 0.361 | 0.018 – 0.472 | 2.1 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.24 | 0.237 – 0.251 | 0.198 – 0.28 | 24 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 0.298 | 0.296 – 0.314 | 0.247 – 0.353 | 35 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 0.64 | 0.631 – 0.668 | 0.531 – 0.745 | 57.7 | 5.32 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.22 | 0.23 – 0.255 | 0.19 – 0.49 | 19.9 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 0.274 | 0.271 – 0.287 | 0.226 – 0.32 | 23.1 | 15.17 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 0.213 | 0.212 – 0.224 | 0.176 – 0.25 | 19.2 | 3.06 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 0.436 | 0.433 – 0.46 | 0.361 – 0.517 | 43.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 0.266 | 0.264 – 0.28 | 0.22 – 0.314 | 27.7 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.237 | 0.235 – 0.249 | 0.196 – 0.278 | 20.1 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 0.249 | 0.247 – 0.261 | 0.205 – 0.291 | 22.5 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 0.292 | 0.29 – 0.306 | 0.241 – 0.342 | 24 | 0.23 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 0.139 | 0.136 – 0.144 | 0.113 – 0.161 | 4.6 | 6.34 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.208 | 0.205 – 0.217 | 0.17 – 0.241 | 10.6 | 7.17 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 0.232 | 0.23 – 0.243 | 0.191 – 0.271 | 22.4 | 4.85 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.253 | 0.25 – 0.265 | 0.208 – 0.296 | 19.1 | 29.89 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.134 | 0.14 – 0.155 | 0.115 – 0.266 | 14.5 | 15.55 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 0.363 | 0.36 – 0.382 | 0.301 – 0.425 | 28.1 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0 | 0 – 0.317 | 0 – 0.418 | — | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.197 | 0.195 – 0.206 | 0.161 – 0.23 | 14.1 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 0.236 | 0.233 – 0.246 | 0.194 – 0.275 | 16.8 | 31.86 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.113 | 0.118 – 0.131 | 0.097 – 0.215 | 10.9 | 27.82 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 0.176 | 0.173 – 0.184 | 0.144 – 0.205 | 11.3 | 15.84 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.115 | 0.119 – 0.133 | 0.099 – 0.201 | 8.4 | 3.84 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 0.196 | 0.193 – 0.204 | 0.16 – 0.229 | 14.7 | 0.58 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.108 | 0.112 – 0.124 | 0.093 – 0.189 | 8.9 | 69.53 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.189 | 0.185 – 0.196 | 0.154 – 0.219 | 7.9 | 12.72 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.172 | 0.169 – 0.179 | 0.14 – 0.2 | 10.3 | 14.53 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.114 | 0.114 – 0.12 | 0.094 – 0.135 | 11.1 | 81.34 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.167 | 0.165 – 0.174 | 0.136 – 0.195 | 9.8 | 7.31 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 3.5 | 81.61 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.165 | 0.172 – 0.19 | 0.142 – 0.339 | 12.8 | 47.72 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 0.202 | 0.2 – 0.212 | 0.167 – 0.239 | 27.3 | 70.6 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0 | 0 – 0.35 | 0 – 0.46 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 0.165 | 0.162 – 0.172 | 0.134 – 0.191 | 9.5 | 56.04 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.141 | 0.138 – 0.147 | 0.115 – 0.163 | 5.2 | 93.94 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 0.221 | 0.218 – 0.231 | 0.181 – 0.258 | 11.7 | 4.07 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.105 | 0.104 – 0.11 | 0.086 – 0.122 | 5.9 | 100.37 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.096 | 0.1 – 0.11 | 0.083 – 0.186 | 6.7 | 76.33 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.15 | 0.148 – 0.157 | 0.122 – 0.174 | 7.1 | 92.8 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0 | 0 – 0.188 | 0 – 0.248 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 0.267 | 0.262 – 0.277 | 0.217 – 0.309 | 9 | 90.02 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.149 | 0.146 – 0.155 | 0.121 – 0.172 | 6.6 | 49.28 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | 0 | 0 – 0.166 | 0 – 0.22 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0 | 0 – 0.181 | 0 – 0.239 | — | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 0.015 | 0.017 – 0.261 | 0.014 – 0.344 | 0.7 | 105.13 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.098 | 0.101 – 0.111 | 0.084 – 0.156 | 4.3 | 125.65 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Long-Range | 0.123 | 0.128 – 0.141 | 0.106 – 0.198 | 5.5 | 107.21 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.091 | 0.094 – 0.104 | 0.078 – 0.15 | 4 | 107.69 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 0.184 | 0.181 – 0.191 | 0.15 – 0.213 | 8.3 | 100.99 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.7 | 83.72 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.095 | 0.093 – 0.099 | 0.077 – 0.11 | 3.8 | 152.45 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.145 | 0.15 – 0.165 | 0.124 – 0.249 | 6.1 | 117.28 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 0.12 | 0.118 – 0.125 | 0.097 – 0.139 | 5.4 | 119.22 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 3.2 | 155.43 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.1 | 0.099 – 0.104 | 0.081 – 0.117 | 3.9 | 167.63 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | 0 | 0 – 0.112 | 0 – 0.149 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.1 | 0.099 – 0.105 | 0.082 – 0.117 | 3.7 | 148.19 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.114 | 0.112 – 0.119 | 0.093 – 0.133 | 4.2 | 186.41 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 2.8 | 170.92 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 0.192 | 0.189 – 0.2 | 0.156 – 0.223 | 6.5 | 101.33 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.077 | 0.076 – 0.08 | 0.063 – 0.09 | 2.4 | 199.19 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 1.1 | 181.12 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | 0 | 0 – 0.085 | 0 – 0.113 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 0.107 | 0.105 – 0.112 | 0.087 – 0.125 | 3.5 | 155.85 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 0.179 | 0.176 – 0.186 | 0.146 – 0.208 | 5.5 | 113.32 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.114 | 0.111 – 0.118 | 0.092 – 0.132 | 3.3 | 174.37 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 0.171 | 0.168 – 0.177 | 0.139 – 0.199 | 4.7 | 116.47 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 2.4 | 297.46 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 3.4 | 121.68 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.052 | 0 – 0.068 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Accurate | 0.102 | 0.1 – 0.105 | 0.083 – 0.118 | 2.8 | 181.97 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 0.093 | 0.091 – 0.096 | 0.075 – 0.108 | 0.7 | 129.68 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 1.4 | 247.11 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.127 | 0.124 – 0.132 | 0.103 – 0.147 | 4.3 | 214.35 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.07 | 0.072 – 0.078 | 0.06 – 0.101 | 2 | 246.38 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 3.9 | 399.51 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.052 | 0 – 0.068 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Long-Range | 0.08 | 0.082 – 0.089 | 0.069 – 0.116 | 2.4 | 183.78 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0.006 | 0.007 – 0.114 | 0.005 – 0.151 | 0.2 | 210.84 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 2.2 | 214.89 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Accurate | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 1.4 | 336.22 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.055 | 0.054 – 0.057 | 0.045 – 0.064 | 1 | 340.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 1 | 430.12 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | 0 | 0 – 0.074 | 0 – 0.098 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 0.068 | 0.069 – 0.075 | 0.059 – 0.088 | 1.2 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.175 | 0.171 – 0.181 | 0.142 – 0.203 | 3.8 | 398.66 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.063 | 0.061 – 0.065 | 0.051 – 0.073 | 1.4 | 452.06 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | 0 | 0 – 0.056 | 0 – 0.073 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.063 | 0.062 – 0.066 | 0.051 – 0.074 | 1.2 | 413.53 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0 | 0 – 0.048 | 0 – 0.061 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.048 | 0.048 – 0.051 | 0.04 – 0.057 | 0.5 | 397.44 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.096 | 0.099 – 0.107 | 0.082 – 0.142 | 2.7 | 341.17 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 0.104 | 0.102 – 0.108 | 0.084 – 0.121 | 2 | 476.46 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.9 | 426.64 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 0.148 | 0.145 – 0.153 | 0.12 – 0.172 | 2.6 | 501.53 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.7 | 344.26 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.091 | 0.089 – 0.094 | 0.074 – 0.106 | 1.6 | 406.81 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.054 | 0.052 – 0.056 | 0.043 – 0.062 | 0.9 | 435.72 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.038 | 0.038 – 0.04 | 0.031 – 0.045 | 0.6 | 455.64 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.043 | 0.042 – 0.044 | 0.035 – 0.049 | 0.7 | 445.41 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.036 | 0.035 – 0.037 | 0.029 – 0.041 | 0.5 | 474.25 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.046 | 0.045 – 0.047 | 0.037 – 0.053 | 0.8 | 497.09 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.6 | 478.94 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.079 | 0.077 – 0.081 | 0.064 – 0.091 | 1.1 | 455.99 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.041 | 0.04 – 0.043 | 0.034 – 0.048 | 0.7 | 463.72 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.033 | 0.032 – 0.034 | 0.027 – 0.038 | 0.1 | 436.5 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.067 | 0.066 – 0.07 | 0.055 – 0.078 | 1.1 | 459.29 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.7 | 521.56 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.062 | 0.061 – 0.064 | 0.05 – 0.072 | 0.5 | 386.38 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.8 | 526.21 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.7 | 634.99 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.031 | 0 – 0.04 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | 0 | 0 – 0.022 | 0 – 0.029 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.037 | 0.036 – 0.038 | 0.03 – 0.042 | 0.2 | 413.02 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.056 | 0.055 – 0.058 | 0.045 – 0.065 | 1 | 282.79 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.035 | 0.034 – 0.036 | 0.028 – 0.041 | 0.6 | 505.42 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.042 | 0.041 – 0.044 | 0.034 – 0.049 | 0.8 | 463.11 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 0.6 | 567.48 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.8 | 462.84 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.036 | 0.035 – 0.037 | 0.029 – 0.041 | 0.7 | 444.2 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | 0 | 0 – 0.058 | 0 – 0.075 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | 0 | 0 – 0.078 | 0 – 0.103 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Accurate | 0.053 | 0.052 – 0.055 | 0.043 – 0.062 | 0.9 | 544.44 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.5 | 409.88 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | 0 | 0 – 0.049 | 0 – 0.064 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0 | 0 – 0.069 | 0 – 0.09 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | 0 | 0 – 0.072 | 0 – 0.095 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.031 | 0.031 – 0.033 | 0.025 – 0.036 | 0.3 | 535.73 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.07 | 0.068 – 0.072 | 0.057 – 0.081 | 0.9 | 513.13 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.4 | 389.34 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.069 | 0.067 – 0.071 | 0.056 – 0.08 | 0.7 | 448.8 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Accurate | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 0.1 | 254.89 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.342 | 0.33 – 0.395 | 0.258 – 0.84 | 462.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.327 | 0.315 – 0.374 | 0.249 – 0.675 | 442 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.334 | 0.321 – 0.386 | 0.253 – 0.835 | 452.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.591 | 0.577 – 0.67 | 0.458 – 0.913 | 399.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.496 | 0.48 – 0.551 | 0.398 – 0.746 | 335.4 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Empowered | 0.645 | 0.625 – 0.722 | 0.511 – 0.982 | 349.1 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Empowered | 0.61 | 0.595 – 0.67 | 0.494 – 0.87 | 275 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Empowered | 0.623 | 0.603 – 0.699 | 0.499 – 1.04 | 337 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Empowered | 0.725 | 0.708 – 0.798 | 0.586 – 1.018 | 280.3 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Empowered | 0.313 | 0.31 – 0.338 | 0.26 – 0.426 | 141.3 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 0.817 | 0.802 – 0.863 | 0.678 – 0.983 | 138.2 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 0.717 | 0.704 – 0.775 | 0.587 – 0.961 | 242.6 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.461 | 0.455 – 0.498 | 0.384 – 0.632 | 178.3 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.367 | 0.364 – 0.388 | 0.305 – 0.449 | 76.5 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.244 | 0.242 – 0.26 | 0.203 – 0.302 | 66.1 | 0 | Slime Forest |
| Bee | 23 | Magic · Empowered | 0.163 | 0.163 – 0.174 | 0.135 – 0.197 | 31.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 0.853 | 0.837 – 0.904 | 0.71 – 1.033 | 153.9 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 0.597 | 0.587 – 0.634 | 0.498 – 0.741 | 161.5 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.188 | 0.185 – 0.196 | 0.153 – 0.219 | 16.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Empowered | 0.123 | 0.123 – 0.13 | 0.102 – 0.147 | 17.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.272 | 0.271 – 0.289 | 0.226 – 0.326 | 41 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.26 | 0.259 – 0.276 | 0.218 – 0.317 | 50.4 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 0.112 | 0.112 – 0.12 | 0.093 – 0.138 | 25.2 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.148 | 0.146 – 0.155 | 0.122 – 0.173 | 17.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Empowered | 0.122 | 0.121 – 0.128 | 0.101 – 0.144 | 13.8 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.24 | 0.239 – 0.256 | 0.202 – 0.295 | 46.5 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 0.469 | 0.465 – 0.493 | 0.39 – 0.549 | 50.8 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.023 | 0.025 – 0.252 | 0.02 – 0.331 | 2.4 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 0.377 | 0.373 – 0.396 | 0.312 – 0.442 | 37.8 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 0.524 | 0.519 – 0.553 | 0.436 – 0.62 | 61.6 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 0.416 | 0.412 – 0.437 | 0.344 – 0.49 | 37.5 | 0.52 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.082 | 0.086 – 0.095 | 0.071 – 0.17 | 7.4 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 0.11 | 0.108 – 0.115 | 0.09 – 0.129 | 9.3 | 27.06 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.33 | 0.326 – 0.346 | 0.272 – 0.384 | 29.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.177 | 0.175 – 0.186 | 0.146 – 0.207 | 17.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Empowered | 0.107 | 0.107 – 0.112 | 0.088 – 0.126 | 11.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 0.375 | 0.372 – 0.393 | 0.309 – 0.437 | 31.7 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 0.099 | 0.098 – 0.103 | 0.081 – 0.116 | 8.9 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.126 | 0.124 – 0.131 | 0.103 – 0.147 | 10.3 | 2.76 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Empowered | 0.051 | 0.05 – 0.053 | 0.042 – 0.059 | 1.7 | 12.4 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 3.7 | 14.11 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 0.403 | 0.399 – 0.424 | 0.334 – 0.472 | 38.9 | 0.17 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.108 | 0.106 – 0.113 | 0.088 – 0.127 | 8.1 | 46.32 | Sea Cliffside |
| Spitterfish | 45 | Magic · Empowered | 0.054 | 0.057 – 0.063 | 0.047 – 0.106 | 5.9 | 27.23 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.134 | 0.132 – 0.14 | 0.11 – 0.157 | 10.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0.054 | 0.059 – 0.621 | 0.048 – 0.812 | 4 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 0.089 | 0.088 – 0.093 | 0.073 – 0.105 | 6.4 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 0.423 | 0.42 – 0.444 | 0.349 – 0.494 | 30.2 | 16.26 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.171 | 0.178 – 0.198 | 0.147 – 0.327 | 16.5 | 12.01 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 4.3 | 25.98 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.17 | 0.177 – 0.195 | 0.146 – 0.318 | 12.4 | 0.14 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.294 | 0.291 – 0.308 | 0.243 – 0.344 | 22.1 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.158 | 0.165 – 0.182 | 0.136 – 0.294 | 13 | 49.83 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.304 | 0.3 – 0.317 | 0.248 – 0.354 | 12.7 | 3.88 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 4.7 | 23.68 | Towering Divide |
| Silt Mosquito | 52 | Magic · Empowered | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 4 | 100.57 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.265 | 0.262 – 0.276 | 0.216 – 0.308 | 15.6 | 1.14 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.1 | 0.098 – 0.104 | 0.082 – 0.117 | 6.7 | 69.57 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.062 | 0.064 – 0.071 | 0.053 – 0.127 | 4.8 | 55.49 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.072 | 0.072 – 0.076 | 0.059 – 0.085 | 9.8 | 80.57 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0 | 0 – 0.181 | 0 – 0.24 | — | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.247 | 0.244 – 0.258 | 0.202 – 0.288 | 14.2 | 34.87 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 1.8 | 110.06 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.096 | 0.094 – 0.1 | 0.078 – 0.111 | 5.1 | 7.39 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.045 | 0.044 – 0.047 | 0.036 – 0.052 | 2.5 | 117.04 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.157 | 0.163 – 0.181 | 0.135 – 0.34 | 10.9 | 63.6 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 2.5 | 108.04 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0 | 0 – 0.332 | 0 – 0.439 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.095 | 0.093 – 0.099 | 0.077 – 0.11 | 3.2 | 94.38 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.27 | 0.267 – 0.282 | 0.221 – 0.315 | 12 | 31.41 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0 | 0 – 0.107 | 0 – 0.143 | — | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 0.02 | 0.022 – 0.262 | 0.018 – 0.347 | 1.1 | 65.59 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0 | 0 – 0.089 | 0 – 0.118 | 0 | 110.28 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.165 | 0.171 – 0.189 | 0.143 – 0.288 | 7.3 | 111.35 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.05 | 0.051 – 0.057 | 0.043 – 0.084 | 2.2 | 114.03 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Empowered | 0.035 | 0.036 – 0.04 | 0.03 – 0.056 | 1.6 | 123.25 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.076 | 0.075 – 0.08 | 0.062 – 0.089 | 3.4 | 107.89 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.104 | 0.102 – 0.108 | 0.085 – 0.121 | 2.6 | 68.02 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.149 | 0.146 – 0.155 | 0.121 – 0.172 | 5.9 | 132.53 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.052 | 0.053 – 0.059 | 0.044 – 0.088 | 2.2 | 122.79 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.178 | 0.175 – 0.186 | 0.145 – 0.207 | 8 | 104.31 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.034 | 0.033 – 0.035 | 0.027 – 0.039 | 1.1 | 177.11 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.042 | 0.041 – 0.043 | 0.034 – 0.049 | 1.6 | 191.23 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.052 | 0 – 0.069 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.041 | 0.041 – 0.043 | 0.033 – 0.048 | 1.5 | 166.63 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.039 | 0.039 – 0.041 | 0.032 – 0.046 | 1.5 | 218.99 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.118 | 0.116 – 0.123 | 0.096 – 0.137 | 4 | 147.44 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.065 | 0.064 – 0.068 | 0.053 – 0.076 | 2.2 | 105.95 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.114 | 0.112 – 0.118 | 0.093 – 0.133 | 3.6 | 172.71 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.073 | 0.071 – 0.075 | 0.059 – 0.084 | 1.6 | 157.62 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0 | 0 – 0.191 | 0 – 0.25 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.199 | 0.196 – 0.207 | 0.162 – 0.231 | 6.5 | 138.12 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.061 | 0.06 – 0.063 | 0.049 – 0.071 | 1.9 | 118.35 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.185 | 0.181 – 0.192 | 0.15 – 0.214 | 5.4 | 152.66 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.058 | 0.057 – 0.06 | 0.047 – 0.067 | 1.6 | 121.22 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.174 | 0.171 – 0.182 | 0.142 – 0.203 | 5.2 | 250.45 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.052 | 0.051 – 0.054 | 0.042 – 0.06 | 1.1 | 126.6 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.118 | 0 – 0.155 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.045 | 0.044 – 0.047 | 0.037 – 0.052 | 1.2 | 194.15 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.028 | 0.028 – 0.029 | 0.023 – 0.033 | 0.2 | 136.55 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.022 | 0.022 – 0.023 | 0.018 – 0.026 | 0.5 | 282.09 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.026 | 0.026 – 0.027 | 0.021 – 0.03 | 0.9 | 238.87 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.029 | 0.03 – 0.033 | 0.025 – 0.045 | 0.8 | 265.42 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.033 | 0.032 – 0.034 | 0.026 – 0.038 | 0.8 | 414.65 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.161 | 0 – 0.211 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.028 | 0.028 – 0.031 | 0.024 – 0.04 | 0.8 | 198.02 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.001 | 0.002 – 0.046 | 0.001 – 0.06 | 0 | 240.82 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.108 | 0.106 – 0.112 | 0.088 – 0.125 | 3.3 | 182.44 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.03 | 0.029 – 0.031 | 0.024 – 0.034 | 0.5 | 349.81 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.017 | 0.016 – 0.017 | 0.014 – 0.019 | 0.3 | 370.35 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.126 | 0.123 – 0.131 | 0.102 – 0.146 | 2.3 | 386.33 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0 | 0 – 0.044 | 0 – 0.058 | — | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.028 | 0.029 – 0.032 | 0.025 – 0.038 | 0.5 | 14.91 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.5 | 436.41 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.093 | 0.091 – 0.097 | 0.076 – 0.108 | 2.1 | 417.51 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.171 | 0 – 0.226 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.104 | 0.102 – 0.108 | 0.085 – 0.121 | 2 | 387.38 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0 | 0 – 0.068 | 0 – 0.087 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.02 | 0.02 – 0.021 | 0.017 – 0.025 | 0.2 | 409.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.035 | 0.036 – 0.039 | 0.03 – 0.053 | 1 | 351.86 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.024 | 0.023 – 0.025 | 0.019 – 0.027 | 0.5 | 491.61 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.016 | 0.016 – 0.017 | 0.013 – 0.018 | 0.3 | 455.04 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.019 | 0.019 – 0.02 | 0.015 – 0.022 | 0.3 | 536.96 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.059 | 0.058 – 0.061 | 0.048 – 0.069 | 1.1 | 303.02 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.4 | 415.11 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.074 | 0.073 – 0.077 | 0.06 – 0.086 | 1.2 | 411.5 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.054 | 0.053 – 0.056 | 0.044 – 0.062 | 0.9 | 427.39 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 471.99 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.05 | 0.049 – 0.051 | 0.04 – 0.058 | 0.7 | 450.21 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 1.1 | 473.4 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.2 | 505.93 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.024 | 0.023 – 0.025 | 0.019 – 0.028 | 0.3 | 464.51 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.017 | 0.017 – 0.018 | 0.014 – 0.02 | 0.3 | 490.55 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.011 | 0.01 – 0.011 | 0.009 – 0.012 | 0 | 459.76 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.026 | 0.026 – 0.027 | 0.021 – 0.031 | 0.4 | 469.21 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 0.9 | 500.2 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.018 | 0.018 – 0.019 | 0.015 – 0.021 | 0.1 | 397.18 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.092 | 0.09 – 0.095 | 0.075 – 0.107 | 1.4 | 508.14 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 665.81 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.098 | 0 – 0.128 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.065 | 0 – 0.085 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.014 | 0.013 – 0.014 | 0.011 – 0.016 | 0.1 | 438.19 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.021 | 0.021 – 0.022 | 0.017 – 0.025 | 0.4 | 298.97 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.051 | 0.05 – 0.053 | 0.042 – 0.06 | 0.9 | 474.91 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.016 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 491.49 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.015 | 0.015 – 0.016 | 0.013 – 0.018 | 0.3 | 593.74 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.09 | 0.088 – 0.093 | 0.073 – 0.104 | 1.6 | 447.06 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.05 | 0.049 – 0.052 | 0.041 – 0.059 | 0.9 | 415.6 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.026 | 0 – 0.035 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.035 | 0 – 0.046 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.4 | 550.32 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.071 | 0.07 – 0.074 | 0.058 – 0.082 | 0.8 | 388.04 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.11 | 0 – 0.144 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.023 | 0 – 0.03 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.032 | 0 – 0.042 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.044 | 0.043 – 0.045 | 0.035 – 0.051 | 0.5 | 513.81 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.021 | 0.021 – 0.022 | 0.017 – 0.024 | 0.3 | 521.59 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.012 | 0.012 – 0.013 | 0.01 – 0.014 | 0.1 | 414.62 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.021 | 0.02 – 0.021 | 0.017 – 0.024 | 0.2 | 455.22 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.014 | 0.014 – 0.015 | 0.012 – 0.017 | 0 | 262.98 | Kraken's Domain (dungeon) |

### Mốc 40

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.338 | 0.325 – 0.389 | 0.255 – 1.033 | 457.2 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.347 | 0.334 – 0.402 | 0.261 – 1.11 | 470.3 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.332 | 0.318 – 0.381 | 0.252 – 0.91 | 449.1 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.599 | 0.578 – 0.68 | 0.463 – 1.092 | 405.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.606 | 0.583 – 0.686 | 0.467 – 1.213 | 409.8 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.681 | 0.662 – 0.767 | 0.531 – 1.157 | 368.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Stab | 0.717 | 0.697 – 0.793 | 0.578 – 1.064 | 323.2 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Slash | 0.658 | 0.639 – 0.743 | 0.52 – 1.088 | 356.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.833 | 0.81 – 0.922 | 0.672 – 1.213 | 322.1 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Block | 0.786 | 0.763 – 0.886 | 0.621 – 1.217 | 354.8 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 1.02 | 1.003 – 1.082 | 0.852 – 1.251 | 172.5 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.894 | 0.874 – 0.986 | 0.724 – 1.234 | 302.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.721 | 0.703 – 0.793 | 0.583 – 1.039 | 278.6 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 0.732 | 0.72 – 0.781 | 0.611 – 0.919 | 152.3 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 0.968 | 0.946 – 1.055 | 0.787 – 1.298 | 262 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 1.029 | 1.014 – 1.104 | 0.855 – 1.312 | 199 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.107 | 1.084 – 1.187 | 0.919 – 1.381 | 199.7 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 0.848 | 0.835 – 0.92 | 0.697 – 1.169 | 229.4 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Crush | 0.446 | 0.443 – 0.47 | 0.369 – 0.528 | 40.2 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 0.985 | 0.972 – 1.047 | 0.818 – 1.227 | 140.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.733 | 0.726 – 0.776 | 0.609 – 0.904 | 110.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.695 | 0.687 – 0.741 | 0.577 – 0.877 | 134.3 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 0.844 | 0.83 – 0.908 | 0.702 – 1.127 | 190.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 1.077 | 1.062 – 1.141 | 0.895 – 1.299 | 126.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Stab | 1.03 | 1.017 – 1.09 | 0.856 – 1.243 | 116.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.577 | 0.577 – 0.616 | 0.48 – 0.738 | 111.6 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 0.96 | 0.948 – 1.012 | 0.796 – 1.162 | 103.9 | 0 | Murkwoods |
| Treant | 36 | Melee · Crush | 0.4 | 0.441 – 1.008 | 0.359 – 1.33 | 43.3 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 0.871 | 0.857 – 0.911 | 0.718 – 1.032 | 87.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 0.902 | 0.887 – 0.947 | 0.748 – 1.076 | 106.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 1.34 | 1.316 – 1.399 | 1.107 – 1.569 | 120.9 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.238 | 0.249 – 0.276 | 0.205 – 0.611 | 21.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 0.983 | 0.969 – 1.029 | 0.812 – 1.162 | 83.2 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 0.802 | 0.792 – 0.841 | 0.665 – 0.945 | 72.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.541 | 0.535 – 0.568 | 0.45 – 0.638 | 54.2 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 0.943 | 0.931 – 0.995 | 0.781 – 1.133 | 98.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 0.872 | 0.861 – 0.915 | 0.723 – 1.028 | 73.7 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 0.918 | 0.905 – 0.962 | 0.758 – 1.086 | 82.9 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 0.257 | 0.255 – 0.27 | 0.212 – 0.301 | 21.1 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 0.627 | 0.617 – 0.653 | 0.512 – 0.727 | 20.7 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Stab | 0.864 | 0.854 – 0.901 | 0.709 – 1.003 | 44.1 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 0.837 | 0.826 – 0.877 | 0.692 – 0.994 | 80.9 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 0.972 | 0.96 – 1.016 | 0.806 – 1.137 | 73.1 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.424 | 0.447 – 0.493 | 0.367 – 0.992 | 45.9 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.423 | 0.42 – 0.446 | 0.35 – 0.501 | 32.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 0.162 | 0.18 – 0.893 | 0.145 – 1.156 | 12.2 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Stab | 0.918 | 0.907 – 0.96 | 0.762 – 1.071 | 65.4 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 0.778 | 0.77 – 0.816 | 0.647 – 0.916 | 55.4 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.362 | 0.381 – 0.419 | 0.314 – 0.822 | 35 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 0.718 | 0.711 – 0.754 | 0.594 – 0.842 | 46.2 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.349 | 0.364 – 0.404 | 0.302 – 0.788 | 25.5 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 0.742 | 0.735 – 0.777 | 0.617 – 0.87 | 55.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.326 | 0.342 – 0.378 | 0.282 – 0.741 | 26.7 | 0.72 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.501 | 0.495 – 0.523 | 0.41 – 0.584 | 20.9 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Stab | 0.822 | 0.815 – 0.863 | 0.682 – 0.957 | 49.4 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.495 | 0.49 – 0.521 | 0.41 – 0.584 | 47.8 | 0.21 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 0.679 | 0.671 – 0.711 | 0.559 – 0.79 | 40 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.185 | 0.184 – 0.194 | 0.153 – 0.217 | 12.5 | 8.6 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.172 | 0.18 – 0.2 | 0.148 – 0.402 | 13.3 | 5.69 | Crescent Lake |
| Gas Ball | 54 | Melee · Crush | 0.169 | 0.169 – 0.179 | 0.14 – 0.204 | 22.9 | 17.41 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 0.014 | 0.016 – 0.48 | 0.013 – 0.632 | 0.8 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 0.648 | 0.642 – 0.679 | 0.534 – 0.754 | 37.3 | 0.02 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 0.617 | 0.609 – 0.642 | 0.504 – 0.716 | 22.6 | 6.41 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Stab | 0.202 | 0.199 – 0.21 | 0.165 – 0.235 | 10.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Stab | 0.542 | 0.537 – 0.569 | 0.447 – 0.633 | 30.6 | 8.54 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.251 | 0.262 – 0.291 | 0.216 – 0.633 | 17.4 | 5.37 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 0.638 | 0.631 – 0.665 | 0.525 – 0.744 | 30.3 | 9.64 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 0.026 | 0.029 – 0.639 | 0.023 – 0.832 | 1.4 | 15.85 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.321 | 0.316 – 0.335 | 0.262 – 0.373 | 10.9 | 46.97 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.392 | 0.387 – 0.41 | 0.322 – 0.458 | 17.4 | 0.02 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 0.113 | 0.125 – 0.751 | 0.101 – 0.985 | 5.6 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Crush | 0.071 | 0.079 – 0.395 | 0.064 – 0.52 | 3.9 | 4.48 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.071 | 0.078 – 0.335 | 0.063 – 0.443 | 3 | 52.17 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.278 | 0.289 – 0.32 | 0.239 – 0.554 | 12.3 | 32.14 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.099 | 0.103 – 0.114 | 0.086 – 0.178 | 4.4 | 57.94 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.331 | 0.345 – 0.378 | 0.285 – 0.642 | 14.7 | 24.06 | Mausoleum |
| Sea Pegasus | 62 | Melee · Stab | 0.163 | 0.161 – 0.17 | 0.133 – 0.19 | 7.4 | 57.36 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.331 | 0.325 – 0.344 | 0.27 – 0.384 | 8.2 | 5.97 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.405 | 0.4 – 0.424 | 0.333 – 0.473 | 16.1 | 40.72 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.154 | 0.159 – 0.176 | 0.133 – 0.297 | 6.5 | 67.1 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.494 | 0.488 – 0.515 | 0.405 – 0.576 | 22.3 | 21.99 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 0.455 | 0.448 – 0.474 | 0.372 – 0.528 | 14.5 | 47 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.448 | 0.442 – 0.468 | 0.367 – 0.523 | 17.3 | 54.27 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Crush | 0.007 | 0.008 – 0.552 | 0.006 – 0.727 | 0.3 | 43.46 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.453 | 0.446 – 0.473 | 0.37 – 0.527 | 16.6 | 42.51 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 0.502 | 0.495 – 0.524 | 0.411 – 0.585 | 18.6 | 68.37 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.343 | 0.338 – 0.357 | 0.279 – 0.398 | 11.7 | 62.06 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.23 | 0.226 – 0.239 | 0.187 – 0.267 | 7.8 | 52.62 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.333 | 0.328 – 0.347 | 0.271 – 0.386 | 10.5 | 70.64 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.222 | 0.217 – 0.23 | 0.18 – 0.257 | 4.9 | 63.05 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Stab | 0 | 0 – 0.243 | 0 – 0.321 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.394 | 0.388 – 0.41 | 0.321 – 0.457 | 12.8 | 52.11 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.213 | 0.21 – 0.222 | 0.174 – 0.248 | 6.6 | 60.65 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.317 | 0.311 – 0.329 | 0.258 – 0.367 | 9.2 | 61 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.203 | 0.2 – 0.211 | 0.165 – 0.235 | 5.6 | 63.15 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.3 | 0.295 – 0.312 | 0.244 – 0.348 | 8.9 | 119.54 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.188 | 0.185 – 0.195 | 0.153 – 0.218 | 4.1 | 68.62 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.158 | 0 – 0.207 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Stab | 0.087 | 0.086 – 0.091 | 0.071 – 0.102 | 2.4 | 126.08 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.11 | 0.108 – 0.114 | 0.089 – 0.128 | 0.8 | 72.61 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 0.323 | 0.317 – 0.335 | 0.263 – 0.375 | 6.7 | 101.03 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Stab | 0.347 | 0.342 – 0.362 | 0.283 – 0.403 | 11.8 | 81.08 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.054 | 0.056 – 0.062 | 0.047 – 0.087 | 1.6 | 170.79 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 2.4 | 283.24 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.156 | 0 – 0.204 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.064 | 0.066 – 0.073 | 0.055 – 0.103 | 1.9 | 128.53 | Dreary Barrens |
| Nightwing | 79 | Melee · Crush | 0.155 | 0.171 – 0.397 | 0.137 – 0.526 | 4.7 | 86.96 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.315 | 0.31 – 0.328 | 0.256 – 0.366 | 9.7 | 84.11 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Crush | 0.068 | 0.067 – 0.07 | 0.055 – 0.079 | 1.2 | 233.65 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.27 | 0.265 – 0.28 | 0.219 – 0.313 | 4.9 | 159.41 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 0.816 | 0.8 – 0.849 | 0.666 – 0.946 | 14.7 | 213.88 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 0.114 | 0.126 – 0.449 | 0.101 – 0.594 | 3.3 | 119.75 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.055 | 0.056 – 0.061 | 0.047 – 0.075 | 1 | 5.57 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 0.198 | 0.194 – 0.206 | 0.161 – 0.229 | 4.3 | 182.54 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.285 | 0.28 – 0.296 | 0.232 – 0.331 | 6.4 | 211.71 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.163 | 0 – 0.215 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.185 | 0.181 – 0.192 | 0.15 – 0.215 | 3.6 | 209.62 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Crush | 0 | 0 – 0.111 | 0 – 0.141 | 0 | 204.09 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.04 | 0.04 – 0.043 | 0.035 – 0.05 | 0.4 | 280.56 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.102 | 0.105 – 0.116 | 0.087 – 0.167 | 2.9 | 240.2 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Crush | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.8 | 350.99 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 0.241 | 0.236 – 0.249 | 0.196 – 0.279 | 4.4 | 225.5 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.17 | 0.167 – 0.176 | 0.138 – 0.197 | 3 | 256.13 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.189 | 0.186 – 0.196 | 0.154 – 0.22 | 3.5 | 149.98 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.105 | 0.103 – 0.11 | 0.085 – 0.122 | 1.8 | 300.37 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 2.6 | 231.11 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.18 | 0.176 – 0.186 | 0.146 – 0.209 | 2.9 | 232.46 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 0.211 | 0.207 – 0.219 | 0.172 – 0.245 | 3.3 | 242.47 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.169 | 0.165 – 0.175 | 0.137 – 0.196 | 2.3 | 255.44 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.212 | 0.208 – 0.22 | 0.172 – 0.246 | 3.7 | 267.53 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.201 | 0.197 – 0.208 | 0.163 – 0.233 | 2.8 | 260.8 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.092 | 0.09 – 0.095 | 0.075 – 0.107 | 1.3 | 339.99 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Stab | 0.242 | 0.237 – 0.251 | 0.196 – 0.28 | 4 | 260.71 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 0.17 | 0.166 – 0.175 | 0.138 – 0.196 | 0.7 | 241.29 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Crush | 0.061 | 0.06 – 0.063 | 0.05 – 0.071 | 1 | 356.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.198 | 0.194 – 0.205 | 0.161 – 0.229 | 3.2 | 293.31 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.149 | 0.146 – 0.154 | 0.121 – 0.173 | 1.1 | 266.91 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.193 | 0.189 – 0.2 | 0.157 – 0.224 | 3 | 304.86 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.198 | 0.194 – 0.205 | 0.161 – 0.229 | 3.6 | 399.18 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.094 | 0 – 0.124 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.066 | 0 – 0.087 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 0.186 | 0.182 – 0.193 | 0.151 – 0.216 | 1.2 | 223.34 | Storm Valley |
| Storm Elemental | 92 | Melee · Crush | 0.049 | 0.048 – 0.051 | 0.04 – 0.057 | 0.8 | 190.02 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.169 | 0.165 – 0.174 | 0.137 – 0.196 | 3.1 | 262.17 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 0.209 | 0.204 – 0.216 | 0.17 – 0.242 | 4 | 245.75 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Stab | 0.196 | 0.192 – 0.203 | 0.159 – 0.227 | 3.4 | 356.63 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.139 | 0.137 – 0.144 | 0.113 – 0.162 | 2.5 | 289.02 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.167 | 0.164 – 0.173 | 0.136 – 0.194 | 3.1 | 226.57 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Crush | 0.001 | 0.001 – 0.309 | 0.001 – 0.405 | 0 | 247.94 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.092 | 0 – 0.121 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Crush | 0.047 | 0.046 – 0.048 | 0.038 – 0.054 | 0.8 | 435.3 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.129 | 0.126 – 0.134 | 0.105 – 0.15 | 1.4 | 217.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.147 | 0 – 0.193 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Stab | 0 | 0 – 0.254 | 0 – 0.334 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.085 | 0 – 0.112 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.15 | 0.147 – 0.155 | 0.122 – 0.174 | 1.6 | 313.34 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.082 | 0.08 – 0.085 | 0.066 – 0.095 | 1.1 | 394.45 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Stab | 0.181 | 0.177 – 0.187 | 0.147 – 0.21 | 2.3 | 191.31 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 0.8 | 345.14 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Crush | 0.034 | 0.033 – 0.035 | 0.028 – 0.039 | 0.1 | 174.55 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.329 | 0.315 – 0.376 | 0.249 – 0.776 | 445 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.335 | 0.322 – 0.385 | 0.254 – 0.852 | 453.6 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.339 | 0.327 – 0.391 | 0.256 – 0.933 | 459.1 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.551 | 0.536 – 0.623 | 0.429 – 0.861 | 373.1 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.561 | 0.547 – 0.635 | 0.435 – 0.941 | 379.9 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.628 | 0.608 – 0.699 | 0.502 – 0.915 | 340.1 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.747 | 0.723 – 0.829 | 0.599 – 1.106 | 336.8 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Powerful | 0.579 | 0.565 – 0.648 | 0.468 – 0.907 | 313.3 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.698 | 0.683 – 0.765 | 0.567 – 0.965 | 270.1 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.647 | 0.634 – 0.716 | 0.521 – 0.933 | 291.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 0.803 | 0.79 – 0.85 | 0.667 – 0.972 | 135.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Powerful | 0.697 | 0.686 – 0.758 | 0.574 – 0.982 | 235.9 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Powerful | 0.762 | 0.747 – 0.844 | 0.615 – 1.119 | 294.5 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 0.904 | 0.887 – 0.97 | 0.752 – 1.14 | 188.3 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.692 | 0.68 – 0.744 | 0.576 – 0.912 | 187.4 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.563 | 0.558 – 0.598 | 0.468 – 0.696 | 108.8 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 0.835 | 0.82 – 0.886 | 0.696 – 1.015 | 150.7 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.619 | 0.609 – 0.66 | 0.516 – 0.78 | 167.6 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 0.774 | 0.764 – 0.812 | 0.642 – 0.911 | 69.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 0.546 | 0.54 – 0.577 | 0.452 – 0.665 | 77.7 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 0.904 | 0.893 – 0.962 | 0.751 – 1.133 | 136 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 0.843 | 0.832 – 0.903 | 0.704 – 1.092 | 163 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 0.464 | 0.463 – 0.497 | 0.385 – 0.61 | 104.7 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.574 | 0.567 – 0.605 | 0.475 – 0.68 | 67.5 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.455 | 0.451 – 0.478 | 0.378 – 0.536 | 51.3 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 0.777 | 0.767 – 0.831 | 0.648 – 0.991 | 150.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.521 | 0.516 – 0.546 | 0.434 – 0.613 | 56.5 | 0 | Murkwoods |
| Treant | 36 | Ranged · Powerful | 0.145 | 0.161 – 0.646 | 0.13 – 0.834 | 15.7 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.415 | 0.412 – 0.437 | 0.344 – 0.487 | 41.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 0.533 | 0.528 – 0.565 | 0.443 – 0.636 | 62.7 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 0.905 | 0.89 – 0.943 | 0.748 – 1.058 | 81.6 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.339 | 0.356 – 0.393 | 0.294 – 0.884 | 30.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 0.498 | 0.496 – 0.526 | 0.413 – 0.591 | 42.2 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 0.389 | 0.386 – 0.409 | 0.322 – 0.458 | 35.1 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 0.785 | 0.776 – 0.824 | 0.65 – 0.934 | 78.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 0.484 | 0.481 – 0.512 | 0.402 – 0.573 | 50.4 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.424 | 0.419 – 0.443 | 0.349 – 0.492 | 35.9 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 0.461 | 0.457 – 0.485 | 0.382 – 0.54 | 41.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 0.513 | 0.509 – 0.54 | 0.425 – 0.602 | 42.1 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 0.279 | 0.274 – 0.29 | 0.227 – 0.324 | 9.2 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.376 | 0.371 – 0.392 | 0.307 – 0.437 | 19.2 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 0.416 | 0.414 – 0.439 | 0.345 – 0.495 | 40.3 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.45 | 0.446 – 0.472 | 0.371 – 0.525 | 33.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.211 | 0.222 – 0.246 | 0.182 – 0.486 | 22.8 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 0.676 | 0.67 – 0.71 | 0.561 – 0.794 | 52.3 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0.029 | 0.033 – 0.578 | 0.026 – 0.756 | 2.2 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.344 | 0.341 – 0.361 | 0.284 – 0.402 | 24.5 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 0.441 | 0.436 – 0.462 | 0.363 – 0.514 | 31.4 | 0.03 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.182 | 0.19 – 0.211 | 0.157 – 0.4 | 17.6 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 0.325 | 0.322 – 0.341 | 0.268 – 0.38 | 20.9 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.184 | 0.192 – 0.212 | 0.159 – 0.354 | 13.5 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 0.358 | 0.355 – 0.376 | 0.296 – 0.418 | 26.9 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.173 | 0.18 – 0.199 | 0.149 – 0.332 | 14.2 | 4.41 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.343 | 0.338 – 0.357 | 0.28 – 0.398 | 14.3 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.307 | 0.303 – 0.321 | 0.253 – 0.359 | 18.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.213 | 0.212 – 0.224 | 0.176 – 0.252 | 20.6 | 3.59 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.3 | 0.296 – 0.313 | 0.246 – 0.35 | 17.7 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.097 | 0.096 – 0.102 | 0.08 – 0.114 | 6.6 | 17.34 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.263 | 0.275 – 0.305 | 0.227 – 0.628 | 20.4 | 0.02 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 0.344 | 0.343 – 0.366 | 0.288 – 0.414 | 46.6 | 1.6 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0.036 | 0.04 – 0.653 | 0.032 – 0.858 | 2 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 0.309 | 0.305 – 0.323 | 0.253 – 0.361 | 17.8 | 0.88 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.257 | 0.253 – 0.268 | 0.209 – 0.299 | 9.4 | 14.57 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 0.407 | 0.401 – 0.424 | 0.333 – 0.474 | 21.6 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.189 | 0.186 – 0.197 | 0.155 – 0.22 | 10.7 | 17.88 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.155 | 0.162 – 0.179 | 0.134 – 0.349 | 10.8 | 11.93 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.276 | 0.272 – 0.288 | 0.225 – 0.321 | 13.1 | 18.12 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0 | 0 – 0.351 | 0 – 0.462 | — | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 0.517 | 0.509 – 0.539 | 0.422 – 0.6 | 17.5 | 19.12 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.27 | 0.266 – 0.281 | 0.22 – 0.313 | 12 | 0.83 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | 0.012 | 0.013 – 0.314 | 0.01 – 0.414 | 0.6 | 0.05 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0.017 | 0.019 – 0.341 | 0.015 – 0.449 | 0.9 | 10.38 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 0.123 | 0.136 – 0.495 | 0.109 – 0.651 | 5.3 | 23.65 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.167 | 0.173 – 0.19 | 0.144 – 0.3 | 7.4 | 45.9 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Long-Range | 0.206 | 0.213 – 0.235 | 0.177 – 0.367 | 9.1 | 26.75 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.154 | 0.159 – 0.176 | 0.133 – 0.291 | 6.8 | 34.6 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 0.336 | 0.331 – 0.35 | 0.274 – 0.39 | 15.2 | 27.51 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.138 | 0.136 – 0.143 | 0.112 – 0.16 | 3.4 | 12.96 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.175 | 0.172 – 0.182 | 0.142 – 0.203 | 7 | 59.48 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.242 | 0.252 – 0.278 | 0.208 – 0.481 | 10.2 | 33.76 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 0.23 | 0.226 – 0.239 | 0.187 – 0.267 | 10.3 | 34.87 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.186 | 0.184 – 0.195 | 0.152 – 0.216 | 5.9 | 62.08 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.195 | 0.193 – 0.204 | 0.159 – 0.227 | 7.6 | 70.38 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | 0 | 0 – 0.221 | 0 – 0.291 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.196 | 0.193 – 0.204 | 0.159 – 0.227 | 7.2 | 56.39 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.212 | 0.209 – 0.221 | 0.172 – 0.246 | 7.8 | 87.45 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.156 | 0.153 – 0.162 | 0.127 – 0.181 | 5.3 | 82.31 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 0.378 | 0.372 – 0.394 | 0.308 – 0.439 | 12.8 | 27.44 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.151 | 0.149 – 0.158 | 0.123 – 0.176 | 4.8 | 93 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.098 | 0.096 – 0.102 | 0.08 – 0.114 | 2.2 | 84.43 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | 0 | 0 – 0.168 | 0 – 0.222 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 0.211 | 0.207 – 0.219 | 0.171 – 0.244 | 6.9 | 68.74 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 0.354 | 0.348 – 0.369 | 0.288 – 0.41 | 10.9 | 32.82 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.213 | 0.209 – 0.222 | 0.174 – 0.248 | 6.2 | 80.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 0.341 | 0.336 – 0.354 | 0.278 – 0.395 | 9.4 | 34.98 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.159 | 0.157 – 0.166 | 0.129 – 0.185 | 4.7 | 147.87 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 0.312 | 0.307 – 0.326 | 0.254 – 0.362 | 6.8 | 39.09 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.11 | 0 – 0.144 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 0.194 | 0.19 – 0.202 | 0.158 – 0.225 | 5.3 | 81.23 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 0.197 | 0.193 – 0.204 | 0.16 – 0.229 | 1.4 | 44.75 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.13 | 0.128 – 0.135 | 0.106 – 0.151 | 2.7 | 121.74 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.238 | 0.234 – 0.248 | 0.194 – 0.277 | 8.1 | 99.79 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.121 | 0.125 – 0.138 | 0.104 – 0.194 | 3.5 | 115.87 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 0.336 | 0.331 – 0.349 | 0.274 – 0.39 | 7.9 | 203.68 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.108 | 0 – 0.141 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Long-Range | 0.138 | 0.142 – 0.157 | 0.119 – 0.222 | 4.2 | 84.19 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0.057 | 0.063 – 0.229 | 0.051 – 0.301 | 1.7 | 104.14 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.134 | 0.132 – 0.14 | 0.109 – 0.156 | 4.1 | 107.56 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 0.151 | 0.148 – 0.156 | 0.123 – 0.175 | 2.7 | 168.13 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.114 | 0.112 – 0.118 | 0.093 – 0.132 | 2.1 | 183.03 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.118 | 0.116 – 0.123 | 0.096 – 0.138 | 2.1 | 244.37 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | 0.018 | 0.02 – 0.148 | 0.016 – 0.196 | 0.5 | 142.64 | Dreary Barrens |
| Moongazer | 81 | Ranged · Long-Range | 0.123 | 0.125 – 0.136 | 0.106 – 0.169 | 2.2 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.336 | 0.33 – 0.349 | 0.273 – 0.39 | 7.3 | 209.67 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.121 | 0.118 – 0.125 | 0.098 – 0.14 | 2.7 | 256.13 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | 0 | 0 – 0.114 | 0 – 0.149 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.124 | 0.121 – 0.128 | 0.101 – 0.144 | 2.4 | 245.4 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0 | 0 – 0.099 | 0 – 0.127 | — | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.092 | 0.092 – 0.099 | 0.079 – 0.114 | 0.9 | 217.87 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.169 | 0.175 – 0.194 | 0.146 – 0.285 | 4.8 | 175.21 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 0.205 | 0.201 – 0.212 | 0.166 – 0.238 | 4 | 263.45 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.097 | 0.095 – 0.1 | 0.078 – 0.112 | 1.8 | 251.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 0.305 | 0.299 – 0.316 | 0.248 – 0.354 | 5.4 | 285.51 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.078 | 0.076 – 0.081 | 0.063 – 0.09 | 1.4 | 181.26 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.189 | 0.185 – 0.197 | 0.153 – 0.219 | 3.3 | 228.66 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 1.7 | 269.08 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.079 | 0.078 – 0.082 | 0.065 – 0.092 | 1.3 | 268.72 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.085 | 0.083 – 0.087 | 0.069 – 0.098 | 1.3 | 271.84 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.075 | 0.073 – 0.077 | 0.061 – 0.087 | 1 | 295.14 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.095 | 0.093 – 0.098 | 0.077 – 0.11 | 1.6 | 312.33 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.083 | 0.082 – 0.086 | 0.068 – 0.097 | 1.2 | 291.55 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.166 | 0.162 – 0.172 | 0.134 – 0.192 | 2.3 | 262.25 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.082 | 0.08 – 0.085 | 0.066 – 0.095 | 1.4 | 291.63 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 268.67 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.134 | 0.131 – 0.139 | 0.108 – 0.155 | 2.1 | 275.79 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.089 | 0.087 – 0.092 | 0.072 – 0.103 | 1.4 | 337.62 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.134 | 0.131 – 0.138 | 0.108 – 0.155 | 1 | 211.44 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 1.6 | 344.16 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.082 | 0.08 – 0.085 | 0.067 – 0.095 | 1.5 | 433.46 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.066 | 0 – 0.086 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | 0 | 0 – 0.046 | 0 – 0.061 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.074 | 0.072 – 0.076 | 0.06 – 0.086 | 0.5 | 245.48 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.112 | 0.109 – 0.116 | 0.09 – 0.129 | 1.9 | 141.26 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.069 | 0.067 – 0.071 | 0.056 – 0.08 | 1.2 | 304.48 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.083 | 0.081 – 0.086 | 0.067 – 0.096 | 1.6 | 271.35 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.064 | 0.063 – 0.067 | 0.052 – 0.074 | 1.1 | 388.53 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.094 | 0.092 – 0.097 | 0.076 – 0.109 | 1.7 | 322.61 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.073 | 0.072 – 0.076 | 0.06 – 0.085 | 1.4 | 258.64 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | 0 | 0 – 0.118 | 0 – 0.155 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | 0 | 0 – 0.162 | 0 – 0.213 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 0.106 | 0.104 – 0.11 | 0.086 – 0.123 | 1.8 | 355.39 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.086 | 0.084 – 0.089 | 0.07 – 0.1 | 0.9 | 249.65 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | 0 | 0 – 0.101 | 0 – 0.132 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0 | 0 – 0.142 | 0 – 0.186 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | 0 | 0 – 0.151 | 0 – 0.199 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.066 | 0.065 – 0.069 | 0.054 – 0.077 | 0.7 | 353.52 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.148 | 0.145 – 0.153 | 0.12 – 0.172 | 1.9 | 316.46 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.059 | 0.058 – 0.061 | 0.048 – 0.068 | 0.7 | 214.43 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.146 | 0.143 – 0.151 | 0.118 – 0.169 | 1.5 | 278.37 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.079 | 0.077 – 0.081 | 0.064 – 0.091 | 0.1 | 139.93 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.364 | 0.351 – 0.424 | 0.27 – 1.082 | 492.6 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.343 | 0.332 – 0.396 | 0.258 – 0.893 | 464.3 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.359 | 0.35 – 0.419 | 0.268 – 1.084 | 485.9 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.642 | 0.62 – 0.732 | 0.489 – 1.16 | 434.4 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.585 | 0.571 – 0.668 | 0.455 – 0.952 | 395.9 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.734 | 0.717 – 0.833 | 0.57 – 1.2 | 397.3 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 0.736 | 0.714 – 0.817 | 0.593 – 1.092 | 332.1 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.704 | 0.686 – 0.801 | 0.546 – 1.233 | 381.1 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 0.85 | 0.826 – 0.942 | 0.685 – 1.24 | 328.8 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.476 | 0.469 – 0.516 | 0.393 – 0.688 | 214.6 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 1.023 | 1.006 – 1.089 | 0.855 – 1.269 | 173.1 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 0.92 | 0.898 – 1.018 | 0.745 – 1.298 | 311.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.622 | 0.611 – 0.676 | 0.51 – 0.901 | 240.4 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.579 | 0.576 – 0.618 | 0.483 – 0.742 | 120.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.363 | 0.361 – 0.388 | 0.301 – 0.474 | 98.2 | 0 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.268 | 0.266 – 0.284 | 0.224 – 0.326 | 51.8 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.165 | 1.143 – 1.249 | 0.965 – 1.459 | 210.2 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 0.861 | 0.848 – 0.934 | 0.708 – 1.18 | 233.1 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.323 | 0.32 – 0.339 | 0.266 – 0.378 | 29.2 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.201 | 0.201 – 0.214 | 0.167 – 0.243 | 28.7 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.414 | 0.411 – 0.44 | 0.346 – 0.51 | 62.3 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.394 | 0.39 – 0.42 | 0.327 – 0.491 | 76.2 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Focused | 0.187 | 0.187 – 0.2 | 0.156 – 0.232 | 42.2 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.233 | 0.232 – 0.247 | 0.193 – 0.279 | 27.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.203 | 0.201 – 0.213 | 0.168 – 0.24 | 22.9 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.348 | 0.346 – 0.372 | 0.289 – 0.46 | 67.2 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 0.902 | 0.888 – 0.947 | 0.744 – 1.074 | 97.7 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.099 | 0.111 – 0.4 | 0.089 – 0.525 | 10.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 0.742 | 0.732 – 0.78 | 0.615 – 0.88 | 74.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 0.799 | 0.788 – 0.844 | 0.661 – 0.968 | 94.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 0.652 | 0.646 – 0.689 | 0.543 – 0.775 | 58.8 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.121 | 0.126 – 0.14 | 0.104 – 0.293 | 10.9 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Focused | 0.188 | 0.187 – 0.198 | 0.155 – 0.221 | 15.9 | 0.02 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.655 | 0.649 – 0.693 | 0.546 – 0.779 | 59.1 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.279 | 0.277 – 0.295 | 0.231 – 0.333 | 27.9 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.182 | 0.181 – 0.191 | 0.151 – 0.214 | 19 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 0.76 | 0.751 – 0.797 | 0.631 – 0.894 | 64.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Focused | 0.169 | 0.167 – 0.177 | 0.139 – 0.198 | 15.2 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.198 | 0.197 – 0.209 | 0.164 – 0.235 | 16.2 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.095 | 0.093 – 0.099 | 0.077 – 0.11 | 3.1 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.127 | 0.125 – 0.133 | 0.103 – 0.148 | 6.5 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 0.783 | 0.775 – 0.824 | 0.649 – 0.936 | 75.7 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.173 | 0.172 – 0.182 | 0.143 – 0.204 | 13 | 1.75 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.087 | 0.091 – 0.101 | 0.075 – 0.181 | 9.4 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.217 | 0.215 – 0.228 | 0.178 – 0.255 | 16.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0.231 | 0.255 – 0.944 | 0.207 – 1.218 | 17.4 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Focused | 0.156 | 0.154 – 0.162 | 0.128 – 0.182 | 11.1 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 0.671 | 0.665 – 0.705 | 0.556 – 0.788 | 47.8 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.299 | 0.314 – 0.347 | 0.259 – 0.679 | 28.9 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Focused | 0.114 | 0.112 – 0.119 | 0.093 – 0.134 | 7.3 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.302 | 0.315 – 0.349 | 0.261 – 0.664 | 22.1 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.62 | 0.614 – 0.649 | 0.513 – 0.721 | 46.6 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.281 | 0.294 – 0.326 | 0.243 – 0.618 | 23.1 | 2.3 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.493 | 0.486 – 0.514 | 0.403 – 0.574 | 20.5 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Focused | 0.135 | 0.133 – 0.141 | 0.11 – 0.157 | 8.1 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.07 | 0.069 – 0.073 | 0.058 – 0.083 | 6.8 | 22.52 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.568 | 0.562 – 0.595 | 0.468 – 0.661 | 33.4 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.158 | 0.157 – 0.166 | 0.13 – 0.186 | 10.7 | 15.24 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.087 | 0.091 – 0.101 | 0.075 – 0.203 | 6.8 | 5.33 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.121 | 0.121 – 0.128 | 0.1 – 0.145 | 16.4 | 15.75 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0.02 | 0.022 – 0.291 | 0.017 – 0.381 | 1.1 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.537 | 0.531 – 0.56 | 0.442 – 0.625 | 30.9 | 0.06 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.084 | 0.083 – 0.088 | 0.068 – 0.098 | 3.1 | 38.43 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.155 | 0.153 – 0.163 | 0.127 – 0.182 | 8.2 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Focused | 0.078 | 0.077 – 0.081 | 0.064 – 0.091 | 4.4 | 42.82 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.22 | 0.229 – 0.255 | 0.189 – 0.54 | 15.2 | 9.83 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 4.3 | 40.95 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0.012 | 0.013 – 0.539 | 0.011 – 0.708 | 0.6 | 24.19 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.155 | 0.153 – 0.162 | 0.126 – 0.18 | 5.2 | 38.64 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.442 | 0.436 – 0.462 | 0.363 – 0.516 | 19.6 | 0.04 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.007 | 0.008 – 0.176 | 0.007 – 0.234 | 0.4 | 6.32 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Focused | 0.104 | 0.115 – 0.634 | 0.092 – 0.827 | 5.6 | 8.45 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0.021 | 0.023 – 0.158 | 0.018 – 0.209 | 0.9 | 45.83 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.242 | 0.251 – 0.277 | 0.208 – 0.47 | 10.7 | 45.1 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.073 | 0.076 – 0.084 | 0.063 – 0.138 | 3.2 | 49.88 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.058 | 0.06 – 0.067 | 0.05 – 0.1 | 2.6 | 60.12 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.125 | 0.123 – 0.131 | 0.102 – 0.146 | 5.6 | 49.22 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.276 | 0.271 – 0.287 | 0.225 – 0.32 | 6.8 | 10.16 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.343 | 0.339 – 0.358 | 0.28 – 0.399 | 13.7 | 56.65 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.076 | 0.078 – 0.087 | 0.065 – 0.144 | 3.2 | 57.68 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.405 | 0.4 – 0.423 | 0.331 – 0.472 | 18.3 | 33.12 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.059 | 0.058 – 0.062 | 0.048 – 0.069 | 1.9 | 98.37 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Focused | 0.075 | 0.074 – 0.078 | 0.061 – 0.087 | 2.9 | 109.61 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.092 | 0 – 0.122 | — | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Focused | 0.073 | 0.072 – 0.076 | 0.059 – 0.085 | 2.7 | 89.64 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.069 | 0.068 – 0.072 | 0.056 – 0.08 | 2.6 | 132.15 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.282 | 0.278 – 0.294 | 0.23 – 0.328 | 9.7 | 81.57 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.108 | 0.106 – 0.112 | 0.087 – 0.125 | 3.6 | 46.69 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.277 | 0.272 – 0.287 | 0.225 – 0.32 | 8.7 | 92.19 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.182 | 0.179 – 0.189 | 0.148 – 0.211 | 4 | 84.19 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0 | 0 – 0.341 | 0 – 0.45 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.329 | 0.324 – 0.343 | 0.268 – 0.382 | 10.7 | 68.71 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.101 | 0.099 – 0.105 | 0.082 – 0.117 | 3.1 | 53.96 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.303 | 0.298 – 0.316 | 0.247 – 0.351 | 8.8 | 79.54 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.096 | 0.094 – 0.1 | 0.078 – 0.111 | 2.6 | 56.66 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.286 | 0.282 – 0.298 | 0.233 – 0.332 | 8.5 | 148.66 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.086 | 0.085 – 0.09 | 0.07 – 0.1 | 1.9 | 61.58 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.217 | 0 – 0.285 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.075 | 0.073 – 0.078 | 0.06 – 0.087 | 2 | 115.25 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.048 | 0.047 – 0.05 | 0.039 – 0.056 | 0.3 | 68.65 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.039 | 0.039 – 0.041 | 0.032 – 0.046 | 0.8 | 169.16 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Focused | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 1.6 | 142.51 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.043 | 0.045 – 0.049 | 0.037 – 0.075 | 1.3 | 156.36 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.054 | 0.053 – 0.056 | 0.044 – 0.063 | 1.3 | 256.08 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.268 | 0 – 0.352 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.044 | 0.045 – 0.05 | 0.038 – 0.071 | 1.3 | 117.16 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.013 | 0.014 – 0.076 | 0.011 – 0.101 | 0.4 | 144.34 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.264 | 0.26 – 0.275 | 0.214 – 0.306 | 8.1 | 106.48 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.05 | 0.049 – 0.052 | 0.04 – 0.058 | 0.9 | 214.32 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Focused | 0.033 | 0.033 – 0.035 | 0.027 – 0.039 | 0.6 | 233.02 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.21 | 0.206 – 0.218 | 0.171 – 0.244 | 3.8 | 238.53 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.004 | 0.004 – 0.074 | 0.003 – 0.098 | 0.1 | 194.09 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.044 | 0.045 – 0.049 | 0.038 – 0.064 | 0.8 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.042 | 0.041 – 0.043 | 0.034 – 0.049 | 0.9 | 271.7 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.239 | 0.234 – 0.249 | 0.194 – 0.277 | 5.4 | 258.93 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.286 | 0 – 0.376 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.174 | 0.17 – 0.181 | 0.141 – 0.201 | 3.4 | 246.9 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0 | 0 – 0.113 | 0 – 0.144 | 0 | 238.93 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.032 | 0.032 – 0.035 | 0.028 – 0.041 | 0.3 | 264.63 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.052 | 0.054 – 0.06 | 0.045 – 0.088 | 1.5 | 216.57 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.04 | 0.039 – 0.041 | 0.032 – 0.046 | 0.8 | 324.18 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.029 | 0.028 – 0.03 | 0.023 – 0.033 | 0.5 | 313.24 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Focused | 0.036 | 0.035 – 0.037 | 0.029 – 0.042 | 0.6 | 355.68 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.158 | 0.155 – 0.164 | 0.128 – 0.183 | 2.9 | 180.09 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.043 | 0.042 – 0.044 | 0.035 – 0.05 | 0.8 | 276.99 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.136 | 0.133 – 0.141 | 0.11 – 0.157 | 2.2 | 271.1 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.148 | 0.145 – 0.153 | 0.12 – 0.172 | 2.4 | 271.76 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.025 | 0.024 – 0.026 | 0.02 – 0.029 | 0.4 | 331.55 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.139 | 0.136 – 0.144 | 0.113 – 0.161 | 1.9 | 299.47 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.173 | 0.17 – 0.18 | 0.141 – 0.201 | 3 | 318.41 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Focused | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.4 | 353.79 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.04 | 0.04 – 0.042 | 0.033 – 0.047 | 0.6 | 315.64 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Focused | 0.033 | 0.033 – 0.034 | 0.027 – 0.039 | 0.6 | 350.34 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.019 | 0.018 – 0.02 | 0.015 – 0.022 | 0.1 | 323.21 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.044 | 0.043 – 0.046 | 0.036 – 0.051 | 0.7 | 327.4 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.164 | 0.16 – 0.169 | 0.133 – 0.19 | 2.6 | 345.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.031 | 0.03 – 0.032 | 0.025 – 0.036 | 0.2 | 252.37 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.155 | 0.151 – 0.16 | 0.126 – 0.179 | 2.4 | 353.73 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Focused | 0.03 | 0.029 – 0.031 | 0.024 – 0.035 | 0.6 | 501.4 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.165 | 0 – 0.217 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.109 | 0 – 0.143 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.1 | 300.32 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.6 | 179.58 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.14 | 0.137 – 0.145 | 0.113 – 0.162 | 2.5 | 304.19 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.027 | 0.026 – 0.028 | 0.022 – 0.031 | 0.5 | 332.22 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Focused | 0.029 | 0.029 – 0.03 | 0.024 – 0.034 | 0.5 | 448.07 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.149 | 0.146 – 0.155 | 0.121 – 0.173 | 2.6 | 327.89 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.137 | 0.134 – 0.142 | 0.111 – 0.159 | 2.6 | 262.38 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.047 | 0 – 0.062 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.063 | 0 – 0.082 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.039 | 0.038 – 0.04 | 0.031 – 0.045 | 0.7 | 406.6 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.119 | 0.117 – 0.124 | 0.097 – 0.139 | 1.3 | 251 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.2 | 0 – 0.263 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.041 | 0 – 0.054 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.058 | 0 – 0.076 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.124 | 0.121 – 0.128 | 0.101 – 0.144 | 1.4 | 359.66 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.035 | 0.035 – 0.037 | 0.029 – 0.041 | 0.5 | 368.12 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Focused | 0.023 | 0.023 – 0.024 | 0.019 – 0.027 | 0.3 | 261.95 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.035 | 0.034 – 0.036 | 0.028 – 0.04 | 0.4 | 322.73 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.024 | 0.024 – 0.025 | 0.02 – 0.028 | 0 | 167.14 | Kraken's Domain (dungeon) |

### Mốc 50

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.338 | 0.324 – 0.388 | 0.255 – 1.245 | 457.3 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.35 | 0.336 – 0.405 | 0.262 – 1.328 | 473.6 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.335 | 0.322 – 0.385 | 0.254 – 1.103 | 453.4 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.618 | 0.594 – 0.701 | 0.473 – 1.302 | 417.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.643 | 0.616 – 0.732 | 0.489 – 1.404 | 435.1 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.747 | 0.721 – 0.846 | 0.578 – 1.325 | 404.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Block | 0.793 | 0.77 – 0.896 | 0.626 – 1.247 | 357.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Slash | 0.716 | 0.698 – 0.81 | 0.556 – 1.278 | 387.7 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.915 | 0.887 – 1.025 | 0.723 – 1.42 | 353.9 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 0.845 | 0.823 – 0.955 | 0.655 – 1.45 | 381 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 1.236 | 1.213 – 1.325 | 1.024 – 1.543 | 209.1 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 0.987 | 0.957 – 1.095 | 0.793 – 1.454 | 334 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Crush | 0.82 | 0.799 – 0.917 | 0.662 – 1.245 | 317 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 0.927 | 0.913 – 0.998 | 0.772 – 1.244 | 193 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 1.107 | 1.084 – 1.224 | 0.896 – 1.567 | 299.6 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 1.19 | 1.173 – 1.292 | 0.979 – 1.646 | 230.1 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.286 | 1.256 – 1.385 | 1.058 – 1.672 | 232.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 1.002 | 0.979 – 1.097 | 0.812 – 1.439 | 271.1 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Stab | 0.753 | 0.743 – 0.79 | 0.624 – 0.885 | 67.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 1.289 | 1.265 – 1.381 | 1.073 – 1.619 | 183.6 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 0.999 | 0.983 – 1.062 | 0.833 – 1.241 | 150.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 0.894 | 0.881 – 0.962 | 0.748 – 1.197 | 172.8 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 1.062 | 1.044 – 1.155 | 0.873 – 1.476 | 239.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 1.378 | 1.354 – 1.463 | 1.15 – 1.676 | 162.2 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Stab | 1.32 | 1.3 – 1.404 | 1.1 – 1.637 | 148.9 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 0.823 | 0.812 – 0.882 | 0.688 – 1.076 | 159.2 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 1.277 | 1.256 – 1.35 | 1.06 – 1.545 | 138.2 | 0 | Murkwoods |
| Treant | 36 | Melee · Crush | 0.665 | 0.744 – 1.279 | 0.6 – 1.705 | 72 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 1.204 | 1.185 – 1.266 | 0.995 – 1.443 | 120.7 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 1.183 | 1.165 – 1.258 | 0.983 – 1.437 | 139.2 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 1.593 | 1.564 – 1.683 | 1.324 – 1.893 | 143.7 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.327 | 0.345 – 0.386 | 0.283 – 0.924 | 29.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 1.381 | 1.357 – 1.451 | 1.139 – 1.645 | 116.8 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 1.151 | 1.134 – 1.215 | 0.955 – 1.386 | 103.9 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 0.809 | 0.799 – 0.854 | 0.669 – 0.971 | 81.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 1.308 | 1.289 – 1.39 | 1.086 – 1.59 | 136.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 1.197 | 1.181 – 1.265 | 0.992 – 1.441 | 101.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 1.303 | 1.283 – 1.377 | 1.082 – 1.573 | 117.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 0.42 | 0.417 – 0.443 | 0.348 – 0.5 | 34.5 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 1.071 | 1.057 – 1.113 | 0.878 – 1.241 | 35.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Stab | 1.3 | 1.284 – 1.36 | 1.079 – 1.52 | 66.4 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 1.194 | 1.173 – 1.254 | 0.985 – 1.43 | 115.4 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 1.323 | 1.306 – 1.397 | 1.096 – 1.594 | 99.5 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.545 | 0.574 – 0.647 | 0.475 – 1.392 | 59 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 0.649 | 0.645 – 0.688 | 0.538 – 0.775 | 50.2 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 0.381 | 0.423 – 1.188 | 0.341 – 1.54 | 28.6 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Stab | 1.31 | 1.287 – 1.369 | 1.078 – 1.551 | 93.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 1.123 | 1.109 – 1.179 | 0.929 – 1.34 | 80 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.491 | 0.518 – 0.573 | 0.427 – 1.232 | 47.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 1.165 | 1.149 – 1.221 | 0.965 – 1.371 | 75 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.475 | 0.495 – 0.547 | 0.411 – 1.192 | 34.7 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 1.137 | 1.119 – 1.188 | 0.938 – 1.336 | 85.5 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.451 | 0.473 – 0.522 | 0.39 – 1.131 | 37 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 0.863 | 0.853 – 0.902 | 0.712 – 1.003 | 36 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Stab | 1.249 | 1.232 – 1.307 | 1.035 – 1.466 | 75.1 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 0.79 | 0.781 – 0.834 | 0.654 – 0.959 | 76.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 1.05 | 1.039 – 1.099 | 0.874 – 1.225 | 61.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.296 | 0.294 – 0.311 | 0.245 – 0.347 | 20.1 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.241 | 0.252 – 0.28 | 0.208 – 0.632 | 18.6 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Stab | 0.28 | 0.279 – 0.297 | 0.233 – 0.336 | 37.8 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 0.102 | 0.112 – 0.76 | 0.09 – 0.996 | 5.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 1.034 | 1.024 – 1.085 | 0.862 – 1.217 | 59.6 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 1.026 | 1.015 – 1.072 | 0.846 – 1.192 | 37.5 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Stab | 0.341 | 0.337 – 0.356 | 0.28 – 0.398 | 18.1 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Slash | 0.892 | 0.884 – 0.937 | 0.74 – 1.051 | 50.3 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.349 | 0.366 – 0.405 | 0.302 – 0.999 | 24.2 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 1.059 | 1.046 – 1.106 | 0.876 – 1.232 | 50.3 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 0.149 | 0.165 – 0.959 | 0.133 – 1.253 | 7.8 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.523 | 0.515 – 0.545 | 0.427 – 0.608 | 17.7 | 3.16 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.687 | 0.679 – 0.716 | 0.565 – 0.8 | 30.5 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 0.322 | 0.357 – 1.115 | 0.288 – 1.457 | 15.8 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0.249 | 0.274 – 1.025 | 0.222 – 1.335 | 13.5 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.191 | 0.211 – 0.538 | 0.17 – 0.708 | 8.2 | 3.64 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.401 | 0.418 – 0.461 | 0.345 – 0.88 | 17.8 | 0.71 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.154 | 0.159 – 0.176 | 0.132 – 0.306 | 6.8 | 5.71 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.51 | 0.531 – 0.587 | 0.441 – 1.096 | 22.6 | 0.01 | Mausoleum |
| Sea Pegasus | 62 | Melee · Stab | 0.277 | 0.274 – 0.29 | 0.227 – 0.324 | 12.5 | 7.2 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.556 | 0.547 – 0.579 | 0.454 – 0.645 | 13.7 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 0.657 | 0.65 – 0.688 | 0.542 – 0.766 | 26.1 | 1.72 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.222 | 0.231 – 0.256 | 0.191 – 0.478 | 9.4 | 9.81 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 0.821 | 0.814 – 0.86 | 0.677 – 0.96 | 37 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 0.778 | 0.767 – 0.808 | 0.635 – 0.903 | 24.8 | 1.73 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 0.785 | 0.776 – 0.818 | 0.646 – 0.914 | 30.3 | 3.7 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Crush | 0.099 | 0.109 – 0.887 | 0.088 – 1.164 | 3.9 | 0.93 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 0.784 | 0.775 – 0.817 | 0.644 – 0.914 | 28.7 | 0.9 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 0.862 | 0.85 – 0.895 | 0.707 – 1.001 | 31.9 | 10.95 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.586 | 0.578 – 0.612 | 0.479 – 0.682 | 20.1 | 12.33 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.37 | 0.365 – 0.386 | 0.302 – 0.432 | 12.5 | 5.7 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.577 | 0.568 – 0.601 | 0.471 – 0.67 | 18.1 | 12.33 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.386 | 0.38 – 0.402 | 0.315 – 0.448 | 8.6 | 10.7 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Crush | 0.007 | 0.007 – 0.43 | 0.006 – 0.569 | 0.2 | 14.38 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 0.634 | 0.626 – 0.661 | 0.52 – 0.739 | 20.7 | 6.56 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.347 | 0.342 – 0.362 | 0.283 – 0.404 | 10.7 | 7.66 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.56 | 0.552 – 0.584 | 0.458 – 0.651 | 16.3 | 9.41 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.334 | 0.329 – 0.348 | 0.272 – 0.388 | 9.2 | 9.14 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.491 | 0.485 – 0.512 | 0.401 – 0.573 | 14.6 | 34.77 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.312 | 0.307 – 0.324 | 0.254 – 0.362 | 6.8 | 11.72 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.284 | 0 – 0.372 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Stab | 0.153 | 0.15 – 0.159 | 0.124 – 0.177 | 4.2 | 42.78 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.189 | 0.185 – 0.196 | 0.153 – 0.219 | 1.4 | 13.81 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 0.569 | 0.558 – 0.591 | 0.464 – 0.659 | 11.8 | 25.09 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 0.601 | 0.593 – 0.627 | 0.491 – 0.7 | 20.3 | 12.37 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.087 | 0.09 – 0.099 | 0.075 – 0.153 | 2.5 | 68.85 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.167 | 0.164 – 0.174 | 0.135 – 0.193 | 3.9 | 136.72 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.282 | 0 – 0.369 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.102 | 0.105 – 0.116 | 0.087 – 0.182 | 3.1 | 44.87 | Dreary Barrens |
| Nightwing | 79 | Melee · Slash | 0.393 | 0.433 – 0.843 | 0.351 – 1.11 | 11.9 | 20.27 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.527 | 0.519 – 0.55 | 0.431 – 0.613 | 16.2 | 21.89 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Stab | 0.121 | 0.119 – 0.126 | 0.098 – 0.141 | 2.2 | 108.23 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.489 | 0.48 – 0.508 | 0.398 – 0.567 | 8.8 | 58.49 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 1.192 | 1.167 – 1.236 | 0.974 – 1.383 | 21.5 | 88.28 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 0.305 | 0.337 – 0.743 | 0.272 – 0.978 | 9 | 31.66 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.09 | 0.093 – 0.101 | 0.078 – 0.133 | 1.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 0.347 | 0.342 – 0.361 | 0.282 – 0.403 | 7.5 | 64.06 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.482 | 0.473 – 0.501 | 0.393 – 0.558 | 10.9 | 86.05 | Dreary Barrens |
| Scar Golem | 82 | Melee · Stab | 0 | 0 – 0.287 | 0 – 0.381 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.337 | 0.331 – 0.35 | 0.274 – 0.39 | 6.5 | 93.84 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Crush | 0.018 | 0.02 – 0.188 | 0.016 – 0.239 | 0.1 | 86.61 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.07 | 0.071 – 0.077 | 0.06 – 0.091 | 0.7 | 146.67 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.153 | 0.159 – 0.175 | 0.132 – 0.277 | 4.3 | 115.65 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Stab | 0.079 | 0.077 – 0.082 | 0.064 – 0.091 | 1.5 | 187.2 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 0.426 | 0.419 – 0.443 | 0.347 – 0.495 | 7.8 | 101.47 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.313 | 0.306 – 0.324 | 0.254 – 0.363 | 5.5 | 108.23 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.322 | 0.316 – 0.335 | 0.262 – 0.373 | 5.9 | 51.79 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.179 | 0.176 – 0.186 | 0.145 – 0.208 | 3.1 | 162.35 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.292 | 0.286 – 0.302 | 0.237 – 0.338 | 4.8 | 109.07 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.323 | 0.317 – 0.335 | 0.263 – 0.375 | 5.1 | 104.7 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 0.381 | 0.373 – 0.395 | 0.31 – 0.442 | 5.9 | 114.79 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.304 | 0.298 – 0.316 | 0.247 – 0.352 | 4.2 | 122.03 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.381 | 0.373 – 0.395 | 0.31 – 0.442 | 6.6 | 127.11 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.371 | 0.364 – 0.386 | 0.302 – 0.431 | 5.2 | 123.85 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.157 | 0.154 – 0.163 | 0.128 – 0.182 | 2.2 | 187.64 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Slash | 0.441 | 0.433 – 0.458 | 0.359 – 0.512 | 7.4 | 126 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 0.31 | 0.303 – 0.321 | 0.252 – 0.36 | 1.3 | 116.42 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Stab | 0.11 | 0.108 – 0.114 | 0.089 – 0.128 | 1.8 | 203.2 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.355 | 0.348 – 0.369 | 0.288 – 0.411 | 5.7 | 144.68 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.259 | 0.254 – 0.268 | 0.21 – 0.3 | 1.9 | 137.17 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.33 | 0.324 – 0.344 | 0.268 – 0.383 | 5.1 | 152.93 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.364 | 0.357 – 0.378 | 0.296 – 0.422 | 6.7 | 213.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.173 | 0 – 0.227 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Stab | 0 | 0 – 0.12 | 0 – 0.157 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 0.338 | 0.331 – 0.35 | 0.274 – 0.392 | 2.2 | 103.07 | Storm Valley |
| Storm Elemental | 92 | Melee · Stab | 0.088 | 0.087 – 0.092 | 0.072 – 0.103 | 1.5 | 82.55 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.283 | 0.279 – 0.295 | 0.23 – 0.329 | 5.2 | 121.74 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 0.369 | 0.363 – 0.384 | 0.3 – 0.428 | 7.1 | 110.21 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 0.356 | 0.349 – 0.37 | 0.289 – 0.413 | 6.2 | 191.15 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.259 | 0.254 – 0.268 | 0.21 – 0.3 | 4.6 | 156.96 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.298 | 0.292 – 0.31 | 0.242 – 0.345 | 5.6 | 100.96 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Crush | 0.051 | 0.056 – 0.52 | 0.045 – 0.687 | 1.1 | 123.22 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Stab | 0 | 0 – 0.165 | 0 – 0.218 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Stab | 0.084 | 0.082 – 0.087 | 0.068 – 0.097 | 1.4 | 265.75 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.241 | 0.237 – 0.25 | 0.196 – 0.28 | 2.6 | 103 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Stab | 0 | 0 – 0.262 | 0 – 0.343 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Crush | 0 | 0 – 0.429 | 0 – 0.565 | 0 | 126.94 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.153 | 0 – 0.202 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.273 | 0.267 – 0.283 | 0.222 – 0.317 | 3 | 159.89 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.141 | 0.138 – 0.146 | 0.114 – 0.163 | 1.8 | 227.76 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 0.332 | 0.326 – 0.345 | 0.27 – 0.385 | 4.2 | 75.19 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.139 | 0.136 – 0.143 | 0.113 – 0.161 | 1.4 | 200.34 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Stab | 0.063 | 0.062 – 0.065 | 0.051 – 0.073 | 0.1 | 89.19 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.342 | 0.328 – 0.395 | 0.258 – 0.945 | 463.1 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.35 | 0.336 – 0.405 | 0.262 – 1.033 | 473.6 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Long-Range | 0.348 | 0.334 – 0.402 | 0.261 – 1.149 | 470.4 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.592 | 0.572 – 0.67 | 0.459 – 1.023 | 400.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.61 | 0.587 – 0.693 | 0.469 – 1.123 | 412.5 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.688 | 0.669 – 0.772 | 0.533 – 1.075 | 372.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.807 | 0.785 – 0.908 | 0.633 – 1.318 | 364.3 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.657 | 0.637 – 0.737 | 0.519 – 1.001 | 355.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.824 | 0.802 – 0.91 | 0.665 – 1.149 | 318.4 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.747 | 0.723 – 0.838 | 0.599 – 1.153 | 337.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 1.002 | 0.987 – 1.063 | 0.836 – 1.232 | 169.5 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Powerful | 0.842 | 0.823 – 0.925 | 0.68 – 1.155 | 284.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 0.859 | 0.833 – 0.954 | 0.691 – 1.296 | 332 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 1.087 | 1.07 – 1.176 | 0.894 – 1.454 | 226.2 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 0.881 | 0.866 – 0.954 | 0.725 – 1.198 | 238.6 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 0.841 | 0.827 – 0.897 | 0.702 – 1.059 | 162.6 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 1.038 | 1.018 – 1.109 | 0.863 – 1.286 | 187.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.796 | 0.783 – 0.86 | 0.658 – 1.046 | 215.5 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 1.123 | 1.101 – 1.177 | 0.929 – 1.323 | 101.4 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 0.81 | 0.802 – 0.862 | 0.674 – 1.008 | 115.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 1.138 | 1.121 – 1.219 | 0.951 – 1.456 | 171.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Accurate | 1.028 | 1.007 – 1.101 | 0.854 – 1.28 | 198.7 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 0.678 | 0.671 – 0.733 | 0.566 – 0.938 | 153 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 0.9 | 0.889 – 0.95 | 0.746 – 1.084 | 105.9 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 0.72 | 0.711 – 0.759 | 0.595 – 0.863 | 81.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 0.984 | 0.968 – 1.059 | 0.819 – 1.31 | 190.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 0.823 | 0.81 – 0.863 | 0.678 – 0.974 | 89.1 | 0 | Murkwoods |
| Treant | 36 | Ranged · Powerful | 0.31 | 0.345 – 0.888 | 0.28 – 1.152 | 33.6 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.668 | 0.661 – 0.705 | 0.554 – 0.79 | 67 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 0.808 | 0.797 – 0.853 | 0.668 – 0.972 | 95 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 1.183 | 1.159 – 1.238 | 0.98 – 1.388 | 106.7 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.432 | 0.456 – 0.51 | 0.376 – 1.243 | 39 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 0.773 | 0.766 – 0.818 | 0.642 – 0.926 | 65.4 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 0.617 | 0.612 – 0.65 | 0.513 – 0.727 | 55.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 1.074 | 1.063 – 1.135 | 0.892 – 1.312 | 107.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 0.739 | 0.731 – 0.78 | 0.612 – 0.895 | 76.9 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 0.68 | 0.674 – 0.716 | 0.566 – 0.799 | 57.5 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 0.709 | 0.703 – 0.751 | 0.589 – 0.847 | 64 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 0.84 | 0.829 – 0.883 | 0.696 – 0.991 | 68.9 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 0.469 | 0.463 – 0.489 | 0.383 – 0.545 | 15.5 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 0.639 | 0.631 – 0.663 | 0.524 – 0.742 | 32.6 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 0.66 | 0.653 – 0.696 | 0.548 – 0.781 | 63.8 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 0.741 | 0.734 – 0.776 | 0.617 – 0.87 | 55.7 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.306 | 0.323 – 0.359 | 0.266 – 0.77 | 33.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 1.019 | 1.006 – 1.069 | 0.843 – 1.21 | 78.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0.127 | 0.14 – 0.831 | 0.113 – 1.072 | 9.5 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.587 | 0.58 – 0.614 | 0.485 – 0.684 | 41.8 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 0.7 | 0.694 – 0.735 | 0.581 – 0.817 | 49.9 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.264 | 0.277 – 0.306 | 0.228 – 0.636 | 25.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 0.524 | 0.521 – 0.552 | 0.434 – 0.616 | 33.8 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.279 | 0.291 – 0.324 | 0.241 – 0.59 | 20.4 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 0.572 | 0.567 – 0.602 | 0.474 – 0.671 | 43 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.261 | 0.273 – 0.303 | 0.226 – 0.554 | 21.4 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.579 | 0.572 – 0.603 | 0.475 – 0.675 | 24.1 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.512 | 0.508 – 0.538 | 0.423 – 0.6 | 30.8 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.337 | 0.336 – 0.357 | 0.279 – 0.405 | 32.6 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.506 | 0.501 – 0.531 | 0.417 – 0.59 | 29.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.156 | 0.155 – 0.163 | 0.128 – 0.183 | 10.5 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.377 | 0.396 – 0.438 | 0.327 – 0.994 | 29.1 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 0.575 | 0.569 – 0.608 | 0.476 – 0.695 | 77.8 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0.155 | 0.171 – 0.978 | 0.138 – 1.272 | 8.8 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 0.491 | 0.487 – 0.516 | 0.406 – 0.574 | 28.3 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.452 | 0.445 – 0.471 | 0.369 – 0.524 | 16.5 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 0.691 | 0.684 – 0.723 | 0.57 – 0.804 | 36.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.32 | 0.317 – 0.335 | 0.264 – 0.375 | 18.1 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.227 | 0.236 – 0.263 | 0.195 – 0.558 | 15.7 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.469 | 0.464 – 0.491 | 0.387 – 0.548 | 22.3 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0.014 | 0.016 – 0.571 | 0.013 – 0.75 | 0.8 | 0.02 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 0.844 | 0.834 – 0.88 | 0.692 – 0.984 | 28.6 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.463 | 0.457 – 0.483 | 0.378 – 0.537 | 20.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Powerful | 0.069 | 0.077 – 0.511 | 0.061 – 0.673 | 3.4 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0.087 | 0.096 – 0.552 | 0.077 – 0.723 | 4.7 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 0.309 | 0.341 – 0.813 | 0.276 – 1.059 | 13.3 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.253 | 0.262 – 0.288 | 0.217 – 0.495 | 11.2 | 4.15 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Long-Range | 0.321 | 0.335 – 0.367 | 0.277 – 0.635 | 14.3 | 0.01 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.23 | 0.239 – 0.265 | 0.198 – 0.476 | 10.2 | 0.81 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 0.575 | 0.569 – 0.601 | 0.474 – 0.672 | 26 | 0.02 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.251 | 0.246 – 0.26 | 0.204 – 0.291 | 6.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.303 | 0.299 – 0.316 | 0.247 – 0.352 | 12.1 | 6.92 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.36 | 0.376 – 0.415 | 0.31 – 0.78 | 15.2 | 0.05 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 0.373 | 0.369 – 0.39 | 0.307 – 0.437 | 16.8 | 0.56 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.328 | 0.323 – 0.342 | 0.267 – 0.38 | 10.4 | 7.07 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.325 | 0.321 – 0.339 | 0.265 – 0.379 | 12.6 | 10.93 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Powerful | 0.004 | 0.004 – 0.358 | 0.003 – 0.474 | 0.1 | 5.26 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.321 | 0.316 – 0.335 | 0.263 – 0.374 | 11.7 | 5.12 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.372 | 0.366 – 0.388 | 0.304 – 0.431 | 13.8 | 21.2 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.257 | 0.254 – 0.269 | 0.21 – 0.299 | 8.8 | 22.69 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 0.627 | 0.619 – 0.654 | 0.512 – 0.73 | 21.2 | 0.03 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.253 | 0.249 – 0.264 | 0.206 – 0.294 | 8 | 23.56 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.166 | 0.163 – 0.172 | 0.135 – 0.193 | 3.7 | 21.05 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Powerful | 0 | 0 – 0.281 | 0 – 0.371 | — | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 0.347 | 0.342 – 0.362 | 0.283 – 0.405 | 11.3 | 14.05 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 0.593 | 0.585 – 0.619 | 0.485 – 0.689 | 18.2 | 0.05 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.375 | 0.369 – 0.39 | 0.306 – 0.435 | 10.9 | 18.96 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 0.574 | 0.565 – 0.598 | 0.469 – 0.666 | 15.8 | 0.41 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.268 | 0.264 – 0.279 | 0.218 – 0.31 | 8 | 51.42 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 0.531 | 0.523 – 0.554 | 0.433 – 0.617 | 11.5 | 0.94 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.191 | 0 – 0.251 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 0.342 | 0.337 – 0.357 | 0.279 – 0.397 | 9.4 | 17.21 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 0.347 | 0.34 – 0.359 | 0.281 – 0.402 | 2.5 | 1.94 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.233 | 0.229 – 0.242 | 0.189 – 0.27 | 4.8 | 37.53 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.415 | 0.409 – 0.433 | 0.339 – 0.482 | 14.1 | 22.65 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.196 | 0.202 – 0.223 | 0.168 – 0.345 | 5.7 | 34.53 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 0.576 | 0.566 – 0.599 | 0.47 – 0.668 | 13.6 | 76.84 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.187 | 0 – 0.246 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Long-Range | 0.222 | 0.229 – 0.253 | 0.191 – 0.395 | 6.7 | 19.35 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0.148 | 0.164 – 0.383 | 0.131 – 0.507 | 4.5 | 30.59 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.236 | 0.233 – 0.246 | 0.192 – 0.274 | 7.3 | 34.43 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 0.274 | 0.268 – 0.284 | 0.223 – 0.318 | 4.9 | 61.44 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.194 | 0.191 – 0.202 | 0.158 – 0.225 | 3.5 | 75.55 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.205 | 0.201 – 0.213 | 0.167 – 0.238 | 3.7 | 111.41 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Powerful | 0.064 | 0.07 – 0.25 | 0.056 – 0.331 | 1.9 | 45.32 | Dreary Barrens |
| Moongazer | 81 | Ranged · Long-Range | 0.205 | 0.211 – 0.229 | 0.177 – 0.302 | 3.7 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 0.605 | 0.595 – 0.63 | 0.493 – 0.701 | 13.1 | 82.32 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.216 | 0.212 – 0.224 | 0.175 – 0.25 | 4.9 | 119.15 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | 0 | 0 – 0.193 | 0 – 0.256 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.223 | 0.219 – 0.232 | 0.181 – 0.259 | 4.3 | 122.66 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.001 | 0.001 – 0.173 | 0 – 0.221 | 0 | 111.9 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Long-Range | 0.162 | 0.164 – 0.178 | 0.14 – 0.212 | 1.6 | 93.02 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.263 | 0.272 – 0.3 | 0.226 – 0.485 | 7.4 | 67.34 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 0.371 | 0.363 – 0.385 | 0.302 – 0.43 | 7.2 | 116.29 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.176 | 0.172 – 0.182 | 0.143 – 0.204 | 3.2 | 123.96 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 0.527 | 0.517 – 0.547 | 0.429 – 0.611 | 9.3 | 132.97 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.141 | 0.138 – 0.146 | 0.115 – 0.164 | 2.6 | 71.15 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.328 | 0.322 – 0.341 | 0.267 – 0.38 | 5.7 | 104.25 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.192 | 0.189 – 0.199 | 0.156 – 0.223 | 3.2 | 138.98 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.14 | 0.137 – 0.144 | 0.113 – 0.162 | 2.2 | 134.31 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 2.4 | 137.94 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.131 | 0.128 – 0.135 | 0.106 – 0.151 | 1.8 | 153.94 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.165 | 0.162 – 0.171 | 0.134 – 0.192 | 2.9 | 163.09 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.146 | 0.143 – 0.152 | 0.119 – 0.17 | 2 | 148.43 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.29 | 0.284 – 0.301 | 0.236 – 0.337 | 4 | 124.94 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.149 | 0.146 – 0.154 | 0.121 – 0.173 | 2.5 | 151.65 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.125 | 0.122 – 0.129 | 0.101 – 0.144 | 0.5 | 137.79 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.246 | 0.241 – 0.255 | 0.2 – 0.286 | 4 | 135.01 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 2.5 | 182.46 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.237 | 0.233 – 0.246 | 0.193 – 0.276 | 1.7 | 90.66 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.178 | 0.175 – 0.185 | 0.145 – 0.207 | 2.8 | 186.38 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.142 | 0.14 – 0.148 | 0.116 – 0.165 | 2.6 | 246.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.117 | 0 – 0.153 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | 0 | 0 – 0.081 | 0 – 0.107 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.137 | 0.134 – 0.141 | 0.111 – 0.159 | 0.9 | 122.98 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.204 | 0.2 – 0.212 | 0.166 – 0.237 | 3.5 | 49.38 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.125 | 0.122 – 0.129 | 0.101 – 0.145 | 2.3 | 155.04 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.151 | 0.148 – 0.157 | 0.123 – 0.175 | 2.9 | 132.67 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.117 | 0.115 – 0.122 | 0.095 – 0.136 | 2 | 221.37 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.17 | 0.167 – 0.176 | 0.138 – 0.197 | 3 | 188.85 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.128 | 0.125 – 0.133 | 0.104 – 0.148 | 2.4 | 127.99 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Powerful | 0.001 | 0.002 – 0.202 | 0.001 – 0.268 | 0 | 145.86 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Powerful | 0.001 | 0.001 – 0.281 | 0.001 – 0.369 | 0 | 120.92 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 0.195 | 0.191 – 0.202 | 0.158 – 0.226 | 3.3 | 190.91 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.159 | 0.156 – 0.165 | 0.129 – 0.185 | 1.7 | 128.51 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | 0 | 0 – 0.174 | 0 – 0.23 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0 | 0 – 0.245 | 0 – 0.323 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Powerful | 0 | 0 – 0.264 | 0 – 0.346 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.117 | 0.115 – 0.121 | 0.095 – 0.136 | 1.3 | 195.15 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.26 | 0.255 – 0.269 | 0.211 – 0.302 | 3.4 | 159.62 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.109 | 0.107 – 0.113 | 0.088 – 0.126 | 1.4 | 92.37 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.255 | 0.251 – 0.265 | 0.207 – 0.296 | 2.7 | 141.4 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.149 | 0.145 – 0.154 | 0.121 – 0.172 | 0.2 | 60.32 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.373 | 0.361 – 0.436 | 0.275 – 1.271 | 505.2 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.355 | 0.345 – 0.415 | 0.265 – 1.058 | 481 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.361 | 0.351 – 0.422 | 0.269 – 1.325 | 488.9 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.669 | 0.643 – 0.769 | 0.507 – 1.365 | 452.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.619 | 0.601 – 0.705 | 0.474 – 1.121 | 419.1 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.775 | 0.749 – 0.883 | 0.594 – 1.4 | 419.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 0.834 | 0.812 – 0.947 | 0.648 – 1.303 | 376.4 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.773 | 0.75 – 0.887 | 0.592 – 1.46 | 418.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 0.963 | 0.937 – 1.088 | 0.751 – 1.429 | 372.5 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.65 | 0.637 – 0.72 | 0.524 – 0.957 | 293.3 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 1.282 | 1.261 – 1.376 | 1.058 – 1.623 | 216.8 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.038 | 1.006 – 1.161 | 0.822 – 1.505 | 351.3 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Empowered | 0.767 | 0.752 – 0.854 | 0.62 – 1.197 | 296.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 0.872 | 0.862 – 0.942 | 0.726 – 1.209 | 181.6 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.576 | 0.568 – 0.618 | 0.481 – 0.775 | 155.8 | 0 | Slime Forest |
| Bee | 23 | Magic · Empowered | 0.4 | 0.397 – 0.428 | 0.332 – 0.511 | 77.4 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.342 | 1.317 – 1.45 | 1.1 – 1.726 | 242.2 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.048 | 1.024 – 1.152 | 0.847 – 1.449 | 283.7 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.603 | 0.599 – 0.639 | 0.501 – 0.721 | 54.4 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Empowered | 0.318 | 0.317 – 0.339 | 0.267 – 0.392 | 45.4 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.679 | 0.672 – 0.721 | 0.564 – 0.84 | 102.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.624 | 0.622 – 0.665 | 0.52 – 0.802 | 120.6 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 0.286 | 0.285 – 0.305 | 0.238 – 0.378 | 64.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.381 | 0.379 – 0.405 | 0.318 – 0.464 | 44.8 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Empowered | 0.32 | 0.319 – 0.34 | 0.267 – 0.387 | 36.1 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.56 | 0.559 – 0.605 | 0.465 – 0.764 | 108.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 1.204 | 1.188 – 1.278 | 1 – 1.461 | 130.3 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.268 | 0.298 – 0.653 | 0.241 – 0.868 | 29 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 1.049 | 1.037 – 1.107 | 0.87 – 1.264 | 105.2 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 1.172 | 1.156 – 1.246 | 0.974 – 1.441 | 137.9 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 1.056 | 1.042 – 1.114 | 0.873 – 1.279 | 95.2 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.186 | 0.196 – 0.217 | 0.161 – 0.541 | 16.8 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 0.304 | 0.303 – 0.322 | 0.252 – 0.364 | 25.7 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 0.957 | 0.943 – 1.002 | 0.79 – 1.132 | 86.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.462 | 0.459 – 0.491 | 0.386 – 0.556 | 46.3 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Empowered | 0.29 | 0.289 – 0.308 | 0.241 – 0.349 | 30.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 1.092 | 1.073 – 1.141 | 0.899 – 1.291 | 92.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 0.274 | 0.273 – 0.29 | 0.227 – 0.328 | 24.7 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.341 | 0.34 – 0.361 | 0.282 – 0.409 | 28 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Empowered | 0.162 | 0.16 – 0.169 | 0.132 – 0.189 | 5.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.245 | 0.242 – 0.256 | 0.201 – 0.286 | 12.5 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 1.1 | 1.087 – 1.161 | 0.913 – 1.326 | 106.3 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.3 | 0.298 – 0.316 | 0.248 – 0.355 | 22.6 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Empowered | 0.118 | 0.125 – 0.138 | 0.102 – 0.297 | 12.8 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.371 | 0.369 – 0.39 | 0.307 – 0.439 | 28.7 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0.544 | 0.601 – 1.342 | 0.488 – 1.736 | 40.9 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 0.251 | 0.249 – 0.264 | 0.208 – 0.297 | 17.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 1.099 | 1.086 – 1.153 | 0.909 – 1.306 | 78.3 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.391 | 0.413 – 0.461 | 0.34 – 0.964 | 37.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 0.187 | 0.186 – 0.196 | 0.154 – 0.22 | 12 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.394 | 0.413 – 0.457 | 0.342 – 0.942 | 28.9 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 0.846 | 0.839 – 0.896 | 0.703 – 1.01 | 63.6 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.372 | 0.392 – 0.432 | 0.323 – 0.9 | 30.5 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 0.866 | 0.856 – 0.905 | 0.714 – 1.006 | 36.1 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 0.222 | 0.22 – 0.233 | 0.182 – 0.261 | 13.4 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Empowered | 0.114 | 0.113 – 0.12 | 0.094 – 0.136 | 11 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 0.827 | 0.819 – 0.868 | 0.685 – 0.964 | 48.6 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.278 | 0.276 – 0.292 | 0.23 – 0.329 | 18.8 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.134 | 0.14 – 0.156 | 0.116 – 0.355 | 10.4 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.217 | 0.216 – 0.232 | 0.18 – 0.268 | 29.3 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0.109 | 0.12 – 0.521 | 0.097 – 0.684 | 6.1 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 0.76 | 0.753 – 0.796 | 0.63 – 0.887 | 43.8 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.166 | 0.164 – 0.173 | 0.135 – 0.193 | 6.1 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.277 | 0.273 – 0.289 | 0.227 – 0.324 | 14.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.131 | 0.13 – 0.137 | 0.107 – 0.153 | 7.4 | 0.02 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.333 | 0.349 – 0.387 | 0.288 – 0.946 | 23.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.179 | 0.176 – 0.187 | 0.146 – 0.21 | 8.5 | 0.03 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0.129 | 0.144 – 0.925 | 0.115 – 1.208 | 6.7 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.283 | 0.279 – 0.295 | 0.231 – 0.33 | 9.6 | 0.03 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 0.78 | 0.773 – 0.817 | 0.642 – 0.911 | 34.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.056 | 0.062 – 0.31 | 0.049 – 0.409 | 2.7 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 0.296 | 0.327 – 0.754 | 0.265 – 0.988 | 16 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0.107 | 0.118 – 0.302 | 0.095 – 0.401 | 4.6 | 0.12 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.382 | 0.398 – 0.44 | 0.329 – 0.836 | 16.9 | 0.01 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.116 | 0.12 – 0.134 | 0.1 – 0.247 | 5.1 | 0.71 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Empowered | 0.084 | 0.087 – 0.096 | 0.072 – 0.17 | 3.7 | 4.62 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.222 | 0.219 – 0.232 | 0.182 – 0.26 | 10 | 1.36 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.414 | 0.406 – 0.43 | 0.338 – 0.48 | 10.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.505 | 0.498 – 0.527 | 0.415 – 0.59 | 20.1 | 0.05 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.121 | 0.125 – 0.139 | 0.104 – 0.261 | 5.1 | 2.17 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 0.585 | 0.579 – 0.61 | 0.48 – 0.682 | 26.4 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.119 | 0.118 – 0.124 | 0.097 – 0.139 | 3.8 | 16.62 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.125 | 0.124 – 0.131 | 0.102 – 0.146 | 4.8 | 22.06 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0 | 0 – 0.183 | 0 – 0.242 | 0 | 12.97 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.123 | 0.122 – 0.129 | 0.101 – 0.145 | 4.5 | 12.79 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.137 | 0.135 – 0.143 | 0.112 – 0.16 | 5.1 | 35.11 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.409 | 0.403 – 0.426 | 0.334 – 0.475 | 14 | 8.75 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.198 | 0.195 – 0.206 | 0.162 – 0.23 | 6.7 | 1.01 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.407 | 0.401 – 0.424 | 0.332 – 0.473 | 12.8 | 7.63 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.272 | 0.268 – 0.283 | 0.222 – 0.316 | 6 | 7.16 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0.007 | 0.008 – 0.672 | 0.006 – 0.885 | 0.2 | 10.51 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.602 | 0.593 – 0.627 | 0.491 – 0.699 | 19.6 | 3.19 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.185 | 0.183 – 0.194 | 0.151 – 0.216 | 5.7 | 1.91 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.561 | 0.553 – 0.585 | 0.458 – 0.651 | 16.3 | 5.81 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.18 | 0.176 – 0.187 | 0.146 – 0.208 | 5 | 2.58 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.53 | 0.523 – 0.552 | 0.433 – 0.616 | 15.8 | 30.81 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.165 | 0.162 – 0.172 | 0.134 – 0.192 | 3.6 | 3.86 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.476 | 0 – 0.622 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.138 | 0.137 – 0.144 | 0.113 – 0.162 | 3.8 | 24.06 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.096 | 0.094 – 0.099 | 0.078 – 0.111 | 0.7 | 5.46 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.082 | 0.081 – 0.086 | 0.067 – 0.095 | 1.7 | 52.88 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.08 | 0.079 – 0.084 | 0.065 – 0.093 | 2.7 | 35.99 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.071 | 0.073 – 0.081 | 0.061 – 0.14 | 2.1 | 42.41 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.103 | 0.102 – 0.107 | 0.084 – 0.12 | 2.4 | 86.93 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.531 | 0 – 0.693 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.078 | 0.08 – 0.089 | 0.067 – 0.146 | 2.3 | 25.71 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.05 | 0.056 – 0.141 | 0.044 – 0.188 | 1.5 | 43.38 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.385 | 0.379 – 0.401 | 0.314 – 0.447 | 11.8 | 19.15 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.096 | 0.095 – 0.1 | 0.078 – 0.112 | 1.7 | 70.99 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.064 | 0.063 – 0.066 | 0.052 – 0.074 | 1.1 | 96.7 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.405 | 0.399 – 0.422 | 0.329 – 0.47 | 7.3 | 77.27 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.03 | 0.033 – 0.139 | 0.026 – 0.185 | 0.9 | 62.7 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.076 | 0.079 – 0.086 | 0.065 – 0.122 | 1.4 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.081 | 0.079 – 0.084 | 0.066 – 0.094 | 1.8 | 107.42 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.35 | 0.343 – 0.363 | 0.285 – 0.406 | 7.9 | 88.76 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0 | 0 – 0.546 | 0 – 0.722 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.336 | 0.329 – 0.349 | 0.273 – 0.389 | 6.5 | 94.62 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0.034 | 0.037 – 0.221 | 0.03 – 0.282 | 0.2 | 84.18 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.06 | 0.062 – 0.067 | 0.052 – 0.083 | 0.6 | 105.19 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.087 | 0.09 – 0.1 | 0.075 – 0.167 | 2.5 | 74.23 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 1.5 | 129.72 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.061 | 0.06 – 0.064 | 0.05 – 0.071 | 1.1 | 151.8 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 1.1 | 165.17 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.237 | 0.233 – 0.246 | 0.193 – 0.275 | 4.3 | 48.42 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.091 | 0.09 – 0.095 | 0.074 – 0.106 | 1.6 | 113.41 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.293 | 0.287 – 0.304 | 0.238 – 0.34 | 4.8 | 110.01 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.215 | 0.211 – 0.223 | 0.175 – 0.25 | 3.4 | 105.21 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.054 | 0.053 – 0.056 | 0.043 – 0.062 | 0.8 | 166.21 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.209 | 0.204 – 0.216 | 0.169 – 0.242 | 2.9 | 123.94 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.262 | 0.257 – 0.271 | 0.213 – 0.304 | 4.5 | 133.19 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.047 | 0.046 – 0.049 | 0.038 – 0.054 | 0.7 | 177.73 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.08 | 0.079 – 0.083 | 0.065 – 0.093 | 1.1 | 134.71 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.059 | 0.057 – 0.061 | 0.048 – 0.068 | 1 | 181.78 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.043 | 0.042 – 0.044 | 0.035 – 0.049 | 0.2 | 163.3 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.088 | 0.086 – 0.091 | 0.071 – 0.102 | 1.4 | 145.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.244 | 0.239 – 0.253 | 0.199 – 0.283 | 3.9 | 152.24 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.064 | 0.062 – 0.066 | 0.052 – 0.074 | 0.5 | 100.99 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.309 | 0.303 – 0.32 | 0.251 – 0.358 | 4.8 | 156.85 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.053 | 0.052 – 0.055 | 0.043 – 0.061 | 1 | 284.84 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.339 | 0 – 0.444 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0 | 0 – 0.216 | 0 – 0.284 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.047 | 0.046 – 0.049 | 0.038 – 0.055 | 0.3 | 147.26 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 1.2 | 57.4 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.209 | 0.205 – 0.217 | 0.17 – 0.242 | 3.8 | 121.64 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.052 | 0.051 – 0.054 | 0.043 – 0.061 | 1 | 160.22 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.051 | 0.051 – 0.053 | 0.042 – 0.06 | 0.9 | 255.58 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.294 | 0.289 – 0.306 | 0.239 – 0.341 | 5.2 | 162.28 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.198 | 0.195 – 0.206 | 0.161 – 0.23 | 3.7 | 100.35 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0 | 0 – 0.1 | 0 – 0.132 | — | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0 | 0 – 0.133 | 0 – 0.176 | — | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.077 | 0.075 – 0.08 | 0.062 – 0.089 | 1.3 | 202.84 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.241 | 0.236 – 0.25 | 0.196 – 0.28 | 2.6 | 102.68 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0 | 0 – 0.425 | 0 – 0.561 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.089 | 0 – 0.117 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.124 | 0 – 0.163 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.185 | 0.182 – 0.192 | 0.15 – 0.215 | 2 | 163.2 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.9 | 170 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.041 | 0.041 – 0.043 | 0.034 – 0.048 | 0.5 | 112.91 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.07 | 0.069 – 0.073 | 0.057 – 0.082 | 0.7 | 150.19 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.05 | 0.049 – 0.052 | 0.041 – 0.058 | 0.1 | 67.71 | Kraken's Domain (dungeon) |

### Mốc 60

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.354 | 0.34 – 0.41 | 0.265 – 1.408 | 478.8 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.358 | 0.345 – 0.417 | 0.267 – 1.531 | 485.1 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.35 | 0.336 – 0.405 | 0.262 – 1.263 | 473.2 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.659 | 0.631 – 0.754 | 0.499 – 1.462 | 445.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.663 | 0.636 – 0.759 | 0.502 – 1.619 | 448.5 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Stab | 0.764 | 0.735 – 0.865 | 0.587 – 1.525 | 413.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Stab | 0.853 | 0.828 – 0.962 | 0.661 – 1.409 | 384.7 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Stab | 0.74 | 0.723 – 0.841 | 0.574 – 1.481 | 400.8 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 0.972 | 0.946 – 1.093 | 0.753 – 1.604 | 376 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 0.911 | 0.877 – 1.034 | 0.701 – 1.643 | 410.8 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Stab | 1.374 | 1.351 – 1.479 | 1.13 – 1.729 | 232.4 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 1.091 | 1.06 – 1.224 | 0.847 – 1.631 | 369.3 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Stab | 0.885 | 0.856 – 0.995 | 0.706 – 1.372 | 342.2 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 1.115 | 1.097 – 1.206 | 0.917 – 1.503 | 232.2 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 1.214 | 1.179 – 1.347 | 0.978 – 1.815 | 328.7 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 1.401 | 1.37 – 1.527 | 1.137 – 1.91 | 271 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.411 | 1.382 – 1.534 | 1.151 – 1.946 | 254.7 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 1.141 | 1.114 – 1.261 | 0.923 – 1.681 | 308.8 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Stab | 1.039 | 1.025 – 1.093 | 0.859 – 1.242 | 93.8 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 1.47 | 1.447 – 1.585 | 1.219 – 1.929 | 209.4 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 1.2 | 1.182 – 1.289 | 0.999 – 1.577 | 180.4 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 1.108 | 1.09 – 1.198 | 0.916 – 1.501 | 214.2 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 1.235 | 1.206 – 1.36 | 1 – 1.738 | 278.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 1.619 | 1.587 – 1.734 | 1.347 – 2.011 | 190.6 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Stab | 1.618 | 1.587 – 1.724 | 1.347 – 1.998 | 182.5 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 1.033 | 1.019 – 1.114 | 0.858 – 1.412 | 199.7 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 1.537 | 1.513 – 1.632 | 1.282 – 1.883 | 166.4 | 0 | Murkwoods |
| Treant | 36 | Melee · Crush | 0.932 | 1.049 – 1.474 | 0.844 – 1.984 | 101 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 1.486 | 1.462 – 1.577 | 1.238 – 1.808 | 148.9 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 1.433 | 1.411 – 1.528 | 1.196 – 1.806 | 168.6 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 1.824 | 1.79 – 1.927 | 1.52 – 2.194 | 164.6 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.432 | 0.456 – 0.507 | 0.376 – 1.335 | 39 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Block | 1.673 | 1.643 – 1.767 | 1.391 – 2.012 | 141.5 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 1.444 | 1.425 – 1.533 | 1.2 – 1.752 | 130.3 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 1.135 | 1.123 – 1.2 | 0.944 – 1.389 | 113.8 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Block | 1.535 | 1.509 – 1.635 | 1.283 – 1.924 | 159.8 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 1.549 | 1.525 – 1.638 | 1.285 – 1.857 | 131.1 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Block | 1.579 | 1.552 – 1.678 | 1.313 – 1.917 | 142.5 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 0.611 | 0.608 – 0.648 | 0.507 – 0.731 | 50.1 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 1.432 | 1.413 – 1.49 | 1.172 – 1.658 | 47.3 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Stab | 1.683 | 1.656 – 1.757 | 1.389 – 1.976 | 85.9 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 1.45 | 1.427 – 1.542 | 1.205 – 1.761 | 140.2 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 1.681 | 1.657 – 1.778 | 1.395 – 2.023 | 126.4 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Block | 0.602 | 0.635 – 0.73 | 0.523 – 1.69 | 65.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 1.007 | 0.996 – 1.058 | 0.833 – 1.202 | 77.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 0.623 | 0.695 – 1.453 | 0.562 – 1.891 | 46.8 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Stab | 1.669 | 1.637 – 1.754 | 1.378 – 1.98 | 118.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 1.499 | 1.474 – 1.575 | 1.242 – 1.789 | 106.8 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.583 | 0.615 – 0.698 | 0.508 – 1.537 | 56.4 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 1.49 | 1.468 – 1.563 | 1.228 – 1.768 | 96 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.587 | 0.62 – 0.689 | 0.512 – 1.593 | 43 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 1.447 | 1.422 – 1.52 | 1.198 – 1.727 | 108.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.562 | 0.594 – 0.668 | 0.491 – 1.522 | 46.1 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 1.179 | 1.169 – 1.238 | 0.978 – 1.379 | 49.1 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Stab | 1.617 | 1.588 – 1.693 | 1.334 – 1.919 | 97.3 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 1.079 | 1.067 – 1.138 | 0.895 – 1.314 | 104.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 1.447 | 1.425 – 1.511 | 1.194 – 1.7 | 85.2 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.452 | 0.451 – 0.479 | 0.375 – 0.543 | 30.6 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.346 | 0.363 – 0.404 | 0.3 – 0.986 | 26.8 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Stab | 0.4 | 0.397 – 0.425 | 0.334 – 0.492 | 54.1 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 0.261 | 0.288 – 1.082 | 0.234 – 1.398 | 14.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 1.387 | 1.366 – 1.452 | 1.147 – 1.634 | 79.9 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 1.449 | 1.432 – 1.52 | 1.204 – 1.686 | 53 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Crush | 0.503 | 0.499 – 0.529 | 0.416 – 0.59 | 26.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Stab | 1.27 | 1.254 – 1.336 | 1.052 – 1.5 | 71.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.462 | 0.486 – 0.54 | 0.401 – 1.429 | 32 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 1.476 | 1.457 – 1.539 | 1.224 – 1.715 | 70.1 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 0.343 | 0.38 – 1.315 | 0.307 – 1.702 | 17.9 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 0.833 | 0.823 – 0.868 | 0.684 – 0.971 | 28.2 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 0.937 | 0.928 – 0.986 | 0.776 – 1.098 | 41.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 0.591 | 0.652 – 1.471 | 0.529 – 1.896 | 29.1 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0.444 | 0.49 – 1.325 | 0.397 – 1.717 | 24 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.402 | 0.442 – 0.849 | 0.36 – 1.118 | 17.3 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.571 | 0.593 – 0.657 | 0.494 – 1.374 | 25.3 | 0 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.214 | 0.223 – 0.246 | 0.184 – 0.456 | 9.5 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.625 | 0.649 – 0.72 | 0.542 – 1.501 | 27.8 | 0 | Mausoleum |
| Sea Pegasus | 62 | Melee · Crush | 0.418 | 0.414 – 0.438 | 0.344 – 0.49 | 18.9 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 0.916 | 0.903 – 0.953 | 0.748 – 1.063 | 22.5 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 1.05 | 1.039 – 1.099 | 0.863 – 1.221 | 41.8 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.325 | 0.339 – 0.376 | 0.28 – 0.752 | 13.8 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 1.207 | 1.193 – 1.265 | 1.004 – 1.405 | 54.5 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 1.151 | 1.139 – 1.203 | 0.949 – 1.338 | 36.6 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 1.093 | 1.082 – 1.145 | 0.904 – 1.276 | 42.3 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Crush | 0.279 | 0.308 – 1.295 | 0.249 – 1.689 | 11 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 1.104 | 1.092 – 1.152 | 0.908 – 1.282 | 40.4 | 0 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 1.26 | 1.246 – 1.317 | 1.043 – 1.463 | 46.7 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 0.883 | 0.872 – 0.919 | 0.725 – 1.029 | 30.3 | 0.01 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.598 | 0.59 – 0.625 | 0.492 – 0.698 | 20.2 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 0.865 | 0.855 – 0.9 | 0.709 – 1.005 | 27.2 | 0 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.587 | 0.577 – 0.611 | 0.478 – 0.68 | 13 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Crush | 0.06 | 0.066 – 0.692 | 0.053 – 0.91 | 2.1 | 0.04 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 1.018 | 1.007 – 1.065 | 0.839 – 1.185 | 33.2 | 0 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.566 | 0.558 – 0.59 | 0.462 – 0.66 | 17.4 | 0 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 0.791 | 0.781 – 0.825 | 0.649 – 0.923 | 23 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.546 | 0.538 – 0.569 | 0.446 – 0.634 | 15.1 | 0 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 0.805 | 0.794 – 0.837 | 0.657 – 0.934 | 24 | 3.23 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.515 | 0.507 – 0.537 | 0.42 – 0.598 | 11.2 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Stab | 0 | 0 – 0.442 | 0 – 0.582 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Crush | 0.236 | 0.233 – 0.246 | 0.192 – 0.275 | 6.5 | 5.65 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.321 | 0.314 – 0.332 | 0.26 – 0.372 | 2.3 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 0.865 | 0.851 – 0.901 | 0.706 – 1.003 | 18 | 0.1 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Stab | 0.883 | 0.875 – 0.926 | 0.727 – 1.031 | 29.9 | 0 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.124 | 0.128 – 0.142 | 0.107 – 0.234 | 3.6 | 19.96 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.275 | 0.271 – 0.286 | 0.223 – 0.319 | 6.5 | 56.62 | Windy Plains |
| Baby Wurm | 79 | Melee · Stab | 0 | 0 – 0.441 | 0 – 0.576 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.145 | 0.15 – 0.166 | 0.125 – 0.277 | 4.4 | 6.69 | Dreary Barrens |
| Nightwing | 79 | Melee · Block | 0.688 | 0.759 – 1.17 | 0.617 – 1.524 | 20.9 | 0.06 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 0.846 | 0.836 – 0.881 | 0.694 – 0.987 | 26 | 0.76 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Crush | 0.191 | 0.187 – 0.198 | 0.155 – 0.222 | 3.5 | 42.63 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 0.709 | 0.698 – 0.739 | 0.579 – 0.823 | 12.8 | 13.93 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 1.579 | 1.545 – 1.637 | 1.287 – 1.827 | 28.5 | 28.44 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 0.598 | 0.659 – 1.151 | 0.535 – 1.496 | 17.6 | 0.82 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.132 | 0.137 – 0.15 | 0.114 – 0.205 | 2.4 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 0.54 | 0.531 – 0.562 | 0.44 – 0.626 | 11.7 | 12.14 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 0.791 | 0.777 – 0.823 | 0.646 – 0.917 | 17.8 | 27.71 | Dreary Barrens |
| Scar Golem | 82 | Melee · Crush | 0.005 | 0.006 – 0.497 | 0.005 – 0.657 | 0.1 | 20.94 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.49 | 0.482 – 0.509 | 0.399 – 0.568 | 9.5 | 35.18 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0.077 | 0.085 – 0.597 | 0.069 – 0.761 | 0.6 | 29.68 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.106 | 0.108 – 0.118 | 0.092 – 0.145 | 1.1 | 67.84 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.231 | 0.239 – 0.264 | 0.199 – 0.455 | 6.5 | 48.32 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Crush | 0.123 | 0.121 – 0.129 | 0.1 – 0.143 | 2.4 | 89.68 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 0.66 | 0.649 – 0.687 | 0.538 – 0.766 | 12.1 | 37.11 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.457 | 0.449 – 0.474 | 0.372 – 0.53 | 8.1 | 36.23 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.532 | 0.524 – 0.555 | 0.434 – 0.618 | 9.7 | 10.1 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.3 | 0.295 – 0.312 | 0.244 – 0.348 | 5.2 | 78.97 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.427 | 0.419 – 0.444 | 0.347 – 0.495 | 7 | 43.97 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.505 | 0.495 – 0.524 | 0.411 – 0.585 | 8 | 39.29 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 0.592 | 0.583 – 0.617 | 0.482 – 0.687 | 9.2 | 45 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.48 | 0.471 – 0.497 | 0.391 – 0.557 | 6.7 | 49.6 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.591 | 0.58 – 0.614 | 0.481 – 0.684 | 10.2 | 51.26 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.552 | 0.541 – 0.572 | 0.449 – 0.639 | 7.7 | 49.02 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.265 | 0.26 – 0.276 | 0.216 – 0.308 | 3.7 | 94.45 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Stab | 0.682 | 0.669 – 0.709 | 0.556 – 0.79 | 11.4 | 51.87 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 0.493 | 0.482 – 0.51 | 0.4 – 0.572 | 2 | 46.84 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Crush | 0.173 | 0.171 – 0.181 | 0.141 – 0.202 | 2.8 | 107.23 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.557 | 0.546 – 0.578 | 0.454 – 0.645 | 9 | 61.64 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.442 | 0.433 – 0.457 | 0.359 – 0.512 | 3.2 | 62.34 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.555 | 0.545 – 0.576 | 0.452 – 0.643 | 8.6 | 67.48 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.535 | 0.526 – 0.556 | 0.436 – 0.62 | 9.8 | 101.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.275 | 0 – 0.361 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Crush | 0.009 | 0.009 – 0.212 | 0.008 – 0.279 | 0.1 | 44.09 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 0.531 | 0.521 – 0.55 | 0.432 – 0.617 | 3.4 | 39.34 | Storm Valley |
| Storm Elemental | 92 | Melee · Crush | 0.14 | 0.137 – 0.145 | 0.113 – 0.162 | 2.4 | 28.74 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.479 | 0.469 – 0.497 | 0.39 – 0.555 | 8.8 | 47.86 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 0.58 | 0.569 – 0.603 | 0.473 – 0.672 | 11.2 | 40.33 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Stab | 0.545 | 0.536 – 0.567 | 0.444 – 0.632 | 9.4 | 91.46 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.375 | 0.37 – 0.392 | 0.305 – 0.436 | 6.7 | 78.35 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.464 | 0.456 – 0.481 | 0.378 – 0.538 | 8.7 | 37.4 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Crush | 0.182 | 0.202 – 0.855 | 0.162 – 1.126 | 3.9 | 52.62 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Crush | 0.011 | 0.013 – 0.261 | 0.01 – 0.344 | 0.2 | 93.8 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Crush | 0.134 | 0.131 – 0.139 | 0.109 – 0.155 | 2.3 | 155.44 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.356 | 0.349 – 0.369 | 0.289 – 0.413 | 3.8 | 41.74 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Crush | 0.009 | 0.01 – 0.452 | 0.008 – 0.596 | 0.2 | 55.42 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Crush | 0.036 | 0.04 – 0.708 | 0.032 – 0.937 | 0.7 | 55.16 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Stab | 0 | 0 – 0.243 | 0 – 0.319 | — | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.432 | 0.423 – 0.447 | 0.351 – 0.501 | 4.7 | 71.97 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.236 | 0.232 – 0.245 | 0.192 – 0.274 | 3 | 122.69 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Stab | 0.513 | 0.502 – 0.533 | 0.417 – 0.595 | 6.5 | 21.43 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.233 | 0.229 – 0.242 | 0.189 – 0.271 | 2.4 | 108.46 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Crush | 0.102 | 0.1 – 0.106 | 0.083 – 0.118 | 0.1 | 40.3 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.349 | 0.335 – 0.404 | 0.262 – 1.128 | 472.2 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.353 | 0.34 – 0.41 | 0.264 – 1.243 | 478.4 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | 0.359 | 0.346 – 0.417 | 0.267 – 1.352 | 485.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.633 | 0.607 – 0.718 | 0.482 – 1.194 | 428.1 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.642 | 0.615 – 0.731 | 0.489 – 1.319 | 434.5 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.734 | 0.709 – 0.828 | 0.57 – 1.251 | 397.3 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.898 | 0.866 – 1.019 | 0.695 – 1.502 | 405.4 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.705 | 0.687 – 0.8 | 0.547 – 1.199 | 381.8 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.905 | 0.877 – 1.01 | 0.716 – 1.341 | 350.1 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.835 | 0.812 – 0.947 | 0.648 – 1.354 | 376.5 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 1.23 | 1.203 – 1.305 | 1.019 – 1.501 | 208 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 0.923 | 0.901 – 1.021 | 0.747 – 1.323 | 312.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 0.951 | 0.924 – 1.077 | 0.745 – 1.526 | 367.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 1.278 | 1.25 – 1.399 | 1.038 – 1.809 | 266.2 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 1.061 | 1.038 – 1.172 | 0.856 – 1.505 | 287.2 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 1.055 | 1.039 – 1.136 | 0.875 – 1.393 | 203.9 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 1.214 | 1.194 – 1.304 | 1.001 – 1.538 | 219 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 0.947 | 0.928 – 1.033 | 0.772 – 1.305 | 256.4 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 1.443 | 1.425 – 1.532 | 1.199 – 1.756 | 130.2 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 1.162 | 1.145 – 1.245 | 0.968 – 1.493 | 165.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 1.43 | 1.407 – 1.545 | 1.182 – 1.87 | 215.1 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 1.282 | 1.258 – 1.393 | 1.048 – 1.789 | 247.8 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 0.983 | 0.97 – 1.065 | 0.809 – 1.367 | 221.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 1.204 | 1.187 – 1.282 | 1.001 – 1.512 | 141.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Accurate | 1.062 | 1.049 – 1.125 | 0.882 – 1.282 | 119.7 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 1.248 | 1.226 – 1.357 | 1.024 – 1.719 | 241.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 1.114 | 1.099 – 1.179 | 0.925 – 1.345 | 120.6 | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 0.626 | 0.7 – 1.229 | 0.565 – 1.641 | 67.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 0.991 | 0.976 – 1.043 | 0.819 – 1.182 | 99.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 1.147 | 1.133 – 1.219 | 0.953 – 1.415 | 135 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 1.47 | 1.446 – 1.555 | 1.219 – 1.757 | 132.6 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.531 | 0.562 – 0.634 | 0.465 – 1.7 | 48 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 1.254 | 1.232 – 1.32 | 1.039 – 1.502 | 106 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 1.035 | 1.02 – 1.093 | 0.856 – 1.246 | 93.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 1.478 | 1.456 – 1.569 | 1.232 – 1.82 | 148.2 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 1.187 | 1.174 – 1.259 | 0.988 – 1.446 | 123.6 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 1.007 | 0.992 – 1.058 | 0.831 – 1.201 | 85.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 1.154 | 1.142 – 1.218 | 0.957 – 1.406 | 104.1 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 1.256 | 1.241 – 1.326 | 1.041 – 1.528 | 103 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 0.886 | 0.875 – 0.92 | 0.726 – 1.028 | 29.2 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 1.034 | 1.024 – 1.085 | 0.859 – 1.215 | 52.8 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 1.079 | 1.067 – 1.139 | 0.895 – 1.3 | 104.3 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 1.142 | 1.127 – 1.204 | 0.943 – 1.365 | 85.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.456 | 0.482 – 0.541 | 0.399 – 1.256 | 49.4 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 1.495 | 1.47 – 1.578 | 1.241 – 1.802 | 115.6 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0.358 | 0.394 – 1.168 | 0.32 – 1.514 | 26.9 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Accurate | 0.908 | 0.898 – 0.951 | 0.754 – 1.061 | 64.7 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 1.126 | 1.112 – 1.181 | 0.931 – 1.344 | 80.2 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.409 | 0.433 – 0.484 | 0.357 – 1.097 | 39.6 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 0.939 | 0.929 – 0.987 | 0.782 – 1.105 | 60.5 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.399 | 0.416 – 0.46 | 0.346 – 0.926 | 29.2 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 0.998 | 0.986 – 1.049 | 0.827 – 1.183 | 75 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.372 | 0.391 – 0.432 | 0.323 – 0.868 | 30.6 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 0.922 | 0.911 – 0.96 | 0.759 – 1.07 | 38.4 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Accurate | 0.806 | 0.799 – 0.847 | 0.668 – 0.946 | 48.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.578 | 0.574 – 0.614 | 0.483 – 0.711 | 55.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 0.795 | 0.787 – 0.833 | 0.658 – 0.926 | 46.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.285 | 0.284 – 0.301 | 0.236 – 0.339 | 19.3 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.518 | 0.548 – 0.614 | 0.451 – 1.537 | 40 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 0.869 | 0.866 – 0.927 | 0.724 – 1.115 | 117.7 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0.432 | 0.478 – 1.385 | 0.387 – 1.787 | 24.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 0.889 | 0.88 – 0.934 | 0.738 – 1.051 | 51.2 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 0.747 | 0.739 – 0.784 | 0.616 – 0.872 | 27.3 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 1.119 | 1.108 – 1.178 | 0.933 – 1.317 | 59.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 0.508 | 0.503 – 0.533 | 0.419 – 0.594 | 28.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.362 | 0.38 – 0.42 | 0.313 – 1.014 | 25.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 0.789 | 0.782 – 0.827 | 0.651 – 0.925 | 37.5 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0.137 | 0.151 – 0.976 | 0.122 – 1.279 | 7.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 1.417 | 1.399 – 1.479 | 1.164 – 1.647 | 47.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 0.733 | 0.724 – 0.763 | 0.603 – 0.853 | 32.5 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 0.29 | 0.32 – 1.019 | 0.26 – 1.332 | 14.3 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0.294 | 0.325 – 0.953 | 0.263 – 1.248 | 15.9 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 0.676 | 0.744 – 1.278 | 0.606 – 1.662 | 29.1 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.414 | 0.433 – 0.479 | 0.358 – 0.897 | 18.4 | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.454 | 0.473 – 0.523 | 0.392 – 0.977 | 20.1 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.377 | 0.393 – 0.436 | 0.325 – 0.862 | 16.7 | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 0.959 | 0.95 – 1.008 | 0.794 – 1.124 | 43.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.413 | 0.406 – 0.43 | 0.336 – 0.479 | 10.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.486 | 0.479 – 0.507 | 0.397 – 0.566 | 19.4 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.567 | 0.589 – 0.655 | 0.49 – 1.379 | 24 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 0.696 | 0.69 – 0.73 | 0.574 – 0.812 | 31.4 | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.557 | 0.55 – 0.582 | 0.458 – 0.65 | 17.7 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.6 | 0.593 – 0.628 | 0.495 – 0.701 | 23.2 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0.082 | 0.091 – 0.775 | 0.073 – 1.014 | 3.2 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.595 | 0.589 – 0.623 | 0.491 – 0.695 | 21.8 | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.625 | 0.62 – 0.655 | 0.516 – 0.731 | 23.2 | 0.09 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.487 | 0.48 – 0.507 | 0.398 – 0.568 | 16.7 | 0.97 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 1.147 | 1.134 – 1.199 | 0.944 – 1.334 | 38.8 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.472 | 0.466 – 0.492 | 0.387 – 0.551 | 14.8 | 0.39 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.31 | 0.306 – 0.324 | 0.253 – 0.362 | 6.9 | 0.34 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0.007 | 0.008 – 0.613 | 0.006 – 0.807 | 0.2 | 1.41 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 0.655 | 0.646 – 0.683 | 0.537 – 0.762 | 21.4 | 0.01 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 1.101 | 1.087 – 1.143 | 0.903 – 1.28 | 33.9 | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.61 | 0.6 – 0.636 | 0.498 – 0.708 | 17.8 | 0.08 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 1.054 | 1.043 – 1.1 | 0.869 – 1.229 | 29.1 | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.504 | 0.498 – 0.526 | 0.412 – 0.587 | 15 | 10.18 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 1.005 | 0.991 – 1.047 | 0.821 – 1.167 | 21.8 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.376 | 0 – 0.493 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 0.596 | 0.587 – 0.622 | 0.487 – 0.692 | 16.3 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 0.678 | 0.664 – 0.702 | 0.551 – 0.787 | 4.9 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.407 | 0.401 – 0.425 | 0.332 – 0.473 | 8.5 | 2.96 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Accurate | 0.671 | 0.661 – 0.698 | 0.548 – 0.779 | 22.7 | 0.04 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | 0.287 | 0.297 – 0.328 | 0.247 – 0.553 | 8.3 | 2.71 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 1.066 | 1.054 – 1.111 | 0.874 – 1.242 | 25.1 | 19.99 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.37 | 0 – 0.484 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.324 | 0.336 – 0.37 | 0.278 – 0.631 | 9.7 | 0.06 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0.386 | 0.425 – 0.715 | 0.344 – 0.941 | 11.7 | 1.55 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.388 | 0.381 – 0.404 | 0.316 – 0.45 | 11.9 | 4.3 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 0.479 | 0.472 – 0.499 | 0.39 – 0.556 | 8.6 | 14.51 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.376 | 0.369 – 0.391 | 0.306 – 0.436 | 6.8 | 24.1 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.395 | 0.388 – 0.411 | 0.322 – 0.458 | 7.1 | 43.03 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 0.217 | 0.24 – 0.521 | 0.193 – 0.689 | 6.4 | 4.91 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 0.313 | 0.323 – 0.354 | 0.269 – 0.493 | 5.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 1.043 | 1.025 – 1.086 | 0.852 – 1.21 | 22.6 | 23.61 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.354 | 0.349 – 0.369 | 0.289 – 0.411 | 8 | 47.72 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Powerful | 0 | 0 – 0.376 | 0 – 0.495 | — | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.371 | 0.364 – 0.385 | 0.302 – 0.43 | 7.2 | 53.98 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.036 | 0.04 – 0.335 | 0.032 – 0.427 | 0.3 | 45.82 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Long-Range | 0.263 | 0.27 – 0.292 | 0.226 – 0.38 | 2.6 | 31.87 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.44 | 0.458 – 0.507 | 0.379 – 0.906 | 12.4 | 18.38 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 0.647 | 0.637 – 0.675 | 0.528 – 0.751 | 12.5 | 41.48 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.309 | 0.304 – 0.321 | 0.251 – 0.358 | 5.7 | 52.64 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 0.996 | 0.978 – 1.035 | 0.814 – 1.156 | 17.6 | 51.87 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.236 | 0.232 – 0.245 | 0.192 – 0.274 | 4.3 | 20.69 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.631 | 0.621 – 0.656 | 0.515 – 0.732 | 11 | 38.67 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.324 | 0.317 – 0.335 | 0.263 – 0.375 | 5.3 | 64.96 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.27 | 0.266 – 0.281 | 0.22 – 0.314 | 4.3 | 58.83 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.275 | 0.271 – 0.287 | 0.224 – 0.32 | 4.3 | 61.62 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.257 | 0.252 – 0.267 | 0.209 – 0.298 | 3.6 | 71.92 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.322 | 0.316 – 0.335 | 0.262 – 0.373 | 5.5 | 76.66 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.285 | 0.279 – 0.296 | 0.232 – 0.331 | 4 | 66.03 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.567 | 0.556 – 0.588 | 0.462 – 0.657 | 7.9 | 49.48 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Long-Range | 0.251 | 0.246 – 0.261 | 0.204 – 0.291 | 4.2 | 69.53 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.226 | 0.222 – 0.234 | 0.184 – 0.263 | 0.9 | 62.23 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.437 | 0.429 – 0.454 | 0.356 – 0.507 | 7 | 56.68 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.301 | 0.296 – 0.313 | 0.245 – 0.349 | 4.8 | 89.77 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.467 | 0.458 – 0.484 | 0.38 – 0.542 | 3.4 | 30.94 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.348 | 0.342 – 0.362 | 0.283 – 0.404 | 5.4 | 92.78 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.276 | 0.271 – 0.288 | 0.225 – 0.321 | 5 | 129.05 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.232 | 0 – 0.305 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Powerful | 0 | 0 – 0.16 | 0 – 0.21 | — | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.247 | 0.241 – 0.255 | 0.2 – 0.286 | 1.6 | 53.35 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.359 | 0.354 – 0.375 | 0.292 – 0.417 | 6.2 | 8.88 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.21 | 0.205 – 0.217 | 0.17 – 0.243 | 3.8 | 69.89 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.266 | 0.262 – 0.278 | 0.216 – 0.309 | 5.2 | 55.95 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.196 | 0.192 – 0.204 | 0.159 – 0.227 | 3.4 | 116.7 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.285 | 0.28 – 0.297 | 0.232 – 0.331 | 5.1 | 105.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.249 | 0.245 – 0.259 | 0.202 – 0.289 | 4.7 | 55.17 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0.049 | 0.054 – 0.458 | 0.043 – 0.606 | 1.1 | 69.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0.053 | 0.059 – 0.583 | 0.047 – 0.771 | 1.1 | 50.88 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 0.346 | 0.341 – 0.361 | 0.281 – 0.401 | 5.9 | 91.69 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.268 | 0.263 – 0.278 | 0.218 – 0.311 | 2.8 | 59.03 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Powerful | 0 | 0 – 0.342 | 0 – 0.449 | — | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0.001 | 0.001 – 0.473 | 0.001 – 0.624 | 0 | 71.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0.008 | 0.009 – 0.551 | 0.007 – 0.727 | 0.1 | 16.43 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.23 | 0.226 – 0.238 | 0.187 – 0.267 | 2.5 | 99.2 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.507 | 0.497 – 0.526 | 0.413 – 0.588 | 6.5 | 69.74 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Long-Range | 0.183 | 0.18 – 0.19 | 0.149 – 0.213 | 2.3 | 32.31 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.5 | 0.49 – 0.519 | 0.407 – 0.581 | 5.2 | 62.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.272 | 0.266 – 0.281 | 0.221 – 0.315 | 0.4 | 20.96 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.375 | 0.361 – 0.44 | 0.277 – 1.498 | 508.1 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.368 | 0.356 – 0.429 | 0.272 – 1.226 | 497.7 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.371 | 0.359 – 0.433 | 0.274 – 1.543 | 501.8 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.702 | 0.675 – 0.814 | 0.526 – 1.572 | 475 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.656 | 0.631 – 0.752 | 0.499 – 1.3 | 443.8 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.82 | 0.788 – 0.937 | 0.624 – 1.617 | 443.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 0.916 | 0.89 – 1.041 | 0.704 – 1.521 | 413.1 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.812 | 0.782 – 0.93 | 0.618 – 1.765 | 439.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 1.027 | 1.003 – 1.166 | 0.798 – 1.692 | 397 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.781 | 0.757 – 0.881 | 0.618 – 1.258 | 352.4 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Focused | 1.451 | 1.423 – 1.567 | 1.187 – 1.858 | 245.4 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.152 | 1.124 – 1.3 | 0.894 – 1.733 | 389.9 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Focused | 0.87 | 0.843 – 0.977 | 0.698 – 1.431 | 336.6 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 1.128 | 1.109 – 1.222 | 0.928 – 1.525 | 234.9 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.747 | 0.738 – 0.812 | 0.62 – 1.065 | 202.2 | 0 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.609 | 0.607 – 0.649 | 0.507 – 0.781 | 117.7 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.548 | 1.508 – 1.683 | 1.252 – 2.046 | 279.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.248 | 1.208 – 1.387 | 1 – 1.762 | 337.9 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 0.86 | 0.85 – 0.908 | 0.712 – 1.047 | 77.5 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.488 | 0.483 – 0.519 | 0.406 – 0.603 | 69.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 0.892 | 0.883 – 0.954 | 0.741 – 1.167 | 134.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 0.818 | 0.809 – 0.884 | 0.684 – 1.138 | 158.1 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Focused | 0.416 | 0.414 – 0.447 | 0.345 – 0.561 | 93.8 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.535 | 0.531 – 0.568 | 0.446 – 0.66 | 62.9 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.491 | 0.488 – 0.521 | 0.41 – 0.589 | 55.4 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 0.759 | 0.751 – 0.82 | 0.632 – 1.059 | 146.7 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 1.613 | 1.585 – 1.711 | 1.347 – 1.979 | 174.6 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.461 | 0.518 – 0.916 | 0.415 – 1.211 | 49.9 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 1.53 | 1.502 – 1.624 | 1.277 – 1.857 | 153.4 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 1.446 | 1.424 – 1.545 | 1.207 – 1.839 | 170.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 1.373 | 1.358 – 1.457 | 1.145 – 1.679 | 123.8 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.238 | 0.252 – 0.282 | 0.206 – 0.771 | 21.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Focused | 0.478 | 0.474 – 0.504 | 0.396 – 0.561 | 40.5 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 1.484 | 1.46 – 1.569 | 1.231 – 1.784 | 133.9 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 0.654 | 0.649 – 0.695 | 0.545 – 0.804 | 65.6 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.444 | 0.442 – 0.471 | 0.369 – 0.531 | 46.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 1.56 | 1.54 – 1.657 | 1.296 – 1.898 | 132 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Focused | 0.43 | 0.426 – 0.453 | 0.356 – 0.505 | 38.8 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.482 | 0.48 – 0.512 | 0.402 – 0.583 | 39.5 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.263 | 0.259 – 0.274 | 0.214 – 0.306 | 8.7 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.354 | 0.351 – 0.371 | 0.291 – 0.415 | 18.1 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 1.651 | 1.619 – 1.749 | 1.376 – 1.997 | 159.6 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.431 | 0.429 – 0.456 | 0.357 – 0.517 | 32.4 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.183 | 0.194 – 0.216 | 0.159 – 0.457 | 19.9 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.537 | 0.535 – 0.568 | 0.445 – 0.641 | 41.5 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 0.851 | 0.954 – 1.611 | 0.767 – 2.138 | 64 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Focused | 0.396 | 0.394 – 0.417 | 0.328 – 0.469 | 28.2 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 1.444 | 1.422 – 1.524 | 1.198 – 1.732 | 102.9 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.582 | 0.613 – 0.69 | 0.507 – 1.552 | 56.2 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Focused | 0.291 | 0.289 – 0.306 | 0.24 – 0.341 | 18.8 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.598 | 0.627 – 0.693 | 0.517 – 1.549 | 43.7 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 1.407 | 1.383 – 1.477 | 1.166 – 1.676 | 105.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.572 | 0.603 – 0.669 | 0.499 – 1.503 | 46.9 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 1.243 | 1.228 – 1.297 | 1.027 – 1.445 | 51.8 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Focused | 0.34 | 0.338 – 0.357 | 0.281 – 0.398 | 20.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.175 | 0.175 – 0.185 | 0.145 – 0.21 | 16.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 1.386 | 1.367 – 1.452 | 1.146 – 1.639 | 81.6 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.389 | 0.388 – 0.412 | 0.323 – 0.467 | 26.3 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.173 | 0.181 – 0.202 | 0.149 – 0.516 | 13.4 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.312 | 0.311 – 0.333 | 0.261 – 0.389 | 42.2 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0.238 | 0.266 – 0.738 | 0.213 – 0.966 | 13.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 1.302 | 1.285 – 1.363 | 1.079 – 1.528 | 75 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.247 | 0.243 – 0.258 | 0.202 – 0.288 | 9 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.403 | 0.4 – 0.423 | 0.333 – 0.472 | 21.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Focused | 0.202 | 0.2 – 0.211 | 0.165 – 0.237 | 11.4 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.424 | 0.447 – 0.497 | 0.368 – 1.337 | 29.4 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.262 | 0.259 – 0.274 | 0.215 – 0.307 | 12.4 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0.328 | 0.361 – 1.264 | 0.293 – 1.635 | 17.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.417 | 0.412 – 0.436 | 0.342 – 0.489 | 14.1 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 1.098 | 1.089 – 1.155 | 0.91 – 1.297 | 48.7 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.131 | 0.145 – 0.444 | 0.117 – 0.583 | 6.5 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Focused | 0.623 | 0.684 – 1.501 | 0.558 – 1.941 | 33.7 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0.211 | 0.235 – 0.45 | 0.189 – 0.594 | 9.1 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.501 | 0.522 – 0.581 | 0.433 – 1.21 | 22.2 | 0 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.154 | 0.161 – 0.178 | 0.133 – 0.364 | 6.8 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.132 | 0.137 – 0.152 | 0.114 – 0.273 | 5.8 | 0 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.336 | 0.331 – 0.351 | 0.276 – 0.393 | 15.1 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 0.798 | 0.787 – 0.832 | 0.652 – 0.927 | 19.6 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 0.927 | 0.916 – 0.966 | 0.763 – 1.077 | 36.9 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.161 | 0.167 – 0.185 | 0.139 – 0.388 | 6.8 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 1.047 | 1.034 – 1.094 | 0.864 – 1.216 | 47.2 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.179 | 0.176 – 0.187 | 0.145 – 0.208 | 5.7 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Focused | 0.199 | 0.197 – 0.208 | 0.163 – 0.233 | 7.7 | 0.07 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0.017 | 0.018 – 0.271 | 0.015 – 0.359 | 0.7 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Focused | 0.196 | 0.194 – 0.205 | 0.161 – 0.23 | 7.2 | 0 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.205 | 0.202 – 0.215 | 0.168 – 0.24 | 7.6 | 3.03 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 0.749 | 0.742 – 0.784 | 0.618 – 0.874 | 25.6 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.296 | 0.293 – 0.31 | 0.243 – 0.347 | 10 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 0.76 | 0.751 – 0.791 | 0.621 – 0.883 | 23.9 | 0 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.517 | 0.509 – 0.539 | 0.421 – 0.599 | 11.5 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0.093 | 0.103 – 0.996 | 0.083 – 1.296 | 3.2 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 0.864 | 0.855 – 0.905 | 0.712 – 1.008 | 28.2 | 0 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.279 | 0.275 – 0.291 | 0.228 – 0.325 | 8.6 | 0 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 0.819 | 0.808 – 0.853 | 0.671 – 0.954 | 23.8 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.268 | 0.265 – 0.28 | 0.218 – 0.312 | 7.4 | 0 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 0.767 | 0.76 – 0.803 | 0.633 – 0.896 | 22.8 | 0.6 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.251 | 0.247 – 0.262 | 0.204 – 0.291 | 5.4 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0 | 0 – 0.733 | 0 – 0.958 | — | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.205 | 0.202 – 0.214 | 0.167 – 0.239 | 5.6 | 0.82 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.15 | 0.147 – 0.155 | 0.122 – 0.174 | 1.1 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.126 | 0.124 – 0.131 | 0.102 – 0.146 | 2.6 | 9.84 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Focused | 0.132 | 0.131 – 0.138 | 0.108 – 0.154 | 4.5 | 1.6 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.094 | 0.098 – 0.109 | 0.082 – 0.207 | 2.8 | 7.22 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.155 | 0.153 – 0.162 | 0.126 – 0.181 | 3.7 | 27.75 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0 | 0 – 0.792 | 0 – 1.043 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.105 | 0.109 – 0.121 | 0.091 – 0.221 | 3.2 | 1.1 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.098 | 0.108 – 0.21 | 0.087 – 0.279 | 3 | 6.55 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.719 | 0.71 – 0.75 | 0.587 – 0.837 | 22.1 | 0.03 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.147 | 0.145 – 0.153 | 0.119 – 0.171 | 2.7 | 21.37 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Focused | 0.108 | 0.105 – 0.112 | 0.087 – 0.125 | 1.9 | 37.49 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 0.604 | 0.595 – 0.629 | 0.492 – 0.701 | 10.9 | 19.5 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.068 | 0.075 – 0.204 | 0.06 – 0.271 | 2 | 13.13 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.104 | 0.108 – 0.12 | 0.09 – 0.18 | 1.9 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.122 | 0.12 – 0.128 | 0.099 – 0.142 | 2.6 | 38.98 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.666 | 0.655 – 0.695 | 0.544 – 0.773 | 15 | 26.84 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0.04 | 0.044 – 0.805 | 0.035 – 1.062 | 0.9 | 18.42 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.503 | 0.495 – 0.523 | 0.41 – 0.583 | 9.7 | 33.55 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Focused | 0.118 | 0.13 – 0.573 | 0.105 – 0.744 | 0.9 | 26.14 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.086 | 0.088 – 0.096 | 0.074 – 0.125 | 0.8 | 40.51 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.117 | 0.121 – 0.135 | 0.101 – 0.247 | 3.3 | 23.97 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.117 | 0.116 – 0.122 | 0.095 – 0.137 | 2.3 | 51.44 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.093 | 0.092 – 0.097 | 0.076 – 0.108 | 1.7 | 72.35 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Focused | 0.108 | 0.106 – 0.112 | 0.087 – 0.125 | 1.9 | 74.26 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.467 | 0.459 – 0.485 | 0.38 – 0.541 | 8.5 | 5.76 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.141 | 0.139 – 0.147 | 0.115 – 0.164 | 2.5 | 46.21 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.45 | 0.441 – 0.467 | 0.366 – 0.521 | 7.4 | 42.63 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.428 | 0.42 – 0.445 | 0.348 – 0.496 | 6.8 | 37.6 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.083 | 0.082 – 0.086 | 0.068 – 0.097 | 1.3 | 82.26 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.419 | 0.411 – 0.436 | 0.341 – 0.486 | 5.8 | 49.42 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.517 | 0.508 – 0.537 | 0.421 – 0.599 | 8.9 | 54.11 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Focused | 0.079 | 0.077 – 0.082 | 0.064 – 0.091 | 1.1 | 87.67 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.124 | 0.122 – 0.129 | 0.101 – 0.144 | 1.7 | 57.54 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Focused | 0.1 | 0.098 – 0.104 | 0.081 – 0.116 | 1.7 | 93.31 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.067 | 0.065 – 0.069 | 0.054 – 0.077 | 0.3 | 81.34 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.135 | 0.133 – 0.14 | 0.109 – 0.157 | 2.2 | 64.73 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.488 | 0.48 – 0.507 | 0.398 – 0.566 | 7.9 | 65.57 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.1 | 0.098 – 0.103 | 0.081 – 0.116 | 0.7 | 38.71 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.477 | 0.468 – 0.495 | 0.388 – 0.553 | 7.4 | 68.39 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Focused | 0.087 | 0.086 – 0.091 | 0.071 – 0.101 | 1.6 | 163.16 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.52 | 0 – 0.682 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0.011 | 0.012 – 0.325 | 0.009 – 0.428 | 0.2 | 41.65 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.074 | 0.072 – 0.076 | 0.06 – 0.085 | 0.5 | 70.9 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.109 | 0.107 – 0.113 | 0.089 – 0.127 | 1.9 | 14.82 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.414 | 0.407 – 0.43 | 0.337 – 0.48 | 7.6 | 45.3 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.08 | 0.079 – 0.084 | 0.065 – 0.093 | 1.6 | 75.25 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Focused | 0.086 | 0.084 – 0.089 | 0.069 – 0.099 | 1.5 | 147.09 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.442 | 0.435 – 0.461 | 0.359 – 0.512 | 7.9 | 79.81 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.395 | 0.388 – 0.41 | 0.321 – 0.458 | 7.4 | 35.27 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0.009 | 0.01 – 0.153 | 0.008 – 0.203 | 0.2 | 90.04 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0.011 | 0.012 – 0.204 | 0.009 – 0.27 | 0.2 | 57.95 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.116 | 0.114 – 0.12 | 0.094 – 0.135 | 2 | 103.2 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.374 | 0.366 – 0.387 | 0.304 – 0.434 | 4 | 39.74 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0.013 | 0.015 – 0.653 | 0.012 – 0.859 | 0.3 | 56.84 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0 | 0 – 0.135 | 0 – 0.179 | — | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0 | 0 – 0.191 | 0 – 0.252 | 0 | 21.73 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.377 | 0.37 – 0.39 | 0.306 – 0.437 | 4.1 | 72.69 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.111 | 0.108 – 0.115 | 0.09 – 0.128 | 1.4 | 79.08 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Focused | 0.071 | 0.07 – 0.074 | 0.058 – 0.083 | 0.9 | 45.72 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.109 | 0.107 – 0.113 | 0.088 – 0.126 | 1.1 | 70.54 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.079 | 0.077 – 0.081 | 0.064 – 0.091 | 0.1 | 26.25 | Kraken's Domain (dungeon) |

### Mốc 70

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.359 | 0.345 – 0.417 | 0.267 – 1.642 | 485.3 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.361 | 0.347 – 0.419 | 0.268 – 1.793 | 488.1 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.353 | 0.34 – 0.41 | 0.264 – 1.475 | 478.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.669 | 0.641 – 0.767 | 0.506 – 1.716 | 452.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.676 | 0.646 – 0.775 | 0.511 – 1.883 | 457.1 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.808 | 0.773 – 0.921 | 0.613 – 1.75 | 437.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Stab | 0.889 | 0.858 – 1.006 | 0.689 – 1.626 | 400.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Slash | 0.794 | 0.766 – 0.903 | 0.605 – 1.7 | 429.7 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 1.032 | 0.997 – 1.165 | 0.801 – 1.822 | 398.9 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 0.939 | 0.903 – 1.067 | 0.717 – 1.921 | 423.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 1.528 | 1.493 – 1.659 | 1.244 – 2.1 | 258.4 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 1.157 | 1.121 – 1.306 | 0.898 – 1.849 | 391.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Stab | 0.951 | 0.924 – 1.078 | 0.745 – 1.603 | 367.9 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 1.274 | 1.247 – 1.395 | 1.035 – 1.804 | 265.3 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 1.329 | 1.291 – 1.491 | 1.047 – 2.083 | 359.6 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 1.593 | 1.556 – 1.754 | 1.29 – 2.211 | 308 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.623 | 1.582 – 1.764 | 1.308 – 2.153 | 292.9 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 1.242 | 1.202 – 1.389 | 0.996 – 1.907 | 336.1 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Stab | 1.381 | 1.363 – 1.465 | 1.147 – 1.667 | 124.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 1.714 | 1.682 – 1.856 | 1.403 – 2.287 | 244.2 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 1.386 | 1.366 – 1.497 | 1.148 – 1.896 | 208.4 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 1.299 | 1.273 – 1.412 | 1.06 – 1.787 | 251.1 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 1.398 | 1.363 – 1.547 | 1.129 – 2.046 | 315.2 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 1.858 | 1.829 – 1.998 | 1.532 – 2.397 | 218.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Stab | 1.873 | 1.841 – 2.011 | 1.55 – 2.382 | 211.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 1.21 | 1.191 – 1.315 | 0.995 – 1.716 | 233.9 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 1.76 | 1.726 – 1.888 | 1.464 – 2.227 | 190.6 | 0 | Murkwoods |
| Treant | 36 | Melee · Crush | 1.159 | 1.323 – 1.696 | 1.054 – 2.253 | 125.5 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 1.748 | 1.718 – 1.864 | 1.46 – 2.172 | 175.2 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 1.647 | 1.622 – 1.771 | 1.37 – 2.151 | 193.8 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 2.035 | 1.984 – 2.151 | 1.694 – 2.478 | 183.7 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.508 | 0.538 – 0.608 | 0.444 – 1.671 | 45.9 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 1.992 | 1.96 – 2.115 | 1.662 – 2.421 | 168.5 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 1.796 | 1.764 – 1.907 | 1.499 – 2.181 | 162 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 1.427 | 1.406 – 1.518 | 1.187 – 1.785 | 143.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 1.853 | 1.816 – 1.987 | 1.542 – 2.327 | 192.8 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 1.834 | 1.802 – 1.948 | 1.532 – 2.226 | 155.1 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 1.902 | 1.872 – 2.02 | 1.589 – 2.345 | 171.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 0.931 | 0.921 – 0.983 | 0.772 – 1.117 | 76.4 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 1.877 | 1.855 – 1.958 | 1.562 – 2.188 | 62 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Stab | 2.138 | 2.096 – 2.242 | 1.77 – 2.514 | 109.2 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 1.747 | 1.721 – 1.856 | 1.458 – 2.177 | 168.9 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 2.021 | 1.986 – 2.144 | 1.686 – 2.462 | 151.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.71 | 0.743 – 0.864 | 0.615 – 2.064 | 76.9 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 1.367 | 1.353 – 1.443 | 1.134 – 1.667 | 105.7 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 0.907 | 1.008 – 1.68 | 0.817 – 2.237 | 68.2 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Stab | 2.02 | 1.983 – 2.138 | 1.679 – 2.445 | 143.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 1.792 | 1.77 – 1.902 | 1.492 – 2.188 | 127.7 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.678 | 0.714 – 0.815 | 0.589 – 1.924 | 65.6 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 1.909 | 1.881 – 2.018 | 1.586 – 2.3 | 123 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.681 | 0.717 – 0.805 | 0.595 – 1.976 | 49.8 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 1.795 | 1.77 – 1.907 | 1.489 – 2.182 | 134.9 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.659 | 0.695 – 0.781 | 0.575 – 1.9 | 54 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 1.68 | 1.658 – 1.753 | 1.392 – 1.951 | 69.9 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Stab | 2.029 | 1.998 – 2.14 | 1.68 – 2.437 | 122 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 1.464 | 1.444 – 1.558 | 1.217 – 1.836 | 141.5 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 1.833 | 1.796 – 1.922 | 1.518 – 2.169 | 107.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.684 | 0.681 – 0.728 | 0.572 – 0.823 | 46.3 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.464 | 0.49 – 0.549 | 0.403 – 1.418 | 35.9 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Stab | 0.589 | 0.584 – 0.627 | 0.488 – 0.742 | 79.7 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 0.474 | 0.526 – 1.419 | 0.424 – 1.829 | 26.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 1.825 | 1.788 – 1.912 | 1.513 – 2.162 | 105.1 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 1.965 | 1.94 – 2.052 | 1.629 – 2.289 | 71.9 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Stab | 0.788 | 0.781 – 0.83 | 0.653 – 0.925 | 41.8 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Stab | 1.78 | 1.746 – 1.866 | 1.472 – 2.11 | 100.4 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.553 | 0.584 – 0.651 | 0.482 – 1.862 | 38.4 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 1.938 | 1.904 – 2.023 | 1.595 – 2.273 | 92 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 0.599 | 0.659 – 1.627 | 0.537 – 2.112 | 31.2 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 1.257 | 1.246 – 1.32 | 1.041 – 1.471 | 42.5 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 1.44 | 1.424 – 1.506 | 1.196 – 1.681 | 63.9 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 0.889 | 0.987 – 1.814 | 0.799 – 2.351 | 43.8 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 0.756 | 0.83 – 1.678 | 0.677 – 2.159 | 40.9 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.68 | 0.748 – 1.224 | 0.609 – 1.601 | 29.2 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.709 | 0.743 – 0.821 | 0.615 – 1.831 | 31.5 | 0 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.311 | 0.324 – 0.359 | 0.267 – 0.712 | 13.8 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 0.801 | 0.842 – 0.927 | 0.694 – 1.995 | 35.5 | 0 | Mausoleum |
| Sea Pegasus | 62 | Melee · Stab | 0.648 | 0.642 – 0.681 | 0.536 – 0.758 | 29.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 1.382 | 1.365 – 1.434 | 1.133 – 1.601 | 34 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 1.521 | 1.505 – 1.592 | 1.266 – 1.774 | 60.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.465 | 0.486 – 0.539 | 0.401 – 1.164 | 19.7 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 1.679 | 1.657 – 1.753 | 1.391 – 1.964 | 75.8 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 1.693 | 1.677 – 1.775 | 1.407 – 1.972 | 53.9 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 1.633 | 1.616 – 1.708 | 1.358 – 1.906 | 63.1 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Crush | 0.53 | 0.587 – 1.682 | 0.475 – 2.175 | 20.8 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 1.639 | 1.621 – 1.712 | 1.365 – 1.909 | 59.9 | 0 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 1.809 | 1.783 – 1.883 | 1.5 – 2.103 | 67.1 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 1.373 | 1.356 – 1.435 | 1.133 – 1.596 | 47.1 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 0.927 | 0.919 – 0.972 | 0.763 – 1.084 | 31.4 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 1.361 | 1.344 – 1.418 | 1.118 – 1.58 | 42.8 | 0 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 0.949 | 0.936 – 0.989 | 0.775 – 1.102 | 21.1 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Crush | 0.188 | 0.208 – 1.079 | 0.167 – 1.405 | 6.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 1.493 | 1.479 – 1.567 | 1.238 – 1.737 | 48.7 | 0 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 0.892 | 0.882 – 0.927 | 0.731 – 1.036 | 27.4 | 0 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 1.232 | 1.22 – 1.29 | 1.016 – 1.435 | 35.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 0.849 | 0.839 – 0.887 | 0.699 – 0.991 | 23.4 | 0 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 1.241 | 1.226 – 1.295 | 1.023 – 1.441 | 36.9 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 0.807 | 0.796 – 0.842 | 0.659 – 0.941 | 17.5 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Crush | 0.025 | 0.027 – 0.801 | 0.022 – 1.055 | 0.3 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Stab | 0.377 | 0.371 – 0.393 | 0.307 – 0.438 | 10.3 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.52 | 0.51 – 0.539 | 0.423 – 0.604 | 3.8 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 1.391 | 1.37 – 1.444 | 1.134 – 1.61 | 29 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Stab | 1.409 | 1.391 – 1.471 | 1.157 – 1.637 | 47.7 | 0 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.183 | 0.19 – 0.211 | 0.158 – 0.377 | 5.3 | 0.03 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.433 | 0.427 – 0.452 | 0.353 – 0.505 | 10.2 | 8.82 | Windy Plains |
| Baby Wurm | 79 | Melee · Crush | 0.001 | 0.001 – 0.788 | 0.001 – 1.034 | 0 | 5.8 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.215 | 0.222 – 0.246 | 0.185 – 0.446 | 6.5 | 0 | Dreary Barrens |
| Nightwing | 79 | Melee · Crush | 1.061 | 1.165 – 1.478 | 0.951 – 1.926 | 32.3 | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 1.298 | 1.283 – 1.358 | 1.069 – 1.509 | 39.9 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Stab | 0.308 | 0.302 – 0.32 | 0.25 – 0.357 | 5.5 | 5.25 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 1.133 | 1.117 – 1.181 | 0.925 – 1.315 | 20.4 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 1.959 | 1.93 – 2.035 | 1.603 – 2.269 | 35.4 | 1.02 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 0.957 | 1.054 – 1.571 | 0.858 – 2.036 | 28.2 | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.201 | 0.207 – 0.229 | 0.173 – 0.332 | 3.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 0.875 | 0.862 – 0.913 | 0.715 – 1.016 | 19 | 0 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 1.24 | 1.223 – 1.287 | 1.011 – 1.436 | 28 | 2.3 | Dreary Barrens |
| Scar Golem | 82 | Melee · Crush | 0.056 | 0.061 – 0.788 | 0.049 – 1.04 | 1.2 | 1.37 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 0.778 | 0.767 – 0.811 | 0.635 – 0.903 | 15 | 4.94 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0.242 | 0.268 – 0.929 | 0.216 – 1.205 | 1.8 | 2.74 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.167 | 0.172 – 0.186 | 0.144 – 0.238 | 1.6 | 15.34 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.339 | 0.352 – 0.387 | 0.292 – 0.722 | 9.6 | 7.61 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Stab | 0.2 | 0.196 – 0.208 | 0.162 – 0.232 | 3.9 | 24.23 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 1.083 | 1.062 – 1.125 | 0.884 – 1.256 | 19.8 | 3.98 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 0.73 | 0.718 – 0.76 | 0.595 – 0.846 | 12.9 | 2.19 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 0.855 | 0.841 – 0.891 | 0.698 – 0.992 | 15.6 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.479 | 0.473 – 0.5 | 0.39 – 0.556 | 8.4 | 23.63 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 0.688 | 0.676 – 0.716 | 0.561 – 0.798 | 11.3 | 7.82 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 0.823 | 0.809 – 0.857 | 0.671 – 0.954 | 13.1 | 5.58 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 0.976 | 0.959 – 1.016 | 0.797 – 1.132 | 15.1 | 6.52 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 0.788 | 0.774 – 0.819 | 0.642 – 0.912 | 10.9 | 9.61 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 0.971 | 0.954 – 1.01 | 0.794 – 1.127 | 16.8 | 10.62 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 0.884 | 0.869 – 0.92 | 0.721 – 1.025 | 12.3 | 7.35 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.43 | 0.422 – 0.447 | 0.349 – 0.498 | 6 | 32.26 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Stab | 1.111 | 1.091 – 1.156 | 0.908 – 1.289 | 18.6 | 9.35 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 0.819 | 0.803 – 0.848 | 0.666 – 0.951 | 3.4 | 7.22 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Stab | 0.284 | 0.279 – 0.296 | 0.231 – 0.33 | 4.6 | 44.13 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 0.916 | 0.901 – 0.954 | 0.748 – 1.063 | 14.8 | 16.13 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 0.722 | 0.707 – 0.747 | 0.587 – 0.837 | 5.3 | 13.13 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 0.895 | 0.88 – 0.931 | 0.73 – 1.038 | 13.8 | 19.07 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 0.853 | 0.839 – 0.889 | 0.697 – 0.99 | 15.6 | 33.04 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.46 | 0 – 0.604 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Crush | 0.043 | 0.047 – 0.34 | 0.038 – 0.449 | 0.7 | 7.39 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 0.878 | 0.861 – 0.91 | 0.714 – 1.019 | 5.7 | 5 | Storm Valley |
| Storm Elemental | 92 | Melee · Stab | 0.227 | 0.223 – 0.236 | 0.184 – 0.264 | 3.9 | 1.47 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 0.763 | 0.75 – 0.795 | 0.623 – 0.885 | 13.9 | 7.66 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 0.936 | 0.922 – 0.976 | 0.765 – 1.086 | 18.1 | 4.18 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Stab | 0.894 | 0.879 – 0.931 | 0.73 – 1.037 | 15.5 | 30.52 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.613 | 0.602 – 0.637 | 0.5 – 0.71 | 10.9 | 31.05 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 0.756 | 0.743 – 0.787 | 0.617 – 0.877 | 14.1 | 4.99 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Crush | 0.411 | 0.454 – 1.291 | 0.367 – 1.696 | 8.9 | 10.62 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Crush | 0.053 | 0.059 – 0.415 | 0.047 – 0.55 | 1.1 | 38.56 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Stab | 0.217 | 0.214 – 0.226 | 0.176 – 0.252 | 3.7 | 73.22 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.583 | 0.571 – 0.603 | 0.474 – 0.676 | 6.2 | 7.2 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Crush | 0.065 | 0.072 – 0.717 | 0.058 – 0.948 | 1.3 | 15.43 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Crush | 0.155 | 0.172 – 1.123 | 0.138 – 1.479 | 3.1 | 11.99 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Crush | 0.015 | 0.016 – 0.391 | 0.013 – 0.518 | 0.3 | 5.3 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 0.708 | 0.694 – 0.735 | 0.576 – 0.821 | 7.8 | 21.46 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.385 | 0.377 – 0.4 | 0.313 – 0.446 | 5 | 53.43 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Stab | 0.849 | 0.832 – 0.881 | 0.692 – 0.983 | 10.7 | 0.14 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.381 | 0.373 – 0.394 | 0.31 – 0.442 | 4 | 48.21 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Stab | 0.169 | 0.165 – 0.174 | 0.137 – 0.195 | 0.2 | 8.32 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.357 | 0.344 – 0.415 | 0.267 – 1.318 | 483.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.359 | 0.346 – 0.418 | 0.268 – 1.459 | 486.3 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | 0.363 | 0.351 – 0.423 | 0.27 – 1.589 | 491.7 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.653 | 0.625 – 0.746 | 0.495 – 1.393 | 441.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.662 | 0.635 – 0.759 | 0.501 – 1.539 | 448 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.775 | 0.745 – 0.876 | 0.594 – 1.446 | 419.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.929 | 0.893 – 1.054 | 0.711 – 1.757 | 418.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.736 | 0.719 – 0.836 | 0.572 – 1.406 | 398.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 0.977 | 0.951 – 1.098 | 0.757 – 1.516 | 377.7 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.868 | 0.847 – 0.983 | 0.674 – 1.579 | 391.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 1.375 | 1.342 – 1.48 | 1.131 – 1.748 | 232.6 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 1.023 | 0.991 – 1.141 | 0.814 – 1.532 | 346.1 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 0.997 | 0.972 – 1.127 | 0.773 – 1.763 | 385.4 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Long-Range | 1.449 | 1.418 – 1.599 | 1.175 – 2.111 | 301.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 1.148 | 1.12 – 1.284 | 0.928 – 1.802 | 310.7 | 0 | Slime Forest |
| Bee | 23 | Ranged · Long-Range | 1.261 | 1.238 – 1.37 | 1.032 – 1.778 | 243.7 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 1.376 | 1.347 – 1.488 | 1.125 – 1.802 | 248.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 1.087 | 1.066 – 1.204 | 0.877 – 1.535 | 294.2 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 1.749 | 1.719 – 1.858 | 1.462 – 2.156 | 157.8 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 1.406 | 1.388 – 1.514 | 1.168 – 1.879 | 200.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 1.636 | 1.605 – 1.773 | 1.338 – 2.231 | 246 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 1.454 | 1.42 – 1.598 | 1.176 – 2.106 | 281.2 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 1.144 | 1.121 – 1.25 | 0.932 – 1.703 | 258.1 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 1.521 | 1.494 – 1.627 | 1.267 – 1.919 | 179 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Long-Range | 1.358 | 1.339 – 1.452 | 1.133 – 1.727 | 153.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 1.418 | 1.385 – 1.557 | 1.149 – 2.042 | 274.1 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 1.375 | 1.351 – 1.46 | 1.145 – 1.668 | 148.9 | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 0.906 | 1.022 – 1.477 | 0.821 – 1.958 | 98 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 1.268 | 1.25 – 1.346 | 1.053 – 1.532 | 127.1 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 1.415 | 1.393 – 1.51 | 1.179 – 1.783 | 166.5 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 1.745 | 1.71 – 1.847 | 1.452 – 2.089 | 157.4 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Powerful | 0.59 | 0.625 – 0.711 | 0.515 – 2.072 | 53.2 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 1.599 | 1.576 – 1.699 | 1.327 – 1.944 | 135.2 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 1.339 | 1.324 – 1.419 | 1.116 – 1.644 | 120.8 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 1.781 | 1.75 – 1.905 | 1.484 – 2.242 | 178.6 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 1.515 | 1.489 – 1.61 | 1.266 – 1.86 | 157.7 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 1.3 | 1.281 – 1.373 | 1.079 – 1.567 | 109.9 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 1.494 | 1.475 – 1.587 | 1.242 – 1.837 | 134.8 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 1.615 | 1.595 – 1.718 | 1.341 – 1.995 | 132.4 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 1.33 | 1.312 – 1.385 | 1.091 – 1.544 | 43.9 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 1.455 | 1.437 – 1.53 | 1.206 – 1.726 | 74.3 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 1.362 | 1.345 – 1.449 | 1.132 – 1.681 | 131.7 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 1.519 | 1.5 – 1.607 | 1.261 – 1.839 | 114.2 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.545 | 0.576 – 0.66 | 0.474 – 1.626 | 59 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 1.859 | 1.825 – 1.971 | 1.545 – 2.253 | 143.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0.607 | 0.677 – 1.447 | 0.548 – 1.883 | 45.6 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Long-Range | 1.296 | 1.278 – 1.37 | 1.072 – 1.566 | 92.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 1.477 | 1.453 – 1.558 | 1.225 – 1.774 | 105.2 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.508 | 0.536 – 0.601 | 0.444 – 1.479 | 49.1 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 1.359 | 1.339 – 1.429 | 1.121 – 1.621 | 87.6 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.505 | 0.531 – 0.585 | 0.438 – 1.279 | 37 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 1.343 | 1.327 – 1.42 | 1.113 – 1.626 | 101 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.477 | 0.502 – 0.554 | 0.413 – 1.209 | 39.1 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 1.284 | 1.269 – 1.336 | 1.054 – 1.488 | 53.5 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Long-Range | 1.199 | 1.185 – 1.263 | 0.994 – 1.425 | 72.2 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 0.855 | 0.847 – 0.91 | 0.709 – 1.063 | 82.7 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 1.115 | 1.102 – 1.167 | 0.926 – 1.307 | 65.6 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.433 | 0.431 – 0.458 | 0.359 – 0.519 | 29.3 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.603 | 0.637 – 0.717 | 0.527 – 1.945 | 46.6 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 1.163 | 1.147 – 1.253 | 0.972 – 1.587 | 157.4 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 0.763 | 0.838 – 1.733 | 0.684 – 2.237 | 43 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 1.289 | 1.273 – 1.353 | 1.069 – 1.52 | 74.2 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 1.156 | 1.143 – 1.209 | 0.952 – 1.344 | 42.3 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 1.578 | 1.556 – 1.652 | 1.303 – 1.872 | 83.8 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Long-Range | 0.764 | 0.76 – 0.807 | 0.633 – 0.908 | 43.1 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.46 | 0.485 – 0.539 | 0.399 – 1.418 | 31.9 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 1.183 | 1.172 – 1.246 | 0.984 – 1.392 | 56.2 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0.335 | 0.373 – 1.315 | 0.3 – 1.701 | 17.4 | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 1.878 | 1.858 – 1.964 | 1.561 – 2.192 | 63.5 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 1.06 | 1.047 – 1.104 | 0.871 – 1.23 | 47.1 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 0.556 | 0.618 – 1.407 | 0.498 – 1.828 | 27.4 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0.558 | 0.615 – 1.289 | 0.5 – 1.665 | 30.2 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 1.004 | 1.124 – 1.661 | 0.908 – 2.146 | 43.1 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.566 | 0.588 – 0.654 | 0.49 – 1.354 | 25.1 | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.594 | 0.617 – 0.688 | 0.514 – 1.398 | 26.4 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.525 | 0.546 – 0.609 | 0.454 – 1.329 | 23.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 1.439 | 1.423 – 1.505 | 1.195 – 1.681 | 64.9 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.617 | 0.607 – 0.642 | 0.504 – 0.715 | 15.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.7 | 0.692 – 0.731 | 0.577 – 0.816 | 27.9 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.701 | 0.73 – 0.809 | 0.608 – 1.877 | 29.6 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 1.074 | 1.061 – 1.121 | 0.888 – 1.248 | 48.4 | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 0.863 | 0.854 – 0.905 | 0.712 – 1.007 | 27.5 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 0.922 | 0.913 – 0.966 | 0.76 – 1.077 | 35.6 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0.26 | 0.287 – 1.179 | 0.232 – 1.531 | 10.2 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 0.91 | 0.903 – 0.957 | 0.752 – 1.065 | 33.3 | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 0.968 | 0.959 – 1.014 | 0.798 – 1.129 | 35.9 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 0.751 | 0.744 – 0.788 | 0.62 – 0.877 | 25.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 1.655 | 1.633 – 1.723 | 1.359 – 1.918 | 56 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 0.737 | 0.728 – 0.771 | 0.608 – 0.861 | 23.2 | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.494 | 0.487 – 0.515 | 0.403 – 0.575 | 11 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0.083 | 0.092 – 0.944 | 0.074 – 1.238 | 2.9 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 1.023 | 1.01 – 1.062 | 0.839 – 1.189 | 33.4 | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 1.565 | 1.551 – 1.644 | 1.298 – 1.827 | 48.1 | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 0.889 | 0.876 – 0.923 | 0.725 – 1.031 | 25.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 1.557 | 1.54 – 1.623 | 1.279 – 1.807 | 43 | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 0.781 | 0.773 – 0.818 | 0.644 – 0.912 | 23.2 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 1.496 | 1.477 – 1.555 | 1.228 – 1.741 | 32.4 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Powerful | 0 | 0 – 0.603 | 0 – 0.791 | 0 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 0.922 | 0.911 – 0.961 | 0.756 – 1.073 | 25.2 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 1.091 | 1.069 – 1.13 | 0.888 – 1.265 | 7.9 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.644 | 0.634 – 0.671 | 0.526 – 0.748 | 13.4 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Long-Range | 1.026 | 1.018 – 1.079 | 0.849 – 1.202 | 34.7 | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.39 | 0.406 – 0.45 | 0.335 – 0.908 | 11.3 | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 1.552 | 1.534 – 1.617 | 1.278 – 1.802 | 36.5 | 0.02 | Windy Plains |
| Baby Wurm | 79 | Ranged · Powerful | 0 | 0 – 0.591 | 0 – 0.775 | — | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Long-Range | 0.441 | 0.459 – 0.508 | 0.379 – 1.041 | 13.3 | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 0.703 | 0.779 – 1.105 | 0.63 – 1.438 | 21.4 | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.565 | 0.557 – 0.589 | 0.462 – 0.656 | 17.4 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 0.761 | 0.749 – 0.793 | 0.621 – 0.883 | 13.7 | 0.01 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.594 | 0.585 – 0.619 | 0.484 – 0.689 | 10.7 | 0.83 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.63 | 0.62 – 0.655 | 0.514 – 0.73 | 11.4 | 5.25 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 0.436 | 0.481 – 0.816 | 0.39 – 1.075 | 12.8 | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Long-Range | 0.453 | 0.467 – 0.515 | 0.389 – 0.837 | 8.2 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 1.476 | 1.457 – 1.533 | 1.211 – 1.713 | 32 | 0.09 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.528 | 0.519 – 0.549 | 0.43 – 0.612 | 11.9 | 7.78 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0.009 | 0.011 – 0.695 | 0.009 – 0.919 | 0.2 | 4.92 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.551 | 0.542 – 0.573 | 0.449 – 0.638 | 10.7 | 12 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.129 | 0.143 – 0.521 | 0.115 – 0.676 | 1 | 7.77 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Long-Range | 0.393 | 0.406 – 0.445 | 0.338 – 0.609 | 3.9 | 2.16 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.619 | 0.646 – 0.713 | 0.534 – 1.391 | 17.5 | 0.1 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 1.032 | 1.014 – 1.073 | 0.843 – 1.197 | 19.9 | 4.18 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.495 | 0.487 – 0.514 | 0.403 – 0.574 | 9.1 | 9.59 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 1.428 | 1.406 – 1.483 | 1.165 – 1.655 | 25.3 | 7.22 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.35 | 0.345 – 0.364 | 0.285 – 0.406 | 6.4 | 0.32 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 0.999 | 0.984 – 1.042 | 0.816 – 1.16 | 17.4 | 4.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.484 | 0.475 – 0.503 | 0.394 – 0.561 | 7.9 | 18.09 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.434 | 0.427 – 0.452 | 0.353 – 0.504 | 6.9 | 12.87 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.445 | 0.437 – 0.463 | 0.362 – 0.516 | 6.9 | 13.36 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.413 | 0.406 – 0.43 | 0.336 – 0.479 | 5.7 | 21.67 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.511 | 0.504 – 0.533 | 0.416 – 0.593 | 8.8 | 24.8 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.461 | 0.452 – 0.479 | 0.375 – 0.535 | 6.4 | 14.56 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 0.907 | 0.89 – 0.943 | 0.74 – 1.051 | 12.6 | 7.74 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Long-Range | 0.399 | 0.394 – 0.416 | 0.325 – 0.463 | 6.7 | 19.15 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.368 | 0.36 – 0.381 | 0.298 – 0.426 | 1.5 | 14.15 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 0.695 | 0.684 – 0.724 | 0.566 – 0.806 | 11.2 | 11.05 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.487 | 0.479 – 0.506 | 0.397 – 0.565 | 7.8 | 34.25 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 0.752 | 0.738 – 0.782 | 0.612 – 0.872 | 5.5 | 2.03 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.565 | 0.553 – 0.586 | 0.46 – 0.654 | 8.7 | 36.43 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.441 | 0.434 – 0.46 | 0.359 – 0.512 | 8.1 | 55.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.379 | 0 – 0.497 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0.015 | 0.017 – 0.31 | 0.013 – 0.407 | 0.2 | 15.68 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.399 | 0.391 – 0.413 | 0.324 – 0.463 | 2.6 | 10.39 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.573 | 0.564 – 0.598 | 0.467 – 0.666 | 9.9 | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.312 | 0.306 – 0.325 | 0.254 – 0.362 | 5.7 | 16.84 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.427 | 0.42 – 0.445 | 0.348 – 0.495 | 8.3 | 9.79 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Long-Range | 0.315 | 0.309 – 0.328 | 0.256 – 0.365 | 5.5 | 50 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.427 | 0.419 – 0.443 | 0.347 – 0.495 | 7.6 | 46.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.397 | 0.391 – 0.414 | 0.323 – 0.46 | 7.4 | 11.26 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0.168 | 0.186 – 0.723 | 0.149 – 0.956 | 3.6 | 20.83 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0.194 | 0.215 – 0.915 | 0.172 – 1.204 | 4.1 | 10.17 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 0.555 | 0.546 – 0.577 | 0.452 – 0.644 | 9.4 | 31.03 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.404 | 0.397 – 0.419 | 0.329 – 0.469 | 4.3 | 15.21 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0.016 | 0.018 – 0.63 | 0.014 – 0.833 | 0.3 | 30.01 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0.049 | 0.054 – 0.751 | 0.043 – 0.994 | 1 | 22.61 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0.087 | 0.096 – 0.87 | 0.077 – 1.15 | 1.6 | 0.06 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.369 | 0.362 – 0.384 | 0.3 – 0.428 | 4 | 40.36 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 0.809 | 0.796 – 0.841 | 0.66 – 0.938 | 10.4 | 15.66 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Long-Range | 0.294 | 0.289 – 0.307 | 0.239 – 0.342 | 3.7 | 2.2 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 0.799 | 0.785 – 0.829 | 0.65 – 0.926 | 8.3 | 14.7 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.441 | 0.431 – 0.456 | 0.358 – 0.511 | 0.6 | 1.38 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.386 | 0.375 – 0.456 | 0.282 – 1.774 | 522.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.377 | 0.365 – 0.443 | 0.278 – 1.458 | 510.5 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.379 | 0.367 – 0.446 | 0.279 – 1.845 | 513.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.717 | 0.691 – 0.834 | 0.534 – 1.892 | 485.4 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.691 | 0.669 – 0.799 | 0.519 – 1.539 | 467.3 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.862 | 0.834 – 0.998 | 0.648 – 1.918 | 466.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 0.951 | 0.919 – 1.086 | 0.725 – 1.768 | 428.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.852 | 0.823 – 0.984 | 0.643 – 2.097 | 461.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 1.119 | 1.081 – 1.276 | 0.853 – 1.944 | 432.8 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.862 | 0.841 – 0.983 | 0.669 – 1.45 | 388.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 1.717 | 1.681 – 1.88 | 1.384 – 2.325 | 290.4 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.219 | 1.173 – 1.386 | 0.938 – 2.028 | 412.6 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Focused | 0.956 | 0.929 – 1.084 | 0.747 – 1.674 | 369.5 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 1.289 | 1.26 – 1.415 | 1.045 – 1.931 | 268.4 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 0.974 | 0.953 – 1.066 | 0.791 – 1.469 | 263.6 | 0 | Slime Forest |
| Bee | 23 | Magic · Empowered | 0.801 | 0.794 – 0.867 | 0.669 – 1.14 | 154.9 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.732 | 1.69 – 1.911 | 1.401 – 2.398 | 312.6 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.344 | 1.306 – 1.521 | 1.056 – 2.05 | 363.8 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 1.314 | 1.299 – 1.392 | 1.094 – 1.609 | 118.5 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Empowered | 0.683 | 0.681 – 0.729 | 0.567 – 0.88 | 97.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 1.251 | 1.232 – 1.349 | 1.04 – 1.726 | 188.1 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 1.169 | 1.153 – 1.267 | 0.962 – 1.633 | 225.9 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 0.603 | 0.599 – 0.653 | 0.501 – 0.839 | 136.1 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 0.84 | 0.831 – 0.893 | 0.697 – 1.048 | 98.8 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Empowered | 0.702 | 0.696 – 0.748 | 0.582 – 0.875 | 79.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 1.122 | 1.106 – 1.217 | 0.926 – 1.632 | 216.9 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 1.874 | 1.837 – 2.01 | 1.555 – 2.343 | 202.9 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.845 | 0.956 – 1.299 | 0.765 – 1.74 | 91.5 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 1.807 | 1.774 – 1.932 | 1.504 – 2.237 | 181.2 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 1.814 | 1.784 – 1.95 | 1.499 – 2.326 | 213.4 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 1.826 | 1.796 – 1.944 | 1.522 – 2.28 | 164.7 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.335 | 0.354 – 0.404 | 0.29 – 1.207 | 30.2 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 0.694 | 0.689 – 0.737 | 0.578 – 0.837 | 58.7 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 1.758 | 1.728 – 1.868 | 1.47 – 2.156 | 158.6 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 1 | 0.991 – 1.065 | 0.83 – 1.26 | 100.2 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Empowered | 0.654 | 0.648 – 0.694 | 0.544 – 0.804 | 68.1 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 1.883 | 1.848 – 2.001 | 1.575 – 2.291 | 159.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 0.611 | 0.607 – 0.649 | 0.51 – 0.75 | 55.1 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.759 | 0.753 – 0.806 | 0.634 – 0.929 | 62.3 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Empowered | 0.414 | 0.409 – 0.432 | 0.339 – 0.483 | 13.7 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.561 | 0.559 – 0.593 | 0.465 – 0.669 | 28.7 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 1.952 | 1.915 – 2.094 | 1.623 – 2.459 | 188.7 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.676 | 0.672 – 0.717 | 0.565 – 0.815 | 50.8 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.224 | 0.237 – 0.265 | 0.194 – 0.608 | 24.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 0.82 | 0.813 – 0.87 | 0.683 – 1.001 | 63.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 1.348 | 1.515 – 2.072 | 1.216 – 2.748 | 101.3 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 0.589 | 0.586 – 0.624 | 0.487 – 0.703 | 41.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 1.946 | 1.917 – 2.069 | 1.618 – 2.365 | 138.7 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.664 | 0.697 – 0.792 | 0.578 – 1.905 | 64.2 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 0.438 | 0.436 – 0.464 | 0.362 – 0.525 | 28.2 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.688 | 0.726 – 0.814 | 0.601 – 1.954 | 50.4 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 1.774 | 1.747 – 1.876 | 1.471 – 2.141 | 133.4 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.658 | 0.694 – 0.78 | 0.574 – 1.862 | 54 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 1.844 | 1.819 – 1.932 | 1.528 – 2.173 | 76.8 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 0.52 | 0.517 – 0.549 | 0.43 – 0.62 | 31.3 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Empowered | 0.262 | 0.261 – 0.28 | 0.217 – 0.319 | 25.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 1.781 | 1.744 – 1.865 | 1.476 – 2.102 | 104.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.636 | 0.634 – 0.677 | 0.531 – 0.766 | 43.1 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.244 | 0.259 – 0.293 | 0.212 – 0.813 | 18.9 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.475 | 0.474 – 0.508 | 0.396 – 0.624 | 64.3 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0.569 | 0.632 – 1.187 | 0.513 – 1.562 | 32.1 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 1.683 | 1.658 – 1.768 | 1.388 – 2.004 | 96.9 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.397 | 0.393 – 0.416 | 0.326 – 0.466 | 14.5 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.636 | 0.634 – 0.674 | 0.527 – 0.764 | 33.8 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.307 | 0.305 – 0.325 | 0.254 – 0.365 | 17.3 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.548 | 0.58 – 0.653 | 0.477 – 1.925 | 38 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.423 | 0.42 – 0.446 | 0.35 – 0.502 | 20.1 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0.724 | 0.801 – 1.768 | 0.648 – 2.285 | 37.7 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.687 | 0.681 – 0.72 | 0.567 – 0.803 | 23.2 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 1.772 | 1.75 – 1.859 | 1.466 – 2.105 | 78.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.328 | 0.366 – 0.752 | 0.294 – 0.985 | 16.1 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 1.067 | 1.178 – 1.65 | 0.956 – 2.138 | 57.7 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0.432 | 0.481 – 0.726 | 0.387 – 0.953 | 18.6 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.698 | 0.726 – 0.805 | 0.606 – 1.875 | 31 | 0 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.226 | 0.236 – 0.262 | 0.195 – 0.596 | 10 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.165 | 0.171 – 0.19 | 0.142 – 0.37 | 7.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.537 | 0.533 – 0.564 | 0.444 – 0.633 | 24.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 1.087 | 1.071 – 1.129 | 0.887 – 1.258 | 26.8 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 1.218 | 1.207 – 1.279 | 1.01 – 1.426 | 48.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.234 | 0.244 – 0.271 | 0.201 – 0.625 | 9.9 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 1.425 | 1.409 – 1.49 | 1.183 – 1.663 | 64.3 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.29 | 0.287 – 0.304 | 0.238 – 0.341 | 9.2 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.311 | 0.307 – 0.325 | 0.255 – 0.364 | 12 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0.077 | 0.085 – 0.441 | 0.068 – 0.585 | 3 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.307 | 0.303 – 0.322 | 0.252 – 0.361 | 11.2 | 0 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.337 | 0.333 – 0.353 | 0.276 – 0.395 | 12.5 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 1.044 | 1.032 – 1.09 | 0.861 – 1.214 | 35.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.491 | 0.485 – 0.513 | 0.403 – 0.575 | 16.6 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 1.014 | 1.003 – 1.061 | 0.835 – 1.18 | 31.9 | 0 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 0.705 | 0.694 – 0.735 | 0.576 – 0.819 | 15.7 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0.336 | 0.371 – 1.517 | 0.3 – 1.976 | 11.7 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 1.439 | 1.426 – 1.51 | 1.192 – 1.678 | 46.9 | 0 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.462 | 0.456 – 0.483 | 0.379 – 0.541 | 14.2 | 0 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 1.371 | 1.356 – 1.435 | 1.128 – 1.595 | 39.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.444 | 0.438 – 0.465 | 0.364 – 0.52 | 12.3 | 0 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 1.278 | 1.266 – 1.344 | 1.058 – 1.497 | 38 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.421 | 0.415 – 0.439 | 0.343 – 0.49 | 9.1 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0.066 | 0.073 – 1.207 | 0.058 – 1.594 | 0.9 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.352 | 0.347 – 0.368 | 0.288 – 0.413 | 9.6 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.26 | 0.254 – 0.269 | 0.211 – 0.301 | 1.9 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.213 | 0.209 – 0.222 | 0.173 – 0.247 | 4.4 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.198 | 0.196 – 0.207 | 0.162 – 0.233 | 6.7 | 0 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.142 | 0.148 – 0.164 | 0.122 – 0.353 | 4.1 | 0 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.264 | 0.261 – 0.276 | 0.215 – 0.307 | 6.2 | 1.65 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0.078 | 0.087 – 1.375 | 0.07 – 1.814 | 1 | 3.8 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.157 | 0.163 – 0.181 | 0.136 – 0.369 | 4.7 | 0 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.217 | 0.24 – 0.362 | 0.193 – 0.479 | 6.6 | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 0.991 | 0.98 – 1.035 | 0.817 – 1.155 | 30.5 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.253 | 0.248 – 0.263 | 0.205 – 0.293 | 4.6 | 0.67 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.164 | 0.162 – 0.171 | 0.134 – 0.191 | 3 | 4.57 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 1.053 | 1.038 – 1.098 | 0.86 – 1.223 | 19 | 0.01 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.17 | 0.189 – 0.352 | 0.151 – 0.466 | 5 | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.163 | 0.169 – 0.188 | 0.141 – 0.314 | 3 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.209 | 0.205 – 0.217 | 0.17 – 0.243 | 4.5 | 2.97 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 0.919 | 0.906 – 0.958 | 0.75 – 1.07 | 20.7 | 0.6 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0.254 | 0.281 – 1.373 | 0.226 – 1.798 | 5.5 | 0.11 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 0.87 | 0.856 – 0.907 | 0.711 – 1.01 | 16.8 | 2.81 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 0.263 | 0.299 – 0.546 | 0.241 – 0.732 | 2 | 0.69 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.142 | 0.146 – 0.161 | 0.122 – 0.226 | 1.4 | 5.73 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.176 | 0.183 – 0.203 | 0.152 – 0.426 | 5 | 1.55 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.199 | 0.196 – 0.207 | 0.162 – 0.232 | 3.9 | 8.34 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.16 | 0.157 – 0.166 | 0.13 – 0.185 | 2.9 | 19.79 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.166 | 0.164 – 0.173 | 0.135 – 0.193 | 2.9 | 15.95 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.636 | 0.625 – 0.661 | 0.518 – 0.737 | 11.6 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.239 | 0.236 – 0.25 | 0.195 – 0.279 | 4.2 | 8.26 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 0.758 | 0.746 – 0.79 | 0.618 – 0.879 | 12.4 | 5.59 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.592 | 0.583 – 0.617 | 0.482 – 0.688 | 9.4 | 3.38 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.143 | 0.14 – 0.149 | 0.116 – 0.166 | 2.2 | 26.57 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.569 | 0.559 – 0.591 | 0.463 – 0.66 | 7.9 | 7.34 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 0.701 | 0.69 – 0.73 | 0.572 – 0.813 | 12.1 | 8.85 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.127 | 0.124 – 0.132 | 0.103 – 0.147 | 1.8 | 28.56 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.215 | 0.211 – 0.224 | 0.174 – 0.249 | 3 | 12.3 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.155 | 0.152 – 0.161 | 0.126 – 0.18 | 2.6 | 36.1 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.116 | 0.113 – 0.12 | 0.094 – 0.134 | 0.5 | 27 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.233 | 0.229 – 0.243 | 0.19 – 0.271 | 3.8 | 17.57 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 0.665 | 0.653 – 0.692 | 0.542 – 0.771 | 10.7 | 13.45 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.174 | 0.17 – 0.18 | 0.141 – 0.202 | 1.3 | 5.21 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 0.807 | 0.795 – 0.841 | 0.658 – 0.938 | 12.5 | 14.77 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.139 | 0.137 – 0.145 | 0.113 – 0.161 | 2.5 | 76.2 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 0.933 | 0 – 1.224 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0.093 | 0.103 – 0.57 | 0.083 – 0.754 | 1.5 | 4.95 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.128 | 0.125 – 0.133 | 0.104 – 0.148 | 0.8 | 19.81 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.186 | 0.183 – 0.194 | 0.151 – 0.215 | 3.2 | 0.01 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.562 | 0.553 – 0.586 | 0.458 – 0.652 | 10.3 | 4.88 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.138 | 0.136 – 0.144 | 0.112 – 0.161 | 2.7 | 18.98 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.136 | 0.134 – 0.142 | 0.11 – 0.158 | 2.4 | 68.77 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.776 | 0.763 – 0.808 | 0.633 – 0.9 | 13.8 | 27.65 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.547 | 0.539 – 0.571 | 0.446 – 0.635 | 10.2 | 2.66 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0.047 | 0.052 – 0.261 | 0.042 – 0.346 | 1 | 36.63 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0.059 | 0.066 – 0.345 | 0.052 – 0.458 | 1.2 | 16.09 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.204 | 0.201 – 0.212 | 0.165 – 0.236 | 3.5 | 42.24 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.647 | 0.634 – 0.671 | 0.527 – 0.751 | 6.9 | 4.93 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0.136 | 0.151 – 1.097 | 0.121 – 1.444 | 2.8 | 12.18 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0.008 | 0.008 – 0.23 | 0.007 – 0.306 | 0.1 | 39.16 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0.022 | 0.024 – 0.326 | 0.02 – 0.431 | 0.4 | 1.33 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.513 | 0.503 – 0.531 | 0.417 – 0.595 | 5.6 | 16.79 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.192 | 0.188 – 0.2 | 0.156 – 0.223 | 2.5 | 24.19 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.112 | 0.11 – 0.117 | 0.091 – 0.13 | 1.4 | 6.54 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.19 | 0.186 – 0.197 | 0.155 – 0.221 | 2 | 22.36 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.138 | 0.135 – 0.143 | 0.112 – 0.16 | 0.2 | 3.54 | Kraken's Domain (dungeon) |

### Mốc 80

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Slash | 0.386 | 0.374 – 0.455 | 0.282 – 1.857 | 521.8 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Slash | 0.395 | 0.383 – 0.469 | 0.287 – 1.983 | 534.2 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Slash | 0.386 | 0.375 – 0.455 | 0.282 – 1.655 | 522 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Slash | 0.721 | 0.695 – 0.838 | 0.536 – 1.969 | 487.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Slash | 0.755 | 0.728 – 0.886 | 0.556 – 2.076 | 511.2 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Slash | 0.893 | 0.861 – 1.038 | 0.666 – 1.99 | 483.5 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Slash | 0.991 | 0.95 – 1.135 | 0.753 – 1.837 | 446.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Slash | 0.862 | 0.834 – 0.997 | 0.648 – 1.982 | 466.7 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Slash | 1.179 | 1.135 – 1.357 | 0.892 – 2.05 | 455.9 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Slash | 1.033 | 0.995 – 1.194 | 0.777 – 2.193 | 466.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 1.801 | 1.76 – 1.97 | 1.459 – 2.453 | 304.7 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Slash | 1.241 | 1.194 – 1.411 | 0.95 – 2.1 | 419.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Slash | 1.073 | 1.042 – 1.222 | 0.824 – 1.799 | 414.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Slash | 1.51 | 1.473 – 1.666 | 1.22 – 2.089 | 314.4 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Slash | 1.509 | 1.457 – 1.712 | 1.164 – 2.329 | 408.3 | 0 | Slime Forest |
| Bee | 23 | Melee · Slash | 1.78 | 1.723 – 1.984 | 1.418 – 2.588 | 344.2 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Slash | 1.794 | 1.745 – 1.986 | 1.447 – 2.462 | 323.8 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Slash | 1.36 | 1.322 – 1.541 | 1.065 – 2.103 | 368.2 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Slash | 1.728 | 1.693 – 1.826 | 1.438 – 2.074 | 156 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 2.026 | 1.979 – 2.211 | 1.634 – 2.712 | 288.6 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 1.548 | 1.524 – 1.681 | 1.273 – 2.171 | 232.7 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 1.42 | 1.387 – 1.559 | 1.15 – 2.045 | 274.5 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 1.603 | 1.557 – 1.801 | 1.262 – 2.404 | 361.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Slash | 2.135 | 2.091 – 2.312 | 1.743 – 2.782 | 251.2 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Slash | 2.259 | 2.207 – 2.447 | 1.842 – 2.845 | 254.8 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 1.349 | 1.32 – 1.474 | 1.098 – 1.97 | 260.8 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 1.966 | 1.935 – 2.123 | 1.626 – 2.591 | 212.9 | 0 | Murkwoods |
| Treant | 36 | Melee · Stab | 1.405 | 1.569 – 1.915 | 1.262 – 2.603 | 152.1 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 2.003 | 1.973 – 2.151 | 1.663 – 2.559 | 200.8 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Slash | 1.883 | 1.853 – 2.025 | 1.551 – 2.401 | 221.6 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 2.273 | 2.22 – 2.402 | 1.885 – 2.776 | 205.1 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.56 | 0.594 – 0.677 | 0.489 – 1.958 | 50.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 2.439 | 2.386 – 2.587 | 2.022 – 2.982 | 206.3 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 2.059 | 2.02 – 2.203 | 1.712 – 2.554 | 185.8 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 1.66 | 1.636 – 1.776 | 1.384 – 2.115 | 166.4 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 2.28 | 2.229 – 2.45 | 1.876 – 2.852 | 237.4 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 2.179 | 2.136 – 2.301 | 1.813 – 2.635 | 184.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 2.299 | 2.257 – 2.464 | 1.906 – 2.872 | 207.5 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Stab | 1.334 | 1.319 – 1.409 | 1.108 – 1.627 | 109.4 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 2.482 | 2.441 – 2.579 | 2.051 – 2.871 | 81.9 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Slash | 2.502 | 2.45 – 2.633 | 2.072 – 2.96 | 127.8 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 2.076 | 2.033 – 2.221 | 1.724 – 2.567 | 200.7 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Slash | 2.401 | 2.353 – 2.536 | 1.999 – 2.9 | 180.5 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Slash | 0.872 | 0.912 – 1.06 | 0.758 – 2.513 | 94.4 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 1.668 | 1.648 – 1.77 | 1.387 – 2.042 | 129 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 1.143 | 1.286 – 1.924 | 1.035 – 2.555 | 86 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Slash | 2.451 | 2.405 – 2.591 | 2.047 – 2.959 | 174.6 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 2.083 | 2.049 – 2.21 | 1.735 – 2.557 | 148.3 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.744 | 0.783 – 0.905 | 0.645 – 2.243 | 72 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 2.393 | 2.345 – 2.526 | 1.99 – 2.89 | 154.2 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.751 | 0.794 – 0.906 | 0.656 – 2.343 | 55 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 2.145 | 2.105 – 2.277 | 1.791 – 2.605 | 161.2 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.731 | 0.773 – 0.887 | 0.637 – 2.263 | 60 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 2.197 | 2.159 – 2.295 | 1.809 – 2.577 | 91.5 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Slash | 2.503 | 2.45 – 2.641 | 2.072 – 2.993 | 150.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 1.918 | 1.883 – 2.055 | 1.595 – 2.404 | 185.4 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 2.154 | 2.126 – 2.287 | 1.789 – 2.622 | 126.7 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 0.951 | 0.943 – 1.008 | 0.792 – 1.158 | 64.4 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.543 | 0.576 – 0.652 | 0.474 – 1.759 | 42 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Stab | 0.826 | 0.825 – 0.882 | 0.687 – 1.086 | 111.8 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 0.722 | 0.797 – 1.658 | 0.647 – 2.142 | 40.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 2.151 | 2.124 – 2.282 | 1.786 – 2.6 | 123.8 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Stab | 2.445 | 2.404 – 2.549 | 2.015 – 2.866 | 89.4 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Stab | 1.152 | 1.141 – 1.216 | 0.959 – 1.365 | 61.1 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Slash | 2.253 | 2.213 – 2.372 | 1.865 – 2.679 | 127 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Slash | 0.635 | 0.672 – 0.749 | 0.555 – 1.976 | 44.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Stab | 2.386 | 2.342 – 2.503 | 1.971 – 2.81 | 113.3 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 0.861 | 0.956 – 1.915 | 0.774 – 2.472 | 44.8 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 1.671 | 1.652 – 1.749 | 1.39 – 1.945 | 56.5 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 1.957 | 1.925 – 2.042 | 1.615 – 2.298 | 86.9 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Crush | 1.201 | 1.342 – 2.163 | 1.082 – 2.793 | 59.1 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Stab | 1.075 | 1.187 – 2.013 | 0.964 – 2.607 | 58.2 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 0.935 | 1.041 – 1.535 | 0.847 – 1.984 | 40.2 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.807 | 0.85 – 0.943 | 0.699 – 2.238 | 35.8 | 0 | Mausoleum |
| Phantasm Orb | 62 | Melee · Stab | 0.437 | 0.456 – 0.503 | 0.377 – 1.093 | 19.4 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 1.043 | 1.092 – 1.208 | 0.902 – 2.621 | 46.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Melee · Stab | 0.971 | 0.962 – 1.021 | 0.804 – 1.145 | 43.8 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 1.854 | 1.831 – 1.931 | 1.522 – 2.153 | 45.6 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 1.978 | 1.949 – 2.071 | 1.637 – 2.328 | 78.7 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.594 | 0.622 – 0.689 | 0.514 – 1.6 | 25.1 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 2.144 | 2.105 – 2.234 | 1.769 – 2.504 | 96.7 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Stab | 2.225 | 2.196 – 2.324 | 1.845 – 2.597 | 70.9 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 2.202 | 2.168 – 2.298 | 1.817 – 2.584 | 85.2 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Crush | 0.825 | 0.915 – 2.053 | 0.739 – 2.654 | 32.4 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 2.227 | 2.192 – 2.321 | 1.841 – 2.603 | 81.5 | 0 | Desert Plains |
| Young Black Dragon | 66 | Melee · Stab | 2.268 | 2.233 – 2.369 | 1.872 – 2.664 | 84.1 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 1.881 | 1.86 – 1.967 | 1.562 – 2.194 | 64.4 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 1.299 | 1.287 – 1.366 | 1.076 – 1.524 | 44 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 1.868 | 1.847 – 1.953 | 1.554 – 2.176 | 58.8 | 0 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 1.447 | 1.428 – 1.502 | 1.186 – 1.678 | 32.1 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Crush | 0.382 | 0.424 – 1.463 | 0.341 – 1.904 | 13.2 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 1.886 | 1.867 – 1.978 | 1.57 – 2.219 | 61.5 | 0 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 1.252 | 1.239 – 1.311 | 1.031 – 1.457 | 38.5 | 0 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 1.822 | 1.801 – 1.899 | 1.496 – 2.114 | 53 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 1.212 | 1.198 – 1.268 | 0.998 – 1.41 | 33.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 1.688 | 1.667 – 1.762 | 1.395 – 1.962 | 50.2 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 1.168 | 1.153 – 1.214 | 0.954 – 1.355 | 25.3 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Crush | 0.117 | 0.129 – 1.162 | 0.103 – 1.535 | 1.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Stab | 0.574 | 0.567 – 0.6 | 0.471 – 0.671 | 15.7 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 0.758 | 0.744 – 0.788 | 0.617 – 0.88 | 5.5 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Stab | 1.946 | 1.923 – 2.024 | 1.599 – 2.257 | 40.5 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 1.944 | 1.916 – 2.024 | 1.613 – 2.26 | 65.8 | 0 | Windy Plains |
| Sand Sentinel | 77 | Melee · Stab | 0.262 | 0.271 – 0.299 | 0.225 – 0.581 | 7.6 | 0 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 0.631 | 0.622 – 0.658 | 0.515 – 0.732 | 14.8 | 0.01 | Windy Plains |
| Baby Wurm | 79 | Melee · Crush | 0.043 | 0.048 – 1.142 | 0.038 – 1.507 | 0.5 | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Melee · Stab | 0.304 | 0.315 – 0.35 | 0.262 – 0.683 | 9.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Melee · Block | 1.49 | 1.637 – 2.006 | 1.335 – 2.605 | 45.3 | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 1.827 | 1.805 – 1.911 | 1.517 – 2.127 | 56.2 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Stab | 0.471 | 0.465 – 0.492 | 0.384 – 0.548 | 8.5 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 1.734 | 1.707 – 1.8 | 1.413 – 2.008 | 31.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 2.415 | 2.377 – 2.508 | 1.978 – 2.792 | 43.6 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Crush | 1.305 | 1.444 – 1.925 | 1.169 – 2.511 | 38.4 | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Stab | 0.292 | 0.303 – 0.334 | 0.251 – 0.515 | 5.3 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Stab | 1.33 | 1.313 – 1.381 | 1.09 – 1.543 | 28.8 | 0 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 1.789 | 1.761 – 1.859 | 1.467 – 2.07 | 40.4 | 0 | Dreary Barrens |
| Scar Golem | 82 | Melee · Crush | 0.171 | 0.189 – 1.143 | 0.152 – 1.505 | 3.7 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 1.207 | 1.19 – 1.256 | 0.986 – 1.401 | 23.3 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0.474 | 0.535 – 1.263 | 0.434 – 1.65 | 3.6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Stab | 0.251 | 0.259 – 0.282 | 0.216 – 0.376 | 2.5 | 1.18 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.452 | 0.471 – 0.52 | 0.389 – 1.032 | 12.8 | 0.01 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Stab | 0.31 | 0.305 – 0.323 | 0.253 – 0.36 | 6 | 3.13 | Windy Plains |
| Black Dragon | 85 | Melee · Stab | 1.63 | 1.609 – 1.692 | 1.334 – 1.891 | 29.8 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 1.124 | 1.109 – 1.172 | 0.918 – 1.305 | 19.9 | 0 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 1.325 | 1.306 – 1.377 | 1.082 – 1.537 | 24.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 0.696 | 0.685 – 0.725 | 0.567 – 0.807 | 12.2 | 3.77 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 1.07 | 1.052 – 1.113 | 0.874 – 1.241 | 17.6 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 1.269 | 1.251 – 1.323 | 1.036 – 1.473 | 20.2 | 0.01 | Bloodlands |
| Emerald Dragon | 88 | Melee · Stab | 1.506 | 1.481 – 1.566 | 1.23 – 1.747 | 23.3 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 1.227 | 1.206 – 1.278 | 1.003 – 1.424 | 17 | 0.54 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 1.48 | 1.455 – 1.537 | 1.208 – 1.714 | 25.5 | 0.87 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 1.38 | 1.356 – 1.435 | 1.128 – 1.601 | 19.2 | 0 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 0.628 | 0.618 – 0.652 | 0.512 – 0.728 | 8.7 | 6.14 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Stab | 1.676 | 1.647 – 1.74 | 1.367 – 1.94 | 28 | 0.18 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Stab | 1.289 | 1.263 – 1.335 | 1.048 – 1.496 | 5.3 | 0.01 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Stab | 0.444 | 0.437 – 0.462 | 0.361 – 0.515 | 7.2 | 10.11 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 1.417 | 1.392 – 1.474 | 1.157 – 1.643 | 22.8 | 2.07 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 1.058 | 1.037 – 1.099 | 0.861 – 1.226 | 7.7 | 0.74 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 1.303 | 1.282 – 1.359 | 1.064 – 1.512 | 20.2 | 2.66 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 1.327 | 1.305 – 1.379 | 1.083 – 1.539 | 24.3 | 1.64 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 0.729 | 0 – 0.956 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Crush | 0.108 | 0.12 – 0.496 | 0.096 – 0.658 | 1.8 | 0.08 | Storm Valley |
| Storm Dragon | 92 | Melee · Stab | 1.377 | 1.35 – 1.428 | 1.122 – 1.596 | 8.9 | 0 | Storm Valley |
| Storm Elemental | 92 | Melee · Stab | 0.355 | 0.349 – 0.369 | 0.289 – 0.412 | 6.2 | 0 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 1.187 | 1.17 – 1.236 | 0.969 – 1.377 | 21.7 | 0.02 | Storm Valley |
| Storm Lynx | 92 | Melee · Stab | 1.429 | 1.413 – 1.486 | 1.171 – 1.66 | 27.6 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Stab | 1.379 | 1.359 – 1.433 | 1.125 – 1.599 | 23.9 | 4.9 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 0.946 | 0.931 – 0.986 | 0.773 – 1.098 | 16.9 | 3.29 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 1.172 | 1.155 – 1.22 | 0.957 – 1.36 | 21.9 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Crush | 0.708 | 0.779 – 1.678 | 0.634 – 2.188 | 15.3 | 0.46 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Crush | 0.131 | 0.145 – 0.601 | 0.116 – 0.796 | 2.8 | 8.86 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Stab | 0.342 | 0.336 – 0.355 | 0.278 – 0.396 | 5.8 | 27.16 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 0.911 | 0.894 – 0.945 | 0.743 – 1.056 | 9.7 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Crush | 0.185 | 0.205 – 1.047 | 0.165 – 1.378 | 3.8 | 2.15 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Crush | 0.357 | 0.394 – 1.519 | 0.318 – 1.986 | 7.1 | 0.71 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Crush | 0.061 | 0.068 – 0.57 | 0.054 – 0.754 | 1.1 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 1.103 | 1.084 – 1.148 | 0.899 – 1.278 | 12.1 | 3.14 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.558 | 0.551 – 0.583 | 0.455 – 0.648 | 7.2 | 12.81 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Stab | 1.315 | 1.292 – 1.369 | 1.074 – 1.525 | 16.6 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.556 | 0.546 – 0.578 | 0.452 – 0.645 | 5.8 | 11.81 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Stab | 0.268 | 0.262 – 0.277 | 0.217 – 0.31 | 0.4 | 0.37 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.361 | 0.348 – 0.421 | 0.269 – 1.536 | 489.3 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.362 | 0.349 – 0.421 | 0.269 – 1.703 | 489.6 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | 0.362 | 0.349 – 0.422 | 0.269 – 1.867 | 490.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.669 | 0.642 – 0.768 | 0.506 – 1.617 | 452.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.676 | 0.649 – 0.778 | 0.511 – 1.783 | 457.7 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.807 | 0.772 – 0.919 | 0.612 – 1.656 | 436.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 0.972 | 0.93 – 1.108 | 0.738 – 1.997 | 438.5 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.772 | 0.742 – 0.878 | 0.592 – 1.612 | 417.9 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 1.035 | 0.999 – 1.169 | 0.803 – 1.721 | 400.3 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.939 | 0.904 – 1.068 | 0.717 – 1.774 | 423.6 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Accurate | 1.553 | 1.515 – 1.677 | 1.262 – 1.995 | 262.7 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 1.104 | 1.075 – 1.248 | 0.86 – 1.745 | 373.6 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 1.074 | 1.033 – 1.221 | 0.825 – 1.982 | 415.4 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | 1.586 | 1.539 – 1.758 | 1.277 – 2.274 | 330.1 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | 1.285 | 1.244 – 1.434 | 1.02 – 1.9 | 347.7 | 0 | Slime Forest |
| Bee | 23 | Ranged · Long-Range | 1.408 | 1.376 – 1.549 | 1.142 – 2.096 | 272.2 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 1.519 | 1.484 – 1.657 | 1.231 – 2.068 | 274.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 1.237 | 1.198 – 1.372 | 0.994 – 1.747 | 334.8 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 2.049 | 2.011 – 2.195 | 1.705 – 2.564 | 184.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 1.635 | 1.61 – 1.774 | 1.345 – 2.242 | 232.9 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 1.806 | 1.765 – 1.979 | 1.465 – 2.567 | 271.6 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 1.609 | 1.57 – 1.786 | 1.301 – 2.411 | 311.1 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 1.314 | 1.288 – 1.463 | 1.062 – 2.005 | 296.5 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 1.756 | 1.729 – 1.892 | 1.456 – 2.294 | 206.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Long-Range | 1.628 | 1.602 – 1.748 | 1.355 – 2.149 | 183.6 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 1.593 | 1.556 – 1.761 | 1.29 – 2.376 | 308.1 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 1.618 | 1.591 – 1.717 | 1.351 – 1.988 | 175.2 | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 1.176 | 1.333 – 1.65 | 1.067 – 2.225 | 127.3 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 1.521 | 1.495 – 1.614 | 1.269 – 1.866 | 152.5 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 1.664 | 1.636 – 1.786 | 1.383 – 2.129 | 195.8 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 1.944 | 1.911 – 2.074 | 1.623 – 2.433 | 175.4 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | 0.647 | 0.684 – 0.781 | 0.564 – 2.162 | 58.4 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 1.88 | 1.848 – 1.998 | 1.572 – 2.352 | 159 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 1.648 | 1.623 – 1.752 | 1.373 – 2.05 | 148.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 2.053 | 2.02 – 2.209 | 1.702 – 2.64 | 205.8 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 1.769 | 1.737 – 1.898 | 1.472 – 2.26 | 184.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 1.575 | 1.556 – 1.673 | 1.309 – 1.916 | 133.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 1.83 | 1.8 – 1.943 | 1.525 – 2.264 | 165.1 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 1.982 | 1.947 – 2.107 | 1.654 – 2.47 | 162.6 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 1.762 | 1.744 – 1.844 | 1.468 – 2.052 | 58.2 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 1.892 | 1.864 – 1.985 | 1.56 – 2.244 | 96.6 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 1.686 | 1.657 – 1.79 | 1.406 – 2.078 | 163 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 1.867 | 1.839 – 1.984 | 1.552 – 2.279 | 140.4 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Powerful | 0.616 | 0.649 – 0.752 | 0.535 – 1.976 | 66.7 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 2.125 | 2.092 – 2.269 | 1.772 – 2.679 | 164.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 0.871 | 0.978 – 1.688 | 0.785 – 2.238 | 65.5 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Long-Range | 1.661 | 1.641 – 1.758 | 1.383 – 2.034 | 118.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 1.804 | 1.781 – 1.914 | 1.499 – 2.183 | 128.5 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.575 | 0.609 – 0.704 | 0.502 – 1.785 | 55.6 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 1.759 | 1.737 – 1.86 | 1.46 – 2.122 | 113.3 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.594 | 0.628 – 0.7 | 0.519 – 1.628 | 43.5 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 1.687 | 1.665 – 1.79 | 1.401 – 2.054 | 126.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.565 | 0.598 – 0.672 | 0.494 – 1.544 | 46.4 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 1.629 | 1.607 – 1.7 | 1.35 – 1.896 | 67.8 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Long-Range | 1.633 | 1.611 – 1.721 | 1.352 – 1.955 | 98.2 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 1.22 | 1.21 – 1.3 | 1.016 – 1.527 | 118 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 1.474 | 1.449 – 1.537 | 1.216 – 1.727 | 86.7 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.639 | 0.636 – 0.678 | 0.529 – 0.763 | 43.2 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Powerful | 0.671 | 0.71 – 0.808 | 0.586 – 2.352 | 51.9 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 1.485 | 1.466 – 1.604 | 1.232 – 2.032 | 200.9 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 1.094 | 1.222 – 2.038 | 0.986 – 2.673 | 61.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 1.629 | 1.606 – 1.72 | 1.347 – 1.972 | 93.8 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 1.61 | 1.594 – 1.692 | 1.341 – 1.894 | 58.9 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 2 | 1.976 – 2.112 | 1.659 – 2.41 | 106.2 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Long-Range | 1.063 | 1.054 – 1.128 | 0.886 – 1.285 | 59.9 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.542 | 0.572 – 0.636 | 0.472 – 1.837 | 37.6 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 1.628 | 1.607 – 1.708 | 1.348 – 1.933 | 77.3 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 0.603 | 0.663 – 1.639 | 0.54 – 2.109 | 31.4 | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 2.308 | 2.275 – 2.416 | 1.911 – 2.716 | 78.1 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 1.403 | 1.389 – 1.467 | 1.167 – 1.637 | 62.2 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 0.869 | 0.965 – 1.751 | 0.784 – 2.268 | 42.7 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 0.849 | 0.938 – 1.613 | 0.76 – 2.074 | 45.9 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 1.44 | 1.588 – 2.019 | 1.291 – 2.617 | 61.9 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.69 | 0.724 – 0.799 | 0.599 – 1.794 | 30.6 | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.727 | 0.755 – 0.838 | 0.631 – 1.842 | 32.3 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.66 | 0.694 – 0.766 | 0.573 – 1.819 | 29.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 1.883 | 1.856 – 1.975 | 1.554 – 2.242 | 85 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 0.86 | 0.848 – 0.896 | 0.703 – 0.999 | 21.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 0.978 | 0.967 – 1.018 | 0.804 – 1.135 | 39 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.807 | 0.85 – 0.943 | 0.7 – 2.376 | 34.1 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 1.507 | 1.487 – 1.574 | 1.249 – 1.754 | 68 | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 1.254 | 1.242 – 1.319 | 1.038 – 1.47 | 39.9 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 1.332 | 1.319 – 1.399 | 1.106 – 1.571 | 51.5 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0.513 | 0.57 – 1.582 | 0.46 – 2.046 | 20.1 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 1.331 | 1.319 – 1.398 | 1.104 – 1.567 | 48.7 | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 1.404 | 1.39 – 1.474 | 1.166 – 1.644 | 52 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 1.105 | 1.095 – 1.157 | 0.912 – 1.292 | 37.9 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 2.099 | 2.071 – 2.198 | 1.74 – 2.458 | 71 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 1.089 | 1.08 – 1.142 | 0.897 – 1.269 | 34.3 | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 0.744 | 0.734 – 0.776 | 0.608 – 0.864 | 16.5 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0.245 | 0.271 – 1.306 | 0.219 – 1.714 | 8.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 1.439 | 1.425 – 1.512 | 1.192 – 1.685 | 46.9 | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 2.077 | 2.054 – 2.172 | 1.726 – 2.425 | 63.9 | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 1.231 | 1.215 – 1.28 | 1.01 – 1.428 | 35.8 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 2.05 | 2.027 – 2.145 | 1.706 – 2.386 | 56.6 | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 1.168 | 1.154 – 1.219 | 0.962 – 1.357 | 34.7 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 2.035 | 2.005 – 2.114 | 1.666 – 2.354 | 44.1 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | 0.045 | 0.05 – 1.058 | 0.04 – 1.393 | 0.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 1.341 | 1.328 – 1.404 | 1.105 – 1.566 | 36.6 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 1.608 | 1.578 – 1.671 | 1.311 – 1.863 | 11.6 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 0.953 | 0.94 – 0.994 | 0.78 – 1.109 | 19.8 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Long-Range | 1.511 | 1.496 – 1.585 | 1.254 – 1.757 | 51.1 | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Long-Range | 0.53 | 0.552 – 0.61 | 0.457 – 1.362 | 15.4 | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 2.038 | 2.015 – 2.13 | 1.687 – 2.368 | 48 | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | 0.005 | 0.005 – 1.043 | 0.004 – 1.372 | 0.1 | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Long-Range | 0.592 | 0.618 – 0.686 | 0.51 – 1.529 | 17.8 | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 1.085 | 1.194 – 1.5 | 0.972 – 1.954 | 33 | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 0.784 | 0.775 – 0.817 | 0.643 – 0.914 | 24.1 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 1.133 | 1.118 – 1.182 | 0.926 – 1.319 | 20.4 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 0.894 | 0.882 – 0.932 | 0.731 – 1.039 | 16.1 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 0.948 | 0.934 – 0.989 | 0.775 – 1.101 | 17.1 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 0.762 | 0.838 – 1.211 | 0.683 – 1.577 | 22.4 | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Long-Range | 0.616 | 0.641 – 0.71 | 0.53 – 1.231 | 11.1 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 1.941 | 1.914 – 2.018 | 1.591 – 2.249 | 42 | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 0.732 | 0.722 – 0.763 | 0.598 – 0.85 | 16.5 | 0.02 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0.086 | 0.095 – 1.039 | 0.076 – 1.368 | 1.9 | 0.01 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 0.77 | 0.757 – 0.802 | 0.628 – 0.893 | 14.9 | 1.1 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.291 | 0.328 – 0.775 | 0.266 – 1.014 | 2.2 | 0.02 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Long-Range | 0.566 | 0.584 – 0.643 | 0.487 – 0.934 | 5.6 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.794 | 0.827 – 0.914 | 0.686 – 1.969 | 22.4 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 1.529 | 1.508 – 1.587 | 1.246 – 1.771 | 29.6 | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 0.736 | 0.726 – 0.767 | 0.6 – 0.857 | 13.4 | 0.1 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 1.901 | 1.866 – 1.971 | 1.549 – 2.202 | 33.6 | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.496 | 0.487 – 0.515 | 0.404 – 0.575 | 9.1 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 1.494 | 1.476 – 1.551 | 1.22 – 1.733 | 26.1 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 0.682 | 0.669 – 0.709 | 0.556 – 0.79 | 11.2 | 2.71 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.654 | 0.644 – 0.682 | 0.533 – 0.761 | 10.4 | 1.16 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.667 | 0.657 – 0.696 | 0.543 – 0.775 | 10.3 | 0.88 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.631 | 0.62 – 0.655 | 0.514 – 0.731 | 8.8 | 3.56 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 0.782 | 0.769 – 0.814 | 0.638 – 0.907 | 13.5 | 4.35 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 0.696 | 0.685 – 0.725 | 0.567 – 0.807 | 9.7 | 1.02 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 1.369 | 1.348 – 1.427 | 1.118 – 1.588 | 19 | 0.01 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Long-Range | 0.607 | 0.598 – 0.633 | 0.495 – 0.704 | 10.1 | 2.42 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.565 | 0.553 – 0.584 | 0.459 – 0.655 | 2.3 | 1.05 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 1.047 | 1.033 – 1.092 | 0.856 – 1.216 | 16.9 | 0.41 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 0.742 | 0.73 – 0.772 | 0.605 – 0.86 | 12 | 7.08 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 1.158 | 1.136 – 1.202 | 0.943 – 1.343 | 8.5 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 0.851 | 0.837 – 0.885 | 0.694 – 0.987 | 13.2 | 7.71 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.663 | 0.654 – 0.692 | 0.541 – 0.772 | 12.1 | 12.28 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.586 | 0 – 0.768 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0.067 | 0.074 – 0.467 | 0.059 – 0.618 | 1.1 | 1.9 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.606 | 0.594 – 0.627 | 0.492 – 0.703 | 3.9 | 0.31 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 0.866 | 0.854 – 0.902 | 0.707 – 1.006 | 15 | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.435 | 0.429 – 0.454 | 0.354 – 0.506 | 8 | 1.9 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.637 | 0.628 – 0.665 | 0.52 – 0.742 | 12.3 | 0.02 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Long-Range | 0.471 | 0.465 – 0.492 | 0.384 – 0.548 | 8.2 | 11.49 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 0.603 | 0.592 – 0.627 | 0.492 – 0.699 | 10.7 | 16.26 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.602 | 0.593 – 0.628 | 0.491 – 0.698 | 11.2 | 0.65 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0.378 | 0.417 – 1.084 | 0.337 – 1.427 | 8.2 | 3.15 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0.442 | 0.488 – 1.351 | 0.395 – 1.773 | 9.3 | 0.44 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 0.828 | 0.817 – 0.864 | 0.676 – 0.965 | 14.1 | 5.1 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 0.568 | 0.557 – 0.59 | 0.462 – 0.658 | 6 | 1.95 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0.101 | 0.111 – 0.951 | 0.089 – 1.252 | 2 | 6.47 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0.186 | 0.205 – 1.141 | 0.165 – 1.502 | 3.7 | 3.64 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0.269 | 0.298 – 1.297 | 0.239 – 1.708 | 4.9 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.563 | 0.554 – 0.586 | 0.458 – 0.654 | 6.2 | 8.88 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 1.244 | 1.221 – 1.294 | 1.016 – 1.443 | 16 | 1.09 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Long-Range | 0.451 | 0.443 – 0.47 | 0.367 – 0.524 | 5.7 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 1.23 | 1.207 – 1.279 | 1.003 – 1.425 | 12.8 | 1.2 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 0.678 | 0.663 – 0.702 | 0.551 – 0.786 | 1 | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.383 | 0.372 – 0.452 | 0.281 – 1.864 | 518.9 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.374 | 0.361 – 0.438 | 0.276 – 1.549 | 506.8 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.383 | 0.371 – 0.451 | 0.281 – 1.919 | 518.1 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.725 | 0.7 – 0.844 | 0.539 – 1.957 | 490.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.701 | 0.676 – 0.816 | 0.525 – 1.613 | 474.4 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.858 | 0.825 – 0.991 | 0.646 – 2.02 | 464.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 0.976 | 0.94 – 1.118 | 0.743 – 1.845 | 440.3 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.867 | 0.841 – 1.006 | 0.651 – 2.217 | 469.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 1.115 | 1.077 – 1.269 | 0.85 – 2.066 | 431.1 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.913 | 0.888 – 1.044 | 0.703 – 1.786 | 411.9 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 1.797 | 1.758 – 1.965 | 1.456 – 2.428 | 304.1 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.223 | 1.177 – 1.391 | 0.94 – 2.138 | 413.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Focused | 1.058 | 1.03 – 1.208 | 0.816 – 1.99 | 409 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 1.513 | 1.475 – 1.687 | 1.223 – 2.28 | 315.1 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 1.03 | 1.006 – 1.138 | 0.834 – 1.623 | 278.9 | 0 | Slime Forest |
| Bee | 23 | Magic · Focused | 0.97 | 0.956 – 1.046 | 0.806 – 1.332 | 187.6 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.835 | 1.78 – 2.013 | 1.475 – 2.476 | 331.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.464 | 1.429 – 1.661 | 1.137 – 2.403 | 396.2 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 1.702 | 1.674 – 1.806 | 1.421 – 2.095 | 153.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Focused | 0.823 | 0.82 – 0.877 | 0.685 – 1.055 | 117.2 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 1.393 | 1.373 – 1.513 | 1.155 – 1.93 | 209.6 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 1.323 | 1.297 – 1.447 | 1.078 – 2.046 | 255.7 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 0.721 | 0.712 – 0.778 | 0.601 – 1.016 | 162.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 1.01 | 1.005 – 1.076 | 0.842 – 1.28 | 118.9 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Focused | 0.858 | 0.848 – 0.904 | 0.712 – 1.051 | 96.7 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 1.285 | 1.261 – 1.401 | 1.05 – 1.862 | 248.5 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 2.061 | 2.02 – 2.213 | 1.698 – 2.571 | 223.2 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 0.96 | 1.098 – 1.446 | 0.869 – 1.945 | 104 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 2.008 | 1.966 – 2.15 | 1.667 – 2.49 | 201.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 1.896 | 1.867 – 2.048 | 1.562 – 2.507 | 223.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 1.944 | 1.913 – 2.085 | 1.623 – 2.495 | 175.4 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.415 | 0.441 – 0.508 | 0.361 – 1.629 | 37.4 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 0.851 | 0.841 – 0.899 | 0.706 – 1.031 | 72 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 2.178 | 2.138 – 2.338 | 1.812 – 2.735 | 196.5 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 1.355 | 1.341 – 1.45 | 1.126 – 1.74 | 135.9 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Focused | 0.789 | 0.78 – 0.835 | 0.654 – 0.966 | 82.1 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 2.119 | 2.076 – 2.241 | 1.764 – 2.56 | 179.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 0.761 | 0.753 – 0.805 | 0.632 – 0.93 | 68.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 0.958 | 0.948 – 1.013 | 0.793 – 1.158 | 78.6 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Focused | 0.519 | 0.511 – 0.541 | 0.424 – 0.603 | 17.1 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 0.797 | 0.794 – 0.845 | 0.66 – 0.952 | 40.7 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 2.203 | 2.166 – 2.363 | 1.821 – 2.756 | 212.9 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 0.837 | 0.83 – 0.888 | 0.697 – 1.011 | 62.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Focused | 0.304 | 0.323 – 0.367 | 0.264 – 0.917 | 33 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 1.017 | 1.006 – 1.075 | 0.842 – 1.238 | 78.6 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 1.468 | 1.656 – 2.154 | 1.326 – 2.891 | 110.4 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 0.72 | 0.716 – 0.763 | 0.599 – 0.861 | 51.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 2.065 | 2.036 – 2.196 | 1.72 – 2.567 | 147.1 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.774 | 0.81 – 0.937 | 0.67 – 2.417 | 74.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 0.548 | 0.546 – 0.58 | 0.454 – 0.655 | 35.3 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.775 | 0.817 – 0.92 | 0.676 – 2.233 | 56.7 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 2.019 | 1.981 – 2.142 | 1.683 – 2.449 | 151.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.779 | 0.821 – 0.941 | 0.678 – 2.41 | 63.9 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 2.115 | 2.081 – 2.208 | 1.744 – 2.482 | 88.1 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 0.631 | 0.628 – 0.669 | 0.524 – 0.756 | 37.9 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Focused | 0.326 | 0.325 – 0.346 | 0.271 – 0.393 | 31.5 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 2.036 | 2.008 – 2.155 | 1.691 – 2.458 | 119.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 0.785 | 0.781 – 0.834 | 0.657 – 0.951 | 53.1 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.307 | 0.325 – 0.37 | 0.265 – 1.142 | 23.7 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 0.642 | 0.639 – 0.691 | 0.533 – 0.875 | 86.9 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 0.736 | 0.82 – 1.452 | 0.666 – 1.894 | 41.5 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 2.029 | 1.991 – 2.131 | 1.674 – 2.412 | 116.8 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.568 | 0.563 – 0.596 | 0.469 – 0.665 | 20.8 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 0.805 | 0.801 – 0.85 | 0.667 – 0.956 | 42.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.384 | 0.382 – 0.405 | 0.318 – 0.456 | 21.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.622 | 0.659 – 0.748 | 0.543 – 2.401 | 43.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 0.62 | 0.615 – 0.652 | 0.513 – 0.726 | 29.4 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 0.864 | 0.953 – 1.94 | 0.774 – 2.502 | 45 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 0.982 | 0.974 – 1.029 | 0.81 – 1.15 | 33.2 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 2.086 | 2.056 – 2.192 | 1.717 – 2.474 | 92.5 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.435 | 0.484 – 0.922 | 0.389 – 1.206 | 21.4 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Focused | 1.252 | 1.373 – 2.099 | 1.123 – 2.741 | 67.8 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 0.715 | 0.796 – 1.053 | 0.642 – 1.375 | 30.7 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.817 | 0.861 – 0.954 | 0.708 – 2.441 | 36.2 | 0 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.288 | 0.302 – 0.335 | 0.248 – 0.852 | 12.8 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Focused | 0.232 | 0.242 – 0.268 | 0.2 – 0.572 | 10.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 0.672 | 0.667 – 0.707 | 0.556 – 0.792 | 30.3 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 1.509 | 1.489 – 1.569 | 1.238 – 1.75 | 37.1 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 1.643 | 1.624 – 1.719 | 1.364 – 1.918 | 65.4 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.297 | 0.311 – 0.345 | 0.255 – 0.892 | 12.6 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 1.835 | 1.806 – 1.914 | 1.516 – 2.149 | 82.8 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.417 | 0.413 – 0.438 | 0.342 – 0.49 | 13.3 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.382 | 0.379 – 0.4 | 0.315 – 0.448 | 14.8 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0.186 | 0.206 – 0.637 | 0.166 – 0.834 | 7.3 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.381 | 0.377 – 0.399 | 0.312 – 0.447 | 13.9 | 0 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.483 | 0.479 – 0.507 | 0.397 – 0.566 | 17.9 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 1.432 | 1.414 – 1.491 | 1.175 – 1.661 | 49.1 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 0.691 | 0.686 – 0.726 | 0.572 – 0.812 | 23.4 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 1.4 | 1.382 – 1.458 | 1.149 – 1.625 | 44.1 | 0 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 1.111 | 1.098 – 1.158 | 0.911 – 1.296 | 24.6 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0.693 | 0.764 – 1.968 | 0.621 – 2.545 | 24.1 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 1.739 | 1.722 – 1.821 | 1.448 – 2.04 | 56.7 | 0 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 0.663 | 0.657 – 0.695 | 0.547 – 0.776 | 20.4 | 0 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 1.681 | 1.665 – 1.764 | 1.394 – 1.959 | 48.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 0.641 | 0.634 – 0.671 | 0.528 – 0.751 | 17.7 | 0 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 1.617 | 1.601 – 1.698 | 1.34 – 1.886 | 48.1 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 0.611 | 0.603 – 0.637 | 0.499 – 0.713 | 13.2 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0.276 | 0.305 – 1.67 | 0.245 – 2.199 | 3.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.443 | 0.437 – 0.464 | 0.363 – 0.519 | 12.1 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.385 | 0.377 – 0.399 | 0.313 – 0.447 | 2.8 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.307 | 0.303 – 0.32 | 0.249 – 0.357 | 6.4 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.251 | 0.248 – 0.263 | 0.205 – 0.294 | 8.5 | 0 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.174 | 0.181 – 0.201 | 0.15 – 0.446 | 5.1 | 0 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.33 | 0.326 – 0.346 | 0.271 – 0.388 | 7.8 | 0 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0.148 | 0.164 – 1.666 | 0.131 – 2.193 | 1.8 | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.204 | 0.211 – 0.235 | 0.176 – 0.534 | 6.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.289 | 0.319 – 0.448 | 0.258 – 0.595 | 8.8 | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 1.364 | 1.349 – 1.424 | 1.121 – 1.583 | 42 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.368 | 0.363 – 0.384 | 0.3 – 0.427 | 6.7 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.241 | 0.238 – 0.252 | 0.196 – 0.281 | 4.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 1.322 | 1.306 – 1.378 | 1.083 – 1.541 | 23.9 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.233 | 0.257 – 0.439 | 0.207 – 0.582 | 6.8 | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.203 | 0.21 – 0.232 | 0.174 – 0.4 | 3.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.266 | 0.262 – 0.277 | 0.216 – 0.309 | 5.8 | 0 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 1.288 | 1.271 – 1.337 | 1.052 – 1.494 | 29.1 | 0 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0.372 | 0.411 – 1.692 | 0.332 – 2.206 | 8.1 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 1.105 | 1.089 – 1.151 | 0.902 – 1.282 | 21.4 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Focused | 0.447 | 0.505 – 1.096 | 0.409 – 1.449 | 3.4 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.177 | 0.183 – 0.201 | 0.153 – 0.289 | 1.7 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.217 | 0.225 – 0.25 | 0.187 – 0.54 | 6.1 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.254 | 0.251 – 0.265 | 0.207 – 0.295 | 4.9 | 0.02 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.234 | 0.231 – 0.244 | 0.19 – 0.272 | 4.3 | 2.68 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.213 | 0.209 – 0.222 | 0.173 – 0.247 | 3.8 | 0.93 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 0.891 | 0.877 – 0.929 | 0.728 – 1.034 | 16.3 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.352 | 0.347 – 0.368 | 0.287 – 0.41 | 6.2 | 0.27 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 1.102 | 1.087 – 1.15 | 0.903 – 1.285 | 18.1 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 0.845 | 0.831 – 0.88 | 0.689 – 0.98 | 13.4 | 0 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.21 | 0.207 – 0.219 | 0.171 – 0.244 | 3.2 | 4.81 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 0.935 | 0.92 – 0.973 | 0.763 – 1.085 | 13 | 0 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 1.152 | 1.131 – 1.196 | 0.941 – 1.337 | 19.9 | 0.01 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.162 | 0.159 – 0.168 | 0.132 – 0.188 | 2.2 | 5.14 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.314 | 0.309 – 0.327 | 0.255 – 0.365 | 4.3 | 0.95 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.226 | 0.223 – 0.236 | 0.184 – 0.264 | 3.8 | 7.73 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.172 | 0.168 – 0.178 | 0.139 – 0.199 | 0.7 | 4.87 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.343 | 0.337 – 0.357 | 0.279 – 0.398 | 5.5 | 2.34 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 1.092 | 1.073 – 1.137 | 0.892 – 1.267 | 17.6 | 0.58 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.257 | 0.252 – 0.267 | 0.209 – 0.299 | 1.9 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 1.199 | 1.18 – 1.25 | 0.98 – 1.391 | 18.6 | 0.81 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.177 | 0.175 – 0.185 | 0.144 – 0.206 | 3.2 | 26.63 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0 | 0 – 1.207 | 0 – 1.583 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0.15 | 0.166 – 0.728 | 0.133 – 0.963 | 2.5 | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.164 | 0.16 – 0.17 | 0.133 – 0.19 | 1.1 | 2.93 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.238 | 0.234 – 0.248 | 0.193 – 0.276 | 4.1 | 0 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 0.791 | 0.78 – 0.824 | 0.646 – 0.918 | 14.5 | 0 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.176 | 0.173 – 0.183 | 0.143 – 0.204 | 3.4 | 2.22 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.174 | 0.172 – 0.182 | 0.142 – 0.203 | 3 | 24.88 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 0.988 | 0.974 – 1.03 | 0.807 – 1.148 | 17.6 | 4.72 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 0.776 | 0.764 – 0.809 | 0.634 – 0.901 | 14.5 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0.117 | 0.129 – 0.38 | 0.103 – 0.504 | 2.5 | 8.32 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0.152 | 0.168 – 0.506 | 0.135 – 0.669 | 3.2 | 2.2 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.259 | 0.255 – 0.27 | 0.21 – 0.301 | 4.4 | 9.18 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 0.948 | 0.932 – 0.985 | 0.773 – 1.099 | 10.1 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0.391 | 0.432 – 1.561 | 0.348 – 2.036 | 8 | 0.65 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0.043 | 0.048 – 0.339 | 0.039 – 0.45 | 0.9 | 9.14 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0.086 | 0.095 – 0.478 | 0.076 – 0.633 | 1.6 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 0.846 | 0.83 – 0.879 | 0.689 – 0.981 | 9.3 | 1.2 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.282 | 0.278 – 0.294 | 0.229 – 0.328 | 3.6 | 3.79 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.165 | 0.162 – 0.172 | 0.134 – 0.192 | 2.1 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.279 | 0.274 – 0.29 | 0.227 – 0.324 | 2.9 | 3.65 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.205 | 0.201 – 0.212 | 0.167 – 0.238 | 0.3 | 0 | Kraken's Domain (dungeon) |

### Mốc 90

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.362 | 0.347 – 0.421 | 0.269 – 2.152 | 489.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.365 | 0.351 – 0.425 | 0.271 – 2.342 | 494.1 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.362 | 0.348 – 0.421 | 0.269 – 1.918 | 489.8 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.698 | 0.671 – 0.808 | 0.523 – 2.202 | 472.5 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.687 | 0.658 – 0.792 | 0.517 – 2.461 | 464.7 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Stab | 0.831 | 0.795 – 0.951 | 0.629 – 2.272 | 449.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Stab | 0.957 | 0.917 – 1.089 | 0.729 – 2.077 | 431.7 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Stab | 0.82 | 0.785 – 0.938 | 0.622 – 2.224 | 444 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Stab | 1.109 | 1.063 – 1.259 | 0.845 – 2.308 | 428.7 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 1 | 0.96 – 1.147 | 0.757 – 2.455 | 451.2 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Stab | 1.867 | 1.82 – 2.051 | 1.508 – 2.593 | 315.8 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 1.222 | 1.173 – 1.378 | 0.94 – 2.379 | 413.6 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Stab | 1.048 | 1.011 – 1.19 | 0.81 – 2.065 | 405.4 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Slash | 1.592 | 1.544 – 1.766 | 1.282 – 2.385 | 331.5 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Stab | 1.499 | 1.445 – 1.696 | 1.159 – 2.568 | 405.7 | 0 | Slime Forest |
| Bee | 23 | Melee · Stab | 1.853 | 1.799 – 2.072 | 1.452 – 2.772 | 358.2 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.853 | 1.79 – 2.045 | 1.459 – 2.746 | 334.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Stab | 1.423 | 1.387 – 1.61 | 1.104 – 2.35 | 385.3 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Slash | 2.026 | 1.988 – 2.167 | 1.687 – 2.522 | 182.8 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Slash | 2.124 | 2.078 – 2.332 | 1.721 – 3.05 | 302.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 1.793 | 1.753 – 1.963 | 1.454 – 2.567 | 269.6 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 1.604 | 1.566 – 1.78 | 1.298 – 2.407 | 310.1 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Slash | 1.607 | 1.561 – 1.806 | 1.257 – 2.739 | 362.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Slash | 2.281 | 2.23 – 2.482 | 1.849 – 3.19 | 268.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Slash | 2.328 | 2.275 – 2.53 | 1.893 – 3.219 | 262.6 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 1.52 | 1.49 – 1.689 | 1.226 – 2.365 | 293.9 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 2.213 | 2.17 – 2.392 | 1.818 – 3.013 | 239.6 | 0 | Murkwoods |
| Treant | 36 | Melee · Slash | 1.753 | 1.949 – 2.242 | 1.576 – 2.915 | 189.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 2.276 | 2.233 – 2.458 | 1.872 – 2.98 | 228.1 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 2.085 | 2.046 – 2.264 | 1.706 – 2.936 | 245.4 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 2.541 | 2.478 – 2.703 | 2.09 – 3.197 | 229.2 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.638 | 0.675 – 0.779 | 0.556 – 2.389 | 57.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Slash | 2.592 | 2.545 – 2.788 | 2.137 – 3.374 | 219.3 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 2.336 | 2.294 – 2.506 | 1.935 – 2.926 | 210.8 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 2.038 | 2.007 – 2.19 | 1.69 – 2.593 | 204.3 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Slash | 2.375 | 2.327 – 2.576 | 1.942 – 3.256 | 247.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 2.382 | 2.346 – 2.558 | 1.977 – 3.065 | 201.5 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Slash | 2.503 | 2.453 – 2.704 | 2.061 – 3.305 | 225.8 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Slash | 1.815 | 1.788 – 1.935 | 1.513 – 2.28 | 148.9 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Slash | 2.934 | 2.88 – 3.068 | 2.42 – 3.443 | 96.9 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Slash | 2.905 | 2.854 – 3.079 | 2.421 – 3.522 | 148.3 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 2.269 | 2.233 – 2.441 | 1.871 – 2.905 | 219.4 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Slash | 2.672 | 2.628 – 2.866 | 2.218 – 3.353 | 200.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Stab | 0.793 | 0.83 – 1.032 | 0.688 – 2.614 | 85.9 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 2.108 | 2.071 – 2.237 | 1.758 – 2.594 | 163 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 1.523 | 1.715 – 2.253 | 1.38 – 2.957 | 114.5 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Slash | 2.709 | 2.658 – 2.904 | 2.255 – 3.401 | 192.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 2.489 | 2.446 – 2.658 | 2.075 – 3.102 | 177.3 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.794 | 0.834 – 0.966 | 0.688 – 2.572 | 76.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Slash | 2.742 | 2.695 – 2.927 | 2.287 – 3.395 | 176.7 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.783 | 0.829 – 0.945 | 0.683 – 2.765 | 57.3 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 2.417 | 2.372 – 2.575 | 2.012 – 2.984 | 181.7 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.765 | 0.807 – 0.928 | 0.665 – 2.678 | 62.7 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 2.696 | 2.648 – 2.831 | 2.228 – 3.224 | 112.3 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Slash | 2.795 | 2.752 – 2.969 | 2.332 – 3.462 | 168.1 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 2.231 | 2.195 – 2.413 | 1.843 – 3.023 | 215.6 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 2.519 | 2.479 – 2.674 | 2.099 – 3.1 | 148.2 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 1.464 | 1.448 – 1.557 | 1.215 – 1.82 | 99.1 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.649 | 0.688 – 0.792 | 0.567 – 2.23 | 50.2 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Slash | 1.257 | 1.24 – 1.355 | 1.05 – 1.75 | 170.2 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 1.075 | 1.198 – 2.051 | 0.969 – 2.683 | 60.6 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 2.483 | 2.44 – 2.637 | 2.065 – 3.014 | 143 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Slash | 2.907 | 2.858 – 3.052 | 2.41 – 3.457 | 106.3 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Slash | 1.791 | 1.767 – 1.891 | 1.482 – 2.154 | 95 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Slash | 2.679 | 2.634 – 2.842 | 2.234 – 3.289 | 151 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.693 | 0.735 – 0.845 | 0.606 – 2.647 | 48.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Slash | 2.796 | 2.752 – 2.957 | 2.319 – 3.369 | 132.8 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 1.27 | 1.413 – 2.268 | 1.143 – 3.004 | 66.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 2.239 | 2.209 – 2.339 | 1.855 – 2.62 | 75.8 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 2.542 | 2.496 – 2.668 | 2.1 – 3.039 | 112.8 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Slash | 1.68 | 1.863 – 2.507 | 1.516 – 3.334 | 82.7 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Slash | 1.457 | 1.637 – 2.163 | 1.317 – 2.841 | 78.9 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 1.408 | 1.553 – 1.998 | 1.262 – 2.587 | 60.5 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.951 | 1.004 – 1.107 | 0.823 – 2.848 | 42.2 | 0 | Mausoleum |
| Phantasm Orb | 62 | Melee · Slash | 0.62 | 0.651 – 0.719 | 0.537 – 1.794 | 27.5 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Slash | 1.017 | 1.074 – 1.199 | 0.888 – 3.178 | 45.1 | 0 | Mausoleum |
| Sea Pegasus | 62 | Melee · Slash | 1.595 | 1.576 – 1.68 | 1.322 – 1.895 | 72 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 2.366 | 2.33 – 2.466 | 1.956 – 2.752 | 58.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 2.456 | 2.419 – 2.571 | 2.027 – 2.914 | 97.8 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.768 | 0.808 – 0.892 | 0.666 – 2.236 | 32.5 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 2.479 | 2.434 – 2.601 | 2.049 – 2.948 | 111.8 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Slash | 2.763 | 2.718 – 2.883 | 2.279 – 3.239 | 88 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Slash | 2.821 | 2.771 – 2.964 | 2.335 – 3.358 | 109.1 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Slash | 1.308 | 1.435 – 2.528 | 1.167 – 3.263 | 51.3 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 2.843 | 2.793 – 2.984 | 2.355 – 3.382 | 104 | 0 | Desert Plains |
| Young Black Dragon | 66 | Melee · Slash | 2.738 | 2.695 – 2.871 | 2.265 – 3.259 | 101.5 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 2.318 | 2.284 – 2.413 | 1.918 – 2.7 | 79.4 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 1.953 | 1.929 – 2.043 | 1.62 – 2.277 | 66.1 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 2.317 | 2.287 – 2.413 | 1.921 – 2.687 | 72.9 | 0 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 1.895 | 1.874 – 1.982 | 1.557 – 2.203 | 42 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Slash | 0.858 | 0.946 – 2.3 | 0.768 – 2.966 | 29.8 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 2.528 | 2.487 – 2.635 | 2.088 – 2.96 | 82.5 | 0 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 1.905 | 1.885 – 1.992 | 1.587 – 2.219 | 58.6 | 0 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 2.511 | 2.479 – 2.622 | 2.082 – 2.939 | 73.1 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 1.849 | 1.832 – 1.943 | 1.535 – 2.156 | 51.1 | 0 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 2.329 | 2.297 – 2.433 | 1.93 – 2.726 | 69.3 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 1.817 | 1.796 – 1.896 | 1.496 – 2.108 | 39.3 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Slash | 0.419 | 0.463 – 2.111 | 0.373 – 2.77 | 5.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Slash | 0.991 | 0.981 – 1.038 | 0.818 – 1.156 | 27.1 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 1.282 | 1.257 – 1.331 | 1.044 – 1.485 | 9.2 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Slash | 2.527 | 2.497 – 2.636 | 2.075 – 2.933 | 52.6 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 2.663 | 2.619 – 2.781 | 2.194 – 3.134 | 90.1 | 0 | Windy Plains |
| Sand Sentinel | 77 | Melee · Slash | 0.387 | 0.403 – 0.446 | 0.333 – 0.99 | 11.3 | 0 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 1.032 | 1.02 – 1.078 | 0.85 – 1.204 | 24.3 | 0 | Windy Plains |
| Baby Wurm | 79 | Melee · Slash | 0.25 | 0.276 – 2.139 | 0.222 – 2.807 | 3.1 | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Slash | 0.446 | 0.466 – 0.517 | 0.384 – 1.154 | 13.4 | 0 | Dreary Barrens |
| Nightwing | 79 | Melee · Slash | 2.121 | 2.312 – 2.622 | 1.905 – 3.36 | 64.5 | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 2.317 | 2.287 – 2.424 | 1.921 – 2.713 | 71.3 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Slash | 0.833 | 0.821 – 0.868 | 0.68 – 0.966 | 15 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 2.588 | 2.555 – 2.695 | 2.125 – 3.002 | 46.7 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 2.917 | 2.872 – 3.036 | 2.386 – 3.351 | 52.6 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Slash | 1.914 | 2.115 – 2.618 | 1.717 – 3.392 | 56.3 | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Slash | 0.45 | 0.467 – 0.515 | 0.388 – 0.898 | 8.1 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Slash | 1.901 | 1.879 – 1.983 | 1.563 – 2.205 | 41.2 | 0 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 2.3 | 2.272 – 2.399 | 1.888 – 2.67 | 51.9 | 0 | Dreary Barrens |
| Scar Golem | 82 | Melee · Slash | 0.551 | 0.608 – 2.159 | 0.492 – 2.822 | 11.9 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 2.096 | 2.072 – 2.183 | 1.724 – 2.431 | 40.5 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0.734 | 0.833 – 1.521 | 0.673 – 2.019 | 5.5 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Slash | 0.406 | 0.419 – 0.462 | 0.349 – 0.671 | 4 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.679 | 0.709 – 0.784 | 0.586 – 1.661 | 19.1 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Slash | 0.541 | 0.533 – 0.564 | 0.441 – 0.629 | 10.5 | 0 | Windy Plains |
| Black Dragon | 85 | Melee · Slash | 2.218 | 2.192 – 2.307 | 1.82 – 2.573 | 40.6 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 2.091 | 2.063 – 2.174 | 1.715 – 2.428 | 37 | 0 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 1.87 | 1.847 – 1.946 | 1.537 – 2.174 | 34.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 1.159 | 1.143 – 1.208 | 0.946 – 1.348 | 20.2 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 1.932 | 1.91 – 2.012 | 1.589 – 2.249 | 31.7 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 1.736 | 1.71 – 1.803 | 1.416 – 2.009 | 27.6 | 0 | Bloodlands |
| Emerald Dragon | 88 | Melee · Slash | 2.081 | 2.054 – 2.16 | 1.706 – 2.414 | 32.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 1.676 | 1.648 – 1.743 | 1.368 – 1.944 | 23.3 | 0 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 1.927 | 1.897 – 1.998 | 1.574 – 2.232 | 33.2 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 2.297 | 2.268 – 2.385 | 1.884 – 2.665 | 31.9 | 0 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 1.056 | 1.038 – 1.1 | 0.862 – 1.225 | 14.7 | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Slash | 2.434 | 2.406 – 2.538 | 2.001 – 2.824 | 40.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Slash | 1.877 | 1.84 – 1.945 | 1.528 – 2.176 | 7.7 | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Slash | 0.778 | 0.767 – 0.811 | 0.634 – 0.904 | 12.5 | 0.58 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 1.86 | 1.833 – 1.931 | 1.517 – 2.153 | 30 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 1.688 | 1.656 – 1.755 | 1.377 – 1.956 | 12.3 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 1.976 | 1.95 – 2.052 | 1.619 – 2.293 | 30.6 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 2.26 | 2.233 – 2.356 | 1.858 – 2.622 | 41.3 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Stab | 0 | 0 – 1.019 | 0 – 1.336 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Slash | 0.501 | 0.553 – 1.525 | 0.446 – 2.008 | 8.2 | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Slash | 1.997 | 1.958 – 2.07 | 1.629 – 2.314 | 12.9 | 0 | Storm Valley |
| Storm Elemental | 92 | Melee · Slash | 0.62 | 0.611 – 0.646 | 0.505 – 0.723 | 10.8 | 0 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 1.721 | 1.699 – 1.788 | 1.411 – 1.999 | 31.5 | 0 | Storm Valley |
| Storm Lynx | 92 | Melee · Slash | 2.013 | 1.99 – 2.101 | 1.657 – 2.336 | 38.9 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 2.26 | 2.228 – 2.349 | 1.854 – 2.621 | 39.2 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 1.8 | 1.776 – 1.87 | 1.473 – 2.086 | 32.1 | 0.54 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 1.61 | 1.588 – 1.671 | 1.315 – 1.867 | 30.1 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Slash | 1.169 | 1.29 – 2.271 | 1.048 – 2.953 | 25.3 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Slash | 0.363 | 0.401 – 1.128 | 0.323 – 1.485 | 7.7 | 0.51 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Slash | 0.597 | 0.588 – 0.622 | 0.486 – 0.694 | 10.2 | 6.35 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 1.74 | 1.714 – 1.814 | 1.422 – 2.02 | 18.5 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Slash | 0.575 | 0.634 – 2.034 | 0.513 – 2.644 | 11.7 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Slash | 0.806 | 0.887 – 2.338 | 0.722 – 3.029 | 16 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Slash | 0.222 | 0.245 – 1.07 | 0.197 – 1.408 | 4 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 1.538 | 1.51 – 1.599 | 1.257 – 1.784 | 16.9 | 0 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 0.951 | 0.934 – 0.989 | 0.775 – 1.101 | 12.2 | 1.07 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 2.203 | 2.167 – 2.287 | 1.797 – 2.548 | 27.7 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 0.934 | 0.919 – 0.973 | 0.761 – 1.084 | 9.7 | 1.24 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Slash | 0.482 | 0.471 – 0.498 | 0.391 – 0.558 | 0.7 | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.364 | 0.35 – 0.424 | 0.27 – 1.762 | 493 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.367 | 0.353 – 0.428 | 0.272 – 1.948 | 496.9 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | 0.368 | 0.353 – 0.429 | 0.272 – 2.141 | 497.5 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.689 | 0.66 – 0.795 | 0.518 – 1.835 | 465.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.699 | 0.671 – 0.809 | 0.524 – 2.022 | 472.8 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.809 | 0.774 – 0.921 | 0.613 – 1.919 | 437.8 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 1.005 | 0.962 – 1.152 | 0.76 – 2.284 | 453.2 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.816 | 0.783 – 0.931 | 0.621 – 1.829 | 441.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 1.081 | 1.039 – 1.22 | 0.829 – 1.957 | 417.9 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.968 | 0.93 – 1.103 | 0.737 – 2.059 | 436.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Long-Range | 1.764 | 1.728 – 1.931 | 1.427 – 2.485 | 298.5 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 1.187 | 1.145 – 1.344 | 0.92 – 1.946 | 401.4 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 1.11 | 1.067 – 1.262 | 0.846 – 2.301 | 429.2 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | 1.762 | 1.712 – 1.971 | 1.368 – 2.559 | 366.8 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Accurate | 1.397 | 1.36 – 1.579 | 1.084 – 2.195 | 378.1 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 1.636 | 1.595 – 1.812 | 1.322 – 2.335 | 316.4 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Powerful | 1.777 | 1.73 – 1.963 | 1.434 – 2.534 | 320.7 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 1.32 | 1.281 – 1.48 | 1.042 – 2.041 | 357.2 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 2.35 | 2.313 – 2.539 | 1.944 – 3.158 | 212.1 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 1.946 | 1.9 – 2.14 | 1.575 – 2.725 | 277.2 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 2.088 | 2.036 – 2.303 | 1.688 – 3.07 | 313.9 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 1.79 | 1.733 – 1.998 | 1.423 – 2.878 | 346 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 1.513 | 1.464 – 1.7 | 1.208 – 2.45 | 341.3 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 2.037 | 2.003 – 2.215 | 1.673 – 2.846 | 239.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Long-Range | 1.957 | 1.93 – 2.12 | 1.612 – 2.7 | 220.7 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Powerful | 1.774 | 1.717 – 1.987 | 1.415 – 2.86 | 343 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 1.902 | 1.871 – 2.038 | 1.577 – 2.4 | 205.9 | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 1.607 | 1.769 – 1.99 | 1.444 – 2.65 | 174 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 1.882 | 1.845 – 2.014 | 1.565 – 2.334 | 188.7 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 1.891 | 1.866 – 2.05 | 1.558 – 2.627 | 222.6 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 2.316 | 2.268 – 2.481 | 1.919 – 2.938 | 209 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | 0.73 | 0.77 – 0.887 | 0.634 – 2.605 | 65.9 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 2.267 | 2.223 – 2.434 | 1.887 – 2.923 | 191.7 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 2.003 | 1.968 – 2.15 | 1.667 – 2.567 | 180.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 2.335 | 2.296 – 2.537 | 1.921 – 3.272 | 234.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 2.042 | 2.01 – 2.215 | 1.689 – 2.831 | 212.6 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Accurate | 1.978 | 1.947 – 2.1 | 1.65 – 2.404 | 167.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 2.191 | 2.158 – 2.357 | 1.822 – 2.829 | 197.7 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 2.393 | 2.355 – 2.572 | 1.99 – 3.097 | 196.3 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 2.282 | 2.252 – 2.386 | 1.891 – 2.679 | 75.3 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 2.366 | 2.337 – 2.508 | 1.969 – 2.884 | 120.8 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 2.008 | 1.972 – 2.157 | 1.671 – 2.581 | 194.1 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 2.297 | 2.26 – 2.449 | 1.921 – 2.873 | 172.7 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | 0.689 | 0.724 – 0.841 | 0.597 – 2.072 | 74.6 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 2.553 | 2.514 – 2.747 | 2.123 – 3.316 | 197.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 1.319 | 1.492 – 2.017 | 1.195 – 2.692 | 99.1 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Long-Range | 2.079 | 2.051 – 2.221 | 1.732 – 2.635 | 148.1 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 2.216 | 2.177 – 2.355 | 1.852 – 2.709 | 157.9 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.634 | 0.671 – 0.787 | 0.552 – 2.196 | 61.3 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 2.176 | 2.148 – 2.315 | 1.809 – 2.709 | 140.3 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.73 | 0.769 – 0.864 | 0.637 – 2.12 | 53.4 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 2.098 | 2.063 – 2.229 | 1.754 – 2.575 | 157.8 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.714 | 0.751 – 0.838 | 0.622 – 2.071 | 58.5 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Accurate | 2.121 | 2.086 – 2.214 | 1.748 – 2.491 | 88.3 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Long-Range | 2.075 | 2.05 – 2.203 | 1.73 – 2.549 | 124.8 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 1.546 | 1.527 – 1.666 | 1.288 – 2.1 | 149.4 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 1.956 | 1.922 – 2.054 | 1.614 – 2.339 | 115.1 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 0.874 | 0.868 – 0.928 | 0.729 – 1.072 | 59.2 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | 0.753 | 0.796 – 0.909 | 0.656 – 2.488 | 58.2 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 1.81 | 1.777 – 1.968 | 1.481 – 2.571 | 245 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 1.646 | 1.844 – 2.488 | 1.487 – 3.332 | 92.8 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 2.121 | 2.093 – 2.249 | 1.762 – 2.561 | 122.1 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 2.187 | 2.153 – 2.287 | 1.809 – 2.573 | 80 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 2.499 | 2.467 – 2.653 | 2.076 – 3.068 | 132.6 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 1.628 | 1.604 – 1.703 | 1.341 – 1.927 | 91.8 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.603 | 0.639 – 0.72 | 0.526 – 2.3 | 41.9 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 2.139 | 2.114 – 2.261 | 1.773 – 2.576 | 101.6 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 1.025 | 1.144 – 2.026 | 0.923 – 2.63 | 53.4 | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 2.914 | 2.87 – 3.056 | 2.406 – 3.469 | 98.6 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 1.956 | 1.924 – 2.041 | 1.614 – 2.297 | 86.8 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 1.401 | 1.556 – 2.2 | 1.261 – 2.86 | 68.9 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 1.302 | 1.455 – 1.95 | 1.172 – 2.568 | 70.5 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 1.984 | 2.193 – 2.552 | 1.794 – 3.3 | 85.2 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.799 | 0.84 – 0.925 | 0.692 – 2.349 | 35.5 | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.936 | 0.98 – 1.083 | 0.81 – 2.57 | 41.5 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.771 | 0.814 – 0.905 | 0.671 – 2.405 | 34.2 | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 2.441 | 2.411 – 2.579 | 2.026 – 2.943 | 110.1 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 1.495 | 1.474 – 1.554 | 1.226 – 1.733 | 36.8 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 1.59 | 1.574 – 1.663 | 1.322 – 1.859 | 63.3 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Powerful | 0.905 | 0.956 – 1.064 | 0.788 – 3.031 | 38.3 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 1.941 | 1.914 – 2.04 | 1.602 – 2.314 | 87.6 | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 1.793 | 1.776 – 1.879 | 1.492 – 2.109 | 57.1 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 1.861 | 1.838 – 1.958 | 1.543 – 2.201 | 72 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 0.981 | 1.076 – 2.03 | 0.878 – 2.624 | 38.5 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 1.857 | 1.836 – 1.957 | 1.539 – 2.197 | 67.9 | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 1.933 | 1.909 – 2.034 | 1.602 – 2.281 | 71.7 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 1.56 | 1.545 – 1.639 | 1.296 – 1.841 | 53.4 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 2.717 | 2.671 – 2.839 | 2.237 – 3.194 | 91.9 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 1.563 | 1.548 – 1.641 | 1.296 – 1.822 | 49.2 | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 1.071 | 1.06 – 1.121 | 0.884 – 1.25 | 23.8 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0.59 | 0.648 – 1.751 | 0.528 – 2.262 | 20.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 1.953 | 1.932 – 2.044 | 1.623 – 2.282 | 63.7 | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 2.619 | 2.587 – 2.749 | 2.166 – 3.125 | 80.6 | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 1.863 | 1.84 – 1.943 | 1.534 – 2.165 | 54.2 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 2.662 | 2.628 – 2.783 | 2.207 – 3.116 | 73.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 1.639 | 1.623 – 1.721 | 1.359 – 1.924 | 48.7 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 2.676 | 2.636 – 2.786 | 2.2 – 3.098 | 58 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | 0.231 | 0.256 – 1.483 | 0.205 – 1.949 | 3.1 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 1.922 | 1.904 – 2.018 | 1.597 – 2.255 | 52.5 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 2.268 | 2.215 – 2.347 | 1.853 – 2.631 | 16.4 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 1.372 | 1.359 – 1.44 | 1.131 – 1.604 | 28.6 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Long-Range | 2.057 | 2.03 – 2.154 | 1.705 – 2.41 | 69.6 | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | 0.781 | 0.813 – 0.899 | 0.675 – 1.924 | 22.7 | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 2.663 | 2.636 – 2.786 | 2.215 – 3.109 | 62.7 | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | 0.119 | 0.132 – 1.461 | 0.106 – 1.927 | 1.5 | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.846 | 0.879 – 0.98 | 0.732 – 2.099 | 25.4 | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 1.6 | 1.754 – 2.013 | 1.437 – 2.598 | 48.6 | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 1.363 | 1.346 – 1.419 | 1.12 – 1.581 | 41.9 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 1.656 | 1.635 – 1.725 | 1.359 – 1.93 | 29.9 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 1.298 | 1.282 – 1.354 | 1.066 – 1.516 | 23.4 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 1.37 | 1.354 – 1.428 | 1.123 – 1.598 | 24.7 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 1.216 | 1.348 – 1.68 | 1.092 – 2.204 | 35.8 | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 0.918 | 0.956 – 1.05 | 0.791 – 1.772 | 16.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 2.478 | 2.455 – 2.6 | 2.06 – 2.884 | 53.7 | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 1.289 | 1.272 – 1.338 | 1.052 – 1.495 | 29.1 | 0 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0.31 | 0.343 – 1.471 | 0.276 – 1.917 | 6.7 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 1.361 | 1.342 – 1.414 | 1.111 – 1.579 | 26.3 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.556 | 0.635 – 1.059 | 0.511 – 1.435 | 4.2 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.842 | 0.869 – 0.955 | 0.723 – 1.367 | 8.3 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 0.931 | 0.974 – 1.079 | 0.806 – 2.602 | 26.2 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 2.128 | 2.104 – 2.221 | 1.75 – 2.47 | 41.1 | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 1.08 | 1.065 – 1.126 | 0.882 – 1.256 | 19.7 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 2.461 | 2.43 – 2.563 | 2.018 – 2.853 | 43.5 | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 0.883 | 0.869 – 0.92 | 0.722 – 1.025 | 16.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 2.119 | 2.091 – 2.203 | 1.738 – 2.457 | 37 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 1.215 | 1.196 – 1.266 | 0.992 – 1.409 | 19.9 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 0.969 | 0.953 – 1.01 | 0.791 – 1.124 | 15.4 | 0 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 0.979 | 0.966 – 1.021 | 0.8 – 1.139 | 15.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 0.917 | 0.904 – 0.956 | 0.748 – 1.065 | 12.7 | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 1.148 | 1.13 – 1.197 | 0.938 – 1.332 | 19.8 | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 1.033 | 1.015 – 1.075 | 0.843 – 1.198 | 14.3 | 0 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 1.98 | 1.946 – 2.055 | 1.615 – 2.29 | 27.5 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Accurate | 0.937 | 0.924 – 0.977 | 0.765 – 1.088 | 15.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 0.837 | 0.819 – 0.866 | 0.68 – 0.971 | 3.4 | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 1.543 | 1.521 – 1.603 | 1.259 – 1.79 | 24.9 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 1.079 | 1.064 – 1.125 | 0.882 – 1.253 | 17.4 | 0.69 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 1.73 | 1.693 – 1.79 | 1.411 – 2.005 | 12.7 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 1.245 | 1.227 – 1.298 | 1.017 – 1.445 | 19.2 | 0.98 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 0.979 | 0.965 – 1.02 | 0.8 – 1.138 | 17.9 | 1.91 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 0.866 | 0 – 1.135 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0.192 | 0.212 – 0.684 | 0.17 – 0.905 | 3.1 | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 0.894 | 0.877 – 0.929 | 0.727 – 1.037 | 5.8 | 0 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 1.276 | 1.258 – 1.328 | 1.042 – 1.482 | 22.1 | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.79 | 0.777 – 0.823 | 0.645 – 0.917 | 14.5 | 0 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 0.934 | 0.922 – 0.975 | 0.764 – 1.089 | 18.1 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Accurate | 0.746 | 0.733 – 0.776 | 0.608 – 0.864 | 12.9 | 1.96 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 1.071 | 1.056 – 1.116 | 0.875 – 1.243 | 19.1 | 4.36 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 0.885 | 0.871 – 0.922 | 0.723 – 1.027 | 16.5 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 0.756 | 0.834 – 1.536 | 0.677 – 2.009 | 16.4 | 0.01 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 0.876 | 0.966 – 1.844 | 0.785 – 2.418 | 18.5 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 1.219 | 1.202 – 1.271 | 0.997 – 1.419 | 20.8 | 0.04 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 1.037 | 1.017 – 1.077 | 0.845 – 1.201 | 11 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0.325 | 0.359 – 1.368 | 0.29 – 1.798 | 6.6 | 0.72 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0.489 | 0.539 – 1.585 | 0.436 – 2.067 | 9.7 | 0.02 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0.642 | 0.708 – 1.811 | 0.574 – 2.355 | 11.8 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 0.832 | 0.819 – 0.864 | 0.678 – 0.965 | 9.1 | 1.29 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 1.819 | 1.788 – 1.891 | 1.485 – 2.11 | 23.4 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Accurate | 0.705 | 0.692 – 0.731 | 0.574 – 0.816 | 8.9 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 1.792 | 1.766 – 1.869 | 1.464 – 2.081 | 18.7 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 1.01 | 0.988 – 1.045 | 0.82 – 1.171 | 1.4 | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.385 | 0.373 – 0.454 | 0.282 – 2.1 | 521.1 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.381 | 0.368 – 0.448 | 0.28 – 1.726 | 515.7 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.382 | 0.37 – 0.45 | 0.28 – 2.186 | 517.5 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.73 | 0.702 – 0.851 | 0.542 – 2.209 | 493.9 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.713 | 0.687 – 0.828 | 0.532 – 1.817 | 482.4 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.898 | 0.866 – 1.044 | 0.669 – 2.218 | 486 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 1.039 | 1.006 – 1.205 | 0.78 – 2.132 | 468.9 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.902 | 0.87 – 1.052 | 0.671 – 2.467 | 488.1 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 1.161 | 1.113 – 1.331 | 0.879 – 2.305 | 448.8 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.967 | 0.934 – 1.107 | 0.737 – 1.856 | 436.4 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Focused | 1.911 | 1.86 – 2.109 | 1.542 – 2.65 | 323.4 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.303 | 1.246 – 1.487 | 0.989 – 2.341 | 440.9 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Focused | 1.112 | 1.075 – 1.27 | 0.847 – 2.084 | 429.9 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 1.608 | 1.558 – 1.803 | 1.291 – 2.475 | 334.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 1.251 | 1.21 – 1.405 | 1.002 – 2.045 | 338.7 | 0 | Slime Forest |
| Bee | 23 | Magic · Empowered | 1.359 | 1.328 – 1.486 | 1.105 – 1.977 | 262.6 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 1.952 | 1.891 – 2.167 | 1.527 – 2.749 | 352.2 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.478 | 1.432 – 1.68 | 1.147 – 2.535 | 400.2 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 2.002 | 1.966 – 2.143 | 1.666 – 2.53 | 180.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Empowered | 1.378 | 1.357 – 1.484 | 1.146 – 1.861 | 196.2 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 1.779 | 1.741 – 1.948 | 1.444 – 2.498 | 267.6 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 1.585 | 1.548 – 1.75 | 1.283 – 2.349 | 306.4 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 1.115 | 1.094 – 1.217 | 0.911 – 1.618 | 251.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 1.565 | 1.54 – 1.682 | 1.303 – 2.068 | 184.2 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Empowered | 1.423 | 1.402 – 1.522 | 1.189 – 1.807 | 160.5 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 1.58 | 1.544 – 1.768 | 1.28 – 2.401 | 305.5 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 2.353 | 2.297 – 2.553 | 1.919 – 3.058 | 254.8 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 1.254 | 1.444 – 1.753 | 1.13 – 2.374 | 135.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 2.321 | 2.282 – 2.501 | 1.908 – 3.032 | 232.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 2.216 | 2.167 – 2.418 | 1.804 – 3.022 | 260.8 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 2.288 | 2.251 – 2.465 | 1.897 – 2.978 | 206.4 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.571 | 0.605 – 0.7 | 0.501 – 2.184 | 51.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 1.448 | 1.433 – 1.536 | 1.207 – 1.778 | 122.5 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 2.401 | 2.361 – 2.578 | 1.983 – 3.008 | 216.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 1.849 | 1.815 – 1.985 | 1.538 – 2.374 | 185.4 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Empowered | 1.362 | 1.343 – 1.449 | 1.133 – 1.708 | 141.8 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 2.567 | 2.509 – 2.73 | 2.12 – 3.147 | 217.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 1.342 | 1.327 – 1.423 | 1.119 – 1.645 | 121.1 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 1.66 | 1.64 – 1.766 | 1.38 – 2.068 | 136.2 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Empowered | 0.978 | 0.97 – 1.026 | 0.805 – 1.145 | 32.3 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 1.333 | 1.32 – 1.408 | 1.105 – 1.583 | 68.1 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 2.471 | 2.427 – 2.667 | 2.031 – 3.223 | 238.9 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 1.531 | 1.513 – 1.62 | 1.274 – 1.869 | 115.1 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Empowered | 0.455 | 0.483 – 0.557 | 0.398 – 1.472 | 49.3 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 1.75 | 1.728 – 1.861 | 1.454 – 2.172 | 135.3 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 1.776 | 2.006 – 2.458 | 1.604 – 3.268 | 133.6 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 1.323 | 1.31 – 1.397 | 1.098 – 1.621 | 94.2 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 2.522 | 2.477 – 2.681 | 2.099 – 3.094 | 179.6 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.837 | 0.875 – 1.02 | 0.726 – 2.634 | 81 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 0.975 | 0.966 – 1.033 | 0.811 – 1.177 | 62.8 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.876 | 0.922 – 1.054 | 0.761 – 2.671 | 64.1 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Focused | 2.403 | 2.359 – 2.556 | 2 – 2.927 | 180.7 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.86 | 0.906 – 1.045 | 0.745 – 2.688 | 70.6 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 2.649 | 2.602 – 2.787 | 2.191 – 3.174 | 110.3 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 1.17 | 1.156 – 1.232 | 0.97 – 1.386 | 70.4 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Empowered | 0.569 | 0.566 – 0.606 | 0.475 – 0.71 | 55 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Focused | 2.615 | 2.561 – 2.76 | 2.175 – 3.13 | 153.9 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 1.404 | 1.39 – 1.482 | 1.165 – 1.72 | 95 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.509 | 0.539 – 0.611 | 0.443 – 1.831 | 39.3 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 1.046 | 1.036 – 1.128 | 0.869 – 1.427 | 141.5 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 1.201 | 1.34 – 2.036 | 1.082 – 2.692 | 67.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 2.445 | 2.403 – 2.585 | 2.032 – 2.947 | 140.8 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 0.972 | 0.964 – 1.022 | 0.804 – 1.141 | 35.5 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 1.527 | 1.506 – 1.599 | 1.262 – 1.811 | 81 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.697 | 0.694 – 0.739 | 0.577 – 0.834 | 39.3 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.728 | 0.77 – 0.873 | 0.636 – 2.797 | 50.5 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 1.043 | 1.033 – 1.097 | 0.865 – 1.233 | 49.5 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 1.203 | 1.339 – 2.313 | 1.079 – 3.023 | 62.6 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 1.652 | 1.636 – 1.73 | 1.374 – 1.935 | 55.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 2.75 | 2.716 – 2.916 | 2.284 – 3.322 | 122 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 0.878 | 0.969 – 1.587 | 0.788 – 2.078 | 43.2 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 1.75 | 1.941 – 2.416 | 1.577 – 3.172 | 94.7 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 1.18 | 1.307 – 1.672 | 1.06 – 2.157 | 50.7 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 0.983 | 1.038 – 1.153 | 0.857 – 2.94 | 43.6 | 0 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.487 | 0.511 – 0.566 | 0.421 – 1.437 | 21.6 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Empowered | 0.358 | 0.374 – 0.415 | 0.308 – 0.999 | 15.9 | 0 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 1.27 | 1.26 – 1.346 | 1.057 – 1.516 | 57.3 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 2.236 | 2.202 – 2.324 | 1.829 – 2.589 | 55 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 2.36 | 2.318 – 2.462 | 1.943 – 2.756 | 93.9 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.502 | 0.526 – 0.583 | 0.433 – 1.507 | 21.2 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 2.388 | 2.34 – 2.501 | 1.978 – 2.791 | 107.7 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.732 | 0.725 – 0.767 | 0.604 – 0.855 | 23.3 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.718 | 0.712 – 0.755 | 0.595 – 0.84 | 27.8 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0.342 | 0.379 – 1.109 | 0.305 – 1.444 | 13.4 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.706 | 0.702 – 0.741 | 0.584 – 0.833 | 25.8 | 0 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 0.821 | 0.815 – 0.864 | 0.679 – 0.968 | 30.4 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 2.06 | 2.033 – 2.15 | 1.707 – 2.392 | 70.6 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 1.195 | 1.184 – 1.258 | 0.989 – 1.401 | 40.4 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 2.122 | 2.095 – 2.218 | 1.76 – 2.476 | 66.8 | 0 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 1.575 | 1.555 – 1.636 | 1.292 – 1.831 | 35 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 0.887 | 0.976 – 2.396 | 0.795 – 3.084 | 30.8 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 2.451 | 2.413 – 2.563 | 2.027 – 2.883 | 79.9 | 0 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 1.141 | 1.13 – 1.195 | 0.942 – 1.336 | 35.1 | 0 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 2.478 | 2.447 – 2.58 | 2.054 – 2.874 | 72.1 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 1.105 | 1.095 – 1.159 | 0.91 – 1.292 | 30.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 2.54 | 2.506 – 2.662 | 2.104 – 2.984 | 75.5 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 1.058 | 1.045 – 1.106 | 0.872 – 1.236 | 22.9 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0.423 | 0.468 – 2.151 | 0.376 – 2.82 | 5.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 0.836 | 0.829 – 0.877 | 0.69 – 0.977 | 22.9 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.683 | 0.67 – 0.708 | 0.555 – 0.793 | 4.9 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.538 | 0.53 – 0.561 | 0.439 – 0.627 | 11.2 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.492 | 0.489 – 0.516 | 0.407 – 0.577 | 16.6 | 0 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.308 | 0.321 – 0.355 | 0.265 – 0.836 | 9 | 0 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.668 | 0.659 – 0.696 | 0.547 – 0.78 | 15.7 | 0 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0.389 | 0.431 – 2.382 | 0.346 – 3.12 | 4.8 | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.347 | 0.362 – 0.4 | 0.299 – 0.909 | 10.4 | 0 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.591 | 0.657 – 0.862 | 0.529 – 1.135 | 18 | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 1.972 | 1.952 – 2.064 | 1.642 – 2.311 | 60.7 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.642 | 0.632 – 0.669 | 0.523 – 0.747 | 11.6 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.429 | 0.423 – 0.448 | 0.349 – 0.498 | 7.7 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 2.343 | 2.314 – 2.438 | 1.923 – 2.718 | 42.3 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.495 | 0.546 – 0.836 | 0.443 – 1.1 | 14.6 | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.364 | 0.377 – 0.416 | 0.314 – 0.762 | 6.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.535 | 0.528 – 0.558 | 0.437 – 0.622 | 11.6 | 0 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 1.933 | 1.908 – 2.012 | 1.587 – 2.242 | 43.6 | 0 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 0.732 | 0.807 – 2.369 | 0.655 – 3.084 | 15.8 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 1.994 | 1.967 – 2.073 | 1.636 – 2.313 | 38.6 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Focused | 0.799 | 0.907 – 1.566 | 0.733 – 2.09 | 6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.329 | 0.34 – 0.375 | 0.283 – 0.565 | 3.2 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.382 | 0.399 – 0.442 | 0.328 – 1 | 10.8 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.504 | 0.497 – 0.527 | 0.412 – 0.591 | 9.7 | 0 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.412 | 0.407 – 0.43 | 0.336 – 0.48 | 7.5 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.434 | 0.427 – 0.452 | 0.353 – 0.503 | 7.7 | 0 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 1.455 | 1.44 – 1.514 | 1.193 – 1.691 | 26.6 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.621 | 0.612 – 0.647 | 0.506 – 0.723 | 10.8 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 1.908 | 1.883 – 1.981 | 1.565 – 2.213 | 31.3 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 1.34 | 1.315 – 1.393 | 1.094 – 1.554 | 21.3 | 0 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.375 | 0.369 – 0.39 | 0.305 – 0.435 | 5.8 | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 1.351 | 1.33 – 1.409 | 1.104 – 1.567 | 18.8 | 0 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 1.657 | 1.621 – 1.717 | 1.351 – 1.917 | 28.6 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.314 | 0.309 – 0.327 | 0.255 – 0.365 | 4.4 | 0.04 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.562 | 0.553 – 0.586 | 0.457 – 0.652 | 7.8 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.406 | 0.4 – 0.423 | 0.33 – 0.471 | 6.8 | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.311 | 0.304 – 0.322 | 0.252 – 0.36 | 1.3 | 0.04 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.607 | 0.598 – 0.632 | 0.494 – 0.704 | 9.8 | 0.01 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 1.573 | 1.541 – 1.632 | 1.283 – 1.822 | 25.3 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.462 | 0.453 – 0.48 | 0.375 – 0.536 | 3.4 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 1.993 | 1.965 – 2.069 | 1.625 – 2.308 | 30.8 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.345 | 0.34 – 0.36 | 0.281 – 0.401 | 6.3 | 6.6 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0.002 | 0.003 – 2.023 | 0.002 – 2.647 | 0 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0.408 | 0.451 – 1.405 | 0.363 – 1.849 | 6.7 | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.336 | 0.33 – 0.349 | 0.273 – 0.39 | 2.2 | 0 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.483 | 0.477 – 0.504 | 0.394 – 0.561 | 8.4 | 0 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 1.299 | 1.283 – 1.354 | 1.064 – 1.513 | 23.8 | 0 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.351 | 0.346 – 0.366 | 0.287 – 0.409 | 6.8 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.336 | 0.332 – 0.351 | 0.273 – 0.391 | 5.8 | 6.26 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 1.878 | 1.854 – 1.95 | 1.54 – 2.182 | 33.4 | 0.04 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 1.219 | 1.202 – 1.268 | 0.995 – 1.415 | 22.8 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0.227 | 0.251 – 0.671 | 0.202 – 0.888 | 4.9 | 0.76 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0.291 | 0.321 – 0.886 | 0.259 – 1.168 | 6.2 | 0.01 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.498 | 0.491 – 0.52 | 0.408 – 0.581 | 8.5 | 1.71 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 1.675 | 1.647 – 1.744 | 1.369 – 1.944 | 17.8 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 0.586 | 0.647 – 2.084 | 0.523 – 2.729 | 11.9 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0.094 | 0.104 – 0.604 | 0.083 – 0.798 | 1.9 | 1.05 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0.178 | 0.197 – 0.849 | 0.158 – 1.121 | 3.2 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 1.224 | 1.203 – 1.274 | 0.999 – 1.419 | 13.4 | 0 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.5 | 0.493 – 0.521 | 0.407 – 0.58 | 6.4 | 0.03 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.292 | 0.288 – 0.305 | 0.237 – 0.339 | 3.7 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.497 | 0.488 – 0.517 | 0.404 – 0.577 | 5.2 | 0.03 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.37 | 0.362 – 0.383 | 0.3 – 0.428 | 0.5 | 0 | Kraken's Domain (dungeon) |

### Mốc 99

480 dòng (quái × style; stance = stance cho Hitpoints XP/s P50 cao nhất). Hitpoints nhận XP từ mọi stance; đồ, máu mất, food, ammo/rune xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Style · stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Melee · Stab | 0.366 | 0.351 – 0.426 | 0.271 – 2.312 | 494.8 | 0 | Golbin Forest |
| Golbin Scout | 1 | Melee · Stab | 0.366 | 0.352 – 0.427 | 0.272 – 2.536 | 495.9 | 0 | Golbin Forest |
| Mind Golbin | 2 | Melee · Stab | 0.36 | 0.346 – 0.419 | 0.268 – 2.088 | 487.9 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Melee · Stab | 0.694 | 0.666 – 0.802 | 0.521 – 2.404 | 469.4 | 0 | Golbin Forest |
| Evil Plant | 5 | Melee · Stab | 0.7 | 0.673 – 0.811 | 0.525 – 2.632 | 473.8 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Melee · Stab | 0.85 | 0.814 – 0.977 | 0.641 – 2.426 | 459.9 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Melee · Stab | 0.975 | 0.932 – 1.112 | 0.739 – 2.224 | 439.7 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Melee · Stab | 0.85 | 0.819 – 0.98 | 0.641 – 2.358 | 460 | 0 | Slime Forest |
| Hobgolbin | 12 | Melee · Stab | 1.139 | 1.09 – 1.3 | 0.864 – 2.455 | 440.6 | 0 | Golbin Forest |
| Red Slime | 14 | Melee · Stab | 1.007 | 0.965 – 1.156 | 0.762 – 2.658 | 454.4 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Melee · Slash | 1.983 | 1.917 – 2.183 | 1.559 – 2.813 | 335.5 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Melee · Stab | 1.268 | 1.216 – 1.44 | 0.965 – 2.52 | 429 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Melee · Stab | 1.092 | 1.052 – 1.242 | 0.835 – 2.183 | 422.3 | 0 | Slime Forest |
| Jack O Lantern | 21 | Melee · Stab | 1.659 | 1.606 – 1.849 | 1.32 – 2.465 | 345.4 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Melee · Block | 1.514 | 1.458 – 1.714 | 1.167 – 2.861 | 409.8 | 0 | Slime Forest |
| Bee | 23 | Melee · Block | 1.928 | 1.875 – 2.164 | 1.493 – 3.025 | 372.8 | 0 | Stinging Nest |
| Undead Farmer | 23 | Melee · Block | 1.946 | 1.884 – 2.161 | 1.519 – 2.939 | 351.1 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Melee · Block | 1.466 | 1.416 – 1.654 | 1.139 – 2.657 | 396.8 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Melee · Block | 2.142 | 2.102 – 2.299 | 1.782 – 2.714 | 193.2 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Melee · Block | 2.298 | 2.233 – 2.537 | 1.852 – 3.239 | 327.4 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Melee · Crush | 1.916 | 1.875 – 2.108 | 1.546 – 2.732 | 288.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Melee · Crush | 1.683 | 1.636 – 1.878 | 1.356 – 2.546 | 325.3 | 0 | Slime Forest |
| Bug Swarm | 32 | Melee · Block | 1.696 | 1.648 – 1.912 | 1.315 – 2.897 | 382.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Melee · Stab | 2.459 | 2.407 – 2.685 | 1.983 – 3.307 | 289.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Melee · Block | 2.474 | 2.414 – 2.713 | 2.002 – 3.432 | 279 | 0 | Toxic Bog |
| Creeper Vines | 36 | Melee · Crush | 1.627 | 1.587 – 1.821 | 1.315 – 2.515 | 314.7 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Melee · Block | 2.374 | 2.322 – 2.579 | 1.935 – 3.26 | 257 | 0 | Murkwoods |
| Treant | 36 | Melee · Block | 1.897 | 2.101 – 2.397 | 1.694 – 3.142 | 205.4 | 0 | Misty Thicket |
| Angry Wasp | 38 | Melee · Block | 2.398 | 2.354 – 2.596 | 1.968 – 3.296 | 240.4 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Melee · Crush | 2.238 | 2.186 – 2.441 | 1.819 – 3.133 | 263.4 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Melee · Crush | 2.571 | 2.515 – 2.752 | 2.114 – 3.399 | 231.9 | 0 | Silted Oasis |
| Will O Wisp | 41 | Melee · Crush | 0.653 | 0.691 – 0.806 | 0.57 – 2.548 | 59 | 0 | Misty Thicket |
| Siltspinner | 42 | Melee · Block | 2.74 | 2.681 – 2.958 | 2.253 – 3.63 | 231.8 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Melee · Stab | 2.498 | 2.454 – 2.686 | 2.057 – 3.132 | 225.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Melee · Crush | 2.135 | 2.101 – 2.306 | 1.765 – 2.803 | 214.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Melee · Block | 2.552 | 2.496 – 2.776 | 2.072 – 3.468 | 265.7 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Melee · Block | 2.646 | 2.592 – 2.843 | 2.18 – 3.348 | 223.8 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Melee · Block | 2.674 | 2.619 – 2.892 | 2.193 – 3.54 | 241.3 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Melee · Slash | 1.981 | 1.951 – 2.116 | 1.653 – 2.506 | 162.5 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Melee · Block | 3.167 | 3.102 – 3.317 | 2.624 – 3.721 | 104.5 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Melee · Block | 3.13 | 3.072 – 3.317 | 2.616 – 3.799 | 159.9 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Melee · Stab | 2.424 | 2.37 – 2.613 | 1.994 – 3.122 | 234.4 | 0 | Green Mangroves |
| Sea Griffin | 45 | Melee · Stab | 2.828 | 2.78 – 3.034 | 2.338 – 3.539 | 212.6 | 0 | Sea Cliffside |
| Spitterfish | 45 | Melee · Block | 0.823 | 0.86 – 1.095 | 0.715 – 2.904 | 89.1 | 0 | Crescent Lake |
| Toxic Moth | 45 | Melee · Crush | 2.237 | 2.201 – 2.388 | 1.871 – 2.819 | 173 | 0 | Toxic Bog |
| Oak Treant | 46 | Melee · Crush | 1.734 | 1.936 – 2.332 | 1.57 – 3.087 | 130.4 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Melee · Block | 2.912 | 2.861 – 3.121 | 2.414 – 3.649 | 207.4 | 0 | Murkwoods |
| Silt Scuttler | 47 | Melee · Crush | 2.662 | 2.61 – 2.853 | 2.214 – 3.314 | 189.6 | 0 | Silted Oasis |
| Sailfish | 48 | Melee · Stab | 0.812 | 0.851 – 1.016 | 0.703 – 2.724 | 78.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Melee · Block | 2.938 | 2.88 – 3.144 | 2.444 – 3.644 | 189.3 | 0 | Toxic Bog |
| Spirit Stag | 50 | Melee · Block | 0.859 | 0.907 – 1.03 | 0.747 – 3.014 | 62.9 | 0 | Misty Thicket |
| Wolf | 50 | Melee · Stab | 2.585 | 2.531 – 2.767 | 2.15 – 3.209 | 194.3 | 0 | Towering Divide |
| Nightfang Fish | 51 | Melee · Block | 0.845 | 0.889 – 1.019 | 0.732 – 2.94 | 69.3 | 0 | Crescent Lake |
| Wyvern | 51 | Melee · Slash | 2.896 | 2.857 – 3.066 | 2.405 – 3.497 | 120.6 | 0 | Dragon's Pass |
| Harpy | 52 | Melee · Block | 3.025 | 2.968 – 3.226 | 2.518 – 3.739 | 181.9 | 0 | Towering Divide |
| Silt Mosquito | 52 | Melee · Slash | 2.361 | 2.328 – 2.563 | 1.943 – 3.276 | 228.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Melee · Block | 2.863 | 2.812 – 3.037 | 2.389 – 3.462 | 168.5 | 0 | Murkwoods |
| Sea Pelican | 53 | Melee · Crush | 1.699 | 1.681 – 1.807 | 1.413 – 2.106 | 115 | 0 | Sea Cliffside |
| Culfish | 54 | Melee · Crush | 0.683 | 0.723 – 0.822 | 0.596 – 2.466 | 52.8 | 0 | Crescent Lake |
| Gas Ball | 54 | Melee · Slash | 1.424 | 1.41 – 1.536 | 1.185 – 1.976 | 192.7 | 0 | Blackstone Basin |
| Willow Treant | 54 | Melee · Crush | 1.241 | 1.39 – 2.203 | 1.118 – 2.906 | 70 | 0 | Misty Thicket |
| Dire Wolf | 55 | Melee · Stab | 2.723 | 2.668 – 2.885 | 2.265 – 3.286 | 156.8 | 0 | Towering Divide |
| Green Dragon | 55 | Melee · Block | 3.155 | 3.097 – 3.312 | 2.603 – 3.748 | 115.4 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Melee · Slash | 1.98 | 1.957 – 2.089 | 1.642 – 2.4 | 105.1 | 0 | Murkwoods |
| SeaGullwing | 56 | Melee · Block | 2.886 | 2.837 – 3.064 | 2.408 – 3.526 | 162.8 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Melee · Crush | 0.719 | 0.763 – 0.872 | 0.628 – 2.897 | 49.9 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Melee · Block | 3.021 | 2.966 – 3.192 | 2.511 – 3.632 | 143.4 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Melee · Crush | 1.472 | 1.639 – 2.506 | 1.329 – 3.284 | 76.6 | 0 | Blackstone Basin |
| Silt Mass | 58 | Melee · Crush | 2.479 | 2.44 – 2.583 | 2.047 – 2.904 | 83.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Melee · Slash | 2.756 | 2.714 – 2.912 | 2.287 – 3.317 | 122.3 | 0 | Desert Plains |
| Stone Elemental | 60 | Melee · Block | 1.901 | 2.096 – 2.767 | 1.706 – 3.656 | 93.6 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Melee · Slash | 1.666 | 1.867 – 2.315 | 1.507 – 3.081 | 90.2 | 0 | Mausoleum |
| Spiky Slug | 61 | Melee · Crush | 1.604 | 1.764 – 2.175 | 1.444 – 2.807 | 68.9 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Melee · Crush | 0.99 | 1.046 – 1.157 | 0.86 – 3.104 | 43.9 | 0 | Mausoleum |
| Phantasm Orb | 62 | Melee · Slash | 0.677 | 0.713 – 0.788 | 0.588 – 2.042 | 30.1 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Melee · Block | 1.08 | 1.138 – 1.271 | 0.944 – 3.443 | 47.9 | 0 | Mausoleum |
| Sea Pegasus | 62 | Melee · Slash | 1.826 | 1.802 – 1.917 | 1.509 – 2.179 | 82.4 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Melee · Block | 2.742 | 2.703 – 2.855 | 2.273 – 3.189 | 67.5 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Melee · Block | 2.808 | 2.757 – 2.946 | 2.321 – 3.355 | 111.8 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Melee · Crush | 0.817 | 0.859 – 0.948 | 0.708 – 2.485 | 34.5 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Melee · Stab | 2.652 | 2.617 – 2.806 | 2.202 – 3.201 | 119.6 | 0 | Towering Divide |
| Blue Dragon | 65 | Melee · Slash | 3.014 | 2.959 – 3.151 | 2.485 – 3.539 | 96 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Melee · Block | 3.015 | 2.964 – 3.167 | 2.487 – 3.598 | 116.6 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Melee · Slash | 1.51 | 1.668 – 2.76 | 1.353 – 3.571 | 59.2 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Melee · Slash | 3.105 | 3.048 – 3.258 | 2.564 – 3.687 | 113.6 | 0 | Desert Plains |
| Young Black Dragon | 66 | Melee · Slash | 2.995 | 2.942 – 3.144 | 2.477 – 3.578 | 111.1 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Melee · Stab | 2.542 | 2.5 – 2.652 | 2.097 – 2.979 | 87.1 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Melee · Crush | 2.175 | 2.147 – 2.273 | 1.803 – 2.545 | 73.6 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Melee · Stab | 2.551 | 2.511 – 2.658 | 2.11 – 2.974 | 80.3 | 0 | Desert Plains |
| Sea Drake | 70 | Melee · Stab | 2.175 | 2.148 – 2.267 | 1.786 – 2.525 | 48.3 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Melee · Slash | 1.045 | 1.158 – 2.515 | 0.937 – 3.237 | 36.3 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Melee · Crush | 2.703 | 2.662 – 2.832 | 2.229 – 3.206 | 88.2 | 0 | Glowing Depths |
| Glowsquid | 72 | Melee · Crush | 2.1 | 2.077 – 2.2 | 1.744 – 2.465 | 64.6 | 0 | Glowing Depths |
| Glowing Eel | 73 | Melee · Slash | 2.775 | 2.732 – 2.892 | 2.295 – 3.239 | 80.8 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Melee · Crush | 2.083 | 2.062 – 2.179 | 1.734 – 2.429 | 57.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Melee · Crush | 2.576 | 2.54 – 2.689 | 2.133 – 3.012 | 76.6 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Melee · Crush | 2.052 | 2.027 – 2.145 | 1.684 – 2.383 | 44.4 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Melee · Slash | 0.569 | 0.629 – 2.311 | 0.507 – 3.016 | 7.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Melee · Slash | 1.168 | 1.155 – 1.221 | 0.962 – 1.359 | 31.9 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Melee · Crush | 1.519 | 1.489 – 1.574 | 1.238 – 1.76 | 11 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Melee · Slash | 2.781 | 2.751 – 2.909 | 2.316 – 3.239 | 57.9 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Melee · Slash | 2.911 | 2.856 – 3.049 | 2.403 – 3.449 | 98.5 | 0 | Windy Plains |
| Sand Sentinel | 77 | Melee · Slash | 0.436 | 0.454 – 0.502 | 0.375 – 1.166 | 12.7 | 0 | Sea of Sand |
| Wind Elemental | 78 | Melee · Crush | 1.204 | 1.192 – 1.263 | 0.993 – 1.404 | 28.3 | 0 | Windy Plains |
| Baby Wurm | 79 | Melee · Slash | 0.376 | 0.416 – 2.348 | 0.334 – 3.079 | 4.6 | 0 | Sea of Sand |
| Dark Wizard | 79 | Melee · Slash | 0.503 | 0.524 – 0.581 | 0.433 – 1.352 | 15.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Melee · Slash | 2.333 | 2.541 – 2.835 | 2.099 – 3.597 | 71 | 0 | Dreary Barrens |
| Vampire | 79 | Melee · Block | 2.741 | 2.698 – 2.855 | 2.262 – 3.21 | 84.3 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Melee · Slash | 0.969 | 0.956 – 1.011 | 0.793 – 1.13 | 17.5 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Melee · Slash | 2.875 | 2.837 – 2.994 | 2.36 – 3.333 | 51.9 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Melee · Block | 3.251 | 3.2 – 3.382 | 2.666 – 3.679 | 58.7 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Melee · Slash | 2.181 | 2.383 – 2.761 | 1.955 – 3.557 | 64.2 | 0 | Dreary Barrens |
| Moongazer | 81 | Melee · Slash | 0.51 | 0.53 – 0.585 | 0.44 – 1.056 | 9.2 | 0 | Moonscarred Crater |
| Zephyr | 81 | Melee · Slash | 2.151 | 2.131 – 2.259 | 1.782 – 2.512 | 46.6 | 0 | Windy Plains |
| Elder Vampire | 82 | Melee · Block | 2.72 | 2.68 – 2.836 | 2.258 – 3.17 | 61.4 | 0 | Dreary Barrens |
| Scar Golem | 82 | Melee · Slash | 0.707 | 0.78 – 2.376 | 0.633 – 3.073 | 15.3 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Melee · Slash | 2.355 | 2.326 – 2.453 | 1.933 – 2.733 | 45.5 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Melee · Stab | 0.882 | 1.01 – 1.674 | 0.81 – 2.247 | 6.6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Melee · Slash | 0.464 | 0.48 – 0.528 | 0.399 – 0.791 | 4.6 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Melee · Crush | 0.754 | 0.786 – 0.869 | 0.651 – 1.933 | 21.3 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Melee · Slash | 0.63 | 0.622 – 0.658 | 0.516 – 0.736 | 12.2 | 0 | Windy Plains |
| Black Dragon | 85 | Melee · Slash | 2.494 | 2.461 – 2.597 | 2.047 – 2.893 | 45.6 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Melee · Slash | 2.368 | 2.339 – 2.464 | 1.943 – 2.747 | 41.9 | 0 | Windy Plains |
| Blood Imp | 86 | Melee · Block | 2.348 | 2.318 – 2.446 | 1.928 – 2.725 | 42.9 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Melee · Crush | 1.369 | 1.349 – 1.422 | 1.117 – 1.588 | 23.9 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Melee · Slash | 2.197 | 2.169 – 2.284 | 1.802 – 2.552 | 36 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Melee · Stab | 1.985 | 1.959 – 2.061 | 1.624 – 2.302 | 31.6 | 0 | Bloodlands |
| Emerald Dragon | 88 | Melee · Slash | 2.346 | 2.316 – 2.439 | 1.925 – 2.725 | 36.3 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Melee · Stab | 1.926 | 1.898 – 2 | 1.571 – 2.229 | 26.7 | 0 | Bloodlands |
| Drowned Crewman | 89 | Melee · Stab | 2.183 | 2.151 – 2.269 | 1.79 – 2.529 | 37.6 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Melee · Slash | 2.586 | 2.549 – 2.688 | 2.118 – 2.996 | 35.9 | 0 | Bloodlands |
| Blood Summoner | 90 | Melee · Crush | 1.245 | 1.223 – 1.296 | 1.017 – 1.444 | 17.3 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Melee · Slash | 2.726 | 2.691 – 2.839 | 2.231 – 3.156 | 45.5 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Melee · Slash | 2.168 | 2.125 – 2.247 | 1.766 – 2.512 | 8.9 | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Melee · Slash | 0.916 | 0.903 – 0.954 | 0.748 – 1.063 | 14.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Melee · Stab | 2.114 | 2.081 – 2.194 | 1.725 – 2.448 | 34 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Melee · Crush | 1.904 | 1.869 – 1.981 | 1.554 – 2.208 | 13.9 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Melee · Crush | 2.222 | 2.194 – 2.307 | 1.823 – 2.578 | 34.4 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Melee · Slash | 2.548 | 2.515 – 2.652 | 2.089 – 2.953 | 46.6 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Melee · Slash | 0.002 | 0.002 – 2.053 | 0.002 – 2.686 | 0 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Melee · Slash | 0.647 | 0.714 – 1.721 | 0.577 – 2.26 | 10.6 | 0 | Storm Valley |
| Storm Dragon | 92 | Melee · Slash | 2.296 | 2.242 – 2.375 | 1.875 – 2.664 | 14.8 | 0 | Storm Valley |
| Storm Elemental | 92 | Melee · Slash | 0.728 | 0.719 – 0.759 | 0.595 – 0.85 | 12.6 | 0 | Storm Valley |
| Storm Fang | 92 | Melee · Block | 2.231 | 2.2 – 2.317 | 1.83 – 2.585 | 40.8 | 0 | Storm Valley |
| Storm Lynx | 92 | Melee · Slash | 2.29 | 2.263 – 2.389 | 1.879 – 2.659 | 44.3 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Melee · Slash | 2.522 | 2.49 – 2.626 | 2.07 – 2.926 | 43.8 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Melee · Slash | 2.03 | 2.006 – 2.116 | 1.671 – 2.359 | 36.2 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Melee · Stab | 1.872 | 1.847 – 1.944 | 1.534 – 2.169 | 34.9 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Melee · Slash | 1.393 | 1.533 – 2.496 | 1.248 – 3.229 | 30.2 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Melee · Slash | 0.493 | 0.544 – 1.342 | 0.44 – 1.762 | 10.4 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Melee · Slash | 0.707 | 0.696 – 0.737 | 0.577 – 0.82 | 12 | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Melee · Slash | 2.01 | 1.974 – 2.09 | 1.641 – 2.332 | 21.3 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Melee · Slash | 0.744 | 0.82 – 2.248 | 0.666 – 2.937 | 15.1 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Melee · Slash | 0.999 | 1.1 – 2.571 | 0.895 – 3.354 | 19.9 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Melee · Slash | 0.319 | 0.352 – 1.272 | 0.284 – 1.675 | 5.8 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Melee · Stab | 1.796 | 1.762 – 1.867 | 1.467 – 2.084 | 19.7 | 0 | Drowned Abyss |
| Drowned One | 95 | Melee · Crush | 1.111 | 1.093 – 1.158 | 0.907 – 1.289 | 14.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Melee · Slash | 2.452 | 2.42 – 2.546 | 2.008 – 2.844 | 30.9 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Melee · Crush | 1.113 | 1.091 – 1.156 | 0.907 – 1.289 | 11.6 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Melee · Slash | 0.568 | 0.555 – 0.588 | 0.461 – 0.658 | 0.8 | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Ranged · Accurate | 0.365 | 0.35 – 0.425 | 0.271 – 1.917 | 493.6 | 0 | Golbin Forest |
| Golbin Scout | 1 | Ranged · Accurate | 0.373 | 0.358 – 0.436 | 0.275 – 2.081 | 504.4 | 0 | Golbin Forest |
| Mind Golbin | 2 | Ranged · Accurate | 0.37 | 0.356 – 0.432 | 0.274 – 2.299 | 501.2 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Ranged · Accurate | 0.691 | 0.663 – 0.798 | 0.519 – 1.994 | 467.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Ranged · Accurate | 0.7 | 0.673 – 0.81 | 0.524 – 2.193 | 473.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Ranged · Accurate | 0.834 | 0.796 – 0.953 | 0.631 – 2.046 | 451.2 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Ranged · Accurate | 1.018 | 0.974 – 1.169 | 0.768 – 2.449 | 459.1 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Ranged · Accurate | 0.831 | 0.798 – 0.953 | 0.629 – 1.974 | 449.8 | 0 | Slime Forest |
| Hobgolbin | 12 | Ranged · Accurate | 1.118 | 1.071 – 1.272 | 0.849 – 2.081 | 432.3 | 0 | Golbin Forest |
| Red Slime | 14 | Ranged · Accurate | 0.988 | 0.946 – 1.13 | 0.749 – 2.207 | 445.5 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Ranged · Long-Range | 1.851 | 1.804 – 2.031 | 1.496 – 2.66 | 313.1 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Ranged · Accurate | 1.188 | 1.146 – 1.345 | 0.92 – 2.118 | 401.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Ranged · Accurate | 1.125 | 1.077 – 1.281 | 0.857 – 2.472 | 435 | 0 | Slime Forest |
| Jack O Lantern | 21 | Ranged · Accurate | 1.785 | 1.735 – 2.001 | 1.381 – 2.716 | 371.6 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Ranged · Long-Range | 1.426 | 1.387 – 1.612 | 1.106 – 2.679 | 386 | 0 | Slime Forest |
| Bee | 23 | Ranged · Accurate | 1.712 | 1.661 – 1.898 | 1.378 – 2.504 | 331 | 0 | Stinging Nest |
| Undead Farmer | 23 | Ranged · Accurate | 1.791 | 1.743 – 1.963 | 1.437 – 2.457 | 323.3 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Ranged · Accurate | 1.381 | 1.345 – 1.561 | 1.076 – 2.171 | 373.9 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Ranged · Long-Range | 2.549 | 2.495 – 2.76 | 2.096 – 3.437 | 230 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Ranged · Powerful | 2.078 | 2.037 – 2.301 | 1.678 – 2.946 | 296.1 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Ranged · Powerful | 2.174 | 2.113 – 2.413 | 1.752 – 3.303 | 326.9 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Ranged · Powerful | 1.828 | 1.772 – 2.048 | 1.441 – 3.124 | 353.5 | 0 | Slime Forest |
| Bug Swarm | 32 | Ranged · Powerful | 1.519 | 1.47 – 1.707 | 1.212 – 2.714 | 342.6 | 0 | Green Mangroves |
| Giant Hornet | 33 | Ranged · Long-Range | 2.187 | 2.142 – 2.386 | 1.782 – 3.093 | 257.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Ranged · Long-Range | 2.153 | 2.114 – 2.341 | 1.763 – 2.952 | 242.8 | 0 | Toxic Bog |
| Creeper Vines | 36 | Ranged · Accurate | 1.801 | 1.744 – 2.01 | 1.429 – 2.674 | 348.1 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Ranged · Accurate | 2.071 | 2.031 – 2.226 | 1.706 – 2.588 | 224.2 | 0 | Murkwoods |
| Treant | 36 | Ranged · Long-Range | 1.709 | 1.909 – 2.178 | 1.536 – 2.864 | 185 | 0 | Misty Thicket |
| Angry Wasp | 38 | Ranged · Accurate | 2.021 | 1.981 – 2.167 | 1.677 – 2.534 | 202.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Ranged · Powerful | 2.039 | 2.003 – 2.216 | 1.674 – 2.871 | 239.9 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Ranged · Long-Range | 2.451 | 2.393 – 2.629 | 2.018 – 3.164 | 221.1 | 0 | Silted Oasis |
| Will O Wisp | 41 | Ranged · Accurate | 0.748 | 0.789 – 0.924 | 0.65 – 2.765 | 67.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Ranged · Powerful | 2.459 | 2.419 – 2.65 | 2.037 – 3.2 | 208 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Ranged · Powerful | 2.175 | 2.142 – 2.34 | 1.809 – 2.834 | 196.2 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Ranged · Powerful | 2.507 | 2.457 – 2.727 | 2.047 – 3.539 | 251.4 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Ranged · Powerful | 2.215 | 2.182 – 2.405 | 1.821 – 3.1 | 230.6 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Ranged · Long-Range | 2.136 | 2.098 – 2.29 | 1.778 – 2.712 | 180.7 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Ranged · Powerful | 2.327 | 2.291 – 2.511 | 1.928 – 3.122 | 209.9 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Ranged · Long-Range | 2.529 | 2.49 – 2.729 | 2.096 – 3.429 | 207.4 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Ranged · Powerful | 2.647 | 2.604 – 2.761 | 2.183 – 3.087 | 87.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Ranged · Long-Range | 2.637 | 2.601 – 2.801 | 2.191 – 3.211 | 134.7 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Ranged · Powerful | 2.137 | 2.104 – 2.304 | 1.772 – 2.851 | 206.6 | 0 | Green Mangroves |
| Sea Griffin | 45 | Ranged · Long-Range | 2.501 | 2.455 – 2.683 | 2.08 – 3.166 | 188.1 | 0 | Sea Cliffside |
| Spitterfish | 45 | Ranged · Accurate | 0.718 | 0.753 – 0.892 | 0.622 – 2.246 | 77.8 | 0 | Crescent Lake |
| Toxic Moth | 45 | Ranged · Powerful | 2.734 | 2.691 – 2.949 | 2.263 – 3.612 | 211.4 | 0 | Toxic Bog |
| Oak Treant | 46 | Ranged · Powerful | 1.532 | 1.727 – 2.218 | 1.389 – 2.915 | 115.2 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Ranged · Long-Range | 2.346 | 2.31 – 2.507 | 1.956 – 2.961 | 167.1 | 0 | Murkwoods |
| Silt Scuttler | 47 | Ranged · Powerful | 2.383 | 2.347 – 2.536 | 1.99 – 2.993 | 169.8 | 0 | Silted Oasis |
| Sailfish | 48 | Ranged · Powerful | 0.669 | 0.708 – 0.838 | 0.582 – 2.431 | 64.7 | 0 | Crescent Lake |
| Plaguewing | 50 | Ranged · Powerful | 2.415 | 2.375 – 2.579 | 2.017 – 3.033 | 155.7 | 0 | Toxic Bog |
| Spirit Stag | 50 | Ranged · Accurate | 0.77 | 0.812 – 0.914 | 0.672 – 2.328 | 56.3 | 0 | Misty Thicket |
| Wolf | 50 | Ranged · Powerful | 2.286 | 2.25 – 2.436 | 1.911 – 2.859 | 171.9 | 0 | Towering Divide |
| Nightfang Fish | 51 | Ranged · Accurate | 0.741 | 0.783 – 0.893 | 0.645 – 2.225 | 60.8 | 0 | Crescent Lake |
| Wyvern | 51 | Ranged · Long-Range | 2.329 | 2.297 – 2.455 | 1.928 – 2.785 | 97 | 0 | Dragon's Pass |
| Harpy | 52 | Ranged · Long-Range | 2.379 | 2.343 – 2.527 | 1.979 – 2.907 | 143.1 | 0 | Towering Divide |
| Silt Mosquito | 52 | Ranged · Powerful | 1.799 | 1.773 – 1.937 | 1.503 – 2.447 | 173.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Ranged · Accurate | 2.111 | 2.083 – 2.241 | 1.754 – 2.55 | 124.2 | 0 | Murkwoods |
| Sea Pelican | 53 | Ranged · Powerful | 1.072 | 1.061 – 1.139 | 0.89 – 1.32 | 72.5 | 0 | Sea Cliffside |
| Culfish | 54 | Ranged · Accurate | 0.785 | 0.83 – 0.953 | 0.684 – 2.705 | 60.7 | 0 | Crescent Lake |
| Gas Ball | 54 | Ranged · Long-Range | 1.966 | 1.924 – 2.151 | 1.596 – 2.842 | 266 | 0 | Blackstone Basin |
| Willow Treant | 54 | Ranged · Powerful | 1.89 | 2.135 – 2.705 | 1.708 – 3.579 | 106.6 | 0 | Misty Thicket |
| Dire Wolf | 55 | Ranged · Powerful | 2.299 | 2.27 – 2.442 | 1.91 – 2.831 | 132.4 | 0 | Towering Divide |
| Green Dragon | 55 | Ranged · Long-Range | 2.533 | 2.489 – 2.647 | 2.085 – 2.981 | 92.7 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Ranged · Long-Range | 2.724 | 2.682 – 2.904 | 2.267 – 3.422 | 144.6 | 0 | Murkwoods |
| SeaGullwing | 56 | Ranged · Accurate | 1.832 | 1.804 – 1.934 | 1.519 – 2.199 | 103.3 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Ranged · Powerful | 0.635 | 0.674 – 0.772 | 0.554 – 2.506 | 44 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Ranged · Long-Range | 2.454 | 2.42 – 2.596 | 2.038 – 2.962 | 116.5 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Ranged · Powerful | 1.248 | 1.4 – 2.192 | 1.125 – 2.898 | 64.9 | 0 | Blackstone Basin |
| Silt Mass | 58 | Ranged · Powerful | 3.251 | 3.193 – 3.415 | 2.689 – 3.881 | 110 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Ranged · Accurate | 2.147 | 2.11 – 2.246 | 1.769 – 2.545 | 95.3 | 0 | Desert Plains |
| Stone Elemental | 60 | Ranged · Long-Range | 1.636 | 1.829 – 2.394 | 1.479 – 3.163 | 80.5 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Ranged · Powerful | 1.512 | 1.692 – 2.184 | 1.365 – 2.872 | 81.8 | 0 | Mausoleum |
| Spiky Slug | 61 | Ranged · Powerful | 2.287 | 2.506 – 2.807 | 2.065 – 3.581 | 98.3 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Ranged · Powerful | 0.859 | 0.907 – 1.006 | 0.746 – 2.64 | 38.1 | 0 | Mausoleum |
| Phantasm Orb | 62 | Ranged · Accurate | 0.989 | 1.036 – 1.146 | 0.855 – 2.83 | 43.9 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Ranged · Powerful | 0.841 | 0.888 – 0.989 | 0.732 – 2.776 | 37.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Ranged · Long-Range | 2.72 | 2.693 – 2.885 | 2.268 – 3.318 | 122.7 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Ranged · Accurate | 1.708 | 1.684 – 1.776 | 1.4 – 1.979 | 42 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Ranged · Accurate | 1.81 | 1.787 – 1.894 | 1.5 – 2.121 | 72 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Ranged · Accurate | 0.954 | 0.998 – 1.104 | 0.826 – 2.788 | 40.4 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Ranged · Powerful | 2.233 | 2.201 – 2.353 | 1.85 – 2.671 | 100.7 | 0 | Towering Divide |
| Blue Dragon | 65 | Ranged · Long-Range | 2.146 | 2.12 – 2.253 | 1.779 – 2.529 | 68.3 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Ranged · Powerful | 2.219 | 2.186 – 2.322 | 1.831 – 2.627 | 85.8 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Ranged · Long-Range | 1.212 | 1.343 – 2.28 | 1.09 – 2.954 | 47.5 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Ranged · Powerful | 2.224 | 2.193 – 2.329 | 1.838 – 2.633 | 81.3 | 0 | Desert Plains |
| Young Black Dragon | 66 | Ranged · Long-Range | 2.287 | 2.253 – 2.39 | 1.887 – 2.702 | 84.8 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Ranged · Powerful | 1.91 | 1.887 – 2.002 | 1.585 – 2.243 | 65.4 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Ranged · Powerful | 3.011 | 2.963 – 3.157 | 2.491 – 3.582 | 101.9 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Ranged · Powerful | 1.883 | 1.864 – 1.975 | 1.569 – 2.215 | 59.3 | 0 | Desert Plains |
| Sea Drake | 70 | Ranged · Powerful | 1.338 | 1.325 – 1.404 | 1.103 – 1.56 | 29.7 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Ranged · Long-Range | 0.79 | 0.87 – 2.027 | 0.707 – 2.617 | 27.4 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Ranged · Powerful | 2.252 | 2.224 – 2.359 | 1.867 – 2.647 | 73.5 | 0 | Glowing Depths |
| Glowsquid | 72 | Ranged · Powerful | 3.032 | 2.979 – 3.168 | 2.496 – 3.559 | 93.3 | 0 | Glowing Depths |
| Glowing Eel | 73 | Ranged · Accurate | 2.08 | 2.055 – 2.171 | 1.731 – 2.424 | 60.5 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Ranged · Powerful | 3.013 | 2.965 – 3.146 | 2.488 – 3.542 | 83.2 | 0 | Glowing Depths |
| Sand Drake | 73 | Ranged · Powerful | 1.997 | 1.977 – 2.09 | 1.664 – 2.326 | 59.4 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Ranged · Powerful | 2.983 | 2.949 – 3.12 | 2.477 – 3.484 | 64.6 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Ranged · Long-Range | 0.389 | 0.429 – 1.764 | 0.345 – 2.322 | 5.3 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Ranged · Long-Range | 2.301 | 2.277 – 2.417 | 1.913 – 2.709 | 62.9 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Ranged · Powerful | 2.653 | 2.606 – 2.76 | 2.167 – 3.078 | 19.1 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Ranged · Long-Range | 1.724 | 1.708 – 1.806 | 1.421 – 2.008 | 35.9 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Ranged · Long-Range | 2.388 | 2.35 – 2.495 | 1.974 – 2.809 | 80.8 | 0 | Windy Plains |
| Sand Sentinel | 77 | Ranged · Accurate | 0.86 | 0.894 – 0.993 | 0.744 – 2.197 | 25 | 0 | Sea of Sand |
| Wind Elemental | 78 | Ranged · Powerful | 3.044 | 3.006 – 3.18 | 2.524 – 3.545 | 71.7 | 0 | Windy Plains |
| Baby Wurm | 79 | Ranged · Long-Range | 0.24 | 0.266 – 1.75 | 0.213 – 2.304 | 3 | 0 | Sea of Sand |
| Dark Wizard | 79 | Ranged · Accurate | 0.923 | 0.958 – 1.064 | 0.8 – 2.39 | 27.8 | 0 | Dreary Barrens |
| Nightwing | 79 | Ranged · Powerful | 1.883 | 2.045 – 2.305 | 1.696 – 2.898 | 57.3 | 0 | Dreary Barrens |
| Vampire | 79 | Ranged · Accurate | 1.59 | 1.57 – 1.657 | 1.305 – 1.847 | 48.9 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Ranged · Long-Range | 2.039 | 2.02 – 2.135 | 1.681 – 2.383 | 36.8 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Ranged · Powerful | 1.638 | 1.617 – 1.707 | 1.346 – 1.909 | 29.6 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Ranged · Powerful | 1.729 | 1.706 – 1.795 | 1.418 – 2.006 | 31.2 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Ranged · Long-Range | 1.512 | 1.661 – 1.986 | 1.359 – 2.571 | 44.5 | 0 | Dreary Barrens |
| Moongazer | 81 | Ranged · Accurate | 1.041 | 1.079 – 1.191 | 0.898 – 2.077 | 18.8 | 0 | Moonscarred Crater |
| Zephyr | 81 | Ranged · Long-Range | 2.848 | 2.811 – 2.971 | 2.369 – 3.32 | 61.7 | 0 | Windy Plains |
| Elder Vampire | 82 | Ranged · Accurate | 1.506 | 1.487 – 1.567 | 1.237 – 1.751 | 34 | 0 | Dreary Barrens |
| Scar Golem | 82 | Ranged · Long-Range | 0.476 | 0.525 – 1.752 | 0.425 – 2.289 | 10.3 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Ranged · Accurate | 1.567 | 1.55 – 1.635 | 1.292 – 1.826 | 30.3 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Ranged · Powerful | 0.745 | 0.861 – 1.262 | 0.689 – 1.713 | 5.6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Ranged · Accurate | 0.964 | 0.995 – 1.097 | 0.828 – 1.607 | 9.5 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Ranged · Powerful | 1.018 | 1.068 – 1.18 | 0.882 – 2.994 | 28.7 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Ranged · Long-Range | 2.541 | 2.509 – 2.649 | 2.086 – 2.948 | 49.1 | 0 | Windy Plains |
| Black Dragon | 85 | Ranged · Long-Range | 1.345 | 1.332 – 1.411 | 1.111 – 1.57 | 24.6 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Ranged · Powerful | 2.776 | 2.742 – 2.898 | 2.286 – 3.227 | 49.1 | 0 | Windy Plains |
| Blood Imp | 86 | Ranged · Accurate | 1.042 | 1.027 – 1.087 | 0.852 – 1.209 | 19.1 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Ranged · Powerful | 2.511 | 2.479 – 2.614 | 2.061 – 2.913 | 43.9 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Ranged · Accurate | 1.431 | 1.41 – 1.488 | 1.168 – 1.66 | 23.5 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Ranged · Powerful | 1.216 | 1.199 – 1.268 | 0.994 – 1.415 | 19.4 | 0 | Bloodlands |
| Emerald Dragon | 88 | Ranged · Long-Range | 1.247 | 1.23 – 1.3 | 1.019 – 1.448 | 19.3 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Ranged · Powerful | 1.174 | 1.155 – 1.224 | 0.959 – 1.363 | 16.3 | 0 | Bloodlands |
| Drowned Crewman | 89 | Ranged · Powerful | 1.443 | 1.422 – 1.499 | 1.178 – 1.674 | 24.9 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Ranged · Powerful | 1.306 | 1.286 – 1.362 | 1.067 – 1.515 | 18.1 | 0 | Bloodlands |
| Blood Summoner | 90 | Ranged · Powerful | 2.365 | 2.334 – 2.453 | 1.939 – 2.743 | 32.8 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Ranged · Long-Range | 1.116 | 1.101 – 1.166 | 0.914 – 1.3 | 18.6 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Ranged · Long-Range | 1.059 | 1.039 – 1.101 | 0.861 – 1.229 | 4.3 | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Ranged · Long-Range | 1.937 | 1.912 – 2.014 | 1.588 – 2.255 | 31.2 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Ranged · Powerful | 1.341 | 1.327 – 1.403 | 1.105 – 1.567 | 21.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Ranged · Powerful | 2.133 | 2.095 – 2.219 | 1.742 – 2.475 | 15.6 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Ranged · Powerful | 1.573 | 1.551 – 1.635 | 1.284 – 1.825 | 24.3 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Ranged · Powerful | 1.217 | 1.204 – 1.274 | 1.004 – 1.421 | 22.2 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Ranged · Powerful | 0 | 0 – 1.11 | 0 – 1.455 | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Ranged · Long-Range | 0.301 | 0.332 – 0.857 | 0.267 – 1.134 | 4.9 | 0 | Storm Valley |
| Storm Dragon | 92 | Ranged · Long-Range | 1.136 | 1.115 – 1.181 | 0.925 – 1.317 | 7.3 | 0 | Storm Valley |
| Storm Elemental | 92 | Ranged · Long-Range | 1.595 | 1.577 – 1.665 | 1.313 – 1.861 | 27.7 | 0 | Storm Valley |
| Storm Fang | 92 | Ranged · Accurate | 0.925 | 0.912 – 0.964 | 0.756 – 1.074 | 16.9 | 0 | Storm Valley |
| Storm Lynx | 92 | Ranged · Long-Range | 1.175 | 1.16 – 1.227 | 0.966 – 1.372 | 22.7 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Ranged · Long-Range | 0.875 | 0.864 – 0.912 | 0.716 – 1.021 | 15.2 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Ranged · Accurate | 1.278 | 1.256 – 1.33 | 1.044 – 1.483 | 22.8 | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Ranged · Powerful | 1.095 | 1.083 – 1.145 | 0.902 – 1.28 | 20.4 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Ranged · Long-Range | 1.003 | 1.113 – 1.834 | 0.899 – 2.415 | 21.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Ranged · Long-Range | 1.16 | 1.282 – 2.204 | 1.039 – 2.863 | 24.5 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Ranged · Long-Range | 1.522 | 1.508 – 1.596 | 1.257 – 1.777 | 25.9 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Ranged · Accurate | 1.224 | 1.201 – 1.273 | 0.999 – 1.419 | 13 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Ranged · Long-Range | 0.504 | 0.556 – 1.633 | 0.45 – 2.131 | 10.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Ranged · Powerful | 0.705 | 0.777 – 1.901 | 0.63 – 2.483 | 14 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Ranged · Long-Range | 0.902 | 0.995 – 2.141 | 0.808 – 2.801 | 16.5 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Ranged · Powerful | 1.061 | 1.043 – 1.103 | 0.865 – 1.229 | 11.6 | 0 | Drowned Abyss |
| Drowned One | 95 | Ranged · Powerful | 2.195 | 2.169 – 2.287 | 1.8 – 2.557 | 28.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Ranged · Long-Range | 0.845 | 0.831 – 0.879 | 0.688 – 0.98 | 10.6 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Ranged · Powerful | 2.218 | 2.185 – 2.307 | 1.811 – 2.574 | 23.1 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Ranged · Long-Range | 1.293 | 1.266 – 1.338 | 1.05 – 1.5 | 1.8 | 0 | Kraken's Domain (dungeon) |
| Golbin | 1 | Magic · Focused | 0.384 | 0.371 – 0.452 | 0.281 – 2.188 | 519.2 | 0 | Golbin Forest |
| Golbin Scout | 1 | Magic · Focused | 0.381 | 0.368 – 0.448 | 0.28 – 1.785 | 515.4 | 0 | Golbin Forest |
| Mind Golbin | 2 | Magic · Focused | 0.388 | 0.377 – 0.458 | 0.283 – 2.23 | 524.7 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Magic · Focused | 0.743 | 0.714 – 0.868 | 0.549 – 2.252 | 502.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Magic · Focused | 0.713 | 0.686 – 0.828 | 0.532 – 1.881 | 482.3 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Magic · Focused | 0.903 | 0.871 – 1.05 | 0.671 – 2.292 | 488.6 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Magic · Focused | 1.029 | 0.995 – 1.188 | 0.774 – 2.437 | 464.1 | 0 | Corrupted Farmlands |
| Green Slime | 12 | Magic · Focused | 0.885 | 0.852 – 1.03 | 0.662 – 2.61 | 479.2 | 0 | Slime Forest |
| Hobgolbin | 12 | Magic · Focused | 1.156 | 1.107 – 1.324 | 0.875 – 2.405 | 446.9 | 0 | Golbin Forest |
| Red Slime | 14 | Magic · Focused | 0.976 | 0.941 – 1.119 | 0.743 – 2.111 | 440.4 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Magic · Empowered | 2.021 | 1.954 – 2.233 | 1.585 – 2.884 | 341.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Magic · Focused | 1.324 | 1.27 – 1.518 | 1.003 – 2.407 | 448.1 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Magic · Focused | 1.134 | 1.094 – 1.3 | 0.864 – 2.346 | 438.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Magic · Empowered | 1.781 | 1.732 – 2.01 | 1.391 – 2.867 | 370.8 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Magic · Empowered | 1.362 | 1.323 – 1.545 | 1.065 – 2.419 | 368.6 | 0 | Slime Forest |
| Bee | 23 | Magic · Empowered | 1.529 | 1.498 – 1.701 | 1.234 – 2.402 | 295.6 | 0 | Stinging Nest |
| Undead Farmer | 23 | Magic · Focused | 2.014 | 1.956 – 2.237 | 1.564 – 2.813 | 363.4 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Magic · Focused | 1.569 | 1.513 – 1.785 | 1.198 – 2.75 | 424.8 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Magic · Empowered | 2.331 | 2.294 – 2.513 | 1.931 – 3.056 | 210.3 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Magic · Empowered | 1.642 | 1.616 – 1.784 | 1.35 – 2.317 | 233.9 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Magic · Empowered | 2.051 | 2.004 – 2.267 | 1.66 – 2.937 | 308.5 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Magic · Empowered | 1.717 | 1.665 – 1.923 | 1.382 – 2.804 | 331.9 | 0 | Slime Forest |
| Bug Swarm | 32 | Magic · Empowered | 1.249 | 1.22 – 1.381 | 1.01 – 1.862 | 281.7 | 0 | Green Mangroves |
| Giant Hornet | 33 | Magic · Empowered | 1.865 | 1.838 – 2.019 | 1.537 – 2.56 | 219.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Magic · Empowered | 1.598 | 1.575 – 1.717 | 1.331 – 2.142 | 180.3 | 0 | Toxic Bog |
| Creeper Vines | 36 | Magic · Empowered | 1.667 | 1.622 – 1.866 | 1.345 – 2.69 | 322.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Magic · Focused | 2.532 | 2.471 – 2.76 | 2.051 – 3.397 | 274.1 | 0 | Murkwoods |
| Treant | 36 | Magic · Empowered | 1.5 | 1.696 – 1.982 | 1.348 – 2.607 | 162.4 | 0 | Misty Thicket |
| Angry Wasp | 38 | Magic · Focused | 2.579 | 2.519 – 2.8 | 2.101 – 3.354 | 258.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Magic · Empowered | 2.481 | 2.43 – 2.732 | 1.999 – 3.546 | 291.9 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Magic · Empowered | 2.566 | 2.51 – 2.763 | 2.11 – 3.274 | 231.5 | 0 | Silted Oasis |
| Will O Wisp | 41 | Magic · Empowered | 0.625 | 0.662 – 0.77 | 0.546 – 2.652 | 56.4 | 0 | Misty Thicket |
| Siltspinner | 42 | Magic · Empowered | 1.719 | 1.693 – 1.829 | 1.431 – 2.131 | 145.4 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Magic · Focused | 2.606 | 2.562 – 2.81 | 2.144 – 3.356 | 235.2 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Magic · Empowered | 2.162 | 2.127 – 2.338 | 1.785 – 2.921 | 216.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Magic · Empowered | 1.541 | 1.52 – 1.654 | 1.288 – 2.051 | 160.4 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Magic · Focused | 2.738 | 2.693 – 2.948 | 2.251 – 3.473 | 231.6 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Magic · Empowered | 1.597 | 1.573 – 1.699 | 1.329 – 1.995 | 144.1 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Magic · Empowered | 2.053 | 2.024 – 2.2 | 1.713 – 2.653 | 168.4 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Magic · Empowered | 1.258 | 1.247 – 1.32 | 1.042 – 1.473 | 41.5 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Magic · Empowered | 1.808 | 1.784 – 1.907 | 1.495 – 2.17 | 92.4 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Magic · Focused | 2.598 | 2.545 – 2.813 | 2.121 – 3.339 | 251.1 | 0 | Green Mangroves |
| Sea Griffin | 45 | Magic · Empowered | 1.9 | 1.873 – 2.027 | 1.581 – 2.401 | 142.9 | 0 | Sea Cliffside |
| Spitterfish | 45 | Magic · Empowered | 0.529 | 0.56 – 0.679 | 0.462 – 1.872 | 57.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Magic · Empowered | 2.15 | 2.119 – 2.303 | 1.792 – 2.759 | 166.3 | 0 | Toxic Bog |
| Oak Treant | 46 | Magic · Empowered | 2.139 | 2.35 – 2.691 | 1.921 – 3.519 | 160.8 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Magic · Empowered | 1.771 | 1.749 – 1.881 | 1.476 – 2.172 | 126.2 | 0 | Murkwoods |
| Silt Scuttler | 47 | Magic · Empowered | 2.697 | 2.645 – 2.894 | 2.245 – 3.41 | 192.1 | 0 | Silted Oasis |
| Sailfish | 48 | Magic · Focused | 0.877 | 0.916 – 1.083 | 0.761 – 2.949 | 84.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Magic · Empowered | 1.234 | 1.22 – 1.304 | 1.021 – 1.493 | 79.5 | 0 | Toxic Bog |
| Spirit Stag | 50 | Magic · Focused | 0.905 | 0.949 – 1.079 | 0.786 – 2.788 | 66.2 | 0 | Misty Thicket |
| Wolf | 50 | Magic · Empowered | 2.526 | 2.476 – 2.7 | 2.102 – 3.133 | 189.9 | 0 | Towering Divide |
| Nightfang Fish | 51 | Magic · Focused | 0.903 | 0.948 – 1.101 | 0.782 – 2.982 | 74 | 0 | Crescent Lake |
| Wyvern | 51 | Magic · Empowered | 3.027 | 2.967 – 3.187 | 2.505 – 3.591 | 126.1 | 0 | Dragon's Pass |
| Harpy | 52 | Magic · Empowered | 1.424 | 1.406 – 1.508 | 1.179 – 1.735 | 85.6 | 0 | Towering Divide |
| Silt Mosquito | 52 | Magic · Empowered | 0.723 | 0.717 – 0.77 | 0.601 – 0.902 | 69.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Magic · Empowered | 2.88 | 2.836 – 3.057 | 2.404 – 3.551 | 169.4 | 0 | Murkwoods |
| Sea Pelican | 53 | Magic · Empowered | 1.709 | 1.695 – 1.82 | 1.422 – 2.135 | 115.7 | 0 | Sea Cliffside |
| Culfish | 54 | Magic · Empowered | 0.583 | 0.619 – 0.717 | 0.51 – 2.298 | 45.1 | 0 | Crescent Lake |
| Gas Ball | 54 | Magic · Empowered | 1.337 | 1.323 – 1.444 | 1.113 – 1.92 | 180.9 | 0 | Blackstone Basin |
| Willow Treant | 54 | Magic · Empowered | 1.47 | 1.652 – 2.328 | 1.329 – 3.093 | 82.9 | 0 | Misty Thicket |
| Dire Wolf | 55 | Magic · Focused | 2.572 | 2.524 – 2.719 | 2.139 – 3.103 | 148.2 | 0 | Towering Divide |
| Green Dragon | 55 | Magic · Empowered | 1.339 | 1.328 – 1.41 | 1.111 – 1.587 | 49 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Magic · Empowered | 2.012 | 1.989 – 2.124 | 1.67 – 2.434 | 106.8 | 0 | Murkwoods |
| SeaGullwing | 56 | Magic · Empowered | 0.892 | 0.887 – 0.947 | 0.741 – 1.067 | 50.3 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Magic · Empowered | 0.77 | 0.816 – 0.948 | 0.675 – 3.269 | 53.4 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Magic · Empowered | 1.424 | 1.408 – 1.502 | 1.181 – 1.683 | 67.6 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Magic · Empowered | 1.495 | 1.664 – 2.567 | 1.349 – 3.385 | 77.8 | 0 | Blackstone Basin |
| Silt Mass | 58 | Magic · Empowered | 2.213 | 2.184 – 2.32 | 1.834 – 2.607 | 74.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Magic · Empowered | 3.171 | 3.111 – 3.35 | 2.636 – 3.813 | 140.7 | 0 | Desert Plains |
| Stone Elemental | 60 | Magic · Empowered | 1.173 | 1.295 – 1.907 | 1.051 – 2.473 | 57.7 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Magic · Empowered | 2.07 | 2.302 – 2.665 | 1.868 – 3.518 | 112 | 0 | Mausoleum |
| Spiky Slug | 61 | Magic · Empowered | 1.695 | 1.853 – 2.138 | 1.523 – 2.757 | 72.8 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Magic · Empowered | 1.073 | 1.134 – 1.266 | 0.938 – 3.548 | 47.6 | 0 | Mausoleum |
| Phantasm Orb | 62 | Magic · Empowered | 0.597 | 0.627 – 0.697 | 0.517 – 1.969 | 26.5 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Magic · Empowered | 0.44 | 0.461 – 0.512 | 0.38 – 1.375 | 19.5 | 0 | Mausoleum |
| Sea Pegasus | 62 | Magic · Empowered | 1.727 | 1.708 – 1.824 | 1.43 – 2.073 | 77.9 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Magic · Focused | 2.561 | 2.529 – 2.674 | 2.129 – 2.988 | 63 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Magic · Focused | 2.705 | 2.651 – 2.838 | 2.241 – 3.185 | 107.7 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Magic · Empowered | 0.615 | 0.646 – 0.717 | 0.533 – 2.068 | 26 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Magic · Focused | 2.494 | 2.448 – 2.616 | 2.061 – 2.954 | 112.5 | 0 | Towering Divide |
| Blue Dragon | 65 | Magic · Empowered | 0.996 | 0.989 – 1.049 | 0.825 – 1.177 | 31.7 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Magic · Empowered | 0.911 | 0.905 – 0.961 | 0.754 – 1.079 | 35.2 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Magic · Empowered | 0.66 | 0.733 – 1.483 | 0.591 – 1.929 | 25.9 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Magic · Empowered | 0.889 | 0.885 – 0.94 | 0.736 – 1.065 | 32.5 | 0 | Desert Plains |
| Young Black Dragon | 66 | Magic · Empowered | 1.137 | 1.131 – 1.201 | 0.942 – 1.352 | 42.2 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Magic · Focused | 2.229 | 2.198 – 2.322 | 1.846 – 2.596 | 76.4 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Magic · Empowered | 1.633 | 1.62 – 1.721 | 1.358 – 1.924 | 55.3 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Magic · Focused | 2.518 | 2.48 – 2.621 | 2.083 – 2.932 | 79.2 | 0 | Desert Plains |
| Sea Drake | 70 | Magic · Focused | 1.906 | 1.886 – 1.991 | 1.566 – 2.214 | 42.3 | 0 | Sea Cliffside |
| Blackstone Golem | 71 | Magic · Empowered | 1.428 | 1.582 – 2.894 | 1.285 – 3.733 | 49.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Magic · Empowered | 2.893 | 2.841 – 3.015 | 2.382 – 3.369 | 94.3 | 0 | Glowing Depths |
| Glowsquid | 72 | Magic · Empowered | 1.577 | 1.563 – 1.657 | 1.308 – 1.852 | 48.5 | 0 | Glowing Depths |
| Glowing Eel | 73 | Magic · Empowered | 2.816 | 2.77 – 2.935 | 2.327 – 3.299 | 82 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Magic · Empowered | 1.516 | 1.502 – 1.596 | 1.256 – 1.784 | 41.9 | 0 | Glowing Depths |
| Sand Drake | 73 | Magic · Empowered | 2.985 | 2.936 – 3.116 | 2.461 – 3.507 | 88.8 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Magic · Empowered | 1.478 | 1.465 – 1.55 | 1.217 – 1.723 | 32 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Magic · Empowered | 0.907 | 1 – 2.752 | 0.809 – 3.592 | 12.3 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Magic · Empowered | 1.079 | 1.069 – 1.132 | 0.89 – 1.261 | 29.5 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Magic · Empowered | 0.975 | 0.955 – 1.012 | 0.793 – 1.13 | 7 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Magic · Empowered | 0.76 | 0.75 – 0.793 | 0.623 – 0.887 | 15.8 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Magic · Empowered | 0.691 | 0.685 – 0.725 | 0.571 – 0.813 | 23.4 | 0 | Windy Plains |
| Sand Sentinel | 77 | Magic · Empowered | 0.37 | 0.386 – 0.428 | 0.318 – 1.07 | 10.8 | 0 | Sea of Sand |
| Wind Elemental | 78 | Magic · Empowered | 0.935 | 0.925 – 0.979 | 0.771 – 1.092 | 22 | 0 | Windy Plains |
| Baby Wurm | 79 | Magic · Empowered | 0.662 | 0.731 – 2.768 | 0.59 – 3.599 | 8.2 | 0 | Sea of Sand |
| Dark Wizard | 79 | Magic · Empowered | 0.431 | 0.451 – 0.5 | 0.371 – 1.266 | 13 | 0 | Dreary Barrens |
| Nightwing | 79 | Magic · Empowered | 0.823 | 0.906 – 1.105 | 0.737 – 1.44 | 25 | 0 | Dreary Barrens |
| Vampire | 79 | Magic · Focused | 2.192 | 2.16 – 2.281 | 1.817 – 2.548 | 67.4 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Magic · Empowered | 0.907 | 0.895 – 0.946 | 0.741 – 1.058 | 16.4 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Magic · Empowered | 0.598 | 0.59 – 0.625 | 0.49 – 0.699 | 10.8 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Magic · Empowered | 2.791 | 2.757 – 2.914 | 2.304 – 3.245 | 50.4 | 0 | Moonscarred Crater |
| Dreadspine | 81 | Magic · Empowered | 0.695 | 0.77 – 1.073 | 0.622 – 1.406 | 20.4 | 0 | Dreary Barrens |
| Moongazer | 81 | Magic · Empowered | 0.443 | 0.46 – 0.51 | 0.382 – 0.986 | 8 | 0 | Moonscarred Crater |
| Zephyr | 81 | Magic · Empowered | 0.751 | 0.742 – 0.784 | 0.616 – 0.877 | 16.3 | 0 | Windy Plains |
| Elder Vampire | 82 | Magic · Focused | 2.109 | 2.082 – 2.197 | 1.731 – 2.448 | 47.6 | 0 | Dreary Barrens |
| Scar Golem | 82 | Magic · Empowered | 1.063 | 1.169 – 2.795 | 0.952 – 3.611 | 23 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Magic · Empowered | 2.406 | 2.375 – 2.505 | 1.975 – 2.791 | 46.5 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Magic · Empowered | 1.045 | 1.215 – 1.573 | 0.975 – 2.162 | 7.9 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Magic · Empowered | 0.409 | 0.423 – 0.466 | 0.352 – 0.74 | 4 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Magic · Empowered | 0.459 | 0.48 – 0.532 | 0.395 – 1.287 | 12.9 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Magic · Empowered | 0.71 | 0.701 – 0.743 | 0.582 – 0.832 | 13.7 | 0 | Windy Plains |
| Black Dragon | 85 | Magic · Empowered | 0.589 | 0.58 – 0.614 | 0.48 – 0.685 | 10.8 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Magic · Empowered | 0.607 | 0.599 – 0.634 | 0.497 – 0.708 | 10.7 | 0 | Windy Plains |
| Blood Imp | 86 | Magic · Focused | 1.773 | 1.752 – 1.847 | 1.459 – 2.063 | 32.4 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Magic · Empowered | 0.884 | 0.872 – 0.921 | 0.722 – 1.029 | 15.4 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Magic · Empowered | 2.567 | 2.532 – 2.669 | 2.104 – 2.975 | 42.1 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Magic · Focused | 1.492 | 1.471 – 1.551 | 1.218 – 1.731 | 23.8 | 0 | Bloodlands |
| Emerald Dragon | 88 | Magic · Empowered | 0.528 | 0.521 – 0.551 | 0.431 – 0.616 | 8.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Magic · Focused | 1.667 | 1.635 – 1.732 | 1.361 – 1.933 | 23.1 | 0 | Bloodlands |
| Drowned Crewman | 89 | Magic · Focused | 1.995 | 1.969 – 2.071 | 1.634 – 2.311 | 34.4 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Magic · Empowered | 0.41 | 0.404 – 0.428 | 0.334 – 0.476 | 5.7 | 0 | Bloodlands |
| Blood Summoner | 90 | Magic · Empowered | 0.798 | 0.786 – 0.832 | 0.65 – 0.927 | 11.1 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Magic · Empowered | 0.58 | 0.571 – 0.604 | 0.472 – 0.672 | 9.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Magic · Empowered | 0.45 | 0.44 – 0.465 | 0.365 – 0.521 | 1.9 | 0 | Black Dragon's Lair (dungeon) |
| Drowned Possessor | 91 | Magic · Empowered | 0.856 | 0.844 – 0.892 | 0.699 – 0.997 | 13.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Magic · Focused | 1.902 | 1.877 – 1.975 | 1.556 – 2.206 | 30.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Magic · Empowered | 0.662 | 0.65 – 0.69 | 0.539 – 0.769 | 4.8 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Magic · Empowered | 2.632 | 2.596 – 2.739 | 2.159 – 3.053 | 40.7 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Magic · Empowered | 0.449 | 0.443 – 0.468 | 0.366 – 0.522 | 8.2 | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Magic · Empowered | 0.067 | 0.074 – 2.442 | 0.059 – 3.192 | 0.1 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Magic · Empowered | 0.651 | 0.718 – 1.754 | 0.581 – 2.3 | 10.7 | 0 | Storm Valley |
| Storm Dragon | 92 | Magic · Empowered | 0.484 | 0.474 – 0.501 | 0.393 – 0.562 | 3.1 | 0 | Storm Valley |
| Storm Elemental | 92 | Magic · Empowered | 0.684 | 0.674 – 0.713 | 0.558 – 0.796 | 11.9 | 0 | Storm Valley |
| Storm Fang | 92 | Magic · Focused | 1.6 | 1.58 – 1.66 | 1.31 – 1.856 | 29.3 | 0 | Storm Valley |
| Storm Lynx | 92 | Magic · Empowered | 0.506 | 0.499 – 0.528 | 0.412 – 0.589 | 9.8 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Magic · Empowered | 0.442 | 0.436 – 0.462 | 0.36 – 0.514 | 7.7 | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Magic · Empowered | 2.352 | 2.323 – 2.452 | 1.933 – 2.729 | 41.9 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Magic · Focused | 1.383 | 1.36 – 1.436 | 1.128 – 1.602 | 25.8 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Magic · Empowered | 0.449 | 0.495 – 0.95 | 0.4 – 1.25 | 9.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Magic · Empowered | 0.564 | 0.624 – 1.233 | 0.503 – 1.624 | 11.9 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Magic · Empowered | 0.652 | 0.643 – 0.679 | 0.533 – 0.76 | 11.1 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Magic · Empowered | 2.314 | 2.28 – 2.404 | 1.888 – 2.684 | 24.6 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Magic · Empowered | 1.095 | 1.204 – 2.655 | 0.981 – 3.435 | 22.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Magic · Empowered | 0.242 | 0.268 – 0.861 | 0.215 – 1.136 | 4.8 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Magic · Empowered | 0.405 | 0.447 – 1.182 | 0.36 – 1.557 | 7.4 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Magic · Focused | 1.498 | 1.473 – 1.56 | 1.224 – 1.737 | 16.4 | 0 | Drowned Abyss |
| Drowned One | 95 | Magic · Empowered | 0.714 | 0.704 – 0.744 | 0.582 – 0.829 | 9.2 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Magic · Empowered | 0.424 | 0.416 – 0.441 | 0.345 – 0.492 | 5.3 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Magic · Empowered | 0.712 | 0.7 – 0.74 | 0.58 – 0.826 | 7.4 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Magic · Empowered | 0.532 | 0.52 – 0.551 | 0.432 – 0.617 | 0.8 | 0 | Kraken's Domain (dungeon) |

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
| Hitpoints Initiate | 0% |  |
| Apprentice Combatant | 5% | +10% Hitpoints XP |
| Journeyman Combatant | 10% | +8% Food Preservation chance |
| Skilled Combatant | 20% | Coming Soon |
| Veteran Combatant | 40% | Another bonus coming soon; +10% Hitpoints XP |
| Prime Combatant | 65% | Coming Soon |
| Expert Combatant | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 28 |
| Easy | 2 | 27 |
| Adept | 3 | 28 |
| Intermediate | 5 | 18 |
| Hard | 8 | 9 |
| Expert | 12 | 2 |
| **Tổng** |  | 112 |


### Danh sách task

#### Novice (28 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 10 |
| 2 | Combat Damage Enemy ×9,000 [Quái combat lv 1–9] |
| 3 | Combat Damage Enemy ×20,000 [Quái combat lv 10–19] |
| 4 | Combat Damage Enemy ×20,000 [Quái combat lv 20–29] |
| 5 | Combat Damage Enemy ×40,000 [Quái combat lv 30–39] |
| 6 | Combat Damage Enemy ×70,000 [Quái combat lv 40–49] |
| 7 | Combat Damage Enemy ×90,000 [Quái combat lv 50–59] |
| 8 | Combat Damage Enemy ×100,000 [Quái combat lv 60–69] |
| 9 | Combat Damage Enemy ×100,000 [Quái combat lv 70–79] |
| 10 | Combat Damage Enemy ×200,000 [Quái combat lv 80–89] |
| 11 | Combat Damage Enemy ×200,000 [Quái combat lv 90–94] |
| 12 | Combat Damage Enemy ×300,000 [Quái combat lv 94–99] |
| 13 | Combat Damage Negated By Ward ×40,000 [Character Has Ward Min Ward 1, Max Ward 10] |
| 14 | Combat Damage Negated By Ward ×90,000 [Character Has Ward Min Ward 11, Max Ward 20] |
| 15 | Combat Steal Hitpoints ×5,000 [Quái combat lv 25–49] |
| 16 | Combat Steal Hitpoints ×20,000 [Quái combat lv 50–74] |
| 17 | Combat Steal Hitpoints ×30,000 [Quái combat lv 75–90] |
| 18 | Combat Steal Hitpoints ×40,000 [Quái combat lv 91–99] |
| 19 | Combat Damage Dealt By Effect ×3,000 (Combat Effect: Bleed) [Quái combat lv 25–49] |
| 20 | Combat Damage Dealt By Effect ×10,000 (Combat Effect: Bleed) [Quái combat lv 50–74] |
| 21 | Combat Damage Dealt By Effect ×40,000 (Combat Effect: Bleed) [Quái combat lv 75–90] |
| 22 | Combat Damage Dealt By Effect ×60,000 (Combat Effect: Bleed) [Quái combat lv 91–99] |
| 23 | Combat Heal From Auto Eat ×20,000 [Quái combat lv 1–24] |
| 24 | Combat Heal From Auto Eat ×50,000 [Quái combat lv 25–49] |
| 25 | Combat Heal From Auto Eat ×40,000 [Quái combat lv 50–74] |
| 26 | Combat Heal From Auto Eat ×70,000 [Quái combat lv 75–90] |
| 27 | Combat Heal From Auto Eat ×90,000 [Quái combat lv 91–99] |
| 28 | Khi: Đang trang bị Hobgolbin Chief Cape |


#### Easy (27 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 30 |
| 2 | Combat Damage Enemy ×50,000 [Quái combat lv 1–9] |
| 3 | Combat Damage Enemy ×80,000 [Quái combat lv 10–19] |
| 4 | Combat Damage Enemy ×100,000 [Quái combat lv 20–29] |
| 5 | Combat Damage Enemy ×200,000 [Quái combat lv 30–39] |
| 6 | Combat Damage Enemy ×300,000 [Quái combat lv 40–49] |
| 7 | Combat Damage Enemy ×400,000 [Quái combat lv 50–59] |
| 8 | Combat Damage Enemy ×600,000 [Quái combat lv 60–69] |
| 9 | Combat Damage Enemy ×700,000 [Quái combat lv 70–79] |
| 10 | Combat Damage Enemy ×1,000,000 [Quái combat lv 80–89] |
| 11 | Combat Damage Enemy ×1,100,000 [Quái combat lv 90–94] |
| 12 | Combat Damage Enemy ×1,300,000 [Quái combat lv 94–99] |
| 13 | Combat Damage Negated By Ward ×200,000 [Character Has Ward Min Ward 1, Max Ward 10] |
| 14 | Combat Damage Negated By Ward ×500,000 [Character Has Ward Min Ward 11, Max Ward 20] |
| 15 | Combat Steal Hitpoints ×20,000 [Quái combat lv 25–49] |
| 16 | Combat Steal Hitpoints ×100,000 [Quái combat lv 50–74] |
| 17 | Combat Steal Hitpoints ×200,000 [Quái combat lv 75–90] |
| 18 | Combat Steal Hitpoints ×200,000 [Quái combat lv 91–99] |
| 19 | Combat Damage Dealt By Effect ×10,000 (Combat Effect: Bleed) [Quái combat lv 25–49] |
| 20 | Combat Damage Dealt By Effect ×50,000 (Combat Effect: Bleed) [Quái combat lv 50–74] |
| 21 | Combat Damage Dealt By Effect ×200,000 (Combat Effect: Bleed) [Quái combat lv 75–90] |
| 22 | Combat Damage Dealt By Effect ×300,000 (Combat Effect: Bleed) [Quái combat lv 91–99] |
| 23 | Combat Heal From Auto Eat ×100,000 [Quái combat lv 1–24] |
| 24 | Combat Heal From Auto Eat ×200,000 [Quái combat lv 25–49] |
| 25 | Combat Heal From Auto Eat ×200,000 [Quái combat lv 50–74] |
| 26 | Combat Heal From Auto Eat ×400,000 [Quái combat lv 75–90] |
| 27 | Combat Heal From Auto Eat ×500,000 [Quái combat lv 91–99] |


#### Adept (28 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 60 |
| 2 | Combat Damage Enemy ×300,000 [Quái combat lv 10–19] |
| 3 | Combat Damage Enemy ×500,000 [Quái combat lv 20–29] |
| 4 | Combat Damage Enemy ×700,000 [Quái combat lv 30–39] |
| 5 | Combat Damage Enemy ×1,300,000 [Quái combat lv 40–49] |
| 6 | Combat Damage Enemy ×1,700,000 [Quái combat lv 50–59] |
| 7 | Combat Damage Enemy ×2,400,000 [Quái combat lv 60–69] |
| 8 | Combat Damage Enemy ×2,800,000 [Quái combat lv 70–79] |
| 9 | Combat Damage Enemy ×3,900,000 [Quái combat lv 80–89] |
| 10 | Combat Damage Enemy ×4,600,000 [Quái combat lv 90–94] |
| 11 | Combat Damage Enemy ×5,200,000 [Quái combat lv 94–99] |
| 12 | Combat Damage Negated By Ward ×700,000 [Character Has Ward Min Ward 1, Max Ward 10] |
| 13 | Combat Damage Negated By Ward ×1,800,000 [Character Has Ward Min Ward 11, Max Ward 20] |
| 14 | Combat Steal Hitpoints ×90,000 [Quái combat lv 25–49] |
| 15 | Combat Steal Hitpoints ×400,000 [Quái combat lv 50–74] |
| 16 | Combat Steal Hitpoints ×700,000 [Quái combat lv 75–90] |
| 17 | Combat Steal Hitpoints ×800,000 [Quái combat lv 91–99] |
| 18 | Combat Damage Dealt By Effect ×50,000 (Combat Effect: Bleed) [Quái combat lv 25–49] |
| 19 | Combat Damage Dealt By Effect ×200,000 (Combat Effect: Bleed) [Quái combat lv 50–74] |
| 20 | Combat Damage Dealt By Effect ×700,000 (Combat Effect: Bleed) [Quái combat lv 75–90] |
| 21 | Combat Damage Dealt By Effect ×1,300,000 (Combat Effect: Bleed) [Quái combat lv 91–99] |
| 22 | Combat Heal From Auto Eat ×900,000 [Quái combat lv 25–49] |
| 23 | Combat Heal From Auto Eat ×700,000 [Quái combat lv 50–74] |
| 24 | Combat Heal From Auto Eat ×1,400,000 [Quái combat lv 75–90] |
| 25 | Combat Heal From Auto Eat ×1,800,000 [Quái combat lv 91–99] |
| 26 | Khi: Đang trang bị Bleed Avoidance Ring |
| 27 | Khi: Đang trang bị Burning Avoidance Ring |
| 28 | Khi: Đang trang bị Dire Wolf Cloak |


#### Intermediate (18 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 80 |
| 2 | Combat Damage Enemy ×2,900,000 [Quái combat lv 40–49] |
| 3 | Combat Damage Enemy ×3,800,000 [Quái combat lv 50–59] |
| 4 | Combat Damage Enemy ×5,200,000 [Quái combat lv 60–69] |
| 5 | Combat Damage Enemy ×6,100,000 [Quái combat lv 70–79] |
| 6 | Combat Damage Enemy ×8,600,000 [Quái combat lv 80–89] |
| 7 | Combat Damage Enemy ×10,100,000 [Quái combat lv 90–94] |
| 8 | Combat Damage Enemy ×11,500,000 [Quái combat lv 94–99] |
| 9 | Combat Damage Negated By Ward ×1,600,000 [Character Has Ward Min Ward 1, Max Ward 10] |
| 10 | Combat Damage Negated By Ward ×4,000,000 [Character Has Ward Min Ward 11, Max Ward 20] |
| 11 | Combat Steal Hitpoints ×1,500,000 [Quái combat lv 75–90] |
| 12 | Combat Steal Hitpoints ×1,700,000 [Quái combat lv 91–99] |
| 13 | Combat Damage Dealt By Effect ×1,600,000 (Combat Effect: Bleed) [Quái combat lv 75–90] |
| 14 | Combat Damage Dealt By Effect ×2,800,000 (Combat Effect: Bleed) [Quái combat lv 91–99] |
| 15 | Combat Heal From Auto Eat ×3,200,000 [Quái combat lv 75–90] |
| 16 | Combat Heal From Auto Eat ×4,000,000 [Quái combat lv 91–99] |
| 17 | Khi: Đang trang bị Murkwood Cape |
| 18 | Khi: Đang trang bị Sand Nomad Cape |


#### Hard (9 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 92 |
| 2 | Combat Damage Enemy ×23,300,000 [Quái combat lv 80–89] |
| 3 | Combat Damage Enemy ×27,600,000 [Quái combat lv 90–94] |
| 4 | Combat Damage Enemy ×31,400,000 [Quái combat lv 94–99] |
| 5 | Combat Damage Negated By Ward ×7,900,000 [Character Has Ward Min Ward 11, Max Ward 20] |
| 6 | Combat Steal Hitpoints ×3,500,000 [Quái combat lv 91–99] |
| 7 | Combat Damage Dealt By Effect ×5,500,000 (Combat Effect: Bleed) [Quái combat lv 91–99] |
| 8 | Combat Heal From Auto Eat ×7,900,000 [Quái combat lv 91–99] |
| 9 | Khi: Đang trang bị Glowing Lurker Cape |


#### Expert (2 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Hitpoints 99 |
| 2 | Đạt: Có pet Toby |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Toby |  | Ngẫu nhiên khi nhận XP Hitpoints (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +10 Protection Rating |


## Shop liên quan

### Purchase ở mục khác yêu cầu level Hitpoints (2)

| Lv | Tên |
|---|---|
| 40 | Auto Eat 2 |
| 80 | Auto Eat 3 |

Chi tiết: [shop](../shop/README.md).


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Hitpoints (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 14 | **Constellation (yêu cầu phụ) (Astrology)**: Vale |
| 15 | **Trang bị**: Gold Topaz Amulet, Gold Topaz Ring, Hobgolbin Chief Cape |
| 20 | **Astrology node**: Vale A2, Vale B2 |
| 35 | **Trang bị**: Gold Ruby Ring, Snakeskin Cape |
| 40 | **Shop**: Auto Eat 2<br>**Trang bị**: Gold Ruby Amulet |
| 50 | **Astrology node**: Vale A3, Vale B3<br>**Trang bị**: Bleed Avoidance Ring |
| 55 | **Trang bị**: Burning Avoidance Ring, Dire Wolf Cloak |
| 60 | **Trang bị**: Murkwood Cape |
| 65 | **Trang bị**: Sand Nomad Cape, Striped Cape |
| 70 | **Trang bị**: Gold Jadestone Ring |
| 80 | **Astrology node**: Vale A4, Vale B4<br>**Shop**: Auto Eat 3<br>**Trang bị**: Glowing Lurker Cape |
| 85 | **Trang bị**: Griffin Cloak |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Plan concurrent combat training

Hitpoints XP is listed alongside other damage XP in attack stances. Train it while pursuing useful weapon or Slayer progression. More incoming damage is not evidence of faster Hitpoints training. Sustain outgoing damage, reliable kills and sufficient food while comparing the target loot needed for your next upgrades.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Dragon Bone Casing: +15 Min Hit. +80 Power Rating.

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Potion choice and replacement cost

Super Ranged Potion P2-B is a candidate to compare because it provides +6% Max Hit for Ranged. +30 Protection Rating for Normal. +10% Ammo Preservation Chance. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Hitpoints Rank 2: +10% XP gained. Hitpoints Rank 5: +10% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
