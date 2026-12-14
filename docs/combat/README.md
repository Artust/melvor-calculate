# Combat – tổng quan

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 

- **192** quái ([monsters.md](monsters.md)), combat level 1–99
- **64** area ([areas.md](areas.md)) ở 7 category, **14** dungeon ([dungeons.md](dungeons.md))
- **10** Slayer Master ([slayer.md](slayer.md))
- **198** special attack ([attacks.md](attacks.md))
- 94 buff/debuff ([effects.md](effects.md)), 51 combat passive (render trong monsters/areas)
- **41** prayer ([prayers.md](prayers.md)), **48** spell + **32** imbuement ([spells.md](spells.md))
- Style, stance, weapon type, combat stat ([styles.md](styles.md))
- Item: xem [../items/README.md](../items/README.md)

## Mục lục

- [monsters.md](monsters.md)
- [areas.md](areas.md)
- [dungeons.md](dungeons.md)
- [slayer.md](slayer.md)
- [effects.md](effects.md)
- [attacks.md](attacks.md)
- [prayers.md](prayers.md)
- [spells.md](spells.md)
- [styles.md](styles.md)

## Combat style

- **Melee**: StrengthBonus: `floor(22 + L + (L+17)·Melee Strength Bonus/64)`, L = effective 1×Strength; combat level = 0.325×Attack + 0.325×Strength + 0.25×Defence
- **Ranged**: StrengthBonus: `floor(22 + L + (L+17)·Ranged Strength Bonus/64)`, L = effective 1×Ranged; combat level = 0.487×Ranged + 0.25×Defence
- **Magic**: DamageBonus: `floor(Spell Max Hit · (1 + Magic Damage) · (1 + (L+1)/200))`, L = effective 1×Magic; combat level = 0.487×Magic + 0.25×Defence

## Combat triangle

- **Melee vs. Ranged** (lợi cho người chơi): 10% Increased maximum hit; 15% Increased resistance
- **Ranged vs. Melee** (hại cho người chơi): -10% Decreased maximum hit; -15% Decreased resistance
- **Ranged vs. Magic** (lợi cho người chơi): 10% Increased maximum hit; 15% Increased resistance
- **Magic vs. Ranged** (hại cho người chơi): -10% Decreased maximum hit; -15% Decreased resistance
- **Magic vs. Melee** (lợi cho người chơi): 10% Increased maximum hit; 15% Increased resistance
- **Melee vs. Magic** (hại cho người chơi): -10% Decreased maximum hit; -15% Decreased resistance

## Elemental bonus

- **Air vs Earth** (lợi cho người chơi): +15% maximum hit
- **Air vs Fire** (hại cho người chơi): -15% maximum hit
- **Water vs Fire** (lợi cho người chơi): +15% maximum hit
- **Water vs Earth** (hại cho người chơi): -15% maximum hit
- **Earth vs Water** (lợi cho người chơi): +15% maximum hit
- **Earth vs Air** (hại cho người chơi): -15% maximum hit
- **Fire vs Air** (lợi cho người chơi): +15% maximum hit
- **Fire vs Water** (hại cho người chơi): -15% maximum hit

## Công thức & ghi chú (từ data wiki)

- `combatLevel`: max(1, floor(sum(skillLevel * style.CombatLevelRatios))), then maximum across available styles; hitpoints do not contribute in this build.
- `hitpoints`: 10 * Hitpoints skill level
- `attackSeconds`: max(250, floor(AttackInterval milliseconds))/1000
- `strengthMaxHit`: max(1, floor(22 + effectiveStrengthLevel + (effectiveStrengthLevel + 17) * strengthBonus / 64))
- `magicMaxHit`: max(1, floor(SpellMaxHit * (1 + MagicDamageBonus) * (1 + (effectiveMagicLevel + 1)/200)))
- `resistance`: Without modifiers: min(0.7, defenderProtectionRating/(attackerPowerRating+defenderProtectionRating)). No single enemy DR percentage exists independently of attacker power.

- Base stats are not a prediction of damage against a specific player. Combat triangle, active effects, specials, area modifiers and target defenses can change observed damage.
- Protection is a rating, never a fixed damage-reduction percentage. Resistance is attacker-power dependent and capped before triangle modifiers.
- Locations reflect explicit CombatArea and Dungeon references. Empty locations mean no such reference exists in this build.
- Guaranteed drops and currency ranges are definition-level rewards before player loot modifiers; dungeon completion rewards are not enemy drops.
- Full skill/max-hit formulas were verified against decompiled original implementation; reflection checks cover arithmetic helper methods, not full live combat simulation.

## Damage type & element

- Damage type: Normal Damage
- Element: Neutral, Water, Earth, Fire, Air
