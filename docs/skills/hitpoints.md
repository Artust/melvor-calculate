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

**Ước tính** (data không có bảng XP cho combat): mô phỏng từng trận, mỗi quái × stance × mốc level. Base rate: không prayer, potion, modifier. Con số chính = P50 (mô hình với trung vị từng giả định); khoảng P40–P60 / P10–P90 từ 300 mẫu giả định. P50 không phải trung vị kết quả nên có thể lệch nhẹ ra ngoài P40–P60; quái có Armour thì khoảng rất rộng vì cách tính armour chưa rõ (50/50). Giả định ở cuối mục.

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

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Golbin | 1 | Block | 0.203 | 0.198 – 0.223 | 0.165 – 0.288 | Defence (0.61), Hitpoints (0.203) | 274.7 | 0 | Golbin Forest |
| Golbin Scout | 1 | Block | 0.202 | 0.198 – 0.222 | 0.164 – 0.291 | Defence (0.609), Hitpoints (0.202) | 273.9 | 0 | Golbin Forest |
| Golbin | 1 | Accurate | 0.155 | 0.153 – 0.168 | 0.129 – 0.208 | Ranged (0.468), Hitpoints (0.155) | 210.4 | 0 | Golbin Forest |
| Golbin Scout | 1 | Accurate | 0.151 | 0.149 – 0.164 | 0.125 – 0.211 | Ranged (0.454), Hitpoints (0.151) | 204.2 | 0 | Golbin Forest |
| Golbin | 1 | Focused | 0.208 | 0.203 – 0.228 | 0.168 – 0.287 | Defence (0.187), Magic (0.437), Hitpoints (0.208) | 281 | 0 | Golbin Forest |
| Golbin Scout | 1 | Focused | 0.125 | 0.123 – 0.135 | 0.104 – 0.168 | Defence (0.113), Magic (0.263), Hitpoints (0.125) | 169.3 | 0 | Golbin Forest |

### Mốc 10 (quái lv 2–10)

