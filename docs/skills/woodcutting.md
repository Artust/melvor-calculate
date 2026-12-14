# Woodcutting

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 


## Tổng quan

- Nhóm: **Gathering**
- Điều kiện unlock: Không (mở sẵn)
- Level tối đa: 99 (bảng XP: [xp-table](../core/xp-table.md))
- Pet: Woody

Each swing deals one base damage and XP arrives when the tree falls. Compare XP against health times swing interval. Double damage, weak spots and instant cuts reduce expected swings, while output doubling changes logs per cut. Stock logs for Firemaking and Fletching before committing every cut to the highest XP rate.

## Recipes / Actions

### Tree

| Lv | Cây | XP | Interval | HP | Sản phẩm | Drop mỗi hit | Drop mỗi lần chặt | Yêu cầu khác |
|---|---|---|---|---|---|---|---|---|
| 1 | Normal Tree | 3 | 1s | 3 | 1× Normal Log | 1× Bird Nest (0.25%) |  |  |
| 10 | Oak Tree | 8 | 1s | 4 | 1× Oak Log | 1× Bird Nest (0.25%) | 1× Oak Tree Seed (0.1%) |  |
| 25 | Willow Tree | 17 | 1s | 5 | 1× Willow Log | 1× Bird Nest (0.25%) | 1× Willow Tree Seed (0.09%) |  |
| 35 | Teak Tree | 22 | 1s | 6 | 1× Teak Log | 1× Bird Nest (0.25%) | 1× Teak Tree Seed (0.09%) |  |
| 45 | Maple Tree | 35 | 1s | 8 | 1× Maple Log | 1× Bird Nest (0.25%) | 1× Maple Tree Seed (0.09%) |  |
| 55 | Mahogany Tree | 51 | 1s | 10 | 1× Mahogany Log | 1× Bird Nest (0.25%) | 1× Mahogany Tree Seed (0.09%) |  |
| 60 | Yew Tree | 83 | 1s | 14 | 1× Yew Log | 1× Eagle Nest (0.15%) | 1× Yew Tree Seed (0.08%) |  |
| 75 | Magic Tree | 135 | 1s | 20 | 1× Magic Log | 1× Eagle Nest (0.15%) | 1× Magic Tree Seed (0.08%) |  |
| 80 | Ashen Tree | 121 | 1s | 14 | 1× Ashen Log | 1× Bird Nest (0.08%), 1× Eagle Nest (0.08%) | 1× Ashen Tree Seed (0.17%) | Agility Course Completed: Ashen Lands Trail ≥ 50 |
| 85 | Hard Oak Tree | 146 | 1s | 22 | 1× Hard Oak Log | 1× Eagle Nest (0.15%) | 1× Hard Oak Tree Seed (0.08%) |  |
| 92 | Redwood Tree | 168 | 1s | 26 | 1× Redwood Log | 1× Eagle Nest (0.15%), 1× Drake Nest (0.02%) | 1× Redwood Tree Seed (0.08%) |  |


### Bush

| Lv | Cây | XP | Interval | HP | Sản phẩm | Drop mỗi hit | Drop mỗi lần chặt | Yêu cầu khác |
|---|---|---|---|---|---|---|---|---|
| 5 | Flax Bush | 3 | 1s | 2 | 1× Flax | 1× Stick (25%) |  |  |
| 20 | Ambervine Bush | 4 | 1s | 2 | 1× Ambervine Leaf | 1× Stick (50%) |  |  |
| 50 | Spikemoss Shrub | 8 | 1s | 2 | 1× Spikemoss Leaf | 1× Stick (75%) |  |  |
| 80 | Duskleaf Bush | 12 | 1s | 2 | 1× Duskleaf | 2× Stick (75%) |  |  |


### Quests

| Lv | Cây | XP | Interval | HP | Sản phẩm | Drop mỗi hit | Drop mỗi lần chặt | Yêu cầu khác |
|---|---|---|---|---|---|---|---|---|
| 10 | Wood Debris | 50 | 1s | 30 | 10× Oak Log |  |  |  |
| 25 | Fortress Wall | 42 | 1s | 50 | 20× Willow Log |  |  |  |
| 25 | Damaged Fortress Wall | 42 | 1s | 50 | 20× Willow Log |  |  | Toolbelt có Reinforced Woodcutter's Axe |
| 30 | Treant Remains | 50 | 1s | 12 | 1× Treant Remains |  |  |  |
| 39 | Fort Gate | 59 | 1s | 100 | 30× Teak Log |  |  |  |
| 45 | Warped Cacti | 59 | 1s | 10 | 1× Warped Cacti Water |  |  | Toolbelt có Filtered Vial |
| 69 | Soulroot | 59 | 1s | 10 | 1× Soulroot |  |  |  |



## XP/giây

_(Nguồn: bảng xếp hạng của wiki trong game data, tính từ công thức game, kiểm Monte Carlo.)_ Base rate: không tính modifier, đồ, potion, mastery. ⚠ = còn yêu cầu ngoài level skill.

### Trung bình theo giai đoạn

XP/s trung bình khi lên hết giai đoạn = tổng XP / tổng thời gian, luôn dùng action tốt nhất ở mỗi level.

