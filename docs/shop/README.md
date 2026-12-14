# Shop (cửa hàng)

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. Link item: [Items](../items/README.md).

Shop gồm **Category → Subcategory → Purchase**. Mỗi purchase có giá (Gold, item...), điều kiện mở (Requirements), giới hạn mua (DefaultBuyLimit; `0` = không giới hạn) và phần thưởng (item, tiền, bonus vĩnh viễn). Bản thân Shop chỉ mở sau khi đạt điều kiện ở [unlocks.md](../progression/unlocks.md).

## Category

| Category | Mô tả | Skill | Điều kiện mở | Subcategory | Purchase |
|---|---|---|---|---|---|
| [Bank Slots](bank-slots.md) | Increase Bank capacity here |  |  | 1 | 64 |
| [Quests](quests.md) | Re-buy Quest Rewards here |  |  | 1 | 6 |
| [Items & Materials](materials.md) | Useful items for Skills |  |  | 1 | 7 |
| [Combat Upgrades](combat.md) |  |  |  | 1 | 3 |
| [Slayer](slayer.md) | Useful for Slayer | [Slayer](../skills/slayer.md) |  | 4 | 28 |
| [Agility](agility-upgrades.md) | Upgrades for the Agility Skill | [Agility](../skills/agility.md) |  | 13 | 88 |
| [Astrology](astrology-upgrades.md) | Upgrades for Astrology | [Astrology](../skills/astrology.md) |  | 1 | 8 |
| [Beastcrafting](beastcrafting-upgrades.md) | Upgrades for Beastcrafting | [Beastcrafting](../skills/beastcrafting.md) |  | 1 | 8 |
| [Cooking](cooking-upgrades.md) | Upgrades for the Cooking Skill | [Cooking](../skills/cooking.md) |  | 3 | 15 |
| [Crafting](crafting-upgrades.md) | Upgrades for the Crafting Skill | [Crafting](../skills/crafting.md) |  | 3 | 21 |
| [Farming](farming-upgrades.md) | Upgrades for the Farming Skill | [Farming](../skills/farming.md) |  | 4 | 36 |
| [Firemaking](firemaking-upgrades.md) | Upgrades for the Firemaking Skill | [Firemaking](../skills/firemaking.md) |  | 2 | 9 |
| [Fishing](fishing-upgrades.md) | Upgrades for the Fishing Skill | [Fishing](../skills/fishing.md) |  | 2 | 31 |
| [Fletching](fletching-upgrades.md) | Upgrades for the Fletching Skill | [Fletching](../skills/fletching.md) |  | 2 | 18 |
| [Herblore](herblore-upgrades.md) | Upgrades for Herblore | [Herblore](../skills/herblore.md) |  | 2 | 21 |
| [Hunting](hunting-upgrades.md) | Upgrades for Hunting | [Hunting](../skills/hunting.md) |  | 2 | 30 |
| [Mining](mining-upgrades.md) | Upgrades for the Mining Skill | [Mining](../skills/mining.md) |  | 2 | 31 |
| [Ranching](ranching-upgrades.md) | Upgrades for the Ranching Skill | [Ranching](../skills/ranching.md) |  | 2 | 9 |
| [Runecrafting](runecrafting-upgrades.md) | Upgrades for the Runecrafting Skill | [Runecrafting](../skills/runecrafting.md) |  | 1 | 8 |
| [Smithing](smithing-upgrades.md) | Upgrades for the Smithing Skill | [Smithing](../skills/smithing.md) |  | 2 | 8 |
| [Thieving](thieving-upgrades.md) | Upgrades for Thieving | [Thieving](../skills/thieving.md) |  | 2 | 19 |
| [Woodcutting](woodcutting-upgrades.md) | Upgrades for the Woodcutting Skill | [Woodcutting](../skills/woodcutting.md) |  | 2 | 31 |
| [General Upgrades](general-upgrades.md) | Standard game upgrades |  |  | 1 | 0 |

Tổng: 23 category, 55 subcategory, 499 purchase.

## Tiền tệ

| Currency | Viết tắt | Số purchase dùng làm giá |
|---|---|---|
| Gold Pieces | GP | 346 |
| Slayer Coins | SC | 28 |
| Prayer Points | PP | 0 |

Currency khác Gold chủ yếu kiếm từ Slayer (Slayer Coins) hoặc Prayer. Một số purchase thu bằng item (bar, token...) thay cho tiền.

## Cách unlock purchase

Số purchase theo loại điều kiện (một purchase có thể có nhiều điều kiện):

| Loại điều kiện | Số purchase |
|---|---|
| Level | 420 |
| Shop Purchase | 198 |
| Mastery Guild Rank | 37 |
| Dungeon Statistic | 19 |
| Slayer Master Statistic | 9 |
| Quest Complete | 6 |

- 37 purchase không có điều kiện (mua ngay nếu đủ giá).
- Nhiều upgrade xếp thành chuỗi: purchase sau yêu cầu đã mua purchase trước (loại `Shop Purchase`).
- Cột "Điều kiện" trong từng file có thể kèm `_(hiển thị: ...)_` khi DisplayRequirements khác Requirements.