Đồ mốc 10 (mọi skill combat = 10; Hitpoints ≥ 10). Food: Sardine (53 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Copper Helmet, Copper Platebody, Copper Platelegs, Copper Boots, Copper Gloves, Copper Shield | Copper Dagger, Copper 2H Sword, Copper Mallet |
| Ranged | Leather Cowl, Leather Body, Leather Chaps, Leather Boots, Leather Vambraces | Oak Bow + Copper Arrows |
| Magic | Basic Wizard Hat, Basic Wizard Robe, Basic Wizard Bottoms, Basic Wizard Boots | Water Wand |

15 dòng: quái lv 2–10 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Mind Golbin | 2 | Block | 0.243 | 0.236 – 0.272 | 0.196 – 0.422 | Defence (0.73), Hitpoints (0.243) | 328.5 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Block | 0.395 | 0.387 – 0.433 | 0.321 – 0.551 | Defence (1.189), Hitpoints (0.395) | 267.6 | 0 | Golbin Forest |
| Evil Plant | 5 | Crush | 0.417 | 0.407 – 0.458 | 0.337 – 0.595 | Strength (1.253), Hitpoints (0.417) | 282 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Slash | 0.389 | 0.383 – 0.422 | 0.322 – 0.542 | Attack (0.351), Strength (0.818), Hitpoints (0.389) | 210.4 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Crush | 0.35 | 0.345 – 0.375 | 0.293 – 0.456 | Strength (1.053), Hitpoints (0.35) | 157.9 | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Long-Range | 0.261 | 0.253 – 0.295 | 0.206 – 0.409 | Defence (0.236), Ranged (0.55), Hitpoints (0.261) | 353.6 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Accurate | 0.291 | 0.286 – 0.313 | 0.242 – 0.378 | Ranged (0.874), Hitpoints (0.291) | 196.7 | 0 | Golbin Forest |
| Evil Plant | 5 | Accurate | 0.317 | 0.311 – 0.34 | 0.262 – 0.408 | Ranged (0.952), Hitpoints (0.317) | 214.2 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Accurate | 0.312 | 0.307 – 0.331 | 0.26 – 0.386 | Ranged (0.938), Hitpoints (0.312) | 168.9 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Accurate | 0.345 | 0.34 – 0.367 | 0.289 – 0.429 | Ranged (1.039), Hitpoints (0.345) | 155.9 | 0 | Corrupted Farmlands |
| Mind Golbin | 2 | Empowered | 0.21 | 0.205 – 0.232 | 0.17 – 0.303 | Magic (0.632), Hitpoints (0.21) | 284.3 | 0 | Golbin Forest |
| Golbin Ambusher | 4 | Focused | 0.286 | 0.28 – 0.306 | 0.238 – 0.361 | Defence (0.258), Magic (0.601), Hitpoints (0.286) | 193.2 | 0 | Golbin Forest |
| Evil Plant | 5 | Focused | 0.177 | 0.175 – 0.187 | 0.147 – 0.214 | Defence (0.16), Magic (0.372), Hitpoints (0.177) | 119.6 | 0 | Corrupted Farmlands |
| Giant Chicken | 7 | Empowered | 0.28 | 0.275 – 0.297 | 0.233 – 0.341 | Magic (0.842), Hitpoints (0.28) | 151.5 | 0 | Corrupted Farmlands |
| Magic Cow | 9 | Empowered | 0.147 | 0.145 – 0.155 | 0.122 – 0.175 | Magic (0.442), Hitpoints (0.147) | 66.2 | 0 | Corrupted Farmlands |

### Mốc 20 (quái lv 11–20)

Đồ mốc 20 (mọi skill combat = 20; Hitpoints ≥ 10). Food: Perch (99 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Iron Helmet, Iron Platebody, Iron Platelegs, Iron Boots, Iron Gloves, Iron Shield | Iron Dagger, Iron 2H Sword, Iron Mallet |
| Ranged | Hard Leather Cowl, Hard Leather Body, Hard Leather Chaps, Hard Leather Boots, Hard Leather Vambraces | Willow Bow + Iron Arrows, Iron 2H Crossbow + Topaz Bolts |
| Magic | Adept Wizard Hat, Adept Wizard Robe, Adept Wizard Bottoms, Adept Wizard Boots | Air Staff, Water Battlewand |

18 dòng: quái lv 11–20 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Green Slime | 12 | Crush | 0.501 | 0.49 – 0.55 | 0.407 – 0.709 | Strength (1.508), Hitpoints (0.501) | 271.5 | 0 | Slime Forest |
| Hobgolbin | 12 | Slash | 0.561 | 0.552 – 0.607 | 0.463 – 0.754 | Attack (0.506), Strength (1.181), Hitpoints (0.561) | 217 | 0 | Golbin Forest |
| Red Slime | 14 | Block | 0.538 | 0.529 – 0.585 | 0.441 – 0.762 | Defence (1.619), Hitpoints (0.538) | 242.8 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Slash | 0.526 | 0.517 – 0.549 | 0.434 – 0.619 | Attack (0.475), Strength (1.108), Hitpoints (0.526) | 89 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Stab | 0.53 | 0.52 – 0.563 | 0.441 – 0.653 | Attack (1.593), Hitpoints (0.53) | 179.2 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Crush | 0.405 | 0.4 – 0.435 | 0.339 – 0.536 | Strength (1.218), Hitpoints (0.405) | 156.7 | 0 | Slime Forest |
| Green Slime | 12 | Powerful | 0.348 | 0.343 – 0.376 | 0.29 – 0.478 | Ranged (0.734), Strength (0.314), Hitpoints (0.348) | 188.6 | 0 | Slime Forest |
| Hobgolbin | 12 | Accurate | 0.45 | 0.442 – 0.479 | 0.376 – 0.556 | Ranged (1.353), Hitpoints (0.45) | 173.9 | 0 | Golbin Forest |
| Red Slime | 14 | Accurate | 0.35 | 0.345 – 0.375 | 0.292 – 0.462 | Ranged (1.051), Hitpoints (0.35) | 157.7 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Accurate | 0.378 | 0.373 – 0.394 | 0.314 – 0.441 | Ranged (1.138), Hitpoints (0.378) | 64 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Powerful | 0.373 | 0.37 – 0.397 | 0.311 – 0.46 | Ranged (0.786), Strength (0.337), Hitpoints (0.373) | 126.3 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Powerful | 0.431 | 0.425 – 0.463 | 0.359 – 0.569 | Ranged (0.907), Strength (0.389), Hitpoints (0.431) | 166.6 | 0 | Slime Forest |
| Green Slime | 12 | Empowered | 0.503 | 0.492 – 0.552 | 0.408 – 0.715 | Magic (1.513), Hitpoints (0.503) | 272.4 | 0 | Slime Forest |
| Hobgolbin | 12 | Empowered | 0.532 | 0.524 – 0.573 | 0.441 – 0.699 | Magic (1.599), Hitpoints (0.532) | 205.6 | 0 | Golbin Forest |
| Red Slime | 14 | Focused | 0.164 | 0.163 – 0.174 | 0.136 – 0.202 | Defence (0.148), Magic (0.346), Hitpoints (0.164) | 74.1 | 0 | Slime Forest |
| Ghelbak, the Hob Chief | 15 | Empowered | 0.484 | 0.476 – 0.505 | 0.4 – 0.569 | Magic (1.456), Hitpoints (0.484) | 81.9 | 0 | Hobgolbin Camp (dungeon) |
| Scarecrow | 15 | Focused | 0.528 | 0.519 – 0.565 | 0.44 – 0.661 | Defence (0.477), Magic (1.112), Hitpoints (0.528) | 178.8 | 0 | Corrupted Farmlands |
| Blue Slime | 16 | Empowered | 0.24 | 0.239 – 0.256 | 0.199 – 0.305 | Magic (0.721), Hitpoints (0.24) | 92.7 | 0 | Slime Forest |

### Mốc 30 (quái lv 21–30)

Đồ mốc 30 (mọi skill combat = 30; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Steel Helmet, Steel Platebody, Steel Platelegs, Steel Boots, Steel Gloves, Steel Shield | Steel Spear, Steel Mallet, Steel 2H Sword |
| Ranged | Studded Leather Cowl, Studded Leather Body, Studded Leather Chaps, Studded Leather Boots, Studded Leather Vambraces | Maple Bow + Steel Arrows, Steel 2H Crossbow + Sapphire Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Air Battlestaff, Water Battlewand |

27 dòng: quái lv 21–30 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Jack O Lantern | 21 | Stab | 0.475 | 0.47 – 0.501 | 0.394 – 0.582 | Attack (1.429), Hitpoints (0.475) | 98.9 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Stab | 0.777 | 0.764 – 0.838 | 0.644 – 1.006 | Attack (2.338), Hitpoints (0.777) | 210.4 | 0 | Slime Forest |
| Bee | 23 | Stab | 0.762 | 0.751 – 0.813 | 0.634 – 0.96 | Attack (2.291), Hitpoints (0.762) | 147.3 | 0 | Stinging Nest |
| Undead Farmer | 23 | Block | 0.895 | 0.88 – 0.951 | 0.748 – 1.105 | Defence (2.693), Hitpoints (0.895) | 161.6 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Block | 0.685 | 0.673 – 0.736 | 0.57 – 0.885 | Defence (2.06), Hitpoints (0.685) | 185.4 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Stab | 0.251 | 0.248 – 0.263 | 0.207 – 0.293 | Attack (0.755), Hitpoints (0.251) | 22.6 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Slash | 0.683 | 0.675 – 0.721 | 0.566 – 0.824 | Attack (0.617), Strength (1.439), Hitpoints (0.683) | 97.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Crush | 0.453 | 0.449 – 0.48 | 0.377 – 0.547 | Strength (1.364), Hitpoints (0.453) | 68.2 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Crush | 0.423 | 0.419 – 0.45 | 0.351 – 0.525 | Strength (1.272), Hitpoints (0.423) | 81.8 | 0 | Slime Forest |
| Jack O Lantern | 21 | Long-Range | 0.676 | 0.665 – 0.718 | 0.562 – 0.829 | Defence (0.61), Ranged (1.422), Hitpoints (0.676) | 140.7 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Long-Range | 0.503 | 0.497 – 0.535 | 0.418 – 0.619 | Defence (0.454), Ranged (1.06), Hitpoints (0.503) | 136.3 | 0 | Slime Forest |
| Bee | 23 | Accurate | 0.349 | 0.346 – 0.37 | 0.29 – 0.42 | Ranged (1.05), Hitpoints (0.349) | 67.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Accurate | 0.64 | 0.628 – 0.672 | 0.528 – 0.757 | Ranged (1.924), Hitpoints (0.64) | 115.5 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Accurate | 0.417 | 0.412 – 0.441 | 0.347 – 0.509 | Ranged (1.254), Hitpoints (0.417) | 112.9 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Long-Range | 0.467 | 0.461 – 0.487 | 0.384 – 0.542 | Defence (0.421), Ranged (0.983), Hitpoints (0.467) | 42.1 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Powerful | 0.311 | 0.31 – 0.33 | 0.258 – 0.371 | Ranged (0.655), Strength (0.281), Hitpoints (0.311) | 44.3 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Powerful | 0.612 | 0.603 – 0.647 | 0.506 – 0.74 | Ranged (1.288), Strength (0.552), Hitpoints (0.612) | 92 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Powerful | 0.568 | 0.562 – 0.603 | 0.471 – 0.708 | Ranged (1.195), Strength (0.512), Hitpoints (0.568) | 109.7 | 0 | Slime Forest |
| Jack O Lantern | 21 | Empowered | 0.367 | 0.364 – 0.388 | 0.305 – 0.449 | Magic (1.105), Hitpoints (0.367) | 76.5 | 0 | Corrupted Farmlands |
| Black Slime | 22 | Empowered | 0.244 | 0.242 – 0.26 | 0.203 – 0.302 | Magic (0.735), Hitpoints (0.244) | 66.1 | 0 | Slime Forest |
| Bee | 23 | Empowered | 0.163 | 0.163 – 0.174 | 0.135 – 0.197 | Magic (0.491), Hitpoints (0.163) | 31.5 | 0 | Stinging Nest |
| Undead Farmer | 23 | Focused | 0.853 | 0.837 – 0.904 | 0.71 – 1.033 | Defence (0.769), Magic (1.795), Hitpoints (0.853) | 153.9 | 0 | Harvest Farm (dungeon) |
| Mangrove Strider | 26 | Focused | 0.597 | 0.587 – 0.634 | 0.498 – 0.741 | Defence (0.538), Magic (1.256), Hitpoints (0.597) | 161.5 | 0 | Green Mangroves |
| Morgis, the Grave Corruptor | 26 | Empowered | 0.188 | 0.185 – 0.196 | 0.153 – 0.219 | Magic (0.565), Hitpoints (0.188) | 16.9 | 0 | Harvest Farm (dungeon) |
| Giant Bee | 27 | Empowered | 0.123 | 0.123 – 0.13 | 0.102 – 0.147 | Magic (0.37), Hitpoints (0.123) | 17.5 | 0 | Stinging Nest |
| Bog Bloomer | 28 | Empowered | 0.272 | 0.271 – 0.289 | 0.226 – 0.326 | Magic (0.819), Hitpoints (0.272) | 41 | 0 | Toxic Bog |
| Rainbow Slime | 28 | Empowered | 0.26 | 0.259 – 0.276 | 0.218 – 0.317 | Magic (0.783), Hitpoints (0.26) | 50.4 | 0 | Slime Forest |

### Mốc 40 (quái lv 31–40)

Đồ mốc 40 (mọi skill combat = 40; Hitpoints ≥ 10). Food: Strawberry Cake (286 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Mithril Helmet, Mithril Platebody, Mithril Platelegs, Mithril Boots, Mithril Gloves, Mithril Shield | Mithril Spear, Mithril Mallet, Mithril 2H Sword |
| Ranged | Chainmail Cowl, Chainmail Body, Chainmail Chaps, Chainmail Boots, Chainmail Vambraces | Yew Bow + Mithril Arrows, Mithril 2H Crossbow + Ruby Bolts |
| Magic | Water Wizard Hat, Water Wizard Robe, Water Wizard Bottoms, Water Wizard Boots | Water Battlestaff, Mystic Water Wand |

27 dòng: quái lv 31–40 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Bug Swarm | 32 | Slash | 0.844 | 0.83 – 0.908 | 0.702 – 1.127 | Attack (0.762), Strength (1.777), Hitpoints (0.844) | 190.4 | 0 | Green Mangroves |
| Giant Hornet | 33 | Stab | 1.077 | 1.062 – 1.141 | 0.895 – 1.299 | Attack (3.239), Hitpoints (1.077) | 126.7 | 0 | Stinging Nest |
| Carrion Crow | 36 | Stab | 1.03 | 1.017 – 1.09 | 0.856 – 1.243 | Attack (3.098), Hitpoints (1.03) | 116.2 | 0 | Toxic Bog |
| Creeper Vines | 36 | Crush | 0.577 | 0.577 – 0.616 | 0.48 – 0.738 | Strength (1.736), Hitpoints (0.577) | 111.6 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Block | 0.96 | 0.948 – 1.012 | 0.796 – 1.162 | Defence (2.886), Hitpoints (0.96) | 103.9 | 0 | Murkwoods |
| Treant | 36 | Crush | 0.4 | 0.441 – 1.008 | 0.359 – 1.33 | Strength (1.204), Hitpoints (0.4) | 43.3 | 0 | Misty Thicket |
| Angry Wasp | 38 | Block | 0.871 | 0.857 – 0.911 | 0.718 – 1.032 | Defence (2.618), Hitpoints (0.871) | 87.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Crush | 0.902 | 0.887 – 0.947 | 0.748 – 1.076 | Strength (2.712), Hitpoints (0.902) | 106.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Crush | 1.34 | 1.316 – 1.399 | 1.107 – 1.569 | Strength (4.031), Hitpoints (1.34) | 120.9 | 0 | Silted Oasis |
| Bug Swarm | 32 | Powerful | 0.464 | 0.463 – 0.497 | 0.385 – 0.61 | Ranged (0.977), Strength (0.419), Hitpoints (0.464) | 104.7 | 0 | Green Mangroves |
| Giant Hornet | 33 | Long-Range | 0.574 | 0.567 – 0.605 | 0.475 – 0.68 | Defence (0.517), Ranged (1.208), Hitpoints (0.574) | 67.5 | 0 | Stinging Nest |
| Carrion Crow | 36 | Accurate | 0.455 | 0.451 – 0.478 | 0.378 – 0.536 | Ranged (1.369), Hitpoints (0.455) | 51.3 | 0 | Toxic Bog |
| Creeper Vines | 36 | Powerful | 0.777 | 0.767 – 0.831 | 0.648 – 0.991 | Ranged (1.636), Strength (0.701), Hitpoints (0.777) | 150.3 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Accurate | 0.521 | 0.516 – 0.546 | 0.434 – 0.613 | Ranged (1.568), Hitpoints (0.521) | 56.5 | 0 | Murkwoods |
| Treant | 36 | Powerful | 0.145 | 0.161 – 0.646 | 0.13 – 0.834 | Ranged (0.305), Strength (0.131), Hitpoints (0.145) | 15.7 | 0 | Misty Thicket |
| Angry Wasp | 38 | Accurate | 0.415 | 0.412 – 0.437 | 0.344 – 0.487 | Ranged (1.25), Hitpoints (0.415) | 41.6 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Powerful | 0.533 | 0.528 – 0.565 | 0.443 – 0.636 | Ranged (1.122), Strength (0.481), Hitpoints (0.533) | 62.7 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Long-Range | 0.905 | 0.89 – 0.943 | 0.748 – 1.058 | Defence (0.816), Ranged (1.905), Hitpoints (0.905) | 81.6 | 0 | Silted Oasis |
| Bug Swarm | 32 | Focused | 0.187 | 0.187 – 0.2 | 0.156 – 0.232 | Defence (0.169), Magic (0.394), Hitpoints (0.187) | 42.2 | 0 | Green Mangroves |
| Giant Hornet | 33 | Empowered | 0.233 | 0.232 – 0.247 | 0.193 – 0.279 | Magic (0.701), Hitpoints (0.233) | 27.4 | 0 | Stinging Nest |
| Carrion Crow | 36 | Focused | 0.203 | 0.201 – 0.213 | 0.168 – 0.24 | Defence (0.183), Magic (0.427), Hitpoints (0.203) | 22.9 | 0 | Toxic Bog |
| Creeper Vines | 36 | Empowered | 0.348 | 0.346 – 0.372 | 0.289 – 0.46 | Magic (1.046), Hitpoints (0.348) | 67.2 | 0 | Green Mangroves |
| Murkwood Spider | 36 | Focused | 0.902 | 0.888 – 0.947 | 0.744 – 1.074 | Defence (0.814), Magic (1.899), Hitpoints (0.902) | 97.7 | 0 | Murkwoods |
| Treant | 36 | Empowered | 0.099 | 0.111 – 0.4 | 0.089 – 0.525 | Magic (0.299), Hitpoints (0.099) | 10.8 | 0 | Misty Thicket |
| Angry Wasp | 38 | Focused | 0.742 | 0.732 – 0.78 | 0.615 – 0.88 | Defence (0.669), Magic (1.561), Hitpoints (0.742) | 74.3 | 0 | Stinging Nest |
| Mangrove Caterpillar | 40 | Empowered | 0.799 | 0.788 – 0.844 | 0.661 – 0.968 | Magic (2.404), Hitpoints (0.799) | 94.1 | 0 | Green Mangroves |
| Silkback Scarab | 40 | Empowered | 0.652 | 0.646 – 0.689 | 0.543 – 0.775 | Magic (1.961), Hitpoints (0.652) | 58.8 | 0 | Silted Oasis |

### Mốc 50 (quái lv 41–50)

Đồ mốc 50 (mọi skill combat = 50; Hitpoints ≥ 10). Food: Apple Pie (353 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Ironsteel Helmet, Ironsteel Platebody, Ironsteel Platelegs, Ironsteel Boots, Ironsteel Gloves, Ironsteel Spike Shield | Ironsteel Polearm, Adamant Mallet, Adamant 2H Sword |
| Ranged | Elk Leather Cowl, Elk Leather Body, Elk Leather Chaps, Elk Leather Boots, Elk Leather Vambraces | Magic Bow + Sea Griffin Arrow, Adamant 2H Crossbow + Bone Bolts |
| Magic | Dust Wizard Hat, Dust Wizard Robe, Dust Wizard Bottoms, Dust Wizard Boots, Nightreed Mitts | Mystic Water Staff, Mystic Water Wand |

63 dòng: quái lv 41–50 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Will O Wisp | 41 | Crush | 0.327 | 0.345 – 0.386 | 0.283 – 0.924 | Strength (0.982), Hitpoints (0.327) | 29.5 | 0 | Misty Thicket |
| Siltspinner | 42 | Slash | 1.381 | 1.357 – 1.451 | 1.139 – 1.645 | Attack (1.246), Strength (2.908), Hitpoints (1.381) | 116.8 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Stab | 1.151 | 1.134 – 1.215 | 0.955 – 1.386 | Attack (3.463), Hitpoints (1.151) | 103.9 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Crush | 0.809 | 0.799 – 0.854 | 0.669 – 0.971 | Strength (2.432), Hitpoints (0.809) | 81.1 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Slash | 1.308 | 1.289 – 1.39 | 1.086 – 1.59 | Attack (1.18), Strength (2.754), Hitpoints (1.308) | 136.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Block | 1.197 | 1.181 – 1.265 | 0.992 – 1.441 | Defence (3.599), Hitpoints (1.197) | 101.2 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Slash | 1.303 | 1.283 – 1.377 | 1.082 – 1.573 | Attack (1.176), Strength (2.743), Hitpoints (1.303) | 117.6 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Stab | 0.42 | 0.417 – 0.443 | 0.348 – 0.5 | Attack (1.264), Hitpoints (0.42) | 34.5 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Slash | 1.071 | 1.057 – 1.113 | 0.878 – 1.241 | Attack (0.966), Strength (2.255), Hitpoints (1.071) | 35.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Stab | 1.3 | 1.284 – 1.36 | 1.079 – 1.52 | Attack (3.911), Hitpoints (1.3) | 66.4 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Stab | 1.194 | 1.173 – 1.254 | 0.985 – 1.43 | Attack (3.591), Hitpoints (1.194) | 115.4 | 0 | Green Mangroves |
| Sea Griffin | 45 | Stab | 1.323 | 1.306 – 1.397 | 1.096 – 1.594 | Attack (3.978), Hitpoints (1.323) | 99.5 | 0 | Sea Cliffside |
| Spitterfish | 45 | Slash | 0.545 | 0.574 – 0.647 | 0.475 – 1.392 | Attack (0.492), Strength (1.147), Hitpoints (0.545) | 59 | 0 | Crescent Lake |
| Toxic Moth | 45 | Crush | 0.649 | 0.645 – 0.688 | 0.538 – 0.775 | Strength (1.951), Hitpoints (0.649) | 50.2 | 0 | Toxic Bog |
| Oak Treant | 46 | Crush | 0.381 | 0.423 – 1.188 | 0.341 – 1.54 | Strength (1.146), Hitpoints (0.381) | 28.6 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Stab | 1.31 | 1.287 – 1.369 | 1.078 – 1.551 | Attack (3.939), Hitpoints (1.31) | 93.3 | 0 | Murkwoods |
| Silt Scuttler | 47 | Crush | 1.123 | 1.109 – 1.179 | 0.929 – 1.34 | Strength (3.377), Hitpoints (1.123) | 80 | 0 | Silted Oasis |
| Sailfish | 48 | Stab | 0.491 | 0.518 – 0.573 | 0.427 – 1.232 | Attack (1.477), Hitpoints (0.491) | 47.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Slash | 1.165 | 1.149 – 1.221 | 0.965 – 1.371 | Attack (1.051), Strength (2.452), Hitpoints (1.165) | 75 | 0 | Toxic Bog |
| Spirit Stag | 50 | Block | 0.475 | 0.495 – 0.547 | 0.411 – 1.192 | Defence (1.427), Hitpoints (0.475) | 34.7 | 0 | Misty Thicket |
| Wolf | 50 | Stab | 1.137 | 1.119 – 1.188 | 0.938 – 1.336 | Attack (3.42), Hitpoints (1.137) | 85.5 | 0 | Towering Divide |
| Will O Wisp | 41 | Powerful | 0.432 | 0.456 – 0.51 | 0.376 – 1.243 | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 39 | 0 | Misty Thicket |
| Siltspinner | 42 | Powerful | 0.773 | 0.766 – 0.818 | 0.642 – 0.926 | Ranged (1.627), Strength (0.698), Hitpoints (0.773) | 65.4 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Powerful | 0.617 | 0.612 – 0.65 | 0.513 – 0.727 | Ranged (1.299), Strength (0.557), Hitpoints (0.617) | 55.7 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Powerful | 1.074 | 1.063 – 1.135 | 0.892 – 1.312 | Ranged (2.262), Strength (0.969), Hitpoints (1.074) | 107.7 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Powerful | 0.739 | 0.731 – 0.78 | 0.612 – 0.895 | Ranged (1.555), Strength (0.666), Hitpoints (0.739) | 76.9 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Accurate | 0.68 | 0.674 – 0.716 | 0.566 – 0.799 | Ranged (2.044), Hitpoints (0.68) | 57.5 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Powerful | 0.709 | 0.703 – 0.751 | 0.589 – 0.847 | Ranged (1.493), Strength (0.64), Hitpoints (0.709) | 64 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Long-Range | 0.84 | 0.829 – 0.883 | 0.696 – 0.991 | Defence (0.758), Ranged (1.768), Hitpoints (0.84) | 68.9 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Powerful | 0.469 | 0.463 – 0.489 | 0.383 – 0.545 | Ranged (0.988), Strength (0.423), Hitpoints (0.469) | 15.5 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Long-Range | 0.639 | 0.631 – 0.663 | 0.524 – 0.742 | Defence (0.576), Ranged (1.345), Hitpoints (0.639) | 32.6 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Powerful | 0.66 | 0.653 – 0.696 | 0.548 – 0.781 | Ranged (1.389), Strength (0.595), Hitpoints (0.66) | 63.8 | 0 | Green Mangroves |
| Sea Griffin | 45 | Long-Range | 0.741 | 0.734 – 0.776 | 0.617 – 0.87 | Defence (0.669), Ranged (1.56), Hitpoints (0.741) | 55.7 | 0 | Sea Cliffside |
| Spitterfish | 45 | Powerful | 0.306 | 0.323 – 0.359 | 0.266 – 0.77 | Ranged (0.645), Strength (0.276), Hitpoints (0.306) | 33.2 | 0 | Crescent Lake |
| Toxic Moth | 45 | Powerful | 1.019 | 1.006 – 1.069 | 0.843 – 1.21 | Ranged (2.146), Strength (0.919), Hitpoints (1.019) | 78.8 | 0 | Toxic Bog |
| Oak Treant | 46 | Powerful | 0.127 | 0.14 – 0.831 | 0.113 – 1.072 | Ranged (0.266), Strength (0.114), Hitpoints (0.127) | 9.5 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Accurate | 0.587 | 0.58 – 0.614 | 0.485 – 0.684 | Ranged (1.764), Hitpoints (0.587) | 41.8 | 0 | Murkwoods |
| Silt Scuttler | 47 | Powerful | 0.7 | 0.694 – 0.735 | 0.581 – 0.817 | Ranged (1.474), Strength (0.632), Hitpoints (0.7) | 49.9 | 0 | Silted Oasis |
| Sailfish | 48 | Powerful | 0.264 | 0.277 – 0.306 | 0.228 – 0.636 | Ranged (0.555), Strength (0.238), Hitpoints (0.264) | 25.5 | 0 | Crescent Lake |
| Plaguewing | 50 | Powerful | 0.524 | 0.521 – 0.552 | 0.434 – 0.616 | Ranged (1.104), Strength (0.473), Hitpoints (0.524) | 33.8 | 0 | Toxic Bog |
| Spirit Stag | 50 | Accurate | 0.279 | 0.291 – 0.324 | 0.241 – 0.59 | Ranged (0.839), Hitpoints (0.279) | 20.4 | 0 | Misty Thicket |
| Wolf | 50 | Powerful | 0.572 | 0.567 – 0.602 | 0.474 – 0.671 | Ranged (1.205), Strength (0.516), Hitpoints (0.572) | 43 | 0 | Towering Divide |
| Will O Wisp | 41 | Empowered | 0.186 | 0.196 – 0.217 | 0.161 – 0.541 | Magic (0.559), Hitpoints (0.186) | 16.8 | 0 | Misty Thicket |
| Siltspinner | 42 | Empowered | 0.304 | 0.303 – 0.322 | 0.252 – 0.364 | Magic (0.915), Hitpoints (0.304) | 25.7 | 0 | Silted Oasis |
| Toxic Razorfish | 42 | Focused | 0.957 | 0.943 – 1.002 | 0.79 – 1.132 | Defence (0.864), Magic (2.016), Hitpoints (0.957) | 86.4 | 0 | Toxic Bog |
| Toxic Sludge | 42 | Empowered | 0.462 | 0.459 – 0.491 | 0.386 – 0.556 | Magic (1.388), Hitpoints (0.462) | 46.3 | 0 | Venom Pit (dungeon) |
| Venomous Viper | 42 | Empowered | 0.29 | 0.289 – 0.308 | 0.241 – 0.349 | Magic (0.873), Hitpoints (0.29) | 30.2 | 0 | Venom Pit (dungeon) |
| Murkwood Trapper | 43 | Focused | 1.092 | 1.073 – 1.141 | 0.899 – 1.291 | Defence (0.985), Magic (2.298), Hitpoints (1.092) | 92.3 | 0 | Murkwoods |
| Poisonous Serpent | 43 | Empowered | 0.274 | 0.273 – 0.29 | 0.227 – 0.328 | Magic (0.824), Hitpoints (0.274) | 24.7 | 0 | Venom Pit (dungeon) |
| Royal Bee | 43 | Empowered | 0.341 | 0.34 – 0.361 | 0.282 – 0.409 | Magic (1.026), Hitpoints (0.341) | 28 | 0 | Stinging Nest |
| Kythiss, the Venom Queen | 44 | Empowered | 0.162 | 0.16 – 0.169 | 0.132 – 0.189 | Magic (0.488), Hitpoints (0.162) | 5.4 | 0 | Venom Pit (dungeon) |
| Drake | 45 | Empowered | 0.245 | 0.242 – 0.256 | 0.201 – 0.286 | Magic (0.736), Hitpoints (0.245) | 12.5 | 0 | Dragon's Pass |
| Mangrove Mantis | 45 | Focused | 1.1 | 1.087 – 1.161 | 0.913 – 1.326 | Defence (0.993), Magic (2.316), Hitpoints (1.1) | 106.3 | 0 | Green Mangroves |
| Sea Griffin | 45 | Empowered | 0.3 | 0.298 – 0.316 | 0.248 – 0.355 | Magic (0.903), Hitpoints (0.3) | 22.6 | 0 | Sea Cliffside |
| Spitterfish | 45 | Empowered | 0.118 | 0.125 – 0.138 | 0.102 – 0.297 | Magic (0.356), Hitpoints (0.118) | 12.8 | 0 | Crescent Lake |
| Toxic Moth | 45 | Empowered | 0.371 | 0.369 – 0.39 | 0.307 – 0.439 | Magic (1.116), Hitpoints (0.371) | 28.7 | 0 | Toxic Bog |
| Oak Treant | 46 | Empowered | 0.544 | 0.601 – 1.342 | 0.488 – 1.736 | Magic (1.637), Hitpoints (0.544) | 40.9 | 0 | Misty Thicket |
| Murkwood Spinner | 47 | Empowered | 0.251 | 0.249 – 0.264 | 0.208 – 0.297 | Magic (0.754), Hitpoints (0.251) | 17.9 | 0 | Murkwoods |
| Silt Scuttler | 47 | Empowered | 1.099 | 1.086 – 1.153 | 0.909 – 1.306 | Magic (3.304), Hitpoints (1.099) | 78.3 | 0 | Silted Oasis |
| Sailfish | 48 | Focused | 0.391 | 0.413 – 0.461 | 0.34 – 0.964 | Defence (0.352), Magic (0.822), Hitpoints (0.391) | 37.8 | 0 | Crescent Lake |
| Plaguewing | 50 | Empowered | 0.187 | 0.186 – 0.196 | 0.154 – 0.22 | Magic (0.562), Hitpoints (0.187) | 12 | 0 | Toxic Bog |
| Spirit Stag | 50 | Focused | 0.394 | 0.413 – 0.457 | 0.342 – 0.942 | Defence (0.356), Magic (0.83), Hitpoints (0.394) | 28.9 | 0 | Misty Thicket |
| Wolf | 50 | Focused | 0.846 | 0.839 – 0.896 | 0.703 – 1.01 | Defence (0.764), Magic (1.782), Hitpoints (0.846) | 63.6 | 0 | Towering Divide |

### Mốc 60 (quái lv 51–60)

Đồ mốc 60 (mọi skill combat = 60; Hitpoints ≥ 10). Food: Cherry Pie (417 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Rune Helmet, Rune Platebody, Rune Platelegs, Rune Boots, Rune Gloves, Rune Shield | Rune Spear, Rune 2H Sword, Rune Mallet |
| Ranged | Hard Elk Leather Cowl, Hard Elk Leather Body, Hard Elk Leather Chaps, Hard Elk Leather Boots, Hard Elk Leather Vambraces | Hard Oak Bow + Rune Arrows, Rune 2H Crossbow + Emerald Bolts |
| Magic | Mud Wizard Hat, Mud Wizard Robe, Mud Wizard Bottoms, Mud Wizard Boots, Nightreed Mitts | Skulls Staff, Water Fury Wand |

60 dòng: quái lv 51–60 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Nightfang Fish | 51 | Block | 0.562 | 0.594 – 0.668 | 0.491 – 1.522 | Defence (1.69), Hitpoints (0.562) | 46.1 | 0 | Crescent Lake |
| Wyvern | 51 | Slash | 1.179 | 1.169 – 1.238 | 0.978 – 1.379 | Attack (1.064), Strength (2.483), Hitpoints (1.179) | 49.1 | 0 | Dragon's Pass |
| Harpy | 52 | Stab | 1.617 | 1.588 – 1.693 | 1.334 – 1.919 | Attack (4.864), Hitpoints (1.617) | 97.3 | 0 | Towering Divide |
| Silt Mosquito | 52 | Slash | 1.079 | 1.067 – 1.138 | 0.895 – 1.314 | Attack (0.973), Strength (2.271), Hitpoints (1.079) | 104.3 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Block | 1.447 | 1.425 – 1.511 | 1.194 – 1.7 | Defence (4.352), Hitpoints (1.447) | 85.2 | 0 | Murkwoods |
| Sea Pelican | 53 | Crush | 0.452 | 0.451 – 0.479 | 0.375 – 0.543 | Strength (1.36), Hitpoints (0.452) | 30.6 | 0 | Sea Cliffside |
| Culfish | 54 | Crush | 0.346 | 0.363 – 0.404 | 0.3 – 0.986 | Strength (1.04), Hitpoints (0.346) | 26.8 | 0 | Crescent Lake |
| Gas Ball | 54 | Stab | 0.4 | 0.397 – 0.425 | 0.334 – 0.492 | Attack (1.202), Hitpoints (0.4) | 54.1 | 0 | Blackstone Basin |
| Willow Treant | 54 | Crush | 0.261 | 0.288 – 1.082 | 0.234 – 1.398 | Strength (0.785), Hitpoints (0.261) | 14.7 | 0 | Misty Thicket |
| Dire Wolf | 55 | Stab | 1.387 | 1.366 – 1.452 | 1.147 – 1.634 | Attack (4.172), Hitpoints (1.387) | 79.9 | 0 | Towering Divide |
| Green Dragon | 55 | Stab | 1.449 | 1.432 – 1.52 | 1.204 – 1.686 | Attack (4.358), Hitpoints (1.449) | 53 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Crush | 0.503 | 0.499 – 0.529 | 0.416 – 0.59 | Strength (1.513), Hitpoints (0.503) | 26.7 | 0 | Murkwoods |
| SeaGullwing | 56 | Stab | 1.27 | 1.254 – 1.336 | 1.052 – 1.5 | Attack (3.818), Hitpoints (1.27) | 71.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Crush | 0.462 | 0.486 – 0.54 | 0.401 – 1.429 | Strength (1.388), Hitpoints (0.462) | 32 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Stab | 1.476 | 1.457 – 1.539 | 1.224 – 1.715 | Attack (4.441), Hitpoints (1.476) | 70.1 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Crush | 0.343 | 0.38 – 1.315 | 0.307 – 1.702 | Strength (1.031), Hitpoints (0.343) | 17.9 | 0 | Blackstone Basin |
| Silt Mass | 58 | Crush | 0.833 | 0.823 – 0.868 | 0.684 – 0.971 | Strength (2.504), Hitpoints (0.833) | 28.2 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Slash | 0.937 | 0.928 – 0.986 | 0.776 – 1.098 | Attack (0.845), Strength (1.972), Hitpoints (0.937) | 41.6 | 0 | Desert Plains |
| Stone Elemental | 60 | Crush | 0.591 | 0.652 – 1.471 | 0.529 – 1.896 | Strength (1.777), Hitpoints (0.591) | 29.1 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Stab | 0.444 | 0.49 – 1.325 | 0.397 – 1.717 | Attack (1.335), Hitpoints (0.444) | 24 | 0 | Mausoleum |
| Nightfang Fish | 51 | Accurate | 0.372 | 0.391 – 0.432 | 0.323 – 0.868 | Ranged (1.12), Hitpoints (0.372) | 30.6 | 0 | Crescent Lake |
| Wyvern | 51 | Accurate | 0.922 | 0.911 – 0.96 | 0.759 – 1.07 | Ranged (2.773), Hitpoints (0.922) | 38.4 | 0 | Dragon's Pass |
| Harpy | 52 | Accurate | 0.806 | 0.799 – 0.847 | 0.668 – 0.946 | Ranged (2.425), Hitpoints (0.806) | 48.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Powerful | 0.578 | 0.574 – 0.614 | 0.483 – 0.711 | Ranged (1.216), Strength (0.521), Hitpoints (0.578) | 55.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Accurate | 0.795 | 0.787 – 0.833 | 0.658 – 0.926 | Ranged (2.39), Hitpoints (0.795) | 46.8 | 0 | Murkwoods |
| Sea Pelican | 53 | Powerful | 0.285 | 0.284 – 0.301 | 0.236 – 0.339 | Ranged (0.6), Strength (0.257), Hitpoints (0.285) | 19.3 | 0 | Sea Cliffside |
| Culfish | 54 | Powerful | 0.518 | 0.548 – 0.614 | 0.451 – 1.537 | Ranged (1.09), Strength (0.467), Hitpoints (0.518) | 40 | 0 | Crescent Lake |
| Gas Ball | 54 | Long-Range | 0.869 | 0.866 – 0.927 | 0.724 – 1.115 | Defence (0.784), Ranged (1.83), Hitpoints (0.869) | 117.7 | 0 | Blackstone Basin |
| Willow Treant | 54 | Powerful | 0.432 | 0.478 – 1.385 | 0.387 – 1.787 | Ranged (0.909), Strength (0.39), Hitpoints (0.432) | 24.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Powerful | 0.889 | 0.88 – 0.934 | 0.738 – 1.051 | Ranged (1.871), Strength (0.802), Hitpoints (0.889) | 51.2 | 0 | Towering Divide |
| Green Dragon | 55 | Long-Range | 0.747 | 0.739 – 0.784 | 0.616 – 0.872 | Defence (0.674), Ranged (1.572), Hitpoints (0.747) | 27.3 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Long-Range | 1.119 | 1.108 – 1.178 | 0.933 – 1.317 | Defence (1.01), Ranged (2.357), Hitpoints (1.119) | 59.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Accurate | 0.508 | 0.503 – 0.533 | 0.419 – 0.594 | Ranged (1.527), Hitpoints (0.508) | 28.6 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Powerful | 0.362 | 0.38 – 0.42 | 0.313 – 1.014 | Ranged (0.762), Strength (0.327), Hitpoints (0.362) | 25.1 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Long-Range | 0.789 | 0.782 – 0.827 | 0.651 – 0.925 | Defence (0.712), Ranged (1.661), Hitpoints (0.789) | 37.5 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Powerful | 0.137 | 0.151 – 0.976 | 0.122 – 1.279 | Ranged (0.287), Strength (0.123), Hitpoints (0.137) | 7.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Powerful | 1.417 | 1.399 – 1.479 | 1.164 – 1.647 | Ranged (2.983), Strength (1.278), Hitpoints (1.417) | 47.9 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Accurate | 0.733 | 0.724 – 0.763 | 0.603 – 0.853 | Ranged (2.204), Hitpoints (0.733) | 32.5 | 0 | Desert Plains |
| Stone Elemental | 60 | Long-Range | 0.29 | 0.32 – 1.019 | 0.26 – 1.332 | Defence (0.262), Ranged (0.611), Hitpoints (0.29) | 14.3 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Powerful | 0.294 | 0.325 – 0.953 | 0.263 – 1.248 | Ranged (0.619), Strength (0.265), Hitpoints (0.294) | 15.9 | 0 | Mausoleum |
| Nightfang Fish | 51 | Focused | 0.572 | 0.603 – 0.669 | 0.499 – 1.503 | Defence (0.516), Magic (1.204), Hitpoints (0.572) | 46.9 | 0 | Crescent Lake |
| Wyvern | 51 | Empowered | 1.243 | 1.228 – 1.297 | 1.027 – 1.445 | Magic (3.738), Hitpoints (1.243) | 51.8 | 0 | Dragon's Pass |
| Harpy | 52 | Focused | 0.34 | 0.338 – 0.357 | 0.281 – 0.398 | Defence (0.307), Magic (0.716), Hitpoints (0.34) | 20.5 | 0 | Towering Divide |
| Silt Mosquito | 52 | Focused | 0.175 | 0.175 – 0.185 | 0.145 – 0.21 | Defence (0.158), Magic (0.368), Hitpoints (0.175) | 16.9 | 0 | Silted Oasis |
| Murkwood Broodlings | 53 | Focused | 1.386 | 1.367 – 1.452 | 1.146 – 1.639 | Defence (1.251), Magic (2.918), Hitpoints (1.386) | 81.6 | 0 | Murkwoods |
| Sea Pelican | 53 | Empowered | 0.389 | 0.388 – 0.412 | 0.323 – 0.467 | Magic (1.17), Hitpoints (0.389) | 26.3 | 0 | Sea Cliffside |
| Culfish | 54 | Empowered | 0.173 | 0.181 – 0.202 | 0.149 – 0.516 | Magic (0.52), Hitpoints (0.173) | 13.4 | 0 | Crescent Lake |
| Gas Ball | 54 | Empowered | 0.312 | 0.311 – 0.333 | 0.261 – 0.389 | Magic (0.938), Hitpoints (0.312) | 42.2 | 0 | Blackstone Basin |
| Willow Treant | 54 | Empowered | 0.238 | 0.266 – 0.738 | 0.213 – 0.966 | Magic (0.717), Hitpoints (0.238) | 13.4 | 0 | Misty Thicket |
| Dire Wolf | 55 | Focused | 1.302 | 1.285 – 1.363 | 1.079 – 1.528 | Defence (1.175), Magic (2.741), Hitpoints (1.302) | 75 | 0 | Towering Divide |
| Green Dragon | 55 | Empowered | 0.247 | 0.243 – 0.258 | 0.202 – 0.288 | Magic (0.743), Hitpoints (0.247) | 9 | 0 | Dragon's Pass |
| Murkwood Weaver | 56 | Empowered | 0.403 | 0.4 – 0.423 | 0.333 – 0.472 | Magic (1.213), Hitpoints (0.403) | 21.4 | 0 | Murkwoods |
| SeaGullwing | 56 | Focused | 0.202 | 0.2 – 0.211 | 0.165 – 0.237 | Defence (0.182), Magic (0.425), Hitpoints (0.202) | 11.4 | 0 | Sea Cliffside |
| Blighted Torfish | 57 | Empowered | 0.424 | 0.447 – 0.497 | 0.368 – 1.337 | Magic (1.276), Hitpoints (0.424) | 29.4 | 0 | Crescent Lake |
| Baby Black Dragon | 58 | Empowered | 0.262 | 0.259 – 0.274 | 0.215 – 0.307 | Magic (0.786), Hitpoints (0.262) | 12.4 | 0 | Black Dragon's Lair (dungeon) |
| Blackstone Roller | 58 | Empowered | 0.328 | 0.361 – 1.264 | 0.293 – 1.635 | Magic (0.986), Hitpoints (0.328) | 17.1 | 0 | Blackstone Basin |
| Silt Mass | 58 | Empowered | 0.417 | 0.412 – 0.436 | 0.342 – 0.489 | Magic (1.254), Hitpoints (0.417) | 14.1 | 0 | Silted Oasis |
| Sand Scorpion | 60 | Empowered | 1.098 | 1.089 – 1.155 | 0.91 – 1.297 | Magic (3.301), Hitpoints (1.098) | 48.7 | 0 | Desert Plains |
| Stone Elemental | 60 | Empowered | 0.131 | 0.145 – 0.444 | 0.117 – 0.583 | Magic (0.394), Hitpoints (0.131) | 6.5 | 0 | Towering Divide |
| Stone Gargoyle | 60 | Focused | 0.623 | 0.684 – 1.501 | 0.558 – 1.941 | Defence (0.562), Magic (1.312), Hitpoints (0.623) | 33.7 | 0 | Mausoleum |

### Mốc 70 (quái lv 61–70)

Đồ mốc 70 (mọi skill combat = 70; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dawnsteel Helmet, Dawnsteel Platebody, Dawnsteel Platelegs, Dawnsteel Boots, Dawnsteel Gloves, Dawnsteel Shield | Dawnsteel Spear, Dawnsteel Mallet, Dawnsteel 2H Sword |
| Ranged | Studded Elk Leather Cowl, Studded Elk Leather Body, Studded Elk Leather Chaps, Studded Elk Leather Boots, Studded Elk Leather Vambraces | Redwood Bow + Dawnsteel Arrows, Dawnsteel 2H Crossbow + Dragon Bone Bolts |
| Magic | Mist Wizard Hat, Mist Wizard Robe, Mist Wizard Bottoms, Mist Wizard Boots, Battlemage Mitts | Water Fury Staff, Water Fury Wand |

54 dòng: quái lv 61–70 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Spiky Slug | 61 | Crush | 0.68 | 0.748 – 1.224 | 0.609 – 1.601 | Strength (2.045), Hitpoints (0.68) | 29.2 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Crush | 0.709 | 0.743 – 0.821 | 0.615 – 1.831 | Strength (2.133), Hitpoints (0.709) | 31.5 | 0 | Mausoleum |
| Phantasm Orb | 62 | Stab | 0.311 | 0.324 – 0.359 | 0.267 – 0.712 | Attack (0.934), Hitpoints (0.311) | 13.8 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Slash | 0.801 | 0.842 – 0.927 | 0.694 – 1.995 | Attack (0.723), Strength (1.686), Hitpoints (0.801) | 35.5 | 0 | Mausoleum |
| Sea Pegasus | 62 | Stab | 0.648 | 0.642 – 0.681 | 0.536 – 0.758 | Attack (1.948), Hitpoints (0.648) | 29.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Block | 1.382 | 1.365 – 1.434 | 1.133 – 1.601 | Defence (4.156), Hitpoints (1.382) | 34 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Block | 1.521 | 1.505 – 1.592 | 1.266 – 1.774 | Defence (4.574), Hitpoints (1.521) | 60.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Crush | 0.465 | 0.486 – 0.539 | 0.401 – 1.164 | Strength (1.398), Hitpoints (0.465) | 19.7 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Stab | 1.679 | 1.657 – 1.753 | 1.391 – 1.964 | Attack (5.051), Hitpoints (1.679) | 75.8 | 0 | Towering Divide |
| Blue Dragon | 65 | Stab | 1.693 | 1.677 – 1.775 | 1.407 – 1.972 | Attack (5.091), Hitpoints (1.693) | 53.9 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Slash | 1.633 | 1.616 – 1.708 | 1.358 – 1.906 | Attack (1.474), Strength (3.438), Hitpoints (1.633) | 63.1 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Crush | 0.53 | 0.587 – 1.682 | 0.475 – 2.175 | Strength (1.594), Hitpoints (0.53) | 20.8 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Slash | 1.639 | 1.621 – 1.712 | 1.365 – 1.909 | Attack (1.478), Strength (3.449), Hitpoints (1.639) | 59.9 | 0 | Desert Plains |
| Young Black Dragon | 66 | Stab | 1.809 | 1.783 – 1.883 | 1.5 – 2.103 | Attack (5.44), Hitpoints (1.809) | 67.1 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Stab | 1.373 | 1.356 – 1.435 | 1.133 – 1.596 | Attack (4.13), Hitpoints (1.373) | 47.1 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Crush | 0.927 | 0.919 – 0.972 | 0.763 – 1.084 | Strength (2.788), Hitpoints (0.927) | 31.4 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Stab | 1.361 | 1.344 – 1.418 | 1.118 – 1.58 | Attack (4.093), Hitpoints (1.361) | 42.8 | 0 | Desert Plains |
| Sea Drake | 70 | Stab | 0.949 | 0.936 – 0.989 | 0.775 – 1.102 | Attack (2.855), Hitpoints (0.949) | 21.1 | 0 | Sea Cliffside |
| Spiky Slug | 61 | Powerful | 1.004 | 1.124 – 1.661 | 0.908 – 2.146 | Ranged (2.114), Strength (0.906), Hitpoints (1.004) | 43.1 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Powerful | 0.566 | 0.588 – 0.654 | 0.49 – 1.354 | Ranged (1.192), Strength (0.511), Hitpoints (0.566) | 25.1 | 0 | Mausoleum |
| Phantasm Orb | 62 | Accurate | 0.594 | 0.617 – 0.688 | 0.514 – 1.398 | Ranged (1.786), Hitpoints (0.594) | 26.4 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Powerful | 0.525 | 0.546 – 0.609 | 0.454 – 1.329 | Ranged (1.105), Strength (0.473), Hitpoints (0.525) | 23.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Long-Range | 1.439 | 1.423 – 1.505 | 1.195 – 1.681 | Defence (1.298), Ranged (3.03), Hitpoints (1.439) | 64.9 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Accurate | 0.617 | 0.607 – 0.642 | 0.504 – 0.715 | Ranged (1.855), Hitpoints (0.617) | 15.2 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Accurate | 0.7 | 0.692 – 0.731 | 0.577 – 0.816 | Ranged (2.104), Hitpoints (0.7) | 27.9 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Powerful | 0.701 | 0.73 – 0.809 | 0.608 – 1.877 | Ranged (1.476), Strength (0.632), Hitpoints (0.701) | 29.6 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Powerful | 1.074 | 1.061 – 1.121 | 0.888 – 1.248 | Ranged (2.26), Strength (0.969), Hitpoints (1.074) | 48.4 | 0 | Towering Divide |
| Blue Dragon | 65 | Long-Range | 0.863 | 0.854 – 0.905 | 0.712 – 1.007 | Defence (0.779), Ranged (1.817), Hitpoints (0.863) | 27.5 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Powerful | 0.922 | 0.913 – 0.966 | 0.76 – 1.077 | Ranged (1.94), Strength (0.832), Hitpoints (0.922) | 35.6 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Long-Range | 0.26 | 0.287 – 1.179 | 0.232 – 1.531 | Defence (0.234), Ranged (0.547), Hitpoints (0.26) | 10.2 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Powerful | 0.91 | 0.903 – 0.957 | 0.752 – 1.065 | Ranged (1.915), Strength (0.821), Hitpoints (0.91) | 33.3 | 0 | Desert Plains |
| Young Black Dragon | 66 | Long-Range | 0.968 | 0.959 – 1.014 | 0.798 – 1.129 | Defence (0.873), Ranged (2.038), Hitpoints (0.968) | 35.9 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Powerful | 0.751 | 0.744 – 0.788 | 0.62 – 0.877 | Ranged (1.582), Strength (0.678), Hitpoints (0.751) | 25.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Powerful | 1.655 | 1.633 – 1.723 | 1.359 – 1.918 | Ranged (3.485), Strength (1.493), Hitpoints (1.655) | 56 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Powerful | 0.737 | 0.728 – 0.771 | 0.608 – 0.861 | Ranged (1.552), Strength (0.665), Hitpoints (0.737) | 23.2 | 0 | Desert Plains |
| Sea Drake | 70 | Powerful | 0.494 | 0.487 – 0.515 | 0.403 – 0.575 | Ranged (1.04), Strength (0.446), Hitpoints (0.494) | 11 | 0 | Sea Cliffside |
| Spiky Slug | 61 | Empowered | 0.432 | 0.481 – 0.726 | 0.387 – 0.953 | Magic (1.3), Hitpoints (0.432) | 18.6 | 0 | Blackstone Basin |
| Phantasm Knight | 62 | Empowered | 0.698 | 0.726 – 0.805 | 0.606 – 1.875 | Magic (2.099), Hitpoints (0.698) | 31 | 0 | Mausoleum |
| Phantasm Orb | 62 | Empowered | 0.226 | 0.236 – 0.262 | 0.195 – 0.596 | Magic (0.681), Hitpoints (0.226) | 10 | 0 | Mausoleum |
| Phantasm Wraith | 62 | Focused | 0.165 | 0.171 – 0.19 | 0.142 – 0.37 | Defence (0.149), Magic (0.348), Hitpoints (0.165) | 7.3 | 0 | Mausoleum |
| Sea Pegasus | 62 | Empowered | 0.537 | 0.533 – 0.564 | 0.444 – 0.633 | Magic (1.615), Hitpoints (0.537) | 24.2 | 0 | Sea Cliffside |
| Zuraxa, the Brood Mother | 62 | Focused | 1.087 | 1.071 – 1.129 | 0.887 – 1.258 | Defence (0.981), Magic (2.288), Hitpoints (1.087) | 26.8 | 0 | Murkwood Lair (dungeon) |
| Sand Nomad | 63 | Focused | 1.218 | 1.207 – 1.279 | 1.01 – 1.426 | Defence (1.099), Magic (2.564), Hitpoints (1.218) | 48.5 | 0 | Desert Plains |
| Phantasm Guardian | 64 | Empowered | 0.234 | 0.244 – 0.271 | 0.201 – 0.625 | Magic (0.702), Hitpoints (0.234) | 9.9 | 0 | Mausoleum |
| Savage Dire Wolf | 64 | Focused | 1.425 | 1.409 – 1.49 | 1.183 – 1.663 | Defence (1.285), Magic (2.999), Hitpoints (1.425) | 64.3 | 0 | Towering Divide |
| Blue Dragon | 65 | Empowered | 0.29 | 0.287 – 0.304 | 0.238 – 0.341 | Magic (0.873), Hitpoints (0.29) | 9.2 | 0 | Dragon's Pass |
| Sand Spitter | 65 | Empowered | 0.311 | 0.307 – 0.325 | 0.255 – 0.364 | Magic (0.934), Hitpoints (0.311) | 12 | 0 | Sea of Sand |
| Blackstone Shooter | 66 | Empowered | 0.077 | 0.085 – 0.441 | 0.068 – 0.585 | Magic (0.231), Hitpoints (0.077) | 3 | 0 | Blackstone Basin |
| Sand Nomad Trapper | 66 | Empowered | 0.307 | 0.303 – 0.322 | 0.252 – 0.361 | Magic (0.925), Hitpoints (0.307) | 11.2 | 0 | Desert Plains |
| Young Black Dragon | 66 | Empowered | 0.337 | 0.333 – 0.353 | 0.276 – 0.395 | Magic (1.014), Hitpoints (0.337) | 12.5 | 0 | Black Dragon's Lair (dungeon) |
| Sand Mummy | 68 | Focused | 1.044 | 1.032 – 1.09 | 0.861 – 1.214 | Defence (0.942), Magic (2.199), Hitpoints (1.044) | 35.8 | 0 | Sea of Sand |
| Glowing Jellyfish | 70 | Empowered | 0.491 | 0.485 – 0.513 | 0.403 – 0.575 | Magic (1.476), Hitpoints (0.491) | 16.6 | 0 | Glowing Depths |
| Sand Nomad Warrior | 70 | Focused | 1.014 | 1.003 – 1.061 | 0.835 – 1.18 | Defence (0.915), Magic (2.135), Hitpoints (1.014) | 31.9 | 0 | Desert Plains |
| Sea Drake | 70 | Focused | 0.705 | 0.694 – 0.735 | 0.576 – 0.819 | Defence (0.636), Magic (1.485), Hitpoints (0.705) | 15.7 | 0 | Sea Cliffside |

### Mốc 80 (quái lv 71–80)

Đồ mốc 80 (mọi skill combat = 80; Hitpoints ≥ 10). Food: Lasagna (1143 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragon Helmet, Dragon Platebody, Dragon Platelegs, Dragon Boots, Dragon Gloves, Dragon Shield | Dragon Spear, Dragon Scimitar, Dragon Mallet, Dragon 2H Sword |
| Ranged | Caribou Leather Cowl, Caribou Leather Body, Caribou Leather Chaps, Caribou Leather Boots, Caribou Leather Vambraces | Raptor Bow + Dragon Arrows, Dragon 2H Crossbow + Diamond Bolts |
| Magic | Elemental Wizard Hat, Elemental Wizard Robe, Elemental Wizard Bottoms, Elemental Wizard Boots, Battlemage Mitts | Phantom Staff, Phantom Wand |

63 dòng: quái lv 71–80 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Blackstone Golem | 71 | Crush | 0.382 | 0.424 – 1.463 | 0.341 – 1.904 | Strength (1.147), Hitpoints (0.382) | 13.2 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Crush | 1.886 | 1.867 – 1.978 | 1.57 – 2.219 | Strength (5.673), Hitpoints (1.886) | 61.5 | 0 | Glowing Depths |
| Glowsquid | 72 | Crush | 1.252 | 1.239 – 1.311 | 1.031 – 1.457 | Strength (3.766), Hitpoints (1.252) | 38.5 | 0 | Glowing Depths |
| Glowing Eel | 73 | Slash | 1.822 | 1.801 – 1.899 | 1.496 – 2.114 | Attack (1.644), Strength (3.837), Hitpoints (1.822) | 53 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Crush | 1.212 | 1.198 – 1.268 | 0.998 – 1.41 | Strength (3.645), Hitpoints (1.212) | 33.5 | 0 | Glowing Depths |
| Sand Drake | 73 | Crush | 1.688 | 1.667 – 1.762 | 1.395 – 1.962 | Strength (5.076), Hitpoints (1.688) | 50.2 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Crush | 1.168 | 1.153 – 1.214 | 0.954 – 1.355 | Strength (3.514), Hitpoints (1.168) | 25.3 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Crush | 0.117 | 0.129 – 1.162 | 0.103 – 1.535 | Strength (0.351), Hitpoints (0.117) | 1.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Stab | 0.574 | 0.567 – 0.6 | 0.471 – 0.671 | Attack (1.728), Hitpoints (0.574) | 15.7 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Crush | 0.758 | 0.744 – 0.788 | 0.617 – 0.88 | Strength (2.281), Hitpoints (0.758) | 5.5 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Stab | 1.946 | 1.923 – 2.024 | 1.599 – 2.257 | Attack (5.851), Hitpoints (1.946) | 40.5 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Slash | 1.944 | 1.916 – 2.024 | 1.613 – 2.26 | Attack (1.754), Strength (4.093), Hitpoints (1.944) | 65.8 | 0 | Windy Plains |
| Sand Sentinel | 77 | Stab | 0.262 | 0.271 – 0.299 | 0.225 – 0.581 | Attack (0.787), Hitpoints (0.262) | 7.6 | 0 | Sea of Sand |
| Wind Elemental | 78 | Crush | 0.631 | 0.622 – 0.658 | 0.515 – 0.732 | Strength (1.898), Hitpoints (0.631) | 14.8 | 0.01 | Windy Plains |
| Baby Wurm | 79 | Crush | 0.043 | 0.048 – 1.142 | 0.038 – 1.507 | Strength (0.131), Hitpoints (0.043) | 0.5 | 0.03 | Sea of Sand |
| Dark Wizard | 79 | Stab | 0.304 | 0.315 – 0.35 | 0.262 – 0.683 | Attack (0.913), Hitpoints (0.304) | 9.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Block | 1.49 | 1.637 – 2.006 | 1.335 – 2.605 | Defence (4.482), Hitpoints (1.49) | 45.3 | 0 | Dreary Barrens |
| Vampire | 79 | Block | 1.827 | 1.805 – 1.911 | 1.517 – 2.127 | Defence (5.496), Hitpoints (1.827) | 56.2 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Stab | 0.471 | 0.465 – 0.492 | 0.384 – 0.548 | Attack (1.418), Hitpoints (0.471) | 8.5 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Slash | 1.734 | 1.707 – 1.8 | 1.413 – 2.008 | Attack (1.564), Strength (3.65), Hitpoints (1.734) | 31.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Block | 2.415 | 2.377 – 2.508 | 1.978 – 2.792 | Defence (7.262), Hitpoints (2.415) | 43.6 | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Long-Range | 0.245 | 0.271 – 1.306 | 0.219 – 1.714 | Defence (0.221), Ranged (0.517), Hitpoints (0.245) | 8.5 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Powerful | 1.439 | 1.425 – 1.512 | 1.192 – 1.685 | Ranged (3.029), Strength (1.298), Hitpoints (1.439) | 46.9 | 0 | Glowing Depths |
| Glowsquid | 72 | Powerful | 2.077 | 2.054 – 2.172 | 1.726 – 2.425 | Ranged (4.372), Strength (1.874), Hitpoints (2.077) | 63.9 | 0 | Glowing Depths |
| Glowing Eel | 73 | Accurate | 1.231 | 1.215 – 1.28 | 1.01 – 1.428 | Ranged (3.703), Hitpoints (1.231) | 35.8 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Powerful | 2.05 | 2.027 – 2.145 | 1.706 – 2.386 | Ranged (4.315), Strength (1.849), Hitpoints (2.05) | 56.6 | 0 | Glowing Depths |
| Sand Drake | 73 | Powerful | 1.168 | 1.154 – 1.219 | 0.962 – 1.357 | Ranged (2.459), Strength (1.054), Hitpoints (1.168) | 34.7 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Powerful | 2.035 | 2.005 – 2.114 | 1.666 – 2.354 | Ranged (4.283), Strength (1.836), Hitpoints (2.035) | 44.1 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Long-Range | 0.045 | 0.05 – 1.058 | 0.04 – 1.393 | Defence (0.041), Ranged (0.095), Hitpoints (0.045) | 0.6 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Long-Range | 1.341 | 1.328 – 1.404 | 1.105 – 1.566 | Defence (1.21), Ranged (2.822), Hitpoints (1.341) | 36.6 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Powerful | 1.608 | 1.578 – 1.671 | 1.311 – 1.863 | Ranged (3.386), Strength (1.451), Hitpoints (1.608) | 11.6 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Long-Range | 0.953 | 0.94 – 0.994 | 0.78 – 1.109 | Defence (0.86), Ranged (2.006), Hitpoints (0.953) | 19.8 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Long-Range | 1.511 | 1.496 – 1.585 | 1.254 – 1.757 | Defence (1.363), Ranged (3.18), Hitpoints (1.511) | 51.1 | 0 | Windy Plains |
| Sand Sentinel | 77 | Long-Range | 0.53 | 0.552 – 0.61 | 0.457 – 1.362 | Defence (0.478), Ranged (1.116), Hitpoints (0.53) | 15.4 | 0 | Sea of Sand |
| Wind Elemental | 78 | Powerful | 2.038 | 2.015 – 2.13 | 1.687 – 2.368 | Ranged (4.29), Strength (1.839), Hitpoints (2.038) | 48 | 0 | Windy Plains |
| Baby Wurm | 79 | Long-Range | 0.005 | 0.005 – 1.043 | 0.004 – 1.372 | Defence (0.004), Ranged (0.01), Hitpoints (0.005) | 0.1 | 1.85 | Sea of Sand |
| Dark Wizard | 79 | Long-Range | 0.592 | 0.618 – 0.686 | 0.51 – 1.529 | Defence (0.534), Ranged (1.246), Hitpoints (0.592) | 17.8 | 0 | Dreary Barrens |
| Nightwing | 79 | Powerful | 1.085 | 1.194 – 1.5 | 0.972 – 1.954 | Ranged (2.285), Strength (0.979), Hitpoints (1.085) | 33 | 0 | Dreary Barrens |
| Vampire | 79 | Accurate | 0.784 | 0.775 – 0.817 | 0.643 – 0.914 | Ranged (2.358), Hitpoints (0.784) | 24.1 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Long-Range | 1.133 | 1.118 – 1.182 | 0.926 – 1.319 | Defence (1.023), Ranged (2.386), Hitpoints (1.133) | 20.4 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Powerful | 0.894 | 0.882 – 0.932 | 0.731 – 1.039 | Ranged (1.883), Strength (0.807), Hitpoints (0.894) | 16.1 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Powerful | 0.948 | 0.934 – 0.989 | 0.775 – 1.101 | Ranged (1.997), Strength (0.856), Hitpoints (0.948) | 17.1 | 0 | Moonscarred Crater |
| Blackstone Golem | 71 | Empowered | 0.693 | 0.764 – 1.968 | 0.621 – 2.545 | Magic (2.086), Hitpoints (0.693) | 24.1 | 0 | Blackstone Basin |
| Glowing Lurker | 71 | Empowered | 1.739 | 1.722 – 1.821 | 1.448 – 2.04 | Magic (5.231), Hitpoints (1.739) | 56.7 | 0 | Glowing Depths |
| Glowsquid | 72 | Empowered | 0.663 | 0.657 – 0.695 | 0.547 – 0.776 | Magic (1.995), Hitpoints (0.663) | 20.4 | 0 | Glowing Depths |
| Glowing Eel | 73 | Empowered | 1.681 | 1.665 – 1.764 | 1.394 – 1.959 | Magic (5.054), Hitpoints (1.681) | 48.9 | 0 | Glowing Depths |
| Hypnotic Glowsquid | 73 | Empowered | 0.641 | 0.634 – 0.671 | 0.528 – 0.751 | Magic (1.929), Hitpoints (0.641) | 17.7 | 0 | Glowing Depths |
| Sand Drake | 73 | Empowered | 1.617 | 1.601 – 1.698 | 1.34 – 1.886 | Magic (4.862), Hitpoints (1.617) | 48.1 | 0 | Sea of Sand |
| Disorientating Glowsquid | 74 | Empowered | 0.611 | 0.603 – 0.637 | 0.499 – 0.713 | Magic (1.837), Hitpoints (0.611) | 13.2 | 0 | Glowsquid Caverns (dungeon) |
| Magmor, the Molten Behemoth | 74 | Empowered | 0.276 | 0.305 – 1.67 | 0.245 – 2.199 | Magic (0.829), Hitpoints (0.276) | 3.7 | 0 | Blackstone Gauntlet (dungeon) |
| Sand Nomad Mage | 74 | Empowered | 0.443 | 0.437 – 0.464 | 0.363 – 0.519 | Magic (1.331), Hitpoints (0.443) | 12.1 | 0 | Desert Plains |
| Mesmeris, the Slumbering Princess | 75 | Empowered | 0.385 | 0.377 – 0.399 | 0.313 – 0.447 | Magic (1.157), Hitpoints (0.385) | 2.8 | 0 | Glowsquid Caverns (dungeon) |
| Red Dragon | 75 | Empowered | 0.307 | 0.303 – 0.32 | 0.249 – 0.357 | Magic (0.922), Hitpoints (0.307) | 6.4 | 0 | Dragon's Pass |
| Wind Drifter | 76 | Empowered | 0.251 | 0.248 – 0.263 | 0.205 – 0.294 | Magic (0.754), Hitpoints (0.251) | 8.5 | 0 | Windy Plains |
| Sand Sentinel | 77 | Empowered | 0.174 | 0.181 – 0.201 | 0.15 – 0.446 | Magic (0.523), Hitpoints (0.174) | 5.1 | 0 | Sea of Sand |
| Wind Elemental | 78 | Empowered | 0.33 | 0.326 – 0.346 | 0.271 – 0.388 | Magic (0.994), Hitpoints (0.33) | 7.8 | 0 | Windy Plains |
| Baby Wurm | 79 | Empowered | 0.148 | 0.164 – 1.666 | 0.131 – 2.193 | Magic (0.446), Hitpoints (0.148) | 1.8 | 0 | Sea of Sand |
| Dark Wizard | 79 | Empowered | 0.204 | 0.211 – 0.235 | 0.176 – 0.534 | Magic (0.614), Hitpoints (0.204) | 6.1 | 0 | Dreary Barrens |
| Nightwing | 79 | Empowered | 0.289 | 0.319 – 0.448 | 0.258 – 0.595 | Magic (0.87), Hitpoints (0.289) | 8.8 | 0 | Dreary Barrens |
| Vampire | 79 | Focused | 1.364 | 1.349 – 1.424 | 1.121 – 1.583 | Defence (1.23), Magic (2.871), Hitpoints (1.364) | 42 | 0 | Dreary Barrens |
| Starblighted Mage | 80 | Empowered | 0.368 | 0.363 – 0.384 | 0.3 – 0.427 | Magic (1.108), Hitpoints (0.368) | 6.7 | 0 | Moonscarred Crater |
| Starblighted Marksman | 80 | Empowered | 0.241 | 0.238 – 0.252 | 0.196 – 0.281 | Magic (0.726), Hitpoints (0.241) | 4.3 | 0 | Moonscarred Crater |
| Starblighted Warrior | 80 | Empowered | 1.322 | 1.306 – 1.378 | 1.083 – 1.541 | Magic (3.975), Hitpoints (1.322) | 23.9 | 0 | Moonscarred Crater |

### Mốc 90 (quái lv 81–90)

Đồ mốc 90 (mọi skill combat = 90; Hitpoints ≥ 10). Food: Orange Cake (1199 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Dragonrune Helmet, Dragonrune Platebody, Dragonrune Platelegs, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword |
| Ranged | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Griffin 2H Crossbow + Jadestone Bolts |
| Magic | Black Dragonhide Cowl, Black Dragonhide Body, Black Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Spectre Staff, Spectre Wand |

69 dòng: quái lv 81–90 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Dreadspine | 81 | Slash | 1.914 | 2.115 – 2.618 | 1.717 – 3.392 | Attack (1.727), Strength (4.03), Hitpoints (1.914) | 56.3 | 0 | Dreary Barrens |
| Moongazer | 81 | Slash | 0.45 | 0.467 – 0.515 | 0.388 – 0.898 | Attack (0.406), Strength (0.948), Hitpoints (0.45) | 8.1 | 0 | Moonscarred Crater |
| Zephyr | 81 | Slash | 1.901 | 1.879 – 1.983 | 1.563 – 2.205 | Attack (1.715), Strength (4.002), Hitpoints (1.901) | 41.2 | 0 | Windy Plains |
| Elder Vampire | 82 | Block | 2.3 | 2.272 – 2.399 | 1.888 – 2.67 | Defence (6.917), Hitpoints (2.3) | 51.9 | 0 | Dreary Barrens |
| Scar Golem | 82 | Slash | 0.551 | 0.608 – 2.159 | 0.492 – 2.822 | Attack (0.497), Strength (1.16), Hitpoints (0.551) | 11.9 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Slash | 2.096 | 2.072 – 2.183 | 1.724 – 2.431 | Attack (1.891), Strength (4.412), Hitpoints (2.096) | 40.5 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Stab | 0.734 | 0.833 – 1.521 | 0.673 – 2.019 | Attack (2.206), Hitpoints (0.734) | 5.5 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Slash | 0.406 | 0.419 – 0.462 | 0.349 – 0.671 | Attack (0.366), Strength (0.855), Hitpoints (0.406) | 4 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Crush | 0.679 | 0.709 – 0.784 | 0.586 – 1.661 | Strength (2.041), Hitpoints (0.679) | 19.1 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Slash | 0.541 | 0.533 – 0.564 | 0.441 – 0.629 | Attack (0.488), Strength (1.139), Hitpoints (0.541) | 10.5 | 0 | Windy Plains |
| Black Dragon | 85 | Slash | 2.218 | 2.192 – 2.307 | 1.82 – 2.573 | Attack (2.001), Strength (4.669), Hitpoints (2.218) | 40.6 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Slash | 2.091 | 2.063 – 2.174 | 1.715 – 2.428 | Attack (1.887), Strength (4.402), Hitpoints (2.091) | 37 | 0 | Windy Plains |
| Blood Imp | 86 | Block | 1.87 | 1.847 – 1.946 | 1.537 – 2.174 | Defence (5.625), Hitpoints (1.87) | 34.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Crush | 1.159 | 1.143 – 1.208 | 0.946 – 1.348 | Strength (3.485), Hitpoints (1.159) | 20.2 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Slash | 1.932 | 1.91 – 2.012 | 1.589 – 2.249 | Attack (1.743), Strength (4.067), Hitpoints (1.932) | 31.7 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Stab | 1.736 | 1.71 – 1.803 | 1.416 – 2.009 | Attack (5.222), Hitpoints (1.736) | 27.6 | 0 | Bloodlands |
| Emerald Dragon | 88 | Slash | 2.081 | 2.054 – 2.16 | 1.706 – 2.414 | Attack (1.877), Strength (4.38), Hitpoints (2.081) | 32.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Stab | 1.676 | 1.648 – 1.743 | 1.368 – 1.944 | Attack (5.039), Hitpoints (1.676) | 23.3 | 0 | Bloodlands |
| Drowned Crewman | 89 | Stab | 1.927 | 1.897 – 1.998 | 1.574 – 2.232 | Attack (5.795), Hitpoints (1.927) | 33.2 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Slash | 2.297 | 2.268 – 2.385 | 1.884 – 2.665 | Attack (2.072), Strength (4.836), Hitpoints (2.297) | 31.9 | 0 | Bloodlands |
| Blood Summoner | 90 | Crush | 1.056 | 1.038 – 1.1 | 0.862 – 1.225 | Strength (3.176), Hitpoints (1.056) | 14.7 | 0.03 | Bloodlands |
| Drowned Rifleman | 90 | Slash | 2.434 | 2.406 – 2.538 | 2.001 – 2.824 | Attack (2.196), Strength (5.123), Hitpoints (2.434) | 40.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Slash | 1.877 | 1.84 – 1.945 | 1.528 – 2.176 | Attack (1.694), Strength (3.953), Hitpoints (1.877) | 7.7 | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Long-Range | 1.216 | 1.348 – 1.68 | 1.092 – 2.204 | Defence (1.097), Ranged (2.56), Hitpoints (1.216) | 35.8 | 0 | Dreary Barrens |
| Moongazer | 81 | Accurate | 0.918 | 0.956 – 1.05 | 0.791 – 1.772 | Ranged (2.761), Hitpoints (0.918) | 16.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Long-Range | 2.478 | 2.455 – 2.6 | 2.06 – 2.884 | Defence (2.236), Ranged (5.218), Hitpoints (2.478) | 53.7 | 0 | Windy Plains |
| Elder Vampire | 82 | Accurate | 1.289 | 1.272 – 1.338 | 1.052 – 1.495 | Ranged (3.876), Hitpoints (1.289) | 29.1 | 0 | Dreary Barrens |
| Scar Golem | 82 | Long-Range | 0.31 | 0.343 – 1.471 | 0.276 – 1.917 | Defence (0.28), Ranged (0.653), Hitpoints (0.31) | 6.7 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Accurate | 1.361 | 1.342 – 1.414 | 1.111 – 1.579 | Ranged (4.094), Hitpoints (1.361) | 26.3 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Powerful | 0.556 | 0.635 – 1.059 | 0.511 – 1.435 | Ranged (1.171), Strength (0.502), Hitpoints (0.556) | 4.2 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Accurate | 0.842 | 0.869 – 0.955 | 0.723 – 1.367 | Ranged (2.533), Hitpoints (0.842) | 8.3 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Powerful | 0.931 | 0.974 – 1.079 | 0.806 – 2.602 | Ranged (1.96), Strength (0.84), Hitpoints (0.931) | 26.2 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Long-Range | 2.128 | 2.104 – 2.221 | 1.75 – 2.47 | Defence (1.921), Ranged (4.481), Hitpoints (2.128) | 41.1 | 0 | Windy Plains |
| Black Dragon | 85 | Long-Range | 1.08 | 1.065 – 1.126 | 0.882 – 1.256 | Defence (0.974), Ranged (2.273), Hitpoints (1.08) | 19.7 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Powerful | 2.461 | 2.43 – 2.563 | 2.018 – 2.853 | Ranged (5.182), Strength (2.221), Hitpoints (2.461) | 43.5 | 0 | Windy Plains |
| Blood Imp | 86 | Accurate | 0.883 | 0.869 – 0.92 | 0.722 – 1.025 | Ranged (2.657), Hitpoints (0.883) | 16.2 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Powerful | 2.119 | 2.091 – 2.203 | 1.738 – 2.457 | Ranged (4.461), Strength (1.912), Hitpoints (2.119) | 37 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Accurate | 1.215 | 1.196 – 1.266 | 0.992 – 1.409 | Ranged (3.654), Hitpoints (1.215) | 19.9 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Powerful | 0.969 | 0.953 – 1.01 | 0.791 – 1.124 | Ranged (2.04), Strength (0.874), Hitpoints (0.969) | 15.4 | 0 | Bloodlands |
| Emerald Dragon | 88 | Long-Range | 0.979 | 0.966 – 1.021 | 0.8 – 1.139 | Defence (0.884), Ranged (2.062), Hitpoints (0.979) | 15.2 | 0 | Gemstone Pinnacles |
| Blood Reaper | 89 | Powerful | 0.917 | 0.904 – 0.956 | 0.748 – 1.065 | Ranged (1.93), Strength (0.827), Hitpoints (0.917) | 12.7 | 0.02 | Bloodlands |
| Drowned Crewman | 89 | Powerful | 1.148 | 1.13 – 1.197 | 0.938 – 1.332 | Ranged (2.417), Strength (1.036), Hitpoints (1.148) | 19.8 | 0.06 | Shipwreck Isles |
| Blood Fiend | 90 | Powerful | 1.033 | 1.015 – 1.075 | 0.843 – 1.198 | Ranged (2.174), Strength (0.932), Hitpoints (1.033) | 14.3 | 0 | Bloodlands |
| Blood Summoner | 90 | Powerful | 1.98 | 1.946 – 2.055 | 1.615 – 2.29 | Ranged (4.168), Strength (1.786), Hitpoints (1.98) | 27.5 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Accurate | 0.937 | 0.924 – 0.977 | 0.765 – 1.088 | Ranged (2.818), Hitpoints (0.937) | 15.7 | 0 | Shipwreck Isles |
| King Black Dragon | 90 | Long-Range | 0.837 | 0.819 – 0.866 | 0.68 – 0.971 | Defence (0.755), Ranged (1.761), Hitpoints (0.837) | 3.4 | 0 | Black Dragon's Lair (dungeon) |
| Dreadspine | 81 | Empowered | 0.495 | 0.546 – 0.836 | 0.443 – 1.1 | Magic (1.488), Hitpoints (0.495) | 14.6 | 0 | Dreary Barrens |
| Moongazer | 81 | Empowered | 0.364 | 0.377 – 0.416 | 0.314 – 0.762 | Magic (1.095), Hitpoints (0.364) | 6.6 | 0 | Moonscarred Crater |
| Zephyr | 81 | Empowered | 0.535 | 0.528 – 0.558 | 0.437 – 0.622 | Magic (1.611), Hitpoints (0.535) | 11.6 | 0 | Windy Plains |
| Elder Vampire | 82 | Focused | 1.933 | 1.908 – 2.012 | 1.587 – 2.242 | Defence (1.744), Magic (4.069), Hitpoints (1.933) | 43.6 | 0 | Dreary Barrens |
| Scar Golem | 82 | Empowered | 0.732 | 0.807 – 2.369 | 0.655 – 3.084 | Magic (2.201), Hitpoints (0.732) | 15.8 | 0 | Moonscarred Crater |
| Elder Wyvern | 83 | Empowered | 1.994 | 1.967 – 2.073 | 1.636 – 2.313 | Magic (5.998), Hitpoints (1.994) | 38.6 | 0 | Gemstone Pinnacles |
| Eraxi, the Blighted Scar | 83 | Focused | 0.799 | 0.907 – 1.566 | 0.733 – 2.09 | Defence (0.721), Magic (1.681), Hitpoints (0.799) | 6 | 0 | Blighted Scar (dungeon) |
| Qazarak, the Shiftsand Guardian | 83 | Empowered | 0.329 | 0.34 – 0.375 | 0.283 – 0.565 | Magic (0.99), Hitpoints (0.329) | 3.2 | 0 | Shiftsand Ruins (dungeon) |
| Shiftsand Guardian Sentinel | 83 | Empowered | 0.382 | 0.399 – 0.442 | 0.328 – 1 | Magic (1.148), Hitpoints (0.382) | 10.8 | 0 | Shiftsand Ruins (dungeon) |
| Tornadic Elemental | 83 | Empowered | 0.504 | 0.497 – 0.527 | 0.412 – 0.591 | Magic (1.515), Hitpoints (0.504) | 9.7 | 0 | Windy Plains |
| Black Dragon | 85 | Empowered | 0.412 | 0.407 – 0.43 | 0.336 – 0.48 | Magic (1.24), Hitpoints (0.412) | 7.5 | 0 | Gemstone Pinnacles |
| Wind Ripper Drake | 85 | Empowered | 0.434 | 0.427 – 0.452 | 0.353 – 0.503 | Magic (1.304), Hitpoints (0.434) | 7.7 | 0 | Windy Plains |
| Blood Imp | 86 | Focused | 1.455 | 1.44 – 1.514 | 1.193 – 1.691 | Defence (1.313), Magic (3.064), Hitpoints (1.455) | 26.6 | 0 | Bloodlands |
| Sapphire Dragon | 86 | Empowered | 0.621 | 0.612 – 0.647 | 0.506 – 0.723 | Magic (1.867), Hitpoints (0.621) | 10.8 | 0 | Gemstone Pinnacles |
| Ruby Dragon | 87 | Empowered | 1.908 | 1.883 – 1.981 | 1.565 – 2.213 | Magic (5.738), Hitpoints (1.908) | 31.3 | 0 | Gemstone Pinnacles |
| Blood Hound | 88 | Focused | 1.34 | 1.315 – 1.393 | 1.094 – 1.554 | Defence (1.209), Magic (2.821), Hitpoints (1.34) | 21.3 | 0 | Bloodlands |
| Emerald Dragon | 88 | Empowered | 0.375 | 0.369 – 0.39 | 0.305 – 0.435 | Magic (1.128), Hitpoints (0.375) | 5.8 | 0.03 | Gemstone Pinnacles |
| Blood Reaper | 89 | Focused | 1.351 | 1.33 – 1.409 | 1.104 – 1.567 | Defence (1.219), Magic (2.845), Hitpoints (1.351) | 18.8 | 0 | Bloodlands |
| Drowned Crewman | 89 | Focused | 1.657 | 1.621 – 1.717 | 1.351 – 1.917 | Defence (1.495), Magic (3.488), Hitpoints (1.657) | 28.6 | 0 | Shipwreck Isles |
| Blood Fiend | 90 | Empowered | 0.314 | 0.309 – 0.327 | 0.255 – 0.365 | Magic (0.945), Hitpoints (0.314) | 4.4 | 0.04 | Bloodlands |
| Blood Summoner | 90 | Empowered | 0.562 | 0.553 – 0.586 | 0.457 – 0.652 | Magic (1.689), Hitpoints (0.562) | 7.8 | 0 | Bloodlands |
| Drowned Rifleman | 90 | Empowered | 0.406 | 0.4 – 0.423 | 0.33 – 0.471 | Magic (1.22), Hitpoints (0.406) | 6.8 | 0.52 | Shipwreck Isles |
| King Black Dragon | 90 | Empowered | 0.311 | 0.304 – 0.322 | 0.252 – 0.36 | Magic (0.934), Hitpoints (0.311) | 1.3 | 0.04 | Black Dragon's Lair (dungeon) |

### Mốc 99 (quái lv 91–99)

Đồ mốc 99 (mọi skill combat = 99; Hitpoints ≥ 10). Food: Whale (2010 HP). Magic: spell chọn theo nguyên tố từng quái (cột Đồ).

| Style | Giáp | Vũ khí |
|---|---|---|
| Melee | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Dragonrune Boots, Dragonrune Gloves, Black Dragonscale Shield | Black Dragon Spear, Dragonrune Greatsword, Storm Fang 2H Sword |
| Ranged | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Caribou Leather Boots, Griffin Vambraces | Black Dragon Bow + Spectre Arrows, Storm Lynx 2H Crossbow + Jadestone Bolts |
| Magic | Storm Dragonhide Cowl, Storm Dragonhide Body, Storm Dragonhide Chaps, Elemental Wizard Boots, Spectre Mitts | Storm Elemental Staff, Spectre Wand |

78 dòng: quái lv 91–99 × style, stance cho Hitpoints XP/s P50 cao nhất. Đồ, máu mất, food, ammo/rune: xem tab XP/giây của Attack/Strength/Defence/Ranged/Magic.

| Quái | Lv | Stance | Hitpoints XP/s (P50) | P40–P60 | P10–P90 | XP/s P50 từng skill | Giết/giờ | Chết/giờ | Nơi |
|---|---|---|---|---|---|---|---|---|---|
| Drowned Possessor | 91 | Slash | 0.916 | 0.903 – 0.954 | 0.748 – 1.063 | Attack (0.826), Strength (1.928), Hitpoints (0.916) | 14.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Stab | 2.114 | 2.081 – 2.194 | 1.725 – 2.448 | Attack (6.356), Hitpoints (2.114) | 34 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Crush | 1.904 | 1.869 – 1.981 | 1.554 – 2.208 | Strength (5.726), Hitpoints (1.904) | 13.9 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Crush | 2.222 | 2.194 – 2.307 | 1.823 – 2.578 | Strength (6.683), Hitpoints (2.222) | 34.4 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Slash | 2.548 | 2.515 – 2.652 | 2.089 – 2.953 | Attack (2.299), Strength (5.363), Hitpoints (2.548) | 46.6 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Slash | 0.002 | 0.002 – 2.053 | 0.002 – 2.686 | Attack (0.002), Strength (0.004), Hitpoints (0.002) | 0 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Slash | 0.647 | 0.714 – 1.721 | 0.577 – 2.26 | Attack (0.584), Strength (1.361), Hitpoints (0.647) | 10.6 | 0 | Storm Valley |
| Storm Dragon | 92 | Slash | 2.296 | 2.242 – 2.375 | 1.875 – 2.664 | Attack (2.072), Strength (4.834), Hitpoints (2.296) | 14.8 | 0 | Storm Valley |
| Storm Elemental | 92 | Slash | 0.728 | 0.719 – 0.759 | 0.595 – 0.85 | Attack (0.657), Strength (1.533), Hitpoints (0.728) | 12.6 | 0 | Storm Valley |
| Storm Fang | 92 | Block | 2.231 | 2.2 – 2.317 | 1.83 – 2.585 | Defence (6.709), Hitpoints (2.231) | 40.8 | 0 | Storm Valley |
| Storm Lynx | 92 | Slash | 2.29 | 2.263 – 2.389 | 1.879 – 2.659 | Attack (2.066), Strength (4.821), Hitpoints (2.29) | 44.3 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Slash | 2.522 | 2.49 – 2.626 | 2.07 – 2.926 | Attack (2.276), Strength (5.31), Hitpoints (2.522) | 43.8 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Slash | 2.03 | 2.006 – 2.116 | 1.671 – 2.359 | Attack (1.832), Strength (4.275), Hitpoints (2.03) | 36.2 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Stab | 1.872 | 1.847 – 1.944 | 1.534 – 2.169 | Attack (5.63), Hitpoints (1.872) | 34.9 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Slash | 1.393 | 1.533 – 2.496 | 1.248 – 3.229 | Attack (1.257), Strength (2.933), Hitpoints (1.393) | 30.2 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Slash | 0.493 | 0.544 – 1.342 | 0.44 – 1.762 | Attack (0.445), Strength (1.037), Hitpoints (0.493) | 10.4 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Slash | 0.707 | 0.696 – 0.737 | 0.577 – 0.82 | Attack (0.638), Strength (1.488), Hitpoints (0.707) | 12 | 0.4 | Kelsarin Wastes |
| Krakeling | 94 | Slash | 2.01 | 1.974 – 2.09 | 1.641 – 2.332 | Attack (1.813), Strength (4.231), Hitpoints (2.01) | 21.3 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Slash | 0.744 | 0.82 – 2.248 | 0.666 – 2.937 | Attack (0.671), Strength (1.565), Hitpoints (0.744) | 15.1 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Slash | 0.999 | 1.1 – 2.571 | 0.895 – 3.354 | Attack (0.901), Strength (2.103), Hitpoints (0.999) | 19.9 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Slash | 0.319 | 0.352 – 1.272 | 0.284 – 1.675 | Attack (0.288), Strength (0.672), Hitpoints (0.319) | 5.8 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Stab | 1.796 | 1.762 – 1.867 | 1.467 – 2.084 | Attack (5.402), Hitpoints (1.796) | 19.7 | 0 | Drowned Abyss |
| Drowned One | 95 | Crush | 1.111 | 1.093 – 1.158 | 0.907 – 1.289 | Strength (3.342), Hitpoints (1.111) | 14.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Slash | 2.452 | 2.42 – 2.546 | 2.008 – 2.844 | Attack (2.212), Strength (5.162), Hitpoints (2.452) | 30.9 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Crush | 1.113 | 1.091 – 1.156 | 0.907 – 1.289 | Strength (3.346), Hitpoints (1.113) | 11.6 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Slash | 0.568 | 0.555 – 0.588 | 0.461 – 0.658 | Attack (0.512), Strength (1.196), Hitpoints (0.568) | 0.8 | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Long-Range | 1.937 | 1.912 – 2.014 | 1.588 – 2.255 | Defence (1.748), Ranged (4.078), Hitpoints (1.937) | 31.2 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Powerful | 1.341 | 1.327 – 1.403 | 1.105 – 1.567 | Ranged (2.822), Strength (1.21), Hitpoints (1.341) | 21.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Powerful | 2.133 | 2.095 – 2.219 | 1.742 – 2.475 | Ranged (4.491), Strength (1.925), Hitpoints (2.133) | 15.6 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Powerful | 1.573 | 1.551 – 1.635 | 1.284 – 1.825 | Ranged (3.312), Strength (1.419), Hitpoints (1.573) | 24.3 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Powerful | 1.217 | 1.204 – 1.274 | 1.004 – 1.421 | Ranged (2.561), Strength (1.098), Hitpoints (1.217) | 22.2 | 0 | Kelsarin Wastes |
| Sand Wurm | 92 | Powerful | 0 | 0 – 1.11 | 0 – 1.455 | Ranged (0), Strength (0), Hitpoints (0) | — | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Long-Range | 0.301 | 0.332 – 0.857 | 0.267 – 1.134 | Defence (0.271), Ranged (0.633), Hitpoints (0.301) | 4.9 | 0 | Storm Valley |
| Storm Dragon | 92 | Long-Range | 1.136 | 1.115 – 1.181 | 0.925 – 1.317 | Defence (1.025), Ranged (2.392), Hitpoints (1.136) | 7.3 | 0 | Storm Valley |
| Storm Elemental | 92 | Long-Range | 1.595 | 1.577 – 1.665 | 1.313 – 1.861 | Defence (1.439), Ranged (3.358), Hitpoints (1.595) | 27.7 | 0 | Storm Valley |
| Storm Fang | 92 | Accurate | 0.925 | 0.912 – 0.964 | 0.756 – 1.074 | Ranged (2.781), Hitpoints (0.925) | 16.9 | 0 | Storm Valley |
| Storm Lynx | 92 | Long-Range | 1.175 | 1.16 – 1.227 | 0.966 – 1.372 | Defence (1.06), Ranged (2.473), Hitpoints (1.175) | 22.7 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Long-Range | 0.875 | 0.864 – 0.912 | 0.716 – 1.021 | Defence (0.789), Ranged (1.842), Hitpoints (0.875) | 15.2 | 0 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Accurate | 1.278 | 1.256 – 1.33 | 1.044 – 1.483 | Ranged (3.844), Hitpoints (1.278) | 22.8 | 0.33 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Powerful | 1.095 | 1.083 – 1.145 | 0.902 – 1.28 | Ranged (2.305), Strength (0.988), Hitpoints (1.095) | 20.4 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Long-Range | 1.003 | 1.113 – 1.834 | 0.899 – 2.415 | Defence (0.905), Ranged (2.112), Hitpoints (1.003) | 21.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Long-Range | 1.16 | 1.282 – 2.204 | 1.039 – 2.863 | Defence (1.047), Ranged (2.442), Hitpoints (1.16) | 24.5 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Long-Range | 1.522 | 1.508 – 1.596 | 1.257 – 1.777 | Defence (1.373), Ranged (3.204), Hitpoints (1.522) | 25.9 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Accurate | 1.224 | 1.201 – 1.273 | 0.999 – 1.419 | Ranged (3.682), Hitpoints (1.224) | 13 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Long-Range | 0.504 | 0.556 – 1.633 | 0.45 – 2.131 | Defence (0.455), Ranged (1.062), Hitpoints (0.504) | 10.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Powerful | 0.705 | 0.777 – 1.901 | 0.63 – 2.483 | Ranged (1.483), Strength (0.636), Hitpoints (0.705) | 14 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Long-Range | 0.902 | 0.995 – 2.141 | 0.808 – 2.801 | Defence (0.814), Ranged (1.899), Hitpoints (0.902) | 16.5 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Powerful | 1.061 | 1.043 – 1.103 | 0.865 – 1.229 | Ranged (2.233), Strength (0.957), Hitpoints (1.061) | 11.6 | 0 | Drowned Abyss |
| Drowned One | 95 | Powerful | 2.195 | 2.169 – 2.287 | 1.8 – 2.557 | Ranged (4.62), Strength (1.98), Hitpoints (2.195) | 28.3 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Long-Range | 0.845 | 0.831 – 0.879 | 0.688 – 0.98 | Defence (0.762), Ranged (1.778), Hitpoints (0.845) | 10.6 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Powerful | 2.218 | 2.185 – 2.307 | 1.811 – 2.574 | Ranged (4.67), Strength (2.002), Hitpoints (2.218) | 23.1 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Long-Range | 1.293 | 1.266 – 1.338 | 1.05 – 1.5 | Defence (1.167), Ranged (2.723), Hitpoints (1.293) | 1.8 | 0 | Kraken's Domain (dungeon) |
| Drowned Possessor | 91 | Empowered | 0.856 | 0.844 – 0.892 | 0.699 – 0.997 | Magic (2.574), Hitpoints (0.856) | 13.8 | 0 | Shipwreck Isles |
| Drowned Quartermaster | 91 | Focused | 1.902 | 1.877 – 1.975 | 1.556 – 2.206 | Defence (1.716), Magic (4.004), Hitpoints (1.902) | 30.6 | 0 | Shipwreck Isles |
| Sanguis, the Crimson Arcanist | 91 | Empowered | 0.662 | 0.65 – 0.69 | 0.539 – 0.769 | Magic (1.993), Hitpoints (0.662) | 4.8 | 0 | Blood Sanctum (dungeon) |
| Drowned Pirate Captain | 92 | Empowered | 2.632 | 2.596 – 2.739 | 2.159 – 3.053 | Magic (7.916), Hitpoints (2.632) | 40.7 | 0 | Shipwreck Isles |
| Kelsarin Skirmisher | 92 | Empowered | 0.449 | 0.443 – 0.468 | 0.366 – 0.522 | Magic (1.351), Hitpoints (0.449) | 8.2 | 0.37 | Kelsarin Wastes |
| Sand Wurm | 92 | Empowered | 0.067 | 0.074 – 2.442 | 0.059 – 3.192 | Magic (0.202), Hitpoints (0.067) | 0.1 | 0 | Wurm Hunt (dungeon) |
| Storm Beast | 92 | Empowered | 0.651 | 0.718 – 1.754 | 0.581 – 2.3 | Magic (1.957), Hitpoints (0.651) | 10.7 | 0 | Storm Valley |
| Storm Dragon | 92 | Empowered | 0.484 | 0.474 – 0.501 | 0.393 – 0.562 | Magic (1.456), Hitpoints (0.484) | 3.1 | 0 | Storm Valley |
| Storm Elemental | 92 | Empowered | 0.684 | 0.674 – 0.713 | 0.558 – 0.796 | Magic (2.057), Hitpoints (0.684) | 11.9 | 0 | Storm Valley |
| Storm Fang | 92 | Focused | 1.6 | 1.58 – 1.66 | 1.31 – 1.856 | Defence (1.443), Magic (3.368), Hitpoints (1.6) | 29.3 | 0 | Storm Valley |
| Storm Lynx | 92 | Empowered | 0.506 | 0.499 – 0.528 | 0.412 – 0.589 | Magic (1.523), Hitpoints (0.506) | 9.8 | 0 | Storm Valley |
| Kelsarin Archer | 93 | Empowered | 0.442 | 0.436 – 0.462 | 0.36 – 0.514 | Magic (1.33), Hitpoints (0.442) | 7.7 | 0.47 | Kelsarin Wastes |
| Kelsarin Mauler | 93 | Empowered | 2.352 | 2.323 – 2.452 | 1.933 – 2.729 | Magic (7.072), Hitpoints (2.352) | 41.9 | 0 | Kelsarin Wastes |
| Kelsarin Wastelander | 93 | Focused | 1.383 | 1.36 – 1.436 | 1.128 – 1.602 | Defence (1.248), Magic (2.911), Hitpoints (1.383) | 25.8 | 0 | Kelsarin Wastes |
| Dracolith | 94 | Empowered | 0.449 | 0.495 – 0.95 | 0.4 – 1.25 | Magic (1.35), Hitpoints (0.449) | 9.7 | 0 | Dracolith Caverns |
| Dracolith Wyrm | 94 | Empowered | 0.564 | 0.624 – 1.233 | 0.503 – 1.624 | Magic (1.695), Hitpoints (0.564) | 11.9 | 0 | Dracolith Caverns |
| Kelsarin Warmage | 94 | Empowered | 0.652 | 0.643 – 0.679 | 0.533 – 0.76 | Magic (1.96), Hitpoints (0.652) | 11.1 | 0 | Kelsarin Wastes |
| Krakeling | 94 | Empowered | 2.314 | 2.28 – 2.404 | 1.888 – 2.684 | Magic (6.958), Hitpoints (2.314) | 24.6 | 0 | Drowned Abyss |
| Dracolith Ravager | 95 | Empowered | 1.095 | 1.204 – 2.655 | 0.981 – 3.435 | Magic (3.292), Hitpoints (1.095) | 22.3 | 0 | Dracolith Caverns |
| Dracolith Spitfire | 95 | Empowered | 0.242 | 0.268 – 0.861 | 0.215 – 1.136 | Magic (0.728), Hitpoints (0.242) | 4.8 | 0 | Dracolith Caverns |
| Dracolith Tyrant | 95 | Empowered | 0.405 | 0.447 – 1.182 | 0.36 – 1.557 | Magic (1.217), Hitpoints (0.405) | 7.4 | 0 | Dracolith Caverns |
| Drowned Flayer | 95 | Focused | 1.498 | 1.473 – 1.56 | 1.224 – 1.737 | Defence (1.351), Magic (3.153), Hitpoints (1.498) | 16.4 | 0 | Drowned Abyss |
| Drowned One | 95 | Empowered | 0.714 | 0.704 – 0.744 | 0.582 – 0.829 | Magic (2.148), Hitpoints (0.714) | 9.2 | 0 | Drowned Abyss |
| Drowned Vessel | 95 | Empowered | 0.424 | 0.416 – 0.441 | 0.345 – 0.492 | Magic (1.275), Hitpoints (0.424) | 5.3 | 0 | Drowned Abyss |
| Drowned Overmind | 96 | Empowered | 0.712 | 0.7 – 0.74 | 0.58 – 0.826 | Magic (2.142), Hitpoints (0.712) | 7.4 | 0 | Drowned Abyss |
| Kraken, the Drowned Overlord | 96 | Empowered | 0.532 | 0.52 – 0.551 | 0.432 – 0.617 | Magic (1.601), Hitpoints (0.532) | 0.8 | 0 | Kraken's Domain (dungeon) |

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