| Giai đoạn | XP/s trung bình |
|---|---|
| Level 1 → 30 | 2.278 |
| Level 30 → 60 | 4.462 |
| Level 60 → 80 | 6.274 |
| Level 80 → 99 | 8.643 |

### Lộ trình theo level

Action XP/s cao nhất mở được ở mỗi level (chỉ xét level skill).

| Level | Action tốt nhất | XP/s | Yêu cầu khác |
|---|---|---|---|
| 1–4 | Normal Tree | 1 |  |
| 5–9 | Flax Bush | 1.5 |  |
| 10–24 | Oak Tree | 2 |  |
| 25–34 | Willow Tree | 3.4 |  |
| 35–44 | Teak Tree | 3.667 |  |
| 45–54 | Maple Tree | 4.375 |  |
| 55–59 | Mahogany Tree | 5.1 |  |
| 60–74 | Yew Tree | 5.929 |  |
| 75–79 | Magic Tree | 6.75 |  |
| 80–99 | Ashen Tree | 8.643 | ⚠ Agility Course Completed: Ashen Lands Trail ≥ 50 |

### Xếp hạng action

15 action, xếp theo XP/s.

| Lv | Action | XP | Thời gian / lần | XP/s | Yêu cầu khác |
|---|---|---|---|---|---|
| 80 | Ashen Tree | 121 | 14s | 8.643 | ⚠ Agility Course Completed: Ashen Lands Trail ≥ 50 |
| 75 | Magic Tree | 135 | 20s | 6.75 |  |
| 85 | Hard Oak Tree | 146 | 22s | 6.636 |  |
| 92 | Redwood Tree | 168 | 26s | 6.462 |  |
| 80 | Duskleaf Bush | 12 | 2s | 6 |  |
| 60 | Yew Tree | 83 | 14s | 5.929 |  |
| 55 | Mahogany Tree | 51 | 10s | 5.1 |  |
| 45 | Maple Tree | 35 | 8s | 4.375 |  |
| 50 | Spikemoss Shrub | 8 | 2s | 4 |  |
| 35 | Teak Tree | 22 | 6s | 3.667 |  |
| 25 | Willow Tree | 17 | 5s | 3.4 |  |
| 10 | Oak Tree | 8 | 4s | 2 |  |
| 20 | Ambervine Bush | 4 | 2s | 2 |  |
| 5 | Flax Bush | 3 | 2s | 1.5 |  |
| 1 | Normal Tree | 3 | 3s | 1 |  |

### Giả định

- No save state, existing inventory, unlocked purchases or pets are assumed.
- Base rates omit modifiers and temporary events. Conditions remain in source records.
- Equipment shortlist is an editorial candidate list, not a globally optimal loadout.
- Access and secondary requirements remain binding even when a level checkpoint names a recipe.




## Tools / Toolbelt

### Slot

| Slot | Loại slot (FitsType) | Nhóm | Điều kiện mở |
|---|---|---|---|
| Woodcutting Helmet | Woodcutting Helmet | Helmet | Mở sẵn |
| Woodcutting Torso | Woodcutting Torso | Torso | Mở sẵn |
| Woodcutting Legs | Woodcutting Legs | Legs | Mở sẵn |
| Woodcutting Boots | Woodcutting Boots | Boots | Mở sẵn |
| Woodcutting Tool | Woodcutting Tool | Tool | Mở sẵn |
| Woodcutting Potion | Woodcutting Potion | Potion | Mở sẵn |
| Woodcutting Gloves | Woodcutting Gloves | Glove | Mở sẵn |
| Woodcutting Cape | Woodcutting Cape | Cape | Mở sẵn |
| Woodcutting Utility 1 | Woodcutting Utility | Utility Item | Mở sẵn |
| Woodcutting Utility 2 | Woodcutting Utility | Utility Item | Mastery Guild rank "Veteran Woodcutter" |


### Item đeo được (30)

