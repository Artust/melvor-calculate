# Combat Styles, Stances, Stats

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 

## Combat style

### Melee

- Accuracy rating level: 1×Attack
- Evasion level: 1×Defence
- Max hit: StrengthBonus: `floor(22 + L + (L+17)·Melee Strength Bonus/64)`, L = effective 1×Strength
- Combat level ratio: 0.325×Attack + 0.325×Strength + 0.25×Defence
- Stat: HP level Hitpoints, ward Maximum Ward, armour Armour, lifesteal Lifesteal, attack interval Turn Interval
- Dùng spell: Không

### Ranged

- Accuracy rating level: 1×Ranged
- Evasion level: 1×Defence
- Max hit: StrengthBonus: `floor(22 + L + (L+17)·Ranged Strength Bonus/64)`, L = effective 1×Ranged
- Combat level ratio: 0.487×Ranged + 0.25×Defence
- Stat: HP level Hitpoints, ward Maximum Ward, armour Armour, lifesteal Lifesteal, attack interval Turn Interval
- Dùng spell: Không

### Magic

- Accuracy rating level: 1×Magic
- Evasion level: 0.3×Defence + 0.7×Magic
- Max hit: DamageBonus: `floor(Spell Max Hit · (1 + Magic Damage) · (1 + (L+1)/200))`, L = effective 1×Magic
- Combat level ratio: 0.487×Magic + 0.25×Defence
- Stat: HP level Hitpoints, ward Maximum Ward, armour Armour, lifesteal Lifesteal, attack interval Turn Interval
- Dùng spell: Có

## Attack stance

| Stance | Style | Accuracy stat | Evasion stat | XP / damage | Bonus |
|---|---|---|---|---|---|
| **Stab** | Melee | Stab Attack Bonus | Stab Defence Bonus | Hitpoints 0.133, Attack 0.4 | – |
| **Slash** | Melee | Slash Attack Bonus | Slash Defence Bonus | Hitpoints 0.133, Attack 0.12, Strength 0.28 | – |
| **Crush** | Melee | Crush Attack Bonus | Crush Defence Bonus | Hitpoints 0.133, Strength 0.4 | – |
| **Block** | Melee | Block Attack Bonus | Block Defence Bonus | Hitpoints 0.133, Defence 0.4 | +3 Hidden Defence Level |
| **Accurate** | Ranged | Accurate Attack Bonus | Accurate Defence Bonus | Hitpoints 0.133, Ranged 0.4 | – |
| **Powerful** | Ranged | Powerful Attack Bonus | Powerful Defence Bonus | Hitpoints 0.133, Ranged 0.28, Strength 0.12 | – |
| **Long-Range** | Ranged | Long-Range Attack Bonus | Long-Range Defence Bonus | Hitpoints 0.133, Ranged 0.28, Defence 0.12 | +3 Hidden Defence Level |
| **Empowered** | Magic | Empowered Attack Bonus | Empowered Defence Bonus | Hitpoints 0.133, Magic 0.4 | – |
| **Focused** | Magic | Focused Attack Bonus | Focused Defence Bonus | Hitpoints 0.133, Magic 0.28, Defence 0.12 | +3 Hidden Defence Level |

## Weapon type → stance

| Weapon type | Stances |
|---|---|
| **Melee** | Stab, Slash, Crush, Block |
| **Accurate** | Accurate, Long-Range |
| **2H Crossbow** | Powerful, Long-Range |
| **Magic** | Empowered |
| **Wand** | Empowered, Focused |
| **Staff** | Empowered |
| **Scimitar** | Slash |
| **Dagger** | Stab, Slash |
| **Sword** | Stab, Slash, Block |
| **2H Sword** | Slash, Block, Crush |
| **Greatsword** | Slash, Block, Crush |
| **Spear** | Stab, Slash |
| **Mallet** | Crush |
| **Claw** | Slash, Block |
| **Bow** | Accurate, Long-Range |
| **Crossbow** | Accurate |
| **Boomerang** | Accurate, Long-Range |
| **Javelin** | Accurate, Long-Range |
| **Thrown Hammer** | Accurate, Powerful |
| **Whip** | Slash |
| **Twin Blades** | Slash |
| **Katana** | Stab, Slash |
| **Morning Star** | Crush |

## Combat stat

| Stat | Id | Nhóm | Theo % | Cho phép âm |
|---|---|---|---|---|
| **Turn Interval** | AttackInterval | Weapon | không | có |
| **Stab Attack Bonus** | StabAttackBonus | Melee Attack | không | có |
| **Slash Attack Bonus** | SlashAttackBonus | Melee Attack | không | có |
| **Crush Attack Bonus** | CrushAttackBonus | Melee Attack | không | có |
| **Block Attack Bonus** | BlockAttackBonus | Melee Attack | không | có |
| **Melee Strength Bonus** | MeleeStrengthBonus | Other Bonuses | không | có |
| **Accurate Attack Bonus** | AccurateAttackBonus | Ranged Attack | không | có |
| **Powerful Attack Bonus** | PowerfulAttackBonus | Ranged Attack | không | có |
| **Long-Range Attack Bonus** | LongRangeAttackBonus | Ranged Attack | không | có |
| **Ranged Strength Bonus** | RangedStrengthBonus | Other Bonuses | không | có |
| **Empowered Attack Bonus** | OffensiveAttackBonus | Magic Attack | không | có |
| **Focused Attack Bonus** | DefensiveAttackBonus | Magic Attack | không | có |
| **Magic Damage** | MagicDamageBonus | Other Bonuses | có | có |
| **Spell Max Hit** | SpellMaxHit | Other | không | có |
| **Stab Defence Bonus** | StabDefenceBonus | Melee Defence | không | có |
| **Slash Defence Bonus** | SlashDefenceBonus | Melee Defence | không | có |
| **Crush Defence Bonus** | CrushDefenceBonus | Melee Defence | không | có |
| **Block Defence Bonus** | BlockDefenceBonus | Melee Defence | không | có |
| **Accurate Defence Bonus** | AccurateDefenceBonus | Ranged Defence | không | có |
| **Powerful Defence Bonus** | PowerfulDefenceBonus | Ranged Defence | không | có |
| **Long-Range Defence Bonus** | LongRangeDefenceBonus | Ranged Defence | không | có |
| **Empowered Defence Bonus** | OffensiveDefenceBonus | Magic Defence | không | có |
| **Focused Defence Bonus** | DefensiveDefenceBonus | Magic Defence | không | có |
| **Maximum Ward** | MaximumWard | Other | không | không |
| **Armour** | Armour | Other | không | không |
| **Lifesteal** | Lifesteal | Other | có | không |

## Combat level

Combat level quái = `max(1, floor(Σ level × ratio))` lấy giá trị lớn nhất giữa các style khả dụng (Hitpoints không tính). Các level thành phần: Hitpoints, Attack, Strength, Defence, Ranged, Magic.
