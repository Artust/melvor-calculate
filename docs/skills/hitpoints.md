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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 của XP/s (từ 300 mẫu giả định) có trong `raw/derived/combat-rates.json`, không hiện ở bảng. Giả định ở cuối mục.

Mỗi mốc: đồ của mốc đó + quái có level trong khoảng của mốc (vd mốc 30: quái lv 21–30). Level: mọi skill combat = mốc (style level = combat level), đồ đổi mỗi 10 level. Mỗi quái × style (Melee/Ranged/Magic) 1 dòng: stance cho XP/s P50 cao nhất của skill này (tab Slayer: stance giết nhanh nhất); cột "XP/s P50 từng skill" = XP/s mọi skill stance đó cho. Bấm tiêu đề cột để sort, gõ vào ô lọc để lọc.

Cột: Trúng = tỉ lệ đòn mình trúng / quái trúng mình. Chết/giờ: số lần chết mỗi giờ (P50) khi auto-eat; > 0 nghĩa là sẽ chết, XP/s khi đó không thực tế. Giết/giờ "—" = không gây được sát thương (P50); Giờ/task "∞" = không xong task.

Số liệu đầy đủ (mọi stance, band food, rune) ở `raw/derived/combat-rates.json`; `combat_rates.best_stance()` chọn stance như bảng.

### Mốc 1 (quái lv 1–1)