| Item | Slot | Lv | Yêu cầu khác | Bonus | Tiêu hao khi dùng |
|---|---|---|---|---|---|
| Elite Woodcutting Boots | Woodcutting Boots |  |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting; +0.10% Bird Nest chance in Woodcutting; +0.10% Eagle Nest chance in Woodcutting; +0.01% "On Cut" item chance in Woodcutting |  |
| Intermediate Woodcutting Boots | Woodcutting Boots |  |  | +1.5% chance to deal double damage to Trees & Bushes in Woodcutting; +0.05% Bird Nest chance in Woodcutting; +0.05% Eagle Nest chance in Woodcutting |  |
| Novice Woodcutting Boots | Woodcutting Boots |  |  | +1% chance to deal double damage to Trees & Bushes in Woodcutting |  |
| Treesprout Boots | Woodcutting Boots |  |  | +0.01% "On Cut" item chance in Woodcutting; +3% Woodcutting XP |  |
| Woodcutters Gloves | Woodcutting Gloves |  |  | +3% chance to deal double damage to Trees & Bushes in Woodcutting; +3% Output Doubling chance in Woodcutting |  |
| Elite Woodcutting Hat | Woodcutting Helmet |  |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting; +0.10% Bird Nest chance in Woodcutting; +0.10% Eagle Nest chance in Woodcutting; +0.01% "On Cut" item chance in Woodcutting |  |
| Intermediate Woodcutting Hat | Woodcutting Helmet |  |  | +1.5% chance to deal double damage to Trees & Bushes in Woodcutting; +0.05% Bird Nest chance in Woodcutting; +0.05% Eagle Nest chance in Woodcutting |  |
| Novice Woodcutting Hat | Woodcutting Helmet |  |  | +1% chance to deal double damage to Trees & Bushes in Woodcutting |  |
| Elite Woodcutting Pants | Woodcutting Legs |  |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting; +0.10% Bird Nest chance in Woodcutting; +0.10% Eagle Nest chance in Woodcutting; +0.01% "On Cut" item chance in Woodcutting |  |
| Intermediate Woodcutting Pants | Woodcutting Legs |  |  | +1.5% chance to deal double damage to Trees & Bushes in Woodcutting; +0.05% Bird Nest chance in Woodcutting; +0.05% Eagle Nest chance in Woodcutting |  |
| Novice Woodcutting Pants | Woodcutting Legs |  |  | +1% chance to deal double damage to Trees & Bushes in Woodcutting |  |
| Filtered Vial | Woodcutting Potion |  |  |  | có |
| Super Woodcutting Potion P1-A | Woodcutting Potion |  |  | +8% chance to deal double damage to Trees & Bushes in Woodcutting; +0.12% Bird Nest chance in Woodcutting | có |
| Super Woodcutting Potion P2-A | Woodcutting Potion |  |  | +15% chance to deal double damage to Trees & Bushes in Woodcutting; +0.12% Bird Nest chance in Woodcutting | có |
| Super Woodcutting Potion P2-B  | Woodcutting Potion |  |  | +8% chance to deal double damage to Trees & Bushes in Woodcutting; +0.12% Bird Nest chance in Woodcutting; +0.05% "On Cut" item chance in Woodcutting | có |
| Woodcutting Potion P1-A | Woodcutting Potion |  |  | +4% chance to deal double damage to Trees & Bushes in Woodcutting | có |
| Woodcutting Potion P2-A | Woodcutting Potion |  |  | +8% chance to deal double damage to Trees & Bushes in Woodcutting | có |
| Woodcutting Potion P2-B | Woodcutting Potion |  |  | +4% chance to deal double damage to Trees & Bushes in Woodcutting; +0.12% Bird Nest chance in Woodcutting | có |
| Bushy Axe | Woodcutting Tool |  |  | +1 base primary product quantity from Bush in Woodcutting |  |
| Reinforced Woodcutter's Axe | Woodcutting Tool |  |  |  |  |
| Elite Woodcutting Body | Woodcutting Torso |  |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting; +0.10% Bird Nest chance in Woodcutting; +0.10% Eagle Nest chance in Woodcutting; +0.01% "On Cut" item chance in Woodcutting |  |
| Intermediate Woodcutting Body | Woodcutting Torso |  |  | +1.5% chance to deal double damage to Trees & Bushes in Woodcutting; +0.05% Bird Nest chance in Woodcutting; +0.05% Eagle Nest chance in Woodcutting |  |
| Novice Woodcutting Body | Woodcutting Torso |  |  | +1% chance to deal double damage to Trees & Bushes in Woodcutting |  |
| Astral Gold Topaz Amulet | Woodcutting Utility |  |  | +2% Output Doubling chance in Woodcutting |  |
| Astral Gold Topaz Ring | Woodcutting Utility |  |  | -2% Woodcutting interval |  |
| Astral Silver Topaz Amulet | Woodcutting Utility |  |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting |  |
| Astral Silver Topaz Ring | Woodcutting Utility |  |  | +2% Woodcutting XP |  |
| Feathers Flax Basket | Woodcutting Utility |  |  | +15% Output Doubling chance for Flax Bush only in Woodcutting |  |
| Tainted Treant Leaf | Woodcutting Utility |  |  | +0.05% "On Cut" item chance in Woodcutting |  |
| Wildebeast Stake | Woodcutting Utility |  |  | +4% chance to deal double damage to Trees & Bushes in Woodcutting | có |

Nguồn item: xem [items](../items/README.md).


## Mastery Guild

### Rank & bonus

| Rank | % điểm cần | Bonus mở khoá |
|---|---|---|
| Woodcutting Initiate | 0% |  |
| Apprentice Woodcutter | 5% | +10% Woodcutting XP |
| Journeyman Woodcutter | 10% | +10% chance to deal double damage to Trees & Bushes in Woodcutting |
| Skilled Woodcutter | 20% | +1 base Bird Nest quantity gained in Woodcutting; +1 base Eagle Nest quantity gained in Woodcutting |
| Veteran Woodcutter | 40% | Unlocks an extra Toolbelt Slot for this Skill; +10% Woodcutting XP; -20% Max HP for all Trees/Bushes in Woodcutting |
| Prime Woodcutter | 65% | Coming Soon |
| Expert Woodcutter | 100% | Coming Soon |


### Category task

