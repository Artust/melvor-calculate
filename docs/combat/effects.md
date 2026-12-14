# Buff / Debuff (Effects)

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. 

Tổng **94** effect thuộc 10 loại. Positive = buff cho bên nhận, Negative = debuff. Cột "Nguồn" liệt kê tối đa 6 nguồn (attack, passive, spell, imbuement...).

## Mục lục

- [Damage over time (DoT)](#damage-over-time-do-t) (9)
- [Bleed](#bleed) (1)
- [Stun](#stun) (4)
- [Đếm lượt (Turn counting)](#dem-luot-turn-counting) (52)
- [Cộng dồn (Stacking)](#cong-don-stacking) (12)
- [Magnitude ngẫu nhiên](#magnitude-ngau-nhien) (2)
- [Sát thương cuối lượt](#sat-thuong-cuoi-luot) (5)
- [Hồi máu cuối lượt](#hoi-mau-cuoi-luot) (5)
- [Nạp theo đòn đánh (Attack charging)](#nap-theo-don-danh-attack-charging) (3)
- [Đếm đòn đánh (Attack counting)](#dem-don-danh-attack-counting) (1)

<a id="damage-over-time-do-t"></a>

## Damage over time (DoT)

_Type data: `DamageOverTimeEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="burn"></a>**Burn** | − debuff | proc mỗi 0.3s, 10 lần, dmg/proc: 4% max hit (Source), max stack 1, stack mặc định 1 | – | Attack: Black Flameblast, Attack: Burning Shield, Attack: Burning Trails, Attack: Dracolith Fireblast, Attack: Dracolith Flameburst, Attack: Dracolith Ravage (+34) |
| <a id="sting"></a>**Sting** | − debuff | proc mỗi 0.5s, 10 lần, dmg/proc: 7% max hit (Source), max stack 1, stack mặc định 1 | – | Attack: Black Fang, Attack: Coiled Trap, Attack: Infectious, Attack: Scorpion Sting, Attack: Shambling Whips, Attack: Stinging Drain (+19) |
| <a id="poison"></a>**Poison** | − debuff | proc mỗi 2s, 10 lần, dmg/proc: 4% max hit (Source), max stack 4, stack mặc định 1 | – | Attack: Bile Breath, Attack: Black Fang, Attack: Broodling Swarm, Attack: Dreadspine Volley, Attack: Infectious, Attack: Pestilence (+37) |
| <a id="suffocate"></a>**Suffocate** | − debuff | proc mỗi 1.5s, 4 lần, dmg/proc: 5% max hit (Source), max stack 1, stack mặc định 1 | -15% Accuracy Rating | Imbuement: Suffocate I, Imbuement: Suffocate II, Imbuement: Suffocate III, Imbuement: Suffocate IV |
| <a id="asphyxiate"></a>**Asphyxiate** | − debuff | proc mỗi 1.5s, 4 lần, dmg/proc: 8% max hit (Source), max stack 1, stack mặc định 1, ngắt lượt | -25% Accuracy Rating | Imbuement: Asphyxiate I, Imbuement: Asphyxiate II, Imbuement: Asphyxiate III, Imbuement: Asphyxiate IV |
| <a id="scorch"></a>**Scorch** | − debuff | proc mỗi 0.3s, 20 lần, dmg/proc: 4% max hit (Source), max stack 1, stack mặc định 1 | – | CombatPassive: Black Dragon, Imbuement: Scorch I, Imbuement: Scorch II, Imbuement: Scorch III, Imbuement: Scorch IV |
| <a id="bleed"></a>**Bleed** | − debuff | proc mỗi 1s, 10 lần, dmg/proc: 20% Damage Dealt (Source), max stack 1, stack mặc định 1 | – | Attack: Bleeding Strikes, Attack: Blood Drain, Attack: Blood Mortar, Attack: Blood Reap, Attack: Blood Spikes, Attack: Blood Volley (+44) |
| <a id="malformed"></a>**Malformed** | − debuff | proc mỗi 2s, 99999 lần, dmg/proc: 0.5% HP hiện tại (Source), max stack 1, stack mặc định 1 | – | CombatPassive: Malformed Blood Titan |
| <a id="silt-burns"></a>**Silt Burns** | − debuff | proc mỗi 0.4s, 10 lần, dmg/proc: 2% max hit (Source), max stack 1, stack mặc định 1 | -8% Accuracy Rating<br>-8% Evasion Rating | Attack: Silt Blast, Attack: Silt Manipulation, Attack: Silt Plunge, CombatPassive: Silt Burns, Item: Pile of Silt, Item: Silt Javelin (+3) |

<a id="bleed"></a>

## Bleed

_Type data: `BleedEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="bleed"></a>**Bleed** | − debuff | proc mỗi 1s, 10 lần, dmg/proc: 20% sát thương gây ra, max stack 1, stack mặc định 1 | – | Attack: Bleeding Strikes, Attack: Blood Drain, Attack: Blood Mortar, Attack: Blood Reap, Attack: Blood Spikes, Attack: Blood Volley (+44) |

<a id="stun"></a>

## Stun

_Type data: `StunEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="stun"></a>**Stun** | − debuff | 1 lượt, khi hết: Staggered | +10% damage taken | Attack: Bile Breath, Attack: Blood Mortar, Attack: Blood Puppet, Attack: Charge, Attack: Coil Zaps, Attack: Crushing Blade (+43) |
| <a id="freeze"></a>**Freeze** | − debuff | 1 lượt, khi hết: Chilled | +30% damage taken | – |
| <a id="sleep"></a>**Sleep** | − debuff | 1 lượt, khi hết: Drowsy | +20% damage taken | Attack: Blood Drain, Attack: Celestial Intervention, Attack: Dark Abyss, Attack: Hypnosis, Attack: Hypnotic Dance, Attack: Mesmerizing Glow (+17) |
| <a id="melding"></a>**Melding** | − debuff | 5 lượt, khi hết: Staggered | +50% damage taken | Attack: Blood Mortar, Attack: Blood Puppet, Attack: Devouring Blood, Attack: Rain of Blood, Prayer: Inhibitance |

<a id="dem-luot-turn-counting"></a>

## Đếm lượt (Turn counting)

_Type data: `TurnCountingEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="burn-immunity"></a>**Burn Immunity** | + buff | 1 lượt | +100% chance to ignore Burn | – |
| <a id="sting-immunity"></a>**Sting Immunity** | + buff | 1 lượt | +100% chance to ignore Sting | – |
| <a id="poison-immunity"></a>**Poison Immunity** | + buff | 1 lượt | +100% chance to ignore Poison | – |
| <a id="fracture"></a>**Fracture** | − debuff | 2 lượt | -60 Armour<br>-250 Normal Damage Protection Rating | Imbuement: Fracture I, Imbuement: Fracture II, Imbuement: Fracture III, Imbuement: Fracture IV |
| <a id="shatter"></a>**Shatter** | − debuff | 2 lượt | -120 Armour<br>-500 Normal Damage Protection Rating | Imbuement: Shatter I, Imbuement: Shatter II, Imbuement: Shatter III, Imbuement: Shatter IV |
| <a id="staggered"></a>**Staggered** | − debuff | 5 lượt | +100% chance to ignore Stun<br>+10% Turn interval<br>-25% Evasion Rating | Attack: Brutal Slam, Attack: Crushing Blow, Attack: Crushing Slam, Attack: Hop Kick, Attack: Malformed Sunder, Attack: Raging Thumps (+11) |
| <a id="stun-immunity"></a>**Stun Immunity** | + buff | 1 lượt | +100% chance to ignore Stun | – |
| <a id="chilled"></a>**Chilled** | − debuff | 5 lượt | +100% chance to ignore Freeze<br>+30% Turn interval | – |
| <a id="freeze-immunity"></a>**Freeze Immunity** | − debuff | 1 lượt | +100% chance to ignore Freeze | – |
| <a id="drowsy"></a>**Drowsy** | − debuff | 5 lượt | +100% chance to ignore Sleep<br>+10% Turn interval<br>-20% Accuracy Rating | – |
| <a id="drenched"></a>**Drenched** | − debuff | 2 lượt | +25% damage taken from Water Magic attacks<br>+10% Turn interval | Imbuement: Drench I, Imbuement: Drench II, Imbuement: Drench III, Imbuement: Drench IV |
| <a id="flooded"></a>**Flooded** | − debuff | 2 lượt | +40% damage taken from Water Magic attacks<br>+20% Turn interval | Imbuement: Flood I, Imbuement: Flood II, Imbuement: Flood III, Imbuement: Flood IV |
| <a id="life-drain"></a>**Life Drain** | − debuff | 3 lượt | Lifesteal Disabled | – |
| <a id="bleed-immunity"></a>**Bleed Immunity** | + buff | 1 lượt | +100% chance to ignore Bleed | – |
| <a id="ensnared"></a>**Ensnared** | − debuff | 1 lượt | +10% Turn interval | Attack: Blood Puppet, Attack: Coiled Trap, Attack: Debilitating Curse, Attack: Ensaring Scattershot, Attack: Sand Trap, Attack: Sanguine Vortex (+19) |
| <a id="evasive"></a>**Evasive** | + buff | 2 lượt | +15% Evasion Rating | Attack: Evasive Magic, Attack: Glowing Lurker, Attack: Sand Wall, Attack: Silt Scuttle, Attack: Slicing Fins, Attack: Soar (+6) |
| <a id="haste"></a>**Haste** | + buff | 2 lượt | -15% Turn interval | Attack: Blood Frenzy, Attack: Charge, Attack: Dark Flight, Attack: Frenzy, Attack: Hasty Tailwind, Attack: Hypnotic Dance (+10) |
| <a id="blinded"></a>**Blinded** | − debuff | 1 lượt | -20% Accuracy Rating | Attack: Blood Torrent, Attack: Debilitating Curse, Attack: Luminous Flash, Attack: Nova, Attack: Psychic Blast, Attack: Sand Slam (+10) |
| <a id="vanished"></a>**Vanished** | − debuff | 1 lượt | +69420 Evasion Rating | Attack: Dive, Attack: Sand Ambush |
| <a id="exposed"></a>**Exposed** | − debuff | 1 lượt | -15% Evasion Rating | Attack: Apparition Strikes, Attack: Boulder Blast, Attack: Debilitating Curse, Attack: Exposed Sightline, Attack: Mind Crush, Attack: Psychic Blast (+8) |
| <a id="guarded"></a>**Guarded** | + buff | 2 lượt | +120 Normal Damage Protection Rating | Attack: Guarded Strikes, Attack: Phantasm Guard, Attack: Sand Wall, Attack: Wind Drifter, CombatPassive: Shifting Sands, CombatPassive: Wyvern (+2) |
| <a id="accurate"></a>**Accurate** | + buff | 1 lượt | +20% Accuracy Rating | Attack: Blood Frenzy, Attack: Frenzy, Attack: Lunging Bite, Attack: Seeking Bolts, CombatPassive: Crimson Eyes |
| <a id="mind-drain"></a>**Mind Drain** | − debuff | 2 lượt | -8% Accuracy Rating<br>-8% maximum hit | Attack: Mind Crush, Attack: Mind Drain, Attack: Mind Shatter, Item: Mind Drain Medallion |
| <a id="slowed"></a>**Slowed** | − debuff | 1 lượt | +20% Turn interval | Attack: Flaying Grasp, Attack: Heavy Moonray, Attack: Ice Chunk Barrage, Attack: Moon Ray, Attack: Toxic Volley, Attack: Water Stream (+7) |
| <a id="drain"></a>**Drain** | − debuff | 1 lượt | +10% Lifesteal | Attack: Blood Drain, Attack: Devouring Blood, Attack: Stinging Drain, Attack: Vampire Bite |
| <a id="phantasm"></a>**Phantasm** | + buff | 2 lượt | +300 Normal Damage Power Rating | Attack: Moonstrike, Attack: Phantasm Strike |
| <a id="scent-of-blood"></a>**Scent of Blood** | + buff | 3 lượt | +5% Max Hit<br>-5% Turn interval | Attack: Maul, Item: Scent of Blood Ring |
| <a id="desert-heat"></a>**Desert Heat** | − debuff | 690 lượt | -15% Protection Rating<br>-25% Accuracy Rating<br>-25% Evasion Rating | CombatPassive: Desert, Item: Desert Hat |
| <a id="aggravated"></a>**Aggravated** | + buff | 99 lượt | +8% maximum hit<br>+8% Accuracy Rating<br>-8% Turn interval | Item: Slayer Challenge Contract |
| <a id="steam-release"></a>**Steam Release** | − debuff | 3 lượt | +20% Accuracy Rating<br>+26% Evasion Rating | Attack: Steam Release |
| <a id="quick-start"></a>**Quick Start** | + buff | 2 lượt | +3% maximum hit<br>-3% Turn interval | Item: Striped Fur Boots |
| <a id="sneak-attack"></a>**Sneak Attack** | + buff | 1 lượt | +10% Accuracy Rating<br>+5% maximum hit<br>+25% Power Rating | – |
| <a id="safety"></a>**Safety** | + buff | 1 lượt | +100% Protection Rating | Attack: Silk Reinforcement |
| <a id="starslash-charge"></a>**Starslash Charge** | + buff | 2 lượt | +50% Accuracy Rating | – |
| <a id="sharp-skin"></a>**Sharp Skin** | − debuff | 2 lượt | +15% Attack damage reflect | Attack: Sharp Spin |
| <a id="starblighted"></a>**Starblighted** | − debuff | 5 lượt | -5% maximum hit<br>-8% Accuracy Rating<br>+100% chance to ignore Starblight | CombatPassive: Moonlight Touch |
| <a id="armour-dent"></a>**Armour Dent** | − debuff | 2 lượt | -10% Armour | Attack: Moon Shatter, Item: Silver Black Opal Amulet |
| <a id="starblight"></a>**Starblight** | − debuff | 1 lượt, khi hết: Starblighted | -999% maximum hit | Attack: Fireball Rain, Attack: Meteor Shower, Attack: Moon Ray, Attack: Moon Shatter, Attack: Nightwave, Attack: Nova (+14) |
| <a id="wind-barrier"></a>**Wind Barrier** | − debuff | 1 lượt | +20% Attack damage reflect | Attack: Wind Barrier |
| <a id="wind-dance"></a>**Wind Dance** | + buff | 1 lượt | -5% Turn interval<br>+20% Evasion Rating | Attack: Wind Dance, Item: Wind Dance Charm |
| <a id="scouting"></a>**Scouting** | − debuff | 2 lượt | +100% Accuracy Rating | Attack: Scouting |
| <a id="burning-shield"></a>**Burning Shield** | − debuff | 4 lượt | +80 Armour | Attack: Burning Shield |
| <a id="protective-coil"></a>**Protective Coil** | − debuff | 2 lượt | +40% Attack damage reflect | Attack: Protective Coil |
| <a id="wither"></a>**Wither** | − debuff | 3 lượt | -30% Protection Rating | Attack: Wither |
| <a id="corrupt"></a>**Corrupt** | − debuff | 3 lượt | -50% maximum hit | Attack: Corrupt |
| <a id="pestilent"></a>**Pestilent** | − debuff | 1 lượt | +500% damage taken from Poison | Attack: Pestilence, Attack: Writhe |
| <a id="poison-weak"></a>**Poison Weak** | − debuff | 1 lượt | -30% chance to ignore Poison | Attack: Writhe |
| <a id="shambling-protection"></a>**Shambling Protection** | − debuff | 1 lượt | +50 Armour<br>+4 Maximum Ward<br>-50% Evasion Rating | Attack: Shambling Protection |
| <a id="bleed-weak"></a>**Bleed Weak** | − debuff | 5 lượt | -30% chance to ignore Bleed | Attack: Blood Torrent |
| <a id="thickened-blood"></a>**Thickened Blood** | − debuff | 1 lượt | +150 Armour | Attack: Thickened Blood |
| <a id="wallof-blood"></a>**WallofBlood** | − debuff | 1 lượt | +10 Maximum Ward | Attack: Wall of Blood |
| <a id="twisted-armour"></a>**Twisted Armour** | − debuff | 3 lượt | +15% Attack damage reflect | Attack: Twisted Armour |

<a id="cong-don-stacking"></a>

## Cộng dồn (Stacking)

_Type data: `StackingEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="hivemind"></a>**Hivemind** | + buff | max stack 10, stack mặc định 1 | +2% Accuracy Rating<br>-2% Turn interval | CombatPassive: Hivemind |
| <a id="off-balance"></a>**Off Balance** | − debuff | max stack 20, stack mặc định 1 | -2% Evasion Rating | Attack: Nightwave, CombatArea: Gemstone Pinnacles |
| <a id="controlled-hivemind"></a>**Controlled Hivemind** | + buff | max stack 3, stack mặc định 1 | +4% Accuracy Rating<br>-1% Turn interval | Item: Hivemind Hat |
| <a id="quicksand"></a>**Quicksand** | − debuff | max stack 15, stack mặc định 1 | +1% Turn interval<br>-2% Evasion Rating | Attack: Sand Burial, Attack: Sand Strikes, Attack: Sand Waves, CombatArea: Sea of Sand |
| <a id="rage"></a>**Rage** | − debuff | max stack 5, stack mặc định 1 | +5% Accuracy Rating<br>-5% Turn interval<br>-5% Evasion Rating | Attack: Frenzy, Attack: Grandiose Charge, Attack: Raging Thumps, CombatPassive: Rage |
| <a id="deep-wound"></a>**Deep Wound** | − debuff | max stack 100, stack mặc định 1 | +10% damage taken from Bleed | Attack: Exsanguinate, Attack: Hemosurge, Attack: Tearing Flurry, Attack: Tri Horn Strke |
| <a id="exsanguinate"></a>**Exsanguinate** | − debuff | max stack 12, stack mặc định 1 | -1%  | Attack: Exsanguinate, Attack: Rain of Blood |
| <a id="acid-burns"></a>**Acid Burns** | − debuff | max stack 50, stack mặc định 1 | +100% damage taken from Acid Burn<br>-1.5% Protection Rating | CombatPassive: Acid Shambler |
| <a id="dwarven-pride"></a>**Dwarven Pride** | − debuff | max stack 40, stack mặc định 1 | +1% of max hit as min hit<br>-1% Evasion Rating | Attack: Grand Boast, CombatPassive: Dwarven Pride |
| <a id="smoke-body"></a>**Smoke Body** | − debuff | max stack 100, stack mặc định 1 | +2% Evasion Rating | Attack: Soar, CombatPassive: Smoke Body |
| <a id="burning-flame"></a>**Burning Flame** | − debuff | max stack 100, stack mặc định 1 | +10% damage taken from Burn | CombatPassive: Inner Flame |
| <a id="plague-touch"></a>**Plague Touch** | − debuff | max stack 50, stack mặc định 1 | +10% damage taken from Poison<br>+0.1% Poison lifesteal | CombatPassive: Plague Touch |

<a id="magnitude-ngau-nhien"></a>

## Magnitude ngẫu nhiên

_Type data: `RandomMagnitudeEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="blind"></a>**Blind** | − debuff | 2 lượt, stack ngẫu nhiên 1–20 | -1% Accuracy Rating | CombatPassive: Sand Covered, Item: Sand Covered Belt, Item: Sand Crystal |
| <a id="wind-rider"></a>**Wind Rider** | − debuff | 1 lượt, stack ngẫu nhiên 1–20 | -1% Turn interval | CombatPassive: Wind Rider |

<a id="sat-thuong-cuoi-luot"></a>

## Sát thương cuối lượt

_Type data: `EndOfTurnDamageEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="explosive"></a>**Explosive** | − debuff | dmg/lượt: 100% max hit (Source) | – | CombatPassive: Explosive |
| <a id="ambush"></a>**Ambush** | − debuff | dmg/lượt: 10% normal damage (Source) | – | Attack: Sand Ambush, Attack: Silt Scuttle |
| <a id="sandstorm"></a>**Sandstorm** | − debuff | dmg/lượt: Fixed (Target) | – | CombatPassive: Sandstorm, Item: Sandstorm Ring |
| <a id="storm-surge"></a>**Storm Surge** | − debuff | dmg/lượt: 25% max hit (Source) | – | Attack: Storm Surge |
| <a id="acid-burn"></a>**Acid Burn** | − debuff | dmg/lượt: 1% max hit (Source) | – | CombatPassive: Acid Shambler |

<a id="hoi-mau-cuoi-luot"></a>

## Hồi máu cuối lượt

_Type data: `EndOfTurnHealingEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="rejuvenate"></a>**Rejuvenate** | + buff | hồi/lượt: 5% HP hiện tại (Source) | – | CombatPassive: Slime |
| <a id="toadskin"></a>**Toadskin** | + buff | hồi/lượt: 1% HP hiện tại (Source) | – | Item: Green Toadskin Shield, Item: Toadskin Amulet |
| <a id="green-butterfly"></a>**Green Butterfly** | + buff | hồi/lượt: Fixed (Source) | – | Item: Green Butterfly in a Jar |
| <a id="flesh-mending"></a>**Flesh Mending** | − debuff | hồi/lượt: 0.5% HP hiện tại (Source) | – | CombatPassive: FleshMending |
| <a id="flesh-healing"></a>**Flesh Healing** | + buff | hồi/lượt: Fixed (Source) | – | Item: Mending Flesh |

<a id="nap-theo-don-danh-attack-charging"></a>

## Nạp theo đòn đánh (Attack charging)

_Type data: `AttackChargingEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="melee-chaining"></a>**Melee Chaining** | + buff | cần 3 stack, stack mặc định 1, không mất khi miss | +15% of max hit as min hit<br>+15% Accuracy Rating | – |
| <a id="magic-chaining"></a>**Magic Chaining** | + buff | cần 3 stack, stack mặc định 1, không mất khi miss | +15% of max hit as min hit<br>+15% Accuracy Rating | – |
| <a id="ranged-chaining"></a>**Ranged Chaining** | + buff | cần 3 stack, stack mặc định 1, không mất khi miss | +15% of max hit as min hit<br>+15% Accuracy Rating | – |

<a id="dem-don-danh-attack-counting"></a>

## Đếm đòn đánh (Attack counting)

_Type data: `AttackCountingEffect`_

| Effect | Loại | Thông số | Modifier | Nguồn |
|---|---|---|---|---|
| <a id="protected"></a>**Protected** | + buff | 1 đòn đánh | +100% Protection Rating | – |