Đồ mốc 1 (mọi skill combat = 1; Hitpoints ≥ 10). Food: Shrimp (15 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Stone Helmet, Stone Platebody, Stone Platelegs, Stone Boots, Stone Gloves | Stone Sword, Stone Mallet |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Normal Bow + Stone Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

6 dòng: quái lv 1–1 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Golbin | 1 | Block | Defence (0.61), Hitpoints (0.203) | 274.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Block | Defence (0.609), Hitpoints (0.202) | 273.9 | 0 | Golbin Forest |
| Golbin | 1 | Accurate | Ranged (0.468), Hitpoints (0.155) | 210.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | Ranged (0.454), Hitpoints (0.151) | 204.2 | 0 | Golbin Forest |
| Golbin | 1 | Focused | Defence (0.187), Magic (0.437), Hitpoints (0.208) | 281 | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | Defence (0.113), Magic (0.263), Hitpoints (0.125) | 169.3 | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper Dagger, Copper 2H Sword, Copper Mallet |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Oak Bow + Copper Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

15 dòng: quái lv 2–10 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Block | Defence (0.73), Hitpoints (0.243) | 328.5 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Block | Defence (1.189), Hitpoints (0.395) | 267.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | Strength (1.253), Hitpoints (0.417) | 282 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | Attack (0.351), Strength (0.818), Hitpoints (0.389) | 210.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | Strength (1.053), Hitpoints (0.35) | 157.9 | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Long-Range | Defence (0.236), Ranged (0.55), Hitpoints (0.261) | 353.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | Ranged (0.874), Hitpoints (0.291) | 196.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | Ranged (0.952), Hitpoints (0.317) | 214.2 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | Ranged (0.938), Hitpoints (0.312) | 168.9 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | Ranged (1.039), Hitpoints (0.345) | 155.9 | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Empowered | Magic (0.632), Hitpoints (0.21) | 284.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | Defence (0.258), Magic (0.601), Hitpoints (0.286) | 193.2 | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | Defence (0.16), Magic (0.372), Hitpoints (0.177) | 119.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | Magic (0.842), Hitpoints (0.28) | 151.5 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | Magic (0.442), Hitpoints (0.147) | 66.2 | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron Dagger, Iron 2H Sword, Iron Mallet |
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Willow Bow + Iron Arrows, Iron 2H Crossbow + Topaz Bolts |
| Magic | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Air Staff, Water Battlewand |

18 dòng: quái lv 11–20 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Green Slime | 12 | Crush | Strength (1.508), Hitpoints (0.501) | 271.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | Attack (0.506), Strength (1.181), Hitpoints (0.561) | 217 | 0 | Golbin Forest |
| Red Slime | 14 | Block | Defence (1.619), Hitpoints (0.538) | 242.8 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | Attack (0.475), Strength (1.108), Hitpoints (0.526) | 89 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | Attack (1.593), Hitpoints (0.53) | 179.2 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | Strength (1.218), Hitpoints (0.405) | 156.7 | 0 | Slime Forest |
| Green Slime | 12 | Powerful | Ranged (0.734), Strength (0.314), Hitpoints (0.348) | 188.6 | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | Ranged (1.353), Hitpoints (0.45) | 173.9 | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | Ranged (1.051), Hitpoints (0.35) | 157.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | Ranged (1.138), Hitpoints (0.378) | 64 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | Ranged (0.786), Strength (0.337), Hitpoints (0.373) | 126.3 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | Ranged (0.907), Strength (0.389), Hitpoints (0.431) | 166.6 | 0 | Slime Forest |
| Green Slime | 12 | Empowered | Magic (1.513), Hitpoints (0.503) | 272.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | Magic (1.599), Hitpoints (0.532) | 205.6 | 0 | Golbin Forest |
| Red Slime | 14 | Focused | Defence (0.148), Magic (0.346), Hitpoints (0.164) | 74.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | Magic (1.456), Hitpoints (0.484) | 81.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | Defence (0.477), Magic (1.112), Hitpoints (0.528) | 178.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | Magic (0.721), Hitpoints (0.24) | 92.7 | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel Spear, Steel Mallet, Steel 2H Sword |
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Maple Bow + Steel Arrows, Steel 2H Crossbow + Sapphire Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Air Battlestaff, Water Battlewand |

27 dòng: quái lv 21–30 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Stab | Attack (1.429), Hitpoints (0.475) | 98.9 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | Attack (2.338), Hitpoints (0.777) | 210.4 | 0 | Slime Forest |
| Bee | 23 | Stab | Attack (2.291), Hitpoints (0.762) | 147.3 | 0 | Stinging Nest |
| Undead Farmer | 23 | Block | Defence (2.693), Hitpoints (0.895) | 161.6 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Block | Defence (2.06), Hitpoints (0.685) | 185.4 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | Attack (0.755), Hitpoints (0.251) | 22.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | Attack (0.617), Strength (1.439), Hitpoints (0.683) | 97.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | Strength (1.364), Hitpoints (0.453) | 68.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | Strength (1.272), Hitpoints (0.423) | 81.8 | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | Defence (0.61), Ranged (1.422), Hitpoints (0.676) | 140.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | Defence (0.454), Ranged (1.06), Hitpoints (0.503) | 136.3 | 0 | Slime Forest |
| Bee | 23 | Accurate | Ranged (1.05), Hitpoints (0.349) | 67.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | Ranged (1.924), Hitpoints (0.64) | 115.5 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | Ranged (1.254), Hitpoints (0.417) | 112.9 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | Defence (0.421), Ranged (0.983), Hitpoints (0.467) | 42.1 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | Ranged (0.655), Strength (0.281), Hitpoints (0.311) | 44.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | Ranged (1.288), Strength (0.552), Hitpoints (0.612) | 92 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | Ranged (1.195), Strength (0.512), Hitpoints (0.568) | 109.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | Magic (1.105), Hitpoints (0.367) | 76.5 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | Magic (0.735), Hitpoints (0.244) | 66.1 | 0 | Slime Forest |
| Bee | 23 | Empowered | Magic (0.491), Hitpoints (0.163) | 31.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | Defence (0.769), Magic (1.795), Hitpoints (0.853) | 153.9 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | Defence (0.538), Magic (1.256), Hitpoints (0.597) | 161.5 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | Magic (0.565), Hitpoints (0.188) | 16.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | Magic (0.37), Hitpoints (0.123) | 17.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | Magic (0.819), Hitpoints (0.272) | 41 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | Magic (0.783), Hitpoints (0.26) | 50.4 | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril Spear, Mithril Mallet, Mithril 2H Sword |
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Yew Bow + Mithril Arrows, Mithril 2H Crossbow + Ruby Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Water Battlestaff, Mystic Water Wand |

27 dòng: quái lv 31–40 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Slash | Attack (0.762), Strength (1.777), Hitpoints (0.844) | 190.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | Attack (3.239), Hitpoints (1.077) | 126.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | Attack (3.098), Hitpoints (1.03) | 116.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | Strength (1.736), Hitpoints (0.577) | 111.6 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Block | Defence (2.886), Hitpoints (0.96) | 103.9 | 0 | Murkwoods |
| Treant | 36 | Crush | Strength (1.204), Hitpoints (0.4) | 43.3 | 0 | Misty Thicket |
| Angry Wasp | 38 | Block | Defence (2.618), Hitpoints (0.871) | 87.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | Strength (2.712), Hitpoints (0.902) | 106.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | Strength (4.031), Hitpoints (1.34) | 120.9 | 0 | Silted Oasis |
| Bug Swarm | 32 | Powerful | Ranged (0.977), Strength (0.419), Hitpoints (0.464) | 104.7 | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | Defence (0.517), Ranged (1.208), Hitpoints (0.574) | 67.5 | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | Ranged (1.369), Hitpoints (0.455) | 51.3 | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | Ranged (1.636), Strength (0.701), Hitpoints (0.777) | 150.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | Ranged (1.568), Hitpoints (0.521) | 56.5 | 0 | Murkwoods |
| Treant | 36 | Powerful | Ranged (0.305), Strength (0.131), Hitpoints (0.145) | 15.7 | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | Ranged (1.25), Hitpoints (0.415) | 41.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | Ranged (1.122), Strength (0.481), Hitpoints (0.533) | 62.7 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | Defence (0.816), Ranged (1.905), Hitpoints (0.905) | 81.6 | 0 | Silted Oasis |
| Bug Swarm | 32 | Focused | Defence (0.169), Magic (0.394), Hitpoints (0.187) | 42.2 | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | Magic (0.701), Hitpoints (0.233) | 27.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | Defence (0.183), Magic (0.427), Hitpoints (0.203) | 22.9 | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | Magic (1.046), Hitpoints (0.348) | 67.2 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | Defence (0.814), Magic (1.899), Hitpoints (0.902) | 97.7 | 0 | Murkwoods |
| Treant | 36 | Empowered | Magic (0.299), Hitpoints (0.099) | 10.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | Defence (0.669), Magic (1.561), Hitpoints (0.742) | 74.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | Magic (2.404), Hitpoints (0.799) | 94.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | Magic (1.961), Hitpoints (0.652) | 58.8 | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Ironsteel Polearm, Adamant Mallet, Adamant 2H Sword |
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Magic Bow + Sea Griffin Arrow, Adamant 2H Crossbow + Bone Bolts |
| Magic | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Mystic Water Staff, Mystic Water Wand |

63 dòng: quái lv 41–50 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Crush | Strength (0.982), Hitpoints (0.327) | 29.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | Attack (1.246), Strength (2.908), Hitpoints (1.381) | 116.8 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | Attack (3.463), Hitpoints (1.151) | 103.9 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | Strength (2.432), Hitpoints (0.809) | 81.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | Attack (1.18), Strength (2.754), Hitpoints (1.308) | 136.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Block | Defence (3.599), Hitpoints (1.197) | 101.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | Attack (1.176), Strength (2.743), Hitpoints (1.303) | 117.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | Attack (1.264), Hitpoints (0.42) | 34.5 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | Attack (0.966), Strength (2.255), Hitpoints (1.071) | 35.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | Attack (3.911), Hitpoints (1.3) | 66.4 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | Attack (3.591), Hitpoints (1.194) | 115.4 | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | Attack (3.978), Hitpoints (1.323) | 99.5 | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | Attack (0.492), Strength (1.147), Hitpoints (0.545) | 59 | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | Strength (1.951), Hitpoints (0.649) | 50.2 | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | Strength (1.146), Hitpoints (0.381) | 28.6 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | Attack (3.939), Hitpoints (1.31) | 93.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | Strength (3.377), Hitpoints (1.123) | 80 | 0 | Silted Oasis |
| Sailfish | 48 | Stab | Attack (1.477), Hitpoints (0.491) | 47.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | Attack (1.051), Strength (2.452), Hitpoints (1.165) | 75 | 0 | Toxic Bog |
| Spirit Stag | 50 | Block | Defence (1.427), Hitpoints (0.475) | 34.7 | 0 | Misty Thicket |
| Wolf | 50 | Stab | Attack (3.42), Hitpoints (1.137) | 85.5 | 0 | Towering Divide |
| Will O Wisp | 41 | Powerful | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 39 | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | Ranged (1.627), Strength (0.698), Hitpoints (0.773) | 65.4 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | Ranged (1.299), Strength (0.557), Hitpoints (0.617) | 55.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | Ranged (2.262), Strength (0.969), Hitpoints (1.074) | 107.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | Ranged (1.555), Strength (0.666), Hitpoints (0.739) | 76.9 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | Ranged (2.044), Hitpoints (0.68) | 57.5 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | Ranged (1.493), Strength (0.64), Hitpoints (0.709) | 64 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | Defence (0.758), Ranged (1.768), Hitpoints (0.84) | 68.9 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | Ranged (0.988), Strength (0.423), Hitpoints (0.469) | 15.5 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | Defence (0.576), Ranged (1.345), Hitpoints (0.639) | 32.6 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | Ranged (1.389), Strength (0.595), Hitpoints (0.66) | 63.8 | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | Defence (0.669), Ranged (1.56), Hitpoints (0.741) | 55.7 | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | Ranged (0.645), Strength (0.276), Hitpoints (0.306) | 33.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | Ranged (2.146), Strength (0.919), Hitpoints (1.019) | 78.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | Ranged (0.266), Strength (0.114), Hitpoints (0.127) | 9.5 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | Ranged (1.764), Hitpoints (0.587) | 41.8 | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | Ranged (1.474), Strength (0.632), Hitpoints (0.7) | 49.9 | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | Ranged (0.555), Strength (0.238), Hitpoints (0.264) | 25.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | Ranged (1.104), Strength (0.473), Hitpoints (0.524) | 33.8 | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | Ranged (0.839), Hitpoints (0.279) | 20.4 | 0 | Misty Thicket |
| Wolf | 50 | Powerful | Ranged (1.205), Strength (0.516), Hitpoints (0.572) | 43 | 0 | Towering Divide |
| Will O Wisp | 41 | Empowered | Magic (0.559), Hitpoints (0.186) | 16.8 | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | Magic (0.915), Hitpoints (0.304) | 25.7 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | Defence (0.864), Magic (2.016), Hitpoints (0.957) | 86.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | Magic (1.388), Hitpoints (0.462) | 46.3 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | Magic (0.873), Hitpoints (0.29) | 30.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | Defence (0.985), Magic (2.298), Hitpoints (1.092) | 92.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | Magic (0.824), Hitpoints (0.274) | 24.7 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | Magic (1.026), Hitpoints (0.341) | 28 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | Magic (0.488), Hitpoints (0.162) | 5.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | Magic (0.736), Hitpoints (0.245) | 12.5 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | Defence (0.993), Magic (2.316), Hitpoints (1.1) | 106.3 | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | Magic (0.903), Hitpoints (0.3) | 22.6 | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | Magic (0.356), Hitpoints (0.118) | 12.8 | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | Magic (1.116), Hitpoints (0.371) | 28.7 | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | Magic (1.637), Hitpoints (0.544) | 40.9 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | Magic (0.754), Hitpoints (0.251) | 17.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | Magic (3.304), Hitpoints (1.099) | 78.3 | 0 | Silted Oasis |
| Sailfish | 48 | Focused | Defence (0.352), Magic (0.822), Hitpoints (0.391) | 37.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | Magic (0.562), Hitpoints (0.187) | 12 | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | Defence (0.356), Magic (0.83), Hitpoints (0.394) | 28.9 | 0 | Misty Thicket |
| Wolf | 50 | Focused | Defence (0.764), Magic (1.782), Hitpoints (0.846) | 63.6 | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune Spear, Rune 2H Sword, Rune Mallet |
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Hard Oak Bow + Rune Arrows, Rune 2H Crossbow + Emerald Bolts |
| Magic | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Skulls Staff, Water Fury Wand |

60 dòng: quái lv 51–60 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Block | Defence (1.69), Hitpoints (0.562) | 46.1 | 0 | Crescent Lake |
| Wyvern | 51 | Slash | Attack (1.064), Strength (2.483), Hitpoints (1.179) | 49.1 | 0 | Dragon's Pass |
| Harpy | 52 | Stab | Attack (4.864), Hitpoints (1.617) | 97.3 | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | Attack (0.973), Strength (2.271), Hitpoints (1.079) | 104.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Block | Defence (4.352), Hitpoints (1.447) | 85.2 | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | Strength (1.36), Hitpoints (0.452) | 30.6 | 0 | Sea Cliffside |
| Culfish | 54 | Crush | Strength (1.04), Hitpoints (0.346) | 26.8 | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | Attack (1.202), Hitpoints (0.4) | 54.1 | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | Strength (0.785), Hitpoints (0.261) | 14.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | Attack (4.172), Hitpoints (1.387) | 79.9 | 0 | Towering Divide |
| Green Dragon | 55 | Stab | Attack (4.358), Hitpoints (1.449) | 53 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | Strength (1.513), Hitpoints (0.503) | 26.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | Attack (3.818), Hitpoints (1.27) | 71.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | Strength (1.388), Hitpoints (0.462) | 32 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | Attack (4.441), Hitpoints (1.476) | 70.1 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | Strength (1.031), Hitpoints (0.343) | 17.9 | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | Strength (2.504), Hitpoints (0.833) | 28.2 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | Attack (0.845), Strength (1.972), Hitpoints (0.937) | 41.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | Strength (1.777), Hitpoints (0.591) | 29.1 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | Attack (1.335), Hitpoints (0.444) | 24 | 0 | Mausoleum |
| Nightfang Fish | 51 | Accurate | Ranged (1.12), Hitpoints (0.372) | 30.6 | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | Ranged (2.773), Hitpoints (0.922) | 38.4 | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | Ranged (2.425), Hitpoints (0.806) | 48.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | Ranged (1.216), Strength (0.521), Hitpoints (0.578) | 55.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | Ranged (2.39), Hitpoints (0.795) | 46.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | Ranged (0.6), Strength (0.257), Hitpoints (0.285) | 19.3 | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | Ranged (1.09), Strength (0.467), Hitpoints (0.518) | 40 | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | Defence (0.784), Ranged (1.83), Hitpoints (0.869) | 117.7 | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 24.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | Ranged (1.871), Strength (0.802), Hitpoints (0.889) | 51.2 | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | Defence (0.674), Ranged (1.572), Hitpoints (0.747) | 27.3 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | Defence (1.01), Ranged (2.357), Hitpoints (1.119) | 59.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | Ranged (1.527), Hitpoints (0.508) | 28.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | Ranged (0.762), Strength (0.327), Hitpoints (0.362) | 25.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | Defence (0.712), Ranged (1.661), Hitpoints (0.789) | 37.5 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | Ranged (0.287), Strength (0.123), Hitpoints (0.137) | 7.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | Ranged (2.983), Strength (1.278), Hitpoints (1.417) | 47.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | Ranged (2.204), Hitpoints (0.733) | 32.5 | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | Defence (0.262), Ranged (0.611), Hitpoints (0.29) | 14.3 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | Ranged (0.619), Strength (0.265), Hitpoints (0.294) | 15.9 | 0 | Mausoleum |
| Nightfang Fish | 51 | Focused | Defence (0.516), Magic (1.204), Hitpoints (0.572) | 46.9 | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | Magic (3.738), Hitpoints (1.243) | 51.8 | 0 | Dragon's Pass |
| Harpy | 52 | Focused | Defence (0.307), Magic (0.716), Hitpoints (0.34) | 20.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | Defence (0.158), Magic (0.368), Hitpoints (0.175) | 16.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | Defence (1.251), Magic (2.918), Hitpoints (1.386) | 81.6 | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | Magic (1.17), Hitpoints (0.389) | 26.3 | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | Magic (0.52), Hitpoints (0.173) | 13.4 | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | Magic (0.938), Hitpoints (0.312) | 42.2 | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | Magic (0.717), Hitpoints (0.238) | 13.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | Defence (1.175), Magic (2.741), Hitpoints (1.302) | 75 | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | Magic (0.743), Hitpoints (0.247) | 9 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | Magic (1.213), Hitpoints (0.403) | 21.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | Defence (0.182), Magic (0.425), Hitpoints (0.202) | 11.4 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | Magic (1.276), Hitpoints (0.424) | 29.4 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | Magic (0.786), Hitpoints (0.262) | 12.4 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | Magic (0.986), Hitpoints (0.328) | 17.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | Magic (1.254), Hitpoints (0.417) | 14.1 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | Magic (3.301), Hitpoints (1.098) | 48.7 | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | Magic (0.394), Hitpoints (0.131) | 6.5 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | Defence (0.562), Magic (1.312), Hitpoints (0.623) | 33.7 | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel Spear, Dawnsteel Mallet, Dawnsteel 2H Sword |
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Redwood Bow + Dawnsteel Arrows, Dawnsteel 2H Crossbow + Dragon Bone Bolts |
| Magic | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Water Fury Staff, Water Fury Wand |

54 dòng: quái lv 61–70 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Crush | Strength (2.045), Hitpoints (0.68) | 29.2 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | Strength (2.133), Hitpoints (0.709) | 31.5 | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | Attack (0.934), Hitpoints (0.311) | 13.8 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | Attack (0.723), Strength (1.686), Hitpoints (0.801) | 35.5 | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | Attack (1.948), Hitpoints (0.648) | 29.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Block | Defence (4.156), Hitpoints (1.382) | 34 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Block | Defence (4.574), Hitpoints (1.521) | 60.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | Strength (1.398), Hitpoints (0.465) | 19.7 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | Attack (5.051), Hitpoints (1.679) | 75.8 | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | Attack (5.091), Hitpoints (1.693) | 53.9 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | Attack (1.474), Strength (3.438), Hitpoints (1.633) | 63.1 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | Strength (1.594), Hitpoints (0.53) | 20.8 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | Attack (1.478), Strength (3.449), Hitpoints (1.639) | 59.9 | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | Attack (5.44), Hitpoints (1.809) | 67.1 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | Attack (4.13), Hitpoints (1.373) | 47.1 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | Strength (2.788), Hitpoints (0.927) | 31.4 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | Attack (4.093), Hitpoints (1.361) | 42.8 | 0 | Desert Plains |
| Sea Drake | 70 | Stab | Attack (2.855), Hitpoints (0.949) | 21.1 | 0 | Sea Cliffside |
| Spiky Slug | 61 | Powerful | Ranged (2.114), Strength (0.906), Hitpoints (1.004) | 43.1 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | Ranged (1.192), Strength (0.511), Hitpoints (0.566) | 25.1 | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | Ranged (1.786), Hitpoints (0.594) | 26.4 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | Ranged (1.105), Strength (0.473), Hitpoints (0.525) | 23.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | Defence (1.298), Ranged (3.03), Hitpoints (1.439) | 64.9 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | Ranged (1.855), Hitpoints (0.617) | 15.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | Ranged (2.104), Hitpoints (0.7) | 27.9 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | Ranged (1.476), Strength (0.632), Hitpoints (0.701) | 29.6 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | Ranged (2.26), Strength (0.969), Hitpoints (1.074) | 48.4 | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | Defence (0.779), Ranged (1.817), Hitpoints (0.863) | 27.5 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | Ranged (1.94), Strength (0.832), Hitpoints (0.922) | 35.6 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | Defence (0.234), Ranged (0.547), Hitpoints (0.26) | 10.2 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | Ranged (1.915), Strength (0.821), Hitpoints (0.91) | 33.3 | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | Defence (0.873), Ranged (2.038), Hitpoints (0.968) | 35.9 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | Ranged (1.582), Strength (0.678), Hitpoints (0.751) | 25.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | Ranged (3.485), Strength (1.493), Hitpoints (1.655) | 56 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | Ranged (1.552), Strength (0.665), Hitpoints (0.737) | 23.2 | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | Ranged (1.04), Strength (0.446), Hitpoints (0.494) | 11 | 0 | Sea Cliffside |
| Spiky Slug | 61 | Empowered | Magic (1.3), Hitpoints (0.432) | 18.6 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | Magic (2.099), Hitpoints (0.698) | 31 | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | Magic (0.681), Hitpoints (0.226) | 10 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | Defence (0.149), Magic (0.348), Hitpoints (0.165) | 7.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | Magic (1.615), Hitpoints (0.537) | 24.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | Defence (0.981), Magic (2.288), Hitpoints (1.087) | 26.8 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | Defence (1.099), Magic (2.564), Hitpoints (1.218) | 48.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | Magic (0.702), Hitpoints (0.234) | 9.9 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | Defence (1.285), Magic (2.999), Hitpoints (1.425) | 64.3 | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | Magic (0.873), Hitpoints (0.29) | 9.2 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | Magic (0.934), Hitpoints (0.311) | 12 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | Magic (0.231), Hitpoints (0.077) | 3 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | Magic (0.925), Hitpoints (0.307) | 11.2 | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | Magic (1.014), Hitpoints (0.337) | 12.5 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | Defence (0.942), Magic (2.199), Hitpoints (1.044) | 35.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | Magic (1.476), Hitpoints (0.491) | 16.6 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | Defence (0.915), Magic (2.135), Hitpoints (1.014) | 31.9 | 0 | Desert Plains |
| Sea Drake | 70 | Focused | Defence (0.636), Magic (1.485), Hitpoints (0.705) | 15.7 | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon Spear, Dragon Scimitar, Dragon Mallet, Dragon 2H Sword |
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Raptor Bow + Dragon Arrows, Dragon 2H Crossbow + Diamond Bolts |
| Magic | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Phantom Staff, Phantom Wand |

63 dòng: quái lv 71–80 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Crush | Strength (1.147), Hitpoints (0.382) | 13.2 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | Strength (5.673), Hitpoints (1.886) | 61.5 | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | Strength (3.766), Hitpoints (1.252) | 38.5 | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | Attack (1.644), Strength (3.837), Hitpoints (1.822) | 53 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | Strength (3.645), Hitpoints (1.212) | 33.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | Strength (5.076), Hitpoints (1.688) | 50.2 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | Strength (3.514), Hitpoints (1.168) | 25.3 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | Strength (0.351), Hitpoints (0.117) | 1.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | Attack (1.728), Hitpoints (0.574) | 15.7 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | Strength (2.281), Hitpoints (0.758) | 5.5 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | Attack (5.851), Hitpoints (1.946) | 40.5 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | Attack (1.754), Strength (4.093), Hitpoints (1.944) | 65.8 | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | Attack (0.787), Hitpoints (0.262) | 7.6 | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | Strength (1.898), Hitpoints (0.631) | 14.8 | 0.01 | Windy Plains |
| Baby Wurm | 79 | Crush | Strength (0.131), Hitpoints (0.043) | 0.5 | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Stab | Attack (0.913), Hitpoints (0.304) | 9.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Block | Defence (4.482), Hitpoints (1.49) | 45.3 | 0 | Dreary Barrens |
| Vampire | 79 | Block | Defence (5.496), Hitpoints (1.827) | 56.2 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | Attack (1.418), Hitpoints (0.471) | 8.5 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | Attack (1.564), Strength (3.65), Hitpoints (1.734) | 31.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Block | Defence (7.262), Hitpoints (2.415) | 43.6 | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Long-Range | Defence (0.221), Ranged (0.517), Hitpoints (0.245) | 8.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | Ranged (3.029), Strength (1.298), Hitpoints (1.439) | 46.9 | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | Ranged (4.372), Strength (1.874), Hitpoints (2.077) | 63.9 | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | Ranged (3.703), Hitpoints (1.231) | 35.8 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | Ranged (4.315), Strength (1.849), Hitpoints (2.05) | 56.6 | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | Ranged (2.459), Strength (1.054), Hitpoints (1.168) | 34.7 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | Ranged (4.283), Strength (1.836), Hitpoints (2.035) | 44.1 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | Defence (0.041), Ranged (0.095), Hitpoints (0.045) | 0.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | Defence (1.21), Ranged (2.822), Hitpoints (1.341) | 36.6 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | Ranged (3.386), Strength (1.451), Hitpoints (1.608) | 11.6 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | Defence (0.86), Ranged (2.006), Hitpoints (0.953) | 19.8 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | Defence (1.363), Ranged (3.18), Hitpoints (1.511) | 51.1 | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | Defence (0.478), Ranged (1.116), Hitpoints (0.53) | 15.4 | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | Ranged (4.29), Strength (1.839), Hitpoints (2.038) | 48 | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | Defence (0.004), Ranged (0.01), Hitpoints (0.005) | 0.1 | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | Defence (0.534), Ranged (1.246), Hitpoints (0.592) | 17.8 | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | Ranged (2.285), Strength (0.979), Hitpoints (1.085) | 33 | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | Ranged (2.358), Hitpoints (0.784) | 24.1 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | Defence (1.023), Ranged (2.386), Hitpoints (1.133) | 20.4 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | Ranged (1.883), Strength (0.807), Hitpoints (0.894) | 16.1 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | Ranged (1.997), Strength (0.856), Hitpoints (0.948) | 17.1 | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Empowered | Magic (2.086), Hitpoints (0.693) | 24.1 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | Magic (5.231), Hitpoints (1.739) | 56.7 | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | Magic (1.995), Hitpoints (0.663) | 20.4 | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | Magic (5.054), Hitpoints (1.681) | 48.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | Magic (1.929), Hitpoints (0.641) | 17.7 | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | Magic (4.862), Hitpoints (1.617) | 48.1 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | Magic (1.837), Hitpoints (0.611) | 13.2 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | Magic (0.829), Hitpoints (0.276) | 3.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | Magic (1.331), Hitpoints (0.443) | 12.1 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | Magic (1.157), Hitpoints (0.385) | 2.8 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | Magic (0.922), Hitpoints (0.307) | 6.4 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | Magic (0.754), Hitpoints (0.251) | 8.5 | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | Magic (0.523), Hitpoints (0.174) | 5.1 | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | Magic (0.994), Hitpoints (0.33) | 7.8 | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | Magic (0.446), Hitpoints (0.148) | 1.8 | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | Magic (0.614), Hitpoints (0.204) | 6.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | Magic (0.87), Hitpoints (0.289) | 8.8 | 0 | Dreary Barrens |
| Vampire | 79 | Focused | Defence (1.23), Magic (2.871), Hitpoints (1.364) | 42 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | Magic (1.108), Hitpoints (0.368) | 6.7 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | Magic (0.726), Hitpoints (0.241) | 4.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | Magic (3.975), Hitpoints (1.322) | 23.9 | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword |
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Griffin 2H Crossbow + Jadestone Bolts |
| Magic | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Staff, Spectre Wand |

69 dòng: quái lv 81–90 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Dreadspine | 81 | Slash | Attack (1.727), Strength (4.03), Hitpoints (1.914) | 56.3 | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | Attack (0.406), Strength (0.948), Hitpoints (0.45) | 8.1 | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | Attack (1.715), Strength (4.002), Hitpoints (1.901) | 41.2 | 0 | Windy Plains |
| Elder Vampire | 82 | Block | Defence (6.917), Hitpoints (2.3) | 51.9 | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | Attack (0.497), Strength (1.16), Hitpoints (0.551) | 11.9 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | Attack (1.891), Strength (4.412), Hitpoints (2.096) | 40.5 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | Attack (2.206), Hitpoints (0.734) | 5.5 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | Attack (0.366), Strength (0.855), Hitpoints (0.406) | 4 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | Strength (2.041), Hitpoints (0.679) | 19.1 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | Attack (0.488), Strength (1.139), Hitpoints (0.541) | 10.5 | 0 | Windy Plains |
| Black Dragon | 85 | Slash | Attack (2.001), Strength (4.669), Hitpoints (2.218) | 40.6 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | Attack (1.887), Strength (4.402), Hitpoints (2.091) | 37 | 0 | Windy Plains |
| Blood Imp | 86 | Block | Defence (5.625), Hitpoints (1.87) | 34.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | Strength (3.485), Hitpoints (1.159) | 20.2 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | Attack (1.743), Strength (4.067), Hitpoints (1.932) | 31.7 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | Attack (5.222), Hitpoints (1.736) | 27.6 | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | Attack (1.877), Strength (4.38), Hitpoints (2.081) | 32.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | Attack (5.039), Hitpoints (1.676) | 23.3 | 0 | Bloodlands |
| Drowned Crewman | 89 | Stab | Attack (5.795), Hitpoints (1.927) | 33.2 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | Attack (2.072), Strength (4.836), Hitpoints (2.297) | 31.9 | 0 | Bloodlands |
| Blood Summoner | 90 | Crush | Strength (3.176), Hitpoints (1.056) | 14.7 | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Slash | Attack (2.196), Strength (5.123), Hitpoints (2.434) | 40.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | Attack (1.694), Strength (3.953), Hitpoints (1.877) | 7.7 | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Long-Range | Defence (1.097), Ranged (2.56), Hitpoints (1.216) | 35.8 | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | Ranged (2.761), Hitpoints (0.918) | 16.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | Defence (2.236), Ranged (5.218), Hitpoints (2.478) | 53.7 | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | Ranged (3.876), Hitpoints (1.289) | 29.1 | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | Defence (0.28), Ranged (0.653), Hitpoints (0.31) | 6.7 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | Ranged (4.094), Hitpoints (1.361) | 26.3 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | Ranged (1.171), Strength (0.502), Hitpoints (0.556) | 4.2 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | Ranged (2.533), Hitpoints (0.842) | 8.3 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | Ranged (1.96), Strength (0.84), Hitpoints (0.931) | 26.2 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | Defence (1.921), Ranged (4.481), Hitpoints (2.128) | 41.1 | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | Defence (0.974), Ranged (2.273), Hitpoints (1.08) | 19.7 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | Ranged (5.182), Strength (2.221), Hitpoints (2.461) | 43.5 | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | Ranged (2.657), Hitpoints (0.883) | 16.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | Ranged (4.461), Strength (1.912), Hitpoints (2.119) | 37 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | Ranged (3.654), Hitpoints (1.215) | 19.9 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | Ranged (2.04), Strength (0.874), Hitpoints (0.969) | 15.4 | 0 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | Defence (0.884), Ranged (2.062), Hitpoints (0.979) | 15.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | Ranged (1.93), Strength (0.827), Hitpoints (0.917) | 12.7 | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | Ranged (2.417), Strength (1.036), Hitpoints (1.148) | 19.8 | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | Ranged (2.174), Strength (0.932), Hitpoints (1.033) | 14.3 | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | Ranged (4.168), Strength (1.786), Hitpoints (1.98) | 27.5 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | Ranged (2.818), Hitpoints (0.937) | 15.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | Defence (0.755), Ranged (1.761), Hitpoints (0.837) | 3.4 | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Empowered | Magic (1.488), Hitpoints (0.495) | 14.6 | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | Magic (1.095), Hitpoints (0.364) | 6.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | Magic (1.611), Hitpoints (0.535) | 11.6 | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | Defence (1.744), Magic (4.069), Hitpoints (1.933) | 43.6 | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | Magic (2.201), Hitpoints (0.732) | 15.8 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | Magic (5.998), Hitpoints (1.994) | 38.6 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | Defence (0.721), Magic (1.681), Hitpoints (0.799) | 6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | Magic (0.99), Hitpoints (0.329) | 3.2 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | Magic (1.148), Hitpoints (0.382) | 10.8 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | Magic (1.515), Hitpoints (0.504) | 9.7 | 0 | Windy Plains |
| Black Dragon | 85 | Empowered | Magic (1.24), Hitpoints (0.412) | 7.5 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | Magic (1.304), Hitpoints (0.434) | 7.7 | 0 | Windy Plains |
| Blood Imp | 86 | Focused | Defence (1.313), Magic (3.064), Hitpoints (1.455) | 26.6 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | Magic (1.867), Hitpoints (0.621) | 10.8 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | Magic (5.738), Hitpoints (1.908) | 31.3 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | Defence (1.209), Magic (2.821), Hitpoints (1.34) | 21.3 | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | Magic (1.128), Hitpoints (0.375) | 5.8 | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | Defence (1.219), Magic (2.845), Hitpoints (1.351) | 18.8 | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | Defence (1.495), Magic (3.488), Hitpoints (1.657) | 28.6 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | Magic (0.945), Hitpoints (0.314) | 4.4 | 0.04 | Bloodlands |
| Blood Summoner | 90 | Empowered | Magic (1.689), Hitpoints (0.562) | 7.8 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | Magic (1.22), Hitpoints (0.406) | 6.8 | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | Magic (0.934), Hitpoints (0.311) | 1.3 | 0.04 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword, Storm Fang 2H Sword |
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Storm Lynx 2H Crossbow + Jadestone Bolts |
| Magic | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Storm Elemental Staff, Spectre Wand |

78 dòng: quái lv 91–99 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Slash | Attack (0.826), Strength (1.928), Hitpoints (0.916) | 14.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | Attack (6.356), Hitpoints (2.114) | 34 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | Strength (5.726), Hitpoints (1.904) | 13.9 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | Strength (6.683), Hitpoints (2.222) | 34.4 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | Attack (2.299), Strength (5.363), Hitpoints (2.548) | 46.6 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | Attack (0.002), Strength (0.004), Hitpoints (0.002) | 0 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | Attack (0.584), Strength (1.361), Hitpoints (0.647) | 10.6 | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | Attack (2.072), Strength (4.834), Hitpoints (2.296) | 14.8 | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | Attack (0.657), Strength (1.533), Hitpoints (0.728) | 12.6 | 0 | Storm Valley |
| Storm Fang | 92 | Block | Defence (6.709), Hitpoints (2.231) | 40.8 | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | Attack (2.066), Strength (4.821), Hitpoints (2.29) | 44.3 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | Attack (2.276), Strength (5.31), Hitpoints (2.522) | 43.8 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | Attack (1.832), Strength (4.275), Hitpoints (2.03) | 36.2 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | Attack (5.63), Hitpoints (1.872) | 34.9 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | Attack (1.257), Strength (2.933), Hitpoints (1.393) | 30.2 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | Attack (0.445), Strength (1.037), Hitpoints (0.493) | 10.4 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | Attack (0.638), Strength (1.488), Hitpoints (0.707) | 12 | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | Attack (1.813), Strength (4.231), Hitpoints (2.01) | 21.3 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | Attack (0.671), Strength (1.565), Hitpoints (0.744) | 15.1 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | Attack (0.901), Strength (2.103), Hitpoints (0.999) | 19.9 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | Attack (0.288), Strength (0.672), Hitpoints (0.319) | 5.8 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | Attack (5.402), Hitpoints (1.796) | 19.7 | 0 | Drowned Abyss |
| Drowned One | 95 | Crush | Strength (3.342), Hitpoints (1.111) | 14.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | Attack (2.212), Strength (5.162), Hitpoints (2.452) | 30.9 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | Strength (3.346), Hitpoints (1.113) | 11.6 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | Attack (0.512), Strength (1.196), Hitpoints (0.568) | 0.8 | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Long-Range | Defence (1.748), Ranged (4.078), Hitpoints (1.937) | 31.2 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | Ranged (2.822), Strength (1.21), Hitpoints (1.341) | 21.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | Ranged (4.491), Strength (1.925), Hitpoints (2.133) | 15.6 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | Ranged (3.312), Strength (1.419), Hitpoints (1.573) | 24.3 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | Ranged (2.561), Strength (1.098), Hitpoints (1.217) | 22.2 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | Ranged (0), Strength (0), Hitpoints (0) | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | Defence (0.271), Ranged (0.633), Hitpoints (0.301) | 4.9 | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | Defence (1.025), Ranged (2.392), Hitpoints (1.136) | 7.3 | 0 | Storm Valley |
| Storm Elemental | 92 | Long-Range | Defence (1.439), Ranged (3.358), Hitpoints (1.595) | 27.7 | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | Ranged (2.781), Hitpoints (0.925) | 16.9 | 0 | Storm Valley |
| Storm Lynx | 92 | Long-Range | Defence (1.06), Ranged (2.473), Hitpoints (1.175) | 22.7 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | Defence (0.789), Ranged (1.842), Hitpoints (0.875) | 15.2 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | Ranged (3.844), Hitpoints (1.278) | 22.8 | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | Ranged (2.305), Strength (0.988), Hitpoints (1.095) | 20.4 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | Defence (0.905), Ranged (2.112), Hitpoints (1.003) | 21.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | Defence (1.047), Ranged (2.442), Hitpoints (1.16) | 24.5 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | Defence (1.373), Ranged (3.204), Hitpoints (1.522) | 25.9 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | Ranged (3.682), Hitpoints (1.224) | 13 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | Defence (0.455), Ranged (1.062), Hitpoints (0.504) | 10.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | Ranged (1.483), Strength (0.636), Hitpoints (0.705) | 14 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | Defence (0.814), Ranged (1.899), Hitpoints (0.902) | 16.5 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | Ranged (2.233), Strength (0.957), Hitpoints (1.061) | 11.6 | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | Ranged (4.62), Strength (1.98), Hitpoints (2.195) | 28.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | Defence (0.762), Ranged (1.778), Hitpoints (0.845) | 10.6 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | Ranged (4.67), Strength (2.002), Hitpoints (2.218) | 23.1 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | Defence (1.167), Ranged (2.723), Hitpoints (1.293) | 1.8 | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Empowered | Magic (2.574), Hitpoints (0.856) | 13.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | Defence (1.716), Magic (4.004), Hitpoints (1.902) | 30.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | Magic (1.993), Hitpoints (0.662) | 4.8 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | Magic (7.916), Hitpoints (2.632) | 40.7 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | Magic (1.351), Hitpoints (0.449) | 8.2 | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | Magic (0.202), Hitpoints (0.067) | 0.1 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | Magic (1.957), Hitpoints (0.651) | 10.7 | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | Magic (1.456), Hitpoints (0.484) | 3.1 | 0 | Storm Valley |
| Storm Elemental | 92 | Empowered | Magic (2.057), Hitpoints (0.684) | 11.9 | 0 | Storm Valley |
| Storm Fang | 92 | Focused | Defence (1.443), Magic (3.368), Hitpoints (1.6) | 29.3 | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | Magic (1.523), Hitpoints (0.506) | 9.8 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | Magic (1.33), Hitpoints (0.442) | 7.7 | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | Magic (7.072), Hitpoints (2.352) | 41.9 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | Defence (1.248), Magic (2.911), Hitpoints (1.383) | 25.8 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | Magic (1.35), Hitpoints (0.449) | 9.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | Magic (1.695), Hitpoints (0.564) | 11.9 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | Magic (1.96), Hitpoints (0.652) | 11.1 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | Magic (6.958), Hitpoints (2.314) | 24.6 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | Magic (3.292), Hitpoints (1.095) | 22.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | Magic (0.728), Hitpoints (0.242) | 4.8 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | Magic (1.217), Hitpoints (0.405) | 7.4 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | Defence (1.351), Magic (3.153), Hitpoints (1.498) | 16.4 | 0 | Drowned Abyss |
| Drowned One | 95 | Empowered | Magic (2.148), Hitpoints (0.714) | 9.2 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | Magic (1.275), Hitpoints (0.424) | 5.3 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | Magic (2.142), Hitpoints (0.712) | 7.4 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | Magic (1.601), Hitpoints (0.532) | 0.8 | 0 | Kraken's Domain (dungeon) |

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