| Category | Điểm cơ bản / task | Số task |
|---|---|---|
| Novice | 1 | 23 |
| Easy | 2 | 29 |
| Adept | 3 | 26 |
| Intermediate | 5 | 18 |
| Hard | 8 | 10 |
| Expert | 12 | 7 |
| **Tổng** |  | 113 |


### Danh sách task

#### Novice (23 task, 1 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 10 |
| 2 | Woodcutting Cut Tree ×200 (Recipe: Normal Tree) |
| 3 | Woodcutting Cut Tree ×200 (Recipe: Oak Tree) |
| 4 | Woodcutting Cut Tree ×200 (Recipe: Willow Tree) |
| 5 | Woodcutting Cut Tree ×200 (Recipe: Teak Tree) |
| 6 | Woodcutting Cut Tree ×200 (Recipe: Maple Tree) |
| 7 | Woodcutting Cut Tree ×200 (Recipe: Mahogany Tree) |
| 8 | Woodcutting Cut Tree ×200 (Recipe: Yew Tree) |
| 9 | Woodcutting Cut Tree ×250 (Recipe: Magic Tree) |
| 10 | Woodcutting Cut Tree ×150 (Recipe: Hard Oak Tree) |
| 11 | Woodcutting Cut Tree ×100 (Recipe: Redwood Tree) |
| 12 | Woodcutting Cut Tree ×500 (Recipe: Flax Bush) |
| 13 | Woodcutting Cut Tree ×500 (Recipe: Ambervine Bush) |
| 14 | Woodcutting Cut Tree ×500 (Recipe: Spikemoss Shrub) |
| 15 | Woodcutting Cut Tree ×500 (Recipe: Duskleaf Bush) |
| 16 | Đạt: Woodcutting Item Gained: Bird Nest ≥ 1 |
| 17 | Đạt: Woodcutting Item Gained: Eagle Nest ≥ 1 |
| 18 | Đạt: Woodcutting Item Gained: Drake Nest ≥ 1 |
| 19 | Đạt: Woodcutting Item Gained: Oak Tree Seed ≥ 1 |
| 20 | Woodcutting Damage Tree ×2,500 |
| 21 | Đạt: Woodcutting Item Gained: Stick ≥ 500 |
| 22 | Woodcutting Instant Cut ×250 |
| 23 | Action Gain Item Value ×125,000 (Currency: Gold Pieces) |


#### Easy (29 task, 2 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 30 |
| 2 | Woodcutting Cut Tree ×2,500 (Recipe: Normal Tree) |
| 3 | Woodcutting Cut Tree ×2,000 (Recipe: Oak Tree) |
| 4 | Woodcutting Cut Tree ×2,000 (Recipe: Willow Tree) |
| 5 | Woodcutting Cut Tree ×2,000 (Recipe: Teak Tree) |
| 6 | Woodcutting Cut Tree ×2,000 (Recipe: Maple Tree) |
| 7 | Woodcutting Cut Tree ×2,000 (Recipe: Mahogany Tree) |
| 8 | Woodcutting Cut Tree ×2,000 (Recipe: Yew Tree) |
| 9 | Woodcutting Cut Tree ×1,500 (Recipe: Hard Oak Tree) |
| 10 | Woodcutting Cut Tree ×1,000 (Recipe: Redwood Tree) |
| 11 | Woodcutting Cut Tree ×5,000 (Recipe: Flax Bush) |
| 12 | Woodcutting Cut Tree ×5,000 (Recipe: Ambervine Bush) |
| 13 | Woodcutting Cut Tree ×5,000 (Recipe: Spikemoss Shrub) |
| 14 | Woodcutting Cut Tree ×5,000 (Recipe: Duskleaf Bush) |
| 15 | Đạt: Woodcutting Item Gained: Bird Nest ≥ 50 |
| 16 | Đạt: Woodcutting Item Gained: Eagle Nest ≥ 150 |
| 17 | Đạt: Woodcutting Item Gained: Oak Tree Seed ≥ 3 |
| 18 | Đạt: Woodcutting Item Gained: Willow Tree Seed ≥ 1 |
| 19 | Đạt: Woodcutting Item Gained: Maple Tree Seed ≥ 1 |
| 20 | Đạt: Woodcutting Item Gained: Yew Tree Seed ≥ 1 |
| 21 | Đạt: Woodcutting Item Gained: Magic Tree Seed ≥ 1 |
| 22 | Đạt: Woodcutting Item Gained: Redwood Tree Seed ≥ 1 |
| 23 | Woodcutting Damage Tree ×15,000 |
| 24 | Đạt: Woodcutting Item Gained: Stick ≥ 5,000 |
| 25 | Đạt: Woodcutting Item Gained: Teak Tree Seed ≥ 1 |
| 26 | Đạt: Woodcutting Item Gained: Mahogany Tree Seed ≥ 1 |
| 27 | Đạt: Woodcutting Item Gained: Hard Oak Tree Seed ≥ 1 |
| 28 | Woodcutting Instant Cut ×2,000 |
| 29 | Action Gain Item Value ×750,000 (Currency: Gold Pieces) |


#### Adept (26 task, 3 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 60 |
| 2 | Woodcutting Cut Tree ×10,000 (Recipe: Teak Tree) |
| 3 | Woodcutting Cut Tree ×10,000 (Recipe: Maple Tree) |
| 4 | Woodcutting Cut Tree ×10,000 (Recipe: Mahogany Tree) |
| 5 | Woodcutting Cut Tree ×10,000 (Recipe: Yew Tree) |
| 6 | Woodcutting Cut Tree ×2,500 (Recipe: Magic Tree) |
| 7 | Woodcutting Cut Tree ×5,000 (Recipe: Hard Oak Tree) |
| 8 | Woodcutting Cut Tree ×4,000 (Recipe: Redwood Tree) |
| 9 | Woodcutting Cut Tree ×25,000 (Recipe: Spikemoss Shrub) |
| 10 | Woodcutting Cut Tree ×25,000 (Recipe: Duskleaf Bush) |
| 11 | Đạt: Woodcutting Item Gained: Bird Nest ≥ 250 |
| 12 | Đạt: Woodcutting Item Gained: Eagle Nest ≥ 500 |
| 13 | Đạt: Woodcutting Item Gained: Drake Nest ≥ 20 |
| 14 | Đạt: Woodcutting Item Gained: Oak Tree Seed ≥ 10 |
| 15 | Đạt: Woodcutting Item Gained: Willow Tree Seed ≥ 8 |
| 16 | Đạt: Woodcutting Item Gained: Maple Tree Seed ≥ 5 |
| 17 | Đạt: Woodcutting Item Gained: Yew Tree Seed ≥ 5 |
| 18 | Đạt: Woodcutting Item Gained: Magic Tree Seed ≥ 5 |
| 19 | Đạt: Woodcutting Item Gained: Redwood Tree Seed ≥ 3 |
| 20 | Woodcutting Damage Tree ×50,000 |
| 21 | Đạt: Woodcutting Item Gained: Stick ≥ 25,000 |
| 22 | Đạt: Woodcutting Item Gained: Teak Tree Seed ≥ 5 |
| 23 | Đạt: Woodcutting Item Gained: Mahogany Tree Seed ≥ 5 |
| 24 | Đạt: Woodcutting Item Gained: Hard Oak Tree Seed ≥ 5 |
| 25 | Woodcutting Instant Cut ×8,000 |
| 26 | Action Gain Item Value ×3,000,000 (Currency: Gold Pieces) |


#### Intermediate (18 task, 5 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 80 |
| 2 | Woodcutting Cut Tree ×10,000 (Recipe: Magic Tree) |
| 3 | Đạt: Woodcutting Item Gained: Drake Nest ≥ 50 |
| 4 | Đạt: Woodcutting Item Gained: Willow Tree Seed ≥ 24 |
| 5 | Đạt: Woodcutting Item Gained: Maple Tree Seed ≥ 20 |
| 6 | Đạt: Woodcutting Item Gained: Yew Tree Seed ≥ 15 |
| 7 | Đạt: Woodcutting Item Gained: Magic Tree Seed ≥ 10 |
| 8 | Đạt: Woodcutting Item Gained: Redwood Tree Seed ≥ 6 |
| 9 | Woodcutting Damage Tree ×250,000 |
| 10 | Đạt: Woodcutting Item Gained: Stick ≥ 100,000 |
| 11 | Woodcutting Cut Tree ×10,000 (Recipe: Redwood Tree) |
| 12 | Đạt: Woodcutting Item Gained: Bird Nest ≥ 1,000 |
| 13 | Đạt: Woodcutting Item Gained: Teak Tree Seed ≥ 20 |
| 14 | Đạt: Woodcutting Item Gained: Mahogany Tree Seed ≥ 20 |
| 15 | Đạt: Woodcutting Item Gained: Hard Oak Tree Seed ≥ 10 |
| 16 | Woodcutting Cut Tree ×75,000 (Recipe: Duskleaf Bush) |
| 17 | Woodcutting Instant Cut ×15,000 |
| 18 | Action Gain Item Value ×6,000,000 (Currency: Gold Pieces) |


#### Hard (10 task, 8 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 92 |
| 2 | Woodcutting Damage Tree ×600,000 |
| 3 | Woodcutting Cut Tree ×20,000 (Recipe: Redwood Tree) |
| 4 | Đạt: Woodcutting Item Gained: Eagle Nest ≥ 1,500 |
| 5 | Đạt: Woodcutting Item Gained: Drake Nest ≥ 150 |
| 6 | Đạt: Woodcutting Item Gained: Magic Tree Seed ≥ 25 |
| 7 | Đạt: Woodcutting Item Gained: Hard Oak Tree Seed ≥ 20 |
| 8 | Đạt: Woodcutting Item Gained: Redwood Tree Seed ≥ 12 |
| 9 | Woodcutting Instant Cut ×30,000 |
| 10 | Action Gain Item Value ×12,000,000 (Currency: Gold Pieces) |


#### Expert (7 task, 12 điểm/task)

| # | Mục tiêu |
|---|---|
| 1 | Đạt: Woodcutting 99 |
| 2 | Đạt: Có pet Woody |
| 3 | Woodcutting Damage Tree ×1,750,000 |
| 4 | Đạt: Woodcutting Item Gained: Drake Nest ≥ 300 |
| 5 | Đạt: Woodcutting Item Gained: Redwood Tree Seed ≥ 30 |
| 6 | Woodcutting Instant Cut ×100,000 |
| 7 | Action Gain Item Value ×40,000,000 (Currency: Gold Pieces) |




## Pet

| Pet | Mô tả | Cách nhận | Bonus |
|---|---|---|---|
| Woody |  | Ngẫu nhiên khi nhận XP Woodcutting (xác suất tỉ lệ với XP nhận; ScaleFactor 13,034,431) | +0.03% on hit item chance in Woodcutting |


## Shop liên quan

### Purchase của skill (31)

| Lv | Tên | Giá | Yêu cầu khác | Nhận được |
|---|---|---|---|---|
| 5 | Copper Axe | 2,000 Gold Pieces, 25× Copper Bar |  | Upgrades the Axe for Woodcutting to Copper |
| 5 | Copper Axe Head | 1,000 Gold Pieces, 15× Copper Bar |  | +2% chance to deal double damage to Trees & Bushes in Woodcutting |
| 5 | Wooden Axe Handle | 1,000 Gold Pieces, 25× Normal Log |  | +1% Output Doubling chance in Woodcutting |
| 10 | Iron Axe | 15,000 Gold Pieces, 50× Iron Bar | Mua shop "Copper Axe" | Upgrades the Axe for Woodcutting to Iron |
| 10 | Iron Axe Head | 5,000 Gold Pieces, 25× Iron Bar | Mua shop "Copper Axe Head" | +3% chance to deal double damage to Trees & Bushes in Woodcutting |
| 10 | Oak Axe Handle | 5,000 Gold Pieces, 35× Oak Log | Mua shop "Wooden Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 10 | Basic Axe Binding | 5,000 Gold Pieces, 50× String |  | +0.03% Bird Nest chance in Woodcutting |
| 25 | Steel Axe | 50,000 Gold Pieces, 100× Steel Bar | Mua shop "Iron Axe" | Upgrades the Axe for Woodcutting to Steel |
| 25 | Steel Axe Head | 15,000 Gold Pieces, 40× Steel Bar | Mua shop "Iron Axe Head" | +2% chance to deal double damage to Trees & Bushes in Woodcutting |
| 25 | Willow Axe Handle | 15,000 Gold Pieces, 45× Willow Log | Mua shop "Oak Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 25 | Wrapped Axe Binding | 15,000 Gold Pieces, 50× Rope | Mua shop "Basic Axe Binding" | +0.03% Bird Nest chance in Woodcutting |
| 35 | Mithril Axe | 100,000 Gold Pieces, 150× Mithril Bar | Mua shop "Steel Axe" | Upgrades the Axe for Woodcutting to Mithril |
| 35 | Mithril Axe Head | 30,000 Gold Pieces, 50× Mithril Bar | Mua shop "Steel Axe Head" | +3% chance to deal double damage to Trees & Bushes in Woodcutting |
| 45 | Adamant Axe | 250,000 Gold Pieces, 200× Adamantite Bar | Mua shop "Mithril Axe" | Upgrades the Axe for Woodcutting to Adamant |
| 45 | Adamant Axe Head | 75,000 Gold Pieces, 75× Adamantite Bar | Mua shop "Mithril Axe Head" | +2% chance to deal double damage to Trees & Bushes in Woodcutting |
| 45 | Maple Axe Handle | 30,000 Gold Pieces, 60× Maple Log | Mua shop "Willow Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 45 | Looped Axe Binding | 30,000 Gold Pieces, 100× Spider Silk | Mua shop "Wrapped Axe Binding" | +0.05% Bird Nest chance in Woodcutting |
| 50 | Ironsteel Axe Head Coating | 100,000 Gold Pieces, 100× Ironsteel Bar |  | -1 Max HP for Teak Tree in Woodcutting; -1 Max HP for Maple Tree in Woodcutting; -1 Max HP for Mahogany Tree in Woodcutting |
| 55 | Rune Axe | 500,000 Gold Pieces, 350× Runite Bar | Mua shop "Adamant Axe" | Upgrades the Axe for Woodcutting to Rune |
| 55 | Rune Axe Head | 150,000 Gold Pieces, 125× Runite Bar | Mua shop "Adamant Axe Head" | +3% chance to deal double damage to Trees & Bushes in Woodcutting |
| 60 | Yew Axe Handle | 75,000 Gold Pieces, 80× Yew Log | Mua shop "Maple Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 60 | Reinforced Axe Binding | 150,000 Gold Pieces, 100× Reinforced String, 50× Beeswax | Mua shop "Looped Axe Binding" | +0.05% Bird Nest chance in Woodcutting; +1.5% chance to fell Trees & Bushes in Woodcutting |
| 70 | Dawnsteel Axe | 1,500,000 Gold Pieces, 650× Dawnsteel Bar | Mua shop "Rune Axe" | Upgrades the Axe for Woodcutting to Dawnsteel |
| 70 | Dawnsteel Axe Head | 500,000 Gold Pieces, 150× Dawnsteel Bar | Mua shop "Rune Axe Head" | +2% chance to deal double damage to Trees & Bushes in Woodcutting |
| 70 | Bolstered Axe Binding | 500,000 Gold Pieces, 600× Reinforced String, 30× Cinder | Mua shop "Reinforced Axe Binding" | +0.05% Eagle Nest chance in Woodcutting; +1.5% chance to fell Trees & Bushes in Woodcutting |
| 75 | Magic Axe Handle | 150,000 Gold Pieces, 100× Magic Log | Mua shop "Yew Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 85 | Dragon Axe | 6,000,000 Gold Pieces, 1,000× Dragonite Bar | Mua shop "Dawnsteel Axe" | Upgrades the Axe for Woodcutting to Dragon |
| 85 | Dragon Axe Head | 2,000,000 Gold Pieces, 350× Dragonite Bar | Mua shop "Dawnsteel Axe Head" | +3% chance to deal double damage to Trees & Bushes in Woodcutting |
| 85 | Hard Oak Axe Handle | 500,000 Gold Pieces, 150× Hard Oak Log | Mua shop "Magic Axe Handle" | +2% Output Doubling chance in Woodcutting |
| 85 | Fortified Axe Binding | 2,000,000 Gold Pieces, 3,000× Fortified String, 2,500× Spectre Ectoplasm | Mua shop "Bolstered Axe Binding" | +0.10% Bird Nest chance in Woodcutting; +0.05% Eagle Nest chance in Woodcutting; +3% chance to fell Trees & Bushes in Woodcutting |
| 92 | Redwood Axe Handle | 2,000,000 Gold Pieces, 2,500× Redwood Log | Mua shop "Hard Oak Axe Handle" | +2% Output Doubling chance in Woodcutting |


### Purchase ở mục khác yêu cầu level Woodcutting (15)

| Lv | Tên |
|---|---|
| 20 | +20 Bank Slots |
| 30 | Novice Woodcutting Hat |
| 30 | Novice Woodcutting Body |
| 30 | Novice Woodcutting Pants |
| 30 | Novice Woodcutting Boots |
| 50 | +25 Bank Slots |
| 60 | Intermediate Woodcutting Hat |
| 60 | Intermediate Woodcutting Body |
| 60 | Intermediate Woodcutting Pants |
| 60 | Intermediate Woodcutting Boots |
| 85 | +30 Bank Slots |
| 90 | Elite Woodcutting Hat |
| 90 | Elite Woodcutting Body |
| 90 | Elite Woodcutting Pants |
| 90 | Elite Woodcutting Boots |

Chi tiết: [shop](../shop/README.md).


## Astrology liên quan

10 node Astrology có bonus cho Woodcutting (xem [astrology](astrology.md)).

| Constellation | Node | Loại | Bonus | Yêu cầu mở |
|---|---|---|---|---|
| Deedree | A1 | Minor | +2% Woodcutting XP |  |
| Deedree | A2 | Minor | +2% Woodcutting XP | Woodcutting 20 |
| Deedree | A3 | Minor | +2% Woodcutting XP | Woodcutting 50 |
| Deedree | A4 | Minor | +2% Woodcutting XP | Woodcutting 80 |
| Deedree | B1 | Minor | +1% Output Doubling chance in Woodcutting |  |
| Deedree | B2 | Minor | +1% Output Doubling chance in Woodcutting | Woodcutting 20 |
| Deedree | B3 | Minor | +1% Output Doubling chance in Woodcutting | Woodcutting 50 |
| Deedree | B4 | Minor | +1% Output Doubling chance in Woodcutting | Woodcutting 80 |
| Deedree | Major 1 | Major | +8% chance to apply a stack of Overgrowth to all unlocked Bush when hitting Trees in Woodcutting |  |
| Deedree | Major 2 | Major | +4% chance to hit a weakspot when cutting Trees in Woodcutting |  |


## Mốc unlock theo level

Gộp mọi thứ có yêu cầu level Woodcutting (recipe, category, toolbelt slot, shop, trang bị, skill khác…).

| Level | Mở ra |
|---|---|
| 1 | **Cây**: Normal Tree |
| 2 | **Mở skill**: Fishing, Mining |
| 5 | **Cây**: Flax Bush<br>**Mở skill**: Crafting, Herblore<br>**Shop**: Copper Axe, Copper Axe Head, Wooden Axe Handle |
| 8 | **Constellation (yêu cầu phụ) (Astrology)**: Deedree<br>**Mở skill**: Astrology |
| 10 | **Cây**: Oak Tree, Wood Debris<br>**Shop**: Basic Axe Binding, Iron Axe, Iron Axe Head, Oak Axe Handle |
| 20 | **Astrology node**: Deedree A2, Deedree B2<br>**Cây**: Ambervine Bush<br>**Shop**: +20 Bank Slots |
| 25 | **Cây**: Damaged Fortress Wall, Fortress Wall, Willow Tree<br>**Shop**: Steel Axe, Steel Axe Head, Willow Axe Handle, Wrapped Axe Binding |
| 30 | **Cây**: Treant Remains<br>**Shop**: Novice Woodcutting Body, Novice Woodcutting Boots, Novice Woodcutting Hat, Novice Woodcutting Pants |
| 35 | **Cây**: Teak Tree<br>**Khu vực combat**: Misty Thicket<br>**Shop**: Mithril Axe, Mithril Axe Head |
| 39 | **Cây**: Fort Gate |
| 45 | **Cây**: Maple Tree, Warped Cacti<br>**Shop**: Adamant Axe, Adamant Axe Head, Looped Axe Binding, Maple Axe Handle |
| 50 | **Astrology node**: Deedree A3, Deedree B3<br>**Cây**: Spikemoss Shrub<br>**Shop**: +25 Bank Slots, Ironsteel Axe Head Coating |
| 55 | **Cây**: Mahogany Tree<br>**Shop**: Rune Axe, Rune Axe Head |
| 60 | **Cây**: Yew Tree<br>**Shop**: Intermediate Woodcutting Body, Intermediate Woodcutting Boots, Intermediate Woodcutting Hat, Intermediate Woodcutting Pants, Reinforced Axe Binding, Yew Axe Handle |
| 69 | **Cây**: Soulroot |
| 70 | **Shop**: Bolstered Axe Binding, Dawnsteel Axe, Dawnsteel Axe Head |
| 75 | **Cây**: Magic Tree<br>**Shop**: Magic Axe Handle |
| 80 | **Astrology node**: Deedree A4, Deedree B4<br>**Cây**: Ashen Tree, Duskleaf Bush |
| 85 | **Cây**: Hard Oak Tree<br>**Shop**: +30 Bank Slots, Dragon Axe, Dragon Axe Head, Fortified Axe Binding, Hard Oak Axe Handle |
| 90 | **Shop**: Elite Woodcutting Body, Elite Woodcutting Boots, Elite Woodcutting Hat, Elite Woodcutting Pants |
| 92 | **Cây**: Redwood Tree<br>**Shop**: Redwood Axe Handle |


## Hướng dẫn train

_(Nguồn: guide trong game data, tiếng Anh, rút gọn.)_

### Train on completed cuts

Each swing deals one base damage and XP arrives when the tree falls. Compare XP against health times swing interval. Double damage, weak spots and instant cuts reduce expected swings, while output doubling changes logs per cut. Stock logs for Firemaking and Fletching before committing every cut to the highest XP rate.

### Base training checkpoints

With all recorded access requirements satisfied and ingredients already banked, compare these benchmark candidates: level 1: Normal Tree (1.000 XP/s), level 10: Oak Tree (2.000 XP/s), level 30: Willow Tree (3.400 XP/s), level 40: Teak Tree (3.667 XP/s), level 50: Maple Tree (4.375 XP/s), level 60: Yew Tree (5.929 XP/s), level 80: Ashen Tree (8.643 XP/s). These are level-filtered recipe candidates. Quests, purchases, location access and secondary requirements still need checking.

### Toolbelt candidates by slot

Compare these data-defined candidates for each matching slot. Acquisition may be unverified; inspect the item source before planning a purchase. The shortlist score prioritizes XP, intervals and success, and does not solve a full loadout optimization. Astral Silver Topaz Ring: +2% XP gained. Woodcutters Gloves: +3% Double Damage Chance. +3% Doubling Chance. Bushy Axe: +1 Product Quantity for Bushes. Treesprout Boots: +0.005% On Cut Item Chance. +3% XP gained. Elite Woodcutting Hat: +2% Double Damage Chance. +0.1% On Hit Item Chance for BirdNest. +0.1% On Hit Item Chance for EagleNest. +0.01% On Cut Item Chance. Elite Woodcutting Body: +2% Double Damage Chance. +0.1% On Hit Item Chance for BirdNest. +0.1% On Hit Item Chance for EagleNest. +0.01% On Cut Item Chance. Elite Woodcutting Pants: +2% Double Damage Chance. +0.1% On Hit Item Chance for BirdNest. +0.1% On Hit Item Chance for …

Choose the earliest attainable useful piece and revisit after each major unlock. Utility slots can share a FitsType. Check quantity, duplicate rules and consumption before equipping multiple copies. Keep every recipe-specific bonus restricted to its recorded recipe.

### Gloves

Compare Woodcutters Gloves. Woodcutters Gloves provides +3% Double Damage Chance. +3% Doubling Chance. Its requirements and acquisition records are retained below. A high shortlist score does not establish that an expensive glove upgrade repays its acquisition time for a short session.

### Potion choice and replacement cost

Super Woodcutting Potion P2-A is a candidate to compare because it provides +15% Double Damage Chance. +0.125% On Hit Item Chance for BirdNest. The potion list retains all compatible variants so potency and secondary benefits remain visible.

Inspect the actual consumption trigger. Compare the extra XP earned during the charges with the herbs, ingredients and Herblore time spent replacing them. Matching potion slots are alternatives, so their modifiers are never summed together.

### Permanent and external bonuses

Plan around Woodcutting Rank 2: +10% XP gained. Woodcutting Rank 5: +10% XP gained. -20% Max Health. Woodcutting Rank 4: +1 On Hit Item Quantity for BirdNest. +1 On Hit Item Quantity for EagleNest. Woodcutting Rank 3: +10% Double Damage Chance. A1: +2% XP gained. A2: +2% XP gained. Check each unlock requirement and retain conditions and scaling. Pet bonuses require the pet and cannot be assumed at the start of a route.
